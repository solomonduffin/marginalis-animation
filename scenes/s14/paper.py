"""The paper people: a strip of vellum along the foot of the frame, a crowd at 8 poses a second, and the Fool's own proud tower."""
from kit import *
from kit.motion import dangle
import numpy as np, math, skia
from vmoves import *
from vmoves import _own
from clock import tau,near,CUT0,CUT1,step
C='assets/cut/cast/'; GY=462.                                       # the ground line in paper units
TX=-196.; TH=352.; TS=TH/2148; AX=490/1134; TUFT=9.4                          # the tower of scene 09: place of its foot, height, scale, where the middle of its shaft is
def tpt(x,rot,px,py):
    '''a pixel of the tower picture -> paper units, with the tower at x, leaning rot degrees'''
    a=math.radians(rot); u,v=(px-490)*TS,(py-2148)*TS; return x+u*math.cos(a)-v*math.sin(a),GY+5+u*math.sin(a)+v*math.cos(a)
sm=lambda t,a,b:(lambda u:u*u*u*(u*(u*6-15)+10))(min(1.,max(0.,(t-a)/(b-a))))
def ks(t,K):
    if t<=K[0][0]: return K[0][1]
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<=b: return x+(y-x)*sm(t,a,b)
    return K[-1][1]
# groups of people, as people stand: (centre, [(name, dx, height, looks left, dy)]); the ground by the tower and under the finger stays free
G=[(-905,[('vil_green',-34,64,0,-5),('vil_redlady',12,62,0,3),('kneel_blue',52,44,0,9)]),
(-752,[('wrk_mason',-22,62,0,6),('vil_pilgrim',20,63,0,-5)]),
(-622,[('vil_astronomer',-52,64,0,2),('vil_yellow',-16,61,0,-6),('sol_red',26,72,0,-4),('vil_orange',60,60,0,8)]),
(-462,[('vil_redhood',-26,63,0,-5),('kneel_beard',6,45,0,9),('vil_overseer',34,63,0,-3)]),
(-318,[('vil_pinkrobe',-18,62,0,-4),('kneel_red',22,44,0,8)]),
(-68,[('kneel_dark',-24,44,1,8),('vil_pointer',8,64,1,-5),('vil_bluelady',44,61,1,2)]),
(108,[('trm_red',-20,64,1,-3),('vil_astronomer',26,63,1,6)]),
(292,[('vil_green',-70,63,1,-6),('wrk_hod',-36,60,1,5),('sol_green',4,73,1,-6),('vil_rosegown',38,60,1,7),('vil_overseer',74,63,1,-4)]),
(468,[('vil_pilgrim',-26,62,1,-5),('kneel_green',6,45,1,9),('trm_pink',36,62,1,-1)]),
(612,[('vil_redhood',-20,63,1,-4),('vil_bluelady',22,62,1,5)]),
(752,[('vil_pointer',-52,62,1,3),('vil_green',-18,64,1,-6),('kneel_red',14,45,1,9),('sol_red',48,72,1,-5)]),
(908,[('vil_yellow',-36,62,1,5),('vil_astronomer',4,64,1,-5),('trm_red',42,64,1,2)])]
CROWD=[]; RUN=set()
for gx,g in G:
    for n,dx_,h,fl,dy in g: CROWD.append((n,gx+dx_,h,fl,(math.sin(gx*.37+dx_*1.9)*43.7)%1.,dy))
CROWD=[(n,x,h*1.22,f,p,d) for i,(n,x,h,f,p,d) in enumerate(CROWD) if i%4!=3]      # fewer, larger, sharp
CROWD.sort(key=lambda c:c[5]); RUN={i for i,c in enumerate(CROWD) if not c[0].startswith(('kneel','sol','trm','wrk')) and abs(c[1]-430)<190 and i%2==0}        # these make a run for it
def psetup(S):
    d=S.pp=dict(cast={n:Puppet(S,C+n) for n in {c[0] for c in CROWD}}); d['fool']=Puppet(S,'assets/cut/fool/motley'); d['tower']=S.tex('assets/cut/s14/tower_dial.png'); d['tuft']=S.tex('assets/cut/s14/tuft.png'); d['stone']=[S.tex(f'assets/cut/s14/stone{i}.png') for i in(0,1,2)]; d['mar']=Puppet(S,'assets/cut/fool/marotte_short'); d['strip']=S.tex('assets/cut/s14/strip.png'); d['turf']=S.tex('assets/cut/s14/turf.png'); d['crow']=[S.tex(f'assets/plates/s02/crow{i}.png') for i in(0,1,2)]; d['furrow']=S.tex('assets/plates/s02/furrow_tip.png'); d['hats']=[S.tex(C+n) for n in('hat_straw.png','hat_mauve.png','hat_grey.png')]
