"""s18 version 3: he holds out his hand and the small ones come to him; then everybody pulls and the Marotte sews. Page units"""
import math,os
from kit import *
from kit.motion import clamp,smooth
import numpy as np
import kit.page as KP
from kit import tear as TR
from timing import *
PC=CH=GR=S17_=None; PALM=(-412.,268.); CPALM=(-424.,214.)          # his palm for the small ones; for the painted child
hopy=lambda u:4*u*(1-u)
SHF=dict(shadow=.36,shadow_off=(6,10),shadow_blur=10,rim=.25)
# ================================================================ taken in. name: start, spring from, over his palm?, the places where it comes down, height. At the end each stands where it will pull (ROW1); dog and cock stay on the other side
STANDS=dict(rabbit=2,cat=1)          # so many poses each stands on his palm
PLAN=dict(rabbit=(HARE,(-309,624),True,[(-690,548),(-985,541)],262),cat=(CATT,(-300,400),True,[(-640,555),(-868,543)],262),worrier=(WORR,(-230,430),False,[(-480,560),(-745,548)],262),
 dog=(REST,(130,360),False,[(400,560)],250),cock=(REST,(270,330),False,[(520,556)],230),oni=(MONK,(205,350),False,[(462,536)],212))          # the gong monk stands behind dog and cock
def palmdip(p):
    """his hand gives a little when somebody lands on it"""
    d=0.
    for t0 in(HARE,CATT): d+=pick(p,[(0,0.),(t0+.625,14.),(t0+.75,6.),(t0+1.,0.)])
    return d
def gone(p): return {n for n,v in PLAN.items() if p>=v[0]+(0. if v[2] else .125)}
_LIMB=dict(rabbit='rabbit/',cat='cat/',worrier='worrier/',oni='oni/',cock='claw.png',dog='dog/')
def left(S17,p):
    """who still hangs on to the edge"""
    if not hasattr(S17,'_folk0'): S17._folk0=list(S17.FOLK); S17._limb0=list(S17.LIMBS)
    g=gone(p); calm=p>=HAND+.375; ease=True; duck=False; F=[]
    for r in S17._folk0:
        n=r[0]; q=list(r)
        if n in g or p>=CHILD: q[4]=q[4]+4000
        elif duck and n=='rabbit': q[4]=q[4]+170          # it makes room for the two hands
        elif calm and n!='cock' and n!='dog' and n!='cat': q[6]={'rabbit':'front','worrier':'peek','oni':'calm'}[n]          # they look at the hand
        elif ease: q[6]={'rabbit':'front','worrier':'peek','oni':'calm'}.get(n,'calm')          # the hellmouth has bowed: nobody is afraid of the great ones any more
        F.append(tuple(q))
    S17.FOLK=F; S17.LIMBS=[l for l in S17._limb0 if not any(_LIMB[n] in l[0] for n in g) and not (duck and 'rabbit/' in l[0]) and p<CHILD]
FACE_=dict(rabbit='happy',oni='happy',worrier='relief',cat='happy',dog='happy',cock='happy')
def spring(p,n):
    """out of the hole: head and paws come up behind the torn edge (CLIMB, still inside), it pulls itself over his hand, stands on his palm for a moment; then hop by hop to its place: x, y of the feet, height, turn, squash, is it in the air, which way it goes"""
    t0,a,palm,L,h1=PLAN[n]; i=round((p-t0)*8); P=(PALM[0]+22,PALM[1]+12); mid=lambda A,B,u,h:(lerp(A[0],B[0],u),lerp(A[1],B[1],u)-h); h=h1*.96; T=[(a[0],a[1]+40,h,0,.88,0,0)]
    if palm: T=[((-300,560,380,3,1.,0,0) if n=='rabbit' else (-262,462,h,4,1.,0,0)),((-288,470,325,-2,1.02,0,0) if n=='rabbit' else (-268,404,h,-3,1.04,0,0)),((-284,372,275,-8,1.05,0,0) if n=='rabbit' else (-280,352,h,-8,1.05,0,0)),(-322,322,h,-20,.98,1,-1),(-362,296,h,-13,1.04,1,-1),(P[0],P[1]+10,h,0,.88,0,0),(P[0],P[1],h,0,1.02,0,0)]+[(P[0],P[1],h,0,1.,0,0)]*(STANDS[n]-1); q=P
    else: q=a
    for j,b in enumerate(L):
        d=1 if b[0]>q[0] else -1; up=(16 if palm else 48) if j==0 else 48; T+=[(*mid(q,b,.25,up*.8),h1,7*d,1.07,1,d),(*mid(q,b,.52,up),h1,2*d,1.05,1,d),(*mid(q,b,.80,up*.6),h1,-4*d,1.04,1,d),(b[0],b[1],h1,0,.84,0,d)]; q=b
    T+=[(q[0],q[1],h1,0,1.04,0,0),(q[0],q[1],h1,0,1.,0,0)]; return T[-1] if p>=CHILD else T[min(i,len(T)-1)]          # after the cut each has its place
