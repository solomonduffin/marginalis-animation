"""s05 MIRACLES, version 4 (round 2 of repairs), 22.5 s. One feeling after the other: delight (his own eyes) - wonder (the crown) - power (gold eyes).
A the ring is the sleeping sun; it wakes; he floats down and lands on the stump, close: gold eyes; he shuts them; his OWN eyes. | B close: the Compass opens in his hands.
C one loaf and hungry faces; the circle; a heap that lies on the ground; it shoots up and rains bread. | D rain falls through the broken roof on a man bent under his beam; he walks in, circle, a whole roof hangs in the air, it drops on, the man's face.
E he jumps on the stump, the disc behind him is red; one wave of kneeling; a crown comes up between two men's hands. | M the same hands hold it up to him; wonder; he takes it, puts it on. | X it slips over his eyes, he pushes it up: gold.
F the Marotte, large; her smile falls; he in the dark at the right. | L the last picture = first picture of s06.
Sky, crowd, bread, house and the last picture run on the clock of version 1 (POP1, POP2, POP3, CUT): old(t) turns film time into it. The Fool, camera, crown and Marotte run on t."""
import os,sys; H0=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H0); sys.path.insert(0,os.path.join(os.path.dirname(H0),'t_villagers'))
from kit import *
from kit.puppet import mat
import numpy as np, math, json
from kit.hands import fists
from kit.acting import beats
from moves import *; from crowd import Crowd,TOWN
DUR=22.5; C='assets/cut/s05/'; P='assets/plates/s05/'; K='assets/cut/cast/'; FO='assets/cut/fool/'; P2='assets/plates/s02/'; C2='assets/cut/s02/'
sin,cos,pi=math.sin,math.cos,math.pi; lin=lambda u:u
# cuts, in film time
B0,C0,D0,E0,M0,X0,F0,L0=3.375,5.125,8.25,12.25,14.5,17.75,20.5,22.
def seg(t): return 'A' if t<B0-1e-6 else 'B' if t<C0-1e-6 else 'C' if t<D0-1e-6 else 'D' if t<E0-1e-6 else 'E' if t<M0-1e-6 else 'M' if t<X0-1e-6 else 'X' if t<F0-1e-6 else 'F' if t<L0-1e-6 else 'L'
POP1,POP2,POP3,SIT3,CUT=1.125,4.875,8.875,9.375,10.25         # on the old clock: the sun, the bread, the roof, the roof sits, the kneeling
BREAD=6.; ROOF=10.25                                             # film time: the loaf becomes a heap, the roof is there (it sits at ROOF+.5)
def old(t): return {'A':t+.625,'B':3.6,'C':t-BREAD+POP2,'D':min(t-ROOF+POP3,CUT-.05),'E':t-E0+CUT,'M':11.9,'X':13.5,'F':15.,'L':t-DUR+16.}[seg(t)]
NOW=dict(t=0.,s='A')
GOLD_T=19.; BL=18.25; UPP=GOLD_T                             # the crown sits over his eyes; pushed up
CR1=(9.75,10.17); CR0=(5.5,5.9)                               # the circle at the house, the circle at the loaf, film time
FX,FY=2095.,440.; LID=150.
GY=392.; HX=1410.; HY=398.; HS=.70                            # ground at the tub; the house
SH=dict(shadow=.40,shadow_blur=9,shadow_off=(5,7))
def age(a,w,k=.85):
    """the pale cut edge of a paper figure, w pixels wide, turns the brown of old paper. In the picture itself, so that scene 06's sheets have it too"""
    import cv2
    a=np.asarray(a).copy(); m=a[...,3]; c=a[...,:3].astype(np.float32); d=cv2.distanceTransform((cv2.copyMakeBorder(m,1,1,1,1,cv2.BORDER_CONSTANT,value=0)>90).astype(np.uint8),cv2.DIST_L2,3)[1:-1,1:-1]; hi,lo=c.max(-1),c.min(-1); sm=lambda x,p,q:(lambda u:u*u*(3-2*u))(np.clip((x-p)/(q-p),0,1))
    f=sm(c@np.array([.299,.587,.114],np.float32)/255,.40,.62)*(1-sm((hi-lo)/np.maximum(hi,1),.36,.64))*(1-sm(d,w*.75,w*1.5))*k; a[...,:3]=np.clip(c*(1+(np.array([.50,.385,.29],np.float32)-1)*f[...,None]),0,255).astype(np.uint8); return a
class Kneel(Crowd):
    """a man in a short coat kneels IN his coat: the hem lies on the ground. (The thin bent legs that stuck out sideways looked broken.)"""
    def pose(self,p,a,i,H):
        q=super().pose(p,a,i,H)
        if a=='kneel' and i>=2 and 'legL' in p.parts: q.update({n:(0,0,0,.02,.02) for n in('legL','legR')}); r=q.get('root',(0,0,0)); q['root']=(r[0] if isinstance(r,tuple) else r,0,(r[2] if isinstance(r,tuple) else 0)+.022*H)
        return q
class Aged:
    """stands between the crowd and the stage: every person it cuts out gets the aged edge"""
    def __init__(s,S): s.S=S
    def __getattr__(s,n): return getattr(s.S,n)
    def tex(s,a,key=None): return s.S.tex(age(a,max(3.,a.shape[0]*.0125)),key=('s05aged',)+tuple(key or ()))
def setup(S):
    from PIL import Image; old=lambda f,w:S.tex(age(Image.open(f).convert('RGBA'),w),key=('s05aged',f))
    S.fool=fists(S,Puppet(S,FO+'motley')); S.big=fists(S,Puppet(S,C+'fool_big'),left=False); S.big.parts['handR']['img']='handR_calm.png'; S.big.parts['head']['img']='head_aged.png'; BIG[0]=S.big; S.pp=json.load(open(C+'people/people.json')); S.ppi=[S.tex(C+f'people/p{i}.png') for i in range(4)]; S.mar=Puppet(S,FO+'marotte_short'); S.marB=Puppet(S,C+'marotte_big'); S.b1=Puppet(S,K+'builder1_rig'); S.b2=Puppet(S,C+'builder2'); S.b2.px={n:S.tex(C+f'builder2/{n}.png').size[::-1] for n in('legL','legR')}; S.cp=Puppet(S,K+'crown_bearer_pink'); S.co=Puppet(S,K+'crown_bearer_orange'); S.cpB=Puppet(S,C+'bearer_pink'); S.coB=Puppet(S,C+'bearer_orange')
    S.crowd=Kneel(Aged(S),TOWN,seed=5); S.loaf=[S.tex(C+f'loaf{i}.png') for i in range(27)]; S.birds=[S.tex(C+f'bird{i}.png') for i in range(1,8)]
    for n in('sky','ground','cloud','cloud0','cloud1','cloud2','hut','chapel','tree'): setattr(S,'p_'+n,S.tex(P+n+'.png'))
    for n in('sun2q_asleep','sun2q_awake','b1_wow','b2_wow','sun2_awake','sun2_asleep','sun2_happy','sun2_disc','sun2_ring','sun2_rays','palace'): setattr(S,'c_'+n,S.tex(C+n+'.png'))
    for n,w in(('tub_lid',6),('sad',7),('bender',7),('pair',7),('backred',7),('blueman',7)): setattr(S,'c_'+n,old(C+n+'.png',w))
    S.c_b2_wow=S.tex(C+'b2_wow_aged.png'); S.c_roof=S.tex(C+'h2_roof.png'); S.house_bald=S.tex(C+'h2_bald.png'); S.hleak=S.tex(C+'h2_leak.png'); S.banner=old(K+'trumpet_banner.png',6)
    S.cA=S.tex(C+'comp_legA.png'); S.cB=S.tex(FO+'compass/legB.png'); S.cJ=S.tex(FO+'compass/joint.png'); S.hhalf=S.tex(C+'h2_half.png'); S.hdone=S.tex(C+'h2_done.png'); S.far=S.tex(P2+'far.png')
# ---- camera: it only moves when no face changes ----
TWO=(-252.,-222.,2.6); CLOSE=(13.,-279.,4.1); HEAD=(13.,-283.); MID=(122.,-232.,2.85); WIDE=(HX+190.,60.,1.22); MAN=(HX+520.,150.,2.3); LOAF=(0.,112.,2.2); LAND=(-8.,-262.,4.1); FEET=(0.,-84.,1.72); CROWD=(0.,85.,1.2)
def cam(t):
    s=NOW['s']
    if s=='A': return keys(t,[(0,(0,-290,1.)),(.5,(0,-290,1.)),(1.4,FEET),(1.65,FEET),(2.,LAND),(9,LAND)])          # down with him to the stump, his feet are seen to land; then to his eyes
    if s=='B': return 0.,0.,1.
    if s=='C': return keys(t,[(C0,LOAF),(BREAD+.1,LOAF),(BREAD+.6,(0,80,1.4)),(19,(0,80,1.4))])
    if s=='D': return keys(t,[(D0,WIDE),(ROOF+.625,WIDE),(ROOF+1.05,MAN),(29,MAN)])
    return {'E':CROWD,'M':MID,'X':CLOSE,'F':TWO,'L':(0.,0.,1.)}[s]
