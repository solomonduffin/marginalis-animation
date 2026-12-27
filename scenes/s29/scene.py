"""s29 THE SUN AS A CORK (version 3, new). 5.0 s, one gag: sun plugged into the hole, relief, cheeks swell, POP.
  A 0 to 4.17   near, one picture: the hole at the left pours devils over the land, the sun hangs on its nail in a painted storm sky, he stands at the right and tears the Compass out of the stone (.125), shuts it on the sun (.75),
                swings it down (1.25 to 1.75) and plugs the hole: dark, quiet, everybody stands still. He wipes his brow. The sky goes red, the sun swells its cheeks (3.25, 3.5, 3.625), POP 3.875
  B 4.17 to 5   behind the sun, which flies past the lens, the hole of s30 stands wide open and hell comes out of it. The last picture is flight.draw at 0 (scenes/s30/flight; a copy in flight0/)"""
import sys,os,math; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'flight0'))
from kit import *
from kit.flow import *
from kit import flow as FL, gags, chaosfool as CF, tear as TR
import numpy as np, skia
import tune, flight, king29 as K29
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
HEROES=[n for n in WHO+EXTRA if n not in FL.PLAIN and FL.largest(n)>=620]      # those one knows at once and that stay sharp when they are large
def setup(S):
    print('heroes',len(HEROES))
    tune.on(); K29.on(S); flight.setup(S); S.C=[cast(S,names=WHO[i::4]) for i in range(4)]; S.X=[cast(S,names=EXTRA[i::2]) for i in range(2)]; S.wild=cast(S,names=WHO+EXTRA); S.small=cast(S,names=WHO,size='far'); S.heroes=cast(S,names=HEROES)
    gags.setup(S,'washing sun'); [S.tex(C_+f'sun_{n}.png') for n in('shock','stuck','uhoh','c1','c2','c3','pop')]
# ------------------------------------------------ light of the day
def red(t): return smooth(clamp((step(t)-EVEN)/.75))
def quiet(t): return smooth(clamp((step(t)-1.25)/.5))
def glow(t): return keys(t,[(0,1.),(1.5,1.),(PLUG+.06,.03),(POP-.02,.03),(POP+.04,1.)])
def lerp3(a,b,u): return tuple(lerp(x,y,u) for x,y in zip(a,b))
def mood(t):
    """what the light of the hour does to everything that is painted"""
    q,r=quiet(t),red(t); return lerp3(lerp3((1.,1.,1.),(.52,.58,.74),q),(1.30,.56,.40),r)
def crowdlight(t):
    q,r=quiet(t),red(t); L=night(amb=lerp3(lerp3((.42,.38,.46),(.36,.38,.46),q),(.50,.20,.16),r),key=lerp3(lerp3((1.5,1.34,1.26),(.62,.62,.70),q),(1.35,.55,.30),r),key2=(0,0,0),unify=.05,sat=1.08,tone=(1.,.98,.97),rim=lerp3(lerp3((3.6,2.7,3.6),(.8,.8,.9),q),(2.4,.8,.3),r),fog=lerp3((.36,.40,.42),(.50,.14,.08),r),at=(TX,TY),con=1.08)
    L['hz']=(20,130,.55); L['nr']=(260,620,.45); return L
# ------------------------------------------------ the sun
def face(t):
    p=step(t); return pick(p,[(0,'up'),(GRAB-.125,'shock'),(2.0,'stuck'),(UHOH,'uhoh'),(SWELL,'c1'),(3.25,'c2'),(3.5,'c3'),(POP,'pop')])
def sun(S,x,y,r,t,rays=1.,sx=1.,sy=1.,rot=0.,**k):
    f=face(t); m=k.pop('tint',(1,1,1))
    if rays>0: S.sprite('assets/cut/s05/sun2_rays.png',x,y,scale=r/660*rays,rot=11.25*(int(step(t)*4)%2),tint=m,shadow=.3,shadow_blur=8,shadow_off=(4,7),emit=.12)
    im='assets/cut/s05/sun2_awake.png' if f=='up' else C_+f'sun_{f}.png'; S.sprite(im,x,y,w=2*r*(1. if f=='up' else 1.25),sx=sx,sy=sy,rot=rot,tint=m,edge=.85,emit=.16,**{**dict(shadow=.4,shadow_blur=14,shadow_off=(8,13)),**k})
