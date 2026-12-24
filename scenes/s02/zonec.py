"""Zone C, 10-19 s: the crooked house, two builders, the pig who gains a hat, the Fool and the snail, the dark trunk."""
from kit import *; import math, numpy as np, valley
C='assets/cut/s02/'; K='assets/cut/cast/'; P2='assets/plates/s02/'; sin=math.sin
GAG=11.72           # beam meets cap
PEEK=12.5; OUT=13.; TRIP=14.375; FLAT=14.625; SIT=15.125; TIP=16.25; DRY=16.625; UP=17.125
RX,RY=2948,374; FX=3600; SX=3668; FH=470
def setup(S): S.b1=Puppet(S,K+'builder1_rig'); S.b2=Puppet(S,K+'builder2_rig'); S.fool=Puppet(S,'assets/cut/fool/motley'); S.snail=Puppet(S,K+'snail')
def ground(S,x,y,w,h=22,k=.40,z=0): S.points([[x,y],[x,y-1]],[[w,h],[w*.62,h*.55]],[(.07,.05,.05,k*.75),(.06,.04,.04,k)],z=z)
SH=dict(shadow=.42,shadow_blur=10,shadow_off=(5,8))
def house(S,t):
    x,y=3052,318; ground(S,x-60,y-46,640,60,.40); ground(S,x+70,y-10,520,40,.45)
    S.sprite(P2+'house_half.png',x,y,scale=.80,anchor=(.5,1),sat=.80,tint=(1.0,.99,.96),shadow=.40,shadow_blur=16,shadow_off=(8,10)); S.sprite(P2+'ladder.png',x-6,y-6,scale=.80,anchor=(.5,1),rot=9,shadow=.35,shadow_blur=8,shadow_off=(7,5))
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
    x=keys(p,[(10.75,2470),(11.47,2535),(GAG,RX-396),(GAG+.25,RX-478),(GAG+2.,RX-478)],ease=lambda v:v); mv=10.75<p<11.47; wait=p<=10.75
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
def fool_behind(S,t):
    """drawn before the house: first the cock's head, then the delighted face, round the corner post"""
    p=step(t)
    if not PEEK<=p<OUT: return
    i=int(round((p-PEEK)*8)); x=[3326,3352,3372,3384][min(i,3)]; r=[-13,-13,-17,-19][min(i,3)]
    S.fool.draw(x,334,FH*.96,t=t,pose=add(dangle(t),dict(root=(r,0,0),head=[-8,10,-6,4][min(i,3)],crest=[-10,-18,14,-6][min(i,3)],armR=-6,foreR=-14,armL=[-14,-14,40,56][min(i,3)],foreL=[-20,-20,20,30][min(i,3)],m_stick=8,m_head=[0,0,-10,8][min(i,3)])),face='delight',mface='happy',flip=True,show=('marotte',),seed=9,**SH)
