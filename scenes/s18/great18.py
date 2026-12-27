"""s18 version 3: the wind, the great ones who go home into the violet light, the little angel who stays. Page units.
 draw(S,t,p,inside): inside=True is called behind the torn edge (kit/tear.py, between), False in front of the page. Every one comes, stands for a good second, and goes home into the depth of the light: it lies over the edge while it is large, and gets small in the middle."""
import math,sys
from PIL import Image
from kit import *
from kit.motion import clamp,smooth
import numpy as np
import kit.page as KP
from timing import *
import jokes18 as JK
sys.path.insert(0,'scenes/s12'); sys.path.insert(0,'scenes/s13')
A='assets/cut/s18/'; VIO=(.62,.44,1.05)
def setup(S):
    from form import Form
    from angels import Angels
    import importlib.util; sp=importlib.util.spec_from_file_location('dm18g','scenes/t_drolleries/moves.py'); S.dm=importlib.util.module_from_spec(sp); sp.loader.exec_module(S.dm)
    S.form=Form(S); S.form.im.update(body=A+'form_body.png',breast=A+'form_breast.png',hair=A+'form_hair.png'); [S.tex(v) for v in S.form.im.values()]; S.an=Angels(S); S.hellp=np.load('assets/cut/s10/hell_paths.npy',allow_pickle=True).item(); [S.tex('assets/cut/s10/hell_'+n+'.png') for n in('up','low','devil_body','devil_leg')]; S.tex(A+'hide.png'); S.tex(A+'geometer.png'); [S.tex(A+f'reader/{n}.png') for n in[f'hand{i:02d}' for i in range(15)]+[f'leaf{i:02d}' for i in range(29)]]; [S.tex(CL+f'cloud{i}.png') for i in range(3)]; S.comp18=Puppet(S,'assets/cut/fool/compass')
def row(p,R):
    """the last row that has begun: R=[(time, values...)]; None before the first"""
    q=[r for r in R if p>=r[0]-1e-6]; return q[-1][1:] if q else None
def deep(k): return dict(tint=tuple(lerp(1.,v,k) for v in VIO),bright=1.-.25*k)          # the deeper, the more violet
def moved(S,fn,px,py,rot,dx,dy):
    """fn() drawn, then turned as one piece about (px,py) and shifted"""
    with S.group(keep=True) as g: fn()
    c=S.cam; t=g['tex']; s=1920/c[3]/t.size[0]; a=math.radians(rot); C,Q=math.cos(a),math.sin(a); B=np.array([[s,0,c[0]-960/c[3]],[0,-s,c[1]+s*t.size[1]/2],[0,0,1.]]); R=np.array([[C,-Q,px+dx-C*px+Q*py],[Q,C,py+dy-Q*px-C*py],[0,0,1.]]); S.sprite_m(t,R@B)
MODEL="""
uniform sampler2D g; uniform vec2 cam; uniform float zoom,k,rad,ht; uniform vec4 e0,e1; uniform vec3 tint;
vec2 el(vec2 n,vec2 w,vec4 e){ if(e.z<=0.) return n; vec2 q=(w-e.xy)/e.zw; float d=dot(q,q); return mix(n,q,smoothstep(1.05,.9,d)*.9); }
vec4 image(vec2 p){ vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5; vec4 c=textureLod(g,v,0.); if(c.a<.004) return vec4(0.); vec3 x=c.rgb/c.a; vec2 w=cam+vec2(p.x,-p.y)*540./zoom; vec2 n=vec2(0.);
 for(int i=0;i<30;i++){ float f=float(i); float a=f*2.39996; vec2 d=vec2(cos(a),sin(a)); float r=sqrt((f+.5)/30.)*rad; n+=d*(1.-textureLod(g,v+vec2(d.x,-d.y)*r*zoom/vec2(1920.,1080.),0.).a); } n/=13.; n=el(el(n,w,e0),w,e1);
 float l=dot(n,vec2(-.80,-.60)); float s=smoothstep(.06,.80,-l)*k,b=smoothstep(.10,.80,l)*k; vec2 u=w+7.*vec2(vnoise(w*.021),vnoise(w*.021+9.)); float h=abs(fract(dot(u,vec2(.50,.866))/6.5)-.5)*2.,h2=abs(fract(dot(u,vec2(-.30,.954))/7.5)-.5)*2.; float aa=2.2/(6.5*zoom);
 float ln=smoothstep(s*.62+aa,s*.62-aa,h)*smoothstep(.02,.14,s),gd=smoothstep(b*.36+aa,b*.36-aa,h2)*smoothstep(.05,.2,b);
 x*=1.-s*vec3(.40,.44,.27); x=mix(x,x*vec3(.40,.30,.50),ln*.62*ht); x*=1.+.13*b*vec3(1.,.9,.6); x=mix(x,x*vec3(1.10,1.0,.72)+vec3(.13,.085,.01),gd*.62); return vec4(x*tint,c.a); }"""
