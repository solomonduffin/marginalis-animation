"""s24 Winter, dusk. Simon Bening, Gathering Twigs (Getty Ms. 50 verso, CC0). The picture itself, cut in layers; bake.py makes the layers.
X, Y below are pixels of the scan. One scene group is painted by daylight, a second group holds the snow that lies (as an order: who turns white first); one shader puts them together and lets the evening come."""
import json,math
from kit import *
import numpy as np, skia
DUR=8.; P='assets/plates/s24/'; C='assets/cut/s24/'; K=1920/4150.; CX,CY=2415.,1451.; F=1600.
X0,Y0,X1,Y1=290,268,4552,2640
sx=lambda X:(X-CX)*K
sy=lambda Y:(Y-CY)*K
_Z=[(0,2600),(950,2600),(1150,2100),(1400,1500),(1700,850),(1900,480),(2000,360),(2400,60),(2560,0),(2900,-90)]
def zy(Y): return float(np.interp(Y,[a for a,_ in _Z],[b for _,b in _Z]))      # how far away the ground is at the height Y of the picture
# ---- when
STRIKE=.375; STOP=.875; LOOK=.875; HAND=1.125; LAND=1.625; TOHAND=1.75; TURN=2.5; BEND=2.875; LIFT=3.125; SHOULDER=3.375; GO1=3.5; NUDGE=4.; UP1=4.125; RISE=4.375; GOB=4.625; GO2=4.75
WOMAN=5.5; LAMP=5.75; FAR2=6.125; FAR3=6.375; BOAT=5.
def dusk(p): return ramp(p,2.5,6.5,0,1,ease=lambda u:u)      # very evenly, a little with each pose
def lying(p): return keys(p,[(0,0.),(1.4,.02),(2.6,.13),(4.5,.42),(6.6,.62),(8,.66)],ease=lambda u:u)
def setup(S):
    for n in('bg','ltree','oak','house','door_dark','lit','sn_bg','sn_ltree','sn_oak','sn_house'): setattr(S,n,S.tex(P+n+'.png'))
    S.J={n:json.load(open(P+n+'.json')) for n in('ltree','oak','house','door_dark','lit')}; S.J['pole']=json.load(open(C+'pole.json'))
    S.red=Puppet(S,C+'red_rig'); S.blue=Puppet(S,C+'blue_rig'); S.wblue=Puppet(S,C+'wblue_rig'); S.pole=S.tex(C+'pole.png'); S.roll=S.tex(C+'roll.png'); S.bun=S.tex(C+'bundle.png')
    a=np.zeros((60,120,4),np.uint8); yy,xx=np.mgrid[0:60,0:120]; r=np.hypot((xx-60)/(52+4*np.sin(yy*.4)),(yy-30)/(22-5*(xx<44))); a[...,3]=(np.clip((1-r)/.12,0,1)*255).astype(np.uint8); S.step_=S.tex(a,key='s24step')      # a footprint: no snow there
    S.flk=[S.tex(flake(i),key=f's24flake{i}') for i in range(7)]; S.field=field()
