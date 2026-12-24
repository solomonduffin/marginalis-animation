"""ROUND 05:20: the emperor in ONE hand, the hand of his face. All his cloth is now the real painted robe of the Cloisters card (assets/cut/fool/motley/robe.png, king_nooses family, CC0):
crimson, broken folds, brown line. Chest = the scan. Every arm pose = one drawing, shoulder to cuff, the folds of the scan led along the bent arm, bunched at the elbow. Lap and train = the same cloth over the old knees.
bake_r2.py [torso] [train] [arms] [hands] [compass]"""
import sys,json,os; sys.path[:0]=['scenes/s07',os.getcwd()]; from bake_r1 import *
import re
SRC=rgba('assets/cut/fool/motley/robe.png'); BX0,BX1,BY0,BY1=222,758,400,1270
INK=np.array([.17,.055,.05],np.float32); DK=np.array([.27,.02,.045],np.float32); HI=np.array([.90,.21,.13],np.float32); PINK=np.array([.90,.42,.32],np.float32)
def refl(v,a,b): L=b-a; q=np.mod(v-a,2*L); return a+np.where(q>L,2*L-q,q)
def samp(x,y,box=(BX0,BX1,BY0,BY1)): return cv2.remap(SRC[...,:3],refl(x,box[0],box[1]).astype(np.float32),refl(y,box[2],box[3]).astype(np.float32),cv2.INTER_LINEAR)
def ermine_tex(w,h,flip=False):
    """the hem of the same robe: his own ermine"""
    q=[(1037,1968),(822,2160),(1022,2388),(1222,2098)]           # inner edge first (along), then the outer edge
    M=cv2.getPerspectiveTransform(np.float32([q[0],q[3],q[2],q[1]]),np.float32([[0,0],[0,h],[w,h],[w,0]])); o=cv2.warpPerspective(SRC[...,:3],M,(w,h),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT); return o[:,::-1] if flip else o
def brush(m,pts,wd,val=1.):
    """a full brush along a path of points with a width for every point"""
    c=np.asarray(pts,np.float32); d=np.gradient(c,axis=0); n=np.stack([-d[:,1],d[:,0]],1); n/=np.maximum(np.hypot(*n.T),1e-3)[:,None]; wd=np.asarray(wd,np.float32)[:,None]; q=np.concatenate([c+n*wd/2,(c-n*wd/2)[::-1]]); z=np.zeros(m.shape,np.uint8); cv2.fillPoly(z,[np.round(q*8).astype(np.int32)],255,cv2.LINE_AA,3); np.maximum(m,z.astype(np.float32)/255*val,out=m)
def inkline(al,seed,w0=1.4,w1=4.2):
    """a broken, swelling outline"""
    h,w=al.shape; d=cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5); n=fbm(h,w,90,seed,2); wd=w0+(w1-w0)*ss(.30,.72,n); return (1-ss(wd-.6,wd+.8,d))*(al>.05)*(.55+.45*ss(.22,.36,fbm(h,w,44,seed+3,2)))
