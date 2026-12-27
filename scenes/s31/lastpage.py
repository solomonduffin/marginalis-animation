"""s31 / s32: THE WHOLE PAGE FULL OF PAPER DEVILS. (Second state, 27 December 05:35, by order of the director: solid paper, fewer and larger garlands, he stands on their heads and nobody in front of him.) The last picture of s31 is the first of s32: both draw it with this file.

    import sys; sys.path.insert(0,'scenes/s31')          # s32
    import lastpage as LP
    def setup(S): LP.setup(S)
    def draw(S,t): LP.last(S,t)                          # exactly the last picture of s31 (bodies stand still in one pose, only the flames of the hole live on)

last(S,t,face='glee',...)   face='fear': all of them at once change from glee to fear. fool=dict(pose=..,face=..,look=..) other face for him. behind=fn: painted between the hole and the tower (the many-headed one). fool=False: without him.
scene(S,t,b,...)            everything with its own switches, used by s31: b = the clock of all bodies (b=END: the last pose), cam=(x,y,zoom,roll).
   jokes: the three running gags on the skin; lens: until when demons fly into our face (seconds).
   border frame tower_ near: how many devils are unfolded in each garland (None = all of them, 0 = none; near 0..1). N = numbers of all. lift 0..1: he is up on the heads of the five carriers. rings_, wrap: no longer drawn (they made a haze over the hole), accepted so that old calls work.   crowd 0..1 the other demons.   act 'march'|'stop'.
Units: those of kit/page.py, as in s26: page 3300 x 2320, middle (0,80); the hole at (0,80) r 370 grown to twice; tower top at (TX_,FY)."""
import sys,os,math,contextlib
import numpy as np
from kit import *
from kit.flow import *
from kit import flow as FL, gags, chaosfool as CF, paperdevil as PD, tear as TR
import tune31 as tune
END=20.875                       # the pose of the last three frames of s31
HX,HY,HR=0.,80.,370.             # the hole
TX_,FY,TW=30.,640.,860.          # tower: middle, floor, width
FH=760.; LH=330.                 # he, and those who carry him
WHO='''in_archer hs_yellow_sitter sk_walker kk_frog_lamp div_spotted feather_bird beast_blue jp_ibaraki_flying cn_jar_face griet kk_black_hare strap_head tr_jinn_mauve moth_lady fish_fly in_green_asura fish_bat mouse_moth cn_guard_snake barrel_rider kk_hat_frog pink_crawler kk_flag_goblin div_orange_skirt cock_runner sk_leaf_dancer moon_bird kk_ringstaff_bird rk_headache flame_bowl beast_red bird_goose adze_black in_pink_asura kk_mallet
 vigne_wing cn_leaner sq_saw_right mirror_fan helmet_acrobat hs_grey_dog kk_broom_archer hs_beak_warder div_headstand white_runner fish_dancer kk_rake_lifter tr_jinn_green hs_orange_sifter kasa_walker mason_hat nest_owl fish_yellow lizard_helm sk_lute kk_tub_fanner hat_devil gong_fish cn_table_head div_white_lifter red_ape trumpet_knight'''.split()
# others, so that hardly anybody is there twice: these run along the ground, fly into our face and fill the far crowd
WHO2='''ar_jinn_boar kk_ear_dog vigne_red kk_eye_giant ar_jinn_goat fish_flying sq_red_cap kk_grin_cat cn_handstand egg_fly kk_lute sq_fiddler hat_flying div_akvan_bearer kk_rat_robe jp_kappa_sitting vigne_yellow in_dog_dragon frog_moth kk_tumbler sq_saw_left ball_tumbler jp_small_oni hurdy_gurdy vigne_blue kk_drum_fish cn_rock_lifter moth_miser helm_beak rk_red_seated sk_reader_bow spoon_bird div_yellow_lifter official_funnel fish_riders ar_jinn_hare vigne_green
 kasa_oneleg_open cn_sack_porter round_bird jug_man bagpipe_player sq_ochre_eater frog_dance pot_man helmet_red long_bird fish_boots red_shaggy hood_grin jug_horse potlid_cape snout_bell imp_fork beak_official tortoise_walker stove_cap pegleg_dancer mason_blue red_hound umbrella_fish straw_rider mason_red hat_bird'''.split()
