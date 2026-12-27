"""s27 HELL LANDS ON THE VALLEY (version 3, new). 13.0 s.
  2a 0      the first picture of the good valley (s02); the straight shadow of s26 falls over it; every beast stops and looks up; the ploughman takes off his cap
  2b 2.375  low, from the side: another painting, burning, with its own horizon, comes down edge first and cuts into the field; HIT 3.125; two poses of nothing; the ground rises and runs into the lens
  2c 4.0    the valley creases like paper; one great wave of torn sheets runs from left to right, hell runs behind it (crumple27.py, wave27.py)
  2d 8.5    near: he stands with a foot on each painting, two gangs pull them apart, he holds on to both; the Compass sticks beside his foot
  2e 10.5   far back: the whole page, two paintings bitten into each other in one torn frame, both burning, he a red dot before the cold hole; smoke closes"""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(H,'wayB'),os.path.join(H,'..','s02')]
from parts27 import *
import valley, tune27, crumple27, wave27
DUR=13.; T1,T2,T3,T4=2.375,4.,8.5,10.5; HITB=3.125; GY=214.
C2='assets/cut/s02/'; TX,TY,TRR=0.,80.,370.
WHO='''in_archer hs_yellow_sitter sk_walker kk_frog_lamp div_spotted feather_bird beast_blue cn_jar_face griet kk_black_hare sword_fish strap_head tr_jinn_mauve kk_drum_fish in_green_asura helmet_red cn_guard_snake
 lute_walker kk_hat_frog kk_flag_goblin div_orange_skirt cock_runner sk_leaf_dancer kk_ringstaff_bird flute_elder rk_headache flame_bowl beast_red kk_lute frog_belly in_pink_asura kk_mallet cn_leaner mirror_fan
 hs_grey_dog kk_broom_archer kk_ear_dog hs_beak_warder div_headstand white_runner fish_dancer kk_rake_lifter tr_jinn_green hs_orange_sifter kasa_walker nose_plank mason_hat knife_hat_crawler lizard_helm sk_lute hood_knife
 kk_tub_fanner hat_devil hood_grin cn_table_head div_white_lifter red_ape trumpet_knight kk_cloth_maple bone_strider mace_howler hat_pusher knife_knight pegleg_dancer adze_black beak_official deer_man duck_pusher jug_man
 scythe_knight shield_knight snout_bell stove_cap potlid_cape cn_rock_lifter div_akvan_bearer hs_grey_dog red_hound croc_archer back_walker barrel_rider'''.split()
FLY='jp_ibaraki_flying moth_lady fish_fly fish_bat mouse_moth fish_flying moon_bird bird_goose vigne_wing helmet_beetle feather_bird kasa_flying_open fish_grin egg_fly hat_flying moth_dragon div_akvan_bed magpie_fall lizard_fall red_hound'.split()
def setup(S):
    tune27.on(); ix=FL.index(); SURF='kk_flag_goblin div_orange_skirt cock_runner'.split(); W=[n for n in dict.fromkeys(WHO) if n in ix and n not in FLY]; fl=[n for n in dict.fromkeys(FLY) if n in ix]
    S.who=W; S.wild=cast(S,names=W); S.small=cast(S,names=W,size='far'); W2=[n for n in W if n not in SURF]; S.C=[cast(S,names=W2[i::4]) for i in range(4)]; S.fly=cast(S,names=fl); S.flyn=fl
    S.cr=crumple27.Crumple(S); S.m=S.cr.m; S.R3=S.cr.R; R=S.R3; S.wv=wave27.Wave(S,R); S.cr.wave=S.wv
    S.ph=Puppet(S,R27)
    for n in('yellow','green','bluelady','pointer','redhood','orange'): setattr(S,'v_'+n,Puppet(S,CAST+'vil_'+n))
    S.hell=Land(S,R,O+'panel_hell.png',2380,31,panel=250,row=230,tint=(1.10,1.04,.98)); S.val=Land(S,R,O+'panel_val.png',2100,33,panel=230,row=210)
    S.hell2=Land(S,R,O+'panel_hell.png',2380,37,panel=150,row=150,tint=(1.12,1.06,1.)); S.val2=Land(S,R,O+'panel_val.png',2300,39,panel=130,row=130)          # the same two sheets after the crash: smaller creases
    S.fieldt=S.tex('assets/plates/s02/field3.png'); S.lip=lips(S)
    S.page_=S.tex('assets/plates/s26/page.jpg'); S.table=S.tex('research/raw/book/table_wood_worn.jpg'); S.sq=S.tex(np.full((8,8,4),255,np.uint8),key='sq')
    gags.setup(S,'sun goose painter house door knitter queue official cloth'); 
# ------------------------------------------------ light
def warm(**k):
    """hell: warm, from the burning sky behind; small = far = glowing haze, large = near = dark with a hot edge"""
    L=fire(**{**dict(amb=(.50,.42,.44),key=(1.32,1.04,.84),rim=(3.2,1.5,.5),dir=(.25,-.95),unify=.03,sat=1.06,fog=(.40,.13,.07),con=1.12),**k}); L['hz']=(20,130,.42); L['nr']=(330,900,.70); return L