def leap(p,t0):
    """in the air: arms, legs, ears and tail go with the jump, one pose thrown up, the next one reaching for the ground"""
    e=1 if round((p-t0)*8)%2 else -1; return dict(legL=-26*e,legR=28*e,shinR=-16,armR=-20*e,armL=16*e,head=-6*e,earL=18*e,earR=-15*e,tail=18*e,wingL=14*e,wingR=-14*e,sleeve=8*e,drum=8*e)
CLIMB=.375          # so long it is still behind the torn edge
def climbing(S,p):
    """called behind the torn edge"""
    if not HARE<=p<CHILD: return
    for n,v in PLAN.items():
        if v[2] and v[0]<=p<v[0]+CLIMB: x,y,h,r,sq,air,d=spring(p,n); i=round((p-v[0])*8); S.folk[n].draw(x,y,h,t=p,pose=dict(armL=(30,64,84)[i],armR=(-30,-64,-84)[i]),face='front' if n=='rabbit' and i<2 else 'calm',flip=n=='rabbit',rot=r,squash=sq,seed=len(n)*7,jitter=.6,rim=.35,shadow=0,bright=1.3 if n=='rabbit' else 1.12)
def taking(S,t,p):
    """four, one after the other, over his open hand; the other two on the other side. They go to where they will be needed"""
    if not HARE<=p<SEW: return
    for n in sorted((n for n in PLAN if p>=PLAN[n][0]+(CLIMB if PLAN[n][2] else .125)),key=lambda n:spring(p,n)[1]):
        x,y,h,r,sq,air,d=spring(p,n); rt=n=='rabbit' or d>0 or (d==0 and x<-430)          # the hare looks to where it goes; on his palm they look at him, at the end at the hole
        g_=PLAN[n][3][0][1]          # its shadow stays on the ground while it is in the air
        if y>400 or p>=PLAN[n][0]+.75: S.points([(x,g_-2)],[(130,18)],(.20,.11,.06,.46 if not air else .26))
        S.folk[n].draw(x,y,h,t=p,pose={k:v*(.4 if n in STANDS and p<PLAN[n][0]+.75 else 1.) for k,v in leap(p,PLAN[n][0]).items()} if air else {},face=FACE_[n] if p>=PLAN[n][0]+.25 else 'calm',flip=bool(rt),rot=r,squash=sq,seed=len(n)*7,jitter=.6,**SHF)
CK=1.65          # its size
def child(S,p,back):
    """the painted child of scene 4 (he drained it grey there), alone: it looks over the edge; his hand is open; it takes the hand and hangs on it; the red runs from that hand through all of it; it smiles. back: still behind the torn edge"""
    if not CHILD<=p<SEW or back!=(p<GRIP): return
    if not back: JK.wrong(S,None,p)
    H=150*CK; px,py=CPALM; X,Y=px+57*CK+30,py+178*CK-10
    if p<GRIP:
        i=round((p-CHILD)*8); y=Y+pick(p,[(0,170),(CHILD+.25,60),(CHILD+.375,22),(CHILD+.5,30)]); CH.put(S,X+74,y,'still','fear' if p<CHILD+.625 else 'up',4,-6 if p<CHILD+.625 else 5,0,1,c='g',h=H,shadow=0); return
    if THREAD<=p<SEES: j=min(3,round((p-THREAD)*8)); CH.put(S,X+(0,-34,-66,-62)[j],Y,'reach','up',(6,14,24,22)[j],(0,-10,-22,-20)[j],1,1,h=H); return          # it lets go, comes closer and points up to his breast
    if p>=SEES: CH.put(S,X+8,Y,'still','up' if p<KNOWS else 'smile',0,3,0,1,h=H); return          # it stays beside him and looks up at him
    j=round((p-GRIP)*8); ln,ti=[(7,-6),(-6,5),(4,-3),(0,2)][min(j,3)]; k=dict(lean=ln,tilt=ti,flip=1,hf=1,h=H); hd='o' if p<RED else 'see' if p<RED+.5 else 'up' if p<SMILE else 'smile'
    R=[30,46,62,80,98,118,138,160,184,210,250,300,420][min(12,round((p-RED)*8))] if p>=RED else 0
    if R<400: CH.put(S,X,Y,'hang',hd,c='g',**k)
    if R: (CH.red(S,X-50*CK,Y-172*CK,R,lambda:CH.put(S,X,Y,'hang',hd,**k,shadow=0)) if R<400 else CH.put(S,X,Y,'hang',hd,**k))
    S17_.gripfist(S)          # its hand lies in his open one; his thumb closes over it
