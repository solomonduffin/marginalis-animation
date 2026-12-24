"""Zone C, 7.5-19 s: the crooked house, two builders, the pig who gains a hat, the Fool and the snail, his best trick that nobody looks at, the dark wood."""
from kit import *; import math, os, numpy as np, valley; from PIL import Image; from kit.hands import fists
C='assets/cut/s02/'; K='assets/cut/cast/'; P2='assets/plates/s02/'; sin=math.sin
BUMP=9.0; GAG=9.375     # the beam meets the cap; the cap leaves the beam
PEEK=11.125; OUT=11.5; TRIP=12.375; FLAT=12.75; SEAT=13.5; SIT=13.75; TIP=14.; DRY=14.5; UP=14.625
TRICK=15.; TADA=15.875
# All times in this file are STORY times. scene.py plays the story faster in the middle (warp), so that from TADA on: time in the film = story time - LATE.
LATE=2.375; GLANCE=16.375; READ=16.5; CARRY=16.625; BORED=16.875; DROP=17.25; LOOKH=18.5; LOOKM=18.75; GO=19.25      # there he stands: half a second in which nobody stirs / the digger turns round to him / the poet looks up / the carrier looks / they turn away, one after the other / his face drops, and stays so / he looks at the unfinished house / at the Marotte / he goes
ZF=-800.; F0=1600/(1600+ZF); ANCH=[3400,115]      # from DROP on he stands nearer to us than everything else: the camera moves in (scene.py DOLLY) and he grows large while the house stays small behind him. ANCH: where the camera is at DROP, so that nothing jumps
def near(x,y): return x+ANCH[0]*(F0-1),y+ANCH[1]*(F0-1)
AWAY=13.5                                         # from here the villagers are at work further on, with their backs to him (the camera is close on the snail when they change places)
RX,RY=2948,374; FX=3600; SX=3668; FH=470
def setup(S): S.b1=Puppet(S,C+'cast4/builder1'); S.b2=Puppet(S,C+'cast4/builder2'); S.fool=fists(S,Puppet(S,C+'fool2')); S.foolb=fists(S,Puppet(S,C+'fool_back')); S.hullb={n:_hull(S.foolb,n) for n in('shinL','shinR')}; S.snail=Puppet(S,K+'snail'); S.hull={n:_hull(S.fool,n) for n in {k for v in WEIGHT.values() for k in v}}; S.toe0=3560; S.hull2={n:_hull(S.b2,n) for n in('legL','legR')}
def ground(S,x,y,w,h=22,k=.40,z=0): S.points([[x,y],[x,y-1]],[[w,h],[w*.62,h*.55]],[(.07,.05,.05,k*.75),(.06,.04,.04,k)],z=z)
SH=dict(shadow=.42,shadow_blur=10,shadow_off=(5,8))
def house(S,t):
    x,y=3052,318; ground(S,x-60,y-46,640,60,.40); ground(S,x+70,y-10,520,40,.45)
    S.sprite(P2+'house_half4.png',x,y+8*.8,scale=.80,anchor=(.5,1),sat=.80,tint=(1.0,.99,.96),shadow=.40,shadow_blur=16,shadow_off=(8,10)); S.sprite(P2+'ladder.png',x-6,y-6,scale=.80,anchor=(.5,1),rot=9,shadow=.35,shadow_blur=8,shadow_off=(7,5))
    ground(S,x+250,y+24,300,20); S.sprite(P2+'timber.png',x+250,y+26,scale=.62,anchor=(.5,1),shadow=.35,shadow_blur=8,shadow_off=(4,6))
def under(p): return 8.25<=p<=8.375           # the dog is between the carrier's legs
PX_=RX+196
def cap_path(S,p,t):
    u=(p-GAG)/.75; x0,y0=tip(S,GAG); y0-=26; x1,y1=PX_+34,298; return x0+(x1-x0)*u,y0+(y1-y0)*u-620*u*(1-u),u
def pig(S,t):
    p=step(t); u=p-GAG; x,y=PX_,404; h=112; s=h/245
    hop=-24 if .75<=u<.9 else 0; rot=keys(u,[(-1.,3*sin(p*3)),(-.4,0),(.6,0),(.75,10),(1.,-13),(9,-13)])+(2.5*sin(p*2.) if u>1.2 else 0)
    if abs(x-S.cam[0])>1100 or p>=AWAY: return
    ground(S,x,y,160,14,.4*(1+hop/70)); S.sprite(C+'v2/pig.png',x,y+hop,h=h,anchor=(.5,1),rot=rot,**SH)
    if u>=.75: q=math.radians(rot); c,d=math.cos(q),math.sin(q); ax,ay=.30*280*s,-.80*h; S.sprite(C+'b_cap.png',x+c*ax-d*ay,y+hop+d*ax+c*ay,scale=.44,rot=rot+8,shadow=.3,shadow_blur=5,shadow_off=(3,4))
