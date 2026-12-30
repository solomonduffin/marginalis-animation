"""Scene 02, version 4: everything that happens, in STORY time (29 December 2026, after the third critique; docs/ACTING.md).
The film stands still at the woman painter for half a second (scene.py: REST0, HOLD): up to 4.0 story and film time are the same, from film time 4.5 on it is film = story + .5. The dog and the butterfly run on a clock of their own until then (scene.py: runclock).
dog.py and zonec.py keep the older story in their own clock, because scene 18 plays parts of it (zonec.house, zonec.builders, scene.flock, scene.painter, scene.river_acts). This file takes their drawings and gives them new times.
One thing at a time: field, sheep, painter, the page, the plank, the thatch; the dog runs on with the page and meets HIM; she is a stick; the empty throw; the leap; the page goes into the empty hand; he waits; the book; his face; the snail; the way out."""
from kit import *; from kit.acting import beats; import os, math, numpy as np, valley, zonec as Z, dog as dg
sin=math.sin; fd=Z.fd; ground=Z.ground; SH=Z.SH; C=Z.C; P2=Z.P2; ZF=Z.ZF; LOOK=(-1,1)
DUR=26.125                                               # story time; the scene is 26.625 s long
# ---- the times ----
IN=-.375; SHEEP=1.9; SCARE=2.; DS=2.75; ON=3.875         # (clock of the dog) it bursts out / runs in among the sheep, they hop apart; it does not stop / it stops before the painter: the butterfly sits on her easel / it flies on, and the dog after it
SITS=4.5; SPOT=4.75; CROUCH=5.125; BITE=5.375; TUG=5.625; LAND=5.875      # the butterfly sits down on the page / the dog stops before it / crouches / has the page: hand, page and mouth in one picture / down, and pulls / it is his
LOOKS=6.; OFF=6.75; LEGS=7.5                            # the poet turns his face to his empty hand (still; the dog waits with its prize) / the dog bolts / between the carrier's legs, and on along the path; it stops beyond the pig with the page and looks back
BUMP=8.25; CAP=8.625; FEEL=9.; PIG=9.25; SEES=9.25          # beam on the cap / the cap flies / a hand to the bald head / the cap sits on the pig / and he sees it, held
BOLT=10.25; MEET=10.625                                  # the straw lands, sparrows and dog start up; the camera goes with the dog / it stands before HIM, who kneels on the path and holds out his hand
STICK=11.375; UPH=12.125; LOWH=12.375; WIND=12.75; THROW=13.25      # she is a stick: before its nose / up, the dog hops after her / down, it crouches / he stands and winds up, both hands behind his head / thrown! (nothing)
OUTC=13.75; PICK=14.375; HAS=14.625                      # she comes out from behind his back, they look at each other / he bends for the page / he has it, and sees the man it belongs to
PAN=14.625; PAN2=15.125; CROU=14.875; LEAP=15.; DOWN=15.375; GIVE=15.5      # the camera goes to the house / knees / one long leap / landing / the page goes into the empty hand
TAKES=16.125; WAIT=16.25; SLIP=16.375; TUCK=16.75       # the hand is the man's alone, he looks at his page / the Fool steps back and waits, a hand on his breast / the page goes into the little book, in three poses / it is in, and he turns to him
GLANCE=16.875; BOOK=17.75; CLOSE=18.25                    # the man lifts his eyes and looks at him, held; nobody else stirs / and up goes the book, in five poses / the camera goes in to him, the others work on
FALL=19.25; TURNM=20.375; CAMOUT=21.25; CAMSTILL=22.       # his face falls / one look to the Marotte / the camera goes back
BACK=CAMOUT; SNAIL=21.625; BOW=22.125; BREATH=22.625     # (the others work on) / he turns: there is somebody, and looks at him / he bows to it / a breath, the Marotte in his arm
EYES=22.75; NOTICE=23.; GO=23.625; SHUTS=24.875            # a pair of eyes opens in the dark beside the trunk / he sees it: somebody looks at him! Held / he goes to it, upright / the eyes shut before he is there
WXA,WX=4210,3898                                         # the wood: until the close view / from the close view on (it changes place while nobody sees it), so that his way into it is short
def setwood(t): Z.WX=WXA if t<FALL else WX
DM=3640; KX=3965; TX=3590; SX=3856                       # where the dog meets him / where he kneels / where he lands and stands / where the snail is when he bows to it
def frozen(p): return GLANCE<=p<CLOSE or FALL<=p<BACK or EYES<=p<GO      # the man looks at him; his face falls; the eyes in the wood: nothing else moves in the picture
def work(p):
    """the clock of the workers. It stands while frozen(), each time with the spade in the ground (three quarters of a second), so that no clod hangs in the air"""
    return p-.125 if p<GLANCE else GLANCE-.125+max(0.,min(p,FALL)-CLOSE)+max(0.,min(p,EYES)-BACK)+max(0.,p-GO)
# ---- the dog ----
_X=[(IN,-650),(IN+.125,-560),(IN+.25,-470),(IN+.375,-395),(DS,1046),(DS+.125,1072),(DS+.25,1080),(ON,1080),(SPOT,1574),(SPOT+.25,1616),(CROUCH,1616),(BITE-.125,1608),(BITE,1704),(TUG-.125,1708),(TUG,1733),(TUG+.125,1722),(LAND,1706),(OFF,1706),(LEGS,2408),(LEGS+.25,2428),(LEGS+.375,2560),(LEGS+.5,2790)]
_Y=[(IN,540),(IN+.125,478),(IN+.25,452),(IN+.375,456),(1.4,456),(SHEEP,440),(SPOT,430),(LEGS,428),(LEGS+.5,424),(LEGS+1.,424)]
_S=[(-1,.42),(1.4,.42),(SHEEP,.385),(SCARE+.5,.36),(SPOT,.33),(LEGS+1.,.33)]
lin=lambda u:u
def dx(p): return keys(p,_X,ease=lin)
def dpose(p):
    n=int(round(p*8))
    for a,b,k in((IN,IN+.25,'leap'),(DS,DS+.25,'skid'),(DS+.25,ON,'alert'),(SPOT,SPOT+.25,'skid'),(SPOT+.25,CROUCH,'alert'),(CROUCH,BITE,'crouch'),(BITE,TUG,'leap'),(TUG,LAND,'tugA'),(LAND,OFF,'alert'),(LEGS,LEGS+.375,'skid')):
        if a<=p<b-1e-6: return k
    return 'g'+str(n%6)
def drot(p): return (-20,-27)[int(round((p-TUG)*8))%2] if TUG<=p<LAND else 0.      # it hangs on the page with its fore paws in the air, and pulls
def mouth(p):
    q=dg.J['poses'][dpose(p)]; s=keys(p,_S,ease=lin); r=math.radians(drot(p)); u,v=(q['mouth'][0]-dg.X0)*s,(q['mouth'][1]-dg.G)*s; return dx(p)+u*math.cos(r)-v*sin(r),keys(p,_Y,ease=lin)-dlift(p)+u*sin(r)+v*math.cos(r)
def dlift(p): n=dpose(p); return 40 if BITE<=p<TUG else (17,22)[int(round((p-TUG)*8))%2] if TUG<=p<LAND else 6 if n=='g0' else 0
BITEV=.045                                               # how far below the point of the nose the lips are, in heights of the picture of the dog
def dog(S,t):
    p=step(t)
    if p<IN or p>=LEGS+.5-1e-6: return
    s=keys(p,_S,ease=lin); X,Y=dx(p),keys(p,_Y,ease=lin); n=dpose(p); lift=dlift(p); air=dg.J['poses'][n]['air']+lift; sun=1-ramp(p,1.9,3.3)
    if abs(X-S.cam[0])>1200: return
    if sun>0 and p>IN+.2: dg.glow(S,X+40,Y-30,sun); dust(S,p,X,Y,sun)
    w=230 if n[1:]=='0' or n=='leap' else 150 if n[1:] in('2','3') else 190; k=.46*(1-.6*min(1,air/45)); S.points([[X,Y+2],[X,Y+1]],[[w*(1-.25*min(1,air/45)),20],[w*.6,10]],[(.07,.05,.05,k*.8),(.06,.04,.04,k)])
    S.sprite(dg.D+n+'.png',X,Y-lift,scale=s,anchor=(dg.X0/dg.MW,dg.G/dg.MH),rot=drot(p),tint=(1+.10*sun,1+.08*sun,1+.04*sun),contrast=1+.10*sun,edge=.85,shadow=.40,shadow_blur=7,shadow_off=(3,5))
    if p>=LAND: mx,my=mouth(p); a=10 if p<OFF else 24+13*sin(p*16); S.sprite(P2+'page.png',mx-9,my+1,h=PH,anchor=(.30,.04),rot=a,shadow=.35,shadow_blur=5,shadow_off=(3,4),wave=(2.5,60,p*14,1)); muzzle(S,p,X,Y-lift,s)
