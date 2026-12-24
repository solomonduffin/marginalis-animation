"""s05 MIRACLES, 16 s. Circle, pause, pop, reaction, three times; then the crown.
0-4 the sleeping sun wakes; 4-6.9 one loaf becomes forty; 7-9.2 the crooked house puts its roof on; 9.5-10.25 he twirls and draws the circle round HIMSELF;
10.25 (cut on the flash of that circle) he stands on the barrel, they kneel; 11.125 (cut) low and close: the Marotte, big, looks up at him, he glances down, turns away to the crown and never looks back;
13.5 (cut) very close, his head in the middle of the sun: the crown is on, his hand at its rim; 14.0 it tips, 14.125 slides, 14.25-15.0 it sits over his eyes, he gropes with an open hand, 15.0 the fingers hook under the rim, 15.125 crowned; 15.4 out to the wide.
The house has its own clock th = t+SH3 (pop 8.875, sits 9.25 on that clock)."""
import os,sys; H0=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H0); sys.path.insert(0,os.path.join(os.path.dirname(H0),'t_villagers'))
from kit import *
from kit.puppet import mat
import numpy as np, math
from kit.hands import fists
from moves import *; from crowd import Crowd,TOWN
DUR=16.; C='assets/cut/s05/'; P='assets/plates/s05/'; K='assets/cut/cast/'; FO='assets/cut/fool/'; P2='assets/plates/s02/'; C2='assets/cut/s02/'
sin,cos,pi=math.sin,math.cos,math.pi; lin=lambda u:u
POP1,POP2,POP3,SIT3=1.125,4.875,8.875,9.25          # POP3 and SIT3 on the clock of the house
SH3=.75; CUT=10.25; T1=11.125; CR=13.5; UPP=15.125; TO=15.4; OUT=.42; R1=(.35,.85); BL=CR+.75; FX,FY=2010.,440.                 # the house clock runs .75 s ahead; the match cut; the two-shot; the close-up; the crown pushed up; out to the wide; where he stands at the house
GY=392.; HX=1410.; HY=398.; HS=.70                   # ground at the tub; the house
SH=dict(shadow=.40,shadow_blur=9,shadow_off=(5,7))
def age(a,w,k=.85):
    """the pale cut edge of a paper figure, w pixels wide, turns the brown of old paper. In the picture itself, so that scene 06's sheets have it too"""
    import cv2
    a=np.asarray(a).copy(); m=a[...,3]; c=a[...,:3].astype(np.float32); d=cv2.distanceTransform((cv2.copyMakeBorder(m,1,1,1,1,cv2.BORDER_CONSTANT,value=0)>90).astype(np.uint8),cv2.DIST_L2,3)[1:-1,1:-1]; hi,lo=c.max(-1),c.min(-1); sm=lambda x,p,q:(lambda u:u*u*(3-2*u))(np.clip((x-p)/(q-p),0,1))
    f=sm(c@np.array([.299,.587,.114],np.float32)/255,.40,.62)*(1-sm((hi-lo)/np.maximum(hi,1),.36,.64))*(1-sm(d,w*.75,w*1.5))*k; a[...,:3]=np.clip(c*(1+(np.array([.50,.385,.29],np.float32)-1)*f[...,None]),0,255).astype(np.uint8); return a
class Aged:
    """stands between the crowd and the stage: every person it cuts out gets the aged edge"""
    def __init__(s,S): s.S=S
    def __getattr__(s,n): return getattr(s.S,n)
    def tex(s,a,key=None): return s.S.tex(age(a,max(3.,a.shape[0]*.0125)),key=('s05aged',)+tuple(key or ()))
def setup(S):
    from PIL import Image; old=lambda f,w:S.tex(age(Image.open(f).convert('RGBA'),w),key=('s05aged',f))
    S.fool=fists(S,Puppet(S,FO+'motley')); S.big=fists(S,Puppet(S,C+'fool_big'),left=False); S.big.parts['handR']['img']='handR_calm.png'; S.mar=Puppet(S,FO+'marotte_short'); S.marB=Puppet(S,C+'marotte_big'); S.b1=Puppet(S,K+'builder1_rig'); S.b2=Puppet(S,K+'builder2_rig'); S.cp=Puppet(S,K+'crown_bearer_pink'); S.co=Puppet(S,K+'crown_bearer_orange'); S.cpB=Puppet(S,C+'bearer_pink'); S.coB=Puppet(S,C+'bearer_orange')
    S.crowd=Crowd(Aged(S),TOWN,seed=5); S.loaf=[S.tex(C+f'loaf{i}.png') for i in range(27)]; S.birds=[S.tex(C+f'bird{i}.png') for i in range(1,8)]
    for n in('sky','ground','cloud','cloud0','cloud1','cloud2','hut','chapel','tree'): setattr(S,'p_'+n,S.tex(P+n+'.png'))
    for n in('sun2q_asleep','sun2q_awake','b1_wow','b2_wow','sun2_awake','sun2_asleep','sun2_happy','sun2_disc','sun2_ring','sun2_rays','palace'): setattr(S,'c_'+n,S.tex(C+n+'.png'))
    for n,w in(('tub_lid',6),('sad',7),('bender',7),('pair',7),('backred',7),('blueman',7)): setattr(S,'c_'+n,old(C+n+'.png',w))
    S.c_roof=S.tex(C+'h2_roof.png'); S.house_bald=S.tex(C+'h2_bald.png'); S.banner=old(K+'trumpet_banner.png',6)
    S.hhalf=S.tex(C+'h2_half.png'); S.hdone=S.tex(C+'h2_done.png'); S.far=S.tex(P2+'far.png')
# ---- camera ----
TWO=(-138.,-60.,1.80); CLOSE=(13.,-279.,4.1); HEAD=(13.,-283.); RESTC=(HX+172.,86.,1.30)     # low and close behind the Marotte; and the joke with the crown, in a frame that does not move; the middle of his head there
def cam(t):
    if t>=TO:       # out again about one fixed point, so that the crown never leaves the picture
        z=CLOSE[2]**(1-smooth(clamp((t-TO)/OUT))); w=(z-1)/(CLOSE[2]-1)*CLOSE[2]/z; return CLOSE[0]*w,CLOSE[1]*w,z
    if t>=CR: return CLOSE
    if t>=CUT: return keys(t,[(CUT,(0,-130,1.35)),(CUT+.12,(0,-130,1.35)),(10.9,(-14,50,1.08)),(T1-.001,(-15,51,1.09)),(T1,TWO),(CR,TWO)])
    return keys(t,[(0,(0,-290,1.)),(1.25,(0,-290,1.)),(3.1,(0,0,1.)),(3.55,(0,0,1.)),(4.15,(0,92,1.5)),(5.1,(0,84,1.54)),(5.8,(0,56,1.27)),(6.6,(0,54,1.32)),(6.85,(0,54,1.32)),(7.37,(HX+60,14,1.10)),(8.12,(HX+62,12,1.10)),(8.68,RESTC),(9.5,RESTC),(9.98,(FX,FY-310,1.35)),(CUT,(FX,FY-310,1.35))])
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
LID=150.                 # the lid of the barrel, where his toes first touch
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
def sunpos(t):      # at-rest place at z 3000; it leaves room for the Fool
    if t>=CR:       # his head is its middle, whatever the camera does; at the end it stands where scene 06 begins
        cx,cy,z=cam(t); u=smooth(clamp((t-TO)/OUT)); hx,hy=HEAD[0]*(1-u),HEAD[1]+(-236-HEAD[1])*u; k=1-1600/4600; return hx-cx*k,hy-cy*k,math.exp(math.log(462)*(1-u)+math.log(231)*u)/z/330
    return keys(t,[(0,(0.,-141.,1.)),(1.25,(0.,-141.,1.)),(2.7,(0.,-345.,.60)),(3.4,(0.,-345.,.60)),(4.2,(250.,-318.,.48)),(5.0,(250.,-318.,.48)),(5.8,(262.,-300.,.50)),(6.85,(262.,-300.,.50)),(7.35,(-40.,-322.,.60)),(CUT-.01,(-40.,-322.,.60)),(CUT,(0.,-236.,.70)),(T1-.001,(0.,-236.,.70)),(T1,(104.,-197.,.70)),(CR,(104.,-197.,.70))])
