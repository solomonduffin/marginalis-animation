"""s07 THE TOWER, version 3 (24 Dec, 13:15, after the stranger), 28 s. His hand draws the line and the tower comes out of it; the wheel; the trumpets; the throne; she nestles against him, he does not know her, he looks at the Compass, his grin comes back, the hand opens; the fall."""
from kit import *
from kit.puppet import mat
from kit.acting import beats
import sys,os,math,json,numpy as np,skia
sys.path[:0]=['scenes/t_villagers','scenes/t_drolleries','scenes/s02']
from moves import VWALK,WORK,IDLE,LOOKUP
import importlib.util as _iu
def _load(n,p): s=_iu.spec_from_file_location(n,p); m=_iu.module_from_spec(s); s.loader.exec_module(m); return m
dm=_load('dmoves','scenes/t_drolleries/moves.py')
from crowd import Crowd
import valley
DUR=28.
C='assets/cut/s07/'; PL='assets/plates/s07/'; CA='assets/cut/cast/'
# Everything is still drawn in the old coordinates of the tall tower. Storeys 1 and 3 are taken out (fewer things, each a little longer): what stood above them is let down by SB (treadwheel), SU (trumpeters, throne)
YC=-5200.; TOPF=-4800.                       # old coordinates: where the climb ends; the floor of the dais
FL=[430,-570,-1570,-2570,-3570,-4570]        # old coordinates: floor of every storey
SB,SU=1000.,2100.
YE=YC+SU                                     # -3100: the end of the climb in the coordinates of the camera
YI=lambda x:float(np.interp(x,[-500,-353,0,353,500],[-80,-23,0,-23,-80]))      # wall foot
YO=lambda x:float(np.interp(x,[-668,-476,0,476,668],[-64,44,98,44,-64]))       # outer edge of a platform
def floor(k,x,d=.55): return FL[k]+YI(x*.76)*(1-d)+YO(x)*d
# ---------- the beats (clock of the film, seconds) ----------
OPEN,DONE=1.0,2.75                           # the point begins to run up the line and the light opens with it | the hand has gone, storey 0 stands
W0,W1=5.75,7.25                              # the camera stands before the treadwheel
TPT=11.75                                    # the camera has arrived before the throne
NOD,TURN,DIE,REACH,GRAB,LIFT,LEAN,TILT,CREST,FEAR,AWAY=13.625,14.5,15.625,16.375,16.875,17.0,18.0,19.25,20.0,20.625,21.75
LOOK,GRIN=22.5,23.25                         # he turns to the Compass | and the grin is there again
OP,TR,T0=24.125,24.25,24.5                   # his hand opens | the Marotte slips | the camera lets go
yard=lambda t:max(0.,t-OPEN+.04)             # clock of the yard: 0 = dark
VF,VE,TV=1300.,1760.,.6                      # the fall never waits: TV seconds to VF, then faster and faster to VE, the speed of the streaks of scene 8
TL=DUR-1/24                                  # the last frame
IN0,IN1=12.5,13.5                            # after the still view of the throne the camera comes nearer
# ---------- camera ----------
def _trap(t,a,b,ia,ib):
    """from 0 to 1 between a and b with a soft start of ia and a soft stop of ib seconds, steady in between"""
    t=clamp(t,a,b)-a; T=b-a; v=1./(T-ia/2-ib/2)
    if t<ia: return v*t*t/ia/2
    if t<T-ib: return v*(ia/2+t-ia)
    q=T-t; return 1.-v*q*q/ib/2
def camy(t):
    if t>=T0:
        u=t-T0; a=min(u,TV); y=YE+.5*VF*a*a/TV
        if u>TV: v=u-TV; y+=VF*v+.5*(VE-VF)*v*v/(TL-T0-TV)
        return y
    return -800*_trap(t,4.1,W0,.6,.6)-860*_trap(t,W1,8.7,.45,.45)-130*_trap(t,8.5,9.3,.2,.2)-(-YE-1790)*_trap(t,9.1,TPT,.5,.9)
def vel(t): return (camy(t+.02)-camy(t-.02))/.04
def camera(t):
    """it is still while a face changes. At the wheel a little nearer; at the throne first wide and still, then slowly to his eyes, then to the two faces, then back as he holds her out"""
    z=keys(t,[(0,1.),(4.2,1.),(W0,1.15),(W1,1.15),(8.4,1.),(TPT,1.),(IN0,1.),(IN1,2.1),(LIFT,2.1),(LIFT+.625,2.42),(AWAY,2.42),(AWAY+.625,1.72),(T0,1.72),(T0+.6,1.),(DUR,1.)])
    x=keys(t,[(0,0),(4.2,0),(W0,-150),(W1,-150),(8.4,0),(IN0,0),(IN1,128),(LIFT,128),(LIFT+.625,152),(AWAY,152),(AWAY+.625,215),(T0,215),(T0+.7,0),(DUR,0)])
    dy=keys(t,[(0,0),(IN0,0),(IN1,-108),(LIFT,-108),(LIFT+.625,-130),(AWAY,-130),(AWAY+.625,-92),(T0,-92),(T0+.6,0),(DUR,0)]); return x,camy(t)+dy,z
BLUR='''uniform sampler2D tx; uniform float L; uniform float jit;
vec4 image(vec2 p){ vec2 uv=vec2(p.x*R.y/R.x,p.y)*.5+.5; vec4 a=vec4(0); float j=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5; float w=0.; for(int i=0;i<56;i++){ float s=(float(i)+.5+j)/56.-.5; vec4 c=texture(tx,vec2(uv.x,clamp(uv.y+s*L,.001,.999))); a+=c; w+=1.; } a/=w; return vec4(a.rgb/max(a.a,1e-4),a.a); }'''
TORN='''uniform sampler2D tx; uniform float e;      // e: height of the edge of the ground, 0..1 of the picture from below
vec4 image(vec2 p){ vec2 uv=vec2(p.x*R.y/R.x,p.y)*.5+.5; float tear=.030*(vnoise(vec2(uv.x*7.,3.))-.5)+.022*(vnoise(vec2(uv.x*40.,5.))-.5)+.010*(vnoise(vec2(uv.x*210.,2.))-.5); float g=e+tear-uv.y; vec3 c=texture(tx,uv).rgb; float rim=1.-smoothstep(.005,.012,g); c=mix(c,vec3(.50,.36,.22),rim*.8); float a=step(0.,g); float sh=(1.-a)*.55*(1.-smoothstep(0.,.05,-g)); return vec4(mix(vec3(.02,.01,.01),c,a),max(a,sh)); }'''
def goldline():
    x=np.arange(64)-31.5; a=np.clip(np.exp(-(x/2.6)**2)+.30*np.exp(-(x/11.)**2),0,1); o=np.zeros((8,64,4),np.uint8); o[...,:3]=(255,196,84); o[...,3]=(a*255).astype(np.uint8)[None]; return o
