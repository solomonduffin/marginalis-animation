import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
from kit.outsider import outsider
import numpy as np, skia, math
DUR=21.; P='assets/plates/s04/'; C='assets/cut/s04/'; FO='assets/cut/fool/'
sin,cos,pi=math.sin,math.cos,math.pi
# ---- the room, in world units at rest ----
RC=(-176.,-134.); RR=117.             # the ring
COLD=(1.,1.,1.); GOLD=(1.0,.66,.26)
KN=[(-158,205),(-92,137)]             # knuckles used as stairs
CJ=(0.,57.); CL=150.; CROT=168.       # compass in the stone hand: joint, length, lean
def setup(S):
    for n in 'inner_c inner_a right_c right_a left_c left_a ground_c ground_a hand_c hand_a handf_c handf_a col1_c col1_a col2_c col2_a cap_c cap_a drum_c drum_a block_c block_a root1_c root1_a root2_c root2_a'.split(): setattr(S,n,S.tex(P+n+'.png'))
    S.fool=Puppet(S,C+'motley'); S.mar=Puppet(S,FO+'marotte'); S.comp=Puppet(S,FO+'compass')
    S.figs={(k,p):S.tex(C+f'fig{k}_{p}.png') for k in 'ABCD' for p in('still','lean','reachL','reachR','awe','hide')}; S.heads={(k,l):S.tex(C+f'head{k}_{l}.png') for k in 'ABCD' for l in('shut','dl','dr','d','ul','ur','u')}
    S.sten=[S.tex(C+f'stencil{i}.png') for i in range(5)]; S.peb=[S.tex(C+f'pebble{i}.png') for i in range(4)]
# ---- time and light ----
def tw(t): return t if t<8 else 8. if t<8.5 else t-.5        # the world stops for half a second at the touch
def kcold(t): return ramp(t,.05,1.5,0,1)*ramp(t,8.7,11.2,1,.24)
def kgold(t):
    if t<8.5: return .42*ramp(t,0,1.3,.12,1)*(1+.05*sin(tw(t)*5.1)+.03*sin(tw(t)*8.7))
    return keys(t,[(8.5,.42),(9.2,.62),(10.3,1.05),(10.45,1.75),(11.1,1.30),(21,1.30)])
def rgold(t): return keys(t,[(8.5,120),(10.3,330),(10.5,560),(11.3,520),(17,620),(21,640)])
MASK='uniform vec2 CC; uniform float RD; uniform float PW; vec4 image(vec2 p){ float d=length(p-CC)/RD; return vec4(1,1,1,pow(1./(1.+d*d),PW)); }'
def lamp(S,x,y,r,z=0,pw=1.25):
    """a soft pool of gold light, used as a mask for the gold version of a plane"""
    px,py=S.project(x,y,z); qx,_=S.project(x+100,y,z); k=abs(qx-px)/100
    with S.group(keep=True) as g: S.shader(MASK,dict(CC=(px/540,-py/540),RD=max(.02,r*k/540),PW=pw))
    return g['tex']
def lit(S,n,x,y,kc,kg,m,z=0,tc=(1,1,1),**k):
    """cold daylight version, then the gold version added where the lamp reaches"""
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
FIG=[('a','A',-476,58,222,1400,0),('b','B',-390,128,296,1400,0),('c','C',-300,100,236,1400,0),('e','D',-222,98,172,1400,0),('f','B',392,44,232,200,0),('g','D',508,52,292,200,0),('h','C',622,48,200,200,0)]
def game(t):
    """state of every painted figure: (pose, head). They look only when the Fool does not."""
    p=step(t); o={}
    for i,(n,*_) in enumerate(FIG):
        s=('still','shut')
        if t<8.5:
            if 1.25+.125*(i%4)<=p<2.0: s=('still','look')
            elif 2.875+.125*min(i,3)<=p<(3.625 if n=='c' else 3.5): s=('lean','look')
            elif 4.0+.125*(i%2)<=p<4.5: s=('reach','look')
            elif 5.75+.125*(i%3)<=p<6.875: s=('still','look')
            elif p>=7.25+.125*(i%4): s=('lean','look')
        elif t<17:
            s=('lean','look') if p<8.875+.125*(i%4) else ('awe','look')
            if 15.0<=p<15.75: s=('hide','shut')
        else: s=('awe','look') if p<18.5+.125*(i%4) else ('hide','shut' if p<19.375+.25*(i%4) else 'look')      # they cheered too early: the thing pulls his arm. They cover up, then dare one look
        o[n]=s
    return o
def look(fx,fy,x,y):
    a=math.atan2(y-fy,x-fx); dx,dy=x-fx,y-fy
    if abs(dx)<60: return 'd' if dy>0 else 'u'
    return ('d' if dy>-40 else 'u')+('l' if dx<0 else 'r')
