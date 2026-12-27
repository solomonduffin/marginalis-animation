"""s26, round 1: python -m kit.gpuq cpu "s26 bake" -- .venv/Scripts/python.exe scenes/s26/bake_r1.py
assets/cut/s26/claw.png    the giant hand that s09 pushes up under the page (scenes/s09/relief.py hand_ink over kit/tear.py hand), here in the flesh
assets/cut/s26/s09end.png  the last picture of s09 with soft edges: it lies in the frame of the page for the first two poses"""
import os,sys; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); sys.path[:0]=[R,'scenes/s09']
import numpy as np,cv2,skia,subprocess
cv2.setNumThreads(4)
class Fake:
    def draw2d(s,fn,**k): s.fn=fn
def lay(call,w,h):
    f=Fake(); call(f); s=skia.Surface(w,h); c=s.getCanvas(); c.clear(0); c.translate(w/2,h*.50); f.fn(c); return s.toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32)/255
def claw():
    import relief; from kit import tear as TR
    H=1100; W,HH=1600,2300; a=dict(n=5,spread=1.,claw=1.,wrist=1.5); f=lay(lambda S:TR.hand(S,0,0,H,**a),W,HH); i=lay(lambda S:relief.hand_ink(S,0,0,H,**a),W,HH); A=np.clip(cv2.GaussianBlur(f[...,3],(0,0),1.)*1.3-.1,0,1); d=cv2.distanceTransform((A>.5).astype(np.uint8),cv2.DIST_L2,5); v=np.clip(d/70,0,1)**.6
    ve=cv2.resize(cv2.imread('assets/cut/page/vellum.png')[...,:3],(W,HH)).astype(np.float32)/255; g=(ve.mean(-1)/ve.mean()-1)*2.2+1; r=np.random.default_rng(3); n=cv2.resize(r.random((40,28)).astype(np.float32),(W,HH),interpolation=cv2.INTER_CUBIC); yy=np.linspace(0,1,HH)[:,None]
    red=np.array((.78,.55,.58)); dark=np.array((.20,.10,.20)); C=(dark+(red-dark)*np.clip(v*1.05-.05+(n-.5)*.3,0,1)[...,None])*g[...,None]*(1.12-.55*yy)[...,None]; Y_,X_=np.mgrid[0:HH,0:W]; hx=(np.sin((Y_*1.0+X_*.55)*.42+5*cv2.resize(n,(W,HH)))>.25)*np.clip((.86-v)*2.2,0,1); hy=(np.sin((Y_*.5-X_*1.0)*.40)>.35)*np.clip((.52-v)*2.5,0,1); C*=(1-.80*np.maximum(hx,hy))[...,None]; C*=(1-.45*np.clip((n-.55)*3,0,1))[...,None]
    q=np.clip(i[...,3]*1.15,0,1)[...,None]; C=C*(1-q)+np.array((.05,.015,.03))*q; e=np.clip((9-d)/3,0,1)[...,None]; C=C*(1-e)+np.array((.05,.015,.03))*e; o=np.dstack([C[...,::-1].clip(0,1),A]); ys,xs=np.where(A>.02); o=o[ys.min():ys.max()+1,xs.min():xs.max()+1]; cv2.imwrite('assets/cut/s26/claw.png',(o*255).astype(np.uint8)); print('claw',o.shape)
def s09end():
    p='out/texcache/s26_s09.png'; subprocess.run(['ffmpeg','-y','-loglevel','error','-sseof','-0.06','-i','out/scenes/s09.mp4','-update','1',p],check=True); a=cv2.imread(p).astype(np.float32); h,w=a.shape[:2]; y,x=np.mgrid[0:h,0:w]; r=np.random.default_rng(1); n=cv2.resize(r.random((18,32)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*90
    m=np.minimum(np.minimum(x,w-x),np.minimum(y,h-y)); al=np.clip((m-n-10)/9,0,1); cv2.imwrite('assets/cut/s26/s09end.png',np.dstack([np.clip(a*1.15,0,255),al*255]).astype(np.uint8)); print('s09end')
claw(); s09end()
