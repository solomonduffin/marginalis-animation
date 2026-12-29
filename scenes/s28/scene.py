"""s28 THRESHING DAY AND THE NIGHT PARADE (version 3, round 2). 14.0 s. Times and sounds: NOTES.md
  3a 0      the November yard of s23. Red beats .5, blue 1.125, red 1.75; at 2.125 something knocks from below. They look at each other
  3b 3.25   nearer. Blue beats once more, very politely (3.75). 4.0 the floor cracks and glows, 4.75 HIT
  3c 5.5    the giant head stands in the floor. The man in red comes down on a beam and hits it on the nose, which only makes the nose thicker; the woman feeds it; after the third blow it SNEEZES (8.75)
  3d 9.0    the sneeze blows the barn gate open: a Japanese winter night. The night parade comes out over its own snow; a black div lifts the man in blue by the belt; he goes on threshing, on the div's head
  3e 12.0   the sow runs for her life, a devil on her back the wrong way round, right up to us, snout and eyes, until it is black
set28.py = the things, paint.py + bake_*.py = the pictures (bake_light.py, then bake_r2.py, always last)."""
import sys,os,importlib.util as iu; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from set28 import *
from set28 import _s as _y
from kit import flow as FL
_t=iu.spec_from_file_location('tune26','scenes/s26/tune.py'); tune=iu.module_from_spec(_t); _t.loader.exec_module(tune)
DUR=14.; T1,T2,T3,T4=3.25,5.5,9.,12.; HITT=4.75; ANS=2.125; SNZ=8.75          # the answer from below; the sneeze
AIR='''moth_lady fish_fly jp_ibaraki_flying feather_bird fish_bat sword_fish mouse_moth fish_flying trumpet_knight bird_goose magpie_fall spoon_bird sk_walker kk_black_hare helmet_acrobat rk_headache frog_belly div_headstand
 tr_jinn_mauve helmet_red cock_runner lizard_fall fish_yellow in_archer flame_bowl kk_frog_lamp globe_woman hat_bird vigne_wing moon_bird div_spotted lute_walker hat_devil claw_black fish_dancer nose_plank cn_leaner red_climber mirror_fan ball_tumbler beast_blue'''.split()
GROUND='''in_pink_asura hs_orange_sifter kk_ear_dog helm_beak strap_head deer_man kk_flag_goblin tr_jinn_green pegleg_dancer griet beast_red kk_hat_frog cn_guard_snake mason_hat div_white_lifter knife_hat_crawler sk_leaf_dancer kk_rake_lifter witch_goat hood_grin
 hs_beak_warder kk_mallet fish_mouths adze_black sq_saw_right pink_crawler horn_hunter snail kk_tub_fanner bone_strider in_green_asura cn_jar_face white_runner red_ape kk_ringstaff_bird toad'''.split()
MORE='''hs_yellow_sitter kk_cloth_maple div_orange_skirt barrel_rider official_snout flute_elder cloth_ghost kk_tumbler helmet_beetle star_pilgrim hs_grey_dog kk_eye_giant frog_cross cn_handstand red_blob kasa_oneleg_open cn_table_head jug_horse kk_rat_robe tortoise_walker sq_fiddler back_walker div_akvan_bed crab_riders kk_broom_archer
 egg_frog kk_grin_cat fish_riders vigne_blue nest_owl div_yellow_lifter spiny_crawler sq_saw_left lizard_helm kk_ear_and_bear hood_knife cn_sack_porter gong_fish vigne_green dog_crawler sq_ochre_eater vigne_hook rope_beast kasa_flying_open white_pilgrim sk_lute barrel_devils jug_bird vigne_red pot_man red_hound shield_knight kk_red_blob
 round_bird cn_rock_lifter tub_head sq_drinker flask_crane jp_kappa_sitting fish_walker mask_sack hood_drinker sq_waiter duck_pusher lobster_shell vigne_yellow bowl_beggar cauldron_pair kk_pink_oneeye knife_knight croc_archer teeth_lady snout_bell egg_bird div_akvan_bearer hat_flying umbrella_fish in_archer bagpipe_player red_fishhen
 mace_howler fish_leg mirror_holder shell_fish moth_grinner  armour_fish straw_rider cape_knife moth_dragon frog_dance beak_hood fish_ladder scythe_knight barrel_crab dish_face plank_porter mason_blue'''.split()
def setup(S_):
    """every arm of the crowd has a crew of its own, so that no two of a kind stand side by side"""
    tune.on(); setup28(S_); par=('kk_frog_lamp kk_drum_fish kk_flag_goblin lute_walker strap_head mirror_fan stove_cap potlid_cape kasa_walker kk_ear_dog kk_hat_frog pegleg_dancer owl_small horn_hunter adze_black').split(); have=FL.index(); seen=set(); ALL=[n for n in AIR+GROUND+MORE if n in have and n not in par and not(n in seen or seen.add(n))]
    fly=[n for n in ALL if have[n]['gait'] in('fly','fall','run')]; go=[n for n in ALL if n not in fly]; k=max(0,(len(ALL)//2-len(fly))); fly+=go[1::3][:k]; go=[n for n in go if n not in fly]
    S_.air=[cast(S_,names=fly[i::3]) for i in range(3)]; S_.gr=[cast(S_,names=go[i::3]) for i in range(3)]; S_.small=cast(S_,names=AIR+GROUND,size='far'); hero=[n for n in go+fly if n not in FL.PLAIN and FL.largest(n)>=620]; S_.hero=[cast(S_,names=hero[i::3]) for i in range(3)]; print('hero',len(hero)); S_.fr=[cast(S_,names=n.split()) for n in('sq_antler_big globe_woman harp_skull div_white_lifter hat_bird','frog_cross gryllos_cup ball_tumbler face_handstand hook_black')]; gags.setup(S_,'nest umbrella cloth goose')
from set28 import setup as setup28
# ================================================================ 3a
RED_A=[(0,'rest'),(.125,'lift2'),(.25,'high'),(.375,'down'),(.5,'hit'),(.625,'rest'),(1.125,'lift1'),(1.25,'lift2'),(1.375,'high'),(1.5,'high2'),(1.625,'down'),(1.75,'hit'),(1.875,'rest'),(2.5,'look1')]
BLUE_A=[(0,'high'),(.75,'high2'),(1.,'down'),(1.125,'hit'),(1.25,'rest'),(2.625,'look1')]; HA=(.5,1.125,1.75)
def eyesdark(S,n,empty=False):
    """in the dark of the barn: one pair of eyes, after every blow two more. empty: the thresher in there is gone, there are only eyes"""
    L=([(2046,806,1.5),(2110,786,1.2),(2168,814,1.5),(2050,878,1.3),(2112,858,1.8),(2166,900,1.3),(2100,944,1.4)] if empty else [(2056,742,2.),(2151,745,1.6),(2040,794,1.35),(2173,822,1.3),(2037,878,1.3),(2040,931,1.5),(2060,978,1.3)])[:n]          # round the working man, never over him
    def f(c):
        if empty: [c.drawRect(skia.Rect.MakeLTRB(2024-i*3,762-i*3,2190+i*3,994+i*3),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.055,.045,.075,a))) for i,a in((2,.35),(1,.5),(0,.95))]
        for i,(x,y,s) in enumerate(L):
            s*=1.35
            for d in(-8,8): c.drawOval(skia.Rect.MakeXYWH(x+d*s-5*s,y-4.2*s,10*s,8.4*s),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*((.98,.82,.36,1) if empty else (1.,.92,.46,1))))); c.drawOval(skia.Rect.MakeXYWH(x+d*s-1.6*s,y-3.6*s,3.2*s,7.4*s),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.06,.03,.03,1)))
    Y.ink(S,f,('eyes28',n,empty),(2014,750 if empty else 716,2200,1007),860)