def figures(S,t,zs,fpos,lum=1.,blurry=-.5,only=None):
    """paint them all on one sheet, then multiply that sheet into the stone"""
    p=step(tw(t)); G=game(t); ff=S.project(fpos[0],fpos[1],0)
    with S.group(blend='mul'):
        for n,k,x,y,h,z,fl in FIG:
            if z not in zs: continue
            po,hd=G[n]; s=h/1000; hy=y-(1130-150)*s; q=S.project(x,hy,z); l=hd if hd=='shut' else look(*q,*ff); toL=ff[0]<q[0]
            if po=='reach': po='reachL' if toL else 'reachR'
            lean=0 if po=='still' else (-3 if toL else 3)*(1 if po!='awe' else 0); j=(rnd(n,p,1)-.5)*.6*(po!='still'); kw=dict(z=z,emit=1.5*lum,sharp=blurry)
            S.sprite(S.figs[k,po],x,y,scale=s,anchor=(.5,1350/1400),rot=lean+j,**kw)
            a=math.radians(lean); hx=x+sin(a)*1010*s; S.sprite(S.heads[k,l],hx,y-cos(a)*1010*s,scale=s*1.42,rot=lean*2.2+(9 if l.endswith('l') else -9 if l.endswith('r') else 0)*(l[0]=='d')+j*2,**kw)
STEN=[(-690,-60,64,-250,0,-8),(-745,30,60,-250,1,12),(-700,120,56,-250,3,-4),(-760,200,62,-250,4,6),(-70,40,44,1400,1,10),(-318,-190,40,1400,3,-14),(-100,-170,46,1400,0,8),(300,-150,54,200,0,-10),(345,-236,50,200,1,8),(700,-150,56,200,3,14),(600,-215,48,200,2,-6),(455,-250,50,200,4,4),(250,40,46,200,3,-18),(745,30,54,200,1,-9)]
def stencils(S,zs):
    for x,y,h,z,i,r in STEN:
        if z in zs: S.sprite(S.sten[i],x,y,h=h*1.35,rot=r,z=z,blend='mul',emit=1.5)
# ---- light in the air ----
SHAFT='''uniform vec2 A,B; uniform float K; uniform float TT; uniform float W0,W1;
vec4 image(vec2 p){ vec2 d=B-A; float L=length(d); d/=L; vec2 q=p-A; float u=dot(q,d)/L; float v=dot(q,vec2(-d.y,d.x)); float w=mix(W0,W1,u); float e=v/w; float s=exp(-e*e*1.6)*smoothstep(-.04,.10,u)*smoothstep(1.35,.35,u);
 float n=.62+.5*fbm(vec2(e*3.1,u*.5+3.))+.30*(fbm(p*2.2+vec2(TT*.05,-TT*.03))-.5); vec3 c=mix(vec3(.50,.78,.74),vec3(.30,.52,.55),u); float a=s*n*K; return vec4(c*a/max(a,1e-3),a); }'''
def shaft(S,k):
    if k<.01: return
    ax,ay=S.project(-232,-330,1400); bx,by=S.project(20,430,0); f=(S.project(100,0,700)[0]-S.project(0,0,700)[0])/100
    S.shader(SHAFT,dict(A=(ax/540,-ay/540),B=(bx/540,-by/540),K=.31*k,TT=float(tw(S.T)),W0=.20*f,W1=.44*f),blend='add',res=.5)
def motes(S,t,kc,kg,rc):
    r=np.random.RandomState(2); n=150; T=tw(t); x=r.uniform(-420,330,n); y0=r.uniform(-330,430,n); z=r.uniform(-250,900,n); ph=r.uniform(0,6.28,n); lift=max(0,t-8.5); y=y0+14*np.sin(T*.35+ph)+T*r.uniform(1,5,n)-lift*r.uniform(8,60,n)*smooth(lift/2); x=x+16*np.sin(T*.23+ph*2)
    b=.35+.65*np.sin(T*r.uniform(.4,1.1,n)+ph)**2; d=np.hypot(x-rc[0],y-rc[1]); g=np.clip(1.2-d/420,0,1)*kg
    for lo,hi in((-300,0),(0,400),(400,900)):
        m=(z>=lo)&(z<hi); S.points(np.stack([x,y],1)[m],r.uniform(2.0,4.6,n)[m],np.stack([.55*kc*b+1.6*g*b,.75*kc*b+1.05*g*b,.70*kc*b+.40*g*b,np.full(n,.55)],1)[m],z=(lo+hi)/2,blend='add')
RING='''uniform vec2 CC; uniform float RD,PX,A0,PR,K,HD;
vec4 image(vec2 p){ vec2 q=p-CC; float r=length(q); float a=atan(q.y,q.x); float da=mod(a-A0,6.2831853); float on=PR>=1.?1.:smoothstep(PR*6.2831853+.004,PR*6.2831853-.004,da)*step(.0001,PR);
 float d=abs(r-RD); float core=smoothstep(PX*1.25,PX*.35,d); float halo=exp(-d/(PX*7.))*.34+exp(-d/(PX*30.))*.10; float k=(core*2.6+halo)*on;
 vec3 c=mix(vec3(1.,.56,.14),vec3(1.,.90,.62),core); vec3 o=c*k*K; 
 if(HD>0.){ float h=A0+PR*6.2831853; vec2 e=CC+RD*vec2(cos(h),sin(h)); float l=length(p-e); o+=HD*(vec3(1.,.86,.5)*(smoothstep(PX*3.6,0.,l)*3.+exp(-l/(PX*9.))*.7)); }
 float m=max(max(o.r,o.g),max(o.b,1e-4)); return vec4(o/m,1.)*vec4(vec3(m),1.); }'''