def behind(S,t,p):
    """the little angel stands behind him, her hand on his back, and looks where he looks"""
    x0=-880. if p<NEARV else -905.; GR.turned(S,x0,lambda X:S.an.draw(X,62+3*math.sin(p*1.6),420.,-2,look=0,hl=(X-130,140),hr=(X+34,200),head=8,wing=2*math.sin(p*2),shadow=.3))
# ================================================================ the yarn (bake_yarn.py): thin red wool, two strands. three=True: three of them together, with that they sew
YA='assets/cut/s18/'
def yarn(S,pts,width=3.6,three=False,shadow=.34,fray=True,k=1.,v0=0.,tint=(1,1,1),lift=1.):
    """width: how thick the yarn itself is (page units)"""
    q=KP.resample(pts,max(1.2,width*.4)); n=max(2,int(round(len(q)*clamp(k)))); 
    if k<=0: return (*q[0],0.)
    q=q[:n]; w=np.full(n,width/(.66 if three else .48)*.5); KP._ribbons(S,KP._P(S)['soft'],[(q,np.full(n,width*.95),0.)],1.,0,shadow,(.16,.05,.05),off=(width*.35*lift,width*.6*lift)) if shadow>0 else None
    if three and not fray: g=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; w=w*np.clip(np.minimum(g,g[-1]-g)/(width*.55),.22,1.)**.5          # a stitch goes down into its holes: no blunt ends
    KP._ribbons(S,YA+('yarn3.png' if three else 'yarn.png'),[(q,w,v0)],1.,0,1.,tint); d=q[-1]-q[max(0,n-4)]; a=math.atan2(d[1],d[0])
    if fray:          # its end: the strands stand a little apart, no knot
        for i,da in enumerate((-.34,.30)): u=np.linspace(0,1,6)[:,None]; e=q[-1]+np.hstack([np.cos(a+da*u),np.sin(a+da*u)])*u*width*(2.2+.7*i); KP._ribbons(S,YA+'yarn.png',[(e,np.linspace(width*.62,width*.34,6),.3*i)],1.,0,1.,tint)
    return (float(q[-1][0]),float(q[-1][1]),math.degrees(a))
def sewn(S,pts,k=1.,width=12.,z=0,shadow=.38,lift=1.,fray=True,smoothing=True,v0=0.,tint=(1,1,1),opacity=1.):
    """in the place of KP.thread, so that kit/tear.py sews with this yarn, too"""
    return yarn(S,pts,width,True,shadow,fray,k,v0,tint,lift)
# ================================================================ where it comes from: out of the seam on his own breast (bake_seam.py: seam_open.png; the standing Fool wears the same seam in torso_seam.png)
SEAMAT=(330.,330.); SM=(-611.,164.)          # the middle of the open seam in the pixels of his torso; about where that is on the page
NEEDLE=(-724.,184.)          # the stick of the Marotte in his lap, above his other hand
def DRAWP(p): return pick(p,[(0,(-505.,285.)),(PLUCK-.25,(-512.,276.)),(PLUCK-.125,(-574.,240.)),(DRAW,(-572.,232.)),(DRAW+.125,(-550.,236.)),(DRAW+.25,(-522.,242.)),(DRAW+.375,(-486.,244.)),(DRAW+.5,(-446.,240.)),(DRAW+.625,(-414.,232.)),(TIE-.125,(-470.,240.)),(TIE,(-560.,226.)),(TIE+.125,(NEEDLE[0]+58,NEEDLE[1]+8))])          # out of the seam, as long as his arm; then over to her
def thread(S,S17,t,p):
    """the seam of the blue jacket is a little open: a row of stitches of red wool, two of them slack, and of the third the thin end hangs down. He takes it between his fingers and draws it out, longer and longer"""
    M=S.F.M['torso']; O=np.array([S17.OX,S17.OY]); at=lambda x,y:(M@np.array([SEAMAT[0]+x/3.,SEAMAT[1]+y/3.,1.]))[:2]-O; c=S.cc          # at: the pixels of seam_open.png, from its middle
    S.camera(c[0]+O[0],c[1]+O[1],0,c[2]); S.sprite_m('assets/cut/s18/seam_open.png',M@np.array([[1/3.,0,SEAMAT[0]-560/6.],[0,1/3.,SEAMAT[1]-1240/6.],[0,0,1.]]),shadow=0,edge=0); S.camera(c[0],c[1],0,c[2])
    g=at(4,6); br=1.+.12*math.sin(p*2.2); S.points([tuple(g),tuple(g)],[(20,40),(62,92)],[(1.,.66,.22,.42*br),(1.,.58,.18,.20*br)],blend='add')          # the spark of scene 16 is in there: a small warm glow, it breathes
    w=1.6*math.sin(p*2.6); a,b=at(-34,22),at(30,44)          # it comes up through its hole, goes over the open seam once, slack, and from there it hangs
    if p<PLUCK: q=[a,at(0,46),b+[1,2],b+[4.5,12],b+[3.5+w*.3,26],b+[6+w*.6,42],b+[4+w,57]]; yarn(S,[tuple(v) for v in q],2.9); return
    f=np.array(DRAWP(p)); k=pick(p,[(0,.16),(DRAW,.35),(DRAW+.125,.55),(DRAW+.25,.75),(DRAW+.375,.9),(DRAW+.5,1.)]); L=np.hypot(*(f-b)); m=b*.5+f*.5+[0,.14*L]
    n=np.array(NEEDLE)-f; e=[(9,34),(4+w,84),(-3+w,132),(2+2*w,178)] if p<TIE+.125 else [n+[14,-7],n+[-12,-4],n+[-13,5],n+[13,3],n+[14,11],n+[-11,14],n+[-12,22],n+[8,24],n+[20+w,52]]          # at the end it goes once round her stick
    yarn(S,[tuple(a),tuple(at(0,42)),tuple(b),tuple(m),tuple(f)]+[tuple(f+np.array(z)*k) for z in e],3.4); S17_.gripfist(S)