def ground(S,x,y,w,h=20,k=.42,z=0): S.points([[x,y],[x,y-1]],[[w,h],[w*.62,h*.55]],[(.07,.05,.05,k*.75),(.06,.04,.04,k)],z=z)
RING='''uniform vec2 CC; uniform float RD,PX,A0,PR,K,HD;
vec4 image(vec2 p){ vec2 q=p-CC; float r=length(q); float a=atan(q.y,q.x); float da=mod(A0-a,6.2831853); float on=PR>=1.?1.:smoothstep(PR*6.2831853+.004,PR*6.2831853-.004,da)*step(.0001,PR);
 float d=abs(r-RD); float core=smoothstep(PX*1.25,PX*.35,d); float halo=exp(-d/(PX*7.))*.34+exp(-d/(PX*30.))*.10; float og=PR>=1.?1.:smoothstep(PR*6.2831853,PR*6.2831853-.22,da)*smoothstep(0.,.22,da); float k=core*2.6*on+halo*og;
 vec3 c=mix(vec3(1.,.56,.14),vec3(1.,.90,.62),core); vec3 o=c*k*K;
 if(HD>0.){ float h=A0-PR*6.2831853; vec2 e=CC+RD*vec2(cos(h),sin(h)); float l=length(p-e); o+=HD*(vec3(1.,.86,.5)*(smoothstep(PX*3.6,0.,l)*3.+exp(-l/(PX*9.))*.7)); }
 float m=max(max(o.r,o.g),max(o.b,1e-4)); return vec4(o/m,1.)*vec4(vec3(m),1.); }'''
EDGE='''uniform vec2 CC; uniform float RD,K,A0,PR; vec4 image(vec2 p){ vec2 q=p-CC; float r=length(q)/RD; float da=mod(A0-atan(q.y,q.x),6.2831853); float on=PR>=1.?1.:smoothstep(PR*6.2831853,PR*6.2831853-.25,da)*smoothstep(0.,.12,da); float a=on*K*.42*exp(-pow((r-1.)*9.,2.)); return vec4(vec3(.25,.12,.02),a); }'''
def ring(S,cx,cy,r,pr=1.,k=1.,head=0.,z=0,a0=pi/2):
    """the Fool's circle: perfect, thin, of light. A soft dark under it so that it also reads on a bright sky"""
    if k<=0 or pr<=0: return
    x,y=S.project(cx,cy,z); f=(S.project(cx+100,cy,z)[0]-x)/100; u=dict(CC=(x/540,-y/540),RD=r*f/540); S.shader(EDGE,dict(u,K=float(k),A0=float(a0),PR=float(pr))); S.shader(RING,dict(u,PX=2.7/540,A0=float(a0),PR=float(pr),K=float(k),HD=float(head)),blend='add')
TIP=(906.*.02,1165.)
def thread(S,x0,y0,x1,y1,k=1.):
    """screen points: a taut thread of gold leaf from the point of the Compass to the head of the light, so that nobody has to guess who draws the ring"""
    if k<=0: return
    import skia; L=math.hypot(x1-x0,y1-y0); n=max(2,int(L/7))
    def f(c):
        for w,col in((5.2,(58,30,10,int(200*k))),(3.0,(226,170,58,int(255*k))),(1.1,(255,236,170,int(255*k)))):
            c.drawLine(x0,y0,x1,y1,skia.Paint(AntiAlias=True,Color=skia.Color(*col),StrokeWidth=w,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap))
    S.draw2d(f,screen=True)
def spoke(S,t,cx,cy,r,t0,t1,z=0,M=None):
    if M is None or not t0<=t<=t1+.05: return
    pr=ramp(t,t0,t1,ease=lin); a=-pi/2+2*pi*pr; x,y=S.project(*S.fool.point(M,'h_compass',*TIP),0); X,Y=S.project(cx+r*cos(a),cy+r*sin(a),z); thread(S,x,y,X,Y)
def flash(S,x,y,r,k,z=0):
    if k>.01: S.points([[x,y],[x,y]],[[r*2.6]*2,[r*1.1]*2],[(1.*k*.34,.66*k*.34,.24*k*.34,1),(1.*k*.3,.78*k*.3,.4*k*.3,1)],z=z,blend='add')
def burst(S,x,y,r,t,t0,z=0):
    """two poses of cut gold rays round the thing that has just become"""
    n=int(round((step(t)-t0)*8))
    if 0<=n<2: S.sprite(S.c_sun2_rays,x,y,scale=r/660*(1.,1.10)[n],rot=(0,11.25)[n],z=z,gild=1.,shadow=.35,shadow_blur=8,shadow_off=(4,8))
# ---- sun, clouds, birds ----
def sunpos(t):      # at-rest place at z 3000; t is the old clock
    s=NOW['s']
    if s in 'MX':   # his head is its middle, whatever the camera does
        cx,cy,z=cam(NOW['t']); k=1-1600/4600; return HEAD[0]-cx*k,HEAD[1]-cy*k,(462 if s=='X' else 415)/z/330
    if s=='L': return 0.,-236.,.70
    if s=='F': cx,cy,z=cam(NOW['t']); k=1-1600/4600; return HEAD[0]-cx*k,HEAD[1]-cy*k,415/z/330
    if s=='E': return 0.,-236.,.70
    t=min(t,3.7) if s=='A' else max(t,3.99) if s=='C' else t
    return keys(t,[(0,(0.,-141.,1.)),(1.25,(0.,-141.,1.)),(2.4,(0.,-300.,.60)),(3.7,(0.,-300.,.60)),(3.99,(250.,-318.,.48)),(5.0,(250.,-318.,.48)),(5.8,(262.,-300.,.50))])
def dim():
    """while the crown sits over his eyes his sun goes dull; it comes back with them"""
    return 1.      # (it no longer goes dull: nobody knew why)
def sky(S,t):
    p=step(t); S.sprite(S.p_sky,240,-930,w=4350,sy=1.30,anchor=(.5,0),z=3200,bright=.66,sat=1.16)
    if t>=POP1+1.: bank(S,t)
    if NOW['s']=='D': return                      # no smiling sun beside the rain
    red=1.*(t>=CUT); x,y,s=sunpos(t); r=330*s; wake=p>=POP1; q=p-POP1; pul=1+(.10*math.exp(-q*4)*cos(q*9*pi/2) if wake else .008*sin((p-.375)*2)); rot=0 if not wake else 3*(1 if int(p*4)%2 else -1)
    k=1. if red>=1 else 2.; dm=dim(); DK=dict(bright=dm,sat=.4+.6*dm) if dm<1 else {}
    if wake: S.points([[x,y],[x,y]],[[r*5.2]*2,[r*3.2]*2],[(.55,.42,.16,.34),(.7,.55,.22,.35)],z=3000,blend='add')
    if wake: S.sprite(S.c_sun2_rays,x,y,scale=r/660*min(1,.70+q*2.4)*(1.+.02*(int(p*4)%2)),rot=11.25*(int(p*4)%2),z=3000,shadow=.3,shadow_blur=9,shadow_off=(4,7),glint=.25*dm,**DK)      # they turn on the pose
    im=S.c_sun2_disc if red>=1 else S.c_sun2_asleep if not wake else (S.c_sun2_awake if q<.75 or int(t*8)%37==0 else S.c_sun2_happy)
    fk=dict(scale=r/1320*k*pul,rot=rot*.5*(t<CUT),z=3000,**(dict(tint=(.66,.64,.70),sat=.8,contrast=.9) if not wake else DK)); S.sprite(im,x,y,**fk); [S.sprite(S.c_sun2_disc,x,y,scale=r/1320*red,z=3000,shadow=.4,shadow_blur=10,shadow_off=(4,6)) for _ in(0,) if 0<red<1]; qu=1-ramp(t,2.1,2.9)
    if qu>0: S.sprite(S.c_sun2q_awake if wake else S.c_sun2q_asleep,x,y,opacity=qu,**{**fk,**(dict(bright=.80,sat=1.05) if wake else {})})          # as long as he hangs before it the face keeps quiet
    S.sprite(S.c_sun2_ring,x,y,scale=r/660*pul,z=3000,shadow=.30,shadow_blur=8,shadow_off=(4,6),glint=.3*dm+(1.1*math.exp(-(NOW['t']-UPP)*4) if NOW['t']>=UPP else 0),**(dict(tint=(.86,.86,.90)) if not wake else DK))
CL=[('cloud1',-742,-330,.86,-1.,0.),('cloud0',700,-350,.95,1.,.06),('cloud2',-860,-60,.80,-1.,.10),('cloud1',880,-40,.74,1.,.14),('cloud2',-352,-604,.90,-.7,.05),('cloud0',372,-622,.86,.8,.02),('cloud0',-560,150,.62,-1.1,.18),('cloud2',600,170,.66,1.1,.2)]
def clouds(S,t):
    p=step(t); p0=max(0.,p-.375)
    for i,(n,x,y,s,d,dl) in enumerate(CL):
        u=clamp((p-POP1-dl)/1.15); w=ease_in(u,1.5) if u<1 else 1; jolt=-26*d*(p>=POP1 and u<=0.12); X=x+d*(1500*w)+jolt+7*sin(p0*.8+i*2); Y=y-130*w+4*sin(p0*.7+i)
        if w<1: S.sprite(getattr(S,'p_'+n),X,Y,scale=s*1.05,z=2300,flip=i%2==1,rot=2*sin(i*3)+7*d*w,shadow=.4,shadow_blur=14,shadow_off=(6,12))
    if t<POP1+1.: bank(S,t)
def bank(S,t):
    """heaven's own cloud bank stays at the top edge, with its lace; for the bread it comes down"""
    p=step(t)
    if NOW['s']!='A' and NOW['s']!='C': return
    yb=keys(p,[(0,-505),(1.6,-505),(2.6,-700),(9,-700)])      # (the pale lace under it is gone: it looked like damage)
    for k,(x,f) in enumerate(((1090,True),(-1090,False))): S.sprite(S.p_cloud,x+9*sin(p*.45+k),yb+38,w=2230,anchor=(.5,1),flip=f,z=2500,shadow=.35,shadow_blur=14,shadow_off=(5,12))
    for n,x,dy,w,f in(('cloud0',70,74,1050,False),('cloud2',-330,40,760,True)): S.sprite(getattr(S,'p_'+n),x+7*sin(p*.5+x),yb+dy,w=w,anchor=(.5,1),flip=f,z=2450,bright=.62,sat=.4,tint=(.94,.97,1.06),shadow=.4,shadow_blur=14,shadow_off=(5,12))      # two different clouds over the middle, where the bank met its own mirror image
