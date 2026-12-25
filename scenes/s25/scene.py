"""s25 THE DEMONS' HOUR, 23 s: all that he forced into order is carried off to hell, one thing after another.
The shell slides off | the hellmouth lands across the canal, opens | three red caps, carried into the fire | a tree, like a carrot, thrown after them; the jaws shut on it | quiet: one house, one lit window, a shadow grows over it | the many-headed one blows out the hole in the sky | the golden king is eaten | the crown | his face: mine is next | the shell.
land.py: the ruled land; beast.py: the hellmouth and the light; base.py: tools; here: who does what, when."""
import sys,os,math; sys.path.insert(0,'scenes/s25')
from base import *
from land import *
from beast import *
import land as LN
# ---------------------------------------------------------------- the clock (seconds; everything on eighths)
LOOK,LANDS,FILE,TREE,SHUT=1.375,2.25,3.875,6.375,8.125
QUIET,FACE,PROC,TIP,SLIP=8.875,11.875,14.625,15.125,15.5
SNAP,CROWN,HIM,DUR=16.625,17.375,18.75,23.0
BLOW=FACE+1.75; OUT_=BLOW+.375           # he blows; the hole goes out
import beast; beast.CLOCK.update(LAND=LANDS,OPEN=LANDS+.25,SNAP=SNAP,CHEW=SNAP+.25,SPIT=CROWN,DARK=OUT_,END=DUR,SWALLOW=SHUT,BACK=QUIET+.125)
def setup(S):
    setup_base(S); setup_land(S)
def hole(t):
    """how bright the hole in the sky burns: it is blown out like a candle and stays out"""
    return keys(t,[(BLOW+.04,1.),(BLOW+.12,.62),(BLOW+.18,.95),(BLOW+.27,.40),(BLOW+.31,.60),(OUT_+.04,.03),(DUR,.03)]) if t>BLOW else 1.
def dead(t): k=1-hole(t); return (lerp(.60,.34,k),lerp(.50,.16,k),lerp(.62,.17,k))
# ---------------------------------------------------------------- the people of the ruled land
LINE=[('vil_green',-150),('vil_orange',-366),('vil_yellow',-582),('vil_rosegown',-790)]; PH=300.; PY=458.
HATT=[FILE+.375+.625*i for i in range(3)]+[99.]; RUN=HATT[2]+.375
HANDS=dict(vil_green=dict(armL=115,foreL=130,armR=-120,foreR=-125,head=4),vil_orange=dict(armR=-46,head=-6),vil_yellow=dict(armL=130,foreL=125),vil_rosegown=dict(armR=-46))
def people(S,t,p):
    """they stand in line in their red caps; the mouth lands and they jump; three caps are taken; then all of them run"""
    j=pick(p,[(0,0),(LANDS,-54),(LANDS+.125,-70),(LANDS+.25,-16),(LANDS+.375,0)]); L=[]
    for i,(n,x) in enumerate(LINE):
        P=S.V_[n]; v=p-HATT[i]; y=PY; fl=False; f='calm'; a=dict(head=-13,torso=-5) if p>=LOOK else {}
        if LANDS<=p<LANDS+.25: a=dict(head=10,armL=30,armR=-30); f='shock'
        elif p>=LANDS+.25: a=vm.TREMBLE(P,min(p,FILE),i); f='shock'
        if 0<=v<.25: a=dict(head=8,torso=3)                       # the fist is on the cap: he ducks
        if v>=.25: a=dict(HANDS[n]); a['root']=(0,0,0)            # no cap: his hand goes to his own hair
        if p>=RUN:
            u=p-RUN; fl=True; q=vm.VWALK(P,p,PH,rate=2.6,ph=i*1.3,amp=1.3); q.update({k:w for k,w in a.items() if k.startswith(('arm','fore'))}); a=q; x-=60+1150*u; f='scared'
        L.append((n,x,y+j*(1+.15*(i%2)),dict(pose=a,face=f,flip=fl,show=('order',) if v<.25 else (),seed=50+i,jitter=.4)))
    for n,x,y,k in L: foot(S,x,PY-2,120*(1+j/200))
    figs(S,t,lambda:[S.V_[n].draw(x,y,PH,t=p,**k) for n,x,y,k in L[::-1]],off=(5,8),drop=.34,amb=1.36,own=.95)
def coming(S,t):
    """its shadow on the canal, before it lands"""
    u=clamp((t-LANDS+.5)/.5)
    if 0<u and t<LANDS: S.points([(MX-250,GY-30)],[(1900*u,330*u)],(.01,.0,.03,.75*u))