def dim(t):
    """while the crown sits over his eyes his sun goes dull; it comes back with them"""
    p=step(t); return 1. if p<BL-.05 or p>=UPP-.05 else .82 if p<BL+.1 else .64
def sky(S,t):
    p=11.75 if T1<=t<CR else CR if CR<=t<TO else step(t); S.sprite(S.p_sky,240,-930,w=4350,sy=1.30,anchor=(.5,0),z=3200,bright=.66,sat=1.16)
    if t>=POP1+1.: bank(S,t)
    x,y,s=sunpos(t); r=330*s; wake=p>=POP1; q=p-POP1; pul=1+(.10*math.exp(-q*4)*cos(q*9*pi/2) if wake else .008*sin((p-.375)*2)); rot=0 if not wake else 3*(1 if int(p*4)%2 else -1)
    k=2. if t<CUT else 1.; dm=dim(t); DK=dict(bright=dm,sat=.4+.6*dm) if dm<1 else {}
    if wake: S.points([[x,y],[x,y]],[[r*5.2]*2,[r*3.2]*2],[(.55,.42,.16,.34),(.7,.55,.22,.35)],z=3000,blend='add')
    if wake: S.sprite(S.c_sun2_rays,x,y,scale=r/660*min(1,.70+q*2.4)*(1.+.02*(int(p*4)%2)),rot=11.25*(int(p*4)%2),z=3000,shadow=.3,shadow_blur=9,shadow_off=(4,7),glint=.25*dm,**DK)      # they turn on the pose
    im=S.c_sun2_disc if t>=CUT else S.c_sun2_asleep if not wake else (S.c_sun2_awake if q<.75 or int(t*8)%37==0 else S.c_sun2_happy)
    fk=dict(scale=r/1320*k*pul,rot=rot*.5*(t<CUT),z=3000,**(dict(tint=(.66,.64,.70),sat=.8,contrast=.9) if not wake else DK)); S.sprite(im,x,y,**fk); qu=1-ramp(t,2.1,2.9)
    if qu>0: S.sprite(S.c_sun2q_awake if wake else S.c_sun2q_asleep,x,y,opacity=qu,**{**fk,**(dict(bright=.80,sat=1.05) if wake else {})})          # as long as he hangs before it the face keeps quiet
    S.sprite(S.c_sun2_ring,x,y,scale=r/660*pul,z=3000,shadow=.30,shadow_blur=8,shadow_off=(4,6),glint=.3*dm+(1.1*math.exp(-(t-UPP)*4) if t>=UPP else 0),**(dict(tint=(.86,.86,.90)) if not wake else DK))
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
    if p>=7.35: return
    yb=keys(p,[(0,-505),(1.6,-505),(2.6,-700),(4.9,-700),(5.75,-322),(6.85,-330),(7.35,-700)])      # (the pale lace under it is gone: it looked like damage)
    for k,(x,f) in enumerate(((1090,True),(-1090,False))): S.sprite(S.p_cloud,x+9*sin(p*.45+k),yb+38,w=2230,anchor=(.5,1),flip=f,z=2500,shadow=.35,shadow_blur=14,shadow_off=(5,12))
    for n,x,dy,w,f in(('cloud0',70,74,1050,False),('cloud2',-330,40,760,True)): S.sprite(getattr(S,'p_'+n),x+7*sin(p*.5+x),yb+dy,w=w,anchor=(.5,1),flip=f,z=2450,bright=.62,sat=.4,tint=(.94,.97,1.06),shadow=.4,shadow_blur=14,shadow_off=(5,12))      # two different clouds over the middle, where the bank met its own mirror image
def bird(S,x,y,i,h,p,d,z=0,fr=None):
    """d = -1 flies left; two wing beats made by squeezing the cut-out"""
    k=(int(p*8)+i)%3 if fr is None else fr; j=(1,2,4,1,2)[i%5]; faceL={1:False,2:True,4:False}[j]; S.sprite(S.birds[j],x,y-(8 if k==0 else 0),h=h,sy=(1.,.62,.86)[k],rot=(-8,10,2)[k]*(1 if d>0 else -1),flip=(d<0)!=faceL,z=z,shadow=.3,shadow_blur=6,shadow_off=(4,9),rim=.2)
def birds(S,t):
    p=step(t)
    for i in range(18):          # out of the sun, to all sides
        t0=1.25+.055*i+.06*rnd(i,'b'); u=p-t0; T=2.3+.8*rnd(i,'T')
        if not 0<=u<T: continue
        sx,sy,sc=sunpos(t0); d=1 if i%2 else -1; a=(-14+(i*31%80))*pi/180; v=rnds(300,680,i,'v'); R=250*sc+v*u; X=sx+d*cos(a)*R; Y=sy-sin(a)*(250*sc+v*.62*u)+rnds(10,46,i,'g')*u*u+10*sin(p*5+i); bird(S,X,Y,i,rnds(104,150,i,'h')*min(1,.4+u*3),p,d,z=900)
    if T1<=t<TO or 7.2<t<CUT: return          # nothing flies over the finished house
    for i in range(3):           # afterwards three of them keep circling, small
        if p>3.2: a=p*.55+i*2.1; bird(S,(-560,620,-700)[i]+190*cos(a),(-300,-330,-120)[i]+50*sin(a*2),i,54,p,-1 if sin(a)>0 else 1,z=1500)