# ---------------------------------------------------------------- an arm in one piece. 1 px = 2 px of the old up.png = .4 world units
def arm(f,fs,side,name,seed):
    S0=np.array([130.,130.]); E0=np.array([130.,530.]); r=math.radians(f); D=np.array([-math.sin(r),math.cos(r)]); LF=465*fs; C0=E0+D*LF; rad=min(230.,LF*.55)
    a=E0-np.array([0,rad]); b=E0+D*rad*.9; A=[S0+np.array([0,-104.])+(a-S0+np.array([0,104.]))*u for u in np.linspace(0,1,300,endpoint=False)]; B=[(1-u)**2*a+2*u*(1-u)*E0+u*u*b for u in np.linspace(0,1,260,endpoint=False)]; Cc=[b+(C0-b)*u for u in np.linspace(0,1,300)]
    P=np.array(A+B+Cc); sl=np.concatenate([[0],np.cumsum(np.hypot(*(P[1:]-P[:-1]).T))]); L=sl[-1]; tg=abs((f+180)%360-180)>140; st=.10 if tg else .45; sg_=520 if tg else 14; n=int(L/st); s=np.linspace(0,L,n); px=np.interp(s,sl,P[:,0]); py=np.interp(s,sl,P[:,1]); tx=blur(np.gradient(px)[None].astype(np.float32),sg_)[0]; ty=blur(np.gradient(py)[None].astype(np.float32),sg_)[0]; tl=np.hypot(tx,ty); nx,ny=-ty/tl,tx/tl
    se=float(np.interp(550,np.arange(860),sl)); se=(sl[300]+sl[560])/2; cu=134*fs; sc=L-cu
    bend=min(1.,abs(f)/120.) if abs(f)<180 else min(1.,(360-abs(f))/120.); ff=(f+180)%360-180; inn=1. if ff>0 else -1.               # which side of the arm the elbow closes on
    hw=np.interp(s,[0,20,60,110,300,se-60,se+60,sc,L],[34,72,103,114,113,118,120,122+16*fs,120+30*fs]); hw=blur(hw[None].astype(np.float32),12)[0]*(1+.035*np.sin(s/47.+seed)+.02*np.sin(s/19.+seed*2))
    nu=620; u=np.linspace(-1,1,nu); X=px[:,None]+nx[:,None]*u[None]*hw[:,None]; Y=py[:,None]+ny[:,None]*u[None]*hw[:,None]+0; cap=np.clip(1-s/104.,0,1)
    x0,y0=math.floor(X.min())-14,math.floor(Y.min())-14; W,H=int(X.max()-x0)+16,int(Y.max()-y0)+16; mS=np.full((H,W),-1,np.float32); mU=np.zeros((H,W),np.float32); xi=np.round(X-x0).astype(int); yi=np.round(Y-y0).astype(int)
    SS=np.broadcast_to(s[:,None],X.shape); UU=np.broadcast_to(u[None],X.shape); mS[yi,xi]=SS; mU[yi,xi]=UU; hole=(mS<0).astype(np.uint8); cl=cv2.morphologyEx(1-hole,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); mD=cv2.dilate(mS,np.ones((3,3),np.uint8)); mS=np.where((mS<0)&(cl>0),mD,mS); mS=cv2.medianBlur(mS,3); mU=cv2.medianBlur(mU,3); al=blur((mS>=0).astype(np.float32),.9)
    hwm=np.interp(mS,s,hw); LX=(262. if side>0 else 500.); wv=9*np.sin(mS/70.+seed)
    c=samp(LX+(mU*.5+.5)*245*(1 if side>0 else -1)+wv,430+mS*1.03+seed*13)
    path=lambda ss_,u_:np.stack([np.interp(ss_,s,px)+np.interp(ss_,s,nx)*u_*np.interp(ss_,s,hw)-x0,np.interp(ss_,s,py)+np.interp(ss_,s,ny)*u_*np.interp(ss_,s,hw)-y0],1)
    # the side away from the light (which falls from the upper left): a deep wash with a dry brush edge; the side towards it: the vermilion of his highlights
    lam=(np.interp(mS,s,nx)*-.62+np.interp(mS,s,ny)*-.78)*mU; nz=(fbm(H,W,26,seed,3,1.6)-.5); sh=ss(.36,.52,-lam+nz*.55); sh2=ss(.70,.82,-lam+nz*.4); li=ss(.40,.58,lam+nz*.9)*(1-ss(.86,.98,np.abs(mU)))
    c=c*(1-sh[...,None]*np.array([.38,.52,.42],np.float32)); c=c*(1-sh2[...,None]*np.array([.34,.4,.3],np.float32)); c=c*(1-li[...,None]*.42)+HI*(.78+.44*fbm(H,W,7,seed+8,2)[...,None])*li[...,None]*.42
    dk=np.zeros((H,W),np.float32); lt=np.zeros((H,W),np.float32); pn=np.zeros((H,W),np.float32); R=np.random.RandomState(seed*7+3)
    def crease(s0,s1,u0,u1,w,line=True,light=True,bow=0.):
        t=np.linspace(0,1,26); q=path(s0+(s1-s0)*t**1.25+bow*np.sin(t*np.pi),u0+(u1-u0)*t); wd=w*np.interp(t,[0,.12,.45,1],[.75,1.,.62,.02]); brush(dk,q,wd)
        if light: brush(lt,q+np.array([w*.55,w*.62])*-1.,wd*.8)
        if line: brush(pn,q[:20]+np.array([w*.1,w*.34]),np.maximum(.3,wd[:20]*.17+.6))
    if bend>.12:                                                             # the elbow: the cloth bunches on the inside and pulls over the outside
        tight=bend>.93                                                       # folded right up: only the forearm shows, two folds go round it
        for k,(ds,e,w) in enumerate(((60,-.30,20),(150,-.55,15)) if tight else ((-112,.02,17),(-40,.22,22),(34,.10,23),(112,-.12,17))):
            crease(se+ds*.6,se+ds*1.5,inn*.99,inn*e,w*(.5+.5*bend),line=k==1,bow=-14*math.copysign(1,ds))
        crease(se+30,se+170,-inn*.55,-inn*.95,11*bend,line=False)
    for k,(a0,a1,u0,u1,w) in enumerate(((60,250,.9,.1,22),(118,330,.96,.35,20),(70,210,-.55,-.15,14))): crease(a0,a1,side*-u0,side*-u1,w,bow=8)          # from the shoulder and the armpit
    for k in range(3): u0=(-.55,.05,.6)[k]+R.uniform(-.08,.08); crease(sc+4,sc-R.uniform(110,190),u0,u0*.7+R.uniform(-.12,.12),17,bow=5)                       # gathered into the cuff
    e=blur(dk,1.6); e=ss(.25,.7,e+nz*.35); c=c*(1-ss(.3,.7,blur(lt,2.)+nz*.4)[...,None]*.55)+HI*ss(.3,.7,blur(lt,2.)+nz*.4)[...,None]*.55; over(c,DK,e*.66)
    hat=np.zeros((H,W),np.float32)                                          # hatching as on his neck: short strokes that go round the arm
    for q_ in np.arange(40,sc-14,8.5):
        ds=1. if np.interp(q_,s,nx)*-.62+np.interp(q_,s,ny)*-.78<0 else -1.; u0=.97*ds; ln=R.uniform(.20,.46); t=np.linspace(0,1,9); brush(hat,path(q_+R.uniform(-2,2)+7*t,u0-ds*ln*t),1.9*(1-t*.75))
    over(c,INK,hat*.42); over(c,INK,blur(pn,.6)*.62)
    # the cuff: ermine from the hem of the robe
    CW,CH_=290,150; et=ermine_tex(CW,CH_,side<0); lw=sc+4*np.sin(mU*5+seed)-9*(1-mU*mU); m=ss(-1.,1.,mS-lw); er=cv2.remap(et,((mU*.5+.5)*(CW-2)).astype(np.float32),np.clip((mS-lw)/cu*(CH_-3)+1,0,CH_-1).astype(np.float32),cv2.INTER_LINEAR); er=er*(1-ss(.2,.75,-lam+nz*.5)[...,None]*np.array([.24,.28,.30],np.float32)); c=c*(1-m[...,None])+er*m[...,None]
    over(c,INK,(1-ss(1.2,2.9,np.abs(mS-lw+3)))*(.5+.5*ss(.3,.5,fbm(H,W,30,seed+2,2)))*(al>.5)); over(c,INK,(1-ss(0,20*fs,mS-lw))*(mS>lw)*.22)
    # where one part of the arm lies over the other: a line and a small painted dark
    jump=(cv2.dilate(mS,np.ones((3,3),np.uint8))-cv2.erode(np.where(mS<0,1e6,mS),np.ones((3,3),np.uint8))>60)&(cv2.erode((mS>=0).astype(np.uint8),np.ones((5,5),np.uint8))>0); jl=blur(jump.astype(np.float32),1.1); over(c,INK,np.clip(jl*1.5,0,1)*.9); low=blur(jump.astype(np.float32),9)*(mS<se); over(c,DK*.7,np.clip(low*5,0,1)*.6)
    over(c,INK,inkline(al,seed)); mx=ss(0,60,mS); open_=ss(.0,1.,mS/70.+nz*.8+.15); al=al*np.where(mS<90,open_,1)
    wr(K2+name,c,al); wr(K2+name[:-4]+'_c.png',c,al*ss(-3,-1,mS-lw)); return dict(img=name,x=x0,y=y0)
