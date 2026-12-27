"""s22, version 3 repaired: the hare painted again in the brushwork of this page. The drawings are bent in bake_hare.py; here the contour is made one clean line, the fur is laid on in
strokes as broad and long as those of the bay horse, with a dark contour and a few touches of pale gold. The gallop has new drawings: no upright one any more.
-> assets/cut/s22/hare4/<pose>.png, 780 x 636, running LEFT; the middle of the body is (355,395)"""
import sys,os,cv2,numpy as np,skia
sys.path.insert(0,'scenes/s22'); import bake_hare as B
cv2.setNumThreads(4); f32=np.float32; G=lambda q,s: cv2.GaussianBlur(np.asarray(q,f32),(0,0),s); OUT='assets/cut/s22/hare4/'; os.makedirs(OUT,exist_ok=True)
#        rump   A   A2    B   B2    F   F2    E   E2  head ears rot
POSES=dict(
 look =(-6,  30, 10,  50, 10,  30, 20,  20, 20,   0,  0,-24,True),
 leap =(-10, 34, 10,  52, 10,  34, 60,  14, 62,   2,-44,-20),
 reach=(4,   38, 12,  62, 10,  -8,  0, -14, -4,   4,-50, -6),
 land =(-2,  48, 20,  70, 25,  52,-14,  30,-10,   0,-42, 11),
 gath =(-40,-48,-14, -36,-20,  96, 24,  74, 26,  -4,-54,  5),
 push =(-12, 20,  2,  30,  0,  52, 56,  30, 66,   4,-56,-10))
EYE=dict(look=(208,187),leap=(143,176),reach=(115,212),land=(92,257),gath=(97,236),push=(123,203))      # in the picture minus (60,90)
def body(d):
    """one clean silhouette and the light and dark of the drawing"""
    s=d[::1,::-1]; s=cv2.resize(s,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA); al=s[...,3]/255; c=s[...,:3]/np.maximum(al,.02)[...,None]
    m=(al>.35).astype(np.uint8); e=lambda k: cv2.getStructuringElement(2,(k,k)); big=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_OPEN,e(45)),cv2.MORPH_CLOSE,e(75)); m=np.maximum(m,big*(cv2.dilate(m,e(23)))); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,e(9))
    n,lb,st,_=cv2.connectedComponentsWithStats(m); m=(lb==1+np.argmax(st[1:,4])).astype(f32); g=G(m,3.2); a=np.clip((g-.42)/.16,0,1)
    w=(al>.6).astype(f32); cf=np.stack([G(c[...,i]*w,5)/np.maximum(G(w,5),1e-3) for i in range(3)],-1); far=np.stack([G(c[...,i]*w,16)/np.maximum(G(w,16),1e-4) for i in range(3)],-1); k=np.clip(G(w,5)*1.6,0,1)[...,None]; return a,cf*k+far*(1-k),c,w
def paint(p,seed,eye):
    d=B.pose(*p); a,cf,c,w=body(d); H,W=a.shape; R=np.random.RandomState(seed)
    v=cf.mean(2)/255; v=np.clip((v-.10)/.60,0,1); lo,mi,hi=[np.array(q,f32) for q in((24,36,56),(58,92,134),(160,196,220))]; u=v[...,None]; base=np.where(u<.5,lo+(mi-lo)*u*2,mi+(hi-mi)*(u*2-1))
    dt=cv2.distanceTransform((a>.5).astype(np.uint8),2,5); base*=(.80+.20*np.clip(dt/14,0,1))[...,None]       # rounder: darker towards the contour
    sk=G((c.mean(2)<64)*w,1.2)       # eye, nose and ear shadows keep their own drawing
    img=skia.Surface(W*2,H*2); cv=img.getCanvas(); cv.scale(2,2); pt=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap)
    dg=G(np.minimum(dt,30),7); gy,gx=np.gradient(dg)      # fur runs along the contour
    ys,xs=np.where(a>.6); N=1500
    for i in range(N):
        j=R.randint(len(ys)); x,y=float(xs[j]),float(ys[j]); q=(gx[int(y),int(x)],gy[int(y),int(x)]); n=np.hypot(*q); t=(-q[1]/n,q[0]/n) if n>.05 else (1.,.1); t=t if t[0]>0 else (-t[0],-t[1]); L=R.uniform(15,30)*min(1,.45+dt[int(y),int(x)]/22); wd=R.uniform(3.4,5.6)
        b=base[int(y),int(x)]; k=R.choice([.66,.8,1.28,1.5],p=[.24,.28,.30,.18]); col=np.clip(b*k+(np.array([18,28,32]) if k>1.4 else 0),0,235); pt.setColor(skia.Color(int(col[2]),int(col[1]),int(col[0]),int(R.uniform(120,190)))); pt.setStrokeWidth(wd*(.8 if k>1.2 else 1.)); s=skia.Path(); s.moveTo(x-t[0]*L/2,y-t[1]*L/2+1.5); s.quadTo(x,y-1.5,x+t[0]*L/2,y+t[1]*L/2+1.5); cv.drawPath(s,pt)
    s=img.toarray(colorType=skia.kBGRA_8888_ColorType).astype(f32); s=cv2.resize(s,(W,H),interpolation=cv2.INTER_AREA); sa=s[...,3:]/255; rgb=base*(1-sa)+s[...,:3]*(1. if s[...,:3].max()>0 else 1)*sa
    det=np.clip(G(c,.8)-G(cf,3),-70,60)*np.clip(G(w,2)*1.4-.4,0,1)[...,None]; rgb=rgb+det*.40; rgb=rgb*(1-.72*np.clip(sk*1.1,0,1)[...,None])+np.array([24,28,38],f32)*.72*np.clip(sk*1.1,0,1)[...,None]
    line=np.clip(1-dt/3.4,0,1)[...,None]; rgb=rgb*(1-line*.62)+np.array([26,38,58],f32)*line*.62
    im=np.dstack([np.clip(rgb,0,255),a*255]).astype(np.uint8); rgb=im[...,:3].copy(); q=lambda x,y,k=16:(int((eye[0]+60+x)*k),int((eye[1]+90+y)*k))
    cv2.ellipse(rgb,q(0,0),(12*16,9*16),0,0,360,(120,160,186),-1,cv2.LINE_AA,4); cv2.ellipse(rgb,q(0,.5),(9*16,7*16),0,0,360,(14,16,24),-1,cv2.LINE_AA,4); cv2.circle(rgb,q(-2,-2),int(2.4*16),(225,235,240),-1,cv2.LINE_AA,4); im[...,:3]=rgb; return im
if __name__=='__main__':
    T=[]
    for i,(n,p) in enumerate(POSES.items()):
        im=paint(p,i,EYE[n])
        if n=='look': im[...,3]=(im[...,3]*np.clip((415-np.arange(im.shape[0]))/30.,0,1)[:,None]).astype(np.uint8)      # it sits in the grass: no hind legs
        cv2.imwrite(OUT+n+'.png',im); q=im.astype(float); q=(q[...,:3]*q[...,3:]/255+np.array([84,140,62])*(1-q[...,3:]/255)).astype(np.uint8)[90:590,60:720].copy(); cv2.putText(q,n,(8,30),0,1,(255,255,255),2); T.append(q)
    cv2.imwrite('out/_s22r/gallop.jpg',np.vstack([np.hstack(T[:3]),np.hstack(T[3:])]))