# ---- the square ----
def town(S,t):
    p=step(t)
    if 2.2<t<7.4: u=smooth(clamp((t-2.3)/.95)); S.sprite(S.p_cloud1,-6-1300*(1-u)+6*sin(p*.7),-60+3*sin(p*.9),w=760,anchor=(.5,.5),flip=True,z=2200,bright=1.12,sat=.75,add=(.05,.04,.02),shadow=.35,shadow_blur=14,shadow_off=(6,12))
    if 7.15<t<CUT: cx,cy,_=cam(t); S.sprite(S.p_cloud1,FX-.579*cx+6*sin(p*.7),2-1.06*cy+3*sin(p*.9),w=600,anchor=(.5,.5),z=2200,bright=1.18,sat=.7,add=(.06,.05,.02),shadow=.35,shadow_blur=14,shadow_off=(6,12))
    if T1<=t<CR: [S.sprite(getattr(S,'p_'+n),x,y,w=w,flip=f,z=2200,flat=.42,flatcol=(.20,.36,.64),bright=1.05,sat=.7,shadow=.25,shadow_blur=14,shadow_off=(6,12)) for n,x,y,w,f in(('cloud1',-560,-262,470,True),('cloud2',-640,40,300,True))]      # weather over the Marotte's side of the picture
    HZ=(.62,.74,.86); [S.sprite(S.far,k*1056+140,486,w=1600,anchor=(.5,1),z=1900,flat=.34,flatcol=(.13,.27,.55),bright=.9,crop=(.17,0,.83,1),flip=k%2==1) for k in(-1,0,1)]
    k=dict(shadow=.40,shadow_blur=16,shadow_off=(9,9),z=420)
    if t>=CUT: S.sprite(S.p_tree,960,340,h=430,anchor=(.5,1),flip=True,wave=(2.5,170,p*1.7,1),wave_pin='bottom',**{**k,'z':800})
    c=t>=CUT; low=T1<=t<TO
    if not low: S.sprite(S.p_chapel,-545 if c else -430,330,h=560,anchor=(.5,1),**k); S.sprite(S.p_tree,-476 if c else -272,344,h=350,anchor=(.5,1),wave=(2.2,150,p*1.8,1),wave_pin='bottom',**{**k,'z':415}); S.sprite(S.p_hut,-905,346,h=430,anchor=(.5,1),**k);
    S.sprite(S.c_palace,515,346,h=640,anchor=(.5,1),crop=(0,0,1,.935),**k); S.sprite(S.p_hut,2330,350,h=440,anchor=(.5,1),flip=True,**k);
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
def folk_state(i,t):
    r=lambda *k:rnd('f',i,*k); d1=POP1+.125*int(r('d')*3); d2=POP2+.125*int(r('e')*3); hap=d1+.5+.25*int(r('h')*3); n=len(FOLK)
    if t<d1: return ('tremble' if t<.5 or r('q')<.5 else 'look_up','sad' if r('m')<.5 else 'scared',0.)
    if t<hap: return ('look_up','shock',d1)
    if t<3.85+.25*r('k'): return (('cheer','point','look_up','cheer')[int(r('a')*4)],'happy',hap)
    if t<d2: return ('stand','sad' if r('m')<.7 else 'calm',0.)
    if t<d2+.375: return ('look_up' if r('z')<.5 else 'stand','shock',d2)
    if t<CUT: return (('cheer','point','cheer','look_up')[int(r('c')*4)],'happy',d2+.375)
    k=CUT+.0625*i; return ('kneel','happy' if r('o')<.4 else 'calm',k) if t>=k else ('cheer','happy',CUT-.25)
def folk(S,t,rows=(0,999),z=0):
    L=[]
    for i,(w,x,y,h,f) in enumerate(FOLK):
        if not rows[0]<=y<rows[1] or (w=='vil_astronomer' and t<TO): continue      # the man with the open book is gone from the miracles: nobody's belief is to be laughed at (in the last wide he kneels hidden behind the bearers, as scene 06 has him)
        a,fc,dl=folk_state(i,t); dx=0
        if t>=CUT and x<0: x=-985+(x+985)*.62           # they leave open ground to the left of the barrel, for the Marotte
        if 4.0<t<5.4 and abs(x)<700: dx=-26*(1 if x>0 else -1)*smooth((step(t)-4.)/.5)
        if i==7 and 5.75<step(t)<8.: q=step(t)-BONK; a='stand'; fc='happy' if q<0 else 'shock' if q<.5 else 'scared' if q<.875 else 'calm'; dl=0.; h=h*(.90 if 0<=q<.12 else 1.04 if .12<=q<.25 else 1.)
        L.append((x+dx,y,h,a,fc,bool(f),dl,dict(who=w,id=i))); ground(S,x+dx,y+1,h*.36,14,.36)
    S.crowd.draw(L,t,rim=.06)
BONK=6.375
def bonk(S,t):
    """one loaf finds the green townsman with the white cap (not the bearded scholar any more: nobody's belief is to be laughed at), and stays"""
    p=step(t); q=p-BONK
    if not -.625<=q<1.6: return
    y=118+q*1050 if q<0 else [126,62,50,84,100][min(4,int(round(q*8)))]; S.sprite(S.loaf[1],-240+(q*30 if q<0 else -14*min(1,q*2)),y,w=82,rot=(300*q if q<0 else [0,-14,10,6,-4][min(4,int(round(q*8)))]),shadow=.36,shadow_blur=6,shadow_off=(3,7))
def tub(S): ground(S,4,378,250,34,.5); S.sprite(S.c_tub_lid,0,384,h=272,anchor=(.5,1),**SH)
# ---- the Fool ----
def eyefx(f): return {'eyes':dict(emit=.3)} if f in('power','mad','blank','cruel') else None
X1=dict(FLOAT,armL=140,foreL=-14,armR=-72,foreR=-30,torso=-6,legL=26,shinL=-14,legR=-14,shinR=8)      # the two joyful poses: always an X, never a cross,
X2=dict(FLOAT,armL=98,foreL=26,armR=-112,foreR=-14,torso=7,head=-6,legL=14,shinL=-6,legR=-28,shinR=22)  # one arm always higher than the other
def FALL(p):
    """on the way down: the air lifts cap, bells and coat; first the knees come up, then the feet reach for the ground"""
    if p<1.36 or p>=3.1: return {}
    if 2.49<p<2.8: return dict(armL=-10,armR=22,foreR=-30,torso=6 if p<2.7 else -4,head=10 if p<2.7 else -4,legL=22 if p<2.7 else 2,shinL=-24 if p<2.7 else 6,legR=-20 if p<2.7 else 6,shinR=26 if p<2.7 else -8,root=(0,0,16 if p<2.7 else 0),crest=24 if p<2.7 else -8)
    if p>=2.8: return dict(armL=-12,armR=14,torso=3,head=6,legL=14,shinL=-44,legR=-12,shinR=46,crest=-26)
    if p<1.6: return dict(armL=-10,foreL=8,armR=12,foreR=-6,torso=5,head=-6,legL=26,shinL=-44,legR=-22,shinR=44,crest=-10)
    if p<2.4: k=1 if int(round(p*8))%4<2 else -1; return dict(armL=-8+8*k,foreL=8,armR=14+8*k,foreR=-8,torso=3*k,head=8,legL=24+4*k,shinL=-46,legR=-22+4*k,shinR=48,crest=-26-5*k)
    return dict(armL=-4,armR=16,torso=-2,head=12,legL=4,shinL=-6,legR=-3,shinR=5,crest=-30)