# ------------------------------------------------ the Compass: hinge, direction (0 = up, clockwise), how far open
def _dir(h,s): return math.degrees(math.atan2(s[0]-h[0],h[1]-s[1]))
BITE=.90
H1,H2=(300.,330.),(318.,212.)      # the hinge when the sun is on its nail; when it is in the hole
D1,D2=_dir(H1,(SX,SY)),_dir(H2,(TX,TY)); L1,L2=math.hypot(SX-H1[0],SY-H1[1]),math.hypot(TX-H2[0],TY-H2[1])
def way(t):
    """pose by pose: hinge, direction, open (0..1), where the sun is, its state"""
    n=int(round(step(t)*8)); OP=lambda L:(2*math.degrees(math.asin(min(.9,SR*BITE/L)))-6)/58
    if n<=2: return [(196.,34.),(206.,8.),(222.,-34.)][max(n,0)],[-177.,-175.,-171.][max(n,0)],[.24,.21,.17][max(n,0)],(SX,SY),'up'      # it stands in the cracked turret, taller than he is; he heaves, the turret gives way
    if n<6:
        h,d,o=[((292.,96.),-70.,.16),(H1,D1+3,OP(L1)+.27),(H1,D1,OP(L1)+.20)][n-3]; return h,d,o,(SX,SY),'up'      # out, in one swing up to the sun; wide open round it
    if n<9: return H1,D1,OP(L1),(SX,SY),'held'
    if n<14:
        u=(0.,.10,.34,.70,1.02)[n-9] if n>9 else 0.; u=(-.05,.14,.45,.80,1.03)[n-9]; h=(lerp(H1[0],H2[0],u),lerp(H1[1],H2[1],u)); d,L=lerp(D1,D2,u),lerp(L1,L2,u); a=math.radians(d); return h,d,OP(L),(h[0]+L*sin(a),h[1]-L*cos(a)),'held'
    return H2,D2,OP(L2),(TX,TY),'in'
def armsq(h,d): return dict(hinge=((h[0]-HX)/KH,(h[1]-HY)/KH),dir=d)
PHEW=dict(pose='STAND',lean=6,head=-9,hy=10,hx=6,hL=(-34,-322),eL=-1.,LH='back',zL=1.70,aL=58,hR=(78,-150),RH='fist',zR=1.4,fw=.12,c1=14,crest=-12)      # he wipes his brow
GRIP=dict(pose='SHEARS',lean=4,head=2,eL=1.,eR=1.,grip=.20)
_H=CF.P['HEAD']
def _duck(dx,dy,lean,head): return {**_H,'pose':'HEAD','lean':lean,'head':head,'hx':dx,'hy':_H['hy']+dy,'hL':(_H['hL'][0]+dx+(lean-4)*4,_H['hL'][1]+dy),'hR':(_H['hR'][0]+dx+(lean-4)*4,_H['hR'][1]+dy)}
BACKOFF,DUCK1,DUCK2=_duck(-16,5,9,-4),_duck(-31,15,13,2),_duck(-39,28,15,9)      # the fuller its cheeks, the further he leans back and the smaller he makes himself
def warm(t):
    """the light of the sun and of the burning town on his left edge: colour, strength"""
    q,r=quiet(t),red(t); return lerp3(lerp3((1.0,.66,.22),(.80,.62,.34),q),(1.7,.42,.12),r),lerp(lerp(1.,.62,q),1.,r)