def pcam(t):
    """zoom and centre of the paper layer, following the push-in"""
    rt=t; t=tau(t)
    if rt<CUT1: z,_,cx,cy=near(rt); return z,cx,cy-(1-sm(t,1.9,4.6))*560          # one long push towards the tower
    lean=ks(t,[(8.7,0.),(11.,1.),(14.9,1.),(17.,0.)]); k=lean; z=1+.5*k; cx=60*k
    return z,cx,(GY-430/1.5)*k-(1-sm(t,1.9,4.6))*560-sm(rt,17.6,20.2)*640
TOUCH=15.08; SHOVE=15.24; UP=15.5; FALLS=[(8.10,1.),(8.22,.7),(14.74,1.),(14.76,.6)]          # the finger touches the tower; shoves it; it stands. When stones break off, and how large
def push(t):
    """the tower: shift and lean (degrees). It is falling; the finger sets it straight with one shove."""
    if t<CUT1-1e-6: return 0.,ks(t,[(2.5,3.),(2.95,5.),(3.4,3.8),(3.9,4.6),(7.46,4.6),(7.62,11.),(7.8,9.4),(8.02,9.6),(8.2,16.),(8.36,14.6),(8.62,15.)])          # crooked from the first moment; then it gives way in two jerks (the third is in the close shot)
    return 0.,ks(t,[(14.5,10.5),(14.70,10.5),(14.86,17.5),(14.98,16.),(SHOVE,16.4),(UP,-3.2),(UP+.14,1.8),(UP+.28,-.7),(UP+.42,0.)])          # once more it gives way; the finger touches it, and with one shove it stands
def tower_at(t):
    z,cx,cy=pcam(t); dx,rot=push(t); x,y=tpt(TX+dx,rot,838 if t<CUT1 else 800,1190); return (x-cx)*z,(y-cy)*z
BIRDS=[(np.random.default_rng(40+i).random(6)) for i in range(26)]
def birds(S,t):
    """the birds of the shoulder towns leave when the giant bends"""
    p=step(t); S.camera(0,0,0,1.)
    for i,r in enumerate(BIRDS):
        side=i%5==4; u=p-9.0-1.1*r[0]
        if u<0 or u>7: continue
        x=(840 if side else 420)+90*(r[1]-.5)+(1 if side else -1)*(60+150*r[2])*u+16*math.sin(u*2+r[3]*6); y=20+30*r[4]-(95+70*r[5])*u*(1-.055*u)+10*math.sin(u*3.1+r[1]*6); f=[0,1,2,1][int(p*8+i*1.7)%4]
        S.sprite(S.pp['crow'][f],x,y,w=(20+15*r[3])*min(1,.6+u*.4),flip=side,rot=(-14 if not side else 14)*min(1,u),tint=(.55,.38,.42),shadow=0)
def paper(S,t,cam):
    d=S.pp; p=step(t); z,cx,cy=pcam(t); q=tau(t)
    flock(S,t)
    if 8.9<q<17.5: birds(S,q)
    if cy<-530: return
    j=sm(q,8.9,11.1)*(1-sm(q,15.1,17.3)); ecl=sm(t,17.2,20.3); S.camera(cx,cy,0,z); S.light=(-1.6,-2.); lum=1-.24*j
    def tone(x,b=1.):
        """warm light from the sun; the shadow of the god comes over them from the right"""
        k=j*min(1,max(0,.45+x/900)); q=np.array([1.04,.93,.80])*(1-.34*k)*b*(1-.5*ecl); q=q*(1-ecl)+np.array([.62,.72,.80])*.72*ecl; return tuple(q)
    S.sprite(d['strip'],-60,GY-10,w=2700,anchor=(.5,0),tint=tone(0,.90),sat=.9,shadow=.55,shadow_off=(0,-7),shadow_blur=22,rim=.3)
    S.sprite(d['turf'],-420,GY+13,w=1450,anchor=(.5,.5),tint=tone(-300,.92),sat=.85,shadow=.3,shadow_off=(2,4),shadow_blur=6); S.sprite(d['turf'],760,GY+14,w=1300,flip=True,anchor=(.5,.5),tint=tone(700,.92),sat=.85,shadow=.3,shadow_off=(2,4),shadow_blur=6)
    dx,rot=push(t); x=TX+dx
    S.sprite(d['tower'],x,GY+5,h=TH,rot=rot,anchor=(AX,1),tint=tone(TX,1.04),sat=.95,shadow=.5,shadow_off=(7,6),shadow_blur=11,rim=.42)
    fool(S,d,t,p,tpt(x,rot,455,305),rot,tone(TX,1.06))
    stones(S,d,t,p,tone(TX,1.))
    S.sprite(d['tuft'],x+8,GY-13,w=230,sy=.50,anchor=(.5,0),tint=tone(TX,.92),sat=.85,shadow=.25,shadow_off=(0,-2),shadow_blur=4)          # it stands in the grass, both corners
    crowd(S,d,t,p,j,tone,x)
    marotte(S,d,t,p,tone)