def bird(S,x,y,i,h,p,d,z=0,fr=None):
    """d = -1 flies left; two wing beats made by squeezing the cut-out"""
    k=(int(p*8)+i)%3 if fr is None else fr; j=(1,2,4,1,2)[i%5]; faceL={1:False,2:True,4:False}[j]; S.sprite(S.birds[j],x,y-(8 if k==0 else 0),h=h,sy=(1.,.62,.86)[k],rot=(-8,10,2)[k]*(1 if d>0 else -1),flip=(d<0)!=faceL,z=z,shadow=.3,shadow_blur=6,shadow_off=(4,9),rim=.2)
def birds(S,t):
    p=step(t); s=NOW['s']
    if s=='-':                     # (the birds out of the sun: nobody could read them)
        for i in range(8):          # out of the sun, to all sides
            t0=1.25+.11*i; u=p-t0; T=2.3+.8*rnd(i,'T')
            if not 0<=u<T: continue
            sx,sy,sc=sunpos(t0); d=1 if i%2 else -1; a=(-14+(i*31%80))*pi/180; v=rnds(300,680,i,'v'); R=250*sc+v*u; X=sx+d*cos(a)*R; Y=sy-sin(a)*(250*sc+v*.62*u)+rnds(10,46,i,'g')*u*u+10*sin(p*5+i); bird(S,X,Y,i,rnds(104,150,i,'h')*min(1,.4+u*3),p,d,z=900)
    if s=='L':                      # as scene 06 has them
        for i in range(3): a=p*.55+i*2.1; bird(S,(-560,620,-700)[i]+190*cos(a),(-300,-330,-120)[i]+50*sin(a*2),i,54,p,-1 if sin(a)>0 else 1,z=1500)
# ---- the square ----
def town(S,t):
    p=step(t); s=NOW['s']; c=t>=CUT; low=s in 'MXF'
    if s=='C': u=1.; S.sprite(S.p_cloud1,-6-1300*(1-u)+6*sin(p*.7),-60+3*sin(p*.9),w=760,anchor=(.5,.5),flip=True,z=2200,bright=1.12,sat=.75,add=(.05,.04,.02),shadow=.35,shadow_blur=14,shadow_off=(6,12))
    if s=='D': cx,cy,_=cam(NOW['t']); S.sprite(S.p_cloud1,FX-.579*cx+78,20-.579*cy,w=640,anchor=(.5,.5),z=2200,bright=1.18,sat=.7,add=(.06,.05,.02),shadow=.35,shadow_blur=14,shadow_off=(6,12))
    if s=='F': [S.sprite(getattr(S,'p_'+n),x,y,w=w,flip=f,z=2200,flat=.42,flatcol=(.20,.36,.64),bright=1.05,sat=.7,shadow=.25,shadow_blur=14,shadow_off=(6,12)) for n,x,y,w,f in(('cloud1',-560,-262,470,True),('cloud2',-640,40,300,True))]      # weather over the Marotte's side of the picture
    [S.sprite(S.far,k*1056+140,486,w=1600,anchor=(.5,1),z=1900,flat=.34,flatcol=(.13,.27,.55),bright=.9,crop=(.17,0,.83,1),flip=k%2==1) for k in(-1,0,1)]
    k=dict(shadow=.40,shadow_blur=16,shadow_off=(9,9),z=420)
    if c: S.sprite(S.p_tree,960,340,h=430,anchor=(.5,1),flip=True,wave=(2.5,170,p*1.7,1),wave_pin='bottom',**{**k,'z':800})
    if not low: S.sprite(S.p_chapel,-545 if c else -430,330,h=560,anchor=(.5,1),**k); S.sprite(S.p_tree,-476 if c else -272,344,h=350,anchor=(.5,1),wave=(2.2,150,p*1.8,1),wave_pin='bottom',**{**k,'z':415}); S.sprite(S.p_hut,-905,346,h=430,anchor=(.5,1),**k)
    if s!='M': S.sprite(S.c_palace,515,346,h=640,anchor=(.5,1),crop=(0,0,1,.935),**k)
    S.sprite(S.p_hut,2330,350,h=440,anchor=(.5,1),flip=True,**k)
    if not low: bunting(S,t)
    S.sprite(S.p_ground,500,258,w=4700,anchor=(.5,0),z=230)
def rope_y(x,x0,y0,x1,y1,sag): u=(x-x0)/(x1-x0); return y0+(y1-y0)*u+4*sag*u*(1-u)
ROPES=[(-1330,-190,-905,-20,46),(-905,-20,-520,-165,40),(690,-150,1130,-60,60)]
def bunting(S,t):
    import skia; p=step(t); cols=[(1,1,1),(1.35,1.15,.35),(.45,.75,1.1),(.55,.95,.45),(1.25,1.2,1.1)]
    for j,(x0,y0,x1,y1,sag) in enumerate(ROPES):
        if j==1: x1,y1=(x1-115,y1) if t>=CUT else (-452,-196)          # tied to the point of the chapel
        sg=sag+2*sin(p*1.1+j); mx,my=(x0+x1)/2,(y0+y1)/2
        def rope(c,x0=x0,x1=x1,y0=y0,y1=y1,sg=sg):
            q=skia.Path(); q.moveTo(x0-mx,y0-my)
            for i in range(1,25): X=x0+(x1-x0)*i/24; q.lineTo(X-mx,rope_y(X,x0,y0,x1,y1,sg)-my)
            c.drawPath(q,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=3,Color=0xFF3A2A1C))
        S.draw2d(rope,x=mx,y=my,w=int(abs(x1-x0)+20),h=int(abs(y1-y0)+2*sag+60),z=420); n=int((x1-x0)/62)
        for i in range(n): X=x0+(x1-x0)*(i+.5)/n; c=cols[(i+j)%5]; S.sprite(S.banner,X,rope_y(X,x0,y0,x1,y1,sg)-1,h=46,anchor=(.5,.04),rot=5*sin(p*2.2+i*.9+j),z=420,tint=c if (i+j)%5 else (1,1,1),sat=1. if (i+j)%5==0 else .35,shadow=.3,shadow_blur=5,shadow_off=(4,6))
# ---- people. (who,x,y,height,flip) ; order left to right is the order of the kneeling wave ----
FOLK=[('vil_pinkrobe',-1010,372,300,0),('vil_orange',-930,430,345,0),('vil_green',-800,384,318,0),('vil_bluelady',-655,418,340,0),('vil_overseer',-560,372,300,0),('vil_pointer',-452,430,350,0),('vil_redlady',-345,382,318,0),('vil_pilgrim',-262,440,345,0),
      ('vil_astronomer',262,440,345,1),('vil_yellow',352,382,318,1),('vil_rosegown',446,432,350,1),('vil_redhood',560,376,308,1),('vil_green',662,424,345,1),('vil_bluelady',790,382,318,1),('vil_pilgrim',905,432,345,1),('vil_redlady',1010,376,310,1)]
KN=.05          # the wave of kneeling: from left to right in three quarters of a second
def folk_state(i,t):
    r=lambda *k:rnd('f',i,*k); d1=POP1+.125*int(r('d')*3); d2=POP2+.125*int(r('e')*3); hap=d1+.5+.25*int(r('h')*3); s=NOW['s']
    if s=='D': return ('stand','calm',0.) if t<POP3 else ('look_up','shock',POP3)                       # the house: they stand still; then they all look up at the roof
    if t<d1: return ('tremble' if t<.5 or r('q')<.5 else 'look_up','sad' if r('m')<.5 else 'scared',0.)
    if t<hap: return ('look_up','shock',d1)
    if s=='A': return ('look_up','happy',hap)
    if t<d2: return ('stand','sad',0.)                                          # hungry
    if t<d2+.375: return ('look_up' if r('z')<.5 else 'stand','shock',d2)
    if t<CUT: return (('cheer','point','cheer','look_up')[int(r('c')*4)],'happy',d2+.375)
    k=CUT+.75+KN*i if s=='E' else CUT+.0625*i; return ('kneel','happy' if r('o')<.4 else 'calm',k) if t>=k else ('look_up','happy',CUT-.5)
def folk(S,t,rows=(0,999),z=0):
    L=[]; s=NOW['s']
    for i,(w,x,y,h,f) in enumerate(FOLK):
        if not rows[0]<=y<rows[1] or (w=='vil_astronomer' and s not in 'EL'): continue      # the man with the open book is not in the miracles: nobody's belief is to be laughed at (in the last wide he kneels hidden behind the bearers, as scene 06 has him)
        if s=='E' and i in(8,9,10): continue                                          # clear air behind the crown
        if s=='C' and i==4: continue                                                  # room for the Marotte
        if s=='D' and x>900: continue                                                 # clear air before the house
        a,fc,dl=folk_state(i,t); dx=0
        if t>=CUT and x<0: x=-985+(x+985)*.62           # they leave open ground to the left of the barrel, for the Marotte
        if s=='C' and t<POP2 and abs(x)<700: dx=-26*(1 if x>0 else -1)
        if i==7 and s=='-': q=step(t)-BONK; a='stand'; fc='happy' if q<0 else 'shock' if q<.5 else 'scared' if q<.875 else 'calm'; dl=0.; h=h*(.90 if 0<=q<.12 else 1.04 if .12<=q<.25 else 1.)
        L.append((x+dx,y,h,a,fc,bool(f) and s!='D',dl,dict(who=w,id=i))); ground(S,x+dx,y+1,h*.36,14,.36)
    S.crowd.draw(L,t,rim=.06)
