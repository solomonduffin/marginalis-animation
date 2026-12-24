"""s25 THE DEMONS' HOUR, 19 s: all that he forced into order is carried off to hell, one thing after another.
The shell slides off | the hellmouth lands across the canal, opens | the devils in single file: a hat at every step | a tree, like a carrot | the field, like a carpet | the many-headed one blows out the light | the golden king is eaten | the crown | he has seen it | the shell.
land.py: the ruled land; beast.py: the hellmouth and the light; base.py: tools; here: who does what, when."""
import sys,os,math; sys.path.insert(0,'scenes/s25')
from base import *
from land import *
from beast import *
# ---------------------------------------------------------------- the clock (seconds; everything on eighths)
LOOK,LANDS,FILE,TREE,ROLL=1.75,2.375,4.25,6.25,7.625
FACE,PROC,TIP,SLIP=9.5,11.875,12.5,12.875
SNAP,CROWN,HIM,DUR=13.75,14.5,15.75,19.0
import beast; beast.CLOCK.update(LAND=LANDS,OPEN=2.75,SNAP=SNAP,CHEW=14.0,SPIT=CROWN,DARK=FACE+1.625,END=DUR,ROLL=ROLL,HATS=FACE)
def setup(S):
    setup_base(S); setup_land(S)
# ---------------------------------------------------------------- the people of the ruled land
LINE=[('vil_pointer',-235),('vil_pilgrim',-345),('vil_rosegown',-455),('vil_yellow',-675),('vil_orange',-785),('vil_green',-895)]; T0=FILE+.25
HATT=[T0+(-235-x)/440. for _,x in LINE]                # when the basket devil comes to each of them: one step, one hat
def people(S,t,p):
    """they stand in line in their red hats; the mouth lands and they jump; the hats are taken: they have their own hair again"""
    y=300.; h=240.; up=p>=LOOK; j=pick(p,[(0,0),(LANDS,-54),(LANDS+.125,-70),(LANDS+.25,-16),(LANDS+.375,0)])
    def fn():
        for i,(n,x) in enumerate(LINE):
            P=S.V_[n]; a=dict(head=-13,torso=-5) if up else {}; v=p-HATT[i]; f='calm' if p<LOOK else 'shock'
            if LANDS<=p<LANDS+.25: a=dict(root=(0,0,0),head=10,armL=30,armR=-30)
            elif p>=LANDS+.25: a=vm.TREMBLE(P,p if p<FILE else FILE,i); f='scared'
            if v>=0: f='shock' if v<.5 else 'happy'; a={k:b*(.5 if v<.125 else .9) for k,b in P.rig.get('up',{}).items() if k in('armR','foreR','head')}
            P.draw(x,y+j*(1+.15*(i%2)),h,t=p,pose=a,face=f,show=('order',) if v<0 else (),seed=50+i,jitter=.4)
    for i,(n,x) in enumerate(LINE): foot(S,x,y-2,96*(1+j/200))
    figs(S,t,fn,off=(5,8),drop=.3,amb=.94,own=.6)
def coming(S,t):
    """its shadow on the canal, before it lands"""
    u=clamp((t-LANDS+.5)/.5)
    if 0<u and t<LANDS: S.points([(MX-250,GY-30)],[(1900*u,330*u)],(.01,.0,.03,.75*u))
# ---------------------------------------------------------------- the devils, in single file, in step
GX=-500.                                               # the green one is the last; he stops at the tree
def file_x(i,p): return -130.-440*(p-T0)+(0,250,420)[i]
def step2(p): return int(math.floor((p-FILE)*4+1e-6))%2
def member(S,i,p):
    """a function that draws him, and where he stands"""
    x=file_x(i,p); st=step2(p); stop=i==2 and x<=GX; x=GX if stop else x; u=clamp((-60-x)/90.); y=lerp(352,474,u)-(0 if stop else 10*st); k=lerp(.88,1.,u)
    if x<-1300: return None
    if i==1: return x,y,lambda:blackdevil(S,x+20,y+8,410*k,(-.85 if st else .75),-4)
    if i==2: return x,y,lambda:S.stocking.draw(x,y,398*k,t=p,pose=dict(legL=14 if st else -6,legR=-14 if st else 6,tail=10 if st else -10,arms=-6),face='happy',seed=31)
    return x,y,lambda:basketdevil(S,x,y,500.*k,p,st)