BX0=2374; BX1=2430
def carrier(p):
    """stands and rests; 8.625 takes up his walk; 9.75 the dog is between his legs; pitches forward, throws himself back, and the beam goes up. (The times in here are those of round 3: 1.5 s later.)"""
    p=p+1.5
    x=keys(p,[(8.625,BX0),(9.75,BX1),(9.875,BX1),(10.,BX1+6),(10.125,BX1+10),(10.25,BX1+34),(10.375,BX1+84),(10.5,BX1+154),(10.625,BX1+172),(10.75,BX1+193),(10.875,BX1+184),(11.,BX1+134),(11.125,BX1+62),(11.25,BX1+34)],ease=lambda v:v)
    if p<=8.625:
        q=keys(p,[(8.25,-.25),(8.625,0)],ease=lambda v:v); h=int(round((p-7.375)*8)); up=1 if h==1 else .5 if h==2 else 0      # a hitch of the shoulder under the load; he blows out his cheeks and goes on
        return BX0+156*q,add(dict(walk(q,1.,.6,4),armL=0,armR=0),dict(torso=2+.8*sin(p*1.8)-4*up,beam=2+.6*sin(p*1.8)-5*up,head=2*sin(p*1.1)+6*up,root=(0,0,-7*up))),None
    if p<9.75: q=(x-BX0)/156.; return x,add(dict(walk(q,1.,.6,4),armL=0,armR=0),dict(beam=-1+1.4*sin(q*12.6),head=2*sin(p*3))),None
    n=int(round((p-9.75)*8)); T=[6,12,15,13,-2,-9,-10,-11,-12,-14,-9,-4,0][min(n,12)]; B=[1,1,1,1,6,9,4.2,4.8,5.6,-3,9,12,11][min(n,12)]      # 6 to 8 is the blow, held: the end of the beam stays against the cap and pushes it over
    pose=dict(torso=T,beam=B,head=[8,14,16,12,-6,-10,-8,-6,-6,-4,4,8,8][min(n,12)],legL=[16,30,44,36,14,4,2,2,2,0,-4,-8,-9][min(n,12)],legR=[-18,-10,2,-4,-22,-20,-16,-16,-16,-12,2,8,8][min(n,12)],root=(0,0,[0,-4,-12,-4,0,0,0,0,0,0,0,0,0][min(n,12)]))
    if n>12: pose['head']+=1.5*sin(p*2)+(9 if 12.5<=p<13. or p>=13.375 else 0); pose['torso']+=1.2*sin(p*2.6)      # his eyes go from the bald head down to the pig and back
    return x,pose,'fright' if n>=1 else None
BH=756*.56; BY=RY+12
def tip(S,p,q=None):
    x,pose,_=carrier(p); M=S.b2.solve(x,BY,BH,pose,t=p,seed=7); return S.b2.point(M,'beam',920,37)
def digger(p):
    u=p-GAG; one=False; face='calm'; show=(); st=sin(p*6.2)
    if p<BUMP-.25: return dict(torso=2.6*st,shovel=5*sin(p*6.2+.9),head=2*sin(p*3.1)),face,one
    if p<BUMP: return dict(torso=2,shovel=2,head=2),face,one
    if p<GAG: n=int(round((p-BUMP)*8)); return dict(torso=[3,5,6][n],shovel=0,head=[8,13,17][n],cap=[(8,8,-4),(17,20,-14),(26,34,-26)][n]),['calm','feel','feel'][n],one
    n=int(round(u*8))           # 0 head springs back; 1..2 nothing: he has not understood; 3 eyes up; 4 arm; 5..8 pat pat; 9 sees the pig, and that is held
    pose=dict(torso=[-7,-3,-1,-1,-2,-2,-3,-2,-3,3,5,5][min(n,11)],shovel=[-8,3,0,0,0][min(n,4)],head=[-16,-5,-2,-6,-8,-9,-6,-9,-6,8,14,13][min(n,11)]); one=n>=4; face='calm' if n<3 else 'feel' if n<9 else 'see'
    if one: pose['arm_up']=[62,0,-7,1,-7,-2,0,0][min(n-4,7)]
    if n>11: pose['head']+=1.6*sin(p*2.2); pose['arm_up']=[0,-5][int(p*4)%2]
    return pose,face,one
def builders(S,t):
    p=step(t); u=p-GAG
    if p>=AWAY: return
    pose,face,one=digger(p); ground(S,RX,RY,190,20); ground(S,RX+100,RY+30,110,14,.5)
    S.b1.draw(RX,RY,855*.5,t=t,pose=pose,swap=dict(head=face,torso='one' if one else 'two'),show=('feel',) if one else (),hide=('cap',) if u>=0 else (),seed=6,**SH)
    x,pose,f=carrier(p); M=S.b2.solve(x,BY,BH,pose,t=t,seed=7); fy=max(float((M[n]@S.hull2[n])[1].max()) for n in('legL','legR')); ground(S,x,max(BY-34,min(BY+2,fy-3)),178,20); S.b2.draw(x,BY,BH,t=t,pose=pose,swap=dict(head=f or 'calm'),seed=7,**SH)
    if 0<=u<.75: X,Y,v=cap_path(S,p,t); S.sprite(C+'b_cap.png',X,Y,scale=.50,rot=-14-416*v,shadow=.30,shadow_blur=9,shadow_off=(8,14))
def snail(S,t):
    p=step(t); u=(p*.45)%1; k=(u/.45)**2*(3-2*u/.45) if u<.45 else 1. if u<.6 else 1-smooth((u-.6)/.4); quiet=TRIP<=p; k=0 if quiet else k
    adv=0 if quiet else 34*(math.floor(p*.45)+(0 if u<.6 else smooth((u-.6)/.4))); base=34*math.floor(TRIP*.45); x=SX+(adv-base if p<TRIP else 0 if quiet else 34*max(0,p-UP-.3)*.45)
    pose=dict(neck=(-5*k,-34*k,10*k,1+.10*k,1-.05*k),head=(4*k,-22*k,0),shell=(-3*sin(u*2*math.pi)*(not quiet),0,0),eyeL=9*sin(p*2),eyeR=-8*sin(p*2+1),feelL=14*sin(p*3),feelR=-12*sin(p*3+1)); face='patient'
    if p>=GO+.25: pose['neck']=(-4,0,0); pose['head']=(-12,0,0); face='up'      # out again: the only one who looks after him
    elif TRIP<=p<SIT or p>=TRICK+.375: pose['neck']=(-6,120,34,.58,.9); pose['head']=(-4,90,30,.8,.8); face='blink'
    elif quiet: pose['neck']=(-8 if p<TIP else keys(p,[(TIP,-8),(TIP+.2,8),(TIP+.35,8),(TIP+.5,-8)]),0,0); pose['head']=(-10,0,0); face='up' if p<SIT+.3 or p>SIT+.45 else 'blink'
    ground(S,x,414,120,12,.45); S.snail.draw(x,416,84,t=t,pose=pose,face=face,flip=True,seed=8,shadow=.38,shadow_blur=7,shadow_off=(3,5))
