"""s27 HELL LANDS ON THE VALLEY (version 3). 12.2 s.
  2a 0      the first picture of the good valley (s02); the straight shadow of s26 falls over it; every beast stops and looks up; the ploughman takes off his cap
  2b 1.875  low, from the side: another painting, burning, comes down edge first and cuts into the field; HIT 2.625; two poses of nothing; then everything flies; the ground rises and carries horse, plough and ploughman up
  2c 4.0    the slab ploughs on and drives a crest of torn sheets before it, the plough team on top, a winged jaw over the ploughman; 5.25 the crest breaks, it lifts him by the coat, hangs in the air above him, carries him up out of the picture; 6.4 the top of the castle breaks off, 7.05 it lands behind the painter, who paints on
  2d 7.625  near: a torn edge of each painting in his fists, a foot on each: he hauls both in to his breast, two gangs with ropes and hooks tear them apart again; the Compass sticks beside his foot
  2e 10.125  far back: the whole page, two burning paintings that drift apart, he a red dot before the cold hole; smoke closes"""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(H,'wayB'),os.path.join(H,'..','s02')]
from parts27 import *
import valley, tune27, crumple27, wave27
DUR=12.2; T1,T2,T3,T4=1.875,4.,7.625,10.125; HITB=2.625; GY=214.; QK=1.3          # QK: 2a runs 1.3 times as fast as its own table of times
C2='assets/cut/s02/'; TX,TY,TRR=0.,80.,370.
WHO='''in_archer hs_yellow_sitter sk_walker kk_frog_lamp div_spotted feather_bird beast_blue cn_jar_face griet kk_black_hare sword_fish strap_head tr_jinn_mauve kk_drum_fish in_green_asura helmet_red cn_guard_snake
 lute_walker kk_hat_frog kk_flag_goblin div_orange_skirt cock_runner sk_leaf_dancer kk_ringstaff_bird flute_elder rk_headache flame_bowl beast_red kk_lute frog_belly in_pink_asura kk_mallet cn_leaner mirror_fan
 hs_grey_dog kk_broom_archer kk_ear_dog hs_beak_warder div_headstand white_runner fish_dancer kk_rake_lifter tr_jinn_green hs_orange_sifter kasa_walker nose_plank mason_hat knife_hat_crawler lizard_helm sk_lute hood_knife
 kk_tub_fanner hat_devil hood_grin cn_table_head div_white_lifter red_ape trumpet_knight kk_cloth_maple bone_strider mace_howler hat_pusher knife_knight pegleg_dancer adze_black beak_official deer_man duck_pusher jug_man
 scythe_knight shield_knight snout_bell stove_cap potlid_cape cn_rock_lifter div_akvan_bearer hs_grey_dog red_hound croc_archer back_walker barrel_rider'''.split()
FLY='jp_ibaraki_flying moth_lady fish_fly fish_bat mouse_moth fish_flying moon_bird bird_goose vigne_wing helmet_beetle feather_bird kasa_flying_open fish_grin egg_fly hat_flying moth_dragon div_akvan_bed magpie_fall lizard_fall red_hound'.split()
def setup(S):
    tune27.on(); ix=FL.index(); SURF='kk_flag_goblin div_orange_skirt cock_runner'.split(); W=[n for n in dict.fromkeys(WHO) if n in ix and n not in FLY and n not in('beast_red','mace_howler','div_akvan_bearer')]; fl=[n for n in dict.fromkeys(FLY) if n in ix]
    S.who=W; S.wild=cast(S,names=W); S.small=cast(S,names=W,size='far'); W2=[n for n in W if n not in SURF]; S.C=[cast(S,names=W2[i::4]) for i in range(4)]; S.fly=cast(S,names=fl); Q=[n for n in W if n not in GANG and n not in JUMP]; S.onland=Q[:42]; S.C2=[cast(S,names=(Q[42:]+fl)[i::4]) for i in range(4)];          # 2d: those on the sheets, those in the air and those who jump are different people
    S.flyn=fl
    S.cr=crumple27.Crumple(S); S.m=S.cr.m; S.R3=S.cr.R; R=S.R3; S.wv=wave27.Wave(S,R); S.cr.wave=S.wv
    S.ph=Puppet(S,R27)
    S.phn=Puppet(S,R27+'_near')          # the ploughman for the near view (bake_bat.py)
    S.gowns=[S.tex(R27.replace('ploughman',f'gown{i}.png')) for i in(1,2,3)]; f_=S.tex(R27.replace('ploughman','fist.png')); CF.HANDS['fist27']=(R27.replace('ploughman','fist.png'),(.5,.66),17.*f_.size[1]/f_.size[0])
    for n in('yellow','green','bluelady','pointer','redhood','orange'): setattr(S,'v_'+n,Puppet(S,CAST+'vil_'+n))
    S.hell=Land(S,R,O+'panel_hell.png',2380,31,panel=250,row=230,tint=(1.10,1.04,.98)); S.val=Land(S,R,O+'panel_val.png',2100,33,panel=230,row=210)
    S.hell2=Land(S,R,O+'panel_hell.png',2380,37,panel=150,row=150,tint=(1.12,1.06,1.)); S.val2=Land(S,R,O+'panel_val.png',2300,39,panel=130,row=130)          # the same two sheets after the crash: smaller creases
    S.fieldt=S.tex('assets/plates/s02/field3.png'); S.lip=lips(S); S.tongL=tongue_tex(S,O+'panel_hell.png',1); S.tongR=tongue_tex(S,O+'panel_val.png',0)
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
    p=step(t)*QK; t=t*QK; m=S.m; S.edge=.85; S.camera(keys(t,[(0,0),(.4,0),(2.1,-318,smooth),(2.5,-330)]),keys(t,[(0,0),(.4,0),(2.1,62,smooth),(2.5,58)]),0,keys(t,[(0,1.),(.4,1.),(2.1,1.50,smooth),(2.5,1.54)])); S.film=0.; k=0.; tt=min(p,STOPA); up=ramp(p,STOPA,STOPA+.375)
    S.post.update(paper=.30,vig=.26,sat=1.,contrast=1.04,gain=(1.025,1.,.955))
    def team(S,_):
        """horse and plough stand; the man looks up, then takes off his cap"""
        h0,p0=S.horse,S.plough
        class Wrap:
            def __init__(w,P,f): w.P,w.f=P,f
            def __getattr__(w,n): return getattr(w.P,n)
            def draw(w,*a,**kk): kk['pose']=w.f(kk.get('pose') or {}); return w.P.draw(*a,**kk)
        S.horse=Wrap(h0,lambda q:add({a:(v*(1-up) if a in('foreN','foreF','hindN','hindF') and isinstance(v,(int,float)) else v) for a,v in q.items()},dict(head=-27*up,tail=16*math.sin(p*5)*up)))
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
def lips(S):
    """the ground that is thrown up along the cut: sods of very different size that lean AWAY from the blade, highest beside it"""
    r=np.random.RandomState(21); V=[];T=[];sh=[];base=[]; n=0; IM=170.
    for x,hh,w,ln in((IM-60,430,230,-24),(IM+70,520,190,27),(IM+215,270,250,44),(IM+370,120,190,50),(IM-300,250,330,-34),(IM-560,130,240,-30),(IM-800,90,300,-20),(IM+150,170,110,12),(IM-170,190,120,-10),(IM-430,110,130,-46),(IM+300,190,80,36),(IM-20,300,90,4)):
        b=len(V); m=7; L=[];R_=[]
        for j in range(m):          # a tongue of earth, bent over at its end
            f=j/(m-1); ww=w*(1-f)**.75*(.5+.22*r.rand()); L.append((-ww+r.uniform(-.07,.07)*w+ln*1.9*f*f,-hh*f*(1-.18*f))); R_.append((ww+r.uniform(-.07,.07)*w+ln*1.9*f*f,-hh*f*(1-.18*f)+r.uniform(-.04,.04)*hh))
        for l,q in zip(L,R_): V+=[(x+l[0],l[1]),(x+q[0],q[1])]
        for j in range(m-1): k=b+2*j; T+=[(k,k+1,k+2),(k+1,k+3,k+2)] if r.rand()<.5 else [(k,k+1,k+3),(k,k+3,k+2)]
        sh+=[n]*(2*(m-1)); base.append((x,ln)); n+=1
    g=Geo(V,T,sh); g.base=np.array(base,float); g.dm=tearmap(S._gl,g,pad=1); g.UV=np.stack([(g.V[:,0]+1300)/1500.,.60+(g.V[:,1]%330)/330*.36],1); g.r=r.rand(n,5); return g