def listener(S,p):
    """one of the pigs does not eat: it lies with its ear flat on the ground"""
    up=p>=ANS; an=nr(p,ANS); x,y,w,h=S.y23.LJ['pigD_h0']; x-=70; y-=30+((130,150,40)[an] if 0<=an<3 else 0); Y.shadow(S,2165,1722,330,.36,20,60)
    Y.lay(S,S.y23.live['pigD_h1'],x+24,y,Y.A((-14,-8,3)[an] if 0<=an<3 else 0 if up else 10,2070,1670,0,18 if up else 44),z=60,crop=(0,0,1,.80 if up else .70))
    r=np.random.RandomState(6); q=[(2030+i*7.2+r.uniform(-5,5),1712+r.uniform(-7,9),-90+r.uniform(-70,70),r.uniform(16,34),r.randint(4),False) for i in range(44)]; Y.ink(S,lambda c:[Y.stalk(c,*v) for v in q],'bed28',(1970,1660,2410,1760),58)
def calm(S,t):
    p=step(t); an=nr(p,ANS); j=0<=an<4; S.camera(0,(30,-20,11,-5)[an] if j else 0,0,1.03 if j else 1.,(.8,-.6,.3,0)[an] if j else 0); Y.look(S); q=Y.still(); q['red'],q['blue']='red_'+pick(p,RED_A),'blue_'+pick(p,BLUE_A)
    q['straw']=[(i,w,nr(p,h),False) for i,(h,w) in enumerate(((HA[0],'red'),(HA[1],'blue'),(HA[2],'red'))) if 0<=nr(p,h)<9]; k=nr(p,0); q['pigC']=(*q['pigC'][:4],'hu' if p>=ANS else ('h0','h0','h1','h1','h0','h2')[k//2%6]); q['hogs']=(0,0) if p>=ANS else ((0,.5,1,.6,1,.3)[k%6],0) if k else (0,0); q['flax']='up' if p>=ANS or k==0 else ('up','up','mid','hit','low','hit','mid','up','up','up')[k%10]; q['pigA'],q['pigB']=(0,(-46,-34,-6)[an] if 0<=an<3 else 0,1.,False,'h1'),(0,(-60,-52,-10)[an] if 0<=an<3 else 0,1.,False,'h0' if p<ANS else 'h2'); q['birds']=flight28(p)
    if 0<=an<3: q['pigC']=(q['pigC'][0],q['pigC'][1]-(56,40,8)[an],*q['pigC'][2:])
    if k==0: q['pigA'],q['pigB']=Y.still()['pigA'],Y.still()['pigB']
    turn=p>=2.625; jump=0<=an<3; n=1+2*sum(p>=h+.125 for h in HA)
    def men(S):
        gags.nest(S,599,-203,34,0,'sit' if p<ANS else 'look',z=330)
        if jump:          # the answer: something under them pushes the floor up. Both men are lifted off their feet, once
            swell(S,(150,115,50)[an]); hy=(-84,-62,-12)[an]; man(S,'blue_rest',(1625-Y.VX)*K,(1628-Y.VY)*K+hy,rot=(11,7,0)[an],z=45); man(S,'red_rest',(1040-Y.VX)*K,(1662-Y.VY)*K+hy,rot=(-11,-7,0)[an],z=35)
        if turn: man(S,'blue_look1',8+45,452,flip=True,narrow=.62 if p<2.75 else 1.,z=45)
        answer(S,p)
    Y.yard(S,**q,without=('pigD',)+(('blue',) if turn else ('red','blue') if jump else ()),hooks=dict(barn=lambda S:eyesdark(S,n),men=men,floor=lambda S:listener(S,p)))
def flight28(p):
    """the knock from below: all pigeons go up at once and are not back when the head comes"""
    return 0. if p<ANS+.125 else 3.9+(p-ANS-.125)*.72
def answer(S,p):
    """something knocks from below: the straw of the ring is thrown up in one burst out of the middle, stalk by stalk, and falls back"""
    n=nr(p,ANS)
    if not 0<=n<9: return
    n=min(n,5)
    def f(c):
        r=np.random.RandomState(8); T=(n+.55)/8.
        for i in range(330):
            a=i/330*6.283; q=r.uniform(.10,1.); x,y=1345+330*q*math.cos(a),1560+105*q*math.sin(a); vy=r.uniform(1150,2500)*(1.15-.5*q); vx=math.cos(a)*r.uniform(60,420); g=7600.; tl=2*vy/g; fl=T>=tl or n>=5; u=min(T,tl); h=0 if fl else vy*u-g*u*u/2; v=vy-g*u
            Y.stalk(c,x+vx*u,y-h+(vx*0),r.uniform(-34,34) if fl else math.degrees(math.atan2(-v,vx))+r.uniform(-24,24),r.uniform(44,92),r.randint(4),fl,.92)
        for i in range(26):          # clods of the floor
            a=i/26*6.283; vy=r.uniform(1200,2100); u=T; h=vy*u-3800*u*u; x,y=1345+(150+500*u)*math.cos(a),1560+(50+170*u)*math.sin(a)-h; z=r.uniform(7,17)
            if h>0 and n<5: q=skia.Path(); q.addPoly([skia.Point(x+z*math.cos(k*1.05+i)*r.uniform(.7,1.2),y+z*.8*math.sin(k*1.05+i)*r.uniform(.7,1.2)) for k in range(6)],True); c.drawPath(q,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.30,.23,.17,1)))
    Y.ink(S,f,('answer28',n),(700,900,1990,1720),40)
    if n<4: dust(S,p,(1345-Y.VX)*K,(1600-Y.VY)*K,(330,440,520,560)[n],(60,90,96,90)[n],(.55,.40,.22,.10)[n],col=(.70,.60,.44))