# ---- the Fool. fool2 is the Fool of assets/cut/fool with purpose-made legs, seat, open hand and a sleeve that hangs by itself (bake_fool2.py)
def _hull(P,n):
    """outline points of a part, for setting a pose down on the ground"""
    a=np.asarray(Image.open(os.path.join(P.dir,P.parts[n]['img'])))[...,3]>90; ys,xs=np.where(a); q=[]
    for d in np.linspace(0,2*np.pi,28,endpoint=False): i=int(np.argmax(xs*np.cos(d)+ys*np.sin(d))); q.append((xs[i],ys[i],1.))
    return np.array(q,float).T
WEIGHT=dict(sit=('seat','sitL','sitR','torso','armL','head'),kneel=('kneL','kneR'),crouch=('croL','croR'),stand=('shinL','shinR'),prone=('torso','hips','armL','legL','legR'))
def fd(S,t,x,pose,grp='stand',T=None,grip=0,plant=False,Y=398,lift=0,toe=None,arm=None,slv=0,flip=True,z=0,F=None,H=None,extra=(),**kw):
    """draw one pose. grp: which legs. T: tilt of the stick on the page whatever the arm does; plant: slide the hand along the stick until its end is on the ground.
    The body is always set down on its lowest point; lift raises it. toe: slide the pose until the toe of the leading foot is at that x. slv: turn of the hanging sleeve, where it lies on the ground."""
    hull=S.hull if F is None else S.hullb; F=F or S.fool; FH_=H or FH; po=dict(dangle(t)); po.update({k:v for k,v in add(dangle(t),pose).items()}); a=lambda k:(po.get(k,0)[0] if isinstance(po.get(k,0),tuple) else po.get(k,0)); body=a('root')+a('torso'); R_=body+a('armR')+a('foreR'); L_=body+a('armL')
    po['tasB']=a('tasB')-.55*(((R_+180)%360)-180); po['tasA']=a('tasA')-.55*(((L_+a('foreL')+180)%360)-180)      # the small tassels at the elbows hang down whatever the arm does
    if T is not None: po['m_stick']=T-R_
    F.parts['m_stick']['pivot'][1]=155.+grip; r=a('root'); s=FH_/F.h; show=('marotte',)+tuple(extra)+((grp,) if grp in('sit','kneel','crouch') else ())+((arm,) if arm else ()); po['root']=(r,0,0)
    M=F.solve(x,Y,FH_,po,flip=flip,seed=9,t=t); low=max(float((M[n]@hull[n])[1].max()) for n in WEIGHT[grp]); po['root']=(r,0,Y+5-low-lift); M=F.solve(x,Y,FH_,po,flip=flip,seed=9,t=t)
    if toe is not None: x+=toe-F.point(M,'shinL',72,1185)[0]
    elif grp in('sit','prone'): x+=x-F.point(M,'hips',358,168)[0]      # x is where the hips are, however he is turned
    if toe is not None or grp in('sit','prone'): M=F.solve(x,Y,FH_,po,flip=flip,seed=9,t=t)
    more=0.
    if plant: h=F.point(M,'foreR',*F.parts['handR']['at']); need=(Y+4-h[1])/s/max(.3,math.cos(math.radians(T or 0))); F.parts['m_stick']['pivot'][1]=155.+max(0,1610-need); more=min(420.,max(0.,need-1610)); Q=F.solve(x,Y,FH_,po,flip=flip,seed=9,t=t)['m_stick']; S.sprite_m(os.path.join(F.dir,F.parts['m_stick']['img']),Q@np.array([[1,0,.0108*more],[0,1,more],[0,0,1.]]),crop=(0,.62,1,1),opacity=float(more>6),z=z,**(SH if more>6 else {}))
    F.draw(x,Y,FH_,t=t,pose=po,flip=flip,seed=9,show=show,z=z,**{**SH,**kw})
    if more>6: S.sprite_m(os.path.join(F.dir,F.parts['m_stick']['img']),Q@np.array([[1,0,.0108*more],[0,1,more],[0,0,1.]]),crop=(0,.90,1,1) if more<170 else (0,.62,1,1),edge=.85,z=z)      # and once more on top, so that no end of the shorter stick shows across it
    F.parts['m_stick']['pivot'][1]=155.; return x,M
LEAD=1160
TL,TM=22,2                                        # the bell on the near ear hangs away from his eye while we are close
LOOK=(-1,1)                                       # mirrors the head only: he looks back over his shoulder
def fool_behind(S,t):
    """drawn before the house: first the cock's head, then the delighted face, round the corner post; he looks after the dog"""
    p=step(t)
    if not PEEK<=p<OUT: return
    i=int(round((p-PEEK)*8)); x=[3340,3368,3384,3384][min(i,3)]; r=[-13,-15,-19,-19][min(i,3)]
    pose=add(dangle(t),dict(root=(r,0,0),head=[-8,8,-6,4][min(i,3)],crest=[-10,-18,14,-6][min(i,3)],armR=-6,foreR=-14,armL=[-14,20,50,56][min(i,3)],foreL=[-20,0,20,30][min(i,3)],m_stick=8,m_head=[0,-10,8,8][min(i,3)])); S.fool.draw(x,334,FH*.96,t=t,pose=pose,face='delight',mface='happy',flip=True,show=('marotte',),seed=9,**SH)
