"""s05 MIRACLES, 16 s. Circle, pause, pop, reaction, three times; then the crown.
0-4 the sleeping sun wakes; 4-6.9 one loaf becomes forty; 7-9.2 the crooked house puts its roof on; 9.2-10.25 he twirls and draws the circle round HIMSELF;
10.25 (cut on the flash of that circle) he stands on the barrel, they kneel; 11.125 (cut) low and close: the Marotte, big, looks up at him, he glances down, turns away to the crown;
13.75 the crown sits as it should, a beat, 14.125 it tips, 14.25 slides, 14.375-15.375 it sits over his eyes.
The house has its own clock th = t+SH3 (pop 8.875, sits 9.25 on that clock)."""
import os,sys; H0=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H0); sys.path.insert(0,os.path.join(os.path.dirname(H0),'t_villagers'))
from kit import *
from kit.puppet import mat
import numpy as np, math
from moves import *; from crowd import Crowd,TOWN
DUR=16.; C='assets/cut/s05/'; P='assets/plates/s05/'; K='assets/cut/cast/'; FO='assets/cut/fool/'; P2='assets/plates/s02/'; C2='assets/cut/s02/'
sin,cos,pi=math.sin,math.cos,math.pi; lin=lambda u:u
POP1,POP2,POP3,SIT3=1.125,4.875,8.875,9.25          # POP3 and SIT3 on the clock of the house
SH3=.75; CUT=10.25; T1,T2,T3=11.125,12.5,12.85; CR=13.75; FX,FY=2010.,440.                 # the house clock runs .75 s ahead; the match cut; where he stands at the house
GY=392.; HX=1410.; HY=398.; HS=.70                   # ground at the tub; the house
SH=dict(shadow=.40,shadow_blur=9,shadow_off=(5,7))
def setup(S):
    S.fool=Puppet(S,FO+'motley'); S.mar=Puppet(S,FO+'marotte_short'); S.marB=Puppet(S,C+'marotte_big'); S.b1=Puppet(S,K+'builder1_rig'); S.b2=Puppet(S,K+'builder2_rig'); S.cp=Puppet(S,K+'crown_bearer_pink'); S.co=Puppet(S,K+'crown_bearer_orange')
    S.crowd=Crowd(S,TOWN,seed=5); S.loaf=[S.tex(C+f'loaf{i}.png') for i in range(27)]; S.birds=[S.tex(C+f'bird{i}.png') for i in range(1,8)]
    for n in('sky','ground','cloud','cloud0','cloud1','cloud2','lace','hut','chapel','tree'): setattr(S,'p_'+n,S.tex(P+n+'.png'))
    for n in('sun2_awake','sun2_asleep','sun2_happy','sun2_disc','sun2_ring','sun2_rays','tub_lid','roof','house_bald','palace','sad','bender','pair','backred','blueman'): setattr(S,'c_'+n,S.tex(C+n+'.png'))
    S.hhalf=S.tex(P2+'house_half.png'); S.hdone=S.tex(P2+'house_done.png'); S.far=S.tex(P2+'far.png')
# ---- camera ----
TWO=(-160.,-60.,1.80); CLOSE=(8.,-262.,4.1)     # low and close behind the Marotte; and the joke with the crown, in a frame that does not move
def cam(t):
    if t>=15.05:       # out again about one fixed point, so that the crown never leaves the picture
        z=CLOSE[2]**(1-smooth(clamp((t-15.05)/.87))); w=(z-1)/(CLOSE[2]-1)*CLOSE[2]/z; return CLOSE[0]*w,CLOSE[1]*w,z
    if t>=CUT: return keys(t,[(CUT,(0,-130,1.35)),(CUT+.12,(0,-130,1.35)),(10.9,(-14,50,1.08)),(T1-.001,(-15,51,1.09)),(T1,TWO),(T2-.04,TWO),(T3,(122,-112,2.34)),(CR-.36,(116,-116,2.42)),(CR-.1,(52,-196,2.36)),(CR-.001,(50,-198,2.38)),(CR,CLOSE),(16,CLOSE)])
    return keys(t,[(0,(0,-290,1.)),(1.25,(0,-290,1.)),(3.1,(0,0,1.)),(3.55,(0,0,1.)),(4.15,(0,92,1.5)),(5.1,(0,84,1.54)),(5.8,(0,56,1.27)),(6.85,(0,54,1.32)),(7.37,(HX+60,14,1.10)),(8.75,(HX+64,12,1.13)),(9.45,(FX,FY-310,1.35)),(CUT,(FX,FY-310,1.35))])
def ground(S,x,y,w,h=20,k=.42,z=0): S.points([[x,y],[x,y-1]],[[w,h],[w*.62,h*.55]],[(.07,.05,.05,k*.75),(.06,.04,.04,k)],z=z)
RING='''uniform vec2 CC; uniform float RD,PX,A0,PR,K,HD;
vec4 image(vec2 p){ vec2 q=p-CC; float r=length(q); float a=atan(q.y,q.x); float da=mod(A0-a,6.2831853); float on=PR>=1.?1.:smoothstep(PR*6.2831853+.004,PR*6.2831853-.004,da)*step(.0001,PR);
 float d=abs(r-RD); float core=smoothstep(PX*1.25,PX*.35,d); float halo=exp(-d/(PX*7.))*.34+exp(-d/(PX*30.))*.10; float k=(core*2.6+halo)*on;
 vec3 c=mix(vec3(1.,.56,.14),vec3(1.,.90,.62),core); vec3 o=c*k*K;
 if(HD>0.){ float h=A0-PR*6.2831853; vec2 e=CC+RD*vec2(cos(h),sin(h)); float l=length(p-e); o+=HD*(vec3(1.,.86,.5)*(smoothstep(PX*3.6,0.,l)*3.+exp(-l/(PX*9.))*.7)); }
 float m=max(max(o.r,o.g),max(o.b,1e-4)); return vec4(o/m,1.)*vec4(vec3(m),1.); }'''