def setup(S):
    S.V=valley.load(S); t=S.tex
    S.sky=t(PL+'sky.jpg'); S.wall=[t(f'{PL}wall{i}.png') for i in range(6)]; S.hole={i:t(f'{PL}hole{i}.png') for i in(1,2,3)}; S.plat=[t(f'{PL}plat{i}_l.png') for i in range(5)]
    for n in ('tub','heap','load','pinkhat','layer','redbucket','peek','greyman','jib','hammer','axeman','trowel','mortar','pulley','rope','pole','beam','ladder','wheel','moon','stretcher','basketman','throne','halo','robe','openhand','drop'): setattr(S,'t_'+n,t(C+n+'.png'))
    S.t_train=t(C+'train_r2.png'); S.arms=json.load(open(C+'king3/arms.json')); [t(C+'king3/'+v['img']) for v in S.arms.values()]; [t(C+'king3/'+v['img'][:-4]+'_c.png') for v in S.arms.values()]; S.t_open=t(C+'king2/open_r2.png'); S.t_cushion=t(C+'cushion.png'); S.t_stone=t(CA+'wrk_hod/load.png'); S.t_grip=S.t_gripL=t(C+'king2/fist_r2.png'); S.t_hedge=t(C+'hedge_c1.png'); S.veil=t(PL+'veil_r1.png'); S.streak=t('assets/cut/s08/streak.png'); S.bank=dict(blue=t(PL+'bank_blue.png'),red=t(PL+'bank_red_r1.png'),gold=t(PL+'bank_gold_r1.png')); S.t_basketman=t(C+'basketman_r2.png'); S.t_rim=t(C+'wheel_rim.png'); S.long=json.load(open(C+'king3/long.json')); [t(C+'king3/arm_long'+e+'.png') for e in('','_c')]; S.t_throne=t(C+'throne_r1.png'); S.bd={n:{k:t(f'{C}bird_{n}_{k}.png') for k in('wingA','body','wingB')} for n in('black','green')}
    P=lambda n:Puppet(S,CA+n); S.mason=P('wrk_mason'); S.hod=P('wrk_hod'); S.crank=P('wrk_crank'); S.runner=P('vil_yellow'); S.green=P('vil_green'); S.trp=P('trm_pink'); S.trr=P('trm_red'); S.snail=P('snail'); S.over=P('vil_overseer'); S.redl=P('vil_redhood'); S.lady=P('vil_pilgrim')
    S.let={k:t(C+f'king2/let_{k}.png') for k in 'abcd'}; S.king=Puppet(S,C+'king2'); S.comp=Puppet(S,C+'compass_r2'); S.mar=Puppet(S,'assets/cut/fool/marotte'); S.marA=Puppet(S,C+'marotte_c1'); [t(C+'king2/'+n) for n in WRI.values()]; S.goldline=S.tex(goldline(),'s07gold'); S.crowd=Crowd(S,['kneel_blue','kneel_red','kneel_dark','kneel_green','kneel_beard'],seed=4)
K=dict(shadow=.38,rim=.10,edge=.85)
SK=.30; SZ=1600/SK-1600
# ---------- helpers ----------
def rope(S,x0,y0,x1,y1,w=15,**fx):
    L=math.hypot(x1-x0,y1-y0); a=math.degrees(math.atan2(-(x1-x0),y1-y0)); full=2275*w/60; n=int(L/full)+1; ux,uy=(x1-x0)/L,(y1-y0)/L
    for i in range(n):
        s=i*full; f=min(1,(L-s)/full); S.sprite(S.t_rope,x0+ux*s,y0+uy*s,w=w,rot=a,anchor=(.5,0),crop=(0,0,1,f),**{**dict(shadow=.3,shadow_blur=6),**fx})
def board(S,x0,y0,x1,y1,w=30,tex=None,**fx):
    L=math.hypot(x1-x0,y1-y0); a=math.degrees(math.atan2(-(x1-x0),y1-y0)); t=tex or S.t_beam; tw,th=t.size; f=min(1,L/(th*w/tw)); S.sprite(t,x0,y0,w=w,rot=a,anchor=(.5,0),crop=(0,0,1,f),**{**dict(shadow=.35,shadow_blur=8),**fx})
def foot(S,x,y,w,k=.45): S.points([[x,y+2]],[[w,w*.20]],(.05,.03,.03,k))
def person(S,P,k,x,h,t,pose,face='calm',flip=False,d=.6,seed=1,dy=0,**fx):
    y=floor(k,x,d)+dy; foot(S,x,y,h*.42); return P.draw(x,y,h,t=t,pose=pose,face=face,flip=flip,seed=seed,**{**K,**fx})