def him(S,t):
    p=step(t); h,d,o,_,_=way(t); m=mood(t); tn=lerp3(tuple(.30+.70*v for v in m),(1.02,.80,.80),red(t)); f=[(0,'concentrate'),(HAPPY,'happy'),(FEAR,'shock')]; k=dict(tint=tn,wind=.35)
    if p<HAPPY-1e-6: return CF.fool(S,HX,HY,HH,t,{**GRIP,'lean':pick(p,[(0,2),(.125,9),(.25,17),(.375,4),(.5,-5),(.75,1),(1.25,-1),(1.5,-6),(1.75,-10)])},f,q=armsq(h,d),shears=o,look='down' if p<.375 else 'up' if p<1.25 else 'left',**k)
    if p<FEAR: return CF.fool(S,HX,HY,HH,t,PHEW,f,**k)
    return CF.fool(S,HX,HY,HH,t,[(0,PHEW),(FEAR,'HEAD',1),(3.5,BACKOFF,1),(3.625,DUCK1,1),(3.75,DUCK2,1)],f,look='left',**k)
# ------------------------------------------------ what is near: his tower, the one who rides on the Compass
UP=-52      # the tower stands this much higher than in s26, so that the cracked turret is seen
def parapet(S,t,m):
    """the broken edge of his tower. The Compass sticks in its turret (s26): the crack opens with every heave, light in it, then the turret bursts in two and stones fly"""
    p=step(t); n=int(round(p*8)); TW=lambda f,x,y,**k:S.sprite(f,x,y,**{**dict(scale=1250/1584,tint=tuple(v*k_ for v,k_ in zip(m,(.86,.76,.76))),contrast=1.08,shadow=.5,shadow_off=(-8,8),shadow_blur=16),**k})
    ch=lambda dx,dy,ro,f:TW(C_+f,4+240*.789+dx,6+UP+410*.789+dy,rot=ro,shadow=.4)
    if n<3:
        g=(5.,13.,26.)[n]
        def gap(c):
            r=np.random.RandomState(4); L=[(-g-6+r.uniform(-7,7),-96+i*22) for i in range(8)]; R=[(g+6+r.uniform(-7,7),-96+i*22) for i in range(8)]; k=lambda q,c_:(lambda P_:(P_.moveTo(*q[0]),[P_.lineTo(*v) for v in q[1:]],P_.close(),c.drawPath(P_,skia.Paint(AntiAlias=True,Color=skia.Color(*c_)))))(skia.Path())
            k(L+[(0,92)]+R[::-1],(34,12,14)); k([(x*.55,y) for x,y in L]+[(0,80)]+[(x*.55,y) for x,y in R[::-1]],(255,196,74)); k([(x*.24,y) for x,y in L]+[(0,62)]+[(x*.24,y) for x,y in R[::-1]],(255,244,206))
        S.draw2d(gap,key=f'gap{n}',w=300,h=300,x=4+200*.789,y=6+UP+430*.789,emit=.5)
    TW(C_+'tower_broken.png',4,6+UP,anchor=(0,0))
    if n<3: ch(-g*.9,-g*.25,-g*.42,'chunkL.png'); ch(g*.9,-g*.35,g*.46,'chunkR.png')
    elif n<9: u=(n-2)/8; ch(-620*u,-520*u+1500*u*u,-330*u,'chunkL.png'); ch(330*u,-900*u+1700*u*u,300*u,'chunkR.png')
    if 1<=n<8:
        u0=(n-2)/8 if n>2 else .03*n
        for i in range(18):
            u=max(.02,u0-.02*rnd('su',i)); a=math.radians(-160+i*8.5); v=(520+640*rnd('st',i))*(1. if n>2 else .8); x,y=190+v*cos(a)*u,300+UP+v*sin(a)*u*1.2+1500*u*u
            S.sprite('assets/cut/s10/tower_front.png',x,y,w=(22+44*rnd('sw',i))*(1. if n>2 else .6),crop=(.10+.06*(i%5),.52+.05*(i%4),.17+.06*(i%5),.57+.05*(i%4)),rot=p*400*(1 if i%2 else -1)+i*50,tint=m,shadow=.4)