BONK=7.25
def bonk(S,t):
    """one loaf finds the green townsman with the white cap (not the bearded scholar any more: nobody's belief is to be laughed at), and stays"""
    p=step(t); q=p-BONK
    if not -.625<=q<3.: return
    y=118+q*1050 if q<0 else [126,62,50,84,100][min(4,int(round(q*8)))]; S.sprite(S.loaf[1],-240+(q*30 if q<0 else -14*min(1,q*2)),y,w=82,rot=(300*q if q<0 else [0,-14,10,6,-4][min(4,int(round(q*8)))]),shadow=.36,shadow_blur=6,shadow_off=(3,7))
def tub(S): ground(S,4,378,250,34,.5); S.sprite(S.c_tub_lid,0,384,h=272,anchor=(.5,1),**SH)
# ---- the Fool ----
def eyefx(f): return {'eyes':dict(emit=.3)} if f in('power','mad','blank','cruel') else None
HC=84.          # how the Compass hangs in the close-up: no loose end in the corner
LAST=dict(armL=30,foreL=-88,armR=-112,foreR=-4,h_compass=44,head=5,torso=-6,crest=8,legL=31,shinL=-30,legR=-13,shinR=4)      # the last picture: compass high in one hand, the other fist on his hip, his weight on one leg
VPOSE=dict(armL=46,foreL=-88,armR=-128,foreR=10,head=9,torso=-8,h_compass=40,legL=30,shinL=-24,legR=-15,shinR=5,crest=10)      # the show-off: compass high, fist on the hip, one knee bent. Never two arms out (it would read as a cross before that halo)
BASE=dict(armL=20,foreL=34,armR=-4,foreR=-26,h_compass=60,legL=17,shinL=-8,legR=-13,shinR=5)
C1=('compass',)
# A: floats down out of the ring, exactly as he left the cave
SINK=dict(FLOAT,armL=FLOAT.get('armL',0)-6,armR=FLOAT.get('armR',0)+8,head=8,torso=2,legL=17,shinL=-22,legR=-15,shinR=20,crest=-22)
STAND=dict(torso=0,head=0,armL=26,foreL=-10,armR=-16,foreR=-30,legL=8,legR=-8,h_compass=58)
TDN,TBL,TOW=1.5,2.375,2.625          # his feet touch the stump; his eyes shut; his OWN eyes
FA=[dict(t=0,pose=FLOAT,face='power',y=-51.),dict(t=.625,pose=SINK,face='power',y=150.,mv=4),
    dict(t=TDN,pose=dict(STAND,torso=8,head=10,legL=34,shinL=-32,legR=-28,shinR=26,root=(0,0,20)),face='power',y=180.,mv=1,ant=False,soft=1.),dict(t=TDN+.25,pose=dict(STAND,torso=1,head=3),face='power',y=180.,mv=1,ant=False),      # close: the gold eyes of the cave
    dict(t=TBL,pose=dict(STAND,torso=3,head=9),face='blink',y=180.,mv=2,ant=False),                                      # shut
    dict(t=TOW,pose=dict(STAND,torso=-4,head=-5,armL=34,foreL=-4,crest=8),face='delight',y=180.,mv=2,ant=False)]            # his OWN eyes
# C: behind the loaf
HANG=lambda q,a=0:dict(q,h_compass=a-q.get('torso',0)-q.get('armR',0)-q.get('foreR',0))       # the Compass hangs points down, a degrees off the vertical
DRAW=HANG(dict(armL=20,foreL=26,armR=-92,foreR=-34,head=7,torso=5,legL=8,legR=-8),-10)
JOY=HANG(dict(armL=132,foreL=-12,armR=-84,foreR=-34,torso=-5,head=5,legL=8,legR=-8,crest=8),-6)
JOY2=HANG(dict(armL=104,foreL=22,armR=-104,foreR=-18,torso=6,head=-6,legL=8,legR=-8,crest=-8),4)
FC=[dict(t=C0-1,pose=DRAW,face='delight'),dict(t=BREAD,pose=JOY,face='delight',mv=2,ant=False),dict(t=BREAD+.875,pose=JOY2,face='delight')]
# D: he steps in from the right, raises the Compass, shows them the roof
IN_=HANG(dict(armL=30,foreL=-20,armR=-40,foreR=-50,torso=9,head=-4,legL=30,shinL=-10,legR=-26,shinR=20))
POINTD=HANG(dict(armL=26,foreL=-20,armR=-140,foreR=10,torso=2,head=7,legL=22,shinL=-8,legR=-16,shinR=4),140)
SHOW=HANG(dict(armL=122,foreL=4,armR=-22,foreR=-50,torso=-7,head=10,legL=22,shinL=-8,legR=-16,shinR=4),4)
WALK0,WALK1=9.,9.625          # he walks in: five poses, legs that pass each other
FD=[dict(t=D0-1,pose=IN_,face='delight'),dict(t=WALK1,pose=POINTD,face='delight',mv=2,ant=False),dict(t=ROOF,pose=SHOW,face='delight',mv=2,ant=False)]
FLP=lambda a,x=0,y=-60:(a,x,y)       # the crown has pushed the cock's head of the cap over, it hangs down behind him, and the crown stands clean before the red
GRIPS=dict(hold=M0+1.625,lift=M0+2.,over=M0+2.25,set=M0+2.5)          # the poses in which his hand has the crown (bake_bust.py works each arm out from the crown)
CK=1.38; OFF=(176.,-188.)                                    # size of the crown on his cap; where the hands of the people hold it up
def big_state(p):
    """M, X and F, large: his free arm is one painting per pose (bake_bust.py), its name is the last word of each line. crown=(x,y,turn) in quotes 'at' is a place in the world"""
    k=CK; US=dict(armL=26,foreL=60); BB=dict(armR=-6,foreR=-30,h_compass=HC); CB=dict(crown=(6,8,462,k,k),crest=FLP(40,60,330)); at=lambda x,y,a=0:dict(crown=('at',x,y,a))
    W={'eyes':'left'}; up=M0+.125; OX_,OY_=OFF; n=int(round((p-up)*8)); rise=(300,120,-5,0)[min(max(n,0),3)] if p<M0+1 else 0
    T=[(M0,'delight',dict(US,head=2,torso=-2,crest=10,**at(OX_,OY_+rise)),{'eyes':'fwd'},'breast'),
       (M0+.5,'wonder',dict(US,head=-9,torso=2,crest=-12,**at(OX_,OY_)),W,'breast'),(M0+.625,'wonder',dict(US,head=-13,torso=5,crest=-18,**at(OX_,OY_)),W,'breast'),            # his head goes to it, then he stands
       (M0+1.5,'wonder',dict(armR=0,head=-13,torso=8,crest=-14,**at(OX_,OY_)),W,'reach2'),(GRIPS['hold'],'wonder',dict(armR=0,head=-14,torso=13,crest=-16,**at(OX_,OY_)),W,'hold'),     # his hand closes on the crown; held
       (GRIPS['lift'],'wonder',dict(armR=0,head=-10,torso=4,crest=-14,**at(118.,-300.,-6)),W,'lift'),            # he lifts it out of their hands
       (GRIPS['over'],'wonder',dict(armR=0,head=-2,torso=0,crest=-10,**at(20.,-352.,4)),W,'over'),              # over his head
       (GRIPS['set'],'wonder',dict(armR=0,head=2,torso=0,crest=FLP(52),crown=(0,0,-66,k,k)),W,'set'),(GRIPS['set']+.375,'wonder',dict(armR=0,head=-3,torso=-3,crest=FLP(48),crown=(0,0,-66,k,k)),W,'breast'),      # on; he stands and is crowned
       (X0,'wonder',dict(BB,head=-3,torso=-4,crest=FLP(48),crown=(0,0,-66,k,k)),W,'breast'),
       (BL-.25,'wonder',dict(BB,head=-3,torso=-5,crest=FLP(50,0,-30),crown=(9,40,-20,k,k)),W,'breast'),(BL-.125,'wonder',dict(BB,head=-4,torso=-6,crest=FLP(58,0,30),crown=(15,50,190,k,k)),W,'breast'),
       (BL,'wonder',dict(BB,head=9,torso=2,root=(0,0,7),crest=FLP(28,60,360),crown=(3,8,500,k,k*.92)),W,'breast'),(BL+.125,'wonder',dict(BB,head=2,torso=-3,**CB),W,'breast'),
       (BL+.5,'wonder',dict(BB,head=-3,torso=-3,**CB),W,'find'),(BL+.625,'wonder',dict(BB,head=8,torso=3,root=(0,0,12),crest=FLP(46,60,300),crown=(10,8,410,k,k)),W,'hook'),
       (UPP,'power',dict(BB,head=-3,torso=-3,crest=FLP(46),crown=(-4,0,-40,1.25,1.25)),{'mouth':'smirk'},'push'),
       (F0,'power',dict(BB,head=-9,torso=-4,crest=FLP(46),crown=(-4,0,-40,1.25,1.25)),{'mouth':'smirk'},'breast')]
    i=max([0]+[j for j,f in enumerate(T) if p>=f[0]-.06]); t0,fc,a,sw,g=T[i]; dp=t0+min(.25,p-t0)
    f=dict(x=0,y=180,flip=True,pose=add({**BASE,**{q:v for q,v in a.items() if q!='crown'}},dangle(dp,.7)),face=fc,swap=sw,show=('compass','crown'),hide=('eyes','brows') if BL-.05<=p<UPP-.05 else (),big=True)
    c=a['crown']; f['pose']['crown']=crown_at(f['pose'],*c[1:]) if c[0]=='at' else c
    tr=f['pose'].get('torso',0); f['show']+=('a_'+g,); f['pose']['t_'+g]=dangle(dp,1.)['tasA']-(tr[0] if isinstance(tr,tuple) else tr); return f