def model(S,g,k=1.,rad=70.,e0=(0,0,0,0),e1=(0,0,0,0),tint=(1,1,1),hatch=1.):
    """a kept group painted with the light of the page: warm from the upper left with thin gold strokes, dark with hatching on the side away from it. The form comes from the outline (rad: how round, page units) and from up to two ellipses (x, y, half width, half height)"""
    c=S.cam; S.shader(MODEL,dict(g=g['tex'],cam=(float(c[0]),float(c[1])),zoom=float(c[3]),k=float(k),rad=float(rad),ht=float(hatch),e0=tuple(map(float,e0)),e1=tuple(map(float,e1)),tint=tuple(map(float,tint))))
def shaped(S,g,**q):
    with S.group(keep=True) as m: model(S,g,**q)
    return m
def flat(S,g,**fx): c=S.cam; S.layer_sprite(g,c[0],c[1],w=1920/c[3],**fx)          # a kept group as one sheet of paper, with its shadow
CL='assets/plates/s05/'
def bank(S,L,x,y,k,**fx):
    """a bank of painted clouds. L: which cloud, dx, dy, width, turn"""
    for i,dx,dy,w,r in L: S.sprite(CL+f'cloud{i}.png',x+dx*k,y+dy*k,w=w*k,rot=r,**{**dict(shadow=.35,shadow_off=(6,10),shadow_blur=9,tint=(1.10,1.02,.92)),**fx})
SH=dict(shadow=.42,shadow_off=(26,44),shadow_blur=26)
# ---------------------------------------------------------------- the hellmouth of scene 10 (assets/cut/s10/hell_*.png), the first that came: a great head, its jaws, the fire, the black devil with his hook. Here one sees that it has a body
# rows: time, x and y of the hinge of the jaws, scale, turn of the whole, upper jaw, lower jaw, 1 = open with fire and devils, how deep (-1 = still on the page)
SHUT_=(-46,37); H_=HELL; B_=BOW1; C10='assets/cut/s10/'; HI=np.array([1100.,640.])
#   it comes with open jaws, fire and devils, and STOPS at the edge; shuts its mouth: the fire is out; lowers its head to him, and stays so; then it goes in by itself, low, like a dog
HM=[(H_,1300,60,.50,0,-10,5,1,-1),(H_+.125,1140,52,.50,0,-7,3,1,-1),(H_+.25,1010,60,.50,0,-10,5,1,-1),(H_+.375,905,52,.50,0,-7,3,1,-1),(H_+.5,830,60,.50,0,-5,2,1,-1),(H_+.625,800,60,.50,0,0,0,1,-1),
    (B_,800,60,.50,0,-13,9,1,-1),(B_+.125,800,60,.50,0,-26,20,1,-1),(B_+.25,800,62,.50,0,*SHUT_,0,-1),(B_+.375,792,78,.50,-6,*SHUT_,0,-1),(B_+.5,782,104,.50,-14,*SHUT_,0,-1),(B_+.625,778,112,.50,-17,*SHUT_,0,-1)]+[(B_+1.125+.125*i,*v) for i,v in enumerate([(690,100,.46,-12,*SHUT_,0,-1),(560,92,.40,-8,*SHUT_,0,-1),(420,84,.33,-5,*SHUT_,0,-1),(290,80,.25,-3,*SHUT_,0,-1),(180,80,.175,0,*SHUT_,0,.35),(90,82,.10,0,*SHUT_,0,.7)])]+[(HELLG,0,0,0,0,0,0,0,2.)]