# ---------------------------------------------------------------- (1) three caps
def cap(S,x,y,w=104,rot=0.): S.sprite('assets/cut/cast/hat_of_order.png',x,y,w=w,rot=rot,anchor=(.5,.62))
BH=500.
GOES=HATT[2]+.5; INTO=GOES+.25          # with the full tub he turns round; from INTO on he is between the teeth
def capdevil(S,t,p):
    """he goes along behind the line, bends over each of them, takes hold of the cap, lifts it off, into the tub on his back"""
    C=[x+203 for _,x in LINE[:3]]; i=sum(p>=q-1e-6 for q in HATT)-1; u=p-HATT[i] if i>=0 else -1; st=int(math.floor(p*8+.5))%2; walk=False; bow=0; n=max(0,i); g=1
    if i<0: x=lerp(C[0]+90,C[0]-40,clamp((p-FILE)/.25)); walk=True
    elif u<.25: x=C[i]; bow=1
    elif p>=GOES: x=C[i]-52+(150,300,470)[min(2,round((p-GOES)*8))]; n+=1; g=-1; walk=True      # the tub is full: he turns round and carries it into the fire
    elif u<.375 or i==2: x=C[i]-52; n+=u>=.375
    else: x=lerp(C[i]-70,C[i+1]-20,clamp((u-.375)/.25)); walk=True; n+=1
    ro=-16 if bow else -3*g; Hq=BH*(.93 if bow else 1.); y=436.-(12 if walk and st else 0)-30*(p>=INTO); a=math.radians(ro); R=lambda dx,dy:(x+g*dx*math.cos(a)-dy*math.sin(a),y+g*dx*math.sin(a)+dy*math.cos(a))
    if p<INTO: foot(S,x,440,150)
    def fn():
        bx,by=R(.20*BH,-.68*Hq)
        for m in range(n): fl=m==n-1 and .375<=u<.5; cap(S,bx+(-20,18,-2)[m],by-62-14*m-58*fl,100,ro+(-14,12,-4)[m]-24*fl)
        S.sprite('assets/cut/cast/tub.png',bx,by,w=150,rot=ro,anchor=(.5,.5)); 
        if i>=0 and .25<=u<.375: X,Y=R(-.243*BH,-.735*Hq); cap(S,X,Y+30,w=112,rot=6)
        dev(S,'d1',x,y,Hq,(1. if st else .4) if walk else .7,rot=ro,flip=g>0)
    figs(S,t,fn,off=(16,18),drop=.5,edge=1.2,own=1.,amb=1.45)
def caps(S,t,p):
    tree_row(S,t,(0,1,2))
    if p<INTO: capdevil(S,t,p)
    people(S,t,p)
def tub(S,t,p):
    """in the fire: he has set it down there, the three caps on top; it chars"""
    v=clamp((p-TREE-.25)/1.4); c=tuple(lerp(1.,q,v) for q in(.30,.20,.20)); x,y=236,262
    def fn():
        for m in range(3): S.sprite('assets/cut/cast/hat_of_order.png',x+(-24,22,-2)[m],y-70-15*m,w=112,rot=(-14,12,-4)[m],anchor=(.5,.62),tint=c)
        S.sprite('assets/cut/cast/tub.png',x,y,w=172,rot=5,anchor=(.5,.5),tint=c)
    figs(S,t,fn,drop=0,edge=1.,own=1.,amb=1.3)
# ---------------------------------------------------------------- (2) the tree, like a carrot. Both his fists are round the trunk all the time
GH=470.; GRIP=178.
#    u    torso arms  lean  tree     grip   hop  face        (tree: its turn; the trunk stays in his fists)
TP=[(0.,  -44, -12,  0,   0,   None,  0,'effort'),(.25, -47, -16, -3,  -4,  None,  0,'effort'),(.375,-38,  -6,  4,   3,   None, 0,'effort'),(.5,  -10,  12,  8,  14,   GRIP, 6,'effort'),(.625,  4,  30,  8,  22,   GRIP,16,'happy'),
    (1.125,-6,  40, -3,   4,   GRIP, 6,'happy'),(1.25,  8,  84, 12,  66,   GRIP, 4,'happy'),(1.375, 6, 118, 18, 104,   GRIP, 0,'happy'),(1.5,   2,  96, 12, None, None, 0,'happy')]