def basketdevil(S,x,y,H,p,st):
    """at every step one hat: fist on it, over the shoulder into the tub"""
    v=p-T0; k=int(math.floor(v*4+1e-6)); w=v*4-k; has=any(abs(p-q)<.01 for q in HATT); fly=any(abs(p-.125-q)<.01 for q in HATT); n=sum(p>=q+.25-.01 for q in HATT); ro=-7 if has else 6 if fly else -1
    a=math.radians(ro); R=lambda dx,dy:(x+dx*math.cos(a)-dy*math.sin(a),y+dx*math.sin(a)+dy*math.cos(a)); bx,by=R(.19*H,-.70*H)
    for m in range(n): S.sprite('assets/cut/cast/hat_of_order.png',bx+(-22,20,-4,14,-14,4)[m],by-62-12*m,w=84,rot=ro+(-14,12,-4,9,-8,3)[m])
    S.sprite('assets/cut/cast/tub.png',bx,by,w=140,rot=ro,anchor=(.5,.5)); dev(S,'d1',x,y,H,1. if st else .55,rot=ro,flip=True)
    if has or fly: X,Y=R(-.21*H,-.80*H) if has else R(.06*H,-1.03*H); S.sprite('assets/cut/cast/hat_of_order.png',X,Y,w=84,rot=-8 if has else 40,anchor=(.5,.5))
def file_in(S,p): [q[2]() for q in(member(S,i,p) for i in(2,1,0)) if q and q[0]>-90]
def file_out(S,t,p):
    for i in(2,1,0):
        if i==2 and p>=TREE: continue
        q=member(S,i,p)
        if q and q[0]<=-90: foot(S,q[0],q[1],130); figs(S,t,q[2],off=(16,18),drop=.5,edge=1.2,own=1.,amb=1.18)
# ---- (1) the tree, like a carrot
#      u     tree up  turn of tree  lean of the devil  face
TP=[(0,0,0,0,'effort'),(.125,-8,-2,8,'effort'),(.25,-3,0,2,'effort'),(.375,-60,-3,12,'effort'),(.5,-168,4,15,'happy')]; OUT,THROW=.375,.875
def tree(S,t,p):
    """he takes hold | tugs | out it comes, with a root | holds it up | over the shoulder"""
    u=p-TREE; T_=[q for q in TP if u>=q[0]-1e-6][-1]; up,tr,ln,fc=T_[1:] if u>=0 else (0,0,0,'happy'); h=398.; y=474.; arms=pick(u,[(0,8),(OUT,-8),(OUT+.125,-14),(THROW,-34),(THROW+.125,-46)]); fly=u>=THROW+.125
    if u>=THROW: ln=pick(u,[(THROW,20),(THROW+.125,24),(THROW+.375,10)])
    pose=dict(legL=14,legR=-12,tail=pick(u,[(0,-14),(OUT,20)]),arms=arms,head=-ln*.5); M=S.stocking.solve(GX,y,h,pose,False,ln,1.,1.,31,p); fx,fy=S.stocking.point(M,'arms',50,67)
    TX=TREEX; ty=446.
    def tr_(x,y,r): S.sprite(S25+'root.png',x,y-14,h=150,rot=r,anchor=(.5,.0)) if up<-20 or fly else None; S.sprite(TREEP,x,y,h=TREEH,rot=r,anchor=(.5,1),edge=.5)
    def rel(X,Y,r):          # the tree turning round the middle of its trunk
        a=math.radians(r); d=np.array([0,130.]); return X-d[1]*math.sin(a),Y+d[1]*math.cos(a),r
    if u<THROW: spot=(TX,ty+up,tr)
    elif u<THROW+.125: spot=rel(fx+20,fy-60,58)
    else:
        k=pick(u-THROW,[(.125,(-330,-60,118)),(.25,(-90,-40,172)),(.375,(110,90,214)),(.5,(330,200,240))]); spot=rel(*k)
    if u>=OUT: S.points([(TX,ty+2)],[(120,26)],(.015,.005,.02,.95)); 
    foot(S,GX,y,130)
    return spot,tr_,lambda:S.stocking.draw(GX,y,h,t=p,pose=pose,face=fc,rot=ln,seed=31),fly,lambda:S.stocking.draw(GX,y,h,t=p,pose=pose,face=fc,rot=ln,seed=31,hide=tuple(k for k in S.stocking.parts if k!='arms'))
