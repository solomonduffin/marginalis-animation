"""s32: the breast of the many-headed one gets back what the painter gave it (vishvarupa_mia): the hair that flows from the neck over the shoulders, in lighter blue and a little gold, along the painter's own strokes; the small faces and the moon that live in it; the bow, whole, with its string.
Run after bake_form.py.  hair2d.png hair3d.png: the starry breast with strands.  deco.png: faces, moon and bow (same box as the hair), a layer of its own, because it goes away in the fall."""
import cv2,numpy as np,json,skia,math,sys
cv2.setNumThreads(4); O='assets/cut/s32/form/'; P=json.load(open('assets/cut/s12/form/form.json'))['parts']; x0,y0,x1,y1=P['hair']['box']; K=.8
im=cv2.imread('research/raw/asia/vishvarupa_mia.jpg')[y0:y1,x0:x1]; im=cv2.resize(im,None,fx=K,fy=K,interpolation=cv2.INTER_AREA); H,W=im.shape[:2]; f=im.astype(np.float32)
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); brown=((hsv[...,0]>5)&(hsv[...,0]<18)&(hsv[...,1]>85)&(hsv[...,2]>60)&(hsv[...,2]<165)).astype(np.uint8); brown=cv2.erode(cv2.morphologyEx(cv2.morphologyEx(brown,cv2.MORPH_CLOSE,np.ones((9,9))),cv2.MORPH_OPEN,np.ones((21,21))),np.ones((9,9))).astype(np.float32)
g=cv2.GaussianBlur(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32),(0,0),1.2); gx,gy=cv2.Sobel(g,cv2.CV_32F,1,0),cv2.Sobel(g,cv2.CV_32F,0,1); J=[cv2.GaussianBlur(q*brown,(0,0),16)+.02*cv2.GaussianBlur(q*brown,(0,0),70) for q in(gx*gx,gx*gy,gy*gy)]; th=.5*np.arctan2(2*J[1],J[0]-J[2])+math.pi/2; vx,vy=np.cos(th),np.sin(th)          # along the strokes
a2=cv2.imread(O+'hair2.png',-1)[...,3]; ok=a2>128; occ=np.zeros((H,W),np.uint8); r=np.random.default_rng(4); L=[]
for _ in range(9000):
    x,y=r.uniform(0,W),r.uniform(0,H)
    if not ok[int(y),int(x)] or occ[int(y),int(x)]: continue
    Q=[]
    for sg in(1,-1):
        q=[]; X,Y=x,y; d=None
        for i in range(int(r.uniform(30,110))):
            xi,yi=int(X),int(Y)
            if not(0<=xi<W and 0<=yi<H) or not ok[yi,xi] or occ[yi,xi]: break
            v=np.array([vx[yi,xi],vy[yi,xi]]); v=v if (d is None and v[1]*sg>0) or (d is not None and v@d>0) else -v
            if d is not None and v@d<.8: break
            d=v; q.append((X,Y)); X,Y=X+v[0]*4,Y+v[1]*4
        Q=q[::-1]+Q if sg==-1 else q
    if len(Q)<16: continue
    L.append(np.array(Q)); cv2.polylines(occ,[np.array(Q).round().astype(np.int32)],False,1,int(r.choice([19,25,31])))
print(len(L),'strands'); sf=skia.Surface(W,H); c=sf.getCanvas(); c.clear(0)
for i,Q in enumerate(L):
    gold=FL=r.random()<.24; n=len(Q); w=r.uniform(3.6,6.) if not gold else r.uniform(3.,4.6); col=(.80,.60,.27) if gold else tuple(np.array((.27,.42,.80))*r.uniform(.72,1.12)); T=np.gradient(Q,axis=0); T/=np.maximum(np.hypot(*T.T),1e-6)[:,None]; N=np.stack([-T[:,1],T[:,0]],1); u=np.linspace(0,1,n); ww=(w*.5*np.sin(np.pi*np.clip(u,.02,.98))**.6*(1+.25*np.sin(u*9+i)))[:,None]; A,B=Q+N*ww,Q-N*ww; p=skia.Path(); p.moveTo(*map(float,A[0])); [p.lineTo(*map(float,z)) for z in[*A[1:],*B[::-1]]]; p.close(); c.drawPath(p,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*map(float,col),.78 if gold else .85)))
