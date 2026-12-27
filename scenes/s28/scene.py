"""s28 THRESHING DAY AND THE NIGHT PARADE (version 3, new). 14.0 s.
  3a 0      the November yard of s23, dead still. Red beats .5, blue 1.25, red 2.0; at 2.5 something answers from below. They look at each other
  3b 3.5    nearer. Blue beats once more, very politely (4.25). The floor breathes, rises, 5.0 HIT
  3c 5.25   the giant head stands in the floor. The man in red hits it on the nose, which helps nothing; the woman feeds it, as every day; it chews. Hell flies up behind it
  3d 9.25   the night parade of Japan comes out of the barn, the tools of the yard get up and join; a black div lifts the man in blue by the belt; he goes on threshing in the air
  3e 12.0   the sow runs for her life, a devil on her back facing backwards, until her snout fills the frame
set28.py = the things, paint.py + bake_*.py = the pictures."""
import sys,os,importlib.util as iu; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from set28 import *
from set28 import _s as _y
from kit import flow as FL
_t=iu.spec_from_file_location('tune26','scenes/s26/tune.py'); tune=iu.module_from_spec(_t); _t.loader.exec_module(tune)
DUR=14.; T1,T2,T3,T4=3.5,5.25,9.25,12.; HITT=5.
AIR='''moth_lady fish_fly jp_ibaraki_flying feather_bird fish_bat sword_fish mouse_moth fish_flying trumpet_knight bird_goose magpie_fall spoon_bird sk_walker kk_black_hare helmet_acrobat rk_headache frog_belly div_headstand
 tr_jinn_mauve helmet_red cock_runner lizard_fall fish_yellow in_archer flame_bowl kk_frog_lamp globe_woman hat_bird vigne_wing moon_bird div_spotted lute_walker hat_devil claw_black fish_dancer nose_plank cn_leaner red_climber mirror_fan ball_tumbler beast_blue'''.split()
GROUND='''in_pink_asura hs_orange_sifter kk_ear_dog helm_beak strap_head deer_man kk_flag_goblin tr_jinn_green pegleg_dancer griet beast_red kk_hat_frog cn_guard_snake mason_hat div_white_lifter knife_hat_crawler sk_leaf_dancer kk_rake_lifter witch_goat hood_grin
 hs_beak_warder kk_mallet fish_mouths adze_black sq_saw_right pink_crawler horn_hunter snail kk_tub_fanner bone_strider in_green_asura cn_jar_face white_runner red_ape kk_ringstaff_bird toad'''.split()
MORE='''hs_yellow_sitter kk_cloth_maple div_orange_skirt barrel_rider official_snout flute_elder cloth_ghost kk_tumbler helmet_beetle star_pilgrim hs_grey_dog kk_eye_giant frog_cross cn_handstand red_blob kasa_oneleg_open cn_table_head jug_horse kk_rat_robe tortoise_walker sq_fiddler back_walker div_akvan_bed crab_riders kk_broom_archer
 egg_frog kk_grin_cat fish_riders vigne_blue nest_owl div_yellow_lifter spiny_crawler sq_saw_left lizard_helm kk_ear_and_bear hood_knife cn_sack_porter gong_fish vigne_green dog_crawler sq_ochre_eater vigne_hook rope_beast kasa_flying_open white_pilgrim sk_lute barrel_devils jug_bird vigne_red pot_man red_hound shield_knight kk_red_blob
 round_bird cn_rock_lifter tub_head sq_drinker flask_crane jp_kappa_sitting fish_walker mask_sack hood_drinker sq_waiter duck_pusher lobster_shell vigne_yellow bowl_beggar cauldron_pair kk_pink_oneeye knife_knight croc_archer teeth_lady snout_bell egg_bird div_akvan_bearer hat_flying umbrella_fish in_archer bagpipe_player red_fishhen
 mace_howler fish_leg mirror_holder shell_fish moth_grinner bird_lady_platter armour_fish straw_rider cape_knife moth_dragon frog_dance beak_hood fish_ladder scythe_knight barrel_crab dish_face plank_porter mason_blue'''.split()