EDGE='''uniform vec2 CC; uniform float RD,K,A0,PR; vec4 image(vec2 p){ vec2 q=p-CC; float r=length(q)/RD; float da=mod(A0-atan(q.y,q.x),6.2831853); float on=PR>=1.?1.:smoothstep(PR*6.2831853,PR*6.2831853-.25,da)*smoothstep(0.,.12,da); float a=on*K*.42*exp(-pow((r-1.)*9.,2.)); return vec4(vec3(.25,.12,.02),a); }'''
def ring(S,cx,cy,r,pr=1.,k=1.,head=0.,z=0,a0=pi/2):
    """the Fool's circle: perfect, thin, of light. A soft dark under it so that it also reads on a bright sky"""
    if k<=0 or pr<=0: return
    x,y=S.project(cx,cy,z); f=(S.project(cx+100,cy,z)[0]-x)/100; u=dict(CC=(x/540,-y/540),RD=r*f/540); S.shader(EDGE,dict(u,K=float(k),A0=float(a0),PR=float(pr))); S.shader(RING,dict(u,PX=2.7/540,A0=float(a0),PR=float(pr),K=float(k),HD=float(head)),blend='add')
def flash(S,x,y,r,k,z=0):
    if k>.01: S.points([[x,y],[x,y]],[[r*2.6]*2,[r*1.1]*2],[(1.*k*.5,.72*k*.5,.3*k*.5,1),(1.2*k*.6,1.*k*.6,.6*k*.6,1)],z=z,blend='add')
# ---- sun, clouds, birds ----
def sunpos(t):      # at-rest place at z 3000; it leaves room for the Fool
    return keys(t,[(0,(0.,-141.,1.)),(1.25,(0.,-141.,1.)),(2.7,(0.,-345.,.60)),(3.4,(0.,-345.,.60)),(4.2,(250.,-318.,.48)),(5.0,(250.,-318.,.48)),(5.8,(262.,-300.,.50)),(6.85,(262.,-300.,.50)),(7.35,(-40.,-322.,.60)),(CUT-.01,(-40.,-322.,.60)),(CUT,(0.,-236.,.70)),(T1-.001,(0.,-236.,.70)),(T1,(104.,-197.,.70)),(T2-.04,(104.,-197.,.70)),(T3,(0.,-236.,.70)),(16.,(0.,-236.,.70))])
def sky(S,t):
    p=11.75 if T1<=t<T2 else CR if CR<=t<15.06 else step(t); S.sprite(S.p_sky,240,-930,w=4350,sy=1.30,anchor=(.5,0),z=3200,bright=.66,sat=1.16)
    if t>=POP1+1.: bank(S,t)
    if POP2<t<7.35: ghosts(S,t)
    x,y,s=sunpos(t); r=330*s; wake=p>=POP1; q=p-POP1; pul=1+(.10*math.exp(-q*4)*cos(q*9*pi/2) if wake else .008*sin(p*2)); rot=0 if not wake else 3*(1 if int(p*4)%2 else -1)
    if wake: S.points([[x,y],[x,y]],[[r*5.2]*2,[r*3.2]*2],[(.55,.42,.16,.34),(.7,.55,.22,.35)],z=3000,blend='add')
    if wake: S.sprite(S.c_sun2_rays,x,y,scale=r/660*min(1,.70+q*2.4)*(1.+.02*(int(p*4)%2)),rot=11.25*(int(p*4)%2),z=3000,shadow=.3,shadow_blur=9,shadow_off=(4,7),glint=.25)      # they turn on the pose
    k=2. if t<CUT else 1.
    im=S.c_sun2_disc if t>=CUT else S.c_sun2_asleep if not wake else (S.c_sun2_awake if q<.75 or int(t*8)%37==0 else S.c_sun2_happy)
    S.sprite(im,x,y,scale=r/1320*k*pul,rot=rot*.5*(t<CUT),z=3000,**(dict(tint=(.80,.80,.86),sat=.78,contrast=.9) if not wake else {}))
    S.sprite(S.c_sun2_ring,x,y,scale=r/660*pul,z=3000,shadow=.30,shadow_blur=8,shadow_off=(4,6),glint=.3,**(dict(tint=(.86,.86,.90)) if not wake else {}))
CL=[('cloud1',-690,-330,.86,-1.,0.),('cloud0',700,-350,.95,1.,.06),('cloud2',-860,-60,.80,-1.,.10),('cloud1',880,-40,.74,1.,.14),('cloud2',-330,-560,.90,-.7,.05),('cloud0',360,-585,.86,.8,.02),('cloud0',-560,150,.62,-1.1,.18),('cloud2',600,170,.66,1.1,.2)]
def clouds(S,t):
    p=step(t)
    for i,(n,x,y,s,d,dl) in enumerate(CL):
        u=clamp((p-POP1-dl)/1.15); w=ease_in(u,1.5) if u<1 else 1; jolt=-26*d*(p>=POP1 and u<=0.12); X=x+d*(1500*w)+jolt+7*sin(p*.8+i*2); Y=y-130*w+4*sin(p*.7+i)
        if w<1: S.sprite(getattr(S,'p_'+n),X,Y,scale=s*1.05,z=2300,flip=i%2==1,rot=2*sin(i*3)+7*d*w,shadow=.4,shadow_blur=14,shadow_off=(6,12))
    if t<POP1+1.: bank(S,t)
def bank(S,t):
    """heaven's own cloud bank stays at the top edge, with its lace; for the bread it comes down"""
    p=step(t)
    yb=keys(p,[(0,-505),(1.6,-505),(3.1,-560),(5.0,-560),(5.75,-322),(6.85,-330),(7.35,-560)])
    for k,(x,f) in enumerate(((-1010,False),(1010,True))): S.sprite(S.p_lace,x+4*sin(p*.5+k),yb+22,w=2020,anchor=(.5,0),flip=f,z=2600,opacity=.75)
    for k,(x,f) in enumerate(((1090,True),(-1090,False))): S.sprite(S.p_cloud,x+9*sin(p*.45+k),yb+38,w=2230,anchor=(.5,1),flip=f,z=2500,shadow=.35,shadow_blur=14,shadow_off=(5,12))
