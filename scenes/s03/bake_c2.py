"""Round c1r2: (1) the far arm in two clean pieces that join without a disc at the elbow: p_armF9, p_foreF9 and their light masks; (2) the light lies on his face in one soft sweep, without hard patches beside the nose (k_p_head9);
(3) the light falls on the cock's own face, not on the back of the crest (k_crest9)."""
import cv2,numpy as np
O='assets/cut/s03/'; rd=lambda n:cv2.imread(O+n+'.png',-1).astype(np.float32)/255; wr=lambda n,a:cv2.imwrite(O+n+'.png',(a.clip(0,1)*255).astype(np.uint8))
r=np.random.default_rng(9); INK=np.array([.13,.13,.12],np.float32)
def noise(sh,s): n=cv2.GaussianBlur(r.normal(size=sh).astype(np.float32),(0,0),s); return n/n.std()
def fold(c,al,pts,w,k=.8):      # one tapering pen stroke
    p=np.array(pts,float); T=np.linspace(0,1,60)[:,None]; q=(1-T)**2*p[0]+2*T*(1-T)*p[1]+T*T*p[2]; m=np.zeros(c.shape[:2],np.float32)
    for (x,y),t in zip(q,T[:,0]): m=np.maximum(m,np.clip(w*np.sin(np.pi*min(1,t*.9+.08))**.7+.6-np.hypot(X-x,Y-y),0,1))
    return c*(1-k*m[...,None])+INK*(k*m[...,None])
# ---- upper arm: a tapered sleeve from shoulder (265,82) to elbow (104,436), cloth from his own doublet
H,W=560,360; Y,X=np.mgrid[0:H,0:W].astype(np.float32); a=np.array([265.,82.]); b=np.array([104.,436.]); L=np.hypot(*(b-a)); u=(b-a)/L; v=np.array([-u[1],u[0]])
s=(X-a[0])*u[0]+(Y-a[1])*u[1]; q=(X-a[0])*v[0]+(Y-a[1])*v[1]; k=np.clip(s/L,0,1); R=60+13*k; d=np.hypot(s-k*L,q)-R+noise((H,W),7)*.7      # signed distance to the edge
t=rd('p_torso8')[...,:3]; tx=(np.clip(400+q,285,525)).astype(np.float32); ty=(np.clip(130+s*.86,95,520)).astype(np.float32); c=cv2.remap(t,tx,ty,cv2.INTER_CUBIC)
c=c*(1-.20*np.clip((q*-1)/70,0,1))[...,None]
for i,(s0,q0,q1,bend) in enumerate([(150,60,10,16),(290,-66,10,20),(322,-66,26,22),(352,-60,-8,16)]): c=fold(c,None,[a+u*s0+v*q0,a+u*(s0+bend)+v*(q0+q1)/2,a+u*(s0+4)+v*q1],2.6)
al=np.clip(.5-d,0,1); e=np.clip(1-np.abs(d+3.2)/3.4,0,1)[...,None]*.93; c=c*(1-e)+INK*e; wr('p_armF9',np.dstack([c,al]))
hat=.5+.5*np.sin((X+Y*.9)/4.2); m=np.clip(1.15-.9*np.clip((-q+10)/60,0,1)*(.55+.9*hat),0,1); wr('k_p_armF9',np.dstack([m,m,m,al]))
# ---- forearm: the same as before, but its round end at the elbow has no pen line, so that it melts into the upper arm
f=rd('p_foreF8'); h,w=f.shape[:2]; Y,X=np.mgrid[0:h,0:w].astype(np.float32); al=f[...,3]; cx,cy,R0=200.,72.,73.; d=R0-np.hypot(X-cx,Y-cy); cap=np.clip((96-Y)/18,0,1)*(al>.02); g=f[...,:3]@np.array([.11,.59,.3],np.float32); blue=f[...,0]-f[...,2]
line=((al>.5)&(Y<104)&(d<13)).astype(np.uint8); cloth=cv2.inpaint((f[...,:3]*255).astype(np.uint8),cv2.dilate(line,np.ones((3,3),np.uint8))|(al<.6).astype(np.uint8)*(Y<120).astype(np.uint8),9,cv2.INPAINT_TELEA).astype(np.float32)/255
c=f[...,:3]*(1-cap[...,None]*(d<14)[...,None])+cloth*(cap[...,None]*(d<14)[...,None]); al2=np.where(Y<72,np.clip(d-3.,0,1),al); wr('p_foreF9',np.dstack([c,al2]))
km=rd('k_p_foreF8'); km=cv2.resize(km,(w,h)) if km.shape[:2]!=(h,w) else km; km[...,3]=np.minimum(km[...,3],al2); wr('k_p_foreF9',km)
# ---- his face in the light
k=rd('k_p_head8'); m=k[...,0]/np.maximum(k[...,3],.05)*(k[...,3]>.02); H,W=m.shape; Y,X=np.mgrid[0:H,0:W].astype(np.float32); edge=640+30*np.sin(Y/210.)+18*np.sin((X*.8+Y)/9.)*np.clip((X-520)/120,0,1); n=np.clip((edge-X)/150,0,1); n=n*n*(3-2*n); n=np.maximum(n,.18+.12*m)      # one soft sweep from the front of the face to the hood, its rim hatched
wr('k_p_head9',np.dstack([n*k[...,3]]*3+[k[...,3]]))
k=rd('k_crest'); H,W=k.shape[:2]; Y,X=np.mgrid[0:H,0:W].astype(np.float32); n=np.clip((X-120+10*np.sin((X+Y)/5.))/190,.12,1); wr('k_crest9',np.dstack([n*k[...,3]]*3+[k[...,3]]))
