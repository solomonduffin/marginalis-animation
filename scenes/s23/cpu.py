"""Quick look without the graphics card (stands on scenes/s02/cpu.py). python scenes/s23/cpu.py out.jpg 0,0.5 or 0:3:8 [cols] [cellwidth] [x0,y0,x1,y1]"""
import os,sys,importlib.util,math
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path[:0]=[R,os.path.join(R,'scenes','s23')]
def mod(n,f): sp=importlib.util.spec_from_file_location(n,f); m=importlib.util.module_from_spec(sp); sys.modules[n]=m; sp.loader.exec_module(m); return m
b=mod('cpu02',os.path.join(R,'scenes','s02','cpu.py')); sc=mod('scene',os.path.join(R,'scenes','s23','scene.py')); np,cv2,Image=b.np,b.cv2,b.Image; from PIL import ImageDraw
class CS(b.CStage):
    def cammat(s,z=0,screen=False): return np.array([[s.k,0,s.W/2],[0,s.k,s.H/2],[0,0,1.]]) if screen else s.cm(z)
    def project(s,x,y,z=0): v=s.cm(z)@np.array([x,y,1.]); return (v[0]-s.W/2)/s.k,(v[1]-s.H/2)/s.k
    def mesh(s,img,pts,screen=False,z=0,bright=1.,**k):
        t=s.tex(img); q=np.asarray(pts,np.float32)*s.k+np.float32([s.W/2,s.H/2]); tw,th=t.size; gw,gh=max(8,int(np.ptp(q[...,0]))),max(8,int(np.ptp(q[...,1]))); r,c=q.shape[:2]
        mx=np.float32((np.arange(gw)+.5)/gw*(c-1))[None].repeat(gh,0); my=np.float32((np.arange(gh)+.5)/gh*(r-1))[:,None].repeat(gw,1); f=cv2.remap(q,mx,my,cv2.INTER_LINEAR); ox,oy=float(q[...,0].min()),float(q[...,1].min())
        Y,X=np.mgrid[0:s.H,0:s.W].astype(np.float32); U,V=X-ox,Y-oy
        for _ in range(8): g=cv2.remap(f,U,V,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); U+=X-g[...,0]; V+=Y-g[...,1]
        l=max(0,int(round(math.log2(max(1.,tw/gw))-.3))); a=t.lod(l); ins=(U>=0)&(V>=0)&(U<gw)&(V<gh); s.over(cv2.remap(a,U*a.shape[1]/gw,V*a.shape[0]/gh,cv2.INTER_LINEAR)*ins[...,None],1)
def post(F):
    c=F*1.10; c=np.where(c>.8,.8+(1-np.exp(-(c-.8)*3))*.2,c); l=(c*[.299,.587,.114]).sum(-1,keepdims=True); c=l+(c-l)*1.10; c=(c-.5)*1.05+.5; return np.clip(c*[1.045,1.01,.955],0,1)
if __name__=='__main__':
    a=sys.argv; ts=[float(q) for q in a[2].split(',')] if ':' not in a[2] else (lambda f,t,r:[f+i/r for i in range(int((t-f)*r+1e-6))])(*map(float,a[2].split(':'))); cols=int(a[3]) if len(a)>3 else 4; cw=int(a[4]) if len(a)>4 else 480; cr=tuple(map(int,a[5].split(','))) if len(a)>5 else (0,0,1920,1080); k=max(1/3,min(1.,cw/(cr[2]-cr[0]))); S=CS(k); sc.setup(S); ims=[]
    for t in ts:
        S.F=np.zeros((S.H,S.W,3),np.float32); S.T=t; sc.draw(S,t); i=Image.fromarray((post(S.F)*255).astype(np.uint8)).crop([int(q*k) for q in cr]); i=i.resize((cw,int(i.height*cw/i.width)),3); ImageDraw.Draw(i).text((5,3),f'{t:.3f}',fill=(255,255,0)); ims.append(i)
    h=ims[0].height; O=Image.new('RGB',(cols*(cw+4),((len(ims)+cols-1)//cols)*(h+4)))
    for n,i in enumerate(ims): O.paste(i,((n%cols)*(cw+4),(n//cols)*(h+4)))
    O.save(a[1],quality=92); print(a[1],O.size)