def swing(S,t):
    """the way of the points through the air, from the stone up to the sun: pen strokes, two poses"""
    n=int(round(step(t)*8))
    if n not in(3,4): return
    (hx,hy),a0,a1,k=[((292.,96.),-168.,-78.,1.),((300.,330.),-96.,-42.,.8)][n-3]
    def fn(c):
        for i in range(7):
            R=968-46*i-20*rnd('sr',i,n); s0=a0+(6*i+14*rnd('s0',i,n)); s1=a1-3*i-8*rnd('s1',i,n); w=(8-.8*i)*(.5+.5*rnd('s2',i,n))*k; up,lo=[],[]
            for j in range(25): u=j/24; a=math.radians(lerp(s0,s1,u)-90); e=w*u**1.6*(1-u**16); up.append(((R+e)*cos(a),(R+e)*sin(a))); lo.append(((R-e)*cos(a),(R-e)*sin(a)))
            for grow,col in((2.4,(60,22,14)),(0.,(246,190,74) if i%3 else (255,232,170))):
                q=skia.Path(); q.moveTo(*up[0]); [q.lineTo(*v) for v in up[1:]+lo[::-1]]; q.close(); c.drawPath(q,skia.Paint(AntiAlias=True,Color=skia.Color(*col)) if not grow else skia.Paint(AntiAlias=True,Color=skia.Color(*col),Style=skia.Paint.kStroke_Style,StrokeWidth=grow))
    S.draw2d(fn,key=f'swing{n}',w=2200,h=2200,x=hx,y=hy,emit=.25)
def washday(S,t,m):
    """S1: a devil hangs out washing on the roof between the two broken towers; the sun goes, he feels the sheet, he takes it down"""
    if t<.375: return
    p=step(t); st='hang' if p<1.5 else 'feel' if p<2.625 else 'take' if p<3.125 else 'carry'; k=tuple(.30+v*.80 for v in m); I='shirt sheet imp' if p<2.875 else 'shirt none imp' if p<3.125 else 'none none imp'
    gags.washing(S,(262,398),(520,424),122,t,I,tint=k,sat=.55); gags.washerman(S,(312 if p<3.125 else 312+90*(p-3.125)),536,158,t,st,flip=p<3.125,tint=k)
def rider(S,t,L):
    """one hangs on to the leg of the Compass, climbs it, goes with it all the way, and down with it"""
    p=step(t); F=L(); F['nr']=(1e4,2e4,0.); n=int(round(p*8))
    if .625<=p<2.5:
        h,d,o,_,_=way(t)
        if n>=15: x,y,d,o=FALL[min(4,n-15)]; h=(x,y)
        a=math.radians(d+(6+58*o)/2); q=pick(p,[(0,430.),(.75,560.)]); x,y=h[0]+q*sin(a),h[1]-q*cos(a); one(S,t,'hs_grey_dog',x+88*cos(a),y+88*sin(a),226,rot=math.degrees(a)+(8 if n%2 else -4),face=-1,gait='still',anchor='mid',light=F)
def drop(S,t):
    """he lets go: the giant Compass tips over and falls out of the picture in front of his tower, the dog still clings to it"""
    n=int(round(step(t)*8))-15
    if 0<=n<5: x,y,d,o=FALL[n]; CF._shears(S,(x,y),d,6+58*o,215*KH)
OPEN2=(2*math.degrees(math.asin(SR*BITE/L2))-6)/58
FALL=[(322,300,D2+5,OPEN2),(300,440,D2+15,OPEN2+.06),(262,650,D2+29,OPEN2+.14),(214,930,D2+46,OPEN2+.2),(160,1290,D2+64,OPEN2+.24)]
def rayfall(S,t,m,back):
    """the pincers bite, and the rays drop off one after another like the leaves of a daisy"""
    p=step(t)
    if not GRAB<=p<2.2: return
    for k in range(16):
        if back!=(8<k<16): continue      # those from above fall behind his face
        a=math.radians(k*22.5); w=.022*((k*7)%16)/4; f=max(0.,p-GRAB-.0-w); R=1.30*SR; vx=cos(a)*(150+120*rnd('rv',k)); vy=-90-160*rnd('rw',k) if f>0 else 0.; x=SX+R*cos(a)+vx*f+(0 if f else 0); y=SY+R*sin(a)+vy*f+3000*f*f
        if y<760: S.sprite(C_+f'ray{k:02d}.png',x,y,scale=SR/660,rot=(180*(rnd('rr',k)-.5)*4*f),tint=m,shadow=.35,shadow_blur=8,shadow_off=(5,9),emit=.12)
