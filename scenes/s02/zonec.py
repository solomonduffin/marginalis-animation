"""Zone C, 10-19 s: the crooked house, two builders, the pig who gains a hat, the Fool and the snail, the dark trunk."""
from kit import *; import math, numpy as np, valley
C='assets/cut/s02/'; K='assets/cut/cast/'; P2='assets/plates/s02/'; sin=math.sin
GAG=11.72           # beam meets cap
TRIP=14.5; FLAT=14.75; SIT=15.375; TIP=16.375; UP=16.875
RX,RY=2908,374; FX=3420; SX=3452
def setup(S): S.b1=Puppet(S,K+'builder1_rig'); S.b2=Puppet(S,K+'builder2_rig'); S.fool=Puppet(S,'assets/cut/fool/motley'); S.snail=Puppet(S,K+'snail')
def ground(S,x,y,w,h=22,k=.40,z=0): S.points([[x,y],[x,y-1]],[[w,h],[w*.62,h*.55]],[(.07,.05,.05,k*.75),(.06,.04,.04,k)],z=z)
SH=dict(shadow=.42,shadow_blur=10,shadow_off=(5,8))
def house(S,t):
    x,y=3012,318; ground(S,x-60,y-46,640,60,.40); ground(S,x+70,y-10,520,40,.45)
    S.sprite(P2+'house_half.png',x,y,scale=.80,anchor=(.5,1),shadow=.40,shadow_blur=16,shadow_off=(8,10)); S.sprite(P2+'ladder.png',x-6,y-6,scale=.80,anchor=(.5,1),rot=9,shadow=.35,shadow_blur=8,shadow_off=(7,5))
    ground(S,x+250,y+24,300,20); S.sprite(P2+'timber.png',x+250,y+26,scale=.62,anchor=(.5,1),shadow=.35,shadow_blur=8,shadow_off=(4,6))
def cap_path(p):
    u=(p-GAG)/.75; x0,y0,x1,y1=RX+34,8,RX+222,300
    return x0+(x1-x0)*u,y0+(y1-y0)*u-560*u*(1-u),u
def pig(S,t):
    p=step(t); u=p-GAG; run=max(0,u-1.7); x,y=RX+190-190*run,402; f=-1 if run>0 else 1; h=100; s=h/245
    hop=-24*abs(sin(run*13)) if run else (-22 if .75<=u<.9 else 0); rot=(5*sin(run*13) if run else keys(u,[(-1.,3*sin(p*3)),(.7,0),(.8,9),(1.05,-13),(1.55,-13),(1.65,0)]))
    if abs(x-S.cam[0])>1100: return
    ground(S,x,y,150,14,.4*(1+hop/70)); S.sprite(C+'pig.png',x,y+hop,h=h,anchor=(.5,1),flip=f<0,rot=rot,**SH)
    if u>=.75: a=math.radians(rot); mx,my=f*104*s,-172*s; X=x+mx*math.cos(a)-my*math.sin(a); Y=y+hop+mx*math.sin(a)+my*math.cos(a); S.sprite(C+'b_cap.png',X,Y,scale=.38,rot=rot+f*22,flip=f<0,shadow=.35,shadow_blur=5,shadow_off=(3,4))