def flake(i,n=96):
    """a snowflake as a miniature painter sets it down: a dab of lead white, or a small star of strokes, with a thin grey-blue shade"""
    a=np.zeros((n,n,4),np.uint8); s=skia.Surface(a); c=s.getCanvas(); r=np.random.RandomState(40+i); c.translate(n/2,n/2)
    for dx,col in((2.5,skia.Color(92,116,138,150)),(0,skia.Color(250,250,246,255))):
        c.save(); c.translate(dx,dx*1.2)
        if i<3:
            q=skia.Path(); m=11
            for k in range(m+1): an=k/m*2*math.pi; rr=29*(1+.05*np.sin(an*2+i)+.09*np.random.RandomState(i*50+k%m).normal()); (q.moveTo if k==0 else q.lineTo)(rr*math.cos(an),rr*.94*math.sin(an))
            c.drawPath(q,skia.Paint(AntiAlias=True,Color=col,PathEffect=skia.CornerPathEffect.Make(14)))
        else:
            k=(6,5,6,8)[i-3]; pa=skia.Paint(AntiAlias=True,Color=col,Style=skia.Paint.kStroke_Style,StrokeWidth=(9,11,8,7)[i-3],StrokeCap=skia.Paint.kRound_Cap); rr=np.random.RandomState(i)
            for j in range(k):
                an=2*math.pi*j/k+rr.uniform(-.12,.12)+i; L=rr.uniform(31,39); c.drawLine(0,0,L*math.cos(an),L*math.sin(an),pa)
                if i in(3,5):
                    for w in(-.5,.5): b=.62*L; c.drawLine(b*math.cos(an),b*math.sin(an),b*math.cos(an)+11*math.cos(an+w*1.6),b*math.sin(an)+11*math.sin(an+w*1.6),pa)
            c.drawCircle(0,0,8,skia.Paint(AntiAlias=True,Color=col))
        c.restore()
    s.flushAndSubmit(); a=a[...,[2,1,0,3]] if skia.kN32_ColorType==skia.kBGRA_8888_ColorType else a; al=a[...,3:4].astype(float)/255; o=a.astype(float); o[...,:3]=np.where(al>0,o[...,:3]/np.maximum(al,1e-3),0); return np.clip(o,0,255).astype(np.uint8)
def field():
    """every flake of the picture: when it comes in, where, how near (0 far .. 1 near), which drawing"""
    r=np.random.RandomState(1510); L=[]; t=-1.2
    while t<DUR:
        rate=np.interp(t,[-1.2,.8,1.6,2.8,4.5,8],[1.6,2.6,7.,16.,22.,22.]); t+=r.exponential(1/rate); n=r.rand()**1.7
        L.append((t,r.uniform(-1000,1000),n,r.randint(0,7),r.uniform(0,6.28),r.uniform(.6,1.4),r.uniform(0,360)))
    return L
def snowfall(S,p,near):
    by={}
    for t0,x,n,k,ph,sw,ro in S.field:
        if (n>.80)!=near: continue
        d=p-t0
        if d<0: continue
        v=72+130*n; y0=-565+(640*rnd(t0,'y') if n<.45 and t0>1.2 else 0); y=y0+v*d; end=(sy(1500+700*rnd(t0,'e')) if n<.45 else sy(2100+560*rnd(t0,'e')) if n<=.80 else 600)
        if y>end: continue
        X=x-9*d+(10+16*n)*sw*math.sin(d*(1.3+.5*sw)+ph); s=(7+18*n**1.3)*(min(1,.34+d*2.6) if y0>-565 else 1);      # the far ones come out of the grey air anywhere, small first
        by.setdefault(k,[]).append((X,y,s*(1.25 if k>2 else 1.),(ro+math.sin(d*1.1+ph)*28)))
    for k,L in by.items(): L=np.array(L); S.points(L[:,:2],L[:,2],(1,1,1,1.),rot=L[:,3],img=S.flk[k],screen=True)
# ---- layers
def bgmesh(S,img):
    ys=np.array([Y0,600,900,1100,1250,1400,1550,1700,1800,1900,2000,2100,2200,2300,2400,2520,Y1],float); xs=np.linspace(X0,X1,9); pts=np.array([[S.project(sx(x),sy(y),zy(y)) for x in xs] for y in ys]); uv=np.array([[((x-X0)/(X1-X0),(y-Y0)/(Y1-Y0)) for x in xs] for y in ys]); S.mesh(img,pts,uv=uv,screen=True)
def lay(S,img,j,z,**fx): S.sprite(img,sx(j['x']),sy(j['y']),scale=K,anchor=(0,0),z=z,**fx)
ZL,ZH,ZO=zy(1880),zy(1985),zy(2560)
# ---- the two men
def hr(Y): return 1029*(Y-1642)/916.      # the older one, 1029 tall where he stands in the picture
def hb(Y): return 890*(Y-1642)/713.
def along(path,d):
    """point on the way home after d of its own 'near' steps: far away the steps are smaller"""
    x,y=path[0]
    for (xa,ya),(xb,yb) in zip(path,path[1:]):
        n=24
        for i in range(n):
            u=(i+.5)/n; X,Y=xa+(xb-xa)*u,ya+(yb-ya)*u; L=math.hypot(xb-xa,(yb-ya)*1.6)/n/((Y-1642)/800.)**.5
            if d<L: return X,Y
            d-=L; x,y=X,Y
    return path[-1]
