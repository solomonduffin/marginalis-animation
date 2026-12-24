"""s03 THE DARK WOOD. A paper theatre of 18 depths cut from Gerard David's two forest panels (Mauritshuis), with trunks, plants and a stag from Antwerp, Bening and Phebus.
Everything is placed as it looks with the camera at rest; the camera only moves forward."""
from kit import *
import numpy as np, math, skia
import sys; sys.path.insert(0,'scenes/t_drolleries')
from moves import snail_crawl, snail_x as _snx
from scipy.interpolate import PchipInterpolator as PCH
DUR=10.5
F=1600.; C='assets/cut/s03/'
TR=['t_spin','t_spin1','t_main','t_dl','t_dl2','t_ivy','t_left','t_two','t_thin','t_beh','t_r','t_trunk']
LV=['t_giant','t_birch','t_pale','t_twigL','t_twigR','f_big','f_hang','f_hang2','f_crown','f_wallA','f_wallB','f_wallC','f_low','f_low2','w_far','g_slope','g_flat','g_flat2','g_tuss1','g_tuss2','g_tuss0','p_dock','p_blue','p_stump','p_mush','p_stag','p_stag_shut','f_top','b_a','b_b','b_c']
MIST=(.150,.315,.300); GOLD=(1.0,.60,.20); COOL=(.26,.58,.54)
GX,GY,GZ=185,-12,8200.; GXW,GYW=GX*(GZ+F)/F,GY*(GZ+F)/F; ZEND=6500.
# ------------------------------------------------------------------ camera, light
_cz=PCH([0,1.2,2.4,3.4,5,6.1,7.2,8.1,8.75,9.3,9.8,10.2,10.44],[-950,-650,-270,-60,170,470,620,690,1150,2350,4200,5700,ZEND]); _cx=PCH([0,3,6,8.1,9.4,10.44],[-190,-95,-85,-70,420,GXW]); _cy=PCH([0,3,5,6.5,8.1,9.2,10.44],[-40,5,60,126,136,100,GYW+40*(GZ+F-ZEND)/F])
def cam(t):      # arrives just before the last frame (10.458), so that the glint sits exactly where s04 begins
    t=min(t,10.44); return float(_cx(t)),float(_cy(t)),float(_cz(t))
def gold(t): return keys(t,[(0,0),(4.95,0),(5.12,1.35),(5.5,.75),(6.3,1.),(8.2,1.),(9.4,1.1),(10.5,.95)])
def dark(t): return keys(t,[(0,.55),(1.4,1.),(8.6,1.),(9.6,.80),(10.2,.42),(10.5,.17)])
MISTSH='''uniform float seed,amt,base,wid; uniform vec3 mc,gc; uniform vec2 gp; uniform float gg;
vec4 image(vec2 p){ vec2 q=p*vec2(1.1,2.6)+vec2(seed*3.7+CAM.x*.0004,seed*1.9); float n=fbm(q+vec2(T*.03,0.)+.6*fbm(q*2.+seed)); float f=fbm(p*vec2(7.,19.)+seed); n=smoothstep(.22,.82,n*.8+f*.2);
 float g=exp(-pow((p.y-base)/wid,2.)); vec2 w=(p-gp)*vec2(.62,1.); float c=exp(-dot(w,w)*2.2); float a=amt*(.25+.95*n)*(g*.7+c*.75);
 float d=length((p-gp)*vec2(1.,1.15)); vec3 col=mc*(.55+.95*c)+gc*gg*(exp(-d*3.4)*.9+exp(-d*10.)*1.1); return vec4(col,clamp(a,0.,.92)); }'''
LIT='''uniform sampler2D tx; uniform vec2 dir,ctr; uniform float gk,ck,dk,siz; uniform vec3 gc,cc;
vec4 image(vec2 p){ vec2 u=v; vec4 c=texture(tx,u); if(c.a<.002) return vec4(0); vec3 r=c.rgb/c.a; float l=dot(r,vec3(.3,.59,.11));
 vec2 px=1./R; float s=R.y/1080.; float e=0.; for(int i=1;i<=3;i++) e+=c.a-texture(tx,u+dir*px*s*float(i)*1.5).a; e=clamp(e/3.,0.,1.);
 float mn=1.; for(int i=0;i<8;i++){ float a=float(i)*.785398; mn=min(mn,texture(tx,u+vec2(cos(a),sin(a))*px*s*(i%2==0?3.4:2.0)).a); } float ed=c.a*(1.-mn); float f=smoothstep(-.9,1.,dot((p-ctr)/siz,dir)); vec3 o=mix(vec3(l),r,.86)*cc*(.60+.55*f)*dk*(1.-.80*ed*(1.-.80*f)); o+=r*gc*gk*(.10+1.1*f*f); o+=(gc*gk*1.1+vec3(.35,.62,.6)*ck)*e*(.35+.65*l+.3*f); return vec4(o,c.a); }'''
