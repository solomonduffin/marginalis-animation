"""s26 THE BURST (version 3, round 3 of repairs). 13.0 s. The page bursts along his own circle and hell comes.
  1a 0      the last picture of s09 seen as what it is, a painting on a page on a dark table; a slit runs round along his circle, the skin splits from it; .625 HIT, the painting goes to pieces, he and the torn top of his tower are thrown up at us
  1b 1.75   before the hole: he falls, lands on the tower, slides with it, the Compass slips from him and sticks, he has it for a moment; hell's mouth eats one of its own; the devil with the hook pulls at the tower; the giant hand comes for him and takes the devil instead
  1c 5.625  near: STOP. The river breaks on his palm, goes over and under him and closes behind him; one wipes his feet on his sleeve and stands on his crown; the great horned head
  1d 8.0    the whole page: the Reader, the golden angel, who looks back at him; he holds his palm out to her; the winged eye
  1e 11.625 silence, straight down: the good valley, a man ploughing, one white feather, the edge of a shadow
One set of units for 1a, 1b, 1d: those of kit/page.py (page 3300 x 2320, its middle and the hole's middle at (0,80))."""
import sys,os,json,math,contextlib
from kit import *
from kit.flow import *
from kit import flow as FL, gags, chaosfool as CF, tear as TR
import numpy as np, skia
import parts as Q, tune
DUR=13.; T1,T2,T3,T4=1.75,5.625,8.,11.625; HITT=.625
P_='assets/plates/s26/'; C_='assets/cut/s26/'; TX,TY,TRR=0.,80.,370.
# who comes: only whole creatures with a head one finds at once, no brown lumps; mixed so that neighbours differ in colour and country. Every fourth one makes a crew: one crew for each arm of the wheel, so nobody has a twin near him
WHO='''in_archer hs_yellow_sitter sk_walker kk_frog_lamp div_spotted feather_bird beast_blue jp_ibaraki_flying cn_jar_face griet kk_black_hare sword_fish strap_head tr_jinn_mauve
 moth_lady fish_fly kk_drum_fish in_green_asura helmet_red fish_bat mouse_moth cn_guard_snake barrel_rider lute_walker kk_hat_frog pink_crawler fish_flying kk_flag_goblin div_orange_skirt div_akvan_bed
 cock_runner sk_leaf_dancer moon_bird kk_ringstaff_bird flute_elder rk_headache fish_mouths flame_bowl beast_red kk_lute bird_goose adze_black frog_belly in_pink_asura rk_red_seated claw_black kk_mallet
 vigne_wing cn_leaner sq_saw_right mirror_fan helmet_acrobat hs_grey_dog kk_broom_archer kk_ear_dog helmet_beetle hs_beak_warder div_headstand white_runner fish_dancer kk_rake_lifter tr_jinn_green
 hs_orange_sifter kasa_walker nose_plank mason_hat knife_hat_crawler nest_owl spiny_crawler fish_yellow lizard_helm sk_lute hood_knife kk_tub_fanner hat_devil lizard_fall vigne_hook gong_fish hood_grin
 dog_crawler snail toad cn_table_head div_white_lifter red_ape trumpet_knight'''.split()
# these come only by name (big ones at the lens, runners, jobs on the page), so that no arm carries a twin of them
# the thinner arms, the sixth arm and the foreground of 1c have a crew of their own
EXTRA='''cloth_ghost ball_tumbler horn_hunter frog_cross red_blob hood_drinker tortoise_walker jug_horse kk_cloth_maple face_handstand magpie_fall
 armour_fish kasa_oneleg_open jug_man helm_beak official_funnel spoon_bundle crab_riders fish_riders knife_belly round_bird kk_red_blob globe_woman
 rope_beast white_pilgrim cloth_dragger witch_goat harp_skull tub_head imp_fork donkey_page red_climber flask_crane gryllos_cup barrel_devils
  mirror_kisser hat_bird spoon_bird armour_hounds jug_bird owl_small rat_nurse  shield_knight pot_man'''.split()