# ------------------------------------------------ A
ARMS=[(((TX,TY,40,40),(TX-10,TY-150,80,110),(-540,-330,110,170),(-600,-580,150,260),(-560,-950,200,380)),6),
      (((TX,TY,40,40),(-640,-120,80,110),(-860,-250,120,190),(-1240,-340,160,330)),9),
      (((TX,TY,40,40),(-590,170,80,120),(-800,330,140,230),(-1250,480,200,420)),9),
      (((TX,TY,40,40),(-370,150,80,110),(-270,290,110,170),(-200,560,150,300),(-160,1100,220,520)),7),
      (((TX,TY,40,40),(-480,200,80,120),(-520,370,140,230),(-640,640,200,400),(-800,1150,260,640)),7),
      (((TX,TY,40,40),(-560,-160,70,100),(-690,-330,110,170),(-760,-620,150,260)),7)]
def hush(t):
    """0 to 1 s: the crowd round the sun and the Compass stands in shadow, so that one sees him take the sun"""
    return 1-smooth(clamp((step(t)-1.)/.5))
def pour(S,t,L,only=None):
    """the current: out of the hole, over the land and past us. When the sun is in they stop in the air, look, and drop out of the picture, one arm after the other"""
    c=S.cam[:]
    for i,(w,r) in enumerate(ARMS):
        if only and i not in only: continue
        f=max(0.,step(t)-1.94-.035*((i*3)%5)); dy=.5*9500*f*f
        if dy>1300: continue
        S.cam[1]=c[1]-dy; stream(S,t+1.2,(S.C+S.X)[i],w,rate=r,seed=i+3,air=True,light=L,shadow=.6,edge=.15,speed=3.0,clock=[(0,1),(PLUG+1.2,1),(PLUG+1.21,0)],tint=lerp3((1,1,1),{0:(.72,.74,.84),3:(.90,.88,.95)}.get(i,(1.,1.,1.)),hush(t)))
    S.cam[1]=c[1]
def world(S,t):
    p=step(t); m=mood(t); r=red(t); q=quiet(t); L=crowdlight(t)
    S.sprite(P_+'sky.jpg',150,-690,w=2560,anchor=(.5,0),tint=lerp3(lerp3((1.52,1.66,1.86),(.62,.74,1.0),q),(1.75,.42,.26),r),contrast=1.12)
    if r>0: S.shader('uniform float k; vec4 image(vec2 p){ float a=smoothstep(.95,-.45,p.y+.18*fbm(p*2.)); return vec4(vec3(.86,.25,.04)*a*k*.8,a*k*.72); }',dict(k=r))
    if p>=GRAB+.5: S.sprite('assets/cut/gags/sun/patch.png',SX,SY,h=2*SR*.90,sat=.55,contrast=.9,opacity=1-.35*r,tint=lerp3(lerp3((.92,.98,.96),(.50,.60,.70),q),(1.15,.34,.30),r)); S.sprite('assets/cut/gags/sun/nail.png',SX,SY-SR*.62,h=78,anchor=(.4,.4),tint=m)
    far(S,t,S.small,('swarm',260,-60,900,240),n=90,h=(16,40),z=1200,light=L,opacity=.85 if p<PLUG else .85*max(0,1-(p-PLUG)*1.2))
    S.sprite(P_+'town.png',60,340,w=2250,anchor=(.5,1),tint=lerp3(lerp3((.52,.56,.66),(.40,.44,.56),q),(.20,.05,.05),r))
    S.sprite(P_+'land.png',0,196,w=2150,anchor=(.5,0),tint=tuple(v*1.25 for v in lerp3(m,(1.15,.50,.36),r)))
    far(S,t,S.small,[(-960,330),(-300,318),(200,336),(960,320)],n=420,h=(22,46),rows=6,depth=190,light=L(key=lerp3(lerp3((1.5,1.34,1.26),(1.0,.92,.88),q),(1.75,.85,.42),r),fog=lerp3(lerp3((.36,.40,.42),(.20,.24,.34),q),(.30,.06,.05),r)),z=500,move='mill',wave=1. if p<PLUG or p>=POP else 0.,torches=.05 if p<PLUG else .09,lances=.12)
    S.sprite(P_+'house.png',-430,508,w=820,anchor=(.5,1),tint=tuple(v*1.05 for v in lerp3(m,(1.2,.52,.38),r)),shadow=.5,shadow_blur=20)
    return L,m