def dust(S,t,t0,x,y,n=60,w=300,seed=4):
    v=step(t)-t0
    if not 0<=v<.9: return
    r=np.random.RandomState(seed); q=r.uniform(0,1,n); vx=r.uniform(-230,230,n); f=np.stack([x+q*w+vx*v*.6,y+4-r.uniform(60,260,n)*v+420*v*v],1); f[:,1]=np.minimum(f[:,1],y+r.uniform(0,20,n)); cols=np.array([(.95,.93,.84,1),(.84,.28,.20,1),(.47,.62,.24,1),(.35,.52,.20,1)])[r.randint(0,4,n)]; S.points(f,np.stack([r.uniform(6,13,n),r.uniform(4,8,n)],1),cols,rot=q*300+v*400)
HX=3946                                           # where he sits
def fool(S,t):
    p=step(t); Y=398
    if p<OUT: return
    n=int(round((p-OUT)*8))
    if n<5:                                       # knees bend on the timber, a hop with the knees up, a landing that gives, and up
        x=[3478,3506,3528,3540,3546][n]; gy=[372,372,392,398,398][n]; lift=[0,58,46,0,0][n]; g='crouch' if n in(0,3) else 'stand'
        ground(S,x+(0 if n else -6),gy,170,18,.45*(1-lift/110)); q=[dict(torso=-14,head=10,armL=-30,foreL=-10,armR=-30),dict(torso=4,head=-8,legL=52,shinL=-78,legR=20,shinR=-64,armL=95,foreL=15,armR=-60,foreR=-10,crest=14),dict(torso=-2,head=-4,legL=40,shinL=-40,legR=6,shinR=-34,armL=80,foreL=20,armR=-48,crest=18),dict(torso=-16,head=12,armL=40,foreL=10,armR=-36,crest=-18),dict(root=(-3,0,0),torso=-3,head=-3,legL=8,legR=-10,armL=22,armR=-18)][n]
        fd(S,t,x,q,g,T=[14,30,26,10,8][n],Y=gy,lift=lift,face='delight',mface='shock' if n in(1,2) else 'happy',swap={'eyes':'left'}); return
    if p<TRIP:                                    # walks on with his nose in the air, eyes on the dog far ahead
        u=(p-OUT-.625)/(TRIP-OUT-.625); x=3552+(S.toe0-3552)*u; pose=add(walk(p,1.15,.7),dict(head=9,torso=2)); pose['armR']=-14+3*sin(p*5); pose['foreR']=-16; ground(S,x,Y,150,18)
        fd(S,t,x,pose,'stand',T=8,plant=True,face='happy',swap={'eyes':'left'},mface='happy'); return
    if p<SEAT:
        n=int(round((p-TRIP)*8)); 
        if n<2:                                   # the toe stops dead against the shell; everything above it goes on
            pose=[dict(root=(-5,0,0),torso=-3,head=-6,legL=27,shinL=-6,legR=-13,shinR=-6,armL=48,foreL=10,armR=-40,foreR=-14,crest=-16),dict(root=(-15,0,0),torso=-9,head=16,legL=36,shinL=-8,legR=-22,shinR=-10,armL=100,foreL=16,armR=-80,foreR=-26,crest=-26,earL=24,earR=-24)][n]
            ground(S,S.toe0-14,Y+2,170,18,.45); fd(S,t,3600,pose,'stand',T=[16,38][n],toe=3636,face='happy' if n==0 else 'shock',swap={'eyes':'wide'} if n==0 else None,mface='shock'); return
        if n==2:                                  # air
            ground(S,3770,Y+4,330,22,.30); fd(S,t,3705,dict(root=(-56,0,0),torso=-8,head=26,legL=26,shinL=-40,legR=-20,shinR=-46,armL=112,foreL=20,armR=-70,foreR=-20,crest=-30,earL=30,earR=-30),'prone',T=-28,grip=700,lift=46,toe=3662,face='shock',mface='shock'); return
        if n<6:                                   # flat on his front, heels in the air; the heels come down; a long moment
            k=n-3; ground(S,3850,Y+4,470,26,.55); fd(S,t,3764+6*k,dict(root=([-92,-86,-88][k],0,0),torso=[6,16,10][k],head=[-14,34,24][k],legL=[-6,2,0][k],shinL=[-96,-60,-24][k],legR=[4,-2,2][k],shinR=[-62,-84,-12][k],armL=[128,134,132][k],foreL=[14,8,10][k],armR=[96,92,92][k],foreR=10,crest=[-24,16,0][k],earL=[30,-14,0][k],earR=[-30,14,0][k]),'prone',T=[-84,-74,-82][k],grip=[1150,1100,1150][k],slv=-60,lift=[0,9,0][k],face=['shock','shock','stare'][k],mface='shock' if k<2 else 'worry')
            dust(S,t,TRIP+.375,3790,Y); return
        k=n-6; x=[3806,3862,3914][k]; ground(S,x+[30,6,10][k],Y+4,[330,230,270][k],24,.55)          # on hands and knees; upright on his knees, dizzy; and down on his seat
        q=[dict(root=(-4,0,0),torso=-84,head=54,armL=70,foreL=14,armR=96,foreR=50,crest=-18,earL=16,earR=-10),dict(root=(4,0,0),torso=-14,head=-13,armL=34,foreL=22,armR=-40,foreR=-36,crest=22,earL=-20,earR=18),dict(root=(6,0,0),torso=8,head=12,armL=58,foreL=-24,armR=-10,foreR=-24,crest=-20,earL=14,earR=-14)][k]
        fd(S,t,x,q,['kneel','kneel','sit'][k],T=[-88,4,66][k],plant=k==1,grip=[640,0,20][k],slv=[-30,0,-40][k],face=['stare','blink','blink'][k],swap={'eyes':'wide'} if k==0 else None,mface=['worry','shock','shock'][k]); dust(S,t,TRIP+.375,3790,Y); return
    if p<UP:                                      # sits; the stars go; he looks round; the two consider each other; hand to the cap, a bow, a flourish
        v=int(round((p-SEAT)*8)); w=int(round((p-TIP)*8)); back=v>=2; ground(S,HX+26,Y+6,450,40,.70); ground(S,HX+2,Y-2,300,30,.70)
        pose=dict(root=([-7,3,0][min(v,2)],0,0),torso=[-9,5,-2][min(v,2)]+1.*sin(p*2.4),armR=6,foreR=-14,armL=46,foreL=-34,tasA=-20,head=[10,-8,-2][min(v,2)]); hv=[10,-8,-2][min(v,2)]; T=[62,70,74][min(v,2)]; arm=None
        if back: hv=9+1.2*sin(p*2.1); pose['torso']+=5
        if w>=0: hv=[15,9][min(w,1)]; pose['crest']=[16,-6][min(w,1)]      # a small nod
        dry=p>=DRY; pose['head']=(hv,0,0)+(LOOK if back else (1,1)); pose['m_head']=(-62 if not dry else -40,0,0)+(LOOK if not dry else (1,1))
        fd(S,t,HX,pose,'sit',T=T,grip=0,arm=arm,slv=-58,Y=Y+7,face=('blink' if v==0 else 'worry' if v==1 else pick(p,[(0,'stare'),(SEAT+.375,'blink'),(SEAT+.5,'curious'),(TIP,'happy'),(TIP+.25,'happy'),(TIP+.625,'happy')])),swap={'eyes':'left'} if SEAT+.5<=p<TIP+.125 else None,mface=pick(p,[(0,'shock'),(SEAT+.375,'calm'),(DRY,'smug')])); return
    n=int(round((p-UP)*8))
    if p<TRICK:                                   # leans on the stick, one knee, half way, up
        x=[HX,HX+4,HX+10,HX+18][n]; g=['sit','kneel','crouch','stand'][n]; ground(S,x,Y+3,[360,330,220,160][n],22,.55)
        q=[dict(torso=9,head=4,armR=-74,foreR=-46,armL=48,foreL=-30),dict(root=(4,0,0),torso=-12,head=10,armR=-52,foreR=-40,armL=20,foreL=26),dict(root=(-3,0,0),torso=-13,head=8,armR=-40,foreR=-26,armL=34,foreL=16),dict(root=(1,0,0),torso=3,head=-6,legL=9,legR=-9,armR=-18,foreR=-16,armL=12)][n]
        fd(S,t,x,q,g,T=[3,2,4,7][n],plant=True,face=['happy','blink','happy','happy'][n],mface='smug'); return
    trick(S,t,p,Y)