FLY=[(1.5,(-20,-60,146)),(1.625,(200,-10,196)),(1.75,(330,130,214))]
def pits(S,t): [pit(S,t,x,TY) for x,_ in TREES]          # later: the whole row is gone
def pit(S,t,x,y):
    """where a tree has been pulled out: a hole with clods of earth round it"""
    def fn(c):
        c.drawOval(skia.Rect.MakeLTRB(-62,-17,62,17),skia.Paint(AntiAlias=True,Color=skia.Color(12,6,10)))
        for i in range(26):
            a=i/26*2*math.pi+.2*rnd('pa',i,x); r=1.02+.16*rnd('pr',i,x); X,Y=66*r*math.cos(a),19*r*math.sin(a); w=8+10*rnd('pw',i,x)+(5 if math.sin(a)>0 else 0); k=skia.Path(); N=7
            for j in range(N): b=j/N*2*math.pi; q=w*(.75+.5*rnd('pq',i,j,x)); v=(X+q*math.cos(b),Y-w*.25+q*.62*math.sin(b)); k.moveTo(*v) if j==0 else k.lineTo(*v)
            k.close(); g=.75+.5*rnd('pg',i,x); c.drawPath(k,skia.Paint(AntiAlias=True,Color=skia.Color(int(118*g),int(76*g),int(48*g)))); c.drawPath(k,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=2.2,Color=skia.Color(34,18,16)))
    figs(S,t,lambda:S.draw2d(fn,key=f'pit{x}',w=240,h=110,x=x,y=y),off=(4,6),drop=.3,own=.8,amb=1.2)
def tree(S,t,p,marks=True):
    u=p-TREE; tq,ar,ln,tr,gr,hop,fc=[q for q in TP if u>=q[0]-1e-6][-1][1:]; TX,n=TREES[PULL]; GX=TX+130.; y=TY+44-hop; P=S.stocking
    def at(tq,ar,ln,y): q=dict(torso=tq,legL=12-tq,legR=-12-tq,arms=(ar,0,0,1.72,1.2),head=-tq*.45,tail=-tq*.4+(8 if u>=.5 else 0)); M=P.solve(GX,y,GH,q,False,ln,1.,.3,31,p); return q,P.point(M,'arms',95,85)
    if u<.5: GX+=TX+3-at(tq,ar,ln,y)[1][0]          # his fists are round the trunk
    q,(hx,hy)=at(tq,ar,ln,y)
    if u<.5:            # it still stands in the earth: it shakes a little under his fists
        base=(TX,TY-(6 if u>=.375 else 0)); r=(0,-2,2.5)[(u>=.25)+(u>=.375)]; root=False
    elif tr is not None: a=math.radians(tr); base=(hx-math.sin(a)*gr,hy+math.cos(a)*gr); r=tr; root=True
    else: X,Y,r=[v for k,v in FLY if u>=k-1e-6][-1]; a=math.radians(r); base=(X-150*math.sin(a),Y+150*math.cos(a)); root=True
    if marks:
        pit(S,t,TREES[0][0],TY)
        if u>=.5: pit(S,t,TX,TY)
        M=P.solve(GX,y,GH,q,False,ln,1.,.3,31,p); S.points([(GX,TY+40)],[(250,46)],(.015,.0,.03,.34))
        for l,px,py in(('legL',95,800),('legR',165,955)): bx,by=P.point(M,l,px,py); S.points([(bx+6,by+hop+2),(bx+6,by+hop+2)],[(120,30),(74,17)],(.012,.0,.02,.80))
    T=lambda:tree_(S,*base,r,n,root); man=lambda **k:P.draw(GX,y,GH,t=p,pose=q,face=fc,rot=ln,seed=31,jitter=.3,**k)
    return T,man,tr is None,lambda:man(hide=tuple(k for k in P.parts if k!='arms'))
def pulled(S,t,p):
    """what is drawn in front of the mouth"""
    T,man,fly,arm=tree(S,t,p); tree_row(S,t,(2,))
    if p<TREE+.25: people(S,t,p)          # the last of them are still running out
    if not fly: figs(S,t,T,off=(12,12),drop=.4,own=.95,amb=1.25)
    figs(S,t,man,off=(16,18),drop=.5 if fly else .3,edge=1.2,own=1.,amb=1.6)