SPK=[(-78,.95,17),(-38,1.15,13),(6,.85,15),(44,1.2,14),(88,.9,16),(128,1.1,13),(171,1.05,17),(214,1.0,13),(252,.8,15)]
def spikes(S,n,k,r0,seed=0,star=False,red_=0.):
    """light that presses out round the cork, cut like the face of the sun: a line that swells and thins, strokes and dots along the tongue, a heart of warm paper. red_: the light of the red sky lies on their right and lower side"""
    ink=(38,8,40); COL=((214,80,222),(70,178,224),(138,84,214),(236,126,196)); g=lambda c,f:tuple(int(max(0,min(255,x*lerp(1,y,red_*f)))) for x,y in zip(c,(1.12,.62,.56)))
    P=lambda c,al=255:skia.Paint(AntiAlias=True,Color=skia.Color(*c,al))
    def fn(c):
        J=[(a,l,w) for a,l,w in SPK]+[(a+21,l*.62,w*.8) for a,l,w in SPK] if not star else [(i*360/26+rnd('a',i)*6,.8+.9*rnd('l',i),12.) for i in range(26)]
        for j,(a,l,w) in reversed(list(enumerate(J))):
            a=a-90+4*rnd('s',j,n); L=(158 if not star else 640)*k*l*(.8+.4*rnd('q',j,n))*(.45 if star and cos(math.radians(a))>.86 else 1.); bend=(14 if j%2 else -14)*(.5+rnd('b',j))*(1 if not star else .5); w*=.6+.4*min(1,k); w*=1.12; far_=cos(math.radians(a-50))          # 1 = towards the fire, -1 = away from it
            pt=lambda u,v:(lambda r,q:(r*cos(q),r*sin(q)))(r0*.82+(r0*.18+L)*u,math.radians(a+bend*u*u+v*w*(1-u)**.8*(1+.9*u)/(1+u*L/r0)))
            def shape(m0,m1,u0=0.,u1=1.,N=18):
                """between the lines m0(u) and m1(u)"""
                q=skia.Path(); U=[u0+(u1-u0)*i/N for i in range(N+1)]; q.moveTo(*pt(u0,m0(u0))); [q.lineTo(*pt(u,m0(u))) for u in U]; [q.lineTo(*pt(u,m1(u))) for u in U[::-1]]; q.close(); return q
            def cut(v,u0,u1,m,cc,al=255,dv=0.):
                """one stroke: thin, thick, thin"""
                e=lambda u:sin(pi*min(1,max(0,(u-u0)/(u1-u0))))**.8*m; c.drawPath(shape(lambda u:v+dv*(u-u0)-e(u),lambda u:v+dv*(u-u0)+e(u),u0,u1,10),P(cc,al))
            base=COL[j%4]; body=g(base,.55+.45*max(0,far_)); dark=tuple(int(x*.60) for x in g(base,.8)); paper=g((248,226,190),.30+.35*max(0,far_)); pale=g(tuple(int(x*.55+y*.45) for x,y in zip(base,(250,226,200))),.5)
            c.drawPath(shape(lambda u:-1.10-.16*sin(pi*u),lambda u:1.13+.26*sin(pi*u*.9),0,1.),P(ink)); c.drawPath(shape(lambda u:-.96,lambda u:.92,0,.965),P(body)); s_=1 if far_*(1 if sin(math.radians(a+90-50))>0 else -1)>=0 else -1
            c.drawPath(shape(lambda u:s_*(.30+.25*u),lambda u:s_*.93,0,.95),P(dark,120))
            for i in range(5): v=-.42*s_+(i-2)*.17; cut(v,.10+.10*rnd('p',j,i),.56+.30*rnd('e',j,i),.095+.04*rnd('m',j,i),pale if i in(0,4) else paper,235)
            for i in range(9): v=s_*(.10+.095*i); u0=.10+.30*rnd('h',j,i); cut(v,u0,min(.97,u0+.34+.30*rnd('g',j,i)),.030+.010*i*.5,ink,230)
            for i in range(4): v=-s_*(.66+.09*i); u0=.12+.3*rnd('k',j,i); cut(v,u0,u0+.30+.2*rnd('z',j,i),.030,ink,200)
            for i in range(10): u=.30+.6*rnd('du',j,i); v=s_*(-.25+.35*rnd('dv',j,i)); x,y=pt(u,v); c.drawCircle(x,y,1.5+1.1*rnd('dr',j,i),P(ink,210))
    q=int(2*(r0+1500*k)) if star else int(2*(r0+350)); S.draw2d(fn,key=f'spk{n}_{k:.2f}_{r0:.0f}_{star}_{red_:.1f}',w=min(q,3000),h=min(q,3000),x=TX,y=TY,z=0,emit=.20)