def trick(S,t,p,Y):
    """his best trick, for them: look! / a leap clean over the snail, heels together, the Marotte turning over his head / the open hand out to them, the Marotte high ... and there he stands. Nobody has turned round.
    The arm sinks, the face goes, he looks at the Marotte and she at him; he turns and walks into the wood, behind the first tree."""
    if p<TADA:
        n=int(round((p-TRICK)*8)); X=[3930,3918,3884,3790,3690,3590,3536][n]; g='crouch' if n in(2,6) else 'stand'; lift=[0,0,0,84,122,70,0][n]; ground(S,X,Y+2,[165,165,190,150,130,150,190][n],18,.5*(1-lift/170))
        q=[dict(root=(2,0,0),torso=4,head=-6,armL=74,foreLo=60,armR=-22,foreR=-16,legL=6,legR=-10,crest=14),dict(root=(4,0,0),torso=6,head=-3,armL=96,foreLo=66,armR=-22,foreR=-16,legL=8,legR=-12,crest=-10),
           dict(torso=-10,head=4,armL=-24,foreLo=-14,armR=-52,foreR=-20,crest=-20),
           dict(root=(-10,0,0),torso=-8,head=-2,legL=58,shinL=-50,legR=-40,shinR=-30,armL=104,foreLo=22,armR=-150,foreR=-14,crest=22,earL=26,earR=-26),
           dict(root=(0,0,0),torso=4,head=-4,legL=38,shinL=-96,legR=-34,shinR=70,armL=112,foreLo=16,armR=-156,foreR=-12,crest=28,earL=30,earR=-30),
           dict(root=(6,0,0),torso=2,head=2,legL=36,shinL=-20,legR=-26,shinR=-26,armL=92,foreLo=14,armR=-150,foreR=-12,crest=-10),
           dict(torso=-14,head=8,armL=62,foreLo=20,armR=-120,foreR=-20,crest=-24)][n]
        fd(S,t,X,q,g,T=[8,8,30,-60,-180,-300,-20][n],plant=n<3,grip=[0,0,0,560,620,560,420][n],lift=lift,arm='openL',flip=False,face=['delight','delight','happy','laugh','laugh','delight','happy'][n],swap={'eyes':'left'} if n<2 else None,mface=['calm','calm','shock','shock','shock','shock','happy'][n]); return
    x=3520
    if p<DROP:                                    # there! one knee bent, the open hand out to them, the Marotte high, the chest forward. Held to the end of the refusals; only the tassels go on for a moment, and at last the brows
        n=int(round((p-TADA)*8)); m=min(n,4); b=[1.12,1.,1.,1.,1.][m]; stuck=p>=BORED+.125; ground(S,x,Y+2,210,20,.5)
        fd(S,t,x,dict(root=(-3,0,0),torso=-5*b,head=[-12,-9,-9,-9,-9][m]+(4 if stuck else 0),legL=26,shinL=-10,legR=-16,shinR=-8,armL=84*b,foreLo=[10,20,24,20,20][m],armR=-138,foreR=-22,crest=[26,-10,6,0,0][m]),'stand',T=[-26,-18,-18,-18,-18][m],grip=[420,330,300,300,300][m],arm='openL',flip=False,face='delight',swap={'eyes':'wide','brows':'up'} if stuck else {'eyes':'left'} if n>=2 else None,mface='happy' if not stuck else 'calm'); return
    if p<GO:                                      # the camera goes in to him: a large face, and what he feels, one thing after the other
        n=int(round((p-DROP)*8)); X,YY=near(x,Y); ground(S,X,YY+2,190,20,.5,z=ZF); LG=dict(legL=7,shinL=-6,legR=-8,shinR=-4)
        if p<LOOKH:                               # the smile goes, arm and face sink; and there it stays: his eyes on them (4 poses), a blink, once more up to them, hoping (3), and down (3)
            H=[(-3,'happy',dict(eyes='wide',mouth='smile',brows='up'),0,'calm'),(0,'worry',dict(eyes='left'),-14,'worry'),(-5,'sad',dict(eyes='left'),-20,'worry'),(-6,'sad',dict(eyes='left'),-26,'sad'),(-6,'sad',dict(eyes='left'),-24,'sad'),(-7,'sad',dict(eyes='closed'),-26,'sad'),(1,'sad',dict(eyes='left',brows='up',mouth='wobble'),-12,'worry'),(2,'sad',dict(eyes='left',brows='up',mouth='wobble'),-16,'worry'),(-10,'sad',dict(eyes='downleft'),-30,'sad'),(-12,'sad',dict(eyes='downleft'),-34,'sad')][min(n,9)]
            A=[(-2,-3,76,8,-128,-18),(-1,2,46,-10,-84,-22),(0,4,14,-6,-24,-20),(0,5,4,-2,-14,-15)][min(n,3)]
            if n<2: LG=dict(legL=[22,14][n],shinL=-9,legR=[-14,-10][n],shinR=-7)
            fd(S,t,X,dict(root=(A[0],0,0),torso=A[1]+(1.5 if n>=8 else 0),head=H[0],armL=A[2],foreLo=A[3],armR=A[4],foreR=A[5],crest=H[3],earL=TL,earR=14,**LG),'stand',T=[-14,-4,5,6][min(n,3)],plant=n>=2,grip=[260,170,0,0][min(n,3)],Y=YY,arm='openL',flip=False,z=ZF,face=H[1],swap=H[2],mface=H[4]); return
        if p<LOOKM:                               # up at the open rafters: that house has no roof. He will remember it (scene 05)
            m=int(round((p-LOOKH)*8)); fd(S,t,X,dict(torso=3,head=[8,15][m],armL=4,foreLo=-2,armR=-13,foreR=-12,crest=[-20,-10][m],earL=6,earR=-4,m_head=[0,-8][m],**LG),'stand',T=6,plant=True,Y=YY,arm='openL',flip=False,z=ZF,face='sad',swap={'eyes':'upleft','mouth':['frown','flat'][m]},mface='sad'); return
        m=int(round((p-LOOKM)*8))                 # he lifts the Marotte to his face, bends his head down to her, and she looks up at him
        fd(S,t,X,dict(torso=6,head=((4,13,16,16)[m],0,0,-1,1),armL=2,foreLo=-2,armR=(-19,-36,-38,-38)[m],foreR=(-44,-74,-78,-78)[m],crest=(-10,-20,-14,-16)[m],earL=TM,earR=14,m_head=((0,-6,-12,-12)[m],0,0),**LG),'stand',T=(7,5,4,4)[m],grip=(0,30,40,40)[m],Y=YY,arm='openL',flip=False,z=ZF,face='sad',swap={'eyes':'downleft','m_eyes':'left'},mface='sad'); return
    leave(S,t,p,Y)
