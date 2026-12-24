import sys; sys.path[:0]=['scenes/s15','.']
import geo,act,numpy as np
from PIL import Image,ImageDraw
P=sys.argv[1]; n=int(sys.argv[2]); t=n/24
CF=geo.camF(t); X=geo.ap(geo.body(geo.told(t)),geo.paper(t)); q=geo.pxc(X,CF); Z=3.2; x0,y0=880,60
im=Image.open(f'out/frames3d/s15_ink/{n:05d}.jpg').convert('RGB').crop((x0,y0,x0+480,y0+440)).resize((int(480*Z),int(440*Z)),3); d=ImageDraw.Draw(im); f=lambda p:((p[0]+960-x0)*Z,(p[1]+540-y0)*Z)
for i in range(6,15):
    d.line([f(q[i,j]) for j in range(7,28)],fill=[(255,0,0),(255,255,0),(0,255,255),(255,0,255)][i%4],width=2); d.text(f(q[i,9]),str(i),fill='white'); d.text(f(q[i,25]),str(i),fill='white')
for j in range(7,28): d.text(f(q[10,j]),str(j),fill='white')
im.save(P)
for tt in (14.25,14.875,14.958,15.,15.25): a=act.fool(tt); print(tt,{k:(round(a[k],2) if not isinstance(a[k],np.ndarray) else 0) for k in ('x','y','h','rot','depth')},a['pose'].get('root'))
for w,M,K in geo.place(geo.told(t),geo.tpeople(t),geo.paper(t),CF[0]):
    if M is not None:
        p=geo.pxc(M[:3,3],CF); 
        if abs(p[0]-150)<230 and p[1]<-60: print(w.get('name',w['tex']),[round(float(v),1) for v in p],w['h'],round(float(np.linalg.norm(M[:3,2])),2))
