"""the Fool seen from behind (assets/cut/s12/fool_back) and the oni who looks straight at us. Made of their own painted pixels; the shared rigs are only read.
robe: the clean left panel of the robe, laid out twice from a middle fold, closed, with its ermine; hood: the tan and the blue cloth of his own hood and coat, no face; torso: the buttons go."""
import cv2,numpy as np,json,os,shutil
cv2.setNumThreads(4)
R='assets/cut/fool/motley/'; O='assets/cut/s12/fool_back/'; os.makedirs(O,exist_ok=True)
rd=lambda n:cv2.imread(R+n+'.png',-1).astype(np.float32)
sm=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
def finish(rgb,inside,rim=9,line=7,ink=(28,22,38),paper=(176,205,226)):
    """inside: float mask of the cloth. A drawn contour and the same vellum edge as his other parts"""
    m=(inside>.5).astype(np.uint8); d=cv2.distanceTransform(m,cv2.DIST_L2,5); o=cv2.distanceTransform(1-m,cv2.DIST_L2,5)
    n=cv2.resize(np.random.default_rng(3).random((40,30)).astype(np.float32),(m.shape[1],m.shape[0]),interpolation=cv2.INTER_CUBIC)
    k=np.clip((line*(.65+.8*n)-d)/2.5,0,1)[...,None]*.86; rgb=rgb*(1-k)+np.array(ink,np.float32)*k
    e=(o>0)[...,None]; rgb=np.where(e,np.array(paper,np.float32)*(.93+.12*n[...,None]),rgb); a=np.clip(rim*(.8+.4*n)-o,0,1)*255
    return np.dstack([np.clip(rgb,0,255),a]).astype(np.uint8)
