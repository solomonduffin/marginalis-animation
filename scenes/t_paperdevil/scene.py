"""Moving test of the paper devil, with the Fool of the chaos (kit/chaosfool.py): he comes along, busy | SNIP | two halves, silence | two, eight, hand in hand | the whole tower: sixteen, sixty, all in step | STOP | fear | clap, clap, clap | the last one hides behind him."""
from kit import *
from kit import paperdevil as PD, chaosfool as CF
from kit.tear import tear
H3='assets/plates/hell3/'
SNIP=3.; WIDE=8.; G=((0,8),(.5,20),(1.25,40),(2.,60)); STILL=12.5; FEAR=13.75; CLAP=15.; MED=17.625; DUR=21.
def hell(S,dark=.42,y=-120,h=1500):
    S.sprite(H3+'sky.jpg',0,y,h=h,z=3000,bright=dark,sat=.9); S.sprite(H3+'far.png',0,y+90,h=h*.85,z=2200,bright=dark*.8)
def floor(S,y,b=.62,k=2.1):
    """the top of his tower: the red wheel"""
    S.sprite('assets/cut/s09/tower.png',22*k*.7,y,scale=k,anchor=(.5,.124),bright=b,contrast=.95,sat=.9)
def setup(S): PD._load(S); CF._load(S)
def sheet(S,t):
    """t=60 to 68: the pages of docs/cast/paperdevil.jpg"""
    i=int(t)-60; S.post.update(vig=0.,paper=.2); S.shader('vec4 image(vec2 p){return vec4(.42,.36,.46,1.);}')
    if i==0:
        for j,f in enumerate(('busy','glee','fear','wrong')): PD.devil(S,-690+460*j,440,860,t,act='stand',face=f)
    if i==1:
        for j,(a,q) in enumerate((('walk',0),('walk',.5),('march',0),('march',.5),('lift',0),('stop',0),('cower',0))): PD.devil(S,-810+270*j,400,600,q,act=a,face=('busy','busy','glee','glee','glee','fear','fear')[j])
    if i in(2,3):
        for j,q in enumerate(((0.,.3,.45,1.2,1.68,2.4),(2.7,2.85,3.05,3.4,3.62,3.8))[i-2]): PD.snip(S,-640+640*(j%3),-60+(330 if i==2 else 500)*(j//3),(380 if i==2 else 330),q,n=4 if q>3.5 else 8)
    if i==4: PD.row(S,0,-60,400,9,0.,face='glee',wrong=5); PD.row(S,0,440,400,9,0.25,act='stop',face='fear',fold=24,wrong=3)
    if i==5: PD.row(S,0,-60,400,12,1.,wave=(60,1.,1.6)); PD.row(S,0,440,400,24,1.,open=4.4)
    if i==6:
        kw=dict(rx=430,h=300,n=14,t=1.,turn=20); PD.ring(S,-470,340,part='back',**kw); PD.devil(S,-470,300,560,0,act='stop',face='fear'); PD.ring(S,-470,340,part='front',**kw)
        u=np.linspace(0,1,60)[:,None]; PD.chain(S,np.concatenate([60+860*u,140-330*np.sin(u*np.pi)],1),11,260,1.,up='path')
    if i==7:
        for j,q in enumerate((.0,.125,.25,.75,1.375,1.5,1.625,2.2)): c=PD.claps(q); PD.row(S,-690+460*(j%4)*1.,-60+500*(j//4),330,60,q,open=min(c.open,3.6) if c.open>3.6 else c.open,mid=30,pad=c.pad,act='stop',face='fear')
def draw(S,t):
    if t>=60: return sheet(S,t)
    p=step(t); S.post.update(vig=.5,paper=.4)
    if t<WIDE:
        X,Y,HD,FH=-70.,250.,370.,650.; z=smooth(prog(t,SNIP+.7,SNIP+1.5))-smooth(prog(t,SNIP+2.9,SNIP+3.7)); S.camera(-60*z-20,lerp(-10,215,z),0,1+.45*z); hell(S,.62); T=tear(S,600,-300,230,t); floor(S,360)
        FX=X+.31*FH; bk=150*smooth(prog(p,SNIP+2.25,SNIP+3.))
        L=[(0,'STAND'),(1.25,'SNIPDOWN',4),(SNIP+1.625,'LOOK'),(SNIP+3.5,'HEAD')]; F=[(0,'worry'),(1.25,'concentrate'),(SNIP+.75,'happy'),(SNIP+1.75,'worry'),(SNIP+3.375,'shock')]
        S.points([(FX+bk+20,Y-60)],[[600,85]],(0,0,0,.6))
        with CF.lit_by(S,T,.8): CF.fool(S,FX+bk,Y-70,FH,t,L,F,shears=CF.cut(t-SNIP) if 1.25<=t<SNIP+1.625 else None,look='down' if SNIP+.5<t<SNIP+3.375 else None,comp='R' if t>=SNIP+1.625 or t<1.25 else None)
        S.points([(X,Y+2)],[[520,70]],(0,0,0,.55 if t<SNIP+.25 else 0))
        if t<SNIP: a=min(p,1.75); PD.devil(S,lerp(-1000,X,a/1.75),Y,HD,t,act='walk' if p<1.75 else 'still',face='busy',rate=1.2)
        else: PD.snip(S,X,Y,HD,t-SNIP)
        if SNIP<=t<SNIP+.125: S.points([(X,Y-HD*.55)],[[26,HD*1.3]],(3.,2.6,1.5,.9))
    elif FEAR-.75<=t<CLAP-.25:          # near: all faces at once
        hell(S,.62,-200,1900); f='fear' if t>=FEAR else 'glee'; S.camera(0,0,0,1.0+.03*prog(t,FEAR-.75,CLAP-.25))
        for a,(y,h,n,b,w) in enumerate(((-40,400,15,.34,9),(270,560,11,.62,3),(650,780,8,1.05,4))): PD.row(S,(0,60,0)[a],y,h,n,t,act='stop',face=f,wrong=w,bright=b,fold=22,shadow=.5)
    elif t<MED:
        hell(S,.75,-60,1500); c=PD.claps(t-CLAP); S.shake=c.shake; u=smooth(prog(t,CLAP+1.55,CLAP+2.3)); S.camera(-30*u,170*u,0,1+.05*smooth(prog(t,WIDE,STILL))+.75*u)
        TY,TH=-420,1500; RX,HD=440.,205.; T=tear(S,-560,-270,210,t); o=PD.grow(t-WIDE-.375,G) if t<CLAP else c.open; n=60; stop=t>=STILL
        kw=dict(rx=RX,h=HD,turns=None,rise=330.,n=n,t=t,open=o,turn=80.+(20*(min(p,STILL)-STILL)),act='stop' if stop else 'march',face='fear' if t>=FEAR else 'glee',wrong=7,pad=c.pad if t>=CLAP else None,pitch=.24,wave=None if stop else (34,9,1.6))
        PD.garland(S,0,345,part='back',**kw); S.sprite('assets/cut/s09/tower.png',22,TY,h=TH,anchor=(.5,0),bright=.92)
        N=[(WIDE,'STOP2'),(STILL+.25,'LOOK'),] ; 
        with CF.lit_by(S,T,.8): CF.fool(S,10,-205,300,t,[(0,'STOP2'),(STILL+.375,'LOOK')],[(0,'shock'),(STILL+1.6,'wonder')],look='right' if t>FEAR+.4 else None)
        PD.garland(S,0,345,part='front',**kw)
        S.shader('vec4 image(vec2 p){ float n=fbm(p*vec2(1.6,2.4)+vec2(T*.05,0.)); float g=smoothstep(-.72,-1.15,p.y+.28*(n-.5)); return vec4(.05,.03,.035,g); }')
    else:
        q=t-MED; u=smooth(prog(q,1.1,2.5)); S.camera(90*u,25*u,0,1+.24*u); hell(S,.62,-200,1700); Y=400.; floor(S,Y-40); S.points([(40,Y+4)],[[680,90]],(0,0,0,.6))
        x=pick(q,[(0,-520),(.5,-400),(.625,-280),(.75,-150),(.875,-30),(1.,60),(1.125,130),(1.25,150),(1.625,168),(2.75,190)]); hid=q>=1.25
        if hid: PD.hide(S,20,Y,780,t,out=pick(q,[(1.25,0),(1.75,.45),(1.875,.75),(2.75,.9),(2.875,1.)]),face='fear' if q<2.5 else 'wrong',pad=2)
        else: PD.devil(S,x,Y-18,400,t,act='stand' if q<.5 else 'march',rate=2.,face='fear',pad=2)
        CF.fool(S,20,Y,780,t,'LOOK',[(0,'wonder'),(MED+1.75,'worry')],look='left' if q<1.75 else 'right')