def carrier(S,kd,x,y,h,t,ph=0.,rate=1.07,flip=False,seed=1,face='calm',order=False,look=0.,**fx):
    """five different people with different loads and hats. kd: hod (a stone, his white hood) pile (three stones, straw hat) beam (a plank on the shoulder) tub (a tub in both arms) gold (hat pushed back, a pail, he looks up)"""
    p=step(t); s=-1 if flip else 1; q=lambda P,**k:VWALK(P,p,h,rate=rate,ph=ph,**k); sh=('order',) if order else (); d=dict(t=t,face=face,flip=flip,seed=seed,show=sh); sf=dict(shadow=.3,shadow_off=(4,7),shadow_blur=8,edge=.85,tint=fx.get('tint',(1,1,1)))
    if kd in('hod','pile'):
        P=S.hod; ps=q(P,arms=0); ps={**ps,'torso':ps.get('torso',0)+(7 if kd=='pile' else 0),'head':ps.get('head',0)-(5 if kd=='pile' else 0)}; M=P.draw(x,y,h,pose=ps,**d,**fx)
        if kd=='pile':
            w=3*math.sin(p*rate*2*math.pi+ph-.8)
            for i in(1,2): S.sprite_m('assets/cut/cast/wrk_hod/load.png',M['torso']@mat(176-12*i+w*i*2.2,71-150*i,(-11,8)[i-1]+w*i,(.94,.84)[i-1],(.94,.84)[i-1],166,139),**{**sf,'shadow':.35})
            S.sprite_m('assets/cut/cast/hat_straw.png',M['head']@mat(118,46,9,.80,.80,232,128),**sf)
    elif kd=='beam':
        P=S.green; ps=q(P,arms=.3); ps={**ps,'armL':-104+3*math.sin(p*7),'foreL':-62,'torso':4,'head':ps.get('head',0)+5}; b=5*math.sin(p*rate*4*math.pi+ph); Y=y-h*.80; board(S,x-s*150,Y+2-b,x+s*168,Y-22+b,30,**{**sf,'shadow':.35}); P.draw(x,y,h,pose=ps,**d,**fx)
    elif kd=='tub':
        P=S.crank; ps=q(P,arms=0); ps={**ps,'armL':16,'armR':12,'torso':-7,'head':ps.get('head',0)+4}; S.sprite(S.t_tub,x+s*h*.33,y-h*.30+3*math.sin(p*9+ph),h=h*.40,rot=s*(3+2*math.sin(p*9+ph)),flip=flip,anchor=(.45,1.),**sf); P.draw(x,y,h,pose=ps,**d,**fx)       # the tub first: his hands lie over its rim
    else:
        P=S.runner; u=look; ps=q(P,arms=.4); ps={**ps,'head':lerp(ps.get('head',0),-27+2*math.sin(p*3),u),'torso':-7*u,'hat':-20*u,'armL':lerp(ps.get('armL',0),P.rig['up']['armL']+34+4*math.sin(p*8),u),'foreL':lerp(0,P.rig['up']['foreL']-6,u),'armR':-16+3*math.sin(p*5)}
        M=P.solve(x,y,h,ps,flip,seed=seed,t=t); X,Y=P.point(M,'armR',95,215); S.sprite(S.t_tub,X,Y-6,w=h*.29,crop=(.18,0,.80,.36),anchor=(.42,.02),flip=flip,rot=s*5*math.sin(p*5),**sf); P.draw(x,y,h,pose=ps,**{**d,'face':('shock' if p%1.5<.6 else 'happy') if u>.5 and face=='calm' else face},**fx)
# ---------- things far away ----------
DARK='uniform float a,g,r; vec4 image(vec2 p){ float x=abs(p.x)*540.; return vec4(.004,.004,.012,a*(1.-g*exp(-x*x/(r*r)))); }'
def slit(t): return keys(t,[(0,0),(.085,.85),(.55,.84),(1.2,1.)]),keys(t,[(0,90),(.25,270),(.6,470),(1.2,900),(1.7,1700)])
def lit(x,t):
    """how much of the light of the gold line falls on a thing at x: the slit opens like a door, and there is work going on behind it"""
    d=keys(t,[(0,0),(.10,.004),(.4,.12),(1.5,1)]); g,r=slit(t); l=.92*g*math.exp(-(x/r)**2); b=max(d,l); w=1-d; return dict(tint=(b,b*(1-.10*w),b*(1-.34*w)))
EARTH=505.                                   # height at which the ground ends: below it she falls through the red-brown earth (the streaks of scene 8)
def cam(S,t,shift=0.):
    """the camera of one part of the tower"""
    x,cy,z=camera(t); S.camera(x,cy-shift,0,z)
def far(S,t,cy):
    x,_,z=camera(t); S.camera(x,cy*(-YC/-YE),0,z); S.sprite(S.sky,0,-840,scale=1.,z=SZ); S.camera(x,cy,0,z)
    if cy>-2600:
        pl={**valley.PLANES}
        for n,zz in (('far',2700),('castle',1700),('hedge',700),('field',330),('clump_a',760)): v=list(pl[n]); v[4]=zz; pl[n]=tuple(v)
        for n in ('far','castle','hedge'): valley.plane(S,S.V,n,pl)
        S.sprite(S.t_hedge,-190,-70,scale=.5,anchor=(0,0),flip=False,z=690,shadow=.3,shadow_off=(0,-4),shadow_blur=16); valley.plane(S,S.V,'clump_a',pl); valley.plane(S,S.V,'field',pl); S.sprite(S.V['field'],1000,132,scale=.86,anchor=(.5,0),flip=True,z=320,shadow=.3,shadow_off=(0,-4),shadow_blur=16)
# x, y, width, depth: the same banks as before, a little further away, because the tower is lower now. Before the throne they stand exactly where they stood
CL=[('blue',40,-1050,2700,3600,1.),('blue',-90,-1093,2500,2100,.95),('blue',110,-1696,2500,1500,1.),('red',-80,-2288,2500,2100,1.),('red',100,-2790,2500,1500,1.)]
def clouds(S,t,cy):
    x,_,z=camera(t); S.camera(x,cy*(-YC/-YE),0,z)
    for k,(n,x,y,w,zz,o) in enumerate(CL): S.sprite(S.bank[n],x+22*math.sin(t*.25+k*2),y,w=w,tint=(.64,.54,.68) if n=='red' else (1,1,1),z=zz,anchor=(.5,0),flip=bool(k%2),opacity=o,shadow=.30,shadow_off=(0,-3),shadow_blur=22,flat=.34 if n=='red' else 0.,flatcol=(.20,.05,.065))      # the red banks step back: their black rings were as strong as the king
    cam(S,t)
# ---------- tower ----------
XB=[-510,-353,-235,-118,0,118,235,353,510]
def born(c,j):
    """when the stone of course c (from the top), column j jumps out of the line: the point of the Compass has just passed its height; the middle first, then outward"""
    y=FL[0]-1000+c*100+50; tt=[q[0] for q in HTIP if q[1]<=y]; xm=abs(XB[j]+XB[j+1])/2; return tt[0]+.05+xm/510*.62+rnd('b',0,c,j)*.12
def walls(S,t):
    p=step(t)
    for i,k,sh in((0,0,0.),(1,2,SB),(2,5,SU),(2,4,SU)):
        cam(S,t,sh); y0=FL[k]-1000
        if k==5: S.sprite(S.wall[5],0,y0,w=1020,anchor=(.5,0),crop=(0,.79,1,1)); continue
        if i or t>4.6:
            if i==0 or t>DONE: S.sprite(S.wall[k],0,y0,w=1020,anchor=(.5,0))
            continue
        for c in reversed(range(10)):
            for j in sorted(range(8),key=lambda j:-abs(j-3.5)):
                u=(p-born(c,j))*8/3.
                if u<=0: continue
                a,e=(XB[j]+510)/1020,(XB[j+1]+510)/1020; xm=(XB[j]+XB[j+1])/2; ym=c*100+50
                if u>=1: S.sprite(S.wall[k],xm,y0+ym,w=1020,anchor=((a+e)/2,ym/1000),crop=(a,c/10,e,(c+1)/10)); continue
                q=back_out(u,2.2); S.sprite(S.wall[k],xm*q,y0+ym-60*(1-u)*math.sin(j*3+c),w=1020*(.35+.65*q),rot=(1-q)*30*(1 if xm>0 else -1),anchor=((a+e)/2,ym/1000),crop=(a,c/10,e,(c+1)/10),shadow=.55,shadow_off=(6,14),shadow_blur=14,rim=.7,add=(.16*(1-u),.10*(1-u),.02*(1-u)))
    cam(S,t)
