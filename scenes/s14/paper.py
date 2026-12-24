"""The paper people: a strip of vellum along the foot of the frame, a crowd at 8 poses a second, and the Fool's own proud tower."""
from kit import *
from kit.motion import dangle
import numpy as np, math
from vmoves import *
from vmoves import _own
C='assets/cut/cast/'; GY=462.                                       # the ground line in paper units
TX=-196.; TH=158.; TW=TH*290/1347                                   # the tower: place, height, width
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
(-68,[('kneel_blue',-24,44,1,8),('vil_pointer',8,64,1,-5),('vil_redlady',44,61,1,2)]),
(108,[('trm_red',-20,64,1,-3),('vil_astronomer',26,63,1,6)]),
(292,[('vil_green',-70,63,1,-6),('wrk_hod',-36,60,1,5),('sol_green',4,73,1,-6),('vil_orange',38,60,1,7),('vil_overseer',74,63,1,-4)]),
(468,[('vil_pilgrim',-26,62,1,-5),('kneel_beard',6,45,1,9),('vil_yellow',36,61,1,-1)]),
(612,[('vil_redhood',-20,63,1,-4),('vil_redlady',22,62,1,5)]),
(752,[('vil_pinkrobe',-52,62,1,3),('vil_green',-18,64,1,-6),('kneel_red',14,45,1,9),('sol_red',48,72,1,-5)]),
(908,[('vil_yellow',-36,62,1,5),('vil_astronomer',4,64,1,-5),('trm_red',42,64,1,2)])]
CROWD=[]; RUN=set()
for gx,g in G:
    for n,dx_,h,fl,dy in g: CROWD.append((n,gx+dx_,h,fl,(math.sin(gx*.37+dx_*1.9)*43.7)%1.,dy))
CROWD.sort(key=lambda c:c[5]); RUN={i for i,c in enumerate(CROWD) if not c[0].startswith(('kneel','sol','trm','wrk')) and abs(c[1]-430)<190 and i%2==0}        # these make a run for it
def psetup(S):
    d=S.pp=dict(cast={n:Puppet(S,C+n) for n in {c[0] for c in CROWD}}); d['fool']=Puppet(S,'assets/cut/fool/motley'); d['tower']=S.tex('assets/cut/s14/tower.png'); d['strip']=S.tex('assets/cut/s14/strip.png'); d['turf']=S.tex('assets/cut/s14/turf.png'); d['crow']=[S.tex(f'assets/plates/s02/crow{i}.png') for i in(0,1,2)]; d['furrow']=S.tex('assets/plates/s02/furrow_tip.png'); d['hats']=[S.tex(C+n) for n in('hat_straw.png','hat_mauve.png','hat_grey.png')]
def pcam(t):
    """zoom and centre of the paper layer, following the push-in"""
    z=ks(t,[(8.7,1.),(11.,1.5),(14.9,1.5),(17.,1.)]); k=(z-1)/.5; return z,60*k,(GY-430/1.5)*k-(1-sm(t,1.9,4.6))*230-sm(t,17.6,20.2)*300
def push(t):
    """the tower: shift and lean (degrees). It stands a little crooked; it is moved slightly to the left."""
    return ks(t,[(13.55,0.),(14.15,-36.)]),float(keys(t,[(0,2.6),(13.5,2.6),(13.72,-1.6),(14.12,-2.2),(14.3,1.2),(14.5,-.5),(14.7,0.),(21,0.)]))
def tower_at(t):
    z,cx,cy=pcam(t); dx,_=push(t); return (TX+dx+TW*.5-cx)*z,(GY-TH*.54-cy)*z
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
    d=S.pp; p=step(t); z,cx,cy=pcam(t)
    if 8.9<t<17.5: birds(S,t)
    if cy<-190: return
    j=sm(t,8.9,11.1)*(1-sm(t,15.1,17.3)); ecl=sm(t,17.2,20.3); S.camera(cx,cy,0,z); S.light=(-1.6,-2.); lum=1-.24*j
    def tone(x,b=1.):
        """warm light from the sun; the shadow of the god comes over them from the right"""
        k=j*min(1,max(0,.45+x/900)); q=np.array([1.04,.93,.80])*(1-.34*k)*b*(1-.5*ecl); q=q*(1-ecl)+np.array([.62,.72,.80])*.72*ecl; return tuple(q)
    S.sprite(d['strip'],-60,GY-10,w=2700,anchor=(.5,0),tint=tone(0,.90),sat=.9,shadow=.55,shadow_off=(0,-7),shadow_blur=22,rim=.3)
    S.sprite(d['turf'],-420,GY+13,w=1450,anchor=(.5,.5),tint=tone(-300,.92),sat=.85,shadow=.3,shadow_off=(2,4),shadow_blur=6); S.sprite(d['turf'],760,GY+14,w=1300,flip=True,anchor=(.5,.5),tint=tone(700,.92),sat=.85,shadow=.3,shadow_off=(2,4),shadow_blur=6)
    dx,rot=push(t); x=TX+dx
    if dx<-1: S.sprite(d['furrow'],x+TW*.5-3,GY+7,w=-dx+9,sy=.55,anchor=(0,.5),tint=tone(TX,.75),shadow=0)          # bare earth where the tower stood
    top=(x+math.sin(math.radians(rot))*TH*.93,GY-TH*.93)
    fool(S,d,t,p,top,rot,tone(TX))
    S.sprite(d['tower'],x,GY+5,h=TH,rot=rot,anchor=(.5,1),tint=tone(TX,1.02),sat=.95,shadow=.45,shadow_off=(5,4),shadow_blur=9,rim=.25)
    crowd(S,d,t,p,j,tone,x)