def stones(S,d,t,p,tint):
    """what breaks off the wall when it gives way: paper, 8 poses a second"""
    for i,(t0,k) in enumerate(FALLS):
        u=p-t0
        if not 0<=u<.9 or (t0<CUT1)!=(t<CUT1): continue
        x,y=tpt(TX,push(t0+.1)[1],1105,330); y+=-46*u+430*u*u if t<CUT1 else 1150*u*u          # the second time they are down before the finger is there
        if y>GY+16: continue
        S.sprite(d['stone'][i%3],x+4+(46+18*(i%3) if t<CUT1 else 60*(i-3)-10)*u,y,w=24*k**.5+3,rot=u*(260 if i%2 else -190)+40*i,tint=tint,shadow=.4,shadow_off=(3,4),shadow_blur=4,rim=.2)
def flock(S,t):
    """a few birds cross the sun from the first frame on: paper, 8 poses a second, in front of the giants"""
    if t>4.2: return
    p=step(t); k=1-.45*sm(t,.0,3.4); S.camera(0,0,0,1.)
    for i in range(7):
        r=np.random.default_rng(300+i).random(5); u=p-.05*i; x=-470+(250+50*r[0])*u-62*i*(1 if i%2 else .6)+30*r[1]; y=-10-46*u*(1+.4*r[2])+44*((i+1)//2)*(1 if i%2 else -1)*.7+12*math.sin(p*3+r[3]*6)
        S.sprite(S.pp['crow'][[0,1,2,1][int(p*8+i*1.7)%4]],x*k,y*k,w=(54+20*r[4])*k,flip=False,rot=-10+6*math.sin(p*2+i),tint=(.30,.16,.17),shadow=0)
def slide(k):
    """on his heels, down the crooked floor"""
    return dict(torso=20+3*k,head=10,crest=34,armL=128+10*k,foreLo=30,armR=-104+10*k,foreR=-30,h_compass=10,legL=42,shinL=-8,legR=22,shinR=-6,tasL=30,tasR=34,earL=20,earR=20)
def hold(k):
    """over the wall, looking down"""
    return dict(torso=-34+2*k,head=-14+3*k,crest=-30+4*k,armL=72,foreLo=10,armR=-70,foreR=-30,h_compass=-20,legL=36,shinL=-52,legR=-14,shinR=-20,tasL=-24+6*k,tasR=-20-6*k,earL=-16,earR=-16)
def fool(S,d,t,p,top,rot,tint):
    """small on his tower in the wide shots: proud, then frozen; after the cut he crouches where the close shot left him"""
    H=775*TS; k=1 if int(round(p*8))%2 else -1; k2=1 if int(round(p*4))%2 else -1; q=tau(p); dy=0.; dx=0.; show=('compass','crown'); fl=True; hop=0.; seat=False
    CR=dict(torso=14,head=-5,crest=-22+2*k,armL=30,foreLo=136,armR=50,foreR=50,h_compass=20,legL=100,shinL=-138,legR=62,shinR=-134)
    a_=math.radians(rot)
    if 2.55<=p<3.5 or 7.45<=p<CUT1:
        fl=True
        if p<8.0: dx=10 if p>7 else 0; pose=dict(head=-10*k,crest=26*k,torso=-9+5*k,armL=112-14*k,foreL=26,armR=-46+22*k,foreR=-20,legL=20,shinL=-10,legR=-20,shinR=12,tasL=22*k,tasR=22*k); f='shock' if p<3.2 or p>7 else 'worry'          # it gives way under him: he rows with his arms
        else: dx=[10,18,30,42,52][min(4,int(round((p-8.)*8)))]; pose=slide(k); f='shock'; show+=('openL',)          # and slides
    elif p<CUT1:
        if q<8.6: pose=add(dict(head=5*math.sin(p*1.3),armR=-34-26*max(0,math.sin(p*1.05)),foreR=-20,armL=34,foreL=30,crest=8*math.sin(p*2),torso=2*math.sin(p*1.1),legL=9,legR=-9),dangle(p,8)); f='smug'
        elif q<9.6: pose=add(dict(head=10,crest=22,torso=5,armL=30,foreL=20,armR=-24,legL=8,legR=-10),dangle(p,1.2)); f='curious' if q<9.1 else 'wonder'
        else: pose=dict(head=14+k*1.2,crest=27+k*3,torso=9,armL=70+k*2,foreLo=70,armR=-44-k*2,foreR=-30,legL=12,shinL=-10,legR=-20,shinR=16,tasB=-6*k); f='shock'; show+=('openL',)      # frozen, one hand up
    elif p<14.7: pose=CR; dx=-12; f='worry'; show+=('openL',)          # crouched round the Compass, where the close shot left him
    elif p<14.95: dx=14 if p<14.8 else 44; pose=slide(k); f='shock'; show+=('openL',)          # it gives way again, he slides
    elif p<SHOVE+.1: dx=62; pose=hold(k); f='shock'; show+=('openL',)          # and hangs over the wall. The finger touches it
    elif p<15.8: i=min(3,int(round((p-15.375)*8))); dx=[44,22,2,-6][i]; hop=[-16,-40,-34,-8][i]; pose=dict(head=[14,-8,-12,6][i],crest=[40,30,-30,-40][i],torso=[10,-4,4,10][i],armL=[130,150,140,110][i],foreLo=30,armR=[-110,-130,-120,-90][i],foreR=-24,legL=[40,62,80,86][i],shinL=[-30,-50,-30,-10][i],legR=[-30,30,60,72][i],shinR=[10,-40,-30,-4][i],tasL=30*k,tasR=30*k,earL=32*k,earR=32*k); f='shock'; show+=('openL',)          # up it goes, and he with it
    elif p<17.1: n_=int(round((p-15.875)*8)); hop=[0,-6,0][min(2,n_)]; seat=True; pose=add(dict(head=[-10,8,2][min(2,n_)]+1.5*k2,crest=[-40,20,-12][min(2,n_)],torso=12,armL=-34 if n_<3 else 30,foreLo=16,armR=-46,foreR=-20,h_compass=30,legL=84,shinL=-8,legR=72,shinR=2),dangle(p,1.)); f='shock' if n_<3 else 'wonder' if p<16.6 else 'worry'; show+=('openL',)          # and sits: how large that finger is, how small his ring
    else: pose=add(dict(head=12,armL=40,foreL=10,armR=-30,foreR=-10,crest=-16,torso=2,legL=8,legR=-10),dangle(p,1.)); f='worry'            # looks after it, alone again with his Compass
    top=(top[0]+dx*math.cos(a_),top[1]+dx*math.sin(a_)); dx=0.
    M=d['fool'].solve(top[0]+dx,top[1],H,pose,fl,rot,1.,.5,3,t); dy=top[1]+4.-max(d['fool'].point(M,s_,150,1185)[1] for s_ in('shinL','shinR'))+hop          # he stands on his lower foot, whatever the knees do
    if seat: dy=top[1]+3.-max(d['fool'].point(M,'hips',400,500)[1],max(d['fool'].point(M,s_,150,1100)[1] for s_ in('shinL','shinR'))-5)+hop
    e_=1.7/pcam(t)[0]          # a dark edge like the ink of the giants: he must not be lost against the pale cloud
    if t<17.2:
        for a in range(8): d['fool'].draw(top[0]+dx+e_*math.cos(a*math.pi/4),top[1]+dy+e_*math.sin(a*math.pi/4),H,t=t,pose=pose,face=f,show=show,flip=fl,rot=rot,seed=3,tint=(.3,.3,.3),flat=1.,flatcol=(.13,.06,.045),shadow=0,rim=0,edge=0.,jitter=.5)
    d['fool'].draw(top[0]+dx,top[1]+dy,H,t=t,pose=pose,face=f,show=show,flip=fl,rot=rot,seed=3,tint=tuple(.94*v for v in tint),sat=1.12,shadow=.35 if t>=17.2 else 0,shadow_off=(3,4),shadow_blur=5,rim=.42 if t>=17.2 else .12,jitter=.5)
M0,M1=16.625,17.75
def marotte(S,d,t,p,tone):
    """she is looking for him: hops along the green strip among the little people, always towards his tower"""
    if not M0<=p<M1: return
    n=int(round((p-M0)*8)); u=n/8/(M1-M0-.125); h=[0,34,48,26][n%4]; x=262-330*u; sq=.88 if n%4==0 else 1.05
    S.draw2d(lambda c:c.drawOval(skia.Rect.MakeXYWH(x-22+.2*h,GY+33,44-.4*h,7),skia.Paint(Color=skia.Color(30,24,12,int(105-h)),AntiAlias=True)),key=('mshadow',n))          # her shadow
    d['mar'].draw(x,GY+36-h,150,t=t,pose=dict(stick=[-4,-14,-10,3][n%4],head=[8,-6,-10,6][n%4],crest=[14,-20,-8,18][n%4],earL=[16,-22,-10,20][n%4],earR=[-12,20,10,-18][n%4],thread=[10,-24,-30,8][n%4]),face='worry' if n<6 else 'happy',flip=False,squash=sq,seed=9,tint=(1.22,1.08,.96),shadow=.5,shadow_off=(2,5),shadow_blur=5,rim=.3)
def crowd(S,d,t,p,j,tone,tx):
    o=tau(p)                                                                  # the old timing, for what they react to; p keeps the 8 poses
    for i,(n,x,h,fl,ph,yy) in enumerate(CROWD):
        P=d['cast'][n]; q=p+ph*3; near=math.exp(-((x-TX)/420)**2); t0=9.3+.0011*abs(x-650)+ph*.35; face='shock'; k=P.rig.get('up',{}); po=LOOKUP(P,q,ph*6)
        if o<9.0+ph*.5:                                                          # wonder, slow turns of the head, now and then a hand to the hat
            cyc=(q*.23+ph)%1; face='shock' if cyc<.7 else 'calm'
            if cyc<.34 and k: po=add(po,_own(P,{a:v*(.92+.06*math.sin(q*2)) for a,v in k.items()}))
            x+=0
        elif o<t0+.35: po=add(po,_own(P,{a:v for a,v in k.items()})); face='shock'                 # they see it coming
        elif o<13.4:                                                              # crouch, hold on to hats
            u=min(1,(o-t0-.35)/.4); po=add(TREMBLE(P,p,ph),_own(P,{a:v*.95 for a,v in k.items()})); r=P.rig.get('kneel')
            if ph>.35 or n.startswith('kneel'): po.update(KNEEL(P,h,u) if not n.startswith('kneel') else {})
            face='scared' if ph<.75 else 'shock'
        elif o<15.2: po=add(LOOKUP(P,p,ph),{}); po['head']=(-4 if (x<tx)!=bool(fl) else 0); face='shock' if o<14.5+ph*.4 else ('blink' if (p*8)%5<1 else 'calm')      # nobody breathes
        elif t<17.6:                                                             # look at each other
            u=int((p*1.6+ph)%2); fl=fl if u else 1-fl; po=IDLE(P,p,ph); face=['calm','shock','calm','happy'][int(ph*3.9)]
        else: po=LOOKUP(P,p,ph); face='shock'
        run=0
        if SHOVE+.1<=t<16.67 and abs(x-TX)<470 and k and not n.startswith('kneel'):          # up it goes: hands in the air, a hop
            b_=int(round(p*8)+ph*9)%4; po=add(LOOKUP(P,p,ph),_own(P,{a:v*(1. if b_<2 else .7) for a,v in k.items()})); face='shock' if t<UP+ph*.3 else 'happy'; yy=yy-[0,7,9,2][b_]*(t>UP+ph*.3)
        if 9.4<o<11.2 and i in RUN: u=(o-9.4)/1.8; run=(-1)*150*u*(1 if x>TX else -1); po=add(VWALK(P,p,h,2.6,1.5,ph*6),_own(P,k)); fl=1; face='scared'          # a few make a run for it
        elif o>=11.2 and i in RUN: run=-150
        if run<-60 and o>=11.2: pass
        S.sprite(S.pp['blob'],x+run,GY+5,w=h*.62,opacity=.38,anchor=(.5,.5)) if 'blob' in S.pp else None
        P.draw(x+run,GY+6+yy,h,t=t,pose=po,face=face,flip=bool(fl),seed=20+i,tint=tone(x),shadow=.4,shadow_off=(2,4),shadow_blur=5,rim=.22,sharp=-1.6,contrast=1.08)
    # one hat does not wait
    if o>9.6: u=min(2.,o-9.6); S.sprite(d['hats'][0],520-150*u,GY-60-80*u+56*u*u,w=25,rot=-u*165-30,tint=tone(400),shadow=.3,shadow_off=(2,4),shadow_blur=4)