R0,R1,R2=(1677,2558),(2000,2345),(2480,2392)
STEP=390.; HOME=[R2,(2860,2370),(3230,2130),(3420,1960),(3700,1880)]; BHOME=[(2885,2358),(3230,2130),(3420,1960),(3700,1880)]
VR=1090.; VB=900.
def stride(d,L=STEP):
    """slow, heavy steps: the leg angles for the way already gone"""
    a=d/L*math.pi; s=math.sin(a); return dict(legL=-24*s,legR=24*s,torso=0,root=(1.4*math.cos(a),0,-7*abs(math.cos(a))))
def bend(a,**k): return {'torso':a,'legL':-a,'legR':-a,**k}
def red(S,p):
    """returns the state of the older man: (X, Y, pose, options), or None when he has gone round the corner"""
    o=dict(flip=False,hide=['bundle'],face=None,h=None); X,Y=R0; n=lambda t0:int(round((p-t0)*8))
    if p<STOP:
        k=n(STRIKE); q=dict(armU=0,head=0)
        if k in(-3,-2,-1): q=bend(1.5,armU=(8,0,-4),head=1)
        elif k==0: q=bend(-3,armU=(-78,-20,20),head=-2)
        elif 1<=k<=4: q=bend(-7,armU=(-150,-44,86),head=-4)
        elif k==5: q=bend(-3,armU=(-85,-20,30),head=-1)
        return X,Y,q,o
    if p<TURN:
        k=n(STOP); arm=(-157,-48,95) if k==0 else (-164,-52,104)
        q=dict(armU=arm,head=0)
        if p>=LOOK:
            m=n(LOOK); q['head']=[(-8,-34,-3,-.72,1),(-20,-48,-5,-1,1),(-46,-54,-12,-1,1)][min(m,2)]; q['torso']=0
        if p>=HAND:
            m=n(HAND); q['armD']=[(-38,-8,4),(-74,-26,12),(-90,-34,16)][min(m,2)]; o['swap']={'armD':'open'}
        if p>=LAND: q['armD']=(-86,-34,19) if n(LAND)==0 else (-89,-34,16)
        if p>=TOHAND: q['head']=[(-18,-48,-5,-1,1),(-4,-46,0,-1,1),(2,-46,2,-1,1)][min(n(TOHAND),2)]
        return X,Y,q,o
    o['flip']=True; o['hide']=['bundle','hook']
    if p<BEND: u=min(1,(n(TURN)+1)/4.); X=R0[0]+(R1[0]-R0[0])*u; Y=R0[1]+(R1[1]-R0[1])*u; q=dict(armU=(-150,-30,70),**{k:v for k,v in stride(60+u*470).items() if k!='torso'}); return X,Y,q,o
    if p<GO1:
        X,Y=R1; k=n(BEND); o['hide']=['bundle','hook']
        if p<LIFT: q=[bend(-22,armU=(-150,-30,70),armD=(18,-20,0)),bend(-40,armU=(-160,-30,80),armD=(40,-60,20))][min(k,1)]; o['roll']='ground'
        elif p<SHOULDER: q=[bend(-26,armU=(-140,-30,50),armD=(40,-60,20)),bend(-8,armU=(-90,-20,20),armD=(30,-60,10))][min(n(LIFT),1)]; o['roll']='hands'
        else: q=[dict(torso=0,root=(3,0,8)),dict()][min(n(SHOULDER),1)]; o['hide']=['hook']; q=dict(q,bundle=(0,0,[14,-6,0][min(n(SHOULDER),2)]))
        return X,Y,q,o
    o['hide']=['hook']
    if p<NUDGE: u=(p-GO1)/(NUDGE-GO1); u=min(1,u+.0); X=R1[0]+(R2[0]-R1[0])*u; Y=R1[1]+(R2[1]-R1[1])*u; return X,Y,stride(430*u),o
    if p<GO2:
        k=n(NUDGE); q=dict(torso=[-3,-6,-6,-6,-3,0,0][min(k,6)],armD=[(40,-70,4),(62,-150,30,1,1.10),(64,-152,28,1,1.10),(62,-150,30,1,1.10),(52,-90,10),(20,-20,0),0][min(k,6)]); return R2[0],R2[1],q,o
    d=VR*(p-GO2); X,Y=along(HOME,d); q=stride(d+60)
    return (None if X>3660 else (X,Y,q,o))
