"""s29 THE SUN AS A CORK (version 3, new). 5.0 s, one gag: sun plugged into the hole, relief, cheeks swell, POP.
  A 0 to 4.17   near, one picture: the hole at the left pours devils over the land, the sun hangs on its nail in a painted storm sky, he stands at the right and tears the Compass out of the stone (.125), shuts it on the sun (.75),
                swings it down (1.25 to 1.75) and plugs the hole: dark, quiet, everybody stands still. He wipes his brow. The sky goes red, the sun swells its cheeks (3.25, 3.5, 3.625), POP 3.875
  B 4.17 to 5   behind the sun, which flies past the lens, the hole of s30 stands wide open and hell comes out of it. The last picture is flight.draw at 0 (scenes/s30/flight; a copy in flight0/)"""
import sys,os,math; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'flight0'))
from kit import *
from kit.flow import *
from kit import flow as FL, gags, chaosfool as CF, tear as TR
import numpy as np, skia
import tune, flight
DUR=5.; P_='assets/plates/s29/'; C_='assets/cut/s29/'; sin,cos,pi=math.sin,math.cos,math.pi
GRAB,PLUG,HAPPY,EVEN,UHOH,SWELL,FEAR,POP,CUT=.75,1.75,1.875,2.625,2.75,3.,3.25,3.875,4.125
TX,TY,TR_=-470.,30.,212.      # the hole
SX,SY,SR=0.,-292.,208.        # the sun on its nail, as big as the hole
HX,HY,HH=618.,1290.,1700.     # him
KH=HH/372.
# who comes: whole creatures with a head one finds at once (list of s26), from everywhere; a crew for each arm so that nobody has a twin near him
WHO='''in_archer hs_yellow_sitter sk_walker kk_frog_lamp div_spotted feather_bird beast_blue jp_ibaraki_flying cn_jar_face griet kk_black_hare sword_fish strap_head tr_jinn_mauve
 moth_lady fish_fly kk_drum_fish in_green_asura helmet_red fish_bat mouse_moth cn_guard_snake barrel_rider lute_walker kk_hat_frog pink_crawler fish_flying kk_flag_goblin div_orange_skirt div_akvan_bed
 cock_runner sk_leaf_dancer moon_bird kk_ringstaff_bird flute_elder rk_headache fish_mouths flame_bowl beast_red kk_lute bird_goose adze_black frog_belly in_pink_asura rk_red_seated claw_black kk_mallet
 vigne_wing cn_leaner sq_saw_right mirror_fan helmet_acrobat hs_grey_dog kk_broom_archer kk_ear_dog helmet_beetle hs_beak_warder div_headstand white_runner fish_dancer kk_rake_lifter tr_jinn_green
 hs_orange_sifter kasa_walker nose_plank mason_hat knife_hat_crawler nest_owl spiny_crawler fish_yellow lizard_helm sk_lute hood_knife kk_tub_fanner hat_devil lizard_fall vigne_hook gong_fish hood_grin
 dog_crawler snail toad cn_table_head div_white_lifter red_ape trumpet_knight'''.split()
EXTRA='''ball_tumbler horn_hunter frog_cross hood_drinker tortoise_walker jug_horse kk_cloth_maple face_handstand magpie_fall back_walker kasa_oneleg_open jug_man helm_beak official_funnel spoon_bundle crab_riders fish_riders knife_belly
 round_bird kk_red_blob rope_beast white_pilgrim cloth_dragger witch_goat harp_skull tub_head imp_fork donkey_page red_climber flask_crane gryllos_cup barrel_devils mirror_kisser hat_bird spoon_bird armour_hounds jug_bird owl_small rat_nurse shield_knight pot_man'''.split()
def setup(S):
    tune.on(); flight.setup(S); S.C=[cast(S,names=WHO[i::4]) for i in range(4)]; S.X=[cast(S,names=EXTRA[i::2]) for i in range(2)]; S.wild=cast(S,names=WHO+EXTRA); S.small=cast(S,names=WHO,size='far'); S.big_=cast(S,names=WHO+EXTRA,sharp=1100)
    gags.setup(S,'washing sun'); [S.tex(C_+f'sun_{n}.png') for n in('shock','stuck','uhoh','c1','c2','c3','pop')]