BIG=[None]
def crown_at(pose,x,y,a):
    """the joint pose that puts the middle of the crown (its own pixels 259,215) at a place in the world, turned a degrees"""
    P_=BIG[0]; h=dict(pose,crown=(0,0,0,CK,CK)); w=lambda q:P_.solve(0,180,520,{**h,'crown':q},True,seed=4,jitter=0)['crown']; M=w((0,0,0,CK,CK)); r=math.degrees(math.atan2(M[1,0],-M[0,0])); r=(r+180)%360-180; d=r-a
    f=lambda dx,dy:w((d,dx,dy,CK,CK))@np.array([259.,215.,1.]); o,u,v=f(0,0),f(100,0),f(0,100); A=np.array([(u-o)[:2]/100,(v-o)[:2]/100]).T; dx,dy=np.linalg.solve(A,np.array([x,y])-o[:2]); return (d,float(dx),float(dy),CK,CK)
def fool_state(t):
    p=step(t); s=NOW['s']
    if s=='A':
        a=beats(t,FA,soft=.8); y=a['y'] if p<.6 or p>=TDN-.02 else keys(p,[(.5,-51.),(TDN,180.)],ease=lambda u:u*u*(3-2*u)); return dict(x=0,y=y,flip=False,pose=a['pose'],face=a['face'],swap={'eyes':'left'} if a['face']=='delight' else None,show=C1)
    if s=='C': a=beats(t,FC,soft=.7); return dict(x=0,y=GY,flip=False,pose=a['pose'],face=a['face'],swap={'eyes':'left'} if a['face']=='delight' else None,show=C1)
    if s=='D':
        a=beats(t,FD,soft=.7); q=a['pose']; x=FX; y=FY
        if p<WALK1-.01:
            n=int(round((p-WALK0)*8)); w=walk(n/8.,rate=1.0,amp=.95,bob=9); x=FX+(5-n)*76; q=add(HANG(dict(armL=24,foreL=-14,armR=-34,foreR=-46,torso=7,head=-4)),{k:v for k,v in w.items() if k in('legL','legR','shinL','shinR','root','earL','earR')},dangle(p,1.))
        return dict(x=x,y=y,flip=False,pose=q,face='delight',swap={'eyes':'left'},show=C1)
    if s=='E':
        n=int(round((p-E0)*8))
        if n<3: X,Y,q=[(-236,262,dict(legL=52,shinL=-64,legR=20,shinR=-58,torso=12,head=-6,armL=70,foreL=-30,armR=-104,foreR=-24)),(-112,150,dict(legL=58,shinL=-70,legR=24,shinR=-62,torso=4,head=-2,armL=92,foreL=-30,armR=-118,foreR=-14)),(0,180,dict(legL=36,shinL=-34,legR=-28,shinR=26,torso=11,head=8,armL=58,foreL=-40,armR=-96,foreR=-20,root=(0,0,20)))][max(n,0)]; return dict(x=X,y=Y,flip=True,pose=add(HANG(q,-24),dangle(p,1.3)),face='delight',swap={'eyes':'fwd'},show=C1)
    if s=='E': return dict(x=0,y=180,flip=True,pose=add(HANG(VPOSE,-24),dangle(p,.7)),face='delight',swap={'eyes':'fwd'},show=C1)
    if s in 'MXF': return big_state(p)
    q=step(old(t)); return dict(x=0,y=180,flip=True,pose=add(LAST,dangle(q,.7)),face='power',swap={'mouth':'smirk'},show=('compass','crown'))      # scene 06 begins with exactly this
def frame(S,t):
    """the close-up: clouds of the manna page left and right of the sun, near us"""
    if NOW['s']!='X': return
    dm=dim(); fx=dict(screen=True,shadow=.45,shadow_blur=18,shadow_off=(8,14),bright=1.0*(.72+.28*dm),sat=.8,contrast=1.06,tint=(1.05,1.,.95),flat=.16,flatcol=(.26,.38,.60))
    for im,x,y,w,f,r in(('cloud1',-820,392,900,False,-3),('cloud2',-905,120,560,True,4),('cloud1',838,412,900,True,3),('cloud2',930,170,600,False,-4),('cloud0',-880,-505,900,False,2),('cloud2',900,-500,720,True,0)): S.sprite(getattr(S,'p_'+im),x,y,w=w,flip=f,rot=r,**fx)
def fool(S,t):
    """t: film time"""
    s=NOW['s']; f=dict(fool_state(t)); T=old(t) if s=='L' else t; f['hide']=tuple(f.get('hide',()))+(('shinL','shinR') if s=='C' else ()); who=S.big if f.pop('big',False) else S.fool; x,y=f.pop('x'),f.pop('y')
    who.parts['h_compass']['img']=('../../fool/motley/' if who is S.big else '')+('h_compass.png' if s=='L' or t<.5 else 'h_compass_plain.png')      # without the quarter-circle bar it can only be a pair of compasses; first and last picture keep it for the neighbours
    kw=dict(shadow=.42,shadow_blur=9,shadow_off=(5,8),rim=.15,seed=4,parts_fx={**({'eyes':dict(emit=1.6)} if s=='F' else eyefx(f['face']) or {}),**({'crown':dict(shadow=.52,shadow_blur=12,shadow_off=(2,13),**dict(glint=.9*math.exp(-abs(t-(UPP+.1 if t>UPP-.3 else X0+.14))*7)))} if s in 'XF' else {})} or None)
    if s=='A' and y>60: ground(S,x,182,130,18,.5*clamp((y-60)/120))
    if s in 'EMXFL' and not(s=='E' and y<170): ground(S,x,y+2,130,18,.5)
    if s=='D': M0_=who.solve(x,y,520,f['pose'],f['flip'],seed=4,t=t); q=[who.point(M0_,n,100,1170) for n in('shinL','shinR')]; g9=FY+4; ground(S,x,FY+2,190,20,.42); [ground(S,X,g9-(4 if i else 0),92,15,.75*clamp(1-(g9-Y-20)/60)) for i,(X,Y) in enumerate(q)]
    if s in 'ACDEM':            # his own colours, middle tones a breath darker; a thin ink edge parts him from disc, sky and cloud
        k9=dict(bright=.96,contrast=1.04,edge=.9); nc={**f,'hide':tuple(f.get('hide',()))+('h_compass',)}; e=2.1/cam(t)[2]**.5; dk=s=='A' and t<1.1
        for i in range(10): a=i*pi/5; who.draw(x+e*cos(a),y+e*sin(a),520,t=T,**nc,seed=4,flat=1.,flatcol=(.10,.06,.045),shadow=(.62 if dk else .42) if i==2 else 0.,shadow_blur=13 if dk else 9,shadow_off=(17,20) if dk else (5,8),edge=0.)
        return who.draw(x,y,520,t=T,**f,seed=4,rim=0.,shadow=.3 if dk else 0.,shadow_blur=6,shadow_off=(5,8),parts_fx=eyefx(f['face']),**k9)
    return who.draw(x,y,520,t=T,**f,**kw)
# ---- B: the Compass opens in his hands ----
def opening(t): p=step(t); return pick(p,[(B0,1.6),(B0+.5,1.0),(B0+.625,7.),(B0+.75,14.),(B0+.875,20.5),(B0+1.,19.)])       # half the angle between the legs
CYB,CLB=-425.,860.; CXB_=lambda th:float(np.interp(th,[1.6,7.,14.,19.,20.5],[200.,140.,60.,8.,-4.]))           # its joint, and how long it is on the screen
BP=dict(x=580.,y=2250.,h=2700.)        # he, very near
def closeup(S,t):
    """the Compass and nothing else: joint above, points down, one hand on each leg. He stands behind it at the right"""
    S.sprite(S.p_sky,240,-930,w=4350,sy=1.30,anchor=(.5,0),z=3200,bright=.66,sat=1.16)
    fx=dict(shadow=.45,shadow_blur=18,shadow_off=(8,14),bright=1.,sat=.8,tint=(1.05,1.,.95)); S.sprite(S.p_cloud1,-760,420,w=1000,**fx); S.sprite(S.p_cloud2,860,-330,w=900,flip=True,**fx)
    th=opening(t); CXB=CXB_(th); s=CLB/2583; M=grip(S,th); hid=('compass',)
    f=dict(pose=M['pose'],face='delight',swap={'eyes':'left'},show=(),seed=4,t=t)
    S.fool.draw(BP['x'],BP['y'],BP['h'],**f,edge=.9,bright=.96,contrast=1.04,shadow=.4,shadow_blur=14,shadow_off=(8,12))
    g=.2+.7*math.exp(-abs(t-B0-1.1)*6)
    k=dict(shadow=.5,shadow_blur=14,shadow_off=(12,18),glint=g)
    S.sprite_m(S.cA,mat(CXB,CYB,th-18.7,s,s,871,52),**k); S.sprite_m(S.cB,mat(CXB,CYB,19.1-th,s,s,78,-52),**k); S.sprite_m(S.cJ,mat(CXB,CYB,0,s,s,144,129),**k)
    for n in('handL','handR'): S.sprite_m(os.path.join(S.fool.dir,S.fool.parts[n]['img']),M['M'][n],edge=.9,bright=.96,contrast=1.04,shadow=.45,shadow_blur=8,shadow_off=(5,8))
