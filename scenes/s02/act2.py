"""Scene 02, version 2: everything that happens, in STORY time (24 December, after the first critique; docs/ACTING.md).
The film stands still at the woman painter for one second (scene.py: REST0, HOLD): up to 4.0 story and film time are the same, from film time 5.0 on it is film = story + 1. The dog and the butterfly run on the later clock (film - 1) from the beginning.
dog.py and zonec.py keep the older story in their own clock, because scene 18 plays parts of it (zonec.house, zonec.builders, scene.flock, scene.painter, scene.river_acts). This file takes their drawings and gives them new times.
One thing at a time: field, sheep, painter, the page, the plank, the empty path, HE, the snail, the trick, his face, the way out."""
from kit import *; from kit.acting import beats; import os, math, numpy as np, valley, zonec as Z, dog as dg
sin=math.sin; fd=Z.fd; ground=Z.ground; SH=Z.SH; C=Z.C; P2=Z.P2; ZF=Z.ZF; LOOK=(-1,1)
DUR=31.                                                  # story time; the scene is 32 s long
# ---- the times ---- (the time belongs to the poet's empty hand, the snail, the trick, the hurt face and the way out; all between them is brisk)
IN=-.375; SHEEP=1.9; SCARE=2.; DS=2.75; ON=3.875         # (clock of the dog, film - 1) it bursts out / runs in among the sheep, they hop apart; it does not stop / it stops before the painter: the butterfly sits on her easel / it flies on, and the dog after it
SITS=4.5; SPOT=4.75; CROUCH=5.25; BITE=5.5; TUG=5.75; LAND=6.      # the butterfly sits down on the page / the dog stops before it / crouches / has the page: hand, page and mouth in one picture / down, and pulls / it is his
LOOKS=6.125; OFF=7.; LEGS=7.75                          # the poet turns his face to his empty hand (still from 6.5; the dog waits with its prize) / the dog bolts / between the carrier's legs, and on along the path, out at the right
BUMP=8.5; CAP=8.875; PIG=9.75; FEEL=9.875; SEES=10.25      # beam on the cap / the cap flies / sits on the pig / a hand to the bald head / he sees it, held
LEAVE=10.75; REST=12.125; ENTER=12.625                    # the camera leaves / stands: an empty path / his hand comes in
STOP=14.375; GO2=15.375; HIT=15.625; FLAT=16.125; HANDS=16.875; KNEEL=17.      # he stands still and tells the Marotte his joke / hops on / toe on the shell / flat / hands and knees / on his knees, turned to what he fell over
SEE=17.25; TOUCH=17.5; TURN=17.625; UPR=17.875; EYES=18.   # he smiles and bends down to it / hand on it / over / it stands / its eyes come out
WORK=18.625; PAN=19.; PAN2=19.5; RISE=19.5; CROU=20.125; LEAP=20.375; DOWN=20.875; TADA=21.      # he looks up: people! (three poses, the camera still) / the camera goes to see them, while he only looks / it stands; he gets up and looks / knees / one long leap / landing / there he stands
GLANCE=21.375; BOOK=22.;   CLOSE=22.875                    # the poet lifts his eyes from the page and looks at him / and up goes the book, in five poses / the camera goes in to him
FALL=23.5; TURNM=25.375; OUT=26.875; BACK=27.125; GO=27.375      # his face falls / he turns his head to the Marotte / he bows and turns his back, the camera still close / his back / he goes
CAMOUT=27.25; CAMSTILL=28.125                             # the camera goes back
WXA,WX=4210,3898                                         # the wood: while he skips and falls / from the close view on (it changes place while nobody sees it), so that his way into it is short
def setwood(t): Z.WX=WXA if t<FALL else WX
SX=3825; TOE=SX-32; KX=SX+226; TX=3590                    # the snail / where his toe meets it / where he kneels / where he lands and stands
# ---- the dog ----
_X=[(IN,-650),(IN+.125,-560),(IN+.25,-470),(IN+.375,-395),(DS,1046),(DS+.125,1072),(DS+.25,1080),(ON,1080),(SPOT,1574),(SPOT+.25,1616),(CROUCH,1616),(BITE-.125,1608),(BITE,1704),(TUG-.125,1708),(TUG,1733),(TUG+.125,1722),(LAND,1706),(OFF,1706),(LEGS,2408),(LEGS+.25,2428),(LEGS+.375,2560),(LEGS+.5,2790),(LEGS+1.,3860)]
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
def under(p): return False                               # it runs into his shins in FRONT of him: dog, page and shoes stay apart
BITEV=.045                                               # how far below the point of the nose the lips are, in heights of the picture of the dog
def dog(S,t):
    p=step(t)
    if p<IN or p>LEGS+1.: return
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
DIG0=6.5; AGAIN=10.875; LAUGH=10.25; ON2=10.5              # the man in red digs (a spadeful a second) / and digs on / the lad laughs / and goes on
def carry_t(p):
    """story time of the carrier: he walks; the dog between his legs (two poses); pitches, stands teetering on one leg until the dog has run out of the picture; throws himself back; the blow"""
    if p<LEGS: return 8.25-(LEGS-p)
    if p<BUMP: n=int(round((p-LEGS)*8)); return 8.25+.125*(0,1,1,2,4,5)[min(n,5)]
    return 9.+p-BUMP if p<BUMP+.25 else 9.25 if p<CAP else 9.375+p-CAP
def dig_t(p):
    if p<CAP: return min(9.25,p-BUMP+9.)
    u=p-CAP
    if p<FEEL: return Z.GAG+min(u,.25)                      # the head springs back; and then nothing: he has not understood
    if p<SEES: return Z.GAG+.375+(p-FEEL)
    return Z.GAG+1.125+min(p-SEES,.25)                      # he sees the pig, and that stands
