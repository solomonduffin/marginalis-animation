"""sky, painted tower, brick wall, heap ground, flower, mirror frame, hanging, floor, columns, eyes, window. Every one a file; nothing is computed in setup."""
import cv2,json,numpy as np,sys,math; sys.path.insert(0,'scenes/s08'); from bake_city import *
SP=sys.argv[1]+'/'; only=sys.argv[2].split(',') if len(sys.argv)>2 else None; J={}
def job(f): J[f.__name__]=f; return f
def rd(n): return cv2.imread(D+'raw_'+n+'.png')
def ramp(y,st): ks=[s[0] for s in st]; return np.stack([np.interp(y,ks,[s[1][i] for s in st]) for i in range(3)],-1).astype(np.float32)      # RGB
def pm(h,w,P,s=.8): m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.round(np.array(P)*8).astype(np.int32)],255,cv2.LINE_AA,3); return cv2.GaussianBlur(m,(0,0),s).astype(np.float32)/255
def leaf(h,w,seed=0,sc=1.):
    a=rd('leaf2').astype(np.float32)/255; a=cv2.resize(a,None,fx=sc,fy=sc); L=lum(a); L=L/cv2.GaussianBlur(L,(0,0),60*sc); t=np.concatenate([np.concatenate([L,L[:,::-1]],1),np.concatenate([L[::-1],L[::-1,::-1]],1)],0); r=np.random.default_rng(seed); ny,nx=h//t.shape[0]+2,w//t.shape[1]+2; T=np.tile(t,(ny,nx)); y,x=r.integers(0,t.shape[0]),r.integers(0,t.shape[1]); return T[y:y+h,x:x+w]