# ================================================================ 3b
RED_B=[(0,'look1')]; BLUE_B=[(0,'look1'),(3.375,'rest'),(3.5,'lift1'),(3.75,'rest'),(4.,'look1'),(4.25,'look3')]
SWELL=[(0,0.),(3.875,26.),(4.,60.),(4.125,50.),(4.25,82.),(4.375,72.),(4.5,112.),(4.625,140.)]; CRK=[(0,0.),(4.,62.),(4.25,84.),(4.375,96.),(4.5,118.),(4.625,150.)]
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
    p=step(t); u=t-HITT; z=keys(t,[(T1,1.40),(3.75,1.48),(4.74,1.60,smooth),(4.75,1.30),(T2,1.08,ease_out)]); S.camera(keys(t,[(T1,-60),(T2,-60)]),keys(t,[(T1,165),(4.74,185),(4.75,70),(T2,20,ease_out)]),0,z,keys(t,[(T1,0),(HITT,0),(4.85,-2.4),(5.1,1.2),(T2,-1.)])); shake(S,t,[(HITT,1.)],trem=0 if p<3.875 else 5 if u<0 else 8)
    a=pick(p,SWELL); q=Y.still(); q['birds']=flight28(p); q['flax']='up'; q['hogs']=(0,0); q['pigA'],q['pigB']=(0,0,1.,False,'h1'),(0,0,1.,False,'h2'); q['pigC']=(*q['pigC'][:4],'hu')
    if u<0:
        Y.look(S); hop=-(a*.28)
        def men(S):
            cr=pick(p,CRK); swell(S,a); cracks(S,cr); tip=max(0.,a-20)*.11; jy=pick(p,[(0,0),(3.875,-6),(4.,-20),(4.125,-10),(4.25,-26),(4.375,-14),(4.5,-34),(4.625,-56)]); patchglow(S,-150,415-a*.5,420,90,(1.,.36,.06),cr/150*(.75+.25*(int(p*8)%2)))
            man(S,'red_'+pick(p,RED_B),(1110-70-Y.VX)*K-a*.35,(1662-Y.VY)*K+jy,rot=-tip,z=35); bl=pick(p,BLUE_B); turned_=p<3.375 or p>=4.
            man(S,'blue_'+bl,53+(0 if turned_ else 10)+a*.45,452+jy,flip=turned_,narrow=.62 if 3.375<=p<3.5 else 1.,rot=tip,z=45)
            if 3.75<=p<4.: Y.straws(S,[(3,'blue',nr(p,3.75)+1,False)],False)
            patchglow(S,-150,330-a*.5,520,330,(.62,.20,.03),max(0.,cr-50)/100)
        Y.yard(S,**q,without=('pigD','red','blue'),hooks=dict(barn=lambda S:eyesdark(S,7,True),men=men,floor=lambda S:listener(S,3.2)))
    else:
        i=nr(p,HITT); rise=(330,110,-14,0,8,-6)[min(i,5)]; Y.look(S); Y.yard(S,**q,without=('red','blue','pigD','pigC'),hooks=dict(barn=lambda S:eyesdark(S,7,True))); post(S,bloom=.3,expo=1.05)
        dust(S,t,HX,HY-60,820,330,.55); pit(S); crater(S,'back',k=.95*(.72+.14*min(i,2)),dy=20); debris(S,u+.05,front=False); head(S,'open',y=HY+rise,clip=HY+50,rot=(0,0,-2.2,1.8,-1.4,.8)[min(i,5)]); crater(S,'front',k=.95*(.72+.14*min(i,2)),dy=30-10*i)
        ay=(0,105,165,185,165,105)[min(i,5)]; debris(S,u+.05,front=True,seed=5,n=22,v=1.25); man(S,'red_look3',-455-38*i,250-ay,rot=-14-13*i,z=0); man(S,'blue_look3',465+38*i,245-ay,rot=14+13*i,flip=True); lens_straw(S,max(0,(u+.03))*2.6); lens_cover(S,(t-T2)/.17)
# ================================================================ 3c
FACE=[(0,'open'),(5.875,'look'),(6.25,'hit'),(6.5,'cross'),(6.75,'hit'),(7.,'look'),(7.125,'right'),(7.625,'half'),(7.75,'shut'),(7.875,'tasteR'),(8.,'tasteL'),(8.125,'swallow'),(8.25,'hit'),(8.375,'inhale'),(8.75,'open')]
BLOW=(6.25,6.75,8.25,9.5,10.25,11.,11.75)
def swollen(p):
    """how thick his nose is: flat under the mallet, then thicker after every blow; before the sneeze it grows, after it, it is red for good"""
    n=max((b for b in BLOW if p>=b),default=None)
    if n is None: return 0.
    if p<n+.125: return -.30
    if p<n+.25: return .62
    k=.16+.13*min(4,BLOW.index(n)); return k+(.10,.22,.34)[min(2,nr(p,8.375))] if 8.375<=p<SNZ else k
def redon(S,t,L,face='open',dy=0.):
    """the blow has pushed a beam up beside its nose. He comes down on it, swings the mallet over his head and hits it on the nose, which helps nothing"""
    p=step(t); x,y=hv(438,668); d5=nr(p,5.5); px=(-190,-60,14,0)[max(0,min(3,d5))]; S.sprite(LIT+'plank_2.png',x-118+px*.6,y+150+px,w=600,rot=-57+px*.10,shadow=.5,shadow_off=(12,16)); j=(0,0,0,20,-8)[max(0,min(4,d5))] if p<6.125 else 0
    S.sprite(LIT+'plank_1.png',x+58+px*.4,y+12+px*1.3+j,w=410,rot=-6+px*.12+j*.2,shadow=.4)
    d,r,dx,up='look1',-6,20,0.
    if p<5.875: d,r,up=('look3',(-62,-40,-18)[max(0,min(2,d5))],(760,430,150)[max(0,min(2,d5))])          # he comes down out of the air
    elif p<6.: r,dx,up=12,34,-14
    for b in BLOW:
        n=nr(p,b)
        if n in(-3,-2): d,r,dx=('over',-12-6*(n+3),0)
        if n==-1: d,r,dx=('over',14,34)
        if 0<=n<2: d,r,dx=('smash',14 if n==0 else 10,46)
        if n==2 and p<9.: d,r,dx=('look1',2,30)
    if 8.375<=p<SNZ: d,r,dx=('look1',-4-3*nr(p,8.375),6-10*nr(p,8.375))          # he sees what is coming
    elif SNZ<=p<9.: d,r,dx,up=('look3',-34-12*nr(p,SNZ),-70-60*nr(p,SNZ),26)
    man(S,'red_'+d,x+dx,y+6+j-up,.80,rot=r,foot=up<=0)
    for b in BLOW:
        n=nr(p,b)
        if 0<=n<3: X,Y_=hv(768,494+(HJ['box'][face][1]-84)/HF); bump(S,X-14,Y_+dy,n)
def bump(S,x,y,n):
    """where the flail lands: strokes of the pen that swell and break off, and chaff"""
    def f(c):
        r=np.random.RandomState(17+n)
        if n<2:
            for i,a in enumerate(np.linspace(-2.95,.25,8)):
                a+=r.uniform(-.09,.09); r0,r1=30+n*26+r.uniform(0,10),78+n*34+(i%2)*26+r.uniform(-8,8); nx,ny=-math.sin(a),math.cos(a)
                for w,col in((9,(.16,.07,.04,.85)),(5.5,(.98,.80,.44,1))): q=skia.Path(); q.addPoly([skia.Point(math.cos(a)*d+nx*v*w,math.sin(a)*d+ny*v*w) for d,v in((r0,-.25),(r0+(r1-r0)*.6,-.62),(r1,0),(r0+(r1-r0)*.55,.60),(r0,.25))],True); c.drawPath(q,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*col)))
        for i in range(26): a=r.uniform(-3.1,.1); d=(40+60*n)*r.uniform(.6,1.7); Y.stalk(c,math.cos(a)*d,math.sin(a)*d+9*n*n,r.uniform(0,360),r.uniform(16,34),r.randint(4),False)
    S.draw2d(f,key=('bump',n),w=460,h=460,x=x,y=y)