def fool_state(t):
    p=step(t); d=dangle(p,1.1); C1=('compass',)
    if p<3.125:        # floats down out of the ring, exactly as he left the cave; the sway fades in
        k=ramp(p,.375,.875)*(1 if p>POP1+.3 else .3); y=keys(p,[(0,-51),(1.25,-51),(1.5,-68),(2.5,LID),(2.75,LID),(2.875,96),(3.0,246),(3.125,GY)],ease=lambda u:u*u*(3-2*u) if p<2.5 else u); sw=sin(p*2.6)*k; w=sin(p*1.7)*k; g=smooth(clamp((p-1.5)/.4))*smooth(clamp((2.5-p)/.4))
        return dict(x=0,y=y+3*w,flip=False,pose=add(FLOAT,dict(torso=2.5*sw,head=3*w,armL=5*sw+4*g,armR=5*w,legL=4*sw-8*g*sw,legR=-3*w,shinR=5*g),{a:b*k for a,b in dangle(p,1.5).items()},FALL(p)),face='power',show=C1) if not R1[0]<p<1.12 else dict(x=0,y=y,flip=False,pose=dict(FLOAT,armR=-180+360*clamp((p-R1[0])/(R1[1]-R1[0])),foreR=0,h_compass=12,head=(-10,10,12,-4,-10)[min(4,int(round((p-R1[0])*8)))],armL=122,torso=(-7,-2,5,-1,-7)[min(4,int(round((p-R1[0])*8)))]),face='power',show=C1)
    if p<3.375: return dict(x=0,y=GY,flip=False,pose=add(dict(torso=3,head=6,armL=22,foreL=-6,armR=-12,foreR=-24,legL=14,legR=-12,h_compass=62,root=(0,0,10 if p<3.25 else 0)),d),face='blink' if p<3.25 else 'happy',show=C1)
    if p<POP2-.01:     # behind the tub: sees the loaf, lifts the compass high, draws
        if p<4.: a=dict(armL=12,foreL=22,armR=-22,foreR=-62,h_compass=50,head=7,torso=4,legL=10,legR=-10); f='curious'
        elif p<4.125: a=dict(armL=18,foreL=20,armR=-112,foreR=-16,h_compass=45,head=-6,torso=-7,legL=10,legR=-10); f='power'
        else: a=dict(armL=14,foreL=26,armR=-104+4*sin(p*20)*(p<4.6),foreR=-22,h_compass=52,head=6,torso=6,legL=10,legR=-10); f='power'
        return dict(x=0,y=GY,flip=False,pose=add(a,d),face=f,show=C1)
    if t<6.97:         # dances behind the heap
        k=int((p-POP2)*2.0001)%2; hop=-12*abs(sin((p-POP2)*2*pi)) if p>5.6 else 0
        return dict(x=0,y=GY,flip=False,pose=add(X2 if k else X1,dict(head=4*sin(p*5),torso=1.5*sin(p*5),crest=12*sin(p*6),root=(0,0,hop if p<6.85 else 44)),dangle(p,1.6)),face='shock' if p<POP2+.25 else 'delight' if p<5.75 else ('laugh' if int(p*2)%3 else 'delight'),show=C1)
    if t>=9.47 and t<CUT:       # the circle round himself: crouch, up, a paper turn, and there he stands
        q=int(round((p-9.5)*8)); up=dict(armL=70,foreL=-40,armR=-128,foreR=6,h_compass=44,head=8,torso=-4,legL=24,shinL=-16,legR=-15,shinR=5)
        a=[dict(armL=48,foreL=-78,armR=-6,foreR=-58,h_compass=56,head=12,torso=9,legL=22,shinL=-20,legR=-18,shinR=18,root=(0,0,10)),dict(up,root=(0,0,-20,.42,1)),dict(up,root=(0,0,-14,.74,1))][min(max(q,0),2)] if q<3 else dict(BASE,**VPOSE)
        return dict(x=FX,y=FY,flip=q>=2,pose=add(a,dangle(p,1.5 if q<4 else .7)),face='smug' if q<1 else 'power',swap={'mouth':'grin'} if q>=3 else None,show=C1)
    if t<CUT:          # over the roof he comes, lands on the free side of the house and conducts
        p+=SH3
        x,y=keys(p,[(7.75,(HX-900,190)),(7.875,(HX-420,96)),(8.0,(HX+170,104)),(8.125,(HX+520,250)),(8.25,(HX+600,440))],ease=lin); fc='power' if p<SIT3+.25 else 'delight'
        if p<7.81: a=dict(armL=66,foreL=24,armR=-150,foreR=-8,h_compass=30,torso=16,head=-18,legL=62,shinL=24,legR=44,shinR=40,crest=26,root=(14,0,0))      # he shoots off, legs trailing
        elif p<8.06: a=dict(armL=74 if p<7.94 else 118,foreL=-96 if p<7.94 else -40,armR=-34,foreR=-96,h_compass=60,torso=20,head=16,legL=-84,shinL=128,legR=-62,shinR=112,crest=30,root=(12 if p<7.94 else 40,0,-30))      # a tuck over the roof
        elif p<8.2: a=dict(armL=150,foreL=-10,armR=-128,foreR=-6,h_compass=40,torso=-6,head=12,legL=-22,shinL=26,legR=-40,shinR=30,crest=-34,root=(-8,0,0))      # legs forward, arms up
        elif p<8.36: a=dict(armL=58,foreL=-30,armR=-42,foreR=-40,h_compass=58,torso=16,head=14,legL=50,shinL=-46,legR=-46,shinR=44,crest=30,root=(0,0,44,1.06,.94))      # down: knees out
        elif p<POP3+.125: a=dict(armL=118+3*sin(p*9),foreL=2,armR=-8,foreR=-44,h_compass=56,head=12,torso=-9,legL=22,shinL=-8,legR=-16,shinR=4)
        elif p<SIT3-.1: a=dict(armL=148,foreL=-6,armR=-20,foreR=-60,h_compass=56,head=16,torso=6,legL=14,legR=-24,shinR=18,root=(0,0,-8))
        elif p<SIT3+.2: a=dict(armL=112,foreL=14,armR=-14,foreR=-52,h_compass=58,head=4,torso=-9,legL=20,shinL=-16,legR=-14,shinR=12,root=(0,0,6))
        else: a=dict(armL=126,foreL=6,armR=-26,foreR=-58,h_compass=56,head=14,torso=-6,legL=30,shinL=-26,legR=-14,shinR=4)      # there! He holds it: the house and the man in red have the stage
        return dict(x=x,y=y,flip=False,pose=add(a,d),face=fc,show=C1)
    # on the tub, over all of them
    base=BASE; br=1.2*sin(p*1.6)*(CUT+.3<p<T1)      # he breathes, but not in the pictures where only one thing may move
    L=dict(eyes='left'); k=1.38; IN=dict(armL=24,foreL=-86,armR=-6,foreR=-30)          # the crown is too big for him: k times the one that will sit there in the end
    US=dict(armL=26,foreL=60,head=8,torso=1,crest=14); FW='fwd'
    FLP=lambda a,x=0,y=-60:(a,x,y)            # his free arm is one painting per pose (bake_bust.py): the last word of each line is its name; FLP: the crown has pushed the cock's head of the cap over, it hangs down behind him, and the crown stands clean before the red
    CB=dict(crown=(6,8,462,k,k),crest=FLP(40,60,330)); HI=lambda dx,dy,r=0: (r,dx,dy,k,k); BB=dict(armR=-6,foreR=-30,h_compass=HC)
    F=[(CUT,'power',VPOSE,{'mouth':'grin'},''),(T1,'power',dict(VPOSE),{'mouth':'grin'},'breast'),
       (T1+.625,'calm',dict(armR=-2,head=17,torso=7,crest=12),{'eyes':'right','brows':'one','mouth':'flat'},'breast'),                 # one short look down at the Marotte ...
       (T1+1.,'wonder',dict(armR=2,head=-16,torso=-11,crest=-18),{'eyes':'left','brows':'up','mouth':'o'},'reach'),                  # ... and away: there is something golden
       (T1+1.375,'calm',dict(US),{'eyes':FW,'brows':'flat','mouth':'flat'},'breast'),(T1+1.625,'calm',dict(US),{'eyes':'closed','brows':'flat','mouth':'flat'},'breast'),(T1+1.75,'calm',dict(US,head=-14,torso=-4,crest=-16),{'eyes':'left','brows':'flat','mouth':'flat'},'breast'),        # us; a blink; the crown again
       (CR-.375,'curious',dict(head=-13,torso=-7,crest=-16),{'eyes':'left','brows':'up','mouth':'smirk'},'reach2'),(CR-.25,'delight',dict(armR=0,head=-14,torso=14,crest=-16),L,'lean'),(CR-.125,'power',dict(armR=0,head=-12,torso=3,crown=HI(-1000,-250,-8)),{'eyes':'left','mouth':'grin'},'take'),
       # 13.5 the crown is on, his hand still at its rim; 13.75 the hand goes to his breast: how he likes himself
       (CR,'power',dict(BB,head=3,torso=1,root=(0,0,14),crest=FLP(38,0,-50),crown=(0,0,-50,k,k*.95)),{'eyes':'up','brows':'up','mouth':'smirk'},'set'),(CR+.125,'power',dict(BB,head=-2,torso=-2,crest=FLP(56),crown=(0,0,-66,k,k)),{'mouth':'grin'},'set2'),
       (CR+.25,'power',dict(BB,head=-5,torso=-6,crest=FLP(48),crown=(0,0,-66,k,k)),{'mouth':'grin'},'breast'),
       # it is too big: for a moment his own eyes are back, and doubt; it tips, slides to the brow, drops over his eyes
       (CR+.5,'worry',dict(BB,head=-3,torso=-5,crest=FLP(50,0,-30),crown=(9,40,-20,k,k)),{'mouth':'flat','eyes':'up','brows':'sad'},'breast'),(BL-.125,'shock',dict(BB,head=-4,torso=-6,crest=FLP(58,0,30),crown=(15,50,190,k,k)),{'mouth':'o','eyes':'up','brows':'up'},'breast'),
       (BL,'blink',dict(BB,head=9,torso=2,root=(0,0,7),crest=FLP(28,60,360),crown=(3,8,500,k,k*.92)),{'mouth':'o'},'breast'),(BL+.125,'blink',dict(BB,head=2,torso=-3,**CB),{'mouth':'flat'},'breast'),
       # blind, he feels for the world with his empty hand: low, high; the fingers find the rim
       (BL+.375,'blink',dict(BB,head=-9,torso=-7,**CB),{'mouth':'wobble'},'low'),(BL+.5,'blink',dict(BB,head=-5,torso=-4,**CB),{'mouth':'o'},'high'),(BL+.625,'blink',dict(BB,head=-3,torso=-3,**CB),{'mouth':'flat'},'find'),
       # 15.0 they hook under it, he pushes with all his might; 15.125 up it goes
       (BL+.75,'blink',dict(BB,head=8,torso=3,root=(0,0,12),crest=FLP(46,60,300),crown=(10,8,410,k,k)),{'mouth':'mad'},'hook'),
       (UPP,'power',dict(BB,head=-3,torso=-3,crest=FLP(46),crown=(-4,0,-40,1.25,1.25)),{'mouth':'grin'},'push')]
    if p>=TO+.2:
        f=dict(x=0,y=180,flip=True,pose=add(LAST,dangle(p,.7)),face='power',swap={'mouth':'smirk'},show=('compass','crown'))      # scene 06 begins with exactly this
        if p<TO+.3: f['pose']['t_breast']=9+dangle(p,1.)['tasA']; f['show']+=('a_breast',); f['big']=True                     # in the first pose of the move he is still large: still the arm of the close-up
        return f
    i=max([0]+[j for j,f in enumerate(F) if p>=f[0]-.06]); t0,fc,a,sw,g=F[i]; dp=t0+min(.25,p-t0) if p>=T1 else p       # after a new pose the tassels swing twice more, then all is still
    q=int(round((p-T1-1.75)*8)); f=dict(x=0,y=180,flip=True,pose=add({**base,**a},dict(torso=br,head=br*.5),dangle(dp,.7),{'earL':(14,-12,6)[q],'earR':(-12,10,-5)[q]} if 0<=q<3 else {}),face=fc,swap=sw,show=(('compass','crown') if p>=CR-.06 else C1),hide=('eyes','brows') if BL-.05<=p<UPP-.05 else ())
    if g: f['show']+=('a_'+g,); f['pose']['t_'+g]=dangle(dp,1.)['tasA']-(f['pose'].get('torso',0) if not isinstance(f['pose'].get('torso',0),tuple) else 0)
    f['big']=bool(g); return f
