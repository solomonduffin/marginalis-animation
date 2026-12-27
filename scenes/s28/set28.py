"""s28: the yard after the blow, the giant head, the men anywhere, the tools with legs, the sow. Uses scenes/s23/yard.py (read only)."""
import importlib.util as iu,os,json,math
from kit import *
from kit.flow import *
from kit import gags
import numpy as np, skia
_s=iu.spec_from_file_location('yard23','scenes/s23/yard.py'); Y=iu.module_from_spec(_s); _s.loader.exec_module(Y); nr=Y.nr; K=Y.K
C='assets/cut/s28/'; PL='assets/plates/s28/'; HX,HY=-60.,430.          # where the chin stands: the middle of the crater
HJ=json.load(open(C+'head.json')); HF=HJ['F']; HK=.857          # stage px for one unit v of bake_head
OFF=[0.]          # in 3d and 3e the head stands further to the left (a cheat of the cut: the gate of the barn must be seen)
hv=lambda x,y,k=HK:(HX+OFF[0]+(x-735)*k,HY+(y-1060)*k)          # a point of the face on the stage
def setup(S):
    Y.setup(S); [S.tex(C+f'head_{n}.png') for n in HJ['box']]; [S.tex(PL+n) for n in('sky.jpg','glow.png','heap_back.png','heap_front.png','pit.png')]; [S.tex(PL+f'slab_{i:02d}.png') for i in range(22)]; [S.tex(PL+f'clod_{i}.png') for i in range(5)]; [S.tex(PL+f'plank_{i}.png') for i in range(4)]; [S.tex(C+f'flame{i}.png') for i in range(6)]
    [S.tex(C+f'tool_{n}_{i}.png') for n in('basket','shovel','rake','sheaf') for i in(0,1)]; [S.tex(C+f'sow_{i}.png') for i in range(4)]; [S.tex(C+f'sowhead_{i}.png') for i in(0,1)]; S.tex(C+'divarm.png'); [S.tex(C+f'{n}_{i}.png') for n in('front','rider') for i in(0,1)]
    CA='assets/cut/cast/'; S.P={n:Puppet(S,(C if n in('oni','lantern') else CA)+n) for n in('div','oni','lantern','nurikabe')}
# ---------------------------------------------------------------- light
def hell(at=(HX,120),**k):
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
        Y.plate(S,Q.mid,0,0,3160,1880,Y.depth,80,60)
        if flax: Y.patch(S,'flax_'+q.get('flax','up'))
        if q.get('barn','up')!='up': Y.patch(S,'barn_'+q['barn'])
        x,y,a,b=Q.J['dove']; Y.plate(S,Q.dove,x,y,a,b,Y.near,24,30); Y.patch(S,'corner_bg',Y.near)
    Y.plate(S,S.tex(PL+'glow.png'),0,0,3160,1880,Y.depth,80,60,blend='add',opacity=.80+.14*math.sin(p*11)*math.sin(p*7.3)); flames(S,t,[(x,y,h*fl) for x,y,h in ROOF])
def crater(S,part,x=None,y=HY,k=.95,sx=1.,dy=0): x=HX+OFF[0] if x is None else x; S.sprite(PL+f'heap_{part}.png',x,y-10+dy,scale=k,sx=sx,anchor=(.5,430/700.),shadow=.5 if part=='front' else .3,shadow_off=(0,16),shadow_blur=22)
def pit(S,x=None,y=HY,k=.86): x=HX+OFF[0] if x is None else x; S.sprite(PL+'pit.png',x,y-8,scale=k)
def head(S,n,x=None,y=HY,k=HK,rot=0,clip=None,**fx):
    """state n; (x,y) = the chin at the edge of the heap. clip = stage y of the ground: nothing is seen below it (while he rises)"""
    x=HX+OFF[0] if x is None else x; bx,by,bw,bh=HJ['box'][n]; s=k/HF; r=math.radians(rot); c,q=math.cos(r),math.sin(r); M=np.array([[c*s,-q*s,x],[q*s,c*s,y],[0,0,1.]])@np.array([[1,0,bx-735*HF],[0,1,by-1060*HF],[0,0,1.]]); im=S.tex(C+f'head_{n}.png')
    if clip is None: S.sprite_m(im,M,**{**dict(shadow=.55,shadow_off=(10,18),shadow_blur=26),**fx}); return
    v=(clip-y)/s+1060*HF-by; v=max(1.,min(bh,v)); P=np.array([[(M@[u,w,1.])[:2] for u in(0,bw)] for w in(0,v)]); S.mesh(im,P,uv=np.array([[[0,0],[1,0]],[[0,v/bh],[1,v/bh]]]))