def bird(S,x,y,i,h,p,d,z=0,fr=None):
    """d = -1 flies left; two wing beats made by squeezing the cut-out"""
    k=(int(p*8)+i)%3 if fr is None else fr; j=(1,2,4,1,2)[i%5]; faceL={1:False,2:True,4:False}[j]; S.sprite(S.birds[j],x,y-(8 if k==0 else 0),h=h,sy=(1.,.62,.86)[k],rot=(-8,10,2)[k]*(1 if d>0 else -1),flip=(d<0)!=faceL,z=z,shadow=.3,shadow_blur=6,shadow_off=(4,9),rim=.2)
def birds(S,t):
    p=step(t)
    for i in range(18):          # out of the sun, to all sides
        t0=1.25+.055*i+.06*rnd(i,'b'); u=p-t0; T=2.3+.8*rnd(i,'T')
        if not 0<=u<T: continue
        sx,sy,sc=sunpos(t0); d=1 if i%2 else -1; a=(-14+(i*31%80))*pi/180; v=rnds(300,680,i,'v'); R=250*sc+v*u; X=sx+d*cos(a)*R; Y=sy-sin(a)*(250*sc+v*.62*u)+rnds(10,46,i,'g')*u*u+10*sin(p*5+i); bird(S,X,Y,i,rnds(104,150,i,'h')*min(1,.4+u*3),p,d,z=900)
    if T1<=t<15.2: return
    for i in range(3):           # afterwards three of them keep circling, small
        if p>3.2: a=p*.55+i*2.1; bird(S,(-560,620,-700)[i]+190*cos(a),(-300,-330,-120)[i]+50*sin(a*2),i,54,p,-1 if sin(a)>0 else 1,z=1500)
# ---- the square ----
def town(S,t):
    p=step(t)
    if 7.15<t<CUT: cx,cy,_=cam(t); S.sprite(S.p_cloud1,FX-.579*cx+6*sin(p*.7),2-1.06*cy+3*sin(p*.9),w=600,anchor=(.5,.5),z=2200,bright=1.18,sat=.7,add=(.06,.05,.02),shadow=.35,shadow_blur=14,shadow_off=(6,12))
    HZ=(.62,.74,.86); [S.sprite(S.far,k*1056+140,486,w=1600,anchor=(.5,1),z=1900,flat=.34,flatcol=(.13,.27,.55),bright=.9,crop=(.17,0,.83,1),flip=k%2==1) for k in(-1,0,1)]
    k=dict(shadow=.40,shadow_blur=16,shadow_off=(9,9),z=420)
    S.sprite(S.p_tree,960,340,h=430,anchor=(.5,1),flip=True,wave=(2.5,170,p*1.7,1),wave_pin='bottom',**{**k,'z':800})
    c=t>=CUT; low=T1<=t<T3+.4
    if not low: S.sprite(S.p_chapel,-545 if c else -430,330,h=560,anchor=(.5,1),**k); S.sprite(S.p_tree,-476 if c else -272,344,h=350,anchor=(.5,1),wave=(2.2,150,p*1.8,1),wave_pin='bottom',**{**k,'z':415}); S.sprite(S.p_hut,-905,346,h=430,anchor=(.5,1),**k);
    S.sprite(S.c_palace,515,346,h=640,anchor=(.5,1),crop=(0,0,1,.935),**k); S.sprite(S.p_hut,2330,350,h=440,anchor=(.5,1),flip=True,**k);
    if not low: bunting(S,t)
    S.sprite(S.p_ground,500,258,w=4700,anchor=(.5,0),z=230)
def rope_y(x,x0,y0,x1,y1,sag): u=(x-x0)/(x1-x0); return y0+(y1-y0)*u+4*sag*u*(1-u)
ROPES=[(-1330,-190,-905,-20,46),(-905,-20,-520,-165,40),(690,-150,1130,-60,60)]
def bunting(S,t):
    import skia; p=step(t); cols=[(1,1,1),(1.35,1.15,.35),(.45,.75,1.1),(.55,.95,.45),(1.25,1.2,1.1)]
    for j,(x0,y0,x1,y1,sag) in enumerate(ROPES):
        if j==1 and t>=CUT: x1-=115
        sg=sag+2*sin(p*1.1+j); mx,my=(x0+x1)/2,(y0+y1)/2
        def rope(c,x0=x0,x1=x1,y0=y0,y1=y1,sg=sg):
            q=skia.Path(); q.moveTo(x0-mx,y0-my)
            for i in range(1,25): X=x0+(x1-x0)*i/24; q.lineTo(X-mx,rope_y(X,x0,y0,x1,y1,sg)-my)
            c.drawPath(q,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=3,Color=0xFF3A2A1C))
        S.draw2d(rope,x=mx,y=my,w=int(abs(x1-x0)+20),h=int(abs(y1-y0)+2*sag+60),z=420); n=int((x1-x0)/62)
        for i in range(n): X=x0+(x1-x0)*(i+.5)/n; c=cols[(i+j)%5]; S.sprite(K+'trumpet_banner.png',X,rope_y(X,x0,y0,x1,y1,sg)-1,h=46,anchor=(.5,.04),rot=5*sin(p*2.2+i*.9+j),z=420,tint=c if (i+j)%5 else (1,1,1),sat=1. if (i+j)%5==0 else .35,shadow=.3,shadow_blur=5,shadow_off=(4,6))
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
        if not rows[0]<=y<rows[1]: continue
        a,fc,dl=folk_state(i,t); dx=0
        if t>=CUT and x<0: x=-985+(x+985)*.62           # they leave open ground to the left of the barrel, for the Marotte
        if 4.0<t<5.4 and abs(x)<700: dx=-26*(1 if x>0 else -1)*smooth((step(t)-4.)/.5)
        if i==8 and 5.75<step(t)<8.: q=step(t)-BONK; a='stand'; fc='happy' if q<0 else 'shock' if q<.5 else 'scared' if q<.875 else 'calm'; dl=0.; h=h*(.90 if 0<=q<.12 else 1.04 if .12<=q<.25 else 1.)
        L.append((x+dx,y,h,a,fc,bool(f),dl,dict(who=w,id=i))); ground(S,x+dx,y+1,h*.36,14,.36)
    S.crowd.draw(L,t)
