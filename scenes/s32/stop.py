"""s32, 7a and 7b: everything stops, one star falls; near: they grin, then all at once look up and are afraid; the chain folds itself up (clap, clap, clap: the page, the great garland, the five who carry him), the last one hides behind him.
The page, the garlands and the first picture are scenes/s31/lastpage.py (LP)."""
import os,sys,math
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','s31'))
from kit import *
from kit.flow import *
from kit import flow as FL, gags, chaosfool as CF, paperdevil as PD, tear as TR
import lastpage as LP
import numpy as np, skia
F0=float(__import__('re').search(r'(?m)^DUR=([\d.]+)',open('scenes/s31/scene.py',encoding='utf8').read())[1])
NEAR,FEAR,FOLD=1.375,2.125,2.875          # the near view | they are afraid | the page again
CLAP=(3.625,4.25,4.75); LAND=4.875       # the three claps | he is down
SEE,HIDE=5.0,5.5                        # the last one sees it | is behind him
AD='assets/cut/s32/form/'
def setup(S):
    LP.setup(S); gags.setup(S,'goose nest broom door queue'); S.tex('assets/plates/s12/sun1.png'); S.tex('assets/cut/s10/star05.png')
    # two more faces for the paper devils, in this scene only: 'awe' = the frightened one with its eyes up, 'leer' = the grin that looks up at him
    if 'awe' not in PD.FACES:
        from PIL import Image
        V=PD._load(S); prem=lambda a:np.concatenate([(a[...,:3].astype(np.uint16)*a[...,3:]//255).astype(np.uint8),a[...,3:]],-1); L=[prem(np.asarray(Image.open(p).convert('RGBA'))) for p in[PD.D+f'face_{n}.png' for n in PD.FACES]+[AD+'face_awe.png',AD+'face_leer.png']]
        t=S._gl.texture_array((L[0].shape[1],L[0].shape[0],len(L)),4,np.ascontiguousarray(np.stack(L)).tobytes()); t.build_mipmaps(); t.anisotropy=8.; t.repeat_x=t.repeat_y=False; V.face=t; PD.FACES=(*PD.FACES,'awe','leer')
    y,x=np.mgrid[0:32,0:44]; m=((np.abs(x-21.5)*(1+.012*(y-16))<19)&(np.abs(y-15.5+.10*(x-22))<12)); S.scrap=S.tex(np.dstack([np.full((32,44,3),255,np.uint8),(m*255).astype(np.uint8)]),key='s32scrap')
def flame(t):
    """the clock of the flames: they burn down to a stop with everything else, and go on when the fear comes"""
    a=min(t,.6); v=a-a*a/1.2; u=t-FEAR; return F0+v+(0. if u<=0 else u*u if u<.5 else u-.25)
def hush(S,k):
    """all but him and the hole goes dark: nobody moves any more"""
    if k>0: S.shader('uniform float k; vec4 image(vec2 p){ float d=length((p-vec2(.02,.10))/vec2(1.02,.80)); float a=k*smoothstep(.55,1.45,d); return vec4(mix(vec3(1.),vec3(.40,.38,.50),a),1.); }',dict(k=float(k)),blend='mul')
RAYS="""uniform sampler2D sun; uniform float k,asp,sp; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.,-p.y*540.+700.); float d=length(q); vec2 u=vec2(q.x/3500.+.5,q.y/(3500./asp)+.5); vec4 c=texture(sun,u);
 float a=atan(q.x,q.y); float w=smoothstep(.48,.74,vnoise(vec2(a*5.5+7.,1.5)))*.95+.05; float f=1.-smoothstep(420.,1750.,d); return vec4(max(c.rgb,0.)*min(c.a,1.)*w*f*k,1.); }"""
def gold(S,k,warm=1.):
    """the light of the one who comes: his painted rays, from above, a few strong ones, weaker and weaker outwards. BEHIND him and the paper devils, never across them. warm: the glow on the upper edge"""
    if k<=0: return
    im=S.tex('assets/plates/s12/sun1.png'); S.shader(RAYS,dict(sun=im,k=float(1.1*k),asp=im.size[0]/im.size[1]),blend='add')
    if warm: glow(S,k*warm)
def glow(S,k): S.shader('uniform float k; vec4 image(vec2 p){ float d=length((p-vec2(0.,1.45))*vec2(.50,.92)); return vec4(vec3(1.25,.74,.22)*exp(-d*d*1.0)*k,1.); }',dict(k=float(.42*k)),blend='add')
def scraps(S,x,y,u,n,w,seed,sz=26,up=900):
    """snippets that fly from a clap"""
    if u<0 or u>1.1: return
    r=np.random.default_rng(seed); vx=r.uniform(-1,1,n)*w; vy=-r.uniform(.25,1.,n)*up; X=x+vx*u*1.3; Y=y+vy*u+1500*u*u; q=r.uniform(-900,900,n)*u+r.uniform(0,360,n); f=np.abs(np.cos(r.uniform(0,6,n)+u*r.uniform(8,18,n)))*.8+.2; s=sz*r.uniform(.6,1.4,n); col=np.where((r.random(n)<.6)[:,None],np.array([[.52,.62,.26,1.]]),np.array([[.93,.85,.68,1.]]))*np.array([[1,1,1,1-smooth(prog(u,.8,1.1))]])
    S.points(np.stack([X+4,Y+7],1),np.stack([s,s*f*.72],1),(.04,.02,.03,.45*(1-smooth(prog(u,.6,1.)))),rot=q,img=S.scrap); S.points(np.stack([X,Y],1),np.stack([s,s*f*.72],1),col,rot=q,img=S.scrap)
# ------------------------------------------------ 7a, the whole page
BX,BY,BH=858.,330.,430.; SX,SY=BX-.62*BH,BY-.06*BH; HIT,SWEEP=.42,.5
def small7a(S,t,p):
    """the only things that still move: ONE star falls, large, slowly, across the dark page past him; the one with the broom looks at it and sweeps it under the page (chaos_plan K3). Screen places"""
    S.camera(0,0,0,1); im='assets/cut/s10/star05.png'; d=.34*BH
    if t>0: gags.broom(S,lerp(1330,BX,smooth(prog(p,0.,.25))),BY,BH,t,pick(p,[(0,'wait'),(.25,'look'),(SWEEP,'under')]),u=clamp((p-SWEEP)/.375*.98) if p>=SWEEP else None,flip=True,bright=lerp(.55,1.15,smooth(prog(t,.05,.4))))
    if t<=0: return          # the first picture is exactly the last one of s31
    if t<HIT:
        at=lambda u:(lerp(-330,SX,u),lerp(-790,SY,max(0,u)**1.3)); u=lerp(.16,1.,prog(t,.0,HIT)); S.points([at(max(0,u-.016*i)) for i in range(1,30)],np.array([96-3.1*i for i in range(1,30)]),(1.5,.95,.32,.46),blend='add'); S.points([at(u)],np.array([430.]),(1.1,.65,.2,.5),blend='add'); S.sprite(im,*at(u),w=d*1.35,rot=300*u,bright=1.35,emit=.5)
    elif p<SWEEP: k=prog(t,HIT,SWEEP); S.points([(SX,SY)],np.array([lerp(620.,300.,k)]),(1.1,.65,.2,.6),blend='add'); S.sprite(im,SX,SY,w=d*1.15,rot=300+pick(p-HIT,[(0,0),(.125,14)]),bright=1.25,emit=.3,shadow=.5)
    elif (w:=clamp((p-SWEEP)/.375*.98))<.62: S.sprite(im,lerp(SX+.10*BH,SX-.40*BH,smooth(clamp((w-.2)/.4))),SY,w=d*1.1,rot=305+90*w,bright=1.2,emit=.15,shadow=.5)
def still(S,t):
    LP.last(S,flame(t)); S.camera(0,0,0,1); hush(S,1.12*smooth(prog(t,.02,.30))); small7a(S,t,step(t))
# ------------------------------------------------ 7a, near
def shears(h,op,dr):
    """hold= for CF.fool: the open Compass in his front fist, for the height h"""
    return lambda f:CF._shears(S_[0],(f['L'][0]-.012*h,f['L'][1]-.030*h),dr,op,215*h/372.)
S_=[None]
def who(w,a,b): return lambda i:b if i==w else a
def faces(S,t):
    """the same place, nearer: he on their heads, they all round him. All look up at him and grin; then all at once their eyes go up past him, into a light that was not there. Nothing else moves"""
    S_[0]=S; p=step(t); fear=p>=FEAR; j=pick(p-FEAR,[(-9,0.),(0,1.),(.125,1.35),(.25,.9)]); tr=(2.2 if int(p*8)%2 else -2.2)*(p>=FEAR+.375); z=lerp(1.,1.05,prog(t,NEAR,FOLD)); S.camera(0,-20,0,z)
    f=(lambda w:'awe') if fear else (lambda w:who(w,'leer','wrong')); g_=smooth(prog(t,FEAR-.06,FEAR+.5))
    S.sprite(S.lp_page,0,80,w=3300*1.5,tint=(.6,.5,.45),sat=.7); T=TR.tear(S,0,-150,560,flame(t),grow=.8,reach=2.4,ring=0.,arc=0.,amb=(.7,.55,.48),white=.05)
    hush(S,.55*(1-.4*g_)); gold(S,g_,0)
    def row(y,h,n,br,hz,w): LP.solid(S,lambda **l:PD.row(S,tr*h/800,y+.05*h*j,h,n,LP.END,**{**dict(act='stop',face=f(w),fold=15,tint=LP.GREEN,bright=br,flat=hz,flatcol=(.30,.20,.34),shadow=.7,shadow_off=(10,14)),**l}),3.+4.*h/800)
    with S.group(keep=True) as g: row(150,330,14,.74,.34,None); row(520,600,9,.92,.10,None)
    TR.lit(S,g,T,k=.8,amb=(1.06,1.03,1.02),rim=5.,dark=.10); glow(S,g_)
    with S.group(keep=True) as g:
        row(955,800,7,1.10,0.,1); hop=.05*800*j
        CF.fool(S,0,262+hop,640,LP.END+(p-NEAR)*.001,'WRAPPED','shock',look='down' if p<FEAR+.25 else 'up',q={**LP.HELD,'head':-2 if p<FEAR+.25 else 14,'hL':(-104,-326)},hold=shears(640,52,-58),shake=0,wind=.1,rot=0)
    TR.lit(S,g,T,k=.8,amb=tuple(lerp(a,b,g_) for a,b in zip((1.10,1.05,1.03),(1.30,1.12,.86))),rim=5.,dark=.08); LP.post(S)
# ------------------------------------------------ 7b
def flee(S,b):
    def fn(T):
        L=LP.hell(); FL.rings(S,b,S.lpS,LP.HX,LP.HY,rate=70,life=2.0,h=(14,70),spread=(1.1,2.6),black=(0,1),light=L,seed=9,keep=(LP.TX_,150,330),shadow=.3,stop=LP.END)
        for i,A in enumerate(LP.ARMS): FL.stream(S,b,S.lpC[i],A,rate=4.2,speed=2.3,air=True,light=L,seed=i+3,part=[(LP.TX_,200,430)],shadow=.6,edge=.2,stop=LP.END)
    return fn
SHUT=(13.,42.,65.,81.)          # the folds go shut like a fan, pose by pose; then CLAP
def ph(p,c):
    """how far the chain of clap c has folded: 0 open, 1 2 3 closing, 4 gone"""
    return int(max(0,min(4,round((p-CLAP[c])*8)+4)))
def cam7b(t): 
    q=keys(t,[(CLAP[0],(30.,300.,math.log(.615))),(CLAP[1]+.12,(30.,300.,math.log(.635))),(CLAP[2]-.15,(30.,130.,math.log(.83))),(LAND,(30.,140.,math.log(.84))),(LAND+.5,(20.,255.,math.log(.99))),(6.4,(20.,255.,math.log(1.02)))]); return (q[0],q[1],math.exp(q[2]),0.)
def quiet(S,t):
    """the flames right beside him a little darker and calmer, so that he is the brightest thing before them; the white heart behind him stays"""
    c=S.cam; z=c[3]; S.shader('uniform vec3 c; uniform float k; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.,-p.y*540.)-c.xy; float d=length(q*vec2(1.,.85))/c.z; float a=k*smoothstep(.55,.95,d)*(1.-smoothstep(1.5,2.6,d)); return vec4(mix(vec3(1.),vec3(.50,.46,.62),a),1.); }',dict(c=(float((LP.HX-c[0])*z),float((LP.HY-40-c[1])*z),float(300*z)),k=.85),blend='mul')
def king(S,t,p):
    """on their heads, the open Compass in his fist, until the last clap; then he drops, lands on spread legs, and looks up"""
    x,h=LP.TX_,LP.FH; top=LP.FY-LP.LH*.865; k=ph(p,2); H_=LP.HELD; q,y,ro,op,dr={**H_,'head':12},top,0.,52,-30
    if p<CLAP[2]:          # he hears it below him: looks down at one side, at the other, and at every clap the floor of heads jerks under him
        a=min(int((p-FOLD)*8+.01),14); lk='up' if a<8 else 'down'          # until the garland begins to fold he goes on looking up into the rays, as in the near view
        ro=(0,6,-8,9,0)[k] or (0,0,0,-3,-5,-5,7,3,2,5,5,-8,-4,-4,0)[a]; y=top+(0,2,4,10,0)[k]
        if a>=8: q={**H_,'head':-9,'hL':(-124,-292),'hR':(92,-352),'lean':12,'tL':0}
        if a in(6,11): q={**q,'hL':(-128,-300),'hR':(122,-196),'hy':30,'ls':.88,'fL':(-84,0),'fR':(78,-4)}; y+=6; op=34
    elif p<LAND: q={**H_,'fL':(-80,-20),'fR':(76,-26),'hL':(-104,-338),'hR':(104,-340),'ls':.9,'fw':.34,'head':-6}; y=lerp(top,LP.FY,.45); ro=-5
    elif p<LAND+.125: q={**H_,'fL':(-92,0),'fR':(88,0),'hy':56,'ls':.78,'fw':.36,'hL':(-116,-296),'hR':(112,-176),'lean':5,'head':-8,'tL':0}; y=LP.FY; op=40; dr=-34
    elif p<LAND+.25: q={**H_,'fL':(-70,0),'fR':(66,0),'hy':34,'ls':.88,'fw':.22,'hL':(-106,-262),'hR':(100,-176),'lean':5,'head':4,'tL':0}; y=LP.FY; op=30; dr=-26
    else: q={**H_,'fL':(-52,0),'fR':(50,2),'hy':14,'ls':.97,'fw':.12,'hL':(-98,-238),'hR':(78,-186),'lean':7,'head':17,'tL':0,'zR':2.2}; y=LP.FY; op=24; dr=-20
    CF.fool(S,x,y,h,LP.END,'WRAPPED','shock',look=lk if p<CLAP[2] else 'up' if p>=LAND+.25 else 'down',q=q,hold=shears(h,op,dr),shake=0,wind=.7 if CLAP[2]<=p<LAND+.25 else .2,rot=ro)
def folds(S,t):
    S_[0]=S; p=step(t); k0,k1,k2=ph(p,0),ph(p,1),ph(p,2); b=LP.END+max(0.,p-FOLD-.25)*1.5; g_=.85+.35*smooth(prog(t,FOLD,X_)); fl_=flee(S,b); alone=p>=CLAP[2]-1e-6
    pd=dict(act='stop',face='awe',side='both',anchor=1/3)
    def fl(T): c0=list(S.cam); fl_(T); hush(S,1.); quiet(S,t); gold(S,g_,0); S.cam=c0          # the page and those who run go dark, the rays come; the paper devils in front of it stay bright
    def page(L):
        if k0<4:
            LP.solid(S,lambda **l:PD.chain(S,LP.F_,LP.NF,LP.HF,LP.END,up='path',**{**dict(fold=SHUT[k0],shadow=.75,shadow_off=(12,17),bright=1.02,tint=LP.GREEN),**l},**pd),5.); LP.solid(S,lambda **l:PD.chain(S,LP.B_,LP.NB,LP.HB,LP.END,up='path',**{**dict(fold=SHUT[k0],shadow=.75,shadow_off=(16,24),bright=1.12,tint=LP.GREEN),**l},**pd),6.)
    T=LP.scene(S,flame(t),LP.END,act='stop',face='awe',cam=cam7b(t),crowd=0,near=0,border=0,frame=0,tower_=0,lift=0,fool=False,jokes=False,run=False,behind=fl,extra=page,dim=.80,white=.02); c0=list(S.cam); glow(S,.8*g_); S.cam=c0
    gags.door(S,800,880,185,t,'down',u=clamp((p-CLAP[0])/1.6),flip=True); gags.queue(S,[(-420,868),(-880,850)],84,t,'turn',n=8,u=clamp((p-CLAP[0])/1.4))
    if p>=CLAP[0]+.125: gags.goose(S,lerp(900,500,prog(p,CLAP[0]+.125,5.9)),1010 if p<4.6 else 1010-170*prog(t,4.6,5.),190,t,'walk',flip=True)          # K1: she alone goes on her way
    if p>=CLAP[1]: gags.nest(S,-800,556,120,t,'crack',u=clamp((p-CLAP[1])/1.0))          # K2: on the ledge of the picture an egg cracks
    with S.group(keep=True) as g:
        x0,H=LP.TX_,LP.LH
        if not alone:
            for i in(0,4,1,3,2): LP.solid(S,lambda **l:PD.devil(S,x0+(i-2)*128*(1,.72,.42,.16)[k2],LP.FY+6+(4 if i%2 else 14),H,LP.END,**{**dict(act='lift',face='awe',fold=(16,46,66,78)[k2],shadow=.6,tint=LP.GREEN,bright=1.05),**l}),4.5)
        else:          # one is left: the smile hangs down. Then he too looks up, runs, and is behind him
            u=p-CLAP[2]; i=int(u*8+.01); fr=p>=SEE; one=lambda **q:LP.solid(S,lambda **l:PD.devil(S,**{**dict(h=H*.98,t=t,shadow=.6,tint=LP.GREEN,bright=1.08),**q,**l}),4.)
            if p<HIDE: one(x=x0+(-150,-262,-270,-270,-190,-96)[min(i,5)],y=LP.FY+(-40,18,20,20,10,0)[min(i,5)],act='stop' if i<3 else 'cower' if i==3 else 'walk',face='awe' if fr else 'wrong',flip=i>=4,fold=(44,18,16,20,16,16)[min(i,5)],rot=(-14,-5,0,-6,10,10)[min(i,5)])
            else: one(x=x0+118+(3 if int(p*8)%2 else -3),y=LP.FY+2,act='cower',face='awe',rot=13,fold=18)
        king(S,t,p)
    TR.lit(S,g,T,k=.8,amb=(1.20,1.08,.94),rim=5.,dark=.10)
    if k1<4: LP.solid(S,lambda **l:PD.chain(S,LP.RING,LP.NT,LP.HR_,LP.END,side='both',anchor=.5,act='stop',face='awe' if k1 else (lambda i:'awe'),**{**dict(fold=SHUT[k1],shadow=.8,shadow_off=(14,20),bright=1.08,tint=LP.GREEN),**l}),7.)
    elif p<CLAP[1]+.5:          # the shut fan stands for a moment, tips over, is gone
        i=int((p-CLAP[1])*8+.01); LP.solid(S,lambda **l:PD.devil(S,x0+(0,0,70,230)[i],990+(0,0,30,170)[i],(560,540,540,540)[i],LP.END,**{**dict(act='stop',face='awe',fold=(66,76,78,80)[i],rot=(0,0,34,80)[i],shadow=.7,thick=3.,tint=LP.GREEN),**l}),7.)
    if k0<4: LP.solid(S,lambda **l:PD.chain(S,LP.NEAR,LP.NN,LP.HN,LP.END,side='both',anchor=.5,act='stop',face='awe',**{**dict(fold=SHUT[k0],shadow=.8,shadow_off=(16,24),bright=.92,tint=LP.GREEN),**l}),9.)
    scraps(S,x0,1250,p-CLAP[0],70,1700,3,40,1500); scraps(S,x0,860,p-CLAP[1],46,760,4,32,1000); scraps(S,x0,600,p-CLAP[2],34,560,5,24,760)
    e=[pick(p-c,[(-9,0),(0,1.),(.125,-.55),(.25,.25),(.375,0.)])*a for c,a in zip((*CLAP,LAND),(30.,22.,0.,17.))]; s=sum(e); S.shake=(s,s*.35)
X_=6.3