def blue(S,p):
    """the younger man: ('kneel'|'stand', X, Y, pose, options)"""
    n=lambda t0:int(round((p-t0)*8))
    if p<RISE:
        c=p if p<2.5 else p-2.5; k=int(c*8+.01)      # he draws the cord tight: down, pull, hold, let go
        up=[0,0,0,1.6,3.4,4.2,4.2,4.2,4.2,4.2,4.2,2.,.6,0][min(k,13)] if p<UP1 else 0.
        h=0
        if p>=UP1: h=[8,17,22][min(n(UP1),2)]
        return 'kneel',0,0,dict(upper=up,head=-up*.4+h),dict(pull=up)
    if p<RISE+.125: return 'kneel',0,0,dict(upper=20,head=10),dict(pull=0)
    if p<GOB:
        k=n(RISE)-1; q=[bend(7,head=8,bundle=(12,10,190),root=(0,-30,10)),dict(root=(0,0,6),head=0),dict(head=-3)][min(k,2)]; return 'stand',BHOME[0][0],BHOME[0][1],q,{}
    d=VB*(p-GOB); X,Y=along(BHOME,d)
    return None if X>3660 else ('stand',X,Y,stride(d),{})
def shade(S,X,Y,w,z,k=.34): S.points([[sx(X),sy(Y)],[sx(X),sy(Y)]],[[w*K*1.5,w*K*.34],[w*K*.9,w*K*.2]],[(.05,.05,.08,k*.8),(.04,.04,.06,k)],z=z)
def ground_things(S,p,black=False):
    """what lies on the grass: the pole he let go, the bundle he will take up"""
    fx=dict(tint=(0,0,0)) if black else {}
    if p<LIFT:
        z=zy(2130)
        if not black: shade(S,2330,2128,560,z,.30)
        S.sprite(S.bun,sx(2330),sy(2142),scale=K*.94,anchor=(.5,1),flip=True,rot=8,z=z,**fx)
def polefx(S,p,**fx):
    j=S.J['pole']; n=int(round((p-HAND)*8)); a=[0,17,33,30,33][min(max(n+1,0),4)] if p>=HAND-.125 else 0; jolt=0
    k=int(round((p-STRIKE)*8))
    if k==1: jolt=1.2
    px,py=1440,2452; S.sprite(S.pole,sx(px),sy(py),scale=K,anchor=((px-j['x'])/j['w'],(py-j['y'])/j['h']),rot=a+jolt,z=0,**fx)