# the way out: (place on the ground x, y), depth he is drawn at, light on him
WAY=[(3520,398,1.),(3530,398,1.),(3680,412,1.),(3752,406,1.),(3812,401,1.),(3866,398,1.),(3918,396,.99),(3968,394,.97),(4016,393,.95),(4058,392,.93),(4074,392,.91),(4074,392,.91),(4074,392,.91),(4180,392,.66),(4424,388,.46),(4500,386,.26)]
BIG=(1,1,1.35,1.2,1.1,1.04)                       # while the camera still draws back he is a little nearer to us than the ground he walks on
def leave(S,t,p,Y):
    """he lets the Marotte sink and looks at the wood; the shoulders drop; he turns his back to us and goes, head down, the stick dragging behind him, smaller and smaller, past the snail, over the empty grass. At the first tree he stops and looks back over his shoulder:
    they are at work. He goes in between the trees, into the dark."""
    n=int(round((p-GO)*8))
    if n>=len(WAY): return
    xw,yw,li=WAY[n]; LG=dict(legL=7,shinL=-6,legR=-8,shinR=-4)
    if n<2:
        X,YY=near(xw,Y); ground(S,X,YY+2,190,20,.5,z=ZF)
        fd(S,t,X,dict(torso=[4,9][n],head=([4,13][n],0,[0,10][n],-1,1),armL=[3,-1][n],foreLo=-2,armR=[-18,-8][n],foreR=[-40,-14][n],crest=[-20,-30][n],earL=TM,earR=14,**LG),'stand',T=6,plant=True,Y=YY,arm='openL',flip=False,z=ZF,face='sad',swap={'eyes':['left','downleft'][n]},mface='sad'); return
    H=FH*(1-.012*(n-2))*(BIG[n] if n<6 else 1.); X,YY=xw,yw
    ground(S,X,YY+2,176*H/FH,18,.5*li); tn=(li,li**.92,li**.86); fx=dict(F=S.foolb,H=H,Y=YY,tint=tn,sat=.6+.4*li)
    if 10<=n<13:                                    # one last look back over the shoulder; nobody
        k=n-10; fd(S,t,X,dict(root=(1,0,0),torso=[3,1,2][k],headF=([4,0,2][k],0,0)+LOOK,crestF=[-22,-8,-12][k],armL=10,foreL=4,armR=8,foreR=-8,legL=6,shinL=-5,legR=-8,shinR=-3),'stand',T=-24,plant=True,extra=('lookback',),face='sad',swap={'eyes':'left','brows':'up'} if k else {'eyes':'left'},mface='sad',**fx); return
    w=add(walk((n-2)*.125,1.45,.72,3),dict(root=(3,0,0),torso=7,head=13,crest=-24,earL=10,earR=-8)); w['armL']=w.get('armL',0)*.35 if not isinstance(w.get('armL',0),tuple) else 0; w['armR']=12; w['foreR']=-6
    if n==9: w=dict(torso=5,head=9,crest=-10,armL=8,armR=10,foreR=-6,legL=6,shinL=-5,legR=-8,shinR=-3)
    fd(S,t,X,w,'stand',T=-30,plant=True,face='sad',mface='sad',**fx)