def slop(S,p,x,y):
    """a whole basket of grain leaves in one high bow and heaps up on the tongue"""
    if not 7.125<=p<7.75: return
    k=nr(p,7.125)
    def f(c):
        r=np.random.RandomState(9); pal=((226,158,62),(246,192,92),(196,120,48),(240,180,80),(252,216,134)); T=k/8.+.09; Q=[]
        for i in range(640):
            t0=r.uniform(0,.30); vx,vy=-r.uniform(300,760),-r.uniform(330,640); u=T-t0
            if u<0: continue
            g=2600.; X0,Y0=r.uniform(-20,16),r.uniform(-10,12); ly=70+r.uniform(-14,22); tl=(-vy+math.sqrt(vy*vy+2*g*(ly-Y0)))/g; fl=u>=tl; u=min(u,tl); X=X0+vx*u; Y_=Y0+vy*u+g*u*u/2; an=math.atan2(vy+g*u,vx) if not fl else r.uniform(-.5,.5)
            if fl: Y_-=46*math.exp(-((X+235)/92)**2)*r.uniform(0,1)
            Q.append((X,Y_,an,r.uniform(3.4,5.6)*(.9 if fl else 1.5),r.uniform(5.5,8.),pal[i%5]))
        for w,cc in((4.,(.24,.10,.03)),(0,None)):
            for X,Y_,an,L,wd,col in Q: c.drawLine(X-math.cos(an)*L,Y_-math.sin(an)*L,X+math.cos(an)*L,Y_+math.sin(an)*L,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*(cc or [v/255 for v in col]),1),StrokeWidth=wd+w,StrokeCap=skia.Paint.kRound_Cap))
    S.draw2d(f,key=('slop28',k),w=1000,h=520,x=x,y=y)
def sneeze(S,p,x,y):
    """grain, chaff, spit and wind out of the mouth: at us and to the right"""
    n=nr(p,SNZ)
    if not 0<=n<3: return
    def f(c):
        r=np.random.RandomState(21); T=(n+.7)/8.
        for i in range(34):          # strokes of the pen: the wind
            a=r.uniform(-.75,.95)+(math.pi if i%3==0 else 0); d0=r.uniform(120,420)+n*330; L=r.uniform(260,560); wd=r.uniform(5,12); nx,ny=-math.sin(a),math.cos(a); be=r.uniform(-50,50); pt=lambda d,o:skia.Point(math.cos(a)*d*1.25+nx*o,math.sin(a)*d+ny*o)
            q=skia.Path(); q.moveTo(pt(d0,0)); q.quadTo(pt(d0+L*.5,be+wd),pt(d0+L,0)); q.quadTo(pt(d0+L*.5,be-wd),pt(d0,0)); c.drawPath(q,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.98,.82,.55,.55)))
        for i in range(260):
            a=r.uniform(-1.1,1.2)+(math.pi if i%3==0 else 0); d=r.uniform(.12,1.)*(2600*T)+60; s=(.7+d/520.)*r.uniform(.6,1.3); X,Y_=math.cos(a)*d*1.2,math.sin(a)*d*.85+300*T*T; L=11*s; an=a+r.uniform(-.4,.4); col=((.95,.72,.34),(1.,.86,.50),(.80,.52,.24),(1.,.93,.70))[i%4]
            for w,cc in((8*s+4,(.20,.09,.03)),(8*s,col)): c.drawLine(X-math.cos(an)*L,Y_-math.sin(an)*L,X+math.cos(an)*L,Y_+math.sin(an)*L,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*cc,1),StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap))
        for i in range(70): a=r.uniform(-1.,.8); d=r.uniform(.2,1.)*2700*T+80; Y.stalk(c,math.cos(a)*d*1.2,math.sin(a)*d*.85,math.degrees(a)+r.uniform(-25,25),r.uniform(90,260),r.randint(4),False,.95)
    dust(S,p*3,x+300+n*260,y-20,620+n*330,260+n*110,.60-.12*n,(.86,.70,.48),5); S.draw2d(f,key=('sneeze28',n),w=2600,h=1500,x=x,y=y)
FEDX=[(0,540),(6.125,520),(6.25,470),(6.375,410),(6.5,350),(6.625,290),(6.75,240),(6.875,215),(8.75,300),(8.875,400)]
def feeder(S,p,at=None):
    x=pick(p,FEDX) if at is None else at; w=6.125<=p<6.875; d=pick(p,[(0,0),(6.875,1),(7.,2),(7.125,3),(7.75,2),(8.,1),(8.25,0)]); z=nr(p,SNZ); y=468 if x>200 else 464; man(S,f'fed_{d}',x,y-(12 if w and int(p*8)%2 else 0)-(30*(z+1) if z>=0 else 0),.96,rot=(4 if int(p*8)%2 else -4) if w else (13,24)[min(1,z)] if z>=0 else 0,foot=z<0)
BL_C=[(0,'look3'),(6.125,'look1'),(6.375,'rest')]
def bluebeat(p,t0): n=nr(p,t0); return ('hit','rest','rest','lift1','lift2','high','high2','down')[n%8]
def flax_(p): return ('up','up','mid','hit','low','hit','mid','up','up','up')[nr(p,4.75)%10]
def dark(**k): return hell(**{**dict(amb=(.25,.24,.32),key=(.86,.55,.36),rim=(3.4,1.7,.6),fog=(.24,.15,.17),sat=.9),**k})          # the crowds at the sides: large quiet dark masses, only their edges burn
def upward(S,t,L,k=1.,mid=True):
    """the current of hell: up out of the floor, behind the head, in three arms, and over the roofs"""
    a1,a2,a3=S.air; L=dark(); o=dict(air=True,light=L,shadow=.5,edge=.25); rings(S,t,S.small,HX+OFF[0],200,rate=40,life=1.6,h=(14,58),aim=(-90,.75),light=L,seed=4,start=4.35)
    o_=OFF[0]; g=lambda P:tuple((x+o_*(1-min(1.,abs(y)/760) if x*o_<0 else 1),y,w,h) for x,y,w,h in P)
    stream(S,t,a1,g(((-160,150,110,60),(-430,-30,170,120),(-700,-230,240,180),(-1260,-450,360,320))),rate=6.5*k,speed=2.4,seed=2,**o); stream(S,t,a2,g(((60,150,110,60),(340,-50,170,120),(650,-240,240,180),(1260,-480,360,320))),rate=6.5*k,speed=2.4,seed=5,**o)
    if mid: stream(S,t,a3,g(((-40,120,140,60),(-110,-170,230,130),(-30,-400,320,200),(20,-760,420,300))),rate=6*k,speed=2.0,seed=8,**o)