BONK=6.375
def bonk(S,t):
    """one loaf finds the scholar, and stays"""
    p=step(t); q=p-BONK
    if not -.625<=q<1.6: return
    y=78+q*1050 if q<0 else [92,40,30,62,78][min(4,int(round(q*8)))]; S.sprite(S.loaf[1],228+(q*-30 if q<0 else 0),y,w=74,rot=(300*q if q<0 else [0,-14,10,6,-4][min(4,int(round(q*8)))]),shadow=.36,shadow_blur=6,shadow_off=(3,7))
def tub(S): ground(S,4,378,250,34,.5); S.sprite(S.c_tub_lid,0,384,h=272,anchor=(.5,1),**SH)
# ---- the Fool ----
def eyefx(f): return {'eyes':dict(emit=.3)} if f in('power','mad','blank','cruel') else None
X1=dict(FLOAT,armL=140,foreL=-14,armR=-72,foreR=-30,torso=-6,legL=26,shinL=-14,legR=-14,shinR=8)      # the two joyful poses: always an X, never a cross,
X2=dict(FLOAT,armL=98,foreL=26,armR=-112,foreR=-14,torso=7,head=-6,legL=14,shinL=-6,legR=-28,shinR=22)  # one arm always higher than the other
def fool_state(t):
    p=step(t); d=dangle(p,1.1); C1=('compass',)
    if p<3.125:        # floats down out of the ring, exactly as he left the cave; the sway fades in
        k=ramp(p,.0,.5); y=keys(p,[(0,-51),(1.25,-51),(1.5,-68),(3.0,GY-6),(3.125,GY)],ease=lambda u:u*u*(3-2*u)); sw=sin(p*2.6)*k; w=sin(p*1.7)*k; g=smooth(clamp((p-1.5)/.4))*smooth(clamp((3.1-p)/.4))
        return dict(x=0,y=y+3*w,flip=False,pose=add(FLOAT,dict(torso=2.5*sw,head=3*w,armL=5*sw+4*g,armR=5*w,legL=4*sw-8*g*sw,legR=-3*w,shinR=5*g),{a:b*k for a,b in dangle(p,1.5).items()}),face='power',show=C1)
    if p<3.375: return dict(x=0,y=GY,flip=False,pose=add(dict(torso=3,head=6,armL=22,foreL=-6,armR=-12,foreR=-24,legL=14,legR=-12,h_compass=62,root=(0,0,10 if p<3.25 else 0)),d),face='blink' if p<3.25 else 'happy',show=C1)
    if p<POP2-.01:     # behind the tub: sees the loaf, lifts the compass high, draws
        if p<4.: a=dict(armL=12,foreL=22,armR=-22,foreR=-62,h_compass=50,head=7,torso=4,legL=10,legR=-10); f='curious'
        elif p<4.125: a=dict(armL=18,foreL=20,armR=-112,foreR=-16,h_compass=45,head=-6,torso=-7,legL=10,legR=-10); f='power'
        else: a=dict(armL=14,foreL=26,armR=-104+4*sin(p*20)*(p<4.6),foreR=-22,h_compass=52,head=6,torso=6,legL=10,legR=-10); f='power'
        return dict(x=0,y=GY,flip=False,pose=add(a,d),face=f,show=C1)
    if t<6.97:         # dances behind the heap
        k=int((p-POP2)*2.0001)%2; hop=-12*abs(sin((p-POP2)*2*pi)) if p>5.6 else 0
        return dict(x=0,y=GY,flip=False,pose=add(X2 if k else X1,dict(head=4*sin(p*5),torso=1.5*sin(p*5),crest=12*sin(p*6),root=(0,0,hop)),dangle(p,1.6)),face='shock' if p<POP2+.25 else 'delight' if p<5.75 else ('laugh' if int(p*2)%3 else 'delight'),show=C1)
    if t>=9.22 and t<CUT:       # the circle round himself: crouch, up, a paper turn, and there he stands
        q=int(round((p-9.25)*8)); up=dict(armL=70,foreL=-40,armR=-128,foreR=6,h_compass=44,head=8,torso=-4,legL=24,shinL=-16,legR=-15,shinR=5)
        a=[dict(armL=34,foreL=50,armR=-6,foreR=-58,h_compass=56,head=12,torso=9,legL=22,shinL=-20,legR=-18,shinR=18,root=(0,0,10)),dict(up,root=(0,0,-10)),dict(up,root=(0,0,-22,.42,1)),dict(up,root=(0,0,-22,.42,1)),dict(up,root=(0,0,4))][min(max(q,0),4)] if q<5 else dict(BASE,**VPOSE)
        return dict(x=FX,y=FY,flip=q>=3,pose=add(a,dangle(p,1.5 if q<6 else .7)),face='smug' if q<1 else 'power',swap={'mouth':'grin'} if q>=4 else None,show=C1)
    if t<CUT:          # over the roof he comes, lands on the free side of the house and conducts
        p+=SH3
        x,y=keys(p,[(7.75,(HX-900,150)),(7.875,(HX-420,40)),(8.0,(HX+170,50)),(8.125,(HX+520,215)),(8.25,(HX+600,440))],ease=lin); fc='power' if p<SIT3+.25 else 'delight'
        if p<8.25: a=dict(FLOAT,torso=-14 if p<8.1 else -2)
        elif p<8.375: a=dict(armL=24,foreL=-6,armR=-10,foreR=-24,h_compass=62,torso=5,head=8,legL=16,legR=-12,root=(0,0,9))
        elif p<POP3+.125: a=dict(armL=118+3*sin(p*9),foreL=2,armR=-8,foreR=-44,h_compass=56,head=12,torso=-9,legL=22,shinL=-8,legR=-16,shinR=4)
        elif p<SIT3-.1: a=dict(armL=148,foreL=-6,armR=-20,foreR=-60,h_compass=56,head=16,torso=6,legL=14,legR=-24,shinR=18,root=(0,0,-8))
        elif p<SIT3+.2: a=dict(armL=32,foreL=6,armR=-4,foreR=-46,h_compass=62,head=-4,torso=-10,legL=20,shinL=-16,legR=-14,shinR=12,root=(0,0,6))
        else: k=int((p-SIT3)*2.0001)%2; a=add(X2 if k else X1,dict(head=5*sin(p*6),torso=2*sin(p*5),root=(0,0,-16*abs(sin((p-SIT3)*2*pi)))))
        return dict(x=x,y=y,flip=False,pose=add(a,d),face=fc,show=C1)
    # on the tub, over all of them
    base=BASE; br=1.2*sin(p*1.6)*(CUT+.3<p<T1 or T3<p<CR)      # he breathes, but not in the two pictures where only one thing may move
   
    L=dict(eyes='left'); k=1.38; IN=dict(armL=24,foreL=-86,armR=-6,foreR=-30)          # the crown is too big for him: k times the one that will sit there in the end
    F=[(CUT,'power',VPOSE,{'mouth':'grin'}),(10.75,'delight',dict(armL=138,foreL=-8,armR=-2,foreR=-34,head=6,torso=6,legL=22,shinL=-14),None),
       (11.75,'calm',dict(armL=24,foreL=34,armR=-2,head=17,torso=7,crest=12),{'eyes':'right','brows':'one','mouth':'flat'}),                 # one short look down at the Marotte ...
       (12.,'wonder',dict(armL=62,foreL=30,armR=2,head=-16,torso=-11,crest=-18),{'eyes':'left','brows':'up','mouth':'o'}),                  # ... and away: there is something golden
       (12.75,'calm',dict(armL=26,foreL=60,head=8,torso=1,crest=14),{'eyes':'fwd','brows':'flat','mouth':'flat'}),(13.,'calm',dict(armL=26,foreL=60,head=7,torso=1,crest=14),{'eyes':'closed','brows':'flat','mouth':'flat'}),(13.125,'calm',dict(armL=26,foreL=60,head=-14,torso=-4,crest=-16),{'eyes':'left','brows':'flat','mouth':'flat'}),
       (CR-.375,'curious',dict(armL=62,foreL=2,head=-13,torso=-7,crest=-16),{'eyes':'left','brows':'up','mouth':'smirk'}),(CR-.25,'delight',dict(armL=74,foreL=-6,armR=0,head=-14,torso=14,crest=-16),L),(CR-.125,'power',dict(armL=164,foreL=8,armR=0,head=3,torso=1),{'eyes':'up'}),
       # it sits as a crown should, on top of the cap; he is very pleased: four poses
       (CR,'power',dict(armL=150,foreL=60,armR=0,head=0,torso=0,crown=(0,0,-225,k,k)),{'mouth':'smirk'}),(CR+.125,'power',dict(IN,head=-5,torso=-6,crown=(0,0,-205,k,k)),{'mouth':'smirk'}),
       # it is too big: it tips, slides to the brow, drops over his eyes. He does not move a finger
       (CR+.5,'power',dict(IN,head=-5,torso=-6,crown=(12,60,-130,k,k)),{'mouth':'flat','eyes':'fwd'}),(CR+.625,'power',dict(IN,head=-4,torso=-6,crown=(15,50,120,k,k)),{'mouth':'o','eyes':'up'}),
       (CR+.75,'blink',dict(IN,head=9,torso=2,root=(0,0,7),crown=(3,8,500,k,k*.92)),{'mouth':'o'}),(CR+.875,'blink',dict(IN,head=2,torso=-3,crown=(6,8,462,k,k)),{'mouth':'flat'}),(CR+1.125,'blink',dict(IN,head=-5,torso=-3,crown=(6,8,466,k,k)),{'mouth':'wobble'}),
       (CR+1.375,'blink',dict(IN,head=5,torso=-4,crown=(6,8,464,k,k)),{'mouth':'grin'}),(15.375,'power',dict(armL=132,foreL=96,armR=-2,head=-4,torso=-3,crest=14,crown=(-3,0,96,1.12,1.12)),{'mouth':'grin'})]
    if p>=15.6: return dict(x=0,y=180,flip=True,pose=add(dict(armL=16,foreL=20,armR=-16,foreR=-30,h_compass=60,legL=-2,legR=3,head=-3,torso=-1.5),dangle(p,.7)),face='power',swap={'mouth':'smirk'},show=('compass','crown'))      # scene 06 begins with exactly this
    i=max([0]+[j for j,f in enumerate(F) if p>=f[0]-.06]); _,fc,a,sw=F[i]; return dict(x=0,y=180,flip=True,pose=add({**base,**a},dict(torso=br,head=br*.5),dangle(T1 if T1<=p<11.7 else 11.75 if T1<=p<11.95 else 12. if T1<=p<T2 else p,.7),{'earL':(14,-12,6)[int((p-13.125)*8)],'earR':(-12,10,-5)[int((p-13.125)*8)]} if 13.125<=p<13.4 else {}),face=fc,swap=sw,show=('compass','crown') if p>=CR-.06 else C1,hide=('eyes','brows') if CR+.7<=p<15.3 else ())