RED='''uniform sampler2D g; vec4 image(vec2 p){ vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5; vec4 c=texture(g,v); float l=clamp(dot(c.rgb,vec3(.42,.42,.16))*1.15,0.,1.3); float h=smoothstep(.0,.5,c.b-c.r); vec3 k=mix(vec3(.09,.012,.02),vec3(.66,.055,.025),smoothstep(.02,.34,l)); k=mix(k,vec3(1.0,.30,.05),smoothstep(.30,.66,l)*(1.-.45*h)); k=mix(k,vec3(1.08,.72,.26),smoothstep(.68,1.0,l)); return vec4(k,c.a); }'''
def _turn(q,a): r=math.radians(a); c,s=math.cos(r),math.sin(r); q=np.asarray(q,float); return np.stack([q[...,0]*c-q[...,1]*s,q[...,0]*s+q[...,1]*c],-1)
def beast(S,v,p,t):
    """the whole animal in page units"""
    from kit import tear as TR; import skia
    x,y,s,r,a,b,op,_=v; P=S.hellp; at=lambda q,j=0.:_turn(_turn(np.asarray(q,float)-HI,j),r)*s+np.array([x,y])
    body(S,v,p)
    up,lo=at(P['up'],a),at(P['lo'],b); lick=[]
    if op:
        e0,e1=lo[-1],up[0]+np.array([26,-40])*s; d=e1-e0; n=np.array([d[1],-d[0]])/np.hypot(*d); n=n if n[0]<0 else -n
        for i in range(6): ln=(70+95*rnd('fl',i)+34*math.sin(p*9+i*2.3))*s; lick+=[e0+d*(i+.04)/6-n*24*s,e0+d*(i+.30)/6+n*ln*.55,e0+d*(i+.62)/6+n*ln+np.array([0,-46*s]),e0+d*(i+.66)/6+n*ln*.45,e0+d*(i+.92)/6-n*4*s]
    q=np.vstack([up,lo]+([np.array(lick)] if lick else []))-np.array([x,y])
    def poly(c,col=skia.ColorWHITE):
        w=skia.Path(); w.moveTo(*map(float,q[0])); [w.lineTo(*map(float,z)) for z in q[1:]]; w.close(); c.drawPath(w,skia.Paint(AntiAlias=True,Color=col))
    if op:
        with S.group(keep=True) as F: TR.flames(S,x-190*s,y+40*s,480*s,t*1.25,1.,0.,1.,26)
        with S.group(keep=True) as M: S.draw2d(poly,w=1500,h=1100,x=x,y=y)
        with S.group(mask=M['tex']): S.shader(RED,dict(g=F['tex']))
    else: S.draw2d(lambda c:poly(c,skia.Color(26,8,10)),w=1500,h=1100,x=x,y=y,res=1)
    jaw=lambda n,j:S.sprite(C10+f'hell_{n}.png',x,y,scale=s,rot=r+j,anchor=(HI[0]/1340,HI[1]/1240),edge=0,crop=(0,0,1. if a>-20 else .845,1))          # shut: without the stiff strip of neck behind the hinge, the body goes on in its place
    jaw('up',a)
    if op: devil(S,*at((900,985)),400*s,p,.4,-6.); devil(S,*at((640,1018)),610*s,p,.5*math.sin(p*6),4*math.sin(p*7))
    jaw('low',b)
    cheek(S,v,x,y,s,r)
def cheek(S,v,x,y,s,r):
    """the round cheek over the hinge: where head, jaw and neck meet there is no straight cut any more"""
    sh=v[4]<-20; k=np.linspace(0,1,9); a=np.linspace(0,TAU_,37); rx,ry=(330.,450.) if sh else (205.,500.); cx,cy=(225.,30.) if sh else (215.,-20.); wob=1+.05*np.sin(a*5+1)+.03*np.sin(a*11); q=np.stack([cx+rx*np.cos(a)[:,None]*k*wob[:,None],cy+ry*np.sin(a)[:,None]*k*wob[:,None]],-1); g=_turn(q,r)*s+np.array([x,y]); uv=np.stack([.30+.20*np.cos(a)[:,None]*k,.5+.42*np.sin(a)[:,None]*k],-1); lt=1.06-.62*(k[None]**3)+.16*np.cos(a+2.4)[:,None]*k; S.mesh(A+'hide.png',g,uv=uv,shade=np.clip(lt*1.18,.3,1.35),tint=(1.0,1.06,1.10))