# ------------------------------------------------ the lines on which they stand
def rrect(x0,y0,x1,y1,r,loops=3,n=10):
    """a rectangle with round corners, run through from the middle of the lower side to the right, up, to the left ... (heads look inwards); reversed: heads look outwards"""
    P=[((x0+x1)/2,y1)]
    for cx,cy,a in((x1-r,y1-r,90),(x1-r,y0+r,0),(x0+r,y0+r,-90),(x0+r,y1-r,-180)):
        for i in range(n+1): q=math.radians(a-90*i/n); P.append((cx+r*math.cos(q),cy+r*math.sin(q)))
    return np.array(P*loops+[P[0]])
def _len(P): return float(np.hypot(*np.diff(P,axis=0).T).sum())
def fit(P,h,loops=3):
    """number and exact height, so that the ring closes: the last gives his hand to the first"""
    L=_len(P)/loops; k=2*PD.halfwidth(1.)*math.cos(math.radians(13)); n=round(L/(k*h)); return n,L/(n*k),L
B_=rrect(-1608,-1040,1608,1200,345); F_=rrect(-1014,-592,996,588,90)[::-1]
NB,HB,LB=fit(B_,250); NF,HF,LF=fit(F_,190)
# the garland round the tower: one bow in front of it, everybody shows us his face; the ends turn away behind the tower. X, Y, Z (towards us = larger: the front one is 560 high)
_a=np.radians(np.linspace(9,171,121)); RING=np.stack([TX_-1180*np.cos(_a),805+175*np.sin(_a),-550*np.sin(_a)],1); HR_=440.
NT=int(round(float(np.linalg.norm(np.diff(RING,axis=0),axis=1).sum())/(2*PD.halfwidth(HR_)*math.cos(math.radians(13))))); NT+=1-NT%2
def _hid(P,L,n,f): d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; q=(np.arange(n)+.5)*L/n+L; return tuple(i for i,(x,y) in enumerate(zip(np.interp(q,d,P[:,0]),np.interp(q,d,P[:,1]))) if f(x,y))
BEHIND_F=_hid(F_,LF,NF,lambda x,y:y>480); BEHIND_B=_hid(B_,LB,NB,lambda x,y:y>1190 and abs(x)<900)          # behind the garland of the tower one would only see legs
N=dict(border=NB,frame=NF,tower=NT,rings=NT,wrap=NT)          # rings and wrap: only so that old calls still work
_x=np.linspace(-2600,2600,81); NEAR=np.stack([_x,2330-1660*(_x/2150)**2,0*_x],1); NN=19; HN=740.          # the nearest, on the table, as high as he is
GREEN=(.93,1.06,.72); OLD=(.98,.93,.62)          # the paper of the tower and the border; that of the frame, a little yellower and darker
def solid(S,fn,w):
    """paper that one cannot see through: a dark line round everybody, w stage units wide, then the chain itself with a hard shadow. fn(**look) draws it"""
    c=list(S.cam); dk=dict(flat=1.,flatcol=(.035,.045,.02),thick=0); fn(**dk)          # the shadow comes once, under the whole chain: otherwise each half throws it on the next
    for a in range(0,360,45): S.cam=[c[0]+w*math.cos(math.radians(a)),c[1]+w*math.sin(math.radians(a)),*c[2:]]; fn(shadow=0,**dk)
    S.cam=c; fn(thick=.6,shadow=0)
# ------------------------------------------------ setup and light
def setup(S):
    tune.on(); S.lpC=[cast(S,names=WHO[i::5]) for i in range(5)]; S.lpR=[cast(S,names=WHO2[i::3]) for i in(0,1,2)]; S.lpS=cast(S,names=WHO+WHO2,size='far'); S.lp_page=S.tex('assets/plates/s26/page.jpg'); S.lp_table=S.tex('research/raw/book/table_wood_worn.jpg')
    for q in('back','front'): S.tex(f'assets/cut/s10/tower_{q}.png')
    PD._load(S); CF._load(S)
def hell(at=(HX,HY),hz=(20,150,.62),**k):
    L=night(**{**dict(amb=(.40,.36,.46),key=(1.50,1.36,1.28),key2=(0,0,0),unify=.03,sat=1.08,tone=(1.0,.98,.97),rim=(3.4,2.7,3.3),fog=(.66,.54,.66),at=at,con=1.08),**k}); L['hz']=hz; L['nr']=(260,800,.72); return L
def post(S,**k): S.post.update(**{**dict(vig=.42,vcol=(.12,.05,.06),bloom=.45,paper=.32,contrast=1.06,sat=1.06),**k})
@contextlib.contextmanager
def turned(S,x,y,ro):
    c0=list(S.cam); a=math.radians(ro); O=np.array([x,y],float); d=np.array(c0[:2])-O; n=O+np.array([[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]])@d; S.cam=[n[0],n[1],c0[2],c0[3],c0[4]+ro]
    try: yield
    finally: S.cam=c0