def fires(S,t,L,E,h,seed,inn=0.,**k):
    """fire that comes out from BEHIND a torn edge: call it before the sheet is drawn. E = (u,v,k,lean) on the sheet"""
    p=step(t)
    for i,(u,v,kk,ln) in enumerate(E):
        x,y=L.at(u,v); n=int(p*8+rnd('fi',seed,i)*7); j=(n*5+i*3)%6; hh=(h[0]+(h[1]-h[0])*rnd('fb',seed,i))*kk*(.8+.4*rnd('fc',seed,i,n)); a=math.radians(ln); S.sprite(O+f'flame{j}.png',x-.34*hh*math.sin(a)-inn*hh,y+.30*hh*math.cos(a),h=hh,anchor=(.5,1.),flip=n%2==0,rot=ln+7*math.sin(p*5+i),tint=(1.5,.98,.58),emit=.30,wave=(hh*.05,hh*.8,p*7+i,1),wave_pin='bottom',**k)
def light_at(S,x,y,r,col,k=1.):
    """a pool of firelight on everything that is painted so far"""
    a,b,_=S.project(x,y,0)[:3] if len(S.project(x,y,0))>2 else (*S.project(x,y,0),0); S.shader('uniform vec2 c; uniform float r,k; uniform vec3 col; vec4 image(vec2 p){ float d=length((p-c)*vec2(1.,1.15))/r; return vec4(col*k*exp(-d*d*2.2),0.); }',dict(c=(a/540.,-b/540.),r=r/540.*S.cam[3],k=k,col=tuple(col)),blend='add')
def pool(S,x,y,r,dark=(.40,.29,.31),k=1.):
    """the plan of light: one bright place (x,y), everything away from it sinks into a warm dark"""
    q=S.project(x,y,0); S.shader('uniform vec2 c; uniform float r,k; uniform vec3 col; vec4 image(vec2 p){ float d=length((p-c)*vec2(.80,1.))/r; float m=smoothstep(.45,1.45,d+.18*(fbm(p*2.3)-.5))*k; return vec4(mix(vec3(1.),col,m),1.); }',dict(c=(q[0]/540.,-q[1]/540.),r=r/540.*S.cam[3],k=k,col=tuple(dark)),blend='mul')
def veil_(S,x,y,r,col=(.115,.070,.075),k=.6,asp=.8,a=.45,b=1.5,left=-9.):
    """one quiet tone over everything away from (x,y): the scraps there lose their contrast and become one mass. left: on the screen, half pictures; to the left of it nothing is veiled"""
    q=S.project(x,y,0); S.shader('uniform vec2 c; uniform float r,k,asp,a,b,left; uniform vec3 col; vec4 image(vec2 p){ float d=length((p-c)*vec2(asp,1.))/r; float m=smoothstep(a,b,d+.22*(fbm(p*2.1)-.5))*smoothstep(left,left+.45,p.x); return vec4(col*(.8+.4*fbm(p*3.+7.)),m*k); }',dict(c=(q[0]/540.,-q[1]/540.),r=r/540.*S.cam[3],k=float(k),col=tuple(col),asp=asp,a=a,b=b,left=float(left)))
def turn_(x,y,ro,X,Y): a=math.radians(ro); return x+(X-x)*math.cos(a)-(Y-y)*math.sin(a),y+(X-x)*math.sin(a)+(Y-y)*math.cos(a)
def ploughteam(S,t,x,y,H,ro,tint,mode,j=0.,man=True,pl=(0.,0.,0.),hrot=None,lit=1.):
    """horse, plough and ploughman: one group, so that the eye keeps them from the field on to the crest. (x,y) the ground under the horse; H = height of the horse. mode 'stand' (he looks up at it), 'duck' (arm over his head), 'hit' (all three leave the ground), 'ride' (the horse gallops, he hangs on the handle of the plough like a flag). man=False: he has gone; pl = (dx,dy,turn) of a plough that has come loose. Returns the middle of his body"""
    p=step(t); m=S.m; k=H/250.; k2=int(p*8)%2; fx=dict(tint=tint,shadow=.45,shadow_off=(6,10),shadow_blur=10); fm=dict(fx,tint=tuple(v*lit for v in tint)); out=None
    rt=lambda X,Y,d:(X*math.cos(math.radians(d))-Y*math.sin(math.radians(d)),X*math.sin(math.radians(d))+Y*math.cos(math.radians(d)))
    with turned(S,x,y,ro):
        if mode in('stand','duck'): pose=add(m.horse_pose(.3),dict(head=-24 if mode=='stand' else -34))
        elif mode=='hit': pose=add(m.horse_pose(.3),dict(head=-26,foreN=-52,foreF=-70,hindN=10,tail=30))
        else: pose=[dict(foreN=-62,foreF=-44,hindN=34,hindF=48,head=-6,tail=44),dict(foreN=-18,foreF=8,hindN=-8,hindF=14,head=-22,tail=26)][k2]
        hy=y-j; hr=hrot if hrot is not None else -20 if mode=='hit' else (-9,5)[k2] if mode=='ride' else 0; px,py=x-440*k+pl[0],y-j*.6+pl[1]-(20*k*(1-k2) if mode=='ride' and man else 0); r1=pl[2]+(-9 if mode=='hit' else (-8,3)[k2] if mode=='ride' and man else 0)
        S.sprite('assets/cut/s27/plough.png',px+155*k,py-70*k,scale=.22*k,anchor=(.5,.51),rot=r1,**fx) if pl[2] else S.sprite('assets/cut/s27/plough.png',px,py,scale=.22*k,anchor=(.0,1),rot=r1,**fx)
        if not pl[2]:          # the traces: from the beam of the plough to the harness
            a=rt(288*k,-94*k,r1)
            for X,Y in((-150*k,-150*k),(-120*k,-118*k)): b=rt(X,Y,hr); FL.rope(S,(px+a[0],py+a[1]),(x+b[0],hy+b[1]),w=3.4*k,sag=0.,col=(.16,.08,.05))
        S.horse.draw(x,hy,H,t=t,pose=pose,rot=hr,seed=2,**fx)
        if not man: return None
        mh=205*k*1.06
        if mode=='stand': S.ph.draw(px-46*k,y,mh,t=t,pose=dict(up=14,fore=-38,head=-28,torso=-9),face='bare',show=('cap',),flip=True,seed=1,**fm); out=(px-46*k,y-mh*.5)
        elif mode=='duck': S.ph.draw(px-52*k,y+4*k,mh*.95,t=t,pose=dict(up=148,fore=34,head=-6,torso=15,legL=24,legR=-24),face='fright',flip=True,seed=1,**fm); out=(px-46*k,y-mh*.5)
        elif mode=='hit': S.ph.draw(px-66*k,y-j*1.2,mh,t=t,pose=dict(up=122,fore=-30,head=-20,torso=-12,legL=34,legR=-38),face='fright',flip=True,rot=12,seed=1,**fm); out=(px-46*k,y-j-mh*.5)
        else:          # his fist sits on the end of the handle, the body streams behind
            a=72+9*math.sin(p*11); ps=dict(up=-158,fore=-14,head=-34,torso=-4,legL=(38,4)[k2],legR=(-20,-48)[k2]); h_=rt(16*k,-100*k,r1); hd=(px+h_[0],py+h_[1]); M=S.ph.solve(0,0,mh,ps,False,a,1.,0.); q=S.ph.point(M,'fore',246,366); X,Y=hd[0]-q[0],hd[1]-q[1]; M=S.ph.solve(X,Y,mh,ps,False,a,1.,0.); S.grab=[turn_(x,y,ro,*S.ph.point(M,'torso',*q_)) for q_ in((72,250),(196,158))]; S.ph.draw(X,Y,mh,t=t,pose=ps,face='fright',rot=a,seed=1,jitter=0.,**fm); out=(X,Y)
    a=math.radians(ro); return x+(out[0]-x)*math.cos(a)-(out[1]-y)*math.sin(a),y+(out[0]-x)*math.sin(a)+(out[1]-y)*math.cos(a)
# ------------------------------------------------ the winged jaw that takes the ploughman (pieces: bake_bat.py)
RED=(.66,.27,.22)          # the red ones who pull at the king keep the dark red of their picture
FX,FY,FD=10.,-330.,.46          # where it flies over the slab, how large
EL,ER,EM,BL=(384.,612.),(1066.,462.),(725.,537.),560.          # its elbows in the picture, the point between them, the length of a forearm
def beat2(t): return (-16,6,20,4)[int(round(step(t)*8))%4]
def bat(S,t,x,y,d,rot,beat,hL=None,hR=None,arms=True,tint=(1.,1.,1.),body=True,which='LR'):
    """(x,y) = the point between its elbows, d = size, hL hR = where its two hands are (None: stretched out for him)"""
    a=math.radians(rot); at=lambda u,v:(x+d*((u-EM[0])*math.cos(a)-(v-EM[1])*math.sin(a)),y+d*((u-EM[0])*math.sin(a)+(v-EM[1])*math.cos(a))); O_='assets/cut/s27/bat_'; fx=dict(edge=.25,contrast=1.06,shadow=.5,shadow_off=(12*d,22*d),shadow_blur=18*d,tint=tint)
    if body:
        S.sprite(O_+'wingR.png',*at(800,170),scale=d*1.16,rot=rot-8-beat,anchor=(80/556,170/460),**fx); S.sprite(O_+'wingL.png',*at(425,235),scale=d*1.22,rot=rot+34+beat,anchor=(425/480,105/530),**fx); S.sprite(O_+'body.png',x,y,scale=d,rot=rot,anchor=(EM[0]/1276,EM[1]/797),**fx)
        S.sprite(O_+'eyes.png',x,y,scale=d,rot=rot,anchor=(EM[0]/1276,EM[1]/797),emit=.85,tint=(1.25,1.1,.9),edge=0.)
    if arms:
        for n,e,h,df in(('L',EL,hL,(120,430)),('R',ER,hR,(-20,420))):
            if n not in which: continue
            ex,ey=at(*e); h=h or (ex+d*df[0],ey+d*df[1]); q=math.hypot(h[0]-ex,h[1]-ey); k=q/BL; S.sprite(O_+f'arm{n}.png',ex,ey,scale=min(d*1.12,max(d*.72,k)),rot=math.degrees(math.atan2(h[1]-ey,h[0]-ex)),anchor=(60/880,.5),**{**fx,'shadow_off':(6*d,10*d),'shadow_blur':9*d})