GR={}
def grip(S,th):
    """both arms are solved so that each fist closes round the middle of its leg"""
    if th in GR: return GR[th]
    P_=S.fool; CXB=CXB_(th); a=math.radians(th); d=(.50*CLB,.67*CLB); tg={'handL':(CXB-d[1]*sin(a),CYB+d[1]*cos(a)),'handR':(CXB+d[0]*sin(a),CYB+d[0]*cos(a))}
    q=dict(torso=-7,head=2,armL=12,foreL=95,armR=30,foreR=70,crest=6,legL=8,legR=-8)
    for h,A,Fo in(('handL','armL','foreL'),('handR','armR','foreR')):
        def err(v): M=P_.solve(BP['x'],BP['y'],BP['h'],{**q,A:(v[0],SHR if A=='armR' else 0,0),Fo:v[1]},seed=4,jitter=0); x,y=P_.point(M,h,*P_.parts[h]['pivot']); return math.hypot(x-tg[h][0],y-tg[h][1])
        v=[q[A],q[Fo]]; e=err(v); st=24.
        while st>.2:
            b=min(((err([v[0]+i*st,v[1]+j*st]),[v[0]+i*st,v[1]+j*st]) for i in(-1,0,1) for j in(-1,0,1)),key=lambda z:z[0])
            if b[0]<e-1e-3: e,v=b
            else: st*=.5
        q[A],q[Fo]=(v[0],SHR if A=='armR' else 0,0),v[1]
    M=P_.solve(BP['x'],BP['y'],BP['h'],q,seed=4,jitter=0); w=lambda n:math.degrees(math.atan2(M[n][1,0],M[n][0,0]))
    q['handL']=(th+HL-w('handL')+0.); q['handR']=(-th+HR-w('handR')+0.)
    GR[th]=dict(pose=q,M=P_.solve(BP['x'],BP['y'],BP['h'],q,seed=4,jitter=0)); return GR[th]
HL,HR,SHR=0.,0.,-52.
# ---- miracle 2: bread ----
LX,LY=0,196
def pile(n,row=9):
    """places of n loaves in a heap that grows like a pyramid of cannon balls"""
    q=[]; y=0
    while len(q)<n:
        for i in range(row): q.append(((i-(row-1)/2)*50,-y*37,row))
        row=max(1,row-1); y+=1
    return q[:n]
def bread(S,t):
    p=step(t)
    if t>=9.5: return
    def one(i,x,y,w,rot=0,**k): S.sprite(S.loaf[i%27],x,y,w=w,rot=rot,shadow=.38,shadow_blur=6,shadow_off=(3,6),**k)
    q=p-POP2
    if NOW['s']=='A': one(12,LX+80,LY-62,70); return                      # beside his feet
    if q<0: one(12,LX,LY-34+(-2 if int(p*8)%2 and p>4.7 else 0),92,rot=0 if p<4.7 else 2*(-1)**int(p*8)); return
    n=int(round(q*8))
    for i,(x,y,w,r,g,sy) in enumerate(HEAP):
        if g<=n: one(i*7+12,x,y,w,rot=r,sy=sy,flip=i%2==1)
def heap():
    """a real heap: it lies on the lid, runs over and comes to rest on the ground round the stump. Top row first, each lower row in front of it. (x,y,width,turn,the pose in which it is there,squash)"""
    q=[]; k=0
    for r,(y,hw,g) in enumerate(((66,34,2),(98,72,1),(130,104,1),(164,132,0),(200,160,1),(236,186,2),(272,208,2),(308,232,3),(344,256,3),(380,282,3),(412,300,3))):
        m=max(2,int(round(2*hw/58))+1)
        for i in range(m):
            k+=1; x=-hw+2*hw*i/(m-1)+rnds(-9,9,k,'hx'); g_=g+(1 if r==3 and abs(x)>60 else 0); q.append((x,y+rnds(-7,7,k,'hy')+14*(abs(x)/max(hw,1))**3,rnds(66,86,k,'hw'),rnds(-32,32,k,'hr'),g_,rnds(.84,1.1,k,'hs')))
    return q
HEAP=heap(); FT=POP2+.75          # from here the heap shoots up
def fountain(S,t,front):
    """loaves shoot out of the top of the heap, up out of the picture, and come down among the people, one after the other"""
    p=step(t)
    if p<FT: return
    for i in range(44):
        t0=FT+.125*int(i*.24); T=1.15+.25*rnd(i,'fT'); u=(p-t0)/T; d=1 if i%2 else -1
        if u<0 or (i%3==0)!=front: continue
        x0=d*rnds(96,150,i,'f0'); x1=d*(rnds(330,960,i,'f1')); gy=rnds(452,512,i,'fg') if front else rnds(352,378,i,'fg'); w=rnds(62,82,i,'fw')*(1.12 if front else .92); ph=-rnds(560,760,i,'fh'); y0=110.
        if u<1: y=y0+(gy-y0)*u+4*ph*u*(1-u); x=x0+(x1-x0)*u; rot=360*u*d*rnds(.4,1.1,i,'fr')
        else: v=(u-1)*T; b=max(0,1-v/.4); y=gy-46*b*abs(sin(v*10)); x=x1+26*(1-b)*d; rot=rnds(-25,25,i,'fz')+50*b; ground(S,x,gy+w*.30,w*.9,10,.3)
        S.sprite(S.loaf[i%27],x,y,w=w,rot=rot,flip=rnd(i,'ff')<.5,sy=rnds(.8,1.12,i,'fs'),shadow=.34,shadow_blur=8,shadow_off=(5,9))
def ghosts(S,t):
    """the pale far-off flakes of the manna page"""
    p=step(t); q=p-POP2-.6
    for i in range(46):
        u=(q*rnds(.28,.4,i,'v')+rnd(i,'0')); 
        if q<=0 or t>=8.1: continue
        y=-560+((u%1.)*900); S.sprite(S.loaf[i%27],rnds(-1100,1100,i,'gx'),y,w=rnds(34,50,i,'gw'),rot=90*u+i*40,z=1500,opacity=.62*min(1,q*2),flat=.62,flatcol=(.55,.66,.86))
def rain(S,t,front):
    p=step(t); t0=POP2+.875
    if p<t0: return
    for i in range(118):
        fr=i%3==0; land=rnd(i,'l')
        if t>=CUT and (i%4 or i>76): continue
        w=rnds(58,76,i,'w')*(1.18 if fr else .9); gy=rnds(455,520,i,'g') if fr else rnds(345,372,i,'g')
        if i<40:       # the heap goes up like a fountain ...
            a=rnds(-1,1,i,'a'); x0,y0=LX+a*150,LY-90; x1=a*1000+rnds(-60,60,i,'x'); T=2.1+.4*rnd(i,'T'); u=(p-t0)/T; ph=-rnds(600,860,i,'h')
        else:          # ... and it keeps coming out of the clouds
            x1=rnds(-960,960,i,'x'); x0=x1+rnds(-50,50,i,'q'); y0=-560; T=1.0+.25*rnd(i,'T'); u=(p-t0-1.-(i-40)*.026)/T; ph=0
        if u<0: continue
        if u<1: y=y0+(gy-y0)*u+4*ph*u*(1-u) if i<40 else y0+(gy-y0)*u*u; x=x0+(x1-x0)*u; rot=360*u*(1 if rnd(i)<.5 else -1)*rnds(.4,1.2,i,'r')
        else:
            v=(u-1)*T; b=max(0,1-v/.45); y=gy-60*b*abs(sin(v*10)); x=x1+30*(1-b)*(1 if rnd(i)<.5 else -1); rot=rnds(-25,25,i,'z')+60*b
        if t>=CUT and -500<x<-90: continue
        if i>92 and x1>560 and t<CUT: continue          # the last loaves do not fall beside the house
        if (fr and not(abs(x)<150 and y<130))!=front: continue      # never in front of the Fool
        if u>=1: ground(S,x,gy+w*.30,w*.9,10,.3)
        S.sprite(S.loaf[i%27],x,y,w=w*(rnds(.78,1.12,i,'ww') if t<CUT else 1.),rot=rot,**(dict(flip=rnd(i,'f')<.5,sy=rnds(.8,1.15,i,'sy')) if t<CUT else {}),shadow=.34,shadow_blur=8,shadow_off=(5,9))      # after the cut they lie as scene 06 has them
def eaters(S,t,front):
    """people of the Regensburg manna page itself"""
    p=step(t)
    if t>=CUT: return
    if front:
        # they are there from the first moment of the shot: he looks for crumbs on the ground, she has the last crust
        if NOW['s']!='C': return
        wk=t>=POP2+.875; X=-430; ground(S,X+10,506,230,20); S.sprite(S.c_bender,X,510,h=262,anchor=(.5,1),rot=2.5*(1 if int(p*4)%2 else -1) if wk else 2,**SH)
        X=520; ground(S,X-15,506,180,20); S.sprite(S.c_pair,X,512,h=400,anchor=(.5,1),rot=1.2*(1 if int(p*3)%2 else -1) if wk else 0,**SH)