def setup(S_):
    """every arm of the crowd has a crew of its own, so that no two of a kind stand side by side"""
    tune.on(); setup28(S_); par=('kk_frog_lamp kk_drum_fish kk_flag_goblin lute_walker strap_head mirror_fan stove_cap potlid_cape kasa_walker kk_ear_dog kk_hat_frog pegleg_dancer owl_small horn_hunter adze_black').split(); have=FL.index(); seen=set(); ALL=[n for n in AIR+GROUND+MORE if n in have and n not in par and not(n in seen or seen.add(n))]
    fly=[n for n in ALL if have[n]['gait'] in('fly','fall','run')]; go=[n for n in ALL if n not in fly]; k=max(0,(len(ALL)//2-len(fly))); fly+=go[1::3][:k]; go=[n for n in go if n not in fly]
    S_.air=[cast(S_,names=fly[i::3]) for i in range(3)]; S_.gr=[cast(S_,names=go[i::3]) for i in range(3)]; S_.small=cast(S_,names=AIR+GROUND,size='far'); S_.fr=[cast(S_,names=n.split()) for n in('sq_antler_big globe_woman harp_skull div_white_lifter hat_bird','frog_cross gryllos_cup ball_tumbler face_handstand hook_black')]; gags.setup(S_,'nest umbrella cloth goose official queue')
from set28 import setup as setup28
# ================================================================ 3a
RED_A=[(0,'rest'),(.125,'lift2'),(.25,'high'),(.375,'down'),(.5,'hit'),(.625,'rest'),(1.375,'lift1'),(1.5,'lift2'),(1.625,'high'),(1.75,'high2'),(1.875,'down'),(2.,'hit'),(2.125,'rest'),(2.75,'look1')]
BLUE_A=[(0,'high'),(1.,'high2'),(1.125,'down'),(1.25,'hit'),(1.375,'rest'),(2.875,'look1')]
def eyesdark(S,n):
    """in the dark of the barn: one pair of eyes, after every blow two more"""
    L=[(2036,828,1.),(2030,900,.8),(2046,776,.75),(2172,800,1.),(2034,964,.9),(2182,868,.8),(2110,764,.7)][:n]
    def f(c):
        for i,(x,y,s) in enumerate(L):
            for d in(-8,8): c.drawOval(skia.Rect.MakeXYWH(x+d*s-5*s,y-4.2*s,10*s,8.4*s),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.98,.82,.36,1))); c.drawOval(skia.Rect.MakeXYWH(x+d*s-1.6*s,y-3.6*s,3.2*s,7.4*s),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.06,.03,.03,1)))
    Y.ink(S,f,('eyes28',n),(2014,750,2200,1007),860)
def listener(S,p):
    """one of the pigs does not eat: it lies with its ear flat on the ground"""
    up=p>=2.5; x,y,w,h=S.y23.LJ['pigD_h0']; Y.shadow(S,2235,1752,330,.36,20,60)
    Y.lay(S,S.y23.live['pigD_h1'],x+24,y,Y.A(0 if up else 10,2140,1700,0,18 if up else 44),z=60,crop=(0,0,1,.80 if up else .70))
    r=np.random.RandomState(6); q=[(2100+i*7.2+r.uniform(-5,5),1742+r.uniform(-7,9),-90+r.uniform(-70,70),r.uniform(16,34),r.randint(4),False) for i in range(44)]; Y.ink(S,lambda c:[Y.stalk(c,*v) for v in q],'bed28',(2040,1690,2480,1790),58)
