"""Moving test of the Fool of the chaos (kit/chaosfool.py). One gesture every 2.5 to 3 s in front of the hole; from t=60 on: the pages of the sheet docs/cast/chaosfool.jpg."""
from kit import *
from kit import chaosfool as CF, paperdevil as PD
from kit.tear import tear,contour
H3='assets/plates/hell3/'
NAMES=['STOP','STOPUP','STOP2','PULL','PUSH','HEAD','AFTER','LIES','SHEARS','SNIPDOWN','TOE','LOOK','SPLIT','SIT','BACK','BACKHEAD','BACKSTOP','STAND']
FC=dict(STOP='shock',STOPUP='shock',STOP2='shock',PULL='worry',PUSH='worry',HEAD='shock',AFTER='cry',LIES='worry',SHEARS='concentrate',SNIPDOWN='concentrate',TOE='worry',LOOK='wonder',SPLIT='worry',SIT='cry')
CUTS=[0,3,5.5,8.5,11.5,14.5,17.5,20,22.5,25.5,28.5,32]; DUR=32.
def setup(S): PD._load(S); CF._load(S)
def hell(S,dark=.62,y=-120,h=1500,x=0): S.sprite(H3+'sky.jpg',x,y,h=h,z=3000,bright=dark,sat=.95); S.sprite(H3+'far.png',x,y+90,h=h*.85,z=2200,bright=dark*.85)
def floor(S,y,b=.62,k=2.1,x=0): S.sprite('assets/cut/s09/tower.png',x+22*k*.7,y,scale=k,anchor=(.5,.124),bright=b,contrast=.95,sat=.9)
def strip(S,f,d):
    """what they carry off: the corner of a page"""
    a=np.array(f['L']); b=np.array(f['R']); u=np.linspace(0,1,14)[:,None]; A=a+np.array([34,-26]); B=b+np.array([20,30]); L0=np.array([-1100,-330+d]); L1=np.array([-1100,90+d]); w=np.sin(u*9+d)*18*u; S.mesh('assets/cut/page/vellum.png',np.stack([A+(L0-A)*u+w,B+(L1-B)*u+w],1),shade=np.repeat(.62+.25*np.sin(u*9+d+1),2,1),uv=np.stack([np.stack([.3+.35*u[:,0],0*u[:,0]+.3],1),np.stack([.3+.35*u[:,0],0*u[:,0]+.5],1)],1))