def smoke(S,t,k=1.):
    """the outer ends of the arms go back into the smoke: only the head and the people keep their full strength"""
    o_=OFF[0]*.4; [dust(S,t*.6,x+o_,y,w,h,a*k,col,sd) for x,y,w,h,a,col,sd in((-900,-300,520,330,.78,(.17,.10,.12),1),(900,-300,520,330,.78,(.15,.10,.13),2),(-620,-20,300,260,.42,(.20,.13,.15),4),(640,-20,300,260,.42,(.18,.13,.16),5),(0,-600,900,130,.60,(.22,.12,.12),3))]
def ground(S,t,L):
    g1,g2=S.gr[:2]; stream(S,t,g1,((-560,400,50,110),(-760,440,60,150),(-1010,540,80,230),(-1300,700,100,340)),rate=2.4,speed=1.6,light=L,seed=3); stream(S,t,g2,((470,300,60,100),(660,310,100,150),(900,370,130,215),(1320,500,180,320)),rate=3.1,speed=1.6,light=L,seed=4)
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
        u=(p-4.95)*r.uniform(.5,.8)+r.uniform(0,.5); a=r.uniform(-.6,3.7)+u*2.2; q=r.uniform(260,520); x,y=60+q*1.3*math.cos(a),-330+q*.42*math.sin(a); k=int(p*8+i)%2; s=r.uniform(.6,1.2)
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
CARRY=[('hat_pusher',.02,-.46,.46,70,1),('div_akvan_bearer',0,.1,1.,0,1)]; EAT=[('kk_black_hare',.50,.02,.46,24,-1),('fish_mouths',0,0,.95,0,1)]; ONE=[('kk_ringstaff_bird',0,0,1.,0,1)]; HOUND=[('red_hound',0,.12,.8,-8,1),('sk_lute',-.06,-.22,.66,6,-1)]
def goosechase(S,t,L):
    """Y14: the goose comes the other way, two devils run before her"""
    if not 7.875<=t<9.05: return
    X=-1000+(t-7.875)*1250; DK=dict(tint=(.60,.44,.36),sat=.85); [one(S,t,m,X+230+i*135,512+i*8,190,face=1,gait='run',light=dark(),seed=i) for i,m in enumerate(('kk_hat_frog','tr_jinn_green'))]; gags.goose(S,X,530,180,t,'run',shadow=.5,**DK)
def wide(S,t):
    p=step(t); u=t-HITT; z=nr(p,SNZ); S.camera(keys(t,[(T2,-40),(6.4,-34),(7.3,34,smooth),(7.85,30),(8.35,-20,smooth),(SNZ,-30),(T3,60,ease_out)]),keys(t,[(T2,20),(6.4,0),(7.3,104,smooth),(7.85,96),(8.35,0,smooth),(SNZ,-8),(T3,60,ease_out)]),0,keys(t,[(T2,1.16),(6.1,1.0,ease_out),(6.6,1.0),(7.3,1.30,smooth),(7.85,1.30),(8.35,1.04,smooth),(SNZ,.99),(T3,1.24,ease_out)]),keys(t,[(T2,-1.),(6.2,1.),(7.3,-.8,smooth),(8.35,.6,smooth),(SNZ,1.4),(T3,-2.4,ease_out)])); shake(S,t,[(6.25,.3),(6.75,.3),(8.25,.3),(SNZ,.6)],trem=6 if p<6.25 else 3); L=hell()
    yard(S,t,dict(flax=flax_(p)),lambda:behind(S,t,L)); bats(S,t); patchglow(S,HX,HY-160,900,420,(.36,.13,.03),1.); upward(S,t,L,1.,False); smoke(S,t); flaxdevil(S,t,L)
    for n,tw,an,sz in((HOUND,6.2,-28,620),(CARRY,7.3,-150,600),(ONE,8.3,-40,440)): big28(S,t,n,tw,an,L(nr=(1e4,2e4,0)),sz,HX+(330 if math.cos(math.radians(an))>0 else -330),190)
    pit(S); crater(S,'back'); ground(S,t,L)
    n=pick(p,FACE); iv=nr(p,8.375); inh=8.375<=p<SNZ; j=(0,-6,3,-3)[int(p*8)%4] if p<6. else (0,13)[int(p*8)%2] if 7.75<=p<8.125 else -10 if 8.125<=p<8.25 else -16-13*iv if inh else (34,16)[min(1,z)] if z>=0 else 0; cl=.0 if n in('open','hit','cross','look','right','inhale') else .5 if n=='half' else .12 if n=='glad' else 1.; ro=(1.2,-1.,.4,-1.4)[int(p*8)%4] if p<6. else (1.6,-1.6)[int(p*8)%2] if 7.75<=p<8.125 else -2.5-2.2*iv if inh else (6.,4.)[min(1,z)] if z>=0 else 0
    if z>=0: n=('inhale','open')[min(1,z)]
    ny=(HJ['box'][n][1]-84)/HF; head(S,n,y=HY+j,rot=ro); nose(S,n,swollen(p),y=HY+j,rot=ro,dy=ny); small_life(S,t,L); w=hv(800,40+92*cl); white(S,p,w[0],w[1]+8+j) if 6.25<=p<SNZ else None
    slop(S,p,118,262); crater(S,'front'); redon(S,t,L,n,j); tooth(S,t,L) if cl<.3 and z<0 else None
    b5=nr(p,5.5); bz=0 if z<0 else z+1; man(S,'blue_'+('look3' if p<6.25 else 'look1' if p<6.5 else bluebeat(p,6.75)),800+40*bz,(395-(620,330,90,0)[max(0,min(3,b5))]-26*bz),.92,flip=True,rot=(50,34,16,0)[max(0,min(3,b5))]+10*bz,foot=b5>=3 and not bz); feeder(S,p); goosechase(S,t,L); debris(S,u,front=True,seed=5,n=34,v=1.25) if u<1.9 else None
    [stream(S,t,S.fr[i],((sd*420,810,50,240),(sd*700,800,60,360),(sd*1010,800,60,520),(sd*1500,770,80,640)),light=L(hz=(1,2,0),nr=(40,340,.74)),rate=1.5,speed=1.7,seed=8+i,shadow=.6) for i,sd in enumerate((-1,1))]; sneeze(S,p,HX+20,250); lens_cover(S,(t-T2)/.17); post(S)
def flaxdevil(S,t,L):
    """Y8: she beats her flax as every day; a small devil has laid his tail on the board. At every stroke he jumps"""
    p=step(t); k=nr(p,4.75)%10; h=(0,0,0,58,30,52,20,0,0,0)[k]; one(S,t,'kk_ear_dog',-690,228-h,112,rot=(-16 if h else 0),face=-1,gait='still',light=L,seed=2)