def calm(S,t):
    p=step(t); an=nr(p,2.5); S.camera(0,(0,7,-4,2)[an] if 0<=an<4 else 0,0); Y.look(S); q=Y.still(); q['red'],q['blue']='red_'+pick(p,RED_A),'blue_'+pick(p,BLUE_A)
    q['straw']=[(i,w,nr(p,h),False) for i,(h,w) in enumerate(((.5,'red'),(1.25,'blue'),(2.,'red'))) if 0<=nr(p,h)<9]; k=nr(p,0); q['pigC']=(*q['pigC'][:4],'hu' if p>=2.5 else ('h0','h0','h1','h1','h0','h2')[k//2%6]); q['hogs']=(0,0) if p>=2.5 else ((0,.5,1,.6,1,.3)[k%6],0) if k else (0,0); q['flax']='up' if p>=2.5 or k==0 else ('up','up','mid','hit','low','hit','mid','up','up','up')[k%10]; q['pigA'],q['pigB']=(0,0,1.,False,'h1'),(0,0,1.,False,'h0' if p<2.5 else 'h2')
    if k==0: q['pigA'],q['pigB']=Y.still()['pigA'],Y.still()['pigB']
    turn=p>=2.875; n=1+2*sum(p>=h+.125 for h in(.5,1.25,2.))
    def men(S):
        gags.nest(S,599,-203,34,0,'sit' if p<2.5 else 'look',z=330)
        if turn: man(S,'blue_look1',8+45,452,flip=True,narrow=.62 if p<3. else 1.,z=45)
        answer(S,p)
    Y.yard(S,**q,without=('pigD',)+(('blue',) if turn else ()),hooks=dict(barn=lambda S:eyesdark(S,n),men=men,floor=lambda S:listener(S,p)))
def answer(S,p):
    """the straw in the middle of the ring jumps by itself, in a ring, and falls back"""
    n=nr(p,2.5)
    if not 0<=n<7: return
    def f(c):
        r=np.random.RandomState(8); T=n/8.+.04
        for i in range(90): a=i/90*6.283; q=r.uniform(.55,1.); x,y=1345+300*q*math.cos(a),1540+92*q*math.sin(a); vy=r.uniform(240,420); h=max(0.,vy*T-1100*T*T); Y.stalk(c,x,y-h,r.uniform(-40,40)+(90 if h>12 else 0)*.7,r.uniform(20,40),r.randint(4),h<=0)
    Y.ink(S,f,('answer28',n),(960,1300,1740,1700),40)
# ================================================================ 3b
RED_B=[(0,'look1'),(3.75,'rest'),(4.5,'look1')]; BLUE_B=[(0,'look1'),(3.75,'rest'),(3.875,'lift1'),(4.,'lift1'),(4.25,'rest')]
SWELL=[(0,0.),(4.5,34.),(4.625,62.),(4.75,48.),(4.875,118.)]
def swell(S,a):
    """the floor breathes: the straw ring is lifted like a cloth over something round"""
    if a<=0: return
    x0,y0,w,h=690,1236,1240,634; nx,ny=34,20; P=np.zeros((ny,nx,2)); sh=np.zeros((ny,nx)); U=np.zeros((ny,nx,2))
    for j in range(ny):
        for i in range(nx): u,v=i/(nx-1),j/(ny-1); X,Y_=x0+w*u,y0+h*v; d=math.hypot((X-1345)/560,(Y_-1560)/270); b=math.exp(-d*d*2.2)*min(1.,min(u,1-u,v,1-v)*9); P[j,i]=((X+(X-1345)*b*.0016*a-Y.VX)*K,(Y_-b*a*1.55-Y.VY)*K); sh[j,i]=1+b*a*.0022-max(0,(Y_-1560)/300)*b*a*.0045; U[j,i]=(X/3160,Y_/1880)
    S.mesh(S.y23.mid,P,sh,uv=U)
def cracks(S,a):
    if a<45: return
    def f(c):
        r=np.random.RandomState(12); C_=lambda *k:skia.Color4f(*k)
        for x0,y0,t,n,w in((1010,1600,-.02,11,1.),(1330,1585,-1.0,4,.7),(1500,1590,.9,4,.7),(1190,1600,2.0,4,.6),(1610,1570,-.8,3,.5),(1120,1590,-2.2,3,.5)):
            q=[(x0,y0)]
            for k in range(n): d=t+(-1)**k*r.uniform(.15,.75); l=r.uniform(40,78); q.append((q[-1][0]+math.cos(d)*l,q[-1][1]+math.sin(d)*l*.55))
            q=[(x,y-a*1.35*math.exp(-((x-1345)/480)**2)) for x,y in q]; m=len(q)
            for col,g in((C_(.09,.05,.04,.96),1.),(C_(1.,.42,.08,1),.42)):
                wd=[w*g*a*.17*math.sin(math.pi*min(.93,max(.07 if n<9 else .1,(k+.4)/m)))*(1.3 if k%2 else .8) for k in range(m)]; P=skia.Path(); P.addPoly([skia.Point(x,y-z) for (x,y),z in zip(q,wd)]+[skia.Point(x,y+z) for (x,y),z in list(zip(q,wd))[::-1]],True); c.drawPath(P,skia.Paint(AntiAlias=True,Color4f=col))
    Y.ink(S,f,('crack28',a),(760,1080,1960,1880),20)
def near(S,t):
    p=step(t); u=t-HITT; z=keys(t,[(T1,1.46),(4.25,1.52),(4.99,1.60,smooth),(5.,1.34),(T2,1.18,ease_out)]); S.camera(keys(t,[(T1,-60),(T2,-60)]),keys(t,[(T1,165),(4.99,185),(5.,90),(T2,40,ease_out)]),0,z,keys(t,[(T1,0),(HITT,0),(5.1,-2.4),(T2,-1.)])); shake(S,t,[(HITT,1.)],trem=0 if p<4.5 else 4 if u<0 else 8)
    a=pick(p,SWELL); q=Y.still(); q['flax']='up'; q['hogs']=(0,0); q['pigA'],q['pigB']=(0,0,1.,False,'h1'),(0,0,1.,False,'h2'); q['pigC']=(*q['pigC'][:4],'hu')
    if u<0:
        Y.look(S); hop=-(a*.28)
        def men(S):
            swell(S,a); cracks(S,a); tip=max(0.,a-30)*.10; jy=pick(p,[(0,0),(4.5,-8),(4.625,-20),(4.75,-10),(4.875,-46)])
            man(S,'red_'+pick(p,RED_B),(1110-70-Y.VX)*K-a*.35,(1662-Y.VY)*K+jy,rot=-tip,z=35); bl=pick(p,BLUE_B); turned_=p<3.75 or p>=4.375
            man(S,'blue_'+('look1' if turned_ else bl),53+(0 if turned_ else 10)+a*.35,452+jy,flip=turned_,narrow=.62 if 3.75<=p<3.875 else 1.,rot=tip,z=45)
            if 4.25<=p<4.625: Y.straws(S,[(3,'blue',nr(p,4.25)+1,False)],False)
        Y.yard(S,**q,without=('pigD','red','blue'),hooks=dict(barn=lambda S:eyesdark(S,7),men=men,floor=lambda S:listener(S,3.)))
    else:
        i=nr(p,HITT); rise=(330,110,0)[min(i,2)]; Y.look(S); Y.yard(S,**{**q,'birds':4.0+i/8},without=('red','blue','pigD','pigC'),hooks={}); post(S,bloom=.3,expo=1.05)
        dust(S,t,HX,HY-60,820,330,.55); pit(S); crater(S,'back',k=.95*(.72+.14*min(i,2)),dy=20); debris(S,u+.05,front=False); head(S,'open',y=HY+rise,clip=HY+50); crater(S,'front',k=.95*(.72+.14*min(i,2)),dy=30-10*i)
        man(S,'red_look3',-470-50*i,250-90*i,rot=-22-22*i,z=0); man(S,'blue_look3',470+50*i,240-90*i,rot=24+22*i,flip=True); debris(S,u+.05,front=True,seed=5,n=34,v=1.25); lens_straw(S,max(0,(u+.03))*4.6); lens_cover(S,(t-T2)/.17)
# ================================================================ 3c
FACE=[(0,'open'),(6.125,'hit'),(6.5,'cross'),(6.75,'look'),(7.0,'hit'),(7.25,'look'),(7.375,'right'),(7.875,'half'),(8.,'shut'),(8.25,'chewR'),(8.5,'chewL'),(8.75,'chewR'),(8.875,'gulp'),(9.,'glad')]
BLOW=(6.125,7.,7.625,9.375,10.125,10.875,11.625,12.375,13.125)
def redon(S,t,L):
    """he stands on a board that the head has pushed up, and hits it on the nose"""
    p=step(t); x,y=hv(438,668); S.sprite(PL+'plank_2.png',x-118,y+150,w=600,rot=-57,shadow=.5,shadow_off=(12,16)); S.sprite(PL+'plank_1.png',x+58,y+12,w=410,rot=-6,shadow=.4)
    d,r=('look1',-6) if p<5.75 else ('high2',-22); dx=20
    if 7.875<=p<9.125: d,r,dx=('look1',-5,40)
    for b in BLOW:
        n=nr(p,b)
        if n in(-3,-2): d,r,dx=('high2',-34,10)
        if n==-1: d,r,dx=('high2',-24,62)
        if 0<=n<3: d,r,dx=('high',-14 if n<2 else -18,112)
    man(S,'red_'+d,x+dx,y+6,.80,rot=r)
    for b in BLOW:
        n=nr(p,b)
        if 0<=n<2: X,Y_=hv(752,455); S.draw2d(lambda c:[c.drawLine(math.cos(a)*(26+n*20),math.sin(a)*(26+n*20),math.cos(a)*(64+n*34+(i%2)*18),math.sin(a)*(64+n*34+(i%2)*18),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(1.,.90,.62,1),StrokeWidth=7-n*2,StrokeCap=skia.Paint.kRound_Cap)) for i,a in enumerate(np.linspace(-2.9,.3,9))],key=('bump',n),w=300,h=300,x=X-6,y=Y_)
def slop(S,p,x,y):
    if not 7.5<=p<8. and not 9.<=p<9.25: return
    k=nr(p,7.5)
    def f(c):
        r=np.random.RandomState(k+3); pal=((214,178,110),(150,170,80),(236,214,160),(176,96,60),(120,150,70))
        for i in range(90):
            u=r.uniform(0,1); X=-34*u**.6+r.uniform(-20,20)*(.4+u); Y_=118*u*u; col=[v/255 for v in pal[i%5]]; s=r.uniform(5,12)
            for w,cc in((s+4,(.16,.09,.05)),(s,col)): c.drawLine(X,Y_,X+r.uniform(-3,3),Y_+s*.8,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*cc,1),StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap))
    S.draw2d(f,key=('slop28',k),w=300,h=440,x=x,y=y)
