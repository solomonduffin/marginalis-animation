"""s28: the yard after the blow, the giant head, the men anywhere, the tools with legs, the sow. Uses scenes/s23/yard.py (read only)."""
import importlib.util as iu,os,json,math,glob
from kit import *
from kit.flow import *
from kit import gags
import numpy as np, skia
_s=iu.spec_from_file_location('yard23','scenes/s23/yard.py'); Y=iu.module_from_spec(_s); _s.loader.exec_module(Y); nr=Y.nr; K=Y.K
C='assets/cut/s28/'; PL='assets/plates/s28/'; HX,HY=-60.,430.          # where the chin stands: the middle of the crater
LIT=C+'lit/'; HJ=json.load(open(LIT+'head.json')); HF=HJ['F']; HK=.857          # stage px for one unit v of bake_head
OFF=[0.]          # in 3d and 3e the head stands further to the left (a cheat of the cut: the gate of the barn must be seen)
hv=lambda x,y,k=HK:(HX+OFF[0]+(x-735)*k,HY+(y-1060)*k)          # a point of the face on the stage
def setup(S):
    Y.setup(S); Y.DOWN.clear(); Y.LAST=-1; [S.tex(LIT+f'head_{n}.png') for n in HJ['box']]; [S.tex(PL+n) for n in('sky.jpg','glow.png','heap_back.png','heap_front.png','pit.png')]; [S.tex(PL+f'slab_{i:02d}.png') for i in range(22)]; [S.tex(PL+f'clod_{i}.png') for i in range(5)]; [S.tex(LIT+f'plank_{i}.png') for i in range(4)]; [S.tex(C+f'flame{i}.png') for i in range(6)]
    [S.tex(LIT+f'tool_{n}_{i}.png') for n in('basket','shovel','rake','sheaf') for i in(0,1)]; [S.tex(LIT+f'{n}_{i}.png') for n in('front','rider','riderface','sowhead','lantern') for i in(0,1)]; S.tex(LIT+'snowroad.png'); S.men28=json.load(open(LIT+'men28.json')); [S.tex(LIT+n+'_a.png') for n in S.men28]; [S.tex(LIT+n+'.png') for n in('gate','leaf','div4','div4_fists')]; S.tex(PL+'right.png')
    S.lit={n:S.tex(f) for f in glob.glob(LIT+'*_[ab].png') for n in[os.path.basename(f)[:-4]]}
    CA='assets/cut/cast/'; S.P={'oni':Puppet(S,LIT+'oni')}
    for n in('open','half','shut','leg','arm'): S._texs[os.path.normpath(os.path.abspath(f'assets/cut/gags/umbrella/{n}.png'))]=S.tex(LIT+f'umb_{n}.png')          # the umbrella of kit/gags.py in this light, without the pale rim (only in this process)
# ---------------------------------------------------------------- light
def hell(at=(-1000,-800),**k):          # the fire is behind the roofs on the left: one light for the crowd, the head, the men
    L=night(**{**dict(amb=(.46,.36,.36),key=(1.52,1.16,.82),key2=(0,0,0),unify=.04,sat=1.10,tone=(1.02,.97,.92),rim=(3.6,2.1,.9),fog=(.78,.44,.26),at=at,con=1.08),**k}); L['hz']=(20,140,.55); L['nr']=(190,560,.70); return L
def post(S,**k): S.post.update(**{**dict(vig=.36,vcol=(.14,.04,.03),bloom=.40,paper=.30,grain=.006,contrast=1.06,sat=1.06,expo=1.02,sharpen=.18),**k})
def patchglow(S,x,y,w,h,col,a=1.): S.shader('uniform vec4 q; uniform vec3 c; vec4 image(vec2 p){ vec2 d=(p-q.xy)/q.zw; float e=exp(-dot(d,d)*2.2); return vec4(c*e,1.); }',dict(q=(S.project(x,y,0)[0]/540.,-S.project(x,y,0)[1]/540.,w/540.*S.cam[3],h/540.*S.cam[3]),c=tuple(float(v*a) for v in col)),blend='add',res=.25)
# ---------------------------------------------------------------- the burning yard
def flames(S,t,L_,z=700):
    p=step(t)
    for i,(x,y,h) in enumerate(L_): n=(int(p*8)+i*2)%6; S.sprite(C+f'flame{n}.png',x,y,h=h*(1+.16*math.sin(p*9+i*2.1)),anchor=(.5,.97),flip=(i+int(p*4))%2>0,z=z,emit=.25)