def arms():
    """every pose of the right and the left arm that scene.py uses (poseF at 8 a second)"""
    import importlib.util as iu; sp=iu.spec_from_file_location('sc7','scenes/s07/scene.py'); m=iu.module_from_spec(sp); sp.loader.exec_module(m); out={}; done={}
    for i in range(int(8*11),int(8*19)+1):
        p=i/8; q=m.poseF(p); 
        for k,side in(('foreR',1),('foreL',-1)):
            v=q[k]; f,fs=(v[0],v[3]) if isinstance(v,tuple) else (v,1.); key=f'{k}_{f:.1f}_{fs:.3f}'
            if key not in done: done[key]=arm(f,fs,side,f'arm_{len(done):02d}.png',3 if side>0 else 6)
    json.dump(done,open(K2+'arms.json','w'),indent=0); print(len(done),'arms')
# ---------------------------------------------------------------- the chest is the scan itself
def torso():
    old=rgba('out/versions/s07_r1_0518/king2/robe.png'); H,W=old.shape[:2]; c=SRC[:H,:W,:3].copy(); al=old[...,3]; hs=cv2.cvtColor(c,cv2.COLOR_RGB2HSV); X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
    red=(((hs[...,0]<16)|(hs[...,0]>335))&(hs[...,1]>.62)&(hs[...,2]>.18)).astype(np.float32); bad=ss(.25,.6,blur(cv2.dilate(1-red,np.ones((5,5),np.uint8)),2.)); reg=np.maximum(ss(752,790,X)*ss(300,340,Y),1-ss(175,215,X)); reg=np.maximum(reg,ss(835,880,X)); bad=np.maximum(bad*reg,1-ss(.5,1.,SRC[:H,:W,3]))
    bad=np.maximum(bad,ss(770,800,X)*ss(320,350,Y)); bad=np.maximum(bad,(1-ss(185,215,X)))
    f=samp(520+(X-520)*.72+18*np.sin(Y/60.),420+Y*1.02); nz=fbm(H,W,24,4,3)-.5; f=f*(1-ss(.35,.6,(X-600)/420+nz*.5)[...,None]*np.array([.4,.5,.4],np.float32)); c=c*(1-bad[...,None])+f*bad[...,None]
    over(c,INK,inkline(al,11)*(Y<520)); yy=ss(-1,1,Y-(520+34*np.sin((X-318)/530*np.pi))); c=c*(1-yy[...,None])+old[...,:3]*yy[...,None]; wr(K2+'robe.png',c,al)