# ---------------------------------------------------------------- the quiet picture: one house, one window
def sky2(S,t,cx,cy,zm,dk,k,L,row=True):
    """the same sky and the same land as in the wide shots, seen from elsewhere"""
    S.camera(cx,cy,0,zm)
    with S.group(keep=True) as g:
        S.sprite(P6+'v_sky2.png',-1150,-560,scale=.80,anchor=(0,0)); S.sprite(P6+'v_sky2.png',-1149,-560,scale=.80,anchor=(0,0),flip=True)
        S.sprite(P6+'v_far3.png',-1185,-372+DY,scale=.74,anchor=(0,0),flat=.05,flatcol=HAZE); S.sprite(P6+'v_far3.png',-1183,-372+DY,scale=.74,anchor=(0,0),flat=.05,flatcol=HAZE,flip=True)
        for x in(-1452,-1100,-752,-404,404,752,1100): S.sprite(C6+'town3.png',x,-70+DY,w=348,anchor=(.5,1),flat=.24,flatcol=HAZE)
    grade(S,g,L,k*.55,dk,0.,hy=S.project(0,HZ)[1])
    with S.group(keep=True) as g:
        S.sprite(P6+'order.png',-1500,-147+DY,w=3000,anchor=(0,0))
        if row: S.sprite(P6+'row_b.png',-1500,HZ+H0/3.6,scale=.72,anchor=(0,1)); S.sprite(P6+'row_b.png',-140,HZ+H0/3.6,scale=.72,anchor=(0,1),flip=True)
    grade(S,g,L,k,dk,0.,hy=S.project(0,HZ)[1],floor=1.,amb=.80)
WOUT=QUIET+2.25; GROW=QUIET+1.; HEAD=GROW+.625      # the window goes dark; the shadow begins to climb; she is gone from the window
def quiet(S,t):
    p=step(t); u=p-QUIET; lit=p<WOUT; L=(700.,900.); S.L=L; HXX,HYY,HHH=-60.,330.,430.
    sky2(S,t,-560,40,1.16+.07*smooth(clamp((t-QUIET)/3.)),.30,.30,L); X,Y=-560+HXX/1.16,40+HYY/1.16; h=HHH/1.16; k=h/440.
    for x,n in((-300,'b'),(255,'d')): foot(S,X+x,Y-22,90); figs(S,t,lambda:S.sprite(C6+f'ph_{n}.png',X+x,Y-20,h=330,anchor=(.5,1),edge=.5),off=(10,10),drop=.3,L=L,k=.30,dk=.30)
    foot(S,X,Y-2,260); figs(S,t,lambda:S.sprite(C6+'house.png',X,Y,h=h,anchor=(.5,1)),off=(12,12),drop=.4,L=L,k=.34,dk=.24,own=.9,amb=1.1)
    wx,wy=X+(85-174.5)*k,Y+(243-440)*k
    def win(c):
        c.drawRect(skia.Rect.MakeLTRB(wx-31*k,wy-26*k,wx+31*k,wy+26*k),skia.Paint(AntiAlias=True,Color=skia.Color(255,206,98) if lit else skia.Color(16,8,20))); q=skia.Paint(AntiAlias=True,Color=skia.Color(40,20,16),StrokeWidth=5*k); c.drawLine(wx,wy-26*k,wx,wy+26*k,q); c.drawLine(wx-31*k,wy-4*k,wx+31*k,wy-4*k,q); q=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,Color=skia.Color(34,18,16),StrokeWidth=6*k); c.drawRect(skia.Rect.MakeLTRB(wx-31*k,wy-26*k,wx+31*k,wy+26*k),q)
    v=clamp((p-GROW)/1.25); sh=lambda:S.sprite(S25+'luc.png',-560+(40-60*v)/1.16,40+lerp(560,-385,v**.9)/1.16,w=1250/1.16,anchor=(.5,0),flat=1.,flatcol=(.014,.0,.028),opacity=lerp(.80,.94,clamp((p-WOUT)/.25)),edge=0,sharp=1.6)
    if p>=GROW: sh()
    S.draw2d(win)
    if lit: S.points([(wx,wy),(wx,wy)],[(520,470),(170,150)],[(1.1,.52,.12,.42),(1.4,.9,.35,.45)],blend='add'); S.points([(wx-40,Y+34)],[(420,90)],(1.0,.5,.14,.30),blend='add')
    if lit and p<HEAD:         # somebody at the window: head and shoulders against the light
        def who(c):
            c.save(); c.clipRect(skia.Rect.MakeLTRB(wx-29*k,wy-24*k,wx+29*k,wy+24*k)); q=skia.Paint(AntiAlias=True,Color=skia.Color(78,38,26)); hx=wx-13*k; c.drawOval(skia.Rect.MakeLTRB(hx-9*k,wy-13*k,hx+9*k,wy+9*k),q); w_=skia.Path(); w_.moveTo(hx-17*k,wy+26*k); w_.quadTo(hx-16*k,wy+9*k,hx-4*k,wy+7*k); w_.lineTo(hx+4*k,wy+7*k); w_.quadTo(hx+16*k,wy+9*k,hx+17*k,wy+26*k); w_.close(); c.drawPath(w_,q); w_=skia.Path(); w_.moveTo(hx-10*k,wy-3*k); w_.quadTo(hx,wy-23*k,hx+10*k,wy-3*k); w_.lineTo(hx+13*k,wy+10*k); w_.lineTo(hx+7*k,wy+4*k); w_.quadTo(hx,wy-8*k,hx-7*k,wy+4*k); w_.lineTo(hx-13*k,wy+10*k); w_.close(); c.drawPath(w_,q); c.restore()
        S.draw2d(who)
    S.post.update(vig=.42,vcol=(.10,.03,.12),bloom=.45,paper=.30,sat=1.04)