def builders(S,t):
    p=step(t); u=p-GAG
    # the man at the mortar
    st=sin(p*6.2)
    if u<0: pose=dict(torso=2.6*st,shovel=5*sin(p*6.2+.9),head=2*sin(p*3.1)); face=False
    else:
        pose=dict(torso=keys(u,[(0,5),(.12,-6),(.5,-3),(3,-2)]),shovel=0,head=keys(u,[(0,8),(.12,-12),(.75,-9),(1.0,4),(1.6,5),(1.8,-5),(2.2,-5)]))
        if 1.1<u<1.7: pose['head']+=5*(int(p*8)%2)
    turn=u>1.9; ground(S,RX,RY,190,20); ground(S,RX+100,RY+30,110,14,.5)
    S.b1.draw(RX+(-70*max(0,u-1.9) if turn else 0),RY,855*.5,t=t,pose=pose,flip=turn,hide=('cap',) if u>=0 else (),seed=6,**SH)
    # the man with the beam
    x=keys(p,[(10.75,2422),(11.47,2492),(GAG,RX-396),(GAG+.25,RX-478),(GAG+2.,RX-478)],ease=lambda v:v); mv=10.75<p<11.47; wait=p<=10.75
    if wait: pose=dict(torso=5+1.2*sin(p*2.4),beam=3+1.*sin(p*2.4),head=3*sin(p*1.3),legL=-4,legR=3)
    elif mv: pose=add(dict(walk(p,1.05,.6,4),armL=0,armR=0),dict(beam=-3+1.6*sin(p*6),head=2*sin(p*3)))
    else: pose=dict(torso=keys(u,[(-.25,0),(-.125,11),(0,9),(.125,-9),(.25,-7),(.6,0),(1.2,2)]),beam=keys(u,[(-.25,-3),(-.125,-17),(0,-17),(.125,2),(.25,5),(.6,2),(1.2,6)]),head=keys(u,[(-.25,0),(-.125,12),(0,6),(.125,-13),(1.2,-11),(1.5,6)]),legL=keys(u,[(-.25,0),(-.125,18),(.125,10),(.25,-6)]),legR=keys(u,[(-.25,0),(-.125,-20),(.125,-10),(.25,5)]))
    ground(S,x,RY+6,170,20); S.b2.draw(x,RY+6,756*.53,t=t,pose=pose,seed=7,**SH)
    if 0<=u<.75: X,Y,v=cap_path(p); S.sprite(C+'b_cap.png',X,Y,scale=.50,rot=-430*v,shadow=.30,shadow_blur=9,shadow_off=(8,14))
def snail(S,t):
    p=step(t); u=(p*.45)%1; k=(u/.45)**2*(3-2*u/.45) if u<.45 else 1. if u<.6 else 1-smooth((u-.6)/.4); quiet=TRIP<=p<UP+.3; k=0 if quiet else k
    adv=0 if quiet else 34*(math.floor(p*.45)+(0 if u<.6 else smooth((u-.6)/.4))); base=34*math.floor(TRIP*.45); x=SX+(adv-base if p<TRIP else 0 if quiet else 34*max(0,p-UP-.3)*.45)
    pose=dict(neck=(-5*k,-34*k,10*k,1+.10*k,1-.05*k),head=(4*k,-22*k,0),shell=(-3*sin(u*2*math.pi)*(not quiet),0,0),eyeL=9*sin(p*2),eyeR=-8*sin(p*2+1),feelL=14*sin(p*3),feelR=-12*sin(p*3+1)); face='patient'
    if TRIP<=p<SIT: pose['neck']=(-6,120,34,.58,.9); pose['head']=(-4,90,30,.8,.8); face='blink'
    elif quiet: pose['neck']=(-8 if p<TIP else keys(p,[(TIP,-8),(TIP+.2,8),(TIP+.35,8),(TIP+.5,-8)]),0,0); pose['head']=(-10,0,0); face='up' if p<SIT+.7 or p>SIT+.85 else 'blink'
    ground(S,x,414,120,12,.45); S.snail.draw(x,416,84,t=t,pose=pose,face=face,flip=True,seed=8,shadow=.38,shadow_blur=7,shadow_off=(3,5))