def platform(S,k,t):
    S.sprite(S.plat[k-1],0,FL[k]-110,w=1500,anchor=(.5,0))
def pickf(t,a): return 'shock' if t>T0+.1 else a
def props0(S,t):
    """the yard: a man at the mortar, three who carry, one who has put nothing down and stares"""
    q=yard(t); p=step(q); y=FL[0]; K=lambda x:dict(shadow=.38,rim=0,edge=.85,**lit(x,q)); fell=t>T0
    S.points([[-560,512]],[[330,50]],(.05,.04,.03,.5)); S.sprite(S.t_heap,-560,520,w=270,anchor=(.5,1),**K(-560))
    w=.60*340*1.0
    for i,kd in enumerate(('pile','tub','hod')):       # three people, clear gaps, all the same way, steps one can count
        x=930-w*p-i*340
        if fell: x=470-i*300
        yy=478+max(0,x-300)*.05; foot(S,x,yy,150); carrier(S,kd,x,yy,(345,352,340)[i],t,ph=(0,2.2,4.1)[i],rate=1.0,flip=True,seed=5+i,face=pickf(t,'calm'),order=False,**K(x))
def props2(S,t):
    """one cause, one effect: the man treads the wheel, the wheel winds the rope, the rope lifts the basket, and we go up with it"""
    p=step(t); R=292; wx,wy=-150,floor(2,-150,.3)-R-34; ang=-p*1.4*.60*300/(R-60)*57.3*.9
    board(S,wx,wy-10,wx-225,FL[2]+20,34); board(S,wx,wy-10,wx+245,FL[2]+52,36)
    S.sprite(S.t_wheel,wx,wy,w=2*R,rot=-ang,**K); h=330; off=84; rx,ry=wx+off,wy+math.sqrt((R-38)**2-off**2)
    q=VWALK(S.runner,p,h,rate=1.2,amp=1.2); q={**q,'torso':15,'head':3}
    S.runner.draw(rx,ry,h,t=t,pose=q,face='sad' if t<T0 else 'shock',seed=3,**K); S.sprite(S.t_rim,wx,wy,w=2*R,rot=-ang,edge=.85)       # he walks inside: the near rim goes over his feet
    board(S,wx,wy-14,wx-215,floor(2,wx-215,.86),38); S.sprite(S.t_pulley,wx,wy,w=70,rot=-ang,**K)
    py=FL[2]-740; board(S,-420,py+20,-800,py-62,40); board(S,-470,py+130,-650,py-20,26); S.sprite(S.t_pulley,-770,py-36,w=88,rot=-ang,**K); rope(S,wx,wy-20,-734,py-30)
def basket(S,t):
    """it stands on the ground of the yard, somebody already sits in it; when the planks are on, the rope is there, and from 4.1 it goes up beside us"""
    p=step(t); py=FL[2]-740; yb=py+130 if t>=T0 else keys(p,[(0,FL[2]+655),(4.125,FL[2]+655),(5.75,FL[2]-10),(7.25,FL[2]-260),(9.2,py+120)]); up=p>4.125
    if t>=3.5: rope(S,-806,py-36,-806,yb+20)
    else: foot(S,-790,yb+392,200)
    S.sprite(S.t_basketman,-806,yb,h=400,rot=2.5*math.sin(p*1.6) if up else 0,anchor=(.36,.03),**{**K,**lit(-806,yard(t))})
def props4(S,t):
    """two trumpeters, one on each side, large and firmly on the planks, one long blast together: the trumpets go up when the camera comes to them, stay up, and go down"""
    p=step(t); k=4; bl=pick(p,[(0,0),(8.125,-.25),(8.25,.6),(8.375,1.),(9.75,.5),(9.875,0)]); up=-11*bl
    for i,(P,x,h,fl) in enumerate(((S.trp,-515,470,True),(S.trr,515,470,False))): person(S,P,k,x,h,t,dict(head=up-3,armL=up*.5,armR=up*.4,torso=-6*bl,banner=9*math.sin(p*3.4+i),trumpet=0),pickf(t,'calm'),fl,.55,seed=20+i)
def near(S,t):
    TOPN=TOPF+SU
    dk=keys(yard(t),[(0,0),(.10,.004),(.55,.12),(1.8,1)]); kk=dict(z=-330,tint=(.34*dk,.25*dk,.21*dk),sat=.8,shadow=0)
    for i in range(5):
        y=700-i*960
        for s in(-1,1):
            if y-900<TOPN-500 : continue
            board(S,s*916,y-980,s*(916+7*math.sin(i)),y,52,S.t_pole,**kk)
        if y-900<TOPN-500 or y-430<TOPN+700: continue
        s=-1 if i%2 else 1; board(S,s*1150,y-430,s*800,y-300+60*math.sin(i*2),44,S.t_beam,**kk); board(S,-s*820,y-840,-s*1120,y-720,40,S.t_beam,**kk)
        for s in(-1,1): 
            if y-900>TOPN-500: rope(S,s*930,y-352,s*968,y-340,22,**{**kk,'shadow':0}); rope(S,s*932,y-338,s*968,y-326,22,**{**kk,'shadow':0})
def veil(S,t,cy):
    """a cloud between us and the tower: its upper edge uncovers the Fool"""
    f=1600/(1600-620); y=-640-4686*f+700*smooth(clamp((t-10.75)/1.6)); S.sprite(S.veil,-30,y,w=2700,z=-620,anchor=(.5,0),shadow=.55,shadow_off=(0,14),shadow_blur=34)