def ring(S,cx,cy,r,pr=1.,k=1.,head=0.,z=0,a0=0.,px=None):
    x,y=S.project(cx,cy,z); f=(S.project(cx+100,cy,z)[0]-x)/100; S.shader(RING,dict(CC=(x/540,-y/540),RD=r*f/540,PX=(px or max(1.7,min(2.6,.95*f)))/540,A0=float(a0),PR=float(pr),K=float(k),HD=float(head)),blend='add')
DISC='uniform vec2 CC; uniform float RD,K; vec4 image(vec2 p){ float r=length(p-CC)/RD; float n=fbm(p*3.+7.); float a=K*(.90-.42*smoothstep(.1,1.,r*r)+.12*(n-.5))*smoothstep(1.,.985,r); return vec4(mix(vec3(.012,.030,.042),vec3(.07,.035,.010),smoothstep(.55,1.,r)),clamp(a,0.,1.)); }'
def night(S,cx,cy,r,k,z=0):
    """inside the ring the room goes dark, so the Fool shines"""
    if k<.01: return
    x,y=S.project(cx,cy,z); f=(S.project(cx+100,cy,z)[0]-x)/100; S.shader(DISC,dict(CC=(x/540,-y/540),RD=r*f/540,K=float(k)))
def star(S,x,y,s,k,z=0):
    S.points([[x,y],[x,y]],[[s*2.6,s*2.6],[s,s]],[(1.0*k*.35,.60*k*.35,.20*k*.35,1),(1.5*k,1.05*k,.5*k,1)],z=z,blend='add')
# ---- compass ----
def compass(S,x,y,L,rot,t,op=0.,z=0,**fx):
    """x,y = the joint. rot 0 hangs points down, 180 stands points up"""
    s=L/2660; a=math.radians(rot); vx,vy=16-871,2575-52; fx_,fy_=x+s*(vx*cos(a)-vy*sin(a)),y+s*(vx*sin(a)+vy*cos(a)); S.comp.draw(fx_,fy_,L,t=t,rot=rot,pose=dict(legB=op),jitter=0,z=z,**fx); return fx_,fy_
# the glowing leg is the pen. It swings out of the stone fist round its own tip, plants the other leg in the middle, and walks the circle
OPEN=-8.5
def legs(op=0.): a=math.radians(op); k=CL/2660; return np.array([-855.,2523.])*k,np.array([855*cos(a)-2523*sin(a),855*sin(a)+2523*cos(a)])*k
def turn(v,deg): a=math.radians(deg); return np.array([v[0]*cos(a)-v[1]*sin(a),v[0]*sin(a)+v[1]*cos(a)])
T_PEN=(8.875,10.3)
def pen(t): return ease_io(prog(t,*T_PEN),1.7)
def drawing_compass(t):
    """joint x,y, rot, opening while it works (8.5 to 10.875)"""
    A,B=legs(OPEN); ch=math.degrees(math.atan2(*(B-A)[::-1])); f0=math.degrees(math.atan2(TY-RC[1],TX-RC[0])); r0=f0-ch
    if t<T_PEN[0]:
        u=pick(step(t),[(8.5,.03),(8.625,.16),(8.75,.62),(8.875,1.)]); op=OPEN*u; _,B=legs(op); r=lerp(CROT,r0,u); J=np.array([TX,TY])-turn(B,r); return J[0],J[1],r,op
    r=r0-360*pen(t); J=np.array(RC)-turn(A,r); return J[0],J[1],r,OPEN