def clear(L): return L(nr=(1e4,2e4,0),hz=(1,2,0))
def post(S,**k): S.post.update(**{**dict(vig=.36,vcol=(.12,.04,.04),bloom=.45,paper=.32,contrast=1.05,sat=1.05),**k})
# ------------------------------------------------ 2a
STOPA=.5; SHADOW=[(0,(-337,-251)),(.5,(-325,-170)),(1.,(-285,-30)),(1.5,(-190,120)),(2.0,(30,330)),(2.5,(400,640))]          # the straight edge: its height at the left and at the right border of the picture
def edge(t): return keys(t,[(k,v[0]) for k,v in SHADOW],ease=lambda v:v),keys(t,[(k,v[1]) for k,v in SHADOW],ease=lambda v:v)
def shadow_at(x,t): a,b=edge(t); return a+(b-a)*(x+960)/1920
def quiet(S,t):
    p=step(t); m=S.m; S.edge=.85; S.camera(keys(t,[(0,0),(.6,0),(2.5,-170,smooth)]),keys(t,[(0,0),(.6,0),(2.5,40,smooth)]),0,keys(t,[(0,1.),(.6,1.),(2.5,1.22,smooth)])); S.film=0.; k=0.; tt=min(p,STOPA); up=ramp(p,STOPA,STOPA+.375)
    S.post.update(paper=.30,vig=.26,sat=1.,contrast=1.04,gain=(1.025,1.,.955))
    def team(S,_):
        """horse and plough stand; the man looks up, then takes off his cap"""
        h0,p0=S.horse,S.plough
        class Wrap:
            def __init__(w,P,f): w.P,w.f=P,f
            def __getattr__(w,n): return getattr(w.P,n)
            def draw(w,*a,**kk): kk['pose']=w.f(kk.get('pose') or {}); return w.P.draw(*a,**kk)
        S.horse=Wrap(h0,lambda q:add(q,dict(head=-15*up,tail=7*math.sin(p*3)*up)))
        class Man:
            h=p0.h
            def draw(w,x,y,h,t=0,pose=None,**kk):
                q=dict(pose or {}); 
                if p<.875: return p0.draw(x,y,h,t=t,pose=q,**kk)
                q.pop('armL',0); q.pop('armR',0); up_,fo,hd,tq=pick(p,[(0,(0,0,-14,-2)),(1.,(-46,-58,-18,-4)),(1.125,(-62,-74,-12,-3)),(1.25,(-64,-76,-20,-6)),(1.375,(-84,-66,-24,-7)),(1.5,(-30,-64,-26,-8)),(1.625,(4,-46,-28,-9)),(1.75,(14,-38,-28,-9))]); q.update(up=up_,fore=fo,head=hd,torso=tq); off=p>=1.375
                return S.ph.draw(x,y,h,t=t,pose=q,face='bare' if off else 'calm',show=('cap',) if off else (),**kk)
            def __getattr__(w,n): return getattr(p0,n)
        S.plough=Man()
        try: m.team(S,tt)
        finally: S.horse,S.plough=h0,p0
    def swans(S,_):
        for i,(n,x0,y,s,v,fl) in enumerate((('swan1',760,236,.50,-9,0),('swan2',842,226,.44,5,1))): S.sprite(C2+'v2/'+n+'.png',x0+v*tt,y+1.2*math.sin(p*2+i),scale=s*(1 if i==0 else .92),sy=(1 if i==0 else .94)*(1+.10*up),rot=-7*up*(1 if fl else -1),flip=bool(fl),anchor=(.5,1),z=400,shadow=.25,shadow_blur=5,shadow_off=(0,5))
    def flock(S,_):
        for i,(n,x,dy,h,f) in enumerate((('sheep1',800,120,88,0),('sheep2',905,152,102,1),('lamb1',842,172,60,0),('sheep3',985,122,96,0),('sheep1',1082,146,92,1),('lamb2',1010,176,58,1))):
            y=valley.meadow_y(x)+dy; u=ramp(p,STOPA+.06*i,STOPA+.06*i+.2); g=(rnd(i,int(p*.9))-.5)*3*(1-u)+(13 if f==0 else -13)*u; m.ground(S,x,y,h*1.25,11,.40); S.sprite(C2+'v2/'+n+'.png',x,y,h=h,sy=1+.05*u,anchor=(.5,1),flip=bool(f),rot=g,tint=(1.10,1.07,1.),shadow=.35,shadow_blur=6,shadow_off=(3,4))
    ed=valley.EDGE; valley.EDGE=[(-9999,)+tuple(q[1:]) if 1590<q[0]<1920 else q for q in ed]
    sky=lambda S,_:gags.sun(S,118,-262,94,t,'up' if p<.25 else 'hide',u=ramp(p,.25,.875),z=0)
    planes=dict(m.SET)
    try: valley.draw_valley(S,0.,S.cr.V,acts=dict(sky=sky,far=m.haze,river=swans,mid=lambda S,_:m.sower(S,tt),field=team,stage=flock),planes=planes,skip=('near_branch','near_tree','fg_hedge'))
    finally: valley.EDGE=ed
    gx=-560; gags.goose(S,gx,474,112,t,'hiss' if p>=1.75 else 'graze',rot=-6 if p>=1.75 else 0)
    # the shadow: straight, torn like the edge of a sheet, the same as at the end of s26; behind it glows the edge of what is coming
    a,b=edge(t); S.shader('''uniform float a,b,k; vec4 image(vec2 p){ float x=p.x*540.,y=-p.y*540.; float e=a+(b-a)*(x+960.)/1920.; float n=(fbm(vec2(x*.012,3.))-.5)*16.+(vnoise(vec2(x*.09,1.))-.5)*4.; float s=1.-smoothstep(-5.,7.,y-e-n); vec3 d=mix(vec3(.42,.33,.44),vec3(.56,.38,.33),k); return vec4(mix(vec3(1.),d,s),1.); }''',dict(a=a,b=b,k=ramp(t,1.2,2.5)),blend='mul')