ROOF=[(-700,-318,190),(-610,-330,150),(-880,-150,200),(-790,-215,150),(-500,-255,130),(-90,-205,110),(10,-255,170),(120,-270,130),(230,-262,150),(420,-262,130),(505,-255,150),(1010,-250,220),(640,-435,150)]
def yard(S,t,q,mid=None,dim=(.80,.62,.54),flax=True,fl=1.,skytint=1.):
    """the same yard, the sky on fire. mid: fn painted between sky and houses"""
    p=step(t); Q=S.y23; dr=14*t; Y.plate(S,S.tex(PL+'sky.jpg'),-260-dr*.8,-330,3700,1430,2600,24,10,tint=(skytint,)*3)
    if mid: mid()
    with S.group(tint=dim):
        if OFF[0]: Y.plate(S,S.tex(PL+'right.png'),3158,0,420,1880,Y.depth,14,60)          # 3d looks past the right edge of the yard: the edge once more, mirrored
        Y.plate(S,Q.mid,0,0,3160,1880,Y.depth,80,60)
        if flax: Y.patch(S,'flax_'+q.get('flax','up'))
        if q.get('barn','up')!='up': Y.patch(S,'barn_'+q['barn'])
        x,y,a,b=Q.J['dove']; Y.plate(S,Q.dove,x,y,a,b,Y.near,24,30); Y.patch(S,'corner_bg',Y.near)
    Y.plate(S,S.tex(PL+'glow.png'),0,0,3160,1880,Y.depth,80,60,blend='add',opacity=.80+.14*math.sin(p*11)*math.sin(p*7.3)); flames(S,t,[(x,y,h*fl) for x,y,h in ROOF])
def crater(S,part,x=None,y=HY,k=.95,sx=1.,dy=0): x=HX+OFF[0] if x is None else x; S.sprite(PL+f'heap_{part}.png',x,y-10+dy,scale=k,sx=sx,anchor=(.5,430/700.),shadow=.5 if part=='front' else .3,shadow_off=(0,16),shadow_blur=22)
def pit(S,x=None,y=HY,k=.86): x=HX+OFF[0] if x is None else x; S.sprite(PL+'pit.png',x,y-8,scale=k)
def head(S,n,x=None,y=HY,k=HK,rot=0,clip=None,**fx):
    """state n; (x,y) = the chin at the edge of the heap. clip = stage y of the ground: nothing is seen below it (while he rises)"""
    x=HX+OFF[0] if x is None else x; bx,by,bw,bh=HJ['box'][n]; s=k/HF; r=math.radians(rot); c,q=math.cos(r),math.sin(r); M=np.array([[c*s,-q*s,x],[q*s,c*s,y],[0,0,1.]])@np.array([[1,0,bx-735*HF],[0,1,by-1060*HF],[0,0,1.]]); im=S.tex(LIT+f'head_{n}.png')
    if clip is None: S.sprite_m(im,M,**{**dict(shadow=.55,shadow_off=(10,18),shadow_blur=26),**fx}); return
    v=(clip-y)/s+1060*HF-by; v=max(1.,min(bh,v)); P=np.array([[(M@[u,w,1.])[:2] for u in(0,bw)] for w in(0,v)]); S.mesh(im,P,uv=np.array([[[0,0],[1,0]],[[0,v/bh],[1,v/bh]]]))