# ---------------------------------------------------------------- the many-headed one
LU=[(0,330,1.3),(.25,390,1.7),(.375,470,2.3),(.5,560,3.05)]; HOLE=(-330.,-205.,142.)
def close_devil(S,t,p):
    """he comes nearer, nearer | stands quite still and looks at us | turns to the hole in the sky | blows it out"""
    u=p-FACE; x,z=[(b,c) for a,b,c in LU if u>=a-1e-6][-1]; near=u>=.5; b=p-BLOW
    if not near:
        h=940*z; Y=[840,1010,1330][[1.3,1.7,2.3].index(z)]
        foot(S,x,Y,h*.25); figs(S,t,lambda:S.giant.draw(x,Y,h,t=p,pose=dict(armL=8,armR=-8),face='calm',seed=90,jitter=.3),off=(30,24),drop=.4,amb=.72); return
    s=.86*pick(b,[(-9,.97),(-.5,.98),(-.375,1.01),(-.25,1.04),(-.125,1.06),(0,1.06),(.125,1.04)]); cx,cy=x+pick(b,[(-9,0),(-.5,-16),(-.375,14),(-.25,32),(-.125,42),(0,-26),(.125,-36)]),204.+pick(b,[(-9,6),(-.375,-4),(-.25,-12),(-.125,-18),(0,-6),(.125,-10)]); ro=pick(b,[(-9,-1),(-.5,6),(-.375,0),(-.25,-4),(-.125,-6),(0,11),(.125,13)]); bl=b>=-.375; M=(722/1590,1800/2220); gz=-20 if b>=-.5 else 0       # his glowing eyes go to the hole
    figs(S,t,lambda:S.sprite(S25+('luc_blow.png' if bl else 'luc.png'),cx,cy,scale=s,sx=.94 if b>=0 else 1.,rot=ro,anchor=M),off=(40,30),drop=.38,amb=.60,rw=9.)
    k=clamp((u-.5)/.4); r=math.radians(ro); at=lambda px,py:(cx+(px-722)*s*math.cos(r)-(py-1800)*s*math.sin(r),cy+(px-722)*s*math.sin(r)+(py-1800)*s*math.cos(r))
    if not S.cpu:
        for q in((555+gz,1685-gz*-.5),(912+gz,1672-gz*-.5)): E=at(*q); S.points([E,E],[(230*s,200*s),(74*s,70*s)],[(1.5,.34,.05,.42*k),(2.4,1.0,.25,.62*k)],blend='add')
    if b>=0: breath(S,t,b,at(690,2010))
def breath(S,t,b,o):
    """the wind out of his mouth, as on old maps: drawn lines from his lips to the hole; and when it is out a thread of smoke goes up"""
    h=np.array(HOLE[:2]); o=np.array(o); d=h-o; D=np.hypot(*d); e=d/D; n=np.array([-e[1],e[0]]); p=step(t)
    if b<.625:
        a0=clamp((b-.40)/.22); g0=clamp((t-BLOW)/.16)
        for i in range(9): v=(i/9+(t-BLOW)*2.6)%1; q=o+e*D*v*g0+n*(rnd('bq',i)-.5)*150*v; S.sprite(f'assets/cut/s10/smoke{i%4}.png',*q,scale=.10+.42*v,rot=70*i+90*v,opacity=.50*(1-a0)*math.sin(math.pi*min(1,v*.9+.1)),flat=.75,flatcol=(.80,.64,.66),edge=0)
        def fn(c):
            for i in range(11):
                w=(i-5)/5.; ph=rnd('br',i); L0=g0*(.80+.28*rnd('bl',i)); s0=max(a0*.95,.02+.10*rnd('b0',i))
                if L0<=s0: continue
                k=skia.Path(); P_=[]
                for m,v in enumerate(np.linspace(s0,L0,30)): q=o+e*D*v+n*(w*(14+128*v**1.15)+(10+16*v)*math.sin(v*13+i*2.1-p*17)*min(1,v*3)); k.moveTo(*q) if m==0 else k.lineTo(*q)
                q0=q; f_=np.array([-1.,-.0]); s_=1 if w>=0 else -1; R_=16+20*ph      # the end curls, as painters draw wind
                for aa in np.linspace(0,4.6,14): rr=R_*(1-aa/7.); c0=q0+n*s_*R_; k.lineTo(*(c0-n*s_*rr*math.cos(aa)+e*rr*math.sin(aa)))
                for wd,cl in((10-3*(i%3),(44,14,34,190)),(5.6-1.4*(i%3),(240,206,190,235))): c.drawPath(k,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join,StrokeWidth=wd,Color=skia.Color(*cl)))
        S.draw2d(fn,w=2400,h=1400)
    if b>=.375:
        v=b-.375
        for i in range(3): S.sprite(f'assets/cut/s10/smoke{i}.png',h[0]+(-14,16,2)[i]+20*math.sin(p*3+i),h[1]-40-(150+60*i)*v,scale=.16+(.26+.1*i)*v,rot=50*i+60*v,opacity=.55*min(1,v*8),flat=.8,flatcol=(.36,.24,.30),edge=0)