def arm(a1,turn=64.,r=(230.,2350.),h=(40.,560.),w=(60.,420.)):
    o=[]
    for i in range(6): s=i/5; q=r[0]*(r[1]/r[0])**s; a=math.radians(a1-turn*(1-s)); o.append((HX+q*math.cos(a)*1.22,HY+q*math.sin(a)*.86,w[0]*(w[1]/w[0])**s,h[0]*(h[1]/h[0])**s))
    return tuple(o)
ARMS=[arm(a,h=(40,h1),w=(60,w1)) for a,h1,w1 in((168,620,420),(262,560,420),(330,520,360),(20,620,420),(120,560,360))]
def tower(S,part,d=.9): S.sprite(f'assets/cut/s10/tower_{part}.png',TX_,FY-16,scale=TW/1584.,anchor=(.5,.245),tint=(d*1.05,d*.92,d*.98),contrast=1.06,sat=.95,shadow=.5,shadow_off=(8,10),shadow_blur=16)
HELD=dict(lean=9,head=7,hy=4,hx=6,hL=(-98,-344),LH='fist',zL=1.7,aL=-10,hR=(92,-356),RH='palm',zR=2.7,aR=14,fL=(-62,-16),fR=(52,-2),tL=-26,fw=.10,sk=10,crest=16)          # the open shears high in one fist, the other palm: stop
def shears_in(S,op=50.,dr=-30.,k=215.):
    """hold= for CF.fool: the open Compass in his front fist, the points up"""
    return lambda f:CF._shears(S,(f['L'][0]-.012*FH,f['L'][1]-.030*FH),dr,op,k*FH/372.)
def gagset(S,b,L,lit=.95):
    """three running jokes on the bare skin between the two garlands: the umbrella feels for rain (it is snippets, dry) and opens for the first time; the devil holds his door for all of them though they could go round it; one takes himself out of the chain and looks under the green cloth"""
    k=dict(bright=lit); s='dry' if b<16.25 else 'open' if b<17. else 'turn'; gags.umbrella(S,-1130,905,250,b,s,u=clamp((b-16.25)/.5) if s=='open' else None,**k)
    x=1090.; PD.chain(S,[(x-260,902),(x+640,902)],9,150,b,open=9,anchor=0.,shift=-34*((b*1.2)%(2*PD.halfwidth(150)*.974/34)),act='march' if b<END else 'stop',face='glee',bright=.95,shadow=.4); gags.door(S,x,915,215,b,'hold',**k)
    u=pick(b,[(0,0.),(15.75,.35),(15.875,.8),(16.,1.),(17.,.5),(17.125,0.)]); gags.cloth(S,-790,905,215,b,'lift' if u else 'stand',u=u if u else None,**k)
    if b<18.6: PD.devil(S,-630 if b<17.25 else -630+120*(b-17.25),905,170,b,act='stand' if b<17.25 else 'walk',face='busy',rot=-9 if .3<u else 0,shadow=.4,bright=lit)