REF=dict(red=(1110,1662),blue=(1520,1628),fed=(2800,1742))
MT={}          # light on the men and women: empty by day, FIRE after the blow
FIRE=dict(tint=(1.16,1.02,.88),sat=1.30,contrast=1.10)
def man(S,d,x,y,k=1.,flip=False,rot=0,narrow=1.,**fx):
    """one drawing of s23 (red_high, blue_look3, fed_2) with his feet at x,y; flip: turned round"""
    who=d.split('_')[0]; w=S.y23.LJ['fed_p'+d[4:]] if who=='fed' else S.y23.MJ[d]; im=S.y23.live['fed_p'+d[4:]] if who=='fed' else S.y23.men[d]; r=math.radians(rot); c,s=math.cos(r),math.sin(r); f=(-1 if flip else 1)*narrow; rx,ry=REF[who]; q=K*k; M=np.array([[c*q*f,-s*q,x],[s*q*f,c*q,y],[0,0,1.]])@np.array([[1,0,w[0]-rx],[0,1,w[1]-ry],[0,0,1.]]); S.sprite_m(im,M,**{**dict(shadow=.4,shadow_off=(7,11),shadow_blur=12),**MT,**fx}); return M@np.array([[1,0,-w[0]],[0,1,-w[1]],[0,0,1.]])
def tool(S,n,x,y,h,t,seed=0,flip=False,rot=0,**fx):
    p=step(t); k=int(p*5+seed)%2; S.sprite(C+f'tool_{n}_{k}.png',x,y-(7 if k else 0)*h/200,h=h,anchor=(.5,.99),flip=flip,rot=rot+(4 if k else -4),**{**dict(shadow=.4),**fx})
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
        a=r.uniform(-2.75,-.40); w=r.uniform(700,1750)*v; z=r.uniform(-260,500); k=r.randint(9); s=r.uniform(.35,1.0); ro=r.uniform(0,360)+r.uniform(-420,420)*u; X,Y_=x+math.cos(a)*(w*u*.8+r.uniform(80,420)),y+math.sin(a)*w*u*1.05+fall*u*u/2; im=f'slab_{r.randint(22):02d}.png' if k<5 else f'clod_{k%5}.png' if k<8 else f'plank_{r.randint(4)}.png'
        if (z<120)!=front or Y_>y+260: continue
        S.sprite(PL+im,X,Y_,scale=s,rot=ro,z=z,shadow=.3)
def dust(S,t,x,y,w,h,a,col=(.62,.48,.34),seed=0): 
    if a>0: X,Y_=S.project(x,y,0)[:2]; S.shader('uniform vec4 q; uniform vec4 c; uniform float s; vec4 image(vec2 p){ vec2 d=(p-q.xy)/q.zw; float n=fbm(p*3.2+vec2(s,-T*.8)); n=mix(n,fbm(p*8.+n*2.),.4); float e=1.-smoothstep(.2,1.,length(d)+.55*(n-.5)); return vec4(c.rgb*(.7+.6*n),clamp(e*c.a,0.,1.)); }',dict(q=(X/540.,-Y_/540.,w/540.*S.cam[3],h/540.*S.cam[3]),c=(*col,a),s=float(seed)),res=.5)
def lens_cover(S,u):
    """three pieces of the floor come over the lens: the cut lies under them. u -1 .. 1, 0 = shut"""
    if abs(u)>=1: return
    for i,(n,x,y,s,r) in enumerate(((3,-420,-160,4.6,20),(8,520,-60,4.8,-35),(12,-80,330,5.2,70),(16,120,-380,4.4,150))):
        k=1-abs(u); S.sprite(PL+f'slab_{n:02d}.png',x*(1+1.5*abs(u))+(260*u),y*(1+1.5*abs(u))+500*max(0,u)+(1-k)*300*(u<0),scale=s*(.45+.55*k),rot=r+60*u,screen=True,tint=(.62,.50,.42),shadow=.5)
PATH=np.array([(345,42,130),(400,110,170),(400,200,225),(300,310,290),(60,420,340),(-330,480,370),(-900,520,390),(-1400,540,400)],float)
PLEN=np.r_[0,np.cumsum(np.hypot(*np.diff(PATH[:,:2],axis=0).T))]
def way(s):
    """place on the way of the parade, s px from the barn door: x, y, height"""
    q=np.clip(s,0,PLEN[-1]); return tuple(float(np.interp(q,PLEN,PATH[:,i])) for i in range(3))
def div(S,t,bx,by,h,fx=1):
    """the black one flies above and to the right, one long arm down to the belt at bx,by"""
    p=step(t); x,y=bx+h*.52,by+h*.52+8*math.sin(p*9); Pd=S.P['div']; k=int(p*8)%2; Pd.draw(x,y,h,t=t,pose=dict(torso=-8,head=-6+6*k,legL=22-20*k,legR=-18+22*k,skirt=8-12*k),face='down' if int(p*2)%3 else 'happy',seed=5,rot=10,tint=(2.0,1.6,1.4),shadow=.5); sx,sy=x-h*.10,y-h*.70; L_=math.hypot(bx-sx,by-sy); S.sprite(C+'divarm.png',sx,sy,h=L_*1.06,rot=math.degrees(math.atan2(-(bx-sx),by-sy)),anchor=(.5,.03),tint=(1.6,1.35,1.25),shadow=.4)