def muzzle(S,p,X,Y,s):
    """the upper jaw, the nose and the eye once more, over the page: it is held BETWEEN the teeth"""
    n=dpose(p); v=dg.J['poses'][n]['mouth'][1]/dg.MH+BITEV; S.sprite(dg.D+n+'.png',X,Y,scale=s,anchor=(dg.X0/dg.MW,dg.G/dg.MH),rot=drot(p),crop=(.60,0,1,v),edge=.85)
def dust(S,p,X,Y,k):
    q=[];c=[];w=[]
    for j in range(1,6):
        p0=p-j*.125
        if p0<IN+.25 or p0>SHEEP+.1: continue
        r=np.random.RandomState(int(round(p0*8))+8); a=j/6.
        for i in range(5): q.append([dx(p0)-60+r.uniform(-34,34),keys(p0,_Y,ease=lin)-4-r.uniform(4,34)*a*1.6]); s=r.uniform(14,34)*(.6+a); w.append([s*1.5,s]); c.append((.93,.78,.56,.42*(1-a)*k))
    if q: S.points(np.array(q),np.array(w),np.array(c),z=0)
EASEL=(1461,-37)                                         # the top of her easel
_B=([-1,IN,.75,1.75,2.1,3.3,98],[0,.5,1.6,2.875,3.375,4.9,98.5])
def butterfly(S,t,front=False):
    """the red butterfly (red, so that it is seen on the white page) keeps its lane (dog.py), a third slower; at the painter it sits down on the top of her easel for a second, and the dog stops below; from SITS on it sits on the poet's loose page, and that is why the dog wants the page; when the dog has it, it flies up and away"""
    p=step(t); q=float(np.interp(p,*_B))
    if p<-.875 or front!=(dg.IN<=q<2.25): return
    w=dg.low(q); n=int(round(p*8)); on=SITS<=p<BITE or DS<=p<ON; u=ramp(p,ON,SITS); e1=ramp(p,2.125,DS); hx,hy=S.perch; fx,fy=dg.fly(q); fy=fy*(1-w)+(431+6*sin(p*9))*w-78*math.exp(-((q-3.2)/.42)**2); fx+=(EASEL[0]-fx)*e1; fy+=(EASEL[1]-fy)*e1; X,Y=fx+(hx-fx)*u,fy+(hy-fy)*u-70*sin(math.pi*u); v=max(0.,p-BITE); X-=150*v+18*sin(v*9); Y-=420*v+165*math.exp(-((p-1.62)/.22)**2)      # (up and over the people in the boat, not across their faces)
    if v>1.1: return
    if abs(X-S.cam[0])>1100: return
    f=.92 if on and int(p*1.2)%3 else .66 if on else (1.,.62,.34,.70)[n%4]; ro=20 if on else 14+10*sin(p*4); k=.20-.03*u; k*=1+(.42-.14*w)*(1-ramp(q,3.2,4.8)); e=k/.20; B=C+'bfly_red.png'; a=dict(scale=k,anchor=(.70,.835))
    if on: S.sprite(B,X,Y,sx=f*.95,rot=ro-24,tint=(.78,.78,.84),**a)
    else: S.sprite(B,X,Y,sx=f*.8+.12,flip=True,rot=ro+16,tint=(.86,.86,.90),**a)
    S.sprite(B,X,Y,sx=max(.16,f),rot=ro-6,shadow=.35,shadow_blur=5,shadow_off=(4,8),**a); S.points([[X+1,Y-1]],[[5.5*e,17*e]],(.10,.08,.08,1.),rot=ro+34)
# ---- the poet ----
PH=112; PXY=(1910,386,456); HAND=(30,352); TREE=2130
def poet_pose(p):
    A=beats(p,[dict(t=0,pose=dict(torso=1.5,armL=-14)),dict(t=BITE,pose=dict(torso=-2,armL=-16),mv=1,ant=False),dict(t=TUG,pose=dict(torso=-6,armL=-24),mv=1,ant=False),dict(t=LAND,pose=dict(torso=3,armL=2),mv=1,ant=False),dict(t=LOOKS,pose=dict(torso=-4,armL=52,foreR=16),mv=3,ant=False)],soft=0)['pose']
    A['head']=(9+1.2*sin(p*1.1),0,0,1,1) if p<TUG else (4,0,0,1,1) if p<LOOKS else (-2,0,0,-1,1); return A      # he reads / a pull at his sleeve / he turns his face to the hand: nothing there
def poet(S,t):
    """stands under the tree and reads; a loose page hangs from his other hand. The dog takes it. He lifts the hand and looks at it: nothing there."""
    p=step(t); x,y,H=PXY; po=poet_pose(p); f='oh' if p>=LOOKS else 'calm'
    if p>=SEES: return                                      # we meet him again at the house
    M=S.poet.solve(x,y,H,po,t=t,seed=4); hx,hy=S.poet.point(M,'armL',*HAND)
    if p<BITE: S.perch=(hx-10,hy+66)                        # the butterfly sits in the middle of the page, red on white
    elif p<BITE+.1: S.perch=(S.perch if S.perch[0]<1900 else (hx-10,hy+66))
    if abs(x-S.cam[0])>1150: return
    ground(S,x,y+1,176,20); S.poet.draw(x,y,H,t=t,pose=po,swap=dict(head=f),seed=4,shadow=.42,shadow_blur=10,shadow_off=(5,8))
    if p<LAND:
        a=3*sin(p*1.3); h=PH; sx=1.
        if p>=BITE: mx,my=mouth(p); a=math.degrees(math.atan2(-(mx-hx),my-hy))      # hand, page and mouth in one line; the page never changes its size
        S.sprite(P2+'page.png',hx,hy-6,h=h,sx=sx,anchor=(.5,.04),rot=a,shadow=.40,shadow_blur=5,shadow_off=(3,4),wave=(1.5,60,p*3,1)); S.points([[hx-1,hy-3]],[[13,8]],(.93,.76,.66,1.),rot=30)      # his thumb lies over the corner
        if p>=BITE: q=.33; X,Y=dx(p),keys(p,_Y,ease=lin); muzzle(S,p,X,Y-dlift(p),keys(p,_S,ease=lin))
# ---- the builders: the plank, the cap, the pig ----
DIG0=6.25; AGAIN=9.875; ON2=9.375                          # the man in red digs (a spadeful a second) / and digs on / the lad goes on with his plank
def carry_t(p):
    """story time of the carrier: he walks; the dog between his legs (two poses); pitches, stands teetering on one leg until the dog has run out of the picture; throws himself back; the blow"""
    if p<LEGS: return 8.25-(LEGS-p)
    if p<BUMP: n=int(round((p-LEGS)*8)); return 8.25+.125*(0,1,1,2,4,5)[min(n,5)]
    return 9.+p-BUMP if p<BUMP+.25 else 9.25 if p<CAP else 9.375+p-CAP
def dig_t(p):
    if p<CAP: return min(9.25,p-BUMP+9.)
    u=p-CAP
    if p<FEEL: return Z.GAG+min(u,.25)                      # the head springs back; and then nothing: he has not understood
    if p<SEES: return Z.GAG+.5+(p-FEEL)
    return Z.GAG+1.125+min(p-SEES,.25)                      # he sees the pig, and that stands