# ---- (2) the field, like a carpet. The roll lies across the picture into the depth
RZ0,RZ1,RR=1.40,2.55,232.
def rollx(p): return keys(p-ROLL,[(0,-1600),(1.375,-520)],lambda v:v)
def bare(S,t,X):
    """the skin of the page, where the field was"""
    w=lambda X_,Z:(X_/Z,HZ+H0/Z); zs=np.linspace(RZ0,RZ1,7); xs=np.linspace(0,1,14); g=np.array([[w(lerp(-3300,X,a),z) for a in xs] for z in zs]); uv=np.stack([g[...,0]/2100+.7,g[...,1]/1180+.2],-1)
    def ground():
        S.mesh('assets/cut/page/vellum.png',g,uv=uv,shade=np.linspace(.80,.62,7)[:,None]*np.ones((1,14)))
        for z in np.linspace(RZ0,RZ1,10)[1:-1]: a,b=w(-3300,z),w(X,z); S.draw2d(lambda c,a=a,b=b:c.drawLine(a[0],a[1],b[0],b[1],skia.Paint(Color=0x55703020,StrokeWidth=1.6,AntiAlias=True)))
    figs(S,t,ground,drop=0,edge=0,floor=True)
def carpet(S,t,p):
    X=rollx(p); ang=(X+1600)/RR; w=lambda X_,Z,h=0.:(X_/Z,HZ+(H0-h)/Z)
    bare(S,t,X)
    S.points([w(X-30,1.7),w(X-20,2.2)],[(560,70),(380,44)],(.02,.0,.03,.55))
    # its side: the strip of the cylinder that we see (it lies left of the middle, so we see its top and its right side)
    th=np.radians(np.linspace(-8,196,22)); zz=np.linspace(RZ0,RZ1,8); G=np.zeros((8,22,2)); U=np.zeros((8,22,2)); sh=np.zeros((8,22))
    for i,z in enumerate(zz):
        for j,a in enumerate(th): cx,cy=w(X,z,RR); G[i,j]=(cx+math.cos(a)*RR/z,cy-math.sin(a)*RR/z); U[i,j]=(((-a+ang)*RR/236./7.)%14*1.,1-(z-1)/.262/7.*1.); sh[i,j]=.55+.62*max(0,math.sin(a))**.8
    U[...,0]=(U[...,0]-U[...,0].min())*1.; U[...,0]=U[...,0]+(ang*RR/236./7.)%(2/7.)*0
    # keep the texture on the picture: move it by whole pairs of fields
    s0=(ang*RR/236.)%2/7.; U[...,0]=(-(np.degrees(th)-196)/204*(204/57.3*RR/236.)/7.)[None]*1.+(2/7.-s0); U[...,0]=np.clip(U[...,0],0.,.985); U[...,1]=np.clip(U[...,1],0,1)
    def side(): S.mesh(S25+'field_top.png',G,uv=U,shade=sh)
    cx,cy=w(X,RZ0,RR); r=RR/RZ0
    def run(i,n,z,dx):
        P=S.V_[n]; x,y=w(X+dx,z,2*RR); h=402./z; q=vm.VWALK(P,p,h,rate=2.0,ph=i*2.1,amp=1.25); u=P.rig.get('up',{}); q.update({k:v*.55 for k,v in u.items()}); P.draw(x,y+8,h,t=p,pose=q,face='shock',show=(),flip=True,seed=70+i,jitter=.4)
    def push(n,z,dx,h,lean): 
        x,y=w(X-RR-dx,z); st=int(p*4)%2; foot(S,x,y,h*.3); figs(S,t,lambda:dev(S,n,x,y-(8 if st else 0),h,1. if st else .5,rot=lean),off=(14,16),drop=.45,edge=1.2,own=1.,amb=1.15)
    push('d8',2.15,64,300,10)
    figs(S,t,lambda:(run(2,'vil_pilgrim',2.35,10),run(1,'vil_yellow',1.93,-14)),drop=0)
    figs(S,t,side,off=(20,14),drop=.4,rw=8.,own=.8,amb=1.1)
    figs(S,t,lambda:S.sprite(S25+'roll_end.png',cx,cy,w=2*r,rot=math.degrees(ang)),drop=0,rw=8.,own=.8,amb=1.1)
    figs(S,t,lambda:run(0,'vil_green',1.56,14),drop=0)
    push('d10',1.40,96,452,9)