def builders(S,t):
    p=step(t)
    if p>=REST+.1 or S.cam[0]<1200: return
    q=dig_t(p); pose,face,one=Z.digger(q); RX,RY=Z.RX,Z.RY
    if p>=SEES+.25: pose=dict(pose,head=14,arm_up=0)
    if p<BUMP-.25: a,b,c=dig(p,DIG0); pose,face,one=dict(torso=a,shovel=b,head=c),'calm',False
    if p>=AGAIN: a,b,c=dig(p,AGAIN); pose,face,one=dict(torso=a+4,shovel=b,head=c+6),'calm',False      # well: he digs on, bald as he is, and the plank goes by over his back
    red=lambda pose=pose,face=face,one=one:(ground(S,RX,RY,190,20), ground(S,RX+100,RY+30,110,14,.5), S.b1.draw(RX,RY,855*.5,t=t,pose=pose,swap=dict(head='work' if face=='calm' else face,torso='one' if one else 'two'),show=('feel',) if one else (),hide=('cap',) if p>=CAP else (),seed=6,**SH), earth(S,p,[DIG0+.5,DIG0+1.5,AGAIN+.5],RX+96,RY+26,1.45))
    if p<ON2: red()
    stroll(S,t)
    x,pose,f=Z.carrier(carry_t(p)); n=int(round((p-LEGS)*8))
    if 0<=n<4: pose=dict(pose,**JUMP[n]); f='fright'         # the dog runs into his shins: up he goes, both feet over its back; and then he teeters
    x+=40*(1-ramp(p,OFF,LEGS-.125))      # out of the picture while the poet looks at his hand
    if p>=LAUGH:                                            # he laughs, and goes on with his plank
        folk(S); m=int(round((p-LAUGH)*8)); f='laugh'; sh=(0,-7,0,-7)[m%4] if p<ON2 else 0; v=max(0.,p-ON2); pose=dict(pose,head=-9+sh,torso=-7+sh*.4,beam=4) if v==0 else add(dict(walk(v,GO_ON/156.,.72,4),armL=0,armR=0),dict(beam=-8,torso=2,head=-3+3*(m%2))); x+=GO_ON*v
    M=S.b2.solve(x,Z.BY,Z.BH,pose,t=t,seed=7); fy=max(float((M[n]@S.hull2[n])[1].max()) for n in('legL','legR')); ground(S,x,max(Z.BY-34,min(Z.BY+2,fy-3)),178,20); S.b2.draw(x,Z.BY,Z.BH,t=t,pose=pose,swap=dict(head=f or 'calm'),seed=7,**SH)
    if p>=ON2: red()                                        # the plank goes by behind his bald head
    if CAP<=p<PIG: X,Y,v=Z.cap_path(S,Z.GAG+(p-CAP)*.75/(PIG-CAP),t); a=4*v*(1-v); S.sprite(RF+'cap_v3.png',X,Y-75*a,scale=.54+.12*a,rot=-14-416*v,shadow=.30,shadow_blur=9,shadow_off=(8,14))
    pig(S,p)
GO_ON=205.                                               # ground the lad covers per second when he goes on
def stroll(S,t):
    """the poet has found his place in the book again and comes along the path behind the lad, reading: so we see him WALK to the house, where the Fool finds him"""
    p=step(t); v=p-10.125
    if v<0: return
    x=2185+165*v; y=Z.RY+4; ground(S,x,y+2,176,20); S.poet.draw(x,y,428,t=t,pose=add(dict(walk(v,1.15,.6,3),armL=0,armR=0),dict(torso=2,armL=-6,head=9)),swap=dict(head='calm'),seed=4,**SH)
JUMP=[dict(legL=30,legR=-34,torso=10,head=12,beam=3,root=(0,0,-84)),dict(legL=42,legR=-44,torso=13,head=15,beam=4,root=(0,0,-116)),dict(legL=46,legR=-46,torso=14,head=16,beam=4,root=(0,0,-120)),dict(legL=44,legR=-6,torso=13,head=14,beam=4,root=(0,0,-34))]
def pig(S,p):
    """the pig of zonec.py, on the later clock; the cap without its pale rim"""
    u=p-PIG+.75; x,y=Z.PX_,404; h=112; s=h/245; hop=-24 if .75<=u<.9 else 0; rot=keys(u,[(-1.,3*sin(p*3)),(-.4,0),(.6,0),(.75,10),(1.,-13),(9,-13)])+(2.5*sin(p*2.) if u>1.2 else 0)
    if abs(x-S.cam[0])>1100: return
    ground(S,x,y,160,14,.4*(1+hop/70)); S.sprite(C+'v2/pig.png',x,y+hop,h=h,anchor=(.5,1),rot=rot,**SH)
    if u>=.75: q=math.radians(rot); c,d=math.cos(q),sin(q); ax,ay=.30*280*s,-.80*h; S.sprite(RF+'cap_v3.png',x+c*ax-d*ay,y+hop+d*ax+c*ay,scale=.44,rot=rot+8,shadow=.3,shadow_blur=5,shadow_off=(3,4))