# ---------------------------------------------------------------- the golden king: a statue on its plinth, on a litter, on devils' shoulders
BF=[('d9',-236,1),('d4',-84,1),('d8',78,0),('d10',232,0)]; BB=[('d5',-160,0),('d1',155,0)]; HALF,POLE,DH=300.,240.,328.; YF=486.
def litter(p):
    """its two ends: rear (x,y), front (x,y). Carried on the shoulders; then the front end is let down on the lower lip and the rear is lifted with the heads"""
    u=p-PROC; k=int(math.floor(u*8+1e-6)); go=u<.375; X=-440-150*(1-clamp(u/.375)); bob=-9*(k%2) if go else 0; w=pick(p,[(0,0),(TIP,.30),(TIP+.125,.70),(TIP+.25,1.),(SNAP+.125,.5),(SNAP+.25,0.)]); hop=pick(p,[(0,0),(SNAP,-22),(SNAP+.125,-30),(SNAP+.25,0)])
    if p>=SNAP+.375: X-=1500*(p-SNAP-.25); bob=-9*(int(p*8)%2)
    return X,np.array([X-HALF,YF-POLE+lerp(0,-74,w)+bob+hop]),np.array([X+HALF,YF-POLE+lerp(0,112,w)+bob+hop]),go or p>=SNAP+.375,hop
KH=540.
def statue(S,x,y,rot):
    """the golden king on his plinth, one piece; (x,y) the middle of the foot of the plinth"""
    a=math.radians(rot); up=lambda h,dx=0:(x+h*math.sin(a)+dx*math.cos(a),y-h*math.cos(a)+dx*math.sin(a)); b=S.tex('assets/cut/s02/beam.png')
    for h,w_,h_,c in((12,176,26,(1.25,.78,.24)),(36,140,28,(.95,.55,.16)),(56,160,16,(1.45,.95,.34))): S.sprite(b,*up(h),scale=1,sx=w_/b.size[0],sy=h_/b.size[1],rot=rot,tint=c)
    k=KH/1126.8; S.sprite('assets/cut/s08/bk/col_1.png',*up(52),scale=k,rot=rot,anchor=(357/816,1168/1224),glint=.25)
#   after SLIP: x, y (foot of the plinth), turn. It stands | its feet slip | on its back | down the litter | feet first over the lip | the face last
KS=[(0,-416,186,8),(.125,-372,182,-24),(.25,-318,172,-52),(.375,-262,162,-73),(.5,-120,206,-73),(.625,70,256,-74),(.75,270,280,-79),(.875,455,268,-85)]
def statue_at(p,A,B):
    if p<SLIP: M=(A+B)/2; d=(B-A)/np.hypot(*(B-A)); n=np.array([d[1],-d[0]]); q=M+d*10+n*66; return q[0],q[1],math.degrees(math.atan2(d[1],d[0]))*.9
    return [q for q in KS if p-SLIP>=q[0]-1e-6][-1][1:]