# ---- miracle 3: the house puts its hat on ----
def footing(S,p,E=None,X0=549.,X1=1004.,at=None,n=64,key='footing',big=1.):
    """stones of a footing and grass along the lower edge: the house stands in the earth, and the edge is no longer a hull"""
    import skia; r=np.random.RandomState(9); E=E or [(96,640),(112,650),(330,746),(545,818),(770,828),(985,800),(1000,790)]; pt=lambda u:(float(np.interp(u,[a for a,_ in E],[b for _,b in E])))
    def f(c):
        P=lambda col,w=0:skia.Paint(AntiAlias=True,Color=skia.Color(*col),Style=skia.Paint.kStroke_Style if w else skia.Paint.kFill_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap)
        def blob(x,y,a,b,col):
            q=skia.Path(); n=9; z=[(x+a*math.cos(k*2*pi/n)*r.uniform(.86,1.1),y+b*math.sin(k*2*pi/n)*r.uniform(.86,1.1)) for k in range(n)]; q.moveTo((z[-1][0]+z[0][0])/2,(z[-1][1]+z[0][1])/2)
            for k in range(n): m=z[(k+1)%n]; q.quadTo(*z[k],(z[k][0]+m[0])/2,(z[k][1]+m[1])/2)
            q.close(); c.drawPath(q,P(col)); c.save(); c.clipPath(q,True); c.drawCircle(x+a*.35,y+b*.75,a*.95,P((60,38,22,70))); [c.drawLine(x+a*(.1+.25*k),y+b*.9,x+a*(.35+.25*k),y+b*.1,P((52,34,22,130),1.1)) for k in range(3)]; c.restore(); c.drawPath(q,P((44,28,18,235),2.2))
        u=E[0][0]-4.
        while u<X1: a=r.uniform(13,25)*big; u+=a*.92; g=r.uniform(-14,14); blob((u-X0)*HS,(pt(u)+2-800)*HS+r.uniform(-2,3),a*HS*1.05,r.uniform(9,14)*HS*1.15*big,(int(168+g),int(140+g),int(98+g*.7),255)); u+=a*.72
        for k in range(n):
            u=r.uniform(E[0][0],X1); x,y=(u-X0)*HS,(pt(u)+14-800)*HS
            for j in range(r.randint(3,6)): h=r.uniform(9,22); d=r.uniform(-9,9); q=skia.Path(); q.moveTo(x+j*2.2,y+3); q.quadTo(x+j*2.2+d*.2,y-h*.6,x+j*2.2+d,y-h); c.drawPath(q,P((70,78,30,235) if r.rand()<.6 else (120,104,44,235),1.9))
    S.draw2d(f,x=(at or (HX,HY))[0],y=(at or (HX,HY))[1],w=760,h=260,key=key)
def housem(cx,by,s,sx,sy,rot,pad=0): return mat(cx,by,rot,s*sx,s*sy,549+pad,800+pad)
def hshadow(S,p):
    """the sun stands behind it on the left: the house throws a real shadow to the right and towards us"""
    import skia; q=p-POP3; i=int(round(q*8)); air=q>=0 and i==2; pt=lambda u,v:((u-549)*HS,(v-800)*HS)
    def f(c,k):
        for pts,bl,al in(([(112,650),(430,690),(966,740),(1010,800),(1215,842),(1150,914),(930,948),(690,934),(500,890),(300,812),(108,694)]+([] if not air else [(100,680),(430,700),(980,740)]),7,118),([(112,648),(330,744),(545,816),(770,826),(972,798),(990,812),(772,852),(548,842),(326,766),(112,668)],3,0 if air else 190)):
            z=skia.Path(); P=[pt(*a) for a in pts]; z.moveTo(*P[0]); [z.lineTo(*a) for a in P[1:]]; z.close(); c.drawPath(z,skia.Paint(AntiAlias=True,Color=skia.Color(0,0,0,int(al*k)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,bl)))
    S.draw2d(lambda c:f(c,.85 if air else 1.),x=HX+(26 if air else 0),y=HY+(8 if air else 0),w=1400,h=520,key=('hsh',air))
LEAN=2.6              # the broken house leans on the man
def house(S,t):
    """before: broken, leaning, it rains in. ROOF: a whole roof hangs over it, still, 0.75 s. SIT3: the roof is on"""
    p=step(t); q=p-POP3; k=dict(shadow=.42,shadow_blur=16,shadow_off=(8,10)); hshadow(S,p); i=int(round(q*8)); j=int(round((p-SIT3)*8)); LX_=HX+300; lean=lambda a:mat(LX_,HY,a,1,1,0,0)@mat(HX-LX_,0,0,HS,HS,549,800)
    if q<-.01: S.sprite_m(S.hleak,lean(LEAN),**k); return
    if j<0:
        S.sprite_m(S.house_bald,lean(LEAN),**k); y=(-196,-214,-206)[min(i,2)] if j<-1 else -96
        S.sprite_m(S.c_roof,housem(HX+(6,-4,0)[min(i,2)],HY+y,HS*(.9 if i==0 else 1.),1,1,(-5,3,0)[min(i,2)] if j<-1 else 2,10),shadow=.35,shadow_blur=20,shadow_off=(10,40),rim=.2); return
    sx,sy=((1.05,.90),(.98,1.04),(1.,1.))[min(j,2)]; S.sprite_m(S.hdone,housem(HX,HY,HS,sx,sy,0),**k)
    if j<3:      # dust
        v=j/8+.05; r=np.random.RandomState(4); n=40; X=HX+r.uniform(-290,290,n)*(1+v*.8); Y=HY+6-r.uniform(0,60,n)*v*2; S.points(np.stack([X,Y],1),r.uniform(40,110,n)*(1+v),(.86,.76,.56,.30*(1-v/.5)))
def leak(S,t,front):
    """one dark cloud stands over the hole and rains into the house and on the man: the need. The circle is drawn round it, and where it was hangs the roof"""
    p=step(t)
    if p>=POP3-.01: return
    import skia; k=int(round(p*8))%4; x0=HX+130; top=HY-560
    if not front:
        r=np.random.RandomState(5); D=[(r.uniform(-190,210),r.uniform(0,1),r.uniform(56,90)) for _ in range(120)]
    else:
        r=np.random.RandomState(8); D=[(r.uniform(205,330),r.uniform(0,1),r.uniform(56,90)) for _ in range(26)]
    def f(c):
        for x,u,l in D:
            H=470 if not front else 600; y=((u+k*.25)%1)*H+70; e=min(y+l,H+70); X=x-y*.10
            for w,col in((6.5,(16,26,56,210)),(3.4,(206,224,240,255))): c.drawLine(X,y-300,X-(e-y)*.10,e-300,skia.Paint(AntiAlias=True,Color=skia.Color(*col),StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap))
    S.draw2d(f,x=x0,y=top+300,w=900,h=1000,key=('leak',front,k))
    if front:                   # and in front of the bare rafters, down into the house
        r2=np.random.RandomState(12); E_=[(r2.uniform(0,1),r2.uniform(0,1),r2.uniform(44,70)) for _ in range(34)]
        def g(c):
            q=skia.Path(); q.addPoly([skia.Point(-82,-120),skia.Point(118,-120),skia.Point(118,92),skia.Point(-40,92),skia.Point(-82,20)],True); c.clipPath(q,True)
            for x,u,l in E_:
                y=((u+k*.25)%1)*300-170; X=-90+215*x
                for w,col in((5.4,(16,26,56,200)),(2.8,(206,224,240,255))): c.drawLine(X,y,X-l*.10,y+l,skia.Paint(AntiAlias=True,Color=skia.Color(*col),StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap))
        S.draw2d(g,x=HX+146,y=HY-268,w=300,h=300,key=('leakin',k))
    if front: S.sprite(S.p_cloud0,x0+66,top+4+3*sin(p*2),w=820,sy=.86,anchor=(.5,.5),bright=.62,sat=.35,tint=(.92,.97,1.10),shadow=.45,shadow_blur=14,shadow_off=(6,14))
def wow(S,P_,M,im,k,**kw): S.sprite_m(im,M['head']@np.diag([1/k,1/k,1.]),edge=.85,**kw)      # the builder's own head, eyes and mouth wide open (bake_solid.py)
MANX=HX+418
def builders(S,t):
    """one man, bent under the beam for his broken roof, in the rain. The roof hangs in the air: he starts back and gapes, the beam slides off his shoulder; held to the end"""
    p=step(t); i=int(round((p-POP3)*8)); x=MANX+(0 if i<0 else 8 if i<1 else 16); y=476; kw=dict(SH)
    pose=dict(legL=-12,legR=14,torso=9,head=13,beam=-5) if i<0 else dict(legL=-10,legR=8,torso=-7,head=-15,root=(0,0,-12)) if i<1 else dict(legL=-8,legR=8,torso=-9,head=-14)
    M=S.b2.solve(x,y,392,pose,True,seed=7,t=t)
    for n in('legL','legR'): h_,w_=S.b2.px[n]; X,Y=S.b2.point(M,n,w_*.5,h_*.97); ground(S,X,y+3,96,17,.62)
    if i>=1: X,Y,r=((x-150,y-150,-16),(x-170,y-16,3),(x-170,y-6,0))[min(i-1,2)]; ground(S,X,y+6,400,16,.4*(i>1)); S.sprite(os.path.join(S.b2.dir,'beam.png'),X,Y,w=430,rot=r,flip=True,**kw)
    M=S.b2.draw(x,y,392,t=t,pose=pose,flip=True,seed=7,hide=() if i<0 else ('beam','head') if i>=1 else ('head',),**kw)
    if i>=0: wow(S,S.b2,M,S.c_b2_wow,1.5,**kw)
# ---- the crown ----
CX,BY,BH=286,506,476
def bearer_draw(S,k,x,y,t,pose,pair): P_=pair[k]; return P_,P_.draw(x,y,BH,t=t,pose=pose,face='calm',hide=('crown',),flip=bool(k),seed=(21,22)[k],**SH)
def people(S,x,y,front,k=1.,a=0,floor=None):
    """raised arms of the people under the crown: two behind it, two that hold it by the rim. x,y = middle of the crown"""
    for i,dx,dy,r in(((2,-15,50,-5),(3,17,50,6)) if not front else ((0,-25,50,2),(1,36,49,-3))):
        q=S.pp[i]; sc=.172*k; hh=q['size'][1]; v1=1. if floor is None else min(1.,(floor-(y+dy*k)+q['wrist'][1]*sc)/(hh*sc))      # floor: nothing of the arms below the back of the woman who hides them
        S.sprite(S.ppi[i],x+dx*k,y+dy*k,scale=.172*k,anchor=(q['wrist'][0]/q['size'][0],q['wrist'][1]/q['size'][1]),rot=r+a,crop=(0,0,1,v1),shadow=.38,shadow_blur=8,shadow_off=(5,8))
