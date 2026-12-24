"""s07 THE TOWER, 19 s. One rise of 5200 units past six storeys, the throne, and the fall."""
from kit import *
from kit.puppet import mat
import sys,os,math,json,numpy as np,skia
sys.path[:0]=['scenes/t_villagers','scenes/t_drolleries','scenes/s02']
from moves import VWALK,WORK,IDLE,LOOKUP
import importlib.util as _iu
def _load(n,p): s=_iu.spec_from_file_location(n,p); m=_iu.module_from_spec(s); s.loader.exec_module(m); return m
dm=_load('dmoves','scenes/t_drolleries/moves.py')
from crowd import Crowd
import valley
DUR=19.0
C='assets/cut/s07/'; PL='assets/plates/s07/'; CA='assets/cut/cast/'
YC=-5200.; TOPF=-4800.                       # where the climb ends; the floor of the dais
FL=[430,-570,-1570,-2570,-3570,-4570]        # floor of every storey
YI=lambda x:float(np.interp(x,[-500,-353,0,353,500],[-80,-23,0,-23,-80]))      # wall foot
YO=lambda x:float(np.interp(x,[-668,-476,0,476,668],[-64,44,98,44,-64]))       # outer edge of a platform
def floor(k,x,d=.55): return FL[k]+YI(x*.76)*(1-d)+YO(x)*d
# ---------- camera ----------
_V=[(0,0),(0.95,0),(1.9,6.26),(3.0,4.76),(3.5,4.87),(4.25,7.66),(5.0,0.4),(5.5,0.4),(6.05,6.4),(6.9,5.0),(8.0,6.0),(9.0,6.4),(10.0,7.8),(11.1,8.3),(12.12,0),(20,0)]   # it stops with the man in the treadwheel, then goes faster and faster
_T=np.linspace(0,13,1301); _S=np.array([keys(float(t),_V) for t in _T]); _Y=np.concatenate([[0],np.cumsum((_S[1:]+_S[:-1])/2)]); _Y*=YC/_Y[-1]
SN,OP,TR=15.375,16.375,16.5                 # the Compass snaps open | his hand opens | the Marotte drops
T0=16.70                                     # the camera lets go
def camy(t):
    if t<T0: return float(np.interp(t,_T,_Y))
    return keys(t,FALL)                      # floor by floor: a short hold, then a drop
FALL=[(16.70,YC),(17.10,YC+110),(17.34,YC+520),(17.52,YC+610),(17.74,-3830),(18.02,-3700),(18.18,-2830),(18.40,-2700),(18.52,-1960),(18.70,-1830),(18.84,-1000),(19.1,-300)]
def vel(t): return (camy(t+.02)-camy(t-.02))/.04
def camera(t):
    """at the top it goes in to the two faces, the Fool and the Marotte, and stays there until the hand is open"""
    z=keys(t,[(0,1.),(9.6,1.),(12.0,1.),(12.7,1.52),(13.2,1.60),(14.4,2.0),(15.1,2.18),(15.3,2.14),(15.75,2.04),(16.2,1.96),(16.70,1.98),(17.22,1.10),(17.5,1.),(19,1.)]); x=keys(t,[(0,0),(12.0,0),(12.7,62),(13.2,72),(14.4,92),(15.65,84),(16.2,188),(16.70,192),(17.4,0),(19,0)]); dy=keys(t,[(0,0),(12.0,0),(12.7,-96),(13.2,-88),(13.7,-80),(14.4,-128),(15.3,-116),(16.05,-98),(16.70,-94),(17.3,0),(19,0)]); return x,camy(t)+dy,z
BLUR='''uniform sampler2D tx; uniform float L; uniform float jit;
vec4 image(vec2 p){ vec2 uv=vec2(p.x*R.y/R.x,p.y)*.5+.5; vec4 a=vec4(0); float j=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5; float w=0.; for(int i=0;i<56;i++){ float s=(float(i)+.5+j)/56.-.5; vec4 c=texture(tx,vec2(uv.x,clamp(uv.y+s*L,.001,.999))); a+=c; w+=1.; } a/=w; return vec4(a.rgb/max(a.a,1e-4),a.a); }'''
TORN='''uniform sampler2D tx; uniform float e;
vec4 image(vec2 p){ vec2 uv=vec2(p.x*R.y/R.x,p.y)*.5+.5; float xs=uv.x*9.+.22*(vnoise(vec2(uv.y*5.,3.))-.5)+.10*(vnoise(vec2(uv.y*31.,7.))-.5); float id=floor(xs),fx=fract(xs); float d=hash11(id*3.7+1.)*.42; float f=clamp((e-d)/.58,0.,1.); f=f*f*(3.-2.*f); float tear=.05*(vnoise(vec2(uv.x*46.,id))-.5)+.018*(vnoise(vec2(uv.x*210.,2.))-.5)-.16*abs(fx-.45); float yf=f*1.42-.16+tear; float g=yf-uv.y; vec3 c=texture(tx,uv).rgb; float rim=1.-smoothstep(.004,.010,g); float side=smoothstep(.010,.030,min(fx,1.-fx)); c=mix(c,vec3(.50,.36,.22),rim*.8); c*=mix(.45,1.,side); float a=step(0.,g); float sh=(1.-a)*.55*(1.-smoothstep(0.,.05,-g)); return vec4(mix(vec3(.02,.01,.01),c,a),max(a,sh)); }'''
def goldline():
    x=np.arange(64)-31.5; a=np.clip(np.exp(-(x/2.6)**2)+.30*np.exp(-(x/11.)**2),0,1); o=np.zeros((8,64,4),np.uint8); o[...,:3]=(255,196,84); o[...,3]=(a*255).astype(np.uint8)[None]; return o
def setup(S):
    S.V=valley.load(S); t=S.tex
    S.sky=t(PL+'sky.jpg'); S.wall=[t(f'{PL}wall{i}.png') for i in range(6)]; S.hole={i:t(f'{PL}hole{i}.png') for i in(1,2,3)}; S.plat=[t(f'{PL}plat{i}_l.png') for i in range(5)]
    for n in ('tub','heap','load','pinkhat','layer','redbucket','peek','greyman','jib','hammer','axeman','trowel','mortar','pulley','rope','pole','beam','ladder','wheel','moon','stretcher','basketman','throne','halo','robe','openhand','drop'): setattr(S,'t_'+n,t(C+n+'.png'))
    S.t_train=t(C+'train_r2.png'); S.arms=json.load(open(C+'king2/arms.json')); [t(C+'king2/'+v['img']) for v in S.arms.values()]; [t(C+'king2/'+v['img'][:-4]+'_c.png') for v in S.arms.values()]; S.t_open=t(C+'king2/open_r2.png'); S.t_cushion=t(C+'cushion.png'); S.t_stone=t(CA+'wrk_hod/load.png'); S.t_grip=S.t_gripL=t(C+'king2/fist_r2.png'); S.t_hedge=t(C+'hedge_soft.png'); S.veil=t(PL+'veil_r1.png'); S.streak=t('assets/cut/s08/streak.png'); S.bank=dict(blue=t(PL+'bank_blue.png'),red=t(PL+'bank_red_r1.png'),gold=t(PL+'bank_gold_r1.png')); S.t_basketman=t(C+'basketman_r2.png'); S.t_throne=t(C+'throne_r1.png'); S.bd={n:{k:t(f'{C}bird_{n}_{k}.png') for k in('wingA','body','wingB')} for n in('black','green')}
    P=lambda n:Puppet(S,CA+n); S.mason=P('wrk_mason'); S.hod=P('wrk_hod'); S.crank=P('wrk_crank'); S.runner=P('vil_yellow'); S.green=P('vil_green'); S.trp=P('trm_pink'); S.trr=P('trm_red'); S.snail=P('snail'); S.over=P('vil_overseer'); S.redl=P('vil_redhood'); S.lady=P('vil_pilgrim')
    S.let={k:t(C+f'king2/let_{k}.png') for k in 'abcd'}; S.king=Puppet(S,C+'king2'); S.comp=Puppet(S,C+'compass_r2'); S.mar=Puppet(S,'assets/cut/fool/marotte'); S.marA=Puppet(S,C+'marotte_aged'); [t(C+'king2/'+n) for n in WRI.values()]; S.goldline=S.tex(goldline(),'s07gold'); S.crowd=Crowd(S,['kneel_blue','kneel_red','kneel_dark','kneel_green','kneel_beard'],seed=4)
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
RING=[('hod',0),('hod',1),('pile',0),('tub',0),('beam',0),('hod',1),('gold',0),('tub',0),('pile',0),('hod',0),('beam',0)]
def cycle(p,per,off=0.): return ((p+off)%per)
# ---------- things far away ----------
DARK='uniform float a,g,r; vec4 image(vec2 p){ float x=abs(p.x)*540.; return vec4(.004,.004,.012,a*(1.-g*exp(-x*x/(r*r)))); }'
def slit(t): return keys(t,[(0,0),(.085,.85),(.55,.84),(1.2,1.)]),keys(t,[(0,90),(.25,270),(.6,470),(1.2,900),(1.7,1700)])
def lit(x,t):
    """how much of the light of the gold line falls on a thing at x: the slit opens like a door, and there is work going on behind it"""
    d=keys(t,[(0,0),(.10,.004),(.55,.12),(1.8,1)]); g,r=slit(t); l=.92*g*math.exp(-(x/r)**2); b=max(d,l); w=1-d; return dict(tint=(b,b*(1-.10*w),b*(1-.34*w)))