# ---------------------------------------------------------------- the many-headed one
LU=[(0,-300,1.3),(.375,-250,1.7),(.5,-185,2.3),(.625,-120,3.05)]
def close_devil(S,t,p):
    """he turns to us | sniffs | comes nearer, nearer | stands quite still | blows"""
    u=p-FACE
    if u<0: return
    x,z=[(b,c) for a,b,c in LU if u>=a-1e-6][-1]; dk=darkness(t); sn=pick(u,[(0,0),(.125,-7),(.25,0),(.375,-5)]); near=u>=.625; blow=u>=1.625
    if not near:
        h=940*z; X=x; Y=[840,1010,1330][[1.3,1.7,2.3].index(z)]; sx=.45 if u<.125 else 1.
        def fn(): S.giant.draw(X,Y,h,t=p,pose=dict(head=sn,crown=-sn*.4,armL=8,armR=-8),face='calm',seed=90,jitter=.3)
        foot(S,X,Y,h*.25); figs(S,t,fn,off=(30,24),drop=.4,amb=.72)
    else:
        s=.86; cx,cy=x,204.; s*=pick(u,[(0,.96),(.75,1.),(1.5,1.03),(1.625,1.05),(1.75,1.03)]); cy+=pick(u,[(0,10),(.75,0),(1.5,-16),(1.625,8),(1.75,4)]); ro=pick(u,[(0,-2),(.75,0),(1.5,-2.5),(1.625,1.5),(1.75,1)])
        figs(S,t,lambda:S.sprite(S25+('luc_blow.png' if blow else 'luc.png'),cx,cy,scale=s,rot=ro,anchor=(722/1590,1800/2220)),off=(40,30),drop=.38,amb=.60,rw=9.)
        open_=True; k=clamp((u-.625)/.4)
        if open_ and not S.cpu:
            r=math.radians(ro)
            for ex,ey in((555,1685),(912,1672)): dx,dy=(ex-722)*s,(ey-1800)*s; E=(cx+dx*math.cos(r)-dy*math.sin(r),cy+dx*math.sin(r)+dy*math.cos(r)); S.points([E,E],[(230*s,200*s),(74*s,70*s)],[(1.5,.34,.05,.42*k),(2.4,1.0,.25,.62*k)],blend='add')
        if blow and u<2.125: breath(S,t,u-1.625,(cx,cy+212*s))
def breath(S,t,u,o):
    """his breath: three curls of smoke towards us"""
    for i in range(4): v=clamp(u/.5-.10*i); S.sprite(f'assets/cut/s10/smoke{i}.png',o[0]+(-1,1,-.4,.5)[i]*150*v,o[1]+(30,20,90,70)[i]*v,scale=.12+1.5*v,rot=60*i+50*v,opacity=.30*min(1,v*5)*(1-v)**.8,flat=.75,flatcol=(.42,.30,.42),edge=0)
# ---------------------------------------------------------------- the golden king
BF=[('d9',-390,1),('d4',-215,1),('d8',150,0),('d10',330,0)]; BB=[('d5',-300,0),('d3',-120,1),('d1',55,0),('d5',250,0)]
def procession(S,t,p):
    u=p-PROC; X=-690+220*clamp((min(p,TIP-.125)-PROC)/(TIP-.125-PROC))-(1500*max(0,p-SNAP-.25) if p>=SNAP+.25 else 0); go=p<TIP-.125; st=int(math.floor(u*4+1e-6))%2 if go or p>=SNAP+.25 else 1; 
    if X<-1900: return
    tip=pick(p,[(0,0),(TIP,7),(TIP+.125,16),(TIP+.25,25),(TIP+.375,29),(SNAP,20),(SNAP+.125,6),(SNAP+.25,0)]); a=math.radians(tip); PX,PY=X+330,190.                 # it turns about its front end
    R=lambda dx,dy:(PX+(dx-330)*math.cos(a)-dy*math.sin(a),PY+(dx-330)*math.sin(a)+dy*math.cos(a)); bob=-7*st if go or p>=SNAP+.25 else 0
    def bearers(L,y,h,tn):
        for i,(n,dx,fl) in enumerate(L):
            x=X+dx; q=R(dx,0); lift=max(0.,PY-q[1]) if p>=TIP else 0; foot(S,x,y,h*.28); dev(S,n,x,y+bob,h+lift*.55,1. if st else .45,flip=bool(fl),tint=tn,rot=6 if p>=TIP and dx<0 else 0)
    jump=pick(p,[(0,0),(SNAP,-26),(SNAP+.125,-34),(SNAP+.25,0)])
    def back(): bearers(BB,446+jump,300,(.42,.40,.46)); beam(S,R(-420,-6),R(360,-6),16,(.40,.26,.18))
    def front(): beam(S,R(-430,26),R(360,26),20,(.78,.50,.30)); bearers(BF,482+jump,322,(1,1,1))
    def litter():
        for yy,w_,h_,c in((8,520,24,(.80,.50,.26)),(-26,440,44,(.70,.20,.16)),(-54,430,16,(.95,.62,.28))): q=R(0,yy+bob); b=S.tex('assets/cut/s02/beam.png'); S.sprite(b,*q,scale=1,sx=w_/b.size[0],sy=h_/b.size[1],rot=tip,tint=c)
    figs(S,t,back,drop=0,edge=.5); figs(S,t,litter,drop=0); 
    if p<SLIP: x,y=R(0,-60+bob); figs(S,t,lambda:king(S,x,y,tip+(1.4 if st and go else 0)),drop=.4,gold=1.)
    figs(S,t,front,off=(12,14),drop=.4,edge=1.2,own=.8)