REF=dict(red=(1110,1662),blue=(1520,1628),fed=(2800,1742))
MT={}          # light on the men and women: empty by day, FIRE after the blow
FIRE=dict(tint=(1.10,1.0,.90),sat=1.22,contrast=1.06)
def man(S,d,x,y,k=1.,flip=False,rot=0,narrow=1.,foot=True,**fx):
    """one drawing of s23 (red_high, blue_look3, fed_2) with his feet at x,y; flip: turned round"""
    who=d.split('_')[0]; w=S.y23.LJ['fed_p'+d[4:]] if who=='fed' else S.men28[d] if d in S.men28 else S.y23.MJ[d]; im=S.tex(LIT+d+'_a.png') if d in S.men28 else S.lit[('fed_p'+d[4:] if who=='fed' else d)+('_b' if flip else '_a')] if MT else S.y23.live['fed_p'+d[4:]] if who=='fed' else S.y23.men[d]; r=math.radians(rot); c,s=math.cos(r),math.sin(r); f=(-1 if flip else 1)*narrow; rx,ry=REF[who]; q=K*k; M=np.array([[c*q*f,-s*q,x],[s*q*f,c*q,y],[0,0,1.]])@np.array([[1,0,w[0]-rx],[0,1,w[1]-ry],[0,0,1.]]); (S.points([[x-26*k,y-4],[x+24*k,y+2]],[[92*k,20*k],[104*k,22*k]],[(.05,.02,.02,.62)]*2) if MT and foot else None); S.sprite_m(im,M,**{**dict(shadow=.4,shadow_off=(7,11),shadow_blur=12),**MT,**fx}); return M@np.array([[1,0,-w[0]],[0,1,-w[1]],[0,0,1.]])
def nose(S,n,k,y=HY,rot=0,x=None,dy=0.):
    """what the blows do to his nose: k = how far it is swollen (negative: pressed flat). The middle of the face is pushed out like dough; at the edge of the patch nothing moves"""
    if not k: return
    x=HX+OFF[0] if x is None else x; bx,by,bw,bh=HJ['box'][n]; s=HK/HF; r=math.radians(rot); c,q=math.cos(r),math.sin(r); M=np.array([[c*s,-q*s,x],[q*s,c*s,y],[0,0,1.]])@np.array([[1,0,-735*HF],[0,1,-1060*HF],[0,0,1.]]); cx,cy,a,b=768.,488.+dy,215.,170.; m=26; P=np.zeros((m,m,2)); U=np.zeros((m,m,2)); sh=np.ones((m,m))
    for j in range(m):
        for i in range(m):
            u,v=i/(m-1)*2-1,j/(m-1)*2-1; d=math.hypot(u,v); w=max(0.,1-d*d)**2; f=1+k*w*(1. if k>0 else .55); X,Y_=(cx+a*u*f)*HF,(cy+b*v*(1+k*w)+(20*abs(k)*w))*HF; P[j,i]=(M@[X,Y_,1.])[:2]; U[j,i]=(((cx+a*u)*HF-bx)/bw,((cy+b*v)*HF-by)/bh); sh[j,i]=1+.22*max(0,k)*w*(-(u*.7+v*.7))
    S.mesh(LIT+f'head_{n}.png',P,sh,uv=U); X,Y_=(M@[cx*HF,cy*HF,1.])[:2]; patchglow(S,X,Y_,150*(1+max(0,k)),120*(1+max(0,k)),(.42,.02,.01),min(1.,abs(k)*1.7))
def tool(S,n,x,y,h,t,seed=0,flip=False,rot=0,**fx):
    p=step(t); k=int(p*5+seed)%2; S.sprite(LIT+f'tool_{n}_{k}.png',x,y-(7 if k else 0)*h/200,h=h,anchor=(.5,.99),flip=flip,rot=rot+(4 if k else -4),**{**dict(shadow=.4),**fx})
def lens_straw(S,u,seed=1,n=170,cx=0,cy=300):
    """straw, stalk by stalk, blown at us; u 0..1.3"""
    if u<=0 or u>1.6: return
    r=np.random.RandomState(seed)
    def f(c):
        for i in range(n):
            a=r.uniform(-3.4,.3); d=r.uniform(120,1500)*u**.8; x,y=cx+math.cos(a)*d*1.15,cy+math.sin(a)*d+260*u*u; l=r.uniform(110,300)*(.35+.9*u); Y.stalk(c,x,y,math.degrees(a)+r.uniform(-50,50),l,r.randint(4),False,.95)
    S.draw2d(f,key=('lens28',seed,round(u*40)),screen=True)