TS=18.60; TL=18.0+23/24                      # the streaks begin; the last frame
def far(S,t,cy):
    S.sprite(S.sky,0,-840,scale=1.,z=SZ)
    if cy>-2600:
        pl={**valley.PLANES}
        for n,z in (('far',2700),('castle',1700),('hedge',700),('field',330),('clump_a',760)): v=list(pl[n]); v[4]=z; pl[n]=tuple(v)
        for n in ('far','castle','hedge'): valley.plane(S,S.V,n,pl)
        S.sprite(S.t_hedge,-190,-70,scale=.5,anchor=(0,0),flip=False,z=690,shadow=.3,shadow_off=(0,-4),shadow_blur=16); valley.plane(S,S.V,'clump_a',pl); valley.plane(S,S.V,'field',pl); S.sprite(S.V['field'],1000,132,scale=.86,anchor=(.5,0),flip=True,z=320,shadow=.3,shadow_off=(0,-4),shadow_blur=16)
CL=[('blue',40,-1050,2700,3600,1.),('blue',-90,-1240,2500,1500,.95),('blue',110,-1960,2500,800,1.),('red',-80,-2725,2500,1500,1.),('red',100,-3435,2500,900,1.),('gold',-60,-4185,2450,1100,1.)]
def clouds(S,t):
    for k,(n,x,y,w,z,o) in enumerate(CL): S.sprite(S.bank[n],x+22*math.sin(t*.25+k*2),y,w=w,tint=(.64,.54,.68) if n=='red' else (1,1,1),z=z,anchor=(.5,0),flip=bool(k%2),opacity=o,shadow=.30,shadow_off=(0,-3),shadow_blur=22,flat=.34 if n=='red' else 0.,flatcol=(.20,.05,.065))      # the red banks step back: their black rings were as strong as the king
HG=dict(black=((.41,.273),(.70,.34),1.373),green=((.43,.315),(.56,.37),.873))
def bird(S,kind,x,y,w,t,flip=False,rot=0,ph=0,z=0,**fx):
    """a painted bird of three pieces; the wings turn on their hinges"""
    p=step(t); n=(int(p*8)+ph)%4; q=(-24,-4,22,6)[n]; ha,hb,asp=HG[kind]; h=w*asp; s=-1 if flip else 1; r=math.radians(rot); y+=(6,-4,-9,2)[n]*w/160
    def part(k,hinge,ang):
        dx,dy=(hinge[0]-.5)*w*s,(hinge[1]-.5)*h; S.sprite(S.bd[kind][k],x+dx*math.cos(r)-dy*math.sin(r),y+dx*math.sin(r)+dy*math.cos(r),w=w,rot=rot+ang*s,anchor=hinge,flip=flip,z=z,**{**dict(shadow=.3,shadow_off=(6,10),shadow_blur=10,edge=.85),**fx})
    part('wingA',ha,-q); part('body',(.5,.5),0); part('wingB',hb,q)