HC=84.          # how the Compass hangs in the close-up: no loose end of its arc in the corner
GOLD=[(9.95,.45),(10.08,.85),(CUT,.85),(CUT+.12,.6),(CUT+.25,.35),(CUT+.37,.15),(CUT+.5,0.)]      # he turns himself to gold inside his own ring, before the cut; the gold ebbs away when they kneel
LAST=dict(armL=30,foreL=-88,armR=-112,foreR=-4,h_compass=44,head=5,torso=-6,crest=8,legL=31,shinL=-30,legR=-13,shinR=4)      # the last picture: compass high in one hand, the other fist on his hip, his weight on one leg, the other knee bent. Never again two arms down and out before that halo
BASE=dict(armL=20,foreL=34,armR=-4,foreR=-26,h_compass=60,legL=17,shinL=-8,legR=-13,shinR=5)
VPOSE=dict(armL=46,foreL=-88,armR=-128,foreR=10,head=9,torso=-8,h_compass=40,legL=30,shinL=-24,legR=-15,shinR=5,crest=10)      # the show-off: compass high, fist on the hip, one knee bent. Never two arms out (it would read as a cross before that halo)
def frame(S,t):
    """13.5 to 15.8: clouds of the manna page left and right of the sun, near us; they part when we go back"""
    if not CR<=t<TO+OUT: return
    u=smooth(clamp((t-TO)/OUT)); dm=dim(t); n=int(round((min(step(t),TO)-CR)*8)); fx=dict(screen=True,shadow=.45,shadow_blur=18,shadow_off=(8,14),bright=1.0*(.72+.28*dm),sat=.8,contrast=1.06,tint=(1.05,1.,.95),flat=.16,flatcol=(.26,.38,.60))
    for im,x,y,w,d,f,r in(('cloud1',-820,392,900,-1,False,-3),('cloud2',-905,120,560,-1,True,4),('cloud1',838,412,900,1,True,3),('cloud2',930,170,600,1,False,-4),('cloud0',-880,-505,900,-1,False,2),('cloud2',900,-500,720,1,True,0)):
        S.sprite(getattr(S,'p_'+im),x+d*(980*u+.7*n),y+(120 if y>0 else -160)*u,w=w,flip=f,rot=r,**fx)
def fool(S,t):
    f=dict(fool_state(t)); f['hide']=tuple(f.get('hide',()))+(('shinL','shinR') if 3.05<=t<6.97 else ()); who=S.big if f.pop('big',False) else S.fool; x,y=f.pop('x'),f.pop('y'); kw=dict(shadow=.42,shadow_blur=9,shadow_off=(5,8),rim=.15,seed=4,parts_fx={**(eyefx(f['face']) or {}),**({'crown':dict(shadow=.52,shadow_blur=12,shadow_off=(2,13),**(dict(glint=.9*math.exp(-abs(t-(UPP+.1 if t>15. else CR+.14))*7)) if t<CR+.6 or UPP<=t else {}))} if CR-.06<=t<TO+.2 else {})} or None)
    if 3.0<t<CUT: ground(S,x,max(y,440 if t>6.97 else y)+2,190,20,.42 if y>300 else .2)
    if t>=CUT: ground(S,x,y+2,130,18,.5)
    if t>=7.49 and t<CUT:        # one shadow under each shoe
        M0=who.solve(x,y,520,f['pose'],f['flip'],seed=4,t=t); q=[who.point(M0,n,100,1170) for n in('shinL','shinR')]; g9=y+4; [ground(S,X,g9-(4 if i else 0),92,15,.75*clamp(1-(g9-Y-20)/60)) for i,(X,Y) in enumerate(q)]
    k9={}
    if t<CR:            # his own colours, middle tones a breath darker; a thin ink edge parts him from disc, sky and cloud
        gd=0. if t<GOLD[0][0] else pick(step(t),GOLD); k9=dict(bright=.96,contrast=1.04,edge=.9,**(dict(gild=gd) if gd else {}))
        nc={**f,'hide':tuple(f.get('hide',()))+('h_compass',)}; e=2.1/cam(t)[2]**.5; dk=t<2.2
        for i in range(10): a=i*pi/5; who.draw(x+e*cos(a),y+e*sin(a),520,t=t,**nc,seed=4,flat=1.,flatcol=(.10,.06,.045),shadow=(.62 if dk else .42) if i==2 else 0.,shadow_blur=13 if dk else 9,shadow_off=(17,20) if dk else (5,8),edge=0.)
        return who.draw(x,y,520,t=t,**f,seed=4,rim=0.,shadow=.3 if dk else 0.,shadow_blur=6,shadow_off=(5,8),parts_fx={**(eyefx(f['face']) or {}),**({'head':dict(gild=.55*gd),'eyes':dict(gild=0.,emit=.5),'brows':dict(gild=0.),'mouth':dict(gild=0.)} if gd else {})} or None,**k9)
    return who.draw(x,y,520,t=t,**f,**kw)