def debris(S,u,x=HX,y=HY,n=30,seed=2,v=1.,fall=1900,front=True):
    """slabs, clods and planks thrown up out of the floor, u seconds after the blow"""
    if u<0: return
    r=np.random.RandomState(seed)
    for i in range(n):
        a=r.uniform(-2.75,-.40); w=r.uniform(700,1750)*v; z=r.uniform(-260,500); k=r.randint(9); s=r.uniform(.35,1.0); ro=r.uniform(0,360)+r.uniform(-420,420)*u; X,Y_=x+math.cos(a)*(w*u*.8+r.uniform(80,420)),y+math.sin(a)*w*u*1.05+fall*u*u/2; im=f'slab_{r.randint(22):02d}.png' if k<5 else f'clod_{k%5}.png' if k<8 else LIT+f'plank_{r.randint(4)}.png'
        if (z<120)!=front or Y_>y+260: continue
        S.sprite(im if 'lit/' in im else PL+im,X,Y_,scale=s,rot=ro,z=z,shadow=.3)
def dust(S,t,x,y,w,h,a,col=(.62,.48,.34),seed=0): 
    if a>0: X,Y_=S.project(x,y,0)[:2]; S.shader('uniform vec4 q; uniform vec4 c; uniform float s; vec4 image(vec2 p){ vec2 d=(p-q.xy)/q.zw; float n=fbm(p*3.2+vec2(s,-T*.8)); n=mix(n,fbm(p*8.+n*2.),.4); float e=1.-smoothstep(.2,1.,length(d)+.55*(n-.5)); return vec4(c.rgb*(.7+.6*n),clamp(e*c.a,0.,1.)); }',dict(q=(X/540.,-Y_/540.,w/540.*S.cam[3],h/540.*S.cam[3]),c=(*col,a),s=float(seed)),res=.5)
def lens_cover(S,u):
    """three pieces of the floor come over the lens: the cut lies under them. u -1 .. 1, 0 = shut"""
    if abs(u)>=1: return
    for i,(n,x,y,s,r) in enumerate(((3,-420,-160,4.6,20),(8,520,-60,4.8,-35),(12,-80,330,5.2,70),(16,120,-380,4.4,150))):
        k=1-abs(u); S.sprite(PL+f'slab_{n:02d}.png',x*(1+1.5*abs(u))+(260*u),y*(1+1.5*abs(u))+500*max(0,u)+(1-k)*300*(u<0),scale=s*(.45+.55*k),rot=r+60*u,screen=True,tint=(.62,.50,.42),shadow=.5)
PATH=np.array([(345,92,190,860),(370,140,215,560),(396,220,250,260),(300,330,305,60),(40,430,345,0),(-330,490,375,0),(-900,530,395,0),(-1400,550,400,0)],float)          # x, y of the feet, height, depth: it begins IN the gate
PLEN=np.r_[0,np.cumsum(np.hypot(*np.diff(PATH[:,:2],axis=0).T))]
_q=np.arange(0,PLEN[-1],4.); WAYU=np.r_[0,np.cumsum(4./np.interp((_q[1:]+_q[:-1])/2,PLEN,PATH[:,2]))]          # the road measured in heights of the marchers: equal steps in it look like equal gaps, near and far
def way(u):
    """place on the road of the parade, u heights from the barn door: x, y, height, z"""
    q=float(np.interp(u,WAYU,_q)); return tuple(float(np.interp(q,PLEN,PATH[:,i])) for i in range(4))
def pool(S,x,y,w,h,col,a=1.,z=0):
    """patchglow at any depth"""
    X,Y_=S.project(x,y,z)[:2]; k=S.cam[3]; S.shader('uniform vec4 q; uniform vec3 c; vec4 image(vec2 p){ vec2 d=(p-q.xy)/q.zw; float e=exp(-dot(d,d)*2.2); return vec4(c*e,1.); }',dict(q=(X/540.,-Y_/540.,w/540.*k,h/540.*k),c=tuple(float(v*a) for v in col)),blend='add',res=.25)