def over(hL,hR,d,k=1.):
    """where it has to be so that both hands hold: above them, arms stretched"""
    w=(684*d-abs(hR[0]-hL[0]))/2; h=BL*d*k; return (hL[0]+hR[0])/2,(hL[1]+hR[1])/2-math.sqrt(max((.5*h)**2,h*h-w*w))
def hunt(S,t,L):
    """2c: from the slab it flies in over his head, takes him from ABOVE by the shoulders of his coat and tears at him"""
    p=step(t); u=smooth(clamp((p-T2)/.75)); d=FD+(.46-FD)*u; hL,hR=S.grab; X,Y=over(hL,hR,d); x0,y0=L.at(.89,.735); x0+=FX; y0+=FY; got=p>=4.75; j=-20*(int(p*8)%2) if got else 0
    bat(S,t,x0+(X-x0)*u,y0+(Y-y0)*u+j-(60*math.sin(u*math.pi)),d,10-6*u,beat2(t),*((hL,hR) if got else (None,None)))
IM=170.; WUP=HITB+.80          # where the blade stands in the ground; when the ground begins to rise
GX=1030.; DX,DY=710.,0.          # the stage of 2c lies 710 further to the left: the slab, the crest and the team stand at the same place on both sides of the cut at 4.0
def slab(S,t,x=0.,y=0.,e=1.,rough=0.): return S.hell.put(460-290*e**2.2-x,-800+1000*e**2.0+GY-190+rough-y,(.985,.80),1.0,33-22*e**2)
def slab_fire(S,t,L,e=1.,right=True,top=True,lo=1.,cut=.60):
    if right: fires(S,t,L,[(.955,(cut+(.84-cut)*(e>=1))*i/17,(.70+.45*rnd('fg',i))*lo,40+16*rnd('fl',i)) for i in range(18)],(330,540),5,inn=.21+.20*min(1,(1-e)*5))
    if top: fires(S,t,L,[(.04+.92*i/12,.06,.55+.4*rnd('fe',i),10) for i in range(13)],(240,430),6)
def riders(S,t,L,h,lt,hopk=0.,vmax=.84):
    """who rides on the slab: a crowd that sticks to the sheet; after the blow they pour over its edge"""
    p=step(t); N=[]
    for i in range(74):
        a,b,c=rnd('ra',i),rnd('rb',i),rnd('rc',i); vv=.44+.38*b**.9; uu=.02+.93*a; hh=44+190*((vv-.44)/.38)**1.7
        if h>.25: uu=min(1.12,uu+(h-.25)*(.16+.2*c)*(1+1.2*b))
        if vv<=vmax: N.append((hh,uu,vv,i))
    for rk,(hh,uu,vv,i) in reversed(list(enumerate(sorted(N,reverse=True)))):
        if uu>.975: x,y=L.at(.975,vv); x+=(uu-.975)*2380; y+=600*(uu-.975)**1.2*8*.3
        else: x,y=L.at(uu,vv)
        y-=hopk*(.5+rnd('ho',i))*hh/150; x+=hopk*.2; one(S,t,S.who[(rk*7+2)%len(S.who)],x,y,hh,rot=L.rot*.8+8*math.sin(p*5+i),face=1,gait='run' if h>.25 or h<0 else 'cheer',rate=2.6,light=lt(hz=(40,150,.62),amb=(.40,.32,.34),key=(1.05,.80,.62)),seed=i,amp=1.5)