def village(S,t):
    """everybody works, and every back is turned to him. He lands: for half a second nobody stirs. Then three refusals, one after the other: the bald digger turns round to him, looks at his face, looks at his shoes, turns his back;
    the poet looks up, and lifts his book in front of his face, where it stays; the carrier looks over his shoulder and walks away with his beam. The pig does not even turn round."""
    p=step(t)
    if p<AWAY or S.cam[0]<2900: return
    TURN=(0,0,-1,1); dk=ramp(t,DROP-.1,DROP+.9)*(1-.6*ramp(t,GO,GO+.6)); FX=dict(SH,tint=(1-.13*dk,1-.14*dk,1-.11*dk),sat=1-.24*dk)      # after the refusals the light leaves them
    q=min(p,TADA)+max(0.,p-DROP); st=sin(q*6.2); v=min(p,TADA)-UP; j=int(round((p-GLANCE)*8))      # q: the clock of their work; it stands still from his landing until his face drops
    # the carrier
    k=int(round((p-BORED-.125)*8)); x=2838-34*min(v,1.25)-(0 if k<0 else 26*(k+1)); BY_=RY-4; po=add(dict(walk((v*.8 if k<0 else 1.+.17*(k+1)),1.,.55 if k<0 else .9,4),armL=0,armR=0),dict(beam=-1+1.4*sin(v*5)))
    if CARRY<=p<BORED+.125: po['head']=(-7,)+TURN
    ground(S,x,BY_,170,18)
    if x>2300: S.b2.draw(x,BY_,BH*.97,t=t,pose=po,swap=dict(head='calm'),flip=True,seed=7,**FX)
    # the poet
    x=3022-18*min(v,1.25); ground(S,x,RY-6,160,18); po=add(dict(walk(v*.6,.85,.5,3),armL=-24+2*sin(q*1.7),armR=0),dict(torso=2)); m=int(round((p-BORED)*8)); po['head']=(-24,)+TURN if READ<=p<BORED else 9+2*sin(q*1.3) if m<0 else 4
    if m==0: po['armUp']=(9,0,16); po['bookUp']=(-9,-6,96)
    if p>=DROP: r_=int(max(0,p-DROP-.3)/.75)%2; po['bookUp']=((5,-4)[r_],0,(0,5)[r_]); po['torso']=(2,3.5)[r_]      # and reads on
    if m>=0: po['head']=(12,0,8)                  # up goes the book in front of his face, and there it stays (bake_r7.py poet)
    S.poet.draw(x,RY-6,436,t=t,pose=po,flip=True,seed=4,show=('hideface',) if m>=0 else (),**FX)
    # the digger
    x=3214; y=RY+8; to=1<=j<4; gone=max(0,min(j-3,3)); x-=[0,10,16,16][gone]      # to: he stands turned towards him
    if j<0 or p>=DROP+.25: a_=1. if p<TADA else 2.6; po=dict(torso=3.4*a_*st+(3 if p>=DROP else 0),shovel=(6*sin(q*6.2+.9))*(1. if p<TADA else 2.2),head=(6+2*sin(q*3.1)) if p<TADA else -7-3*st); f='down' if p<TADA else 'away'
    elif j==0: po=dict(torso=-2,head=(-9,)+TURN); f='look7'
    elif to: po=dict(torso=[0,-5,-5,4][j],shovel=[0,3,3,3][j],head=[0,-15,-13,13][j]); f=['','look7','look7','down'][j]      # the whole man: face first, then shoes
    else: po=dict(torso=[-7,-6,-6][min(gone,3)-1],shovel=-2,head=[-20,-17,-17][min(gone,3)-1],legL=[14,-6,0][gone-1],legR=[-12,8,0][gone-1]); f='scorn'      # nose up, back turned, two steps away
    ground(S,x,y,190,20); ground(S,x+(104 if to else -104),y+17,120,16,.5); S.b1.draw(x,y,855*.5,t=t,pose=po,swap=dict(head=f,torso='two'),hide=('cap',),flip=not to,seed=6,**FX)
    h=104; s=h/245; x=3112-60*min(v,1.25); y=RY+44; b=3*abs(sin(q*12.5)); ro=2.5*sin(q*12.5); ground(S,x+4,y-5,150,20,.5); S.sprite(C+'v2/pig.png',x,y-b,h=h,anchor=(.5,1),flip=True,rot=ro,**FX); S.sprite(C+'b_cap.png',x-.30*280*s,y-b-.80*h,scale=.42,flip=True,rot=ro+8,shadow=.3,shadow_blur=5,shadow_off=(3,4))