# ---- miracle 2: bread ----
LX,LY=0,196
def pile(n):
    """places of n loaves in a heap that grows like a pyramid of cannon balls"""
    q=[]; row=9; y=0
    while len(q)<n:
        for i in range(row): q.append(((i-(row-1)/2)*50,-y*37,row))
        row=max(1,row-1); y+=1
    return q[:n]
def bread(S,t):
    p=step(t)
    if p<3.2 or t>=8.1: return
    def one(i,x,y,w,rot=0,**k): S.sprite(S.loaf[i%27],x,y,w=w,rot=rot,shadow=.38,shadow_blur=6,shadow_off=(3,6),**k)
    q=p-POP2
    if q<0: one(12,LX,LY-34+(-2 if int(p*8)%2 and p>4.7 else 0),92,rot=0 if p<4.7 else 2*(-1)**int(p*8)); return
    n=[4,11,23,40][min(3,int(round(q*8)))] if q<.5 else 17
    if n:
        H=[(0,0)]+[(x,y) for x,y,_ in pile(39)]; H=H[:n]
        for i,(x,y) in enumerate(H): one(i*7+12,LX+x*(.98)+rnds(-13,13,i),LY-20+y*1.0+rnds(-9,7,i,'y')-(12 if rnd(i,int(p*8))<.3 else 0),rnds(54,82,i,'w'),rot=rnds(-44,44,i)+rnds(-10,10,i,int(p*8)),flip=rnd(i,'f')<.5,sy=rnds(.78,1.12,i,'sy'))
        return
def ghosts(S,t):
    """the pale far-off flakes of the manna page"""
    p=step(t); q=p-POP2-.6
    for i in range(46):
        u=(q*rnds(.28,.4,i,'v')+rnd(i,'0')); 
        if q<=0 or t>=8.1: continue
        y=-560+((u%1.)*900); S.sprite(S.loaf[i%27],rnds(-1100,1100,i,'gx'),y,w=rnds(34,50,i,'gw'),rot=90*u+i*40,z=1500,opacity=.62*min(1,q*2),flat=.62,flatcol=(.55,.66,.86))
def rain(S,t,front):
    p=step(t); t0=POP2+.5
    if p<t0: return
    for i in range(118):
        fr=i%3==0; land=rnd(i,'l')
        if t>=CUT and (i%4 or i>76): continue
        w=rnds(58,76,i,'w')*(1.18 if fr else .9); gy=rnds(455,520,i,'g') if fr else rnds(345,372,i,'g')
        if i<40:       # the heap goes up like a fountain ...
            a=rnds(-1,1,i,'a'); x0,y0=LX+a*150,LY-90; x1=a*1000+rnds(-60,60,i,'x'); T=1.0+.55*rnd(i,'T'); u=(p-t0)/T; ph=-rnds(560,840,i,'h')
        else:          # ... and it keeps coming out of the clouds
            x1=rnds(-960,960,i,'x'); x0=x1+rnds(-50,50,i,'q'); y0=-560; T=1.0+.25*rnd(i,'T'); u=(p-t0-.25-(i-40)*.031)/T; ph=0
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
        if t<4.9 or p<5.5: 
            if p>3.4 or t<4: ground(S,-420,506,230,20); S.sprite(S.c_sad,-420,508+1.5*sin(p*1.5),h=250,anchor=(.5,1),rot=.8*sin(p*1.2),**SH)
        if 5.5<=p: n=int(round((p-5.5)*8)); X=-430-[470,350,230,120,40,0][min(n,5)]; dy=-12 if n<5 and n%2 else 0; ground(S,X+10,506,230,20); S.sprite(S.c_bender,X,510+dy,h=262,anchor=(.5,1),rot=[-7,3,-7,3,-5][n] if n<5 else 2.5*(1 if int(p*4)%2 else -1),**SH)
        if 5.625<=p: n=int(round((p-5.625)*8)); X=520+[440,340,240,140,60,0][min(n,5)]; dy=-10 if n<5 and n%2 else 0; ground(S,X-15,506,180,20); S.sprite(S.c_pair,X,512+dy,h=400,anchor=(.5,1),rot=[3,-2,3,-2,2][n] if n<5 else 1.2*(1 if int(p*3)%2 else -1),**SH)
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
def house(S,t):
    p=step(t); q=p-POP3; k=dict(shadow=.42,shadow_blur=16,shadow_off=(8,10)); sx=sy=1.; up=0; rot=0
    hshadow(S,p)
    if p<POP3: S.sprite_m(S.hhalf,housem(HX,HY,HS,1,1,0),**k); S.sprite(P2+'ladder.png',HX-10,HY-2,scale=.70,anchor=(.5,1),rot=9,**SH); return
    i=int(round(q*8)); st=[(1.06,.90,0,0),(1.09,.84,0,0),(.94,1.10,-150,-3),(1.12,.84,0,2),(.97,1.05,0,-1),(1.01,.985,0,0)]; sx,sy,up,rot=st[min(i,5)]
    M=housem(HX,HY+up,HS,sx,sy,rot)
    if q<SIT3-POP3-.01:
        S.sprite_m(S.house_bald,M,**k); ry=[-205,-196,-166][min(i,2)]; rr=[-7,5,0][min(i,2)]; S.sprite_m(S.c_roof,housem(HX+(14,-8,0)[min(i,2)],HY+ry,HS*(.8 if i==0 else 1.),1,1,rr,10),shadow=.35,shadow_blur=20,shadow_off=(10,40),rim=.2)
    else:
        S.sprite_m(S.hdone,M,**k)
    # the scaffold falls off in pieces
    if q<3.:
        for j in range(6): a=rnds(-1,1,j,'sa'); u=q; x=HX+110+a*150+a*260*min(u,.375); y=min(HY+30+10*j,HY-190+rnds(-60,60,j)-300*u+2300*u*u); S.sprite(C2+'beam.png',x,y,w=210,edge=.85,rot=60*a+500*a*u if y<HY+30+10*j else 8*a,**SH)
    if 0<=q-(SIT3-POP3)<.3:      # dust
        v=q-(SIT3-POP3); r=np.random.RandomState(4); n=40; X=HX+r.uniform(-290,290,n)*(1+v*.8); Y=HY+6-r.uniform(0,60,n)*v*2; S.points(np.stack([X,Y],1),r.uniform(40,110,n)*(1+v),(.86,.76,.56,.34*(1-v/.3)))
    if p>10.3:                # and, when we have looked long enough, there is a fire in the hearth
        for j in range(5):
            a=((p-10.3)*.55+j/5)%1; 
            if (p-10.3)*.55+j/5>=1 or a<(p-10.3)*.55+.001: S.sprite(S.p_cloud2,HX+296+60*a+14*sin(a*6+j),HY-500-170*a,w=40+110*a,opacity=.75*(1-a),rot=20*sin(j+a*3),bright=1.25,sat=.3)