CAST='''uniform sampler2D tx; uniform vec2 ft; uniform float a,b,k,siz; vec4 image(vec2 p){ if(p.y>ft.y+.02) return vec4(0); float hh=(ft.y-p.y)/b; float s=0.; float j=hash12(gl_FragCoord.xy)*6.283; float r0=(.006+.05*hh/siz)*siz;
 for(int i=0;i<18;i++){ float q=sqrt((float(i)+.5)/18.)*r0; float an=float(i)*2.39996+j; vec2 o=vec2(cos(an),sin(an))*q; vec2 c=vec2(p.x+a*hh+o.x,ft.y+hh+o.y); vec2 u=vec2(c.x*R.y/R.x,c.y)*.5+.5; s+=texture(tx,u).a; } s/=18.; return vec4(0.,.012,.018,s*k*(1.-.55*smoothstep(0.,siz*1.1,hh))); }'''
# ------------------------------------------------------------------ the Fool: every pose of the scene, feet locked to the ground
H0=385.; YG=372.
def _A(m=0,h=(0,0,0,1,1)): return dict(armR=(82,-300,40),foreR=8,m_stick=-92+m,m_head=h)
FWD=(0,0,0,-1,1)
def _leg(s,a,b,c,d): return {f'leg{s}':a,f'shin{s}':b,f'leg{"R" if s=="L" else "L"}':c,f'shin{"R" if s=="L" else "L"}':d}
def _step(s,k,fast=False):
    return [add(_leg(s,52,-80,-5,-6),dict(torso=3,armL=-30,foreL=-34)),add(_leg(s,43,-22,-13,-9),dict(torso=9,armL=-40,foreL=-38)),add(_leg(s,25,-4,-21,-15),dict(torso=8,armL=-26,foreL=-26)),add(_leg(s,7,-13,-27,-40),dict(torso=5,armL=-20,foreL=-20))][k]