def men(S,p,t,black=False,far=False):
    """far: only those who are already at the corner of the cottage; they go behind it"""
    fx=dict(tint=(0,0,0),edge=0.) if black else dict(edge=0.); L=[]
    r=red(S,p); b=blue(S,p)
    if b and b[0]=='kneel':
        def kn():
            z=zy(2350); _,_,_,q,o=b; h=677*K
            if not black: shade(S,2900,2372,430,z,.30)
            S.sprite(S.bun,sx(2607),sy(2193),scale=K,anchor=(0,0),z=z,**fx); M=S.blue.draw(sx(2680+250),sy(1686+660),h,t=t,pose=q,seed=4,z=z,jitter=.35,**fx)
            a=S.blue.point(M,'upper',78-0,522-S.bluetop) if hasattr(S,'bluetop') else None
            if a and not black and p<RISE: e=(sx(2757),sy(2292)); S.draw2d(lambda c:[c.drawLine(a[0]-e[0],a[1]-e[1],0,0,skia.Paint(AntiAlias=True,StrokeWidth=w,Color=col,Style=skia.Paint.kStroke_Style)) for w,col in((2.6,skia.Color(66,44,30)),(1.2,skia.Color(196,170,120)))],x=e[0],y=e[1],w=300,h=300,z=z)
        L.append((2350,kn))
    elif b:
        def st():
            _,X,Y,q,o=b; h=hb(Y)*K; z=zy(Y)
            if not black: shade(S,X,Y+4,h/K*.36,z)
            S.wblue.draw(sx(X),sy(Y),h,t=t,pose=q,seed=5,z=z,jitter=.35,**fx)
        L.append((b[2],st))
    if r:
        def rd():
            X,Y,q,o=r; h=hr(Y)*K; z=zy(Y) if Y<2550 else 0
            if not black: shade(S,X,Y+2,h/K*.34,z)
            if o.get('roll')=='hands': u=int(round((p-LIFT)*8)); S.sprite(S.bun,sx(X+[240,160][min(u,1)]),sy(Y-[150,410][min(u,1)]),scale=K*.94,rot=[4,-8][min(u,1)],flip=False,z=z,**fx)
            M=S.red.draw(sx(X),sy(Y),h,t=t,pose=q,seed=3,z=z,flip=o['flip'],hide=o['hide'],swap=o.get('swap'),jitter=.35,**fx); S.redM=M
        L.append((r[1],rd))
    for y,f in sorted(L,key=lambda a:a[0]):
        if (y<1985)==far: f()
def prints(S,p):
    """dark steps in the thin snow: one at every change of the leg"""
    q=[]
    for path,t0,V,h0 in((HOME,GO2,VR,1.),(BHOME,GOB,VB,.9)):
        d=0; k=0
        while d<V*(p-t0)-60:
            X,Y=along(path,d); s=(Y-1642)/800.
            if X<3640: q.append((sx(X-20*s),sy(Y+(9 if k%2 else -9)*s),Y,s))
            d+=STEP/2; k+=1
    u=np.clip((p-GO1)/(NUDGE-GO1),0,1) if p>=GO1 else 0
    for k in range(int(u*4+.01)): v=k/4.; q.append((sx(R1[0]+(R2[0]-R1[0])*v),sy(R1[1]+(R2[1]-R1[1])*v+(9 if k%2 else -9)),R1[1]+(R2[1]-R1[1])*v,1.))
    return q
def house(S,p,**fx):
    lay(S,S.house,S.J['house'],ZH,**fx)
    if p>=WOMAN and not fx: lay(S,S.door_dark,S.J['door_dark'],ZH)
GRADE='''
uniform sampler2D A; uniform sampler2D N; uniform sampler2D Lm; uniform float k; uniform float amt; uniform float hor; uniform float lamp;
vec4 image(vec2 p){ vec2 u=gl_FragCoord.xy/R; vec3 c=texture(A,u).rgb; vec4 n=texture(N,u);
 float sv=amt<=0.?0.:.50*smoothstep(1.02-amt-.10,1.02-amt+.34,n.g)*smoothstep(.1,.2,n.g); float s=amt<=0.?0.:smoothstep(1.02-amt-.035,1.02-amt+.035,n.r)*smoothstep(.02,.10,n.r); s=max(s*.96,sv)*clamp(n.b/max(n.a,.02),0.,1.);
 c=mix(c,vec3(.90,.935,.95)*(.80+.215*n.r),s);
 vec3 day=c; float l=dot(c,vec3(.299,.587,.114));
 float g=exp(-pow((u.y-hor)/.13,2.))*smoothstep(.0,.45,k)*(1.-.35*smoothstep(.55,1.,k)); float pale=smoothstep(.45,.80,l)*smoothstep(hor-.17,hor-.02,u.y);
 vec3 m=mix(vec3(l),c,mix(1.,.62,k)); vec3 night=pow(max(m,0.),vec3(1.12))*vec3(.325,.440,.632)+vec3(.012,.020,.040);
 night*=mix(1.,.80+.35*smoothstep(1.,.42,u.y),pale);
 vec3 o=mix(c,night,k); o=mix(o,o*vec3(1.30,1.02,.80)+vec3(.10,.035,.0)*l,g*pale*.8);
 vec3 w=texture(Lm,u).rgb; o+=day*w*lamp;
 return vec4(o,1.); }'''