# ---- the Fool ----
FH=184.
TOUCH=dict(torso=6,head=-24,armL=150,foreL=6,armR=-34,foreR=-24,legL=3,shinL=0,legR=-24,shinR=52,crest=-16); TSQ=1.07
HOP=[-97.0,115.7]    # from reach.py: toe on the knuckle, open hand on the compass tip
SOLE=((66,872),(250,950),(420,945))    # ball, middle, heel of the standing shoe, in shin px (see bake_fool.py)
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
def fool_state(t):
    """x, y, flip, pose, face kwargs, for the wide and middle shots"""
    p=step(t); tip=lambda q:tiptoe(q); base=dict(show=('marotte',),mface='worry',face='worry')
    if p<2.0: return dict(x=-880+keys(p,[(.25,0),(1.75,230),(2,236)],ease=lambda u:u),y=449,flip=False,pose=add(tiptoe(p,-1),dict(head=6,torso=3)),face='worry',mface='worry',swap={'eyes':'left'})
    x=-644
    if p<2.5: return dict(x=x,y=449,flip=True,pose=dict(torso=-7,head=-9 if p>2.1 else 4,armL=26,foreL=30,legL=6,legR=-8,crest=-16 if p>2.1 else 8),face='shock' if p<2.25 else 'stare',mface='shock')
    if p<2.875: return dict(x=x+46*prog(p,2.5,2.875),y=449,flip=True,pose=add(tiptoe(p,1),dict(head=-6)),face='curious',mface='worry')
    if p<3.375: return dict(x=x+46,y=449,flip=True,pose=dict(torso=8,head=(12,0,0,-1,1),armR=-26,foreR=-62,m_stick=70,m_head=(-14 if int(p*8)%2 else -4),armL=10,crest=10),face='worry',mface='shock',swap={'eyes':'down'})
    if p<3.75: return dict(x=x+46,y=449,flip=True,pose=dict(torso=-9,head=-12,armR=-14,foreR=-30,armL=40,foreL=36,crest=-20,legR=-8),face='shock' if p<3.625 else 'stare',mface='worry')
    if p<4.5: return dict(x=x+46+190*prog(p,3.75,4.5),y=449,flip=True,pose=add(tiptoe(p,1,1.35),dict(m_stick=0)),face='smug',mface='worry' if p<4.125 else 'shock')
    x=-408
    if p<5.0: return dict(x=x,y=449,flip=False,pose=dict(torso=6,head=7 if p>4.6 else -4,armL=46,foreL=28,legR=9,legL=-6,crest=18 if p<4.75 else 6),face='shock' if p<4.75 else 'stare',mface='shock' if p<4.75 else 'worry')
    if p<5.5: return dict(x=x+120*prog(p,5.0,5.5),y=449,flip=True,pose=walk(p,2.2,1.1),face='curious',mface='worry')
    # up the fingers
    if p<5.75: u=(p-5.5)/.25; return dict(x=-288+48*u,y=449-86*u-20*sin(pi*min(1,u*1.2)),flip=True,pose=dict(torso=6,legL=48,shinL=-40,legR=-20,armL=70,foreL=40,armR=-30),face='curious',mface='worry')
    if p<5.875: return dict(x=-240,y=364,flip=True,pose=dict(torso=16,legL=22,shinL=-44,legR=20,shinR=-44,armL=-30,armR=20,root=(0,0,40),head=-14),face='concentrate',mface='worry')
    if p<6.375: i=int(p*8+.5)%2; return dict(x=-196,y=306-6*(p-5.875)*8,flip=True,pose=dict(torso=-6,armL=128,foreL=20,armR=-20,foreR=-30,legL=34 if i else -14,shinL=-46 if i else 10,legR=-26 if i else 30,shinR=20 if i else -40,head=-14),face='worry' if p<6.1 else 'concentrate',mface='shock')
    if p<6.625: return dict(x=-158,y=205,flip=True,pose=dict(torso=14 if p<6.5 else 2,legL=30 if p<6.5 else 6,shinL=-30 if p<6.5 else 0,legR=-24 if p<6.5 else -5,armL=24,head=-12),face='happy',mface='worry')
    if p<6.75: return dict(x=-124,y=146,flip=True,pose=dict(torso=6,legL=46,shinL=-30,legR=-32,armL=80,foreL=26,armR=-40),face='concentrate',mface='shock')
    x,y=-94,138
    if p<7.0: return dict(x=x,y=y,flip=True,pose=dict(torso=-4,head=-12,armL=14,foreL=20,crest=-12,legR=-5),face='wonder',mface='worry')
    if p<7.25: return dict(x=x,y=y,flip=True,pose=dict(torso=4,head=-14,armL=104 if p>7.1 else 66,foreL=26,legR=-6),face='wonder',mface='worry')
    if p<7.375: return dict(x=x,y=y,flip=True,pose=dict(torso=-3,head=-4,armL=70,foreL=62,legR=-5),face='worry',mface='worry')
    if p<7.75: return dict(x=x,y=y,flip=True,pose=dict(torso=-3,head=(5,0,0,-1,1),armL=62,foreL=66,armR=-26,foreR=-62,m_stick=84,m_head=pick(p,[(7.375,0),(7.5,-17),(7.625,15),(7.75,-15)]),m_crest=pick(p,[(7.375,0),(7.5,12),(7.625,-12),(7.75,12)]),legR=-5),face='worry' if p<7.75 else 'smug',mface='worry')
    if p<8.0: return dict(x=x,y=y,flip=True,pose=dict(torso=-2,head=-10,armL=84,foreL=40,armR=-10,foreR=-20,legR=-5),face='happy',mface='sad') if p<7.75 else dict(x=x,y=y,flip=True,pose=dict(torso=17,head=-16,armL=34,foreL=52,armR=22,foreR=-30,legL=34,shinL=-56,legR=22,shinR=-52,root=(0,0,11),crest=14),face='concentrate',mface='cry')
    if t<8.5: return dict(x=HOP[0],y=HOP[1],flip=True,pose=TOUCH,face='wonder',mface='shock')
    # lifted
    u=smooth(prog(p,8.75,11.4)); cy=RC[1]+.52*FH; x,y=HOP; x=x+(RC[0]-x)*u; y=y+(cy-y)*u
    if p<9.0: v=prog(p,8.5,9); return dict(x=x,y=y-5*v,flip=True,pose={**TOUCH,'armL':145-12*v,'torso':14-12*v,'head':-24+8*v,'armR':-26-10*v,'legL':26-8*v,'shinL':-44+20*v,'crest':-16+16*v},face='shock',mface='shock')
    q=prog(p,9.0,10.6); sw=sin(p*2.6)
    if p<9.75: return dict(x=x,y=y,flip=True,pose=add(dict(torso=-4-6*q,head=-10,armL=140-60*q,foreL=10,armR=-30-20*q,foreR=-18,legL=16,shinL=-18,legR=-12,shinR=16,crest=8*sw,**({'root':(0,0,0,.5,1)} if p>=9.625 else {})),dangle(p,1.6)),face='shock',mface='cry')
    ar=keys(p,[(9.75,-40),(10.75,-66),(11.0,-72)]); have=p>=11.25
    return dict(x=x,y=y+3*sin(p*1.9),flip=False,pose=add(dict(torso=-2+2*sw,head=(5,0,0,-1,1) if 17<=p<18.375 else (-9 if 18.375<=p<18.75 else 4*sin(p*1.3)-3),armL=keys(p,[(9.75,50),(10.9,76)])+3*sw,foreL=6,armR=ar-3*sw,foreR=-8,legL=-9+2*sw,shinL=8,legR=9-2*sw,shinR=-6,h_compass=62,**({'root':(0,0,0,.42,1)} if p<9.875 else {}),crest=16 if 17.75<=p<18.375 else -26 if 18.375<=p<18.625 else -10),dangle(p,1.5)),face='wonder' if p<11.5 else 'power',show=() if 10.875<=p<11.25 else ('compass',) if have else ('marotte',),mface='shock')