def wow(S,P_,M,im,k,**kw): S.sprite_m(im,M['head']@np.diag([1/k,1/k,1.]),edge=.85,**kw)      # the builder's own head, eyes and mouth wide open (bake_solid.py)
def builders(S,t):
    """8.125 the roof hangs in the air: both jump; 8.625 the beam goes, 8.75 to 9.5 nothing moves but the man in red: his head goes up along the roof, he leans back and back, speechless, his cap lies at his feet"""
    p=step(t); u=p-POP3; kw=dict(SH)
    if t<7.6: return
    i=int(round(u*8)); x=HX-352
    if u<-.6: pose=dict(torso=2.6*sin(p*6.2),shovel=5*sin(p*6.2+.9),head=2*sin(p*3.1))
    elif i<0: pose=dict(torso=0,head=-6)
    else: pose=[dict(torso=-7,head=-10,shovel=22),dict(torso=-7,head=-14,shovel=22,root=(0,0,-20)),dict(torso=-7,head=-12,shovel=22,root=(0,0,-20)),dict(torso=-4,head=4,shovel=14),dict(torso=5,head=12),dict(torso=5,head=12),   # 8.75: he leans in: is it true?
        dict(torso=-3,head=-2,shovel=6),dict(torso=-9,head=-13,shovel=12,root=(0,0,-8)),dict(torso=-11,head=-17,shovel=14)][min(i,8)]                                                                                               # 8.875, 9.0 head up, 9.125 held
    ground(S,x,452,180,20); M=S.b1.draw(x,452,400,t=t,pose=pose,seed=6,hide=() if i<0 else ('cap','head'),**kw)
    if i>=0:
        wow(S,S.b1,M,S.c_b1_wow,4,**kw); v=clamp(u/.5); cx,cy=HX-440-20*v,120+318*v-560*v*(1-v)
        if v>=1: ground(S,cx,cy+4,90,10,.34)
        S.sprite(C2+'b_cap.png',cx,cy,w=92,rot=-230*(1-v)-6,anchor=(.5,.9),edge=.85,**kw)
    x=HX+keys(p,[(7.5,470),(8.375,350),(9.25,350),(9.375,374),(20,374)],ease=lin); mv=p<8.375; pose=dict(walk(p,.95,.6,4),armL=0,armR=0) if mv else dict(legL=-6,legR=4,torso=-5,head=-14) if i<4 else dict(legL=-16,legR=14,torso=-17,head=-12,root=(0,0,-14 if i==4 else 0)); drop=u>=.5
    ground(S,x,470,170,20); M=S.b2.draw(x,470,392,t=t,pose=add(pose,dict(beam=2*sin(p*5)) if not drop else {}),flip=True,seed=7,hide=(('beam',) if drop else ())+(('head',) if i>=0 else ()),**kw)
    if i>=0: wow(S,S.b2,M,S.c_b2_wow,3,**kw)
    if drop: v=min(1,(u-.375)/.25); S.sprite(C2+'beam.png',HX+300-30*v,300+196*v*v,w=380,rot=-8+14*v if v<1 else 2,edge=.85,**kw)
# ---- the crown ----
CX,BY,BH=286,506,476
def bearer_pose(t,k):
    p=step(t); tr=0 if p<T1+1.75 or p>=CR-.375 else .7*(-1)**int(p*8); arm='armR' if k==0 else 'armL'
    if p>=CR-.25: return dict([(arm,-34)],torso=-5,head=-12 if t<TO else 8)          # thrown; at the end they bow, as scene 06 has them
    if p>=CR-.375: return dict([(arm,2)],torso=5,head=0)                                # wind-up
    return dict([(arm,-20+tr)],torso=-2+tr*.4,head=-6)
def bearers(S,t):
    """they come up from below with the crown already high: two poses, then they stand still"""
    p=step(t)
    if p<T1+.75: return
    q=[]; kn=clamp((p-T1-.625)/.5)
    for k,(P_,X,f,s) in enumerate(((S.cpB if t<CR else S.cp,CX-143,False,21),(S.coB if t<CR else S.co,CX+123,True,22))):
        ground(S,X,BY-2,230,22,.42*kn); M=P_.draw(X,BY+330*(1-kn)**2,BH,t=T1 if t<CR-.375 else t,pose=bearer_pose(t,k),face='calm',hide=('crown',),flip=f,seed=s,**SH); q.append(P_.point(M,'crown',P_.parts['crown']['pivot'][0],P_.parts['crown']['pivot'][1]))
    S.hands=((q[0][0]+q[1][0])/2,(q[0][1]+q[1][1])/2)
def crown(S,t,M):
    """from their four hands through the air into his one"""
    p=step(t)
    if p<T1+.75 or p>=CR-.06: return
    kw=dict(shadow=.35,shadow_blur=8,shadow_off=(4,8),rim=.2); g=.8*math.exp(-abs(t-T1-1.03)*5)+(.35+.35*sin(t*5) if t>T1+1.625 else 0); x,y=S.hands; r=0
    if p>=CR-.125:            # in his hand
        S.sprite_m(FO+'motley/crown.png',M['crown'],glint=g,**kw); B=S.big; S.sprite_m(os.path.join(B.dir,'a_take.png'),M['a_take'],edge=.85); return
    if p>=CR-.25: hx,hy=S.big.point(M,'a_lean',*S.big.parts['a_lean']['palm']); u=[.28,.62,.92][min(2,max(0,int(round((t-CR+.25)*24))))]; x,y,r=x+(hx-x)*u,y+(hy-20-y)*u-150*u*(1-u)*1.6,-60*u          # on ones: up, over, down into his hand
    S.sprite(FO+'motley/crown.png',x,y+8,w=126 if p<CR-.25 else 112,anchor=(.5,.72),rot=r,glint=g,**kw)
def kneelers(S,t):
    """the nearest row: backs and shoulders, they hide his feet"""
    p=step(t)
    if t<CUT: return
    for im,x,y,h,d,f in((S.c_blueman,-600,545,330,.125,True),(S.c_backred,0,566,412,.5,False)):
        k=CUT+d; u=clamp((p-k)/.375); 
        if p<k: continue
        S.sprite(im,x,y+190*(1-u)**2+(8 if .9<u<1 else 0),h=h,anchor=(.5,1),flip=f,rot=.8*sin(p*1.3+x),**SH)
MK=1.5
MX=-262.
def marotte(S,t):
    """it hops in through the kneeling people; at the end it stands alone by the barrel"""
    p=step(t); y=506.; k=dict(flip=True,seed=12,rim=.2,**SH)
    if p<10.5 or T1<=t<TO: return
    if t<T1:                                   # three hops
        n=int(round((p-10.5)*8)); x=MX-520+520*(n+1)/7.; up=n%2==0; ground(S,x+6,y+3,90 if up else 120,12,.25 if up else .42); S.mar.draw(x,y-(54 if up else 0),250*MK,t=t,pose=dict(root=(-13 if up else 9,0,0),head=8 if up else -10,earL=-18 if up else 14,earR=18 if up else -14,crest=-14 if up else 12),face='happy',**k); return
    lean,hd,f,sw=(4,-7,'sad',None) if p>=TO else (-9,-8,'worry',{'eyes':'up','brows':'sad'})
    ground(S,MX+6,y+3,120,14,.45); S.mar.draw(MX,y,250*MK,t=t,pose=dict(root=(lean,0,0),head=hd,earL=-6,earR=6,crest=-8 if p<TO else 12),face=f,swap=sw,**k)