TAU_=2*math.pi
def devil(S,x,y,h,p,st=0.,lean=0.):
    k=h/730.; hip=(492.,440.); X,Y=x,y-300*k; f=lambda n,a,dx=0,dy=0,**q:S.sprite(C10+f'hell_devil_{n}.png',X+dx*k,Y+dy*k,scale=k,rot=a,anchor=(hip[0]/660,hip[1]/770),edge=0,**q)
    f('leg',-54-24*st+lean*.3,22,6,bright=.72); f('leg',-18+24*st+lean*.3); f('body',lean+3*st)
def body(S,v,p,rim=None):
    """behind the head: a long body of the same hide, thinner and thinner. rim: only what still lies on the page to the right of this x"""
    x,y,s,r=v[:4]; n=44; u=np.linspace(0,1,n); L=2000.; shut=v[4]<-20; k0=np.clip(u/.13,0,1); k0=k0*k0*(3-2*k0); cx=(-150 if shut else 20)+L*u; cy=18+150*u*np.sin(u*6.2-p*7.)+120*u*u+(150*(1-k0) if shut else 0); c=np.stack([cx,cy],1); T=np.gradient(c,axis=0); T/=np.hypot(*T.T)[:,None]; N=np.stack([-T[:,1],T[:,0]],1); w=(630+2.5*min(20.,max(0.,-v[4]))-16*np.sin(np.clip(u*9,0,3.1416)))*(1-u)**.72+4; k=np.linspace(-1,1,11)
    if shut: w=w*(.46+.46*k0)          # with the jaws shut the neck comes narrow out of the back of the head and widens to the shoulders
    g=_turn(c[:,None]+N[:,None]*(w[:,None]*k[None])[...,None],r)*s+np.array([x,y]); uv=np.stack([np.repeat(u[:,None],11,1),np.repeat((k*.5+.5)[None],n,0)],-1); sh=np.repeat((.42+.62*(1-k**2)**.5-.10*k)[None],n,0)
    if rim is not None:
        m=np.where(g[:,5,0]>=rim)[0]
        if len(m)<2: return
        g,uv,sh=g[m[0]:],uv[m[0]:],sh[m[0]:].copy(); q=min(4,len(sh)); sh[:q]*=np.linspace(.35,1.,q)[:,None]          # it bends down into the dark
    S.mesh(A+'hide.png',g,uv=uv,shade=sh)
def hell(S,p,ins,t,T=None):
    v=row(p,HM)
    if not v or v[7]>=2 or (v[7]>=0)!=ins: return
    with S.group(keep=True) as g: beast(S,v,p,t)
    if not ins: g=shaped(S,g,k=.9,rad=90*v[2]/.5)
    flat(S,g,**(deep(v[7]) if ins else SH))