# ================================================================ 3d
ORDER=[('umbrella',1.18),('lantern',1.0),('kk_frog_lamp',.98),('oni',1.14),('kk_drum_fish',1.0),('kk_flag_goblin',1.08),('kk_mallet',1.12),('cloth',.80),('kk_lute',1.12)]; GAP=.86          # one behind the other, with air between them
TOOLS=[('basket',9.75,330,500,165),('sheaf',9.875,440,512,200),('rake',10.,905,500,225),('shovel',10.125,985,516,220)]; JOIN=11.
W_=dict(tint=(1.30,1.14,.94),sat=1.15)
def marcher(S,t,n,x,y,h,L,i,z=0,k=1.):
    """they hop: up and forward on one beat, down on the next, each on its own foot"""
    p=step(t); v=(int(p*8)+i*2)%4; up=(0,.62,1.,.45)[v]*k; sd=1 if (int(p*8)+i*2)//4%2 else -1; sq=(.90,1.06,1.02,1.)[v]; sh=dict(shadow=.45); by=y-up*h*.13; ro=sd*(7 if v in(1,2) else 2)*k
    if n=='umbrella':
        op=0. if p<10.375 else .5 if p<10.5 else 1.; st='feel' if 10.<=p<10.375 else 'open' if op else 'hop'; gags.umbrella(S,x,by,h*(1.+.18*op),t,st,u=op if op else None,flip=not 10.25<=p<10.375,rot=ro if op else 0,z=z,**W_,**sh)
    elif n=='cloth': gags.cloth(S,x+30,y,h,t,'walk',flip=True,z=z,**W_,**sh)
    elif n=='oni': S.P[n].draw(x,by,h,t=t,pose=dict(root=(ro,0,0),legL=26*sd,legR=-26*sd,head=-ro*1.4,jaw=10 if v in(0,3) else 0,hand=(-26,0,0) if v in(1,2) else (8,0,0),sleeve=12*sd),face=('down','shock')[int(p*2)%2],flip=True,seed=i,squash=sq,z=z,edge=1.,**W_,**sh)
    elif n=='lantern':          # a paper lantern on two thin legs, lit from inside, its tongue out: the brightest warm thing on the cold road
        fl=.95+.10*math.sin(p*17); pool(S,x,y-h*.55,h*.95,h*.95,(1.,.40,.08),.34*fl,z); S.sprite(LIT+f'lantern_{0 if v in(1,2) else 1}.png',x,by,h=h*1.12,anchor=(.5,.93),rot=ro*1.3,flip=False,sy=sq,z=z,tint=(1.18*fl,1.08*fl,.95*fl),**sh); pool(S,x,y+4,h*.8,h*.16,(1.,.46,.12),.30*fl,z)
    else: one(S,t,n,x,by,h,rot=ro,face=-1,gait='walk',light=L,seed=i,rate=2.2,amp=1.5,z=z,shadow=0)
    if n in('oni','kk_drum_fish') and v==3: beat28(S,x-h*(.02 if n=='oni' else .16),by-h*(.47 if n=='oni' else .78),h,z)
def beat28(S,x,y,h,z):
    """gong and drum are struck: three strokes of the pen on either side"""
    def f(c):
        for sd in(-1,1):
            for a in(-.55,0.,.55): q=skia.Path(); an=a+(math.pi if sd<0 else 0); e=lambda d,o:skia.Point(math.cos(an)*d-math.sin(an)*o,math.sin(an)*d+math.cos(an)*o); q.addPoly([e(66,-2),e(86,-6),e(118,0),e(86,6),e(66,2)],True); c.drawPath(q,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(1.,.88,.55,1)))
    S.draw2d(f,key='beat28',w=260,h=260,x=x,y=y,z=z,sx=h/300,sy=h/300)
def goes(S,t,L,near_=None):
    """one line from right to left. The umbrella is in front, stops, feels for rain, those behind push it, and it goes on open"""
    p=step(t); s=(p-9.5)*2.12+.10; LP=hell(nr=(1e4,2e4,0),hz=(1,2,0),key=(1.95,1.62,1.22),amb=(.58,.50,.48))
    for i,(n,k) in reversed(list(enumerate(ORDER))):
        st=max(0,min(.375,p-10.)); u=s-i*GAP-(.25 if i else 0)-st*(2.12 if i==0 else 1.75 if i<3 else 1.2)
        if u<0 or u>WAYU[-1]-.02: continue
        x,y,h,z=way(u)
        if near_ is not None and (z<30)!=near_: continue
        S.points([[x,y-3],[x+h*.12,y+h*.02]],[[h*.70,h*.12],[h*1.25,h*.20]],[(.03,.03,.09,.74),(.05,.05,.14,.42)],z=z); marcher(S,t,n,x,y,h*k,LP,i,z,1. if u>.5 else .3)
def lane(S,t,k=1.,part=0):
    """the light of the open gate falls along their road; everything else stands back in the dark"""
    fl=k*(.9+.1*math.sin(step(t)*11)); [pool(S,x,y,w,h,c,a*fl,z) for x,y,w,h,a,c,z in((GX,30,150,130,.42,(.55,.72,1.),GZ),(372,150,170,90,.55,(1.,.66,.32),560),(396,240,210,90,.50,(1.,.60,.24),260),(270,360,300,100,.46,(1.,.58,.22),60),(-20,450,430,100,.42,(1.,.56,.20),0),(-430,515,460,95,.36,(1.,.56,.20),0)) if (z<30)==bool(part)]
def join(S,t):
    """the tools of the yard lie about; one after the other opens its eye, jumps to its feet, and they hop after the parade"""
    p=step(t)
    for i,(n,t0,x,y,h) in enumerate(TOOLS):
        k=nr(p,t0); ro=(84,70,20,-9,6)[max(0,min(4,k+1))]; hop=(0,34,120,60,0)[max(0,min(4,k+1))] if k<4 else (0,.6,1.,.4)[(int(p*8)+i)%4]*(26 if p<JOIN else 64); g=max(0,p-JOIN-.09*i)*330; X=x-g; Y_=y+min(52,g*.16); lie=-h*.10 if k<0 else 0
        S.points([[X,Y_-3]],[[h*.55*(1-hop/300.),h*.10]],[(.05,.02,.02,.55)]); tool(S,n,X+(h*.36 if k<0 else 0),Y_-hop+lie,h,t if k>2 else 0,i,rot=ro+(-9 if g>0 else 0),tint=(1.15,1.05,.92),sat=1.15)
FACE_D=[(0,'open'),(9.125,'right'),(9.5,'hit'),(9.75,'right'),(10.25,'hit'),(10.5,'right'),(11.,'hit'),(11.25,'open'),(11.625,'look'),(11.75,'hit'),(11.875,'look')]
HANDS=[(0,900),(10.,330),(10.125,250),(10.25,222),(10.5,190),(10.625,96),(10.75,4),(10.875,-66),(11.,-40)]
LEAN=[(0,0),(10.5,-10),(10.625,-26),(10.75,-44),(10.875,-62),(11.,-56)]
def lifted(S,t):
    """10.0 two black fists come up out of the broken floor, 10.25 they close on his belt (held for two poses), 10.5 to 11.0 up he goes: he hangs over them by the belt, head left, legs right. He goes on threshing, and what he threshes now is the head of the one who holds him"""
    p=step(t); hy=pick(p,HANDS); k=.82; x=700.; st=p>=11.; b=int(p*8)%4; bob=(0,-12,0,-7)[b] if st else 0; sw=(3,0,-3,0)[b] if st else 0; r=pick(p,LEAN)+sw; hy+=bob
    def blue(d,ro,ox=0): a=math.radians(ro); u,v=22*k*K*1.,-318*k*K; man(S,'blue_'+d,x+22+ox-(u*math.cos(a)-v*math.sin(a)),hy+22-(u*math.sin(a)+v*math.cos(a)),k,flip=True,rot=ro,foot=False)          # his belt lies in the fists
    pool(S,700,120,330,360,(1.,.46,.16),.34 if hy<700 else .16)
    if p<10.25: man(S,'blue_'+(bluebeat(p,6.75) if p<10. else 'look1'),700-22,430,k,flip=True)
    if hy<700: divl(S,x,hy,505,rot=sw*.7,sq=(.90 if st and bluebeat(p,6.75)=='hit' else 1.))
    if p>=10.25:
        d='look3' if p<11. else bluebeat(p,6.75); blue(d,r); divl(S,x,hy,505,rot=sw*.7,fists=True,shadow=.25)
        if d=='hit': bump(S,x-6,hy+185,0)
    if hy<700:
        q=np.random.RandomState(3)
        for i in range(9): S.sprite(PL+f'slab_{q.randint(22):02d}.png',x+q.uniform(-150,150),486+q.uniform(-8,34),scale=q.uniform(.4,.75),sy=.6,rot=q.uniform(-30,30),tint=(.80,.68,.56),shadow=.5)