# ------------------------------------------------ 2b
def lips(S,n=17):
    """the shards of earth that stand up along the cut"""
    r=np.random.RandomState(8); V=[];T=[];sh=[];base=[]
    for i in range(n):
        f=i/(n-1); x=-1150+1640*f+r.uniform(-20,20); hh=(110+240*r.rand())*(.6+.75*f**1.5); w=(110+110*r.rand())*(.8+.4*f); b=len(V); V+=[(x-w*.5,0),(x+w*.45,0),(x+w*r.uniform(.25,.6),-hh*r.uniform(.45,.7)),(x+w*r.uniform(-.15,.3),-hh),(x-w*r.uniform(.3,.6),-hh*r.uniform(.4,.65)),(x+w*r.uniform(-.1,.1),-hh*.42)]; T+=[(b,b+1,b+5),(b+1,b+2,b+5),(b+2,b+3,b+5),(b+3,b+4,b+5),(b+4,b,b+5)]; sh+=[i]*5; base.append((x,f))
    g=Geo(V,T,sh); g.base=np.array(base); g.dm=tearmap(S._gl,g,pad=1); g.UV=np.stack([(g.V[:,0]+1300)/2100.,.62+(g.V[:,1])/620.*.5],1); g.r=r.rand(n,5); return g
def debris_time(u):
    """after the blow everything hangs in the air for two poses, then it goes on"""
    return min(u,.07) if u<.25 else .07+(u-.25)*1.15
