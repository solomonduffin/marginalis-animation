"""s26: the whole painted page of s09 as one still picture, and the pieces it bursts into.
python scenes/s26/bake_page.py page      (graphics card, by itself in the queue) -> assets/plates/s26/page.jpg   4620 x 3248 = the page of kit/page.py (3300 x 2320 units, middle at (0,80)), 1.4 px a unit
python -m kit.gpuq cpu "s26 shards" -- .venv/Scripts/python.exe scenes/s26/bake_page.py shards   -> assets/cut/s26/sh_NN.png, sb_NN.png (back), shards.json"""
import sys,os; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R)
import numpy as np,json,cv2; from PIL import Image
K=1.4; W,H=3300,2320
OFF=dict(bloom=0.,vig=0.,grain=0.,paper=0.,sharpen=0.,expo=1.,sat=1.,contrast=1.)
def grab(S):
    o=(S._out,S.w,S.h); S._out=S._gl.framebuffer([S._gl.texture((S.RW,S.RH),3)]); S.w,S.h=S.RW,S.RH
    try: return S.finish().copy()
    finally: S._out.release(); S._out,S.w,S.h=o
def page_():
    sys.path[:0]=[R,'scenes/s09']; import importlib.util
    from kit.gpuq import gpu_slot
    from kit.engine import Stage
    q=importlib.util.spec_from_file_location('s09scene','scenes/s09/scene.py'); X=importlib.util.module_from_spec(q); q.loader.exec_module(X); import loose
    from kit.page import page,frame
    with gpu_slot('s26 bake page'):
        S=Stage(ss=K,w=1920,h=1080); X.setup(S); S.begin(12.7); S.sun=(.5,.46); S.camera(0,0,0,1); g=X.world_pic(S,12.7,1.)[0]; X.night(S,12.7,g,.75); X.Wd.tower(S,12.7,0,1.,'front'); S.post.update(**OFF); pic=grab(S)
        S=Stage(ss=K,w=W,h=H); S.sq=S.tex(np.full((8,8,4),255,np.uint8),key='sq'); S.begin(12.7); S.sun=(.5,.46); S.camera(0,80,0,1)
        page(S,'ivy',0,0,1.,shadow=0.); t=S._gl.texture((pic.shape[1],pic.shape[0]),3,np.ascontiguousarray(pic[::-1]).tobytes(),alignment=1); S.layer_sprite(t,0,0,w=1920); frame(S,0,0,1.,0,1.,.5); S.post.update(**OFF); a=grab(S)
    Image.fromarray(a[...,:3]).save('assets/plates/s26/page.jpg',quality=94); print(a.shape)
def noise(h,w,s,r):
    o=np.zeros((h,w),np.float32); a=1.
    for k in range(4): q=max(2,int(max(h,w)/s)+2); o+=a*cv2.resize(r.random((q,q)).astype(np.float32)-.5,(max(h,w),max(h,w)),interpolation=cv2.INTER_CUBIC)[:h,:w]; s/=2.6; a*=.5
    return o
def shards():
    cv2.setNumThreads(4); a=cv2.imread('assets/plates/s26/page.jpg').astype(np.float32); s=.5*K; r=np.random.default_rng(26); h,w=a.shape[:2]; ve=cv2.imread('assets/cut/page/vellum.png')[...,:3].astype(np.float32)
    # seeds: rings round the middle of the circle, like glass that is hit in the middle
    P=[]
    for i,(rad,n) in enumerate(((210,5),(480,8),(800,11),(1160,14))): P+=[(W/2+rad*(.86+.3*r.random())*np.cos(q)*1.12,H/2+rad*(.86+.3*r.random())*np.sin(q)*.86) for q in 2*np.pi*(np.arange(n)+.5*i+.55*r.random(n))/n]
    P=np.array(P)*K; f=2; yy,xx=np.mgrid[0:h:f,0:w:f].astype(np.float32); nx,ny=noise(*yy.shape,170,r)*150,noise(*yy.shape,170,r)*150; d=np.stack([np.hypot(xx+nx-p[0],yy+ny-p[1]) for p in P]); o=np.sort(d,0)[:2]; who=d.argmin(0); m=(o[1]-o[0])*.5; J=[]
    for i,p in enumerate(P):
        M=(who==i); 
        if M.sum()<4000: continue
        ys,xs=np.where(M); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; c=a[y0*f:y1*f,x0*f:x1*f]; hh,ww=c.shape[:2]; e=np.where(M,m,0)[y0:y1,x0:x1]; e=cv2.resize(e,(ww,hh)); z=noise(hh,ww,34,r)*16+noise(hh,ww,7,r)*6; e=e-9+z
        k,l,q_,_=cv2.connectedComponentsWithStats((e>0).astype(np.uint8)); big=1+np.argmax(q_[1:,4]); e=np.where(l==big,e,-9); al=np.clip(e/2.2,0,1); raw=np.clip(1-(e-16-10*noise(hh,ww,60,r))/7,0,1)[...,None]        # the raw torn skin all round
        v=np.roll(ve,(i*131,i*217),(0,1)); v=np.tile(v,(1+hh//v.shape[0],1+ww//v.shape[1],1))[:hh,:ww]*np.array((.86,.94,1.)); hz=(.90+.22*noise(hh,ww,16,r))[...,None]; c2=c*(1-raw)+np.minimum(v*1.02*hz,255)*raw; c2*=1-.55*np.clip(1-e/3.,0,1)[...,None]
        im=np.dstack([c2,al*255]); hb=(.96+.10*noise(hh,ww,150,r)+.05*noise(hh,ww,5,r))[...,None]; b=np.dstack([np.minimum(cv2.GaussianBlur(v,(0,0),1.2)*.96*hb,255)*(1-.5*np.clip(1-e/3.5,0,1)[...,None])*(.86+.14*np.clip(e/30,0,1)[...,None]),al*255])
        n=len(J); kk=min(1.,900/max(hh,ww)); rs=lambda x:cv2.resize(x,None,fx=kk,fy=kk,interpolation=cv2.INTER_AREA).clip(0,255).astype(np.uint8)
        cv2.imwrite(f'assets/cut/s26/sh_{n:02d}.png',rs(im)); cv2.imwrite(f'assets/cut/s26/sb_{n:02d}.png',rs(b)); J.append(dict(x=(x0+x1)*f/2/K-W/2,y=(y0+y1)*f/2/K-H/2+80,w=ww/K,h=hh/K))
    json.dump(J,open('assets/cut/s26/shards.json','w')); print(len(J))
if __name__=='__main__': dict(page=page_,shards=shards)[sys.argv[1]]()