def blade(S,t):
    hr=t-HITB; hold=0<=hr<.25; S.camera(keys(t,[(T1,340),(HITB,370),(HITB+.65,385),(T2,781,smooth)]),keys(t,[(T1,-140),(HITB+.65,-140),(T2,-61,smooth)]),0,keys(t,[(T1,1.02),(HITB+.6,1.07),(T2,1.06/1.03,smooth)]),keys(t,[(T1,-1.),(HITB,-1.6),(HITB+.12,1.6),(HITB+.7,1.),(T2,-4.6,smooth)])); shake(S,t,[(HITB,1.15)],trem=(0 if hold else 5) if hr>=0 else 2+3*ramp(t,T1,HITB)); S.edge=.85
    if hold: t=HITB+.001          # THE HIT and two poses of nothing: only the picture shakes, everything in it stands still
    h=t-HITB; p=step(t); g_=max(0.,h-.25); m=S.m; V=S.cr.V; dark=ramp(t,HITB-.40,HITB+.12)
    fx=dict(tint=(.46+.22*dark,.33+.20*dark,.38+.16*dark))
    S.sprite(V['sky'],-1300,-640,scale=.95,anchor=(0,0),z=9000,**fx)
    for n in('far','patmos','july','clump_far','water','clump_b','bank','hedge','bank2','clump_a','bush_a','bush_b','field'): valley.plane(S,V,n,m.SET,**fx)
    # its light comes first: the sky over there glows, burning scraps rain down, the shadow under it grows
    e=clamp((t-(T1+.10))/(HITB-T1-.10)); up=ramp(t,T1,HITB)
    light_at(S,-160,-760,980,(1.15,.34,.06),.35+.85*up)
    if h<0: S.shader('uniform float x0; vec4 image(vec2 p){ float s=smoothstep(x0+.25,x0-.5,p.x+.35*(p.y+1.)); s*=smoothstep(-.35,-.62,p.y); return vec4(mix(vec3(1.),vec3(.30,.22,.27),s),1.); }',dict(x0=-1.9+2.7*up),blend='mul')
    if g_>0:          # when it goes on, all birds rise at once and for a moment keep the shape of the hills they sat on
        r=np.random.RandomState(6); BX=r.uniform(420,1700,100); base=np.interp(BX,[400,700,1000,1250,1700],[-10,30,-60,-190,-120]); BY=base-150*min(1,g_*4)-420*max(0,g_-.25)**1.2-40*r.rand(100); birds(S,t,np.stack([BX+60*(r.rand(100)-.5)*g_*4,BY],1),22,tint=(.25,.17,.2))
    L=slab(S,t,0,0,e,26*math.exp(-hr*7)*math.cos(hr*40) if 0<hr<.12 else 0); R=S.R3
    slab_fire(S,t,L,e); R.glow=(.0,(1.25,.46,.12),0,1.); R.begin(); L.draw(20,amp=1.0,ember=1.,thick=34.,crack=.3,t=t,wob=0 if h>0 else 10*(1-e)); R.end(.85)
    sky_of_hell(S,t,L); lt=clear(warm()); hopk=60*math.sin(g_/.25*math.pi) if 0<g_<.25 else 0
    if e>.4: far(S,t,S.small,[(*L.at(u_,.40),) for u_ in(.0,.3,.6,.90)],n=260,h=(16,34),rows=4,depth=60,z=0,light=lt(fog=(.30,.09,.05)),seed=3)
    riders(S,t,L,h,lt,hopk)
    # the first of the horde, large, at the front of the sheet: he wants the ploughman
    if e>.35: x,y=L.at(.79+.10*min(1,g_*1.4),.735); bat(S,t,x+FX,y+FY-hopk*2,FD,8+(-10 if h<.25 else 5*math.sin(p*9)),beat2(t))
    # the ground, cut open: at the blow sods stand up along the cut, then dust and clods
    if h>0:
        u=.30+.70*min(1,g_*2.4)
        for i,(x,w,a) in enumerate(((IM-70,360,-1),(IM+130,400,1),(IM-420,420,-1),(IM+420,380,1),(IM-820,440,-1),(IM+20,300,1))): smoke(S,(1,3,4)[i%3],x+a*150*u,GY+6-120*u*(1-.12*i),w*(.42+.62*u),rot=i*70+a*40*u,o=.95-.35*max(0,h-.3),tint=(.95,1.25,1.15))
        k=.60+.40*back_out(min(1,g_/.12)); g=S.lip; bx=g.base[g.vs,0]; r=g.r[g.vs]; an=np.radians(g.base[g.vs,1]*(.45+.9*min(1,g_*1.6))+(r[:,0]-.5)*10); X0=g.V[:,0]-bx; Y0=g.V[:,1]*k*(1+.15*r[:,1])*(1+.12*min(1,g_*3)); co,si=np.cos(an),np.sin(an); W=np.stack([bx+co*X0-si*Y0,GY+24+si*X0+co*Y0,-20-40*r[:,3]+.30*Y0],1); R.begin(); R.draw(S.fieldt,g,W,g.UV,hgt=30+r[:,4]*30,op=.6,dm=g.dm,k=.5,rimk=.45,tint=(1.12,.80,.62),vell=(.44,.27,.16),crack=.15,shmin=.30,shmax=1.7); R.end(.9)
    for x0 in(-1000,-120,760,1640): S.sprite(V['field'],x0,GY+12,scale=1.28,anchor=(0,0),tint=tuple(v*(.46+.46*dark) for v in(1.0,.84,.80)),shadow=.5,shadow_off=(0,-8),shadow_blur=20)
    if h>0:          # where the burning edge has cut in, the field burns: no straight line between the two pictures
        for i in range(26):
            x=IM+46-i*46-14*rnd('gl',i); n=int(p*8+rnd('gk',i)*7); hh=(56+120*rnd('gm',i)**2)*(1.25 if i<4 else 1.); S.sprite(O+f'flame{(n*5+i*3)%6}.png',x,GY+30+30*rnd('gn',i),h=hh,anchor=(.5,1.),flip=n%2==0,rot=14*math.sin(p*5+i),tint=(1.35,.72,.34),emit=.2)
        light_at(S,IM-420,GY+30,640,(.95,.30,.05),.40)
    if h>=0:          # clods and crumbs: at the blow they hang over the cut, then they fly. A few are as large as a man
        q=.05+g_*1.15; r=np.random.RandomState(12); n=700; a=r.rand(n,7); sg=np.where(a[:,0]<.42,-1.,1.); v=420+1600*a[:,1]**1.3; vx=sg*(80+1000*a[:,2]**1.4); qq=q+.03; x=IM+sg*30+vx*qq; y=GY+10-v*qq+900*qq*qq; z=3+20*a[:,3]**4+4*a[:,4]; z=np.where(a[:,3]>.985,22+26*a[:,4],z); col=np.array([(.30,.18,.10),(.22,.13,.08),(.40,.25,.14),(.34,.20,.11),(1.6,.62,.14)])[(a[:,5]*4.4).astype(int)]; S.points(np.stack([x,y],1),np.stack([z,z*(.4+.6*abs(np.sin(qq*12+a[:,6]*9)))],1),np.concatenate([col,np.ones((n,1))],1),rot=a[:,6]*360+qq*500*(a[:,2]-.5),img=S.cr.chip)
        light_at(S,IM+60,GY-330,620,(1.0,.40,.08),.42+.06*math.sin(p*9))
    w=t-WUP; f=clamp(w/(T2-WUP)); tn=tuple(a+(b-a)*dark for a,b in zip((.60,.44,.48),(1.14,.94,.80))); gx,gy=GX,GY+140
    if w>0: R.glow=(.8,(1.25,.46,.12),-300,500.); R.begin(); S.wv.draw(t,250+450*f**1.3,GY+190+51*f,min(.94,f*1.7),30,big=.80+.20*f); R.end(.95)
    man=.95+.42*up
    if w<=0:
        for x_,w_ in((gx,400),(gx-560,230)): m.ground(S,x_,gy+5,w_,26,.5)
        j=96*math.sin(min(1,g_/.25)*math.pi*.5) if g_<.25 else max(0,96-1500*(g_-.25)**2); ploughteam(S,t,gx+(60*ramp(t,3.2,WUP)),gy,400,0,tn,'stand' if t<HITB-.25 else 'duck' if g_<=0 else 'hit' if g_<.375 else 'ride',j if g_<.375 else 0.,lit=man)
    else: x_,y_,a_=S.wv.top(.70); u=smooth(min(1,f*1.7)); X0=gx+60; ploughteam(S,t,X0+(x_-X0)*u,gy+(y_+30-gy)*u,400,(-11+6*math.sin(p*5))*u,tn,'ride',0,lit=1.15); R.begin(); S.wv.saddle(t,60,f); R.end(.9)
    S.sprite(V['near_grass'],-420,GY+215,scale=.80,anchor=(0,0),tint=(.40,.32,.28),shadow=.4)
    if h<0:          # burning scraps, before it is there itself
        r=np.random.RandomState(5); a=r.rand(90,5); y=-760+(t-T1)*(700+700*a[:,0])-260*a[:,1]; S.points(np.stack([-600+1500*a[:,2]**1.3+30*np.sin(t*7+a[:,3]*9),y],1),4+13*a[:,4]**3,np.tile((2.3,.85,.18,1.),(90,1)),rot=a[:,3]*360+t*300,img=S.cr.chip)
    sparks(S,t,-900,1100,-300,300,190,3); post(S,sat=1.06,vig=.42)
def sky_of_hell(S,t,L):
    """the flying ones over hell's horizon"""
    lt=clear(warm(rim=(3.2,1.5,.5)))
    for i in range(16):
        a=(rnd('sa',i)+t*(.10+.10*rnd('sb',i)))%1; x,y=L.at(.05+.95*a,.10+.24*rnd('sc',i)); one(S,t,S.flyn[i%len(S.flyn)],x,y+12*math.sin(t*4+i),54+90*rnd('sd',i),rot=L.rot,face=1,gait='fly',rate=2.2,anchor='mid',light=lt(hz=(30,150,.4)),seed=i)
# ------------------------------------------------ 2c
def ride(t,K):
    """camera-fixed place: keys (time, x, y, rot)"""
    return tuple(keys(t,[(k[0],k[i]) for k in K]) for i in(1,2,3))
TB=5.25          # the crest breaks: horse and plough shoot over it, the winged one has the ploughman by the coat
UP=6.625; TF,TL=6.60,7.20          # he flies up out of the picture with him; behind them the top of the castle breaks off, comes down
CT=crumple27.curve([(T2,1.),(TB,2.45),(5.95,3.35),(T3,4.95)])
def crease(S,t):
    c=CT(t); p=step(t); cr=S.cr; h=t-HITB; R=S.R3; sx=float(np.interp(c,[1.,2.35,3.],[0,700,760]))          # the burning slab goes on through the land and drives the wave before it
    L=slab(S,t,DX-sx,DY); on=c<2.75
    def slab_(R,t_,lev):
        if on: R.end(.9); slab_fire(S,t,L,1.,top=False,lo=.95); R.begin(); L.draw(lev+8,amp=1.,ember=1.,thick=34.,crack=.3,t=t)
    crumple27.LAND=CT(TL); cr.c['castle'].late=(0,CT(TF)); cr.draw(c,acts=dict(furrow=slab_),hide=('man','plough','horse')); S.edge=.85; CAM=list(S.cam); lt=clear(warm(dir=(-.55,-.80))); wv=S.wv
    x,y,a=wv.top(.70)
    # the plan of light: one bright place, the broken land behind it sinks into one quiet warm dark. First the crest, then the ploughman and who has caught him, then the tower
    k_=1-ramp(c,2.55,3.05)
    if k_>0: veil_(S,x-150,y+40,560,k=.74*k_,left=S.project(*L.at(.955,.45),0)[0]/540.+.12 if on else -9.)
    if k_<1: c0=list(S.cam); S.camera(0,0,0,1.); veil_(S,keys(t,[(5.6,-150),(6.3,-260),(6.9,120),(T3,330)]),60,520,col=(.135,.060,.045),k=.70*(1-k_),asp=.72); S.cam=c0
    light_at(S,CAM[0]-900/CAM[3],CAM[1]+60,900,(.85,.24,.04),.50)
    if on: riders(S,t,L,h,lt,vmax=.66)
    rampage(S,t,c,CAM,lt)
    # two of the village, thrown right over the plough: large, before the open sky
    S.camera(0,0,0,1.,CAM[4]*.5)
    for i,(P,t0,x0,y0,vx,vy,hh,sp) in enumerate(((S.v_bluelady,4.125,-520,-20,1010,-1180,400,-200),(S.v_green,4.5,430,-270,330,-640,340,210))):
        q=step(t)-t0
        if 0<=q<(1.0,.86)[i]: thrown(S,P,x0+vx*q,y0+vy*q+1130*q*q,hh,t,-20+sp*q,i,face='scared',tint=(1.12,1.04,.96))
    S.camera(*CAM[:4],CAM[4]); q=t-TB; pq=step(t)-TB; b_=11*math.sin(p*5)
    if c<3.5:
        r=np.random.RandomState(3); a=r.rand(150,5); ph=(c*(1.2+a[:,0])+a[:,1])%1; S.points(np.stack([x+120-900*ph*a[:,2]-160*a[:,3],y+10-300*ph*(1-ph)*4*a[:,4]+60*a[:,3]],1),3+15*a[:,4]**4,np.concatenate([np.array([(.30,.18,.10),(.40,.25,.14),(.78,.66,.46)])[(a[:,3]*3).astype(int)],np.ones((150,1))],1),rot=ph*700*(a[:,2]-.5),img=S.cr.chip)
        if q<0:          # they ride. The winged one comes nearer over his head, at 4.75 it has him by the shoulders of his coat, from above, and pulls
            u=ramp(t,T2,4.875); g=ploughteam(S,t,x,y+30-14*abs(math.sin(p*8)),400,-11+6*math.sin(p*5),(1.18,1.08,.98),'ride',lit=1.12); S.saddle_=None; R.begin(); wv.saddle(t,60,1.); R.end(.9)
            hunt(S,t,L)
        else:          # the crest breaks under them
            ploughteam(S,t,x+500*pq,y+30-(980*pq-1500*pq*pq),400,-8,(1.18,1.08,.98),'ride',man=False,pl=(-260*pq,-150*pq+900*pq*pq,-20-260*pq),hrot=-34+92*pq)
            R.begin(); wv.saddle(t,60,1.,loose=q); R.end(.9)
    woman(S,t); painter_by(S,t,c); keepfall(S,t)
    if t>TB: S.camera(0,0,0,1.); r=np.random.RandomState(9); a=r.rand(90,6); z=6+34*a[:,3]**3; S.points(np.stack([60+(a[:,0]-.45)*1500*q-140+280*a[:,4],-40-1300*a[:,1]*q+1500*q*q+200*a[:,5]],1),np.stack([z,z*(.4+.6*abs(np.sin(q*9+a[:,2]*9)))],1),np.concatenate([np.array([(.36,.44,.18),(.40,.25,.14),(.30,.50,.60),(.78,.66,.46)])[(a[:,2]*4).astype(int)],np.ones((90,1))],1),rot=a[:,2]*360+q*500*(a[:,0]-.5),img=S.cr.chip)          # the crest flies to pieces
    taken(S,t)
    w=1-ramp(c,1.,1.8); S.post.update(vcol=(.12,.04,.04),gain=(1.03-.08*w,.99-.16*w,.93-.12*w))