RIDERS=[(n,) for n in('div_orange_skirt','kk_flag_goblin','in_archer','griet','hs_beak_warder','cock_runner','kk_mallet','div_white_lifter','red_ape','tr_jinn_mauve','kk_rake_lifter','beast_red','strap_head','cn_leaner','trumpet_knight','sk_leaf_dancer','kk_ear_dog','mace_howler','in_green_asura','kk_broom_archer','white_runner','hood_grin','lizard_helm','kk_lute','pegleg_dancer','div_spotted','hs_orange_sifter','kk_hat_frog','helmet_red','flame_bowl')]
def blade(S,t):
    u=t-T1; h=t-HITB; p=step(t); q=debris_time(max(0.,h)); CX,CY=330.,-140.; S.camera(CX+keys(t,[(T1,0),(HITB,0),(T2,60)]),CY,0,keys(t,[(T1,1.05),(HITB+.25,1.05),(T2,1.16,ease_in)]),keys(t,[(T1,-1.),(HITB,-1.),(HITB+.25,1.),(T2,5.,ease_in)])); shake(S,t,[(HITB,1.)],trem=5 if h>.25 else 0); S.edge=.85
    m=S.m; V=S.cr.V; dark=ramp(t,T1,HITB)
    fx=dict(tint=(.50+.26*dark,.37+.28*dark,.42+.20*dark))
    S.sprite(V['sky'],-1300,-640,scale=.95,anchor=(0,0),z=9000,**fx)
    for n in('far','patmos','july','clump_far','water','clump_b','bank','hedge','bank2','clump_a','bush_a','bush_b','field'): valley.plane(S,V,n,m.SET,**fx)
    # birds: at the blow they all rise at once and for a moment keep the shape of the hills they sat on
    if h>=0:
        r=np.random.RandomState(6); X=r.uniform(120,1500,110); base=np.interp(X,[100,400,700,1000,1250,1500],[60,-10,30,-60,-190,-120]); q2=max(0,h); Y=base-150*min(1,q2*4)-420*max(0,q2-.25)**1.2-40*r.rand(110); birds(S,t,np.stack([X+60*(r.rand(110)-.5)*q2*4,Y],1),22,tint=(.25,.17,.2))
    # the other painting. Its lower right corner is the edge of the blade
    e=clamp((t-2.5)/.625); f=e**2.5; X=640-250*f; Y=-1150+1330*f+GY-190+(26*math.exp(-h*7)*math.cos(h*40) if h>0 and h<.12 else 0); ro=31-20*f+(.8*math.sin(h*30)*math.exp(-h*8) if h>0 else 0); L=S.hell.put(X,Y,(.985,.80),1.0,ro); R=S.R3; R.glow=(.0,(1.25,.46,.12),0,1.); R.begin(); L.draw(20,amp=1.0,ember=1.,thick=30.,crack=.3,t=t,wob=0 if h>0 else 10*(1-e)); R.end(.85)
    sky_of_hell(S,t,L)
    # who rides on it: a crowd that sticks to the sheet; at the blow they all hop
    lt=clear(warm()); hopk=0 if h<0 else 60*math.sin(min(1,h/.25)*math.pi) if h<.25 else 0
    N=[]
    for i in range(78):
        a,b,c=rnd('ra',i),rnd('rb',i),rnd('rc',i); vv=.44+.40*b**.8; uu=.02+.95*a
        if h>.25: uu=min(1.12,uu+(h-.25)*(.18+.2*c)*(1+1.2*b))
        hh=46+210*((vv-.44)/.40)**1.35; N.append((hh,uu,vv,i))
    for rk,(hh,uu,vv,i) in reversed(list(enumerate(sorted(N,reverse=True)))):
        if uu>.985:
            x,y=L.at(.985,vv); x+=(uu-.985)*2380; y+=600*(uu-.985)**1.2*8*.3
        else: x,y=L.at(uu,vv)
        a=math.radians(L.rot); y-=hopk*(.5+rnd('ho',i))*hh/150; x+=hopk*.2
        one(S,t,S.who[(rk*7+2)%len(S.who)],x,y,hh,rot=L.rot*.8+8*math.sin(p*5+i),face=1,gait='run' if h>.25 or h<0 else 'cheer',rate=2.6,light=lt(hz=(40,150,.5)),seed=i,amp=1.5)
    # fire along its upper edge and its blade
    if h>0: far(S,t,S.small,[(*L.at(u_,.40),) for u_ in(.0,.3,.6,.93)],n=260,h=(16,34),rows=4,depth=60,z=0,light=lt,seed=3)
    P=[(*L.at(.02+.96*i/21,.05+.02*rnd('fe',i)),.6+.5*rnd('ff',i)) for i in range(22)]; flames(S,t,P,(90,210),3)
    flames(S,t,[(*L.at(.965,.12+.6*i/9),.55+.4*rnd('fg',i)) for i in range(10)],(150,330),5,op=.9)
    # the ground in front of it, cut open
    k=back_out(min(1,max(0,h)/.10)) if h>0 else 0
    if k>0:
        g=S.lip; bx=g.base[g.vs,0]; f_=g.base[g.vs,1]; r=g.r[g.vs]; an=np.radians((r[:,0]-.5)*50+(8+14*f_)*(1+.0*h)+min(1,max(0,h-.25)*2)*18); X0=g.V[:,0]-bx; Y0=g.V[:,1]*k*(1+.15*r[:,1]); co,si=np.cos(an),np.sin(an); W=np.stack([bx+390+co*X0-si*Y0,GY+14+20*(r[:,2]-.5)+si*X0+co*Y0,-20-40*r[:,3]+.25*Y0],1); R.begin(); R.draw(S.fieldt,g,W,g.UV,hgt=30+r[:,4]*30,op=1.,dm=g.dm,k=.45,rimk=.8,tint=(1.25,1.02,.86),vell=(.84,.70,.52),crack=.35,shmin=.4); R.end(.9)
    S.sprite(V['field'],-120,GY+12,scale=1.28,anchor=(0,0),tint=tuple(v*(.50+.38*dark) for v in(1.0,.86,.84)),shadow=.5,shadow_off=(0,-8),shadow_blur=20)
    S.sprite(V['field'],-1000,GY+10,scale=1.28,anchor=(0,0),tint=tuple(v*(.50+.38*dark) for v in(1.0,.86,.84)),shadow=.5,shadow_off=(0,-8),shadow_blur=20)
    # clods, crumbs, flakes of paint: they hang still for two poses
    if h>=0:
        r=np.random.RandomState(12); n=900; a=r.rand(n,7); x0=-1100+1560*a[:,0]**.55+390; v=500+1500*a[:,1]**1.4*(.5+.7*a[:,0]); vx=(a[:,2]-.35)*900; qq=q+.10; x=x0+vx*qq; y=GY+10-v*qq+900*qq*qq; z=3+20*a[:,3]**4+4*a[:,4]; col=np.array([(.30,.18,.10),(.22,.13,.08),(.78,.68,.50),(.42,.27,.15),(1.6,.62,.14)])[(a[:,5]*4.4).astype(int)]; S.points(np.stack([x,y],1),np.stack([z,z*(.4+.6*abs(np.sin(qq*12+a[:,6]*9)))],1),np.concatenate([col,np.ones((n,1))],1),rot=a[:,6]*360+qq*500*(a[:,2]-.5),img=S.cr.chip)
    # man, plough and horse, small beside it: he has his cap in his hand; the blow lifts all three off the ground
    j=0 if h<0 else 74*math.sin(min(1,h/.25)*math.pi*.5) if h<.25 else max(0,74-900*(h-.25)**2); ro2=-20*min(1,j/74); gx,gy=900,GY+128
    def dr():
        m.ground(S,gx+60,gy+4,230,22,.4); m.ground(S,gx-300,gy+4,120,16,.4)
        S.horse.draw(gx+110,gy-j,250,t=t,pose=add(m.horse_pose(.3),dict(head=-20,foreN=-46*bool(h>=0),foreF=-60*bool(h>=0),hindN=8)),rot=ro2,seed=2,shadow=.4)
        S.sprite(C2+'v2/plough.png',gx-262,gy-j*.6,scale=.22,anchor=(.0,1),rot=ro2*.6,shadow=.4)
        if h<0: S.ph.draw(gx-318,gy,205,t=t,pose=dict(up=14,fore=-38,head=-28,torso=-9),face='bare',show=('cap',),seed=1,shadow=.4)
        else: S.ph.draw(gx-330,gy-j*1.2,205,t=t,pose=dict(up=-150,fore=-20,head=-30,torso=-16,legL=30,legR=-34),face='fright',show=('cap',),rot=-14*min(1,j/60),seed=1,shadow=.4)
    dr()
    S.sprite(V['near_grass'],-420,GY+190,scale=.80,anchor=(0,0),tint=(.62,.56,.48),shadow=.4)
    # the ground rises, curls over and runs into the lens
    w=t-(HITB+.25)
    if w>0: f=w/.625; R.glow=(.8,(1.25,.46,.12),-300,500.); R.begin(); S.wv.draw(t,280+640*f**1.4,GY+170+190*f,min(1.,f*1.9),30,big=.75+1.75*f**2.2); R.end(.95)
    sparks(S,t,-900,500,-300,300,120,3)
    post(S,sat=1.06,vig=.40)