BASE=dict(armL=20,foreL=34,armR=-4,foreR=-26,h_compass=60,legL=17,shinL=-8,legR=-13,shinR=5)
VPOSE=dict(armL=46,foreL=-88,armR=-128,foreR=10,head=9,torso=-8,h_compass=40,legL=30,shinL=-24,legR=-15,shinR=5,crest=10)      # the show-off: compass high, fist on the hip, one knee bent. Never two arms out (it would read as a cross before that halo)
def fool(S,t):
    f=dict(fool_state(t)); x,y=f.pop('x'),f.pop('y'); kw=dict(shadow=.42,shadow_blur=9,shadow_off=(5,8),rim=.15,seed=4,parts_fx={**(eyefx(f['face']) or {}),**({'crown':dict(glint=.9*math.exp(-abs(t-CR-.14)*7))} if CR-.06<=t<CR+.6 else {})} or None)
    if 3.0<t<CUT: ground(S,x,max(y,440 if t>6.97 else y)+2,190,20,.42 if y>300 else .2)
    if t>=CUT: ground(S,x,y+2,130,18,.5)
    b=3.2*ramp(t,.1,.6)*(1-ramp(t,15.45,15.88))/cam(t)[2]**.7       # a paper edge like the villagers have: he stands clear of sky, sun and crowd
    if b>.2:
        for i in range(10): a=i*pi/5; S.fool.draw(x+b*cos(a),y+b*sin(a),520,t=t,**f,seed=4,flat=1.,flatcol=(.95,.90,.78),shadow=.42 if i==2 else 0.,shadow_blur=9,shadow_off=(5,8))
        kw['shadow']=0.
    return S.fool.draw(x,y,520,t=t,**f,**kw)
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
        for i,(x,y) in enumerate(H): one(i*7+12,LX+x*(.98)+rnds(-5,5,i),LY-20+y*1.0-(12 if rnd(i,int(p*8))<.3 else 0),66,rot=rnds(-16,16,i,int(p*8)))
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
        if (fr and not(abs(x)<150 and y<130))!=front: continue      # never in front of the Fool
        if u>=1: ground(S,x,gy+w*.30,w*.9,10,.3)
        S.sprite(S.loaf[i%27],x,y,w=w,rot=rot,shadow=.34,shadow_blur=8,shadow_off=(5,9))