def tiptoe(p,d=1,sp=1.):
    """high knees, soft feet: four clear poses to a step"""
    i=int(math.floor(p*8*sp+1e-6))%8; L=[(34,-50,-10,0,-7),(44,-30,-14,4,-11),(20,0,-12,0,-4),(6,0,-4,0,0)]; a=L[i%4]; b=dict(legL=a[0],shinL=a[1],legR=a[2],shinR=a[3]) if i<4 else dict(legR=-a[2]*1.2+0 if 0 else a[0],shinR=a[1],legL=a[2],shinL=a[3]); return dict(b,root=(0,0,a[4]*3),torso=7,head=-5,armL=30+6*(i%2),foreL=44,armR=-12,foreR=-26,crest=6*(1 if i%2 else -1))
def light_at(t,x,y):
    kc,kg=kcold(t),kgold(t); lx,ly=(CJ[0]-20,CJ[1]-60) if t<10 else RC; d=math.hypot(x-lx,y-ly)/(rgold(t)*.8); g=kg*1/(1+d*d)**1.1; c=kc*(keys(t,[(0,1.62),(5.4,1.62),(7.2,1.08)])+.10*math.exp(-((x+120)/380)**2)); g=1.9*g/(1+.85*g); return tuple(c*a+g*b for a,b in zip((.80,.98,1.0),(1.06,.84,.60)))
def draw_fool(S,t,st=None,z=0,**kw):
    f=dict(st or fool_state(t)); x,y,pose,flip=f.pop('x'),f.pop('y'),f.pop('pose'),f.pop('flip'); tint=light_at(t,x,y-80); fr=8.<=t<8.5
    f.setdefault('show',('marotte',)); k=dict(t=8. if fr else t,pose=pose,flip=flip,z=z,seed=4,shadow=.45,shadow_off=(3,6),shadow_blur=8,rim=.10,**f); k.update(kw); M=S.fool.draw(x,y,FH,tint=tint,parts_fx=eyefx(f.get('face')),**k); return x,y,M,k
def eyefx(face): return {'eyes':dict(emit=.45)} if face in('power','mad','blank','cruel') else None
def rock(S,x,y,i,s,rot,tint,z=0): S.sprite(S.peb[i],x,y,h=s,rot=rot,tint=tint,z=z,shadow=.3,shadow_off=(2,4),shadow_blur=5)
PEB=[(rnds(-196,-60,'px',i),i%4,rnds(5,15,'ps',i),rnds(8.5,9.6,'pt',i),rnds(-1,1,'pv',i),rnds(.5,1.15,'ph',i),rnd('pb',i)) for i in range(34)]
def ledge(x): return float(np.interp(x,[-200,-185,-160,-135,-128,-110,-90,-66,-54,-40,-14,10],[240,214,204,212,166,142,136,146,76,46,35,40]))
def pebbles(S,t,front):
    p=step(t); T=p
    for i,(x,k,s,t0,v,h,b) in enumerate(PEB):
        if (b>.45)!=front: continue
        y=ledge(x)-s*.3; u=max(0,T-t0) if t>=8.5 else 0; up=230*h*smooth(u/3.6)+4*u; xx=x+v*34*smooth(u/3)+5*sin(u*1.3+i); yy=y-up+3*sin(u*1.7+i); c=light_at(t,xx,yy); rock(S,xx,yy,k,s,(rnd(i,'r')*360+u*v*70),tuple((.42+.62*smooth(u))*a*b for a,b in zip(c,(1.,1-.22*min(u,1),1-.52*min(u,1)))),z=-8 if front else 6)
def fall(t):
    """the Marotte on its way down the stone fingers: world x,y (middle of the stick), rot"""
    K=[(10.875,(-96,-120),0),(11.0,(-70,-74),38),(11.125,(-30,-8),84),(11.25,(-44,-14),150),(11.375,(-72,52),215),(11.5,(-92,106),262),(11.625,(-118,88),318),(11.75,(-150,168),392),(11.875,(-190,196),455),(12.0,(-226,300),520),(12.125,(-262,440),585)]
    p=step(t); v=K[0]
    for k in K:
        if p>=k[0]-1e-6: v=k
    return v