# ---------------------------------------------------------------- the Form: x, y of the heart, stage units per scan pixel, arms open 0..1, deep
F_=FORM
FO=[(F_,0,-700,.162,1.,-1),(F_+.125,0,-440,.162,1.,-1),(F_+.25,0,-230,.162,1.,-1),(F_+.375,0,-90,.162,1.,-1),(F_+.5,0,-50,.162,1.,-1)]+[(GO2+.125*i,*v) for i,v in enumerate([(0,-10,.130,1.,-1),(0,40,.088,1.,.2),(0,76,.046,1.,.6)])]+[(FORMG,0,130,0,0,2.)]
NODF=[(0,0.),(BOW2,.30),(BOW2+.125,.80),(BOW2+.25,1.06),(BOW2+.375,1.)]          # it bows its heads down to him, and stays bowed until it is home
SEATC=[(2,-150,20,300,-6),(1,150,24,320,5),(0,0,52,330,0)]          # the clouds he sits on (the scan ends there in a straight line)
def bent(S,F,x,y,k,n,fx):
    """the tower of heads bows like a neck: tier by tier, each a little more than the one below it. n 0..1"""
    Y=y-F.YH*k; M=np.eye(3); c=S.cam; hd=lambda d:dict(shadow=.45,shadow_off=(5,20),shadow_blur=12)
    def tier(r):
        if r<0:
            for j in sorted(range(13),key=lambda j:-abs(j-6)): F.part(f'c{j}',x,Y,k,**fx)
            return
        L,Rr,C=F.rows()[r]
        for side in(L,Rr): [F.part(m,x,Y,k,**fx) for m in reversed(side)]
        F.part(C,x,Y,k,**fx)
    for r,base in((3,2202),(2,1852),(1,1514),(0,1200),(-1,860)):
        a=math.radians(-4.6*n); px,py=x,Y+base*k; q,s=math.cos(a),math.sin(a); M=M@np.array([[q,-s,px-q*px+s*py-3*n],[s,q,py-s*px-q*py+3*n],[0,0,1.]])
        with S.group(keep=True) as g: tier(r)
        t=g['tex']; z=1920/c[3]/t.size[0]; S.sprite_m(t,M@np.array([[z,0,c[0]-960/c[3]],[0,-z,c[1]+z*t.size[1]/2],[0,0,1.]]),**hd(r))
def form(S,p,ins):
    v=row(p,FO)
    if p>=CLOSE1 or not v or v[4]>=2 or (v[4]>=0)!=ins: return
    x,y,k,o,d=v; F=S.form; fx=deep(d) if d>=0 else {}
    with S.group(keep=True) as g:
        if o>0: F.wheel(x,y,k,o*1.2,0.,.08,.55,{**dict(bright=1.12,sat=1.15),**fx},dict(bright=1.02*fx.get('bright',1.)))
        F.body(x,y,k,**fx); F.part('breast',x,y-F.YH*k,k,**fx); n=pick(p,NODF); q_=k/.162
        F.part('hair',x,y-F.YH*k,k,**fx)
        bent(S,F,x,y,k,n,fx); bank(S,SEATC,x,y+318*k/.162,k/.162,**({**fx,'tint':tuple(a*b for a,b in zip(fx['tint'],(1.1,1.02,.92)))} if fx else {}))
    if d<0: g=shaped(S,g,k=.62,rad=26*k/.162,e0=(x,y+420*k,1190*k,1700*k),e1=(x-60*k*n,y-1645*k,1330*k,1150*k),hatch=.35)
    flat(S,g,**(SH if d<0 else {}))
# ---------------------------------------------------------------- the Reader (scene 33) in the place of the giant: the hand it has learned, right from the first, five fingers, palm up. There it copied his fist; here he lays his palm on it, and it keeps the print; it comes apart into leaves, the front one shows his open hand and tips once; the row runs home. It is no puppet: 24 pictures a second, no jitter
RD='assets/cut/s18/reader/'; WH=700.; TOUCH=(-392.,198.); XH=TOUCH[0]-.080*WH; YH=TOUCH[1]-.030*WH          # width and middle of the picture of the hand (bake_reader.py): its fingers lie under his palm
PRINT="""
.......##......
....##.##......
....##.##.##...
....##.##.##...
....##.##.##...
.##.##.##.##...
.##.##.##.##...
.##.##.##.##...
.##.##.##.##.##
.##.##.##.##.##
.##########..##
.##########.###
.#############.
.#############.
.############..
..##########...
...########....
...#######.....
...#######.....
...#######.....""".split()          # the picture of holes of scenes/s33/atlas.py
CELLS=np.array([((9.5-j)/10.,(i-7.)/7.5) for j,r in enumerate(PRINT) for i,c in enumerate(r) if c=='#'])
def reader(S,t):
    if not CLOSE1<=t<HANDG+.2: return
    f=round((t-LEAF)*24); tail(S,t)
    if t<LEAF+.625:
        u=clamp((t-CLOSE1+.10)/.46); u=1-(1-u)**3; k=lerp(.42,1.,u); x,y=lerp(60.,XH,u),lerp(96.,YH,u); dip=5*smooth(clamp((t-TIP+.03)/.09))*(1-smooth(clamp((t-LIFTP)/.2)))
        S.sprite(RD+f'hand{min(14,max(0,f)):02d}.png',x,y+dip,w=WH*k,shadow=.42,shadow_off=(14,30),shadow_blur=20)
        # rows of small lights run over his palm while it lies there; when he takes it away they stay: his open hand
        a=np.array([[.135,.034],[-.020,.056]])*WH; P=np.array([x+.080*WH,y+dip+.030*WH])+CELLS@a; lie=clamp((t-TIP)/.45)
        if TIP<=t<LEAF+.21: g=np.exp(-((CELLS[:,0]-1.15+2.5*lie)/.24)**2)*.9 if t<LIFTP else np.clip((t-LIFTP)*6-(1-CELLS[:,0])*.35,0,1)*(1-clamp((t-LEAF-.06)/.15)); q=np.stack([np.full(len(P),1.7),np.full(len(P),1.18),np.full(len(P),.46),g],1); S.points(P,np.tile([8.6,6.6],(len(P),1)),q,blend='add')