# ================================================================ the sewing. Stitch i: prick left at ST0+i*GAP, through and over to the right by +.375, everybody pulls at +PULL
def T_(i): return ST0+i*GAP
def done(p):
    """k of kit/tear.py sew(): how far the thread is"""
    if p<ST0: return 0.
    i=min(N-1,int((p-ST0)/GAP+1e-6)); u=p-T_(i)
    return i+pick(u,[(0,0.),(.125,.04),(.25,.28),(.375,.5)]+([(GAP-.25,.68),(GAP-.125,.88)] if i<N-1 else []))
def shut(p):
    if p<ST0+PULL: return 0.
    i=min(N-1,int((p-ST0-PULL)/GAP+1e-6)); u=p-T_(i)-PULL; a,b=i/N,(i+1)/N
    if i==N-1: return min(1.,lerp(a,b,pick(u,[(0,.16),(.125,.32),(.25,.47),(.375,.60),(.5,.72),(.625,.82),(.75,.90),(.875,.955),(1.,1.)])))          # the last one slowly: a slit, a line, nothing
    return min(1.,lerp(a,b,pick(u,[(0,.25),(.125,.55),(.25,.85),(.375,1.06),(.5,1.)])))
def heave(p):
    if p<ST0: return pick(p,[(0,0.),(LIFT_,.35),(LIFT_+.125,.5),(LIFT_+.25,.3),(ST0-.125,.15)])
    i=min(N-1,int((p-ST0)/GAP+1e-6)); u=p-T_(i)
    if i==N-1 and u>=PULL: return pick(p,[(0,.6),(LASTPULL+.125,.9),(LASTPULL+.375,1.1),(SHUTT,.6),(SHUTT+.125,.2),(SHUTT+.25,0.)])
    return pick(u,[(0,.15),(PULL-.25,-.25),(PULL-.125,.3),(PULL,.75),(PULL+.125,1.),(PULL+.25,1.1),(PULL+.375,1.),(PULL+.5,.5)])
def after(p): return p>=SHUTT+.25          # they stand quite still and look at the seam
STEPS_=(0.,-16.,34.,78.,124.,170.,216.,264.,2000.)          # a small step up on to the edge of the picture, then down, step by step
SETS=dict(dog=0.,worrier=0.,cat=0.,oni=.125,rabbit=0.,cock=.125,angel=.125,devil=.125,needle=.125,child=LAST-LEAVE)          # one after the other; the child is the last
def off(p,who='child'):
    """the farewell is over: they walk down over the edge of the picture, to the margin, where we find them again. How far (page units)"""
    i=int(math.floor((p-LEAVE-SETS[who])*8+1e-6))+1; o=STEPS_[min(max(i,0),8)]; return o*1.9 if who=='angel' and o>0 else o*1.15 if who=='needle' and o>0 else o
def swing(p,who):
    """they walk: they rock from one foot to the other"""
    o=off(p,who); return 0 if not o or o>1000 else (1 if int(round((p-LEAVE-SETS[who])*8))%2 else -1)
def dropped(p):
    """he opens his other hand and lets the thread go: it sinks to the ground and slides away after them"""
    return pick(p,[(0,0.),(LEAVE,18.),(LEAVE+.125,90.),(LEAVE+.25,190.),(LEAVE+.375,262.),(LEAVE+.5,300.),(LEAVE+.625,350.),(LEAVE+.75,440.),(LEAVE+.875,600.)])