@job
def sky():
    a=rd('sky')[60:415,70:3040].astype(np.float32)/255; h,w=a.shape[:2]; B,G,Rr=a[...,0],a[...,1],a[...,2]; st=ss(-.02,.16,cv2.GaussianBlur(Rr-B,(0,0),1.2)); nn,lb,sx,_=cv2.connectedComponentsWithStats((st>.15).astype(np.uint8)); big=cv2.dilate(np.isin(lb,[i for i in range(1,nn) if sx[i][4]>420]).astype(np.uint8),np.ones((15,15),np.uint8))>0; st=np.where(big,0,st).astype(np.float32); L=lum(a); base=cv2.inpaint((np.clip(a,0,1)*255).astype(np.uint8),(cv2.dilate((st>.3).astype(np.uint8),np.ones((7,7),np.uint8))),5,cv2.INPAINT_TELEA).astype(np.float32)/255; Lb=lum(base); tx=np.where(cv2.dilate(big.astype(np.uint8),np.ones((25,25),np.uint8))>0,1.,Lb/cv2.GaussianBlur(Lb,(0,0),45)).astype(np.float32)
    f_=.60; pr=lambda q:(lambda r:np.concatenate([r,r[:,::-1]],1)[:,:2970])(cv2.resize(q,None,fx=f_,fy=f_,interpolation=cv2.INTER_AREA)); tx,st=pr(tx),pr(st); tx=np.concatenate([tx,tx[::-1]],0); st=np.concatenate([st,np.roll(st[::-1],-700,1)],0); h=tx.shape[0]
    H,W_=1500,2970; rows=[]                                      # three overlapping pieces of the same painted sky, each turned another way
    T=np.zeros((H,W_),np.float32); S=np.zeros((H,W_),np.float32); K=np.zeros((H,W_),np.float32)
    for i,(y0,fl,ud,sc) in enumerate([(-8,0,0,1.),(345,1,0,1.),(700,0,1,1.),(1050,1,1,1.),(1200,0,0,1.)]):
        t=tx[:,::-1] if fl else tx; s=st[:,::-1] if fl else st
        if ud: t,s=t[::-1],s[::-1]
        t=cv2.resize(t,(W_,int(h*sc)),interpolation=cv2.INTER_CUBIC); s=cv2.resize(s,(W_,int(h*sc)),interpolation=cv2.INTER_CUBIC); n=t.shape[0]; v=np.minimum(np.arange(n),n-1-np.arange(n))/60.; v=np.clip(v,0,1)[:,None]; ya,yb=max(y0,0),min(y0+n,H); q=slice(ya-y0,yb-y0); T[ya:yb]+=t[q]*v[q]; S[ya:yb]+=s[q]*v[q]; K[ya:yb]+=v[q]
    T/=np.maximum(K,.01); S/=np.maximum(K,.01); y=np.linspace(0,1,H,dtype=np.float32); n=noise(H,W_,520,3); n2=noise(H//4,W_,300,5); n2=cv2.resize(n2[:H//4],(W_,H)); yy=np.clip(y[:,None]+(n-.5)*.10+(n2-.5)*.06,0,1)
    c=ramp(yy,[(0,(.020,.012,.022)),(.30,(.075,.020,.030)),(.52,(.235,.035,.030)),(.70,(.50,.085,.035)),(.84,(.78,.24,.06)),(.95,(.93,.47,.14)),(1,(.95,.58,.22))]); c=c*np.clip(1+(T-1)*1.7,.5,1.7)[...,None]; c=c+(np.array([1.05,.70,.24],np.float32)-c)*(np.clip(S*1.25,0,1)*(1-.75*y[:,None]))[...,None]
    cv2.imwrite(D+'sky.png',(np.clip(c[...,::-1],0,1)*255).astype(np.uint8),[16,3]); g=np.clip(S,0,1); n,lab,stt,ce=cv2.connectedComponentsWithStats((g>.5).astype(np.uint8)); json.dump([[round(float(v),1) for v in ce[i]]+[int(stt[i][4])] for i in range(1,n) if stt[i][4]>25 and ce[i][1]<850],open('scenes/s08/stars.json','w')); cv2.imwrite(SP+'sky.jpg',cv2.resize((np.clip(c[...,::-1],0,1)*255).astype(np.uint8),None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA))
def paint(a,hi=(.80,.50,.25),lo=(.24,.12,.095),lo_l=.25,hi_l=.80,gold=None,red=True):
    """a painted scan to dusk: keep its own drawing, trade its colours"""
    f=a.astype(np.float32)/255; L=lum(f); u=ss(lo_l,hi_l,L)[...,None]; c=np.array(lo,np.float32)+(np.array(hi,np.float32)-np.array(lo,np.float32))*u; c*=(np.clip(L/np.maximum(cv2.GaussianBlur(L,(0,0),14),.05),.5,1.5)**1.5)[...,None]
    if red: r=ss(.10,.26,cv2.GaussianBlur(f[...,2]-f[...,1],(0,0),2))[...,None]; c+=(np.array([.58,.08,.045],np.float32)*(.3+1.1*L[...,None])-c)*r
    if gold is not None: l=np.clip(L*1.5,0,1)[...,None]; g=np.array([.16,.06,.012],np.float32)+(np.array([1.0,.66,.19],np.float32)-np.array([.16,.06,.012],np.float32))*l**1.25; c+=(g-c)*gold[...,None]
    return c
@job
def dtower():
    a=rd('dtower'); h,w=a.shape[:2]; P=[(68,395),(62,330),(70,260),(100,185),(150,125),(220,90),(300,76),(385,86),(455,125),(505,185),(535,250),(545,320),(530,398),(556,410),(562,440),(540,470),(508,500),(505,560),(502,800),(503,1200),(506,1590),(70,1590),(66,1200),(62,800),(62,560),(58,500),(28,470),(22,425),(40,402)]
    m=pm(h,w,P); g=pm(h,w,[(60,398),(60,60),(560,60),(560,398)],1); c=paint(a,gold=g); x=np.linspace(0,1,w,dtype=np.float32); c*=(.55+.75*np.exp(-((x-.42)/.24)**2))[None,:,None]
    c=c[60:1590]; m=m[60:1590]; out(C+'dtower.png',c[:, :580],m[:, :580])
@job
def wall():
    a=rd('wall')[62:525,705:1272]; f=a.copy(); c=paint(a,hi=(.62,.36,.20),lo=(.20,.095,.075),lo_l=.40,hi_l=.74,red=False); t=np.concatenate([c,c[:,::-1]]*3,1)[:, :3024]; h,w=t.shape[:2]; y=np.linspace(0,1,h,dtype=np.float32)[:,None,None]; t=t*(1.12-.55*y); out(C+'wall.png',t,np.ones((h,w),np.float32)); d=t*np.array([.34,.27,.30],np.float32); out(C+'wall_dark.png',d,np.ones((h,w),np.float32))
@job
def low():
    a=rd('jer'); h,w=a.shape[:2]
    pass
@job
def window():
    # a wall of dark brick with a tall twin window in it: seen from outside, light behind
    a=rd('wall')[62:525,705:1272]; s=paint(a,hi=(.30,.15,.10),lo=(.055,.028,.034),lo_l=.40,hi_l=.76,red=False); t=np.concatenate([s,s[:,::-1]],1); t=np.concatenate([t,np.roll(t[::-1],300,1),t[::-1],np.roll(t,-240,1),t],0); t=np.concatenate([t]*4,1)[:2200,:3400]; h,w=t.shape[:2]; cx=w/2; OY=340
    def lancet(x0,x1,top,bot): r=(x1-x0); xm=(x0+x1)/2; A=[(x0,bot)]+[(x1-r*math.cos(v),top+r*.88-r*math.sin(v)) for v in np.linspace(0,math.pi/3,20)]+[(x0+r*math.cos(v),top+r*.88-r*math.sin(v)) for v in np.linspace(math.pi/3,0,20)]+[(x1,bot)]; return A
    big=pm(h,w,lancet(cx-330,cx+330,150+OY,1290+OY),.7); inn=np.maximum(pm(h,w,lancet(cx-262,cx-16,470+OY,1262+OY),.7),pm(h,w,lancet(cx+16,cx+262,470+OY,1262+OY),.7)); y,x=np.mgrid[0:h,0:w].astype(np.float32); d=np.hypot(x-cx,y-372-OY); ph=np.arctan2(y-372-OY,x-cx); rose=ss(1.2,-1.2,d-(92+22*np.abs(np.cos(ph*2.)))); hole=np.maximum(inn,rose)
    dt=cv2.distanceTransform((hole<.5).astype(np.uint8),cv2.DIST_L2,5); do=cv2.distanceTransform((big<.5).astype(np.uint8),cv2.DIST_L2,5); fr=big*(1-hole); n=noise(h,w,14,5); st=np.array([.42,.21,.10],np.float32)*(.8+.4*n[...,None])*(np.clip(1.25-dt/46.,.35,1.3))[...,None]; c=t*(1-fr[...,None])+st*fr[...,None]
    edge=np.exp(-(dt/5.)**2)[...,None]; c=c+(np.array([1.0,.66,.22],np.float32)-c)*edge*.85; mould=np.exp(-((dt-20)/2.4)**2)*fr+np.exp(-((dt-30)/2.)**2)*fr*.8; c*=(1-.75*mould[...,None]); lip=np.exp(-((do-9)/7.)**2)[...,None]*(1-big[...,None]); c=c+(np.array([.50,.25,.11],np.float32)*(.8+.4*n[...,None])-c)*lip*.9; c*=1-.7*(np.exp(-((do-19)/3.)**2)+np.exp(-(do/2.5)**2))[...,None]*(1-big[...,None]); spill=np.exp(-do/110.)[...,None]*(1-big[...,None]); c=c*(1+1.0*spill)+np.array([.10,.035,.01],np.float32)*spill
    sill=(slice(1268+OY,1340+OY),slice(int(cx-390),int(cx+390))); g=np.linspace(1.25,.45,72,dtype=np.float32)[:,None,None]; c[sill]=np.array([.55,.29,.13],np.float32)*(.75+.5*n[sill][...,None])*g; c[1268+OY:1272+OY,sill[1]]*=.3; c[1336+OY:1341+OY,sill[1]]*=.2; hole[1268+OY:]=0
    out(C+'window.png',c,1-hole)
    h2,w2=300,260; o=pm(h2,w2,lancet(30,230,18,262),.8); i=pm(h2,w2,lancet(56,204,50,244),.8); n=noise(h2,w2,12,3); dt=cv2.distanceTransform((i<.5).astype(np.uint8),cv2.DIST_L2,5); c=np.array([.40,.20,.10],np.float32)*(.75+.5*n[...,None])*np.clip(1.3-dt/40,.4,1.3)[...,None]; c=c+(np.array([.9,.55,.2],np.float32)-c)*np.exp(-(dt/3.5)**2)[...,None]*.6; c=c*(1-.7*np.exp(-((dt-14)/2.)**2))[...,None]; c=c*(1-i[...,None])+np.array([.025,.010,.014],np.float32)*i[...,None]; m=np.maximum(o,pm(h2,w2,[(16,258),(244,258),(244,284),(16,284)],.8)); out(C+'slot.png',c,m)
@job
def heap():
    a=rd('jer'); q=2.0234; P=[(1190,1352),(1235,1325),(1262,1306),(1330,1296),(1385,1284),(1440,1238),(1470,1200),(1500,1170),(1540,1118),(1590,1066),(1636,1078),(1640,1352)]; P=[(x*q,y*q+40) for x,y in P]; m=trim(a,P,14); x0,y0,x1,y1=int(1185*q),int(1060*q+40),int(1645*q),int(1354*q+40); f=a[y0:y1,x0:x1]; L=lum(f.astype(np.float32)/255); ink=ss(.62,.25,L); g=cv2.GaussianBlur(L,(0,0),8); c=np.array([.20,.095,.055],np.float32)*(.5+.9*g[...,None]); c=c*(1-.9*ink[...,None]); out(C+'heap.png',c,m[y0:y1,x0:x1])
@job
def flower():
    a=rd('daisy'); h,w=a.shape[:2]; t=np.linspace(0,2*np.pi,120); hs=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); fa=cv2.GaussianBlur(a.astype(np.float32),(0,0),1.2); white=((fa[...,1]-fa[...,2]<17)&(hs[...,2]>60)).astype(np.uint8); disc=pm(h,w,[(238+66*math.cos(v),266+64*math.sin(v)) for v in t]); lim=pm(h,w,[(238+168*math.cos(v),268+160*math.sin(v)) for v in t]); m=np.maximum(white*lim,disc); m=cv2.morphologyEx((m>.5).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); n,lab,st,_=cv2.connectedComponentsWithStats(m); m=(lab==1+np.argmax(st[1:,4])).astype(np.float32); m=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),np.uint8)),(0,0),.9); c=a[...,::-1].astype(np.float32)/255; out(C+'daisy.png',c[95:445,60:415],m[95:445,60:415])
    s=rd('strip'); f=s.astype(np.float32); g=cv2.GaussianBlur(f,(0,0),1.3); k=ss(-6,26,g[...,1]-g[...,2])*1.; k2=ss(-12,18,g[...,1]-g[...,2]); lim=pm(*k.shape,[(420,560),(640,560),(640,780),(600,860),(640,1000),(700,960),(740,960),(735,1070),(660,1180),(660,1350),(600,1350),(590,1200),(440,1150),(370,1100),(370,1040),(560,1000),(540,860),(420,720)]); m=np.clip(k2,0,1)*lim; m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); c=f[...,::-1]/255; out(C+'stem.png',c[540:1350,360:750],m[540:1350,360:750])