def rubble(S):
    """the floor on the right is broken too"""
    r=np.random.RandomState(7)
    for i in range(30): x=r.uniform(520,1100); y=r.uniform(230,560); k=.35+.5*(y-200)/360; S.sprite(PL+(f'slab_{r.randint(22):02d}.png' if i%3 else f'clod_{i%5}.png'),x,y,scale=k*r.uniform(.5,1.),sy=.55,rot=r.uniform(-30,30),tint=(.70,.58,.48),shadow=.45)
OPEN=[(0,0.),(9.25,.55),(9.375,1.1),(9.5,.9),(9.625,1.)]
def gale(S,p):
    """the wind of the sneeze blows to the right, against the gate: straw, grain, and a few devils who were in the way"""
    n=nr(p,T3)
    if n>4: return
    def f(c):
        r=np.random.RandomState(31+n)
        for i in range(120): x,y=r.uniform(-1000,1000),r.uniform(-480,420); a=r.uniform(-14,10); Y.stalk(c,x,y,a,r.uniform(80,250),r.randint(4),False,.95)
        for i in range(22): x,y=r.uniform(-900,700),r.uniform(-440,380); L=r.uniform(260,560); w=r.uniform(3,8); q=skia.Path(); q.moveTo(x,y); q.quadTo(x+L*.5,y+30+w,x+L,y-10); q.quadTo(x+L*.5,y+30-w,x,y); c.drawPath(q,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(1.,.88,.62,.62)))
    if n<3: S.draw2d(f,key=('gale28',n),screen=True,opacity=(1.,.95,.6)[n])
def blown(S,p,L):
    for i,(m,y,h,v,t0) in enumerate((('red_hound',-120,240,3000,-.05),('kk_ringstaff_bird',250,250,2700,-.12),('hat_devil',-330,230,2800,.0),('tr_jinn_green',330,200,3000,.08))):
        u=p-T3-t0
        if 0<=u<.55: one(S,p,m,-260+v*u,y-240*u+330*u*u,h,rot=800*u+40*i,face=1,gait='run',anchor='mid',light=L(nr=(1e4,2e4,0)),seed=i,rate=3.,amp=1.8)
def parade(S,t):
    p=step(t); S.camera(keys(t,[(T3,110),(9.22,400,ease_out),(9.6,392),(T4,10,smooth)]),keys(t,[(T3,60),(9.22,52),(T4,84)]),0,keys(t,[(T3,1.20),(9.22,1.40,ease_out),(9.7,1.32),(T4,1.06,smooth)]),keys(t,[(T3,-2.),(9.22,1.8),(T4,-1.4)])); shake(S,t,[(9.25,.45),(10.5,.25)],trem=7 if p<9.25 else 5); L=hell(); op=pick(p,OPEN); sn=clamp((p-9.25)/.625)
    yard(S,t,dict(flax=flax_(p)),lambda:behind(S,t,L),dim=(.58,.44,.41)); bats(S,t); gags.nest(S,628,-392,58,t,'eggs',z=330); patchglow(S,HX+OFF[0],HY-160,900,420,(.30,.11,.03),1.); upward(S,t,L,.8); smoke(S,t,.9)
    gate(S,t,op,(0 if op else (-9,8)[int(p*8)%2])); pool(S,GX,-60,340,300,(.40,.55,.95),.40*op,GZ); pool(S,900,150,420,330,(.80,.30,.09),.34); rubble(S); snowroad(S,sn); lane(S,t,max(.55,op)); burst_snow(S,p); goes(S,t,L,False); pit(S); crater(S,'back'); lane(S,t,op,1)
    n=pick(p,FACE_D); head(S,n); nose(S,n,swollen(p)); small_life(S,t,L); w=hv(800,40); white(S,p,*w) if p>=9.5 else None; crater(S,'front'); redon(S,t,L,n); tooth(S,t,L); fx=-214-max(0,p-9.)*560
    if fx>-1100: man(S,'fed_0',fx,440-(12 if int(p*8)%2 else 0),1.0,rot=4 if int(p*8)%2 else -4)
    blown(S,p,L); lifted(S,t); goes(S,t,L,True); join(S,t); gale(S,p); post(S)
def burst_snow(S,p):
    """the gate flies open: snow and cold air come out of it in one gust"""
    n=nr(p,9.25)
    if not 0<=n<9: return
    r=np.random.RandomState(12); m=150; a=r.uniform(-3.3,.2,m); v=r.uniform(120,900,m); T=n/8.+.07; x=GX+np.cos(a)*v*T; y=-40+np.sin(a)*v*T*.6+420*T*T*r.uniform(.4,1.2,m); S.points(np.stack([x,y],1),r.uniform(5,16,m)*(1+T),(.86,.92,1.,max(0.,.95-n*.10)),z=300)
