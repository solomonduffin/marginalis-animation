"""s18 version 2: the wind, the great ones who go home into the violet light, the little angel who stays. Page units.
 draw(S,t,p,inside): inside=True is called behind the torn edge (kit/tear.py, between), False in front of the page. Every one comes, hangs over the tear for a good second, goes in and gets small."""
import math,sys
from kit import *
from kit.motion import clamp,smooth
import numpy as np
import kit.page as KP
from timing import *
sys.path.insert(0,'scenes/s12'); sys.path.insert(0,'scenes/s13')
A='assets/cut/s18/'; VIO=(.62,.44,1.05)
def setup(S):
    from form import Form
    from angels import Angels
    import importlib.util; sp=importlib.util.spec_from_file_location('dm18g','scenes/t_drolleries/moves.py'); S.dm=importlib.util.module_from_spec(sp); sp.loader.exec_module(S.dm)
    S.form=Form(S); S.an=Angels(S); S.hellp=np.load('assets/cut/s10/hell_paths.npy',allow_pickle=True).item(); [S.tex('assets/cut/s10/hell_'+n+'.png') for n in('up','low','devil_body','devil_leg')]; S.tex(A+'hide.png'); [S.tex(A+n+'.png') for n in('giant_hand0','giant_hand1','giant_hand2','pyr_a','pyr_c','pyr_d','pyr_f','geometer')]
def row(p,R):
    """the last row that has begun: R=[(time, values...)]; None before the first"""
    q=[r for r in R if p>=r[0]-1e-6]; return q[-1][1:] if q else None
def deep(k): return dict(tint=tuple(lerp(1.,v,k) for v in VIO),bright=1.-.25*k)          # the deeper, the more violet
def flat(S,g,**fx): c=S.cam; S.layer_sprite(g,c[0],c[1],w=1920/c[3],**fx)          # a kept group as one sheet of paper, with its shadow
SH=dict(shadow=.42,shadow_off=(26,44),shadow_blur=26)
# ---------------------------------------------------------------- the hellmouth of scene 10 (assets/cut/s10/hell_*.png), the first that came: a great head, its jaws, the fire, the black devil with his hook. Here one sees that it has a body
# rows: time, x and y of the hinge of the jaws, scale, turn of the whole, upper jaw, lower jaw, 1 = open with fire and devils, how deep (-1 = still on the page)
H_=HELL; C10='assets/cut/s10/'; HI=np.array([1100.,640.])
HM=[(H_,1300,60,.52,0,-10,5,1,-1),(H_+.125,1190,52,.52,0,-7,3,1,-1),(H_+.25,1080,60,.52,0,-10,5,1,-1),(H_+.375,985,52,.52,0,-7,3,1,-1),(H_+.5,915,60,.52,0,-5,2,1,-1),(H_+.625,880,60,.52,0,4,-3,1,-1),(H_+.75,884,60,.52,0,0,0,1,-1),(H_+1.375,915,64,.52,3,-9,5,1,-1),(H_+1.5,690,-20,.46,-9,3,-3,1,-1),(H_+1.625,318,34,.36,-6,-4,2,1,.12),(H_+1.75,278,52,.27,-4,-7,4,1,.35),(H_+1.875,212,68,.18,-2,-9,5,1,.6),(H_+2.,137,78,.10,0,-9,5,1,.85),(H_+2.125,0,0,0,0,0,0,0,2.)]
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
    jaw=lambda n,j:S.sprite(C10+f'hell_{n}.png',x,y,scale=s,rot=r+j,anchor=(HI[0]/1340,HI[1]/1240),edge=0)
    jaw('up',a)
    if op: devil(S,*at((900,985)),400*s,p,.4,-6.); devil(S,*at((640,1018)),610*s,p,.5*math.sin(p*6),4*math.sin(p*7))
    jaw('low',b)
def devil(S,x,y,h,p,st=0.,lean=0.):
    k=h/730.; hip=(492.,440.); X,Y=x,y-300*k; f=lambda n,a,dx=0,dy=0,**q:S.sprite(C10+f'hell_devil_{n}.png',X+dx*k,Y+dy*k,scale=k,rot=a,anchor=(hip[0]/660,hip[1]/770),edge=0,**q)
    f('leg',-54-24*st+lean*.3,22,6,bright=.72); f('leg',-18+24*st+lean*.3); f('body',lean+3*st)