def builders(S,t):
    p=step(t)
    if p>=MEET+.5 or S.cam[0]<1200: return
    q=dig_t(p); pose,face,one=Z.digger(q); RX,RY=Z.RX,Z.RY
    if p>=SEES+.25: pose=dict(pose,head=14,arm_up=0)
    if p<BUMP-.25: a,b,c=dig(p,DIG0); pose,face,one=dict(torso=a,shovel=b,head=c),'calm',False
    if p>=AGAIN: a,b,c=dig(p,AGAIN); pose,face,one=dict(torso=a+4,shovel=b,head=c+6),'calm',False      # well: he digs on, bald as he is, and the plank goes by over his back
    red=lambda pose=pose,face=face,one=one:(ground(S,RX,RY,190,20), ground(S,RX+100,RY+30,110,14,.5), S.b1.draw(RX,RY,855*.5,t=t,pose=pose,swap=dict(head='work' if face=='calm' else face,torso='one' if one else 'two'),show=('feel',) if one else (),hide=('cap',) if p>=CAP else (),seed=6,**SH), earth(S,p,[DIG0+.5,DIG0+1.5,AGAIN+.5],RX+96,RY+26,1.45))
    if p<ON2: red()
    stroll(S,t)
    x,pose,f=Z.carrier(carry_t(p)); n=int(round((p-LEGS)*8))
    if 0<=n and p<BUMP: f='fright'                           # the dog runs across his feet: one long stumbling step
    x+=40*(1-ramp(p,OFF,LEGS-.125))      # out of the picture while the poet looks at his hand
    if p>=ON2: v=p-ON2; m=int(round(v*8)); f='calm'; pose=add(dict(walk(v,GO_ON/156.,.72,4),armL=0,armR=0),dict(beam=-8,torso=2,head=-3+3*(m%2))); x+=GO_ON*v      # and on he goes with his plank
    M=S.b2.solve(x,Z.BY,Z.BH,pose,t=t,seed=7); fy=max(float((M[n]@S.hull2[n])[1].max()) for n in('legL','legR')); ground(S,x,max(Z.BY-34,min(Z.BY+2,fy-3)),178,20); S.b2.draw(x,Z.BY,Z.BH,t=t,pose=pose,swap=dict(head=f or 'calm'),seed=7,**SH)
    if p>=ON2: red()                                        # the plank goes by behind his bald head
    if CAP<=p<PIG: X,Y,v=Z.cap_path(S,Z.GAG+(p-CAP)*.75/(PIG-CAP),t); a=4*v*(1-v); S.sprite(RF+'cap_v3.png',X,Y-75*a,scale=.54+.12*a,rot=-14-416*v,shadow=.30,shadow_blur=9,shadow_off=(8,14))
    pig(S,p)
GO_ON=205.                                               # ground the lad covers per second when he goes on
def stroll(S,t):
    """the man in blue comes along the path behind the lad, still looking for his page, his empty hand before him: so we see him WALK to the house, where the Fool finds him"""
    p=step(t); v=p-(ON2-.75)
    if v<0: return
    x=2165+165*v; y=Z.RY+4; ground(S,x,y+2,176,20); S.poet.draw(x,y,428,t=t,pose=add(dict(walk(v,1.15,.6,3),armL=0,armR=0),SEEKS),swap=dict(head='oh'),flip=True,seed=4,**SH)
SEEKS=dict(torso=-3,armL=44,foreR=16,head=(4,0,0,-1,1))   # (mirrored) he looks down past his empty hand
def pig(S,p):
    """the pig of zonec.py, on the later clock; the cap without its pale rim"""
    u=p-PIG+.75; x,y=Z.PX_,404; h=112; s=h/245; hop=-24 if .75<=u<.9 else 0; rot=keys(u,[(-1.,3*sin(p*3)),(-.4,0),(.6,0),(.75,10),(1.,-13),(9,-13)])+(2.5*sin(p*2.) if u>1.2 else 0)
    if abs(x-S.cam[0])>1100: return
    ground(S,x,y,160,14,.4*(1+hop/70)); S.sprite(C+'v2/pig.png',x,y+hop,h=h,anchor=(.5,1),rot=rot,**SH)
    if u>=.75: q=math.radians(rot); c,d=math.cos(q),sin(q); ax,ay=.30*280*s,-.80*h; S.sprite(RF+'cap_v3.png',x+c*ax-d*ay,y+hop+d*ax+c*ay,scale=.44,rot=rot+8,shadow=.3,shadow_blur=5,shadow_off=(3,4))
# ---- the snail ----
def snail(S,t):
    """it sits by the path while he plays with the dog, comes creeping after him to the house, and is there when he turns round: the one who looks at him"""
    p=step(t)
    if p<BOLT or S.cam[0]<2900: return
    v=max(0.,min(p,SNAIL-.25)-HAS); a,b=4205,SX; go=min(1.,v/(SNAIL-.25-HAS)); x=a+(b-a)*go; moving=0<go<1; k=.5-.5*math.cos(v*2*math.pi/1.25) if moving else 0.
    near=THROW<=p<THROW+.75                                  # the dog runs by: it draws its head in
    if near: pose=dict(neck=(-6,120,34,.58,.9),head=(-4,90,30,.8,.8)); look='blink'
    elif p>=SNAIL-.25: up=22*min(1.,(p-SNAIL+.375)*2); look='up' if p<BOW+.25 else 'happy'; pose=dict(neck=(-6-up*.3,0,0),head=(-6-up*.8,0,0),eyeL=5*sin(p*1.6),eyeR=-5*sin(p*1.6+1))
    else: look='patient'; pose=dict(neck=(-5*k,-20*k,6*k,1+.08*k,1-.04*k),head=(4*k,-12*k,0),eyeL=9*sin(p*2),eyeR=-8*sin(p*2+1),feelL=14*sin(p*3),feelR=-12*sin(p*3+1))
    ground(S,x,420,120,12,.45); S.snail.draw(x,422,84,t=t,pose=pose,face=look,seed=8,shadow=.38,shadow_blur=7,shadow_off=(3,5))
# ---- the dog and the page, from the house on ----
_R=[(LEGS+.5,2790),(LEGS+.75,3280),(LEGS+.875,3340),(LEGS+1.,3366),(BOLT+.125,3370),(BOLT+.25,3450),(MEET-.125,3510),(MEET,3590),(MEET+.125,3628),(MEET+.25,DM),(THROW+.125,DM),(THROW+.25,DM+130),(THROW+1.,DM+1230)]
def dogstate(p):
    """(pose, x, lift, turn, looks back)"""
    x=keys(p,_R,ease=lin); g='g'+str(int(round(p*8))%6)
    if p<LEGS+.75: return g,x,0,0,False
    if p<LEGS+1.: return 'skid',x,0,0,False
    if p<BOLT+.125: return 'alert',x,0,0,True                 # from beyond the pig it looks back at what it has done
    if p<MEET: return g,x,0,0,False
    if p<MEET+.25: return 'skid',x,0,0,False                  # somebody kneels on the path
    if p<STICK+.125: return 'alert',x,0,0,False
    if p<UPH: return 'alert',x,0,-9,False                     # its nose goes up to her
    if p<UPH+.125: return 'leap',x+10,38,-16,False            # she goes up: a hop after her
    if p<LOWH: return 'alert',x+10,14,-24,False
    if p<THROW+.125: return 'crouch',x,0,(1.6,-1.6)[int(round(p*8))%2] if p>=WIND else 0,False      # down she goes, and so does the dog; and there it waits for the throw
    if THROW+.5<=p<THROW+.625: return 'leap',x,54,-6,False    # over the snail
    return g,x,6 if g=='g0' else 0,0,False