# ================================================================ 3e
PX=[(290,150),(330,172),(375,200),(430,245),(490,290),(550,335),(610,395),(680,465),(790,560),(1000,585),(1220,683),(1520,817),(1930,1001),(2420,1220),(2900,1434),(3480,1694)]; ARC=(0,.20,.10); CX,CZ=520.,2.          # height and ground of the sow on the screen, pose by pose: out of the gate, three leaps of three poses, then the whole face: snout with both nostrils and the eyes stay in the picture
def runner(S,x,y,h,k):
    """the sow from in front: x,y = the ground under her, h = the height of her body. He sits on her the wrong way round (we see his back), then he looks over his shoulder"""
    n_=k; k=int(k); j=k%3; lp=k<9; a=-ARC[j]*h if lp else 0; f=(k//3+(j>0))%2; tl=((-7,5,9)[j]*(1 if k//3%2 else -1)) if lp else 1.5 if k>9 else -3; sq=(1.10,.93,.98)[j] if lp else 1.; w=h*.80; q=y+a
    if lp: S.points([[x,y-3]],[[h*(1.2 if j==0 else .85),h*.17]],[(.05,.02,.02,.66 if j==0 else .45)])
    lt=float(np.interp(k,(7,13),(1.,.78))); lt=(lt,lt*float(np.interp(k,(7,11),(1.,.90))),lt*float(np.interp(k,(7,11),(1.,.90))))          # near us she stands in her own shadow; also the limit for light-dark changes (tools/chaos.py)
    rn='riderface' if k>=3 else 'rider'; S.sprite(LIT+f'{rn}_{f}.png',x+tl*h*.004,q-h*(.73 if j!=1 else .78)/sq**.5,h=h*.62,anchor=(.5,1.),rot=-tl*1.6,shadow=.4,tint=lt); S.sprite(LIT+f'front_{f}.png',x,q,h=h,sx=sq,sy=1/sq,anchor=(.5,.985),rot=tl*.7,shadow=.4,shadow_off=(0,h*.02),shadow_blur=h*.03,tint=lt)
    S.sprite(LIT+f'sowhead_{k%2 if k<10 else 0}.png',x-tl*h*.004,q-h*.52/sq,w=w,rot=tl,shadow=.5,shadow_off=(0,h*.03),shadow_blur=h*.04,tint=lt)
    if lp and j<2:          # she lands: straw and clods fly up
        r=np.random.RandomState(k//3); u=j+.6
        def fn(c):
            for i in range(60): an=r.uniform(-3.0,-.14); d=r.uniform(.25,1.)*h*.6*u; Y.stalk(c,math.cos(an)*d*1.3,math.sin(an)*d*.62+h*.10*u*u,math.degrees(an)+r.uniform(-50,50),h*r.uniform(.07,.16),r.randint(4),False,.95)
        S.draw2d(fn,key=('land28',k),w=h*3,h=h*2,x=x,y=y)
        for i in range(8): an=(-r.uniform(.2,1.0) if i%2 else -math.pi+r.uniform(.2,1.0)); d=h*r.uniform(.4,.9)*u; S.sprite(PL+f'clod_{i%5}.png',x+math.cos(an)*d,y+math.sin(an)*d*.7+h*.12*u*u,h=h*r.uniform(.05,.13),rot=i*50+k*40,shadow=.3)
ASIDE=[('cloth',-1,432,146,118,12.),('oni',-1,352,206,270,12.25),('lantern',1,745,200,200,12.25),('kk_drum_fish',1,865,268,330,12.5),('kk_frog_lamp',-1,158,280,350,12.5)]
def aside(S,t,L):
    """the end of the parade throws itself out of her way, left and right"""
    p=step(t); LP=hell(nr=(1e4,2e4,0),hz=(1,2,0),key=(1.75,1.42,1.05),amb=(.50,.42,.42))
    for i,(n,sd,x,y,h,tj) in enumerate(ASIDE):
        u=max(0.,p-tj); X=x+sd*(620*u+260*u*u); Y_=y-max(0.,900*u-1500*u*u)*(h/300.); ro=sd*(150*u); kw=dict(shadow=.45); S.points([[X,y-3]],[[h*.6,h*.10]],[(.05,.02,.02,.5)])
        if n=='cloth': gags.cloth(S,X,Y_,h,t,'walk',flip=sd<0,rot=ro,**W_,**kw)
        elif n=='lantern': pool(S,X,Y_-h*.5,h*.9,h*.9,(1.,.40,.08),.30); S.sprite(LIT+f'lantern_{int(p*8)%2}.png',X,Y_,h=h*1.12,anchor=(.5,.93),rot=ro,**kw)
        elif n in S.P: S.P[n].draw(X,Y_,h,t=t,pose=dict(root=(ro,0,0),legL=34,legR=-34,jaw=22),face='shock',flip=sd>0,seed=i,edge=1.,**W_,**kw)
        else: one(S,t,n,X,Y_,h,rot=ro,face=sd,gait='run',light=LP,seed=i,rate=2.6,amp=1.7)
def blades(S,p):
    """straw close to the lens: we lie as low as a pig"""
    k=int(p*8)%2
    def f(c):
        r=np.random.RandomState(2)
        for i in range(120): x=r.uniform(-1000,1000); l=r.uniform(120,330)*(.6+.7*abs(x)/1000); a=r.uniform(-28,28)+(2 if k else -2); Y.stalk(c,x+math.sin(math.radians(a))*l*.45,560-l*.42,a-90,l,r.randint(4),True,.42)
        for i in range(90): x=r.uniform(-1000,1000); Y.stalk(c,x,r.uniform(500,545),r.uniform(-25,25),r.uniform(120,260),r.randint(4),True,.34)
    S.draw2d(f,key=('blades28',k),screen=True)
BLACK=13.79          # black at once, to the cut
def sow(S,t):
    if t>=BLACK-1e-3: S.draw2d(lambda c:c.drawRect(skia.Rect.MakeLTRB(-1000,-600,1000,600),skia.Paint(Color4f=skia.Color4f(0,0,0,1))),key='black28',screen=True); S.post.update(bloom=0,grain=0,paper=0,expo=0,vig=0); return
    p=step(t); k=min(15,int(round((p-12)*8))); S.camera(CX,0,0,CZ,keys(t,[(T4,2.6),(DUR,-2.4)])); shake(S,t,trem=8); L=hell()
    yard(S,t,dict(flax=flax_(p)),lambda:behind(S,t,L),dim=(.60,.46,.42)); bats(S,t); upward(S,t,L,.8); smoke(S,t,.7); gate(S,t,1.); pool(S,GX,-60,340,300,(.40,.55,.95),.26,GZ); rubble(S); snowroad(S,1.,.85,(.62,.62,.68)); pool(S,GX,95,260,70,(1.,.62,.28),.28,GZ); pool(S,520,150,330,110,(1.,.56,.22),.26); pit(S); crater(S,'back'); head(S,'right'); crater(S,'front')
    q=k if t<13.125 else min(15.,(t-12)*8); h,y=[math.exp(np.interp(q,range(16),[math.log(a[i]) for a in PX])) for i in(0,1)]; x=CX+(6*math.sin(k*2.1) if k<9 else 0)          # from 13.125 on the rush is smooth; she takes the light away and it is black before a single opening could fill the frame
    LP=hell(nr=(1e4,2e4,0),hz=(1,2,0),key=(1.7,1.3,.95),amb=(.44,.38,.40))          # what she runs from: they pour out of the gate after her, on both sides
    for i,sd in enumerate((-1,1)): stream(S,t,S.hero[1+i],((CX+sd*22,70,20,66),(CX+sd*105,104,40,115),(CX+sd*270,180,60,200),(CX+sd*620,330,80,310)),light=LP,rate=5.5,speed=3.4,start=12.25,seed=11+i)
    aside(S,t,L); blades(S,p) if k<10 else None; runner(S,x,y/CZ,h/CZ,k); post(S,expo=1.02*keys(t,[(T4,1.),(13.5,1.),(13.625,.60),(13.75,.13)]))
def draw(S,t):
    global MT; import set28; set28.MT.clear(); set28.MT.update(FIRE if t>=T2 else {}); OFF[0]=-380. if t>=T3 else 0.; (calm if t<T1 else near if t<T2 else wide if t<T3 else parade if t<T4 else sow)(S,t)