def body(S,v,p,rim=None):
    """behind the head: a long body of the same hide, thinner and thinner. rim: only what still lies on the page to the right of this x"""
    x,y,s,r=v[:4]; n=44; u=np.linspace(0,1,n); L=2700.; cx=20+L*u; cy=18+150*u*np.sin(u*6.2-p*7.)+230*u*u; c=np.stack([cx,cy],1); T=np.gradient(c,axis=0); T/=np.hypot(*T.T)[:,None]; N=np.stack([-T[:,1],T[:,0]],1); w=(560-16*np.sin(np.clip(u*9,0,3.1416)))*(1-u)**.72+4; k=np.linspace(-1,1,11)
    g=_turn(c[:,None]+N[:,None]*(w[:,None]*k[None])[...,None],r)*s+np.array([x,y]); uv=np.stack([np.repeat(u[:,None],11,1),np.repeat((k*.5+.5)[None],n,0)],-1); sh=np.repeat((.42+.62*(1-k**2)**.5-.10*k)[None],n,0)
    if rim is not None:
        m=np.where(g[:,5,0]>=rim)[0]
        if len(m)<2: return
        g,uv,sh=g[m[0]:],uv[m[0]:],sh[m[0]:].copy(); q=min(4,len(sh)); sh[:q]*=np.linspace(.35,1.,q)[:,None]          # it bends down into the dark
    S.mesh(A+'hide.png',g,uv=uv,shade=sh)
def hell(S,p,ins,t):
    v=row(p,HM)
    if not v or v[7]>=2: return
    if (v[7]>=0)==ins:
        with S.group(keep=True) as g: beast(S,v,p,t)
        flat(S,g,**(deep(v[7]) if ins else SH))
    elif v[7]>=0:
        with S.group(keep=True) as g: body(S,v,p,300.)
        flat(S,g,**SH)          # the end of it still lies on the page and slips in over the edge
# ---------------------------------------------------------------- the Form: x, y of the heart, stage units per scan pixel, arms open 0..1, deep
F_=FORM
FO=[(F_,0,-760,.162,1.,-1),(F_+.125,0,-520,.162,1.,-1),(F_+.25,0,-320,.162,1.,-1),(F_+.375,0,-170,.162,1.,-1),(F_+.5,0,-80,.162,1.,-1),(F_+.625,0,-50,.162,1.,-1),(F_+1.125,0,-40,.162,.72,-1),(F_+1.25,0,-10,.146,.40,-1),(F_+1.375,0,40,.140,.12,-1),(F_+1.5,0,82,.128,0.,-1),(F_+1.625,0,88,.105,0.,.2),(F_+1.75,0,100,.070,0.,.55),(F_+1.875,0,120,.036,0.,.85),(F_+2.,0,130,0,0,2.)]
def form(S,p,ins):
    v=row(p,FO)
    if not v or v[4]>=2 or (v[4]>=0)!=ins: return
    x,y,k,o,d=v; F=S.form; fx=deep(d) if d>=0 else {}
    with S.group(keep=True) as g:
        if o>0: F.wheel(x,y,k,o*1.2,0.,.08,.55,dict(bright=1.12,sat=1.15,**fx),dict(bright=1.02))
        F.body(x,y,k,**fx); F.part('breast',x,y-F.YH*k,k,**fx); F.part('hair',x,y-F.YH*k,k,**fx); F.heads(x,y,k,lambda r:1.,fx)
    flat(S,g,**(SH if d<0 else {}))
# ---------------------------------------------------------------- the giant's hand (scene 14): x, y of its middle, width, turn, picture, deep
CL_=CLOSE1; W_=WIDE1
HA=[(CL_+.25+.125*i,lerp(-1500.,330.,i/14.),-292+6*math.sin(i*.45),760,-3,0,-1) for i in range(15)]+[(W_-.125,2000,0,10,0,0,-1),(W_,-60,-60,860,0,0,-1),(W_+.375,-30,-40,860,3,1,-1),(W_+.5,0,20,600,6,2,-1),(W_+.625,0,60,560,8,2,-1),(W_+.75,0,80,430,10,2,.2),(W_+.875,0,100,260,12,2,.55),(W_+1.,0,120,120,14,2,.85),(W_+1.125,0,0,0,0,0,2.)]
def hand(S,p,ins):
    v=row(p,HA)
    if not v or v[5]>=2 or (v[5]>=0)!=ins: return
    x,y,w,r,n,d=v; close=p<W_; fx=deep(d) if d>=0 else dict(shadow=.55,shadow_off=(40,250),shadow_blur=34) if close else SH
    S.sprite(A+f'giant_hand{n}.png',x,y,w=w,flip=True,rot=r,**fx)