def dog2(S,t):
    p=step(t)
    if not LEGS+.5-1e-6<=p<THROW+1.: return
    n,X,up,ro,bk=dogstate(p); Y=424 if p<THROW else 430; s=.33; f=-1 if bk else 1; q=dg.J['poses'][n]; air=q['air']+up; k=.46*(1-.6*min(1,air/45))
    if abs(X-S.cam[0])>1300: return
    w=230 if n in('g0','leap') else 150 if n in('g2','g3') else 190; S.points([[X,Y+2],[X,Y+1]],[[w*(1-.25*min(1,air/45)),20],[w*.6,10]],[(.07,.05,.05,k*.8),(.06,.04,.04,k)])
    A=dict(scale=s,anchor=(dg.X0/dg.MW,dg.G/dg.MH),rot=ro,flip=bk,edge=.85); S.sprite(dg.D+n+'.png',X,Y-up,shadow=.40,shadow_blur=7,shadow_off=(3,5),**A)
    if p<THROW+.125:                                       # the page between its teeth
        r=math.radians(ro); u,v=f*(q['mouth'][0]-dg.X0)*s,(q['mouth'][1]-dg.G)*s; mx,my=X+u*math.cos(r)-v*sin(r),Y-up+u*sin(r)+v*math.cos(r); run=n[0]=='g'
        S.sprite(P2+'page.png',mx-9*f,my+1,h=PH if n!='crouch' else PH*.80,anchor=(.30 if f>0 else .70,.04),rot=f*(24+13*sin(p*16) if run else 8 if n!='crouch' else -34),shadow=.35,shadow_blur=5,shadow_off=(3,4),wave=(2.5,60,p*14,1)); e=q['mouth'][1]/dg.MH+BITEV; S.sprite(dg.D+n+'.png',X,Y-up,crop=(0,0,.40,e) if bk else (.60,0,1,e),**A)
PGX=3800                                                 # where the page falls
def page2(S,t):
    """the page after the dog has let it go: it falls, he picks it up, it goes with him, and into the empty hand"""
    p=step(t); d=THROW+.125; W=dict(shadow=.38,shadow_blur=5,shadow_off=(3,4))
    if p<d or p>=TUCK: return
    if p<PICK+.125:
        n=int(round((p-d)*8)); x,y,r,sy=[(3752,322,-34,1.),(3772,352,22,.86),(3790,384,-10,.55)][n] if n<3 else (PGX,402,-6,.46)
        if n>=3: ground(S,x,y+6,120,14,.4)
        S.sprite(P2+'page.png',x,y,h=PH,sy=sy,anchor=(.5,.5),rot=r,**W); return
    if p<GIVE: x,y=S.fhand; r=8 if p<LEAP else -46 if p<DOWN else -20; S.sprite(P2+'page.png',x,y,h=PH,anchor=(.5,.04),rot=r,wave=(1.5,60,p*6,1),**W); thumb(S,x,y); return
    if p>=SLIP: return                                      # (village() draws it: it goes into the book)
    x,y=S.phand; S.sprite(P2+'page.png',x+8,y-6,h=PH,anchor=(.5,.04),rot=-4 if p<TAKES else 4,wave=(1.2,60,p*3,1),**W); S.sprite_m(os.path.join(S.poet.dir,S.poet.parts['armL']['img']),S.pM,crop=(0,.62,.30,1),edge=.85,**S.pfx)      # his fingers lie over his edge of the page
    if p<TAKES: thumb(S,x+44,y-1)                            # and the Fool's thumb over the other