@job
def frame():
    a=rd('frame'); h,w=a.shape[:2]; o=pm(h,w,[(66,72),(700,66),(1240,62),(1700,62),(2372,70),(2378,800),(2374,1700),(2370,2866),(1500,2870),(700,2866),(92,2860),(70,2830),(72,1800),(74,900)]); i=pm(h,w,[(738,716),(1716,716),(1718,2204),(740,2204)]); c=a[...,::-1].astype(np.float32)/255; L=lum(a.astype(np.float32)/255)[...,None]; c=c*np.array([1.05,.92,.72],np.float32); s=.5; r=lambda q:cv2.resize(q,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); out(C+'frame.png',r(c),r(np.clip(o-i,0,1)))
@job
def cope():
    a=rd('cope')[70:700,430:3230].astype(np.float32)/255; c=a[...,::-1]; c=np.concatenate([c,c[::-1]],0); L=lum(np.concatenate([a,a[::-1]],0))[...,None]; r=ss(.12,.34,c[...,0]-c[...,1])[...,None]; g=np.array([.95,.60,.20],np.float32)*(L*1.25); c=g*(1-r)+np.array([.55,.05,.05],np.float32)*(.35+1.6*L)*r; c=cv2.resize(c,None,fx=.7,fy=.7,interpolation=cv2.INTER_AREA); h,w=c.shape[:2]; x=np.arange(w); f=.80+.20*np.sin(x/w*2*np.pi*7+np.sin(x/90.)*.5)+.05*np.sin(x/w*2*np.pi*19); c=c*f[None,:,None]; y=np.linspace(0,1,h)[:,None,None]; c=c*(1.05-.25*y); out(C+'cope.png',c,np.ones((h,w),np.float32))