def has(p): return sum(p>=g for g in GIVE)          # how many of them have the thread: angel, demon, cat, hare
FX_,FYG,FH=-560.,502.,640.; FLOOR_=512.
SEWF=[dict(t=0,pose=dict(torso=6,head=6,armL=62,foreL=30,armR=48,foreR=44,legL=6,legR=-8),face='concentrate')]
def fool(S,t,p):
    h=heave(p); e=after(p); q=dict(torso=5-9*h,head=4+7*h,armL=66-6*h,foreL=26+16*h,armR=50-6*h,foreR=36+18*h,legL=10+16*max(0,h),shinL=-6*max(0,h),legR=-12-8*max(0,h),shinR=-10*max(0,h),crest=-8*h)
    f='concentrate' if p>=ST0+.25 else 'happy'          # the smile lasts until the first stitch is through
    if e: q=dict(torso=3,head=4,armL=40,foreL=34,armR=30,foreR=30,legL=4,legR=-7); f='happy'          # he still has the thread in his hands
    bye=p>=BYE+.125
    if bye: q.update(head=9 if p<LAST+.375 else 14,torso=5); q.pop('foreL'); q.update(armL=pick(p,[(0,56.),(BYE+.25,64.),(HEAL+.125,48.),(HEAL+.25,34.)]),foreLo=pick(p,[(0,70.)]+[(BYE+.25+.25*i,(104.,82.)[i%2]) for i in range(5)]+[(HEAL+.125,60.),(HEAL+.25,20.)]))          # they look at each other: his open hand goes up
    if p<LIFT_: q=dict(torso=-5,head=(-8,0,0,-1,1),armL=66,foreL=26,armR=-46,foreR=-62,legL=8,legR=-10) if p<GIVE[0]-.125 else {**q,'torso':1,'head':(-5,0,0,-1,1)}; f='happy'          # he looks round, holds the end out behind him; then he watches it go from hand to hand
    S.fx_=FX_-26*h; pull=max(0.,h); ft=((FX_+48+44*min(1.,pull*1.6),FYG),(FX_-52-16*min(1.,pull*1.6),FYG))          # both feet stand on the ground, also when he leans back with his whole weight: the front one braces
    if p>=LIFT_:
        import step18 as ST
        q=add(q,dangle(t,.6)); q.update(legL=20.,shinL=-24.,legR=6.,shinR=-26.)
        for sd,g in zip('LR',ft): q=ST.ik(S.mgfool,S.fx_,FYG+5+9*pull,FH,q,True,-7*h,1.,sd,False,g,t,True)
    S.points([(ft[0][0]+8,FYG+3),(ft[1][0]+4,FYG+3),(FX_-10,FYG+2)],[(92,17),(92,17),(210,24)],np.array([(.20,.11,.06,.55),(.20,.11,.06,.55),(.20,.11,.06,.25)]))
    M=S.mgfool.draw(S.fx_,FYG+(5+9*pull if p>=LIFT_ else 0),FH,t=t,pose=add(q,dangle(t,.6)) if p<LIFT_ else q,face=f,swap=dict(eyes='left'),show=('openL',) if bye else (),flip=True,rot=-7*h,seed=11,shadow=.40,shadow_off=(7,12),shadow_blur=12,rim=.3); P=S.mgfool; S.fM=M; q=[P.point(M,n,*P.parts[n]['pivot']) for n in('handL','handR')]; S.fist=sorted(q) if not bye else [q[1],(q[1][0]+12,q[1][1]+5)]; S.bye=bye; return M
# who pulls, behind him: name, x, y of the feet, height; the dog plays the pipes, the cock crows the time
ROW1=[('worrier',-880,524,262),('cat',-1010,526,262),('rabbit',-1140,528,262)]
SMILE_=dict(rabbit='happy',cat='happy',oni='happy',worrier='relief')
WORK=dict(rabbit='angry',cat='angry',oni='down',worrier='shut')
HIDE=dict(rabbit=('armR',),cat=('armR','drum'),oni=('hand','sleeve'),worrier=('armR',))
#    paw on the thread: picture, the middle of the paw in it, height, turn
CC='assets/cut/cast/'; PAW=dict(rabbit=(CC+'rabbit/armR.png',(.86,.22),92,8),cat=(CC+'cat/armR.png',(.88,.30),92,-4),oni=(CC+'oni/hand.png',(.30,.16),96,22),worrier=(CC+'worrier/armR.png',(.18,.90),150,-68))
def rope(p):
    """where the thread runs behind him: from hand to hand, and its end hangs from the last one. Before LIFT_ it is handed on: the end goes from him to the angel, and on"""
    h=heave(p); f1=S_.fist[0]; e=after(p); A=[(-742-34*h,266),(-806-34*h,300)]; B=[(x+46-34*h,404+4*(i%2)) for i,(n,x,y,hh) in enumerate(ROW1)]; k=has(p)
    if k==0: return [(f1[0]-16,f1[1]+40),(f1[0]-22,f1[1]+92),(f1[0]-14,f1[1]+140)]
    R=[(f1[0]-60,f1[1]+16+(26 if e else 0)+(20 if k<4 else 0))]+A+B[:k-1]; q=R[-1]
    if k==4: return R+[(-1140-34*h,420),(-1166-34*h,462),(-1154-34*h,500)]
    if p>=GIVE[k]-.125: n=B[k-1]; return R+[((q[0]+n[0])/2,(q[1]+n[1])/2+16),(n[0]+16,n[1]-4),(n[0]-6,n[1]+16)]          # held out to the next one
    return R+[(q[0]-24,q[1]+34),(q[0]-30,q[1]+78),(q[0]-20,q[1]+118)]
