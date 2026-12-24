"""CPU look at the acting: the real fool(), marotte(), silk() of scene.py, on flat ground. python scenes/s17/cpu_poses.py out.jpg cols x0 y0 x1 y1 t,t,t..."""
import sys,os; sys.path.insert(0,os.getcwd()); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import scene as X, look_fool as LF, numpy as np, cv2, math
from look_fool import comp
from PIL import Image,ImageDraw
from poses import *
class S0:
    tex=staticmethod(lambda *a:type('T',(),{'size':(1,1)})())
F=X.Fool(S0()); X._F=F; A=X.A
def crest(im,kind,M,c,lag,head,cflip,Z):
    G,U=crest_grid(c,lag,0.,1. if head=='hood' else .5); a=np.asarray(Image.open(f'{A}crest_{kind}.png').convert('RGBA')).astype(np.float32); a[...,:3]*=a[...,3:]/255
    if cflip: G=G.copy(); G[...,0]=2*1160-G[...,0]
    o=np.array([1182,636.]); q=((G-o)@M[:2,:2].T+M[:2,2]).astype(np.float32); u=(U-F.org).astype(np.float32); H,W=im.shape[:2]
    for i in range(G.shape[0]-1):
        d=np.array([q[i,0],q[i,-1],q[i+1,-1],q[i+1,0]]); s=np.array([u[i,0],u[i,-1],u[i+1,-1],u[i+1,0]]); m,_=cv2.findHomography(s,d); 
        if m is None: continue
        b=cv2.warpPerspective(a,m,(W,H)); k=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(k,np.round(d*16).astype(np.int32),1,cv2.LINE_8,4); b=b*k[...,None]; al=b[...,3:]/255; im[:]=im*(1-al)+b[...,:3]
def frame(p,box,W):
    x0,y0,x1,y1=box; z=W/(x1-x0); H=int((y1-y0)*z); im=np.tile(np.array((214,188,140),np.float32),(H,W,1)); T=np.array([[z,0,-x0*z],[0,z,-y0*z],[0,0,1.]]); cv2.ellipse(im,(int(-x0*z),int(-y0*z)),(int(145*z),int(215*z)),0,0,360,(20,18,20),-1); cv2.line(im,(0,int((212-y0)*z)),(W,int((212-y0)*z)),(170,130,90),1)
    o=X.fool(p,p); m=X.marotte(p); v=o['view']; kind='col' if X.tau(p)>.5 else 'line'; P=F.p[v,kind]; M=F.M=F.solve(v,o['pose'],p,flip=o['flip']); hid=set(NOSL)|(ARMS-set(o['arms']) if o['arms'] else set())
    if v=='turn': hid.add('cape')
    if v=='back': hid|=set(FRONTHEAD+(() if o['up'] else ('cape',)) if o['head']=='hood' else BACKHEAD)|set(NOBR)|{'tasS3'}|{'armR' if o['up'] else 'armUp'}
    its=sorted([(o['zo'].get(n,q.get('z',0)) if n!='crest' else (17 if v=='back' and o['head']=='hood' else 11.9),n) for n,q in P.parts.items() if n not in hid]); lap=m and m[6]=='lap'
    if v=='turn': its=sorted(its+[(11.95,'dome')])
    if o['held'] or o['crown']: its=sorted(its+[(o['zo'].get('crown',16.5),'CROWN')])
    if lap: its=[i for i in its if not 9.15<=i[0]<=9.7]+[(0,'MAR')]+[i for i in its if 9.15<=i[0]<=9.7]
    elif m: its=its+[(0,'MAR')]
    class SS:
        def sprite_m(s,img,mm,**k): comp(im,X.A+'crown_line.png',T@mm)
    for _,n in its:
        if n=='MAR':
            r=MP; mm=X_M.solve(m[0],m[1],1156*X.KM,m[4],rot=m[2],squash=m[3],jitter=0,flip=True); S0.mM=mm
            for k in sorted(r,key=lambda k:r[k].get('z',0)):
                g=r[k]; f=g.get('faces',{}); (None if k=='thread' and p>=26.625 else comp(im,os.path.join(X_M.dir,f.get(m[5],g['img']) if f else g['img']),T@mm[k]))
            continue
        if n=='dome': comp(im,A+'others/dome.png',T@M['head']@np.array([[3.,0,-3.*F.dorg[0]],[0,3.,-3.*F.dorg[1]],[0,0,1.]])); continue
        if n=='CROWN':
            mm=X.crownworn(M) if not o['held'] else X.crownin(F.palm(M,v,'handL'),F.tilt)
            comp(im,A+'crown_line.png',T@mm); continue
        if n=='crest': crest(im,kind,T@M[n],o['c'],o['lag'],o['head'],o['cflip'],z); continue
        q=P.parts[n]; f=q.get('faces',{}); i=f.get(o['swap'].get(n),q['img']) if f else q['img']; comp(im,os.path.join(P.dir,i),T@M[n])
    if X.curl(p):          # the bent back, by turning the map round (three steps are enough)
        Yg,Xg=np.mgrid[0:H,0:W].astype(np.float32); D=np.stack([Xg/z+x0,Yg/z+y0],-1).astype(np.float64); Q=D.copy()
        for _ in range(12): Q=Q-.8*(X.bend(Q,X.curl(p))-D)
        im=cv2.remap(im,((Q[...,0]-x0)*z).astype(np.float32),((Q[...,1]-y0)*z).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    c=X.crownpos(p)
    if c: a=np.radians(c[2]); k=519*.8*X.K*c[3]/Image.open(A+'crown_line.png').width; w,h=Image.open(A+'crown_line.png').size; R=np.array([[np.cos(a)*k,-np.sin(a)*k,c[0]],[np.sin(a)*k,np.cos(a)*k,c[1]],[0,0,1.]])@np.array([[1,0,-w/2],[0,1,-h],[0,0,1.]]); comp(im,A+'crown_line.png',T@R)
    X.thread=lambda S,pts,width=9,**k: cv2.polylines(im,[np.round((np.array(pts,float)-[x0,y0])*z).astype(np.int32)],False,(205,40,30),max(2,int(width*z*.6)),cv2.LINE_AA)
    class SX: pass
    sx=SX(); sx.F=F; sx.M=X_M; sx.mM=getattr(S0,'mM',None); X.silk(sx,p,p,o,m)
    if p>=X.DAISY: q=X.DPATH[min(len(X.DPATH)-1,round((p-X.DAISY)*8))]; cv2.circle(im,(int((q[0]-x0)*z),int((q[1]-y0)*z)),int(26*z*q[2]),(250,250,245),-1,cv2.LINE_AA)
    pi=Image.fromarray(im.clip(0,255).astype(np.uint8)); ImageDraw.Draw(pi).text((6,4),f'{p:.3f}',fill=(120,0,0)); return pi
X_M=X.Puppet(S0(),A+'marotte'); MP=X_M.parts
if __name__=='__main__':
    cv2.setNumThreads(4); out,c=sys.argv[1],int(sys.argv[2]); box=tuple(float(v) for v in sys.argv[3].split(',')); ts=[float(v) for v in sys.argv[4].split(',')]; W=2400//c; fr=[frame(t,box,W) for t in ts]; H=fr[0].height; S=Image.new('RGB',(c*W,((len(ts)+c-1)//c)*H))
    for i,f in enumerate(fr): S.paste(f,((i%c)*W,(i//c)*H))
    S.save(out,quality=90)