JOBS='mason_red cn_sack_porter duck_pusher div_akvan_bearer mace_howler hat_pusher knife_knight bone_strider cn_rock_lifter bowl_beggar beak_official deer_man fish_ladder pegleg_dancer mason_blue dish_face giantess_barrel adze_black'.split()
def setup(S):
    tune.on(); S.C=[cast(S,names=WHO[i::5]) for i in range(5)]; S.wild=cast(S,names=WHO); S.small=cast(S,names=WHO,size='far'); S.jobs=cast(S,names=JOBS); S.crewx=[cast(S,names=EXTRA[i::3]) for i in range(3)]; S.front_=cast(S,names='sq_antler_big owl_small frog_cross bell_funnel face_handstand ball_tumbler horn_hunter globe_woman gryllos_cup harp_skull'.split()); S.pairx=[cast(S,names=WHO[a::5]+WHO[b::5]) for a,b in((0,3),(2,4))]
    S.page_=S.tex(P_+'page.jpg'); S.table=S.tex('research/raw/book/table_wood_worn.jpg'); S.sq=S.tex(np.full((8,8,4),255,np.uint8),key='sq')
    Q.setup(S); gags.setup(S,'knitter official queue umbrella cloth child broom fish')
# ------------------------------------------------ the set
def sheet(S,dim=.8,table=.24,sat=1.): S.sprite(S.table,0,80,w=5600,bright=table,tint=(1.,.86,.80)); S.sprite(S.page_,TX,TY,w=3300,shadow=.8,shadow_off=(20,34),shadow_blur=50,tint=(dim,dim*.87,dim*.74),sat=sat)
def hole(S,t,grow=1.,open=1.,white=0.,**k): return TR.tear(S,TX,TY,TRR,t,grow=grow,open=open,white=white,**{**dict(reach=2.7,arc=1.,ring=0.,amb=(.80,.66,.56),spill=1.),**k})
def shade(S,k,at=(TX,TY),r=1500.):
    '''the light comes from the heart of the hole and dies away from it: petals and page sink back behind the crowd'''
    v=S.project(*at,0); S.shader('uniform vec4 q; vec4 image(vec2 p){ float d=length(p-q.xy)/q.z; float a=mix(1.,q.w,smoothstep(.22,1.,d)); return vec4(mix(vec3(a),vec3(a*.98,a*.93,a*1.02),.8),1.); }',dict(q=(float(v[0])/540.,-float(v[1])/540.,r*S.cam[3]/540.,k)),blend='mul')
def hell(at=(TX,TY),hz=(20,150,.62),**k):
    """one light: the white heart of the hole. The side that looks to it is bright, the shadow falls away from it; small = far = pale and cool"""
    L=night(**{**dict(amb=(.37,.33,.43),key=(1.62,1.46,1.36),key2=(0,0,0),unify=.03,sat=1.08,tone=(1.0,.98,.97),rim=(2.5,2.0,2.45),fog=(.66,.54,.66),at=at,con=1.08),**k}); L['hz']=hz; L['nr']=(130,540,.80); return L