# ------------------------------------------------ light of the day
def red(t): return smooth(clamp((step(t)-EVEN)/.75))
def quiet(t): return smooth(clamp((step(t)-1.25)/.5))
def glow(t): return keys(t,[(0,1.),(1.5,1.),(PLUG+.06,.03),(POP-.02,.03),(POP+.04,1.)])
def lerp3(a,b,u): return tuple(lerp(x,y,u) for x,y in zip(a,b))
def mood(t):
    """what the light of the hour does to everything that is painted"""
    q,r=quiet(t),red(t); return lerp3(lerp3((1.,1.,1.),(.72,.76,.86),q),(1.30,.56,.40),r)
def crowdlight(t):
    q,r=quiet(t),red(t); L=night(amb=lerp3(lerp3((.42,.38,.46),(.36,.38,.46),q),(.50,.20,.16),r),key=lerp3(lerp3((1.5,1.34,1.26),(.62,.62,.70),q),(1.35,.55,.30),r),key2=(0,0,0),unify=.05,sat=1.08,tone=(1.,.98,.97),rim=lerp3(lerp3((3.2,2.6,3.2),(.8,.8,.9),q),(2.4,.8,.3),r),fog=lerp3((.36,.40,.42),(.50,.14,.08),r),at=(TX,TY),con=1.08)
    L['hz']=(20,130,.55); L['nr']=(190,520,.72); return L
# ------------------------------------------------ the sun
def face(t):
    p=step(t); return pick(p,[(0,'up'),(GRAB-.125,'shock'),(2.0,'stuck'),(UHOH,'uhoh'),(SWELL,'c1'),(3.25,'c2'),(3.5,'c3'),(POP,'pop')])
def sun(S,x,y,r,t,rays=1.,sx=1.,sy=1.,rot=0.,**k):
    f=face(t); m=k.pop('tint',(1,1,1))
    if rays>0: S.sprite('assets/cut/s05/sun2_rays.png',x,y,scale=r/660*rays,rot=11.25*(int(step(t)*4)%2),tint=m,shadow=.3,shadow_blur=8,shadow_off=(4,7),emit=.12)
    im='assets/cut/s05/sun2_awake.png' if f=='up' else C_+f'sun_{f}.png'; S.sprite(im,x,y,w=2*r*(1. if f=='up' else 1.25),sx=sx,sy=sy,rot=rot,tint=m,edge=.85,emit=.16,**{**dict(shadow=.4,shadow_blur=14,shadow_off=(8,13)),**k})
# ------------------------------------------------ the Compass: hinge, direction (0 = up, clockwise), how far open
def _dir(h,s): return math.degrees(math.atan2(s[0]-h[0],h[1]-s[1]))
H1,H2=(232.,470.),(318.,212.)      # the hinge when the sun is on its nail; when it is in the hole
D1,D2=_dir(H1,(SX,SY)),_dir(H2,(TX,TY)); L1,L2=math.hypot(SX-H1[0],SY-H1[1]),math.hypot(TX-H2[0],TY-H2[1])
def way(t):
    """pose by pose: hinge, direction, open (0..1), where the sun is, its state"""
    n=int(round(step(t)*8)); OP=lambda L:(2*math.degrees(math.asin(min(.9,SR*.985/L)))-6)/58
    if n<=1: return [(172.,120.),(180.,106.)][max(n,0)],[-178.,-173.][max(n,0)],.06,(SX,SY),'up'                    # stuck in the stone of his tower; he heaves
    if n<6:
        h,d,o=[((262.,10.),-160.,.05),((330.,150.),-112.,.22),((292.,360.),-58.,.58),((238.,462.),D1-7,OP(L1)+.22)][n-2]; return h,d,o,(SX,SY),'up'
    if n<9: return H1,D1,OP(L1),(SX,SY),'held'
    if n<14:
        u=(0.,.10,.34,.70,1.02)[n-9] if n>9 else 0.; u=(-.05,.14,.45,.80,1.03)[n-9]; h=(lerp(H1[0],H2[0],u),lerp(H1[1],H2[1],u)); d,L=lerp(D1,D2,u),lerp(L1,L2,u); a=math.radians(d); return h,d,OP(L),(h[0]+L*sin(a),h[1]-L*cos(a)),'held'
    return H2,D2,OP(L2),(TX,TY),'in'