XL=-150.                                    # left of this line it is in front of everything, right of it behind the teeth
def procession(S,t,p):
    X,A,B,go,hop=litter(p)
    if X<-1900: return
    d=(B-A)/np.hypot(*(B-A)); n=np.array([d[1],-d[0]]); an=math.degrees(math.atan2(d[1],d[0])); st=int(p*8)%2; line=lambda dx:A+d*(dx+HALF)/d[0]
    def row(L,y,h,tn):
        for i,(nm,dx,fl) in enumerate(L):
            x=X+dx; py=line(dx)[1]; H=min(h,(y-py)*1.08) if dx<0 and p>=TIP else h; foot(S,x,y,h*.30); dev(S,nm,x,y+(hop if hop else -9*st if go else 0),H if H>200 else h,(1. if (st+i)%2 else .45) if go else .7,flip=bool(fl),tint=tn)
    def top():
        for h,w_,h_,c in((14,HALF*2-70,30,(.62,.36,.18)),(38,HALF*2-110,34,(.72,.17,.13)),(60,HALF*2-90,14,(1.0,.66,.28))): q=(A+B)/2+n*h; b=S.tex('assets/cut/s02/beam.png'); S.sprite(b,*q,scale=1,sx=w_/b.size[0],sy=h_/b.size[1],rot=an,tint=c)
    figs(S,t,lambda:(row(BB,YF-20,DH*.95,(1.15,1.05,1.1)),beam(S,A+n*8-d*20,B+n*8+d*10,16,(.40,.26,.18))),drop=0,edge=.6)
    figs(S,t,top,off=(6,16),drop=.4,own=.9)
    if p<SNAP: 
        x,y,r=statue_at(p,A,B); m=poly(S,[(-1700,-1300),(XL,-1300),(XL,1300),(-1700,1300)]) if not S.cpu else None
        if m is None or p<SLIP+.5: figs(S,t,lambda:statue(S,x,y,r),drop=.4,gold=1.)
        else:
            with S.group(mask=m): figs(S,t,lambda:statue(S,x,y,r),drop=.4 if p<SLIP+.5 else 0,gold=1.)
    figs(S,t,lambda:(row(BF,YF,DH,(2.0,1.85,1.7)),beam(S,A-d*30,B+d*14,22,(.86,.55,.32))),off=(12,14),drop=.4,edge=1.2,own=.85,amb=1.1)
def statue_in(S,t,p):
    """the part of it that is already in the mouth"""
    _,A,B,_,_=litter(p); x,y,r=statue_at(p,A,B); figs(S,t,lambda:statue(S,x,y,r),drop=.5,off=(0,3),edge=1.,gold=1.25)
CR=[(0,-180,310,90,20),(.125,-280,180,124,-70),(.25,-372,250,158,-160),(.375,-430,462,190,-214),(.5,-478,408,212,-280),(.625,-520,456,236,-345)]; SP=.75
def crown(S,t,p):
    """spat out: it flies, bounces, comes to the front, wobbles, falls on its side, lies there"""
    u=p-CROWN
    if u<0: return
    sx=1.
    if u<SP: _,x,y,w,r=[q for q in CR if u>=q[0]-1e-6][-1]
    else: x,y,w=-540,462,250; r=pick(u-SP,[(0,-10),(.125,40),(.25,98),(.375,88)]); x-=8*(u-SP>=.125); y+=8*(u-SP>=.25)
    foot(S,x,500,w*.7); figs(S,t,lambda:S.sprite('assets/cut/fool/motley/crown.png',x,y-w*.20,w=w,sx=sx,rot=r,gild=.8,glint=.8,bright=1.25),off=(8,10),drop=.4,gold=1.5,L=(S.L[0]*.2,60.),k=.85,own=1.)
# ---------------------------------------------------------------- him, near: mine is next
UPW=[(0,14),(-8,34),(-16,60),(-18,88),(-10,114),(6,139),(34,166),(80,206)]           # upper arm, forearm: degrees from hanging down, forwards and up
def swing(P,x,y,h,pose,p,up,fo,k=1.12):
    """angles of his left arm (open hand) from the directions of its two halves on the picture"""
    q=dict(pose); q.pop('foreLo',0); q['armL']=(0,0,0,k,k); M=P.solve(x,y,h,q,True,0,1.,1.,2,p); S_,E,W_=[np.array(P.point(M,n,*c)) for n,c in(('armL',P.parts['armL']['pivot']),('foreLo',P.parts['foreLo']['pivot']),('foreLo',(215,560)))]
    w=lambda v:(v+180)%360-180; t1=-w(90-up-math.degrees(math.atan2(*(E-S_)[::-1]))); return dict(armL=(t1,0,0,k,k),foreLo=-w(90-fo-math.degrees(math.atan2(*(W_-E)[::-1])))-t1)