def post(S,**k): S.post.update(**{**dict(vig=.40,vcol=(.12,.05,.06),bloom=.45,paper=.32,contrast=1.05,sat=1.06),**k})
# ------------------------------------------------ 1a
def burst(S,t):
    """0 to .375 the page is still whole: the light grows, the circle lights up, the skin cracks along it. Then the HIT"""
    p=step(t); u_=t-HITT; S.camera(0,80,0,keys(t,[(0,.50),(HITT,.515),(T1,.4655,ease_out)]),keys(t,[(0,0),(HITT,0),(HITT+.125,-2.,ease_out),(T1,-1.2)])); shake(S,t,[(HITT,1.)],trem=6 if u_>=0 else 3)
    sheet(S,keys(t,[(0,1.),(HITT,.92),(HITT+.4,.72)]),.26); 
    if u_>=0: S.mesh(S.sq,np.array([[[-960,-540],[960,-540]],[[-960,540],[960,540]]],float),tint=(.05,.015,.07),opacity=keys(u_,[(0,.80),(.35,.70),(1.1,.0)]))      # behind the torn picture it is dark
    T=hole(S,t,grow=keys(u_,[(0,0),(.2,0),(.9,1.,ease_out)]),open=keys(u_,[(-.6,.02),(-.13,.05),(0,.35),(.3,1.,ease_out)]),white=keys(u_,[(0,.6),(.5,.1)]),spill=1.4)
    L=hell(); Q.circle(S,t,HITT); gags.broom(S,1905,860,150,t,'sweep',heap='gold',flip=True,bright=.95)
    if u_>=0:
        rings(S,u_,S.wild,TX,TY,rate=100,life=.85,h=(30,1000),black=(0,1),light=L,start=.05,seed=3); Q.shards(S,u_,cover=False)
    if p<HITT-1e-6:
        k,dx,kc=pick(p,[(0,(1.,0,1.)),(.125,(1.,0,1.)),(.25,(1.012,-6,1.12)),(.375,(1.028,8,1.35)),(.5,(1.05,-9,1.75))]); S.sprite(C_+'s09end.png',5+dx,-84,w=1600*k,bright=pick(p,[(0,1.),(.25,1.05),(.375,1.10),(.5,1.18)])); Q.column(S,kc,1600*k,5+dx,br=1+.12*(kc-1)); Q.cracks(S,p)
    else:
        # he and the top of his tower, torn off, fly up at us: he is the largest thing in the air and never leaves the picture
        if u_<.25: Q.column(S,2.3+3*u_,1680,o=1. if u_<.125 else .55)
        i=min(9,int((p-HITT)*8+.01)); cx,cy,h,r=((-185,-62,392,-6),(-150,-140,500,-10),(-130,-200,650,-16),(-140,-215,820,-22),(-150,-180,1000,-28),(-140,-130,1180,-34),(-110,-80,1340,-41),(-60,-40,1480,-50),(0,0,1620,-60),(60,40,1760,-71))[i]
        tx,ty,w,tr=((0,112,630,-2),(50,95,660,8),(150,70,690,18),(260,70,770,29),(390,90,860,41),(540,130,960,54),(710,190,1070,68),(890,260,1190,82),(1080,340,1300,96),(1270,420,1420,110))[i]
        with CF.lit_by(S,T):
            with Q.turned(S,tx,ty,tr): Q.torn_top(S,tx,ty,w,lambda:[Q.tower(S,tx,ty,w,q,.95) for q in('back','front')])
            a_=math.radians(r); CF.fool(S,cx-h*.5*math.sin(a_),cy+h*.5*math.cos(a_),h,t,'STOP2' if i else 'STOP','shock',flip=True,rot=r,wind=1.,hold=None if i<4 else Q.inhand(-120+14*i,L=.72*h))
            # in s09 it lay on the floor: the blow throws it up after him, turning over, and he catches it
            if i<4: kx,ky,kd,ko=((95,62,84,4),(200,-150,28,9),(200,-330,-28,13),(130,-440,-62,15))[i]; Q.inked(S,lambda:CF._shears(S,(kx,ky),kd,ko,(300,390,480,560)[i]))
    u=(t-1.36)/.39
    if u>0: Q.cover(S,u)
    post(S,expo=1+(.16*math.exp(-u_*5) if u_>=0 else 0))
# ------------------------------------------------ 1b
LAND,SLIP,SNAP,HALT=2.375,2.625,3.875,4.625
def tip(t):
    """the tower tips like a boat when he lands: down on the right, so the Compass slides that way"""
    u=t-LAND; v=step(t)-4.; return 0. if u<0 else 24*math.exp(-u*.85)*math.cos(u*2.1-.30)+pick(v,[(-9,0.),(.5,3.),(.75,-8.),(.875,-11.),(1.,-8.),(1.25,-6.),(1.5,-9.),(1.625,3.)])