def fool(S,t):
    p=step(t); H=446; Y=398; kw=dict(show=('marotte',),seed=9,**SH); d=dangle(t)
    if p<11.4: return
    if p<12.875:                                   # in from the right, skipping, against us
        x=keys(p,[(11.4,3680),(12.875,3258)],ease=lambda v:v); g=skip(p,1.35); ground(S,x,Y,150,18,.42*(1+g['root'][2]/70)); S.fool.draw(x,Y,H,t=t,pose=add(g,d,dict(head=-4)),face='delight',mface='happy',**kw); return
    if p<13.375:                                   # the dog goes by: he stops, looks down, spins round after it
        fl=p>=13.125; ground(S,3256,Y,160,18); S.fool.draw(3256,Y,H,t=t,pose=add(idle(p),d,dict(torso=5 if not fl else 3,head=12 if not fl else 8,armL=35,armR=-45,foreR=-20,root=(0,0,-16 if p<13. else 0))),face='shock' if not fl else 'curious',mface='shock' if not fl else 'curious',flip=fl,**kw); return
    if p<TRIP:                                    # walks on with us, putting a question to the Marotte; she nods
        x=keys(p,[(13.375,3258),(TRIP,FX)],ease=lambda v:v); nod=16*max(0,sin((p-13.75)*15)) if 13.75<=p<14.4 else 0
        pose=add(walk(p,1.15,.8),d,dict(head=9 if p<14.2 else 0)); pose['armR']=-8+3*sin(p*5); pose['foreR']=-10+(-6 if p<14.2 else 0); pose['m_stick']=8; pose['m_head']=nod; ground(S,x,Y,150,18)
        S.fool.draw(x,Y,H,t=t,pose=pose,face=pick(p,[(0,'curious'),(14.0,'happy')]),swap={'eyes':'right'} if p<14.2 else None,mface=pick(p,[(0,'calm'),(13.7,'happy')]),flip=True,**kw); return
    if p<SIT:                                     # toe, air, flat
        i=int(round((p-TRIP)*8)); rot,dx,dy=[(-20,14,-10),(-56,40,-30),(-88,60,-44),(-83,70,-56),(-87,70,-44)][min(i,4)]; ground(S,FX+(60 if i<2 else 240),Y+6,220 if i<2 else 440,24,.45)
        a=dict(root=(rot,dx,dy+(12 if i>=2 else 0)),armL=72 if i<2 else 8,foreL=-10,armR=-70 if i<2 else -34,foreR=-30,legL=18 if i<2 else 4,shinL=30 if i<2 else (24 if i%4==2 else 8),legR=-20 if i<2 else -5,shinR=26 if i<2 else 4,head=-14 if i<2 else 8,tasA=30,tasB=-30,earL=22 if i==2 else 0,earR=-22 if i==2 else 0,crest=14 if i==2 else 0)
        S.fool.draw(FX,Y,H,t=t,pose=a if i<4 else add(a,d),face='shock' if i<3 else 'asleep',mface='shock',flip=True,**kw)
        if i>=2:
            v=p-FLAT; r=np.random.RandomState(4); n=60; q=r.uniform(0,1,n); vx=r.uniform(-230,230,n); f=np.stack([FX+60+q*380+vx*v*.6,Y+4-r.uniform(60,260,n)*v+420*v*v],1); f[:,1]=np.minimum(f[:,1],Y+r.uniform(0,20,n)); cols=np.array([(.95,.93,.84,1),(.84,.28,.20,1),(.47,.62,.24,1),(.35,.52,.20,1)])[r.randint(0,4,n)]; S.points(f,np.stack([r.uniform(6,13,n),r.uniform(4,8,n)],1),cols,rot=q*300+v*400)
        return
    if p<UP:                                      # sits, face to face with the snail; at last touches his cap to it
        v=p-SIT; tip=TIP<=p<TIP+.4; hold=v<.12; ground(S,FX+215,Y+4,300,26,.48)
        pose=dict(root=(0,0,196),torso=-6 if not tip else -13,head=-15 if not tip else -18,legL=82,shinL=(4 if not hold else 14),legR=70,shinR=12,armR=-22 if not tip else 0,foreR=-20,armL=20 if not tip else 78,foreL=-8 if not tip else -12)
        pose=add(pose,d,dict(head=1.5*sin(p*2),earL=8*(v<.3),earR=-8*(v<.3)))
        S.fool.draw(FX+215,Y,H,t=t,pose=pose,face=pick(p,[(0,'stare'),(SIT+.5,'blink'),(SIT+.625,'curious'),(TIP,'happy')]),mface=pick(p,[(0,'shock'),(SIT+.4,'curious'),(TIP,'smug')]),**kw); return
    x=keys(p,[(UP,FX+215),(UP+.25,FX+215),(19.,FX+215+520)],ease=lambda v:v); mv=p>=UP+.25; ground(S,x,Y,150,18); S.fool.draw(x,Y,H,t=t,pose=add(walk(p,1.3,.9),d,dict(head=-3)) if mv else add(idle(p),d,dict(root=(0,0,30),legL=10,legR=-10,torso=6)),face='happy' if mv else 'calm',mface='happy',flip=True,**kw)
def stage(S,t):
    if S.cam[0]>1500: house(S,t)
def actors(S,t):
    if S.cam[0]<1700: return
    builders(S,t); pig(S,t); fool(S,t)
def front(S,t):
    if S.cam[0]>1700: snail(S,t)
def closing(S,t):
    """the trunk slides across the lens: left edge from off screen right at 17.3 s to off screen left by 18.95"""
    if t<17.2: return
    z=-900; k=1600/(1600+z); edge=keys(t,[(17.25,1010),(18.94,-1010)],ease=lambda u:u**1.25); S.sprite(P2+'closing.png',edge-50+S.cam[0]*k,0,h=1290,anchor=(0,.5),z=z,shadow=.55,shadow_blur=40,shadow_off=(-26,6))