# ---------------------------------------------------------------- lap and train: the old drawing gives knees, valley and hem; the cloth is his own
def train():
    o=rgba('out/versions/s07_r1_0518/train_last.png'); H,W=o.shape[:2]; k=2.; rgb=o[...,:3]; al=o[...,3]; hs=cv2.cvtColor(rgb,cv2.COLOR_RGB2HSV); sat=hs[...,1]; val=hs[...,2]
    X=(np.arange(W)/k-W/k/2)[None].astype(np.float32)+0*al; Y=(np.arange(H)/k)[:,None].astype(np.float32)+0*al
    dark=ss(.42,.26,val) if False else 1-ss(.25,.42,val); cm=ss(.45,.6,cv2.morphologyEx(((sat>.60)&(val>.3)).astype(np.float32),cv2.MORPH_CLOSE,np.ones((19,19),np.uint8))); n,l,st,_=cv2.connectedComponentsWithStats((cm>.5).astype(np.uint8)); big=1+int(np.argmax(st[1:,4])); cm=blur((l==big).astype(np.float32),1.2)
    # width of the cloth at every height, so the folds open over the hips and run down the train
    rows=cm>.5; xs=np.arange(W)/k-W/k/2; lo=np.array([xs[r][0] if r.any() else -100 for r in rows],np.float32); hi=np.array([xs[r][-1] if r.any() else 100 for r in rows],np.float32); lo=blur(lo[:,None],60)[:,0]; hi=blur(hi[:,None],60)[:,0]; U=(X-lo[:,None])/(hi-lo)[:,None]*2-1
    wob=.05*np.sin(Y/210.+1)+.03*np.sin(Y/77.+X/160.); n1=fbm(H,W,420,5,2)-.5
    # over the knees the folds bow outwards from the belt, round each knee, and gather in the valley between them
    kn=ss(60,250,Y)*(1-ss(520,900,Y)); bow=.10*np.sin(U*np.pi*1.)*kn; sx=490+(U+wob+bow*-1.+n1*.16)*(620+0*Y); sy=400+Y*2.0+90*n1+55*np.cos(U*np.pi*2)*kn
    c=samp(sx,sy)
    # light and dark of the old drawing (its salmon and its red wash), as two washes with a brushed edge
    lum=np.where(cm>.5,rgb[...,1],0.45); g=blur((1-ss(.10,.24,rgb[...,1]))*(1-dark),3.); ink_=dark*cm; nz=fbm(H,W,22,9,3,2.2)-.5
    w1=ss(.35,.65,blur(g,9)+nz*.22); fade=.12+.88*(1-ss(430,640,Y)); c=c*(1-w1[...,None]*np.array([.42,.55,.45],np.float32)*fade[...,None])
    # the two knees come forward: bright tops, a dark round their sides, hatching that follows the round
    hat=np.zeros((H,W),np.float32); R=np.random.RandomState(4)
    for sg,(kx,ky) in((-1,(-158,372)),(1,(158,366))):
        r=np.sqrt(((X-kx)/128)**2+((Y-ky-34)/(118+0*Y))**2); dm=ss(1.02,.35,r+nz*.35) if False else 1-ss(.30,.98,r+nz*.45); dm=dm*(1-ss(ky+40,ky+170,Y)); c=c*(1-dm[...,None]*.46)+HI*(.80+.4*fbm(H,W,8,12,2)[...,None])*dm[...,None]*.46; top=(1-ss(.18,.42,np.sqrt(((X-kx+26)/110)**2+((Y-ky+34)/52)**2)+nz*.3)); c=c*(1-top[...,None]*.30)+PINK*top[...,None]*.30
        for a in np.arange(-150,-28,5.5) if True else ():
            aa=math.radians(a); t=np.linspace(0,1,8); rr=1.13-.24*t*R.uniform(.7,1.2); ph=aa+.05*t; px_=(kx+128*rr*np.cos(ph)+W/k/2)*k; py_=(ky+34+128*rr*np.sin(ph))*k
            if a<-118 and sg>0 or a>-62 and sg<0 or True: brush(hat,np.stack([px_,py_],1),3.0*(1-.7*t))
    lineA=ink_*(.30+.45*ss(.35,.6,fbm(H,W,60,21,2))); thin=blur(cv2.erode(ink_,np.ones((5,5),np.uint8)),1.1); over(c,INK,np.clip(thin*1.2,0,1)*(.45+.45*ss(.35,.6,fbm(H,W,60,21,2)))); over(c,DK,ink_*(1-np.clip(thin,0,1))*.45); over(c,INK,hat*.34*cm)
    er=np.clip(rgb*np.array([1.02,.95,.84],np.float32),0,1); 
    er=er*(1-(1-ss(70,230,Y+nz*60))[...,None]*np.array([.50,.56,.58],np.float32))          # under his arms the fur lies in shadow
    d=cv2.distanceTransform((cm>.5).astype(np.uint8),cv2.DIST_L2,5); out=er*(1-cm[...,None])+c*cm[...,None]; over(out,INK,(1-ss(2.,4.6,d+nz*3))*cm*.9)
    wr(C+'train_r2.png',out,al)
