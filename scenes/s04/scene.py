import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
from kit.outsider import outsider
import numpy as np, skia, math
DUR=20.; P='assets/plates/s04/'; C='assets/cut/s04/'; FO='assets/cut/fool/'
sin,cos,pi=math.sin,math.cos,math.pi
# ---- the room, in world units at rest ----
RC=(-176.,-134.); RR=117.             # the ring
COLD=(1.,1.,1.); GOLD=(1.0,.66,.26)
KN=[(-158,205),(-92,137)]             # knuckles used as stairs
CJ=(0.,57.); CL=150.; CROT=168.       # compass in the stone hand: joint, length, lean
def setup(S):
    for n in 'inner_c inner_a right_c right_a left_c left_a ground_c ground_a hand_c hand_a handf_c handf_a col1_c col1_a col2_c col2_a cap_c cap_a drum_c drum_a block_c block_a root1_c root1_a root2_c root2_a'.split(): setattr(S,n,S.tex(P+n+'.png'))
    S.fool=Puppet(S,C+'motley_w'); S.fool2=S.foolc=Puppet(S,C+'motley2'); S.mar=Puppet(S,FO+'marotte'); S.comp=Puppet(S,FO+'compass')
    S.figs={(k,p):S.tex(C+f'fig{k}_{p}.png') for k in 'ABCD' for p in('still','lean','reachL','reachR','awe','hide')}; S.heads={(k,l):S.tex(C+f'head{k}_{l}.png') for k in 'ABCD' for l in('shut','dl','dr','d','ul','ur','u')}; S.dgrab=S.tex(C+'figD_grab.png'); S.grab=[S.tex(C+f'grab{i}.png') for i in(0,1)]; S.eyes=[S.tex(C+f'eye{i}.png') for i in range(4)]
    S.sten=[S.tex(C+f'stencil{i}.png') for i in range(5)]; S.peb=[S.tex(C+f'pebble{i}.png') for i in range(4)]; paths(S)
# ---- time and light ----
def tw(t): return t if t<8 else 8. if t<8.5 else t-.5        # the world stops for half a second at the touch
def kcold(t): return ramp(t,.05,1.5,0,1)*(1 if t<8.5 else ramp(t,8.7,11.2,.60,.24))
def kgold(t):
    if t<8.5: return .42*ramp(t,0,1.3,.12,1)*(1+.05*sin(tw(t)*5.1)+.03*sin(tw(t)*8.7))
    return keys(t,[(8.5,.95),(8.9,.80),(9.3,.74),(10.3,1.05),(10.45,1.75),(11.1,1.30),(21,1.30)])
def rgold(t): return keys(t,[(8.499,120),(8.5,250),(9.2,240),(10.3,330),(10.5,560),(11.3,520),(17,620),(21,640)])
MASK='uniform vec2 CC; uniform float RD; uniform float PW; vec4 image(vec2 p){ float d=length(p-CC)/RD; return vec4(1,1,1,pow(1./(1.+d*d),PW)); }'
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
            elif p>=6.875: s=('lean','look')
        elif t<17:
            s=('reach' if p<8.75 and n in 'ce' else 'lean','look') if p<8.875+.125*(i%4) else ('awe','look')
            if 15.0<=p<15.75: s=('hide','shut')
        else: s=('awe','look') if p<18.375+.125*(i%4) else ('hide','shut' if p<19.0+.125*(i%4) else 'look')      # they cheered too early: the thing pulls his arm. They cover up, then dare one look
        o[n]=s
    return o
def look(fx,fy,x,y):
    a=math.atan2(y-fy,x-fx); dx,dy=x-fx,y-fy
    if abs(dx)<60: return 'd' if dy>0 else 'u'
    return ('d' if dy>-40 else 'u')+('l' if dx<0 else 'r')
def figures(S,t,zs,fpos,lum=1.,blurry=-.5,only=None):
    """paint them all on one sheet, then multiply that sheet into the stone"""
    p=step(tw(t)); G=game(t); ff=getattr(S,'fpx',None) or S.project(fpos[0],fpos[1],0)
    with S.group(blend='mul'):
        for n,k,x,y,h,z,fl in FIG:
            if z not in zs: continue
            po,hd=G[n]; s=h/1000; hy=y-(1130-150)*s; q=S.project(x,hy,z); l=hd if hd=='shut' else look(*q,*ff); toL=ff[0]<q[0]
            if po=='reach': po='reachL' if toL else 'reachR'
            lean=0 if po=='still' else (-3 if toL else 3)*(1 if po!='awe' else 0); j=(rnd(n,p,1)-.5)*.6*(po!='still'); kw=dict(z=z,emit=1.5*lum,sharp=blurry)
            S.sprite(S.figs[k,po],x,y,scale=s,anchor=(.5,1350/1400),rot=lean+j,**kw)
            a=math.radians(lean); hx=x+sin(a)*1010*s; S.sprite(S.heads[k,l],hx,y-cos(a)*1010*s,scale=s*1.42,rot=lean*2.2+(9 if l.endswith('l') else -9 if l.endswith('r') else 0)*(l[0]=='d')+j*2,**kw)