def film():
    """(pose, face, swap, mface, mswap, stance) for each pose number 0..84"""
    R=[]
    for n in range(85):
        a=lambda x,y,z=1: x<=n<y; q=_A(); f='concentrate'; m='worry'; sw={}; st='R'
        if n<24:
            k=n%4; i=n//4; s='LR'[i%2]; q=add(q,_step(s,k)); st=s if k==3 else ('R' if s=='L' else 'L')
            q['crest']=FWD; q['head']=[2,-3,3,0][k]; f='curious' if (n//8)%2 else 'concentrate'; q['m_stick']+= [0,4,-3,0][k]
        elif n<34:   # caught with one foot in the air. The cock looks round first, then the Fool
            q=add(q,_leg('L',66 if n<27 else 62,-92 if n<27 else (-78 if n%2 else -84),-6,-6),dict(torso=4 if n<27 else (1.5 if n%2 else -1),armL=-34,foreL=-40)); st='R'; f='concentrate' if n<25 else 'stare'
            q['crest']=FWD if n<24 else ((-14,0,0,1,1) if n<26 else (4,0,0,1,1)); q['head']=0 if n<27 else (3 if n<29 else (0,0,0,-1,1)); 
            if n in(27,28): sw={'eyes':'right'}
            if n>=29: f='worry'; q['torso']=-3 if n%2 else -4.5; q['crest']=(6,0,0,-1,1)      # head has turned, so the cock is mirrored back
            if n>=31: sw={'eyes':'left'} if n<33 else {'eyes':'right'}
            m='worry' if n<29 else 'stare'
        elif n<40:   # puts the foot down again, very quietly
            q=add(q,_leg('L',38,-20,-12,-9) if n<35 else (_leg('L',20,-4,-15,-10) if n<36 else _leg('L',11,-6,-10,-7)),dict(torso=4,armL=-22,foreL=-24)); st='R'; f='worry' if n<37 else 'curious'; q['crest']=(8,0,0,1,1) if n<37 else FWD; q['head']=-4 if n<37 else 2
        elif n<48:   # the glint
            q=add(q,_leg('L',11,-6,-10,-7)); st='R'
            if n<43: q=add(q,dict(torso=-9,head=-6,armL=-52,foreL=-44)); q['crest']=(-26,0,-10,-1,1.12); f='shock'
            else: q=add(q,dict(torso=[4,9,12,11,11][n-43],head=[0,4,6,5,5][n-43],armL=-18,foreL=-16)); q['crest']=(-10 if n%4 else -16,0,0,-1,1.06); f='wonder'
            m='shock' if n<44 else 'worry'
        elif n<62:   # the Marotte says no, twice
            q=add(q,_leg('L',11,-6,-10,-7),dict(torso=8 if n<51 else 2,armL=-16,foreL=-14)); st='R'; f='wonder' if n<50 else 'curious'; q['crest']=(-10,0,0,-1,1.06) if n<50 else (6,0,0,-1,1)
            no={48:(0,1),49:(0,-1),50:(9,1),51:(-9,-1),52:(9,1),53:(-7,-1),54:(0,-1),55:(0,-1),56:(-5,-1),57:(15,1),58:(-15,-1),59:(15,1),60:(-12,-1),61:(0,-1)}[n]
            q['m_head']=(no[0],0,0,1.18*no[1],1.18); q['m_stick']+= no[0]*-.35; m='worry' if n<50 else ('blink' if n in(50,51,52,53,57,58,59,60) else ('stare' if n<57 else 'angry'))
            q['head']=6 if n<50 else (12 if n<57 else 9); sw={} if n<50 else {'eyes':'down'}
            if n>=57: f='sad'
        elif n<65:   # looks at it, looks at the light... leans back...
            q=add(q,_leg('L',11,-6,-10,-7) if n<63 else _leg('L',6,-16,-14,-22)); st='R'; q=add(q,dict(torso=4 if n<63 else -10,armL=-20 if n<63 else 30,foreL=-20 if n<63 else 20)); q['head']=2 if n<63 else -8; f='smug' if n<63 else 'delight'; q['crest']=(-8,0,0,-1,1) if n<63 else (-22,0,-6,-1,1.1); m='stare'; q['m_head']=(0,0,0,-1.18,1.18)
        else:        # ...and goes anyway
            k=[0,1,2,3][(n-65)%4]; i=(n-65)//4; s='LR'[i%2]; q=add(q,_step(s,k)); st=s if k==3 else ('R' if s=='L' else 'L'); f='delight'; q['torso']=q.get('torso',0)+4; q['crest']=(-12,0,0,-1,1.08); m='shock'; q['m_head']=(-8 if n%2 else 8,0,0,-1.18,1.18); q['m_stick']+=-14
        w=lambda k:(q.get(k,0)[0] if isinstance(q.get(k,0),tuple) else q.get(k,0))
        q['tasB']=-(w('armR')+w('foreR'))*.94; q['tasA']=-(w('armL')+w('foreL'))*.9      # tassels hang down whatever the sleeves do
        R.append((q,f,sw,m,st))
    return R
def lock(P,R):
    """slide the body so that the standing foot never moves; keep the lowest sole on the ground"""
    out=[]; tip=lambda M,s:np.array(P.point(M,'shin'+s,72,1200)); plant=None; ps=None
    for q,_,_,_,st in R:
        M=P.solve(0,0,H0,q,flip=True,jitter=0); fL,fR=tip(M,'L'),tip(M,'R'); low=max(fL[1],fR[1]); ft={'L':fL,'R':fR}
        if plant is None: x=0.
        elif st!=ps: x=prev[0]+prev[1][st][0]-ft[st][0]      # new standing foot: it stays where it came down
        else: x=plant-ft[st][0]
        plant=x+ft[st][0]; ps=st; prev=(x,ft); out.append([x,-low])
    return np.array(out)
STAND=-318.   # where he stops
def setup(S):
    S.tx={n:S.tex(C+n+'.png') for n in TR+LV}; S.lt={}
    for n in TR:
        for k in('_l','_r'): S.lt[n+k]=S.tex(C+n+k+'.png')
    for n in LV: S.lt[n+'_g']=S.tex(C+n+'_g.png')
    for k in('owl_body','owl_head','owl_shut'): S.tx['p_'+k]=S.tex(C+'p_'+k+'.png'); S.lt['p_'+k+'_g']=S.tex(C+'p_'+k+'_g.png')
    S.fool=Puppet(S,'assets/cut/fool/motley'); S.snail=Puppet(S,'assets/cut/cast/snail'); S.film=film(); S.path=lock(S.fool,S.film); S.path[:,0]+=STAND-S.path[36,0]
def draw(S,t):
    v=abs(cam(t+.02)[2]-cam(t-.02)[2])/.04
    K=1 if v<700 else 20
    if K==1: return paint(S,t)
    for i in range(K):
        n0=len(S._stack)
        with S.group(keep=True) as G: paint(S,min(DUR,t+(i/K-.5+.5/K)*.012),t)
        S.shader('uniform sampler2D tx; vec4 image(vec2 p){ return vec4(texture(tx,v).rgb,1.); }',dict(tx=G['tex']),opacity=1./(i+1))
        while len(S._stack)>n0: S._pool.append(S._stack.pop())      # hand the layers back at once, or twelve sub-frames would eat the memory
def paint(S,t,T0=None):
    p=step(t if T0 is None else T0); n=int(round(p*8)); cx,cy,cz=cam(t); S.camera(cx,cy,cz); g=gold(t); dk=dark(t)
    gx,gy=S.project(GX,GY,GZ); gn=(gx/540,-gy/540)
    S.post.update(paper=.40,vig=.34,vcol=(.26,.30,.36),bloom=.5,grain=.024,contrast=1.05,expo=1.02)
    def pc(n,x,y,z,h,flip=False,ax=.5,ay=1.,hz=None,rot=0,sh=.42,rim=1.,gk=1.,br=1.,lx=None,**fx):
        d=F+z-cz
        if d<90: return
        r=F/(F+z); hk=1-math.exp(-max(0.,d-1300)/5600.) if hz is None else hz; op=1. if d>300 else (d-90)/210.
        nl=.52 if z<=0 else .78; near=1. if d>1500 else nl+(1-nl)*smooth((d-300)/1200); soft=0. if d>1000 else min(2.4,(1000-d)/300)
        sx,sy=S.project(x if lx is None else lx,y-h*.5*ay,z); edge=1-.42*smooth(abs(sx-gx*.5)/1150); b=dk*br*near*edge; mc=tuple(m*dk*(.55+.45*edge) for m in MIST)
        kw=dict(h=h,flip=flip,anchor=(ax,ay),z=z,rot=rot,sharp=soft-.5,opacity=op)
        S.sprite(S.tx[n],x,y,bright=b*1.08,flat=hk*.92,flatcol=mc,shadow=sh*(1-hk)*op,shadow_blur=30*r,shadow_off=(-9*r,10*r),shadow_col=(.0,.025,.035),**kw,**fx)
        if n in TR: s=sx<gx; k=n+('_r' if s!=flip else '_l')
        else: k=n+'_g'
        dd=math.hypot(sx-gx,(sy-gy)*.5); back=1. if d<GZ+F-cz else .4
        ga=g*gk*dk**1.0*math.exp(-dd/560)*back*(1-hk*.45)*rim*(1.05 if n in TR else .50)*near; ca=(1-hk)*.40*dk*math.exp(-dd/1000)*rim*(1. if n in TR else .22)*near
        tint=tuple(GOLD[i]*ga+COOL[i]*ca for i in range(3))
        if max(tint)>.012: S.sprite(S.lt[k],x,y,tint=tint,blend='add',**kw,**{k:v for k,v in fx.items() if k in('wave','wave_pin','crop','sx')})
    def ground(z,top,h,xs,br):
        for i,(x,fl,up) in enumerate(xs): pc('g_flat2' if fl else 'g_flat',x,top+h-up,z,h,flip=fl==2,br=br,gk=1.,sh=.3)
    def mist(seed,amt,base=-.12,wid=.30): S.shader(MISTSH,dict(seed=float(seed),amt=float(amt),base=base,wid=wid,mc=tuple(m*dk for m in MIST),gc=tuple(c*dk for c in GOLD),gp=gn,gg=float(g*.5)),res=.25)
    def row(z,y,L,**k):
        for a in L: pc(a[1],a[0],y,z,a[2],flip=bool(a[3]),**k)
    # ---- the far wood: 15500 to 6000 away
    row(15500,135,((-1560,'w_far',800,0),(-520,'w_far',800,1),(520,'w_far',800,0),(1560,'w_far',800,1)),hz=.62,sh=0,rim=.4)
    mist(1,.42,-.08,.4)
    row(11500,58,((-820,'t_two',600,0),(-640,'t_thin',620,1),(-415,'t_beh',620,0),(-250,'t_r',620,0),(-95,'t_two',620,1),(45,'t_thin',640,0),(118,'t_beh',620,1),(268,'t_thin',640,0),(350,'t_left',640,1),(505,'t_r',640,1),(690,'t_two',640,0),(880,'t_beh',640,0)),sh=.2)
    row(11300,84,((-480,'b_a',150,0),(420,'b_b',140,1),(640,'b_a',170,0),(-900,'b_b',180,1),(-760,'f_low2',150,0),(-250,'f_low2',150,1),(260,'f_low2',140,0),(760,'f_low2',150,1)))
    ground(11200,46,190,[(-900,1,6),(860,0,4),(-60,2,0)],.85)
    if g>0: rays(S,t,n,g); glint(S,t,g,dk)
    mist(2,.44)
    row(7300,84,((-900,'t_r',860,0),(-560,'t_left',880,0),(-330,'t_thin',860,1),(-165,'t_two',880,1),(20,'t_beh',860,1),(330,'t_thin',860,1),(445,'t_two',880,0),(640,'t_r',860,0),(960,'t_left',880,1)))
    row(7100,122,((-900,'f_low2',190,1),(-420,'f_low',170,0),(40,'f_low2',150,0),(520,'f_low',170,1),(960,'f_low2',190,1)))
    ground(7000,72,280,[(-980,0,0),(900,1,8),(60,0,0)],.85)
    mist(3,.36)
    row(5000,-190,((-640,'f_crown',560,0),(140,'f_crown',470,1),(860,'f_crown',560,1)))
    row(4800,150,((-880,'b_b',330,0),(-560,'b_a',300,1),(-215,'b_b',250,1),(610,'b_a',290,0),(930,'b_b',340,1)))
    row(4600,112,((-1080,'t_dl2',1200,0),(-720,'t_thin',1100,1),(-430,'t_r',1120,1),(-110,'t_left',1100,0),(480,'t_dl2',1200,1),(760,'t_beh',1100,1),(1080,'t_two',1100,0)))
    row(4400,170,((-820,'f_low',240,0),(-260,'f_low2',220,1),(440,'f_low2',200,0),(900,'f_low',250,1)))
    ground(4300,104,380,[(1050,0,0),(-960,2,10),(120,1,0)],.80)
    mist(4,.30)
    # ---- the middle wood
    row(3000,-150,((-300,'f_wallA',520,1),(470,'f_wallB',470,0)))
    row(2850,215,((-760,'b_a',420,0),(-215,'b_c',290,1),(840,'b_b',430,0),(1180,'b_a',430,1)))
    row(2700,176,((-900,'t_ivy',1500,0),(-457,'t_dl',1600,1),(650,'t_pale',860,0),(1010,'t_ivy',1500,1)))
    row(2500,262,((-1050,'f_low',330,0),(-420,'f_low',300,1),(380,'f_low2',240,1),(980,'f_low',360,1)))
    pc('p_stag_shut' if n in(26,45,71) else 'p_stag',548,249,2450,312,flip=True,br=1.25); pc('f_low',700,290,2380,175,flip=True); pc('f_low',-640,275,2380,250,flip=True)
    ground(2330,156,560,[(-1250,0,20),(1350,2,10),(60,0,0)],.80)
    row(2300,-120,((-900,'f_wallC',760,1),(980,'f_wallC',760,0)))
    mist(5,.24,-.30,.22)
    row(1200,300,((-700,'t_main',1700,0),(860,'t_left',1500,1)))
    row(1000,330,((600,'f_low',250,0),(-560,'g_tuss2',210,0),(860,'f_low2',220,1),(-960,'f_low',300,1)))
    # ---- the stage
    ground(900,214,680,[(-1700,1,0),(1800,0,0),(80,1,0)],.75)
    row(560,225,((-590,'f_low',215,0),(-250,'f_low',170,1),(-60,'f_low2',150,0),(200,'f_low',185,1)))
    for gx_,fl in((0,False),(-2246,True),(2246,True)): pc('g_slope',gx_,1050,300,1000,flip=fl,sh=0 if fl else .6,gk=1.25,br=.70,lx=0,sx=1.3)      # one meadow, continued in mirror image left and right
    row(280,190,((-470,'f_low',120,0),(520,'f_low',150,1)))
    row(260,372,((610,'g_tuss2',250,0),(-760,'g_tuss1',330,1),(-1130,'f_low',330,0)))
    pc('p_mush',545,408,60,46,gk=.6); pc('p_mush',596,424,50,34,flip=True,gk=.6)
    pc('p_stump',-640,388,420,330,flip=True,br=1.05); owl(S,n,pc); eyes(S,t,n,g,dk)
    fool(S,t,n,g,dk,gx,gy)
    row(-60,540,((770,'g_tuss2',330,1),(-880,'g_tuss1',380,0),(470,'g_tuss0',150,0)))
    row(-120,585,((610,'g_tuss2',200,0),(-420,'g_tuss0',130,1)))
    pc('p_blue',560,520,-110,130,flip=True)
    mist(6,.10,-.75,.25)
    if t>9.3: r=keys(t,[(9.3,0),(10.35,1)]); S.points([[GX,GY]]*2,[[84,84],[25,25]],[(GOLD[0]*.26*r,GOLD[1]*.29*r,GOLD[2]*.36*r,1.),(.85*r,.62*r,.28*r,1.)],z=GZ,blend='add')      # the last thing left is the glint
    # ---- near and dark
    row(-250,-190,((-700,'f_hang',760,1),(900,'f_big',900,0)),br=.8)
    pc('t_giant',-900,900,-420,1700,ax=.30,br=1.1); pc('t_spin',985,960,-440,2000,flip=True,br=.9)
    if t<2.6: pc('f_top',-900,-788,-420,340,ax=.30,br=1.1,sh=0)      # the giant's crown goes on above the edge of the scan
    row(-560,640,((-720,'p_dock',470,0),(640,'p_blue',280,0),(980,'p_dock',470,1)),br=.8)
    if t<3: curtain(S,t,dk)
    if t<1.15: S.sprite(C+'in_trunk.png',-1060-(1150*t+1250*t*t),0,h=1290,anchor=(0,.5),screen=True,shadow=.8,shadow_blur=60,shadow_off=(10,6),shadow_col=(0,.012,.012))      # the trunk that closed s02 slides on
def owl(S,n,pc):
    '''sits behind him. It is the sound. When he looks, it is asleep.'''
    x,y,z,h=-662,176,430,205; k=h/654.; hy=y-h+211*k       # bottom of the head picture
    shut=(29<=n<35) or n in(12,20,44,62); fl=-1 if (n in(6,7,8,9) or 41<=n<56 or n>=70) else 1; bob={22:-3,23:4,24:3,25:2}.get(n,0)
    pc('p_owl_body',x,y,z,h,br=1.0); nm='p_owl_shut' if shut else 'p_owl_head'
    # head turns about the neck (u=.71 of the picture)
    hk=dict(h=211*k,ax=.71 if fl>0 else .71); pc(nm,x+(.71-.5)*302*k,hy+bob,z,211*k,flip=fl<0,ax=.71,rot=[0,-6,5,0][min(3,max(0,n-22))] if 22<=n<26 else 0,sh=.2)
def snail_x(p): return _snx(p,1.1,10)
def glint(S,t,g,dk):
    k=.82+.18*math.sin(t*5.1)*math.sin(t*3.3); f=1.
    S.points([[GX,GY]],[[190,190]],(GOLD[0]*.8*g,GOLD[1]*.82*g,GOLD[2]*1.0*g,.5*g),z=GZ,blend='add'); S.points([[GX,GY]],[[36,36]],(2.4*g*k,1.8*g*k,.95*g*k,1.),z=GZ,blend='add')
def rays(S,t,n,g):
    '''the painters' way of drawing holy light: fine gold lines, one straight, one waved, behind the trunks'''
    k=keys(t,[(4.95,0),(5.08,1.),(5.7,.62),(6.6,.42),(8.6,.42),(9.5,0)])
    if k<=.01: return
    S.sprite(raytex(S,n%2),GX,GY,h=760*(1.08 if t<5.2 else 1.),z=GZ,tint=(1.9*k,1.45*k,.72*k),blend='add')
def raytex(S,v):
    if ('rays',v) not in S._texs:
        N=1400; a=np.zeros((N,N,4),np.uint8); s=skia.Surface(a); c=s.getCanvas(); c.translate(N/2,N/2); q=np.random.default_rng(5); M=44
        for i in range(M):
            L=(640 if i%4==0 else 500 if i%2==0 else 400)*(1+.10*q.normal()); an=(i+.18*q.normal()+(.5 if v else 0)*.35)*360/M; c.save(); c.rotate(an); P=skia.Path(); r0=62; w=1.6 if i%2==0 else 1.35; X=np.linspace(r0,L,40); wv=np.zeros(40) if i%2==0 else 6.5*np.sin((X-r0)/(L-r0)*6.283*3.5+v*1.2)*np.linspace(.3,1,40); hw=w*(1-(X-r0)/(L-r0))**.7+.25
            P.moveTo(float(X[0]),float(wv[0]-hw[0])); [P.lineTo(float(x),float(y-h)) for x,y,h in zip(X[1:],wv[1:],hw[1:])]; [P.lineTo(float(x),float(y+h)) for x,y,h in zip(X[::-1],wv[::-1],hw[::-1])]; P.close(); c.drawPath(P,skia.Paint(Color=skia.Color(255,255,255),AntiAlias=True)); c.restore()
        s.flushAndSubmit() if hasattr(s,'flushAndSubmit') else None; al=a[...,3].astype(np.float32)/255; Y,X=np.mgrid[0:N,0:N]; r=np.hypot(X-N/2,Y-N/2)/(N/2); al*=np.clip(1.05-r,0,1)**1.1*np.clip((r-.085)/.09,0,1); o=np.dstack([np.full((N,N,3),255,np.uint8),(al*255).astype(np.uint8)]); S.tex(o,key=('rays',v))
    return S._texs[('rays',v)]
def eye(c,kind,shut,lx,ly):
    ink=skia.Paint(Color=skia.Color(10,14,16),AntiAlias=True); W=lambda w,col:skia.Paint(Color=skia.Color(*col),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap)
    for s in(-1,1):
        c.save(); c.translate(s*20,0); c.scale(s,1); w,h,tl={'owl':(12,12,0),'cat':(14,8.5,-14),'dog':(12,8,10),'sly':(14,5.5,-8)}[kind]; c.rotate(tl); P=skia.Path()
        if kind=='owl': P.addOval(skia.Rect.MakeXYWH(-w,-h,2*w,2*h))
        else: P.moveTo(-w,0); P.quadTo(-w*.2,-h*1.75,w,-h*.1); P.quadTo(w*.1,h*1.45,-w,0)
        if shut: c.drawPath(P,skia.Paint(Color=skia.Color(26,48,48),AntiAlias=True)); q=skia.Path(); q.moveTo(-w,0); q.quadTo(0,h*.9,w,0); c.drawPath(q,W(2.6,(122,150,120)))
        else:
            c.drawPath(P,skia.Paint(Color=skia.Color(226,214,150),AntiAlias=True)); c.save(); c.clipPath(P,True); px,py=(lx*s*w*.34,ly*h*.30); r=h*(.82 if kind!='sly' else 1.1)
            c.drawCircle(px,py,r,skia.Paint(Color=skia.Color(196,140,44),AntiAlias=True)); c.drawCircle(px,py,r,W(1.4,(92,58,20)))
            if kind=='cat': c.drawOval(skia.Rect.MakeXYWH(px-1.9,py-r*.95,3.8,r*1.9),ink)
            else: c.drawCircle(px,py,r*.50,ink)
            c.drawCircle(px-r*.3*s,py-r*.35,1.5,skia.Paint(Color=skia.Color(255,250,225),AntiAlias=True)); q=skia.Path(); q.moveTo(-w,1.5); q.quadTo(-w*.2,-h*1.4,w,h*.2); c.drawPath(q,W(3.2,(60,60,30,120))); c.restore(); c.drawPath(P,W(2.,(12,16,16)))
        c.restore()
EYES=[(-985,-120,2250,1.0,'cat',0),(-452,140,2350,.62,'dog',0),(820,-30,2250,.9,'owl',0),(1000,150,900,.9,'cat',0),(-1010,150,600,1.0,'sly',0),(735,300,240,.8,'dog',0),(-655,262,410,.8,'owl',1),(70,-318,2900,.6,'owl',0),(870,84,4350,.5,'cat',0),(-212,52,2800,.5,'dog',0),(-250,-300,2250,.6,'sly',0),(300,-300,4900,.42,'cat',0)]
def eyes(S,t,n,g,dk):
    for i,(x,y,z,s,kind,late) in enumerate(EYES):
        if F+z-cam(t)[2]<350: continue
        op=n>=3+int(rnd('open',i)*13); b=int((n+rnd('ph',i)*30)%(17+int(rnd('per',i)*14))); shut=not op or b==0 or (b==3 and i%3==0)
        if 29<=n<(34+int(rnd('re',i)*7)) and not (late and n<32): shut=True
        tx,ty=(GX,GY) if 40<=n<54 else (-318+(n-24)*2,250); a=math.atan2(ty-y,tx-x); q=round(a/(math.pi/4)); lx,ly=math.cos(q*math.pi/4),math.sin(q*math.pi/4)
        if not op: continue
        S.points([[x,y]],[[150*s,96*s]],(.004,.022,.028,.80),z=z); S.sprite(eyetex(S,kind,shut,q%8,lx,ly),x,y,scale=s/3.*1.05,z=z,bright=(1.05 if not shut else 1.)*dk*(.72 if z>2600 else .92),flat=.12+.25*(z>2600),flatcol=MIST)
def eyetex(S,kind,shut,q,lx,ly):
    k=('eye',kind,shut,0 if shut else q)
    if k not in S._texs:
        a=np.zeros((150,300,4),np.uint8); s=skia.Surface(a); c=s.getCanvas(); c.translate(150,75); c.scale(3,3); eye(c,kind,shut,lx,ly); s.flushAndSubmit() if hasattr(s,'flushAndSubmit') else None; a=np.ascontiguousarray(a)
        if skia.kN32_ColorType==skia.kBGRA_8888_ColorType: a=a[...,[2,1,0,3]].copy()
        al=a[...,3:4].astype(np.float32); a=np.concatenate([np.where(al>0,np.clip(a[...,:3]*255./np.maximum(al,1),0,255),0),al],-1).astype(np.uint8); S.tex(a,key=k)
    return S._texs[k]
def fool(S,t,n,g,dk,gx,gy):
    q,f,sw,m,st=S.film[n]; x,dy=S.path[n]; y=YG+dy; z=0 if n<65 else 22*(n-65); y=(YG)*F/(F+z)+dy; h=H0*F/(F+z); far=F+z-S.cam[2]
    if far<130: return
    with S.group(keep=True) as G:
        if n>8: S.snail.draw(-600+snail_x(n/8)*1.,YG+26,46,t=t,pose=snail_crawl(n/8,1.1),face='calm' if n<41 else 'us' if n<50 else 'calm',flip=True,seed=8,z=-40)
        S.fool.draw(x,y,h,t=t,pose=add(q,{k:v*.6 for k,v in dangle(t).items() if k!='crest'}),face=f,swap=sw,show=('marotte',),mface=m,flip=True,seed=3,z=z)
    sx,sy=S.project(x,y-h*.5,z); s=S.cammat(z); k=s[0,0]/S.ss; dx,dy_=gx-sx,gy-sy; nn=math.hypot(dx,dy_); d=(dx/nn,-dy_/nn)
    fx,fy=S.project(x+6,YG*F/(F+z)+2,z); vis=min(1.,(far-130)/260)
    S.points([[x+5,YG*F/(F+z)+3]],[[230,34]],(0.,.010,.014,.80*vis),z=z)
    S.shader(CAST,dict(tx=G['tex'],ft=(fx/540,-fy/540),a=float(dx/nn*1.15),b=.30,k=float((.20+.42*min(1,g))*vis),siz=float(h*k/540)))
    S.shader(LIT,dict(tx=G['tex'],dir=d,ctr=(sx/540,-sy/540),siz=h*k*.55/540,gk=float(g*.58),ck=.42*dk,dk=1.14*dk,gc=GOLD,cc=(.66,.86,.84)),opacity=min(1.,(far-130)/260))
CUR=[# behind
(-980,'t_beh',1700,1,.62,.90,.55),(-800,'t_r',1750,0,.55,.95,.55),(-585,'t_thin',1900,1,.46,1.0,.55),(-335,'t_two',1600,1,.34,1.1,.55),(-60,'t_r',1650,1,.22,1.2,.5),(300,'t_left',1700,1,.30,1.1,.55),(560,'t_two',1600,0,.42,1.05,.55),(790,'t_beh',1700,0,.52,1.0,.55),(990,'t_thin',1900,0,.6,.95,.55),
# in front
(-880,'t_ivy',3000,0,.50,1.25,.85),(-665,'t_two',1500,1,.40,1.3,.9),(890,'t_ivy',2900,1,.46,1.25,.85),(660,'t_left',1560,0,.36,1.3,.9),(-440,'t_dl',3500,1,.26,1.45,.95),(425,'t_dl2',2900,1,.22,1.45,.95),(-190,'t_main',2300,0,.12,1.65,1.),(150,'t_spin1',2700,1,.05,1.75,1.05)]
def curtain(S,t,dk):
    for x,nm,h,fl,t0,far,br in CUR:
        u=ease_io(prog(t,t0*.7+.04,t0*.7+1.75),2.2); s=1+.5*u; sg=1 if x>-70 else -1; ax,ay=(.5,.5)
        if u>=1: continue
        X=x+sg*u*1050*far; kw=dict(h=h*s,anchor=(ax,ay),flip=bool(fl),screen=True,sharp=.3+1.*u); k=nm+('_g' if nm not in TR else '_r' if (X<0)!=bool(fl) else '_l')
        S.sprite(S.tx[nm],X,50*u,bright=(.62-.2*u)*br,flat=.10,flatcol=(.03,.07,.075),shadow=.8,shadow_blur=46,shadow_off=(0,6),shadow_col=(0,.012,.018),**kw)
        S.sprite(S.lt[k],X,50*u,tint=tuple(c*.22*min(1,u*3) for c in COOL),blend='add',**kw)