def armsq(h,d): return dict(hinge=((h[0]-HX)/KH,(h[1]-HY)/KH),dir=d)
PHEW=dict(pose='STAND',lean=6,head=-9,hy=10,hx=6,hL=(-34,-322),eL=-1.,LH='back',zL=1.75,aL=58,hR=(78,-150),RH='fist',zR=1.4,fw=.12,c1=14,crest=-12)      # he wipes his brow
GRIP=dict(pose='SHEARS',lean=4,head=2,eL=1.,eR=1.,grip=.20)
def him(S,t):
    p=step(t); h,d,o,_,_=way(t); m=mood(t); tn=lerp3(tuple(.30+.70*v for v in m),(1.02,.80,.80),red(t)); f=[(0,'concentrate'),(HAPPY,'happy'),(FEAR,'shock')]; k=dict(tint=tn,wind=.35)
    if p<HAPPY-1e-6: return CF.fool(S,HX,HY,HH,t,{**GRIP,'lean':pick(p,[(0,-4),(.125,-9),(.25,14),(.375,8),(.5,0),(.625,-4),(1.25,-1),(1.5,-6),(1.75,-10)])},f,q=armsq(h,d),shears=o,look='down' if p<.25 else 'up' if p<1.25 else 'left',**k)
    if p<FEAR: return CF.fool(S,HX,HY,HH,t,[(0,PHEW),(HAPPY,PHEW)],f,comp='R',**k)
    return CF.fool(S,HX,HY,HH,t,[(0,PHEW),(FEAR,'HEAD',2)],f,look='left',**k)
# ------------------------------------------------ what is near: his tower, the one who rides on the Compass
def parapet(S,t,m):
    """the broken edge of his tower. The Compass stuck in it (s26): gold strokes round the points, stones fly when it comes out"""
    p=step(t); S.sprite('assets/cut/s10/tower_front.png',4,6,w=1250,anchor=(0,0),tint=tuple(v*k for v,k in zip(m,(.86,.76,.76))),contrast=1.08,shadow=.5,shadow_off=(-8,8),shadow_blur=16)
    n=int(round(p*8)); C=(166.,352.)
    if n<4:
        def fn(c):
            r=np.random.RandomState(n+3); k=(.5,.55,.65,.7)[n]; P=lambda c_,w:skia.Paint(AntiAlias=True,Color=skia.Color(*c_),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap)
            for i in range(11):
                a=math.radians(-160+i*32+r.uniform(-8,8)); q=skia.Path(); x,y=30*cos(a),16*sin(a); q.moveTo(x,y)
                for j in range(3): x+=k*r.uniform(16,34)*cos(a+r.uniform(-.5,.5)); y+=k*r.uniform(9,20)*sin(a+r.uniform(-.5,.5)); q.lineTo(x,y)
                c.drawPath(q,P((40,14,10),7)); c.drawPath(q,P((255,212,96),3))
        S.draw2d(fn,key=f'crack{n}',w=700,h=500,x=C[0],y=C[1],emit=.6)
    if 2<=n<7:
        for i in range(12):
            u=(p-.25)+.06; a=math.radians(-150+i*11); v=700+500*rnd('st',i); x,y=C[0]+v*cos(a)*u,C[1]+v*sin(a)*u*1.2+1500*u*u
            S.sprite('assets/cut/s10/tower_front.png',x,y,w=26+46*rnd('sw',i),crop=(.10+.06*(i%5),.52+.05*(i%4),.17+.06*(i%5),.57+.05*(i%4)),rot=p*400*(1 if i%2 else -1)+i*50,tint=m,shadow=.4)
def washday(S,t,m):
    """S1: a devil hangs out washing on the roof between the two broken towers; the sun goes, he feels the sheet, he takes it down"""
    if t<.375: return
    p=step(t); st='hang' if p<1.5 else 'feel' if p<2.625 else 'take'; k=tuple(v*1.05 for v in m); gags.washing(S,(282,322),(478,372),104,t,'shirt sheet imp',tint=k); gags.washerman(S,318,474,124,t,st,flip=True,tint=k)