# ---- the snail ----
def snail(S,t):
    p=step(t)
    if p<13.125 or S.cam[0]<2900: return                    # hidden behind the tuft, all of it
    u=(p*.45)%1; k=(u/.45)**2*(3-2*u/.45) if u<.45 else 1. if u<.6 else 1-smooth((u-.6)/.4); calm=p<HIT; adv=lambda q:34*(math.floor(q*.45)+(0 if (q*.45)%1<.6 else smooth((((q*.45)%1)-.6)/.4)))
    x=SX+(adv(p)-adv(HIT) if calm else 0); rot=0.; dy=0.; look='patient'; inn=False; up=0.
    pose=dict(neck=(-5*k,-34*k,10*k,1+.10*k,1-.05*k),head=(4*k,-22*k,0),shell=(-3*sin(u*2*math.pi),0,0),eyeL=9*sin(p*2),eyeR=-8*sin(p*2+1),feelL=14*sin(p*3),feelR=-12*sin(p*3+1)) if calm else {}
    if p<HIT: x=SX-SN*(1-ramp(p,13.375,15.375)); calm=p>=13.25      # it sits behind the grass, and comes out while he talks
    if p>=TURN: x-=(4,14)[min(1,int(round((p-TURN)*8)))] if p<UPR else 44      # it rolls over towards the left, clear of his foot
    if p>=FALL: x,dy=SX-12,14.                            # it has crept on in the meantime, along the near edge of the path: he goes by behind it
    if p<13.25: pose=dict(neck=(-6,120,34,.58,.9),head=(-4,90,30,.8,.8)); look='blink'
    elif not calm:
        n=int(round((p-HIT)*8)); look='shock'
        if p<UPR:
            inn=n>=2; rot=0 if n<2 else {2:-24,3:-90}.get(n,-180+(12*math.exp(-(p-FLAT)*2.2)*sin((p-FLAT)*9))); dy={2:-6,3:-8}.get(n,0)
            if p>=TURN: rot=(-222,-282)[min(1,int(round((p-TURN)*8)))]
        elif p<EYES: inn=True
        else: m=min(3,int(round((p-EYES)*8))+1)/3.; up=20*m; look='up' if p<EYES+.25 else 'happy'
        if p>=TADA: look='patient'; up=8
        if p>=BACK: look='up'; up=14                        # the only one who looks after him
        pose=dict(neck=(-6,120,34,.58,.9),head=(-4,90,30,.8,.8)) if inn else dict(neck=(-6-up*.3,0,0),head=(-6-up*.8,0,0),eyeL=5*sin(p*1.6),eyeR=-5*sin(p*1.6+1))
        if inn: look='blink'
    hh=84*(.55+.45*smooth((p-13.25)/.875)) if p<HIT else 84; a,b=8,-36; r=math.radians(rot); c,s=math.cos(r),math.sin(r); fx,fy=x+a+(-a*c+b*s),416+b+(-a*s-b*c)+dy; ground(S,x,414,120*hh/84,12,.45*(hh/84)); S.snail.draw(fx,fy,hh,t=t,pose=pose,face=look,flip=True,rot=rot,seed=8,shadow=.38,shadow_blur=7,shadow_off=(3,5))
SN=78                                                    # so far to the left it sits at first, behind the tuft
def cover(S):
    """a tuft at the edge of the path: before he comes the path is EMPTY"""
    for n,x,y,k,f in((0,SX-SN-6,424,.84,0),(2,SX-SN+4,431,.66,1),(1,SX-SN-24,434,.92,0),(1,SX-SN+24,435,.92,1)): S.sprite(P2+f'tuft{n}.png',x,y,scale=k,sy=1.25,flip=bool(f),anchor=(.5,1),tint=(1.02,1.04,.80),shadow=.2,shadow_blur=3,shadow_off=(1,2))