def thumb(S,x,y): S.points([[x,y-3]],[[13,8]],(.93,.76,.66,1.),rot=30)
# ---- the Fool ----
MS=1.2                                                   # her head while she plays with him: a little larger, so that her face is seen
UP_=dict(eyes='left',brows='up')                          # brows up: he hopes
KT=-5.                                                   # tilt of the kneeling body: knee and both soles touch the path
HURT=dict(root=(0,0,0),torso=5,head=-9,armL=4,foreLo=-2,armR=-36,foreR=-76,crest=-30,earL=Z.TL,earR=14,legL=7,shinL=-6,legR=-8,shinR=-4)
WAITP=dict(root=(-4,0,0),torso=-8,head=-2,legL=20,shinL=-8,legR=-13,shinR=-8,armL=50,foreLo=-147,armR=-40,foreR=-66,crest=0)      # weight on the front foot, his open hand on his breast
MPARTS=('m_stick','m_head','m_crest','m_earL','m_earR','m_coil','m_thread','m_eyes','m_brows','m_mouth')
def fool(S,t):
    p=step(t); Y=398
    if p<BOLT or S.cam[0]<2900: return
    L=dict(arm='openL',flip=False); R=dict(arm='openL',flip=True); MH=lambda a:(a,0,0,MS,MS)
    def hand_(M): S.fhand=S.fool.point(M,'foreLo',205,590)
    if p<WIND:                                             # on his knee before the dog. His hand is out: give it to me? Then: look what I have here
        A=beats(t,[dict(t=BOLT,pose=dict(root=(KT,0,0),torso=-16,head=4,armL=60,foreLo=26,armR=-26,foreR=-24,crest=4,m_head=MH(0)),face='happy',mface='happy',swap=UP_,T=5,grip=0),
            dict(t=STICK,pose=dict(root=(KT,0,0),torso=-26,head=14,armL=22,foreLo=50,armR=62,foreR=20,crest=6,m_head=MH(14)),face='smug',mface='worry',swap={'eyes':'left','m_eyes':'left'},T=-80,grip=760,mv=1,ant=False),
            dict(t=UPH,pose=dict(root=(KT,0,0),torso=-14,head=4,armL=22,foreLo=50,armR=70,foreR=44,crest=-8,m_head=MH(4)),face='smug',mface='worry',swap={'eyes':'left','m_eyes':'downleft'},T=-46,grip=760,mv=1,ant=False),
            dict(t=LOWH,pose=dict(root=(KT,0,0),torso=-30,head=16,armL=22,foreLo=50,armR=58,foreR=12,crest=10,m_head=MH(16)),face='smug',mface='worry',swap={'eyes':'left','m_eyes':'left'},T=-92,grip=760,mv=1,ant=False)],soft=.3)
        ground(S,KX+6,Y+1,250,20,.55); fd(S,t,KX,A['pose'],'kneel',T=A['T'],grip=A['grip'],plant=p<STICK,face=A['face'],swap=A['swap'],mface=A['mface'],**L); return
    if p<PICK:                                             # he stands and looks where he will throw her
        x=3985; k=dict(face='delight',mface='shock',**R); ground(S,x,Y+2,220,20,.5)
        if p<THROW:                                          # he winds up: she goes back over his shoulder, and his other hand with her
            m=min(2,int(round((p-WIND)*8))); q=(dict(root=(2,0,0),torso=-4,head=2,armL=150,foreLo=40,armR=-60,foreR=-20,legL=14,shinL=-6,legR=-16,shinR=-8),dict(root=(6,0,0),torso=8,head=-6,armL=188,foreLo=44,armR=-104,foreR=-14,legL=24,shinL=-14,legR=-22,shinR=-14),dict(root=(9,0,0),torso=12,head=-9,armL=196,foreLo=46,armR=-116,foreR=-20,legL=32,shinL=-20,legR=-22,shinR=-20))[m]      # far back, and there it stands
            fd(S,t,x,dict(q,crest=(8,-14,-4)[m],m_head=MH(0)),'stand',T=(20,46,56)[m],grip=430,swap={'eyes':'left','m_eyes':'wide'},**k); return
        if p<OUTC+.125:                                      # over the top, out flies the hand, open, with nothing in it; she is behind his back; and the hand comes down
            m=min(4,int(round((p-THROW)*8))); o=p>=OUTC; q=dict(root=((0,-6,-5,-2,0)[m],0,0),torso=(2,-10,-6,-2,0)[m],head=(-2,-4,-2,0,0)[m],legL=(20,32,30,20,14)[m],shinL=-10,legR=(-20,-30,-30,-18,-14)[m],shinR=-6,armL=(142,100,84,52,30)[m],foreLo=(14,6,4,-6,-20)[m],armR=-26,foreR=30,crest=(18,-26,8,0,4)[m],m_head=MH(0)); k=dict(k,T=-6 if o else -62,grip=520 if o else 230,swap={'eyes':'left','m_eyes':'left'})
            fd(S,t,x,q,'stand',**k); fd(S,t,x,q,'stand',hide=MPARTS+('armR','foreR','handR'),**k); return
        m=min(2,int(round((p-OUTC)*8))-1); q=dict(root=(0,0,0),torso=(0,3,4)[m],head=((0,0,0),(8,0,0,-1,1),(11,0,0,-1,1))[m],legL=10,shinL=-4,legR=-12,shinR=-6,armL=(26,22,20)[m],foreLo=(-26,-36,-40)[m],armR=-46,foreR=(-60,-78,-82)[m],crest=(10,-8,2)[m],m_head=MH((8,14,18)[m]))      # there she is; and they laugh, cheek by jowl
        fd(S,t,x,q,'stand',T=(10,6,5)[m],grip=330,**dict(k,mface='shock' if m<1 else 'laugh',swap={'eyes':'left','m_eyes':'left'})); return
    f=dict(face='delight',mface='happy',**L)
    if p<HAS:                                              # down to the page
        m=int(round((p-PICK)*8)); X=PGX+(118,112)[m]; ground(S,X,Y+3,210,20,.5); _,M=fd(S,t,X,(dict(root=(-4,0,0),torso=-34,head=10,armL=60,foreLo=14,armR=-26,foreR=-20,crest=-14),dict(root=(-6,0,0),torso=-64,head=26,armL=88,foreLo=6,armR=-10,foreR=-16,crest=-6))[m],'crouch',T=8,plant=True,swap=UP_,**f); hand_(M); return
    if p<CROU: ground(S,3905,Y+2,200,18,.5); _,M=fd(S,t,3905,dict(root=(-2,0,0),torso=-4,head=-3,armL=74,foreLo=22,armR=-30,foreR=-30,legL=10,legR=-12,shinR=-4,crest=12),'stand',T=-6,grip=300,swap=UP_,**f); hand_(M); return
    if p<LEAP: ground(S,3890,Y+2,190,18,.5); _,M=fd(S,t,3890,dict(torso=-14,head=6,armL=40,foreLo=10,armR=-52,foreR=-20,crest=-20),'crouch',T=20,**f,swap=UP_); hand_(M); return
    if p<DOWN:
        m=int(round((p-LEAP)*8)); X=(3815,3735,3655)[m]; l=(92,122,62)[m]; r=(-10,-4,5)[m]; ground(S,X,Y+2,150,18,.22)
        _,M=fd(S,t,X,dict(root=(r,0,0),torso=-6,head=-3,legL=(56,58,40)[m],shinL=(-48,-38,-18)[m],legR=(-40,-44,-28)[m],shinR=(-32,-34,-24)[m],armL=(96,102,84)[m],foreLo=20,armR=-140,foreR=-20,crest=(20,28,-10)[m],earL=26,earR=-26),'stand',T=(-24,-20,-14)[m],grip=420,lift=l,swap=UP_,**f); hand_(M); return
    if p<GIVE: ground(S,TX,Y+2,200,18,.5); _,M=fd(S,t,TX+4,dict(torso=-14,head=6,armL=66,foreLo=20,armR=-90,foreR=-30,crest=-24),'crouch',T=-14,grip=320,swap=UP_,**f); hand_(M); return
    f.update(face='happy')
    if p<WAIT+.01:                                         # here: it is yours. His hand and the man's on the same page
        g=p>=TAKES; ground(S,TX-6,Y+2,210,20,.5); fd(S,t,TX-6,dict(root=(-3,0,0),torso=-13,head=3,legL=15,shinL=-6,legR=-14,shinR=-6,armL=44 if g else 71,foreLo=-20 if g else 17,armR=-46,foreR=-60,crest=6),'stand',T=-6,grip=300,swap=UP_,**f); return
    if p<CLOSE: m=min(2,int(round((p-WAIT)*8))-1); q=dict(WAITP); q['crest']=(16,-8,0)[m]; q['head']=-2+(1.5*sin(p*2.2) if p<GLANCE else -3); ground(S,TX,Y+2,210,20,.5); fd(S,t,TX,q,'stand',T=-3,grip=300,swap=UP_,**f); return
    # he stands nearer to us than all the rest while the camera is with him; near() keeps his place on the screen the same when that begins and ends
    u=ramp(t,CAMOUT,Z.OUT2); an=[Z.ANCH[i]+(Z.ANC2[i]-Z.ANCH[i])*u for i in(0,1)]; close=t<Z.OUT2; near=(lambda x,y:(x+an[0],y+an[1])) if close else (lambda x,y:(x,y)); z=ZF if close else 0.
    def put(x,q,**k): X,YY=near(x,Y); ground(S,X,YY+2,200,20,.5,z=z); return fd(S,t,X,q,k.pop('grp','stand'),Y=YY,z=z,**k)
    if p<SNAIL:
        A=beats(t,[dict(t=CLOSE,pose=WAITP,face='happy',mface='happy',swap=UP_,T=-3,grip=300),dict(t=CLOSE+.125,pose=dict(HURT,head=-6,crest=0,torso=2),face='happy',mface='happy',swap=UP_,T=2,grip=40,mv=3,ant=False),dict(t=FALL,pose=HURT,face='sad',mface='calm',swap={'eyes':'left','m_mouth':'flat','m_eyes':'fwd','m_brows':'calm'},T=4,grip=40,mv=3,ant=False)],soft=.3); q=A['pose']; sw=dict(A['swap']); mf=A['mface']
        if p>=TURNM:                                       # one look, down and round to her; and she looks back at him
            m=min(4,int(round((p-TURNM)*8))); q['head']=((-12,0,0,.86,1),(-4,0,0,.62,1),(8,0,0,-.62,1),(13,0,0,-.88,1),(15,0,0,-1,1))[m]; q['earL']=Z.TM if m>=2 else Z.TL; q['m_head']=(0,-3,-8,-12,-13)[m]; sw={'eyes':'left' if m<2 else 'downleft','m_eyes':'left'}
            if m>=3: mf='sad'
        put(TX,q,T=A['T'],grip=A['grip'],arm='openL',flip=False,face=A['face'],swap=sw,mface=mf); return
    if p<GO:                                               # there is somebody at his feet, with its eyes out, who looks at him
        m=int(round((p-SNAIL)*8))
        if m<1: put(TX+8,dict(HURT,head=(10,0,0,-1,1),armL=2),T=2,grip=120,arm='openL',flip=False,face='happy',swap={'eyes':'downleft','m_eyes':'left'},mface='calm',sx=.66); return
        ST=dict(root=(0,0,0),torso=-6,head=-12,legL=10,shinL=-4,legR=-10,shinR=-4,armL=14,foreLo=10,armR=-34,foreR=-52,crest=-6)
        A=beats(t,[dict(t=SNAIL,pose=ST,face='happy',mface='calm',swap={'eyes':'downleft','m_eyes':'left'},T=-2,grip=240),
            dict(t=BOW,pose=dict(root=(-6,0,0),torso=-40,head=2,legL=16,shinL=-4,legR=-8,shinR=-6,armL=40,foreLo=-104,armR=-70,foreR=-40,crest=-26),face='happy',mface='happy',swap={'eyes':'downleft','m_eyes':'left'},T=-52,grip=420,mv=2,ant=False),
            dict(t=BREATH,pose=dict(SHOULD,torso=-4,head=4),face='happy',mface='happy',swap={'eyes':'downleft','m_eyes':'left'},T=SHT,grip=SHG,mv=2,ant=False),
            dict(t=NOTICE,pose=dict(SHOULD,torso=6,head=-10,armL=50,foreLo=-147,crest=16),face='curious',mface='happy',swap=dict(eyes='left',brows='up',m_eyes='left'),T=SHT,grip=SHG,mv=3,ant=False)],soft=.4)      # up goes his head: somebody looks at him!
        put(TX+20,A['pose'],T=A['T'],grip=A['grip'],arm='openL',flip=True,face=A['face'],swap=A['swap'],mface=A['mface']); return
    # upright, with a spring in it, the Marotte on his shoulder: over the grass behind the snail and in behind the first trunk. She looks back
    v=p-GO; d=PACE*v; x=TX+20+d
    if x>4110: return                                      # hidden behind the first trunk, the stick too
    y=398+10*min(1.,d/120.); H=Z.FH; w=walk(v,1.05,.80,3); al=w.get('armL',0); al=al if not isinstance(al,tuple) else al[0]      # on the path, all the way
    q=dict(SHOULD); q.update({k:w[k] for k in w if k[:3] in('leg','shi') or k=='root'}); q['armL']=6+al*.7; q['foreLo']=16; q['crest']=8*sin(v*13)
    S.points([[4040,338],[3990,330],[3960,342]],[[470,150],[300,90],[760,170]],[(.03,.07,.05,.60),(.03,.07,.05,.42),(.05,.10,.07,.50*ramp(p,BOW,GO))]); li=1-.46*ramp(x,3800,4080); ground(S,x,y+2,190*H/Z.FH,20,.55)
    _,M=fd(S,t,x,q,'stand',T=SHT,grip=SHG,Y=y,H=H,arm='openL',flip=True,face='curious',mface='happy',swap=dict(eyes='left',brows='up',m_eyes='left'),tint=(li,li**.80,li**.74),sat=.8+.2*li)