def lights(S,p):
    """where the lamp falls, multiplied into the paint: the wall, the snow before the door, the heap of wood"""
    a=[.0,.55,.8,1.][min(3,int(round((p-LAMP)*8))+1)] if p>=LAMP else 0.; fl=1+.035*math.sin(math.floor(p*4)*2.4)
    if a:
        z=ZH; q=[((3950,1700),(560,380),.55),((3782,1740),(300,330),.40),((3860,2060),(900,240),.55),((3700,2090),(620,170),.35),((4090,1850),(420,300),.20)]
        S.points([(sx(x),sy(y)) for (x,y),_,_ in q],[(w*K*1.5,h*K*1.5) for _,(w,h),_ in q],[(1.*e*a*fl,.60*e*a*fl,.20*e*a*fl,1) for *_,e in q],z=z,blend='add')
    for t0,X,Y,r in((FAR2,2262,1652,190),(FAR3,1672,1040,120)):
        if p>=t0: S.points([(sx(X),sy(Y))],[(r*K*1.7,r*K*1.1)],(.62*min(1,.5+(p-t0)*4),.36*min(1,.5+(p-t0)*4),.11,1),z=zy(Y),blend='add')
def lamps(S,p):
    if p>=LAMP:
        k=int(round((p-LAMP)*8)); lay(S,S.lit,S.J['lit'],ZH,opacity=[.55,.8,1.][min(k,2)],bright=1.16+.02*math.sin(math.floor(p*4)*2.4)); S.points([(sx(3950),sy(1700))],[(420*K,300*K)],(.30,.16,.045,1),z=ZH,blend='add')
    def pane(ps,col):
        def f(c):
            for x,y,w,h in ps: c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),skia.Paint(AntiAlias=True,Color=col))
        return f
    if p>=FAR2: z=zy(1652); S.draw2d(pane([(-9.5,-7,6,13),(-1,-7,6,13)],skia.Color(255,202,104)),key='w2',x=sx(2262),y=sy(1648),w=40,h=40,res=6,z=z); S.points([(sx(2262),sy(1650))],[(56,46)],(.22,.11,.033,1),z=z,blend='add')
    if p>=FAR3: z=zy(1040); S.draw2d(pane([(-3,-3.5,5.5,7)],skia.Color(255,204,112)),key='w3',x=sx(1682),y=sy(1036),w=30,h=30,res=6,z=z); S.points([(sx(1681),sy(1036))],[(40,34)],(.22,.11,.033,1),z=z,blend='add')
    if p>=BOAT: a=min(1,(p-BOAT)*2); z=zy(1330); S.points([(sx(372),sy(1262)),(sx(374),sy(1420))],[(9,9),(7,16)],[(1.*a,.70*a,.32*a,1),(.34*a,.22*a,.09*a,1)],z=z,blend='add')
def smoke(S,p):
    """a thread of smoke in fine brush lines; a new drawing every second pose"""
    q=math.floor(p*4)/4.; k=dusk(p); a=ramp(p,3.5,6.4,.55,1.); H=150+200*ramp(p,3.5,6.6); g=[int(v0+(v1-v0)*k) for v0,v1 in((126,255),(136,255),(144,255))]
    def f(c):
        for i in range(6):
            pa=skia.Path(); w=-1+i*.4; ph=i*1.9
            for j in range(29):
                u=j/28.; y=-u*H; x=(2.2+13*u)*w*math.cos(u*3.1+ph*.6)+u**1.6*58+(1.2+8*u)*math.sin(u*8.5-q*1.7)+(1+5*u)*math.sin(u*13+ph-q*1.1); (pa.moveTo if j==0 else pa.lineTo)(x,y+190)
            al=min(245,(205,150,185,130,200,150)[i]*a*(1+.25*k)); sh=skia.GradientShader.MakeLinear([(0,190),(0,190-H*(.72+.28*rnd(i,'sm')))],[skia.Color(*[int(v*al/255) for v in g],int(al)),skia.Color(0,0,0,0)]);      # the colour is laid down already multiplied by its cover, as the engine wants it
            c.drawPath(pa,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=(3.4,1.6,2.4,4.2,1.4,2.0)[i],Shader=sh,StrokeCap=skia.Paint.kRound_Cap))
    S.draw2d(f,x=sx(4312),y=sy(890)-190,w=420,h=420,z=ZH)
