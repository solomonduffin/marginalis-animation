"""s04 The relic, version 4 (round 2 of repairs): 26 s. The room, the light and the small helpers come first, then one function for each shot, in story order: wide, medium, climb, touch, hand, floor_shot, close, peak, final. Times: NOTES.md."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
from kit.outsider import outsider
from kit.acting import beats
import numpy as np, skia, math
DUR=26.; P='assets/plates/s04/'; C='assets/cut/s04/'; FO='assets/cut/fool/'
sin,cos,pi=math.sin,math.cos,math.pi
# ---- the room, in world units at rest ----
RC=(-176.,-134.); RR=117.             # the ring
COLD=(1.,1.,1.); GOLD=(1.0,.66,.26)
KN=[(-158,205),(-92,137)]             # knuckles used as stairs
CJ=(0.,57.); CL=150.; CROT=168.       # compass in the stone hand: joint, length, lean
def setup(S):
    for n in 'inner_c inner_a right_c right_a left_c left_a ground_c ground_a hand_c hand_a handf_c handf_a col1_c col1_a col2_c col2_a cap_c cap_a drum_c drum_a block_c block_a root1_c root1_a root2_c root2_a'.split(): setattr(S,n,S.tex(P+n+'.png'))
    S.fool=Puppet(S,C+'motley_w'); S.fool2=S.foolc=Puppet(S,C+'motley2s'); S.fool3=Puppet(S,C+'motley2g'); S.mar=Puppet(S,FO+'marotte'); S.comp=Puppet(S,FO+'compass')
    S.figs={(k,p):S.tex(C+f'fig{k}_{p}.png') for k in 'ABCD' for p in('still','lean','reachL','reachR','awe','hide')}; S.heads={(k,l):S.tex(C+f'head{k}_{l}.png') for k in 'ABCD' for l in('shut','dl','dr','d','ul','ur','u')}; S.dgrab=S.tex(C+'figD_grab.png'); S.grab=[S.tex(C+f'grab{i}.png') for i in(0,1)]; S.eyes=[S.tex(C+f'eye{i}.png') for i in range(4)]
    S.pk={n:S.tex(C+f'pk_{n}.png') for n in 'D_reach D_push D_hit D_drop C_look C_reach C_hide hD_see hD_fear hD_hit hD_still hD_ask hC_see hC_fear hC_hand'.split()}; S.pk.update({n:S.tex(C+(f'pk_{n[1:]}.png' if n[1]=='h' else f'pg_{n[1:]}.png')) for n in '+D_reach +D_fear +D_push +D_hit +D_cut +D_torn +D_see +D_sink +C_hold +C_pull +C_fear +C_lost +hD_hand +hD_up +hD_us'.split()}); S.pkwall=S.tex(P+'pkwall.png')
    S.figs.update({(k,n):S.tex(C+f'v2_{k}_{n}.png') for k,n in(('C','hold'),('D','hold'),('D','wave0'),('D','wave1'),('D','wave2'))}); S.heads['D','smile']=S.tex(C+'v2_hD_smile.png'); S.rh={n:S.tex(C+f'rh_{n}.png') for n in('fist','half','open','palm','thumb','hpalm','hfing')}; S.sleeve=S.tex(C+'motley2/foreRh.png'); S.arm={n:S.tex(C+f'c1_arm_{n}.png') for n in('a','b','hold','long','open')}; S.figs['D','torn']=S.pk['+D_torn']; S.figs['C','lost']=S.pk['+C_lost']; S.figs['C','pull']=S.pk['+C_pull']; S.heads['D','us']=S.pk['+hD_us']; S.c2={n:S.tex(C+f'c2_{n}.png') for n in('body','stick','open','palm','fing')}; S.figs['D','end']=S.tex(C+'pg_D_end.png')
    S.sten=[S.tex(C+f'stencil{i}.png') for i in range(5)]; S.peb=[S.tex(C+f'pebble{i}.png') for i in range(4)]; paths(S)
# ---- version 2: the shots. Everything of the room still runs on its old light clock (s); the Fool and the painted ones get their state from the shot (S.ST, S.G)
CA_,CB_,CC_,CD_,CE_,CF_,CG_,CH_,CI_=0.,2.75,7.875,8.875,12.75,16.5,19.5,22.375,24.75; T0,PK0,PK1=6.5,18.,19.625      # cuts: wide | painted wall | climb | reach | hand | floor | face | child | last wide
# ---- time and light ----
def tw(t): return t
def kcold(t): return ramp(t,.05,1.5,0,1)*(1 if t<8.5 else ramp(t,8.7,11.2,.60,.24))
def kgold(t):
    if t<8.5: return .42*ramp(t,0,1.3,.12,1)*(1+.05*sin(tw(t)*5.1)+.03*sin(tw(t)*8.7))
    return keys(t,[(8.5,.95),(8.9,.80),(9.3,.74),(10.3,1.05),(10.45,1.75),(11.1,1.30),(21,1.30)])
def rgold(t): return keys(t,[(8.499,120),(8.5,250),(9.2,240),(10.3,330),(10.5,560),(11.3,520),(17,620),(21,640)])
MASK='uniform vec2 CC; uniform float RD; uniform float PW; vec4 image(vec2 p){ float d=length(p-CC)/RD; return vec4(1,1,1,pow(1./(1.+d*d),PW)); }'
INSIDE='uniform vec2 CC; uniform float RD; vec4 image(vec2 p){ return vec4(1,1,1,smoothstep(RD*1.002,RD*.990,length(p-CC))); }'
def lamp(S,x,y,r,z=0,pw=1.25):
    """a soft pool of gold light, used as a mask for the gold version of a plane"""
    px,py=S.project(x,y,z); qx,_=S.project(x+100,y,z); k=abs(qx-px)/100
    with S.group(keep=True) as g: S.shader(MASK,dict(CC=(px/540,-py/540),RD=max(.02,r*k/540),PW=pw))
    return g['tex']
SOFT=1.9      # the engravings are two or three times crisper than the paintings of the neighbouring scenes: read them a little softer
def lit(S,n,x,y,kc,kg,m,z=0,tc=(1,1,1),**k):
    """cold daylight version, then the gold version added where the lamp reaches"""
    k.setdefault('sharp',SOFT)
    if kc>.005: S.sprite(getattr(S,n+'_c'),x,y,z=z,tint=tuple(kc*c for c in tc),**k)
    else: S.sprite(getattr(S,n+'_c'),x,y,z=z,tint=(0,0,0),**k)
    k={a:b for a,b in k.items() if not a.startswith('shadow')}
    if kg>.005: S.sprite(getattr(S,n+'_a'),x,y,z=z,tint=tuple(kg*g for g in GOLD),blend='add',mask=m,**k)
# ---- ground: one sheet that really recedes ----
HOR,HGT=257.,193.
def gz(y): return max(-900.,1600*HGT/max(20.,y-HOR)-1600)
def ground_mesh(S,img,tint,blend='over',opacity=1.):
    ys=np.linspace(340,660,26); xs=np.linspace(-1013.8,1012.4,13); pts=np.array([[S.project(x,y,max(gz(y),S.cam[2]-1440)) for x in xs] for y in ys]); S.mesh(img,pts,tint=tint,blend=blend,screen=True,opacity=opacity)
def ground(S,kc,kg,m):
    ground_mesh(S,S.ground_c,(kc,)*3)
    if kg>.005:
        with S.group(mask=m,blend='add'): ground_mesh(S,S.ground_a,tuple(.62*kg*g for g in GOLD))
def shade(S,x,y,w,h=10,k=.6,z=0): S.points([[x,y],[x,y-1]],[[w,h],[w*.6,h*.55]],[(.0,.01,.015,k*.8),(.0,.01,.015,k)],z=z)
# ---- the painted ones ----  name, kind, x, foot y, height, z, flip
FIG=[('a','A',-498,58,222,1400,0),('b','B',-420,128,296,1400,0),('c','C',-338,100,236,1400,0),('e','D',-268,98,172,1400,0)]
def look(fx,fy,x,y):
    a=math.atan2(y-fy,x-fx); dx,dy=x-fx,y-fy
    if abs(dx)<60: return 'd' if dy>0 else 'u'
    return ('d' if dy>-40 else 'u')+('l' if dx<0 else 'r')
def figures(S,t,zs,fpos,lum=1.,blurry=-.5,only=None,gk=None,**fx):
    """paint them all on one sheet, then multiply that sheet into the stone"""
    if getattr(S,'nofig',0): return
    p=getattr(S,"PC",None) or step(S.T); G=S.G; LN=getattr(S,'LN',0.); f0=getattr(S,'fpx',None) or S.project(fpos[0],fpos[1],0)
    with S.group(**(gk or dict(blend='mul'))) as g:
        for n,k,x,y,h,z,fl in FIG:
            if z not in zs or (only and n not in only): continue
            if t>=17: x,y,h=FEND[n]
            po,hd=G[n]; s=h/1000; big=.5 if po in('torn','lost','pull','end') else 1.; hy=y-(1130-150)*s; q=S.project(x,hy,z); ff=S.project(FEND['e'][0],FEND['e'][1]-150,1400) if t>=18. and n!='e' else f0; l=hd if hd in('shut','smile','dr','d','us') else look(*q,*ff); toL=ff[0]<q[0]
            if po=='reach': po='reachL' if toL else 'reachR'
            lean=(0 if po in('still','hold','torn','lost','pull','end') or po.startswith('wave') else (-3 if toL else 3)*(1 if po!='awe' else 0))+LN*(1.25 if n in'bc' else 1.); x+=LN*(1.1 if z==1400 else 0); j=(rnd(n,p,1)-.5)*.6*(po!='still'); kw=dict(z=z,emit=1.5*lum*(.42 if t>=17 and n=='e' else 1.),sharp=blurry,**fx)
            S.sprite(S.figs[k,po],x,y,scale=s*big,anchor=(.5,1350/1400),rot=lean+j,**kw)
            a=math.radians(lean); hx=x+sin(a)*1010*s; S.sprite(S.heads[k,l],hx,y-cos(a)*1010*s,scale=s*(.71 if l=='smile' else .80 if l=='us' else 1.42),rot=lean*2.2+(9 if l.endswith('l') else -9 if l.endswith('r') else 0)*(l[0]=='d')+j*2,**kw)
    return g
STEN=[(-690,-60,64,-250,0,-8),(-745,30,60,-250,1,12),(-700,120,56,-250,3,-4),(-760,200,62,-250,4,6),(-110,-176,46,1400,0,8)]
def stencils(S,zs):
    for x,y,h,z,i,r in STEN:
        if z in zs and not(z==1400 and getattr(S,'last',0)): S.sprite(S.sten[i],x,y,h=h*1.35,rot=r,z=z,blend='mul',emit=1.5)
# ---- light in the air ----
SHAFT='''uniform vec2 A,B; uniform float K; uniform float TT; uniform float W0,W1;
vec4 image(vec2 p){ vec2 d=B-A; float L=length(d); d/=L; vec2 q=p-A; float u=dot(q,d)/L; float v=dot(q,vec2(-d.y,d.x)); float w=mix(W0,W1,u); float e=v/w; float s=exp(-e*e*1.6)*smoothstep(-.04,.10,u)*smoothstep(1.35,.35,u);
 float n=.62+.5*fbm(vec2(e*3.1,u*.5+3.))+.30*(fbm(p*2.2+vec2(TT*.05,-TT*.03))-.5); vec3 c=mix(vec3(.50,.78,.74),vec3(.30,.52,.55),u); float a=s*n*K; return vec4(c*a/max(a,1e-3),a); }'''
def shaft(S,k):
    if k<.01: return
    ax,ay=S.project(-232,-330,1400); bx,by=S.project(20,430,0); f=(S.project(100,0,700)[0]-S.project(0,0,700)[0])/100
    S.shader(SHAFT,dict(A=(ax/540,-ay/540),B=(bx/540,-by/540),K=.31*k,TT=float(tw(S.T)),W0=.20*f,W1=.44*f),blend='add',res=.5)
def motes(S,t,kc,kg,rc):
    r=np.random.RandomState(2); n=150; T=tw(t)-.5*getattr(S,'last',0); x=r.uniform(-420,330,n); y0=r.uniform(-330,430,n); z=r.uniform(-250,900,n); ph=r.uniform(0,6.28,n); lift=max(0,t-8.5); y=y0+14*np.sin(T*.35+ph)+T*r.uniform(1,5,n)-lift*r.uniform(8,60,n)*smooth(lift/2); x=x+16*np.sin(T*.23+ph*2)
    b=.35+.65*np.sin(T*r.uniform(.4,1.1,n)+ph)**2; d=np.hypot(x-rc[0],y-rc[1]); g=np.clip(1.2-d/420,0,1)*kg
    for lo,hi in((-300,0),(0,400),(400,900)):
        m=(z>=lo)&(z<hi); S.points(np.stack([x,y],1)[m],r.uniform(2.0,4.6,n)[m],np.stack([.55*kc*b+1.6*g*b,.75*kc*b+1.05*g*b,.70*kc*b+.40*g*b,np.full(n,.55)],1)[m],z=(lo+hi)/2,blend='add')
RING='''uniform vec2 CC; uniform float RD,PX,A0,PR,K,HD,DR;
vec4 image(vec2 p){ vec2 q=p-CC; float r=length(q); float a=atan(q.y,q.x); float da=mod(DR*(a-A0),6.2831853); float on=PR>=1.?1.:smoothstep(PR*6.2831853+.004,PR*6.2831853-.004,da)*step(.0001,PR);
 float hw=fbm(vec2(cos(a),sin(a))*2.6+1.7); float gap=smoothstep(.36,.47,fbm(vec2(cos(a),sin(a))*RD/PX*.05+vec2(r/PX*.06,4.))); float d=abs(r-RD+PX*(hw-.5)*1.1); float core; float halo=exp(-d/(PX*7.))*.34+exp(-d/(PX*30.))*.10; float lf=fbm(vec2(cos(a),sin(a))*RD/PX*.045+3.); float fk=smoothstep(.62,.80,fbm(vec2(cos(a),sin(a))*RD/PX*.16+vec2(r/PX*.10,9.))); core=smoothstep(PX*(.55+1.5*hw*lf+.45*lf),PX*(.10+.95*hw*lf),d)*(.50+.80*lf)*(.42+.58*gap); float dust=fk*smoothstep(PX*5.5,PX*1.2,d)*.55; float k=(core*2.7+dust+halo*.62)*on;
 vec3 c=mix(vec3(1.,.54,.13),mix(vec3(1.,.76,.32),vec3(1.,.93,.70),lf),clamp(core+dust,0.,1.)); vec3 o=c*k*K; 
 if(HD>0.){ float h=A0+DR*PR*6.2831853; vec2 e=CC+RD*vec2(cos(h),sin(h)); float l=length(p-e); o+=HD*(vec3(1.,.86,.5)*(smoothstep(PX*3.6,0.,l)*3.+exp(-l/(PX*9.))*.7)); }
 float m=max(max(o.r,o.g),max(o.b,1e-4)); return vec4(o/m,1.)*vec4(vec3(m),1.); }'''
def ring(S,cx,cy,r,pr=1.,k=1.,head=0.,z=0,a0=0.,px=None,dr=1.):
    x,y=S.project(cx,cy,z); f=(S.project(cx+100,cy,z)[0]-x)/100; S.shader(RING,dict(CC=(x/540,-y/540),RD=r*f/540,PX=(px or max(1.7,min(2.6,.95*f)))/540,A0=float(a0),PR=float(pr),K=float(k),HD=float(head),DR=float(dr)),blend='add')
DISC='uniform vec2 CC; uniform float RD,K,ED; vec4 image(vec2 p){ float r=length(p-CC)/RD; float n=fbm(p*3.+7.); float a=K*(.90-.42*smoothstep(.1,1.,r*r)+.12*(n-.5))*smoothstep(1.,ED,r); return vec4(mix(vec3(.012,.030,.042),vec3(.07,.035,.010),smoothstep(.55,1.,r)),clamp(a,0.,1.)); }'
def night(S,cx,cy,r,k,z=0,ed=.985):
    """inside the ring the room goes dark, so the Fool shines"""
    if k<.01: return
    x,y=S.project(cx,cy,z); f=(S.project(cx+100,cy,z)[0]-x)/100; S.shader(DISC,dict(CC=(x/540,-y/540),RD=r*f/540,K=float(k),ED=float(ed)))
def star(S,x,y,s,k,z=0):
    S.points([[x,y],[x,y]],[[s*2.6,s*2.6],[s,s]],[(1.0*k*.35,.60*k*.35,.20*k*.35,1),(1.5*k,1.05*k,.5*k,1)],z=z,blend='add')
# ---- compass ----
def compass(S,x,y,L,rot,t,op=0.,z=0,**fx):
    """x,y = the joint. rot 0 hangs points down, 180 stands points up"""
    s=L/2660; a=math.radians(rot); vx,vy=16-871,2575-52; fx_,fy_=x+s*(vx*cos(a)-vy*sin(a)),y+s*(vx*sin(a)+vy*cos(a)); S.comp.draw(fx_,fy_,L,t=t,rot=rot,pose=dict(legB=op),jitter=0,z=z,**fx); return fx_,fy_
# the glowing leg is the pen. It swings out of the stone fist round its own tip, plants the other leg in the middle, and walks the circle
OPEN=-8.5; CT=(1.02,.86,.66)
def legs(op=0.): a=math.radians(op); k=CL/2660; return np.array([-855.,2523.])*k,np.array([855*cos(a)-2523*sin(a),855*sin(a)+2523*cos(a)])*k
def turn(v,deg): a=math.radians(deg); return np.array([v[0]*cos(a)-v[1]*sin(a),v[0]*sin(a)+v[1]*cos(a)])
T_PEN=(8.875,10.3)
def pen(t): u=prog(t,*T_PEN); return -.035*math.sin(pi*u/.2) if u<.2 else ease_in((u-.2)/.8,2.3)
def jolt(t): return 0. if t<10.3 else math.exp(-(t-10.3)*8)*sin((t-10.3)*62)
def drawing_compass(t):
    """joint x,y, rot, opening while it works (8.5 to 10.875)"""
    A,B=legs(OPEN); ch=math.degrees(math.atan2(*(B-A)[::-1])); f0=math.degrees(math.atan2(TY-RC[1],TX-RC[0])); r0=f0-ch
    if t<T_PEN[0]:
        u=pick(step(t),[(8.5,.03),(8.625,.16),(8.75,.62),(8.875,1.)]); op=OPEN*u; _,B=legs(op); r=lerp(CROT,r0,u); J=np.array([TX,TY])-turn(B,r); return J[0],J[1],r,op
    if t>=T_PEN[1]: r=r0+50*ramp(t,10.4,10.7); J=np.array([TX,TY])-turn(B,r); return J[0],J[1],r,OPEN      # done: it lifts the middle leg out and leans on the stone
# ---- the Fool ----
FH=184.
TOUCH=dict(torso=12,head=-24,armL=154,foreL=15,armR=-34,foreR=-24,legL=3,shinL=0,legR=-24,shinR=52,crest=-16); TSQ=1.11
HOP=[-88.8,138.5]    # toe on the knuckle, open hand on the compass tip
SOLE=((95,785),(270,935),(500,893))    # ball, middle, heel of the standing shoe, in shin px (see bake_fool.py)
def soles(S,pose,flip,x=0.,y=0.,sq=1.):
    M=S.fool.solve(x,y,FH,pose,flip,squash=sq,jitter=0); return [[S.fool.point(M,k,*q) for q in SOLE] for k in('shinLF','shinRF')]
def flatpose(p): return dict(p,shinLF=p.get('shinL',0),shinRF=p.get('shinR',0))
def path(S,name,p0,p1,fn,xend,flip):
    """walk without sliding: the foot that carries him stays where it is"""
    n=int(round((p1-p0)*8)); X=[0.]; prev=None; sg=1 if flip else -1
    for i in range(n+1):
        q=soles(S,flatpose(fn(p0+i/8)),flip); k=int(max(q[1],key=lambda v:v[1])[1]>max(q[0],key=lambda v:v[1])[1]); c=[sum(v[0] for v in f)/3 for f in q]
        if prev: X.append(X[-1]+sg*max(0.,min(34.,sg*(prev[k]-c[k]))))
        prev=c
    d=xend-X[-1]; S.paths[name]=[v+d for v in X]; return S.paths[name]
def on(S,name,p,p0): v=S.paths[name]; return v[max(0,min(len(v)-1,int(round((p-p0)*8))))]
def paths(S):
    """steps are measured with the real puppet, so no foot slides"""
    S.paths={}; path(S,'in',WALK0,WALK1,tiptoe,-425.,True)
WALK0,WALK1=.625,1.75      # he waits in the dark, then nine poses
def tiptoe(p,d=1,sp=1.):
    """high knees, soft feet: four clear poses to a step. d=-1 walks backwards"""
    i=int(math.floor(d*p*8*sp+1e-6))%8; L=[(42,-52,-20,4),(50,-30,-28,10),(36,-6,-16,4),(26,-6,-2,-3)]; a=L[i%4]; b=dict(legL=a[0],shinL=a[1],legR=a[2],shinR=a[3]) if i<4 else dict(legR=a[0],shinR=a[1],legL=a[2],shinL=a[3]); return dict(b,torso=7,head=-5,armL=30+6*(i%2),foreL=44,armR=-12,foreR=-26,crest=6*(1 if i%2 else -1))
def light_at(t,x,y):
    kc,kg=kcold(t),kgold(t); lx,ly=(CJ[0]-20,CJ[1]-60) if t<10 else RC; d=math.hypot(x-lx,y-ly)/(rgold(t)*.8); g=kg*1/(1+d*d)**1.1; c=kc*(keys(t,[(0,1.62),(6.5,1.70),(7.2,1.08)])+.10*math.exp(-((x+120)/380)**2)); g=1.9*g/(1+.85*g); e=ramp(t,9.6,10.6,1.,.78); return tuple(e*(c*a+g*b) for a,b in zip((.50,.70,.68),(1.06,.84,.60)))
DAY='''uniform sampler2D FT; uniform vec2 LD,PC; uniform float DW,PS,RK,GX,EK; uniform vec3 LT,SD;
float al(vec2 p){ return texture(FT,vec2(p.x*R.y/R.x,p.y)*.5+.5).a; }
vec4 image(vec2 p){ vec4 c=texture(FT,v); if(c.a<.004) return vec4(0); float s=0.; for(int i=1;i<=8;i++) s+=al(p-LD*DW*float(i)/8.); s=mix(1.,s/8.,EK); float g=smoothstep(-1.,1.,.45*dot(p-PC,LD)/PS+.75*(p.x-PC.x)/GX-.24); float m=smoothstep(.30,1.,s)*(.06+.94*g); float e=1.-al(p+LD*DW*.16);
 return vec4(c.rgb/c.a*(mix(SD,LT,m)+LT*RK*e*(.4+.6*g)),c.a); }'''
def daylight(S,fn,x,y,h,lt,sd,ld=(.62,.78),dw=.075,rk=.35,gx=.145,ek=1.,cast=None):
    """a whole puppet under one light: lit from the hole in the roof, dark on the far side, with a real shadow on the floor. cast=(foot x, foot y, along x, along y, strength)"""
    px,py=S.project(x,y); f=S.project(x+100,y)[0]/100-px/100; n=math.hypot(*ld); ld=(ld[0]/n,ld[1]/n)
    with S.group(keep=True) as g: r=fn()
    if cast:
        cx,cy,kx,ky,k=cast; qx,qy=S.project(cx,cy); hs=np.linspace(-.05,1.22,16)*h*f; xs=np.linspace(-1.,1.,11)*h*f; uv=np.array([[((qx+a+960)/1920,1-(qy-b+540)/1080) for a in xs] for b in hs])
        for i in range(9): j=(i-4)/4; S.mesh(g['tex'],np.array([[(qx+a-b*kx*(1+.05*j),qy+b*ky*(1+.28*j)) for a in xs] for b in hs]),uv=uv,tint=(0,0,0),opacity=k,screen=True)
    S.shader(DAY,dict(FT=g['tex'],LD=ld,PC=(px/540,-(py-h*.5*f)/540),DW=dw*h*f/540,PS=h*.46*f/540,RK=float(rk),GX=gx*h*f/540,EK=float(ek),LT=tuple(float(c) for c in lt),SD=tuple(float(c) for c in sd))); return r
def draw_fool(S,t,st=None,z=0,**kw):
    f=dict(st or S.ST); x,y,pose,flip=f.pop('x'),f.pop('y'),f.pop('pose'),f.pop('flip'); tint=light_at(t,x,y-80); fr=8.<=t<8.5; sq=f.get('squash',1.); gy=y
    if f.pop('flat',False): pose=flatpose(pose); f['show']=tuple(f.get('show',('marotte',)))+('flat',); y=y+1-(max(v[1] for g in soles(S,pose,flip,x,y,sq) for v in g)-y)
    p=step(t)
    if f.pop('bare',False): f['show']=tuple(f.get('show',('marotte',)))+('openL',); pose=dict(pose,foreLo=pose.get('foreL',0))
    f.setdefault('show',('marotte',)); k=dict(t=getattr(S,'PT',None) or S.T,pose=pose,flip=flip,z=z,seed=4,sharp=.3,shadow=.45,shadow_off=(3,6),shadow_blur=8,rim=0.,sat=ramp(t,8.8,10.2,.74,1.),**f); k.update(kw)
    if t<T0:
        k.update(shadow=0.,sat=.86); flat='flat' in k['show']; fx_=x; near=t<5.5
        M=daylight(S,lambda:S.fool.draw(x,y,FH,**k),x,y,FH,tuple(a*b*getattr(S,'lift',1.) for a,b in zip(tint,(1.86,1.66,1.30))),tuple(a*b*getattr(S,'lift',1.)**3 for a,b in zip(tint,(.12,.21,.24))),cast=(x,gy-3,.56,.26,.21) if flat and near else None); return x,y,M,k
    lf=getattr(S,'lift',1.); M=S.FM=S.fool.draw(x,y,FH,tint=tuple(lf*c for c in tint),parts_fx=eyefx(f.get('face')),**k); 
    c=.62*kcold(t)*ramp(t,9,10,1,.0)
    if c>.02: k3={a:b for a,b in k.items() if not a.startswith('shadow') and a!='rim'}; solid(S,lamp(S,x-34,y-FH*1.02,46,pw=1.7),lambda:S.fool.draw(x,y,FH,tint=(.72*c,1.0*c,.94*c),**k3))
    return x,y,M,k
def eyefx(face): return {'eyes':dict(emit=.45)} if face in('power','mad','blank','cruel') else None
def rock(S,x,y,i,s,rot,tint,z=0): S.sprite(S.peb[i],x,y,h=s,rot=rot,tint=tint,z=z,shadow=.3,shadow_off=(2,4),shadow_blur=5)
PEB=[(rnds(-196,-60,'px',i),i%4,rnds(5,15,'ps',i),rnds(8.5,9.6,'pt',i),rnds(-1,1,'pv',i),rnds(.5,1.15,'ph',i),rnd('pb',i)) for i in range(34)]
def ledge(x): return float(np.interp(x,[-200,-185,-160,-135,-128,-110,-90,-66,-54,-40,-14,10],[240,214,204,212,166,142,136,146,76,46,35,40]))
def pebbles(S,t,front):
    p=step(t); T=p
    for i,(x,k,s,t0,v,h,b) in enumerate(PEB):
        if (b>.45)!=front or t<t0: continue      # a chip is seen when it breaks off, not before
        y=ledge(x)-s*.3; u=max(0,T-t0) if t>=8.5 else 0; up=230*h*smooth(u/3.6)+4*u; xx=x+v*34*smooth(u/3)+5*sin(u*1.3+i); yy=y-up+3*sin(u*1.7+i); c=light_at(t,xx,yy); rock(S,xx,yy,k,s,(rnd(i,'r')*360+u*v*70),tuple((.42+.62*smooth(u))*a*b for a,b in zip(c,(1.,1-.22*min(u,1),1-.52*min(u,1)))),z=-8 if front else 6)
def scene_set(S,t,hold=None,blurry=None,fpos=None,only_back=False,cg=None):
    """everything behind the actors. returns the masks"""
    blurry=SOFT if blurry is None else blurry
    kc,kg=kcold(t),kgold(t); lx,ly=(CJ[0]-20,CJ[1]-60) if t<9 else (lerp(CJ[0]-20,RC[0],smooth(prog(t,9,10.3))),lerp(CJ[1]-60,RC[1],smooth(prog(t,9,10.3)))); R=rgold(t)
    m0=lamp(S,lx,ly,R*.95,z=500); m1=lamp(S,lx,ly,R*.85); px,py=-1013.8,-653.3; k=dict(anchor=(0,0),scale=.66,sharp=blurry); fp=fpos or (S.ST['x'],S.ST['y']-100)
    lit(S,'inner',px,py,kc*1.35,kg*.95,m0,z=1400,**k); stencils(S,() if getattr(S,'nofig',0) else (1400,)); figures(S,t,(1400,),fp,blurry=blurry)
    if not only_back: shaft(S,kc)
    wr=1. if only_back or t<9.2 else .75 if getattr(S,'floor',0) else ramp(t,9.2,10.6,1.,.34)      # once the ring is lit the right side sinks into the dark: no lit wall draws the shape of the finger
    lit(S,'right',px,py,kc*1.45*(.4+.6*wr),kg*1.25*wr,m0,z=200,shadow_col=(.004,.007,.008),shadow=.95,shadow_blur=80,shadow_off=(-58,8),**k); 
    if kc>.3: S.sprite(S.right_c,px,py,z=200,tint=(.62*kc,.80*kc,.78*kc),blend='add',mask=lamp(S,330,-60,210,z=200),**k)
    if t>9.2: S.sprite(S.right_a,px,py,z=200,tint=tuple(1.5*wr*kg*ramp(t,9.2,10.5)*g for g in GOLD),blend='add',mask=lamp(S,RC[0]+150,RC[1]+120,210,z=200),**k)
    return m0,m1,kc,kg
def hand_c(S,kc,kg,m,front=False): lit(S,'handf' if front else 'hand',-192.9,-214.1,kc*1.25,kg*1.35,m,anchor=(0,0),scale=.28,**({} if front else dict(shadow=.55,shadow_blur=30,shadow_off=(-14,10))))
def stage(S,t,actor=True):
    m0,m1,kc,kg=scene_set(S,t); frz=8<=t<8.5
    lit(S,'root2',610,-690,kc*.9,kg*.5,m0,z=120,anchor=(.5,0),scale=.62,flip=True,shadow=.5,shadow_blur=24)
    ground(S,kc*1.7,kg*(1.9 if getattr(S,'floor',0) else 1),lamp(S,-330,430,520,pw=1.6) if getattr(S,'floor',0) else m1)
    if t<T0:
        with S.group(mask=lamp(S,-440,468,215,pw=2.2),blend='add'): ground_mesh(S,S.ground_c,(.55*kc,.62*kc,.60*kc))
        S.points([[-490,474],[-520,462]],[[1000,250],[620,120]],[(.105*kc,.180*kc,.164*kc,1),(.075*kc,.125*kc,.112*kc,1)],blend='add')      # daylight from the roof lies on the floor where he walks
    lit(S,'col1',-556,424,kc*1.3,kg*.8,m1,z=230,anchor=(.5,1),scale=.40,shadow=.5,shadow_blur=20,shadow_off=(-8,8)); shade(S,-556,424,130,14,.7,z=230)
    shade(S,560,443,190,18,.8,z=60); lit(S,'col2',560,446,kc*1.3,kg*.8,m1,z=60,anchor=(.5,1),scale=.46,shadow=.5,shadow_blur=20)
    shade(S,20,446,470,26,.85); hs=1. if t<8.9 else .80 if getattr(S,'floor',0) else ramp(t,8.9,9.9,1.,.07) if t<17 else .30; 0 if getattr(S,'last',0) else hand_c(S,kc*(.22+.78*hs)*(FLIT if getattr(S,'floor',0) else 1),kg*hs,m1)      # last shot: the hand has sunk into the dark, one finger alone at the edge was misread
    if getattr(S,'floor',0): S.sprite(S.hand_c,-192.9,-214.1,anchor=(0,0),scale=.28,sharp=SOFT,tint=tuple(NAILS*c for c in (1.,.98,.86)),blend='add',mask=lamp(S,15,325,150,pw=1.8))      # a pool of light on the folded fingers and their nails
    # compass in the stone hand, until it lets go
    if t<8.5:
        cx,cy=CJ; r=CROT; compass(S,cx,cy,CL,r,t,op=0,opacity=ramp(t,.04,.5,0,1),tint=tuple(a*ramp(t,.08,1.1,.05,1) for a in (.98,.88,.66)),contrast=1.2,emit=.12,shadow=.5)
        hand_c(S,kc,kg,m1,front=True)
    shade(S,-240,446,190,18,.8); lit(S,'block',-240,452,kc*1.5,kg*.9,m1,anchor=(.5,1),scale=.50,shadow=.5,shadow_blur=14); lit(S,'drum',-318,458,kc*1.4,kg*.9,m1,z=-10,anchor=(.5,1),scale=.36,rot=-8,shadow=.4)
    if 0: lit(S,'root1',62,-352,kc*.5,kg*.16,m1,z=-40,anchor=(.5,0),scale=.30,shadow=.6,shadow_blur=16,shadow_off=(-10,8)); lit(S,'root1',126,-352,kc*.4,kg*.10,m1,z=-60,anchor=(.5,0),scale=.24,flip=True,shadow=.5,shadow_blur=16)      # roots hang across the dark finger
    drops(S,t); pebbles(S,t,False)
    rr=RR*tight(t)
    if t>8.8: night(S,*RC,rr*(1 if t>=10.3 else 1.12),.92*ramp(t,8.8,9.7)*(ramp(t,10.0,10.35,.35,1.) if getattr(S,'floor',0) else 1.),ed=.985 if t>=10.3 else .45)
    if t>=18.7:      # inside the line the child has no colour left: the lamp goes out
        x_,y_=S.project(*RC); f_=(S.project(RC[0]+100,RC[1])[0]-x_)/100
        with S.group(keep=True) as gm: S.shader(INSIDE,dict(CC=(x_/540,-y_/540),RD=rr*f_/540))
        a_=1-.25*smooth(prog(t,PK1,19.8)); g_=figures(S,t,(1400,),(RC[0],RC[1]-50),only='e',gk=dict(keep=True),lum=0.,blurry=0.,sat=0.,flat=.10,flatcol=(.62,.59,.52),tint=(1.66*a_,1.50*a_,1.22*a_)); S.layer(g_,mask=gm['tex'])
    if True:
        st=S.ST
        if st.get('flat'): (shade(S,st['x']+(6 if st['flip'] else -6),st['y']+1,84,9,.95),shade(S,st['x'],st['y']+1,34,5,.9)) if t<5.5 else shade(S,st['x'],st['y']+2,30,5,.8)
        x,y,M,k=draw_fool(S,t,st)
        if t>=17:      # his eyes are still rings of gold, however small he is
            for ex in(145,458) if t>=19.25 else (): star(S,*S.fool.point(M,'eyes',ex,163),4.5,.22)
        if kg>.2 and t>6.4:      # gold on the side that faces the light
            mm=lamp(S,CJ[0]-20,CJ[1]-70,60) if t<9.5 else lamp(S,RC[0],RC[1]+20,RR*1.2,pw=1.)
            k2={a:b for a,b in k.items() if not a.startswith('shadow') and a!='rim'}; solid(S,mm,lambda:S.fool.draw(x,y,FH,tint=tuple((.30*min(kg,.7) if t<9.5 else .05)*g for g in GOLD),**k2))
    if t>=17: marotte(S,t,-330,462,96,face='worry')
    pebbles(S,t,True)
    a0=math.atan2(-(tipxy()[1]-RC[1]),tipxy()[0]-RC[0]); 
    if t<8.5: star(S,*tipxy(),keys(t,[(0,64),(1.6,17)])+4*sin(tw(t)*4)+(13 if t>=8 else 0),keys(t,[(0,1.),(1.6,.8)])+(.7 if t>=8 else 0)); 
    elif t<T_PEN[0]: pass
    else:
        fl=getattr(S,'floor',0); pr=S.PR if fl else 1.; ring(S,*RC,rr,pr=pr,k=keys(t,[(8.5,.95),(10.3,1.),(10.42,1.9),(11.0,1.05),(21,1.05)]),head=1. if fl and 0<pr<1 else 0,a0=S.A0 if fl else a0,dr=-1.,px=None if t<17 else 2.6*S.cam[3]**.7)
    shaft(S,0)
    lit(S,'cap',318,478,kc*1.1,kg*.6,m1,z=-120,anchor=(.5,1),scale=.62,rot=104,shadow=.5)
    lit(S,'left',-1013.8,-653.3,kc*1.35,kg*.55,m1,z=-250,anchor=(0,0),scale=.66,shadow=.7,shadow_blur=40,shadow_off=(14,6)); stencils(S,(-250,))
    lit(S,'root1',-905,-600,kc*.55,kg*.35,m1,z=-420,anchor=(.5,0),scale=.62,shadow=.5,shadow_blur=26); lit(S,'root1',905,-600,kc*.5,kg*.3,m1,z=-460,anchor=(.5,0),scale=.78,flip=True,shadow=.5,shadow_blur=26)
    motes(S,t,kc,kg if t>8.5 else kg*.4,RC if t>9 else (CJ[0]-20,CJ[1]-60))
DROPS=[(1.7,218,120),(4.35,218,120),(6.35,218,120),(7.5,218,120)]
def drops(S,t):
    """water from the roots. At the touch it hangs in the air; afterwards it falls up"""
    T=tw(t); xy=[]; up=0
    for t0,x,z in DROPS:
        u=T-t0
        if 0<u<1.05 and t<8: xy.append((x,-330+720*u*u))
    if t>=8: return
    if xy and t<11.8: q=np.array(xy,float); S.points(np.repeat(q,2,0),np.concatenate([np.array([[8,19],[3.4,8]])*(.62,1.25,.85)[i%3] for i in range(len(q))]),np.tile([[.55,.80,.78,.8],[1.5,1.6,1.4,1.]],(len(q),1)),z=120)
def tipxy():
    s=CL/2660; a=math.radians(CROT); vx,vy=855,2523; return CJ[0]+s*(vx*cos(a)-vy*sin(a)),CJ[1]+s*(vx*sin(a)+vy*cos(a))
TX,TY=tipxy()
def marotte(S,t,x,y,rot,h=None,face='shock',z=0,gain=1.,**fx):
    h=h or 104.; a=math.radians(rot); hh=h*.5; S.mar.draw(x-sin(a)*hh,y+cos(a)*hh,h,t=t,rot=rot,face=face,seed=9,tint=tuple(gain*c for c in light_at(t,x,y)),shadow=.45,z=z,**fx)
def tight(t):
    """last shot: the ring he has worn since it was drawn is squeezed tight, he shoves it outward with his whole body, and it takes the child in"""
    if t<17: return 1.
    if t<PK0: return 1-.0733*sum(ramp(t,a,a+.07) for a in(17.625,17.75,17.875))      # three squeezes; then the close shot
    v=1-.055*4+.13*smooth(prog(t,18.5,18.875))      # he pushes; the line crawls to the child's hands
    return v+.30*back_out(prog(t,18.875,19.09))-.21*smooth(prog(t,19.12,19.7))                          # it gives way, runs over the child, comes to rest
FEND={'a':(-514,60,222),'b':(-446,130,296),'c':(-370,102,236),'e':(-239.5,47.6,222)}      # last shot: x, foot, height. The child is nearer; the flower stands clear of the ring, the child is taken whole
def cam_wide(t):
    q=tw(t)+(.45*smooth(prog(t,5.4,6.5)) if t<T0 else 0)
    x=keys(q,[(0,TX),(.8,TX),(2.6,-330),(3.6,-318),(5.0,-296),(7.0,-84),(8.0,-118),(8.45,-126),(9.9,-300),(20.5,-306)]); q=tw(t); y=keys(q,[(0,TY+40),(.8,TY+40),(2.6,185),(5.0,185),(5.75,156),(7.0,14),(8.0,-4),(8.45,-8),(9.9,-104),(20.5,-108)]); z=keys(q,[(0,0),(.8,0),(2.6,690),(5.0,700),(5.75,690),(7.0,900),(8.0,955),(8.45,955),(9.9,1030),(20.5,1050)]); return x+3*jolt(t),y+9*jolt(t),z+26*jolt(t)
CLR=1800; PIN,EYE=(870,2504),(674,1789)      # length of the compass here; the point and the hole of the leg he touches, from the joint, in px of legB
def leg_pt(jx,jy,r,q,L=CLR): k=L/2660; v=turn((q[0]*k,q[1]*k),r); return jx+v[0],jy+v[1]
def solid(S,mask,fn):
    """gold light on a whole puppet at once, so that no joint shows through another"""
    with S.group(keep=True) as g: fn()
    S.layer(g,blend='add',mask=mask)
HANDP=(-128,-560); OFF=48; RARM=dict(foreRs=-68,handRs=2); MST=9
def motes_touch(S,q):
    r=np.random.RandomState(9); n=46; x=r.uniform(-500,960,n)+14*np.sin(q*.6+r.uniform(0,6,n)); y=((r.uniform(0,1100,n)+q*r.uniform(6,26,n))%1150)-575; d=np.hypot(x-560,y+160); g=np.clip(1.3-d/600,.08,1); S.points(np.stack([x,y],1),r.uniform(2.5,7,n),np.stack([1.2*g,.85*g,.42*g,r.uniform(.2,.7,n)],1),blend='add')
CA=(84,92,-125,-1); CB=(-70,-107,0,107); CH,CXY=3230,(-90,2790)
INKED="""uniform sampler2D FT; uniform vec2 CC; uniform float SR;
vec4 image(vec2 p){ vec2 q=(p-CC)/SR; if(dot(q,q)>4.) return vec4(0); vec4 c=texture(FT,v); if(c.a<.02) return vec4(0); vec3 k=c.rgb/max(c.a,.01); vec2 e=vec2(1.6)/vec2(R.x,R.y); vec4 a=texture(FT,v+vec2(e.x,0.)),b=texture(FT,v-vec2(e.x,0.)),f=texture(FT,v+vec2(0.,e.y)),g=texture(FT,v-vec2(0.,e.y));
 float ed=length(a.rgb-b.rgb)+length(f.rgb-g.rgb)+1.6*(abs(a.a-b.a)+abs(f.a-g.a)); float l=dot(k,vec3(.35,.45,.2)); float cool=smoothstep(-.12,.16,k.b-k.r+.10); vec3 lo=vec3(.17,.07,.30),mi=mix(vec3(.74,.25,.62),vec3(.36,.28,.84),cool),hi=mix(vec3(1.,.70,.80),vec3(.62,.90,.98),cool); float n=fbm(q*7.+3.); float h=smoothstep(.40,.62,abs(fract((q.x+q.y*.7+n*.10)*9.)-.5)*2.); 
 float w=l+(n-.5)*.22; vec3 o=mix(lo,mi,smoothstep(.10,.30,w)); o=mix(o,hi,smoothstep(.55,.85,w)); o=mix(o,lo,h*.55*smoothstep(.46,.20,w)); o*=.86+.30*n; o=mix(o,vec3(.09,.03,.14),smoothstep(.28,.75,ed)*.92); return vec4(o,c.a); }"""
def folded(S,t,x,y,size,op):
    """the outsider as the painters would fold it: flat washes of violet and pale blue, hatched shadow, a pen line on every fold. It still turns without a jerk"""
    with S.group(keep=True) as g: outsider(S,t,x,y,size,open=op)
    a,b=S.project(x,y); S.shader(INKED,dict(FT=g['tex'],CC=(a/540,-b/540),SR=(S.project(x+100,y)[0]-a)/100*size/540))
RCL=(150,430,900)
def motes_close(S,t):
    r=np.random.RandomState(6); n=70; x=r.uniform(-960,960,n)+20*np.sin(t*.5+r.uniform(0,6,n)); y=((r.uniform(0,1100,n)-(t-13)*r.uniform(30,110,n))%1150)-575; S.points(np.stack([x,y],1),r.uniform(3,11,n),np.stack([1.3*np.ones(n),.85*np.ones(n),.35*np.ones(n),r.uniform(.15,.7,n)],1),blend='add')
PX,PY,PH=-330.,846.,950.      # the child: x, foot, height, on the screen
FX,FY,FHH=-800.,900.,950.      # the flower beside it
PCX,PCY=905.,-30.             # the middle of the ring: he hangs in it, half out of the picture
def pline(t):
    """x of the line at the height of the middle: it crawls to the fingers, stops there, breaks through, slows on the face"""
    return keys(t,[(18.5,350),(18.86,266),(18.875,266),(19.0,-160,lambda u:u**.8),(19.21,-425,lambda u:u),(19.33,-590,lambda u:1-(1-u)**2),(19.625,-612)])
def pfigs(S,p,CHILD,FLOWER,which=('C','D'),**fx):
    for k,(bo,hd,ln,ti,dx),x0,y0,h0,hs in(('C',FLOWER,FX,FY,FHH,1.42),('D',CHILD,PX,PY,PH,1.60)):
        if k not in which: continue
        s=h0/1000; a=math.radians(ln); x=x0+dx; j=(rnd(k,p,1)-.5)*.6; S.sprite(S.pk[bo],x,y0,scale=s/2,anchor=(.5,1350/1400),rot=ln+j,**fx); S.sprite(S.pk[hd],x+sin(a)*1010*s,y0-cos(a)*1010*s,scale=s*hs/2,rot=ti+j*2,**fx)
def pflakes(S,t):
    """its colour comes off at the line and falls"""
    r=np.random.RandomState(5); n=150; u=r.uniform(0,1,n); x=np.where(u<.5,r.uniform(-300,150,n),PX+r.normal(0,85,n)); y=np.where(u<.5,60+r.normal(0,12,n),np.where(u<.8,-115+r.normal(0,80,n),r.uniform(60,420,n))); tt=np.linspace(18.875,19.4,64); xl=np.array([pline(q) for q in tt]); t0=np.interp(-x,-xl,tt); d=t-t0; ok=(d>0)&(d<.5)
    if ok.any(): x,y,d,z=x[ok],y[ok],d[ok],r.uniform(.6,1.4,n)[ok]; S.points(np.stack([x-190*d*z,y+60*d+620*d*d*z],1),10.*z*(1-d/.55),np.stack([1.5*np.ones_like(d),.42+.1*z,.13*np.ones_like(d),np.clip(1.6-3.2*d,0,1)],1))
A0,DR=-.64,1.      # the ring begins at the point of the Compass in his raised hand and runs upward with him
ALL=lambda po,hd,**k:{**{n:(('hold' if n in'ce' else po),hd) for n in'abce'},**k}      # the two smallest hold hands from the first picture to the moment the ring parts them
def back(a): return (a,0,0,-1,1)      # his head turned round
# ---- 0 to 2.75: the glint opens into the temple; the camera is at rest from 1.25; he tiptoes in out of the dark and stands. Four painted figures sleep hand in hand
def wide(S,t):
    s=t*1.25; p=step(t); k=lambda *v:keys(t,[(.2,v[0]),(1.25,v[1])]); S.camera(x=k(TX,-292),y=k(TY+40,172),z=k(0,770)); S.G=ALL('still','shut')
    if p<WALK1: S.ST=dict(flat=True,y=434,x=on(S,'in',max(p,WALK0),WALK0) if p>=.125 else -2900.,flip=True,pose=tiptoe(max(p,WALK0)),face='worry',swap={'eyes':'left'},mface='worry')
    else: S.ST=dict(flat=True,y=434,x=-425.,flip=True,pose=add(dict(torso=-4,head=-12,armL=26,foreL=40,armR=-14,foreR=-26,legL=6,legR=-8,crest=-8),dangle(p,max(0.,1.6-2.*(p-WALK1)))),face='worry',swap={'eyes':'left'},mface='worry')
    stage(S,s)
# ---- 2.75 to 8: he has nobody but her. Behind his back they open their eyes and all lean over to him. He looks round: they snap upright and look innocent. Then the smallest waves; he is seen, he waves back. The point of the Compass lights up in the dark and takes his head round; the child's smile goes, its hand sinks
EYES,LEAN,TURN1,FREEZE,WAVE,SEEN,ANSW,LIGHT,TURN2,SINK=3.375,3.75,4.25,4.375,4.75,5.125,5.25,6.5,6.875,7.25
MX,MH,MY=350.,2150.,2010.; MTX,MTY,MTL=770.,-330.,1500
def medium(S,t):
    p=step(t); s=3.; S.camera(x=-322,y=-16,z=1800); kc,kg=kcold(s),kgold(s); gl=ramp(t,LIGHT,LIGHT+.375)
    m0=lamp(S,CJ[0]-20,CJ[1]-60,rgold(s)*1.6,z=1400); k=dict(anchor=(0,0),scale=.66); lit(S,'inner',-1013.8,-653.3,kc*1.25,kg*(.95+.5*gl),m0,z=1400,**k); stencils(S,(1400,))
    S.G=ALL('still','shut' if p<EYES else 'd' if p<EYES+.25 else 'look' if p<FREEZE else 'd' if p<SEEN else 'look'); S.LN=pick(p,[(0,0.),(LEAN,3.),(LEAN+.125,7.),(FREEZE,-1.5),(FREEZE+.125,0.)])
    if WAVE<=p<SINK+.25: S.G['e']=(pick(p,[(WAVE,'wave1'),(WAVE+.25,'wave0'),(WAVE+.5,'wave2'),(WAVE+.75,'wave0'),(WAVE+1.,'wave2'),(WAVE+1.25,'wave1'),(SINK+.125,'wave0')]),'smile' if p<SINK else 'dr')
    elif p>=SINK+.25: S.G['e']=('hold','dr')
    S.fpx=(330,60); figures(S,s,(1400,),(0,0)); S.LN=0.
    if S.G['e'][0].startswith('wave'): figures(S,s,(1400,),(0,0),only='e',lum=.70)      # the waving hand in fresh colour
    S.fpx=None
    S.shader('vec4 image(vec2 p){ float d=smoothstep(-.1,-1.05,p.y)*.75+smoothstep(.9,1.9,abs(p.x+.2))*.55; return vec4(.004,.014,.018,clamp(d,0.,.92)); }',{})
    S.camera()
    if gl>.004:      # the Compass: not to be seen in the dark until its point lights up
        jx,jy=leg_pt(MTX,MTY,CROT,(-PIN[0],-PIN[1]),MTL); eye=leg_pt(jx,jy,CROT,EYE,MTL); S.points([[MTX,MTY]],[[1700,1700]],[(.42*gl,.26*gl,.09*gl,1)],blend='add'); relic(S,jx,jy,CROT,MTL,eye,lamp(S,MTX,MTY,60+330*gl,pw=1.3),1.1*gl,dim=gl)
    hug=dict(torso=6,armR=34,foreRs=-150,handRs=2,m_stick=100,m_head=-10); aw=dict(hug,torso=-2,armR=27,foreRs=-130,m_stick=99,m_head=-4); LH=lambda a,f,h:dict(armL=a,foreLh=f,h_=h); HB=(0,0,0,.50,1)
    a=beats(t,[dict(t=CB_,pose=dict(hug,**LH(-6,14,-100)),x=0,y=0),dict(t=TURN1,mv=3,pose=dict(aw,**LH(4,16,-100)),x=-8,y=0),dict(t=ANSW,mv=4,pose=dict(aw,torso=4,**LH(14,140,-100)),x=-10,y=-6),dict(t=TURN2,mv=4,pose=dict(aw,torso=1,armR=33,foreRs=-139,**LH(2,20,-100)),x=6,y=-10)],soft=.6)
    pose=a['pose']; w=pick(p,[(CB_,0),(ANSW+.5,-22),(ANSW+.75,10),(ANSW+1.,-22),(ANSW+1.25,0)]); pose['foreLh']+=w; pose['handLh']=(pose.pop('h_')+w*.3,0,0,-1,1); X,Y=MX+a['x'],MY+a['y']; f=dict(swap={'handLh':'open'},flip=False)
    f['face']='worry' if p<SEEN else 'delight' if p<TURN2 else 'wonder'
    if p<TURN1: f['swap']['eyes']='down'      # at her
    elif p<SEEN: f['swap']['eyes']='left'      # at them
    if p<TURN1: pose['head']=back(-14)
    elif p<TURN1+.125: pose['head']=HB
    elif p<TURN2: pose['head']=pick(p,[(TURN1,-6),(SEEN,4)])
    elif p<TURN2+.125: pose['head']=HB
    else: pose['head']=back(-10)
    kw=dict(t=t,pose=pose,seed=4,show=('marotte','gripS','reach'),mface='worry' if p<SEEN+.5 or p>=TURN2 else 'happy',**f)
    daylight(S,lambda:S.foolc.draw(X,Y,MH,**kw),X,Y-MH*.55,MH*.45,tuple(c*(1.22 if p>=SEEN else 1.10) for c in (.86,1.0,.95)),(.60,.70,.67),dw=.02,rk=.10,gx=.95,ek=.6)
    if gl>.01: solid(S,lamp(S,MTX-60,MTY+170,520,pw=1.3),lambda:S.foolc.draw(X,Y,MH,tint=tuple(.85*gl*g for g in (1.,.68,.32)),**kw)); S.points([[MTX,MTY],[MTX,MTY]],[[110*gl+30]*2,[34*gl+8]*2],[(.7*gl,.44*gl,.16*gl,1),(1.9*gl,1.5*gl,.85*gl,1)],blend='add')
# ---- 7.875 to 8.875: near enough to see him: he pulls himself up on the first stone finger, sets one foot on the next, stands; the light is before him, the child is on the wall right behind him
def climb(S,t):
    p=step(t); s=6.2; S.camera(x=-20,y=92,z=960); S.G=ALL('still','look')
    W=dict(face='wonder',mface='worry',flip=True); q=p-CC_
    if q<.25: S.ST=dict(W,x=-180.9,y=335.7,squash=.97,pose=dict(handLo=-14,torso=50,armL=40,foreL=-34,armR=-54,foreR=-20,legL=104,shinL=-98,legR=-8,shinR=-26,head=-46,crest=20),bare=True)
    elif q<.625: S.ST=dict(W,x=-150,y=206,flat=True,squash=1.04,pose=dict(torso=18,armL=104,foreL=16,armR=-22,foreR=-30,m_stick=24,legL=92,shinL=-84,legR=-10,shinR=6,head=-24,crest=10),bare=True)
    else:
        k=pick(q,[(0,0),(.625,.5),(.75,1.)]); S.ST=dict(W,x=-81,y=143,flat=True,pose=add(dict(torso=4,head=back(-8),armL=26,foreL=14,armR=lerp(-20,-56,k),foreR=lerp(-40,-62,k),legL=4,legR=-6,crest=-6),dangle(p,1. if q<.875 else .4))); S.ST['flip']=False; po=S.ST['pose']; po['m_stick']=26-4-po['armR']-po['foreR']
    S.lift=1.4 if q<.625 else 1.15; stage(S,s); S.lift=1.
# ---- 8.875 to 12.75, close: the hand that holds the Marotte reaches for the light; the child takes his other wrist, its fingers close round the sleeve; he looks back at it; he looks at the light; he leans away with his whole weight, both arms stretch, and he pulls himself free
GRAB,LOOK1,LOOK2,PULL=9.625,10.125,11.125,11.75; FREE=PULL+.5; CHX,CHY,CHS=-745.,560.,.80
HOLD=158.; TH,TY_=2150,1794.; TTX,TTY=790.,-200.
def reach_to(F,X,Y,H,pose,W,at=(98.,440.)):
    """angles of his left arm so that the cuff is at W on the screen, elbow down"""
    q=dict(pose,armL=0,foreLh=0); M=F.solve(X,Y,H,q,False,jitter=0); A=np.array; Sh=A(F.point(M,'armL',*F.parts['armL']['pivot'])); E0=A(F.point(M,'foreLh',*F.parts['foreLh']['pivot'])); W0=A(F.point(M,'foreLh',*at)); l1,l2=np.hypot(*(E0-Sh)),np.hypot(*(W0-E0)); D=A(W)-Sh; d=min(np.hypot(*D),(l1+l2)*.995); ang=lambda v:math.degrees(math.atan2(v[1],v[0]))
    b=math.degrees(math.acos(clamp((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1))); a1=ang(D)-b; E=Sh+l1*A([math.cos(math.radians(a1)),math.sin(math.radians(a1))]); Wt=Sh+D/max(1e-6,np.hypot(*D))*d; w=lambda v:(v+180)%360-180; aL=w(a1-ang(E0-Sh)); return dict(pose,armL=aL,foreLh=w(ang(Wt-E)-ang(W0-E0)-aL)),ang(Wt-E)
def tpose(p):
    N=lambda t,x,to,ar,fr,tl,W,hd,mv=3,**k:dict(t=t,mv=mv,x=x,wx=W[0],wy=W[1],hd=hd,pose=dict(torso=to,armR=ar,foreRh=fr,handRh=2,m_stick=tl-to-ar-fr-2),**k)
    a=beats(p,[N(8.,-60,-3,21,-145,-2,(-400,430),160),N(CD_,-25,3,-4,-138,2,(-420,400),160,mv=3),N(GRAB,-62,-3,4,-133,-3,(-404,300),156,mv=2),N(LOOK1,-66,-4,6,-133,-4,(-406,300),156),N(LOOK2,-48,-1,0,-136,0,(-404,300),156),N(PULL,112,12,-17,-138,4,(-412,334),168,mv=4,ant=False),N(FREE,122,9,-14,-140,4,(-60,560),170,mv=3,ant=False)],soft=.45); q=a['pose']; X=a['x']
    q['m_head']=-5; hb=(0,0,0,.50,1); q['head']=pick(p,[(8.,back(-8)),(GRAB,back(-4)),(LOOK1,hb),(LOOK1+.125,-2),(LOOK2,hb),(LOOK2+.125,back(-8)),(FREE,back(-12))])
    return q,('worry' if LOOK1<=p<LOOK2 else 'wonder'),({'eyes':'left'} if LOOK1<=p<LOOK2 else {}),X,(a['wx'],a['wy']),a['hd']
def touch(S,t):
    p=step(t); q=t; F=S.fool3; tx,ty=TTX,TTY; hot=.12+.22*smooth(prog(t,LOOK2,CE_)); kg=.74+.03*sin(q*5)+.5*hot; reach=640+160*hot
    r=CROT; jx,jy=leg_pt(tx,ty,r,(-PIN[0],-PIN[1])); ex,ey=leg_pt(jx,jy,r,EYE); wall=dict(anchor=(0,0),scale=.66,sharp=.6); far=lambda:S.camera(x=172-OFF,y=-52,z=2050); near=lambda:S.camera()
    far(); S.sprite(S.inner_c,-1013.8,-653.3,z=1400,tint=(.92,1.02,1.0),**wall); near(); ml=lamp(S,tx,ty,reach,pw=1.1); far(); S.sprite(S.inner_a,-1013.8,-653.3,z=1400,tint=tuple(.62*kg*g for g in GOLD),blend='add',mask=ml,**wall); near()
    S.shader('uniform float K; vec4 image(vec2 p){ float d=smoothstep(-.45,.45,p.x)*(.72+.14*smoothstep(.5,-.9,p.y)); d=max(d,smoothstep(-.55,-1.15,p.y)*.8); return vec4(.004,.012,.016,clamp(d*K,0.,.95)); }',dict(K=1.))
    far(); S.sprite(S.inner_a,-1013.8,-653.3,z=1400,tint=(.085,.135,.128),blend='add',mask=lamp(S,230,-60,620,z=1400,pw=1.5),**wall); near(); S.sprite(S.right_c,460,-20,scale=1.02,anchor=(2090/3070,860/1992),tint=(.30,.40,.38),blend='add',mask=lamp(S,430,-30,330,pw=2.),sharp=SOFT)
    # the stone hand is outside this frame: only a slice of one finger would show
    S.points([[tx,ty],[tx,ty]],[[760+500*hot]*2,[250+130*hot]*2],[(.10+.20*hot,.06+.12*hot,.02+.04*hot,1),(.13+.34*hot,.085+.22*hot,.03+.09*hot,1)],blend='add')
    # his pose, the wrist, and with it the child
    pose,face,sw,X,W,hd_=tpose(p); pose,fa=reach_to(F,X,TY_,TH,pose,W); held=GRAB<=p<FREE; pose['handLh']=(hd_-fa+233.4,12,6,-1,1) if p<FREE else (-100,0,0,-1,1)      # hd_: where his hand points; it hangs from the wrist
    G=(W[0]+HOLD*cos(math.radians(hd_)),W[1]+HOLD*sin(math.radians(hd_)))      # the place on his fingers that the child holds
    kw=dict(t=q,pose=pose,flip=False,seed=4,face=face,swap={**sw,'handLh':'open'},mface='worry',show=('reach','grip','marotte'),jitter=0)
    ln,cdx=pick(p,[(8.,(2,0)),(GRAB,(-3,0)),(PULL,(1,4)),(PULL+.125,(4,10)),(PULL+.25,(6,16)),(FREE,(-4,-6)),(FREE+.25,(0,0))]); a=math.radians(ln); cx=CHX+cdx; sc=CHS/2; hd=S.pk['hD_see'] if p<GRAB else S.pk['+hD_up'] if p<PULL else S.pk['hD_fear'] if p<FREE+.375 else S.pk['+hD_up']
    ct=dict(sharp=0,tint=(.90,1.0,.84)); gt=dict(sharp=0,tint=tuple(.34*kg*g for g in GOLD),blend='add',mask=lamp(S,tx-70,ty+50,reach*1.12,pw=1.15)); loc=lambda u,v:(cx+u*CHS*cos(a)-v*CHS*sin(a),CHY+v*CHS*cos(a)+u*CHS*sin(a)); sx,sy=loc(64,-792); hx,hy=loc(0,-1010)
    def two(im,x,y,sh=0.,**k): S.sprite(im,x,y,**k,**ct,**(dict(shadow=sh,shadow_off=(6,14),shadow_blur=12) if sh else {})); S.sprite(im,x,y,**k,**gt)
    def child(): two(S.c2['body'],cx,CHY,scale=sc,anchor=(.5,1350/1400),rot=ln); two(hd,hx,hy,scale=sc*1.62,rot=ln*1.2+(6 if held else 0))
    # the arm: shoulder, elbow, wrist; it leaves the wall in clear poses, rests before his sleeve, closes
    H0=np.array(W); REST=(-622,168)
    if p<GRAB: hw=pick(p,[(8.,REST),(GRAB-.5,(-560,60)),(GRAB-.375,(-540,190)),(GRAB-.25,(-540,290)),(GRAB-.125,(-546,340))]); bend=pick(p,[(8.,14),(GRAB-.5,-70),(GRAB-.375,-44),(GRAB-.25,-24),(GRAB-.125,-14)]); rh=pick(p,[(8.,84),(GRAB-.5,-40),(GRAB-.375,20),(GRAB-.25,52),(GRAB-.125,70)])
    elif held: hr=hd_+180; hw=(G[0]+82*sin(math.radians(hr)),G[1]-82*cos(math.radians(hr))); bend=0 if p>=PULL else -18; rh=90      # the wrist of the hand that holds: above his fingers
    else: hw=pick(p,[(FREE,(-470,280)),(FREE+.125,(-498,262)),(FREE+.375,(-508,280))]); bend=pick(p,[(FREE,-8),(FREE+.125,-26)]); rh=pick(p,[(FREE,40),(FREE+.125,28),(FREE+.375,36)])
    sh=0. if p<GRAB-.5 else .55; mx,my=(sx+hw[0])/2,(sy+hw[1])/2; dd=math.hypot(hw[0]-sx,hw[1]-sy); nx,ny=(hw[1]-sy)/dd,-(hw[0]-sx)/dd; el=(mx-nx*bend,my-ny*bend)
    def bone(A_,B_): d_=math.hypot(B_[0]-A_[0],B_[1]-A_[1]); two(S.c2['stick'],*A_,sh,scale=sc,sx=d_/(300*CHS),anchor=(30/360,.5),rot=math.degrees(math.atan2(B_[1]-A_[1],B_[0]-A_[0])))
    bone((sx,sy),el); child(); bone(el,hw)      # the upper arm comes out from behind its shoulder
    if held: two(S.c2['palm'],*G,.5,scale=sc*1.12,anchor=(.5,146/280),rot=hr)
    else: two(S.c2['open'],*hw,sh,scale=sc*(.80 if p<GRAB-.5 else 1.),anchor=(70/280,.5),rot=rh)
    relic(S,jx,jy,r,CLR,(ex,ey),lamp(S,tx,ty,230+90*hot,pw=1.2));
    F.draw(X,TY_,TH,parts_fx={'handLh':dict(tint=(.80,.76,.66))},tint=(.44,.59,.61),sat=.9,shadow=.6,shadow_blur=30,shadow_off=(-20,14),rim=.0,**kw); solid(S,lamp(S,tx-110,ty+60,reach*1.15,pw=1.1),lambda:F.draw(X,TY_,TH,tint=tuple(min(1.05,.90*kg+.14)*g for g in (1.,.70,.36)),**kw))
    if held: two(S.c2['fing'],*G,.6,scale=sc*1.12,anchor=(.5,124/240),rot=hr)
    S.points([[tx,ty],[tx,ty]],[[90+16*sin(q*4)+100*hot]*2,[24+34*hot]*2],[(.55+.5*hot,.36+.36*hot,.13+.14*hot,1),(1.5+.8*hot,1.2+.7*hot,.7+.5*hot,1)],blend='add'); motes_touch(S,q)
def relic(S,jx,jy,r,L,eye,mk,gain=1.,dim=1.):
    """the Compass, dead metal, gold where the light of its point reaches; the hole in its leg is shut like an eye"""
    kw=dict(t=8.,rot=r,pose=dict(legB=0),jitter=0); f=leg_pt(jx,jy,r,(-855,2523),L); e=.44*L/1800; S.comp.draw(*f,L,tint=(.42*dim,.42*dim,.38*dim),contrast=1.15,shadow=.5*dim,**kw); S.sprite(S.eyes[0],*eye,scale=e,rot=24,tint=(.86*dim,.80*dim,.66*dim),shadow=.4*dim,shadow_blur=8)
    def metal(): S.comp.draw(*f,L,tint=tuple(gain*c for c in (1.,.74,.38)),**kw); S.sprite(S.eyes[0],*eye,scale=e,rot=24,tint=(1.,.80,.46))
    solid(S,mk,metal)
# ---- 12.75 to 16.5: the same hand and nothing else. The fingers loosen; she takes fright; the palm is open, only the thumb still lies on her: held; the thumb lifts and she falls; the empty palm, held; it closes round the Compass
HOPEN,HSCARE,HPALM,HFALL,HGO,HSHUT=13.25,13.375,13.5,14.5,15.75,16.
LEGA=math.radians(180-CROT+15.3); GRIP=60.      # lean of the leg he takes; how far below its eye the fist sits (the eye is inside the fist, gold above and below)
def hand(S,t):
    p=step(t); S.camera(x=172-OFF+130,y=-52,z=2050); wall=dict(anchor=(0,0),scale=.66,sharp=.6); S.sprite(S.inner_c,-1013.8,-653.3,z=1400,tint=(.40,.50,.50),**wall); S.camera()
    on_=ramp(t,HSHUT+.04,HSHUT+.3); L=2350; lx,ly=250.,150.; r=CROT; tx,ty=0.,-570.; jx,jy=leg_pt(tx,ty,r,(-PIN[0],-PIN[1]),L); k=(ly-ty)/max(1,jy-ty); lx=tx+(jx-tx)*k
    gl=.55+.03*sin(t*5)+.42*on_; S.shader('vec4 image(vec2 p){ return vec4(.004,.012,.016,.45); }',{}); S.points([[lx+30,ly-40],[lx+30,ly-40]],[[1500,1500],[620,620]],[(.20*gl,.12*gl,.045*gl,1),(.16*gl,.10*gl,.035*gl,1)],blend='add')
    relic(S,jx,jy,r,L,leg_pt(jx,jy,r,EYE,L),lamp(S,lx,ly,520,pw=1.2),1.+.5*on_)
    st=pick(p,[(CE_,'fist'),(HOPEN,'half'),(HPALM,'palm'),(HFALL,'open'),(HSHUT,'half'),(HSHUT+.125,'fist')]); ex,ey=leg_pt(jx,jy,r,EYE,L); gx,gy=ex+GRIP*sin(LEGA),ey+GRIP*cos(LEGA); hx=pick(p,[(CE_,-250),(HGO,-264),(HGO+.125,20),(HSHUT,gx-4),(HSHUT+.125,gx)]); hy=pick(p,[(CE_,230),(HOPEN,236),(HGO,234),(HGO+.125,150),(HSHUT,gy+4),(HSHUT+.125,gy)])
    ha=pick(p,[(CE_,0),(HGO+.125,-14),(HSHUT,-math.degrees(LEGA))]); ca,sa=cos(math.radians(ha)),sin(math.radians(ha))      # the hand turns with the leg it takes: the gold lies straight across the fist, as her stick did
    u=0 if p<HSCARE else 12 if p<HPALM else 26 if p<HPALM+.5 else 46 if p<HFALL else [110,250,500,950,1700,2600][int(clamp(round((p-HFALL)*8),0,5))]; HS=.60; litf=lambda c:tuple(min(c,.78)*g for g in (1.,.80,.54)); m=lamp(S,lx-60,ly,620,pw=1.05)
    def arm(**fx): S.sprite(S.sleeve,hx-268*ca+118*sa,hy-268*sa-118*ca,scale=1.55,sy=1.75,rot=-78+ha,anchor=(.5,.965),edge=.9,**fx)
    def lay_(n): return lambda **fx: S.sprite(S.rh[n],hx,hy,scale=HS,rot=ha,anchor=((350+20)*2/1600,(258+100)*2/1280),edge=.5,**fx)
    palm=lay_(st)
    def both(f): f(tint=(.40,.50,.50),shadow=.5,shadow_blur=26,shadow_off=(-10,18)); solid(S,m,lambda:f(tint=litf(.62+.45*gl)))
    if on_>0: S.points([[gx,gy],[gx,gy]],[[1000*on_,1000*on_],[620,620]],[(.24*on_,.15*on_,.055*on_,1),(.20*on_,.125*on_,.045*on_,1)],blend='add')      # the light comes round the fist from behind, so its lines stay readable
    def her():
        if u<2000: K=dict(t=t if p<HSCARE or p>=HFALL else HSCARE,rot=pick(p,[(CE_,0),(HSCARE,2),(HFALL+.125,4),(HFALL+.25,6)]),pose=dict(head=-4),face='worry' if p<HSCARE else 'shock',swap={'eyes':'left'} if p<HSCARE else {},seed=9); H=3000.; y0=hy+u; [S.mar.draw(hx+6,y0+HER,H,**K,tint=(.60,.66,.62),shadow=.5,shadow_blur=20,shadow_off=(-8,14)),solid(S,m,lambda:S.mar.draw(hx+6,y0+HER,H,**K,tint=litf(.92+.45*gl)))]
    def thumb(**fx): S.sprite(S.rh['thumb'],hx,hy,scale=HS,anchor=((350+20)*2/1600,(258+100)*2/1280),edge=.5,**fx)
    if st=='palm': both(palm); her(); both(thumb); both(arm)
    elif st=='open': both(palm); her(); both(arm)
    elif st=='half' and p>=HGO: both(lay_('hpalm')); relic_front(S,jx,jy,r,L,lx,ly,gl); both(lay_('hfing')); both(arm)      # palm, gold, fingers
    else: her(); both(palm); both(arm)
    if st=='open' and p>=HGO: relic_front(S,jx,jy,r,L,lx,ly,gl)
    motes_touch(S,t)
HER=2170.
def relic_front(S,jx,jy,r,L,lx,ly,gl): relic(S,jx,jy,r,L,leg_pt(jx,jy,r,EYE,L),lamp(S,lx,ly,520,pw=1.2))
# ---- 16.5 to 19.5: he stands with the Compass; she falls upright into the empty foreground, tips over, lies still and looks up at him. Nothing. He lifts the Compass, its point flares and carries him up; it whirls him once round, its point draws the ring; it closes
DROP,LIFT,RING0,RING1=16.75,17.625,18.,19.
CTIP=(5.,1165.)
def ringpose(S):
    """turn of the Compass in his fist so that its one point lies on the ring when he hangs in FLOAT (once, by trial)"""
    if not hasattr(S,'RP'):
        best=None
        for hc in range(20,81):
            P=dict(FLOAT,h_compass=hc); M=S.fool.solve(RC[0],RC[1]+.52*FH,FH,P,False,jitter=0)
            for tip in((8.,1160.),(752.,1160.)): x,y=S.fool.point(M,'h_compass',*tip); e=abs(math.hypot(x-RC[0],y-RC[1])-RR)+.25*abs(hc-50); best=min(best or (9e9,),(e,hc,tip,x,y))
        S.RP=best
    return S.RP
FLIT,NAILS=1.1,1.35      # cold light on the stone hand in this shot: all its fingers and nails must be seen, never one finger alone
def floor_shot(S,t):
    p=step(t); s=keys(t,[(CF_,8.85),(LIFT,8.875),(RING1,10.3),(CG_,11.2)],ease=lambda u:u); S.camera(x=-236,y=57,z=612); S.G=ALL('still','look')
    _,hc,tip,bx,by=ringpose(S); u=pick(p,[(CF_,0.),(LIFT+.125,.35),(LIFT+.25,.8),(RING0,1.)]); n=int(clamp(round((p-RING0)*8),0,8)); S.PR=0. if p<RING0 else n/8.; S.A0=math.atan2(-(by-RC[1]),bx-RC[0]); ph=0. if n>=8 else 45.*n
    stand=dict(torso=3,head=6,armL=20,foreL=20,armR=-112,foreR=-12,legL=6,legR=-8,h_compass=50,crest=-6); up=dict(FLOAT,h_compass=hc); cy=RC[1]+.52*FH
    if p<LIFT+.125: S.ST=dict(x=-88,y=143,flip=False,flat=True,pose=stand if p<LIFT else dict(up,torso=-3,legL=6,legR=-8,shinL=0,shinR=0),show=('compass','openS'),face='wonder')
    else:
        g=smooth(prog(p,LIFT,RING0)); po={k:lerp(stand.get(k,0),up.get(k,0),g) for k in {**stand,**up}}; po.update(armR=up['armR'],foreR=up['foreR'],h_compass=hc); X,Y=lerp(-88,RC[0],u),lerp(143,cy,u); fr=math.radians(ph)
        if p>=RING0: X,Y=RC[0]-sin(fr)*.52*FH,RC[1]+cos(fr)*.52*FH      # round the middle of the ring
        S.ST=dict(x=X,y=Y,rot=ph,flip=False,pose=add(po,dangle(p,.9)),show=('compass','openS'),face='wonder',swap={'eyes':'closed'} if p>=RING1 else {})
    S.floor=1; S.lift=keys(t,[(LIFT,1.),(RING0,1.55),(RING1-.1,1.55),(RING1+.15,1.12)]); stage(S,s); S.floor=0; S.lift=1.
    fx_,fy_=S.fool.point(S.FM,'h_compass',*tip); k=pick(p,[(CF_,.35),(LIFT,1.1),(RING0,1.5),(RING1,.9),(RING1+.125,.45)]); star(S,fx_,fy_,13+9*k,k)
    S.camera(); S.points([[-20,520],[-140,505]],[[1500,120],[900,60]],[(0,.01,.01,.8),(0,.01,.01,.8)],screen=True)
    S.shader('vec4 image(vec2 p){ float n=fbm(p*vec2(5.,3.)+2.); float a=smoothstep(-1.38,-1.66,p.x+(n-.5)*.30)*.97; float b=smoothstep(.95,1.45,p.x+(n-.5)*.25)*smoothstep(-.42,-.72,p.y+(n-.5)*.2)*.45; return vec4(.004,.010,.012,max(a,b)); }',{})
    w_=ramp(t,RING0+.5,RING1+.1)      # the stone in front belongs to the cold room; the ring turns it gold
    for im_,c_,b_ in((S.block_c,(.42+.10*w_,.52-.04*w_,.50-.16*w_),'over'),(S.block_a,(.90*w_,.56*w_,.22*w_),'add')): S.sprite(im_,-420,628,w=560,rot=-5,anchor=(.5,1),tint=c_,blend=b_,screen=True)
    if p<DROP: return
    K=[(DROP,-590,-330,-4),(DROP+.125,-592,30,-8),(DROP+.25,-588,300,-18),(DROP+.375,-586,262,-40),(DROP+.5,-582,318,-58)]; _,x,y,r=[k for k in K if p>=k[0]-1e-6][-1]; rest=p>=DROP+.5
    n=11; near=pick(p,[(DROP,.05),(DROP+.125,.4),(DROP+.25,1.),(DROP+.375,.5),(DROP+.5,1.)]); lie=1. if rest else 0.
    if lie: S.points([[-370+i*62,428+i*13.4] for i in range(n)],[[190,58]]*n,[(0,.006,.006,.55)]*n,rot=12,screen=True)
    S.points([[-382,412]],[[330,84]],[(0,.006,.006,.85*near)],rot=14,screen=True)
    H=2000; a=math.radians(r); hh=H*.86; w=pick(p,[(DROP,1.),(DROP+.25,-1.),(DROP+.375,.6),(DROP+.5,-.4),(DROP+.625,.2),(DROP+.75,0.)]); gl=1.02+.16*w_; cq=1.-w_
    S.mar.draw(x-sin(a)*hh,y+cos(a)*hh,H,t=t if not rest else DROP+.6,rot=r,face='shock' if p<DROP+.625 else 'cry',swap={} if p<DROP+.625 else {'eyes':'right'},pose=dict(head=40*(1 if rest else .3)+8*w,crest=26*w,earL=28*w,earR=-28*w,thread=4+40*w),seed=9,tint=(gl*(1.10-.24*cq),.93*gl,gl*(.70+.14*cq)),shadow=.55,shadow_blur=22,shadow_off=(-10,18),rim=.25,screen=True)
# ---- 19.5 to 22.375, the face: eyes shut; they open: gold; the grin. Nothing else moves in the picture
OPEN_,GRIN=20.25,21.375
def cpose(p):
    N=lambda t,q,hd,b,cr,fi,mv=3,**k: dict(t=t,mv=mv,pose=dict(a=q[0],b=q[1],c=q[2],ry=q[3],torso=q[4],head=hd,c0=cr[0],c1=cr[1],c2=cr[2],fi=fi),x=b[0],y=b[1],**k)
    a=beats(p,[N(18.,(-8,-4,6,34,4),8,(0,16),(3,-8,10),0),N(OPEN_,(6,5,-9,-22,-6),-7,(0,0),(-14,4,18),-6),N(GRIN,(20,26,-14,18,-12),2,(36,30),(-32,7,30),-14)],soft=.5)
    q=a['pose']; g=lambda k:q.get(k,0)
    pose=dict({k:v for k,v in q.items() if k in('tasA','tasL','tasR','tasC','tasD','earL','earR')},torso=-3+g('torso'),head=(g('head')+3,0,a['y']),armL=CA[0]+g('a'),foreLh=CA[1]+g('b'),armR=CB[0]+g('c'),foreRh=CB[1]-g('c')*.6,handRh=CB[2],h_compass=(CB[3],0,-100),root=(0,a['x'],g('ry')),crest=(g('c0'),g('c1'),g('c2')),handLh=(CA[2]+g('fi'),0,0,CA[3],1)); return pose,('asleep' if p<OPEN_ else 'power' if p<GRIN else 'mad')
def close(S,t):
    p=step(t); c=13.+(t-CG_)*.7; pose,face=cpose(p); ml=pick(p,[(CG_,0),(GRIN,.45),(GRIN+.125,.8),(GRIN+.25,1.)]); S.camera(x=-155,y=-60,z=860); kg=kgold(c)*(1-.30*ml)*(.72 if p<OPEN_ else 1.); S.G=ALL('lean','look')
    S.nofig=1; scene_set(S,c,blurry=1.9,fpos=(0,0),only_back=True); S.nofig=0; S.shader('uniform float M; vec4 image(vec2 p){ float d=length(p-vec2(-1.5,-1.0)); return vec4(1.,.30,.05,M*.34*exp(-d*d*.75)); }',dict(M=float(ml)),blend='add')
    S.camera(zoom=1.03,y=2); S.shader('uniform float K; vec4 image(vec2 p){ float d=length(p-vec2(-.05,.0)); return vec4(.02,.012,.01,K*smoothstep(.2,1.9,d)+.09); }',dict(K=.58)); rx,ry,rr=RCL; night(S,rx,ry,rr,.40); ring(S,rx,ry,rr,k=(.9 if p<OPEN_ else 1.25)+.45*ml,px=4.2,z=0,a0=.6); motes_close(S,c)
    hx,hy=CXY; dk=.80 if p<OPEN_ else 1.; tint=tuple(dk*lerp(a,b,.55*ml) for a,b in zip((1.12,.90,.62),(1.0,.66,.36))); kw=dict(t=t,pose=pose,face=face,swap={'handLh':'open'},seed=4,show=('compass','reach','grip'),jitter=.5)
    S.fool3.draw(hx,hy,CH,parts_fx={'eyes':dict(emit=(.34 if p>=OPEN_ else 0)*(1+.5*ml))},tint=tint,shadow=.55,shadow_blur=26,shadow_off=(10,18),rim=.12,**kw)
    if ml>.02: solid(S,lamp(S,-760,560,560,pw=1.6),lambda:S.fool3.draw(hx,hy,CH,tint=(.85*ml,.26*ml,.05*ml),**kw))
# ---- 22.375 to 24.75, the child: it still holds its hand out to him, the other in its sister's. The ring goes over it: grey; the line stops at the two hands, they hold on, they are torn apart. Nothing moves
HIT,TAUT,TEAR,STILL=22.875,23.125,23.375,23.75
def clk(t): return keys(t,[(CH_,18.5),(HIT-.25,18.5),(HIT,18.875),(TAUT,19.215),(TEAR+.125,19.225),(TEAR+.25,19.33),(STILL,19.36),(CI_,19.625)],ease=lambda u:u)
GX,GY,GH=735.,640.,1040.      # the Fool in his ring, near the right edge: he grins and looks the other way
def peak(S,t):
    s=clk(t); p=step(t); xl=pline(s); rr=PCX-xl; hit=math.exp(-max(0,t-HIT)*7) if t>=HIT else 0.; h2=math.exp(-max(0,t-TEAR)*9) if t>=TEAR else 0.; sh=(7*hit+4*h2)*(1 if int(t*24)%2 else -1)*(t<STILL-.05); S.camera(zoom=1.02+.012*hit*(t<STILL),x=-10+sh)
    D_=pick(p,[(CH_,('+D_reach','hD_see',-2,-3,0)),(HIT-.25,('+D_fear','hD_fear',2,2,8)),(HIT,('+D_hit','hD_hit',-3,-10,-3)),(TAUT,('+D_fear','hD_hit',2,4,8)),(TEAR,('+D_cut','hD_hit',4,6,14)),(TEAR+.125,('+D_cut','hD_hit',5,7,26)),(TEAR+.25,('+D_torn','hD_hit',6,8,30)),(STILL,('+D_torn','+hD_us',0,0,0))]); C_=pick(p,[(CH_,('+C_hold','hC_see',0,2,0)),(HIT-.25,('+C_pull','hC_fear',-1,2,-2)),(TEAR,('+C_pull','hC_fear',-3,-1,-16)),(TEAR+.125,('+C_pull','hC_fear',-4,-3,-46)),(TEAR+.25,('+C_lost','hC_fear',-6,-5,-28)),(STILL,('+C_lost','hC_fear',0,3,0))]); still=p>=STILL-.01; ps=STILL if still else p; hit=0. if t>STILL+.3 else hit
    S.sprite(S.pkwall,0,0,h=1300,anchor=(.5,.5),tint=(.15,.13,.085)); m=lamp(S,xl+40,PCY+20,900,pw=1.1); S.sprite(S.pkwall,0,0,h=1300,anchor=(.5,.5),tint=(1.12*(1+.35*hit),.70*(1+.35*hit),.25*(1+.35*hit)),blend='add',mask=m)
    a,b=S.project(PCX,PCY); f=(S.project(PCX+100,PCY)[0]-a)/100
    with S.group(blend='mul'): pfigs(S,ps,D_,C_,('C',),emit=1.5,sharp=0.); pfigs(S,ps,D_,C_,('D',),emit=1.22,sharp=0.); S.shader(INSIDE,dict(CC=(a/540,-b/540),RD=rr*f/540))
    night(S,PCX,PCY,rr,.95)
    with S.group(keep=True) as gm: S.shader(INSIDE,dict(CC=(a/540,-b/540),RD=rr*f/540))
    with S.group(keep=True) as g: pfigs(S,ps,D_,C_,sharp=0.,sat=0.,flat=.10,flatcol=(.62,.59,.52),tint=(1.30,1.21,1.04))
    S.layer(g,mask=gm['tex']); fp,_=cpose(CH_-.1); S.fool3.draw(GX,GY,GH,t=STILL,pose=dict(fp,head=(14,0,0),legL=18,shinL=-30,legR=-14,shinR=24),flip=False,face='mad',swap={'handLh':'open'},seed=4,show=('compass','reach','grip'),tint=(1.0,.76,.48),shadow=.4,shadow_blur=20,shadow_off=(-10,12),rim=.1,parts_fx={'eyes':dict(emit=.4)})
    ring(S,PCX,PCY,rr,k=1.0+1.1*hit+.7*h2,px=3.7,a0=.6); pflakes(S,s)
    if s<19.05: star(S,xl-3,86 if s<18.875 else keys(s,[(18.875,-36),(18.9167,-14),(18.98,58)]),36+46*hit,(.9*ramp(s,18.6,18.86)+.7*hit)*(1-ramp(s,18.98,19.05)))
    motes_close(S,18.+(min(t,STILL)-CH_)*.5)
# ---- 24.75 to 26: both in his ring, from near; the camera goes back until the other three stand outside, and rests on the picture scene 05 begins with
def final(S,t):
    s=19.84+.118*prog(t,CI_,DUR-1/24); S.T=s; S.PC=step(s-.5); S.last=1; z=ramp(t,CI_+.12,CI_+.625); f=(330/RR)*lerp(1.52,1.,z); S.G=dict(a=('still','dr'),b=('still','look'),c=('lost','look'),e=('end','us')); S.ST=dict(x=RC[0],y=RC[1]+.52*FH,flip=False,pose=dict(FLOAT),face='mad',swap={},show=('compass',),mface='shock')
    S.camera(x=RC[0]-12*(1-z),y=RC[1]+40/f*z,z=1600*(1-1/f)); stage(S,s); S.PC=None; S.last=0
def draw(S,t):
    S.post.update(vig=.45,paper=.42,bloom=.55,sat=1.04,contrast=1.04,grain=.02,sharpen=0.); S.sun=(.45,.4); S.PC=None
    if t<CB_: wide(S,t)
    elif t<CC_: medium(S,t)
    elif t<CD_: climb(S,t)
    elif t<CE_: touch(S,t); S.post.update(bloom=.45,vig=.4)
    elif t<CF_: hand(S,t); S.post.update(bloom=.45,vig=.4)
    elif t<CG_: floor_shot(S,t)
    elif t<CH_: close(S,t)
    elif t<CI_: peak(S,t)
    else: final(S,t)