KH=500.
def king(S,x,y,rot): k=KH/1126.8; S.sprite('assets/cut/s08/bk/col_1.png',x,y,scale=k,rot=rot,anchor=(357/816,1182/1224),glint=.25)
#      time after SLIP: feet x, y, turn
KS=[(0,-372,196,12),(.125,-260,236,-22),(.25,-120,270,-58),(.375,120,284,-76),(.5,390,298,-80),(.625,500,300,-80)]
def king_in(S,p):
    """his feet slip on the tilted litter; feet first into the jaws, upside down, the face last"""
    u=p-SLIP
    if u<0 or p>=SNAP+.125: return
    _,x,y,r=[q for q in KS if u>=q[0]-1e-6][-1]; king(S,x,y,r)
CR=[(0,-180,310,76,20),(.125,-280,190,104,-80),(.25,-370,250,136,-190),(.375,-440,470,168,-290),(.5,-485,420,188,-345),(.625,-520,494,208,-372)]; SP=.75
def crown(S,t,p):
    """spat out: it flies, bounces, rolls to the front, spins, falls over"""
    u=p-CROWN
    if u<0: return
    sx,sy,dy=1.,1.,0
    if u<SP: _,x,y,w,r=[q for q in CR if u>=q[0]-1e-6][-1]
    elif u<SP+.25: x,y,w,r=-530,496,214,[8,-6,5,-10,12][1+int((u-SP)*8+.01)%5]; sx=(1.,.45,.16,.6,1.)[1+int((u-SP)*8+.01)%5]
    else: x,y,w=-545,502,220; r=(38,82,96,92)[min(3,int((u-SP-.25)*8+.01))]; sx=(1,.9,.62,.66)[min(3,int((u-SP-.25)*8+.01))]
    foot(S,x,506,w*.7); figs(S,t,lambda:S.sprite('assets/cut/fool/motley/crown.png',x,y-w*.28,w=w,sx=sx,rot=r,gild=.8,glint=.8,bright=1.25),off=(8,10),drop=.4,gold=1.5,L=(S.L[0]*.2,60.),k=.85,own=1.)