def eaters(S,t,front):
    """people of the Regensburg manna page itself"""
    p=step(t)
    if t>=CUT: return
    if front:
        if t<4.9 or p<5.5: 
            if p>3.4 or t<4: ground(S,-420,506,230,20); S.sprite(S.c_sad,-420,508+1.5*sin(p*1.5),h=250,anchor=(.5,1),rot=.8*sin(p*1.2),**SH)
        if 5.75<=p: u=p-5.75; dy=-14 if u<.2 else 0; ground(S,-420,506,230,20); S.sprite(S.c_bender,-430,510+dy,h=262,anchor=(.5,1),rot=2.5*(1 if int(p*4)%2 else -1),**SH)
        if 6.0<=p: dy=-16 if p<6.2 else 0; ground(S,505,506,180,20); S.sprite(S.c_pair,520,512+dy,h=400,anchor=(.5,1),rot=1.2*(1 if int(p*3)%2 else -1),**SH)
# ---- miracle 3: the house puts its hat on ----
def housem(cx,by,s,sx,sy,rot,pad=0): return mat(cx,by,rot,s*sx,s*sy,549+pad,800+pad)
def house(S,t):
    p=step(t); q=p-POP3; k=dict(shadow=.42,shadow_blur=16,shadow_off=(8,10)); sx=sy=1.; up=0; rot=0
    ground(S,HX-10,HY-34,520,54,.42); ground(S,HX+60,HY-4,430,34,.45)
    if p<POP3: S.sprite_m(S.hhalf,housem(HX,HY,HS,1,1,0),**k); S.sprite(P2+'ladder.png',HX-10,HY-2,scale=.70,anchor=(.5,1),rot=9,**SH); return
    i=int(round(q*8)); st=[(1.06,.90,0,0),(1.09,.84,0,0),(.94,1.10,-150,-3),(1.12,.84,0,2),(.97,1.05,0,-1),(1.01,.985,0,0)]; sx,sy,up,rot=st[min(i,5)]
    M=housem(HX,HY+up,HS,sx,sy,rot)
    if q<SIT3-POP3-.01:
        S.sprite_m(S.house_bald if hasattr(S,'house_bald') else S.c_house_bald,M,**k); ry=[-205,-196,-166][min(i,2)]; rr=[-7,5,0][min(i,2)]; S.sprite_m(S.c_roof,housem(HX+(14,-8,0)[min(i,2)],HY+ry,HS*(.8 if i==0 else 1.),1,1,rr,10),shadow=.35,shadow_blur=20,shadow_off=(10,40),rim=.2)
    else:
        S.sprite_m(S.hdone,M,**k)
    # the scaffold falls off in pieces
    if q<1.4:
        for j in range(6): a=rnds(-1,1,j,'sa'); u=q; x=HX+110+a*150+a*260*u; y=min(HY+30+10*j,HY-190+rnds(-60,60,j)-240*u+620*u*u); S.sprite(C2+'beam.png',x,y,w=210,rot=60*a+300*a*u if y<HY+30+10*j else 8*a,**SH)
    if 0<=q-(SIT3-POP3)<.6:      # dust
        v=q-(SIT3-POP3); r=np.random.RandomState(4); n=40; X=HX+r.uniform(-290,290,n)*(1+v*.8); Y=HY+6-r.uniform(0,60,n)*v*2; S.points(np.stack([X,Y],1),r.uniform(40,110,n)*(1+v),(.86,.76,.56,.40*(1-v/.6)))
    if p>SIT3+.4:                # and at once there is a fire in the hearth
        for j in range(5):
            a=((p-SIT3-.4)*.55+j/5)%1; 
            if (p-SIT3-.4)*.55+j/5>=1 or a<(p-SIT3-.4)*.55+.001: S.sprite(S.p_cloud2,HX+296+60*a+14*sin(a*6+j),HY-500-170*a,w=40+110*a,opacity=.75*(1-a),rot=20*sin(j+a*3),bright=1.25,sat=.3)