def birds(S,t,front=False):
    """two cross the wheel storey; six go up when the trumpets blow; a pair is still there when the fall comes back"""
    u=t-4.4
    if not front:
        if 0<u<4.5: bird(S,'black',1110-350*(1-math.exp(-1.25*u))-14*u,-1985-u*115,150,t,z=60); bird(S,'green',-640-u*40,-2330-u*105,150,t,ph=2,z=60)
        for i in range(6):
            u=t-9.0-.125*(i//2)-(.06 if i%2 else 0); sg=1 if i%2 else -1
            if 0<u<3.2: v=smooth(clamp(u*3)); bird(S,('black','green')[(i//2+i)%2],sg*(600+75*(i//2)+u*(40+105*(i//2)+(40 if sg>0 else 0))),-3830-20*(i//2)-v*70-u*(440-120*(i//2)+(40 if sg>0 else 0)),(170,140,155)[i//2],t,flip=sg>0,rot=-sg*0+sg*(8+6*(i%3)),ph=i,z=-20)
# ---------- tower ----------
XB=[-510,-353,-235,-118,0,118,235,353,510]
def born(i,c,j):
    """clock time at which block (storey i, course c from the top, column j) has arrived"""
    xm=(XB[j]+XB[j+1])/2; up=(9-c)/10
    return .30+abs(xm)/510*.85+up*.62+rnd('b',i,c,j)*.16 if i==0 else 1.35+up*1.25+abs(xm)/510*.42+rnd('b',i,c,j)*.14
def walls(S,t):
    p=step(t)
    for i in range(6):
        y0=FL[i]-1000; cr=(0,0,1,1) if i<5 else (0,.79,1,1)
        if i>1 or t>3.4: S.sprite(S.wall[i],0,y0,w=1020,anchor=(.5,0),crop=cr); continue
        for c in range(10):
            for j in sorted(range(8),key=lambda j:-abs(j-3.5)):
                b=born(i,c,j); u=(p-b)*8/3.
                if u<=0: continue
                a,e=(XB[j]+510)/1020,(XB[j+1]+510)/1020; xm=(XB[j]+XB[j+1])/2; ym=c*100+50
                if u>=1: S.sprite(S.wall[i],xm,y0+ym,w=1020,anchor=((a+e)/2,ym/1000),crop=(a,c/10,e,(c+1)/10)); continue
                q=back_out(u,2.2); S.sprite(S.wall[i],xm*q,y0+ym-60*(1-u)*math.sin(j*3+c),w=1020*(.35+.65*q),rot=(1-q)*30*(1 if xm>0 else -1),anchor=((a+e)/2,ym/1000),crop=(a,c/10,e,(c+1)/10),shadow=.55,shadow_off=(6,14),shadow_blur=14,rim=.7,add=(.16*(1-u),.10*(1-u),.02*(1-u)))
def platform(S,k,t):
    n=k-1; y=FL[k]; p=step(t)
    if k==1:
        u=clamp((p-2.0)*8/4); 
        if u<=0: return
        q=back_out(u); S.sprite(S.plat[n],0,y-110-160*(1-u),w=1500*(.2+.8*q),anchor=(.5,0)); return
    S.sprite(S.plat[n],0,y-110,w=1500,anchor=(.5,0))
def snail(S,x,y,h,t,seed=1):
    p=step(t); fall=t>T0; f=pick(p,[(0,'calm')]) if not fall else 'shock'
    S.snail.draw(x,y-dm.snail_x(p,.45,26),h,t=t,pose=dm.snail_crawl(p),face=f if int(p*8)%19 else 'blink',rot=90,seed=seed,shadow=.4,shadow_off=(7,5))
def inside(S,t):
    """people behind the openings: drawn after the wall, then the wall again with the openings cut out"""
    p=step(t); dim=dict(tint=(.80,.74,.70),shadow=0,rim=0)
    if FL[1]-1200<camy(t)+600 and t>2.3:                      # storey 1: a face comes to the window for the slap, looks, ducks
        u=pick(p,[(0,1.),(2.75,.55),(2.875,.12),(3.0,0.),(3.875,.25),(4.0,.7),(4.125,1.)]) if t<T0 else 0.; y0=FL[1]-1000
        if u<1: S.redl.draw(166,y0+498+455+150*u,440,t=t,pose=dict(head=-8+6*(p>3.25)),face=pickf(t,'calm' if p<3.25 else 'delight'),flip=True,seed=51,**dim)
        S.sprite(S.hole[1],0,y0,w=1020,anchor=(.5,0))
    if FL[2]-900<camy(t)+900 and camy(t)-700<FL[2] :          # storey 2: two at the windows watch the man in the wheel
        y0=FL[2]-1000; n=6*math.sin(p*7)
        S.green.draw(226,y0+590+335,330,t=t,pose=dict(head=-6+n*(1.6 if 4.8<p<5.7 else 1)),face=pickf(t,'laugh' if 4.8<p<5.7 else 'happy'),flip=True,seed=52,**dim); S.sprite(S.hole[2],0,y0,w=1020,anchor=(.5,0))
    if FL[3]-900<camy(t)+900 and camy(t)-700<FL[3]:           # storey 3: the overseer in the doorway beats time
        y0=FL[3]-1000; b=int(p*8)%4; S.over.draw(176,y0+343+584,430,t=t,pose=dict(armR=(-34,-20,6,-10)[b],armL=(-20,-12,4,-6)[b],head=(-4,0,6,2)[b]),face=pickf(t,'angry'),flip=True,seed=53,**dim)
        S.redl.draw(-172,y0+343+590,390,t=t,pose=dict(head=8*math.sin(p*3)),face=pickf(t,'sad'),seed=54,**{**dim,'tint':(.52,.47,.46)}); S.sprite(S.hole[3],0,y0,w=1020,anchor=(.5,0))
def pickf(t,a): return 'shock' if t>T0+.1 else a
def props0(S,t):
    p=step(t); y=FL[0]; K=lambda x:dict(shadow=.38,rim=0,edge=.85,**lit(x,t))
    # the yard: tub, mortar, steps
    S.points([[690,500]],[[420,70]],(.05,.04,.03,.5)); S.sprite(S.t_tub,700,505,h=300,anchor=(.5,1),**K(700))
    S.points([[-420,512]],[[330,50]],(.05,.04,.03,.5)); S.sprite(S.t_heap,-420,520,w=270,anchor=(.5,1),**K(-420))
    foot(S,-700,512,220); S.mason.draw(-700,512,400,t=t,pose=WORK(S.mason,p,'mason'),face=pickf(t,'calm' if int(p*8)%17 else 'blink'),seed=2,**K(-640))
    w=.60*340*1.25
    for i,kd in enumerate(('pile','beam','hod')):
        x=930-w*(p-.4)-i*240
        if x>-160: yy=470+max(0,x-300)*.09; foot(S,x,yy,150); carrier(S,kd,x,yy,(345,352,340)[i],t,ph=(0,2.2,4.1)[i],rate=1.25,flip=True,seed=5+i,face=pickf(t,'calm'),order=False,**K(x))
    if p<2.75:                                # one is crossing the light when the slit opens; the first stones jump out of the line behind his back
        q=clamp((p-.625)*8/3); x=106-380*p if p<.5 else -84 if p<.625 else -98-150*ease_out(q)-50*clamp((p-1.0)/.75); air=0<q<1; yy=486; foot(S,x,yy,150,.45*min(1,lit(x,t)['tint'][0]*2)); up_=p>=1.0
        ps=VWALK(S.hod,p,345,rate=1.8,arms=0,amp=1.1) if p<.5 else dict(torso=-8 if p<.625 else 12,head=-14 if p<.625 else -4,legL=-34 if air else -10,legR=30 if air else 12,shinL=40 if air else 0,shinR=20 if air else 0,root=(0,0,-58*math.sin(math.pi*q))) if not up_ else dict(torso=-9+1.5*math.sin(p*9),head=-19+2*math.sin(p*7),legL=8,legR=-10,shinL=6)
        S.hod.draw(x,yy,345,t=t,pose=ps,face='calm' if p<.5 else 'shock',flip=not (.5<=p<.625 or up_),seed=15,**K(x))
def climber(S,t,k,x0,x1,t0,seed,h=330,q=1.):
    """a ladder from storey k to the next, and a man with a block on it"""
    p=step(t); y0,y1=FL[k]+70 if k else 470,FL[k+1]+100; L=math.hypot(x1-x0,y1-y0); a=math.degrees(math.atan2(x1-x0,y0-y1)); S.sprite(S.t_ladder,x0,y0,w=124,sy=L/900*140/124*q,rot=a,anchor=(.5,1),shadow=.45,shadow_off=(10,8),shadow_blur=10)
    if q<1: return
    u=.24+(p-t0)*.075 if t<T0 else .42; X,Y=lerp(x0,x1,u),lerp(y0,y1,u); P=S.green; n=int(p*4)%2; R_=P.rig['up']
    # hand over hand: one knee up on a rung, the other leg straight, the stone tied on his back
    ps={**R_,'armL':R_['armL']+(10 if n else -8),'armR':R_.get('armR',0)+(-8 if n else 10),'torso':5+2*n,'head':-10,'legL':-46 if n else 4,'shinL':58 if n else 6,'legR':6 if n else -44,'shinR':4 if n else 56}; M=P.solve(X+2,Y,h,ps,False,seed=seed,t=t); hx_,hy_=P.point(M,'torso',0,0); r=math.radians(a); bx,by=X-math.cos(r)*h*.16+math.sin(r)*h*.60,Y-math.cos(r)*h*.60-math.sin(r)*h*.16
    S.sprite(S.t_stone,bx,by,w=96,anchor=(.5,.5),rot=a-12+4*n,shadow=.35,shadow_off=(4,7),shadow_blur=8,rim=.2,edge=.85); P.draw(X+2,Y,h,t=t,pose=ps,face=pickf(t,'calm' if int(p*8)%17 else 'blink'),rot=a*.8,seed=seed,**K); rope(S,bx-34,by-30,bx+40,by+26,9,shadow=.2)
def up(t,t0,n=3):
    """stands up from the floor like a figure in a pop-up book"""
    u=(step(t)-t0)*8/n; return 0. if u<=0 else 1. if u>=1 else max(.05,back_out(u,1.9))
def props1(S,t):
    p=step(t); k=1; qL=up(t,2.375); (climber(S,t,1,372,296,3.2,41,q=qL) if qL else None)
    # hoist at the right: rope over a pulley, the green man pulls, the stone goes up faster than we do
    u=clamp((t-2.2)/3.0); dn=950*(1-ease_out(clamp((t-1.45)/.75))); yl=FL[1]+520-1500*u-dn; q=cycle(p,.75)/.75
    board(S,395,-1290,800,-1392,40); board(S,470,-1180,640,-1345,26); S.sprite(S.t_pulley,770,-1362,w=92,rot=p*220,**K)
    yl=max(yl,-1225); rope(S,806,-1362,816,yl+12); rope(S,734,-1350,712,FL[1]-190-dn)
    yl=max(yl,-1225); S.sprite(S.t_load,806,yl,w=230,rot=4*math.sin(p*3),anchor=(.52,.05),**K)
    rope(S,712,FL[1]-190-dn,716,FL[1]+70-dn,14)
    # the bricklayer and the man with the trowel
    per=2.0; a=cycle(p,per,1.75); lean=keys(a,[(0,0),(.25,-13),(.875,-15),(1.0,17,'hold'),(1.125,20,'hold'),(1.375,12),(2.0,0)]); hit=1.0<=a<1.35; tr=keys(a,[(0,0),(.25,-50),(.875,-62),(1.0,34,'hold'),(1.375,20),(2.,0)])
    X=-330; Y=floor(1,X,.66); q1,q2,q3=up(t,2.125),up(t,2.25),up(t,2.25)
    if q1<=0: return
    foot(S,X,Y,170*q1); S.sprite(S.t_pinkhat,X,Y,h=400*q1,rot=lean,anchor=(.52,.985),**K)
    r=math.radians(lean); hx,hy=.33*165,-400*.53+0; hx,hy=X+hx*math.cos(r)-hy*math.sin(r),Y+hx*math.sin(r)+hy*math.cos(r); 
    lx=-40; ly=floor(1,lx,.80); foot(S,lx+20,ly,250*max(q2,.05)); sq=pick(a,[(0,1.),(1.0,.84),(1.125,.90),(1.25,1.05),(1.375,1.)]) if p>=3.2 else 1.; tilt=pick(a,[(0,0),(1.0,-5),(1.25,7),(1.375,10),(1.75,5),(1.875,0)]) if p>=3.2 else 0; S.sprite(S.t_layer,lx,ly,h=262*max(q2,.02),sy=sq,sx=2-sq,rot=tilt,anchor=(.55,.985),**K)
    if p>=3.25: tr2=math.radians(tilt); mx,my=-95,-262*sq+12; S.sprite(S.t_mortar,lx+mx*math.cos(tr2)-my*math.sin(tr2),ly+mx*math.sin(tr2)+my*math.cos(tr2),w=70,rot=-20+tilt,shadow=.35,shadow_blur=6,edge=.5)
    if q1<1: person(S,S.crank,1,556,385*max(q3,.02),t,WORK(S.crank,p,'crank'),'calm',d=.7,seed=8); return
    S.sprite(S.t_trowel,hx,hy,w=118,rot=lean+tr,anchor=(.06,.14),**K)
    if a<1.0: r2=math.radians(lean+tr); S.sprite(S.t_mortar,hx+84*math.cos(r2)-14*math.sin(r2),hy+84*math.sin(r2)-14*math.cos(r2)+6,w=50,rot=lean+tr,shadow=.2)
    if 1.0<=a<1.35:
        n=(a-1.0)*8; ang=np.linspace(-2.8,-.3,7); S.points([(lx-95+math.cos(v)*(34+26*n+6*math.sin(v*9)),ly-240+math.sin(v)*(30+18*n)+9*n*n) for v in ang],13,(.80,.77,.70,1.))
    # rows of stones waiting, and the crank man on the rope
    for i,(xx,ww) in enumerate(((210,120),(300,112),(250,116))): S.sprite(S.wall[0],xx,floor(1,xx,.5)-(0 if i<2 else 62),w=1020*ww/118,anchor=(.0,.30),crop=(.0+.23,.24,.23+.1155,.30),**K) if False else None
    person(S,S.crank,1,556,385*max(q3,.02),t,WORK(S.crank,p,'crank'),pickf(t,'calm' if (p*8)%11>1 else 'blink'),d=.7,seed=8)
_WT=np.linspace(0,20,2001); _WV=np.array([keys(float(q),[(0,1.),(4.5,1.),(4.75,.45),(4.875,0,'hold'),(5.125,-.35,'hold'),(5.5,2.0,'hold'),(20,2.0)]) for q in _WT]); _WI=np.concatenate([[0],np.cumsum((_WV[1:]+_WV[:-1])*.005)])
def wheel(p):
    """how far the wheel has been trodden: he tires at 4.7, stands from 4.875, it rolls back with him from 5.125, he runs for his life from 5.5"""
    return float(np.interp(p,_WT,_WI))
def props2(S,t):
    p=step(t); R=292; wx,wy=-150,floor(2,-150,.3)-R-34; w=wheel(p) if t<T0 else p; ang=-w*1.4*.60*300/ (R-60)*57.3*.9; tired=4.75<=p<5.5 and t<T0
    # treadwheel in its frame, rope to a pulley at the far left, a lover in a basket
    board(S,wx,wy-10,wx-225,FL[2]+20,34); board(S,wx,wy-10,wx+245,FL[2]+52,36)
    S.sprite(S.t_wheel,wx,wy,w=2*R,rot=-ang,**K); h=305; rx,ry=wx+132,wy+math.sqrt((R-58)**2-132**2); slip=pick(p,[(0,0),(5.125,16),(5.25,38),(5.375,60),(5.5,34),(5.625,10),(5.75,0)]) if t<T0 else 0; ry2=wy+math.sqrt((R-58)**2-(132+slip)**2)
    if tired: k=int(p*8)%2; q=dict(legL=-9,legR=11,shinL=4,shinR=2,torso=pick(p,[(0,16),(4.875,38+5*k),(5.125,6),(5.25,-3),(5.375,2)]),head=pick(p,[(0,8),(4.875,17+5*k),(5.125,-6),(5.25,-14),(5.375,-16)]),armL=pick(p,[(0,0),(4.875,-24),(5.125,30),(5.25,62),(5.375,78)]),armR=pick(p,[(0,0),(4.875,-18),(5.125,-34),(5.25,-66),(5.375,-84)])); fc=pick(p,[(0,'sad'),(5.125,'shock')])
    else: q=VWALK(S.runner,w,h,rate=1.9,amp=1.25); q={**q,'torso':14,'head':-8} if p>=5.5 and t<T0 else q; fc=pickf(t,'scared' if int(p*2)%3 else 'shock')
    S.runner.draw(rx+slip,ry2,h,t=t,pose=q,face=fc,rot=.10*slip,squash=(.93 if int(p*8)%2 else .99) if 4.875<=p<5.125 and tired else 1.,seed=3,**K)
    if t<T0:
        for i in range(3): u=((p*2.2+i/3)%1); S.sprite(S.t_drop,rx-26-78*u,ry-h*.90-46*u+96*u*u+i*7,w=21+5*(i%2),rot=-62+70*u,opacity=1. if u<.8 else .5,shadow=.25,shadow_off=(3,4),shadow_blur=4)
    board(S,wx,wy-14,wx-215,floor(2,wx-215,.86),38); S.sprite(S.t_pulley,wx,wy,w=70,rot=-ang,**K)
    py=FL[2]-820; board(S,-420,py+20,-800,py-62,40); board(S,-470,py+130,-650,py-20,26); S.sprite(S.t_pulley,-770,py-36,w=88,rot=-ang,**K); rope(S,wx,wy-20,-734,py-30)
    u=clamp((w-3.1)/4.6); yb=lerp(FL[2]+430,py+130,u)+(6 if int(p*8)%2 else 0); 
    if t>T0: yb=lerp(py+130,FL[2]+900,ease_in(clamp((t-T0-.3)/2.),2))
    rope(S,-806,py-36,-806,yb+20); S.sprite(S.t_basketman,-806,yb,h=400,rot=3.5*math.sin(p*2.3),anchor=(.36,.03),**K)
    # four men carry a fifth, who has had enough
    x=470-(p-4.4)*30; bob=(0,-5,-8,-3)[int(p*8)%4]; 
    if t>T0: x=430
    y=floor(2,x+60,.78); foot(S,x-120,y,140,.35); foot(S,x+110,y,140,.35); S.sprite(S.t_stretcher,x,y+bob,h=350,rot=-6.5+(1.3 if int(p*4)%2 else -1.3),anchor=(.5,.985),**K)
def ring(S,t,back):
    """carriers round and round the tower: five kinds of men, everybody with his own step. The sixth has seen the gold, looks up and falls behind"""
    p=step(t); n=11; out=[]
    for i in range(n):
        lag=.14*smooth(clamp((p-7.3)/1.1)) if i==6 else 0.; th=i/n*2*math.pi+p*.34-lag; x=606*math.sin(th); c=math.cos(th)
        if (c<0)==back: out.append((c,x,i))
    for c,x,i in sorted(out):
        kd,o=RING[i]; h=(306,326,318,312,330,322,334,316,322,330,320)[i]; d=dict(ph=2.4*i,seed=60+i,order=bool(o),face=pickf(t,'calm' if (int(p*8)+5*i)%23 else 'blink'),look=smooth(clamp((p-6.6)*3)) if i==6 else 0.)
        if back: carrier(S,kd,x,FL[3]-66+c*20,h*.93,t,flip=True,shadow=.3,edge=.85,tint=(.86,.82,.82),**d)
        else: y=floor(3,x,.62); foot(S,x,y,130); carrier(S,kd,x,y,h,t,**d,**K)
def props4(S,t):
    p=step(t); k=4; bl=clamp((math.sin(p*2*math.pi/1.5)+.2)*2); up=-9*bl
    for i,(P,x,h,fl) in enumerate(((S.trp,-408,384,True),(S.trr,-622,364,True),(S.trr,408,384,False),(S.trp,630,364,False))): person(S,P,k,x,h,t,dict(head=up-3,armL=up*.5,armR=up*.4,torso=-5*bl,banner=9*math.sin(p*5+i),trumpet=0),pickf(t,'calm'),fl,.55,seed=20+i)
def moon(S,t):
    p=step(t); x,y=668,-4155; u=clamp((p-9.75)/1.0); mx=x+6+90*u-26+4*(int(p*8)%2); board(S,470,y+150,640,y+16,28); board(S,455,y+12,860,y+4,44)
    foot(S,x+70*u,y-6,120); S.green.draw(x+70*u,y-6,262,t=t,pose={**S.green.rig['up'],**{k:v for k,v in VWALK(S.green,p,262,rate=1.2).items() if k[:3] in('leg','shi') and 0<u<1},'head':-8,'torso':3*math.sin(p*9)},face=pickf(t,'angry' if u<1 else 'happy'),seed=31,**K)
    S.sprite(S.t_moon,mx+18+34*u,y-6-262-62+5*(int(p*8)%2),w=172,rot=8*math.sin(p*2),shadow=.4,rim=.1,glint=.3,emit=.10,edge=.6)
def near(S,t):
    dk=keys(t,[(0,0),(.10,.004),(.55,.12),(1.8,1)]); kk=dict(z=-330,tint=(.34*dk,.25*dk,.21*dk),sat=.8,shadow=0)
    for i in range(7):
        y=700-i*960
        for s in(-1,1):
            if y-900<TOPF-500 : continue
            board(S,s*916,y-980,s*(916+7*math.sin(i)),y,52,S.t_pole,**kk)
        if y-900<TOPF-500 or y-430<TOPF+700: continue
        s=-1 if i%2 else 1; board(S,s*1150,y-430,s*800,y-300+60*math.sin(i*2),44,S.t_beam,**kk); board(S,-s*820,y-840,-s*1120,y-720,40,S.t_beam,**kk)
        for s in(-1,1): 
            if y-900>TOPF-500: rope(S,s*930,y-352,s*968,y-340,22,**{**kk,'shadow':0}); rope(S,s*932,y-338,s*968,y-326,22,**{**kk,'shadow':0})
def veil(S,t,cy):
    """a cloud between us and the tower: its upper edge uncovers the Fool"""
    f=1600/(1600-620); y=-640-4686*f+700*smooth(clamp((t-11.1)/1.6)); S.sprite(S.veil,-30,y,w=2700,z=-620,anchor=(.5,0),shadow=.55,shadow_off=(0,14),shadow_blur=34)
def dust(S,t):
    """where the blocks come to rest"""
    p=step(t); q=[];c=[];z=[]
    for i in(0,1):
        for co in range(10):
            for j in range(8):
                u=(p-born(i,co,j)-.375)
                if 0<=u<.5 and rnd('du',i,co,j)>.35:
                    x=XB[j] if j<4 else XB[j+1]; y=FL[i]-1000+co*100+92
                    for k in range(3): q.append((x+(rnd('dx',i,co,j,k)-.5)*70*(1+3*u),y-50*u*rnd('dy',i,co,j,k)+90*u*u)); z.append(16+46*u); c.append((.80,.76,.68,.55*(1-2*u)))
    if q: S.points(q,np.array(z),np.array(c))
# ---------- the top ----------
GOLD=[(0,'blank'),(12.0,'blank')]
def saw(t):
    """the halo turns one half tooth a pose. It stops when the Fool sees the Marotte, and starts again with the gold"""
    p=step(t); n=int(p*8)-int(max(0,min(p,SN)-13.0)*8) if p>13.0 else int(p*8); return n*(360/26)/2.
MH=640.                                      # the Marotte beside the throne
LIN=lambda u:u
def mh(p): return keys(p,[(13.875,MH),(14.5,880),(15.5,892),(16.125,960),(19,960)],LIN)     # he brings it to his cheek, then holds it out towards us, over the edge: nearer to the lens, so larger
def poseF(p):
    """arm, head and body of the Fool on the stepped clock. From 12.875 to SN his head is turned to the Marotte (sx=-1). After SN he looks straight ahead and never at his hand"""
    A=[(0,-34),(13.25,-34),(13.375,-26),(13.5,-34),(13.625,-14),(13.75,-19),(13.875,-29),(14.0,-37),(14.125,-40),(14.25,-34),(14.5,8),(14.625,11),(15.0,13),(15.25,14),(SN,14),(15.5,12),(15.625,8),(15.75,-4),(15.875,-16),(16.0,-26),(16.125,-30),(OP,-30),(OP+.125,-27),(19,-27)]
    F=[(0,82),(13.25,82),(13.375,94),(13.5,-28),(13.625,-78),(13.75,-108),(13.875,-105),(14.0,-94),(14.125,-92),(14.25,-106),(14.5,-126),(14.625,-128),(15.0,-130),(15.25,-131),(SN,-131),(15.5,-129),(15.625,-125),(15.75,-114),(15.875,-103),(16.0,-94),(16.125,-90),(OP,-90),(OP+.125,-85),(19,-85)]
    crest=pick(p,[(0,0),(12.5,-10),(12.625,28),(12.875,20),(14.25,12),(SN,0),(15.75,-6),(OP+.125,16),(TR,24)]); hd=pick(p,[(0,-3),(12.625,-6),(12.75,-14),(12.875,2),(13.0,7),(13.375,10),(14.0,4),(14.25,8),(14.5,13),(14.625,15),(14.75,9),(14.875,6),(15.0,18),(15.125,20),(15.25,18),(SN,15),(SN+.125,9),(SN+.25,1),(SN+.375,5),(SN+.5,-2),(SN+.625,-5),(16.125,-6)]); fs=keys(p,[(13.875,1.),(14.5,1.18),(15.5,1.19),(16.125,1.36),(19,1.36)],LIN)
    return dict(armR=keys(p,A,LIN),foreR=(keys(p,F,LIN),0,0,fs,fs),crest=crest,head=(hd,0,0,-1 if TURN[0]<=p<TURN[1] else 1,1),torso=pick(p,[(0,0),(13.25,-3),(13.375,3),(13.625,7),(14.0,4),(14.25,2),(14.5,4),(SN+.25,2),(SN+.375,-2),(SN+.5,0)]),armL=pick(p,[(0,42),(14.0,38),(14.5,34),(14.625,38),(14.75,34),(14.875,40),(15.0,35),(15.125,42),(15.25,37),(SN,41),(SN+.25,46),(SN+.5,42)]),foreL=pick(p,[(0,-206),(13.0,-203),(14.0,-197),(14.5,-197),(SN,-197),(SN+.25,-203),(SN+.5,-206)]))
TURN=(12.875,SN+.375)
def faceF(p): return pick(p,[(0,'blank'),(12.75,'blink'),(12.875,'shock'),(13.25,'curious'),(13.5,'wonder'),(14.0,'delight'),(14.25,'calm'),(14.5,'happy'),(14.75,'sad'),(15.0,'cry'),(SN,'blank')])
def swapF(p): return pick(p,[(0,None),(12.875,dict(eyes='fwd')),(13.125,None),(13.25,dict(eyes='left')),(13.5,None),(14.25,dict(eyes='half',mouth='smile')),(14.5,None),(14.75,dict(eyes='left',brows='sad',mouth='flat')),(15.0,dict(eyes='asleep',brows='sad',mouth='smile')),(SN-.125,dict(eyes='right',brows='up',mouth='smile')),(SN,dict(eyes='onegold',brows='sad',mouth='wobble')),(SN+.125,dict(eyes='gold',brows='sad',mouth='wobble')),(SN+.25,dict(eyes='goldwide',brows='flat',mouth='flat')),(SN+.5,None)])
# the Marotte in his hand: laughing (14.5 to 15.375), puzzled (six poses), horrified (from 16.125, and all the way down)
def faceM(p): return pick(p,[(0,dict(eyes='wide',brows='up',mouth='laugh')),(14.25,dict(eyes='orig',brows='orig',mouth='smile')),(14.5,dict(eyes='happy',brows='up',mouth='smile')),(14.875,dict(eyes='happy',brows='up',mouth='laugh')),(SN+.125,dict(eyes='closed',brows='flat',mouth='smile')),(SN+.25,dict(eyes='left',brows='one',mouth='flat')),(15.875,dict(eyes='left',brows='sad',mouth='wobble')),(16.125,dict(eyes='down',brows='up',mouth='o')),(16.25,dict(eyes='tiny',brows='wild',mouth='o'))])
def poseM(p):
    """lean of the stick, and head, crest, ears"""
    k=1 if int(round(p*8))%2 else -1; h=16.25<=p; rot=pick(p,[(13.875,-15),(14.0,-14),(14.125,-20),(14.25,-24),(14.5,-29),(14.625,-31),(14.75,-34),(14.875,-30),(15.0,-33),(15.125,-30),(15.25,-33),(SN,-32),(15.5,-30),(15.625,-25),(15.75,-15),(15.875,-13),(16.0,-9),(16.125,3),(16.25,8),(OP,13)])
    return rot+(1.6*k if h else 0),dict(head=pick(p,[(13.875,0),(14.25,-8),(14.5,-14),(14.875,-6),(15.0,-14),(15.125,-6),(15.25,-13),(SN,-6),(15.5,-4),(15.625,-15),(15.75,13),(15.875,-10),(16.125,12),(16.25,0)])+(4*k if h else 0),crest=pick(p,[(13.875,8*math.sin(p*9)),(15.375,0),(15.5,20),(15.75,-14),(15.875,16),(16.125,0),(16.25,-26)])+(5*k if h else 0),earL=pick(p,[(0,6*k),(14.5,40+4*k),(15.125,30+5*k),(15.375,10),(15.5,24),(15.75,-8),(15.875,20),(16.25,44)])+(4*k if h else 0),earR=pick(p,[(0,-6*k),(15.5,10),(15.75,-24),(15.875,4),(16.25,-44)])-(4*k if h else 0),thread=8*math.sin(p*7),mouth=(0,0,14,1.25,1.75) if h else 0,eyes=(0,0,-4,1.18,1.18) if h else 0,brows=(0,0,-16) if h else 0)
def lightF(p):
    """the Compass and his eyes: gold while it rules him, dark while he is himself, a blow of light at SN"""
    return pick(p,[(0,.95),(12.625,.6),(12.75,.2),(12.875,0.),(14.625,.45),(14.75,.12),(14.875,.6),(15.0,.25),(15.125,.8),(15.25,.45),(SN,1.5),(SN+.125,1.1),(SN+.25,.8),(SN+.5,.55)])
GP,WR,GS=(719.4,497.8),(120.,715.),.46        # in king2/fist.png: where the staff goes through the hand, the middle of the wrist, its size beside the sleeve
MOT='assets/cut/fool/motley/'; WRI=dict(foreL='foreL_sleeve.png',foreR='foreR_sleeve.png'); LW=125.; WK=1.9     # his real fitted sleeves with the gold cuff come out of the wide ermine sleeve (LW beyond its edge)
def wrist(S,M,fore,hand=None,flip=False,**fx):
    """his fitted sleeve (blue left, ochre right, a gold band with pearls) inside the wide one; hand=degrees: with the open hand, turned at the wrist"""
    if hand is not None: S.sprite_m(S.t_open,M[fore]@mat(300,1120+LW+6,hand,(-1 if flip else 1)*WK*.36,WK*.36,606,30),**fx)
    S.sprite_m(C+'king2/'+WRI[fore],M[fore]@mat(300,1120+LW,0,-WK if flip else WK,WK,196 if fore=='foreL' else 224,391),crop=(0,.30,1,.555),**fx)
def grip(S,M,fore,rot,out=None):
    """a real hand round a staff: the wrist sits in the ermine cuff, the hand turns with the staff. Returns the grip point and the matrix of the picture"""
    m=M[fore]; s=math.hypot(m[0,0],m[1,0])*GS; wx,wy=S.king.point(M,fore,300,1120+LW-12); r=math.radians(rot); vx,vy=(GP[0]-WR[0])*s,(GP[1]-WR[1])*s; gx,gy=wx+vx*math.cos(r)-vy*math.sin(r),wy+vx*math.sin(r)+vy*math.cos(r); return gx,gy,mat(gx,gy,rot,s,s,*GP)
def sleeve(S,M,q,fore,only='',**fx):
    """one painted arm from shoulder to cuff for this very pose (bake_r2.py arms); only='_c': the ermine cuff alone"""
    v=q[fore]; f,fs=(v[0],v[3]) if isinstance(v,(tuple,list)) else (v,1.); a=S.arms[f'{fore}_{f:.1f}_{fs:.3f}']; up='armR' if fore=='foreR' else 'armL'
    S.sprite_m(C+'king2/'+a['img'][:-4]+only+'.png',M[up]@np.array([[2.,0,2*a['x']],[0,2.,2*a['y']],[0,0,1.]]),**fx)
def top(S,t,falling=False):
    p=step(t); y=YC
    S.sprite(S.t_throne,0,y-700,w=1400,anchor=(.5,0),shadow=.45,shadow_blur=26,sat=.92)
    # the seat: a block of the tower itself, planks on it, and his green bolster from which he is too large
    S.sprite(S.wall[4],0,y+246,w=900,anchor=(.5,.28),crop=(0,.28,1,.46),shadow=.5,shadow_blur=18,tint=(1.0,.92,.86))
    for i,(yy,hh) in enumerate(((146,438),(168,450),(191,462),(215,474))): board(S,-hh,y+yy,2,y+yy+1,27,S.t_beam,shadow=.25,tint=(.80,.74,.70)); board(S,hh,y+yy,-2,y+yy+1,27,S.t_beam,shadow=.25,tint=(.80,.74,.70))
    board(S,-484,y+240,2,y+241,34,S.t_pole); board(S,484,y+240,-2,y+241,34,S.t_pole)
    S.sprite(S.plat[4],0,TOPF-110,w=1500,anchor=(.5,0))
    S.sprite(S.t_halo,0,y-140,w=690,rot=saw(t),shadow=.6,shadow_off=(8,14),shadow_blur=18,glint=.6)
    q=add(poseF(p),{k:v*.5 for k,v in dangle(t).items()}); held=13.875<=p<OP; loose=p<13.875
    # the congregation, each the size of a thumb
    for i,(x,h,P) in enumerate(((-640,176,S.runner),(-556,168,S.redl),(-466,182,S.over),(-388,170,S.green),(694,176,S.lady),(612,172,S.crank))):
        b=smooth(clamp(math.sin(p*1.5+i*1.9)*1.6+.55)); yy=TOPF+YO(x)*.55+YI(x*.76)*.45-10; foot(S,x,yy,h*.5); fl=x>0; ps=dict(torso=8+36*b,head=6+10*b,armR=-28*b,foreR=-46*b,armL=-10*b,legL=-4,legR=5); fc=pickf(t,'blink' if b>.6 else 'calm')
        d=.125*(i%3); wake=12.875+d<=p<SN+d; gone=p>=OP+d*.5                # they stop bowing: first because the great man wakes, then because of what he has let go
        if wake or gone: n=(int(p*8)+i)%2; u=P.rig['up']; k=1. if (i%2==0 or gone) else .55; ps=dict(torso=-9-2*n,head=-14-3*n,armL=k*u.get('armL',0)+5*n,foreL=k*u.get('foreL',0),armR=(k*u.get('armR',0) if gone else -12)-5*n,foreR=k*u.get('foreR',0) if gone else 0,legL=-9,legR=9); fc='shock' if gone or p<13.375+d else 'happy'
        if gone and x<0: ps['torso']=7+2*n; ps['head']=-9-3*n              # the four on the left lean forward to see it fall
        P.draw(x,yy-(5*(int(p*8)%2) if gone else 0),h,t=t,pose=ps,face=fc,flip=fl,seed=80+i,shadow=.4,rim=.1,edge=.85)
    fx=dict(shadow=.5,shadow_off=(7,12),shadow_blur=14); H=1250; fy=y+950
    body=('hips','torso','robe'); kw=dict(t=t,pose=q,face=faceF(p),swap=swapF(p),show=('robe','crown'),seed=7,jitter=.35)
    # lap and train are one drawing; the chest with its belt sits on it, then arms and head
    for sx,sc,rr in((-292,.335,0),(300,.315,-2)): S.points([[sx*1.08,y+232]],[[300,36]],(.05,.02,.02,.5)); S.sprite(S.t_cushion,sx,y+232,scale=sc,anchor=(.5,.82),flip=sx>0,rot=rr,shadow=.45,shadow_off=(6,10),shadow_blur=14)
    S.sprite(S.t_train,0,y,w=860,anchor=(.5,0),wave=(6,520,p*2.4,1),wave_pin='top',shadow=.55,shadow_off=(8,12),shadow_blur=22,edge=.7)
    AR=('armL','foreL','armR','foreR','handL','handR'); S.king.draw(-8,fy,H,hide=[k for k in S.king.parts if k not in body],**kw,**{**fx,'shadow':.3})
    M=S.king.solve(-8,fy,H,q,jitter=.35,seed=7,t=t); hf=dict(shadow=.35,shadow_off=(5,8),shadow_blur=10,edge=.85); wf=dict(edge=.85,shadow=.3,shadow_off=(3,5),shadow_blur=6); af=dict(shadow=.5,shadow_off=(7,12),shadow_blur=12); rest=p<13.5
    if loose: wrist(S,M,'foreR',keys(p,[(13.25,-34),(13.5,0)],LIN),13.5<=p,**hf)
    sleeve(S,M,q,'foreR',**af); sleeve(S,M,q,'foreL',**af)
    S.king.draw(-8,fy,H,hide=AR+body,parts_fx={'eyes':dict(emit=.12 if SN<=p<SN+.125 else lightF(p))} if faceF(p)=='blank' else None,**kw,**fx)
    if SN<=p<SN+.375:                          # the gold of the open Compass falls across his cheek
        g=(1.,.8,.5)[int(round((p-SN)*8))%3]; hx,hy=S.king.point(M,'head',560,760); S.points([[hx-52,hy-6],[hx-22,hy+4]],[[150,190],[100,130]],[(1.5,.92,.26,.42*g),(1.7,1.15,.45,.34*g)])
        if p<SN+.125: ex,ey=S.king.point(M,'head',461,536); S.points([[ex,ey],[ex,ey]],[[34,34],[80,80]],[(1.5,1.0,.25,.55),(1.5,.92,.26,.22)])      # one eye is gold already, the other is still his own
    # the Compass, his sceptre, in his left fist
    r0=CR(p); lx,ly,GL=grip(S,M,'foreL',r0+12); r=math.radians(r0); d=CH*.60; S.sprite_m(S.t_gripL,GL,**hf); wrist(S,M,'foreL',**wf); sleeve(S,M,q,'foreL','_c')
    S.comp.draw(lx+17-d*math.sin(r),ly+d*math.cos(r),CH,t=t,pose=dict(legB=pick(p,[(0,29),(14.625,22),(14.75,29),(14.875,17),(15.0,27),(15.125,12),(15.25,22),(SN,0),(SN+.125,4)])),swap=dict(legA='a%d'%pick(p,[(0,29),(14.625,22),(14.75,29),(14.875,17),(15.0,27),(15.125,12),(15.25,22),(SN,0),(SN+.125,4)])),flip=True,rot=CR(p)+18.7-pick(p,[(0,0),(SN,8),(SN+.125,5)]),seed=12,jitter=.3,emit=.34*lightF(p),glint=.5 if lightF(p) else 0,**fx); S.sprite_m(S.t_gripL,GL,crop=(.36,0,1,1),edge=.85)
    gy=TOPF+34; gx=520
    if loose:
        k=(1 if int(p*8)%2 else -1)*(1 if p>9 else 0); lean=pick(p,[(0,-22+k),(12.0,-24+1.3*k),(12.625,-27+1.3*k),(13.0,-30+1.5*k),(13.375,-31+1.8*k),(13.625,-26),(13.75,-21)]); S.points([[gx,gy]],[[170,30]],(.05,.02,.02,.5)); S.marA.draw(gx,gy,MH,t=t,pose=dict(head=-9+2*k,crest=8*k,earL=6*k,earR=-6*k),face=pick(p,[(0,'worry'),(13.0,'wonder'),(13.5,'delight')]),rot=lean,seed=9,**K)
    if 13.875<=p<TR:
        rot,mp=poseM(p); r=math.radians(rot); H_=mh(p); d=H_*.66; 
        if held: cx,cyy,GR=grip(S,M,'foreR',rot); hd_=S.t_grip; 
        if held and p>=16.25: hd_=S.let['a']; GR=GR@mat(0,-2*230,0,1,1)
        if held: S.sprite_m(hd_,GR,**hf); wrist(S,M,'foreR',**wf); sleeve(S,M,q,'foreR','_c')
        else: cx,cyy=HOLD(S)
        S.marA.draw(cx-d*math.sin(r),cyy+d*math.cos(r),H_,t=t,pose=mp,face='calm',swap=faceM(p),rot=rot,seed=9,**{**K,'shadow':.45,'shadow_off':(9,16),'shadow_blur':18})
        if held: S.sprite_m(hd_,GR,crop=(.36 if p<16.25 else .27,0,1,1),edge=.85)
    if p>=OP and not TR<=t<LT: letgo(S,t)
CH=470.
LT=17.06                                     # until then the Marotte slides down behind the open hand, so the hand is drawn after it
def letgo(S,t):
    """the hand that lets go (bake_peak.py): the forefinger went up at 16.25; OP: two fingers and the thumb; TR: all of them; then wide open, and it stays in the air, empty. Always in front of the staff"""
    p=step(t); q=add(poseF(p),{k:v*.5 for k,v in dangle(t).items()}); M=S.king.solve(-8,YC+950,1250,q,jitter=.35,seed=7,t=t); rot=pick(p,[(OP,11),(TR,5),(TR+.125,-3),(TR+.25,-6),(TR+.375,-3),(TR+.5,0),(TR+.75,2)]); GR=grip(S,M,'foreR',rot)[2]@mat(0,-2*230,0,1,1)
    S.sprite_m(S.let[pick(p,[(OP,'b'),(TR,'c'),(TR+.125,'d'),(TR+.5,'c')])],GR,shadow=.45,shadow_off=(7,11),shadow_blur=12,edge=.85); wrist(S,M,'foreR',edge=.85,shadow=.3,shadow_off=(3,5),shadow_blur=6); sleeve(S,M,q,'foreR','_c')
def CR(p): return pick(p,[(0,-12),(13.0,-14),(14.0,-24),(14.5,-31),(SN,-27),(SN+.125,-24),(SN+.25,-18),(SN+.375,-10),(SN+.5,-12)])
_H={}
def HOLD(S):
    """where the Marotte was when the hand opened"""
    if not _H: M=S.king.solve(-8,YC+950,1250,add(poseF(OP-.125),{k:v*.5 for k,v in dangle(OP-.1).items()}),jitter=.35,seed=7,t=OP-.1); _H['p']=grip(S,M,'foreR',poseM(OP-.125)[0])[:2]
    return _H['p']
# ---------- everything ----------
def world(S,t,cy):
    lo,hi=cy+760,cy-760; on=lambda a,b:a<lo and b>hi             # is anything between world heights a (top) and b (bottom) in view
    if on(FL[3]-420,FL[3]+100): ring(S,t,True)
    walls(S,t)
    g=clamp((t-.0)/.01); inside(S,t); line(S,t)
    if .5<t<2.62: dust(S,t)
    if on(-100,560): props0(S,t)
    if up(t,1.75)>0 and on(-420,60): snail(S,505,-60,150*up(t,1.75),t,1)
    if on(FL[1]-900,FL[1]+520): platform(S,1,t); (props1(S,t) if t>1.45 else None)
    if on(FL[2]-300,FL[2]-900) or on(-2050,-1750): snail(S,505,-1935,150,t,2)
    if on(FL[2]-900,FL[2]+900): platform(S,2,t); props2(S,t)
    if on(FL[3]-500,FL[3]+220): platform(S,3,t); ring(S,t,False)
    if on(-3500,-2900): snail(S,505,-3215,150,t,3)
    if on(FL[4]-900,FL[4]+240): platform(S,4,t)
    if on(YC-800,-3400): top(S,t)
    if on(FL[4]-500,FL[4]+240): props4(S,t)
    if on(-4700,-3900): moon(S,t)
    if on(-4800,-4350): snail(S,505,-4380,140,t,4)
def line(S,t):
    a=keys(t,[(0,1),(1.6,1),(2.8,.42),(6.3,.42),(6.75,1.),(8.6,1.),(9.2,.42)]); w=keys(t,[(0,9),(1.4,8),(2.8,4),(6.3,4),(6.75,9),(8.6,9),(9.2,4)]); 
    S.sprite(S.goldline,0,-1450,w=w*7,sy=4300/(8*w*7/64),anchor=(.5,.5),opacity=a,emit=.8*a,blend='add')
    if 6.4<t<8.9:                              # the gold that the man in yellow sees: sparks run up the line past him, one pose at a time
        p=step(t); g=clamp((p-6.4)*3)*clamp((8.9-p)*3)
        for i in range(5): v=((p*.62+i/5)%1); y=FL[3]+40-900*v; S.sprite(S.goldline,0,y,w=(150-60*v)*(1 if (int(p*8)+i)%2 else .8),sy=.30*(64/(8.)),anchor=(.5,.5),opacity=.85*g*min(1,4*v,4*(1-v)),emit=.9,blend='add')
ROT={6:17.}
for _k,_d in enumerate([1,4,12,25,40,48]+[733/13.]*13): ROT[7+_k]=ROT[6+_k]-_d
ROT.update({7:16.,8:14.,9:10.,10:1.,11:-24.,12:-66.}); ROT.update({k:-66.+(ROT[20]+66.)*(k-12)/8 for k in range(13,20)})        # upright past the hand, then it turns over; the last five poses as they were: 17 - 863 = -126 (mod 360): the pose from which s08 goes on
def tumble(S,t):
    """the Marotte in the air: poses at 8, the path smooth. It starts where the hand let go and shrinks to 300 as it falls away from us"""
    p=step(t); k=int(round((p-15.75)*8)); hx,hy=HOLD(S); r0=math.radians(18); M0=mh(TR); xw,yw=hx-M0*.14*math.sin(r0),hy+M0*.14*math.cos(r0); c,cy,z=camera(TR); x0,y0=(xw-c)*z,(yw-cy)*z
    r=ROT[min(max(k,6),25)]; v=clamp((t-TR)/.9); w=(1-smooth(clamp((t-18.1)/.7)))*v
    # gx: where along the stick the point (x,y) lies: its middle, and its face when it comes close at the trumpets
    x=keys(t,[(TR,x0),(TR+.125,x0+6),(16.9,x0-10),(17.3,625),(17.5,500),(17.72,330),(17.92,170),(18.10,150),(18.45,60),(18.75,0),(19,0)]); y=keys(t,[(TR,y0),(TR+.125,y0+34),(TR+.25,y0+150),(16.95,150),(17.35,40),(17.72,-20),(17.92,30),(18.10,20),(18.7,0),(19,0)]); x+=22*math.sin(p*2.9)*w; y+=18*math.sin(p*3.7)*w
    H=keys(t,[(TR,M0*camera(TR)[2]),(TR+.125,M0*camera(TR)[2]*.98),(16.95,1180),(17.35,860),(17.72,900),(17.92,1380),(18.12,1300),(18.45,760),(18.75,420),(18.875,300),(19,300)]); gx=keys(t,[(17.6,.52),(17.88,.80),(18.12,.80),(18.5,.52)]); 
    if t<17.36:                                # first it simply falls in his world, straight down, out from behind the hand and clear of his arm; then the camera catches up with it
        c,cy,z=camera(t); u=max(0.,t-16.56); b=1-smooth(clamp((t-17.0)/.36)); wx=xw+keys(t,[(TR,0),(TR+.125,4),(17.05,96),(17.4,120)]); wy=yw+2200*u*u; x=x*(1-b)+(wx-c)*z*b; y=y*(1-b)+(wy-cy)*z*b; H=H*(1-b)+M0*z*b
    f=pick(p,[(TR,'shock'),(17.25,'cry'),(17.625,'shock'),(18.25,'worry'),(18.5,'shock')]); a=math.radians(r); d=H*gx; big=p<17.25 or 17.625<=p<18.25
    (S.marA if p<18.5 else S.mar).draw(x-d*math.sin(a),y+d*math.cos(a),H,t=t,pose=dict(**(dict(mouth=(0,0,14,1.25,1.75),eyes=(0,0,-4,1.18,1.18),brows=(0,0,-16)) if big else {}),head=16*math.sin(k*1.7),crest=24*math.sin(k*2.1),earL=26*math.sin(k*1.3),earR=-26*math.sin(k*1.9),thread=40*math.sin(k*1.1)),face=f,swap=faceM(17.) if big else None,rot=r,seed=9,screen=True,shadow=.5,shadow_off=(10,16),shadow_blur=18,rim=.5)
def draw(S,t):
    x,cy,z=camera(t); S.camera(x,cy,0,z); v=vel(t) if t>T0 else 0.; up=clamp(-cy/5200)
    def back():
        far(S,t,cy); clouds(S,t); birds(S,t)
        if t<1.9: g,r_=slit(t); S.shader(DARK,dict(a=keys(t,[(0,1.),(.10,.995),(.55,.88),(1.8,0)]),g=g*.86,r=r_))
    if v<120:
        back(); world(S,t,cy); near(S,t); (veil(S,t,cy) if 8.5<t<13 or t>T0 else None)
    else:
        sh=.62+1.0*smooth(clamp((t-17.6)/1.3)); L=v/24*sh*z/540.*.25
        with S.group(keep=True) as g: back()
        S.shader(BLUR,dict(tx=g['tex'],L=L*.36/2))
        with S.group(keep=True) as h: world(S,t,cy)
        S.shader(BLUR,dict(tx=h['tex'],L=L/2))
        with S.group(keep=True) as n: near(S,t); (veil(S,t,cy) if t<18 else None)
        S.shader(BLUR,dict(tx=n['tex'],L=L*1.28/2))
    e=clamp((t-TS)/.20)                       # the only dissolve of the film's fall: red-brown streaks, full from TS+.20 to the cut. s08 goes on with y=327-1760*t
    if e>0:
        w=TL-t; y=400+1760*w+900*w*abs(w); H=1800*1940/1920*1.35
        def paper():
            for k in(0,1):
                if y-H*k-H/2<560 and y-H*k+H/2>-560: S.sprite(S.streak,0,y-H*k,w=1940,sy=1.35,flip=bool(k),rot=180*k,screen=True)
        if e>=1: paper()
        else:
            with S.group(keep=True) as g: paper()
            S.shader(TORN,dict(tx=g['tex'],e=clamp((t+1/48-TS)/.20)))
    if t>=TR: tumble(S,t); (letgo(S,t) if t<LT else None)
    red=smooth(clamp((-cy-1800)/2200)); L=lambda a,b:a+(b-a)*e; S.post.update(gain=(1+.05*red,1-.02*red,1-.09*red),vig=L(.38,.44),vcol=(L(.42,.32),L(.30,.17),L(.22,.18)),sat=1.03,expo=L(1.,1.06))