ARMS_B=[Q.arm(TX,TY,a,h=(34,h1),w=(56,w1)) for a,h1,w1 in((168,560,420),(222,660,500),(285,560,420),(338,660,500),(24,560,400))]
THIN=[(Q.arm(TX,TY,a,r=(200.,1400.),h=(40,h1),w=(60,w1)),c) for a,h1,w1,c in((254,430,240,0),(2,400,240,1),(146,380,240,2))]          # thinner arms between the five; crews S.T
def front(S,t):
    p=step(t); z=keys(t,[(T1,1.46),(LAND,1.34,ease_out),(3.125,1.34),(3.75,1.03,smooth),(T2,.96)]); S.camera(keys(t,[(T1,0),(LAND,40),(3.125,64),(3.75,0,smooth)]),keys(t,[(T1,20),(LAND,130,ease_out),(3.125,140),(3.75,95,smooth)]),0,z,keys(t,[(T1,-6),(LAND,2.),(3.25,-3.),(4.4,1.5),(T2,3.8)])); shake(S,t,[(LAND,.45),(SNAP,.32)],trem=6)
    sheet(S,.74,.26,.7); S.shader('vec4 image(vec2 p){ return vec4(.06,.02,.07,.12); }',{}); T=hole(S,t,white=.10); shade(S,.74); L=hell()
    rings(S,t,S.small,TX,TY,rate=85,life=1.8,h=(9,62),black=(0,1),light=L,seed=1,keep=(0,170,170),shadow=.2)
    for i,(A,c) in enumerate(THIN): stream(S,t,S.crewx[c],A,rate=6.6,speed=2.7,air=True,light=L,seed=i+31,part=[(0,10,190)],hits=[(LAND,'scatter',.8),(SNAP,'lean',.7)],shadow=.6,edge=.2)
    for i,A in enumerate(ARMS_B): stream(S,t,S.C[i],A,rate=8.4,speed=2.7,air=True,light=L,seed=i+2,part=[(0,10,190)],hits=[(LAND,'scatter',.8),(SNAP,'lean',.7)],shadow=.6,edge=.2)
    Q.gagsfront(S,t,L)
    for n,tw,an,sz in(('kk_ear_and_bear',1.875,205,620),('red_shaggy',2.125,-32,760),(Q.BITE,2.625,172,1000),(Q.RIDE,3.125,-20,900),(Q.CARRY,3.5,-146,860),(Q.EAT,4.875,-30,860),(Q.DRAG,5.25,12,820)): Q.big(S,t,n,tw,an,L,size=sz,cx=TX+250*math.cos(math.radians(an)),cy=TY-70)
    # he
    ro=tip(p); fx,fy=0.,345.
    if p<LAND: u=(p-T1)/(LAND-T1); X,Y=150*(1-u),fy-560*(1-u)**1.15; R=-190*(1-u)
    else: X,Y,R=pick(p-LAND,[(0,0.),(.125,22.),(.25,46.),(.375,66.),(.5,48.),(1.125,40.),(1.25,10.),(1.5,0.),(2.375,-14.),(2.5,-26.),(2.75,-14.)]),fy,0.
    with CF.lit_by(S,T):
        with Q.turned(S,fx,fy+260,ro):
            Q.tower(S,fx,fy-14,640,'back',.86); Q.compass(S,t,fx,fy,SLIP)
            CF.fool(S,X,Y,300,t,[(0,'STOP2'),(LAND,'SIT',1),(2.875,dict(pose='AFTER',hL=(-156,-176),lean=-32,aL=-100),2),(3.5,'HEAD'),(HALT,'STOP',2)],'shock',flip=(LAND<=p<3.45),rot=R,wind=.9,look='up' if p>=4.875 else 'down' if SLIP<=p<3.25 else None,hold=None if p>=SLIP else Q.inhand(-150) if p<LAND else Q.inhand(100,'L',k=.12))
            Q.tower(S,fx,fy-14,640,'front',.86)
    Q.mouth(S,t,SNAP); Q.hook(S,t,L); Q.claw(S,t,4.625); post(S)