SHOULD=dict(root=(0,0,0),torso=2,head=-3,legL=7,shinL=-3,legR=-8,shinR=-3,armL=8,foreLo=14,armR=24,foreR=92,crest=4,m_head=(10,0,0,MS,MS)); SHT=36; SHG=600      # she lies on his shoulder
PACE=275.                                                # ground covered per second on the way out
def blades(S,L,o=1.):
    """a few blades of grass before the soles: the foot stands IN the meadow"""
    if o<=0: return
    for i,(x,y) in enumerate(L): S.sprite(P2+f'tuft{i%3}.png',x+(i*37%11)-5,y+(i*5%4),scale=.15+.045*(i*3%4)/3,flip=bool(i*5%3),anchor=(.5,1),tint=(.94,1.,.68),opacity=.92*o)
# ---- the people he does it for ----
def book_arms(dy,q):
    """the open book at height dy (0 = before his face) and size q; both forearms turn at the elbow until the hands hold its lower corners (bake_r10.py)"""
    po=dict(openbook=(0,0,dy,q,q))
    for n,ex,ey,s in(('lowL',64,385,-1),('lowR',640,410,1)):
        vx,vy=396+s*204*q-ex,84+dy+128*q-ey; hx,hy=s*171*1.16,62*1.16; k=max(.86,min(1.12,math.hypot(vx,vy)/math.hypot(hx,hy))); po[n]=((math.degrees(math.atan2(vy,vx)-math.atan2(hy,hx))+180)%360-180,0,0,k,k)
    return po
INBOOK=(215,95)                                         # where in the picture of his little book the page goes in
POETX=3208                                              # he has walked over from his tree, still looking for his page, and stands between the builders and the Fool
ARR=PAN2+.125
def village(S,t):
    """everybody is where we left him: the lad's plank, the man in red with his spade, the pig in its cap. The man in blue stands there with his empty hand out.
    The Fool lands and puts the page into that hand. The man holds it up, is glad, lays it into his book. Then he lifts his eyes and looks at the Fool, held; and up goes the book, in five poses, before his face, and there it stays."""
    p=step(t)
    if p<HAS or S.cam[0]<2900: return
    dk=ramp(t,CLOSE,CLOSE+.8)*(1-.6*ramp(t,CAMOUT,CAMSTILL)); FX=dict(SH,tint=(1-.07*dk,1-.07*dk,1-.04*dk),sat=1-.12*dk)
    w=work(p); y=Z.RY; folk(S); still=frozen(p)
    if p<CLOSE+.5 or p>=CAMOUT: x=2566; ground(S,x,Z.BY,178,20); S.b2.draw(x,Z.BY,Z.BH,t=t,pose=dict(torso=2+sin(w*1.8),beam=-9+1.2*sin(w*1.8),head=2),swap=dict(head='calm'),seed=7,**FX)
    a,b,c=dig(w,.5); RX,RY=Z.RX,Z.RY
    ground(S,RX,RY,190,20); ground(S,RX+100,RY+30,110,14,.5); S.b1.draw(RX,RY,855*.5,t=t,pose=dict(torso=a+4,shovel=b,head=c+6),swap=dict(head='work',torso='two'),hide=('cap',),seed=6,**FX); earth(S,w,[k+1. for k in range(12,26)],RX+96,RY+26,1.)
    # the man in blue
    v=min(0.,p-ARR); x=POETX+165*v; y=RY+4; m=int(round((p-BOOK)*8)); g=int(round((p-GLANCE)*8)); st=1.2*sin(min(p,FALL-.375)*1.7); show=(); body='cape'; f='calm'; fl=False
    if p<SLIP+.125:                                        # (mirrored: his empty hand is on the side of the Fool)
        fl=True; po=dict(SEEKS); f='oh'
        if v<0: po=add(dict(walk(-v,1.05,.6,3),armL=0,armR=0),SEEKS)
        elif p>=TAKES: n=min(1,int(round((p-TAKES)*8))); po.update(armL=(58,70)[n],torso=(-1,2)[n],head=((2,0,0,-1,1),(6,0,0,-1,1))[n]); f='calm'      # his page!
        if p>=SLIP: n=min(2,int(round((p-SLIP)*8))); po.update(armL=34,torso=0,head=(8,0,0,-1,1))      # down with it
    else:
        po=dict(torso=1.5,armL=-6,head=9+st,legL=3,legR=-3)
        if p<TUCK: po.update(head=16,torso=3)                 # he looks down at the page, that goes into his little book
        if g>=0: po.update(head=(0,-13,-15)[min(g,2)],torso=(-2,-6,-5)[min(g,2)],foreR=(4,9,12)[min(g,2)]); f='up'      # the book sinks a little, the eyes come up: there stands the Fool
        if m>=0:
            q=(.80,.88,.95,1.,1.)[min(m,4)]; dy=(225,180,128,-14,0)[min(m,4)]+(5*sin(w*1.3) if not still else 0); po.update(head=((-10,0,0),(-9,0,0),(-7,0,0),(-16,20,-20),(-16,20,-14))[min(m,4)],torso=(-2,-2,-1,1,2)[min(m,4)],**book_arms(dy,q)); show=('openbook',); body='book' if m>=2 else 'cape'      # his own red book, open, in both hands: from the breast over the mouth to the eyes, and shut the world out
    K=dict(t=t,seed=4); S.phand=S.poet.point(S.poet.solve(x,y,428,po,flip=fl,**K),'armL',*HAND); S.pM=S.poet.solve(x,y,428,po,flip=fl,**K)['armL']; S.pfx={k:FX[k] for k in('tint','sat')}
    ground(S,x,y+2,176,20); S.poet.draw(x,y,428,pose=po,swap=dict(head=f,torso=body),show=show,flip=fl,**K,**FX)
    if SLIP<=p<TUCK:                                        # the page: in his hand; standing in the book; nearly gone
        n=min(2,int(round((p-SLIP)*8))); hx,hy=S.phand; W=dict(shadow=.38,shadow_blur=5,shadow_off=(3,4))
        if n==0: S.sprite(P2+'page.png',hx+6,hy-6,h=PH,anchor=(.5,.04),rot=6,**W); S.sprite_m(os.path.join(S.poet.dir,S.poet.parts['armL']['img']),S.pM,crop=(0,.62,.30,1),edge=.85,**S.pfx)
        else: c=(.92,.50)[n-1]; bx,by=S.poet.point(S.poet.solve(x,y,428,po,flip=fl,**K),'book',*INBOOK); ro=(64,60)[n-1]; a=math.radians(ro); S.sprite(P2+'page.png',bx+PH*c*sin(a),by-PH*c*math.cos(a),h=PH,anchor=(.5,0),rot=ro,crop=(0,0,1,c),**W)
    h=104; s=h/245; x=3112; yy=RY+46; ground(S,x+4,yy-5,150,20,.5); ro=(0,3,5,3,0,-1,0,0)[int(round(w*8)+3)%8]; c_,s_=math.cos(math.radians(ro)),sin(math.radians(ro)); S.sprite(C+'v2/pig.png',x,yy,h=h,anchor=(.5,1),rot=ro,**FX); S.sprite(RF+'cap_v3.png',x+.30*280*s*c_+.8*h*s_,yy-.80*h*c_+.30*280*s*s_,scale=.42,rot=ro-4,shadow=.3,shadow_blur=5,shadow_off=(3,4))