S_=None
def paws(S,p):
    """the hands that hold the thread, over the thread"""
    h=heave(p); R=rope(p)
    k_=has(p)
    if getattr(S,'anH',None): GR.turned(S,S.anH[0],lambda X:[S.an.part(n,M,**k) for n,M,k in S.anH[1]]) if off(p,'angel')<900 else None          # her hands lie over the thread, too
    for i,(n,x,y,hh) in enumerate(ROW1[:max(0,k_-1)]): im,an,k,r=PAW[n]; q=R[3+i]; S.sprite(im,q[0],q[1]+off(p,n),h=k,rot=r-6*h,anchor=an,edge=.8,shadow=.35,shadow_off=(3,5),shadow_blur=5)
    P=S.mgfool; [S.sprite_m(os.path.join(P.dir,P.parts[n]['img']),S.fM[n],edge=.62,shadow=0) for n in(('handR',) if S.bye else ('handL','handR'))]
def tread(p,who):
    e=swing(p,who); return dict(legL=20*e,legR=-20*e,armL=8*e) if e else {}
def crew(S,t,p):
    """everybody in one line behind him, the thread in their hands; they lean back together. The angel, too, has it in both hands"""
    global S_; S_=S; h=heave(p); e=after(p); F=SMILE_ if e else WORK
    o=off(p,'angel'); sw=swing(p,'angel')
    if o<=0: S.points([(-774-34*h,508.)],[(120,16)],(.20,.11,.06,.30)); S.points([(x-6*h,y-2) for n,x,y,hh in ROW1],[(150,22)]*len(ROW1),(.20,.11,.06,.40))
    S.fist=S.fist if hasattr(S,'fist') else [(-600.,260.)]*2
    x,y=-774-34*h,120.+o; a=-9*h+2.5*sw; k=has(p); S.anH=None
    def lady(X):
        H=S.an.draw(X,y,430.,-a,look=0,hl=(X-34,266+o) if k else (X-60,300) if p<GIVE[0]-.125 else (X-60,262),hr=(X+30,300+o) if k else (X+34,310),head=4,wing=3*h+(14 if o>0 else 0),shadow=.3,late=k<1)
        if k: [S.an.part(n,M,**q) for n,M,q in H]; S.anH=(x,H)
    if o<900: GR.turned(S,x,lady)
    fool(S,t,p)
    lo=p<LIFT_
    for i,(n,x,y,hh) in enumerate(ROW1): j=round((p-SEW)*8)-i; dx_,dy_=((104,18),(70,-20),(34,-30),(8,-8))[max(j,0)] if j<4 else (0,0); x+=dx_; y+=dy_; mine=k>=i+2; now=mine and p<GIVE[i+1]+.125; nxt=not mine and p>=GIVE[i+1]-.125; S.folk[n].draw(x-10*h,y+off(p,n),hh,t=p,pose=tread(p,n),face=F[n] if not lo else SMILE_[n],flip=True,rot=5*swing(p,n)-15*h+(9 if nxt else -4 if now else 0),squash=.94 if now else 1.04 if nxt else 1.,seed=len(n)*7,jitter=.6,hide=HIDE[n] if mine else (),**SHF)
    dx=-70*shut(p); S.folk['oni'].draw(462+dx,536+off(p,'oni'),212,t=p,pose=tread(p,'oni'),rot=5*swing(p,'oni'),face='happy' if e or lo else 'calm',flip=False,seed=21,jitter=.6,**SHF); off(p,'dog')<=0 and S.points([(400+dx,558),(520+dx,554)],[(130,18)]*2,(.20,.11,.06,.40)); S.folk['dog'].draw(400+dx,560+off(p,'dog'),250,t=p,pose=tread(p,'dog'),rot=5*swing(p,'dog'),face='happy' if e or lo else 'calm',flip=False,seed=21,jitter=.6,**SHF); S.folk['cock'].draw(520+dx,556+off(p,'cock'),230,t=p,pose=tread(p,'cock'),rot=5*swing(p,'cock'),face='happy' if e or lo else 'calm',flip=False,seed=28,jitter=.6,**SHF)          # these two look on from the other side
    JK.wrongsew(S,p,heave,off(p,'devil'),swing(p,'devil'))
    if p<CLOSE2: flag(S,p)          # at the last stitch it walks in front of the thread: see front()