# ------------------------------------------------ 1c
HOLD=dict(pose='STOP',zL=3.0,hL=(-176,-272),aL=-10,lean=4,zR=1.9,hR=(150,-214),aR=104,eR=1.); BOW=dict(HOLD,hy=34,head=13,lean=8); UP2=dict(pose='STOP2',hL=(-92,-330),zR=3.0)
def near(S,t):
    """one river of bodies comes straight at his palm, breaks on it, goes over his head and under his arm and closes again behind him"""
    p=step(t); S.camera(keys(t,[(T2,-30),(T3,20)]),0,0,1.03,keys(t,[(T2,-2.5),(T3,1.5)])); shake(S,t,trem=5); L=hell(at=(-760,-60),hz=(20,140,.6)); L['nr']=(260,640,.50)
    S.sprite(S.page_,-760,-40,w=3300*1.35,tint=(.52,.40,.37),sat=.7); T=TR.tear(S,-760,-60,470,t,grow=.75,reach=2.4,ring=0.,arc=0.,amb=(.7,.55,.48)); shade(S,.62,(-760,-60),1900.)
    fk=dict(wind=.9,palm=1.10+.10*max(0,math.sin(p*9.4))+(.14 if 5.75<=p<5.9 else 0),look='right' if 6.25<=p<6.875 else 'up' if 6.875<=p<7.5 else 'left' if p>=7.5 else None,q=dict(hL=(-176+7*math.sin(p*18.8),-272+4*math.sin(p*12))) if p<7.5 else None); fp=[(0,HOLD),(7.25,BOW,1),(7.5,'HEAD',2)]
    part=[(330,-130,270.)]
    far(S,t,S.small,('swarm',420,-250,760,330),n=130,h=(24,60),z=1500,light=L,opacity=.8)
    up=((-800,-60,40,24),(-600,-75,70,84),(-440,-150,110,140),(-340,-340,150,190),(-60,-470,200,250),(330,-500,250,290),(690,-330,230,300),(880,-90,220,330),(1080,40,300,380),(1500,60,420,470)); low=((-800,-60,40,24),(-600,-45,70,84),(-440,40,110,140),(-350,230,150,190),(-60,400,200,250),(420,470,240,290),(720,330,230,300),(890,150,220,330),(1080,60,300,380),(1500,60,420,470))
    stream(S,t,S.pairx[0],up,rate=15,speed=2.9,air=True,light=L,part=part,seed=2,shadow=.6); stream(S,t,S.C[1],up,rate=8,speed=2.9,air=True,light=L,part=part,seed=7,shadow=.6)
    Q.big(S,t,Q.CARRY,6.5,-34,L,size=560,cx=-760,cy=-60,far=2.6,grow=1.1,out=.6,bow=-24)
    Q.gagsnear(S,t,L)
    with CF.lit_by(S,T): g=CF.fool(S,250,690,930,t,fp,[(0,'shock'),(6.875,'worry'),(7.5,'shock')],ret=True,**fk)
    Q.prints(S,t,g); Q.jam(S,t,g,L); Q.splat(S,t,g,L)
    stream(S,t,S.pairx[1],low,rate=19,speed=2.8,air=True,light=L,part=part,seed=5,shadow=.6); Q.wiper(S,t,g,L)
    stream(S,t,S.front_,((-1300,640,60,300),(-300,650,80,330),(500,670,80,350),(1400,650,80,370)),light=L(hz=(1,2,0),nr=(40,340,.62)),rate=2.2,speed=2.0,seed=8,shadow=.6)
    Q.horns(S,t,7.25); post(S)