def scene_set(S,t,hold=None,blurry=-.5,fpos=None,only_back=False,cg=None):
    """everything behind the actors. returns the masks"""
    kc,kg=kcold(t),kgold(t); lx,ly=(CJ[0]-20,CJ[1]-60) if t<9 else (lerp(CJ[0]-20,RC[0],smooth(prog(t,9,10.3))),lerp(CJ[1]-60,RC[1],smooth(prog(t,9,10.3)))); R=rgold(t)
    m0=lamp(S,lx,ly,R*.95,z=500); m1=lamp(S,lx,ly,R*.85); px,py=-1013.8,-653.3; k=dict(anchor=(0,0),scale=.66,sharp=blurry); fp=fpos or (fool_state(t)['x'],fool_state(t)['y']-100)
    lit(S,'inner',px,py,kc*1.35,kg*.95,m0,z=1400,**k); stencils(S,(1400,)); figures(S,t,(1400,),fp,blurry=blurry)
    if not only_back: shaft(S,kc)
    lit(S,'right',px,py,kc*1.45,kg*1.25,m0,z=200,shadow=.7,shadow_blur=34,shadow_off=(-10,6),**k); stencils(S,(200,)); figures(S,t,(200,),fp,blurry=blurry)
    return m0,m1,kc,kg
def hand_c(S,kc,kg,m,front=False): lit(S,'handf' if front else 'hand',-192.9,-214.1,kc*1.25,kg*1.35,m,anchor=(0,0),scale=.28,**({} if front else dict(shadow=.55,shadow_blur=30,shadow_off=(-14,10))))
def stage(S,t,actor=True):
    m0,m1,kc,kg=scene_set(S,t); frz=8<=t<8.5
    lit(S,'root2',610,-690,kc*.9,kg*.5,m0,z=120,anchor=(.5,0),scale=.62,flip=True,shadow=.5,shadow_blur=24)
    ground(S,kc*1.7,kg*(1.9 if getattr(S,'floor',0) else 1),lamp(S,-330,430,520,pw=1.6) if getattr(S,'floor',0) else m1)
    lit(S,'col1',-556,424,kc*1.3,kg*.8,m1,z=230,anchor=(.5,1),scale=.40,shadow=.5,shadow_blur=20,shadow_off=(-8,8)); shade(S,-556,424,130,14,.7,z=230)
    shade(S,560,443,190,18,.8,z=60); lit(S,'col2',560,446,kc*1.3,kg*.8,m1,z=60,anchor=(.5,1),scale=.46,shadow=.5,shadow_blur=20)
    shade(S,20,446,470,26,.85); hand_c(S,kc,kg,m1)
    # compass in the stone hand, until it lets go
    if t<10.375:
        cx,cy=CJ; r=CROT+(1.2*sin(step(t)*30) if 9.9<t else 0); compass(S,cx,cy,CL,r,t,op=0,opacity=ramp(t,.04,.5,0,1),tint=tuple(a*ramp(t,.08,1.1,.05,1) for a in (1.15,.98,.72)) if t<8.5 else (1.25,1.02,.70),gild=.35,emit=.25,shadow=.4)
        hand_c(S,kc,kg,m1,front=True)
    shade(S,-240,446,190,18,.8); lit(S,'block',-240,452,kc*1.5,kg*.9,m1,anchor=(.5,1),scale=.50,shadow=.5,shadow_blur=14); lit(S,'drum',-318,458,kc*1.4,kg*.9,m1,z=-10,anchor=(.5,1),scale=.36,rot=-8,shadow=.4)
    drops(S,t); pebbles(S,t,False)
    if t>9.6: night(S,*RC,RR,.92*ramp(t,9.9,10.9))
    if True:
        st=fool_state(t)
        if t<5.5: shade(S,st['x'],450,86,9,.75)
        elif t<9 and not 5.7<t<6.3: shade(S,-94 if t>=8 else st['x'],139 if t>=8 else st['y']+1,58,7,.6 if t<8 else .38*(1-prog(t,8.5,9)))
        x,y,M,k=draw_fool(S,t,st)
        if kg>.2 and t>6.4:      # gold on the side that faces the light
            mm=lamp(S,CJ[0]-20,CJ[1]-70,60) if t<9.5 else lamp(S,RC[0],RC[1]+20,RR*1.2,pw=1.)
            k2={a:b for a,b in k.items() if not a.startswith('shadow') and a!='rim'}; st2=dict(st); [st2.pop(q) for q in('x','y','pose','flip')]; S.fool.draw(x,y,FH,tint=tuple((.42*kg if t<9.5 else .05)*g for g in GOLD),blend='add',mask=mm,**k2)
    if 10.375<=t<11.25:          # it comes to the open hand
        u=smooth(prog(step(t),10.375,11.25)); M0=S.fool.point(M,'foreR',172,184); compass(S,lerp(CJ[0],M0[0]+3,u),lerp(CJ[1],M0[1]-12,u)-26*sin(pi*u),lerp(CL,64,u),lerp(CROT,60,u)-0*u,t,op=0,tint=(1.25,1.02,.70),gild=.35,emit=.25,shadow=.4)
    if t>=10.875 and t<12.25:
        _,(mx,my),r=fall(t); marotte(S,t,mx,my,r,h=178,z=-90,gain=1.1,rim=.2)
    elif t>=12.25: marotte(S,t,-330,462,96,face='worry')
    pebbles(S,t,True)
    a0=math.atan2(-(tipxy()[1]-RC[1]),tipxy()[0]-RC[0]); 
    if t<8.5: star(S,*tipxy(),keys(t,[(0,64),(1.6,17)])+4*sin(tw(t)*4)+(13 if t>=8 else 0),keys(t,[(0,1.),(1.6,.8)])+(.7 if t>=8 else 0)); 
    else:
        pr=ease_io(prog(t,8.5,10.3),2.2); ring(S,*RC,RR,pr=pr if t<10.3 else 1.,k=keys(t,[(8.5,.75),(10.3,.8),(10.42,1.9),(11.0,1.05),(21,1.05)]),head=1. if 8.5<t<10.3 else 0,a0=a0)
    shaft(S,0)
    lit(S,'cap',318,478,kc*1.1,kg*.6,m1,z=-120,anchor=(.5,1),scale=.62,rot=104,shadow=.5)
    lit(S,'left',-1013.8,-653.3,kc*1.35,kg*.55,m1,z=-250,anchor=(0,0),scale=.66,shadow=.7,shadow_blur=40,shadow_off=(14,6)); stencils(S,(-250,))
    lit(S,'root1',-905,-600,kc*.55,kg*.35,m1,z=-420,anchor=(.5,0),scale=.62,shadow=.5,shadow_blur=26); lit(S,'root1',905,-600,kc*.5,kg*.3,m1,z=-460,anchor=(.5,0),scale=.78,flip=True,shadow=.5,shadow_blur=26)
    motes(S,t,kc,kg if t>8.5 else kg*.4,RC if t>9 else (CJ[0]-20,CJ[1]-60))