# ---------------------------------------------------------------- him, near
def him(S,t):
    """on his broken tower. shock; and his hand goes to his own crown"""
    p=step(t); u=p-HIM; S.camera(0,0,0,1.); L=S.project(1150,760); fire=.95+.08*math.sin(t*7)
    with S.group(keep=True) as g:
        S.sprite(S.sky3,-150,-60,w=2500,glint=.3)
    grade(S,g,L,.42*fire,.78,0.,hy=-900.)
    small(S,-560,-250,150,t,amb=(.62,.52,.62))
    with S.group(keep=True) as g:
        for x in(-700,0,700): S.sprite('assets/cut/s06/town3.png',x,560,w=760,anchor=(.5,1))
    grade(S,g,L,.55*fire,.82,0.,hy=-900.)
    with S.group(keep=True) as g: S.sprite(S.twb,60,-20,w=1900,anchor=(.5,0))
    grade(S,g,L,.7*fire,.5,.4)
    P=S.fool; H=1850.; X,Y=30,1500; B=[dict(t=0,pose=dict(torso=6,head=-7,crest=10,armL=34,foreLo=60,armR=-30,foreRo=-40),face='shock',swap={'eyes':'wide'}),dict(t=1.0,pose=dict(torso=3,head=3,crest=-8),face='shock',swap={'eyes':'wide'},mv=3)]
    a=beats(p-HIM,B,seed=5); q=dict(a['pose']); k=pick(u,[(0,0.),(1.0,.4),(1.125,.8),(1.25,1.)])
    for n in('armL','foreLo','armR','foreRo'): q[n]=B[0]['pose'][n]
    if k>0: M=P.solve(X,Y,H,q,True,0,1.,1.,2,p); to=P.point(M,'crown',60,330); r=reach(P,X,Y,H,q,True,0,2,p,'L',to,True,1,k=1.15); q.update({n:mix_(q[n],v,k) for n,v in r.items()})
    figs(S,t,lambda:P.draw(X,Y,H,t=p,pose=q,face=a['face'],swap=a['swap'],show=('robe','crown','openL','openR'),flip=True,seed=2,sleeves='front',jitter=.4,parts_fx=dict(crown=dict(glint=.5))),off=(24,20),drop=.45,L=L,k=1.25*fire,dk=.12,rw=9.,amb=1.30,own=1.)
    with S.group(keep=True) as g: S.sprite(S.twf,60,-20,w=1900,anchor=(.5,0))
    grade(S,g,L,.8*fire,.5,.4)
    S.post.update(vig=.34,vcol=(.16,.06,.12),bloom=.40,paper=.28,sat=1.05)
# ---------------------------------------------------------------- the shots
def view(t):
    if FILE<=t<ROLL: return -430,152,1.40
    if ROLL<=t<FACE: return -425,14,.985
    return 0,0,1.
def wide(S,t):
    p=step(t); cx,cy,zm=view(t); S.camera(cx,cy,0,zm); [shake(S,t,a,b) for a,b in((LANDS,20),(SNAP,12))]; S.L=S.project(MX-190,60)
    sky(S,t); small(S,-452-(520 if ROLL<=t<FACE else 0),-330,78,t,glow=lambda q:1-.72*darkness(q),amb=(.60,.50,.62)); ground(S,t,p)
    if ROLL<=t<FACE: pass
    elif t>=FACE: bare(S,t,-520.)
    if t<ROLL: people(S,t,p)
    coming(S,t); fly=False
    if TREE<=p<ROLL: spot,tr_,man,fly,arm=tree(S,t,p)
    def inside():
        if FILE<=p<TREE: figs(S,t,lambda:file_in(S,p),drop=0,edge=1.1,inmouth=True,own=.7)
        if fly and spot[0]>-60: figs(S,t,lambda:tr_(*spot),drop=0,edge=1.,inmouth=True)
        if SLIP+.375<=p<PROC+9: figs(S,t,lambda:king_in(S,p),drop=0,edge=1.,gold=1.,inmouth=True)
    if p>=LANDS-.375: mouth(S,t,p,inside)
    if t<TREE: standing_tree(S,t)
    if FILE<=p<ROLL: file_out(S,t,p)
    if TREE<=p<ROLL:
        if p-TREE<THROW: figs(S,t,man,off=(16,18),drop=.5,edge=1.2,own=1.,amb=1.18); figs(S,t,lambda:tr_(*spot),off=(12,12),drop=.4,own=.9,amb=1.1); figs(S,t,arm,drop=0,own=1.,amb=1.18)
        else:
            if not(fly and spot[0]>-60): figs(S,t,lambda:tr_(*spot),off=(16,18),drop=.4,own=.9,amb=1.1)
            figs(S,t,man,off=(16,18),drop=.5,edge=1.2,own=1.,amb=1.18)
    if ROLL<=t<FACE: carpet(S,t,p)
    if FACE<=t<PROC: close_devil(S,t,p)
    if t>=PROC:
        procession(S,t,p)
        if SLIP<=p<SLIP+.375: figs(S,t,lambda:king_in(S,p),drop=.3,gold=1.)
        crown(S,t,p)
    k=darkness(t); S.post.update(vig=.30+.16*k,vcol=(.14,.05,.14),bloom=.42,paper=.28,sat=1.06)
def draw(S,t):
    if t>=HIM: him(S,t)
    else: wide(S,t)
    shell(S,t,DUR)