def builders(S,t):
    p=step(t); u=p-POP3; kw=dict(SH)
    if t<7.6: return
    x=HX-330; pose=dict(torso=2.6*sin(p*6.2),shovel=5*sin(p*6.2+.9),head=2*sin(p*3.1)) if u<-.6 else dict(torso=-7,head=-24,shovel=22,root=(0,0,-20 if .1<u<.3 else 0)) if u<.35 and u>=-.02 else dict(torso=0,head=-6) if u<0 else dict(torso=-9,head=-20,root=(0,0,-14)) if u<.5 else dict(torso=3*sin(p*8),head=-6+8*sin(p*8),root=(0,0,-20*abs(sin(p*8)))) if u<1.7 else dict(torso=2,head=5*sin(p*3)); ground(S,x,452,180,20); S.b1.draw(x,452,400,t=t,pose=pose,seed=6,hide=() if u<.62 else ('cap',),**kw)
    x=HX+keys(p,[(7.5,470),(8.375,352),(20,352)],ease=lin); mv=p<8.375; pose=dict(walk(p,.95,.6,4),armL=0,armR=0) if mv else dict(legL=-6,legR=4,torso=-5 if u<.35 else 3*sin(p*7),head=-14 if u<1.2 else 6*sin(p*5),root=(0,0,0 if u<.5 else -18*abs(sin(p*7)))); drop=u>=.5
    ground(S,x,470,170,20); S.b2.draw(x,470,392,t=t,pose=add(pose,dict(beam=2*sin(p*5))),flip=True,seed=7,hide=('beam',) if drop else (),**kw)
    if drop: v=min(1,(u-.5)/.35); S.sprite(C2+'beam.png',x-40-60*v,300+192*v*v,w=380,rot=-8+14*v if v<1 else 2,**kw)
HATS=[('hat_mauve.png',-420,96),('hat_straw.png',-210,120),('hat_grey.png',40,84),('hat_mauve.png',250,90),('hat_straw.png',430,110),('hat_grey.png',-560,80),('b_cap',-330,92),('hat_mauve.png',120,84),('hat_straw.png',560,104)]
def hats(S,t):
    p=step(t); 
    if not 9.45<p<11.9: return
    cx=HX
    for i,(n,x,w) in enumerate(HATS):
        t0=9.5+.05*i; u=(p-t0)/(1.75+.35*rnd(i,'h')); 
        if not 0<=u<=1: continue
        y=620-rnds(3300,3900,i,'k')*u*(1-u); S.sprite(C2+'b_cap.png' if n=='b_cap' else K+n,cx+x+90*(rnd(i,'d')-.5)*u*2,y,w=w,rot=(520*u+40*i)*(1 if i%2 else -1),shadow=.3,shadow_blur=12,shadow_off=(8,16),z=-60)
# ---- the crown ----
CX,BY,BH=286,506,476
def bearer_pose(t,k):
    p=step(t); tr=0 if p<13. or p>=CR-.375 else .7*(-1)**int(p*8); arm='armR' if k==0 else 'armL'
    if p>=CR-.25: return dict([(arm,-34)],torso=-5,head=-12 if p<14.25 else 8)          # thrown
    if p>=CR-.375: return dict([(arm,2)],torso=5,head=0)                                # wind-up
    return dict([(arm,-20+tr)],torso=-2+tr*.4,head=-6)
def bearers(S,t):
    """they come up from below with the crown already high: two poses, then they stand still"""
    p=step(t)
    if p<11.875: return
    q=[]; kn=clamp((p-11.625)/.375)
    for k,(P_,X,f,s) in enumerate(((S.cp,CX-143,False,21),(S.co,CX+123,True,22))):
        ground(S,X,BY-2,230,22,.42*kn); M=P_.draw(X,BY+330*(1-kn)**2,BH,t=min(t,T1) if t<T2 else t,pose=bearer_pose(t,k),face='happy' if p<14.2 else 'calm',hide=('crown',),flip=f,seed=s,**SH); q.append(P_.point(M,'crown',P_.parts['crown']['pivot'][0],P_.parts['crown']['pivot'][1]))
    S.hands=((q[0][0]+q[1][0])/2,(q[0][1]+q[1][1])/2)
def crown(S,t,M):
    """from their four hands through the air into his one"""
    p=step(t)
    if p<11.875 or p>=CR-.06: return
    kw=dict(shadow=.35,shadow_blur=8,shadow_off=(4,8),rim=.2); g=.8*math.exp(-abs(t-12.05)*5)+(.35+.35*sin(t*5) if t>T2 else 0); x,y=S.hands; r=0
    if p>=CR-.25: hx,hy=S.fool.point(M,'foreL',60,440); (x,y,r)=((x*.45+hx*.55,min(y,hy)-26,-28),(hx,hy-10,-8))[0 if p<CR-.125 else 1]
    S.sprite(FO+'motley/crown.png',x,y+8,w=126 if p<CR-.25 else 112 if p<CR-.125 else 98,anchor=(.5,.72),rot=r,glint=g,**kw)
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
    if p<10.5 or T1<=t<14.9: return
    if t<T1:                                   # three hops
        n=int(round((p-10.5)*8)); x=MX-520+520*(n+1)/7.; up=n%2==0; ground(S,x+6,y+3,90 if up else 120,12,.25 if up else .42); S.mar.draw(x,y-(54 if up else 0),250*MK,t=t,pose=dict(root=(-13 if up else 9,0,0),head=8 if up else -10,earL=-18 if up else 14,earR=18 if up else -14,crest=-14 if up else 12),face='happy',**k); return
    lean,hd,f,sw=(4,-7,'sad',None) if p>=15.5 else (-9,-8,'worry',{'eyes':'up','brows':'sad'})
    ground(S,MX+6,y+3,120,14,.45); S.mar.draw(MX,y,250*MK,t=t,pose=dict(root=(lean,0,0),head=hd,earL=-6,earR=6,crest=-8 if p<15.5 else 12),face=f,swap=sw,**k)