@job
def floor():
    N,M=14,12; s=150; H_,W_=M*s,N*s; lf=leaf(H_,W_,2,.8); lf2=leaf(H_,W_,5,1.); n=noise(H_,W_,60,7); r=np.random.default_rng(3); c=np.zeros((H_,W_,3),np.float32)
    for j in range(M):
        for i in range(N):
            q=(slice(j*s,j*s+s),slice(i*s,i*s+s)); k=.85+.3*r.random(); c[q]=(np.array([.80,.49,.13],np.float32)*(lf[q]**1.8)[...,None] if (i+j)%2 else np.array([.30,.035,.032],np.float32)*(lf2[q]**2.)[...,None])*k*(.75+.5*n[q][...,None])
            cv2.rectangle(c,(i*s+int(r.integers(-1,2)),j*s+int(r.integers(-1,2))),(i*s+s,j*s+s),(.03,.014,.012),5,cv2.LINE_AA)
            if (i+j)%2: cv2.circle(c,(i*s+s//2,j*s+s//2),40,(.22,.09,.02),4,cv2.LINE_AA); cv2.circle(c,(i*s+s//2,j*s+s//2),13,(.22,.09,.02),-1,cv2.LINE_AA)
    W2,H2=2600,620; src=np.float32([[0,0],[W_,0],[W_,H_],[0,H_]]); dst=np.float32([[W2*.29,0],[W2*.71,0],[W2*1.42,H2],[-W2*.42,H2]]); P=cv2.getPerspectiveTransform(src,dst); big=cv2.warpPerspective(np.clip(c,0,1),P,(W2,H2),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_WRAP); y=np.linspace(0,1,H2)[:,None,None]; big=big*(.5+.6*y); out(C+'floor.png',big,np.ones((H2,W2),np.float32))
@job
def column():
    a=rd('samson'); P=[(1612,62),(1650,64),(1700,72),(1748,92),(1778,113),(1778,147),(1748,152),(1732,160),(1749,180),(1746,206),(1722,219),(1718,300),(1712,500),(1700,700),(1697,870),(1700,895),(1749,920),(1750,931),(1706,945),(1704,965),(1750,1020),(1746,1076),(1560,1076),(1560,1017),(1604,965),(1610,942),(1582,918),(1640,895),(1645,875),(1640,700),(1645,500),(1655,300),(1658,220),(1632,206),(1628,185),(1650,166),(1650,152),(1613,112)]; h,w=a.shape[:2]; m=pm(h,w,[((x-1530)/.7,y/.7) for x,y in P]); M=cv2.getRotationMatrix2D((w/2,h/2),-1.2,1); f=cv2.warpAffine(a,M,(w,h),borderMode=cv2.BORDER_REPLICATE).astype(np.float32)/255; m=cv2.warpAffine(m,M,(w,h)); L=lum(f)[...,None]; c=np.array([.10,.012,.02],np.float32)+(np.array([.92,.20,.09],np.float32)-np.array([.10,.012,.02],np.float32))*ss(.18,.85,L); hi=ss(.68,.95,L); c=c+(np.array([1.,.72,.36],np.float32)-c)*hi*.8; out(C+'column.png',c[80:1550,20:370],m[80:1550,20:370])
@job
def streak0():
    """the last picture of s07 pulled into long streaks, without the Marotte: this scene starts in it"""
    b=cv2.imread('assets/cut/_inputs/s08/s07_18.95.png').astype(np.float32); b[440:640,780:1130]=b[640:840,780:1130][::-1]; t=np.concatenate([b[::-1],b,b[::-1]],0); k=cv2.blur(t,(1,300))*.55+cv2.blur(t,(1,90))*.45; k=k[190:190+2600]; cv2.imwrite(C+'streak0.png',cv2.resize(np.clip(k,0,255).astype(np.uint8),(1440,1950),interpolation=cv2.INTER_AREA))
@job
def eyes():
    import skia; k=4.
    def pic(fn,w=112,h=72):
        a=np.zeros((int(h*k),int(w*k),4),np.uint8); s=skia.Surface(a); c=s.getCanvas(); c.translate(w*k/2,h*k/2); c.scale(k,k); fn(c); s.flushAndSubmit() if hasattr(s,'flushAndSubmit') else None; del s,c
        a=a[...,[2,1,0,3]] if skia.kN32_ColorType==skia.kBGRA_8888_ColorType else a; return a.astype(np.float32)/255
    def almond(u=24,d=20,x=48): p=skia.Path(); p.moveTo(-x,2); p.cubicTo(-x*.55,-u*1.25,x*.45,-u*1.35,x,-1); p.cubicTo(x*.5,d*1.2,-x*.5,d*1.25,-x,2); return p
    P=lambda c,st=None,**q:skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*c),**({} if st is None else dict(Style=skia.Paint.kStroke_Style,StrokeWidth=st,StrokeCap=skia.Paint.kRound_Cap)),**q)
    ink=(.07,.03,.03,1)
    def white(c):
        p=almond(); p2=almond(29,25,53); c.drawPath(p2,P((.05,.02,.02,1))); c.drawPath(p,P((.97,.83,.50,1))); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); r=np.random.default_rng(2)
        for i in range(9): x=-46+i*2.6; c.drawLine(x,-14+i*.6,x+7+i*.4,16,P((.45,.17,.05,.75),1.1))
        for i in range(8): x=46-i*2.6; c.drawLine(x,-13+i*.6,x-6-i*.4,15,P((.45,.17,.05,.7),1.1))
        c.drawPath(almond(24,20),P((.40,.10,.04,.30),9)); c.restore()
    def lid(c):
        q=skia.Path(); q.moveTo(-54,4); q.cubicTo(-28,-32,24,-34,53,-2); q.cubicTo(24,-23,-24,-22,-54,4); c.drawPath(q,P(ink)); q=skia.Path(); q.moveTo(-50,-9); q.cubicTo(-24,-39,20,-41,50,-13); c.drawPath(q,P((.09,.03,.03,.9),1.7)); q=skia.Path(); q.moveTo(-44,10); q.cubicTo(-20,27,22,26,46,5); c.drawPath(q,P(ink,2.6))
    def shut(c):
        c.drawPath(almond(29,25,53),P((.05,.02,.02,1))); c.drawPath(almond(25,21,49),P((.52,.29,.13,1))); q=skia.Path(); q.moveTo(-51,3); q.cubicTo(-24,20,24,20,51,0); c.drawPath(q,P(ink,4.4))
        for i in range(9): x=-36+i*9; c.drawLine(x,10+5*math.cos(x/34.),x*1.12,20+6*math.cos(x/34.),P(ink,1.9))
        for i in range(12): x=-38+i*7; c.drawLine(x,-14*math.cos(x/32.),x+3,-4-6*math.cos(x/40.),P((.20,.08,.04,.7),1.1))
    def pup(c): c.drawCircle(0,0,20.5,P(ink)); c.drawCircle(0,0,13.6,P((1.,.72,.20,1),4.6)); c.drawCircle(0,0,16.9,P((.45,.19,.04,1),1.)); c.drawCircle(0,0,5.,P((.02,.01,.01,1)))
    n=noise(int(72*k),int(112*k),9,4); n1=noise(int(72*k),int(112*k),60,8)
    y,x=np.mgrid[0:int(72*k),0:int(112*k)].astype(np.float32); wob=lambda a,A=2.2:cv2.remap(a,x+(noise(a.shape[0],a.shape[1],46,11)-.5)*A*k,y+(noise(a.shape[0],a.shape[1],38,12)-.5)*A*k,cv2.INTER_LINEAR)
    G=np.full((300,560,3),.25,np.float32); 
    for nme,f in dict(eye_white=white,eye_lid=lid,eye_shut=shut,eye_pup=pup).items():
        a=wob(pic(f),1.2 if nme=='eye_pup' else 2.4); al=a[...,3]; rgb=a[...,:3]/np.maximum(al[...,None],1e-3); rgb=rgb*(.80+.26*n+.18*n1)[...,None]; q=cv2.resize(np.dstack([rgb*al[...,None],al]),None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA); out(C+nme+'.png',q[...,:3]/np.maximum(q[...,3:],1e-3),q[...,3])
    print('eyes')