def fool(S,t):
    p=step(t); H=FH; Y=398; kw=dict(show=('marotte',),seed=9,**SH); d=dangle(t)
    if p<OUT: return
    if p<13.625:                                  # out he skips, over the dog
        x=keys(p,[(OUT,3506),(13.625,FX-84)],ease=lambda v:v); y=keys(p,[(OUT,380),(13.625,Y)]); u=(p-OUT)/.625; up=[-10,-46,-74,-60,-16][min(4,int(round((p-OUT)*8)))]
        ground(S,x,Y,150,18,.42*(1+up/110)); S.fool.draw(x,y,H,t=t,pose=add(d,dict(root=(3,0,up),torso=3-6*sin(u*3.1),head=-6+12*u,legL=26*sin(u*3.1),shinL=-34*sin(u*3.1),legR=-30*sin(u*3.1),shinR=40*sin(u*3.1),armL=40+34*sin(u*3.1),foreL=22,armR=-22,foreR=-16,m_stick=8,m_head=9*sin(p*12),crest=12*sin(p*15))),face='delight',mface='shock' if .2<u<.8 else 'happy',flip=True,**kw); return
    if p<TRIP:                                    # pleased with everything, walks on, telling the Marotte about it
        x=keys(p,[(13.625,FX-84),(TRIP,FX)],ease=lambda v:v); nod=16*max(0,sin((p-13.75)*15)) if 13.875<=p<14.25 else 0
        pose=add(walk(p,1.15,.7),d,dict(head=8 if p<14.2 else 0)); pose['armR']=-14+3*sin(p*5); pose['foreR']=-16; pose['m_stick']=8; pose['m_head']=nod; ground(S,x,Y,150,18)
        S.fool.draw(x,Y,H,t=t,pose=pose,face='happy' if p<14.125 else 'delight',swap={'eyes':'right'},mface='happy',flip=True,**kw); return
    if p<SIT:                                     # toe, air, and down on his front, chest and head up on his hands
        i=int(round((p-TRIP)*8)); rot,dx,dy=[(-20,14,-10),(-50,60,-46),(-84,64,-34),(-78,72,-52),(-84,72,-34)][min(i,4)]; ground(S,FX+(60 if i<2 else 210),Y+4,220 if i<2 else 400,24,.45)
        a=dict(root=(rot,dx,dy),armL=72,foreL=-10,armR=-74,foreR=-30,legL=18,shinL=30,legR=-20,shinR=26,head=-14,tasA=30,tasB=-30) if i<2 else dict(root=(rot,dx,dy),torso=[34,50,46][min(i-2,2)],head=[-16,22,16][min(i-2,2)],armL=-20,foreL=-6,armR=-52,foreR=-30,legL=6,shinL=[40,20,26][min(i-2,2)],legR=-6,shinR=[14,48,34][min(i-2,2)],earL=22 if i==2 else -8,earR=-22 if i==2 else 8,crest=20 if i==2 else -14,m_head=20 if i==2 else -6)
        S.fool.draw(FX,Y,H,t=t,pose=a if i<3 else add(a,d),face='shock' if i<4 else 'stare',mface='shock',flip=True,**kw)
        if i>=2:
            v=p-FLAT; r=np.random.RandomState(4); n=60; q=r.uniform(0,1,n); vx=r.uniform(-230,230,n); f=np.stack([FX+60+q*300+vx*v*.6,Y+4-r.uniform(60,260,n)*v+420*v*v],1); f[:,1]=np.minimum(f[:,1],Y+r.uniform(0,20,n)); cols=np.array([(.95,.93,.84,1),(.84,.28,.20,1),(.47,.62,.24,1),(.35,.52,.20,1)])[r.randint(0,4,n)]; S.points(f,np.stack([r.uniform(6,13,n),r.uniform(4,8,n)],1),cols,rot=q*300+v*400)
        return
    if p<UP:                                      # sits; the two look at each other; he bows and lifts the point of his cap; the Marotte looks at him
        v=p-SIT; b=0 if p<TIP else [.5,1.,1.,1.,.4][min(4,int(round((p-TIP)*8)))] if p<TIP+.625 else 0; dry=p>=DRY; ground(S,FX+272,Y+4,300,26,.48)
        pose=dict(root=(0,0,206),torso=-5-17*b,head=-11-9*b+(0 if not dry else 9),legL=112,shinL=-96 if v>.12 else -70,legR=74,shinR=6,armR=-88+17*b,foreR=-58,m_stick=142,armL=14+62*b,foreL=-10+162*b,earL=-30*b,crest=-10*b,m_head=0 if not dry else -14)
        pose=add(pose,d,dict(head=1.*sin(p*2),earL=8*(v<.3),earR=-8*(v<.3)))
        S.fool.draw(FX+272,Y,H,t=t,pose=pose,face=pick(p,[(0,'stare'),(SIT+.625,'blink'),(SIT+.75,'curious'),(TIP,'happy'),(DRY+.25,'worry')]),swap={'eyes':'right'} if p>=DRY+.25 else {'eyes':'left'} if SIT+.75<=p<TIP else None,mface=pick(p,[(0,'shock'),(SIT+.5,'calm'),(DRY,'smug')]),**kw); return
    x=keys(p,[(UP,FX+272),(UP+.25,FX+272),(19.,FX+272+560)],ease=lambda v:v); mv=p>=UP+.25; ground(S,x,Y,150,18); S.fool.draw(x,Y,H,t=t,pose=add(walk(p,1.3,.9),d,dict(head=-3)) if mv else add(idle(p),d,dict(root=(0,0,30),legL=10,legR=-10,torso=6)),face='happy',mface='smug',flip=True,**kw)
def stage(S,t):
    if S.cam[0]>1500: fool_behind(S,t); house(S,t)
def actors(S,t):
    if S.cam[0]<1700: return
    builders(S,t); pig(S,t); fool(S,t)
def front(S,t):
    if S.cam[0]>1700: snail(S,t)
def closing(S,t):
    """the trunk slides across the lens: left edge from off screen right at 17.3 s to off screen left by 18.95"""
    if t<17.35: return
    z=-900; k=1600/(1600+z); edge=keys(t,[(17.4,1010),(18.94,-1010)],ease=lambda u:u**1.2); S.sprite(P2+'closing.png',edge-50+S.cam[0]*k,0,h=1290,anchor=(0,.5),z=z,shadow=.55,shadow_blur=40,shadow_off=(-26,6))