def leaf(S,p):
    t0=0.; d=p-t0
    if d<0 or d>2.05: return
    x=2745+42*math.sin(d*3.1)-20*d; y=800+560*d; r=40*math.sin(d*3.1+.7)
    def f(c):
        q=skia.Path(); q.moveTo(-6,0); q.cubicTo(-3,-4.6,3,-4.4,6.4,-.4); q.cubicTo(3,3.6,-3,4,-6,0); c.drawPath(q,skia.Paint(AntiAlias=True,Color=skia.Color(150,78,22))); c.drawLine(-8.5,1,5,-.3,skia.Paint(AntiAlias=True,Color=skia.Color(92,44,16),StrokeWidth=.9))
    S.draw2d(f,key='leaf',x=sx(x),y=sy(min(y,2010)),w=40,h=40,res=5,rot=r,z=60)
def hero(S,p):
    """the one flake that is his: seen early, it comes down slowly and lies in his hand"""
    if p>=TURN: return
    X,Y,q,o=red(S,max(p,HAND+.25)); M=S.red.solve(sx(X),sy(Y),hr(Y)*K,q,t=p,seed=3,flip=False,jitter=.35); hx,hy=S.red.point(M,'armD',*S.palm)
    if p<LAND: d=LAND-p; x=hx+4+20*math.sin(d*2.0)*min(1,d*1.2)-8*d; y=hy-4-140*d; r=d*50
    else: x,y,r=hx+2,hy-5,0
    s=S.project(x,y,0); S.points([s],27 if p<LAND else 25,(1,1,1,1),rot=r,img=S.flk[3],screen=True)
def draw(S,t):
    p=step(t); u=smoother(prog(t,.4,7.5)); S.camera(11*u,-4*u,46*u)
    if not hasattr(S,'palm'): r=S.red.rig['parts']; S.palm=(r['armD']['pivot'][0]+(375-372),r['armD']['pivot'][1]+(398+68-200)); b=S.blue.rig['parts']['upper']; S.bluetop=0; S.bluetop=400-b['pivot'][1]
    k=dusk(p); amt=lying(p)
    with S.group(keep=True) as A:
        bgmesh(S,S.bg); smoke(S,p); lay(S,S.ltree,S.J['ltree'],ZL); men(S,p,t,far=True); ground_things(S,p); house(S,p); men(S,p,t); polefx(S,p); leaf(S,p); lay(S,S.oak,S.J['oak'],ZO)
    with S.group(keep=True) as N:
        bgmesh(S,S.sn_bg); q=prints(S,p)
        for x,y,Y,s in q: S.points([(x,y)],[40*s],(1,1,1,1),img=S.step_,z=zy(Y))
        for img,sn,z,n in((S.ltree,S.sn_ltree,ZL,'ltree'),(S.house,S.sn_house,ZH,'house')):
            if n=='house': men(S,p,t,True,far=True)
            lay(S,img,S.J[n],z,tint=(0,0,0)); lay(S,sn,S.J[n],z)
        ground_things(S,p,True); men(S,p,t,True); polefx(S,p,tint=(0,0,0)); lay(S,S.oak,S.J['oak'],ZO,tint=(0,0,0)); lay(S,S.sn_oak,S.J['oak'],ZO)
    with S.group(keep=True) as Lg: lights(S,p)
    S.shader(GRADE,dict(A=A['tex'],N=N['tex'],Lm=Lg['tex'],k=k,amt=amt,hor=.60,lamp=1.))
    lamps(S,p); snowfall(S,p,False); hero(S,p); snowfall(S,p,True)
    S.post.update(bloom=.42,vig=.20,paper=.42,sat=1.06,expo=1.05)