def rider(S,t,L):
    """one hangs on to the leg of the Compass, climbs it, goes with it all the way, and drops when it is over"""
    p=step(t); F=L(); F['nr']=(1e4,2e4,0.)
    if .375<=p<HAPPY:
        h,d,o,_,_=way(t); a=math.radians(d+(6+58*o)/2); q=pick(p,[(0,300.),(.625,430.),(.75,600.)]); x,y=h[0]+q*sin(a),h[1]-q*cos(a); one(S,t,'hs_grey_dog',x+74*cos(a),y+74*sin(a),190,rot=math.degrees(a)+(8 if int(p*8)%2 else -4),face=-1,gait='still',anchor='mid',light=F)
    elif HAPPY<=p<2.75: u=max(0.,p-2.); one(S,t,'hs_grey_dog',-60+40*u,-150+1800*u*u,190,rot=-20+240*u,face=-1,gait='fall' if u else 'still',anchor='mid',light=F)
# ------------------------------------------------ A
ARMS=[(((TX,TY,40,40),(TX+20,TY-150,80,110),(-460,-330,110,170),(-440,-560,140,250),(-300,-900,200,360)),6),
      (((TX,TY,40,40),(-640,-120,80,110),(-860,-250,120,190),(-1240,-340,160,330)),9),
      (((TX,TY,40,40),(-590,170,80,120),(-800,330,140,230),(-1250,480,200,420)),9),
      (((TX,TY,40,40),(-330,120,80,110),(-120,200,100,160),(180,170,120,200),(620,40,180,270),(1240,-250,240,400)),7),
      (((TX,TY,40,40),(-430,190,80,120),(-300,330,140,220),(40,450,200,350),(560,560,260,520),(1300,560,300,640)),7),
      (((TX,TY,40,40),(-560,-160,70,100),(-690,-330,110,170),(-760,-620,150,260)),7)]
def hush(t):
    """0 to 1 s: the crowd round the sun and the Compass stands in shadow, so that one sees him take the sun"""
    return 1-smooth(clamp((step(t)-1.)/.5))
def pour(S,t,L,only=None):
    """the current: out of the hole, over the land and past us. When the sun is in they stop in the air, look, and drop out of the picture, one arm after the other"""
    c=S.cam[:]
    for i,(w,r) in enumerate(ARMS):
        if only and i not in only: continue
        f=max(0.,step(t)-2.125-.125*((i*3)%5)); dy=.5*3600*f*f
        if dy>1300: continue
        S.cam[1]=c[1]-dy; stream(S,t+1.2,(S.C+S.X)[i],w,rate=r,seed=i+3,air=True,light=L,shadow=.6,edge=.15,speed=3.0,clock=[(0,1),(PLUG+1.2,1),(PLUG+1.21,0)],tint=lerp3((1,1,1),{0:(.60,.62,.74),3:(.44,.46,.60),4:(.42,.44,.58)}.get(i,(.92,.92,.95)),hush(t)))
    S.cam[1]=c[1]
def world(S,t):
    p=step(t); m=mood(t); r=red(t); q=quiet(t); L=crowdlight(t)
    S.sprite(P_+'sky.jpg',150,-690,w=2560,anchor=(.5,0),tint=lerp3(lerp3((1.52,1.66,1.86),(.98,1.08,1.28),q),(1.75,.42,.26),r),contrast=1.12)
    if r>0: S.shader('uniform float k; vec4 image(vec2 p){ float a=smoothstep(.95,-.45,p.y+.18*fbm(p*2.)); return vec4(vec3(.86,.25,.04)*a*k*.8,a*k*.72); }',dict(k=r))
    if p>=GRAB+.5: S.sprite('assets/cut/gags/sun/patch.png',SX,SY,h=2*SR*.90,sat=.75,opacity=1-.35*r,tint=lerp3(lerp3((1.05,1.1,1.1),(.8,.88,.95),q),(1.15,.34,.30),r)); S.sprite('assets/cut/gags/sun/nail.png',SX,SY-SR*.62,h=78,anchor=(.4,.4),tint=m)
    far(S,t,S.small,('swarm',260,-60,900,240),n=90,h=(16,40),z=1200,light=L,opacity=.85 if p<PLUG else .85*max(0,1-(p-PLUG)*1.2))
    S.sprite(P_+'town.png',60,340,w=2250,anchor=(.5,1),tint=lerp3(lerp3((.52,.56,.66),(.40,.44,.56),q),(.20,.05,.05),r))
    S.sprite(P_+'land.png',0,196,w=2150,anchor=(.5,0),tint=tuple(v*1.25 for v in lerp3(m,(1.15,.50,.36),r)))
    far(S,t,S.small,[(-960,330),(-300,318),(200,336),(960,320)],n=420,h=(22,46),rows=6,depth=190,light=L,z=500,move='mill',wave=1. if p<PLUG or p>=POP else 0.,torches=.05,lances=.12)
    S.sprite(P_+'house.png',-430,508,w=820,anchor=(.5,1),tint=tuple(v*1.05 for v in lerp3(m,(1.2,.52,.38),r)),shadow=.5,shadow_blur=20)
    return L,m