def stage(S,t):
    if S.cam[0]>1500: fool_behind(S,t); house(S,t)
    wood(S,t)
_TF=np.random.RandomState(14); TUFT=sorted((248+158*_TF.rand()**.8,3400+_TF.rand()*1150,int(_TF.randint(0,3)),_TF.uniform(.75,1.2),_TF.rand()<.5) for _ in range(58))
def tufts(S,front=False):
    """sharp little marks of grass over the stretch of meadow that the close look enlarges; two of them stand in front of the seated Fool and bed him in"""
    if S.cam[0]<2700: return
    for y,x,n,k,f in TUFT:
        if abs(x-S.cam[0])<960 and y>valley.meadow_y(x)+14: S.sprite(P2+f'tuft{n}.png',x,y,scale=k*(.10+.13*(y-240)/160),flip=f,anchor=(.5,1),tint=(1.02,1.04,.74),opacity=.62)
def actors(S,t):
    if S.cam[0]<1700: return
    tufts(S); p=step(t); through=under(p)
    if through: import dog; dog.draw(S,t)                     # the dog goes between the plank man's legs: behind the near one
    builders(S,t); pig(S,t); village(S,t); (snail(S,t) if DROP<=p<DROP+.5 or p>=GO+.25 else None); fool(S,t)
    if SEAT<=p<UP: [S.sprite(P2+f'tuft{n}.png',HX+dx,y,scale=k,flip=f,anchor=(.5,1),tint=(1.,1.02,.76),shadow=.2,shadow_blur=3,shadow_off=(1,2)) for n,dx,y,k,f in((2,-46,414,.20,False),(1,34,415,.26,True),(0,96,412,.16,False))]
def front(S,t):
    if S.cam[0]>1700 and step(t)<DROP: snail(S,t)
    if step(t)>=GO+.25: S.sprite(P2+'wood_trunk.png',WX,WY,scale=WK,anchor=(0,1240/1290.),shadow=.40,shadow_blur=18,shadow_off=(-10,5))      # the first trunk stands before him; the others behind
    if S.film>=9.5: seam(S)
WX,WY,WK=4020,420,.78                             # the dark wood stands here, at the end of the meadow, from the moment the camera gets that far
def wood(S,t):
    if S.film<9.5 or S.cam[0]<3000: return
    if (WX-S.cam[0])*S.cam[3]*1600/max(60.,1600-S.cam[2])>1000: return
    S.points([[WX+40,WY+4],[WX+330,WY+10]],[[520,64],[900,84]],[(.03,.05,.05,.50),(.02,.05,.05,.62)]); S.sprite(P2+'closing4.png',WX,WY,scale=WK,anchor=(0,1240/1290.),shadow=.45,shadow_blur=30,shadow_off=(-16,6))
_SR=np.random.RandomState(31); SEAM=sorted((WY+_SR.uniform(26,62),WX+150+_SR.rand()*1050,int(_SR.randint(0,3)),_SR.uniform(.26,.44),_SR.rand()<.5,_SR.uniform(0,1)) for _ in range(120))
def seam(S):
    """the floor of the wood runs out into the lit grass: a soft shade over the edge, and tufts of every tone between the two"""
    if (WX+100-S.cam[0])*S.cam[3]*1600/max(60.,1600-S.cam[2])>1000: return
    S.points([[WX+520,WY+38],[WX+860,WY+44]],[[900,58],[900,72]],[(.03,.06,.03,.62),(.03,.06,.03,.62)])
    for y,x,n,k,f,q in SEAM:
        d=min(1.,max(0.,(y-WY-24)/40.)); a=.34+.40*d+.12*q; S.sprite(P2+f'tuft{n}.png',x,y,scale=k,flip=f,anchor=(.5,1),tint=(a*.92,a*1.02,a*.70))
def closing(S,t):
    """the camera follows him in: it goes nearer to the wood (the same wood, in the same place) and past the first trees, until the old trunk of the hand-over fills the frame"""
    t=S.film                                      # the time in the film, not in the story
    if t<18.40: return
    cx,cy,_,zm=S.cam[:4]; x=(WX-cx)*zm; y=(WY-cy)*zm; k=WK*zm; o=ramp(t,18.44,18.58)      # over the lit grass at its foot
    S.sprite(P2+'closing4.png',x,y,scale=k,anchor=(0,1240/1290.),screen=True,opacity=o)
    o*=1-ramp(t,18.62,18.84)          # engraved bark on the near edge of the last trunk; gone before scene 03 takes over
    if o>0: S.sprite(P2+'closing4_bark.png',x+LEAD*k,y-1240*k,scale=k,anchor=(0,0),screen=True,opacity=o)