def dust(S,t):
    """where the blocks come to rest"""
    p=step(t)
    for i,k,sh in((0,0,0.),):
        q=[];c=[];z=[]
        for co in range(10):
            for j in range(8):
                u=(p-born(co,j)-.375)
                if 0<=u<.5 and rnd('du',i,co,j)>.35:
                    x=XB[j] if j<4 else XB[j+1]; y=FL[k]-1000+co*100+92
                    for n in range(3): q.append((x+(rnd('dx',i,co,j,n)-.5)*70*(1+3*u),y-50*u*rnd('dy',i,co,j,n)+90*u*u)); z.append(16+46*u); c.append((.80,.76,.68,.55*(1-2*u)))
        if q: cam(S,t,sh); S.points(q,np.array(z),np.array(c))
    cam(S,t)
# ---------- the top ----------
def saw(t):
    """the halo turns a quarter of a tooth a pose, all the time. It does not care"""
    return int(step(t)*8)*(360/26)/4.
MH=640.                                      # the Marotte beside the throne
SGN=1                                        # to which side his head tilts: -1 away from her, 1 towards her
# ---- the emperor: few poses, each one held. fR, sz: his right forearm (angle, size). After a change here run bake_v2.py (every arm pose is a painting)
BF=[dict(t=0,pose=dict(head=-3,torso=0,armR=-34,armL=42),fR=82.,sz=1.,hx=0.),
    dict(t=TURN,pose=dict(head=3,torso=2,armR=-34,armL=42),mv=4,ant=False),
    dict(t=REACH,pose=dict(head=5,torso=4,armR=-3,armL=42),fR=-104.,mv=3),
    dict(t=GRAB,pose=dict(head=5,torso=4,armR=-5,armL=42),fR=-112.9,mv=1),
    dict(t=LIFT,pose=dict(head=0,torso=3,armR=11.3,armL=42),fR=-132.3,sz=1.,mv=4),
    dict(t=TILT,pose=dict(head=-17,torso=1,armR=11.3,armL=42),hx=-8.,mv=7,ant=False),
    dict(t=AWAY,pose=dict(head=0,torso=0,armR=-30,armL=42),fR=-90.,sz=1.36,hx=0.,mv=5),
    dict(t=LOOK,pose=dict(head=-6,torso=0,armR=-30,armL=42),mv=4,ant=False)]
FLIP=(.84,.50,-.50,-.84,-1.)                  # his head turns like a card on its pin, in five poses, upright; never in one
def turned(p):
    if p<TURN: return 1.
    if p<LOOK: return FLIP[min(4,int(round((p-TURN)*8)))]
    return -FLIP[min(4,int(round((p-LOOK)*8)))]
def _carry(B):
    """what a beat does not name stays as it was"""
    for a,b in zip(B,B[1:]): b.update({k:v for k,v in a.items() if k in('fR','sz','hx','h','rot') and k not in b})
    return B
_carry(BF)
def poseF(p):
    a=beats(p,BF,soft=0); q=dict(a['pose']); q['foreR']=(a['fR'],0,0,a['sz'],a['sz']); q['foreL']=-206; q['head']=(q['head'],a['hx'],0,turned(p),1)
    if DIE<=p<GRIN: q['mouth']=(-13,0,4,.92,1.); q['brows']=(0,0,-13)       # nothing in it: the mouth a straight line, the brows a little up
    q['crest']=pick(p,[(0,0),(TURN,-10),(TURN+.5,8),(TURN+.625,0),(CREST,6),(CREST+.125,20),(CREST+.25,34),(CREST+.375,28),(AWAY,10),(AWAY+.25,0),(LOOK,-10),(LOOK+.5,8),(LOOK+.625,0)]); return q
def faceF(p): return 'blank' if DIE<=p<GRIN else 'mad'
def swapF(p): return dict(eyes='goldwide',brows='flat',mouth='flat') if DIE<=p<GRIN else None
# ---- the Marotte: hopeful, until FEAR; the scream belongs to the fall
BM=[dict(t=0,rot=-27.,h=MH,pose=dict(head=-6,crest=0,earL=0,earR=0)),
    dict(t=NOD,rot=-31.,pose=dict(head=-17,crest=12,earL=26,earR=-16),mv=3),
    dict(t=GRAB,rot=-28.,pose=dict(head=-12,crest=6,earL=20,earR=-12),mv=1),
    dict(t=LIFT,rot=-4.,h=1150.,pose=dict(head=-4,crest=4,earL=24,earR=-18),mv=4),
    dict(t=LEAN,rot=-28.,pose=dict(head=-9,crest=10,earL=30,earR=-24),mv=4),
    dict(t=FEAR,rot=2.,pose=dict(head=7,crest=-16,earL=-70,earR=58),mv=3,ant=False),
    dict(t=AWAY,rot=9.,h=1180.,pose=dict(head=2,crest=-16,earL=-64,earR=54),mv=5)]
_carry(BM)
def mar(p):
    a=beats(p,BM,soft=0); q=dict(a['pose']); q['thread']=8*math.sin(p*3); afraid=p>=FEAR
    if afraid: n=int(p*4)%2; q['earL']+=5*n; q['earR']-=5*n; q.update(mouth=(0,0,6,1.35,1.35),eyes=(0,0,-6,1.25,1.25),brows=(0,0,-22,1.1,1.1))
    sw=dict(eyes='up',brows='up',mouth='laugh') if p<LIFT+.25 else dict(eyes='left',brows='up',mouth='laugh') if p<LEAN+.25 or TILT+.75<=p<FEAR else dict(eyes='happy',brows='up',mouth='laugh') if not afraid else dict(eyes='left',brows='sad',mouth='wobble')
    return a['rot'],q,a['h'],sw
SCREAM=dict(eyes='tiny',brows='wild',mouth='o')
def lightF(p): return .55 if p<LOOK+.375 else 1.7      # it shines when he looks at it
GP,WR,GS=(719.4,497.8),(120.,715.),.46        # in king2/fist.png: where the staff goes through the hand, the middle of the wrist, its size beside the sleeve
MOT='assets/cut/fool/motley/'; WRI=dict(foreL='foreL_sleeve.png',foreR='foreR_sleeve.png'); LW=125.; WK=1.9     # his real fitted sleeves with the gold cuff come out of the wide ermine sleeve (LW beyond its edge)
def wrist(S,M,fore,hand=None,flip=False,art=None,**fx):
    """his fitted sleeve (blue left, ochre right, a gold band with pearls) inside the wide one; hand=degrees: with the open hand, turned at the wrist"""
    if hand is not None: S.sprite_m(S.t_open,M[fore]@mat(300,1120+LW+6,hand,(-1 if flip else 1)*WK*.36,WK*.36,606,30),**fx)
    S.sprite_m(C+'king2/'+WRI[art or fore],M[fore]@mat(300,1120+LW,0,-WK if flip else WK,WK,196 if fore=='foreL' else 224,391),crop=(0,.30,1,.555),**fx)