CROWN_E=13.75          # the two men lift the crown
def bearers(S,t,front=True,M=None):
    """M: the hands of the people hold the crown up to him, and sink when he has it. E: far off, the same hands. L: the two of them kneel, as scene 06 has them"""
    s=NOW['s']; p=step(t)
    if s in 'EL' and front:         # two men on their knees, hands up to him. The crown comes up between their hands
        T=old(t); n=int(round((p-CROWN_E)*8))
        if s=='E' and n>=0: S.sprite(FO+'motley/crown.png',294,(250,116,16,28)[min(n,3)],w=200,glint=.25+.9*math.exp(-abs(t-CROWN_E-.4)*5),edge=.85,shadow=.4,shadow_blur=9,shadow_off=(5,9))
        for k,X in enumerate((CX-143,CX+123)): ground(S,X,BY-2,230,22,.42); bearer_draw(S,k,X,BY,T,dict([(('armR','armL')[k],-34)],torso=-5,head=8),(S.cp,S.co))
    if s=='M':
        n=int(round((p-M0-.125)*8)); up=(300,120,-5,0)[min(max(n,0),3)]
        if p>=GRIPS['lift']-.01: up=(4,26,44,44)[min(3,int(round((p-GRIPS['lift'])*8)))]          # the empty hands stay up: they adore
        if up<250 or p<M0+1: people(S,OFF[0],OFF[1]+up,front)
        if front and M is not None and GRIPS['hold']-.03<=p<GRIPS['lift']-.03: S.sprite_m(os.path.join(S.big.dir,'a_hold.png'),M['a_hold'],edge=.85,shadow=.3,shadow_blur=6,shadow_off=(3,6))       # his hand lies over theirs
def kneelers(S,t):
    """the nearest row: backs and shoulders, they hide his feet"""
    p=step(t); s=NOW['s']
    if t<CUT or s in 'MX': return
    for im,x,y,h,d,f in((S.c_blueman,-600,545,330,.25,True),(S.c_backred,0,566,412,.5,False)):
        if s=='F' or s=='E' and f: continue
        S.sprite(im,x,y+(34 if s=='E' and f is False else 0),h=h,anchor=(.5,1),flip=f,rot=.8*sin(p*1.3+x) if s=='L' else 0,**SH)
MK=1.5; MX=-262.; BX,BYM,BHM=-388.,292.,700.
def marotte(S,t):
    """E: she stands by the barrel and is proud of him. F: large, near us, at the left; she beams up at him; one change: her smile falls. L: alone by the barrel"""
    s=NOW['s']; T=old(t); y=506.
    if s in 'CEL':
        X=-588. if s=='C' else MX; lean,hd,f=(4,-7,'sad') if s=='L' else (-6,-10,'happy'); ground(S,X+6,y+3,120,14,.45)
        S.mar.draw(X,y,250*MK,t=T,pose=dict(root=(lean,0,0),head=hd,earL=-6,earR=6,crest=12 if s=='L' else -8),face=f,flip=True,seed=12,rim=.2,**SH)
    if s=='F':
        n=int(round((step(t)-FALLS)*8)); G=[(6,0,-12,-14,0,'delight',{'eyes':'right','brows':'up'}),(6,1,-11,-11,8,'calm',{'eyes':'right','brows':'up'}),(7,2,-10,-6,22,'calm',{'eyes':'right','brows':'sad','mouth':'flat'}),(8,4,-8,0,38,'sad',{'eyes':'right','brows':'sad','mouth':'frown'})]
        dx,dy,lean,hd,ea,f,sw=G[0 if n<0 else min(3,n+1)]
        S.marB.draw(BX+dx,BYM+dy,BHM,t=F0,pose=dict(root=(lean,0,0),head=hd,earL=-6+ea,earR=6-ea,crest=-8-ea*.6,thread=30+ea*.5),face=f,swap=sw,flip=True,seed=12,rim=.05,z=0,shadow=.5,shadow_blur=18,shadow_off=(14,18))
FALLS=F0+.5
GREY='uniform float K; vec4 image(vec2 p){ float d=length((p-vec2(0.,.07))*vec2(1.,1.)); float a=smoothstep(.55,1.25,d); return vec4(mix(vec3(1.),vec3(.62,.70,.82),a*K),1.); }'
GLOW='uniform vec2 L; uniform float K; vec4 image(vec2 p){ float d=length(p-L); vec3 c=vec3(1.0,.80,.42)*K*(.16*exp(-d*d*1.1)+.05); return vec4(c,1.); }'
def light(S,t):
    """before the sun wakes the square is grey and cold; then warm light from the top"""
    k=1-ramp(t,POP1,POP1+.5)
    if k>.01: S.shader(GREY,dict(K=float(k)),blend='mul',res=.5)
    x,y,s=sunpos(t); X,Y=S.project(x,y,3000); S.shader(GLOW,dict(L=(X/540,-Y/540),K=float(1-k)*(.35+.65*ramp(t,2.2,3.2))*(1. if t<CUT else .45*dim())),blend='add',res=.5)
SHADE='vec4 image(vec2 p){ return vec4(.02,.025,.09,.12+.42*smoothstep(-.35,.45,p.x)); }'
def shade(S): S.shader(SHADE,{},res=.5)
def draw(S,t):
    s=seg(t); NOW.update(t=t,s=s); o=old(t); x,y,zm=cam(t); S.camera(x,y,0,zm); S.post.update(paper=.34,vig=.32,sat=1.06,contrast=1.11,bloom=.35)
    if s=='B': closeup(S,t); return light(S,3.6)
    sky(S,o); clouds(S,o) if s=='A' else None; town(S,o); birds(S,o); M=None
    if s in 'AC':
        folk(S,o,(0,400)); fountain(S,o,False) if s=='C' else None; M=fool(S,t) if s=='C' else None; tub(S)
        footing(S,o,E=[(-148,694),(-28,756),(76,790),(112,790),(144,756)],X0=0.,X1=140.,at=(0,GY-8),n=22,key='tubfoot',big=.8)
        burst(S,LX,LY-34,104,o,POP2) if s=='C' else None; bread(S,o); M=fool(S,t) if s=='A' else M; folk(S,o,(400,999)); fountain(S,o,True) if s=='C' else None; marotte(S,t) if s=='C' else None
    elif s=='D':
        leak(S,o,False); burst(S,HX+60,HY-470,262,o,POP3); house(S,o); footing(S,o); folk(S,o,(0,400)); rain(S,9.9,False); folk(S,o,(400,999)); rain(S,9.9,True); builders(S,o); leak(S,o,True); M=fool(S,t) if t>=WALK0-.01 else None
    elif s=='F':          # he and she, nobody else; the light is on her
        M=fool(S,t); shade(S); marotte(S,t)
    else:
        folk(S,o,(0,400)); rain(S,o if s in 'EL' else 11.9,False)
        if s!='M': tub(S)
        if s=='E': footing(S,o,E=[(-148,694),(-28,756),(76,790),(112,790),(144,756)],X0=0.,X1=140.,at=(0,GY-8),n=22,key='tubfoot',big=.8)
        frame(S,t); bearers(S,t,False) if s!='L' else None; M=fool(S,t); folk(S,o,(400,999)); rain(S,o if s in 'EL' else 11.9,True); kneelers(S,o); marotte(S,t); bearers(S,t,True,M)
    light(S,o)
    # the circles, last: light lies on everything
    sx,sy,sc=sunpos(o); q=t-(POP1-.625)
    if s=='A' and M is not None and t<TBL-.01:          # the gold that shines out of his eyes since the cave; it goes when he shuts them
        P_=S.fool; e=S.tex(os.path.join(P_.dir,P_.parts['eyes']['img'])).size; k=(1.-.15*(int(step(t)*8)%2))*min(1.,1.3/cam(t)[2]**1.35)
        for u in(.24,.76): X,Y=P_.point(M,'eyes',e[0]*u,e[1]*.5); S.points([[X,Y],[X,Y]],[[24,24],[8,8]],[(1.*k*.5,.70*k*.5,.2*k*.5,1),(1.*k*.4,.85*k*.4,.4*k*.4,1)],blend='add')
    if s=='A':
        if q<.35: ring(S,sx,sy,330*sc,1.,(1.+.35*ramp(t,.1,.5))*(1-ramp(q,0,.35)),0,z=3000)
        flash(S,sx,sy,430*sc,.55*math.exp(-max(0,q)*7)*(q>=0),z=3000)
    if s=='C':
        u=t-BREAD; spoke(S,t,LX,LY-34,104,*CR0,0,M)
        if t>CR0[0]-.03 and u<.25: ring(S,LX,LY-34,104,ramp(t,*CR0,ease=lin),1-ramp(u,0,.25),1.*(t<CR0[1]+.02))
        flash(S,LX,LY-40,150,math.exp(-max(0,u)*8)*(u>=0))
    if s=='D':
        u=t-ROOF; spoke(S,t,HX+60,HY-470,262,*CR1,0,M)
        if t>CR1[0]-.04 and u<.3: ring(S,HX+60,HY-470,262,ramp(t,*CR1,ease=lin),1-ramp(u,0,.3),1.*(t<CR1[1]+.02))
        flash(S,HX+60,HY-470,260,.8*math.exp(-max(0,u)*8)*(u>=0))