# HOLDL (timing.py): so long the front leaf stands and shows his hand before it nods
def tail(S,t):
    """the hand does not end in the air: its arm is a row of leaves that runs down into the dark. When it opens, the same row rises"""
    if t>=LEAF+.29: return
    u=clamp((t-CLOSE1+.10)/.46); u=1-(1-u)**3; q=smooth(clamp((t-LEAF)/.29)); S.sprite(RD+'tail.png',-272.+lerp(-116.,0.,q),8.+lerp(188.,0.,q),w=1920/1.35,opacity=u,shadow=.3,shadow_off=(8,16),shadow_blur=12)
def readerleaves(S,t):
    u=t-LEAF; w=u-.33-HOLDL; f=round((u if u<.33 else .33 if w<0 else .33+min(w,.5)*.55+max(0.,w-.5)*.75)*24)          # it nods at half the speed of the pictures, then the row runs home
    if 0<=f<=28: S.sprite(RD+f'leaf{f:02d}.png',-272.,8.,w=1920/1.35,shadow=.40,shadow_off=(14,26),shadow_blur=18)
    if .04<=u<.33+HOLDL+.1:          # the lights of his palm fly over from the learned hand into the front leaf and stay there: it is the print of HIS hand
        a=np.array([[.135,.034],[-.020,.056]])*WH; A_=np.array([XH+.080*WH,YH+.030*WH])+CELLS@a; ji=CELLS*[10.,7.5]; j=9.5-ji[:,0]; i=ji[:,1]+7.; B_2=np.stack([-272.+(517.+6.*i-.95*j-640.)*1.111,8.+(374.2+.5*i+6.6*j-360.)*1.111],1); v=np.clip((u-.04-.10*(1-CELLS[:,0])*.5)/.30,0,1); v=(v*v*(3-2*v))[:,None]; P=A_+(B_2-A_)*v+np.stack([0*v[:,0],-60*(v*(1-v))[:,0]*4*.4],1); g=np.full(len(P),(.85+.35*math.sin(clamp((u-.34)/.4)*math.pi))*(1-clamp((u-.33-HOLDL)/.1)))
        S.points(P,np.tile([7.4,6.4],(len(P),1)),np.stack([np.full(len(P),1.7),np.full(len(P),1.16),np.full(len(P),.44),g],1),blend='add')