def grip(S,M,fore,rot,out=None):
    """a real hand round a staff: the wrist sits in the ermine cuff, the hand turns with the staff. Returns the grip point and the matrix of the picture"""
    m=M[fore]; s=math.hypot(m[0,0],m[1,0])*GS; wx,wy=S.king.point(M,fore,300,1120+LW-12); r=math.radians(rot); vx,vy=(GP[0]-WR[0])*s,(GP[1]-WR[1])*s; gx,gy=wx+vx*math.cos(r)-vy*math.sin(r),wy+vx*math.sin(r)+vy*math.cos(r); return gx,gy,mat(gx,gy,rot,s,s,*GP)
def sleeve(S,M,q,fore,only='',**fx):
    """one painted arm from shoulder to cuff for this very pose (bake_r2.py arms); only='_c': the ermine cuff alone"""
    v=q[fore]; f,fs=(v[0],v[3]) if isinstance(v,(tuple,list)) else (v,1.); a=S.arms[f'{fore}_{f:.1f}_{fs:.3f}']; up='armR' if fore=='foreR' else 'armL'
    S.sprite_m(C+'king3/'+a['img'][:-4]+only+'.png',M[up]@np.array([[2.,0,2*a['x']],[0,2.,2*a['y']],[0,0,1.]]),**fx)
def top(S,t,falling=False):
    p=step(t); y=YC
    S.sprite(S.t_throne,0,y-700,w=1400,anchor=(.5,0),shadow=.45,shadow_blur=26,sat=.92)
    # the seat: a block of the tower itself, planks on it, and his green bolster from which he is too large
    S.sprite(S.wall[4],0,y+246,w=900,anchor=(.5,.28),crop=(0,.28,1,.46),shadow=.5,shadow_blur=18,tint=(1.0,.92,.86))
    for i,(yy,hh) in enumerate(((146,438),(168,450),(191,462),(215,474))): board(S,-hh,y+yy,2,y+yy+1,27,S.t_beam,shadow=.25,tint=(.80,.74,.70)); board(S,hh,y+yy,-2,y+yy+1,27,S.t_beam,shadow=.25,tint=(.80,.74,.70))
    board(S,-484,y+240,2,y+241,34,S.t_pole); board(S,484,y+240,-2,y+241,34,S.t_pole)
    S.sprite(S.plat[4],0,TOPF-110,w=1500,anchor=(.5,0))
    S.sprite(S.t_halo,0,y-140,w=690,rot=saw(t),shadow=.6,shadow_off=(8,14),shadow_blur=18,glint=.6)
    q=poseQ(t); held=GRAB<=p<TR; loose=p<GRAB
    # the congregation, each the size of a thumb: they bow, and stay bowed, whatever he does
    for i,(x,h,P) in enumerate(((-640,176,S.runner),(-556,168,S.redl),(-466,182,S.over),(694,176,S.lady),(612,172,S.crank))):
        yy=TOPF+YO(x)*.55+YI(x*.76)*.45-10; foot(S,x,yy,h*.5); fl=x>0; b=(1.,.9,1.,.92,1.)[i]; ps=dict(torso=8+34*b,head=6+10*b,armR=-28*b,foreR=-46*b,armL=-10*b,legL=-4,legR=5); fc='blink'
        P.draw(x,yy,h,t=t,pose=ps,face=fc,flip=fl,seed=80+i,shadow=.4,rim=.1,edge=.85)
    fx=dict(shadow=.5,shadow_off=(7,12),shadow_blur=14); H=1250; fy=y+950
    body=('hips','torso','robe'); kw=dict(t=t,pose=q,face=faceF(p),swap=swapF(p),show=('robe','crown'),seed=7,jitter=.35)
    # lap and train are one drawing; the chest with its belt sits on it, then arms and head
    for sx,sc,rr in((-292,.335,0),(300,.315,-2)): S.points([[sx*1.08,y+232]],[[300,36]],(.05,.02,.02,.5)); S.sprite(S.t_cushion,sx,y+232,scale=sc,anchor=(.5,.82),flip=sx>0,rot=rr,shadow=.45,shadow_off=(6,10),shadow_blur=14)
    S.sprite(S.t_train,0,y,w=860,anchor=(.5,0),wave=(6,520,p*2.4,1),wave_pin='top',shadow=.55,shadow_off=(8,12),shadow_blur=22,edge=.7)
    AR=('armL','foreL','armR','foreR','handL','handR'); S.king.draw(-8,fy,H,hide=[k for k in S.king.parts if k not in body],**kw,**{**fx,'shadow':.3})
    M=S.king.solve(-8,fy,H,q,jitter=.35,seed=7,t=t); hf=dict(shadow=.35,shadow_off=(5,8),shadow_blur=10,edge=.85); wf=dict(edge=.85,shadow=.3,shadow_off=(3,5),shadow_blur=6); af=dict(shadow=.5,shadow_off=(7,12),shadow_blur=12); rest=p<REACH
    if loose: wrist(S,M,'foreR',-34 if p<REACH else -17 if p<REACH+.125 else 0,p>=REACH+.125,**hf)
    sleeve(S,M,q,'foreR',**af); sleeve(S,M,q,'foreL',**af)
    S.king.draw(-8,fy,H,hide=AR+body,parts_fx={'eyes':dict(emit=.28)},**kw,**fx)
    # the Compass, his sceptre, in his left fist
    r0=CR(p); lx,ly,GL=grip(S,M,'foreL',r0+12); r=math.radians(r0); d=CH*.60; S.sprite_m(S.t_gripL,GL,**hf); wrist(S,M,'foreL',**wf); sleeve(S,M,q,'foreL','_c')
    S.comp.draw(lx+17-d*math.sin(r),ly+d*math.cos(r),CH,t=t,pose=dict(legB=29),swap=dict(legA='a29'),flip=True,rot=r0+18.7,seed=12,jitter=.3,emit=.34*lightF(p),glint=.5,**fx); S.sprite_m(S.t_gripL,GL,crop=(.36,0,1,1),edge=.85)
    gy=TOPF+34; gx=560; rot,mp,H_,ms=mar(p)
    if loose: S.points([[gx,gy]],[[170,30]],(.05,.02,.02,.5)); S.marA.draw(gx,gy,H_,t=t,pose=mp,face='calm',swap=ms,rot=rot,seed=9,**K)
    if held:
        r=math.radians(rot); d=H_*.66; opened=p>=OP-.125; cx,cyy,GR=grip(S,M,'foreR',rot); hd_=S.t_grip
        if opened: hd_=S.let['a']; GR=GR@mat(0,-2*230,0,1,1)
        if p<OP: S.sprite_m(hd_,GR,**hf); wrist(S,M,'foreR',**wf); sleeve(S,M,q,'foreR','_c')
        S.marA.draw(cx-d*math.sin(r),cyy+d*math.cos(r),H_,t=t,pose=mp,face='calm',swap=ms,rot=rot,seed=9,**{**K,'shadow':.45,'shadow_off':(9,16),'shadow_blur':18})
        if p<OP: S.sprite_m(hd_,GR,crop=(.27 if opened else .36,0,1,1),edge=.85)
    if p>=OP and not TR<=t<LT: letgo(S,t)