STEN=[(-690,-60,64,-250,0,-8),(-745,30,60,-250,1,12),(-700,120,56,-250,3,-4),(-760,200,62,-250,4,6),(-110,-176,46,1400,0,8)]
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
RING='''uniform vec2 CC; uniform float RD,PX,A0,PR,K,HD,DR;
vec4 image(vec2 p){ vec2 q=p-CC; float r=length(q); float a=atan(q.y,q.x); float da=mod(DR*(a-A0),6.2831853); float on=PR>=1.?1.:smoothstep(PR*6.2831853+.004,PR*6.2831853-.004,da)*step(.0001,PR);
 float d=abs(r-RD); float core=smoothstep(PX*1.25,PX*.35,d); float halo=exp(-d/(PX*7.))*.34+exp(-d/(PX*30.))*.10; float lf=fbm(vec2(cos(a),sin(a))*RD/PX*.045+3.); float fk=smoothstep(.62,.80,fbm(vec2(cos(a),sin(a))*RD/PX*.16+vec2(r/PX*.10,9.))); core=smoothstep(PX*(1.05+.55*lf),PX*(.25+.35*lf),d)*(.62+.62*lf); float dust=fk*smoothstep(PX*5.5,PX*1.2,d)*.55; float k=(core*2.7+dust+halo*.62)*on;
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
    if t>=T_PEN[1]: r=r0+80*ramp(t,10.4,10.7); J=np.array([TX,TY])-turn(B,r); return J[0],J[1],r,OPEN      # done: it lifts the middle leg out and leans on the stone
    r=r0+360*pen(t); J=np.array(RC)-turn(A,r); return J[0],J[1],r,OPEN
# ---- the Fool ----
FH=184.
TOUCH=dict(torso=12,head=-24,armL=154,foreL=15,armR=-34,foreR=-24,legL=3,shinL=0,legR=-24,shinR=52,crest=-16); TSQ=1.11
HOP=[-88.8,138.5]    # from reach.py: toe on the knuckle, open hand on the compass tip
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
    S.paths={}; X1=-560.
    path(S,'w1',.25,1.875,lambda p:tiptoe(p,-1),X1,True); q=path(S,'w2',2.5,2.75,tiptoe,0.,True); k=X1-q[0]; S.paths['w2']=[v+k for v in q]; q=path(S,'w3',3.875,4.5,tiptoe,0.,True); k=S.paths['w2'][-1]-q[0]; S.paths['w3']=[v+k for v in q]; global PATHS; PATHS=S
PATHS=None
NO=lambda p:dict(m_head=pick(p,[(7.375,0),(7.5,-17),(7.625,15),(7.75,-15)]),m_crest=pick(p,[(7.375,0),(7.5,12),(7.625,-12),(7.75,12)]))
def fool_state(t):
    """x, y, flip, pose, face kwargs, for the wide and middle shots. flat = he stands: feet turned out and set on the ground at y"""
    t=climb(t) if t<T0 else t; p=step(t); S=PATHS; X1=-560.; X2=S.paths['w2'][-1]; X3=S.paths['w3'][-1]; F=dict(flat=True,y=434,mface='worry')
    if p<2.0: return dict(F,x=on(S,'w1',p,.25),flip=False,pose=add(tiptoe(p,-1),dict(head=6,torso=3)),face='worry',swap={'eyes':'left'})      # he backs in, watching the way he came
    if p<2.5: return dict(F,x=X1,flip=True,pose=dict(torso=-9,head=-9 if p>2.1 else 6,armL=34,foreL=38,armR=-20,foreR=-24,legL=8,legR=-10,crest=-20 if p>2.1 else 10),face='shock' if p<2.25 else 'stare',mface='shock')
    if p<2.875: return dict(F,x=on(S,'w2',p,2.5),flip=True,pose=add(tiptoe(p),dict(head=-6)),face='curious')
    if p<3.5: return dict(F,x=X2,flip=True,pose=dict(torso=6,head=(9 if p<3.25 else 4,0,0,-1,1),armR=-30,foreR=-74,m_stick=78,m_head=(0 if p<3.125 else (-14 if int(p*8)%2 else 6)),m_crest=0 if p<3.125 else -14,armL=12,foreL=10,legL=5,legR=-7,crest=8),face='smug' if p<3.25 else 'worry',mface='worry' if p<3.125 else 'shock',swap={'eyes':'left'} if p<3.25 else {'eyes':'left','brows':'up'})
    if p<3.875: return dict(F,x=X2,flip=True,pose=dict(torso=-9,head=-10 if p>3.6 else -4,armR=-30,foreR=-70,m_stick=74,armL=40,foreL=44,crest=-22 if p<3.7 else -8,legL=8,legR=-10),face='shock' if p<3.625 else 'stare',mface='shock' if p<3.7 else 'worry')
    if p<4.5: return dict(F,x=on(S,'w3',p,3.875),flip=True,pose=add(tiptoe(p),dict(m_stick=0)),face='smug',mface='worry' if p<4.125 else 'shock')
    if p<5.0: return dict(F,x=X3,flip=False,pose=dict(torso=6,head=7 if p>4.6 else -4,armL=46,foreL=28,legR=10,legL=-8,crest=18 if p<4.75 else 6),face='shock' if p<4.75 else 'stare',mface='shock' if p<4.75 else 'worry')
    if p<5.5: u=prog(p,4.875,5.5); return dict(F,x=X3+(-306-X3)*u,flip=True,pose=walk(p,2.2,1.25),face='curious')
    # up the fingers: crouch, stretch, land, every time
    crouch=lambda **k:{**dict(torso=20,legL=52,shinL=-84,legR=34,shinR=-78,armL=-34,foreL=20,armR=26,foreR=-30,head=-20,crest=14),**k}
    up=lambda **k:{**dict(torso=10,armL=150,foreL=8,armR=-30,foreR=-20,legL=18,shinL=-10,legR=-30,shinR=16,head=-14,crest=20),**k}
    if p<5.625: return dict(F,x=-300,flip=True,squash=.93,pose=crouch(),face='concentrate')
    if p<5.75: return dict(x=-270,y=392,flip=True,squash=1.08,pose=up(),face='concentrate',mface='shock')
    if p<6.0: return dict(F,x=-240,y=366,flip=True,squash=.90 if p<5.875 else .97,pose=crouch(armL=30,foreL=50) if p<5.875 else crouch(torso=12,legL=34,shinL=-54,legR=20,shinR=-48,armL=60,foreL=40,head=-24,crest=-8),face='concentrate')
    if p<6.125: return dict(F,x=-236,y=366,flip=True,squash=1.07,pose=dict(torso=6,armL=152,foreL=8,armR=-20,foreR=-24,legL=4,legR=-10,head=-20,crest=-10),face='concentrate')
    if p<6.375: i=int(p*8+.5)%2; return dict(x=-194,y=302-8*i,flip=True,squash=1.04,pose=dict(torso=-6,armL=136,foreL=14,armR=-20,foreR=-30,legL=40 if i else -14,shinL=-50 if i else 10,legR=-28 if i else 34,shinR=20 if i else -44,head=-14),face='worry',mface='shock')
    if p<6.5: return dict(x=-176,y=236,flip=True,pose=dict(torso=34,head=-30,armL=70,foreL=-40,armR=-60,foreR=-20,legL=84,shinL=-96,legR=-6,shinR=16,crest=16),face='concentrate',mface='shock')
    if p<6.75: return dict(F,x=-160,y=206,flip=True,squash=.91 if p<6.625 else .98,pose=crouch() if p<6.625 else crouch(torso=8,legL=30,shinL=-48,legR=18,shinR=-44,armL=44,foreL=40,head=-26,crest=-8),face='happy' if p<6.625 else 'wonder',mface='shock')
    if p<6.875: return dict(x=-128,y=132,flip=True,squash=1.08,pose=dict(torso=8,armL=120,foreL=20,armR=-60,foreR=-20,legL=36,shinL=-20,legR=-30,shinR=18,head=-14,crest=18),face='concentrate',mface='shock')
    x,y=-97,139; G=dict(F,x=x,y=y,flip=True)
    if p<8.0: return dict(G,squash=.92,pose=crouch(armL=50,foreL=30),face='concentrate',mface='shock')
    if t<8.5: return dict(x=HOP[0],y=HOP[1],flip=True,squash=TSQ,pose=TOUCH,face='wonder',mface='shock')
    # lifted
    u=smooth(prog(p,8.625,10.375)); cy=RC[1]+.52*FH; x,y=HOP; x=x+(RC[0]-x)*u; y=y+(cy-y)*u
    if p<8.875: v=prog(p,8.5,8.875); return dict(x=x,y=y,flip=True,squash=TSQ,pose={**TOUCH,'head':-24+10*v,'legR':-24-12*v,'shinR':52-20*v,'legL':3+14*v,'crest':-16+26*v},face='shock',mface='shock')
    i=int(p*8+.5)//2%2
    if p<10.25: return dict(x=x,y=y,flip=True,pose=add(dict(torso=-8,head=-12,armL=128,foreL=28,armR=-52,foreR=-26,legL=44,shinL=-52,legR=-20,shinR=30,crest=-14) if i else dict(torso=7,head=6,armL=150,foreL=-8,armR=-22,foreR=-50,legL=8,shinL=-14,legR=-38,shinR=8,crest=14),dangle(p,1.7)),face='shock',mface='cry')
    if p<10.375: return dict(x=x,y=y+6,flip=False,squash=.95,pose=dict(torso=16,head=14,armL=36,foreL=86,armR=-30,foreR=-96,legL=66,shinL=-104,legR=34,shinR=-92,crest=26),face='shock',swap={'eyes':'tight'},mface='cry')      # curls up, and opens like a star when the circle shuts
    k=1-smooth(prog(p,19.0,19.625)); sw=sin(p*2.6)*k; w=sin(p*1.7)*k; o=dict(armR=4*w,foreR=0,armL=5*sw,head=3*w,torso=2.5*sw,legL=4*sw,legR=-3*w,shinR=5*sw); f='wonder' if p<11.5 else 'power'; mf='shock'; sws={}
    if p<10.625: o=dict(armL=8,armR=-10,legL=8,legR=-8,crest=-10,head=-4); f='shock'
    if 11.25<=p<11.625: o=add(o,dict(armR=pick(p,[(11.25,-10),(11.5,12)]),torso=pick(p,[(11.25,-3),(11.5,4)]))) 
    if 18.0<=p<19.0:      # the compass pulls. He did not do that.
        o=pick(p,[(18.0,dict(armR=-14,foreR=-12,torso=4)),(18.125,dict(armR=-20,foreR=26,torso=9,head=-20,legL=14,legR=-10,crest=-24)),(18.25,dict(armR=38,foreR=24,torso=-8,head=-14,legL=-8,legR=10,crest=20)),(18.375,dict(armR=-16,foreR=30,torso=8,head=-20,legL=14,legR=-12,crest=-22)),(18.5,dict(armR=20,foreR=-14,torso=-3,head=-18,legL=-4,legR=4,crest=-8)),(18.75,dict(armR=6,foreR=-16,torso=-2,head=-6))]); f='power'; sws={'eyes':'goldwide','brows':'sad','mouth':'o' if p<18.5 else 'wobble'}
    P_=add(FLOAT,o,{a:b*k for a,b in dangle(p,1.5).items()})
    if 18.125<=p<18.25 or 18.375<=p<18.75: P_['head']=(-8,0,0,-1,1)      # he looks at his own hand
    return dict(x=x,y=y+3*sin(p*1.9)*k,flip=False,pose=P_,face=f,swap=sws,show=('marotte',) if p<10.625 else () if p<11.5 else ('compass',),mface=mf)
def tiptoe(p,d=1,sp=1.):
    """high knees, soft feet: four clear poses to a step. d=-1 walks backwards"""
    i=int(math.floor(d*p*8*sp+1e-6))%8; L=[(42,-52,-20,4),(50,-30,-28,10),(36,-6,-16,4),(26,-6,-2,-3)]; a=L[i%4]; b=dict(legL=a[0],shinL=a[1],legR=a[2],shinR=a[3]) if i<4 else dict(legR=a[0],shinR=a[1],legL=a[2],shinL=a[3]); return dict(b,torso=7,head=-5,armL=30+6*(i%2),foreL=44,armR=-12,foreR=-26,crest=6*(1 if i%2 else -1))
def light_at(t,x,y):
    kc,kg=kcold(t),kgold(t); lx,ly=(CJ[0]-20,CJ[1]-60) if t<10 else RC; d=math.hypot(x-lx,y-ly)/(rgold(t)*.8); g=kg*1/(1+d*d)**1.1; c=kc*(keys(t,[(0,1.62),(5.4,1.62),(7.2,1.08)])+.10*math.exp(-((x+120)/380)**2)); g=1.9*g/(1+.85*g); e=ramp(t,9.6,10.6,1.,.78); return tuple(e*(c*a+g*b) for a,b in zip((.50,.70,.68),(1.06,.84,.60)))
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
    f=dict(st or fool_state(t)); x,y,pose,flip=f.pop('x'),f.pop('y'),f.pop('pose'),f.pop('flip'); tint=light_at(t,x,y-80); fr=8.<=t<8.5; sq=f.get('squash',1.); gy=y
    if f.pop('flat',False): pose=flatpose(pose); f['show']=tuple(f.get('show',('marotte',)))+('flat',); y=y+1-(max(v[1] for g in soles(S,pose,flip,x,y,sq) for v in g)-y)
    if (5.625<=t<T0 or 8.5<=t<13.5) and 'openL' not in f.get('show',()): f['show']=tuple(f.get('show',('marotte',)))+('openL',); pose=dict(pose,foreLo=pose.get('foreL',0)+(42 if step(t)>=10.375 else 0))      # the same bare hand as in the close shot
    f.setdefault('show',('marotte',)); k=dict(t=8. if fr else t,pose=pose,flip=flip,z=z,seed=4,sharp=.3,shadow=.45,shadow_off=(3,6),shadow_blur=8,rim=0.,sat=ramp(t,8.8,10.2,.74,1.),**f); k.update(kw)
    if t<T0:
        k.update(shadow=0.,sat=.66); flat='flat' in k['show']; fx_=x; near=t<5.5
        M=daylight(S,lambda:S.fool.draw(x,y,FH,**k),x,y,FH,tuple(a*b for a,b in zip(tint,(1.30,1.48,1.36))),tuple(a*b for a,b in zip(tint,(.12,.21,.24))),cast=(x,gy-3,.56 if near else .4,.26 if near else .07,.21) if flat else None); return x,y,M,k
    M=S.fool.draw(x,y,FH,tint=tint,parts_fx=eyefx(f.get('face')),**k); 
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
        if (b>.45)!=front: continue
        y=ledge(x)-s*.3; u=max(0,T-t0) if t>=8.5 else 0; up=230*h*smooth(u/3.6)+4*u; xx=x+v*34*smooth(u/3)+5*sin(u*1.3+i); yy=y-up+3*sin(u*1.7+i); c=light_at(t,xx,yy); rock(S,xx,yy,k,s,(rnd(i,'r')*360+u*v*70),tuple((.42+.62*smooth(u))*a*b for a,b in zip(c,(1.,1-.22*min(u,1),1-.52*min(u,1)))),z=-8 if front else 6)
def fall(t):
    """the Marotte on its way down the stone fingers: world x,y (middle of the stick), rot"""
    K=[(10.625,(-104,-214),20),(10.75,(-62,-236),58),(10.875,(-24,-226),104),(11.0,(-6,-120),150),(11.125,(-20,-16),196),(11.25,(-72,52),215),(11.375,(-92,106),262),(11.5,(-118,88),318),(11.625,(-150,168),392),(11.75,(-190,226),455),(11.875,(-226,300),520),(12.0,(-262,440),585)]
    p=step(t); v=K[0]
    for k in K:
        if p>=k[0]-1e-6: v=k
    return v
def scene_set(S,t,hold=None,blurry=None,fpos=None,only_back=False,cg=None):
    """everything behind the actors. returns the masks"""
    blurry=SOFT if blurry is None else blurry
    kc,kg=kcold(t),kgold(t); lx,ly=(CJ[0]-20,CJ[1]-60) if t<9 else (lerp(CJ[0]-20,RC[0],smooth(prog(t,9,10.3))),lerp(CJ[1]-60,RC[1],smooth(prog(t,9,10.3)))); R=rgold(t)
    m0=lamp(S,lx,ly,R*.95,z=500); m1=lamp(S,lx,ly,R*.85); px,py=-1013.8,-653.3; k=dict(anchor=(0,0),scale=.66,sharp=blurry); fp=fpos or (fool_state(t)['x'],fool_state(t)['y']-100)
    lit(S,'inner',px,py,kc*1.35,kg*.95,m0,z=1400,**k); stencils(S,(1400,)); figures(S,t,(1400,),fp,blurry=blurry)
    if not only_back: shaft(S,kc)
    lit(S,'right',px,py,kc*1.45,kg*1.25,m0,z=200,shadow=.95,shadow_blur=80,shadow_off=(-58,8),**k); 
    if kc>.3: S.sprite(S.right_c,px,py,z=200,tint=(.62*kc,.80*kc,.78*kc),blend='add',mask=lamp(S,330,-60,210,z=200),**k)
    if t>9.2: S.sprite(S.right_a,px,py,z=200,tint=tuple(1.5*kg*ramp(t,9.2,10.5)*g for g in GOLD),blend='add',mask=lamp(S,RC[0]+150,RC[1]+120,210,z=200),**k)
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
    shade(S,20,446,470,26,.85); hand_c(S,kc,kg,m1)
    # compass in the stone hand, until it lets go
    if t<8.5:
        cx,cy=CJ; r=CROT; compass(S,cx,cy,CL,r,t,op=0,opacity=ramp(t,.04,.5,0,1),tint=tuple(a*ramp(t,.08,1.1,.05,1) for a in (.98,.88,.66)),contrast=1.2,emit=.12,shadow=.5)
        hand_c(S,kc,kg,m1,front=True)
    shade(S,-240,446,190,18,.8); lit(S,'block',-240,452,kc*1.5,kg*.9,m1,anchor=(.5,1),scale=.50,shadow=.5,shadow_blur=14); lit(S,'drum',-318,458,kc*1.4,kg*.9,m1,z=-10,anchor=(.5,1),scale=.36,rot=-8,shadow=.4)
    drops(S,t); pebbles(S,t,False)
    rr=RR*tight(t)
    if t>8.8: night(S,*RC,rr*(1 if t>=10.3 else 1.12),.92*ramp(t,8.8,9.7),ed=.985 if t>=10.3 else .45)
    if 8.5<=t<10.875: jx,jy,jr,op=drawing_compass(t); compass(S,jx,jy,CL,jr,t,op=op,tint=CT,contrast=1.25,emit=.10,shadow=.5)
    if True:
        st=fool_state(t)
        if st.get('flat'): shade(S,st['x']+(6 if st['flip'] else -6),st['y']+1,84 if t<5.5 else 60,9 if t<5.5 else 7,.95); shade(S,st['x'],st['y']+1,34,5,.9)
        elif 8<=t<9: shade(S,-94,140,46,6,.85*(1-prog(t,8.5,8.9)))
        x,y,M,k=draw_fool(S,t,st)
        if t>=17:      # his eyes are still rings of gold, however small he is
            for ex in(145,458): star(S,*S.fool.point(M,'eyes',ex,163),5.5,.75)
        if kg>.2 and t>6.4:      # gold on the side that faces the light
            mm=lamp(S,CJ[0]-20,CJ[1]-70,60) if t<9.5 else lamp(S,RC[0],RC[1]+20,RR*1.2,pw=1.)
            k2={a:b for a,b in k.items() if not a.startswith('shadow') and a!='rim'}; solid(S,mm,lambda:S.fool.draw(x,y,FH,tint=tuple((.30*min(kg,.7) if t<9.5 else .05)*g for g in GOLD),**k2))
    if 10.875<=t<11.5:          # it comes to the open hand, two poses after the stick has gone
        u=smooth(prog(step(t),10.75,11.5)); M0=S.fool.point(M,'foreR',172,184); jx,jy,jr,op=drawing_compass(10.8); compass(S,lerp(jx,M0[0],u),lerp(jy,M0[1]-10,u)-16*sin(pi*u),lerp(CL,64,u),jr+(270+360-jr)*u,t,op=op*(1-u),tint=CT,contrast=1.25,emit=.10,shadow=.5)
    if t>=10.625 and t<12.25:
        _,(mx,my),r=fall(t); marotte(S,t,mx,my,r,h=lerp(118,178,prog(step(t),10.625,11.0)),z=-90*prog(step(t),10.625,11.0),gain=1.1,rim=.2)
    elif t>=12.25: marotte(S,t,-330,462,96,face='worry')
    pebbles(S,t,True)
    a0=math.atan2(-(tipxy()[1]-RC[1]),tipxy()[0]-RC[0]); 
    if t<8.5: star(S,*tipxy(),keys(t,[(0,64),(1.6,17)])+4*sin(tw(t)*4)+(13 if t>=8 else 0),keys(t,[(0,1.),(1.6,.8)])+(.7 if t>=8 else 0)); 
    elif t<T_PEN[0]: star(S,TX,TY,34,1.5); star(S,*RC,60*prog(t,8.75,8.875),1.)
    else:
        pr=max(0.,pen(t)); ring(S,*RC,rr,pr=pr if t<10.3 else 1.,k=keys(t,[(8.5,.75),(10.3,.8),(10.42,1.9),(11.0,1.05),(21,1.05)]),head=1. if 8.875<t<10.3 else 0,a0=a0,dr=-1.)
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
    if t>=8: xy=[(218,-168),(231,-40),(207,96)]; xy=[(x,y-90*up*up*(1-.2*i)-20*up) for i,(x,y) in enumerate(xy)]
    if xy and t<11.8: q=np.array(xy,float); S.points(np.repeat(q,2,0),np.concatenate([np.array([[8,19],[3.4,8]])*(.62,1.25,.85)[i%3] for i in range(len(q))]),np.tile([[.55,.80,.78,.8],[1.5,1.6,1.4,1.]],(len(q),1)),z=120)
def tipxy():
    s=CL/2660; a=math.radians(CROT); vx,vy=855,2523; return CJ[0]+s*(vx*cos(a)-vy*sin(a)),CJ[1]+s*(vx*sin(a)+vy*cos(a))
TX,TY=tipxy()
def marotte(S,t,x,y,rot,h=None,face='shock',z=0,gain=1.,**fx):
    h=h or 104.; a=math.radians(rot); hh=h*.5; S.mar.draw(x-sin(a)*hh,y+cos(a)*hh,h,t=t,rot=rot,face=face,seed=9,tint=tuple(gain*c for c in light_at(t,x,y)),shadow=.45,z=z,**fx)
def tight(t):
    """the ring shrinks round him when the compass pulls"""
    return 1-.10*(ramp(t,18.0,18.17)-ramp(t,18.5,19.1))
def cam_wide(t):
    q=tw(t)+(.45*smooth(prog(t,5.4,6.5)) if t<T0 else 0)
    x=keys(q,[(0,TX),(.8,TX),(2.6,-330),(3.6,-318),(5.0,-296),(7.0,-84),(8.0,-76),(11.4,-140),(20.5,-140)]); y=keys(q,[(0,TY+40),(.8,TY+40),(2.6,185),(5.0,185),(5.75,156),(7.0,14),(8.0,-12),(8.8,-78),(9.6,-88),(20.5,-94)]); z=keys(q,[(0,0),(.8,0),(2.6,690),(5.0,700),(5.75,690),(7.0,900),(8.0,1000),(9.0,890),(10.2,880),(20.5,880)]); return x+3*jolt(t),y+9*jolt(t),z+26*jolt(t)
def medium(S,t):
    """his head in front, theirs behind: the joke in one look"""
    p=step(t); u=smooth(prog(t,2.625,3.875)); S.camera(x=-905+16*u,y=12,z=1370+40*u); ff=(-1200,60) if p<3.25 else (-300,60)
    kc,kg=kcold(t),kgold(t); m0=lamp(S,CJ[0]-20,CJ[1]-60,rgold(t)*1.6,z=1400); k=dict(anchor=(0,0),scale=.66)
    lit(S,'inner',-1013.8,-653.3,kc*1.25,kg*.95,m0,z=1400,**k); stencils(S,(1400,)); st=fool_state(t); S.fpx=(-520,-60); figures(S,t,(1400,),(0,0)); S.fpx=None
    S.shader('vec4 image(vec2 p){ float d=smoothstep(-.1,-1.05,p.y)*.75+smoothstep(.9,1.9,abs(p.x-.1))*.55; return vec4(.004,.014,.018,clamp(d,0.,.92)); }',{})
    S.camera(x=-6*u,y=0,z=20*u); H=2150; f=dict(st); [f.pop(q) for q in('x','y','flat','flip')]; pose=dict(f.pop('pose'),armL=-6 if p<3.5 else 12,foreL=14 if p<3.5 else 26); bob={2.625:-14,2.75:4}.get(p,0) if p<2.875 else 0
    kw=dict(t=t,pose=pose,flip=True,seed=4,show=('marotte',),shadow=.5,shadow_blur=26,shadow_off=(14,16),rim=.16,**f); X=-420+(-40 if p<2.75 else 0); Y=2040+bob
    [kw.pop(q) for q in('shadow','shadow_blur','shadow_off','rim')]; daylight(S,lambda:S.foolc.draw(X,Y,H,**kw),X,Y-H*.55,H*.45,(.80,.98,.95),(.17,.25,.28),dw=.02,rk=.10,gx=.42,ek=.6); mm=lamp(S,640,-160,560); solid(S,mm,lambda:S.foolc.draw(X,Y,H,tint=tuple(.50*g for g in GOLD),**kw))
# ---- the turning point, close: 6.5 to 9.0. They beg him not to; he does it anyway with his bare hand; it wakes
T0,TC,TW,T1=6.5,8.125,8.625,9.5         # cut in, contact, it wakes, cut out
TH,TXY=2500,(-165,2105)
TP=dict(torso=7,head=-13,armL=29,foreLh=130,handLh=(-174,0,0,-1,1),armR=-13,foreR=-6,crest=16)
def tpose(p):
    """his part: pose, faces, dx, dy, is the sleeve being pulled. Angles of the reaching arm from solve_touch.py"""
    W=dict(eyes='wide',brows='up')
    def R(to,dx,dy,a,f,h,hd,cr,ar=-9,**k): return dict(torso=to,head=hd,armL=a,foreLh=f,handLh=(h,0,0,-1,1),armR=ar,foreR=-6,crest=cr,**k),dx,dy
    back=lambda a:(a,0,0,-1,1)      # head turned round to the child
    if p<6.625: q,sw=R(1,-26,40,-10,124,-147,-8,-10),dict(W,mouth='o')
    elif p<6.75: q,sw=R(3,-14,20,-4,141,-159,-11,-2),dict(W,mouth='o')
    elif p<6.875: q,sw=R(6,8,0,13,142,-162,-13,10),dict(W,mouth='smile')
    elif p<7.0: q,sw=R(-13,-78,18,6,158,-201,3,-30,-12,earL=16,earR=-20,tasL=30,tasR=30),dict(eyes='tiny',brows='up',mouth='o')      # tug
    elif p<7.125: q,sw=R(-10,-66,14,-2,158,-182,-3,16,-11,tasL=-18,tasR=-18),dict(eyes='tiny',brows='up',mouth='o')
    elif p<7.625: i=int(round(p*8))%2; q,sw=R(-7-i,-52-6*i,10+2*i,-6+i,158,-174-4*i,back(4+4*i),-8+5*i,-10),dict(eyes='left',brows='sad',mouth='wobble')      # he looks at the child. It shakes its head
    elif p<7.75: q,sw=R(-5,-46,8,-4,157,-172,back(9),-14,-10),dict(eyes='right',brows='up',mouth='flat')      # the eyes have already gone back
    elif p<7.875: q,sw=R(0,-26,4,0,157,-169,-6,0,-10),dict(eyes='wide',brows='sad',mouth='smirk')
    elif p<8.0: q,sw=R(4,-8,0,13,148,-170,-10,8,-11),dict(eyes='wide',brows='sad',mouth='smirk')
    elif p<TC: q,sw=R(6,8,-2,19,135,-160,-13,14,-13),dict(W,mouth='smirk')
    elif p<8.625: q,sw=(dict(TP),14,-4),dict(W,mouth='o')
    elif p<8.75: q,sw=R(1,-14,2,18,143,-158,-9,2,-13),dict(eyes='tiny',brows='up',mouth='o')
    else: i=int(round(p*8))%2; q,sw=R(-9,-46-8*(1-i),6,26,149,-147,-2-3*i,-30+6*i,-12,earL=20,earR=-24,tasL=34-12*i,tasR=34-12*i),dict(eyes='tight' if p<8.875 else 'tiny' if p<9.0 else 'left',brows='wild' if p<9.0 else 'up',mouth='o')
    return q[0],sw,q[1],q[2],6.875<=p<8.75
CLR=1800; PIN,EYE=(870,2504),(674,1789)      # length of the compass here; the point and the hole of the leg he touches, from the joint, in px of legB
def leg_pt(jx,jy,r,q,L=CLR): k=L/2660; v=turn((q[0]*k,q[1]*k),r); return jx+v[0],jy+v[1]
def solid(S,mask,fn):
    """gold light on a whole puppet at once, so that no joint shows through another"""
    with S.group(keep=True) as g: fn()
    S.layer(g,blend='add',mask=mask)
def told(t):
    """the poses keep their old numbers; contact, slit and half open eye, and his fright last longer"""
    return t if t<8.5 else 8.49 if t<TW else 8.5 if t<8.875 else 8.625 if t<9.0 else t-.25
def touch(S,t):
    fr=TC<=t<TW; q=TC if fr else t; p=step(told(t)); u=smooth(prog(q,T0,TC)); F=S.fool2; M=F.solve(TXY[0]+14,TXY[1]-4,TH,TP,True,jitter=0); tx,ty=F.point(M,'handLh',292,46); tx+=5; ty-=3
    wk=ramp(t,TW,9.0); hot=(.35 if t>=TC else 0)+wk*1.1; kg=.62+.12*u+.03*sin(q*5)*(not fr)+.85*hot; reach=520+90*u+(90 if t>=TC else 0)+420*ramp(t,8.97,9.3)
    r=CROT+(0 if t<8.95 else (2.2 if int(t*24)%2 else -1.6)); jx,jy=leg_pt(tx,ty,r,(-PIN[0],-PIN[1])); ex,ey=leg_pt(jx,jy,r,EYE)
    wall=dict(anchor=(0,0),scale=.66,sharp=.6)
    S.camera(x=172-OFF+8*u,y=-52,z=2050+30*u); S.sprite(S.inner_c,-1013.8,-653.3,z=1400,tint=tuple(c*(1-.22*wk) for c in (.92,1.02,1.0)),**wall); S.camera(x=-OFF,z=24*u); ml=lamp(S,tx,ty,reach,pw=1.1)
    S.camera(x=172-OFF+8*u,y=-52,z=2050+30*u); S.sprite(S.inner_a,-1013.8,-653.3,z=1400,tint=tuple(.62*kg*g for g in GOLD),blend='add',mask=ml,**wall); S.camera(x=-OFF,z=24*u)
    # the child on the wall: leans on, is lifted onto its toes when it pulls, says no with its whole head, is dragged along, hides its eyes
    out=p>=6.75; let=p>=8.75; no=pick(p,[(T0,0),(7.125,-13),(7.25,12),(7.375,-13),(7.5,12),(7.625,-6),(7.75,0)]); ln=pick(p,[(T0,4),(6.75,8),(6.875,-9),(7.0,-7),(7.125,-4),(7.625,-2),(7.875,3),(8.0,6),(8.75,-6)]); cx=-752+pick(p,[(T0,0),(6.875,-6),(7.0,-2),(7.875,10),(8.0,20),(8.75,-14)]); cy=556; cs=.74; a=math.radians(ln); hx,hy=cx+sin(a)*1010*cs+1.1*no,cy-cos(a)*1010*cs
    hd='shut' if let else 'dr' if p>=7.0 and p<7.125 else 'ur' if p<7.125 or no>0 or p>=7.625 else 'u'
    with S.group(blend='mul'):
        S.sprite(S.dgrab if out else S.figs['D','lean'],cx,cy,scale=cs,anchor=(.5,1350/1400),rot=ln,emit=1.5,sharp=0); S.sprite(S.heads['D',hd],hx,hy,scale=cs*1.62,rot=ln*1.2+no-2,emit=1.5,sharp=0)
    S.shader('uniform float K; vec4 image(vec2 p){ float d=smoothstep(-.45,.45,p.x)*.94; d=max(d,smoothstep(-.35,-1.15,p.y)*.8); return vec4(.004,.012,.016,clamp(d*K,0.,.95)); }',dict(K=1-.25*wk))
    # the finger of the stone king, far right, black until the light comes
    hk=dict(anchor=(0,0),scale=1.12); hx0,hy0=HANDP; S.sprite(S.hand_c,hx0,hy0,tint=(.22,.27,.27),**hk); S.sprite(S.hand_a,hx0,hy0,tint=tuple(.55*kg*g for g in GOLD),blend='add',mask=lamp(S,tx,ty,reach*.8,pw=1.2),**hk)
    if 8.95<=t<9.42: ring(S,tx,ty,60+1950*ease_in(prog(t,8.95,9.4),1.4),k=1.1*(1-.8*prog(t,9.1,9.4)),px=3.2)      # the first circle runs out over the wall
    S.points([[tx,ty],[tx,ty]],[[760+500*hot,760+500*hot],[250+130*hot,250+130*hot]],[(.10+.20*hot,.06+.12*hot,.02+.04*hot,1),(.13+.34*hot,.085+.22*hot,.03+.09*hot,1)],blend='add')
    # the compass: dead metal, its eye shut. The light runs down the leg and opens it
    s_=CLR/2660; kw=dict(t=8.,rot=r,pose=dict(legB=0),jitter=0); fx_,fy_=leg_pt(jx,jy,r,(-855,2523)); S.comp.draw(fx_,fy_,CLR,tint=(.42,.42,.38),contrast=1.15,shadow=.5,**kw); ed=0 if p<8.625 else 2 if p<8.75 else 3; ed=1 if 8.5<=p<8.625 else ed; er=pick(p,[(T0,24),(8.75,20)]); es=.44 if ed<3 else .52
    S.sprite(S.eyes[ed],ex,ey,scale=es,rot=er,tint=(.86,.80,.66) if ed==0 else (.62,.56,.42),shadow=.4,shadow_blur=8)
    def metal(): S.comp.draw(fx_,fy_,CLR,tint=tuple(1.0*c for c in (1.,.74,.38)),**kw); S.sprite(S.eyes[ed],ex,ey,scale=es,rot=er,tint=(1.,.80,.46) if ed<2 else (.50,.40,.20))
    mk=lamp(S,tx,ty,190+60*hot,pw=1.3)
    solid(S,mk,metal)
    if t>=TW:
        n=1+int(7*ramp(t,TW,8.875)); 
        for i in range(n): w=i/7; solid(S,lamp(S,lerp(tx,ex,w),lerp(ty,ey,w),62 if i<n-1 or n==8 else 95,pw=3.),lambda:S.comp.draw(fx_,fy_,CLR,tint=(.42,.30,.13),**kw))
        solid(S,lamp(S,ex,ey,110,pw=2.),metal)
    for nm in ('handf',): S.sprite(S.handf_c,hx0,hy0,tint=(.22,.27,.27),shadow=.5,shadow_blur=24,**hk); S.sprite(S.handf_a,hx0,hy0,tint=tuple(.55*kg*g for g in GOLD),blend='add',mask=lamp(S,tx,ty,reach*.8,pw=1.2),**hk)
    # him: cold on the side of the wall, gold on the side of the light
    pose,sw,dx,dy,pull=tpose(p); shk=pick(p,[(T0,-6),(6.75,10),(6.875,-16),(7.0,14),(7.125,-15),(7.25,15),(7.375,-15),(7.5,15),(7.625,-10),(7.875,8),(8.0,-10),(TC,-4)]); pose={**pose,'m_stick':58,'m_head':shk,'m_crest':-.9*shk}; X,Y=TXY[0]+dx,TXY[1]+dy; op=p<6.75 or 6.875<=p<7.625 or p>=8.75
    kw=dict(t=q,pose=pose,flip=True,seed=4,swap={**sw,'handLh':'open' if op else 'point','armR':'pull' if pull else 'rest'},mface='worry' if p<8.5 else 'shock',show=('reach','marotte'),jitter=0 if p>=7.875 else .5)
    M=F.draw(X,Y,TH,tint=tuple(c*(1-.5*wk) for c in (.42,.57,.59)),sat=.9,shadow=.6,shadow_blur=30,shadow_off=(-20,14),rim=.0,**kw)
    solid(S,lamp(S,tx-70,ty+50,reach*1.12,pw=1.15),lambda:F.draw(X,Y,TH,tint=tuple(min(1.02,.86*kg+.12)*g for g in (1.,.70,.36)),**kw))
    if out:      # the painted arm has left the wall
        gx,gy=F.point(M,'armR',165+130+44,215+130-34) if pull else F.point(M,'armR',165+130+(90 if not let else 190),215+130-(60 if not let else 170))
        sx0,sy0=cx+82*cs*cos(a)+844*cs*sin(a),cy-844*cs*cos(a)+82*cs*sin(a); an=math.atan2(gy-sy0,gx-sx0); d=math.hypot(gx-sx0,gy-sy0); sc=.62; ga=dict(scale=sc,sx=max(1.,d/(705*sc)),crop=(max(0.,.712-d/(sc*1000)),0,1,1),anchor=(.712,226/420),rot=math.degrees(an),sharp=0); S.sprite(S.grab[1 if pull else 0],gx,gy,tint=tuple(c*(1-.4*wk) for c in (.68,.80,.64)),shadow=.6,shadow_off=(5,14),shadow_blur=10,**ga); S.sprite(S.grab[1 if pull else 0],gx,gy,tint=tuple(.34*kg*g for g in GOLD),blend='add',mask=lamp(S,tx-70,ty+50,reach*1.12,pw=1.15),**ga)
    S.points([[tx,ty],[tx,ty]],[[70+26*sin(q*4)*(not fr)+90*hot]*2,[20+30*hot]*2],[(.55+.5*hot,.36+.36*hot,.13+.14*hot,1),(1.5+.8*hot,1.2+.7*hot,.7+.5*hot,1)],blend='add')
    if ed==3: S.points([[ex,ey]],[[420,420]],[(.16,.10,.035,1)],blend='add')
    motes_touch(S,q)
HANDP=(-128,-560); OFF=48
def motes_touch(S,q):
    r=np.random.RandomState(9); n=46; x=r.uniform(-500,960,n)+14*np.sin(q*.6+r.uniform(0,6,n)); y=((r.uniform(0,1100,n)+q*r.uniform(6,26,n))%1150)-575; d=np.hypot(x-560,y+160); g=np.clip(1.3-d/600,.08,1); S.points(np.stack([x,y],1),r.uniform(2.5,7,n),np.stack([1.2*g,.85*g,.42*g,r.uniform(.2,.7,n)],1),blend='add')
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
def cpose(c):
    """the face, 13.125 to 17.125 in its own numbers: pose, faces, is he mad"""
    p=step(c); mad=15.0<=p<15.75
    e=pick(p,[(13,'wide'),(13.375,'tight'),(13.5,'goldwide'),(14.0,'gold'),(15.0,'goldwide'),(16.125,'golddn1'),(16.25,'golddn2'),(16.75,'golddn1'),(16.875,'goldwide')]); b=pick(p,[(13,'up'),(13.375,'flat'),(13.5,'up'),(14.25,'up'),(15.0,'wild'),(15.75,'sad')]); mo=pick(p,[(13,'o'),(13.5,'o'),(14.125,'smile'),(14.375,'laugh'),(15.0,'mad'),(15.75,'wobble')])
    cr=pick(p,[(13,(0,0,0)),(13.25,(3,-8,10)),(13.75,(9,-24,30)),(13.875,(12,-30,38)),(14.0,(-20,5,20)),(14.125,(-36,8,34)),(14.25,(-21,5,20)),(14.375,(-26,6,25)),(15.0,(-32,7,30)),(15.75,(-14,3,13)),(15.875,(-22,5,21))]); hd=pick(p,[(13,-6),(13.375,-2),(13.5,-8),(14.125,-2),(14.375,4),(14.5,2),(14.625,5),(14.75,3),(15.0,0),(15.625,6),(15.75,8),(15.875,5)])
    # both arms go up beside the head: left upper arm, left forearm, right arm, shoulders up or down, torso
    q=pick(p,[(13,(-4,0,2,18,3)),(13.375,(-8,-4,6,32,4)),(13.5,(9,8,-12,-26,-7)),(13.625,(6,5,-8,-14,-5)),(14.0,(-1,2,-2,10,-1)),(14.125,(-3,0,1,18,1)),(14.25,(-4,-1,3,24,2)),(14.375,(8,6,-10,-30,4)),(14.5,(2,1,-2,10,-3)),(14.625,(9,7,-12,-34,5)),(14.75,(2,1,-2,12,-3)),(14.875,(12,8,-14,-40,2)),(15.0,(16,14,-26,-62,-6)),(15.125,(13,10,-22,-50,-5)),(15.625,(4,3,-6,-10,-1)),(15.75,(-8,-6,4,40,4)),(15.875,(-2,2,-5,12,2))]); br=2.0*sin(p*2.2)*(0 if mad else 1 if p<15.75 else .4)
    j=1 if int(p*8)%2 else -1; pose=add(dict(torso=-3+q[4],head=hd+3,armL=CA[0]+q[0]+br,foreLo=CA[1]+q[1]+(5*j if mad else 0),armR=-104+q[2]-br,foreR=-20,h_compass=50+(9*j if mad else 0),root=(0,0,q[3])),{} if mad else dangle(p,.9 if p<15.75 else .35)); pose['crest']=cr
    return pose,{'eyes':e,'brows':b,'mouth':mo},mad
CA=(101,78); CH,CXY=3230,(-90,2790)
def cclock(t): return t-.75 if t<15.625 else t-.625
def close(S,t):
    """the face. 13.875 to 17.75"""
    c=cclock(t); t=c; pose,sw,mad=cpose(c); e=sw['eyes']; S.camera(x=-150-10*smooth(prog(t,13,17)),y=-60,z=830+60*(t-13)); kg=kgold(t)*(.95 if not mad else .62)
    m0,m1,kc,_=scene_set(S,t,blurry=1.9,fpos=(0,0),only_back=True)
    S.camera(zoom=1+.05*smooth(prog(t,13,17)),y=2)
    S.shader('uniform float K; vec4 image(vec2 p){ float d=length(p-vec2(-.05,.0)); return vec4(.02,.012,.01,K*smoothstep(.2,1.9,d)+.18); }',dict(K=.6))
    night(S,-40,10,500,.55)
    ring(S,-40,10,(500 if not mad else 474)+2*sin(t*2),k=(1.25 if not mad else 1.7),px=3.4,z=0)
    motes_close(S,t)
    hx,hy=CXY; tint=(1.12,.90,.62) if not mad else (1.0,.66,.36); kw=dict(pose=pose,swap=sw,seed=4,show=('compass','openL'))
    M=S.fool2.draw(hx,hy,CH,t=15. if mad else t,parts_fx={'eyes':dict(emit=(.30 if e.startswith('gold') else 0)*(1.5 if mad else 1))},tint=tint,shadow=.55,shadow_blur=26,shadow_off=(10,18),rim=.18,**kw)
    if OUT0<=t<OUT1:      # tiny and steady. Its light turns his cheek violet, and one eye goes to it, alone
        o=smooth(prog(t,OUT0,OUT0+.15))*(1-smooth(prog(t,OUT1-.15,OUT1)))
        with S.group(keep=True) as g: S.fool2.draw(hx,hy,CH,t=t,tint=(.62,.38,1.72),sat=.75,**kw)
        ck=S.fool2.point(M,'head',*CK); S.layer(g,mask=lamp(S,ck[0],ck[1],140,pw=1.9),opacity=.92*o); S.layer(g,mask=lamp(S,OX-120,OY-30,190,pw=1.7),opacity=.75*o)
        S.fool2.draw(hx,hy,CH,t=t,tint=tint,parts_fx={'eyes':dict(emit=.30)},hide=[n for n in S.fool2.parts if n!='eyes'],**kw)      # the eyes stay gold
        S.points([[OX,OY],[OX,OY]],[[230,230],[104,104]],[(.17*o,.07*o,.36*o,1),(.26*o,.16*o,.58*o,1)],blend='add'); outsider(S,t*1.1,OX,OY,34,open=o)
OUT0,OUT1,OX,OY=16.0,16.8,452,346
CK=(545,800)      # his cheek, on the side of the crystal, in pixels of the head
def motes_close(S,t):
    r=np.random.RandomState(6); n=70; x=r.uniform(-960,960,n)+20*np.sin(t*.5+r.uniform(0,6,n)); y=((r.uniform(0,1100,n)-(t-13)*r.uniform(30,110,n))%1150)-575; S.points(np.stack([x,y],1),r.uniform(3,11,n),np.stack([1.3*np.ones(n),.85*np.ones(n),.35*np.ones(n),r.uniform(.15,.7,n)],1),blend='add')
def final(S,t):
    u=smoother(prog(t,TF,19.7)); f=330/RR; z1=1600*(1-1/f); z=lerp(690,z1,u); fz=1600/(1600-z); y1=RC[1]+40/f; S.camera(x=lerp(-136,RC[0],u),y=lerp(-44,y1,u),z=z); stage(S,t)
TB,TD,TF=12.75,13.875,17.75      # cuts: the floor, the face, the last wide
SH=.875      # after the touch everything runs this much later than the numbers in the functions above say
def climb(t): return t if t<5.75 else t+.125 if t<6.375 else t+.25      # two resting poses are left out on the way up
def draw(S,t):
    """0 wide, 2.625 closer, 3.875 wide, 6.5 the touch, 9.5 wide, 12.75 floor, 13.875 the face, 17.75 wide"""
    S.post.update(vig=.45,paper=.42,bloom=.55,sat=1.04,contrast=1.04,grain=.02,sharpen=0.); S.sun=(.45,.4)
    if 2.625<=t<3.875: medium(S,t)
    elif T0<=t<T1: touch(S,t); S.post.update(bloom=.45,vig=.4)
    elif t<TB: s=t if t<T0 else t-SH; x,y,z=cam_wide(s if s>5 else s); S.camera(x=x,y=y,z=z); stage(S,s)
    elif t<TD: floor_shot(S,t-SH)
    elif t<TF: close(S,t)
    else: final(S,t)