# ---------------------------------------------------------------- the white Geometer with the Compass, last
G_=GEO; IMGW,IMGH=Image.open(A+'geometer.png').size; EYE=(830.,478.)          # the middle of its one eye in the picture
GE=[(G_,-10,-760,900,-1),(G_+.125,-10,-480,900,-1),(G_+.25,-10,-270,900,-1),(G_+.375,-10,-130,900,-1),(G_+.5,-10,-90,900,-1)]+[(SHUTEYE+.25+.125*i,*v) for i,v in enumerate([(-6,-54,740,-1),(0,0,540,-1),(0,44,340,.25),(0,74,180,.6)])]+[(GEOG,0,0,0,2.)]
def eye(S,x,y,w,p,fx):
    """its one eye: it looks at him (left and down), then the lid comes down"""
    import skia
    k=w/IMGW; X,Y=x+(EYE[0]-IMGW/2)*k,y+(EYE[1]-IMGH/2)*k; q=[(0,0,0.),(-18,10,0.),(-34,18,0.),(-34,18,.55),(-34,18,1.)]; a,b,l=q[0] if p<GEO+.5 else q[1] if p<GEO+.625 else q[2] if p<SHUTEYE else q[3] if p<SHUTEYE+.125 else q[4]
    if (a,b,l)==(0,0,0.): return
    def f(c):
        P=lambda col,**z:skia.Paint(AntiAlias=True,Color=col,**z); W=skia.Color(232,234,238); R=78.
        c.save(); c.scale(k,k); c.drawCircle(0,0,R,P(W)); ln=P(skia.Color(120,124,132),Style=skia.Paint.kStroke_Style,StrokeWidth=2.)
        c.save(); clip=skia.Path(); clip.addCircle(0,0,R); c.clipPath(clip,True)
        for i in range(9): c.drawCircle(a*.9,b*.9,46+i*8,ln)
        c.drawCircle(a,b,40,P(skia.Color(22,24,30))); c.drawCircle(a-13,b-14,8,P(W))
        if l:
            yb=-R+2*R*(.5+.32*l) if l<1 else 26.; lid=skia.Path(); lid.moveTo(-R-4,-R-4); lid.lineTo(R+4,-R-4); lid.lineTo(R+4,-6); lid.quadTo(0,2*yb+6,-R-4,-6); lid.close(); c.drawPath(lid,P(skia.Color(214,217,222))); c.save(); c.clipPath(lid,True)
            for i in range(9): z=skia.Path(); z.moveTo(-R-4,-90+i*11); z.quadTo(0,2*yb-168+i*22,R+4,-90+i*11); c.drawPath(z,ln)
            c.restore(); z=skia.Path(); z.moveTo(-R-4,-6); z.quadTo(0,2*yb+6,R+4,-6); c.drawPath(z,P(skia.Color(20,22,28),Style=skia.Paint.kStroke_Style,StrokeWidth=9.))
            if l==1: [c.drawLine(u,g,u*1.16,g+20,P(skia.Color(20,22,28),Style=skia.Paint.kStroke_Style,StrokeWidth=6.)) for u,g in((-48,16),(-24,24),(0,27),(24,24),(48,16))]
        c.restore(); c.drawCircle(0,0,R,P(skia.Color(70,74,82),Style=skia.Paint.kStroke_Style,StrokeWidth=2.)); c.restore()
    S.draw2d(f,w=200*k,h=200*k,x=X,y=Y,res=2,**{a_:b_ for a_,b_ in fx.items() if a_ in('tint','bright')})
def geometer(S,p,ins):
    v=row(p,GE)
    if not v or v[3]>=2 or (v[3]>=0)!=ins: return
    x,y,w,d=v; fx=deep(d*.7) if d>=0 else SH; S.sprite(A+'geometer.png',x,y,w=w,**fx); eye(S,x,y,w,p,fx); q=w/1060.; S.comp18.draw(x-106*q,y+392*q,330*q,t=p,pose=dict(root=0,legB=-14),jitter=0,**{**fx,'tint':tuple(a*b for a,b in zip(fx.get('tint',(1,1,1)),(1.2,1.08,.9)))})          # the gold Compass between its two hands
def draw(S,t,p,ins,T=None):
    if p<HELL or p>=max(ANGEL,GEOG): return
    JK.queue(S,t,p,ins) if ins else None; hell(S,p,ins,t); JK.queue(S,t,p,ins) if not ins else None; form(S,p,ins)
    if not ins: readerleaves(S,t)
    geometer(S,p,ins)