def scene(S,t,b,act='march',face='glee',border=None,frame=None,tower_=None,rings_=None,near=1.,lift=1.,wrap=None,crowd=1.,jokes=True,run=True,lens=0.,cam=(0,80,.4655,0.),fool=None,behind=None,dim=1.,shears=52.,hits=(),trem=0.,extra=None,white=.05):
    """see the top of this file"""
    b=min(step(b),END); S.camera(cam[0],cam[1],0,cam[2],cam[3])
    if hits or trem: shake(S,t,list(hits),trem=trem)
    L=hell(); S.sprite(S.lp_table,0,80,w=5600,bright=.28,tint=(1.,.86,.80)); d=.95*dim; S.sprite(S.lp_page,HX,HY,w=3300,shadow=.8,shadow_off=(20,34),shadow_blur=50,tint=(d*1.20,d*1.0,d*.86),sat=.72,flat=.16,flatcol=(.80,.72,.57))
    T=TR.tear(S,HX,HY,HR,t,grow=1.,reach=2.7,arc=1.,ring=0.,amb=(.80,.66,.56),spill=1.,white=white)
    if behind: behind(T)
    if crowd>0:
        FL.rings(S,b,S.lpS,HX,HY,rate=70*crowd,life=2.0,h=(14,70),spread=(1.1,2.6),black=(0,1),light=L,seed=9,keep=(TX_,150,330),shadow=.3)
        for i,A in enumerate(ARMS): stream(S,b,S.lpC[i],A,rate=4.2*crowd,speed=2.3,air=True,light=L,seed=i+3,part=[(TX_,200,430)],shadow=.6,edge=.2)
    stop=act=='stop'; pd=dict(act=act,face=face); q=lambda v,n:n if v is None else min(v,n)
    st=60.*b                          # the outer one runs to the right, the inner one against it
    if q(frame,NF)>0: solid(S,lambda **l:PD.chain(S,F_,NF,HF,b,open=q(frame,NF),hidden=BEHIND_F,up='path',anchor=0.,shift=LF+(-st*.8)%(LF/NF)-LF/NF,**{**dict(shadow=.75,shadow_off=(12,17),bright=.90,tint=OLD),**l},**pd),5.)
    if q(border,NB)>0: solid(S,lambda **l:PD.chain(S,B_,NB,HB,b,open=q(border,NB),hidden=BEHIND_B,up='path',anchor=0.,shift=LB+st%(LB/NB),**{**dict(shadow=.75,shadow_off=(16,24),bright=1.0,tint=GREEN),**l},**pd),6.)
    for i,A in enumerate(ARMS if crowd>0 else ()): stream(S,b,S.lpR[i%3],[(x+90,y-60,w,h) for x,y,w,h in A],rate=2.6,speed=2.5,air=True,light=L,seed=i+23,part=[(TX_,200,430)],shadow=.6,edge=.2,stop=16.9)          # the last of the great rush: then the paper has the page
    if run:
        for i,s_ in enumerate((-1,1)): stream(S,b,S.lpR[i],[(TX_+s_*330,1010,150,170),(TX_+s_*1100,1060,150,215),(TX_+s_*2300,1130,200,300)],rate=4.2,speed=2.6,light=hell(hz=(1,2,0)),seed=11+i,shadow=.5,stop=17.)
    if jokes: gagset(S,b,L)
    if lens: FL.rings(S,b,S.lpR[2],HX,HY,rate=17,stop=lens,life=1.15,h=(30,1500),spread=(.9,1.9),black=(0,1),light=hell(hz=(1,2,0),nr=(300,900,.8)),seed=5,keep=(TX_,180,470),shadow=.5)
    if extra: extra(L)
    no=q(tower_,NT); up=LH*lift; hop=.022*LH*(1 if int(b*4)%2 else -1)*(0 if stop or lift<=0 else 1)
    with S.group(keep=True) as g:
        tower(S,'back'); tower(S,'front')
        if fool is not False:          # nobody stands in front of him: first those who carry, then he, red and whole, on their heads
            for i in ((0,4,1,3,2) if lift>0 else ()): x=TX_+(i-2)*128; solid(S,lambda **l:PD.devil(S,x,FY+6+(4 if i%2 else 14),LH*max(lift,.05),b,act='lift',face=face,fold=16,**{**dict(shadow=.6,tint=GREEN,bright=1.05),**l}),4.5)
            f={**dict(pose='WRAPPED',face='shock',look=None),**(fool or {})}; po,fa=f.pop('pose'),f.pop('face')
            if po=='WRAPPED': f={**dict(hold=shears_in(S,shears),wind=.7),**f,'q':{**HELD,**f.get('q',{})},'rot':f.get('rot',4*math.sin(b*5)*(0 if stop else 1))}
            CF.fool(S,TX_,FY-up*.865+hop,FH,b,po,fa,**f)
    TR.lit(S,g,T,k=.8,amb=(1.08,1.04,1.02),rim=5.,dark=.10)
    if no>0: solid(S,lambda **l:PD.chain(S,RING,NT,HR_,b,open=None if no>=NT else no,side='both',anchor=.5,shift=0 if stop else 26*math.sin(b*2.4),wrong=NT//2+1,**{**dict(shadow=.8,shadow_off=(14,20),bright=1.08,tint=GREEN),**l},**pd),7.)
    if near>0: solid(S,lambda **l:PD.chain(S,NEAR,NN,HN,b,open=NN*near if near<1 else None,side='both',anchor=.5,**{**dict(shadow=.8,shadow_off=(16,24),bright=.92,tint=GREEN),**l},**pd),9.)
    post(S); return T
CAM=(0.,80.,.4655,0.)
def last(S,t,face='glee',**k): return scene(S,t,END,act='stop',face=face,cam=CAM,**k)
