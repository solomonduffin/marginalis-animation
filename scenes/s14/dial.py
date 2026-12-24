"""The floor of the tower without its numerals and letters: they are painted out, and suns, stars and dots stand in their cells. Also the tuft of grass and the hole at the tower's foot.
python scenes/s14/dial.py  -> assets/cut/s14/tower_dial.png, tuft.png, hole.png"""
import cv2,numpy as np,math
t=cv2.imread('assets/cut/s09/tower.png',-1); H=440; b=t[:H,:,:3].copy(); g=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY).astype('f4'); med=cv2.medianBlur(b,31); mg=cv2.cvtColor(med,cv2.COLOR_BGR2GRAY).astype('f4')
yy,xx=np.mgrid[:H,:t.shape[1]].astype('f4'); r=np.hypot((xx-567)/503,(yy-273)/145); ok=(r>.36)&(r<1.0)
for poly in([(425,440),(432,378),(700,396),(760,420),(760,440)],[(0,440),(0,200),(62,275),(120,305),(150,350),(215,375),(215,440)],[(935,440),(950,378),(1000,355),(1035,322),(1134,270),(1134,440)]): m=np.zeros(ok.shape,'u1'); cv2.fillPoly(m,[np.array(poly)],1); ok&=m==0
dk=((mg-g)>20)&ok; n,L,st,ce=cv2.connectedComponentsWithStats(dk.astype('u1'),connectivity=8); K=np.zeros(ok.shape,'u1')
for i in range(1,n):
    x,y,w,h,a=st[i]
    if a<4 or w>44 or h>24: continue
    q=np.argwhere(L==i).astype(float); 
    if len(q)>10:
        ev=np.linalg.eigvalsh(np.cov(q.T)); 
        if ev[0]<.45 and max(w,h)>13: continue          # a piece of a drawn line stays
    K[L==i]=1
D=cv2.dilate(K,np.ones((3,3),'u1'),iterations=1)&ok.astype('u1'); out=cv2.inpaint(b,cv2.dilate(D,np.ones((3,3),'u1')),4,cv2.INPAINT_TELEA)
G=cv2.dilate(K,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,7))); n,L2,st,ce=cv2.connectedComponentsWithStats(G); S=8; big=np.zeros((H*S,t.shape[1]*S),'u1'); c=0
for i in range(1,n):
    a=int(K[L2==i].sum())
    if a<14: continue
    x,y=ce[i]; k=.30; R=min(8.5,3.2+a**.5*.42); th=math.atan2((y-273)/145,(x-567)/503); band=float(np.hypot((x-567)/503,(y-273)/145)); kind=0 if band>.86 else 1 if band>.74 else [2,3,2,4][int((band-.36)/.095)%4]; P=lambda rr,an:(int((x+rr*math.cos(an))*S),int((y+rr*math.sin(an)*(.30+.14*abs(math.sin(th))))*S)); c+=1
    if kind==0:          # a small sun
        cv2.fillPoly(big,[np.array([P(R*(1.45 if j%2==0 else .72),th+j*math.pi/8) for j in range(16)])],230)
    elif kind==1: cv2.fillPoly(big,[np.array([P(R*(1.25 if j%2==0 else .38),th+j*math.pi/4) for j in range(8)])],215)          # a star
    elif kind==2: cv2.fillPoly(big,[np.array([P(R*.5,j*.4) for j in range(16)])],215)          # a dot
    elif kind==3: cv2.polylines(big,[np.array([P(R*.72,j*.4) for j in range(16)])],True,215,int(1.3*S))          # a ring
    else: cv2.line(big,P(R*.85,th),P(-R*.85,th),215,int(1.5*S))          # a tick
a=(cv2.resize(big,(t.shape[1],H),interpolation=cv2.INTER_AREA).astype('f4')/255*.86)[...,None]*ok[...,None]; out=out*(1-a)+np.array((34,38,58.))*a
t[:H,:,:3]=np.where((ok&(t[:H,:,3]>0))[...,None],out,t[:H,:,:3]).clip(0,255).astype('u1'); cv2.imwrite('assets/cut/s14/tower_dial.png',t); print(c,'marks')
# a tuft of the same turf, its edge torn on all sides
u=cv2.imread('assets/cut/s14/turf.png',-1); q=u[:150,900:1240].astype('f4'); h,w=q.shape[:2]; rg=np.random.default_rng(4); low=cv2.GaussianBlur(cv2.resize(rg.random((1,60)).astype('f4'),(w,1),interpolation=cv2.INTER_LINEAR),(0,0),2); x_=np.linspace(-1,1,w); end=h*(.70*np.sqrt(np.clip(1-np.abs(x_)**3,0,1))*(.62+.55*low[0])); yy=np.arange(h)[:,None]; q[...,3]*=np.clip((end[None]-yy)/3,0,1)*np.clip((1-np.abs(x_))*w/2/10,0,1)[None]; cv2.imwrite('assets/cut/s14/tuft.png',q.clip(0,255).astype('u1'))
# bare earth with a ragged rim, where the tower stood
f=cv2.imread('assets/plates/s02/furrow_tip.png',-1); e=np.concatenate([f[:,:88],f[:,:88][:,::-1]],1)[:, :]; e=cv2.resize(np.concatenate([e[:,88:],e[:,:88]],1),(360,110)).astype('f4'); h,w=e.shape[:2]; yy,xx=np.mgrid[:h,:w].astype('f4'); an=np.arctan2((yy-h/2)/h,(xx-w/2)/w); rr=np.hypot((xx-w/2)/(w/2),(yy-h/2)/(h/2)); lim=.90+.05*np.sin(an*9+1)+.04*np.sin(an*17+2)+.03*np.sin(an*31); al=np.clip((lim-rr)*28,0,1); dark=np.clip((rr-.25)/.55,.28,1)[...,None]; e[...,:3]=np.where(e[...,3:]>40,e[...,:3],np.array((40,70,105.)))*dark; e[...,3]=al*255; cv2.imwrite('assets/cut/s14/hole.png',e.clip(0,255).astype('u1'))