SPK=[(-78,.95,17),(-38,1.15,13),(6,.85,15),(44,1.2,14),(88,.9,16),(128,1.1,13),(171,1.05,17),(214,1.0,13),(252,.8,15)]
def spikes(S,n,k,r0,seed=0,star=False):
    """light that presses out round the cork: tongues like the flames of the hole, white heart, violet and cyan, pen strokes along them"""
    P=lambda c,w=0:skia.Paint(AntiAlias=True,Color=skia.Color(*c),**(dict(Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap) if w else {})); COL=((206,70,226),(52,170,236),(120,74,214),(238,120,214))
    def fn(c):
        J=[(a,l,w) for a,l,w in SPK]+[(a+21,l*.62,w*.8) for a,l,w in SPK] if not star else [(i*360/26+rnd('a',i)*6,.8+.9*rnd('l',i),12.) for i in range(26)]
        for j,(a,l,w) in reversed(list(enumerate(J))):
            a=a-90+4*rnd('s',j,n); L=(150 if not star else 640)*k*l*(.8+.4*rnd('q',j,n))*(.45 if star and cos(math.radians(a))>.86 else 1.); bend=(14 if j%2 else -14)*(.5+rnd('b',j))*(1 if not star else .5); w*=.6+.4*min(1,k)
            pt=lambda u,v:(lambda r,q:(r*cos(q),r*sin(q)))(r0*.82+(r0*.18+L)*u,math.radians(a+bend*u*u+v*w*(1-u)**.8*(1+.9*u)/(1+u*L/r0)))
            def tongue(m,u1): q=skia.Path(); q.moveTo(*pt(0,-m)); [q.lineTo(*pt(i/12*u1,-m)) for i in range(1,13)]; [q.lineTo(*pt(i/12*u1,m)) for i in range(12,-1,-1)]; q.close(); return q
            c.drawPath(tongue(1.,1.),P((34,8,58),6)); c.drawPath(tongue(1.,1.),P(COL[j%4])); c.drawPath(tongue(.62,.86),P((120,214,250) if j%4==1 else (236,140,246))); c.drawPath(tongue(.36,.66),P((255,255,255)))
            for v in(-.8,-.45,.5,.82):
                q=skia.Path(); u0=.30+.12*rnd('h',j,v); q.moveTo(*pt(u0,v)); [q.lineTo(*pt(u0+.38*i/8,v)) for i in range(1,9)]; c.drawPath(q,P((34,8,58),2.2))
    q=int(2*(r0+1500*k)) if star else int(2*(r0+330)); S.draw2d(fn,key=f'spk{n}_{k:.2f}_{r0:.0f}_{star}',w=min(q,3000),h=min(q,3000),x=TX,y=TY,z=0,emit=.25)
def cork(S,t,T):
    """the sun in the hole, before its torn edge: the cheeks lie over the skin"""
    p=step(t); f=face(t); k={'c1':.35,'c2':.7,'c3':1.}.get(f,0.); n=int(p*8); r=red(t); j=(0,0) if k==0 else ((2+4*k)*(1 if int(t*24)%2 else -1),(1+2*k)*(1 if int(t*24+1)%3 else -1))
    sq=(1.10,.90) if p<PLUG+.125 else (1.,1.)
    # one who was half out: only his legs are left outside
    S.sprite('assets/cut/demons3/div_headstand.png' if os.path.exists('assets/cut/demons3/div_headstand.png') else FL.index()['div_headstand']['file'],TX-128,TY-128,h=330,anchor=(.5,.56),crop=(0,0,1,.56),rot=-34+(9 if n%2 else -9)*(1 if p<2.375 or p>=3. else .15),tint=tuple(v*.9 for v in lerp3((1.2,1.2,1.25),(1.2,.75,.65),r)),edge=.9,shadow=.4)
    b=.10 if n%4<2 else .22
    S.points([[TX,TY]],[[SR*2.9,SR*2.9]],(5.*b,1.8*b,8.*b,4*b),blend='add')
    if p>=SWELL: spikes(S,n,.12 if p<SWELL else k,SR*1.10)
    sun(S,TX+j[0],TY+j[1],SR*(1.07+.09*k),t,rays=0,sx=sq[0],sy=sq[1],tint=lerp3((1,1,1),(1.10,.84,.72),r))