# ---------------------------------------------------------------- the wind dies: the last leaves of the old border come loose and sink to the ground. Nothing flies into the hole
R_=np.random.RandomState(8); LV=[(.125+.05*i,x,y,R_.uniform(74,112),int(R_.randint(0,5)),bool(R_.rand()<.5),R_.uniform(-1,1)) for i,(x,y) in enumerate(((-820,-330),(560,-360),(-420,-420),(760,-250),(-700,-120),(480,-120),(-930,60),(660,40),(-500,-300),(880,-60),(410,180)))]
IVY=('ivy_gold','ivy_red','ivy_blue','ivy_gold','ivy_red')
def wind(S,t,p):
    if p>2.5: return
    rows=[]
    for i,(t0,x,y,L,k,fl,sw) in enumerate(LV):
        u=p-t0
        if u<0: continue
        N=KP.names(IVY[k]); g=536+18*(i%3); v=y+60*u+330*u*u; d=v>=g; v=min(v,g); w=1-smooth(clamp((p-1.75)/.5)); rows.append((N[i%len(N)],x+34*math.sin(u*5+i)*(not d)+(34*math.sin(i*2.) if d else 0),v,(90+30*math.sin(p*7+i)*(1.-.0) if not d else 170+20*math.sin(i*3)),L,fl,1.*w))
    if rows: KP.leaves(S,[r for r in rows if r[-1]>.02],shadow=.35,off=(8,12),glint=.4)
# ---------------------------------------------------------------- the little angel
PALM=(-476.,150.)          # where the two hands meet: over the bright skin, clear of the hole and of the hare
AN=[(ANGEL,190,-200,10),(ANGEL+.125,40,-140,9),(ANGEL+.25,-110,-90,8),(ANGEL+.375,-230,-50,6),(ANGEL+.5,-300,-28,3),(ANGEL+.625,-326,-22,0)]
AWAY=[(PASS,-350,-26,-3,0),(PASS+.125,-395,-30,-4,0),(PASS+.25,-460,-30,-4,0),(PASS+.375,-540,-24,-3,0),(PASS+.5,-630,-12,-2,0),(PASS+.625,-715,6,3,1),(PASS+.75,-800,26,3,1),(PASS+.875,-880,46,1,1)]          # she lets go and goes behind him; there she turns to where he looks
def turned(S,x,fn):
    """fn(x) drawn in a mirror that stands at x: she can look to the right, too"""
    c=S.cam; o=list(c); S.camera(x,c[1],0,c[3])          # the camera stands before her while she is drawn: otherwise the edge of the picture cuts her in half and the cut is mirrored into the frame
    with S.group(keep=True) as g: fn(x)
    S.camera(o[0],o[1],0,o[3]); t=g['tex']; s=1920/o[3]/t.size[0]; S.sprite_m(t,np.array([[-s,0,x+960/o[3]],[0,-s,o[1]+s*t.size[1]/2],[0,0,1.]]))
def angel(S,t,p,front):
    """she stops before him and holds out her hand once more; he takes it, and they hold on; then she goes behind him: she stays. front: before him (her hand lies in his), else behind his back"""
    if front!=(p<PASS): return
    if p>=PASS:
        x,y,r,f=row(p,AWAY); fl=math.sin(p*9); fn=lambda X:S.an.draw(X,y,440.,r if not f else -r,look=0,hl=(X-70,y+130),hr=(X+50,y+140),head=0,wing=10*fl*(p<PASS+.6),skirt=8 if p<PASS+.6 else 0,shadow=.3)
        return turned(S,x,fn) if f else fn(x)
    x,y,r=row(p,AN); off=p>=ANGEL+.75; fl=math.sin(p*7)*(1-.8*ramp(p,ANGEL+.5,ANGEL+1.)); hit=p>=TAKE; tg=(PALM[0]+24,PALM[1]-10) if hit else (PALM[0]+34,PALM[1]-22) if off else (x-86,y+130)
    S.an.draw(x,y,520.,r,look=0,hl=tg,hr=(x+58,y+190),head=(-7 if off else 3),wing=9*fl,skirt=2*math.sin(p*3)*(not hit),hands=(('hand_offer_1' if p<TAKE+.125 else 'hand_offer_2') if hit else 'hand_offer' if off else 'hand_a','hand_a'),hrot=(-6 if off else 0,0),hs=(1.0,.86),shadow=.34,wspread=(26 if off else 0))          # her wings are folded back: nothing crosses the two hands