# ---- version 3: they BUILD ----
# All times here in story time (film - 1). In this file, not in zonec.py: scenes 6, 7 and 18 load that one.
RF='assets/cut/s02/roof/'; HAMMER=[7.375,7.75,9.]     # the mallet falls on the rafter (never on the pose of the plank, the cap or the pig)
RUNG=[7.125,7.5,7.875,8.5,8.875,9.25]                               # the boy sets a foot on the next rung
OFFER=9.5; HOLDS=9.75; SWING=10.; LAID=10.125; SPREAD=10.25; SECOND=13.125      # he lifts the bundle up to him / both have it, held / over / it lies on the rafters / opened out: the first thatch is on the house / later, while we are with the snail, a second row
TX_,TY_,TH_=3258,-31,212; LAD=(3046,312); BOYH=178
def folk(S):
    if hasattr(S,'rm'): return
    S.rm=Puppet(S,RF+'thatcher'); S.rb=Puppet(S,RF+'boy'); S.b2.parts['head']['faces']['laugh']='../../roof/head_laugh_v3.png'; S.b2.parts['beam']['img']='../../roof/beam_v3.png'; S.poet.parts['head']['faces']['up']='head_up.png'
def lad_at(d,off=0.): r=math.radians(9); return LAD[0]+d*sin(r)+off*math.cos(r),LAD[1]-d*math.cos(r)+off*sin(r)
rung=lambda i:27+44.*i
def malletpose(p,H,small=False):
    """up, up, down, a small spring back; between the blows he looks where the next one goes"""
    n=min((int(round((p-h)*8)) for h in H),key=abs,default=99); a,b=(-34,-26) if small else (-46,-36)
    return {-2:(a*.7,b*.7,2),-1:(a,b,0),0:(13,14,6),1:(4,18,5)}.get(n,(-3,26,3))
def hits(p): q=14.; return [q+k*1.5+d for k in range(12) for d in(0,.5)]      # in the second half two blows, a rest, two blows
def roof(S,t):
    """the thatcher on the wall plate, the boy on the ladder; both are at it from the first picture of the house to the last"""
    p=step(t)
    if p<LEGS-.75 or abs(3150-S.cam[0])>1000: return
    folk(S); x0,y0=3052,318; n=-1 if p<SPREAD else 0 if p<SECOND else 2; dk=ramp(t,CLOSE,CLOSE+.8)*(1-.6*ramp(t,CAMOUT,CAMSTILL))      # (dk: the light leaves them while we are with him, as in village())
    if n>=0: S.sprite(RF+f'thatch{n}.png',x0,y0+8*.8,scale=.80,anchor=(.5,1),sat=.92-.12*dk,tint=(1-.07*dk,)*3,shadow=.30,shadow_blur=5,shadow_off=(3,4))
    S.sprite(RF+'timber_v3.png',x0+250,y0+26,scale=.62,anchor=(.5,1))      # the same pile, drawn with a brush (over the one of zonec.house)
    F=dict(SH,shadow_blur=7,shadow_off=(4,6),tint=(1-.12*dk,1-.12*dk,1-.08*dk),sat=1-.20*dk); L_={k:F[k] for k in('tint','sat')}; B=RF+'bundle.png'; bx=None
    # the boy
    k=sum(1 for q in RUNG if p>=q); late=p>=MEET+1; i0=2 if late else 0
    if late: k=3                                            # a rung lower: the mallet passes over his head
    q=min((int(round((p-r)*8)) for r in RUNG),key=abs); hip=rung(i0+k-1)+44*.62+137*BOYH/178.; fl,fr=[rung(i0+k-(1 if (k%2)==s else 0)) for s in(0,1)]
    if not late and q==-1 and k<len(RUNG): up=44*.55; (fl,fr)=(fl+up+(44-up)*.0,fr) if k%2==1 else (fl,fr+up); hip+=6      # a foot in the air
    if not late and q==0: hip-=16
    s=BOYH/746.; L=(hip-fl-0)/(255*s); R=(hip-fr-0)/(300*s); lift=0. if p<OFFER else (.5,1.,1.)[min(2,int(round((p-OFFER)*8)))] if p<SWING else 0.
    if late: lift=.16*(int(round(p*8))%26 in(3,4)) if not frozen(p) else 0.      # now and then he shifts the load on his shoulder
    has=p<SWING or late; nod=1.5*sin((work(p) if late else p)*2.1); X,Y=lad_at(hip-(715-440)*s)
    po=dict(apron=(7,0,0),legL=(-4,0,0,1,max(.35,min(1.25,L))),legR=(2,0,0,1,max(.35,min(1.25,R))),trunk=-3+3*lift,head=(-6-8*lift if has else -12)+nod,armL=128+(6 if q in(-1,0) and not late else 0),armR=(-126+24*lift) if has else (-100,-60,30)[min(2,int(round((p-SWING)*8)))])
    MB=M=S.rb.solve(X,Y,BOYH,po,t=t,seed=12); S.rb.draw(X,Y,BOYH,t=t,pose=po,seed=12,**F); hx,hy=S.rb.point(M,'armR',462,398); sx_,sy_=S.rb.point(M,'trunk',270,205)
    if has:
        bx,by=(sx_+(hx-8-sx_)*lift,sy_-4+(hy-10-sy_+4)*lift); ro=-24+18*lift
        if not HOLDS<=p<SWING: S.sprite(B,bx,by,w=112,rot=ro,**F); S.rb.S.sprite_m(os.path.join(S.rb.dir,'armR.png'),M['armR'],crop=(.88,.45,1,.60),edge=.85,**L_); S.sprite_m(os.path.join(S.rb.dir,'head.png'),M['head'],edge=.85,**L_,shadow=.3,shadow_blur=3,shadow_off=(1,3))      # his hand and his hat lie over the straw
    gx,gy=hx,hy
    # the thatcher: he faces the boy and the old thatch, away from the path
    reach=OFFER+.125<=p<SPREAD+.25
    if reach:
        m=int(round((p-OFFER-.125)*8)); tr,wk,hd=[(9,-6,4),(20,4,-2),(22,6,-4),(6,-26,2),(19,14,4),(22,20,4),(17,6,4),(20,18,4)][min(m,7)]; po=dict(trunk=tr,work=wk,head=hd,hold=-tr); hide=('mallet',)
    else:
        a,mm,hd=malletpose(p if p<OFFER else work(p),HAMMER if p<OFFER else hits(p),late); po=dict(trunk=8 if a>0 else 4,work=a,mallet=mm,head=hd+1.2*sin(p*1.7),hold=-4); hide=()
        if frozen(p) or frozen(p+.125): po=dict(trunk=6,work=-8,mallet=-8,head=4,hold=-4)      # while his face falls there is no other movement in the picture
    M=S.rm.solve(TX_,TY_,TH_,po,flip=True,t=t,seed=13); ground(S,TX_-4,TY_+2,74,9,.45); hx,hy=S.rm.point(M,'work',462,402)
    S.rm.draw(TX_,TY_,TH_,t=t,pose=po,flip=True,seed=13,hide=hide,**F)
    if HOLDS<=p<SPREAD:                                     # from hand to hand, and over on to the rafters: his hand lies on the straw the whole time
        q=int(round((p-HOLDS)*8))
        if p<SWING: X,Y,ro=(hx+gx)/2+2,(hy+gy)/2+2,math.degrees(math.atan2(hy-gy,hx-gx))*.8
        elif p<LAID: X,Y,ro=hx-14,hy+8,-58
        else: X,Y,ro=3158,-78,-84
        S.sprite(B,X,Y,w=112,rot=ro,**F); S.sprite_m(os.path.join(S.rm.dir,'work.png'),M['work'],crop=(.84,.48,1,.58),edge=.85)
        if p<SWING: S.sprite_m(os.path.join(S.rb.dir,'armR.png'),MB['armR'],crop=(.86,.45,1,.60),edge=.85)
    v=p-LAID
    if 0<=v<1.: r=np.random.RandomState(7); n=26; vx=r.uniform(-120,120,n); q=np.stack([3158+r.uniform(-45,45,n)+vx*v,-60+r.uniform(-50,30,n)-r.uniform(10,110,n)*v+330*v*v],1); S.points(q,np.stack([r.uniform(9,17,n),r.uniform(2,3,n)],1),np.array([(.90,.72,.34,1.),(.98,.88,.55,1.),(.62,.44,.18,1.)])[r.randint(0,3,n)],rot=r.uniform(0,180,n)+v*200*np.sign(vx))