FEDX=[(0,1050),(6.25,900),(6.375,840),(6.5,770),(6.625,700),(6.75,620),(6.875,530),(7.,440),(7.125,330),(7.25,230),(7.375,166),(7.875,210),(8.,290),(8.125,350),(8.875,250),(9.,166)]
def feeder(S,p,at=None):
    x=pick(p,FEDX) if at is None else at; w=6.25<=p<7.375 or 7.875<=p<8.25; d=pick(p,[(0,0),(7.375,1),(7.5,2),(7.625,3),(7.75,2),(8.,1),(8.25,0),(9.,1)]); man(S,f'fed_{d}',x,446+(14 if x>200 and p>7.5 else 0)-(10 if w and int(p*8)%2 else 0),1.04,rot=(3 if int(p*8)%2 else -3) if w else 0)
BL_C=[(0,'look3'),(6.375,'look1'),(6.5,'rest')]
def bluebeat(p,t0): n=nr(p,t0); return ('hit','rest','rest','lift1','lift2','high','high2','down')[n%8]
def flax_(p): return ('up','up','mid','hit','low','hit','mid','up','up','up')[nr(p,5.)%10]
def upward(S,t,L,k=1.):
    """the current of hell: up out of the floor, behind the head, in three arms, and over the roofs"""
    a1,a2,a3=S.air; o=dict(air=True,light=L,shadow=.5,edge=.25); rings(S,t,S.small,HX+OFF[0],200,rate=40,life=1.6,h=(14,58),aim=(-90,.75),light=L,seed=4,start=4.6)
    o_=OFF[0]; g=lambda P:tuple((x+o_*(1-min(1.,abs(y)/760) if x*o_<0 else 1),y,w,h) for x,y,w,h in P)
    stream(S,t,a1,g(((-160,150,110,60),(-430,-30,170,120),(-700,-230,240,180),(-1260,-450,360,320))),rate=8*k,speed=2.0,seed=2,**o); stream(S,t,a2,g(((60,150,110,60),(340,-50,170,120),(650,-240,240,180),(1260,-480,360,320))),rate=8*k,speed=2.0,seed=5,**o); stream(S,t,a3,g(((-40,120,140,60),(-110,-170,230,130),(-30,-400,320,200),(20,-760,420,300))),rate=6*k,speed=2.0,seed=8,**o)