DROPS=[(1.7,218,120),(4.35,218,120),(6.35,218,120),(7.5,218,120)]
def drops(S,t):
    """water from the roots. At the touch it hangs in the air; afterwards it falls up"""
    T=tw(t); xy=[]; up=max(0,t-8.5)
    for t0,x,z in DROPS:
        u=T-t0
        if 0<u<1.05 and t<8: xy.append((x,-330+720*u*u))
    if t>=8: xy=[(218,-168),(218,-64),(218,66)]; xy=[(x,y-90*up*up-20*up) for x,y in xy]
    if xy and t<11.8: q=np.array(xy,float); S.points(np.repeat(q,2,0),np.tile([[9,20],[4,9]],(len(q),1)),np.tile([[.55,.80,.78,.8],[1.5,1.6,1.4,1.]],(len(q),1)),z=120)
def tipxy():
    s=CL/2660; a=math.radians(CROT); vx,vy=855,2523; return CJ[0]+s*(vx*cos(a)-vy*sin(a)),CJ[1]+s*(vx*sin(a)+vy*cos(a))
TX,TY=tipxy()
def marotte(S,t,x,y,rot,h=None,face='shock',z=0,gain=1.,**fx):
    h=h or 104.; a=math.radians(rot); hh=h*.5; S.mar.draw(x-sin(a)*hh,y+cos(a)*hh,h,t=t,rot=rot,face=face,seed=9,tint=tuple(gain*c for c in light_at(t,x,y)),shadow=.45,z=z,**fx)
def cam_wide(t):
    q=tw(t); f=lambda z:z/1600   # focal helper
    x=keys(q,[(0,TX),(1.0,TX),(3.0,-268),(5.0,-240),(7.0,-84),(8.0,-76),(11.4,-140),(20.5,-140)]); y=keys(q,[(0,TY+40),(1.0,TY+40),(3.0,116),(5.0,120),(5.625,126),(7.0,-4),(8.0,-12),(8.8,-78),(9.6,-88),(20.5,-94)]); z=keys(q,[(0,0),(1.0,0),(3.0,530),(5.0,560),(5.625,575),(7.0,960),(8.0,1000),(9.0,890),(10.2,880),(20.5,880)]); return x,y,z
def floor_shot(S,t):
    """the Marotte on the floor, close; far above, the ring"""
    S.camera(x=-150,y=34,z=60+30*(t-11.9)); S.floor=1; stage_back(S,t); S.floor=0; p=step(t)
    # poses: falls in, hits, bounces, rolls, lies still
    K=[(11.875,-560,-120,-128),(12.0,-520,322,-74),(12.125,-480,190,-50),(12.25,-452,330,-77),(12.375,-430,286,-68),(12.5,-420,334,-75)]; v=K[0]
    for k in K:
        if p>=k[0]-1e-6: v=k
    _,x,y,r=v; S.camera(); S.points([[x+420,520],[x+300,505]],[[1500,120],[900,60]],[(0,.01,.01,.8),(0,.01,.01,.8)],screen=True)
    H=2000; a=math.radians(r); hh=H*.86; S.mar.draw(x-sin(a)*hh,y+cos(a)*hh,H,t=t,rot=r,face='shock',swap={'eyes':'up','brows':'sad','mouth':'wobble'} if p>=12.625 else {},pose=dict(head=pick(p,[(11.875,18),(12.0,-22),(12.125,14),(12.25,-10),(12.375,14),(12.5,24),(12.625,27)]),crest=pick(p,[(11.875,-24),(12.0,30),(12.125,-16),(12.25,14),(12.5,0)]),earL=pick(p,[(11.875,30),(12.0,-30),(12.25,12),(12.5,0)]),earR=pick(p,[(11.875,-30),(12.0,30),(12.25,-10),(12.5,0)]),thread=pick(p,[(11.875,60),(12.0,-40),(12.25,20),(12.5,4)])),seed=9,tint=(1.0,.80,.56),shadow=.55,shadow_blur=22,shadow_off=(-10,18),rim=.25,screen=True)