def woman(S,t):
    """right before the lens she runs from all of it; she is gone before the winged one seizes the ploughman"""
    q=t-T2+.10
    if not 0<=q<1.05: return
    p=step(t); s=math.sin(p*16); S.camera(0,0,0,1.); S.v_redhood.draw(-1180+2100*q,1000+24*abs(s),740,t=t,pose=dict(torso=14,head=-10,legL=46*s,legR=-46*s,shinL=26*max(0,-s),shinR=26*max(0,s),armR=-120+18*s,armL=-96-18*s,foreL=-30),face='scared',seed=5,tint=(1.10,.92,.80),shadow=.5,shadow_off=(14,24),shadow_blur=22)
TAKE=[(5.25,-250,50,.52,.62,18),(5.375,-215,25,.51,.74,2),(5.5,-160,-15,.50,.86,4),(5.625,-135,-20,.51,.90,-5),(5.75,-110,130,.66,1.66,3),(6.375,-100,122,.67,1.70,-3),(6.5,-100,170,.67,1.70,2),(UP,-60,-330,.67,1.68,8),(UP+.125,-20,-960,.66,1.66,12),(UP+.25,0,-1900,.66,1.64,14)]          # time, the point between its two hands on the screen, size of the demon, size of the man, how far he swings
def taken(S,t):
    """THE HEART OF THE SCENE. The winged jaw hangs in the air ABOVE the ploughman and has him by the shoulders of his coat, arms stretched: he hangs upright under it, kicks, reaches down for his plough. First both whole, then near (his face), then up and out of the picture. The two bodies never touch"""
    p=step(t)
    if p<TB or p>UP+.26: return
    gx,gy,d,k,rm=(keys(p,[(q[0],q[i]) for q in TAKE],ease=lambda v:v) for i in range(1,6)); held=5.75<=p<=6.375; b=int(round(p*8)); gy+=(0,-14)[b//2%2]*held; hv=ramp(p,5.25,5.625)*(1-ramp(p,UP,UP+.25)); S.camera(0,0,0,1.)
    veil_(S,60,-20,700,col=(.115,.045,.040),k=.80*hv,asp=.70,a=.0,b=.9)
    beat=pick(p,[(0,20),(5.375,-18),(5.5,20),(5.625,-6),(5.75,8),(6.0,-10),(6.25,8),(6.5,26),(UP,-26),(UP+.125,14)]); mh=834*k; f=b//2%2
    ps=dict(up=(-56,-44)[f],fore=(84,64)[f],head=(-10+4*f,-62,8,1.2,1.2),legL=(34,-8)[f],legR=(-30,16)[f],shinL=(38,12)[f],shinR=(14,52)[f]); M=S.phn.solve(0,0,mh,ps,False,rm,1.,0.); q=S.phn.point(M,'torso',384,356); X,Y=gx-q[0],gy-q[1]
    M=S.phn.solve(X,Y,mh,ps,False,rm,1.,0.); hL,hR=S.phn.point(M,'torso',182,350),S.phn.point(M,'torso',588,376); bx,by=over(hL,hR,d); bat(S,t,bx,by,d,4+(2 if f else -2)*held,beat,arms=False)
    man=lambda hide:S.phn.draw(X,Y,mh,t=t,pose=ps,hide=hide,rot=rm,jitter=0.,seed=1,edge=.2,tint=(1.32,1.14,1.0),contrast=1.05,shadow=.5,shadow_off=(5*k,9*k),shadow_blur=9*k)
    man(()); bat(S,t,bx,by,d,4+(2 if f else -2)*held,beat,hL,hR,body=False)          # its claws lie on the shoulders of the coat
def keepfall(S,t):
    """the top of the castle breaks off, tips over, comes down towards us and stops a hand's breadth from the painter's back. She does not look round"""
    if t<TF: return
    S.camera(0,0,0,1.); u=clamp((t-TF)/(TL-TF)); d=t-TL; tip=ramp(u,0,.32); f=clamp((u-.22)/.78); f2=f**1.7; bn=-26*abs(math.sin(d*17))*math.exp(-d*9) if d>0 else 0; x=-222+30*tip+400*f**1.15; y=-336-26*tip+(205+336+26)*f2+bn; sc=.66+.66*f**1.4; ro=16*tip+37*f**1.35+(3*math.sin(d*26)*math.exp(-d*8) if d>0 else 0)
    if d>0:
        v=min(1,d/.30)
        for i,(sx,w) in enumerate(((-230,380),(20,420),(250,380),(400,250))): smoke(S,(1,3,4,1)[i],sx+(sx-200)*.35*v,430-70*v,w*(.6+.6*v),rot=i*80+30*v,o=.95,tint=(1.25,1.05,.95))
    S.sprite('assets/cut/s27/keep.png',x,y,scale=sc,rot=ro,contrast=1.04,tint=(.96,.86,.77),shadow=.55,shadow_off=(20+50*f,34+50*f),shadow_blur=26)
    r_=math.radians(ro); kx,ky=16*sc,56*sc; gags.knitter(S,x+kx*math.cos(r_)-ky*math.sin(r_),y+kx*math.sin(r_)+ky*math.cos(r_)+4,150*sc+18,t,'knit',rot=ro*.45,ball=False)          # she sits between the two towers and comes down with them. She does not drop a stitch
    if d>0:          # the horde does not wait: it runs up over the fallen walls
        lt=clear(warm(dir=(-.55,-.80),key=(1.5,1.12,.88)))
        for i,n in enumerate(('kk_flag_goblin','hs_beak_warder','div_orange_skirt','red_ape','cock_runner')): X=-330-125*i+840*step(d); Y=float(np.interp(X,[-420,-190,-60,170,330,420],[470,300,-95,-120,60,190])); one(S,t,n,X,Y-22*abs(math.sin(step(t)*13+i)),190+22*(i%2),rot=(-26 if X<-60 else 4 if X<170 else 34),face=1,gait='run',rate=2.6,light=lt,seed=i+70,amp=1.4)
        for i,sx in enumerate((-280,-80,130,300)): smoke(S,(3,4,1,3)[i],sx+(sx-150)*.4*v,512-26*v,260*(.6+.5*v),rot=i*50+40*v,o=.9,tint=(1.1,.92,.84))
    r=np.random.RandomState(14); a=r.rand(130,6); q=max(0.,d); n=130 if d>0 else 40; X0=x if d<=0 else 180
    if d>0: S.points(np.stack([X0+(a[:,0]-.5)*760+(a[:,0]-.5)*1500*q,470-1300*a[:,1]*q+1900*q*q],1),4+26*a[:,3]**4,np.concatenate([np.array([(.46,.44,.36),(.34,.30,.24),(.62,.56,.42),(1.5,.55,.12)])[(a[:,2]*3.4).astype(int)],np.ones((130,1))],1),rot=a[:,2]*360+q*600,img=S.cr.chip)
    else: S.points(np.stack([x+(a[:40,0]-.5)*300,y+120+300*a[:40,1]*u],1),4+14*a[:40,3]**2,np.tile((.42,.38,.30,1.),(40,1)),rot=a[:40,2]*360+t*300,img=S.cr.chip)
def rampage(S,t,c,CAM,lt):
    """hell runs behind the wave, over the broken land"""
    z,ro=CAM[3],CAM[4]; S.camera(0,0,0,1.,ro*.6); hx=keys(c,[(.85,-700),(2.2,-420),(3.2,200),(4.2,900),(5.,1300)])
    far(S,t,S.small,[(-1500,96),(-900,110),(max(-890,hx-300),120)],n=220,h=(18,38),rows=4,depth=60,z=0,light=lt,move='march',seed=5)
    stream(S,t,S.C[0],((-1400,190,60,120),(-700,215,60,140),(0,200,70,150),(1300,230,60,150)),rate=7,speed=2.4,light=lt,start=T2+.45,seed=3)
    if c>1.35: stream(S,t,S.C[1],((-1400,360,60,200),(-700,372,60,215),(0,380,70,225),(1300,370,60,230)),rate=5,speed=2.2,light=lt,start=T2+.75,seed=5)
    if c>2.6: stream(S,t,S.fly,((-1300,-180,160,120),(-300,-260,200,150),(500,-330,200,170),(1300,-420,220,180)),rate=6,speed=2.2,air=True,light=lt,start=T2+1.3,seed=7)
def painter_by(S,t,c):
    """she has not moved from her easel. On her panel the valley burns before it does"""
    if c<3.4: return
    x,y,r=ride(c,[(3.4,1420,400,6),(3.85,1180,388,-5),(4.2,860,380,4),(4.6,700,392,-4),(5.,700,382,3)]); p=step(t); S.camera(0,0,0,1.); R=S.R3; y-=30*math.sin(clamp((t-TL)/.25)*math.pi)
    with turned(S,x,y,r+2*math.sin(p*5)):
        g=S.shard_=getattr(S,'shard_',None) or mkshard(S); W=np.stack([x+g.V[:,0],y+g.V[:,1]*.62,-30-g.sig*24],1); R.begin(); R.draw(S.tex('assets/plates/s02/meadow2.png'),g,W,g.UV,hgt=60+g.sig*10,op=1.,dm=g.dm,k=1.2,rimk=1.5,crack=.7,vell=(.92,.82,.64),shmin=.5); R.end(.9)
        gags.painter(S,x-70,y+34,300,t,'paint','fire')
def mkshard(S):
    g=sheet((-330,-60,330,190),110,60,9999,4,slant=.5); X=g.V[:,0]/330; g.V[:,1]=-60+(g.V[:,1]+60)*np.clip(1.12-.95*np.abs(X)**2.2,.12,1)+14*np.sin(X*23)+10*np.sin(X*9+1); g.dm=tearmap(S._gl,g,pad=1); g.UV=np.stack([.42+(g.V[:,0]+330)/5400,.58+(g.V[:,1]+60)/823*.9],1); return g
# ------------------------------------------------ 2d
CY=.625          # one round of the fight: he hauls a sheet in (3 poses), the gang behind it heaves back (2 poses) and gets more than before
HEAVE=[T3+CY*(i+.6) for i in range(4)]
def fight(t):
    """g = how far they are apart; k: how far he has hauled BOTH sheets in to his breast (1), or his arms are torn wide open (below 0)"""
    p=step(t)-T3+1e-4; i=int(p//CY); n=min(4,int((p-i*CY)*8)); k=(.40,.90,1.10,-.25,-.40)[n]; g=(.42,.68,.94,1.20)[min(i,3)]-.36*max(0,k)+(0,0,0,.12,.26)[n]; return g,k,k,i,n
def tongue_end(S,left,f,ax,k):
    """the crumpled end of the strip: it comes out of the fist on the other side and lies on his breast"""
    n=11; f=np.array(f,float); nr=np.array([-ax[1],ax[0]])*(1 if left else -1); r=np.linspace(-1,1,n); P=[]; Sh=[]
    for j in range(6): z=j/5; c=f+ax*(6+50*z)*k+np.array([0,16*z*z])*k; P.append(c+r[:,None]*nr[None]*(9+20*z**.8)*k*(1+.14*np.sin(r*9+j))[:,None]); Sh.append(1.0+.34*np.where(np.arange(n)%2==0,1.,-1.)*(.4+.6*z)-.15*(1-z))
    S.mesh(S.tongL if left else S.tongR,np.stack(P,1),shade=np.clip(np.stack(Sh,1),.4,1.3))
def tongue_tex(S,file,left):
    """a strip of the painting itself with torn, burning rims above and below: the piece of the sheet that he has in his fist"""
    from PIL import Image; import cv2
    a=np.asarray(Image.open(file).convert('RGB')).astype('f4'); H,W=a.shape[:2]; y0,y1=int(.30*H),int(.62*H); a=a[y0:y1,int(.77*W):int(.945*W)] if left else a[y0:y1,int(.055*W):int(.23*W)][:,::-1]; a=cv2.resize(a,(520,520),interpolation=cv2.INTER_AREA); r=np.random.RandomState(5+left); x=np.arange(520); n=lambda k,s:np.interp(x,np.linspace(0,519,k),r.normal(0,s,k)); yy=np.arange(520)[:,None]; tp=26+n(9,11)+n(40,5)+n(130,2.2); bt=26+n(9,11)+n(40,5)+n(130,2.2); d=np.minimum(yy-tp[None],519-yy-bt[None])
    for q in range(15):          # lines of strain, drawn with a pen: they run towards the hand and break off
        y=int(40+440*r.rand()); x1=int(520*r.rand()**2*.6); 
        for w_,c_,o_ in((2,(18,8,4),0),(1,(250,214,150),3)): l=np.zeros((520,520),'f4'); cv2.polylines(l,[np.stack([np.arange(x1,520,26),y+o_+r.normal(0,1.6,len(np.arange(x1,520,26)))],1).round().astype(np.int32)],False,1.,w_,cv2.LINE_AA); l=l[...,None]*np.clip((np.arange(520)-x1)/160.,0,1)[None,:,None]*(.75 if w_==2 else .45); a=a*(1-l)+np.array(c_)*l
    a=a*(1.35 if left else 1.10)*np.clip(.12+d/46.,.12,1)[...,None]; em=np.exp(-abs(d-9)/3.2)[...,None]*np.array([255,120,26.])+np.exp(-abs(d-9)/15.)[...,None]*np.array([150,36,4.]); a=np.clip(a+em*np.clip((x-20)/150.,0,1)[None,:,None],0,255); al=np.clip(d/2.2,0,1)*np.clip((x-8)/34.,0,1)[None]; return S.tex(np.dstack([a,al*255]).astype(np.uint8),key='s27tongue%d'%left)
def tongue(S,L,left,fist,k,taut,v=(.30,.62),shade=1.):
    """the torn edge of the sheet L gathered into his fist: it runs together from the sheet to the hand in hard pleats and comes out of the fist again as a crumpled end"""
    u0=.77 if left else .23; n=15; m=17; f=np.array(fist,float); B=np.array([L.at(u0,v[0]+(v[1]-v[0])*i/(n-1)) for i in range(n)]); mid=B[n//2]; ax=f-mid; ax/=np.hypot(*ax); nr=np.array([-ax[1],ax[0]])*(1 if left else -1); r=np.linspace(-1,1,n); P=[];Sh=[]
    for j in range(m):
        c=j/(m-1); q=min(1,c/.88); e=1-(1-q)**1.9; tip=f+r[:,None]*nr[None]*(13*k); A=B+(f-mid)*q; w=tip+(f-mid)*(q-1); X=A*(1-e)+w*e
        if c>.88: z=(c-.88)/.12; X=f+ax*34*k*z+r[:,None]*nr[None]*(13+22*z)*k
        P.append(X); Sh.append(shade*(1.06+(.06+.34*e)*np.where((np.arange(n)*5//n+(np.arange(n)>7))%2==0,1.,-1.)*(.7+.4*taut)-.06*e))
    P=np.stack(P,1); Sh=np.stack(Sh,1); tx=S.tongL if left else S.tongR; S.mesh(tx,P+np.array([10.,20.])*k,shade=Sh*0,opacity=.42); S.mesh(tx,P,shade=np.clip(Sh,.30,1.16))
def edge_x(L,u,y):
    """where the edge u of a sheet crosses the height y"""
    v=np.linspace(0,1,60); Q=np.array([L.at(u,a) for a in v]); return float(np.interp(y,Q[:,1],Q[:,0]))
def king(S,t,x,FY,HH,a,b,stance,n,rnd_,T,v=(.30,.62),shade=1.,mid=None,sd=1):
    """he holds the two paintings together: a torn edge in each fist, a foot on each. n = the pose of the round: 0 1 2 he throws his whole weight to one side and drags both in to his breast; 3 4 the gangs heave: he is jerked over to the other side, his feet slip. His gown keeps its size, only the seam at the waist gives way (rnd_ = how many heaves it has borne)"""
    k=HH/372.; lean,hx,hy,hd,sk,cr=((9,3,16,4,8,8),(20,8,24,9,18,20),(23,10,27,12,16,14),(-19,-2,4,-20,-36,-40),(-13,-2,12,-9,-28,-20))[n]; lean,hx,hd,sk,cr=(-sd*q for q in(lean,hx,hd,sk,cr)); cx=hx+105*math.sin(math.radians(lean)); sl=((0,0),(0,0),(0,0),(16,9),(12,0))[n]          # a foot flies out sideways at the heave and does not come back
    w=45+75*stance; fL,fR=(-w,0),(w,0)
    if sd>0: fR=(w+sl[0],-sl[1])
    else: fL=(-w-sl[0],-sl[1])
    hL,hR=(((-62,-196),(62,-186)),((-32,-200),(40,-180)),((-26,-204),(34,-180)),((-122,-196+22*sd),(122,-196-22*sd)),((-116,-188+14*sd),(116,-188-14*sd)))[n]
    if n<3: hL,hR=(hL[0]+cx,hL[1]+.35*lean*sd*0),(hR[0]+cx,hR[1])
    else: hL,hR=(hL[0]+.45*cx,hL[1]),(hR[0]+.45*cx,hR[1])
    pose=dict(pose='STAND',lean=lean,hx=hx,hy=hy+22*stance,head=hd,crest=cr,fL=fL,fR=fR,tL=-14*(sl[1]>0 and sd<0),tR=14*(sl[1]>0 and sd>0),hL=hL,hR=hR,LH='fist27',RH='fist27',zL=1.75,zR=1.75,eL=-1.,eR=1.,sk=sk,fw=.26,ls=.86,nocape=1); arg=dict(wind=.7,shake=1.6 if n<3 else .8,swap=dict(eyes='wide',brows='sad',mouth='grit')); H={}; AX={}; o=CF._load(S); g0=o.gown; P_=o.P.parts; old=[(P_[m],dict(P_[m])) for m in('mouth','brows','tasL')]; P_['mouth']['scale']=1.2; P_['mouth']['at']=[334.,901.5]; P_['brows']['at']=[340.5,436.]; P_['tasL']['rest']=26. if hd>0 else 12.; o.gown=([g0]+S.gowns)[min(3,rnd_)]
    with S.group(keep=True): CF.fool(S,x,FY,HH,t,pose,'shock',hold=lambda q:H.update(q),**arg)
    for left,L,m in((1,a,'L'),(0,b,'R')):
        w=np.array(H[m][:2]); tongue(S,L,left,w,k,1 if n<3 else .5,v,shade); u0=.77 if left else .23; A=np.array(L.at(u0,(v[0]+v[1])/2)); AX[m]=(w,(w-A)/np.hypot(*(w-A)))
    if mid: mid()
    for f in(fL,fR): S.m.ground(S,x+f[0]*k,FY+4*k,62*k,13*k,.62)
    with CF.lit_by(S,T): CF.fool(S,x,FY,HH,t,pose,'shock',hold=lambda q:[tongue_end(S,m=='L',*AX[m],k) for m in'LR'],**arg)
    o.gown=g0
    for q,v_ in old: q.clear(); q.update(v_)
def hook(S,x,y,s,side):
    """the iron hook of a rope, through a hole in the sheet"""
    d=side; p=skia.Path(); p.moveTo(-d*26,-16); p.lineTo(-d*4,-9); p.lineTo(d*10,-20); p.lineTo(d*6,0); p.lineTo(d*12,17); p.lineTo(-d*5,10); p.lineTo(-d*30,14); p.close(); hk=skia.Path(); hk.moveTo(d*62,0); hk.lineTo(d*14,0); hk.cubicTo(-d*26,0,-d*26,-34,d*2,-32)
    def f(c): c.drawPath(p,skia.Paint(Color4f=skia.Color4f(.05,.02,.02,1),AntiAlias=True)); [c.drawPath(hk,skia.Paint(Color4f=skia.Color4f(*q),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap)) for q,w in(((.06,.03,.03,1),15),((.42,.36,.34,1),9),((.80,.70,.60,1),3))]
    S.draw2d(f,key=f's27hook{side}',w=160,h=100,x=x,y=y,sx=s,sy=s,res=2)
def hawser(S,P,w,hv):
    """a thick rope through all their hands"""
    P=np.array(P,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; s=np.linspace(0,d[-1],40); Q=np.stack([np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])],1); Q[:,1]+=(1-hv)*16*np.sin(s/60.)+hv*3*np.sin(s/9.+S.T*60); S.points(Q+[5,12],w*1.3,(.05,.02,.02,.5)); gags._strip(S,gags.A+'rope.png',Q,w,w*25.6,0,gags._fx(400,{},edge=0))
def gang(S,t,names,hk,x0,dx,y,h,lt,side,hv,sd):
    """a team that hauls a sheet away on a rope: at the heave all hang back together and win ground, between the heaves they are dragged along"""
    p=step(t); D=side*(70*hv-34*(1-hv)); H=[]
    for i,(n,fc,le,hh_) in enumerate(names): X=x0+side*dx*i+D*(1+.12*i); Y=y+14*math.sin(i*2.4); H.append((X-side*.24*h*hh_,Y-h*hh_*.55,X,Y,n,fc,le,hh_,i))
    for q in H[::-1]: _,_,X,Y,n,fc,le,hh_,i=q; one(S,t,n,X,Y,h*hh_,rot=side*(le*(.35+.65*hv))+4*math.sin(p*13+i),tint={'beast_red':RED,'cn_leaner':(.52,.60,.74)}.get(n,(1,1,1)),face=fc,gait='run' if hv<.5 else 'walk',rate=2.6,amp=1.5,light=lt,seed=sd+i)
    hook(S,hk[0],hk[1],1.5,side); hawser(S,[(hk[0]+side*84,hk[1])]+[q[:2] for q in H]+[(H[-1][0]+side*260,H[-1][1]+50)],20,hv)
def split(S,t):
    p=step(t); g,kl,kr,i_,n_=fight(t); hv=1. if n_>=3 else 0.; u=(t-T3)/(T4-T3); S.camera(18*math.sin(t*3.),keys(t,[(T3,-26),(8.75,-26),(9.125,-128,smooth),(T4,-134)]),0,keys(t,[(T3,1.10),(8.75,1.12),(9.125,1.54,smooth),(T4,1.60)]),1.6*math.sin(t*2.6)); shake(S,t,[(h,.36) for h in HEAVE],trem=6); lt=clear(warm()); FY=424.; HH=760.; k=HH/372.
    S.sprite(S.page_,0,-40,w=3300*1.35,tint=(.42,.30,.30),sat=.7); T=TR.tear(S,0,-150,480,t,grow=.45+.4*u,reach=2.2,ring=0.,arc=0.,amb=(.7,.55,.48)); veil_(S,0,-190,350,col=(.13,.075,.21),k=.74,asp=1.,a=.55,b=1.25); cold_=night(at=(0,-150),amb=(.30,.26,.36),key=(1.5,1.36,1.28),rim=(3.4,2.7,3.3),fog=(.66,.54,.66)); cold_['hz']=(20,150,.5); cold_['nr']=(200,600,.6)
    rings(S,t,S.small,0,-150,rate=60,life=1.5,h=(9,80),black=(0,1),light=cold_,seed=4,keep=(0,-190,215))
    for i,(x,y) in enumerate(((-560,-560),(560,-600),(-200,-760),(240,-740))): stream(S,t,S.C2[i%4],((0,-150,30,20),(x*.45,y*.45-60,70,90),(x,y,160,200),(x*1.9,y*1.35,260,320)),rate=5,speed=2.2,air=True,light=cold_,seed=i+11,part=[(0,-250,190)])
    ft=(45+75*g)*k; R=S.R3; R.glow=(.0,(1.2,.5,.15),0,1.); a=S.hell2.put(-ft+96+30*kl,FY+10,(.965,.70),.98,-6-3*g+1.6*kl); b=S.val2.put(ft-92-30*kr,FY+4,(.030,.74),1.04,6+3*g-1.6*kr)
    fires(S,t,a,[(.955,.02+.06*i,.8,16) for i in range(3)]+[(.955,.80,.6,8)],(170,320),7); fires(S,t,b,[(.045,.03+.06*i,.7,-16) for i in range(3)]+[(.05,.84,.6,-8)],(150,290),9)
    R.begin(); a.draw(10,amp=.8,ember=.55,thick=30.,shm=(.62,1.08)); b.draw(40,amp=.8,ember=.45,thick=30.,shm=(.62,1.06)); R.end(.9)
    pool(S,0,-60,760,dark=(.44,.32,.33),k=.75); veil_(S,0,40,560,col=(.14,.075,.06),k=.50,asp=.62)
    crowd_on(S,t,a,lt,20,20,(.45,.735),(.44,.56)); crowd_on(S,t,b,lt,23,16,(.27,.60),(.56,.68))
    for i in range(6):          # they jump from one land to the other behind his back
        c=(t*.95+i/6)%1; X=-720+1440*c; Y=-620*math.sin(c*math.pi)+rnd('jy',i)*60+140
        if 230<abs(X): one(S,t,JUMP[(int(t*.95+i/6)*7+i)%len(JUMP)],X,Y,180,rot=-30+70*c,face=1,gait='run',rate=2.6,anchor='mid',light=lt,seed=i)
    big=lt(key=(1.5,1.15,.9))
    def teams(): gang(S,t,GANGL,a.at(.885,.655),-600,290,506,400,big,-1,hv,40); gang(S,t,GANGR,b.at(.115,.685),620,270,506,400,big,1,hv,50); stuck(S,-ft-104,FY+66,270,-104)
    king(S,t,0,FY,HH,a,b,.50+.13*i_,n_,i_+(n_>=3),T,mid=teams,sd=1 if i_%2 else -1)
    if n_>=3:          # at every heave scraps fly off the edges he holds
        r=np.random.RandomState(i_); A=r.rand(60,5); q=(step(t)-HEAVE[i_])+.06; s_=np.where(A[:,0]<.5,-1,1); S.points(np.stack([s_*(ft*.8+60)+(A[:,1]-.5)*900*q,-40-700*A[:,2]*q+900*q*q-200*A[:,3]],1),5+22*A[:,4]**3,np.concatenate([np.where(A[:,:1]<.5,[[1.3,.42,.10]],[[.55,.60,.34]]),np.ones((60,1))],1),rot=A[:,1]*700*(1+q),img=S.cr.chip)
    sparks(S,t,-960,960,-300,540,240,5); post(S)
GANGL=(('cn_leaner',-1,8,1.10),('kk_ear_dog',1,24,.95),('kk_ringstaff_bird',-1,14,1.0)); GANGR=(('beast_red',-1,26,1.15),('tr_jinn_green',-1,24,1.0),('hs_beak_warder',-1,22,1.05))
GANG=[q[0] for q in GANGL+GANGR]; JUMP='in_archer kk_frog_lamp cock_runner kk_black_hare strap_head kk_lute kk_flag_goblin hs_grey_dog mirror_fan sk_walker cn_guard_snake griet kasa_walker tr_jinn_mauve fish_dancer kk_drum_fish beast_blue lute_walker kk_mallet'.split()
def crowd_on(S,t,L,lt,sd,n,ur,vr):
    """demons at work all over a sheet"""
    p=step(t); N=sorted((vr[0]+(vr[1]-vr[0])*rnd('cv',sd,i)**.8,ur[0]+(ur[1]-ur[0])*rnd('cu',sd,i),i) for i in range(n))
    pool=S.who if t>=T4 else S.onland
    for rk,(v,u,i) in enumerate(N):
        f=(v-vr[0])/(vr[1]-vr[0]); u2=u+.05*((t*(.5+rnd('cs',sd,i))+rnd('cp',sd,i))%1-.5); x,y=L.at(u2,v); one(S,t,pool[(rk+(sd*7 if t>=T4 else 0 if sd==20 else 24))%len(pool)],x,y,40+150*f**1.3,rot=L.rot*.7+6*math.sin(p*5+i),face=1 if i%3 else -1,gait=('run','cheer','walk')[i%3],rate=2.2,light=lt(hz=(40,140,.5)),seed=i+sd,amp=1.4)
# ------------------------------------------------ 2e
def whole(S,t):
    p=step(t); u=t-T4; S.camera(keys(t,[(T4,0),(T4+.8,20,ease_out)]),keys(t,[(T4,-40),(T4+.8,60,ease_out),(DUR,30)]),0,keys(t,[(T4,.86),(T4+.7,.52,ease_out),(DUR,.60,smooth)]),keys(t,[(T4,-3.),(DUR,4.)])); shake(S,t,trem=6); lt=clear(warm())
    S.sprite(S.table,0,80,w=5600,bright=.28,tint=(1.,.80,.70)); S.sprite(S.page_,TX,TY,w=3300,shadow=.8,shadow_off=(20,34),shadow_blur=50,tint=(.92,.76,.62))
    T=TR.tear(S,0,-130,440,t,grow=.75,reach=2.5,arc=1.,ring=0.,amb=(.80,.66,.56)); cold_=night(at=(0,-40),amb=(.36,.32,.42),key=(1.5,1.36,1.28),rim=(3.4,2.7,3.3),fog=(.66,.54,.66)); cold_['hz']=(30,170,.55); cold_['nr']=(300,900,.7)
    rings(S,t,S.small,0,-40,rate=60,life=1.8,h=(16,80),spread=(1.1,2.6),black=(0,1),light=cold_,seed=9,keep=(0,40,200))
    n=int((p-T4)*8+.01)%5; r_=int((p-T4)*8+.01)//5; kl=kr=kk=(.45,1.,1.05,-.30,-.45)[n]; op=(r_+(1.6 if n>=3 else 0)-.5*max(0,kk))*.9          # every round they win ground          # he goes on hauling
    R=S.R3; a=S.hell2.put(-92-34*op+22*kl,640,(.955,.72),.78,-8-1.5*op); b=S.val2.put(150+34*op-22*kr,680,(.10,.78),.80,8+1.5*op)
    fires(S,t,a,[(.03+.94*i/20,.045,.7+.6*rnd('w1',i),-8+16*rnd('w5',i)) for i in range(21)]+[(.955,.62+.34*i/4,.5+.4*rnd('w3',i),14) for i in range(5)],(120,290),11); fires(S,t,b,[(.04+.93*i/20,.05,.6+.7*rnd('w2',i),-8+16*rnd('w6',i)) for i in range(21)],(110,270),13)
    R.begin(); b.draw(10,amp=.8,ember=.9,thick=26.,shm=(.5,1.15)); a.draw(44,amp=.8,ember=1.,thick=26.,shm=(.5,1.18)); R.end(.9)
    crowd_on(S,t,b,lt,31,46,(.10,.95),(.52,.96)); crowd_on(S,t,a,lt,32,60,(.05,.93),(.45,.96))
    for i,(x,y) in enumerate(((-900,-620),(900,-640),(-1500,-240),(1500,-260))): stream(S,t,S.C[i],((0,-40,30,24),(x*.45,y*.55-80,90,90),(x,y,200,210),(x*1.7,y*1.1,330,330)),rate=7,speed=2.4,air=True,light=cold_,seed=i+61,part=[(0,-40,230)])
    for L_,sd in((a,1),(b,2)): far(S,t,S.small,[L_.at(u_,.50) for u_ in(.05,.35,.65,.93)],n=300,h=(20,44),rows=5,depth=110,z=0,light=lt,seed=sd)
    # at work: the ones on the left feed a kettle, the ones on the right haul the plough away; large enough to be read
    islands(S,t,[dict(id='w1',job='feed',x=a.at(.52,.86)[0],y=a.at(.52,.86)[1],h=210,n=6,seed=3),dict(id='w2',job='haul',x=b.at(.38,.84)[0],y=b.at(.38,.84)[1],h=190,n=6,face=1,seed=8)],S.wild,light=lt)
    FY=330.; HH=470.; k=HH/372.; xl,xr=edge_x(a,.97,FY),edge_x(b,.028,FY); g=max(.15,((xr-xl)/2/k+22-45)/75); king(S,t,(xl+xr)/2,FY,HH,a,b,min(1.25,g),n,3,T,v=(.24,.50),sd=1 if r_%2 else -1)
    x_,y_=b.at(.16+.10*u,.935); gags.door(S,x_,y_,215,t,'run',rot=b.rot,tint=(2.1,1.8,1.5))          # he has found a door. He takes it with him
    sparks(S,t,-1700,1700,-700,900,320,8,up=900.)
    close(S,t); post(S)
def close(S,t):
    """smoke closes over everything from the edges"""
    u=(t-11.62)/.60
    if u<=0: return
    c0=list(S.cam); S.camera(0,0,0,1.); q=step(t); 
    for i,(x,y) in enumerate(((-960,-540),(960,-540),(960,540),(-960,540))): e=1.25*(1-min(1,max(0,u*1.4)))**1.3; smoke(S,(1,3,4,1)[i],x*(1+e),y*(1+e),900,rot=i*90+6*math.sin(q*2+i),tint=(.7,.62,.62))          # the corners first: nothing of the page may look through
    for i in range(26):
        a=i*2.399; e=min(1,max(0,u*1.25-.25*(1-i/26)*0-.12*rnd('sm',i))); r=1.02*((25-i)/26)**.6+1.25*(1-e)**1.3; x,y=1000*r*math.cos(a),620*r*math.sin(a); smoke(S,(1,3,1,3,4)[i%5],x,y,760+420*rnd('sw',i),rot=a*57+14*math.sin(q*2+i),tint=(.9,.82,.80) if i%2 else (.7,.62,.62))
    S.cam=c0
def draw(S,t): (quiet if t<T1 else blade if t<T2 else crease if t<T3 else split if t<T4 else whole)(S,t)