def sky_of_hell(S,t,L):
    """the flying ones over hell's horizon"""
    lt=clear(warm(rim=(3.2,1.5,.5)))
    for i in range(16):
        a=(rnd('sa',i)+t*(.10+.10*rnd('sb',i)))%1; x,y=L.at(.05+.95*a,.10+.24*rnd('sc',i)); one(S,t,S.flyn[i%len(S.flyn)],x,y+12*math.sin(t*4+i),54+90*rnd('sd',i),rot=L.rot,face=1,gait='fly',rate=2.2,anchor='mid',light=lt(hz=(30,150,.4)),seed=i)
# ------------------------------------------------ 2c
def ride(t,K):
    """camera-fixed place: keys (time, x, y, rot)"""
    return tuple(keys(t,[(k[0],k[i]) for k in K]) for i in(1,2,3))
def crease(S,t):
    c=t-T2+.5; p=step(t); cr=S.cr; cr.draw(c); S.edge=.85; CAM=list(S.cam); sh=S.shake
    lt=clear(warm()); wv=S.wv
    # who rides on the wave
    if .75<c<3.6:
        for u_,n,h,i in((.50,'kk_flag_goblin',150,1),(.64,'div_orange_skirt',190,2),(.36,'cock_runner',150,3),(.22,'jp_small_oni',140,4)):
            x,y,a=wv.top(u_); one(S,t,n,x,y+16,h,rot=a*.55+9*math.sin(p*6+i),face=1,gait='cheer',rate=2.4,light=lt,seed=i)
    if .9<c<2.9: x,y,a=wv.top(keys(c,[(.9,.56),(2.9,.03)])); gags.knitter(S,x,y+10,175,t,'slide',flip=True,rot=a*.6,wind=(.8,-.5))          # she slides down the back of the wave and does not drop a stitch
    # people thrown out of their houses
    for i,(P,t0,x0,y0,vx,vy,h,sp) in enumerate(((S.v_yellow,.95,-560,120,420,-900,190,300),(S.v_bluelady,1.05,-300,60,300,-1050,180,-240),(S.ph,.80,-640,260,520,-1000,235,-330),(S.v_green,1.75,60,120,560,-980,200,280),(S.v_redhood,2.0,300,160,420,-1100,190,-300),(S.v_orange,2.55,520,140,380,-1000,190,240))):
        q=step(c)-t0
        if q<0: continue
        x=CAM[0]+x0+vx*q-(CAM[0]-crumple27.CAMX(t0))*.75; y=y0+vy*q+950*q*q
        if y<700: thrown(S,P,x,y,h,t,sp*q*.8,i)
    rampage(S,t,c,CAM,lt)
    carried(S,t,c,lt); doorman(S,t,c); painter_by(S,t,c)
    for t0,n,h,y,v in((2.55,'mace_howler',1150,1010,3000),(3.95,'hat_pusher',1150,1240,2600)):          # somebody runs past right before the lens
        if 0<=c-t0<1.3: S.camera(0,0,0,1.); one(S,t,n,-1650+v*(c-t0),y,h,face=1,gait='run',rate=2.2,light=warm(),seed=3)
    w=1-ramp(c,.5,2.2); S.post.update(vcol=(.12,.04,.04),gain=(1.03-.27*w,.99-.39*w,.93-.33*w))          # still in the shadow, until hell gives its own light
def rampage(S,t,c,CAM,lt):
    """hell runs behind the wave, over the broken land"""
    z,ro=CAM[3],CAM[4]; S.camera(0,0,0,1.,ro*.6)
    if c>1.35:
        hx=keys(c,[(1.35,-1150),(2.2,-420),(3.2,200),(4.2,900),(5.,1300)])
        far(S,t,S.small,[(-1500,96),(-700,110),(max(-690,hx-420),120)],n=220,h=(18,38),rows=4,depth=60,z=0,light=lt,move='march',seed=5)
        stream(S,t,S.C[0],((-1400,190,60,120),(-700,215,60,140),(0,200,70,150),(1300,230,60,150)),rate=7,speed=2.4,light=lt,start=T2-.5+1.45,seed=3)
        stream(S,t,S.C[1],((-1400,360,60,200),(-700,372,60,215),(0,380,70,225),(1300,370,60,230)),rate=5,speed=2.2,light=lt,start=T2-.5+1.7,seed=5)
    if c>2.2: stream(S,t,S.fly,((-1300,-180,160,120),(-300,-260,200,150),(500,-330,200,170),(1300,-420,220,180)),rate=6,speed=2.2,air=True,light=lt,start=T2-.5+2.2,seed=7)
def carried(S,t,c,lt):
    """a great blue div walks off with one of them over his head; he does not hurry"""
    if c<2.7: return
    p=step(t); x=keys(c,[(2.7,-1250),(5.,60)]); S.camera(0,0,0,1.); y=452+10*abs(math.sin(p*7)); one(S,t,'div_akvan_bearer',x,y+20,520,face=1,gait='walk',rate=1.5,light=lt,seed=2,amp=1.2); 
    S.v_yellow.draw(x+165,y-505,250,t=t,pose=dict(armL=-150,armR=140,legL=30+30*math.sin(p*14),legR=-20-30*math.sin(p*14)),face='shock',rot=-84+8*math.sin(p*9),shadow=.4)
def doorman(S,t,c):
    """he has found a door. He takes it with him"""
    if c>3.3: S.camera(0,0,0,1.); gags.door(S,keys(c,[(3.3,-1150),(4.85,-330)]),530,270,t,'run')