# ------------------------------------------------ 1d
TO_=dict(pose='STOP',hL=(-150,-300),aL=-22,lean=12,fw=.24,sk=16)          # palm out to one after the other: the angel (right)
ARMS_D=[Q.arm(TX,TY,a,r=(190.,2350.),h=(38,h1),w=(74,w1),turn=64) for a,h1,w1 in((160,660,500),(212,770,560),(262,660,480),(318,770,560),(10,660,500),(42,540,380))]
THIN_D=[(Q.arm(TX,TY,a,r=(230.,2350.),h=(46,h1),w=(80,w1),turn=64),c) for a,h1,w1,c in((237,520,300,0),(344,520,300,1))]
def whole(S,t):
    """fast back to the whole page, then slowly nearer again while the guests become larger and larger"""
    p=step(t); S.camera(0,keys(t,[(T3,150),(9.,100,ease_out),(T4,40)]),0,keys(t,[(T3,.84),(8.75,.485,ease_out),(9.8,.485),(T4,.57,smooth)]),keys(t,[(T3,5.),(T4,-4.)])); shake(S,t,trem=5+3*max(0,(t-10.4))); L=hell(hz=(30,210,.62)); L['nr']=(520,1500,.50)
    sheet(S,.70,.42,.55); T=hole(S,t,white=.14); shade(S,.50,r=2300.); way=Q.makeway(t)+[(40,300,400),(-1250,960,230),(520,520,260 if p<10. else 1),(-1490,800,250 if p<9.4 else 1)]; LE=hell(hz=(1,2,0)); LE['nr']=(1e4,2e4,0)
    rings(S,t,S.small,TX,TY,rate=60,life=2.2,h=(18,74),spread=(1.1,3.2),black=(0,1),light=L,seed=9,keep=(60,330,270),shadow=.3)
    for i,(A,c) in enumerate(THIN_D): stream(S,t,S.crewx[c],A,rate=3.6,speed=2.3,air=True,light=L,seed=i+41,part=way,shadow=.6,edge=.2)
    for i in range(5): stream(S,t,S.C[i],ARMS_D[i],rate=6.6,speed=2.3,air=True,light=L,seed=i+3,part=way,shadow=.6,edge=.2)
    islands(S,t,Q.TAB,S.jobs,light=LE); Q.overedge(S,t,LE); Q.ripper(S,t,LE)
    over=lambda:stream(S,t,S.crewx[2],ARMS_D[5],rate=5,speed=2.3,air=True,light=L,seed=26,part=[(40,300,400)],shadow=.6,edge=.2); an=bool(Q.angel_at(t))      # one arm of the wheel runs in front of the great ones, but nobody runs across the angel
    if an: over()
    Q.great(S,t,L)
    if not an: over()
    for n,tw,an,sz in((Q.RIDE,8.625,30,1300),(Q.BITE,9.5,214,1200),(Q.CARRY,10.625,14,1500)): Q.big(S,t,n,tw,an,L,size=sz,grow=1.3)
    fx,fy=40.,600.; ro=pick(p,[(0,0.),(8.625,3.),(8.75,1.5),(9.5,0.),(10.625,3.),(10.75,1.)])
    with CF.lit_by(S,T):
        with Q.turned(S,fx,fy+320,ro):
            Q.tower(S,fx,fy-14,800,'back',.86); Q.stuck(S,fx+236,fy+22,300,0.,lean=-76)
            CF.fool(S,fx-24,fy,680,t,[(0,'STOP2'),(8.75,TO_,2),(10.625,'HEAD',2)],'shock',flip=8.75<=p<10.625,look='up' if p>=10.25 else None,wind=1.1); Q.tower(S,fx,fy-14,800,'front',.86)
    Q.eye_at_lens(S,t); Q.gagswhole(S,t,LE)
    post(S)
def valley_(S,t): Q.below(S,t-T4)
def draw(S,t): (burst if t<T1 else front if t<T2 else near if t<T3 else whole if t<T4 else valley_)(S,t)