# ---------------------------------------------------------------- the robe, closed
r=rd('robe'); H,W=2568,1256; C=587.; y,x=np.mgrid[0:H,0:W].astype(np.float32)
bow=70*(1-np.clip(np.abs(x-C)/430,0,1)**2)*sm(900,2300,y); ys=y-bow                         # the hem hangs lowest in the middle, like a train
hw=np.interp(ys,[30,70,130,240,420,1000,1700,2130,2420],[105,165,236,268,262,292,352,404,432]).astype(np.float32)
u=np.abs(x-C)/hw; side=x<C
lf=np.interp(ys,[1300,1700,2128],[222,244,306]); sx=np.where(side,478-u*(478-lf),470-u*(458-lf)); sy=np.where(ys<420,np.where(ys<40,800,840-ys),ys)      # above 420 lies the chain: folds from further down, mirrored
hem=ys>2128; tl=np.interp(ys,[2128,2240,2400],[296,232,194]); tr=np.interp(ys,[2128,2400],[484,462]); hx=np.where(side,tr-u*(tr-tl),tl+12+(u*.93)*(tr-tl-14)); sx=np.where(hem,hx,sx).astype(np.float32)
c=cv2.remap(r[...,:3],sx,sy.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
sh=1-.34*sm(.62,1.,u)-.42*np.exp(-((x-C)/9)**2)*sm(260,700,ys)-.16*np.exp(-((u-.42)/.05)**2)*sm(500,1100,ys)+.10*np.exp(-((u-.24)/.08)**2)
c*=np.where(hem,1-.30*sm(.75,1.,u),sh)[...,None]
body=((u<1)&(ys>30)&(ys<2400-16*np.sin(x*.045))).astype(np.float32)
# the two hanging sleeves behind the arms' line
slv=np.zeros((H,W),np.float32); cs=np.zeros_like(c)
for s in(-1,1):
    yy=np.clip((y-150)/1330,0,1); cx=C+s*np.interp(y,[130,420,1000,1500],[196,292,356,372]).astype(np.float32); w=np.interp(y,[130,300,800,1500],[60,86,84,92]).astype(np.float32); v=(x-cx)/w; m=(np.abs(v)<1)&(y>150)&(y<1490+10*np.sin(x*.05))
    q=cv2.remap(r[...,:3],(320+v*88).astype(np.float32),np.where(y<430,860-y,y).astype(np.float32),cv2.INTER_LINEAR); q*=(1-.42*np.abs(v)**2.2)[...,None]*.90
    cuff=y>1440; q[cuff]=np.array((196,216,226),np.float32)*(.86+.14*(1-np.abs(v[cuff])))[:,None]; cs=np.where(m[...,None],q,cs); slv=np.maximum(slv,m)
S1=finish(cs,slv); B1=finish(c,body)
def over(a,b): k=b[...,3:]/255.; al=np.maximum(a[...,3:],b[...,3:]); return np.dstack([a[...,:3]*(1-k)+b[...,:3]*k,al]).astype(np.uint8)
robe=over(S1.astype(np.float32),B1.astype(np.float32))
# his gold chain goes round behind the neck: the rope of the painted one, laid in an arc
rope=r[14:60,408:690,:3]; ra=np.abs(x-C); ay=118-52*(ra/190)**2; t=(y-ay)/24; m=(np.abs(t)<1)&(ra<186)&(y>40); g=cv2.remap(rope,((x-C+190)*.62).astype(np.float32)%281,((t+1)*21).astype(np.float32),cv2.INTER_LINEAR); gold=np.array((52,150,214),np.float32)*(.45+.75*np.abs(np.sin(x*.16+t*1.1)))[...,None]*(1-.45*np.abs(t)**2)[...,None]; g=.25*g+.75*gold; robe[m,:3]=np.clip(g[m],0,255).astype(np.uint8); robe[m,3]=255
cv2.imwrite(O+'robe.png',robe)
# ---------------------------------------------------------------- the hood, from behind
h=rd('head'); T=rd('torso'); H,W=1467,1320; y,x=np.mgrid[0:H,0:W].astype(np.float32); C=610.
def cloth(src,x0,y0,x1,y1,k):
    p=src[y0:y1,x0:x1,:3]; p=cv2.resize(p,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); return np.tile(np.vstack([np.hstack([p,p[:,::-1]]),np.hstack([p[::-1],p[::-1,::-1]])]),(12,12,1))[:H,:W]
tan=cloth(h,690,560,790,1080,1.); tan=cv2.GaussianBlur(tan,(0,0),60)*.72+cloth(h,700,880,860,1060,1.)*.28; rr=np.random.default_rng(5).random((9,8)).astype(np.float32); tan*=(.90+.2*cv2.resize(rr,(W,H),interpolation=cv2.INTER_CUBIC))[...,None]; blue=cloth(T,262,140,372,560,2.2)
tilt=C+30*np.sin((y-200)/420)                                                              # the seam is not ruled
c=np.where((x<tilt)[...,None],blue,tan)
hw=np.interp(y,[36,70,160,330,560,800,960,1060,1200,1300],[120,215,330,398,404,344,300,330,470,560]).astype(np.float32); u=(x-C)/hw; low=1290-130*u**2+16*np.sin(x*.02)
m=((np.abs(u)<1)&(y>44+70*u**2)&(y<low)).astype(np.float32)
sh=1.04-.42*np.abs(u)**2.6-.30*np.exp(-((y-(1000+60*u**2))/70)**2)-.5*np.exp(-((x-tilt)/8)**2); c=c*sh[...,None]
ink=np.zeros((H,W),np.float32); g=np.random.default_rng(12)                                # short strokes, like the hatching on his hood
for i in range(210):
    a=g.uniform(-.93,.93); yy=g.uniform(110,1240); ww=np.interp(yy,[36,160,560,960,1200],[120,330,404,300,470]); px=C+a*ww; L=g.uniform(34,86); dr=np.sign(a)*(.35+.5*abs(a)); pts=np.array([[px+dr*L*s*.5+6*np.sin(s*3),yy+L*s*(1-.3*abs(a))] for s in np.linspace(0,1,7)],np.int32); cv2.polylines(ink,[pts],False,float(g.uniform(.25,.62)),int(g.integers(5,10)),cv2.LINE_AA)
ink=cv2.GaussianBlur(ink,(0,0),1.6)[...,None]; c=c*(1-ink)+np.array((44,40,52),np.float32)*ink
gl=np.abs(y-low+30)<13; c[gl]=(np.array((60,160,214),np.float32)*(.62+.5*np.abs(np.sin(x*.11)))[...,None])[gl]     # a gold hem, like the belt
cv2.imwrite(O+'head.png',finish(c,m,rim=20,line=15))
# ---------------------------------------------------------------- the coat: no buttons behind
t=cv2.imread(R+'torso.png',-1); k=np.zeros(t.shape[:2],np.uint8); cv2.circle(k,(203,388),30,255,-1); cv2.circle(k,(184,444),30,255,-1); f=t.copy(); src=t[470:540,230:300,:3]
for (px,py) in((203,388),(184,444)):
    d=np.hypot(*np.meshgrid(np.arange(-35,35),np.arange(-35,35)))[...,None]; w=np.clip((33-d)/7,0,1); f[py-35:py+35,px-35:px+35,:3]=(f[py-35:py+35,px-35:px+35,:3]*(1-w)+src*w).astype(np.uint8)
cv2.imwrite(O+'torso.png',f)
# ---------------------------------------------------------------- the rig: same joints, same names
j=json.load(open(R+'rig.json',encoding='utf-8'))
for n,p in list(j['parts'].items()):
    if n in('eyes','brows','mouth') or n.startswith('m_') : j['parts'].pop(n); continue
    for f in {p['img'],*p.get('faces',{}).values()}:
        if n not in('robe','head','torso'): shutil.copyfile(R+f,O+f)
j['parts']['robe'].update(pivot=[587.,51.]); j['parts']['crown']['at']=[612.,212.]; j['parts']['crest']['at']=[640.,70.]; j['parts']['earL']['at']=[232.,300.]; j['parts']['earR']['at']=[984.,330.]; json.dump(j,open(O+'rig.json','w'))
# ---------------------------------------------------------------- the oni looks at us: both pupils in the middle
D='assets/cut/s12/oni_rig/'; q=cv2.imread(D+'head_shock.png',-1); pr=cv2.imread(D+'head_right.png',-1)[348:404,310:366,:3].astype(np.float32); Y,X=np.mgrid[0:q.shape[0],0:q.shape[1]].astype(np.float32); f=q.astype(np.float32); dark=np.array((30,30,32),np.float32)
for ex,ey,er in((315,373,45),(427,362,41)):
    d=np.hypot(X-ex,Y-ey)+.5*np.sin(np.arctan2(Y-ey,X-ex)*3); eye=np.clip(er-3-d,0,1)[...,None]; f[...,:3]=f[...,:3]*(1-eye)+np.clip(f[...,:3]*np.array((1.5,1.22,1.10),np.float32)+np.array((26,16,6),np.float32),0,255)*eye; w=np.clip((21-d)/1.6,0,1)[...,None]; f[...,:3]=f[...,:3]*(1-w)+dark*w; l=np.clip((5.-np.hypot(X-ex+7,Y-ey+8))/1.5,0,1)[...,None]; f[...,:3]=f[...,:3]*(1-l)+np.array((214,232,240),np.float32)*l
cv2.imwrite(D+'head_us.png',f.astype(np.uint8)); j=json.load(open(D+'rig.json')); j['parts']['head']['faces']['us']='head_us.png'; json.dump(j,open(D+'rig.json','w'))
