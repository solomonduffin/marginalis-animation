"""s31 / s32: THE WHOLE PAGE FULL OF PAPER DEVILS. (Second state, 27 December 05:35, by order of the director: solid paper, fewer and larger garlands, he stands on their heads and nobody in front of him.) The last picture of s31 is the first of s32: both draw it with this file.

    import sys; sys.path.insert(0,'scenes/s31')          # s32
    import lastpage as LP
    def setup(S): LP.setup(S)
    def draw(S,t): LP.last(S,t)                          # exactly the last picture of s31 (bodies stand still in one pose, only the flames of the hole live on)

last(S,t,face='glee',...)   face='fear': all of them at once change from glee to fear. fool=dict(pose=..,face=..,look=..) other face for him. toss, sway: he is thrown up so high, all six stand so far to one side.  lens_h: how large those get who fly into our face.  frame_k 0..1: the garland of the frame in full green (while it unfolds; 0 in the last picture) and the near demons less dark.  pull=(a,b) 0..1: one paper devil on each side climbs up and tugs at his gown.   behind=fn: painted between the hole and the tower (the many-headed one). fool=False: without him.
scene(S,t,b,...)            everything with its own switches, used by s31: b = the clock of all bodies (b=END: the last pose), cam=(x,y,zoom,roll).
   jokes: the three running gags on the skin; lens: until when demons fly into our face (seconds).
   border frame tower_ near: how many devils are unfolded in each garland (None = all of them, 0 = none; near 0..1). N = numbers of all. lift 0..1: he is up on the heads of the five carriers. rings_, wrap: no longer drawn (they made a haze over the hole), accepted so that old calls work.   crowd 0..1 the other demons.   odds: every fourth or fifth in the garlands does something of his own (only while they move, see odd()).   joke: the clock of the running gags.   act 'march'|'stop'.
   calm 0..1: the painted scrolls and the other demons step back (a third less contrast and light), so that he and the green ones lead.  keep_r: no small demons in this circle round him.  big: the tallest of the second rush.  garland=dict(shift=..,bounce=..): how the bow round the tower moves.   All of these: the default is the last picture.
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
KINDS=('wave','scratch','back','step','lost')          # what every fourth or fifth in a garland does while the others march
@contextlib.contextmanager
def odd(p,seed=0,rev=False,on=True):
    """while this is open, PD.chain draws every fourth or fifth devil doing something of his own: wave = lets go and waves to us, scratch = scratches his cheek, back = has turned round, we see the bare paper, step = dances against the beat and too high, lost = stands with his hook and his arm down, nobody holds his hand. p: the clock of the bodies, seed: which one begins, rev: count from the other end (for a chain that grows at its beginning).
    In the last picture nobody does it: there all of them stand in one pose."""
    if not on: yield; return
    old=PD._strip; hb=int(p*4+.01)%2; q8=int(p*8+.01)%2; ix=PD.POSES.index; fx=PD.FACES.index
    def strip(K,U,V,h,n,acts,faces,i0=0):
        Q=old(K,U,V,h,n,acts,faces,i0)
        for i in range(n):
            j=n-1-i if rev else i
            if j%9 not in(2,6): continue
            kind=KINDS[(2*(j//9)+(j%9==6)+seed)%5]; a,b=[list(v) for v in Q[2*i:2*i+2]]; O=K[2*i+1]; e=U[2*i+1]; ro=0.; hop=0.
            if faces[i]==fx('wrong'): continue
            if kind=='wave': b[3]=ix('liftA' if hb else 'stand'); a[3]=ix('stand'); ro=-14 if hb else -5
            elif kind=='scratch': b[3]=ix('cower'); a[3]=ix('stand'); b[4]=a[4]=fx('busy'); ro=14 if q8 else 9
            elif kind=='back': a[0],a[1],a[2],b[0],b[1],b[2]=a[0][:,::-1],.5,.5+V.half,b[0][:,::-1],.5-V.half,.5; ro=5 if hb else -5
            elif kind=='step': a[3]=b[3]=ix('stepR' if acts[i]=='stepL' else 'stepL'); ro=20 if hb else -20; hop=.17 if q8 else .07
            else: a[3]=b[3]=ix('still'); a[4]=b[4]=fx('busy'); ro=-15; hop=-.03
            c_,s_=math.cos(math.radians(ro)),math.sin(math.radians(ro)); M=np.array([[c_,s_,0],[-s_,c_,0],[0,0,1.]])
            for v in(a,b): v[0]=(np.asarray(v[0])-O)@M+O+e*hop*h
            Q[2*i],Q[2*i+1]=tuple(a),tuple(b)
        return Q
    PD._strip=strip
    try: yield
    finally: PD._strip=old
def slide(which,b):
    """where the garland of the frame / of the border stands at the time b, without the jump by one devil that nobody sees while the ring is closed: (shift, step per devil, path)"""
    if which=='frame': P=LF/NF; return LF+(-48.*END)%P-P+48.*(END-b),P,F_
    P=LB/NB; return LB+(60.*END)%P-60.*(END-b),P,B_
def crease(which,i,b):
    """stage position of the crease (at the ground line) of devil i"""
    sh,P,A=slide(which,b); d=np.r_[0,np.cumsum(np.hypot(*np.diff(A,axis=0).T))]; c=sh+(i+.5)*P; return float(np.interp(c,d,A[:,0])),float(np.interp(c,d,A[:,1]))
def nearest(which,x,y,b): return min(range(NF if which=='frame' else NB),key=lambda i:math.dist(crease(which,i,b),(x,y)))
def lifter(S,x,y,h,t,sq=1.,act='lift',face='glee',rot=0.,rate=1.,**k):
    """one of those who carry him. sq: 1 = he stands as PD.devil draws him; .5 deep in his knees, 1.1 stretched for the throw. The paper gives in and becomes broader"""
    V_=PD._load(S); a,up=PD._pose(act,t,0,None,rate); w=PD.halfwidth(h)*(1+.45*(1-sq)); f=math.radians(16); K=np.array([[-w*math.cos(f),0,w*math.sin(f)*.5],[0,0,-w*math.sin(f)*.5],[w*math.cos(f),0,w*math.sin(f)*.5]])
    if act in('walk','lift'): rot=rot+(3.2 if a.endswith(('A','L')) else -3.2); y=y-up*.022*h
    Q=PD._strip(K,np.repeat(np.array([[0,-1.,0]]),3,0),V_,h,1,[a],[PD._face(face,0,None)]); M=PD._rot(0,0,rot); PD._draw(S,[(PD._proj((P*np.array([1,sq,1]))@M.T,(x,y),0.),*q) for P,*q in Q],**k)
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
def shears_in(S,op=50.,dr=-30.,k=215.,H_=FH):
    """hold= for CF.fool: the open Compass in his front fist, the points up"""
    return lambda f:CF._shears(S,(f['L'][0]-.012*H_,f['L'][1]-.030*H_),dr,op,k*H_/372.)
def gagset(S,b,L,lit=.95,j=None):
    """three running jokes on the bare skin between the two garlands: the umbrella feels for rain (it is snippets, dry) and opens for the first time; the devil holds his door for all of them though they could go round it; one takes himself out of the chain and looks under the green cloth. j: the clock of what happens only once (None = b)"""
    j=b if j is None else j
    k=dict(bright=lit); s='dry' if j<16.25 else 'open' if j<17. else 'turn'; gags.umbrella(S,-1130,905,250,b,s,u=clamp((j-16.25)/.5) if s=='open' else None,**k)
    x=1090.; PD.chain(S,[(x-260,902),(x+640,902)],9,150,b,open=9,anchor=0.,shift=-34*((b*1.2)%(2*PD.halfwidth(150)*.974/34)),act='march' if b<END else 'stop',face='glee',bright=.95,shadow=.4); gags.door(S,x,915,215,b,'hold',**k)
    u=pick(j,[(0,0.),(15.75,.35),(15.875,.8),(16.,1.),(17.,.5),(17.125,0.)]); gags.cloth(S,-790,905,215,b,'lift' if u else 'stand',u=u if u else None,**k)
    if j<18.6: PD.devil(S,-630 if j<17.25 else -630+120*(j-17.25),905,170,b,act='stand' if j<17.25 else 'walk',face='busy',rot=-9 if .3<u else 0,shadow=.4,bright=lit)
def scene(S,t,b,act='march',face='glee',border=None,frame=None,tower_=None,rings_=None,near=1.,lift=1.,wrap=None,crowd=1.,jokes=True,run=True,lens=0.,cam=(0,80,.4655,0.),fool=None,behind=None,dim=1.,shears=52.,hits=(),trem=0.,extra=None,white=.05,toss=0.,sway=0.,lens_h=1500,frame_k=0.,pull=None,arms_stop=16.9,frame_mid=None,border_mid=None,sq=1.,come=None,lens_nr=(600,1300,.25),fool_dx=0.,nr=None,calm=0.,keep_r=330,big=620,garland=None,odds=False,joke=None):
    """see the top of this file"""
    b=min(step(b),END); S.camera(cam[0],cam[1],0,cam[2],cam[3])
    if hits or trem: shake(S,t,list(hits),trem=trem)
    L=hell(nr=(260,800,.72-.70*frame_k if nr is None else nr),**(dict(key=tuple(v*(1-.40*calm) for v in(1.50,1.36,1.28)),sat=1.08-.22*calm,con=1.08-.16*calm) if calm>0 else {})); S.sprite(S.lp_table,0,80,w=5600,bright=.28,tint=(1.,.86,.80)); d=.95*dim; S.sprite(S.lp_page,HX,HY,w=3300,shadow=.8,shadow_off=(20,34),shadow_blur=50,tint=(d*1.20,d*1.0,d*.86),sat=.72-.18*calm,flat=.16+.30*calm,flatcol=tuple(lerp(a_,b_,calm) for a_,b_ in zip((.80,.72,.57),(.60,.50,.46))))
    T=TR.tear(S,HX,HY,HR,t,grow=1.,reach=2.7,arc=1.,ring=0.,amb=(.80,.66,.56),spill=1.,white=white)
    if behind: behind(T)
    if crowd>0:
        FL.rings(S,b,S.lpS,HX,HY,rate=70*crowd,life=2.0,h=(14,70),spread=(1.1,2.6),black=(0,1),light=L,seed=9,keep=(TX_,150 if keep_r<=330 else -60,keep_r),shadow=.3)
        for i,A in enumerate(ARMS): stream(S,b,S.lpC[i],A,rate=4.2*crowd,speed=2.3,air=True,light=L,seed=i+3,part=[(TX_,200,430)],shadow=.6,edge=.2,tint=(1+.35*frame_k,)*3)
    stop=act=='stop'; pd=dict(act=act,face=face); q=lambda v,n:n if v is None else min(v,n)
    st=60.*b                          # the outer one runs to the right, the inner one against it
    def from_(which,m):          # while it grows out of his cut: from devil m to both sides
        if m is None: return dict(anchor=0.,shift=LF+(-st*.8)%(LF/NF)-LF/NF if which=='frame' else LB+st%(LB/NB))
        sh,P,_=slide(which,b); return dict(anchor=0.,side='both',mid=m,shift=sh+(m+.5)*P,pad=0)
    alive=lambda sd:odd(b,sd,on=odds and not stop)          # s31: every fourth or fifth does something of his own
    if q(frame,NF)>0:
      with alive(0): solid(S,lambda **l:PD.chain(S,F_,NF,HF,b,open=q(frame,NF),hidden=BEHIND_F,up='path',**from_('frame',frame_mid),**{**dict(shadow=.75,shadow_off=(12,17),bright=lerp(.90,1.06,frame_k),tint=tuple(lerp(a_,b_,frame_k) for a_,b_ in zip(OLD,GREEN))),**l},**pd),5.)
    if q(border,NB)>0:
      with alive(2): solid(S,lambda **l:PD.chain(S,B_,NB,HB,b,open=q(border,NB),hidden=BEHIND_B,up='path',**from_('border',border_mid),**{**dict(shadow=.75,shadow_off=(16,24),bright=1.0,tint=GREEN),**l},**pd),6.)
    for i,A in enumerate(ARMS if crowd>0 else ()): stream(S,b,S.lpR[i%3],[(x+90,y-60,w,min(h,big)) for x,y,w,h in A],rate=2.6,speed=2.5,air=True,light=L,seed=i+23,part=[(TX_,200,430)],shadow=.6,edge=.2,stop=arms_stop,tint=(1+.35*frame_k,)*3)          # the last of the great rush: then the paper has the page
    if run:
        for i,s_ in enumerate((-1,1)): stream(S,b,S.lpR[i],[(TX_+s_*330,1010,150,170),(TX_+s_*1100,1060,150,215),(TX_+s_*2300,1130,200,300)],rate=4.2,speed=2.6,light=hell(hz=(1,2,0)),seed=11+i,shadow=.5,stop=17.)
    if jokes: gagset(S,b,L,j=joke)
    if lens: FL.rings(S,b,S.lpR[2],HX,HY,rate=17,stop=lens,life=1.15,h=(30,lens_h),spread=(.9,1.9),black=(0,1),light=hell(hz=(1,2,0),nr=(300,900,.8) if lens_h>900 else lens_nr),seed=5,keep=(TX_,180,470),shadow=.5)
    if extra: extra(L)
    no=q(tower_,NT); up=LH*lift*sq; hop=.022*LH*(1 if int(b*4)%2 else -1)*(0 if stop or lift<=0 else 1)
    with S.group(keep=True) as g:
        tower(S,'back'); tower(S,'front')
        if fool is not False:          # nobody stands in front of him: first those who carry, then he, red and whole, on their heads
            for i in ((0,4,1,3,2) if come is not None else ()): v=clamp(come*1.35-.12*abs(i-2)); x=TX_+(i-2)*lerp(215,128,v); solid(S,lambda **l:lifter(S,x,FY+lerp(330,6,v)+(4 if i%2 else 14),LH,b+.25*(i%2),act='walk' if v<1 else 'lift',face='busy' if v<1 else face,**{**dict(shadow=.6,tint=GREEN,bright=1.05),**l}),4.5)
            for i in ((0,4,1,3,2) if lift>0 else ()): x=TX_+sway+(i-2)*128; solid(S,lambda **l:PD.devil(S,x,FY+6+(4 if i%2 else 14),LH*max(lift,.05),b,act='lift',face=face,fold=16,**{**dict(shadow=.6,tint=GREEN,bright=1.05),**l}) if sq==1. else lifter(S,x,FY+6+(4 if i%2 else 14),LH,b,sq,face=face,**{**dict(shadow=.6,tint=GREEN,bright=1.05),**l}),4.5)
            for sd,v in zip((-1,1),pull or ()):          # two have climbed up and tug at his gown, one on each side
                if v>0: x=TX_+sd*(360-115*v); solid(S,lambda **l:PD.devil(S,x,FY+14+90*(1-v),LH*.98,b,act='stand' if v>=1 else 'walk',face=face,flip=sd>0,rot=sd*(7+5*(int(b*4+(sd>0))%2)),**{**dict(shadow=.6,tint=GREEN,bright=1.05),**l}),4.5)
            f={**dict(pose='WRAPPED',face='shock',look=None),**(fool or {})}; po,fa=f.pop('pose'),f.pop('face')
            if po=='WRAPPED': f={**dict(hold=shears_in(S,shears),wind=.7),**f,'q':{**HELD,**f.get('q',{})},'rot':f.get('rot',4*math.sin(b*5)*(0 if stop else 1))}
            CF.fool(S,TX_+sway+fool_dx,FY-up*.865+hop*(toss<=0)-toss,FH,b,po,fa,**f)
    TR.lit(S,g,T,k=.8,amb=(1.08,1.04,1.02),rim=5.,dark=.10)
    if no>0:
      with alive(3): solid(S,lambda **l:PD.chain(S,RING,NT,HR_,b,open=None if no>=NT else no,side='both',anchor=.5,wrong=NT//2+1,**{**dict(shift=0 if stop else 26*math.sin(b*2.4)),**(garland or {}),**dict(shadow=.8,shadow_off=(14,20),bright=1.08,tint=GREEN),**l},**pd),7.)
    if near>0:
      with alive(1): solid(S,lambda **l:PD.chain(S,NEAR,NN,HN,b,open=NN*near if near<1 else None,side='both',anchor=.5,**{**dict(shadow=.8,shadow_off=(16,24),bright=.92,tint=GREEN),**l},**pd),9.)
    post(S); return T
CAM=(0.,80.,.4655,0.)
def last(S,t,face='glee',**k): return scene(S,t,END,act='stop',face=face,cam=CAM,**k)