def A(S,t):
    p=step(t); h,d,o,sp,st=way(t); z=keys(t,[(0,1.05),(PLUG,1.0,smooth),(2.75,1.0),(POP,1.12,ease_in),(5,1.12)]); S.camera(keys(t,[(0,20),(PLUG,0,smooth),(2.75,0),(POP,-52,ease_in)]),keys(t,[(0,0),(2.75,0),(POP,-8,ease_in)]),0,z,keys(t,[(0,-1.6),(PLUG,0,smooth),(2.75,0),(POP,1.4,ease_in)])); shake(S,t,[(PLUG,.35),(POP,1.)],trem=6 if p<PLUG else 0 if p<EVEN else 2+5*red(t))
    L,m=world(S,t); behind=p>=1.375
    if st=='in' and p<POP: pour(S,t,L)
    if st=='held' and behind: pour(S,t,L)
    T=TR.tear(S,TX,TY,TR_,t,glow=glow,grow=.10*(1. if p>=POP else {'c1':.3,'c2':.6,'c3':1.}.get(face(t),0.)),amb=lerp3(tuple(v*.95 for v in m),(1.0,.60,.52),red(t)),spill=1.)
    if not behind and p<POP: pour(S,t,L)
    if st=='up': sun(S,sp[0],sp[1],SR,t,tint=m)
    if st=='in' and p<POP: cork(S,t,T)
    with CF.lit_by(S,T,amb=(1.08,1.04,1.06)): him(S,t)
    if st=='held': sun(S,sp[0],sp[1],SR,t,rays=0,sx=.96,sy=1.03)
    rider(S,t,L); washday(S,t,m); parapet(S,t,m)
    if p>=POP: pop(S,t)
    S.post.update(vig=.40,vcol=(.12,.05,.06),bloom=.45,paper=.34,contrast=1.05,sat=1.06)
def pop(S,t):
    """it shoots out of the hole past the lens: every frame, no poses"""
    u=t-POP; k=keys(u,[(0,1.16),(.083,1.35),(.25,8.5,ease_in)]); q=clamp((u-.083)/.167); X,Y=lerp(TX,40,q),lerp(TY,-30,q); spikes(S,int(t*12),.75+2.*u,SR*1.05,star=True)
    L=crowdlight(t); LP=L(amb=(.5,.42,.52),key=(1.5,1.3,1.3),fog=(.5,.3,.5)); LP['nr']=(500,1500,.5); rings(S,u+.30,S.wild,TX,TY,rate=210,life=.62,h=(50,760),black=(0,1),light=LP,seed=8); sun(S,X,Y,SR*k,t,rays=0,rot=-14*u/.25,shadow=.5)
# ------------------------------------------------ B
def B(S,t):
    u=min(0.,t+1/24-DUR); flight.draw(S,u); L=night(amb=(.50,.42,.52),key=(1.5,1.3,1.25),key2=(0,0,0),at=(-10,-140),rim=(3.2,2.4,3.2),unify=.04); L['hz']=(20,90,.3); L['nr']=(420,1400,.5); S.camera(0,0,0)
    rings(S,t-CUT+1.2,S.wild,-10,-140,rate=130,life=.48,h=(40,1200),black=(0,1),light=L,stop=1.2+.06,seed=5,keep=(100,60,300))
    v=(t-CUT)/.085
    if v<1: k=9.5+2*v; sun(S,60+2300*v**.8,-30+260*v,SR*k,t,rays=0,rot=-15-20*v,shadow=.6,shadow_blur=60,shadow_off=(-60,20))
def draw(S,t): (A if t<CUT-1e-6 else B)(S,t)