KW=dict(h=247.)
def kid(p):
    """the painted child brings the daisy. x, y of its feet, how it stands. In the wide view it holds the flower up; for the last stitch it goes to the seam, jumps, and puts it in"""
    h=heave(p); Y=FLOOR_
    if p<CLOSE2: return (-430-8*h,Y,-7*h,'smile')
    if p<PUT-.75: return (-338.,Y,0,'smile')          # clear of the needle
    i=round((p-PUT+.75)*8); return ((-282.,Y-16,5),(-226.,Y,-3),(-170.,Y-16,5),(-120.,Y,-3),(-104.,Y,0),(-100.,Y+2,2),(-96.,Y,5),(-96.,Y,4),(-96.,Y,0))[min(i,8)]+('smile',)          # four steps; it bends and puts the flower in; there
def handof(x,y,ln): a=math.radians(ln); X,Y=57*1.647,-176*1.647; return x+X*math.cos(a)-Y*math.sin(a),y+X*math.sin(a)+Y*math.cos(a)
def ksq(p): return pick(p,[(0,1.),(PUT-.125,.86),(PUT,.76),(PUT+.25,.84),(PUT+.375,1.)])
def flag(S,p):
    x,y,ln,hd=kid(p); o=off(p); o<=0 and S.points([(x,FLOOR_-2)],[(84,14)],(.20,.11,.06,.40))
    if p>=BYE: CH.put(S,x,y+o,'hang','up' if p<LAST else 'smile',5*swing(p,'child') if o else pick(p,[(0,0.),(BYE+.125,-5.),(BYE+.25,5.),(BYE+.375,-5.),(BYE+.5,5.)]),-4,1,1,sq=1.05 if o<0 else 1.,**KW); return          # it turns to him and lifts its hand
    CH.put(S,x,y,'hang',hd,ln,-3,0,0,sq=ksq(p),**KW)
def daisyat(p,T):
    """the poet's daisy: in the child's hand; then in the seam"""
    if p<PUT+.001: x,y,ln,_=kid(p); q=handof(x,y,ln); q=(q[0],y+(q[1]-y)*ksq(p)); return q[0],q[1]-30,-12+2*math.sin(p*2),.72
    b=T.pt(0.,FLV); return b[0],b[1],[10,-12,-2,-6][min(round((p-PUT)*8),3)],[1.12,1.05,1.][min(round((p-PUT)*8),2)]
def flower(S,p,T,top=False):
    x,y,r,k=daisyat(p,T); S.sprite('assets/cut/s18/daisy_top.png' if top else 'assets/cut/s18/daisy.png',x,y,h=205*k,rot=r,anchor=(.60,.62),tint=(1.1,1.08,1.04),**({} if top else dict(shadow=.4,shadow_off=(5,8),shadow_blur=8,edge=.6)))
def seam(S,T,t,p):
    S.needle=None
    if p>=ST0:
        u=pick(p,[(0,0.),(SHUTT-.125,.30),(SHUTT,.62),(SHUTT+.125,1.08),(SHUTT+.25,1.)])          # four poses: the zigzag is drawn tight, and what is left are five bars
        if u: q=TR.stitch(T,N-1,N)[1]; S.needle=(lerp(q[0],T.x+72,min(u,1.)),q[1],0.); bars(S,T,u)
        else:
            t0=KP.thread; KP.thread=sewn
            try: S.needle=TR.sew(S,T,done(p),N,width=11.)
            finally: KP.thread=t0
def falls(p,Q):
    """the thread when they go: each end goes with the one who holds it. He has opened his hand: between the Marotte and the angel it hangs at once in one slack bow, lies down on the ground and slides away after them; nothing holds it up at his leg"""
    W=['angel','angel']+[r[0] for r in ROW1]+['rabbit']*9; R=[(a,b+min(600.,off(p,w))) for (a,b),w in zip(Q[6:],W)]; A=np.array([Q[0][0],Q[0][1]+min(600.,off(p,'needle'))]); B=np.array(R[0]); old=np.array(Q[:7],float); g=np.r_[0,np.cumsum(np.hypot(*np.diff(old,axis=0).T))]; u=np.linspace(0,1,12); o=np.stack([np.interp(u*g[-1],g,old[:,k]) for k in(0,1)],1); w=pick(p,[(0,0.),(LEAVE,.45),(LEAVE+.125,.85),(LEAVE+.25,1.)]); n=A+(B-A)*u[:,None]; n[:,1]=np.minimum(n[:,1]+300*4*u*(1-u),np.maximum(512+min(off(p,'needle'),off(p,'angel')),n[:,1])); q=o*(1-w)+n*w; return [A]+[tuple(v) for v in q[1:-1]]+R