@job
def misc():
    # one flower: daisy on the clover's stem
    import numpy as np
    d=cv2.imread(C+'daisy.png',-1).astype(np.float32)/255; s=cv2.imread(C+'stem.png',-1).astype(np.float32)/255; o=np.zeros((960,560,4),np.float32)
    def over(b,x,y): h,w=b.shape[:2]; q=o[y:y+h,x:x+w]; a=b[...,3:]; na=a+q[...,3:]*(1-a); q[...,:3]=np.where(na>1e-3,(b[...,:3]*a+q[...,:3]*q[...,3:]*(1-a))/np.maximum(na,1e-3),0); q[...,3:]=na
    over(s,90,140); over(cv2.resize(d,None,fx=.86,fy=.86,interpolation=cv2.INTER_AREA),60,10); cv2.imwrite(C+'flower.png',(np.clip(o,0,1)*255).astype(np.uint8)); p=d[92:142,8:118].copy(); p=np.rot90(p,-1).copy(); m=pm(110,50,[(16,104),(5,50),(6,20),(20,4),(34,8),(44,30),(42,60),(32,104)],1); p[...,3]*=m; cv2.imwrite(C+'petal.png',(p*255).astype(np.uint8))
    # pavement: the painted bricks laid down in perspective
    a=rd('wall')[62:525,705:1272]; c=paint(a,hi=(.42,.235,.145),lo=(.10,.045,.045),lo_l=.42,hi_l=.74,red=False); t=np.concatenate([c,c[:,::-1]]*2,1); t=np.concatenate([t,t[::-1]],0); hh,ww=t.shape[:2]; W2,H2=2600,330; P=cv2.getPerspectiveTransform(np.float32([[0,0],[ww,0],[ww,hh],[0,hh]]),np.float32([[W2*.2,0],[W2*.8,0],[W2*1.35,H2],[-W2*.35,H2]])); g=cv2.warpPerspective(t,P,(W2,H2),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT); y=np.linspace(0,1,H2)[:,None,None]; g=g*(1.25-.75*y); out(C+'street.png',g,np.ones((H2,W2),np.float32))
    # falling: the city smeared
    b=cv2.imread(C+'city.png',-1).astype(np.float32)/255; r=b[1000:2280,380:2380]; al=r[...,3:]; r=r[...,:3]*al+np.array([.02,.03,.16])*(1-al); r=cv2.blur(r,(3,1)); r=np.concatenate([r,r[::-1]],0); k=cv2.blur(r,(1,420),borderType=cv2.BORDER_REFLECT); k2=cv2.blur(r,(1,150),borderType=cv2.BORDER_REFLECT); k=(k*.65+k2*.35)*1.5; k=k*(.75+.5*noise(k.shape[0],k.shape[1],700,3)[...,None]); cv2.imwrite(C+'streak.png',cv2.resize((np.clip(k,0,1)*255).astype(np.uint8),(1920,1800)))
    # a long red banner with the ring on it
    a=rd('cope')[70:700,1500:1950].astype(np.float32)/255; a=np.concatenate([a,a[::-1]],0)[:1080]; H_,W_=a.shape[:2]; L=lum(a)[...,None]; n=noise(H_,W_,30,6)[...,None]; dm=ss(.30,.12,(a[...,2]-a[...,1]))[...,None]; c=np.array([.060,.022,.030],np.float32)*(.55+.9*L)*(1-dm)+np.array([.43,.235,.075],np.float32)*(.35+.9*L)*dm; yy,xx=np.mgrid[0:H_,0:W_].astype(np.float32); r_=np.hypot(xx-W_/2,yy-330); gold=np.array([.95,.62,.20],np.float32)*(.75+.5*n); k=np.maximum(ss(24,19,np.abs(r_-120)),np.maximum(ss(17,13,np.abs(xx-W_/2)),0)*0)[...,None]; ed=(ss(30,26,np.minimum(xx,W_-xx)))[...,None]; c=c*(1-ed)+np.array([.50,.05,.04],np.float32)*(.6+.6*n)*ed; c=c*(1-.55*ss(40,18,np.abs(r_-120))[...,None])*(1-k)+gold*k; c=c*(1-ss(104,98,r_))[...,None]+np.array([.012,.006,.010],np.float32)*ss(104,98,r_)[...,None]; c*=(.82+.18*np.sin(xx/W_*2*np.pi*2.2+.6))[...,None]; m=pm(H_,W_,[(8,4),(W_-8,4),(W_-8,H_-230),(W_*5/6,H_-90),(W_*2/3,H_-230),(W_/2,H_-10),(W_/3,H_-230),(W_/6,H_-90),(8,H_-230)],1); o=cv2.resize(np.dstack([c,m]),None,fx=.45,fy=.45,interpolation=cv2.INTER_AREA); out(C+'banner.png',o[...,:3],o[...,3])
    # soft ramps, rope, pin, leaf wall
    v=np.linspace(0,1,256); g=np.zeros((256,8,4),np.uint8); g[...,:3]=255; g[...,3]=(255*(v*v*(3-2*v)))[:,None]; cv2.imwrite(C+'ramp.png',g)
    n=512; y,x=np.mgrid[0:16,0:n].astype(np.float32); tw=.5+.5*np.sin((x*.55+y*.9)); body=np.clip(1-((y-7.5)/6.3)**4,0,1); L=(.35+.65*tw)*(1-.5*((y-6)/8)**2); rp=np.dstack([L*.20,L*.42,L*.66,body]); cv2.imwrite(C+'rope.png',(np.clip(rp,0,1)*255).astype(np.uint8))
    y,x=np.mgrid[0:96,0:96].astype(np.float32); r_=np.hypot(x-47.5,y-47.5); q=np.clip(.55+((47.5-x)+(47.5-y))/70,0,1); col=np.array([.10,.42,.75])*(.35+.9*q[...,None]); col=np.where((np.abs(r_-30)<2.2)[...,None],.05,col); slot=(np.abs((x-47.5)*.8+(y-47.5)*.6)<4)&(r_<24); col=np.where(slot[...,None],.05,col); col=np.where((r_>40)[...,None],.03,col); cv2.imwrite(C+'pin.png',(np.dstack([np.clip(col,0,1),np.clip(45-r_,0,1)])*255).astype(np.uint8))
    y,x=np.mgrid[0:256,0:256].astype(np.float32); r_=np.hypot(x-127.5,y-127.5)/128; cv2.imwrite(C+'disc.png',(np.dstack([np.ones((256,256,3)),ss(1.,.86,r_)])*255).astype(np.uint8))
    H_,W_=900,1500; lf=leaf(H_,W_,9,.9); c=np.array([.74,.44,.12],np.float32)*(lf**2.2)[...,None]; yy,xx=np.mgrid[0:H_,0:W_].astype(np.float32); u=(xx+yy)/84.; w_=(xx-yy)/84.; fu,fw=np.abs(u-np.round(u)),np.abs(w_-np.round(w_)); ln=np.maximum(np.exp(-(fu*84/2.6)**2),np.exp(-(fw*84/2.6)**2)); c=c*(1-.55*ln[...,None]); cu,cw=u-np.floor(u)-.5,w_-np.floor(w_)-.5; dd=np.hypot(cu,cw)*84; c=c*(1-.6*np.exp(-((dd-15)/2.2)**2))[...,None]; c=c*(1-.6*(dd<4.5))[...,None]; c+=np.array([.25,.17,.07],np.float32)*(np.exp(-((dd-18)/2.)**2)*.5)[...,None]; out(C+'leafwall.png',c,np.ones((H_,W_),np.float32))
for k,f in J.items():
    if only is None or k in only: f(); print(k,flush=True)