def stage_back(S,t): stage(S,min(max(t,12.3),12.9))
def close(S,t):
    """the face"""
    p=step(t); S.camera(x=-150-10*smooth(prog(t,13,17)),y=-60,z=830+60*(t-13)); mad=15.0<=p<15.75; kg=kgold(t)*(.95 if not mad else .62)
    m0,m1,kc,_=scene_set(S,t,blurry=1.9,fpos=(0,0),only_back=True)
    S.camera(zoom=1+.05*smooth(prog(t,13,17)),y=2)
    dim=.62; S.shader('uniform float K; vec4 image(vec2 p){ float d=length(p-vec2(-.05,.0)); return vec4(.02,.012,.01,K*smoothstep(.2,1.9,d)+.18); }',dict(K=.6))
    night(S,-40,10,500,.55)
    ring(S,-40,10,500+2*sin(t*2),k=(1.25 if not mad else 1.7),px=3.4,z=0)
    motes_close(S,t)
    e='orig' if 0 else pick(p,[(13,'wide'),(13.375,'tight'),(13.5,'goldwide'),(14.0,'gold'),(15.0,'goldwide'),(15.75,'gold'),(16.625,'gold')]); b=pick(p,[(13,'up'),(13.375,'flat'),(13.5,'up'),(14.25,'up'),(15.0,'wild'),(15.75,'calm')]); mo=pick(p,[(13,'o'),(13.5,'o'),(14.125,'smile'),(14.375,'laugh'),(15.0,'mad'),(15.75,'smile')])
    cr=pick(p,[(13,(0,0,0)),(13.25,(3,-8,10)),(13.75,(9,-24,30)),(13.875,(12,-30,38)),(14.0,(-20,5,20)),(14.125,(-36,8,34)),(14.25,(-21,5,20)),(14.375,(-26,6,25)),(15.0,(-32,7,30)),(15.75,(-22,5,21)),(16.375,(9,-24,30)),(16.5,(5,-14,18)),(16.625,(0,0,0)),(16.75,(-18,4,17))]); hd=pick(p,[(13,-6),(13.375,-2),(13.5,-8),(14.125,-2),(14.375,4),(14.5,2),(14.625,5),(14.75,3),(15.0,0),(15.75,-3)])
    H=3230; hx,hy=-90,2716; tint=(1.12,.90,.62) if not mad else (1.0,.66,.36)
    pose=add(dict(torso=0,head=hd,armL=42,foreL=20,armR=-44,foreR=-66,h_compass=62),{} if mad else dangle(p,.9)); pose['crest']=cr
    S.fool.draw(hx,hy,H,t=15. if mad else t,pose=pose,swap={'eyes':e,'brows':b,'mouth':mo},parts_fx={'eyes':dict(emit=(.30 if e.startswith('gold') else 0)*(1.5 if mad else 1))},tint=tint,shadow=.55,shadow_blur=26,shadow_off=(10,18),rim=.22,seed=4,show=('compass',))
    if 16.2<=t<16.54:
        u=(t-16.2)/.333; o=smooth(prog(u,0,.38))*(1-smooth(prog(u,.62,1.))); S.points([[812,-330],[812,-330]],[[1500,1500],[620,620]],[(.22*o,.10*o,.42*o,1),(.35*o,.22*o,.75*o,1)],blend='add'); outsider(S,t*1.7,812,-330,138,open=o)
def motes_close(S,t):
    r=np.random.RandomState(6); n=70; x=r.uniform(-960,960,n)+20*np.sin(t*.5+r.uniform(0,6,n)); y=((r.uniform(0,1100,n)-(t-13)*r.uniform(30,110,n))%1150)-575; S.points(np.stack([x,y],1),r.uniform(3,11,n),np.stack([1.3*np.ones(n),.85*np.ones(n),.35*np.ones(n),r.uniform(.15,.7,n)],1),blend='add')
def final(S,t):
    u=smoother(prog(t,17,20.6)); f=330/RR; z1=1600*(1-1/f); z=lerp(330,z1,u); fz=1600/(1600-z); y1=RC[1]+40/f; S.camera(x=lerp(-120,RC[0],u),y=lerp(16,y1,u),z=z); stage(S,t)
def draw(S,t):
    S.post.update(vig=.45,paper=.42,bloom=.55,sat=1.04,contrast=1.04,grain=.026); S.sun=(.45,.4)
    if t<11.875: x,y,z=cam_wide(t); S.camera(x=x,y=y,z=z); stage(S,t); S.post.update(fade=0)
    elif t<13: floor_shot(S,t)
    elif t<17: close(S,t)
    else: final(S,t)
