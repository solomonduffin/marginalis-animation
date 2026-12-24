"""Layout check without the GPU: a rough stand-in for kit.engine.Stage in numpy and OpenCV. No bloom, no paper, simple shadows.
python scenes/s06/cpu.py 1.5,3 [--s .5] [--sheet N t0 dt] -> scratch jpg"""
import sys,os,math,time; sys.path[:0]=['scenes/s06','.']
import numpy as np, cv2; cv2.setNumThreads(4)
from PIL import Image; import skia
import kit.engine as E
class T:
    def __init__(s,a):
        a=a.astype(np.float32); s.lv=[a]; s.size=(a.shape[1],a.shape[0])
        while min(s.lv[-1].shape[:2])>8: q=s.lv[-1]; s.lv.append(cv2.resize(q,(max(1,q.shape[1]//2),max(1,q.shape[0]//2)),interpolation=cv2.INTER_AREA))
    def release(s): pass
class CPU:
    cammat=E.Stage.cammat; project=E.Stage.project; camera=E.Stage.camera; reset=E.Stage.reset; sprite=E.Stage.sprite
    def __init__(s,k=.5): s.w,s.h,s.ss=1920,1080,k; s.RW,s.RH=int(1920*k),int(1080*k); s._texs={}; s._d2={}; s._white=None; s.reset()
    def begin(s,t): s.reset(); s.T=t; s.b=np.zeros((s.RH,s.RW,3),np.float32)
    def tex(s,i,key=None):
        if isinstance(i,T): return i
        k=os.path.normpath(i) if isinstance(i,str) else key or id(i)
        if k not in s._texs: a=np.asarray(Image.open(i).convert('RGBA') if isinstance(i,str) else i.convert('RGBA') if isinstance(i,Image.Image) else i).astype(np.float32); a=a.copy(); a[...,:3]*=a[...,3:]/255; s._texs[k]=T(a)
        return s._texs[k]
    def _put(s,rgb,al,x0,y0,blend):
        h,w=al.shape[:2]; d=s.b[y0:y0+h,x0:x0+w]
        if blend=='add': d+=rgb
        elif blend=='mul': d*=(1-al)+rgb/255
        elif blend=='screen': d[:]=255-(255-d)*(255-rgb)/255
        else: d*=1-al; d+=rgb
    def sprite_m(s,img,M,z=0,opacity=1.,tint=(1,1,1),add=(0,0,0),sat=1.,bright=1.,contrast=1.,gild=0,shadow=0,shadow_off=(5,9),shadow_blur=10,flat=0,flatcol=(0,0,0),blend='over',crop=(0,0,1,1),screen=False,emit=0,**k):
        t=s.tex(img); C=s.cammat(z,screen)
        if C is None or opacity<=0: return
        A=C@M; tw,th=t.size; c=np.array([[crop[0]*tw,crop[2]*tw,crop[0]*tw,crop[2]*tw],[crop[1]*th,crop[1]*th,crop[3]*th,crop[3]*th],[1,1,1,1.]]); p=(A@c)[:2]; sc=math.sqrt(abs(np.linalg.det(A[:2,:2]))); l=min(len(t.lv)-1,max(0,int(math.floor(math.log2(1/max(sc,1e-6))+.3)))); f=2**l; a=t.lv[l]; f=tw/a.shape[1]; fy=th/a.shape[0]
        if crop!=(0,0,1,1): a=a.copy(); H,W=a.shape[:2]; a[:int(crop[1]*H)]=0; a[int(math.ceil(crop[3]*H)):]=0; a[:,:int(crop[0]*W)]=0; a[:,int(math.ceil(crop[2]*W)):]=0
        pad=int(shadow_blur*2*s.ss+12*s.ss) if shadow else 2; x0,y0=int(max(0,p[0].min()-pad)),int(max(0,p[1].min()-pad)); x1,y1=int(min(s.RW,p[0].max()+pad+2)),int(min(s.RH,p[1].max()+pad+2))
        if x1<=x0 or y1<=y0: return
        B=A.copy(); B[:,0]*=f; B[:,1]*=fy; B[0,2]-=x0; B[1,2]-=y0; o=cv2.warpAffine(a,B[:2],(x1-x0,y1-y0),flags=cv2.INTER_LINEAR); al=o[...,3:]/255*opacity
        if shadow>0:
            q=cv2.warpAffine(al[...,0],np.float32([[1,0,shadow_off[0]*s.ss],[0,1,shadow_off[1]*s.ss]]),(x1-x0,y1-y0)); q=cv2.GaussianBlur(q,(0,0),max(.5,shadow_blur*.5*s.ss))[...,None]*shadow; s._put(q*np.array([15,8,13],np.float32),q,x0,y0,'over')
        r=o[...,:3]*opacity
        if sat!=1: g=r@np.array([.3,.59,.11],np.float32)[:,None]; r=g+(r-g)*sat
        if contrast!=1: r=(r-118*al)*contrast+118*al
        if tint!=(1,1,1) or bright!=1: r=r*np.array(tint,np.float32)*bright
        if gild: g=r.mean(-1,keepdims=True); r=r*(1-gild)+g*np.array([1.7,1.2,.4],np.float32)*gild
        if any(add): r=r+np.array(add,np.float32)*255*al
        if flat: r=r*(1-flat)+np.array(flatcol,np.float32)*255*al*flat
        r=r*(1+emit*.5); s._put(np.maximum(r,0),al,x0,y0,blend)
    def mesh(s,img,pts,shade=None,z=0,opacity=1.,tint=(1,1,1),uv=None,blend='over',screen=False):
        t=s.tex(img); C=s.cammat(z,screen); P=np.asarray(pts,float); r,c=P.shape[:2]; q=(P.reshape(-1,2)@C[:2,:2].T+C[:2,2]).reshape(r,c,2); uv=np.stack(np.meshgrid(np.linspace(0,1,c),np.linspace(0,1,r)),-1) if uv is None else np.asarray(uv,float); sh=np.ones((r,c)) if shade is None else np.asarray(shade,float)
        for j in range(r-1):
            for i in range(c-1):
                d=np.float32([q[j,i],q[j,i+1],q[j+1,i+1],q[j+1,i]]); u=np.float32([uv[j,i],uv[j,i+1],uv[j+1,i+1],uv[j+1,i]]); x0,y0=np.maximum(0,np.floor(d.min(0)-1)).astype(int); x1,y1=int(min(s.RW,d[:,0].max()+2)),int(min(s.RH,d[:,1].max()+2))
                if x1<=x0 or y1<=y0: continue
                ar=abs(cv2.contourArea(d)); ua=abs(cv2.contourArea(u*np.float32(t.size))); l=min(len(t.lv)-1,max(0,int(.5*math.log2(max(1e-3,ua/max(ar,.5)))+.3))); a=t.lv[l]; sz=np.float32([a.shape[1],a.shape[0]])
                if ar<1: continue
                try: H=cv2.getPerspectiveTransform(u*sz,d-np.float32([x0,y0]))
                except cv2.error: continue
                o=cv2.warpPerspective(a,H,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); m=np.zeros((y1-y0,x1-x0),np.uint8); cv2.fillConvexPoly(m,np.round((d-np.float32([x0,y0]))*16).astype(np.int32),255,cv2.LINE_AA,4); o=o*(m[...,None]/255.)*opacity
                s._put(o[...,:3]*np.array(tint,np.float32)*sh[j:j+2,i:i+2].mean(),o[...,3:]/255,x0,y0,blend)
    def points(s,xy,size,color=(1,1,1,1),rot=0,img=None,z=0,blend='over',screen=False):
        xy=np.asarray(xy,float).reshape(-1,2); n=len(xy); C=s.cammat(z,screen)
        if not n: return
        q=xy@C[:2,:2].T+C[:2,2]; k=math.sqrt(abs(np.linalg.det(C[:2,:2]))); sz=np.asarray(size,float); sz=np.broadcast_to(sz.reshape(-1,1) if sz.ndim==1 else sz,(n,2))*k; col=np.broadcast_to(np.asarray(color,float),(n,4))
        for (x,y),(w,h),c in zip(q,sz,col):
            x0,y0,x1,y1=[int(v) for v in(max(0,x-w/2-1),max(0,y-h/2-1),min(s.RW,x+w/2+2),min(s.RH,y+h/2+2))]
            if x1<=x0 or y1<=y0: continue
            yy,xx=np.mgrid[y0:y1,x0:x1]; m=np.clip(1-((xx-x)/(w/2+.5))**2-((yy-y)/(h/2+.5))**2,0,1)[...,None].astype(np.float32)*c[3]; s._put(m*(c[:3]*255).astype(np.float32),m,x0,y0,blend)
    def draw2d(s,fn,key=None,w=1920,h=1080,x=0,y=0,z=0,res=None,**fx):
        r=s.ss; a=np.zeros((int(h*r),int(w*r),4),np.uint8); c=skia.Surface(a); v=c.getCanvas(); v.translate(w*r/2,h*r/2); v.scale(r,r); fn(v); a=a[...,[2,1,0,3]].astype(np.float32) if skia.kN32_ColorType==skia.kBGRA_8888_ColorType else a.astype(np.float32); s.sprite(T(a),x,y,scale=1/r,z=z,**fx)
    def finish(s): p=s.post; g=np.array(p['gain'],np.float32); o=s.b*g*p['expo']; f=p['fade']; return np.clip(o*(1-f)+np.array(p['fcol'])*255*f,0,255).astype(np.uint8)
def shots(ts,k=.5):
    import importlib.util; q=importlib.util.spec_from_file_location('s06','scenes/s06/scene.py'); m=importlib.util.module_from_spec(q); q.loader.exec_module(m); S=CPU(k); m.setup(S); out=[]
    for t in ts: a=time.time(); S.begin(t); m.draw(S,t); out.append(S.finish()); print(f'{t:.3f} {time.time()-a:.1f}s',flush=True)
    return out
if __name__=='__main__':
    a=sys.argv[1:]; SP=os.environ.get('SPAD','C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/s06/')
    if a[0]=='--sheet': n,t0,dt=int(a[1]),float(a[2]),float(a[3]); ts=[t0+i*dt for i in range(n)]; k=.333; c=4
    else: ts=[float(v) for v in a[0].split(',')]; k=float(a[2]) if len(a)>2 else .5; c=1 if len(ts)==1 else 2
    F=shots(ts,k); h,w=F[0].shape[:2]; R=(len(F)+c-1)//c; W=np.zeros((R*(h+4),c*(w+4),3),np.uint8)
    for i,f in enumerate(F): f=cv2.putText(f.copy(),f'{ts[i]:.3f}',(8,20),0,.55,(255,255,255),2); W[(i//c)*(h+4):(i//c)*(h+4)+h,(i%c)*(w+4):(i%c)*(w+4)+w]=f
    Image.fromarray(W).save(SP+'cpu.jpg',quality=88)