# ---- the Fool ----
MS=1.2                                                   # her head while he talks to her: a little larger, so that her laugh is seen
CYC=[dict(legL=22,shinL=-4,legR=-22,shinR=-10),dict(legL=8,shinL=-4,legR=-8,shinR=-44),dict(legL=-4,shinL=-2,legR=34,shinR=-70),dict(legL=-12,shinL=0,legR=54,shinR=-82),dict(legL=-14,shinL=-14,legR=44,shinR=-46)]
def skip_pose(n):
    """a slow skip, five poses to a side: step, weight, push, hop with the knee up, coming down"""
    k=n%5; side=(n//5)%2; q=dict(CYC[k]); s=-1 if side==0 else 1
    if side: q={a.translate(str.maketrans('LR','RL')):v for a,v in q.items()}
    q.update(root=(-3,0,0),torso=-2,armL=24+s*(14,6,-10,-22,-8)[k],foreL=12,crest=(-10,-4,8,14,4)[k],earL=(4,2,-6,-10,2)[k],earR=(-4,-2,6,10,-2)[k]); return q,(0,0,10,36,20)[k]
FALLP=[dict(root=(-92,0,0),torso=6,head=-14,legL=-6,shinL=-96,legR=4,shinR=-62,armL=128,foreL=14,armR=96,foreR=10,crest=-24,earL=30,earR=-30),dict(root=(-86,0,0),torso=16,head=34,legL=2,shinL=-60,legR=-2,shinR=-84,armL=134,foreL=8,armR=92,foreR=10,crest=16,earL=-14,earR=14),dict(root=(-88,0,0),torso=10,head=24,legL=0,shinL=-24,legR=2,shinR=-12,armL=132,foreL=10,armR=92,foreR=10)]
UP_=dict(eyes='left',brows='up')                          # delight with the brows up: his face for the trick
def trickpose(k=1.): return dict(root=(-3,0,0),torso=-5*k,head=-9,legL=26,shinL=-10,legR=-16,shinR=-8,armL=84*k,foreLo=20,armR=-138,foreR=-22,crest=0)
HURT=dict(root=(0,0,0),torso=5,head=-9,armL=4,foreLo=-2,armR=-36,foreR=-76,crest=-30,earL=Z.TL,earR=14,legL=7,shinL=-6,legR=-8,shinR=-4)
KT=-5.                                                   # tilt of the kneeling body: knee and both soles touch the path
def fool(S,t):
    p=step(t); Y=398
    if p<ENTER or p>=DUR-.45: return
    if p<HIT:                                              # he skips in, alone; stops and tells the Marotte his joke, cheek by jowl, and she laughs; skips on with his eyes still on her. He does not look where he goes
        x1=3650; HOLD=dict(armR=84,foreR=0,armL=-28,foreL=-16); E=dict(swap={'eyes':'left','m_eyes':'left'},face='delight')      # he carries her before him with both hands, face to face: he sees nothing else, and so not the snail behind her
        if STOP<=p<GO2:
            m=int(round((p-STOP)*8)); nod=(0,0,0,0,6,6,0,0,0,0)[min(m,9)]; q=dict(HOLD,root=(-3,0,0),torso=(1,4,5)[min(m,2)],legL=8,shinL=-3,legR=-10,shinR=-4,armR=(84,80,78)[min(m,2)],foreR=(0,14,20)[min(m,2)],armL=(-28,-36,-40)[min(m,2)],foreL=(-16,-26,-30)[min(m,2)],crest=(-10,4,0)[min(m,2)],head=(8,12,14)[min(m,2)]+nod,m_head=((20,25,28)[min(m,2)]+nod*1.4,0,0,-MS,MS))
            ground(S,x1+6,Y,170,18,.48); fd(S,t,x1,q,'stand',T=(-32,-27,-24)[min(m,2)],grip=300,mface='happy' if m<3 else 'laugh',**E); return
        if p<STOP: n=int(round((p-STOP)*8))+20; x=x1-253*(STOP-p)
        else: n=int(round((p-GO2)*8))+13; x=TOE-66-308*(HIT-p)
        q,l=skip_pose(n)
        q.update(HOLD,head=(8,6,5,3,9)[n%5],m_head=((20,24,16,14,22)[n%5],0,0,-MS,MS)); ground(S,x+6,Y,150,18,.45*(1-l/90))
        fd(S,t,x,q,'stand',T=(-33,-30,-34,-38,-35)[n%5],grip=320,lift=l,mface='happy' if p<STOP else 'laugh',**E); return
    if p<HANDS:
        n=int(round((p-HIT)*8)); k=dict(face='shock',mface='shock')
        if n<2: ground(S,TOE-20,Y+2,170,18,.45); fd(S,t,SX-50,dict(root=(-8-3*n,0,0),torso=-4,head=10,legL=27,shinL=-6,legR=-13,shinR=-6,armL=-20+44*n,foreL=-10+14*n,armR=84,foreR=0,crest=-16,m_head=(20,0,0,-MS,MS)),'stand',T=-34-6*n,grip=320,toe=TOE,**k)      # the toe stops against the shell
        elif n==2: ground(S,TOE+10,Y+2,190,18,.40); fd(S,t,SX-50,dict(root=(-27,0,0),torso=-8,head=16,legL=36,shinL=-8,legR=-22,shinR=-10,armL=100,foreL=16,armR=-80,foreR=-26,crest=-26,earL=24,earR=-24),'stand',T=38,toe=TOE+8,**k)
        elif n==3: ground(S,SX+80,Y+4,330,22,.30); fd(S,t,SX+90,dict(root=(-58,0,0),torso=-8,head=26,legL=26,shinL=-40,legR=-20,shinR=-46,armL=112,foreL=20,armR=-70,foreR=-20,crest=-30,earL=30,earR=-30),'prone',T=-28,grip=700,lift=44,toe=TOE+84,**k)
        else: j=min(n-4,2); ground(S,SX+296,Y+4,470,26,.55); fd(S,t,SX+222+6*j,FALLP[j],'prone',T=(-84,-74,-82)[j],grip=(1150,1100,1150)[j],slv=-60,lift=(0,9,0)[j],**k); Z.dust(S,t,FLAT,SX+200,Y)      # flat: he lies there
        return
    if p<KNEEL: ground(S,SX+236,Y+4,330,24,.55); fd(S,t,SX+222,dict(root=(-4,0,0),torso=-84,head=54,armL=70,foreL=14,armR=96,foreR=50,crest=-18,earL=16,earR=-10),'kneel',T=-88,grip=640,slv=-30,face='shock',mface='shock'); return
    if p<RISE:
        if p<KNEEL+.1: ground(S,KX+20,Y+2,270,22,.55); fd(S,t,KX+8,dict(root=(KT,0,0),torso=-40,head=22,armL=52,foreLo=8,armR=-6,foreR=-40,crest=-26,earL=20,earR=-16),'kneel',T=2,plant=True,arm='openL',flip=False,face='shock',mface='shock'); return      # one hand still on the ground
        A=beats(t,[dict(t=KNEEL,pose=dict(root=(KT,0,0),torso=0,head=-6,armL=16,foreLo=8,armR=-20,foreR=-20),face='shock',mface='shock'),
            dict(t=SEE,pose=dict(root=(KT,0,0),torso=-34,head=4,armL=66,foreLo=14,armR=-22,foreR=-22),face='happy',mface='happy',swap={'eyes':'downleft'},mv=2,ant=False),
            dict(t=TOUCH,pose=dict(root=(KT,0,0),torso=-68,head=27,armL=96,foreLo=15,armR=-24,foreR=-22),face='happy',mface='happy',swap={'eyes':'downleft'},mv=1),
            dict(t=TURN,pose=dict(root=(KT,0,0),torso=-67,head=26,armL=99,foreLo=16,armR=-24,foreR=-22),face='happy',mface='happy',swap={'eyes':'downleft'},mv=1),
            dict(t=UPR,pose=dict(root=(KT,0,0),torso=-46,head=6,armL=88,foreLo=12,armR=-25,foreR=-25),face='happy',mface='happy',swap={'eyes':'downleft'},mv=3,ant=False),
            dict(t=WORK,pose=dict(root=(KT,0,0),torso=8,head=-13,armL=58,foreLo=30,armR=-26,foreR=-24,crest=14),face='delight',mface='happy',swap=UP_,mv=1,ant=False)],soft=.4)
        ground(S,KX+6,Y+1,250,20,.55); fd(S,t,KX,A['pose'],'kneel',T=6,plant=True,arm='openL',flip=False,face=A['face'],swap=A['swap'],mface=A['mface']); return
    if p<TADA:                                             # up; he stands and looks at them; knees; one long leap; down
        f=dict(arm='openL',flip=False,face='delight',mface='happy',swap=UP_)
        if p<CROU: n=min(2,int(round((p-RISE)*8))//2); X=KX-(20,64,84)[n]; ground(S,X,Y+3,(200,165,165)[n],20,.5); fd(S,t,X,(dict(root=(-3,0,0),torso=-12,head=6,armL=34,foreLo=16,armR=-36,foreR=-26),dict(root=(1,0,0),torso=2,head=-6,legL=6,legR=-9,armL=30,foreLo=20,armR=-20,foreR=-16),dict(root=(-2,0,0),torso=-2,head=-4,legL=6,legR=-9,armL=26,foreLo=20,armR=-20,foreR=-16))[n],('crouch','stand','stand')[n],T=(4,7,7)[n],plant=True,**f); return
        if p<LEAP: ground(S,KX-88,Y+2,190,18,.5); fd(S,t,KX-88,dict(torso=-14,head=6,armL=-30,foreLo=-14,armR=-52,foreR=-20,crest=-20),'crouch',T=26,**f); return
        if p<DOWN:
            m=int(round((p-LEAP)*8)); X=(3880,3804,3728,3654)[m]; l=(72,134,128,62)[m]; r=(-11,-6,-1,6)[m]; ground(S,X,Y+2,150,18,.22)
            fd(S,t,X,dict(root=(r,0,0),torso=-6,head=-3,legL=(54,58,56,40)[m],shinL=(-50,-42,-30,-18)[m],legR=(-40,-44,-42,-28)[m],shinR=(-30,-34,-32,-24)[m],armL=(92,104,102,92)[m],foreLo=20,armR=-140,foreR=-20,crest=(18,28,18,-10)[m],earL=26,earR=-26),'stand',T=(-26,-21,-18,-16)[m],grip=320,lift=l,**f); return
        ground(S,TX,Y+2,200,18,.5); fd(S,t,TX+4,dict(torso=-14,head=6,armL=66,foreLo=20,armR=-126,foreR=-20,crest=-24),'crouch',T=-20,grip=320,**f); return
    if p<CLOSE:                                            # there! It stands; only the bells swing out
        ground(S,TX,Y+2,210,20,.5); e=math.exp(-(p-TADA)*4); q=trickpose(1+.10*(p<TADA+.1)); q['crest']=22*e; fd(S,t,TX,q,'stand',T=-18,grip=300,arm='openL',flip=False,face='delight',swap=UP_,mface='happy'); return
    u=ramp(t,CAMOUT,Z.OUT2); an=[Z.ANCH[i]+(Z.ANC2[i]-Z.ANCH[i])*u for i in(0,1)]; near=lambda x,y:(x+an[0],y+an[1])      # he stands nearer to us than all the rest while the camera is with him; near() keeps his place on the screen the same when that begins and ends
    if p<BACK:
        X,YY=near(TX,Y); A=beats(t,[dict(t=CLOSE,pose=trickpose(),face='delight',mface='happy',swap=UP_,T=-18,grip=300),dict(t=CLOSE+.125,pose=dict(trickpose(),armL=44,foreLo=6,head=-7),face='delight',mface='happy',swap=UP_,T=-18,grip=300,mv=3,ant=False),dict(t=FALL,pose=HURT,face='sad',mface='calm',swap={'eyes':'left','m_mouth':'flat','m_eyes':'fwd','m_brows':'calm'},T=4,grip=40,mv=3,ant=False)],soft=.3); q=A['pose']; sw=dict(A['swap']); mf=A['mface']
        if p>=TURNM:                                       # one slow turn of the head, down and round to her; and she looks back at him
            m=int(round((p-TURNM)*8)); q['head']=((-13,0,0,1,1),(-12,0,0,.86,1),(-4,0,0,.62,1),(8,0,0,-.62,1),(13,0,0,-.88,1),(16,0,0,-1,1))[min(m,5)]; sw={**sw,'eyes':'left' if m<3 else 'downleft'}; q['earL']=Z.TM if m>=3 else Z.TL; q['m_head']=(0,0,-3,-8,-12,-13)[min(m,5)]
            if m>=5: mf='sad'; sw={'eyes':'downleft','m_eyes':'left'}
        wd=1.
        if p>=OUT:                                         # he lets his head hang and the Marotte sink, and turns his back to us: narrow, edge on, and round
            m=int(round((p-OUT)*8)); v=min(1.,(m+1)/2.); q['head']=(16+8*v,0,6*v,-1,1); q['torso']=5+4*v; q['armR']=-36+16*v; q['foreR']=-76+36*v; q['crest']=-30-6*v; wd=.66 if m>=1 else 1.
        ground(S,X,YY+2,190*wd**.5,20,.5,z=ZF); fd(S,t,X,q,'stand',T=A['T'],grip=A['grip'],Y=YY,arm='openL',flip=False,z=ZF,sx=wd,face=A['face'],swap=sw,mface=mf); return
    # his back, bowed towards the wood. Half a second he stands so; then slow steps away from us, up over the grass behind the snail, the stick dragging after him; smaller and darker, in behind the first trunk
    v=max(0.,p-GO); d=PACE*v; x=TX+d
    if x>4090: return                                      # hidden behind the first trunk, the stick too
    far=smooth(min(1.,d/150.)); y=398-96*far; H=Z.FH*(1-.08*far); j=min(2,int(round((p-BACK)*8))); wd=(.70,1.,1.)[j]; bow=(.25,.65,1.)[j]      # upright while he comes round, then the head and the back sink
    q=add(walk(v,.62,.62,3) if v>0 else dict(legL=5,legR=-6),dict(root=(-5*bow,0,0),torso=-13*bow+1.5*sin(v*7.8),head=-21*bow,earL=-10,earR=8)); al=q.get('armL',0); q['armL']=(al if not isinstance(al,tuple) else al[0])*.35; q['armR']=12; q['foreR']=-6; q['crest']=(16,0,0,-1,1)
    # he walks into the shade of the wood: it lies on the grass, and then on him, all of him
    S.points([[4040,338],[3990,330],[3960,342]],[[470,150],[300,90],[760,170]],[(.03,.07,.05,.60),(.03,.07,.05,.42),(.05,.10,.07,.50*ramp(p,BACK,BACK+1.))]); li=1-.50*ramp(x,3760,4070); kw=dict(F=S.foolb,H=H,T=-30+25*ramp(x,3950,4050),plant=True,face='sad',mface='sad',tint=(li,li**.80,li**.74),sat=.8+.2*li,sx=wd)
    if t<Z.OUT2: X,YY=near(x,y); ground(S,X,YY+2,176*wd,18,.5,z=ZF); fd(S,t,X,q,'stand',Y=YY,z=ZF,**kw)
    else:
        ground(S,x,y+2,190*H/Z.FH,20,.62); _,M=fd(S,t,x,q,'stand',Y=y,**kw)
        for n in('shinL','shinR'):                          # under each sole its own shadow, darker the nearer the sole is to the grass
            h=M[n]@S.hullb[n]; j=int(h[1].argmax()); up=max(0.,y+5-float(h[1][j])); S.points([[float(h[0][j]),y+6]],[[62,13]],(.03,.05,.02,.55*max(0.,1-up/30)))
    blades(S,[(3700+27*i,306+(i*7%5)*2.) for i in range(16)],ramp(d,90.,150.))
def blades(S,L,o=1.):
    """a few blades of grass before the soles: the foot stands IN the meadow"""
    if o<=0: return
    for i,(x,y) in enumerate(L): S.sprite(P2+f'tuft{i%3}.png',x+(i*37%11)-5,y+(i*5%4),scale=.15+.045*(i*3%4)/3,flip=bool(i*5%3),anchor=(.5,1),tint=(.94,1.,.68),opacity=.92*o)
PACE=180.                                                # ground covered per second on the way out
# ---- the people he does it for ----
def book_arms(dy,q):
    """the open book at height dy (0 = before his face) and size q; both forearms turn at the elbow until the hands hold its lower corners (bake_r10.py)"""
    po=dict(openbook=(0,0,dy,q,q))
    for n,ex,ey,s in(('lowL',64,385,-1),('lowR',640,410,1)):
        vx,vy=396+s*204*q-ex,84+dy+128*q-ey; hx,hy=s*171*1.16,62*1.16; k=max(.86,min(1.12,math.hypot(vx,vy)/math.hypot(hx,hy))); po[n]=((math.degrees(math.atan2(vy,vx)-math.atan2(hy,hx))+180)%360-180,0,0,k,k)
    return po
POETX=3252                                              # he has walked over from his tree, reading, and stands between the builders and the Fool
def village(S,t):
    """everybody is where we left him: the lad's plank, the man in red with his spade, the pig in its cap. The poet comes up with his nose in the book while the camera looks round (his last steps end when it stands).
    The Fool lands. The poet lifts his eyes from the page and looks at him, held; then up goes the book, in five poses, before his face, and there it stays. The others do not look up and do not stop: that is the snub."""
    p=step(t)
    if p<WORK-.5 or S.cam[0]<2900: return
    dk=ramp(t,CLOSE,CLOSE+.8)*(1-.6*ramp(t,CAMOUT,CAMSTILL)); FX=dict(SH,tint=(1-.07*dk,1-.07*dk,1-.04*dk),sat=1-.12*dk)
    w=min(p,FALL-.25)+max(0.,p-BACK); y=Z.RY; folk(S)
    # the lad waits with his plank: its end comes into the picture at the left, where we left it
    if p<CLOSE+.5 or p>=CAMOUT: x=2566; ground(S,x,Z.BY,178,20); S.b2.draw(x,Z.BY,Z.BH,t=t,pose=dict(torso=2+sin(w*1.8),beam=-9+1.2*sin(w*1.8),head=2),swap=dict(head='calm'),seed=7,**FX)
    # the man in red, in his old place
    a,b,c=dig(w,.5) if p<FALL-.25 or p>=BACK else (3,0,2); RX,RY=Z.RX,Z.RY
    ground(S,RX,RY,190,20); ground(S,RX+100,RY+30,110,14,.5); S.b1.draw(RX,RY,855*.5,t=t,pose=dict(torso=a+4,shovel=b,head=c+6),swap=dict(head='work',torso='two'),hide=('cap',),seed=6,**FX); earth(S,p,[k+1. for k in range(17,31) if k+1.<FALL-.4 or k>=BACK],RX+96,RY+26,1.)
    # the poet
    v=min(0.,p-PAN2-.5); x=POETX+150*v; y=RY+4; m=int(round((p-BOOK)*8)); g=int(round((p-GLANCE)*8)); st=1.2*sin(min(p,FALL-.25)*1.7)
    po=add(dict(walk(-v,1.05,.6,3),armL=0,armR=0),dict(torso=2,armL=-6,head=9)) if v<0 else dict(torso=1.5,armL=-6,head=9+st,legL=3,legR=-3); f='calm'
    if g>=0: po.update(head=(0,-13,-15)[min(g,2)],torso=(-2,-6,-5)[min(g,2)],foreR=(4,9,12)[min(g,2)]); f='up'      # the book sinks a little, the eyes come up: there stands the Fool
    if m>=0:
        q=(.80,.88,.95,.95,1.,1.)[min(m,5)]; dy=(225,180,128,128,-14,0)[min(m,5)]+(5*sin(w*1.3) if p<FALL-.25 or p>=BACK else 0); po.update(head=((-10,0,0),(-9,0,0),(-7,0,0),(-7,0,0),(-16,20,-20),(-16,20,-14))[min(m,5)],torso=(-2,-2,-1,-1,1,2)[min(m,5)],**book_arms(dy,q))      # his own red book, open, in both hands: from the breast over the mouth to the eyes, and shut the world out
    ground(S,x,y+2,176,20); S.poet.draw(x,y,428,t=t,pose=po,swap=dict(head=f,torso='book' if m>=2 else 'cape'),seed=4,show=('openbook',) if m>=0 else (),**FX)
    h=104; s=h/245; x=3112; yy=RY+46; ground(S,x+4,yy-5,150,20,.5); ro=(0,3,5,3,0,-1,0,0)[int(round(w*8)+3)%8]; c_,s_=math.cos(math.radians(ro)),sin(math.radians(ro)); S.sprite(C+'v2/pig.png',x,yy,h=h,anchor=(.5,1),rot=ro,**FX); S.sprite(RF+'cap_v3.png',x+.30*280*s*c_+.8*h*s_,yy-.80*h*c_+.30*280*s*s_,scale=.42,rot=ro-4,shadow=.3,shadow_blur=5,shadow_off=(3,4))
# ---- version 3: they BUILD ----
# All times here in story time (film - 1). In this file, not in zonec.py: scenes 6, 7 and 18 load that one.
RF='assets/cut/s02/roof/'; HAMMER=[7.625,8.,9.375]     # the mallet falls on the rafter (never on the pose of the plank, the cap or the pig)
RUNG=[7.5,8.,8.5,9.,9.625,10.125]                               # the boy sets a foot on the next rung
OFFER=10.625; HOLDS=10.875; SWING=11.125; LAID=11.25; SPREAD=11.375; SECOND=17.      # he lifts the bundle up to him / both have it, held / over / it lies on the rafters / opened out: the first thatch is on the house / later, while we are with the snail, a second row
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
def hits(p): q=16.; return [q+k*1.5+d for k in range(12) for d in(0,.5)]      # in the second half two blows, a rest, two blows
def roof(S,t):
    """the thatcher on the wall plate, the boy on the ladder; both are at it from the first picture of the house to the last"""
    p=step(t)
    if p<LEGS-.75 or abs(3150-S.cam[0])>1000: return
    folk(S); x0,y0=3052,318; n=-1 if p<SPREAD else 0 if p<SECOND else 2; dk=ramp(t,CLOSE,CLOSE+.8)*(1-.6*ramp(t,CAMOUT,CAMSTILL))      # (dk: the light leaves them while we are with him, as in village())
    if n>=0: S.sprite(RF+f'thatch{n}.png',x0,y0+8*.8,scale=.80,anchor=(.5,1),sat=.92-.12*dk,tint=(1-.07*dk,)*3,shadow=.30,shadow_blur=5,shadow_off=(3,4))
    S.sprite(RF+'timber_v3.png',x0+250,y0+26,scale=.62,anchor=(.5,1))      # the same pile, drawn with a brush (over the one of zonec.house)
    F=dict(SH,shadow_blur=7,shadow_off=(4,6),tint=(1-.12*dk,1-.12*dk,1-.08*dk),sat=1-.20*dk); L_={k:F[k] for k in('tint','sat')}; B=RF+'bundle.png'; bx=None
    # the boy
    k=sum(1 for q in RUNG if p>=q); late=p>=WORK-1; i0=2 if late else 0
    if late: k=3                                            # a rung lower: the mallet passes over his head
    q=min((int(round((p-r)*8)) for r in RUNG),key=abs); hip=rung(i0+k-1)+44*.62+137*BOYH/178.; fl,fr=[rung(i0+k-(1 if (k%2)==s else 0)) for s in(0,1)]
    if not late and q==-1 and k<len(RUNG): up=44*.55; (fl,fr)=(fl+up+(44-up)*.0,fr) if k%2==1 else (fl,fr+up); hip+=6      # a foot in the air
    if not late and q==0: hip-=16
    s=BOYH/746.; L=(hip-fl-0)/(255*s); R=(hip-fr-0)/(300*s); lift=0. if p<OFFER else (.5,1.,1.)[min(2,int(round((p-OFFER)*8)))] if p<SWING else 0.
    if late: lift=.16*(int(round(p*8))%26 in(3,4)) if p<FALL-.4 or p>=BACK else 0.      # now and then he shifts the load on his shoulder
    has=p<SWING or late; nod=1.5*sin(p*2.1); X,Y=lad_at(hip-(715-440)*s)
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
        a,mm,hd=malletpose(p,HAMMER if p<OFFER else hits(p),late); po=dict(trunk=8 if a>0 else 4,work=a,mallet=mm,head=hd+1.2*sin(p*1.7),hold=-4); hide=()
        if FALL-.25<=p<BACK: po=dict(trunk=6,work=-8,mallet=-8,head=4,hold=-4)      # while his face falls there is no other movement in the picture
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
# six sparrows sit on the ridge; the bundle lands, up they go, and fly ahead of the camera along the empty path into the wood. The last one comes down on the path, pecks, and makes room when HE comes
SIT=[(3118,-273),(3146,-272),(3206,-269),(3240,-268),(3304,-266),(3326,-265)]; UPS=[.125,0.,.25,.125,.375,.25]; GONE=12.75
LANE=[(0,0),(170,-135),(50,-150),(120,-70),(-40,-95),(20,-30)]      # each has its own piece of sky
def sparrows(S,t):
    p=step(t)
    if not LEGS-.75<=p<14.: return
    for i,(x,y) in enumerate(SIT):
        t0=LAID+.125+UPS[i]; k=.34*(1.08,.94,1.,.9,1.04,1.)[i]; u=p-t0; n=int(round(p*8)); fl=(i in(1,4))
        if u<0:
            c=(n*7+i*13)%29; po='peck' if c in(3,4,5) else 'sit'; hop=5 if c in(11,) else 0; f=fl!=((n//11+i)%3==0); S.sprite(RF+f'sparrow_{po}_v3.png',x+(4 if c>10 else 0),y-72*k*.5+4-hop,scale=k,flip=f,shadow=.25,shadow_blur=3,shadow_off=(2,2)); continue
        W=[(0,x,y),(.16,x+40+8*i,y-34-10*(i%3)),(.50,3410+LANE[i][0]*.6,-150+(LANE[i][1]+130)*.7),(.90,3740+LANE[i][0],LANE[i][1]),(1.35,4130+LANE[i][0]*1.2,LANE[i][1]+45),(1.6,4400+LANE[i][0]*1.2,LANE[i][1]+20)]      # against the open sky, clear of the farmhouse
        if i==0: W=[(0,x,y),(.16,x+44,y-30),(.42,3450,120),(.68,3740,310),(.875,3872,372),(9,3872,372)]
        X,Y=[keys(u,[(a,q[j]) for a,*q in W],ease=lambda v:v) for j in(0,1)]; X2,Y2=[keys(u+.06,[(a,q[j]) for a,*q in W],ease=lambda v:v) for j in(0,1)]; wing=('up','mid','down','mid')[(n+i)%4] if (n+2*i)%9<7 else 'fold'
        if i==0 and u>=.875:
            v=p-GONE
            if v<0: q=(n%7); S.points([[X,386]],[[34,8]],(.06,.04,.04,.4)); S.sprite(RF+('sparrow_peck_v3.png' if q in(1,2,4) else 'sparrow_sit_v3.png'),X+(10 if q>4 else 0),Y-(6 if q==5 else 0),scale=.52,flip=q>4,shadow=.3,shadow_blur=3,shadow_off=(2,3)); continue
            X,Y=X+980*v,Y-30-560*v+260*v*v; X2,Y2=X+42,Y-22; k=.52; wing=('up','down')[n%2]
        elif X>4400: continue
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
    Z.house(S,t); roof(S,t); sparrows(S,t); wood(S,t)
def actors(S,t):
    if S.cam[0]<1200: return
    Z.tufts(S); p=step(t)
    if under(p): dog(S,t)                                   # between the plank man's legs: behind the near one
    builders(S,t); village(S,t)
    blades(S,[(x,y) for x0,y in((Z.RX,381),(POETX,386)) for x in(x0-64,x0-40,x0+34,x0+60)])
    if HIT<=p<FALL and S.cam[0]>2900: cover(S)
    if FLAT<=p<CROU: snail(S,t); fool(S,t)                  # his hand is on it
    else:
        if p<HIT and S.cam[0]>2900: snail(S,t); cover(S); fool(S,t)
        else: fool(S,t); snail(S,t)                         # it is nearer to us than his feet
def front(S,t,run):
    p=step(t)
    if not under(p): dog(S,run)
    if p>=BACK and S.cam[0]>3000: S.sprite(P2+'wood_trunk.png',WX,Z.WY,scale=Z.WK,anchor=(0,1240/1290.),shadow=.40,shadow_blur=18,shadow_off=(-10,5),**shade(t))      # the first trunk stands before him
    if S.cam[0]>2900: Z.seam(S)
def shade(t):
    """how the old wood looks from the sunny meadow: greyer, softer, no black varnish; the picture of scene 3 comes back while the camera goes in"""
    k=1-ramp(t+1.,30.5,31.5); return dict(flat=.26*k,flatcol=(.45,.42,.26),sat=1-.42*k,contrast=1-.16*k)
def wood(S,t):
    if S.film<9.5 or S.cam[0]<3000 or (Z.WX-S.cam[0])*S.cam[3]*1600/max(60.,1600-S.cam[2])>1000: return
    S.points([[Z.WX+40,Z.WY+4],[Z.WX+330,Z.WY+10]],[[520,64],[900,84]],[(.03,.05,.05,.50),(.02,.05,.05,.62)]); S.sprite(P2+'closing4.png',Z.WX,Z.WY,scale=Z.WK,anchor=(0,1240/1290.),shadow=.45,shadow_blur=30,shadow_off=(-16,6),**shade(t))
def closing(S,t):
    """the old trunk of the hand-over, in its old place"""
    if t<DUR-.32: return
    cx,cy,_,zm=S.cam[:4]; S.sprite(P2+'closing4.png',(WX-cx)*zm,(Z.WY-cy)*zm,scale=Z.WK*zm,anchor=(0,1240/1290.),screen=True,opacity=ramp(t,DUR-.32,DUR-.22))
