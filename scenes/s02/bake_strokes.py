"""fourteen real brush strokes between the bare drawing (easel_0) and the finished picture (easel_4). Writes assets/cut/s02/strokes/*.png and strokes.json (easel pixels)."""
from bakelib import *; import json
K='assets/cut/s02/'; D=K+'strokes/'; os.makedirs(D,exist_ok=True); A=src(K+'easel_0.png'); B=src(K+'easel_4.png'); H,W=A.shape[:2]; PAD=180
q=np.float32([[PAD+486,192],[PAD+1004,188],[PAD+470,1292],[PAD-30,1054]]); pw,ph=900,1130; M=cv2.getPerspectiveTransform(np.float32([[0,0],[pw,0],[pw,ph],[0,ph]]),q); mk=poly(A.shape,q,1.2); r=np.random.RandomState(3); L=[]
def pt(u,v): p=M@np.array([u*pw,v*ph,1.]); return [float(p[0]/p[2]),float(p[1]/p[2])]
V=[.30,.33,.43,.45,.55,.57,.67,.69,.79,.81,.90,.92,1.0,1.02]
for i,v in enumerate(V):
    left=i%2==0; u0,u1=(.0,.56) if left else (.46,1.); c=np.zeros((ph,pw),np.float32); Y,X=np.mgrid[0:ph,0:pw].astype(np.float32); n=cv2.resize(r.normal(0,1,(46,12)).astype(np.float32),(pw,ph),interpolation=cv2.INTER_CUBIC); e=cv2.resize(r.normal(0,1,(190,3)).astype(np.float32),(pw,ph),interpolation=cv2.INTER_LINEAR); vc=v*ph+18*np.sin(X/140.+i); top=np.clip((.088*ph-np.abs(Y-vc)+n*9)/7,0,1); x0,x1=u0*pw,u1*pw; ends=np.clip((X-x0+(-60 if left else e*26))/10,0,1)*np.clip((x1-X+(e*26 if left else 60))/10,0,1); c=top*ends
    m=cv2.warpPerspective(c,M,(W,H),flags=cv2.INTER_AREA)*mk; ys,xs=np.where(m>.02); a,b,x,y=xs.min(),xs.max()+1,ys.min(),ys.max()+1; save(f'{D}{i}.png',B[x:y,a:b],m[x:y,a:b]); w=m[x:y,a:b,None]; col=(B[x:y,a:b,:3]*w).sum((0,1))/w.sum(); col=np.clip((col-col.mean())*1.7+col.mean()*.95,0,255); vv=min(v,.95); s,t=pt(u0+.05,vv),pt(u1-.05,vv); L.append(dict(x=int(a),y=int(x),w=int(b-a),h=int(y-x),p0=s,p1=t,col=[int(k) for k in col]))
json.dump(L,open(D+'strokes.json','w'))
