"""The king of the wide shots: cuts his own robe with real sleeves out of the shared robe (same scan, same red, same ermine) and writes a rig in which head, legs, hands and forearms ARE the shared parts.
python scenes/s09/build_king.py  ->  assets/cut/s09/king/{gown,slU,slF,slU2,slF2}.png, rig.json"""
import json,os,numpy as np,cv2
cv2.setNumThreads(4)
FD='assets/cut/fool/motley/'; O='assets/cut/s09/king/'; os.makedirs(O,exist_ok=True)
rd=lambda p: cv2.imread(p,cv2.IMREAD_UNCHANGED)
robe=rd(FD+'robe.png'); cape=rd('assets/cut/s09/cape.png'); H,W=1950,1256
def line(P,y): P=np.array(P,float)*2; return np.interp(y,P[:,0],P[:,1])
yy=np.arange(H).astype(float)
L=line([(0,200),(18,190),(45,162),(70,134),(100,112),(130,104),(170,99),(330,100),(760,106),(800,108),(900,112),(975,116)],yy); R_=line([(0,372),(20,396),(45,416),(75,428),(110,430),(170,418),(230,398),(300,386),(330,384),(400,394),(540,434),(640,450),(760,468),(850,482),(975,500)],yy)
# the open front is closed: two panels of cloth moved together, row by row
a=line([(0,249),(690,249),(975,250)],yy); b=line([(0,250),(690,254),(780,264),(870,288),(940,314),(975,332)],yy); mid=line([(0,249),(690,250),(780,258),(975,276)],yy)
X=np.tile(np.arange(W,dtype=float),(H,1)); sx=np.where(X<mid[:,None],L[:,None]+(X-L[:,None])*((a-L)/(mid-L))[:,None],b[:,None]+(X-mid[:,None])*((R_-b)/(R_-mid))[:,None])
top=cv2.remap(robe,sx.astype('f4'),np.tile(yy[:,None],(1,W)).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(float)
# the hem comes from the cape (which is the robe's own cloth and ermine)
y0,y1=1330,1930; cy=np.interp(yy,[y0-120,y1],[2500-900,2494]); al=cape[...,3]>200; ex=np.array([(np.where(r)[0][[0,-1]] if r.any() else (0,1299)) for r in al],float); fit=lambda j: np.polyval(np.polyfit(np.arange(1500,2300),ex[1500:2300,j],2),cy); cl=fit(0)+34; cr=fit(1)-150
fl=np.interp(yy,[1300,1950],[0,34]); L2,R2=L-fl,R_+fl; cx=cl[:,None]+(X-L2[:,None])/(R2-L2)[:,None]*(cr-cl)[:,None]
hem=cv2.remap(cape,cx.astype('f4'),np.tile(cy[:,None],(1,W)).astype('f4'),cv2.INTER_LINEAR).astype(float)
k=np.clip((yy-1330)/150,0,1)[:,None,None]; g=top*(1-k)+hem*k; ed=np.minimum(X-L2[:,None],R2[:,None]-X); A=np.clip(ed+.5,0,1)*np.where(yy[:,None]>1450,hem[...,3]/255,1.); neck=np.clip((yy-14)/2,0,1)[:,None]; A=A*neck
sh=1-.55*np.clip(1-ed/46,0,1)**1.5; g[...,:3]*=sh[...,None]
def ink(im,pts,w,a=.5,c=(22,14,40)):
    q=np.array(pts,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; v=np.linspace(0,d[-1],40); f=lambda j:np.polyval(np.polyfit(d,q[:,j],min(3,len(q)-1)),v); pts=np.stack([f(0),f(1)],1)
    m=np.zeros(im.shape[:2],np.uint8); cv2.polylines(m,[np.array(pts,np.int32)],False,255,w,cv2.LINE_AA); m=cv2.GaussianBlur(m,(3,3),0)[...,None]/255*a; im[...,:3]=im[...,:3]*(1-m)+np.array(c)*m
# folds that show a belt, a lap and knees under the cloth
for P,w in (([(214,780),(330,838),(520,858),(700,838),(812,790)],9),([(300,850),(318,1010),(306,1210),(330,1420)],7),([(560,866),(600,1060),(588,1300),(620,1560)],7),([(720,846),(752,1010),(742,1180)],6),([(420,862),(452,980),(440,1100)],5)): ink(g,P,w)
out=np.dstack([np.clip(g[...,:3],0,255),A*255]).astype(np.uint8); cv2.imwrite(O+'gown.png',out)
def sleeve(name,w,h,half,src,fur=None,seed=1):
    """half(y): half width"""
    Y,XX=np.mgrid[0:h,0:w].astype(float); c=w/2; hw=np.array([half(v) for v in range(h)]); e=hw[:,None]-abs(XX-c); x0,y0_,x1,y1_=src; u=(XX-c)/np.maximum(hw[:,None],1)*.5+.5
    t=cv2.remap(robe,(x0+u*(x1-x0)).astype('f4'),(y0_+Y/h*(y1_-y0_)).astype('f4'),cv2.INTER_LINEAR).astype(float); A=np.clip(e+.5,0,1)*(hw[:,None]>12)*(hw[:,None]>12)
    if fur:
        f0,f1=fur; wav=14*np.sin(XX/w*9.+seed); q=(Y-f0-wav)/(f1-f0); f=cv2.remap(cape,(120+seed*330+u*430).astype('f4'),(2203+np.clip(q,0,1)*118).astype('f4'),cv2.INTER_LINEAR).astype(float); m=np.clip(q*(f1-f0),0,1)[...,None]; t[...,:3]=t[...,:3]*(1-m)+f[...,:3]*m; ln=np.exp(-((Y-f0-wav)/4.)**2)[...,None]*.75; t[...,:3]=t[...,:3]*(1-ln)+np.array((22,14,40))*ln; A=A*np.clip(f1+wav-Y,0,1)
    t[...,:3]*=(1-.5*np.clip(1-e/34,0,1)**1.4)[...,None]*np.where(XX<c,1.,.93)[...,None]
    return np.dstack([t[...,:3],A*255])
def cap(r0,r1,p,l,h):
    def f(y):
        if y<p: d=r0*r0-(y-p)**2; return d**.5 if d>0 else 0
        if y>p+l: d=r1*r1-(y-p-l)**2; return d**.5 if d>0 else 0
        return r0+(r1-r0)*(y-p)/l
    return f
def bell(r0,r1,p,l,h):
    def f(y):
        if y<p: d=r0*r0-(y-p)**2; return d**.5 if d>0 else 0
        v=min(1,(y-p)/l); return r0+(r1-r0)*v**1.3
    return f
for n,s1,s2,sd in (('',(230,470,470,980),(520,860,790,1240),0),('2',(520,420,740,900),(210,760,500,1160),1)):
    u=sleeve('u',270,550,cap(122,108,130,300,550),s1); [ink(u,P,6,.55) for P in ([(60,400),(130,430),(210,410)],[(80,470),(140,478),(200,460)],[(120,80),(134,200),(120,330)])]; cv2.imwrite(O+f'slU{n}.png',np.clip(u,0,255).astype(np.uint8))
    f=sleeve('f',400,460,bell(106,172,112,300,460),s2,(312,418),sd); [ink(f,P,6,.5) for P in ([(130,60),(190,120),(280,96)],[(150,170),(140,240),(120,300)],[(240,150),(262,230),(270,300)])]; cv2.imwrite(O+f'slF{n}.png',np.clip(f,0,255).astype(np.uint8))
# the shoes move by themselves: shin and foot of the shared legs, cut apart at the ankle
for d in 'LR':
    i=rd(FD+f'shin{d}.png'); Y,X=np.mgrid[0:i.shape[0],0:i.shape[1]]; f=i.copy(); f[...,3]=(f[...,3]*np.clip((Y-800)/6.,0,1)).astype(np.uint8); s_=i.copy(); s_[...,3]=(s_[...,3]*np.clip((872-Y)/6.,0,1)*np.where(Y>792,np.abs(X-143)<56,1)).astype(np.uint8); cv2.imwrite(O+f'foot{d}.png',f); cv2.imwrite(O+f'shin{d}.png',s_)
# the rig
r=json.load(open(FD+'rig.json',encoding='utf-8')); P=r['parts']; Q={}
for n in ('hips','torso','legR','shinR','legL','shinL','head','crest','earL','tasL','earR','tasR','eyes','brows','mouth','crown','foreLo','foreRo'):
    p=json.loads(json.dumps(P[n])); p.pop('grp',None); p.pop('zr',None); p['img']='../../fool/motley/'+p['img']
    if 'faces' in p: p['faces']={a:'../../fool/motley/'+b for a,b in p['faces'].items()}
    Q[n]=p
for s,at,n in (('L',(10,246),''),('R',(592,246),'2')):
    Q['slU'+s]=dict(img=f'slU{n}.png',pivot=[135.,130.],parent='torso',at=list(at),z=6.2,scale=1.); Q['slF'+s]=dict(img=f'slF{n}.png',pivot=[200.,112.],parent='slU'+s,at=[135.,430.],z=6.3,scale=1.); o=Q[f'fore{s}o']; o['parent']='slU'+s; o['at']=[135.,430.]; o['z']=6.1; o['scale']=1.06

for d,z in (('L',2.5),('R',.5)): Q['shin'+d]['img']=f'shin{d}.png'; Q['foot'+d]=dict(img=f'foot{d}.png',pivot=[146.,838.],parent='shin'+d,at=[146.,838.],z=z,scale=1.)
r['parts']=Q; r['hides']={}; json.dump(r,open(O+'rig.json','w'),indent=1); print('ok')