GX,GY,GH,GZ=345.,104.,430.,860.; GK=GH/941.          # the barn gate: middle, sill, height, depth
RL=[(232,100,860),(222,150,560),(170,232,260),(-80,322,60),(-440,392,0),(-900,462,0),(-1350,500,0)]; RR=[(458,100,860),(530,152,560),(640,248,260),(640,392,60),(330,512,0),(-260,590,0),(-1350,650,0)]
def snowroad(S,k=1.,a=.93,tint=(1,1,1)):
    """the winter comes out of the gate and lies along their road: this is the ground they walk on"""
    if k<=0: return
    n=36; T=np.linspace(0,1,n); f=lambda R:np.array([[np.interp(t*(len(R)-1)*min(1.,k),range(len(R)),[q[i] for q in R]) for i in range(3)] for t in T]); A,B=f(RL),f(RR); P=np.array([[S.project(*(a*(1-u)+b*u))[:2] for u in np.linspace(0,1,9)] for a,b in zip(A,B)]); S.mesh(LIT+'snowroad.png',P,uv=np.array([[(u,t*min(1.,k)) for u in np.linspace(0,1,9)] for t in T]),screen=True,opacity=a,tint=tint)
def gate(S,t,op,jolt=0.):
    """the gate of the barn. op 0 shut .. 1 thrown open; behind it a winter night in another country: Hiroshige's snow, one lit house"""
    p=step(t); x=GX+jolt; S.points([[GX,GY+6],[GX,GY+22]],[[620,46],[900,60]],[(.05,.03,.04,.70),(.05,.03,.04,.38)],z=GZ); S.sprite(LIT+'gate.png',x,GY,h=GH,anchor=(.5,1.),z=GZ,shadow=.5,shadow_off=(6,8),shadow_blur=14)
    if op>0:
        r=np.random.RandomState(4); n=60; X=r.uniform(-128,128,n); Y0=r.uniform(0,372,n); v=r.uniform(50,95,n); S.points(np.stack([x+np.clip(X+5*np.sin(p*3+np.arange(n)),-130,130),GY-388+(Y0+v*p)%372],1),r.uniform(3.,6.5,n),(.90,.94,1.,.95),z=GZ)
    w,h=118.*GH/372,335.*GH/372; a=math.radians(80*op)
    for sd in(-1,1):          # the leaves hang on the posts and are blown inwards, away from us
        hx=x+sd*117*GH/372; fx=hx-sd*w*math.cos(a); g=-.16*math.sin(a); y0,y1=GY-h-3,GY-4; P=np.array([[(hx+(fx-hx)*u,y0-h*g*.35*u),(0,0)] for u in(0,1)]); m=6; Q=np.array([[(hx+(fx-hx)*u,(y0-h*g*.30*u) if j==0 else (y1+h*g*.55*u)) for u in np.linspace(0,1,m)] for j in(0,1)]); S.mesh(LIT+'leaf.png',Q,np.array([[1.-.45*op*(1-u) for u in np.linspace(0,1,m)]]*2)*(1.0 if op<1 or sd<0 else .78),z=GZ)
    S.sprite(LIT+'plank_1.png',GX,GY+7,w=330,sy=1.15,z=GZ,tint=(.80,.70,.66),shadow=.6,shadow_off=(0,9),shadow_blur=8)          # the sill: here the wall ends and the ground begins
    if op==0:          # cold light in the chinks
        S.draw2d(lambda c:[c.drawLine(q,-172,q+1,172,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.62,.74,.95,.80),StrokeWidth=k)) for q,k in((0,3.5),(-47,1.4),(49,1.4))],key='chink28',w=240,h=370,x=x,y=GY-198,z=GZ)
DIVK=(1411+112)/1411          # his picture is higher than it was by the longer forearms (EX in bake_v4.py); h stays the size of his body
def divl(S,hx,hy,h,rot=0.,flip=False,sq=1.,fists=False,shadow=.5):
    """the yellow div of the Persian book (bake_v4.py), both fists together over his head; hx,hy = the fists"""
    S.sprite(LIT+('div4_fists.png' if fists else 'div4.png'),hx,hy,h=h*DIVK,anchor=(.50,.045/DIVK),rot=rot,flip=flip,sy=sq,tint=(1.02,.96,.92),shadow=shadow,shadow_off=(10,16),shadow_blur=16)