def cork(S,t,T):
    """the sun in the hole, before its torn edge: the cheeks lie over the skin"""
    p=step(t); f=face(t); k={'c1':.35,'c2':.7,'c3':1.}.get(f,0.); n=int(p*8); r=red(t); j=(0,0) if k==0 else ((2+4*k)*(1 if int(t*24)%2 else -1),(1+2*k)*(1 if int(t*24+1)%3 else -1))
    sq=(1.10,.90) if p<PLUG+.125 else (1.,1.)
    # one who was half out: only his legs are left outside
    S.sprite('assets/cut/demons3/div_headstand.png' if os.path.exists('assets/cut/demons3/div_headstand.png') else FL.index()['div_headstand']['file'],TX-128,TY-128,h=330,anchor=(.5,.56),crop=(0,0,1,.56),rot=-34+(9 if n%2 else -9)*(1 if p<2.375 or p>=3. else .15),tint=tuple(v*.9 for v in lerp3((1.2,1.2,1.25),(1.2,.75,.65),r)),edge=.9,shadow=.4)
    b=.10 if n%4<2 else .22
    S.points([[TX,TY]],[[SR*2.9,SR*2.9]],(5.*b,1.8*b,8.*b,4*b),blend='add')
    if 2.375<=p<SWELL: spikes(S,n%4,(.07,.13,.21,.13)[n%4],SR*1.10)      # it fits, but not quite: somebody breathes behind it
    if p>=SWELL: spikes(S,n,k,SR*1.10,red_=r)
    sun(S,TX+j[0],TY+j[1],SR*(1.07+.09*k),t,rays=0,sx=sq[0],sy=sq[1],tint=lerp3((1,1,1),(1.10,.80,.66),r))
def A(S,t):
    p=step(t); h,d,o,sp,st=way(t); z=keys(t,[(0,1.19),(.29,1.16),(.5,1.05,ease_out),(PLUG,1.0,smooth),(2.75,1.0),(POP,1.12,ease_in),(5,1.12)]); S.camera(keys(t,[(0,140),(.29,130),(.5,20,ease_out),(PLUG,0,smooth),(2.75,0),(POP,34,ease_in)]),keys(t,[(0,2),(.29,-4),(.5,0,ease_out),(2.75,0),(POP,-8,ease_in)]),0,z,keys(t,[(0,-1.6),(PLUG,0,smooth),(2.75,0),(POP,1.4,ease_in)])); shake(S,t,[(.375,.22),(PLUG,.35),(POP,1.)],trem=6 if p<PLUG else 0 if p<EVEN else 2+5*red(t))
    K29.use(S,1); L,m=world(S,t)
    T=TR.tear(S,TX,TY,TR_,t,glow=glow,grow=.10*(1. if p>=POP else {'c1':.3,'c2':.6,'c3':1.}.get(face(t),0.)),amb=lerp3(tuple(v*.95 for v in m),(1.0,.60,.52),red(t)),spill=1.)
    if p<POP: pour(S,t,L)      # over the edge of the hole until the sun itself covers it
    if st=='up': sun(S,sp[0],sp[1],SR,t,tint=m)
    if st=='in' and p<POP: cork(S,t,T)
    swing(S,t); wc,wk=warm(t)
    with S.group(keep=True) as g:
        with CF.lit_by(S,T,amb=(1.08,1.04,1.06)): him(S,t)
    K29.sunlit(S,g,wc,wk)
    rayfall(S,t,m,True)
    if st=='held': sun(S,sp[0],sp[1],SR,t,rays=0,sx=.96,sy=1.03)
    parapet(S,t,m); washday(S,t,m); drop(S,t); rider(S,t,L); rayfall(S,t,m,False)
    if p>=POP: pop(S,t)
    S.post.update(vig=.40,vcol=(.12,.05,.06),bloom=.45,paper=.34,contrast=1.05,sat=1.06)