def ground(S,t,L):
    g1,g2=S.gr[:2]; stream(S,t,g1,((-540,330,60,110),(-740,350,100,160),(-1000,450,140,240),(-1300,620,180,340)),rate=3.1,speed=1.6,light=L,seed=3); stream(S,t,g2,((470,300,60,100),(660,310,100,150),(900,370,130,215),(1320,500,180,320)),rate=3.1,speed=1.6,light=L,seed=4)
def behind(S,t,L):
    far(S,t,S.small,('swarm',-60,-330,900,190),n=420,h=(16,54),z=2400,light=L); far(S,t,S.small,[(-400,-40),(-200,-60),(60,-50)],n=220,h=(24,44),rows=5,depth=70,z=1500,light=L,move='march')
def small_life(S,t,L):
    """on and round the head: for the second viewing"""
    p=step(t); q=hv(180,560); one(S,t,'horn_hunter',q[0]-10,q[1]+30,120,face=1,gait='still',light=L,seed=3)
    b=hv(1245,470); one(S,t,'owl_small',b[0],b[1]+34,96,gait='still',light=L,seed=1); one(S,t,'adze_black',hv(1290,380)[0],hv(1290,380)[1]+4,130,face=-1,gait='cheer',light=L,seed=6)
def tooth(S,t,L):
    """three of them have a rope round one of its teeth"""
    p=step(t); a=hv(538,985); j=(0,6,12,4)[int(p*4)%4]; x,y=-590+OFF[0],405
    X0,Y0=min(a[0],x)-20,min(a[1],y)-90; W_,H_=abs(a[0]-x)+40,170
    def f(c): c.translate(-(X0+W_/2),-(Y0+H_/2)); [c.drawLine(a[0]+4,a[1],x-j,y-52,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*k),StrokeWidth=w)) for w,k in((9,(.14,.08,.05,1)),(5,(.80,.62,.36,1)))]; c.drawOval(skia.Rect.MakeXYWH(a[0]-24,a[1]-8,52,18),skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=6,Color4f=skia.Color4f(.80,.62,.36,1)))
    S.draw2d(f,key=('rope28',j,OFF[0]),w=W_,h=H_,x=X0+W_/2,y=Y0+H_/2)
    for i,(n,h) in enumerate((('hat_pusher',120),('kk_pink_oneeye',128),('pegleg_dancer',134))): one(S,t,n,x-10-i*78-j,y+16+i*10,h,rot=-20-j*.8,face=1,gait='still' if j<6 else 'walk',light=L,seed=i)
def white(S,p,x,y):
    """the pigeons go up as in November and come down as bats; one stays white and sits down on a pearl"""
    Y.bird(S,3,'look' if int(p*2)%3==0 else 'sit',x/K+Y.VX,y/K+Y.VY-26,.42,0,True,0)
def bats(S,t):
    p=step(t); r=np.random.RandomState(4)
    for i in range(16):
        u=(p-5.2)*r.uniform(.5,.8)+r.uniform(0,.5); a=r.uniform(-.6,3.7)+u*2.2; q=r.uniform(260,520); x,y=60+q*1.3*math.cos(a),-330+q*.42*math.sin(a); k=int(p*8+i)%2; s=r.uniform(.6,1.2)
        S.draw2d(lambda c,k=k:c.drawPath(BAT[k],skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.10,.05,.06,1))),key=('bat',k),w=120,h=70,x=x,y=y,z=300,sx=s,sy=s)
def _bat(k):
    P=skia.Path(); d=-24 if k else 14; P.moveTo(0,-8); P.lineTo(5,-15); P.lineTo(8,-6); P.quadTo(24,-10+d,52,d); P.quadTo(44,4+d*.4,38,14+d*.3); P.quadTo(28,4,20,16); P.quadTo(12,8,0,20); P.quadTo(-12,8,-20,16); P.quadTo(-28,4,-38,14+d*.3); P.quadTo(-44,4+d*.4,-52,d); P.quadTo(-24,-10+d,-8,-6); P.lineTo(-5,-15); P.close(); return P
BAT=(_bat(0),_bat(1))
def big28(S,t,n,tw,ang,L,size,cx,cy,grow=.9,out=.5,far_=1.1):
    """one whole creature comes out of the crater, to be read all the way"""
    p=step(t); u=(p-(tw-grow))/grow
    if u<=0 or p>tw+out: return
    H=50*(size/50.)**min(u,1.)*(1+max(0,u-1)); a=math.radians(ang); d=H*far_*u; x,y=cx+d*math.cos(a),cy+d*math.sin(a); f=1 if math.cos(a)>=0 else -1
    for i,(m,dx,dy,h,r_,fc) in enumerate(n): one(S,t,m,x+dx*H*f,y+dy*H,H*h,rot=r_*f+6*math.sin(p*7),face=fc*f,anchor='mid',light=L,seed=i,amp=1.6)