def shade(S,x,y,w): S.points([(x,y)],[[w,w*.13]],(0,0,0,.6))
def sheet(S,t):
    i=int(t); S.post.update(vig=0.,paper=.2); sil=i>=70
    S.shader('vec4 image(vec2 p){return vec4(%s,1.);}'%('.90,.86,.78' if sil else '.42,.36,.46'))
    if i==66:          # faces, near
        for j,f in enumerate(('shock','worry','cry','happy','wonder','concentrate')):
            if j==3: S.shader('vec4 image(vec2 p){return vec4(.42,.36,.46,step(p.y,0.));}')
            CF.fool(S,-620+620*(j%3),640+560*(j//3),1150,t,'STAND',f)
        return
    if i==67:          # mirrored
        for j,(N,k) in enumerate((('STOP',{}),('SHEARS',dict(shears=.8)),('SNIPDOWN',dict(shears=.8)),('AFTER',dict(look='right')),('PUSH',{}),('TOE',dict(comp='toe')),('PULL',{}),('BACKSTOP',{}))): CF.fool(S,-760+490*(j%4),(-60,470)[j//4],440,t,N,FC.get(N,'worry'),flip=True,**k)
        return
    if i==68: CF.fool(S,-560,430,640,t,'LIES','worry',flip=True); CF.carried(S,470,430,600,t,flip=True); return
    if i==69 or i==79: CF.wrapped(S,-520,430,720,t); CF.carried(S,330,430,600,t); return
    for j,N in enumerate(NAMES[(i%10)*3:(i%10)*3+3]): CF.fool(S,-600+620*j+(330 if N=='LIES' else 110 if N in('SHEARS','SNIPDOWN') else 0),430,700,t,N,FC.get(N,'worry'),comp='toe' if N=='TOE' else None,shears=.8 if N in('SHEARS','SNIPDOWN') else None,tint=(0,0,0) if sil else (1,1,1))
def draw(S,t):
    if t>=60: return sheet(S,t)
    p=step(t); i=max(k for k,c in enumerate(CUTS[:-1]) if t>=c-1e-6); q=t-CUTS[i]; qp=step(q); S.post.update(vig=.5,paper=.4); S.camera(*{1:(0,40),2:(-60,60),4:(20,125),5:(60,60),7:(150,170),8:(0,20),9:(60,60),10:(0,90)}.get(i,(0,0)),0,{1:1.18,2:1.22,4:1.25,5:1.2,7:1.5,8:1.2,9:1.22,10:1.2}.get(i,1.)+.05*smooth(q/3))
    if i==0:          # STOP, near: the palm
        hell(S); T=tear(S,-60,-60,600,t)
        with CF.lit_by(S,T): CF.fool(S,330,1050,1350,t,[(CUTS[0],'LOOK'),(.75,'STOP')],[(0,'worry'),(.75,'shock')],wind=.8)
    elif i==1:
        hell(S); T=tear(S,0,-120,430,t); floor(S,330); shade(S,40,430,560)
        with CF.lit_by(S,T): CF.fool(S,40,430,640,t,[(CUTS[1],'STOPUP'),(CUTS[1]+.75,'STOP2')],'shock',wind=1.)
    elif i==2:          # PULL at what they carry off: a corner of the sky
        hell(S); T=tear(S,-330,-150,400,t); floor(S,330); d=pick(qp,[(0,0),(1.25,-14),(1.5,4),(1.75,-14),(2.,4),(2.25,-30)]); shade(S,150+d,430,600)
        with CF.lit_by(S,T): g=CF.fool(S,150+d,430,660,t,[(CUTS[2],'AFTER'),(CUTS[2]+.75,'PULL')],'worry',hold=(lambda f: strip(S,f,d)) if q>=.875 else None)
    elif i==3:          # PUSH between the two edges
        hell(S,.4); T=tear(S,0,-10,660,t,shut=.60+.03*(int(p*4)%2)*(q>1)); X,h=CF.push_between(T,60)
        with CF.lit_by(S,T): CF.fool(S,X,60+.45*h,h,t,'PUSH','worry')
    elif i==4:          # TOE
        hell(S); floor(S,330); shade(S,60,430,600); u=smooth(prog(qp,1.,2.)); T=tear(S,560,-260,220,t)
        with CF.lit_by(S,T): CF.fool(S,60,430,680,t,'TOE','worry',q=CF.toe_pull(u),comp='toe',look='down')
    elif i==5:          # SHEARS: snip
        hell(S); floor(S,330); shade(S,240,430,600); T=tear(S,560,-260,220,t)
        with CF.lit_by(S,T): CF.fool(S,240,430,700,t,'SHEARS','concentrate',shears=CF.cut(q-1.5))
    elif i==6:          # from behind, in front of the hole
        hell(S); T=tear(S,0,-100,560,t); shade(S,0,560,560)
        with CF.lit_by(S,T): CF.fool(S,0,640,820,t,[(CUTS[6],'BACK'),(CUTS[6]+.75,'BACKHEAD')],'worry')
    elif i==7:          # the horn: he lies flat
        S.shake=(6*math.sin(p*31),4*math.cos(p*27)); hell(S,.4); floor(S,330,.5); shade(S,280,470,900); CF.fool(S,420,470,600,t,'LIES','worry',wind=1.)
        n=26; S.points([((-1500+((i_*397)%3000)+q*1900*(.7+rnd(i_)))%3000-1500,-420+rnd(i_,'y')*880) for i_ in range(n)],[[260*(.5+rnd(i_,'s')),3] for i_ in range(n)],(1.,.75,.4,.6))
    elif i==8:          # a foot on each land
        hell(S,.8,-160,1700); g=.05+.95*smooth(prog(qp,.5,2.4)); h=640; X=0.; gx=(.12+.20*g)*h; T=tear(S,0,-330,200,t)
        for sg,c in((-1,(0,0,.4977,1)),(1,(.4977,0,1,1))): S.sprite('assets/cut/s09/tower.png',22*1.5+sg*(gx-30),330,scale=2.1,anchor=(.5,.124),bright=.66,crop=c,rot=sg*2.5*g)
        for sg in(-1,1):          # the torn edge of the land
            v=np.linspace(0,1,40); a=math.radians(sg*2.5*g); jag=np.array([rnd(k_,'j',sg) for k_ in range(40)]); L=np.stack([-sg*(4+30*jag),-330+1150*v],1); O=np.stack([sg*(6+14*jag[::-1]),-330+1150*v],1); M=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]]); c0=np.array([33+sg*(gx-30),330.]); m=v>.24
            S.mesh('assets/cut/page/vellum.png',np.stack([c0+L@M.T,c0+O@M.T],1)[m],shade=np.stack([.55+.35*jag,.40+.2*jag],1)[m])
        with CF.lit_by(S,T): CF.fool(S,X,330,h,t,'SPLIT','worry',gap=g,look='down' if q<1.4 else None)
    elif i==9:          # the garland
        hell(S); floor(S,330); n=CF.count(700); T=tear(S,560,-260,220,t); shade(S,-40,430,560)
        with CF.lit_by(S,T,.7): CF.wrapped(S,-40,430,700,t,'shock' if q<1.5 else 'cry',open=n if q>1.6 else max(1.,n*pick(qp,[(0,.1),(.25,.2),(.5,.35),(.75,.5),(1.,.65),(1.25,.8),(1.5,1.)])),turn=-14+9*qp,act='march',wrong=2)
    else:          # carried off
        hell(S); floor(S,330); T=tear(S,-560,-260,220,t)
        with CF.lit_by(S,T,.7): CF.carried(S,-520+290*qp,440,600,t,'shock',wrong=3)
