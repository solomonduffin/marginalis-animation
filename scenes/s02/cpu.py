"""A small CPU stand-in for kit.Stage, for checking timing and poses without the GPU queue. No waves, soft shadows, or post.
  python scenes/s02/cpu.py out.jpg 9.0,9.5,10 [cols] [cellwidth] [x0,y0,x1,y1 crop in 1080p px]      or  FROM:TO:FPS instead of a list"""
import os,sys,math,numpy as np,cv2
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); sys.path[:0]=[R,os.path.join(R,'scenes','s02')]; cv2.setNumThreads(4)
from PIL import Image; import skia; Image.MAX_IMAGE_PIXELS=None
class T:
    def __init__(s,a): s.p=[a]; s.size=(a.shape[1],a.shape[0])
    def lod(s,k):
        while len(s.p)<=k: a=s.p[-1]; s.p.append(cv2.resize(a,(max(1,a.shape[1]//2),max(1,a.shape[0]//2)),interpolation=cv2.INTER_AREA))
        return s.p[k]
class Post(dict): pass
class CStage:
    def __init__(s,k=1/3): s.k=k; s.W,s.H=int(1920*k),int(1080*k); s.c={}; s.cam=[0,0,0,1,0]; s.post=Post(); s.T=0
    def camera(s,x=0,y=0,z=0,zoom=1,rot=0): s.cam=[x,y,z,zoom,rot]
    def tex(s,i,key=None):
        if isinstance(i,T): return i
        q=os.path.normpath(i if isinstance(i,str) and os.path.isabs(i) else os.path.join(R,i))
        if q not in s.c: a=np.asarray(Image.open(q).convert('RGBA')).astype(np.float32)/255; a=a.copy(); a[...,:3]*=a[...,3:]; s.c[q]=T(a)
        return s.c[q]
    def cm(s,z): f=1600/max(60.,1600+z-s.cam[2]); g=f*(1600+z)/1600.; k=s.k*s.cam[3]; return np.array([[k*g,0,s.W/2-s.cam[0]*f*k],[0,k*g,s.H/2-s.cam[1]*f*k],[0,0,1.]])      # with the camera going in (round 7)
    def over(s,c,o=1): s.F[:]=c[...,:3]*o+s.F*(1-c[...,3:]*o)
    def sprite(s,img,x=0,y=0,scale=None,w=None,h=None,rot=0,anchor=(.5,.5),flip=False,z=0,sx=1,sy=1,**fx):
        t=s.tex(img); tw,th=t.size; q=scale if scale is not None else (w/tw if w else (h/th if h else 1.)); r=math.radians(rot); c,d=math.cos(r),math.sin(r); a=q*sx*(-1 if flip else 1); b=q*sy; ax,ay=anchor[0]*tw,anchor[1]*th; s.sprite_m(t,np.array([[c*a,-d*b,x-(c*a*ax-d*b*ay)],[d*a,c*b,y-(d*a*ax+c*b*ay)],[0,0,1.]]),z=z,**fx)
    def sprite_m(s,img,M,z=0,opacity=1.,tint=(1,1,1),flat=0.,flatcol=(0,0,0),shadow=0.,shadow_off=(5,9),sat=1.,bright=1.,crop=(0,0,1,1),**k):
        t=s.tex(img)
        if tuple(crop)!=(0,0,1,1): a=t.p[0].copy(); H_,W_=a.shape[:2]; m=np.zeros((H_,W_,1),np.float32); m[int(crop[1]*H_):max(1,int(crop[3]*H_)),int(crop[0]*W_):max(1,int(crop[2]*W_))]=1; t=T(a*m)
        A=s.cm(z)@M; tw,th=t.size; p=(A@np.array([[0,tw,0,tw],[0,0,th,th],[1,1,1,1.]]))[:2]; x0,x1,y0,y1=p[0].min(),p[0].max(),p[1].min(),p[1].max()
        if x1<0 or y1<0 or x0>s.W or y0>s.H: return
        sc=math.sqrt(abs(np.linalg.det(A[:2,:2]))); l=max(0,min(6,int(math.floor(math.log2(1/max(sc,1e-6))+.35)))) if sc<1 else 0; a=t.lod(l); B=A@np.diag([tw/a.shape[1],th/a.shape[0],1]); X0,X1,Y0,Y1=max(0,int(x0)-3),min(s.W,int(x1)+4),max(0,int(y0)-3),min(s.H,int(y1)+5); B=B.copy(); B[0,2]-=X0; B[1,2]-=Y0
        c=cv2.warpAffine(a,B[:2],(X1-X0,Y1-Y0),flags=cv2.INTER_LINEAR); al=c[...,3:]; rgb=c[...,:3]*np.array(tint,np.float32)*bright
        if flat: rgb=rgb*(1-flat)+np.array(flatcol,np.float32)*al*flat
        F=s.F[Y0:Y1,X0:X1]
        if shadow and shadow_off[1]>0 and al.size: q=np.pad(al[...,0],((3,0),(3,0)))[3-min(3,max(1,int(shadow_off[1]*s.k))):,3-min(3,max(1,int(shadow_off[0]*s.k))):][:al.shape[0],:al.shape[1]]; F*=1-.6*shadow*q[...,None]
        F[:]=rgb*opacity+F*(1-al*opacity)
    def mesh(s,img,pts,shade=None,z=0,opacity=1.,tint=(1,1,1),uv=None,**k):
        t=s.tex(img); C=s.cm(z); pts=np.asarray(pts,float); r,c=pts.shape[:2]; q=pts@C[:2,:2].T+C[:2,2]; tw,th=t.size
        if uv is None: uv=np.stack(np.meshgrid(np.linspace(0,1,c),np.linspace(0,1,r)),-1)
        g=np.stack([uv[...,0]*tw,uv[...,1]*th],-1)
        for j in range(r-1):
            for i in range(c-1):
                d=np.float32([q[j,i],q[j,i+1],q[j+1,i]]); o=np.float32([g[j,i],g[j,i+1],g[j+1,i]]); 
                if d[:,0].max()<0 or d[:,0].min()>s.W: continue
                M=np.eye(3); M[:2]=cv2.getAffineTransform(o,d); w=cv2.warpAffine(t.p[0],M[:2],(s.W,s.H),flags=cv2.INTER_LINEAR); m=np.zeros((s.H,s.W),np.uint8); cv2.fillConvexPoly(m,np.int32(np.round([q[j,i],q[j,i+1],q[j+1,i+1],q[j+1,i]])),1); s.over(w*m[...,None],opacity)
    def points(s,xy,size,color=(1,1,1,1),rot=0,img=None,z=0,**k):
        xy=np.asarray(xy,float).reshape(-1,2); n=len(xy); C=s.cm(z); q=xy@C[:2,:2].T+C[:2,2]; sz=np.asarray(size,float); sz=np.broadcast_to(sz.reshape(-1,1) if sz.ndim==1 else sz,(n,2))*s.k; col=np.broadcast_to(np.asarray(color,float),(n,4)); ro=np.broadcast_to(np.asarray(rot,float),(n,))
        for a,b,c,d in zip(q,sz,col,ro):
            if -200<a[0]<s.W+200 and -99<a[1]<s.H+99: m=np.zeros((s.H,s.W),np.float32); x0,x1=max(0,int(a[0]-max(b))),min(s.W,int(a[0]+max(b))+2); y0,y1=max(0,int(a[1]-max(b))),min(s.H,int(a[1]+max(b))+2)
            else: continue
            if x1<=x0 or y1<=y0: continue
            Y,X=np.mgrid[y0:y1,x0:x1]; r=math.radians(d); u=((X-a[0])*math.cos(r)+(Y-a[1])*math.sin(r))/max(b[0]/2,.6); v=(-(X-a[0])*math.sin(r)+(Y-a[1])*math.cos(r))/max(b[1]/2,.6); al=(np.exp(-(u*u+v*v)*4*.6)*c[3])[...,None].astype(np.float32); s.F[y0:y1,x0:x1]=s.F[y0:y1,x0:x1]*(1-al)+np.minimum(c[:3],1).astype(np.float32)*al
    def draw2d(s,fn,key=None,w=1920,h=1080,x=0,y=0,z=0,res=None,**fx):
        a=np.zeros((int(h),int(w),4),np.uint8); f=skia.Surface(a); c=f.getCanvas(); c.translate(w/2,h/2); fn(c); del c,f; a=a[...,[2,1,0,3]] if skia.kN32_ColorType==skia.kBGRA_8888_ColorType else a; s.sprite(T(a.astype(np.float32)/255),x,y,scale=1,z=z,**fx)
def frames(ts,k=1/3):
    import scene; S=CStage(k); scene.setup(S)
    for t in ts: S.F=np.zeros((S.H,S.W,3),np.float32); S.T=t; scene.draw(S,t); yield t,Image.fromarray((np.clip(S.F,0,1)*255).astype(np.uint8))
if __name__=='__main__':
    from PIL import ImageDraw
    a=sys.argv; ts=[float(q) for q in a[2].split(',')] if ':' not in a[2] else (lambda f,t,r:[f+i/r for i in range(int((t-f)*r+1e-6))])(*map(float,a[2].split(':'))); cols=int(a[3]) if len(a)>3 else 4; cw=int(a[4]) if len(a)>4 else 480; cr=tuple(map(int,a[5].split(','))) if len(a)>5 else None; k=max(1/3,cw/((cr[2]-cr[0]) if cr else 1920)) if cr or cw>640 else 1/3
    ims=[]
    for t,i in frames(ts,k):
        if cr: i=i.crop([int(q*k) for q in cr])
        i=i.resize((cw,int(i.height*cw/i.width)),3); ImageDraw.Draw(i).text((5,3),f'{t:.3f}',fill=(255,255,0)); ims.append(i)
    h=ims[0].height; S=Image.new('RGB',(cols*(cw+4),((len(ims)+cols-1)//cols)*(h+4)))
    for n,i in enumerate(ims): S.paste(i,((n%cols)*(cw+4),(n//cols)*(h+4)))
    S.save(a[1],quality=90); print(a[1],S.size)