CH=470.
LT=TR+.56                                     # until then the Marotte slides down behind the open hand, so the hand is drawn after it
def letgo(S,t):
    """the hand that lets go (bake_peak.py): the forefinger went up one pose before OP; OP: two fingers and the thumb; TR: all of them; then wide open, and it stays in the air, empty. Always in front of the staff"""
    p=step(t); q=poseQ(t); M=S.king.solve(-8,YC+950,1250,q,jitter=.35,seed=7,t=t); rot=pick(p,[(OP,8),(TR,5),(TR+.125,-3),(TR+.25,-6),(TR+.375,-3),(TR+.5,0),(TR+.75,2)]); GR=grip(S,M,'foreR',rot)[2]@mat(0,-2*230,0,1,1)
    S.sprite_m(S.let[pick(p,[(OP,'b'),(TR,'c'),(TR+.125,'d'),(TR+.5,'c')])],GR,shadow=.45,shadow_off=(7,11),shadow_blur=12,edge=.85); wrist(S,M,'foreR',edge=.85,shadow=.3,shadow_off=(3,5),shadow_blur=6); sleeve(S,M,q,'foreR','_c')
def CR(p): return -12
def poseQ(t): return add(poseF(step(t)),{k:v*.5 for k,v in dangle(t).items() if k!='crest'})
_H={}
def HOLD(S):
    """where the Marotte was when the hand opened"""
    if not _H: M=S.king.solve(-8,YC+950,1250,poseQ(OP-.1),jitter=.35,seed=7,t=OP-.1); _H['p']=grip(S,M,'foreR',mar(OP-.125)[0])[:2]
    return _H['p']
# ---------- everything ----------
def pop(t,t1,n=4,h=760):
    """let down from above, lands at t1"""
    u=clamp((step(t)-t1)*8/n+1); return h*(1-u)**2 if u<1 else (0 if step(t)>=t1+.125 else 8)
def world(S,t,cy):
    lo,hi=cy+760,cy-760; on=lambda a,b,sh=0.:a+sh<lo and b+sh>hi             # is anything between the heights a (top) and b (bottom) of a part in view
    walls(S,t)
    line(S,t)
    if t<4.6: dust(S,t)
    if on(-100,560) and t>=OPEN: props0(S,t)
    if on(FL[2]-900,FL[2]+900,SB) and t>3.0: cam(S,t,SB-pop(t,3.5,3,300)); platform(S,2,t); props2(S,t)
    if on(FL[2]-900,FL[2]+1100,SB) and t>=OPEN: cam(S,t,SB); basket(S,t)
    if on(FL[4]-900,FL[4]+240,SU): cam(S,t,SU); platform(S,4,t)
    if on(YC-800,-3200,SU): cam(S,t,SU); top(S,t)
    if on(FL[4]-500,FL[4]+240,SU): cam(S,t,SU); props4(S,t)
    cam(S,t)
# ---------- the first second: his hand draws the line
HTIP=[(.25,900),(.375,620),(.5,430)]+[(OPEN+.125*i,430-(68 if i<12 else 100)*(i+1)-max(0,i-11)*32) for i in range(14)]     # height of the point of the Compass, pose by pose: it is set down on the ground, waits, and runs up; gone at DONE
def tip(t): return pick(step(t),HTIP) if .25<=step(t)<DONE else None
def line(S,t):
    y0,y1=-1720.,700.; seg=lambda a,b,w,o,e:S.sprite(S.goldline,0,(a+b)/2,w=w*7,sy=(b-a)/(8*w*7/64),anchor=(.5,.5),opacity=o,emit=e,blend='add')
    if t<DONE:
        ty=tip(t); ty=700. if ty is None else min(ty,700.)
        if ty>y0+1: seg(y0,ty,9 if t<.25 else 7,1. if t<.25 else .55,.8 if t<.25 else .4)
        if ty<y1-1: seg(ty,y1,17,1.,1.3)
        return
    q=t-DONE; a=keys(q,[(0,1),(.5,1),(2.,.42)]); w=keys(q,[(0,17),(.5,10),(1.2,8),(2.4,4)]); seg(y0,y1,w,a,.8*a+.5*clamp(1-q*2))
def drawhand(S,t):
    """the arm that we find again on the throne: the red sleeve, the ermine, the blue cuff with the gold band, the Compass in his fist. The point runs up the line, the line catches fire under it and the tower jumps out"""
    ty=tip(t)
    if ty is None: return
    r=math.radians(23); Hc=860.; g=.43*Hc; hx,hy=g*math.sin(r),ty-g*math.cos(r); k=.215; warm=dict(tint=(1.,.92,.84),edge=.85); sh=dict(shadow=.5,shadow_off=(14,24),shadow_blur=22)
    S.points([[0,min(ty,520)]],[[520,520]],(1.0,.62,.20,.16))
    m=mat(hx,hy,15.,-k,k,719.4,497.8); wx,wy=(m@[120,715,1])[:2]; u=k/GS; th=118.+(3 if ty<100 else 0); a=math.radians(th); dx,dy=-math.sin(a),math.cos(a); L=S.long; back=(LW-12)*u; A=lambda e:S.sprite_m(C+'king3/arm_long'+e+'.png',mat(wx-dx*back,wy-dy*back,th-L['f'],.80,.80,L['cx'],L['cy']),**warm,**(sh if not e else {}))
    A(''); S.sprite_m(S.t_grip,m,**warm,**sh); S.sprite_m(C+'king2/foreL_sleeve.png',mat(wx+dx*12*u,wy+dy*12*u,th,WK*u,WK*u,196,391),crop=(0,.30,1,.555),**warm); A('_c')
    S.comp.draw(0,ty,Hc,t=t,pose=dict(legB=-29),swap=dict(legA='a29'),rot=23-18.7,seed=12,jitter=.2,emit=.30,glint=.6,edge=.85,**sh)
    S.sprite_m(S.t_grip,m,crop=(.36,0,1,1),**warm)
    if ty<540: S.points([[0,ty],[0,ty],[0,ty]],[[34,34],[90,90],[230,230]],[(1.8,1.5,.8,.95),(1.6,1.0,.35,.5),(1.4,.8,.2,.25)])