# six sparrows sit on the ridge; the bundle lands, up they go, and fly ahead of the dog and the camera towards the wood
SIT=[(3118,-273),(3146,-272),(3206,-269),(3240,-268),(3304,-266),(3326,-265)]; UPS=[.125,0.,.25,.125,.375,.25]
LANE=[(-70,-205),(170,-135),(50,-150),(120,-70),(-40,-95),(20,-30)]      # each has its own piece of sky
def sparrows(S,t):
    p=step(t)
    if not LEGS-.75<=p<14.: return
    for i,(x,y) in enumerate(SIT):
        t0=LAID+.125+UPS[i]; k=.34*(1.08,.94,1.,.9,1.04,1.)[i]; u=p-t0; n=int(round(p*8)); fl=(i in(1,4))
        if u<0:
            c=(n*7+i*13)%29; po='peck' if c in(3,4,5) else 'sit'; hop=5 if c in(11,) else 0; f=fl!=((n//11+i)%3==0); S.sprite(RF+f'sparrow_{po}_v3.png',x+(4 if c>10 else 0),y-72*k*.5+4-hop,scale=k,flip=f,shadow=.25,shadow_blur=3,shadow_off=(2,2)); continue
        W=[(0,x,y),(.16,x+40+8*i,y-34-10*(i%3)),(.50,3410+LANE[i][0]*.6,-150+(LANE[i][1]+130)*.7),(.90,3740+LANE[i][0],LANE[i][1]),(1.35,4130+LANE[i][0]*1.2,LANE[i][1]+45),(1.6,4400+LANE[i][0]*1.2,LANE[i][1]+20)]      # against the open sky, clear of the farmhouse
        X,Y=[keys(u,[(a,q[j]) for a,*q in W],ease=lambda v:v) for j in(0,1)]; X2,Y2=[keys(u+.06,[(a,q[j]) for a,*q in W],ease=lambda v:v) for j in(0,1)]; wing=('up','mid','down','mid')[(n+i)%4] if (n+2*i)%9<7 else 'fold'
        if X>4400: continue
        k*=1+.62*ramp(u,.25,.8); S.sprite(RF+f'sparrow_{wing}_v3.png',X,Y,scale=k,rot=max(-38,min(38,math.degrees(math.atan2(Y2-Y,max(1.,X2-X)))*.7)),shadow=.18,shadow_blur=5,shadow_off=(4,9))
def earth(S,p,t0s,x,y,k=1.,d=1):
    """clods fly off the spade"""
    for j,t0 in enumerate(t0s):
        v=p-t0
        if not 0<=v<.7: continue
        r=np.random.RandomState(40+j); n=20; vx=r.uniform(30,210,n)*d*k; f=np.stack([x+r.uniform(-12,12,n)+vx*v,y-18-r.uniform(230,520,n)*v*k**.5+900*v*v],1); f[:,1]=np.minimum(f[:,1],y+r.uniform(0,16,n)); S.points(f,np.stack([r.uniform(11,26,n),r.uniform(9,17,n)],1)*k,np.array([(.27,.17,.10,1.),(.38,.25,.14,1.),(.20,.13,.09,1.),(.36,.44,.17,1.)])[r.randint(0,4,n)],rot=q0(n,j)+v*300)
def q0(n,j): return np.random.RandomState(j).uniform(0,180,n)
DIGP=[(1,2,4),(6,7,8),(8,9,10),(5,-6,8),(-3,-20,2),(-4,-22,0),(-1,-10,2),(0,-2,3)]      # (torso, spade, head) eight poses: down, down, in, lift, out it flies, held, back, back
def dig(p,t0): n=int(round((p-t0)*8))%8; return DIGP[n]
# ---- drawing order ----
def stage(S,t):
    if S.cam[0]>2100: S.sprite(P2+'lawn_v3.png',2250,120,scale=1/1.7,anchor=(0,0),opacity=.8)      # fine strokes of grass on the empty lawn
    Z.house(S,t); roof(S,t); sparrows(S,t); wood(S,t); eyes(S,t)
def actors(S,t):
    if S.cam[0]<1200: return
    Z.tufts(S); p=step(t)
    builders(S,t); village(S,t)
    blades(S,[(x,y) for x0,y in((Z.RX,381),(POETX,386)) for x in(x0-64,x0-40,x0+34,x0+60)])
    if p<WIND: fool(S,t); dog2(S,t); page2(S,t)
    else: fool(S,t); dog2(S,t); page2(S,t)                  # it runs by on our side of him
    snail(S,t)                                              # it is nearer to us than his feet
def front(S,t,run):
    p=step(t)
    dog(S,run)
    if p>=BACK and S.cam[0]>3000: S.sprite(P2+'wood_trunk.png',WX,Z.WY,scale=Z.WK,anchor=(0,1240/1290.),shadow=.40,shadow_blur=18,shadow_off=(-10,5),**shade(t))      # the first trunk stands before him
    if S.cam[0]>2900: Z.seam(S)
def shade(t):
    """how the old wood looks from the sunny meadow: greyer, softer, no black varnish; the picture of scene 3 comes back while the camera goes in"""
    k=1-ramp(t,DUR-1.5,DUR-.5); return dict(flat=.26*k,flatcol=(.45,.42,.26),sat=1-.42*k,contrast=1-.16*k)
def wood(S,t):
    if S.film<9.5 or S.cam[0]<3000 or (Z.WX-S.cam[0])*S.cam[3]*1600/max(60.,1600-S.cam[2])>1000: return
    S.points([[Z.WX+40,Z.WY+4],[Z.WX+330,Z.WY+10]],[[520,64],[900,84]],[(.03,.05,.05,.50),(.02,.05,.05,.62)]); S.sprite(P2+'closing4.png',Z.WX,Z.WY,scale=Z.WK,anchor=(0,1240/1290.),shadow=.45,shadow_blur=30,shadow_off=(-16,6),**shade(t))
EX,EY=4281,-6                                           # where the eyes are: in the dark beside the first trunk, a little over his head
def eyes(S,t):
    """ONE pair opens in the dark and looks at him (the first pair of scene 03: bake_eyes.py). That is why he goes in. It shuts before he is there"""
    p=step(t); n=int(round((p-EYES)*8)); m=int(round((p-SHUTS)*8))
    if n<0 or m>4: return
    o=1. if m<3 else (.6,.25)[m-3]; k='half' if n==0 or m==0 else 'shut' if m>0 else 'open'; S.points([[EX,EY],[EX,EY]],[[150,96],[90,60]],[(.02,.05,.05,.55*o),(.02,.05,.05,.45*o)]); S.sprite(C+f'eyes_{k}.png',EX,EY,scale=EK*(1.12 if n==1 else 1.),opacity=o,tint=(1.14,1.10,1.))
EK=.34
def closing(S,t):
    """the old trunk of the hand-over, in its old place"""
    if t<DUR-.32: return
    cx,cy,_,zm=S.cam[:4]; S.sprite(P2+'closing4.png',(WX-cx)*zm,(Z.WY-cy)*zm,scale=Z.WK*zm,anchor=(0,1240/1290.),screen=True,opacity=ramp(t,DUR-.32,DUR-.22))