def front(S,T,t,p):
    """the thread through all the hands, the daisy, and the Marotte, who is the needle"""
    h=heave(p); e=after(p); f1,f2=S.fist
    i=int((p-ST0)/GAP+1e-6) if p>=ST0 else -1; u=p-T_(min(max(i,0),N-1)); nx,ny,na=S.needle or (0,0,0); taut=PULL-.13<u and (u<PULL+.5 or p>=LASTPULL) and i>=0
    if p<ST0: v=clamp((p-LIFT_)/.375); b=TR.stitch(T,0,N)[0]; mx,my=lerp(f2[0]+50,b[0],v),lerp(f2[1]+70,b[1],v)-90*hopy(v); mr=lerp(-10,24,v); sq=1.05
    else: side=1 if .3<u<GAP-.3 or p>=LASTPULL else -1; mx,my=nx,ny+6; mr=24*side*(1 if not taut else .6); sq=.90 if u<.125 or .375<=u<.5 else 1.04
    if True: Q=[(mx,my-20),((mx+f2[0])/2,(my+f2[1])/2+(74 if e else 0 if taut else 60)),f2,((f1[0]+f2[0])/2,(f1[1]+f2[1])/2+4),f1]+rope(p); Q=falls(p,Q) if p>=LEAVE else Q; p<LEAVE+.875 and yarn(S,Q,8.,True,shadow=.40); paws(S,p)
    if p>=CLOSE2: flag(S,p)
    flower(S,p,T); flower(S,p,T,True) if p>=PUT else None
    S.N.M.draw(mx,my+off(p,'needle'),310,t=t,pose=dangle(t,.8,1.6),face='concentrate' if not e else 'happy',flip=True,rot=mr+7*swing(p,'needle'),squash=sq,seed=11,shadow=.36,shadow_off=(6,10),shadow_blur=10,rim=.3)
FLV=.60          # where the daisy sits in the seam: low, so that later the poet's flower is given above it and nobody mixes them up
def bars(S,T,u,prick=True):
    """the last pull draws the zigzag tight: what is left are five short red bars across the closed line. u 0..1"""
    e=np.array([T.pt(0.,v)[1] for v in(-1.,1.)]); ys=np.linspace(e[0]-8,e[1]+8,60); w=np.linspace(0,1,60); q=np.stack([T.x+5*np.sin(ys*.045)+3*np.sin(ys*.13+1),ys],1); so=KP._P(S)['soft']; KP._ribbons(S,so,[(q+[3.,4.],13*np.sin(np.pi*w)**.4+2,0.)],1.,0,.30*min(u,1.),(.20,.10,.06)); KP._ribbons(S,so,[(q,6.*np.sin(np.pi*w)**.4+1.,0.)],1.,0,.50*min(u,1.),(.24,.12,.07))
    for i in range(N):
        a,b=[np.array(v,float) for v in TR.stitch(T,i,N)]; y=(a[1]+b[1])/2; sg=9 if i%2 else 14; a=a+(np.array([T.x-62-6*(i%3),y-sg])-a)*u; b=b+(np.array([T.x+62+5*((i+1)%3),y+sg])-b)*u
        for v in(a,b): S.sprite(KP.A+'prick.png',v[0],v[1],w=54) if prick else S.points([tuple(v)],[(26,20)],(.10,.06,.05,.70))          # in the finished picture only a small dark hole: no pale skin on the grass
        if u<1. and i<N-1: c=np.array(TR.stitch(T,i+1,N)[0],float); yarn(S,[tuple(b),tuple((b+c)/2),tuple(c)],8.*(1-u)+1.,True,shadow=.2,fray=False,tint=(.72,.62,.64))
        yarn(S,[tuple(a),((a[0]+b[0])/2,(a[1]+b[1])/2+4),tuple(b)],13.,True,shadow=.45,fray=False,v0=.17*i)
def small(S,P):
    """small stitches down the longest crack, over the edge of the picture, to the last pinhole in the margin"""
    q=KP.resample(P,4.); n=int(len(q)*4/44); T=np.gradient(q,axis=0); T/=np.hypot(*T.T)[:,None]; so=KP._P(S)['soft']; KP._ribbons(S,so,[(q,np.full(len(q),4.5),0.)],1.,0,.45,(.28,.14,.08))
    for i in range(n):
        j=int((i+.5)*len(q)/n); d=np.array([-T[j][1],T[j][0]]); d=d+T[j]*.28*(1 if i%2 else -1); L=21+4*(i%3); a,b=q[j]-d*L,q[j]+d*L; KP.thread(S,[tuple(a),tuple(q[j]+[0,1.5]),tuple(b)],width=9.,shadow=.40,fray=False,v0=.21*i)
def stitched(S,T,prick=True):
    """the scar in the finished picture. prick=False: no pale skin round the needle holes (close views, on the grass); the last page keeps them, because scene 19 begins on it"""
    bars(S,T,1.,prick); x,y=T.pt(0.,FLV); [S.sprite(f'assets/cut/s18/{n}.png',x,y,h=205,rot=-6,anchor=(.60,.62),**fx) for n,fx in(('daisy',dict(shadow=.4,shadow_off=(4,7),shadow_blur=7)),('daisy_top',{}))]
import jokes18 as JK
def setup(S): S.tex('assets/cut/s18/daisy.png'); S.tex('assets/cut/s18/daisy_top.png')