# ---------- the fall
K0=DUR-3.25                                   # the count of the poses: k=25 is the last one (contract with scene 8)
K1=int(round((TR-K0)*8)); _g=[1.13**i for i in range(25-K1)]; ROT={K1:9.}
for _k in range(K1+1,26): ROT[_k]=ROT[_k-1]-135.*_g[_k-K1-1]/sum(_g)      # upright, then slowly over, then head down: ends at -126
def tumble(S,t):
    """the Marotte in the air: poses at 8, the path smooth. It starts where the hand let go and shrinks to 300 as it falls away from us"""
    p=step(t); k=int(round((p-K0)*8)); hx,hy=HOLD(S); M0=mar(TR-.01)[2]; r0=math.radians(9); xw,yw=hx-M0*.14*math.sin(r0),hy+M0*.14*math.cos(r0); c,cy,z=camera(t); cy-=SU
    r=ROT[min(max(k,K1),25)]; flut=smooth(clamp((k-15)/9.)); streak=smooth(clamp((p-TR)*2.5))
    # gx: where along the stick the point (x,y) lies: its middle, and nearer to the face when it comes close
    x=keys(t,[(T0,560),(T0+.8,470),(T0+1.7,250),(T0+2.6,90),(DUR-.25,0),(DUR,0)]); y=keys(t,[(T0,150),(T0+.8,60),(T0+1.7,0),(DUR-.25,0),(DUR,0)])
    H=keys(t,[(TR,M0*1.72),(T0+.2,1500),(T0+.8,1450),(T0+1.7,1500),(T0+2.6,1200),(T0+3.1,760),(DUR-.125,300),(DUR,300)]); gx=keys(t,[(T0+.5,.52),(T0+1.1,.74),(T0+2.3,.74),(T0+3.0,.52)])
    if t<T0+.625:                                 # first it simply falls in his world, straight down, out from behind the hand; then the camera catches up with it
        u=max(0.,t-TR-.06); b=1-smooth(clamp((t-T0-.175)/.45)); wx=xw+keys(t,[(TR,0),(T0-.025,34),(T0+.175,96),(T0+.425,112)]); wy=yw+30*min(1,(t-TR)*8)+1150*u*u; x=x*(1-b)+(wx-c)*z*b; y=y*(1-b)+(wy-cy)*z*b; H=H*(1-b)+M0*z*b
    a=math.radians(r); d=H*gx; big=1-smooth(clamp((p-DUR+.75)/.375)); v=lambda s,f:f*flut
    pose=dict(mouth=(0,0,14*big,1+.25*big,1+.75*big),eyes=(0,0,-4*big,1+.18*big,1+.18*big),brows=(0,0,-16*big),head=16*math.sin(k*1.7)*flut,crest=24*math.sin(k*2.1)*flut-26*streak*(1-flut),earL=26*math.sin(k*1.3)*flut+(44+7*(k%2))*streak*(1-flut),earR=-26*math.sin(k*1.9)*flut-(44+7*(k%2))*streak*(1-flut),thread=40*math.sin(k*1.1)*flut-(100+12*(k%2))*streak*(1-flut))
    (S.marA if p<DUR-.5 else S.mar).draw(x-d*math.sin(a),y+d*math.cos(a),H,t=t,pose=pose,face='shock',swap=SCREAM if p<DUR-.5 else None,rot=r,seed=9,screen=True,shadow=.5,shadow_off=(10,16),shadow_blur=18,rim=.5)
def draw(S,t):
    x,cy,z=camera(t); S.camera(x,cy,0,z); v=vel(t) if t>T0 else 0.; up=clamp(-cy/-YE); q=yard(t)
    def back():
        far(S,t,cy); clouds(S,t,cy)
        if q<1.6: g,r_=slit(q); S.shader(DARK,dict(a=keys(q,[(0,1.),(.10,.995),(.4,.88),(1.5,0)]),g=g*.86,r=r_))
    def cloud():
        cam(S,t,SU); veil(S,t,cy-SU); cam(S,t)
    if v<120:
        back(); world(S,t,cy); near(S,t); (cloud() if 8.<t<12.6 or t>T0 else None); drawhand(S,t)
    else:
        L=v/24*.8*z/540.*.25         # the same light smear all the way: the eye follows her
        with S.group(keep=True) as g: back()
        S.shader(BLUR,dict(tx=g['tex'],L=L*.36/2))
        with S.group(keep=True) as h: world(S,t,cy)
        S.shader(BLUR,dict(tx=h['tex'],L=L/2))
        with S.group(keep=True) as n: near(S,t); (cloud() if t<T0+1.6 else None)
        S.shader(BLUR,dict(tx=n['tex'],L=L*1.28/2))
    e=(540-(EARTH-cy)*z)/1080 if t>T0 else -1.     # the ground of the yard ends in a torn edge; under it are the streaks. They move with the tower. s08 goes on with y=327-1760*t
    if e>-.05:
        y=400+camy(TL)-camy(t); H=1800*1940/1920*1.35
        def paper():
            for k in(0,1):
                if y-H*k-H/2<560 and y-H*k+H/2>-560: S.sprite(S.streak,0,y-H*k,w=1940,sy=1.35,flip=bool(k),rot=180*k,screen=True)
        if e>1.08: paper()
        else:
            with S.group(keep=True) as g: paper()
            S.shader(TORN,dict(tx=g['tex'],e=e))
    e=smooth(clamp((t-DUR+.45)/.3))
    if t>=TR: tumble(S,t); (cam(S,t,SU),letgo(S,t)) if t<LT else None
    red=smooth(clamp((-cy-1000)/1500)); L=lambda a,b:a+(b-a)*e; S.post.update(gain=(1+.05*red,1-.02*red,1-.09*red),vig=L(.38,.44),vcol=(L(.42,.32),L(.30,.17),L(.22,.18)),sat=1.03,expo=L(1.,1.06))