# ---------------------------------------------------------------- the pyramids: in a row, one after the other, the point first
PY=[('pyr_c',0,430),('pyr_a',215,345),('pyr_f',400,285),('pyr_d',560,240)]
def pyramids(S,p,ins):
    if p<PYR-.01 or p>=PYRG+.2: return
    for j in range(3,-1,-1):
        n,dx,h=PY[j]; i=round((p-PYR)*8); f=round((p-(PYR+.5+.125*j))*8); X,Y=dx-120.,-250.+18*j
        if f<0: s=[620,330,120,20,0][min(i,4)]; x,y,k,d,r=X+s,Y-s*.45,1.,-1,-14*min(1,s/300.)
        else:
            z=[(.45,.93,-1),(.85,.70,-1),(1.,.45,.3),(1.,.22,.7),(1.,0.,2.)][min(f,4)]
            if z[2]>=2: continue
            u,k,d=z; x,y,r=lerp(X,0,u),lerp(Y,70,u),lerp(0,-6,u)
        if (d>=0)!=ins: continue
        S.sprite(A+n+'.png',x,y,h=h*k,rot=r,**(deep(d) if d>=0 else SH))
# ---------------------------------------------------------------- the white Geometer with the Compass, last
G_=GEO
GE=[(G_,0,-900,1120,-1),(G_+.125,0,-620,1120,-1),(G_+.25,0,-380,1120,-1),(G_+.375,0,-210,1120,-1),(G_+.5,0,-140,1120,-1),(G_+.625,0,-124,1120,-1),(G_+1.125,0,-100,1000,-1),(G_+1.25,0,10,740,-1),(G_+1.375,0,70,560,.12),(G_+1.5,0,90,390,.35),(G_+1.625,0,104,240,.6),(G_+1.75,0,120,110,.85),(G_+1.875,0,0,0,2.)]
def geometer(S,p,ins):
    v=row(p,GE)
    if not v or v[3]>=2 or (v[3]>=0)!=ins: return
    x,y,w,d=v; S.sprite(A+'geometer.png',x,y,w=w,**(deep(d*.7) if d>=0 else SH))
def draw(S,t,p,ins):
    if p<HELL or p>=ANGEL: return
    hell(S,p,ins,t); [f(S,p,ins) for f in(form,hand,pyramids,geometer)]
# ---------------------------------------------------------------- the wind: the last leaves of the old border fly into the tear
R_=np.random.RandomState(8); LV=[(R_.uniform(.25,2.25),R_.uniform(0,2*math.pi),R_.uniform(760,1300),R_.uniform(110,190),int(R_.randint(0,5)),bool(R_.rand()<.5),R_.uniform(-1,1)) for _ in range(46)]
IVY=('ivy_gold','ivy_red','ivy_blue','ivy_gold','ivy_red')
def wind(S,t,p):
    if p>3.75: return
    rows=[]
    for i,(t0,a,r0,L,k,fl,sw) in enumerate(LV):
        u=(p-t0)/1.25
        if not 0<=u<1: continue
        N=KP.names(IVY[k]); r=r0*(1-u*u)+30; b=a+sw*.9*u*u; k_=clamp(r/330.); rows.append((N[i%len(N)],r*math.cos(b),80+r*math.sin(b)*.9,math.degrees(b)+180+40*math.sin(p*9+i),L*(.25+.75*k_),fl,1. if r>90 else .5))
    if rows: KP.leaves(S,rows,shadow=.35,off=(10,16),glint=.4)
# ---------------------------------------------------------------- the little angel
PALM=(-440.,196.)
AN=[(ANGEL,210,-150,10),(ANGEL+.125,90,-90,9),(ANGEL+.25,-30,-40,8),(ANGEL+.375,-130,-10,6),(ANGEL+.5,-205,6,3),(ANGEL+.625,-250,14,0),(ANGEL+.75,-262,12,-3)]
def angel(S,t,p,back=False):
    """she stops before him and holds out her hand once more, the palm up; he takes it; she stays"""
    v=row(p,AN)
    if not v: return
    x,y,r=v; off=p>=ANGEL+.625; fl=math.sin(p*7)*(1-.75*ramp(p,ANGEL+.5,ANGEL+1.)); y+=5*math.sin(p*2.2)
    tg=(PALM[0]+18,PALM[1]+10) if off else (x-90,y+120); S.an.draw(x,y,430.,r,look=0,hl=tg,hr=(x+46,y+150),head=-7 if off else 3,wing=9*fl,skirt=3*math.sin(p*3),hands=('hand_offer' if off else 'hand_a','hand_a'),hrot=(20 if off else 0,0),shadow=.34)