CARRY=[('hat_pusher',.02,-.46,.46,70,1),('div_akvan_bearer',0,.1,1.,0,1)]; EAT=[('kk_black_hare',.50,.02,.46,24,-1),('fish_mouths',0,0,.95,0,1)]; HOUND=[('red_hound',0,.12,.8,-8,1),('sk_lute',-.06,-.22,.66,6,-1)]
def wide(S,t):
    p=step(t); u=t-HITT; S.camera(keys(t,[(T2,-40),(T3,-30)]),keys(t,[(T2,20),(T3,6,smooth)]),0,keys(t,[(T2,1.16),(6.,1.0,ease_out),(T3,1.05,smooth)]),keys(t,[(T2,-1.),(6.2,1.),(T3,-.5)])); shake(S,t,[(6.125,.3),(8.875,.2)],trem=6 if p<6.5 else 3); L=hell()
    yard(S,t,dict(flax=flax_(p)),lambda:behind(S,t,L)); bats(S,t); patchglow(S,HX,HY-160,900,420,(.36,.13,.03),1.); upward(S,t,L)
    for n,tw,an,sz in((HOUND,5.9,-28,620),(CARRY,6.9,-150,600),(EAT,8.,-32,600)): big28(S,t,n,tw,an,L(nr=(1e4,2e4,0)),sz,HX+(330 if math.cos(math.radians(an))>0 else -330),190)
    pit(S); crater(S,'back'); ground(S,t,L);
    n=pick(p,FACE); j=(0,-6,3,-3)[int(p*8)%4] if p<6.125 else (0,8)[int(p*8)%2] if 8.25<=p<8.875 else 0; cl=.0 if n in('open','hit','cross','look','right') else .5 if n=='half' else .12 if n=='glad' else 1.
    head(S,n,y=HY+j,rot=(1.2,-1.,.4,-1.4)[int(p*8)%4] if p<6.125 else 0); small_life(S,t,L); w=hv(800,40+92*cl); white(S,p,w[0],w[1]+8+j) if p>=6.25 else None
    redon(S,t,L); slop(S,p,166-140,298); crater(S,'front'); tooth(S,t,L) if cl<.3 else None
    man(S,'blue_'+(pick(p,BL_C) if p<6.5 else bluebeat(p,6.875)),600,400,.95,flip=True); feeder(S,p); debris(S,u,front=True,seed=5,n=34,v=1.25)
    [stream(S,t,S.fr[i],((sd*330,800,50,280),(sd*640,770,60,420),(sd*980,780,60,610),(sd*1500,740,80,720)),light=L(hz=(1,2,0),nr=(40,340,.74)),rate=1.5,speed=1.7,seed=8+i,shadow=.6) for i,sd in enumerate((-1,1))]; lens_cover(S,(t-T2)/.17); post(S)
# ================================================================ 3d
ORDER=[('umbrella',.62),('kk_frog_lamp',.86),('oni',1.05),('kk_drum_fish',.95),('kk_flag_goblin',1.0),('lantern',.80),('lute_walker',1.05),('nurikabe',.80),('strap_head',.90),('mirror_fan',1.),('stove_cap',.95),('potlid_cape',.92),('kasa_walker',.95),('kk_ear_dog',.9),('cloth',.72)]
TOOLS=[('rake',9.625,610,330,270),('shovel',9.75,800,330,260),('basket',9.875,500,440,200),('sheaf',10.,760,450,250)]
def marcher(S,t,n,x,y,h,L,i):
    p=step(t); a=math.sin(p*13+i); sh=dict(shadow=.45); w=dict(tint=(1.12,1.0,.86),sat=1.12); by=y-abs(a)*h*.05
    if n=='umbrella': gags.umbrella(S,x,by,h,t,'feel' if 10.375<=p<11. else 'hop',flip=not 10.625<=p<10.875,**w,**sh)
    elif n=='cloth': gags.cloth(S,x+30,y,h,t,'walk',flip=True,**w,**sh)
    elif n in S.P: S.P[n].draw(x,by,h,t=t,pose=dict(root=(5*a,0,0)),flip=n in('oni','lantern','nurikabe'),seed=i,**({**w,'tint':(.86,.74,.62)} if n=='nurikabe' else w),**sh)
    else: one(S,t,n,x,by,h,face=-1,gait='walk',light=L,seed=i,rate=2.2)
def goes(S,t,L,lim=(-9e9,9e9)):
    p=step(t); s=(p-9.25)*760+70
    for i,(n,k) in reversed(list(enumerate(ORDER))):
        q=s-sum(46+88*k_ for _,k_ in ORDER[:i])
        if q<0: continue
        if i==0: q-=max(0,min(.5,p-10.4))*200
        x,y,h=way(q)
        if q<PLEN[-1]-5 and lim[0]<=y<lim[1]: Y.shadow(S,x/K+Y.VX,(y-4)/K+Y.VY,h*.5/K,.4,h*.09,0); marcher(S,t,n,x,y,h*k,L,i)
def join(S,t):
    """rake, shovel, basket and sheaf lie about; one after the other opens its eye, gets up and hops after them"""
    p=step(t)
    for i,(n,t0,x,y,h) in enumerate(TOOLS):
        u=(p-t0); ro=90 if u<0 else 55 if u<.125 else 20 if u<.25 else 0; X=x-max(0,u-.4)*430; Y_=y+min(60,max(0,u-.4)*60); tool(S,n,X,Y_-(20 if 0<=u<.25 else 0),h,t if u>.3 else 0,i,flip=False,rot=ro,**FIRE)