def painter_by(S,t,c):
    """she has not moved from her easel. On her panel the valley burns before it does"""
    if c<1.75: return
    x,y,r=ride(c,[(1.75,-1250,400,-10),(2.4,-620,372,5),(3.1,-250,392,-6),(3.8,250,376,5),(4.4,760,392,-4),(5.,1300,380,3)]); p=step(t); S.camera(0,0,0,1.); R=S.R3
    with turned(S,x,y,r+2*math.sin(p*5)):
        g=S.shard_=getattr(S,'shard_',None) or mkshard(S); W=np.stack([x+g.V[:,0],y+g.V[:,1]*.62,-30-g.sig*24],1); R.begin(); R.draw(S.tex('assets/plates/s02/meadow2.png'),g,W,g.UV,hgt=60+g.sig*10,op=1.,dm=g.dm,k=1.2,rimk=1.5,crack=.7,vell=(.92,.82,.64),shmin=.5); R.end(.9)
        gags.painter(S,x-70,y+34,300,t,'paint','fire')
def mkshard(S):
    g=sheet((-330,-60,330,190),110,60,9999,4,slant=.5); X=g.V[:,0]/330; g.V[:,1]=-60+(g.V[:,1]+60)*np.clip(1.12-.95*np.abs(X)**2.2,.12,1)+14*np.sin(X*23)+10*np.sin(X*9+1); g.dm=tearmap(S._gl,g,pad=1); g.UV=np.stack([.42+(g.V[:,0]+330)/5400,.58+(g.V[:,1]+60)/823*.9],1); return g
# ------------------------------------------------ 2d
HEAVE=[8.625,9.125,9.625,10.125]
def gapk(t): p=step(t); return sum(.25*min(1.,max(0,(p-h+.125))/.25) for h in HEAVE)
def pagehole(S,t,x,y,r,**k): S.sprite(S.table,0,80,w=5600,bright=.24,tint=(1.,.86,.80)); return None
def gang(S,t,names,hx,hy,x0,dx,y,h,face,lt,sd):
    """they pull on a rope that is tied to the torn edge; at every heave all lean back together"""
    p=step(t); hv=max([0]+[1-abs(p-a)*3 for a in HEAVE]); s=-1 if face<0 else 1; hands=[]
    for i,n in enumerate(names): X=x0+s*dx*i+s*26*hv; Y=y+10*math.sin(i*2.4); hands.append((X,Y-h*.46))
    Q=[(hx,hy)]+hands+[(hands[-1][0]+s*150,hands[-1][1]+60)]
    for a,b in zip(Q[:-1],Q[1:]): rope(S,a,b,lt,w=8,sag=9*(1-hv),col=(.50,.34,.18))
    for i,n in enumerate(names):
        X=x0+s*dx*i+s*26*hv; Y=y+10*math.sin(i*2.4); one(S,t,n,X,Y,h*(.92+.2*rnd('gh',sd,i)),rot=s*(9+15*hv),face=face,gait='walk',rate=1.8,light=lt,seed=sd+i)
def split(S,t):
    p=step(t); g=gapk(t); S.camera(0,keys(t,[(T3,-10),(T4,0)]),0,keys(t,[(T3,1.10),(T3+.4,1.03,ease_out),(T4,.98)]),1.2*math.sin(t*2.2)); shake(S,t,[(h,.32) for h in HEAVE],trem=5); lt=clear(warm()); FY=392.; HH=650.
    S.sprite(S.page_,0,-40,w=3300*1.35,tint=(.42,.30,.30),sat=.7); T=TR.tear(S,0,-150,480,t,grow=.45,reach=2.2,ring=0.,arc=0.,amb=(.7,.55,.48)); cold_=night(at=(0,-150),amb=(.30,.26,.36),key=(1.5,1.36,1.28),rim=(3.4,2.7,3.3),fog=(.66,.54,.66)); cold_['hz']=(20,150,.5); cold_['nr']=(200,600,.6)
    rings(S,t,S.small,0,-150,rate=60,life=1.5,h=(9,80),black=(0,1),light=cold_,seed=4,keep=(0,-190,215))
    for i,(x,y) in enumerate(((-560,-560),(560,-600),(-200,-760),(240,-740))): stream(S,t,S.C[i%4],((0,-150,30,20),(x*.45,y*.45-60,70,90),(x,y,160,200),(x*1.9,y*1.35,260,320)),rate=6,speed=2.2,air=True,light=cold_,seed=i+11,part=[(0,-250,170)])
    d=44+166*g; kk=HH/372.; hx_,hy_=128+104*g,-380+84*g; R=S.R3; R.glow=(.0,(1.2,.5,.15),0,1.); R.begin()
    a=S.hell2.put(-d,FY,(.965,.70),.94,-5-2*g); tug(a,1.,.47,-hx_+58,FY+hy_); a.draw(10,bend=a.pull,amp=.8,ember=1.,thick=26.,shm=(.55,1.14)); b=S.val2.put(d,FY-8,(.030,.76),1.0,5+2*g); tug(b,0.,.52,hx_-58,FY+hy_+16); b.draw(40,bend=b.pull,amp=.8,ember=.55,thick=26.,shm=(.55,1.10)); R.end(.9)
    # what is deep down between his feet: another valley, at night, one window lit
    ny=520-26*g; S.sprite(S.cr.V['hedge'],0,ny+70,h=120,tint=(.16,.24,.62),opacity=ramp(g,.15,.5)); S.sprite(S.cr.V['castle'],-6,ny,h=190,anchor=(.5,.75),tint=(.26,.36,.85),opacity=ramp(g,.15,.5)); 
    if g>.4: S.points([(-34,ny-46)],[(9,13)],(2.6,1.9,.7,1),img=S.sq); S.points([(-34,ny-46)],[(60,60)],(.5,.32,.08,.5),blend='add')
    crowd_on(S,t,a,lt,20,27,(.45,.90),(.44,.60)); crowd_on(S,t,b,lt,23,19,(.12,.60),(.58,.70))
    flames(S,t,[(*a.at(.955,.06+.62*i/8),.6+.5*rnd('q1',i)) for i in (0,1,8)],(150,300),7,op=.92); flames(S,t,[(*b.at(.045,.10+.56*i/8),.35+.55*rnd('q2',i)) for i in (0,1,8)],(130,260),9,op=.92)
    # they jump from one land to the other behind his back
    for i in range(7):
        c=(t*.85+i/7)%1; X=-620+1240*c; Y=-600*math.sin(c*math.pi)+rnd('jy',i)*60+140; 
        if 60<abs(X): one(S,t,JUMP[(int(t*.85+i/7)*7+i)%len(JUMP)],X,Y,170,rot=-30+70*c,face=1,gait='run',rate=2.6,anchor='mid',light=lt,seed=i)
    gang(S,t,('div_white_lifter','kk_ringstaff_bird','in_pink_asura','red_ape'),*a.at(.955,.56),-430,165,520,300,-1,lt,40); gang(S,t,('div_spotted','kk_ear_dog','tr_jinn_green','cn_leaner'),*b.at(.05,.60),430,165,520,300,1,lt,50)
    with CF.lit_by(S,T): stuck(S,-(45+75*(.15+1.25*g))*kk-86,FY+6,215,-104); hv=max([0]+[1-abs(p-h_)*3 for h_ in HEAVE]); sw=(1 if int((p-T3)*2)%2 else -1); CF.fool(S,0,FY,HH,t,'SPLIT','worry',gap=.15+1.25*g,wind=.8,shake=.7,hands=('fist','fist'),hold=fistful(S),q=dict(hL=(-hx_/kk,hy_/kk),hR=(hx_/kk,(hy_+16)/kk),lean=sw*(13-9*hv),head=-sw*8),look='left' if (p-T3)%1<.5 else 'right')
    sparks(S,t,-960,960,-300,540,200,5); post(S)