def fool(S,d,t,p,top,rot,tint):
    H=64; k=1 if int(round(p*8))%2 else -1; k2=1 if int(round(p*4))%2 else -1; dy=27; dx=0.
    if p<8.6: pose=add(dict(head=5*math.sin(p*1.3),armR=-28-26*max(0,math.sin(p*1.05)),foreR=-20,armL=26,foreL=30,crest=8*math.sin(p*2),torso=2*math.sin(p*1.1)),dangle(p,8)); f='smug' if p<4.4 or 6.4<p<7.2 else 'delight'; dy=23      # proud of his tower, measures the air with the compass
    elif p<10.: pose=add(dict(head=-15,crest=22,torso=-5,armL=30,foreL=20,armR=-24),dangle(p,14)); f='curious' if p<9.1 else 'wonder'; dy=23
    elif p<13.5: pose=dict(head=-17+k*1.2,crest=27+k*3,torso=-7,armL=44+k*2,armR=-40-k*2,foreL=-34,foreR=30,tasA=6*k,tasB=-6*k); f='shock'; dy=28+.5*k        # frozen, both hands on the wall
    elif p<14.45: pose=dict(head=22*k,crest=-36*k,torso=10*k,armL=128+14*k,armR=-122+14*k,foreL=24,foreR=-24,tasA=42*k,tasB=-42*k,tasL=30*k,tasR=30*k,earL=32*k,earR=32*k); f='shock'; dy=23-2.5*k; dx=2.4*k
    elif p<15.6: pose=dict(head=9*k2,crest=-14,torso=5*k2,armL=48,armR=-46,foreL=-40,foreR=36,tasA=10*k2,tasB=10*k2,earL=8*k2); f='shock' if p<15.1 else 'blink'; dy=30
    else: pose=add(dict(head=-9,armL=44,armR=-42,foreL=-34,foreR=32,crest=-20,torso=-3),dangle(p,7)); f='worry'; dy=29
    d['fool'].draw(top[0]+dx,top[1]+dy,H,t=t,pose=pose,face=f,show=('compass',),flip=True,rot=rot,seed=3,tint=tint,shadow=.35,shadow_off=(2,3),shadow_blur=4,jitter=.5)
def crowd(S,d,t,p,j,tone,tx):
    for i,(n,x,h,fl,ph,yy) in enumerate(CROWD):
        P=d['cast'][n]; q=p+ph*3; near=math.exp(-((x-TX)/420)**2); t0=9.3+.0011*abs(x-650)+ph*.35; face='shock'; k=P.rig.get('up',{}); po=LOOKUP(P,q,ph*6)
        if p<9.0+ph*.5:                                                          # wonder, slow turns of the head, now and then a hand to the hat
            cyc=(q*.23+ph)%1; face='shock' if cyc<.7 else 'calm'
            if cyc<.34 and k: po=add(po,_own(P,{a:v*(.92+.06*math.sin(q*2)) for a,v in k.items()}))
            x+=0
        elif p<t0+.35: po=add(po,_own(P,{a:v for a,v in k.items()})); face='shock'                 # they see it coming
        elif p<13.4:                                                              # crouch, hold on to hats
            u=min(1,(p-t0-.35)/.4); po=add(TREMBLE(P,p,ph),_own(P,{a:v*.95 for a,v in k.items()})); r=P.rig.get('kneel')
            if ph>.35 or n.startswith('kneel'): po.update(KNEEL(P,h,u) if not n.startswith('kneel') else {})
            face='scared' if ph<.75 else 'shock'
        elif p<15.2: po=add(LOOKUP(P,p,ph),{}); po['head']=(-4 if (x<tx)!=bool(fl) else 0); face='shock' if p<14.5+ph*.4 else ('blink' if (p*8)%5<1 else 'calm')      # nobody breathes
        elif p<17.3:                                                             # look at each other
            u=int((p*1.6+ph)%2); fl=fl if u else 1-fl; po=IDLE(P,p,ph); face=['calm','shock','calm','happy'][int(ph*3.9)]
        else: po=LOOKUP(P,p,ph); face='shock'
        run=0
        if 9.4<p<11.2 and i in RUN: u=(p-9.4)/1.8; run=(-1)*150*u*(1 if x>TX else -1); po=add(VWALK(P,p,h,2.6,1.5,ph*6),_own(P,k)); fl=1; face='scared'          # a few make a run for it
        elif p>=11.2 and i in RUN: run=-150
        if run<-60 and p>=11.2: pass
        S.sprite(S.pp['blob'],x+run,GY+5,w=h*.62,opacity=.38,anchor=(.5,.5)) if 'blob' in S.pp else None
        P.draw(x+run,GY+6+yy,h,t=t,pose=po,face=face,flip=bool(fl),seed=20+i,tint=tone(x),shadow=.4,shadow_off=(2,4),shadow_blur=5,rim=.15)
    # one hat does not wait
    if p>9.6: u=min(2.,p-9.6); S.sprite(d['hats'][0],520-150*u,GY-60-80*u+56*u*u,w=25,rot=-u*165-30,tint=tone(400),shadow=.3,shadow_off=(2,4),shadow_blur=4)
