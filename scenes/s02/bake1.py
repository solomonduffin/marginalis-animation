"""far layers: sky, blue distance, castle hill, rocks, cliff"""
from bakelib import *
L='research/raw/landscapes/'; P='assets/plates/s02/'; SP=sys.argv[1]
# --- sky: Bles' great painted cloud sky, recoloured to Lathem's ultramarine-to-white
a=src(L+'bles_john_baptist_cleveland.jpg',(2050,30,8950,1130),.5); ref=np.concatenate([src(L+'lathem_christopher_river.jpg',(1250,700,2000,1330)).reshape(-1,4),src(L+'lathem_martin_castle.jpg',(3000,760,3850,1200)).reshape(-1,4)])[:,:3]
l=a[...,:3]@np.array([.299,.587,.114],np.float32); rl=ref@np.array([.299,.587,.114],np.float32); o=np.argsort(rl); q=np.array([ref[o[int(k*(len(o)-1))-200 if k>.01 else 0:][:400]].mean(0) for k in np.linspace(0,.999,64)],np.float32); q=cv2.GaussianBlur(q[:,None],(1,9),0)[:,0]
pc=np.interp(l,np.quantile(l,np.linspace(0,1,64)),np.linspace(0,1,64)); y=np.linspace(0,1,a.shape[0])[:,None]; pc=np.clip(pc*.62+.42*y**1.1-.02,0,1); c=np.stack([np.interp(pc,np.linspace(0,1,64),q[:,i]) for i in range(3)],-1)
det=l-cv2.GaussianBlur(l,(0,0),6); c=c+det[...,None]*.55; w=np.clip((y-.55)/.45,0,1)[...,None]**1.3; c=grade(np.dstack([c,l]),(.90,.97,1.10),1.12)[...,:3]; c=c*(1-w*.75)+np.array([236,238,232])*w*.75; save(P+'sky.png',np.dstack([c,np.full(l.shape,255,np.float32)]))
# --- blue distance: Lathem panoramas joined at the horizon
def far(f,x0,x1,hy,k=1.,flip=False,up=330,dn=900):
    return src(f,(x0,hy-int(up*k),x1,hy+int(dn*k)),1/k,flip)[:up+dn-2]
F=[far(P+'christ_p.jpg',1130,2060,1330),far(L+'lathem_martin_castle.jpg',2950,3890,1230,1.),far(L+'lathem_patmos.jpg',780,1880,1290),far(L+'lathem_george_castle.jpg',3440,4030,1750,1.0,up=330),far(P+'christ_p.jpg',1130,2060,1330,flip=True),far(L+'lathem_patmos.jpg',780,1500,1290,flip=True)]
S=F[0]
for b in F[1:]: S=seam(S,blendto(S,b,150),150)
m=np.repeat(ramp(S.shape[0],150,310)[:,None],S.shape[1],1); save(P+'far.png',S,m,.95)
look(SP+'/k1.jpg',P+'sky.png',P+'far.png')