S=np.asarray(sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).astype(np.float32); A=S[...,3:]/255; rgb=S[...,2::-1]
d=cv2.distanceTransform((cv2.morphologyEx(ok.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((61,61)))),cv2.DIST_L2,5); side=np.clip(d/170.,.0,1)**.7; wear=np.clip(cv2.resize(r.normal(0,1,(H//5+1,W//5+1)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*.22+.95,.5,1)
for n in('hair2','hair3'):
    h=cv2.imread(O+n+'.png',-1).astype(np.float32); k=A*(.30+.70*side*wear)[...,None]; h[...,:3]=h[...,:3]*(.80+.26*side)[...,None]*(1-k)+rgb*k; cv2.imwrite(O+n+'d.png',np.clip(h,0,255).astype(np.uint8))
# ------------------------------------------------ faces, moon, bow.  Boxes in the half-size picture of the breast, origin (1900,2100) of the scan
D=np.zeros((H,W,4),np.float32); q=lambda x,y:((1900+2*x-x0)*K,(2100+2*y-y0)*K)
for bx in((320,318,388,406),(466,326,530,444),(730,350,804,456),(538,450,576,560),(606,505,672,648),(682,498,738,582),(616,686,674,786)):
    (ax,ay),(bx_,by)=q(bx[0]-6,bx[1]-6),q(bx[2]+6,bx[3]+6); ax,ay,bx_,by=map(int,(ax,ay,bx_,by)); z=im[ay:by,ax:bx_]; m=np.full(z.shape[:2],cv2.GC_PR_FGD,np.uint8); m[:7]=m[-7:]=0; m[:,:7]=m[:,-7:]=0; zh=hsv[ay:by,ax:bx_]; br=(zh[...,0]>4)&(zh[...,0]<19)&(zh[...,1]>70)&(zh[...,1]<195)&(zh[...,2]<165)&(zh[...,2]>70); m[br]=cv2.GC_PR_BGD; m[:7]=m[-7:]=0; m[:,:7]=m[:,-7:]=0
    cv2.setRNGSeed(3); cv2.grabCut(z,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK); m=((m==1)|(m==3)).astype(np.uint8)
    if bx[0]==730: m[:]=0; cv2.fillPoly(m,[np.array([(q(*v)[0]-ax,q(*v)[1]-ay) for v in((752,361),(768,355),(784,374),(792,398),(801,408),(802,428),(796,440),(790,454),(750,445),(745,427),(735,419),(745,400),(748,380))]).round().astype(np.int32)],1)          # her dark hair, by hand
    m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9))),cv2.MORPH_OPEN,np.ones((5,5))); nl,lab,st,_=cv2.connectedComponentsWithStats(m); m=(lab==1+np.argmax(st[1:,4])).astype(np.uint8); cn,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); m=cv2.drawContours(np.zeros_like(m),cn,-1,1,-1); m=cv2.erode(m,np.ones((3,3))); al=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.); D[ay:by,ax:bx_,:3]=np.where(al[...,None]>0,z,D[ay:by,ax:bx_,:3]); D[ay:by,ax:bx_,3]=np.maximum(D[ay:by,ax:bx_,3],al*255)
D[...,:3]=np.clip(D[...,:3]*np.array((1.,.95,.92)),0,255)
def crv(P,n=24):
    P=np.array([q(*p) for p in P]); P=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for i in range(1,len(P)-2):
        a,b,c_,d_=P[i-1:i+3]; o+=[.5*((2*b)+(c_-a)*u+(2*a-5*b+4*c_-d_)*u*u+(3*b-a-3*c_+d_)*u**3) for u in np.linspace(0,1,n,endpoint=False)]
    return np.array(o+[P[-2]])
sf=skia.Surface(W,H); c=sf.getCanvas(); c.clear(0); B=crv([(1106,150),(1112,182),(1098,216),(1060,234),(1008,240),(962,262),(934,306),(916,352),(893,420),(872,486),(872,540),(890,582),(918,606),(944,604)]); u=np.linspace(0,1,len(B)); w=np.interp(u,[0,.04,.3,.5,.7,.96,1],[1.5,6,12,14,12,6,1.5])
line=lambda P,col,w_:(lambda p:(p.moveTo(*map(float,P[0])),[p.lineTo(*map(float,z)) for z in P[1:]],c.drawPath(p,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w_,StrokeCap=skia.Paint.kRound_Cap,Color4f=skia.Color4f(*col)))))(skia.Path())
line(np.array([B[3],B[-4]]),(.10,.07,.10,1),5.); line(np.array([B[3],B[-4]]),(.93,.86,.66,1),2.6)
for e,col in((3.2,(.16,.05,.06,1)),(0,(.74,.17,.13,1))): [c.drawCircle(float(x),float(y),float(v/2+e),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*col))) for (x,y),v in zip(np.concatenate([B[:-1]+(B[1:]-B[:-1])*s for s in(0,.33,.66)]),np.tile(w[:-1],3))]
T=np.gradient(B,axis=0); T/=np.hypot(*T.T)[:,None]; line((B+np.stack([-T[:,1],T[:,0]],1)*(w*.18)[:,None])[8:-8],(.92,.45,.30,.8),2.2)
for i in(70,96,196,222): z=B[i]; n=np.array([-T[i,1],T[i,0]]); line(np.array([z-n*w[i]*.5,z+n*w[i]*.5]),(.90,.70,.30,1),5.)
b=np.asarray(sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).astype(np.float32); a=b[...,3:]/255
# the hand holds it: the bow goes behind the fingers
hx,hy=map(int,q(906,366)); hand=((hsv[...,0]>10)&(hsv[...,0]<25)&(f[...,2]>165)).astype(np.uint8); mk=np.zeros((H,W),np.uint8); cv2.circle(mk,(hx,hy),90,1,-1); hand=cv2.morphologyEx(cv2.morphologyEx(hand&mk,cv2.MORPH_CLOSE,np.ones((9,9))),cv2.MORPH_OPEN,np.ones((5,5))); a=a*(1-cv2.GaussianBlur(hand.astype(np.float32),(0,0),1.))[...,None]
o=np.concatenate([D[...,:3]*(1-a)+b[...,2::-1]*a,np.maximum(D[...,3:],a*255)],-1); cv2.imwrite(O+'deco.png',np.clip(o,0,255).astype(np.uint8))
if len(sys.argv)>1:
    h=cv2.imread(O+'hair2d.png',-1).astype(np.float32); bg=np.full((H,W,3),(100,80,60),np.float32); by=cv2.resize(cv2.imread(O+'body2.png',-1).astype(np.float32),None,fx=1.6,fy=1.6); M=np.float32([[1,0,(P['body']['box'][0]-x0)*K],[0,1,(P['body']['box'][1]-y0)*K]]); by=cv2.warpAffine(by,M,(W,H))
    for l in(by,h,o): bg=bg*(1-l[...,3:]/255)+l[...,:3]*l[...,3:]/255
    cv2.imwrite(sys.argv[1]+'/deco.jpg',bg.astype(np.uint8)); cv2.imwrite(sys.argv[1]+'/deco_s.jpg',cv2.resize(bg,None,fx=.36,fy=.36,interpolation=cv2.INTER_AREA))