def him(S,t):
    """the same night, the hole is out. The crown lies there, he looks down at it: shock. Then his hand goes slowly up to his own crown and stays"""
    p=step(t); u=p-HIM; L=(620.,700.); S.L=L; fire_=.95+.06*math.sin(t*7)
    sky2(S,t,-815,-150,1.7,1.,.42*fire_,L,row=False); S.camera(0,0,0,1.)
    small(S,560,-318,150,t,glow=.03,amb=(.40,.17,.17))
    with S.group(keep=True) as g: S.sprite(S.twb,-250,60,w=1900,anchor=(.5,0))
    grade(S,g,L,.7*fire_,.75,.4)
    P=S.fool; H=2350.; X,Y=-215,1830; UP=1.125
    B=[dict(t=0,pose=dict(torso=5,head=9,crest=10,armL=-2,foreLo=6,armR=-8,foreRo=-14),face='shock',swap={'eyes':'down'}),dict(t=UP+.875,pose=dict(torso=1,head=-2,crest=-8),face='shock',swap={'eyes':'wide'},mv=3)]
    a=beats(p-HIM,B,seed=5); q=dict(a['pose']); v=(u-UP+.25)*8
    for n in('armL','foreLo','armR','foreRo'): q[n]=B[0]['pose'][n]
    if v>=-.01:         # nine slow poses: his forearm swings up in front of him, past his cheek; the last pose stays
        i=min(8,int(v+.01)); M=P.solve(X,Y,H,q,True,0,1.,1.,2,p)
        q.update(reach(P,X,Y,H,q,True,0,2,p,'L',P.point(M,'crown',74,215),True,1,k=1.12) if i==8 else swing(P,X,Y,H,q,p,*UPW[i]))
    figs(S,t,lambda:P.draw(X,Y,H,t=p,pose=q,face=a['face'],swap=a['swap'],show=('robe','crown','openL','openR'),flip=True,seed=2,sleeves='front',jitter=.35,parts_fx=dict(crown=dict(glint=.6,gild=.5,bright=1.15))),off=(24,20),drop=.45,L=L,k=1.25*fire_,dk=.20,rw=9.,amb=1.20,own=1.)
    foot(S,716,520,380); figs(S,t,lambda:S.sprite('assets/cut/fool/motley/crown.png',724,440,w=330,rot=84,gild=.8,glint=.8,bright=1.2),off=(14,18),drop=.5,gold=1.0,L=(200.,300.),k=.72,dk=1.,own=1.)
    S.post.update(vig=.42,vcol=(.14,.05,.14),bloom=.42,paper=.28,sat=1.06)
# ---------------------------------------------------------------- the shots
def view(t):
    if FILE<=t<TREE: return -400,196,1.50
    if TREE<=t<QUIET: v=smooth(clamp((t-TREE-1.25)/.5)); return lerp(-330,150,v),lerp(120,26,v),lerp(1.36,1.12,v)      # it follows the tree to the mouth
    if FACE<=t<PROC: return 270,0,1.
    return 0,0,1.
def wide(S,t):
    p=step(t); cx,cy,zm=view(t); S.camera(cx,cy,0,zm); [shake(S,t,a,b) for a,b in((LANDS,20),(SHUT+.125,14),(SNAP,12))]; S.L=S.project(MX-190,60)
    sky(S,t); face=FACE<=t<PROC; hx,hy,hr=HOLE if face else (-600,-420,86); small(S,hx,hy,hr,t,glow=hole,amb=dead(t)); ground(S,t,p)
    if t>=FACE: pits(S,t)
    if t<FILE: tree_row(S,t,(0,1,2),pick(p,[(0,0),(LANDS,-30),(LANDS+.125,-36),(LANDS+.25,0)])); people(S,t,p)
    coming(S,t)
    def inside():
        def cut(f,G):
            if S.cpu: f(); return
            m=poly(S,G)
            with S.group(mask=m): f()
        if INTO<=p<TREE: capdevil(S,t,p)
        if TREE<=p<SHUT+.125:          # what is in the mouth when it shuts is cut off at the corner of the jaws
            T,_,fly,_=tree(S,t,p,False)
            def f():
                tub(S,t,p)
                if fly: figs(S,t,T,drop=0,edge=1.,own=1.,amb=1.1)
            f() if p<SHUT else cut(f,gullet(S,p))
        if SLIP+.375<=p<SNAP+.125: cut(lambda:statue_in(S,t,p),[(max(x,XL),y) for x,y in gullet(S,p)])
    if t>=LANDS-.17: mouth(S,t,p,inside)
    if FILE<=t<TREE: caps(S,t,p)
    if TREE<=t<QUIET: pulled(S,t,p)
    if face:
        with S.group(keep=True) as g: S.sprite(S25+'hell_back3.png',MX+(1360-1100)*MS,GY+(1240-1186)*MS,scale=MS,anchor=(0,1))
        grade(S,g,S.L,fire(t)*.80,darkness(t),0.); close_devil(S,t,p)
    if t>=PROC: procession(S,t,p); crown(S,t,p)
    k=darkness(t); S.post.update(vig=.30+.16*k,vcol=(.14,.05,.14),bloom=.42,paper=.28,sat=1.06)
def draw(S,t):
    if t>=HIM: him(S,t)
    elif QUIET<=t<FACE: quiet(S,t)
    else: wide(S,t)
    shell(S,t,DUR)