# ---------------------------------------------------------------- hands in the colour and the line of his face; the gold cuff without its zigzag
SKN=np.array([.83,.62,.47],np.float32); LN=np.array([.36,.22,.17],np.float32)
def face_grain(h,w,seed=2):
    q=cv2.cvtColor(cv2.imread('assets/cut/fool/motley/head.png',-1),cv2.COLOR_BGRA2RGBA).astype(np.float32)/255; return q
def hands():
    o=rgba('out/versions/s07_r1_0518/king2/fist.png'); c=o[...,:3]; l=c.mean(-1,keepdims=True); ln=1-ss(.24,.52,l[...,0]); fl=np.clip(SKN*(l/.70)**.9*np.array([1.06,1.0,.97],np.float32),0,1); red=np.clip((c[...,0]-c[...,1]-.22)*2.4,0,1); fl=fl*(1-red[...,None]*.45)+np.array([.86,.42,.33],np.float32)*red[...,None]*.45; h,w=l.shape[:2]; nz=fbm(h,w,20,5,3)-.5
    X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); d=ss(.55,.8,Y/h*.8+X/w*.2+nz*.5); fl=fl*(1-d[...,None]*np.array([.14,.22,.24],np.float32)); hat=np.zeros((h,w),np.float32); R=np.random.RandomState(3)
    for i in range(24): x=70+i*13; t=np.linspace(0,1,8); brush(hat,np.stack([x+34*t,880-i*4.5-70*t*R.uniform(.7,1.3)],1),6.*(1-.7*t))
    over(fl,LN,hat*.45); over(fl,LN*.85,ln*(.72+.28*ss(.3,.6,fbm(h,w,60,8,2)))); wr(K2+'fist_r2.png',fl,o[...,3])
    # an open hand in the same pen, seen from its back: it rests on the knee, reaches, lets go. fingers point down as in foreR_open.png (420 x 720), here at 3x of its hand
    F=3; w,h=420*F,380*F; c=np.zeros((h,w,3),np.float32)+SKN; al=np.zeros((h,w),np.float32); q=lambda L:[(x*F,y*F) for x,y in L]; line=np.zeros((h,w),np.float32); gr=fbm(h,w,9,3,3); GR=1+(grain(h,w,2.2,2)-1)*.75
    def lay(L,seed,lw=4.6*F,pink=None):
        nonlocal c,al,line
        m=fill(h,w,q(L)); f=SKN*(.90+.12*gr[...,None])*GR; 
        if pink: z=np.zeros((h,w),np.float32); cv2.circle(z,(int(pink[0]*F),int(pink[1]*F)),int(pink[2]*F),1.,-1); f=f*(1-blur(z,5*F)[...,None]*.5)+np.array([.86,.42,.33],np.float32)*blur(z,5*F)[...,None]*.5
        dsh=ss(.1,.5,blur(np.roll(m,(-7*F,-7*F),(0,1)),4*F)*0+1-np.roll(m,(-8*F,-9*F),(0,1))+(gr-.5)*.4); f=f*(1-dsh[...,None]*np.array([.18,.30,.32],np.float32)); line*=1-m; c=c*(1-m[...,None])+f*m[...,None]; al=np.maximum(al,m); z=np.zeros((h,w),np.float32); pen(z,q(L),lw,seed,True); z*=blur(al,1)>.3; line=np.maximum(line*(1-m*(z<.1)),z)
    # thumb, palm, four fingers (the forefinger is on the thumb's side, left)
    lay([(150,60),(120,96),(98,140),(84,182),(92,204),(112,204),(132,176),(158,146),(176,110)],1,pink=(96,186,12))
    fg=[((156,172),(136,268),18.5),((188,188),(178,304),19.5),((221,186),(224,296),19),((250,168),(266,256),16.5)]
    lay([(150,-20),(144,40),(136,96),(136,150),(144,190),(180,206),(222,204),(256,182),(266,140),(262,80),(250,30),(246,-20)],2)
    for i,((x0,y0),(x1,y1),r_) in enumerate(fg):
        dx,dy=x1-x0,y1-y0; L_=math.hypot(dx,dy); ux,uy=dx/L_,dy/L_; nx,ny=-uy,ux; pt=lambda a,b:(x0+ux*a*L_+nx*b*r_,y0+uy*a*L_+ny*b*r_); lay([pt(-.10,.95),pt(.2,1.05),pt(.5,.96),pt(.62,1.06),pt(.92,.88),pt(1.05,.45),pt(1.09,0),pt(1.05,-.45),pt(.92,-.88),pt(.62,-1.06),pt(.5,-.96),pt(.2,-1.05),pt(-.10,-.95),pt(-.2,0)],3+i,pink=(*pt(0.02,0),8))
        z=np.zeros((h,w),np.float32); pen(z,q([pt(.84,.5),pt(.80,0),pt(.84,-.5),pt(1.0,-.42),pt(1.03,0),pt(1.0,.42),pt(.84,.5)]),2.5*F,30+i); pen(z,q([pt(.50,.55),pt(.54,0),pt(.50,-.55)]),2.8*F,40+i); pen(z,q([pt(.03,.6),pt(-.02,0),pt(.03,-.6)]),2.6*F,50+i); line=np.maximum(line,z*.8)
    z=np.zeros((h,w),np.float32); [pen(z,q(L),3.*F,60+j) for j,L in enumerate(([(164,70),(158,120),(154,160)],[(196,96),(190,140),(186,172)],[(222,90),(220,140),(218,170)],[(118,150),(126,142),(134,140)]))]; line=np.maximum(line,z*.45); hat=np.zeros((h,w),np.float32)
    for i in range(22): y=20+i*7; t=np.linspace(0,1,7); brush(hat,np.stack([(262-3*(i%3)-30*t)*F,(y+9*t)*F],1),1.7*F*(1-.7*t))
    over(c,LN,hat*.4*al); over(c,LN*.85,blur(line,1.)*(.75+.25*ss(.3,.6,fbm(h,w,60,8,2)))); wr(K2+'open_r2.png',c,blur(al,1.)*ss(0,30,np.arange(h,dtype=np.float32)[:,None]+0*al))
    for n in('foreL','foreR'):
        o=rgba(f'assets/cut/fool/motley/{n}_open.png'); h,w=o.shape[:2]; y0,y1=358,396; xs=np.where(o[(y0+y1)//2,:,3]>.5)[0]; a,b=xs[0]-1,xs[-1]+2; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); band=ss(-1,1,Y-y0-2)*ss(-1,1,y1-Y)*ss(-1,1,X-a)*ss(-1,1,b-X); v=(Y-y0)/(y1-y0); au=np.array([.80,.58,.22],np.float32)*(.72+.42*np.sin(np.clip(v,0,1)*np.pi)[...,None])*(.86+.28*fbm(h,w,7,4,3)[...,None]); c=o[...,:3]*(1-band[...,None])+au*band[...,None]; ln=np.zeros((h,w),np.float32); [pen(ln,[(a,yy),((a+b)/2,yy+2),(b,yy)],2.6,i) for i,yy in enumerate((y0+3,y0+10,y1-9,y1-2))]; over(c,INK,ln*.85); pr=np.zeros((h,w),np.float32); [cv2.circle(pr,(int(a+(b-a)*(i+.5)/6),int((y0+y1)/2)),5,1.,-1,cv2.LINE_AA) for i in range(6)]; over(c,INK,blur(cv2.dilate(pr,np.ones((3,3),np.uint8)),.6)*.7); over(c,np.array([.95,.90,.78],np.float32),blur(pr,.6)); cut=o[...,3]*(Y<y1+1); wr(K2+n+'_sleeve.png',c,np.maximum(cut,band))
# ---------------------------------------------------------------- the Compass: its arc ends at the second leg however far it is open
def compass():
    D=C+'compass/'; rg=json.load(open(D+'rig.json')); a=rgba(D+'legA.png'); h,w=a.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32)-871,np.arange(h,dtype=np.float32)-52); th=np.degrees(np.arctan2(X,Y)); out={}
    for g in (0,4,12,17,22,27,29): lim=19.1-g+2.2; keep=np.maximum(1-ss(lim,lim+.25,th),(th<-12.5).astype(np.float32)); keep=np.where((Y<330)&(np.abs(X)<420),1,keep); wr(D+f'legA_{g}.png',a[...,:3],a[...,3]*keep); out[f'a{g}']=f'legA_{g}.png'
    rg['parts']['legA']['faces']=out; rg['parts']['joint']['scale']=1.75; os.makedirs(C+'compass_r2',exist_ok=True)
    for k in rg['parts'].values():
        k['img']='../compass/'+k['img']
        if 'faces' in k: k['faces']={q:'../compass/'+v for q,v in k['faces'].items()}
    json.dump(rg,open(C+'compass_r2/rig.json','w'),indent=1)
if __name__=='__main__':
    for n in(sys.argv[1:] or ['torso','train','arms','hands','compass']): globals()[n]()