FACE_D=[(0,'right'),(10.75,'hit'),(11.,'right'),(11.25,'open'),(11.625,'look')]
def lifted(S,t,k=1.):          # he is carried over the parade and beats its hats
    p=step(t); x=keys(p,[(9.25,660),(9.75,660),(10.25,620),(11.,560),(11.99,430),(12.,610),(14.,500)]); y=keys(p,[(9.25,400),(9.75,400),(10.125,230),(10.5,130),(12.,95),(14.,20)]); ro=0 if p<9.75 else -12+10*math.sin(p*5); bl=(x+34*k,y-262*k); hb=400*k
    if p<9.75: u=(p-9.25)/.5; bl_=(bl[0]+420*(1-u)**1.4,bl[1]-330*(1-u)); div(S,t,*bl_,hb)
    man(S,'blue_'+bluebeat(p,6.875),x,y,.86*k,flip=True,rot=ro)
    if p>=9.75: div(S,t,*bl,hb)
def _rect(a,b,c,d): P=skia.Path(); P.addRect(skia.Rect.MakeLTRB(a,b,c,d)); return P
def door_(S,t):
    """the leaves of the barn door are thrown open, light behind"""
    p=step(t); u=p-9.25; k=int(p*8)
    def f(c):          # behind it lies a winter night in another country: snow falls, one window is lit
        c.clipPath(skia.PathBuilder().addRect(skia.Rect.MakeLTRB(2016,752,2198,1006)).detach() if hasattr(skia,'PathBuilder') else _rect(2016,752,2198,1006)); q=lambda col:skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*col,1)); c.drawRect(skia.Rect.MakeLTRB(2010,740,2210,1010),q((.07,.09,.17))); [c.drawLine(2010+r0.uniform(0,180),752+z,2030+r0.uniform(0,190),754+z+r0.uniform(-3,3),skia.Paint(AntiAlias=True,StrokeWidth=5,Color4f=skia.Color4f(.08+z*.0006,.11+z*.0007,.20+z*.0010,.8))) for r0 in(np.random.RandomState(2),) for z in range(0,180,3)]; c.drawOval(skia.Rect.MakeLTRB(1960,900,2260,1100),q((.44,.50,.62))); c.drawOval(skia.Rect.MakeLTRB(1990,936,2300,1120),q((.56,.61,.70)))
        P=skia.Path(); P.addPoly([skia.Point(*z) for z in((2040,868),(2064,838),(2150,838),(2176,868))],True); c.drawRect(skia.Rect.MakeLTRB(2056,866,2160,918),q((.20,.13,.12))); c.drawPath(P,q((.62,.67,.76))); c.drawRect(skia.Rect.MakeLTRB(2090,876,2122,902),q((1.,.74,.30))); c.drawLine(2106,876,2106,902,skia.Paint(StrokeWidth=3,Color4f=skia.Color4f(.2,.13,.1,1))); r=np.random.RandomState(4)
        for i in range(46): x,y,v=r.uniform(2016,2198),r.uniform(0,254),r.uniform(60,110); c.drawCircle(x+4*math.sin(p*3+i),752+(y+v*p)%254,r.uniform(1.6,3.4),q((.84,.88,.93)))
        for a_ in((2018,752,2018,1006),(2196,752,2196,1006),(2016,754,2198,754)): c.drawLine(*a_,skia.Paint(AntiAlias=True,StrokeWidth=11,Color4f=skia.Color4f(.12,.07,.05,1)))
    if u>=0: Y.ink(S,f,('winter28',k),(2014,750,2200,1007),860)
    patchglow(S,345,30,170,90,(1.0,.62,.20),.6*max(0,min(1,u*4))*(1-.5*min(1,u)))
    for sd in(-1,1):
        for k in range(3): x=345+sd*(22+k*20)*(1 if u<=0 else 1+u*3.4); S.sprite(PL+f'plank_{k}.png',x+sd*(0 if u<=0 else 70*u*4),-55-(0 if u<=0 else 260*u-900*u*u),w=190,rot=90+sd*(0 if u<=0 else 420*u),z=700) if u<.6 else None
def rubble(S):
    """the floor on the right is broken too"""
    r=np.random.RandomState(7)
    for i in range(34): x=r.uniform(440,1100); y=r.uniform(200,560); k=.35+.5*(y-200)/360; S.sprite(PL+(f'slab_{r.randint(22):02d}.png' if i%3 else f'clod_{i%5}.png' if i%2 else f'plank_{i%4}.png'),x,y,scale=k*r.uniform(.5,1.),sy=.55,rot=r.uniform(-30,30),tint=(.86,.74,.62),shadow=.45)
def joiners(S,t,L):
    """from the right they press after the parade: far ones along the wall, dark ones close to the lens"""
    stream(S,t,S.gr[2],((1330,330,120,260),(1000,270,110,200),(720,190,80,150),(480,120,50,110)),light=L,rate=3.8,speed=2.,seed=11); patchglow(S,622,190,110,80,(1.,.42,.10),.8)