BX,BYM,BHM=-545.,500.,660.
def marotte_big(S,t):
    """11.125-12.5, low and close: it comes up from below, leans to him, jumps, he looks, he looks away; its smile goes and nothing at all moves until the camera leaves.
    (flip mirrors the angles: minus leans to him)"""
    if not T1<=t<13.: return
    out=-190*smooth(clamp((t-T2+.04)/.42)); p=step(t); n=int(round((p-T1)*8))      # out: near the lens it leaves the picture faster than he does
    #   n: dx, dy, lean, head, ears, face, eyes, brows
    A=[(-30,560,-4,0,0,'happy','up','up'),(-10,-70,-6,6,-26,'happy','up','up'),(0,26,-14,-10,18,'happy','up','up'),(0,0,-15,-14,0,'happy','up','up'),(6,-46,-17,-12,-24,'laugh','up','up'),(6,8,-17,-16,12,'laugh','up','up'),(6,0,-17,-16,0,'delight','up','up'),
       (6,0,-17,-16,0,'calm','up','up'),(14,0,-20,-15,4,'worry','up','sad'),(14,0,-20,-15,4,'worry','up','sad')]
    dx,dy,lean,hd,ea,f,ey,br=A[min(n,len(A)-1)]
    S.marB.draw(BX+dx+out,BYM+dy,BHM,t=T1,pose=dict(root=(lean,0,0),head=hd,earL=-6+ea,earR=6-ea,crest=-8-ea*.6,thread=30+ea*.5),face=f,swap={'eyes':ey,'brows':br,**({'mouth':'flat'} if f=='calm' else {})},flip=True,seed=12,rim=.12,z=0,shadow=.45,shadow_blur=16,shadow_off=(12,16))
GREY='uniform float K; vec4 image(vec2 p){ float d=length((p-vec2(0.,.07))*vec2(1.,1.)); float a=smoothstep(.55,1.25,d); return vec4(mix(vec3(1.),vec3(.62,.70,.82),a*K),1.); }'
GLOW='uniform vec2 L; uniform float K; vec4 image(vec2 p){ float d=length(p-L); vec3 c=vec3(1.0,.80,.42)*K*(.16*exp(-d*d*1.1)+.05); return vec4(c,1.); }'
def light(S,t):
    """before the sun wakes the square is grey and cold; then warm light from the top"""
    k=1-ramp(t,POP1,POP1+.5); 
    if k>.01: S.shader(GREY,dict(K=float(k)),blend='mul',res=.5)
    x,y,s=sunpos(t); X,Y=S.project(x,y,3000); S.shader(GLOW,dict(L=(X/540,-Y/540),K=float(1-k)*(1. if t<CUT else .45)),blend='add',res=.5)
def draw(S,t):
    x,y,zm=cam(t); S.camera(x,y,0,zm); S.post.update(paper=.34,vig=.32,sat=1.06,contrast=1.11,bloom=.35)
    w=11.9 if T1<=t<T2 else t      # in the two-shot the world holds its breath
    sky(S,t); clouds(S,w); town(S,t); birds(S,t)
    th=t+SH3
    if 6.65<t<CUT: house(S,th)
    if t<CUT:
        folk(S,t,(0,400)); rain(S,t,False)
        if t<3.0: M=fool(S,t); tub(S)
        else: M=fool(S,t) if t<6.97 else None; tub(S)
        bread(S,t); folk(S,t,(400,999)); bonk(S,t); eaters(S,t,True); rain(S,t,True); builders(S,th); hats(S,th)
        if t>=6.97: fool(S,t)
    else:
        folk(S,w,(0,400)); rain(S,w,False); tub(S); M=fool(S,t); folk(S,w,(400,999)); rain(S,w,True); kneelers(S,w); marotte(S,t); bearers(S,t); crown(S,t,M); marotte_big(S,t)
    light(S,t)
    # the circles, last: light lies on everything
    sx,sy,s=sunpos(t); k1=1.15*(1-ramp(t,POP1,POP1+.35))
    if t<POP1+.35: ring(S,sx,sy,330*s,1.,(1.-.72*ramp(t,.04,.34) if t<.85 else 1.05*(1-ramp(t,POP1,POP1+.35))),0,z=3000); 
    if .3<t<.85: ring(S,sx,sy,330*s,ramp(t,.35,.85,ease=lin),1.05,1.3*(t<.87),z=3000)
    flash(S,sx,sy,430*s,.55*math.exp(-max(0,t-POP1)*7)*(t>=POP1),z=3000)
    if 4.05<t<POP2+.25: ring(S,LX,LY-34,104,ramp(t,4.08,4.58,ease=lin),1-ramp(t,POP2,POP2+.25),1.*(t<4.6))
    flash(S,LX,LY-40,150,math.exp(-max(0,t-POP2)*8)*(t>=POP2))
    if 8.02<th<POP3+.3 and t<9.2: ring(S,HX,HY-430,262,ramp(th,8.06,8.55,ease=lin),1-ramp(th,POP3,POP3+.3),1.*(th<8.57))
    if t<9.2: flash(S,HX,HY-430,260,.8*math.exp(-max(0,th-POP3)*8)*(th>=POP3))
    # the circle round himself, and the cut that hides in its flash: same place, same size, now it is his halo
    if 9.34<t<CUT: ring(S,FX,FY-501,231,ramp(t,9.37,9.87,ease=lin),1.05+.5*ramp(t,10.08,CUT),1.*(t<9.89)); flash(S,FX,FY-501,300,.85*ramp(t,10.08,CUT,ease=ease_in))
    if CUT<=t<CUT+.7: ring(S,sx,sy,330*s,1.,1.5*(1-ramp(t,CUT+.05,CUT+.7)),0,z=3000); flash(S,sx,sy,300,.85*math.exp(-(t-CUT)*7),z=3000)