def blast(S,t,t0,T1,life,rate,h,at,L,seed,keep):
    """bodies thrown at us from t0 to T1"""
    FL.rings(S,t-t0,S.heroes,*at,rate=rate,life=life,h=h,black=(0,1),light=L,start=0.,stop=T1-t0,seed=seed,keep=keep,spread=(.85,2.1))
def pop(S,t):
    """it shoots out of the hole past the lens: every frame, no poses"""
    u=t-POP; k=keys(u,[(0,1.16),(.083,1.35),(.25,8.5,ease_in)]); q=clamp((u-.083)/.167); X,Y=lerp(TX,40,q),lerp(TY,-30,q); spikes(S,int(t*12),.75+2.*u,SR*1.05,star=True,red_=.4)
    L=crowdlight(t); LP=L(amb=(.44,.34,.42),key=(1.05,.84,.84),fog=(.5,.3,.5),rim=(3.6,2.4,3.6),sat=1.2); LP['nr']=(260,700,.45); FL.rings(S,u+.30,S.heroes,TX,TY,rate=165,life=.62,h=(60,540),black=(0,1),light=LP,seed=21,keep=[(640,-200,390)],spread=(.9,2.2)); sun(S,X,Y,SR*k,t,rays=0,rot=-14*u/.25,shadow=.5)
# ------------------------------------------------ B
def B(S,t):
    """behind the sun: he still stands at the right with his hands on his head, the hole is open and hell comes out; the blast takes him off his feet and spins him round once (front, back, front) to the middle, and what he sees is his golden statue, carried off"""
    u=min(0.,t+1/24-DUR); K29.use(S,int(flight.pose_n(u)<-1)); flight.draw(S,u); L=night(amb=(.35,.28,.37),key=(.94,.77,.76),con=1.12,sat=1.25,key2=(0,0,0),at=(-10,-140),rim=(3.2,2.4,3.2),unify=.04); L['hz']=(20,90,.3); L['nr']=(260,900,.52); S.camera(0,0,0,1,flight.bank(u)); n=flight.pose_n(u); hx=flight.sweep(n)*640+90
    keep=[(hx,-60 if n<-3 else 20,285),(500,-90,250)]+([(620,150,230)] if n>=-3 else [])
    blast(S,t,CUT-.42,4.40,.38,320,(40,1000),(-10,-140),L,5,keep); blast(S,t,4.24,4.62,.22,380,(40,920),(-10,-140),L,11,keep); blast(S,t,4.50,4.74,.15,420,(50,860),(-10,-140),L,17,keep); blast(S,t,4.66,4.83,.13,460,(60,800),(-10,-140),L,23,keep)      # faster and faster; all of them have passed us at the last picture, which is the first of s30
    v=(t-CUT)/.085
    if v<1: S.camera(0,0,0); k=9.5+2*v; sun(S,60+2300*v**.8,-30+260*v,SR*k,t,rays=0,rot=-15-20*v,shadow=.6,shadow_blur=60,shadow_off=(-60,20))
def draw(S,t): (A if t<CUT-1e-6 else B)(S,t)