GANG='div_white_lifter kk_ringstaff_bird in_pink_asura red_ape div_spotted kk_ear_dog tr_jinn_green cn_leaner'.split(); JUMP='in_archer kk_frog_lamp cock_runner kk_black_hare hs_beak_warder strap_head kk_lute kk_flag_goblin hs_grey_dog mirror_fan sk_walker cn_guard_snake griet kasa_walker tr_jinn_mauve fish_dancer kk_drum_fish beast_blue lute_walker kk_mallet'.split()
def fistful(S):
    """the torn corner of the paper that sticks out of each fist towards the edge it belongs to"""
    def pic(c,col):
        G=lambda r,g,b,a0=1.:skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(-34,0),(-112,0)],[skia.Color4f(r,g,b,a0).toColor(),skia.Color4f(r,g,b,0).toColor()]))
        p=skia.Path(); p.moveTo(6,-8); p.lineTo(-26,-20); p.lineTo(-56,-24); p.lineTo(-120,-62); p.lineTo(-120,52); p.lineTo(-64,22); p.lineTo(-30,16); p.lineTo(6,9); p.close(); c.drawPath(p,G(*col))
        q=skia.Path(); q.moveTo(0,-2); q.lineTo(-120,-22); q.lineTo(-120,-62); q.lineTo(-56,-24); q.close(); c.drawPath(q,G(1,.86,.62,.6))
        def line(P,w):
            k=G(.10,.04,.02); k.setStyle(skia.Paint.kStroke_Style); k.setStrokeWidth(w); l=skia.Path(); l.moveTo(*P[0]); [l.lineTo(*v) for v in P[1:]]; c.drawPath(l,k)
        line([(6,-8),(-26,-20),(-56,-24),(-120,-62)],5); line([(6,9),(-30,16),(-64,22),(-120,52)],5); line([(0,0),(-120,-22)],2.5); line([(0,3),(-120,18)],2.5)
    def hold(H):
        for k,s,col in(('L',1,(.66,.26,.10)),('R',-1,(.58,.52,.30))): x,y=H[k][:2]; S.draw2d(lambda c,col=col:pic(c,col),key='s27fist'+k,w=290,h=200,x=x,y=y,sx=s,sy=1,res=2)
    return hold
def tug(L,u,v,x,y):
    """the torn edge of a sheet comes to a point in his fist: the corner of a crease nearest to (u,v) is drawn to the place (x,y)"""
    V=L.g.V; i=int(np.argmin(((V[:,0]/L.w-u)*3)**2+(V[:,1]/L.h-v)**2)); u0,v0=V[i,0]/L.w,V[i,1]/L.h; X0,Y0=L.at(u0,v0); X0+=(26 if u0<.5 else -26); a,k=L.M[5],L.M[4]; dx,dy=(x-X0)/k,(y-Y0)/k; c,s=math.cos(a),math.sin(a); DX,DY=c*dx+s*dy,-s*dx+c*dy
    def f(U,W,X,Y): w=np.exp(-(((U-u0)*L.w/190)**2+((W-v0)*L.h/150)**2)); return X+DX*w,Y+DY*w
    L.pull=f