def fronts(S,t,L): stream(S,t,S.fr[1],((1500,790,60,600),(760,860,50,430),(-100,890,40,400),(-1300,870,50,540)),light=L(hz=(1,2,0),nr=(40,340,.74)),rate=2.2,speed=2.6,seed=12,shadow=.6)
def parade(S,t):
    p=step(t); S.camera(keys(t,[(T3,330),(T4,40,smooth)]),keys(t,[(T3,80),(T4,90)]),0,keys(t,[(T3,1.36),(T4,1.14,smooth)]),keys(t,[(T3,1.6),(T4,-1.2)])); shake(S,t,[(9.25,.45),(10.75,.2)],trem=3); L=hell()
    yard(S,t,dict(flax=flax_(p)),lambda:behind(S,t,L)); bats(S,t); gags.nest(S,628,-392,58,t,'eggs',z=330); patchglow(S,HX+OFF[0],HY-160,900,420,(.30,.11,.03),1.); upward(S,t,L,.9); pit(S); crater(S,'back'); rubble(S); door_(S,t); joiners(S,t,L); goes(S,t,L,(0,250))
    n=pick(p,FACE_D); head(S,n); small_life(S,t,L); w=hv(800,40); white(S,p,*w); redon(S,t,L); slop(S,p,26+OFF[0],298); crater(S,'front'); tooth(S,t,L); man(S,'fed_'+str(pick(p,[(0,2),(9.75,1),(10.125,0)])),166+OFF[0],452,1.04,flip=p>=10.25,narrow=.55 if 10.25<=p<10.375 else 1.); lifted(S,t); join(S,t); goes(S,t,L,(250,900))
    fronts(S,t,L); u=(t-11.5)/.5
    if u>0: one(S,t,'kk_drum_fish',1250-1500*u,760,900,face=-1,gait='walk',light=L(nr=(40,700,.80)),seed=2)
    post(S)
# ================================================================ 3e
SOW=[(12.,(300,260,230)),(12.125,(270,274,262)),(12.25,(236,290,300)),(12.375,(200,308,345)),(12.5,(160,328,400)),(12.625,(116,352,480)),(12.75,(70,390,590)),(12.875,(20,440,760)),(13.,(-10,530,1020)),(13.125,(-28,700,1420)),(13.25,(-38,950,1950)),(13.375,(-40,1290,2700)),(13.5,(-40,1740,3700)),(13.625,(-40,2280,4900)),(13.75,(-40,2730,5900)),(13.875,(-40,3000,6500))]
def runner(S,x,y,h,k):
    """the sow from in front: x,y = the ground under her, h = the height of her body. He sits on her back and looks where she comes from; his tail hangs over her brow"""
    a=(0,-.07)[k%2]*h if k<11 else 0; f=k//2%2; s=h/1491.; tl=(-4,5)[f] if k<10 else 1.5; q=y+a
    S.sprite(C+f'rider_{f}.png',x+tl*h*.004,q-h*.74,h=h*.74,anchor=(.5,1.),rot=-tl*2.2,shadow=.4); S.sprite(C+f'front_{f}.png',x,q,h=h,anchor=(.5,.985),rot=tl*.6,shadow=.5,shadow_off=(0,h*.02),shadow_blur=h*.03)
    w=h*.80; S.sprite(C+f'sowhead_{k%2 if k<10 else 0}.png',x-tl*h*.004,q-h*.52,w=w,rot=tl,shadow=.5,shadow_off=(0,h*.03),shadow_blur=h*.04)
def sow(S,t):
    p=step(t); S.camera(-40,keys(t,[(T4,110),(DUR,60)]),0,keys(t,[(T4,1.24),(DUR,1.36)]),keys(t,[(T4,2.),(DUR,-2.)])); shake(S,t,trem=6); L=hell()
    yard(S,t,dict(flax=flax_(p)),lambda:behind(S,t,L)); bats(S,t); patchglow(S,HX+OFF[0],HY-160,900,420,(.30,.11,.03),1.); upward(S,t,L,1.1); pit(S); crater(S,'back'); rubble(S); door_(S,t); goes(S,t,L,(0,250)); head(S,pick(p,[(0,'right'),(12.375,'open'),(12.75,'cross')])); small_life(S,t,L); redon(S,t,L); crater(S,'front'); tooth(S,t,L); lifted(S,t,.9); joiners(S,t,L)
    gags.queue(S,[(-470-i*62,452+i*9) for i in range(6)],112,t,'stand',shoes=3); gags.official(S,-400,462,130,t,'shoes',u=min(1,(p-12)/1.2),flip=False)
    stream(S,t,S.fr[1],((1500,760,60,660),(760,850,50,540),(330,1010,40,480)),light=L(hz=(1,2,0),nr=(40,340,.74)),rate=1.6,speed=2.2,seed=12,shadow=.6)
    X=-760+(p-12)*680; [one(S,t,m,X+270+i*130,500+i*10,220,face=1,gait='run',light=L,seed=i) for i,m in enumerate(('kk_hat_frog','pegleg_dancer'))]; gags.goose(S,X,512,210,t,'run',shadow=.5)
    x,y,h=pick(p,SOW); runner(S,x,y,h,int(round((p-12)*8))); post(S)
def draw(S,t):
    global MT; import set28; set28.MT.clear(); set28.MT.update(FIRE if t>=T2 else {}); OFF[0]=-380. if t>=T3 else 0.; (calm if t<T1 else near if t<T2 else wide if t<T3 else parade if t<T4 else sow)(S,t)