BX,BYM,BHM=-545.,500.,660.
def marotte_big(S,t):
    """11.125-13.5, low and close: it comes up from below, leans to him, jumps: he looks. He looks away; it hops once more, he does not see it; its smile goes. It keeps looking at him, he never looks back.
    (flip mirrors the angles: minus leans to him)"""
    if not T1<=t<CR: return
    n=int(round((step(t)-T1)*8))
    #   dx, dy, lean, head, ears, face, eyes, brows, mouth
    A=[(-30,560,-4,0,0,'happy','up','up',0),(-10,-70,-6,6,-26,'happy','up','up',0),(0,26,-14,-10,18,'happy','up','up',0),(0,0,-15,-14,0,'happy','up','up',0),(6,-46,-17,-12,-24,'laugh','up','up',0),(6,8,-17,-16,12,'laugh','up','up',0),(6,0,-17,-16,0,'laugh','up','up',0),(6,0,-17,-16,0,'delight','up','up',0),   # 12.0
       (6,0,-17,-16,0,'delight','up','up',0),(8,0,-17,-16,2,'calm','up','up','flat'),(14,-52,-20,-13,-22,'calm','up','up','o'),(18,8,-23,-18,14,'worry','up','sad','o')]+[(18,0,-23,-17,8,'worry','up','sad',0)]*4+[(10,0,-15,-6,26,'sad','up','sad','frown'),(4,4,-10,2,38,'sad','up','sad','frown'),(4,4,-10,2,38,'sad','up','sad','frown')]
    dx,dy,lean,hd,ea,f,ey,br,mo=A[min(n,len(A)-1)]
    S.marB.draw(BX+dx,BYM+dy,BHM,t=T1,pose=dict(root=(lean,0,0),head=hd,earL=-6+ea,earR=6-ea,crest=-8-ea*.6,thread=30+ea*.5),face=f,swap={'eyes':ey,'brows':br,**({'mouth':mo} if mo else {})},flip=True,seed=12,rim=.05,z=0,shadow=.45,shadow_blur=16,shadow_off=(12,16))
GREY='uniform float K; vec4 image(vec2 p){ float d=length((p-vec2(0.,.07))*vec2(1.,1.)); float a=smoothstep(.55,1.25,d); return vec4(mix(vec3(1.),vec3(.62,.70,.82),a*K),1.); }'
GLOW='uniform vec2 L; uniform float K; vec4 image(vec2 p){ float d=length(p-L); vec3 c=vec3(1.0,.80,.42)*K*(.16*exp(-d*d*1.1)+.05); return vec4(c,1.); }'
def light(S,t):
    """before the sun wakes the square is grey and cold; then warm light from the top"""
    k=1-ramp(t,POP1,POP1+.5); 
    if k>.01: S.shader(GREY,dict(K=float(k)),blend='mul',res=.5)
    x,y,s=sunpos(t); X,Y=S.project(x,y,3000); S.shader(GLOW,dict(L=(X/540,-Y/540),K=float(1-k)*(.35+.65*ramp(t,2.2,3.2))*(1. if t<CUT else .45*dim(t))),blend='add',res=.5)
def draw(S,t):
    x,y,zm=cam(t); S.camera(x,y,0,zm); S.post.update(paper=.34,vig=.32,sat=1.06,contrast=1.11,bloom=.35)
    w=11.9 if T1<=t<CR else t      # in the two-shot the world holds its breath
    sky(S,t); clouds(S,w); town(S,t); birds(S,t)
    th=t+SH3
    if 6.65<t<CUT: burst(S,HX,HY-430,262,th,POP3); house(S,th); footing(S,th)
    if t<CUT:
        folk(S,t,(0,400)); rain(S,t,False)
        if t<2.99: tub(S); ground(S,0,LID+2,130 if step(t)>2.4 else 60,14,.42*clamp((t-1.7)/.7)); M=fool(S,t)
        else: M=fool(S,t) if t<6.97 else None; tub(S)
        footing(S,t,E=[(-148,694),(-28,756),(76,790),(112,790),(144,756)],X0=0.,X1=140.,at=(0,GY-8),n=22,key='tubfoot',big=.8) if t<7.4 else None; burst(S,LX,LY-34,104,t,POP2); bread(S,t); folk(S,t,(400,999)); bonk(S,t); eaters(S,t,True); rain(S,t,True); builders(S,th)
        M9=fool(S,t) if t>=6.97 else None; M=M or M9; spoke(S,t+SH3,HX,HY-430,262,8.06,8.55,0,M9)
    else:
        folk(S,w,(0,400)); rain(S,w,False); tub(S); frame(S,t); M=fool(S,t); folk(S,w,(400,999)); rain(S,w,True); kneelers(S,w); marotte(S,t); bearers(S,t); crown(S,t,M); marotte_big(S,t)
    if t>=CUT: M9=None
    light(S,t)
    # the circles, last: light lies on everything
    sx,sy,s=sunpos(t); k1=1.15*(1-ramp(t,POP1,POP1+.35))
    if t<POP1+.35: ring(S,sx,sy,330*s,1.,(1.-.72*ramp(t,.04,.34) if t<R1[1] else 1.05*(1-ramp(t,POP1,POP1+.35))),0,z=3000); 
    if R1[0]<t<R1[1]: ring(S,sx,sy,330*s,ramp(t,*R1,ease=lin),1.05,1.3,z=3000)
    flash(S,sx,sy,430*s,.55*math.exp(-max(0,t-POP1)*7)*(t>=POP1),z=3000)
    spoke(S,t,LX,LY-34,104,4.08,4.58,0,M); spoke(S,t,sx,sy,330*s,*R1,3000,M)
    if 4.05<t<POP2+.25: ring(S,LX,LY-34,104,ramp(t,4.08,4.58,ease=lin),1-ramp(t,POP2,POP2+.25),1.*(t<4.6))
    flash(S,LX,LY-40,150,math.exp(-max(0,t-POP2)*8)*(t>=POP2))
    if 8.02<th<POP3+.3 and t<9.2: ring(S,HX,HY-430,262,ramp(th,8.06,8.55,ease=lin),1-ramp(th,POP3,POP3+.3),1.*(th<8.57))
    if t<9.2: flash(S,HX,HY-430,260,.8*math.exp(-max(0,th-POP3)*8)*(th>=POP3))
    # the circle round himself, and the cut that hides in its flash: same place, same size, now it is his halo
    spoke(S,t,FX,FY-501,231,9.58,9.98,0,M9)
    if 9.55<t<CUT: ring(S,FX,FY-501,231,ramp(t,9.58,9.98,ease=lin),1.05+.5*ramp(t,10.08,CUT),1.*(t<10.)); flash(S,FX,FY-501,300,.85*ramp(t,10.08,CUT,ease=ease_in))
    if CUT<=t<CUT+.7: ring(S,sx,sy,330*s,1.,1.5*(1-ramp(t,CUT+.05,CUT+.7)),0,z=3000); flash(S,sx,sy,300,.85*math.exp(-(t-CUT)*7),z=3000)