def crowd_on(S,t,L,lt,sd,n,ur,vr):
    """demons at work all over a sheet"""
    p=step(t); N=sorted((vr[0]+(vr[1]-vr[0])*rnd('cv',sd,i)**.8,ur[0]+(ur[1]-ur[0])*rnd('cu',sd,i),i) for i in range(n))
    pool=[q for q in S.who if t>=T4 or q not in GANG and q not in JUMP]
    for rk,(v,u,i) in enumerate(N):
        f=(v-vr[0])/(vr[1]-vr[0]); u2=u+.05*((t*(.5+rnd('cs',sd,i))+rnd('cp',sd,i))%1-.5); x,y=L.at(u2,v); one(S,t,pool[(rk+sd*7)%len(pool)],x,y,40+150*f**1.3,rot=L.rot*.7+6*math.sin(p*5+i),face=1 if i%3 else -1,gait=('run','cheer','walk')[i%3],rate=2.2,light=lt(hz=(40,140,.5)),seed=i+sd,amp=1.4)
# ------------------------------------------------ 2e
def whole(S,t):
    p=step(t); u=t-T4; S.camera(keys(t,[(T4,0),(11.3,20,ease_out)]),keys(t,[(T4,-60),(11.3,60,ease_out),(DUR,40)]),0,keys(t,[(T4,.84),(11.3,.50,ease_out),(DUR,.545,smooth)]),keys(t,[(T4,-3.),(DUR,3.)])); shake(S,t,trem=5); lt=clear(warm())
    S.sprite(S.table,0,80,w=5600,bright=.28,tint=(1.,.80,.70)); S.sprite(S.page_,TX,TY,w=3300,shadow=.8,shadow_off=(20,34),shadow_blur=50,tint=(.92,.76,.62))
    T=TR.tear(S,0,-130,440,t,grow=.75,reach=2.5,arc=1.,ring=0.,amb=(.80,.66,.56)); cold_=night(at=(0,-40),amb=(.36,.32,.42),key=(1.5,1.36,1.28),rim=(3.4,2.7,3.3),fog=(.66,.54,.66)); cold_['hz']=(30,170,.55); cold_['nr']=(300,900,.7)
    rings(S,t,S.small,0,-40,rate=60,life=1.8,h=(16,80),spread=(1.1,2.6),black=(0,1),light=cold_,seed=9,keep=(0,40,200))
    R=S.R3; R.begin(); j=18*max(0,math.sin(p*6))*.5
    a=S.hell2.put(-20+j,640,(.955,.72),.78,-8); b=S.val2.put(90-j,680,(.10,.78),.80,8)
    b.draw(10,amp=.8,ember=.9,thick=26.,shm=(.5,1.15)); a.draw(44,amp=.8,ember=1.,thick=26.,shm=(.5,1.18)); R.end(.9)
    crowd_on(S,t,b,lt,31,70,(.10,.95),(.52,.96)); crowd_on(S,t,a,lt,32,90,(.05,.93),(.45,.96))
    flames(S,t,[(*a.at(.03+.94*i/24,.045),.6+.6*rnd('w1',i)) for i in range(25)],(120,260),11); flames(S,t,[(*b.at(.04+.93*i/24,.05),.5+.7*rnd('w2',i)) for i in range(25)],(110,240),13); flames(S,t,[(*a.at(.95,.15+.8*i/10),.5+.6*rnd('w3',i)) for i in range(11)],(100,200),15)
    for i,(x,y) in enumerate(((-900,-620),(900,-640),(-1500,-240),(1500,-260))): stream(S,t,S.C[i],((0,-40,30,24),(x*.45,y*.55-80,90,90),(x,y,200,210),(x*1.7,y*1.1,330,330)),rate=7,speed=2.4,air=True,light=cold_,seed=i+61,part=[(0,-40,230)])
    for L_,sd in((a,1),(b,2)): far(S,t,S.small,[L_.at(u_,.50) for u_ in(.05,.35,.65,.93)],n=300,h=(20,44),rows=5,depth=110,z=0,light=lt,seed=sd)
    with CF.lit_by(S,T): kk=400/372.; hl=a.at(.985,.36); hr=b.at(.02,.40); CF.fool(S,20,330,400,t,'SPLIT','shock',gap=.55+.2*math.sin(p*5),hands=('fist','fist'),hold=fistful(S),q=dict(hL=((hl[0]-20)/kk,(hl[1]-330)/kk),hR=((hr[0]-20)/kk,(hr[1]-330)/kk)))
    for i,(x,y) in enumerate(((-1600,-880),(-1440,-720),(1540,-660),(530,-900),(1300,-940),(-1130,-560))):          # the painted flowers of the border catch fire one after the other
        v=ramp(p,10.75+.2*i,11.1+.2*i); flames(S,t,[(x-26,y+40,v),(x+20,y+50,v*.8)],(110,230),90+i)
    sparks(S,t,-1700,1700,-700,900,320,8,up=900.)
    close(S,t); post(S)
def close(S,t):
    """smoke closes over everything from the edges"""
    u=(t-12.2)/.78
    if u<=0: return
    c0=list(S.cam); S.camera(0,0,0,1.); q=step(t); 
    for i in range(26):
        a=i*2.399; e=min(1,max(0,u*1.25-.25*(1-i/26)*0-.12*rnd('sm',i))); r=1.02*((25-i)/26)**.6+1.25*(1-e)**1.3; x,y=1000*r*math.cos(a),620*r*math.sin(a); smoke(S,(1,3,1,3,4)[i%5],x,y,760+420*rnd('sw',i),rot=a*57+14*math.sin(q*2+i),tint=(.9,.82,.80) if i%2 else (.7,.62,.62))
    S.cam=c0
def draw(S,t): (quiet if t<T1 else blade if t<T2 else crease if t<T3 else split if t<T4 else whole)(S,t)
