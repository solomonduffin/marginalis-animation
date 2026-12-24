"""Sounds that no recording can give. Two families: the paper world (needle, vellum, card feet, snail) and the outsiders, who ARE mathematics.
make(name, **k) -> stereo float32 (n,2) at 48 kHz, brought to the same loudness as every recording (loudest passages at -20 LUFS, short knocks peak at -3 dBFS),
so a cue's "g" means the same thing for both. Everything is deterministic. In a cue: {"s":"syn:circle","k":{"d":5}}.
Home is G (392 Hz), with D exactly 3:2 above it. The bell is a D: the note that ends the Fool's tune."""
import numpy as np
from scipy.signal import butter,sosfilt,lfilter
from dsp import SR,decode,filt,moving,level
G=392.; D_=588.; PI2=2*np.pi
def T(d): return np.arange(int(d*SR))/SR
def fade(x,a=.01,r=.05):
    n=len(x); i=min(int(a*SR),n); j=min(int(r*SR),n); x=x.copy(); s=(slice(None),)+(None,)*(x.ndim-1)
    if i: x[:i]*=(np.sin(np.linspace(0,np.pi/2,i))**2)[s]
    if j: x[n-j:]*=(np.cos(np.linspace(0,np.pi/2,j))**2)[s]
    return x
def st(l,r=None): return np.stack([l,l if r is None else r],1).astype(np.float32)
def noise(n,seed=0): return np.random.RandomState(seed).normal(0,1,n)
def pan(x,p): return np.stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)],1)*1.414
def put(y,x,t,g=1.):
    i=int(t*SR); x=x[:max(0,len(y)-i)];
    if len(x) and i>=0: y[i:i+len(x)]+=x*g
def gl(f): return PI2*np.cumsum(f)/SR   # phase of a moving frequency
def smooth(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def damp(t,fs,seed=0): return sum(a*np.sin(PI2*f*t+i*1.7+seed)*np.exp(-t/q) for i,(f,a,q) in enumerate(fs))
def band(n,seed,lo,hi,o=2): return filt(noise(n,seed),lo,hi,o)
# ------------------------------------------------------------ the theme, read from mus_strela_do_dia with audio/look.py tune (A = 440, steps of 0.3 s)
C5=G*4/3; DEG=dict(C=1.,D=9/8,E=5/4,F=4/3,G=3/2,A=5/3,B=15/8,c=2.,d=9/4)   # whole-number ratios on C, so that G and D are exact
A1=[('A',2),('G',1),('F',1),('E',3),('F',1),('G',2),('A',2),('D',4)]                      # first line: closes on D
A2=[('A',2),('G',1),('F',1),('E',4),('F',1),('E',1),('D',1),('C',1),('D',4)]              # second line: the C hangs until D answers
B1=[('G',3),('A',1),('B',3),('G',1),('c',1),('B',1),('A',1),('G',1),('B',4)]
def hz(n,o=0): return C5*DEG[n]*2.**o
def line(L,u):
    t=0; o=[]
    for n,k in L: o.append((t,n,k*u)); t+=k*u
    return o
# ------------------------------------------------------------ the friends
def bell():
    """THE MAROTTE. One small crotal bell with a loose pea, on a red stick. Never change pitch, rate or length anywhere: only level, place and space"""
    t=T(1.6); f=2349.3; P=((.5,.42,.24),(1,1.,.19),(1.0042,.55,.17),(2.095,.42,.105),(2.713,.30,.075),(3.76,.15,.045)); x=damp(t,[(f*r,a,q) for r,a,q in P]); x*=1-np.exp(-t/.0006)
    y=x.copy();
    for dt,g in((.071,.36),(.128,.17)): j=int(dt*SR); y[j:]+=g*x[:-j]
    tick=band(len(t),1,1200,6000)*np.exp(-t/.0035)*.32+damp(t,((430,.5,.016),(985,.3,.009))); y=y+tick*.8; z=np.roll(y,9)*.96+y*.04; return fade(st(y,z),.0003,.4)
def capbells(n=5,spread=.3,seed=0,d=None):
    """a shake of the bells on the Fool's cap: the Marotte's partials, higher and much shorter"""
    r=np.random.RandomState(seed); y=np.zeros((int((spread+.45)*SR),2)); t=T(.34)
    for i in range(n):
        f=2349.3*r.choice([1.25,4/3,1.5,5/3,1.875]); q=r.uniform(.025,.05); x=damp(t,((f,1,q),(f*2.095,.5,q*.6),(f*2.713,.3,q*.45)),i)*(1-np.exp(-t/.0004)); put(y,pan(x,r.uniform(-.35,.35)),spread*(i/max(1,n))**.8+r.uniform(0,.03),r.uniform(.35,1.)*(1-.4*i/n))
    return fade(y,.0005,.1)
def step(seed=0,w=1.):
    """one foot of a card puppet: a dry tap and a little crinkle"""
    r=np.random.RandomState(seed); t=T(.2); y=damp(t,((165*r.uniform(.9,1.1)/w,.9*w,.016),(430*r.uniform(.9,1.15),.5,.010),(1150,.18,.006)))+band(len(t),seed,500,2600)*np.exp(-t/.007)*.5
    for _ in range(9): put(y,band(int(.004*SR),r.randint(1<<30),1800,7000)*np.exp(-T(.004)/.0011),.004+r.exponential(.022),r.uniform(.1,.5))
    return fade(st(y),.0004,.05)
def walk(n=8,every=.375,seed=0,w=1.,wob=.012,tip=0.):
    """n steps; tip=1 for tiptoe"""
    r=np.random.RandomState(seed); y=np.zeros((int((n*every+.3)*SR),2))
    for i in range(n): x=step(seed*50+i,w); x=filt(x,500*tip or None,None); put(y,x*np.array([1.1,.9] if i%2 else [.9,1.1]),i*every+abs(r.normal(0,wob)),r.uniform(.7,1.)*(1 if i%2 else .86))
    return y
def hop():
    """the Marotte jumping on its stick: a knock on vellum, the bell quietly inside it"""
    t=T(1.2); x=damp(t,((250,1.,.022),(610,.6,.012),(1340,.25,.007)))+band(len(t),3,700,3000)*np.exp(-t/.005)*.4; b=bell()[:len(t)]; return fade(st(x)*.9+b*.42,.0004,.2)
def clatter(seed=0,d=1.3):
    """a wooden stick falling over"""
    r=np.random.RandomState(seed); y=np.zeros((int(d*SR),2)); tt=0.; g=1.; gap=.24
    while tt<d-.2 and g>.05: t=T(.16); f=r.choice([520,690,880])*r.uniform(.95,1.05); x=damp(t,((f,1,.018),(f*2.41,.5,.010),(f*.44,.6,.02)))+band(len(t),r.randint(9999),900,5000)*np.exp(-t/.003)*.5; put(y,pan(x,r.uniform(-.2,.2)),tt,g); tt+=gap; gap*=.72; g*=.72
    return fade(y,.0004,.08)
def crown():
    t=T(1.4); x=damp(t,((612,.8,.28),(1391,.7,.20),(1410,.4,.18),(2480,.4,.12),(3820,.2,.07)))+damp(t,((140,1.1,.03),))+band(len(t),4,1500,7000)*np.exp(-t/.004)*.5; y=x.copy(); j=int(.11*SR); y[j:]+=.3*x[:-j]; return fade(st(y,np.roll(y,13)),.0004,.3)
def snail(d=.9,n=5,seed=0,wet=1.):
    """squelch: drops of slime closing, resonances falling"""
    r=np.random.RandomState(seed); y=np.zeros((int(d*SR),2))
    for i in range(n):
        l=r.uniform(.06,.17); t=T(l); k=t/l; f=r.uniform(500,1050)*np.exp(-k*r.uniform(.8,1.5)); nz=band(len(t),r.randint(9999),30,220,1); ph=gl(f)+nz*.5; e=np.sin(np.pi*k**.45)**2; x=np.sin(ph)*e+.45*np.sin(2.3*ph)*e*(1-k); q=band(len(t),r.randint(9999),700,3600)*np.sin(np.pi*k)**3*.5*wet*(np.sin(gl(38+30*k))>-.2); put(y,pan(x+q,r.uniform(-.3,.3)),(d-l-.03)*(i+r.uniform(0,.6))/n,r.uniform(.5,1))
    return fade(y,.002,.03)
# ------------------------------------------------------------ paper, cloth, wood, metal
def snap(seed=0,p=1.): t=T(.16); return fade(st(band(len(t),seed,900*p,7000)*np.exp(-t/.008)+np.sin(PI2*330*p*t)*np.exp(-t/.02)*.7),.0005,.03)
def pop(p=1.): t=T(.14); return fade(st(np.sin(gl((260+900*t/.14)*p))*np.exp(-t/.035)),.001,.03)
def eyepop(p=1.):
    """an eye popping shut: a cork in reverse, then the lid"""
    t=T(.24); x=np.sin(gl((190+640*np.exp(-t/.016))*p))*np.exp(-t/.032)*(1-np.exp(-t/.0008)); y=x+band(len(t),7,1500,6000)*np.exp(-t/.003)*.35; put(y,damp(T(.1),((740*p,.5,.010),(1720*p,.25,.006))),.075); return fade(st(y),.0004,.04)
def blink(seed=0): t=T(.2); y=damp(t,((1900,.6,.004),(3100,.3,.003))); put(y,damp(T(.05),((1500,.8,.005),(2600,.4,.003))),.125); return fade(st(y),.0004,.03)
def bonk(p=1.): t=T(.4); return fade(st(damp(t,((410*p,1,.05),(1010*p,.45,.025),(1730*p,.2,.012)))+band(len(t),5,400,3000)*np.exp(-t/.004)*.6),.0004,.1)
def hat(seed=0): t=T(.25); r=np.random.RandomState(seed).uniform(.9,1.1); return fade(st(damp(t,((135*r,1.,.03),(270*r,.4,.018)))+band(len(t),seed,200,1400)*np.exp(-t/.018)*.7),.001,.05)
def flip(seed=0): t=T(.13); k=t/.13; r=np.random.RandomState(seed).uniform(.85,1.2); x=band(len(t),seed,1200*r,6500)*(np.sin(np.pi*np.minimum(k*1.7,1))**2*.35)+0; put(x,band(int(.03*SR),seed+1,700,5000)*np.exp(-T(.03)/.004),.076*r,1.3); return fade(st(x),.002,.02)
def flips(n=16,every=.15625,seed=0,accel=1.,l=-.8,r=.8,kind='flip',p=1.,dp=0.):
    """a run of small events from left to right on a grid; accel<1 gets faster"""
    ts=np.cumsum([0]+[every*accel**i for i in range(n-1)]); y=np.zeros((int((ts[-1]+.5)*SR),2))
    for i,t in enumerate(ts): x={'flip':lambda:flip(seed+i),'pop':lambda:pop(p+dp*i/n),'snap':lambda:snap(seed+i,p+dp*i/n),'hat':lambda:hat(seed+i),'bonk':lambda:bonk(p+dp*i/n),'eyepop':lambda:eyepop(p+dp*i/n),'step':lambda:step(seed+i,p)}[kind](); put(y,pan(x[:,0],l+(r-l)*i/max(1,n-1)),t)
    return y
def clasp(seed=0):
    """brass and leather clasp letting go"""
    t=T(.7); x=damp(t,((1240,.6,.05),(2870,.6,.035),(4310,.35,.02),(210,.9,.02)))+band(len(t),seed,1500,8000)*np.exp(-t/.0025)*.8; y=x*.0; put(y,band(int(.12*SR),seed+3,300,2200)*np.sin(np.linspace(0,np.pi,int(.12*SR)))**2,0,.12); put(y,x,.1); put(y,x*.45,.19); return fade(st(y,np.roll(y,7)),.004,.2)
def thud(f=48,d=1.4,seed=2): t=T(d); x=np.sin(gl(f*(1+1.8*np.exp(-t/.03))))*np.exp(-t/.34)+band(len(t),seed,60,500)*np.exp(-t/.06)*.5; return fade(st(np.tanh(x*1.3)),.001,.2)
def whoosh(d=1.2,seed=4,up=True,lo=200,hi=4200,l=-.5,r=.5,peak=.5):
    """page moving through air; peak = where in the length it passes us"""
    n=int(d*SR); k=np.linspace(0,1,n); e=np.where(k<peak,np.sin(np.pi/2*k/peak)**2,np.cos(np.pi/2*(k-peak)/(1-peak))**2)**1.3; q=k if up else 1-k; f=[[d*a,lo*(hi/lo)**(a if up else 1-a)] for a in(0,.25,.5,.75,1)]; x=np.stack([noise(n,seed),noise(n,seed+1)*.6+noise(n,seed)*.4],1); x=moving(x,[[a,b*.45] for a,b in f],f,2)*e[:,None]; p=l+(r-l)*k; return x*np.stack([np.cos((p+1)*np.pi/4),np.sin((p+1)*np.pi/4)],1)
def tumble(d=3.,r0=2.2,r1=5.,seed=6):
    """falling end over end: the wind chopped by the turning stick"""
    t=T(d); k=t/d; a=gl(r0+(r1-r0)*k); m=.28+.72*(.5+.5*np.sin(a))**2.2; n=np.stack([noise(len(t),seed),noise(len(t),seed+1)],1); x=moving(n,[[0,140],[d,420]],[[0,900],[d,3600]],2)*(m*(.35+.65*k))[:,None]; p=.45*np.sin(a/2); return fade(x*np.stack([np.sqrt(.5-.5*p),np.sqrt(.5+.5*p)],1),.05,.25)
def fold(d=2.,seed=0,size=1.):
    """a very large sheet folded on purpose: lift, crease running along, the soft landing of the flap"""
    r=np.random.RandomState(seed); n=int((d+.8)*SR); t=np.arange(n)/SR; k=t/d; y=np.stack([noise(n,seed),noise(n,seed+1)],1); e=np.where(k<1,np.sin(np.pi*np.clip(k,0,1)**1.6)**2,0); y=moving(y,[[0,70/size],[d*.8,240/size],[d+.8,90]],[[0,500/size],[d*.75,3000/size],[d,900],[d+.8,300]],2)*e[:,None]*.55
    for _ in range(int(34*d)): a=r.beta(4,2)*d; l=.004+.008*r.rand(); put(y,pan(band(int(l*SR),r.randint(1<<30),900/size,5500/size)*np.exp(-T(l)/(l/4)),r.uniform(-.7,.7)),a,r.uniform(.15,.6)*(a/d))
    put(y,thud(62/size,.8,seed),d*.97,.8); put(y,st(band(int(.25*SR),seed+5,150,1300/size)*np.exp(-T(.25)/.05)),d*.97,.6); return fade(y,.05,.3)
def drip(p=1.): t=T(.5); f=760*p*(1+.55*t/.06*np.exp(-t/.05)); return fade(st(np.sin(gl(f))*np.exp(-t/.035)*(1-np.exp(-t/.001))),.0005,.1)
def quill(d=.5,seed=0,rate=17.): t=T(d); return st(band(len(t),seed,1800,7500)*(.35+.65*np.sin(np.pi*(rate/2+1.5*np.sin(seed))*t+.6*np.sin(5*t+seed))**2)*np.sin(np.pi*t/d)**.6)
def pluck(f=440.,d=2.,seed=0,damp_=.996,soft=.35):
    """a gut string: also the red thread when it is pulled tight"""
    n=int(d*SR); N=SR/f; M=int(N-1); u=N-1-M; r=np.random.RandomState(seed); b=np.zeros(n); b[:M]=r.uniform(-1,1,M); b[:M]-=b[:M].mean(); b=filt(b,None,1400+5200*(1-soft),1); q=np.zeros(M+4); q[0]=1; q[M:]-=damp_*np.convolve([.2,.6,.2],[1-u,u]); y=lfilter([1],q,b); y=filt(y,80,7000); y+=damp(T(d),((190,.05,.03),)); return fade(st(y,np.roll(y,11)),.001,.25)
def tune(notes='A1',u=.3,o=0,inst='pluck',upto=99,soft=.35):
    """a line of the theme on plucked gut"""
    L=line(dict(A1=A1,A2=A2,B1=B1)[notes],u)[:upto]; y=np.zeros((int((L[-1][0]+2.5)*SR),2))
    for i,(t,n,k) in enumerate(L): put(y,pluck(hz(n,o),2.2,i,soft=soft)*(1.1 if k>=2*u else .8),t)
    return y
def stitch(seed=0,f=None,g=.8):
    """needle through vellum (a tight little pop), silk drawn after it, and the stitch pulled to a note"""
    r=np.random.RandomState(seed); y=np.zeros(int(1.5*SR)); put(y,damp(T(.12),((310*r.uniform(.9,1.1),1.,.014),(820,.5,.007)))+band(int(.12*SR),seed,800,5200)*np.exp(-T(.12)/.004)*.7,.02); l=.2; t=T(l); k=t/l; put(y,band(len(t),seed+9,1800,7800)*np.sin(np.pi*k**.7)**2*(.6+.4*np.sin(gl(70+110*k))),.08,.28); y=st(y)
    if f: put(y,pluck(f,1.15,seed,soft=.3),.27,g)
    return fade(y,.001,.25)
def thread(d=.8,seed=1): t=T(d); k=t/d; return fade(st(band(len(t),seed,1500,7000)*np.sin(np.pi*k**.6)**2*(.55+.45*np.sin(gl(50+130*k)))),.01,.05)
def vine(d=6.,seed=0,dens=1.):
    """growing: green wood creaking upward, buds opening in the scale of G"""
    r=np.random.RandomState(seed); n=int((d+.6)*SR); y=np.zeros((n,2)); t=0.
    while t<d:
        l=r.uniform(.10,.3); m=int(l*SR); k=np.linspace(0,1,m); f0=r.uniform(26,70); p=np.sin(gl(f0*(1+1.6*k)))>.93; x=lfilter([1],[1],p.astype(float)); x=np.diff(x,prepend=0); x=sum(a*sosfilt(butter(1,[fr*.93,fr*1.07],'bandpass',fs=SR,output='sos'),x) for fr,a in((r.uniform(500,800),1),(r.uniform(1300,1900),.7),(r.uniform(2600,3600),.4))); put(y,pan(x*np.sin(np.pi*k)**1.2*5,r.uniform(-.6,.6)),t,r.uniform(.4,1)); t+=r.exponential(.16/dens)
    for i in range(int(3.2*d*dens)): f=G*r.choice([1,1.5,2,2.5,3,4])*2; q=T(.12); x=np.sin(gl(f*(.55+.45*np.minimum(q/.03,1))))*np.exp(-q/.02); put(y,pan(x,r.uniform(-.8,.8)),r.uniform(0,d),r.uniform(.15,.4))
    w=np.stack([band(n,seed+3,1500,6500),band(n,seed+4,1500,6500)],1)*(.03*(.5+.5*np.sin(np.arange(n)/SR*7+np.sin(np.arange(n)/SR*2.3)))**2)[:,None]; return fade(y+w,.05,.5)
def goldleaf(d=1.4,seed=0):
    """leaf gold creeping up a living man: foil crackle and a metal that slowly learns one chord. Dry, close, and it stops dead"""
    r=np.random.RandomState(seed); n=int(d*SR); t=T(d); y=np.zeros((n,2))
    for _ in range(int(150*d)): a=d*np.sqrt(r.rand()); l=.0015+.004*r.rand(); put(y,pan(band(int(l*SR)+8,r.randint(1<<30),3500,13000)*np.exp(-np.arange(int(l*SR)+8)/SR/(l/3)),r.uniform(-.5,.5)),a,r.uniform(.1,.8)*(.4+.6*a/d))
    m=0
    for i,h in enumerate((4,6,8,9,12,15)): f=G*h*(1+.03*(1-smooth(t/d*1.1))*np.cos(i*2)); m=m+np.sin(gl(f)+i)*np.clip(t/d*7-i,0,1)/(2+i)
    return fade(y+st(m)*.32*(.5+.5*np.sin(gl(9+9*t/d)))[:,None],.01,.02)
def rule(d=.8,up=1.,seed=0):
    """a gold line ruled across the land: the stylus, then a tone that arrives exactly"""
    t=T(d+.35); k=np.clip(t/d,0,1); e=np.where(t<d,np.sin(np.pi*np.minimum(k*4,1)/2)**2,0); s=moving(st(noise(len(t),seed)),[[0,1500],[d,3200]],[[0,3500],[d,8500]],2)*(e*(.7+.3*np.sin(gl(60+0*t))))[:,None]*.5; f=G*3*up*2**(-1.*(1-smooth(k))); x=(np.sin(gl(f))+.4*np.sin(2*gl(f)))*np.where(t<d,k**1.5,np.exp(-(t-d)/.06))*.5; return fade(s+st(x),.01,.05)
def ratchet(d=4.,r0=8.,r1=8.,f=900.,metal=0.,seed=0,width=.3):
    """wheels of the heavens: teeth passing a wooden pawl; metal=1 for the halo like a saw blade"""
    y=np.zeros((int((d+.3)*SR),2)); t=0.; r=np.random.RandomState(seed); i=0
    while t<d: k=t/d; q=T(.14); g=f*(1+.05*(i%3-1)); x=damp(q,((g,1,.007+.05*metal),(g*2.31,.5,.005+.035*metal),(g*3.9,.3*metal,.02),(g*.31,.6*(1-metal),.012)))+band(len(q),i%7,1500,7000)*np.exp(-q/.002)*.4; put(y,pan(x,width*np.sin(i*.4)),t+r.uniform(0,.003),r.uniform(.8,1)); t+=1/(r0*(r1/r0)**k); i+=1
    return fade(y,.05,.2)
def eyeturn(seed=0,n=16):
    """every window of the city looking the other way at once"""
    r=np.random.RandomState(seed); y=np.zeros((int(.7*SR),2)); t=T(.13);
    for i in range(n): f=r.uniform(380,1500); x=band(len(t),r.randint(9999),f*.7,f*1.5)*np.sin(np.pi*t/.13)**2*(np.sin(gl(55+0*t))>0)*.6; put(x,damp(T(.03),((f*1.6,1.6,.006),(f*2.9,.8,.004))),.095); put(y,pan(x,r.uniform(-1,1)),r.uniform(0,.03),r.uniform(.5,1))
    return fade(y,.002,.2)
def fan(d=3.,n=24,seed=0): return flips(n,2*d/n/(1+1),seed,1.,-.9,.9,'flip') if n<2 else flips(n,d*(1-.93)/(1-.93**n),seed,.93,-.9,.9,'flip')
def sniff(seed=0):
    y=np.zeros((int(.6*SR),2));
    for i,a in enumerate((0,.11,.22)): t=T(.07); put(y,st(band(len(t),seed+i,2500,9000)*np.sin(np.pi*(t/.07)**.6)**2),a+.01,.6+.2*i)
    return y
def crunch(seed=0):
    r=np.random.RandomState(seed); y=np.zeros((int(.7*SR),2)); put(y,bonk(.55),.0,1.); put(y,bonk(.8),.03,.5)
    for i in range(26): put(y,pan(band(int(.012*SR),r.randint(9999),700,5000)*np.exp(-T(.012)/.003),r.uniform(-.4,.4)),.01+r.exponential(.09),r.uniform(.2,.9))
    return fade(y,.001,.1)
def puff(): t=T(.9); x=band(len(t),2,250,2400)*np.where(t<.05,t/.05,np.exp(-(t-.05)/.075)); q=band(len(t),8,3500,9000)*np.exp(-np.maximum(t-.12,0)/.16)*(t>.1)*.09; return fade(st(x+q,np.roll(x,31)+q),.004,.2)
def air(d=10.,seed=0,lp=700): n=int(d*SR); return fade(np.stack([filt(np.cumsum(noise(n,seed))*0+noise(n,seed),60,lp,1),filt(noise(n,seed+1),60,lp,1)],1),.5,.5)
def dimple(d=1.4,seed=0):
    """vellum giving under a point: stick and slip, tighter and tighter"""
    t=T(d); k=t/d; r=np.random.RandomState(seed); f=17+75*k**2.2+4*np.interp(t,np.linspace(0,d,20),r.normal(0,1,20)); p=np.diff((gl(f)//PI2),prepend=0).astype(float)*np.interp(t,np.linspace(0,d,40),r.uniform(.4,1,40)); x=sum(a*sosfilt(butter(1,[fr*.9,fr*1.1],'bandpass',fs=SR,output='sos'),p) for fr,a in((260,1.),(540,1.1),(1180,.8),(2300,.5))); return fade(st(x*(.25+.75*k)),.05,.012)
def poke(): t=T(.3); x=damp(t,((1450,.8,.006),(620,.7,.012),(2900,.4,.004)))+band(len(t),3,2000,9000)*np.exp(-t/.0018)*.8; put(x,band(int(.16*SR),5,3000,9000)*np.exp(-T(.16)/.03),.012,.10); return fade(st(x),.0003,.08)
def rip(d=2.,seed=0,sub=1.,wide=1.):
    """the page tearing: the two real rips cut into grains, fibres on top, the floor falling away; it starts in the middle and runs outward"""
    r=np.random.RandomState(seed); n=int((d+1.4)*SR); y=np.zeros((n,2)); src=np.concatenate([decode('sfx_paper_rips',7.5,.36)[:,0],decode('sfx_paper_rips',10.05,.3)[:,0]]); src=src/np.abs(src).max(); a=0.
    while a<d: l=r.uniform(.03,.09); m=int(l*SR); i=r.randint(0,len(src)-m-1); w=np.hanning(m)**.5; q=(a/d)**.6*wide; put(y,pan(src[i:i+m]*w,q*r.choice([-1,1])*r.uniform(.5,1)),a,r.uniform(.4,1.)*(1.1-.5*a/d)); a+=r.uniform(.012,.045)*(1+a/d)
    for _ in range(int(90*d)): a=d*r.beta(1,1.6); l=.002+.003*r.rand(); q=(a/d)**.6*wide; put(y,pan(band(int(l*SR)+8,r.randint(1<<30),1500,11000)*np.exp(-np.arange(int(l*SR)+8)/SR/(l/4)),q*r.uniform(-1,1)),a,r.uniform(.2,.9))
    y=y/np.abs(y).max()
    if sub: t=np.arange(n)/SR; y=y+st(np.sin(gl(26+64*np.exp(-t/.5)))*np.exp(-t/(.35*d+.3))*(1-np.exp(-t/.004)))*.85*sub
    return fade(y,.001,.6)
def sub(d=4.,f0=70.,f1=30.,a=.02,q=None): t=T(d); f=f1+(f0-f1)*np.exp(-t/(d*.22)); x=np.sin(gl(f))+.25*np.sin(2*gl(f))+.1*np.sin(3*gl(f)); return fade(st(x*np.exp(-t/(q or d*.45))),a,d*.3)
def swell(d=6.,f=49.,seed=0): t=T(d); k=t/d; x=sum(np.sin(PI2*f*h*(1+.0015*np.sin(i*2.1))*t+i)*k**(1.4+.35*i)/(1+.55*i) for i,h in enumerate((1,2,3,4,6,8))); return fade(st(x,np.roll(x,37)),.3,.05)
# ------------------------------------------------------------ order: recordings forced onto a grid. 0.625 s = 15 frames = exactly 5 poses, so every step can land on a pose
def march(step=.625,n=16,seed=0,same=0):
    """citizens in step: single steps cut from the real marching, each laid on the grid; same=1 uses one step for everybody"""
    r=np.random.RandomState(seed); src=[decode('sfx_marching_slow',.0+.6125*i,.6) for i in range(1,16)]; y=np.zeros((int((n*step+.4)*SR),2)); c=np.hanning(int(.42*SR))[:,None]**.8
    def foot(x):   # where the foot comes down in this cut: that moment goes exactly on the grid
        e=np.sqrt(np.convolve((filt(x,150,None)**2).sum(1),np.ones(240)/240,'same')); return int(np.argmax(e[480:-480]-e[:-960]))+480
    down=[foot(x[:len(c)]*c) for x in src]
    for i in range(n): j=3 if same else r.randint(len(src)); x=src[j][:len(c)]*c; q=int(i*step*SR)-down[j]; x=x[max(0,-q):]; put(y,x*(np.array([1.15,.85]) if i%2 else np.array([.85,1.15])),max(0,q)/SR,.9 if i%2 else 1.); put(y,hat(i%2 if same else i),i*step,.05)
    return y
def grid(step=.625,bars=((0,8),),gate=.72,rate=.98282,start=52.21,beat=.50075):
    """the village dance of scene 05 made to march: beats of the branle, each clipped to the same length and set on the grid.
    bars = ((first beat, how many),...); a beat number may be repeated, which is where it stops being funny"""
    q=[b0+j for b0,m in bars for j in range(m)]; y=np.zeros((int((len(q)*step+.5)*SR),2)); l=min(gate*step,beat/rate*1.05)
    for i,b in enumerate(q): x=decode('mus_branle_chandelier_chevaux',start-.012+beat*b,l,rate); put(y,fade(x,.004,.05),i*step-0,1.)
    return y
def drums(step=.625,pat='X.x.X.xx',n=16,lp=0.,f=62.,seed=0):
    """one big frame drum struck on the grid: X loud, x soft"""
    y=np.zeros((int((n*step+1.6)*SR),2))
    for i in range(n):
        c=pat[i%len(pat)]
        if c!='.': t=T(1.3); x=np.sin(gl(f*(1+.9*np.exp(-t/.022))))*np.exp(-t/.26)+damp(t,((f*2.3,.35,.09),(f*3.6,.2,.05)))+band(len(t),seed+i,200,2200)*np.exp(-t/.012)*.35; put(y,st(x,np.roll(x,20)),i*step,1. if c=='X' else .5)
    return filt(y,None,lp or None)
# ------------------------------------------------------------ voices made from Dufay
def freeze(at=86.,d=8.,semi=0.,seed=0,lp=0.,src='vox_dufay_ave_regina',spread=.35):
    """one instant of a choir held for ever: hundreds of overlapping grains"""
    r=np.random.RandomState(seed); rate=.98282*2**(semi/12); s=decode(src,at-spread,2*spread+.6,rate); g=int(.34*SR); w=np.hanning(g)[:,None]; n=int(d*SR); y=np.zeros((n+g,2)); h=int(.045*SR)
    for i in range(0,n,h): j=r.randint(0,max(1,len(s)-g)); x=s[j:j+g]; x=x[:,::-1] if r.rand()<.4 else x; y[i:i+len(x)]+=x*w[:len(x)]*r.uniform(.7,1)
    y=y[g//2:g//2+n]; return filt(y,None,lp or None).astype(np.float32)
def hum(d=10.,at=86.,seed=0):
    """angels with closed mouths"""
    return fade(filt(freeze(at,d,0,seed),160,620,2)+.5*filt(freeze(at,d,-12,seed+1),160,480,2),1.5,2.)
def cluster(d=10.,at=109.5,wide=7,seed=0,base=-5):
    """the Form opening: a choir that begins as one note and spreads by semitones, like a fan, until every pitch is sounding"""
    n=int(d*SR); t=T(d); y=np.zeros((n,2)); q=[0]
    for i in range(1,wide+1): q+=[i,-i]
    q+=[-12,-24,12]
    for i,s in enumerate(q): b=min(abs(s),wide)/wide*d*.72; e=smooth((t-b)/(d*.22)); a=1/(1+.13*abs(s)); x=freeze(at,d,s+base,seed+i,lp=3800); put(y,x*e[:,None]*np.array([1-.6*np.clip(s/wide,-1,1),1+.6*np.clip(s/wide,-1,1)]),0,a)
    return fade(y,.8,1.2)
def gongrev(d=5.,seed=0,rate=.82):
    """bowed metal: the gong's death played backwards, with a bright resonance climbing through it; it ends at its loudest"""
    x=decode('perc_gong_crescendo',19.3,d,rate)[::-1].copy(); z=moving(x,[[0,1400],[d,5200]],[[0,2600],[d,9500]],4); k=np.linspace(0,1,len(x))[:,None]; return fade(x+z*3.5*k,.2,.03)
# ------------------------------------------------------------ the outsiders: smooth, exact, dry
def circle(d=4.5,wobble=0.,hold=1.5,seed=0,f=G,turn=1.,spread=7.):
    """the perfect circle: a wet finger on glass. Four tones begin apart, slide, and at d close into a pure fifth, G and D, with no beating at all. It walks once round the listener.
    wobble=1 is the last circle of the film: drawn by hand, never quite closing"""
    n=int((d+hold+1.6)*SR); t=np.arange(n)/SR; k=smooth(t/d); r=np.random.RandomState(seed); L=np.zeros(n); R=np.zeros(n); a=PI2*turn*np.clip(t/d,0,1.4)
    w=np.interp(t,np.arange(0,t[-1]+1,.23),r.normal(0,1,len(np.arange(0,t[-1]+1,.23)))) if wobble else 0
    for i,(h,g,s) in enumerate(((.5,.35,-1),(1,1,1),(1.5,.9,-1),(2,.55,1),(3,.40,-1),(4,.14,1),(6,.10,-1))):
        cents=(1-k)**1.5*s*spread*(1+.3*i)*100+wobble*(38*np.sin(PI2*(.9+.23*i)*t+i*2)+26*w); q=gl(f*h*2**(cents/1200)); e=smooth((t-d*.55*i/7)/(d*.3)); L+=g*e*np.sin(q); R+=g*e*np.sin(q+.25*(1-k)*s)
    rub=band(n,seed+3,1800,7000)*(.5+.5*np.sin(gl(24+30*k)))**3*np.where(t<d,.10,.10*np.exp(-np.maximum(t-d,0)/.05)); e=np.where(t<d+hold,1,np.exp(-np.maximum(t-d-hold,0)/.45))*(1-.25*(wobble>0)*np.abs(w)); p=.6*np.sin(a); return fade(np.stack([(L+rub)*(1-p*.6),(R+rub)*(1+p*.6)],1)*e[:,None],.12,.5)
def ringtone(d=6.,f=G,beat=0.):
    """the closed circle simply being there; beat in Hz spoils it a little"""
    t=T(d); L=sum(g*np.sin(PI2*f*h*t+i) for i,(h,g) in enumerate(((.5,.4),(1,1),(1.5,.8),(2,.4),(3,.3),(4,.1)))); R=sum(g*np.sin(PI2*(f*h+beat*(1+i*.5))*t+i) for i,(h,g) in enumerate(((.5,.4),(1,1),(1.5,.8),(2,.4),(3,.3),(4,.1)))); return fade(st(L,R),1.2,1.5)
def intrude(d=.333,seed=0):
    """a third of a second of something from outside the page: eight exact chords, one per frame, no attack, no room"""
    n=int(d*SR); t=T(d); y=np.zeros((n,2)); C=((8,11,14),(9,12,15),(10,13,16),(11,14,18),(12,16,21),(13,17,22),(14,19,24),(16,21,28)); m=n//8
    for i,c in enumerate(C):
        e=np.interp(t,[(i-.5)*m/SR,(i+.25)*m/SR,(i+.75)*m/SR,(i+1.5)*m/SR],[0,1,1,0]);
        for j,h in enumerate(c): y[:,j%2]+=np.sin(PI2*98*h*t)*e; y[:,(j+1)%2]+=.45*np.sin(PI2*98*h*t)*e
    return y*(np.sin(np.pi*t/d)**.5)[:,None]
def outsider(d=4,f=110,seed=3,shep=1):
    """endlessly rising tones (Shepard), perfectly smooth"""
    t=T(d); o=[]
    for c in(0,1):
        x=np.zeros_like(t)
        for k in range(9): p=((k+t*.055*shep+c*.004)%9); fr=49*2**p; a=np.exp(-((p-3.6)/1.7)**2); x+=a*np.sin(gl(fr)+k)
        o.append(x)
    return fade(st(*o),.6,.9)
def polyhedron(d=8.,f=G*8):
    """the tiny solid that turns for ever in an initial letter: five faces, five overtones, 24 frames a second"""
    t=T(d); L=0; R=0
    for i in range(5): a=PI2*(.25*t+i/5); g=np.maximum(np.cos(a),0)**3; x=np.sin(PI2*f*(5+i)/8*t); p=np.sin(a); L=L+x*g*(1-.8*p); R=R+x*g*(1+.8*p)
    return fade(st(L,R),.8,.8)
def light(d=7.,seed=5,f0=G/8,f1=58.27):
    """light no manuscript ever had: a harmonic series that opens from the bottom to the top while its root slides from G up to B flat"""
    t=T(d); k=t/d; L=np.zeros_like(t); R=np.zeros_like(t); r=np.random.RandomState(seed); root=gl(f0*(f1/f0)**smooth((k-.15)/.5))
    for i,h in enumerate((1,2,3,4,5,6,7,8,9,10,12,14,15,16,18,20,22,24,27,30,32,36,40,45,48,54,60,64,72,80,90,96,108,120)): b=i/34*.72; a=smooth((k-b)/.2)/(1+.10*i)*(.75+.25*np.sin(PI2*r.uniform(.2,.9)*t+i)); q=h*root+.25*np.sin(PI2*r.uniform(.1,.4)*t+i); L+=a*np.sin(q+r.uniform(0,6)); R+=a*np.sin(q+r.uniform(0,6))
    n=np.stack([noise(len(t),seed),noise(len(t),seed+1)],1); n=moving(n,[[0,300],[d,2500]],[[0,900],[d*.6,6000],[d,14000]],2)*(k**2.2*.55)[:,None]; return fade(np.tanh((np.stack([L,R],1)*.30+n)*1.1),.02,.03)
rift=light
def points(d=5.2,seed=3,u=.42):
    """POINT. The solid's paint comes off as points: the theme as bare pings, and more and more of them, every one a whole multiple of 49 Hz"""
    r=np.random.RandomState(seed); y=np.zeros((int((d+2.)*SR),2)); q=T(1.2)
    for t,n,k in line(A1,u)[:9]:
        if t<d: f=hz(n); x=np.sin(PI2*f*q)*np.exp(-q/.22)*(1-np.exp(-q/.002)); put(y,pan(x,.0),.35+t,1.)
    for i in range(int(46*d)): a=d*np.sqrt(r.rand()); h=int(np.clip(r.lognormal(3.1,.55),6,110)); w=T(.25); x=np.sin(PI2*49*h*w)*np.exp(-w/r.uniform(.015,.06))*(1-np.exp(-w/.0012)); put(y,pan(x,r.uniform(-1,1)),a,.05+.22*(a/d)*r.rand())
    return fade(y,.002,1.)
def waves(d=6.,u=.62):
    """WAVE. The same notes stay on and cross each other: every tone is two, a hair apart, so that they beat; the beats slow down, stop, start"""
    t=T(d+1.); L=np.zeros_like(t); R=np.zeros_like(t);
    for i,(a,n,k) in enumerate(line(A2,u)):
        f=hz(n,-1 if i%2 else 0); e=smooth((t-a)/.7)*(1-smooth((t-a-1.5)/1.6)); dt=6*np.cos(PI2*.23*(t-a)+i)*(1 if i%2 else 1.5); p=gl(f+dt/2); q=gl(f-dt/2); L+=e*(np.sin(p)+.6*np.sin(q)); R+=e*(.6*np.sin(p+.4)+np.sin(q)); L+=.18*e*np.sin(3*p); R+=.18*e*np.sin(3*q)
    for j,(h,w) in enumerate(((2,3),(3,4),(4,5))): e=.35*smooth(t/d*2-.3*j)*(.5+.5*np.sin(PI2*w*t*.5))**2; L+=e*np.sin(PI2*98*h*t); R+=e*np.sin(PI2*98*h*t+PI2*.25*t)
    return fade(st(L,R),.4,1.)
def surfaces(d=8.):
    """SURFACE. A full spectrum with no seams: 60 overtones of G, and a smooth hill of loudness gliding over them, chord melting into chord"""
    t=T(d); k=t/d; L=np.zeros_like(t); R=np.zeros_like(t); H=np.arange(1,61); c=np.exp(np.interp(k,[0,.2,.42,.65,.85,1],np.log([5,12,7,20,9,14]))); w=np.interp(k,[0,.5,1],[.22,.4,.30])
    M=[(2,3,5),(3,4,7),(2,3,7),(2,3,5)]
    for h in H: hill=np.exp(-(np.log(h/c)/w)**2/2); m=np.interp(k*3,[0,1,2,3],[.25+.75*any(h%p==0 for p in q) for q in M]); a=hill*m/(h**.35); p=PI2*49*h*t; L+=a*np.sin(p+h*h*.05); R+=a*np.sin(p+h*h*.05+.9*np.sin(PI2*.11*t+h*.3))
    return fade(st(L,R),1.2,1.2)
def presence(d=12.,rise=3.5):
    """the Geometer in the room: G below hearing, its fifth, and one eye opening as a pure high ratio"""
    t=T(d); L=0; R=0
    for i,(h,g) in enumerate(((1,.9),(2,1),(3,.75),(4,.5),(6,.42),(8,.25),(9,.2),(12,.16),(16,.1),(18,.07))): e=smooth((t-rise*i/12)/(rise*.6)); v=PI2*49*h*t+.15*np.sin(PI2*(.07+.013*i)*t+i); L=L+g*e*np.sin(v); R=R+g*e*np.sin(v+.5*np.sin(PI2*.05*t+i))
    return fade(st(L,R)*(1-.45*smooth((t-rise-1)/2))[:,None],.8,2.5)
def measure(kind='circle',d=1.1):
    """the line of light that measures the Fool: circle = an octave drawn round, triangle = 3:4:5, square = 4:5:6:8"""
    n=int((d+.7)*SR); t=np.arange(n)/SR; y=np.zeros((n,2)); R_=dict(circle=(2,3,4),triangle=(3,4,5),square=(4,5,6,8))[kind]
    if kind=='circle': k=smooth(t/d); x=np.sin(gl(G*2*2**k))*np.where(t<d,.6+.4*np.sin(PI2*t/d),np.exp(-(t-d)/.2)); y+=pan(x*.8,0); y*=np.stack([1-.7*np.sin(PI2*k),1+.7*np.sin(PI2*k)],1)
    m=d/len(R_)
    for i,h in enumerate(R_): q=T(d+.6-i*m*.9); put(y,pan(np.sin(PI2*G*h/2*q)*np.minimum(q/.01,1)*np.exp(-q/.45),(-.6,.6,0,.3)[i]),i*m*.9,.55 if kind!='circle' else .25)
    return fade(y,.004,.2)
def purethem(notes='A2',u=.36,o=0,upto=99,hold=.5):
    """the Fool's own tune given back by the Geometer: nothing but sines"""
    L=line(dict(A1=A1,A2=A2,B1=B1)[notes],u)[:upto]; y=np.zeros((int((L[-1][0]+L[-1][2]+1.2)*SR),2))
    for i,(a,n,k) in enumerate(L): q=T(k+hold); e=np.minimum(q/.03,1)*np.where(q<k,1,np.exp(-(q-k)/.12)); x=(np.sin(PI2*hz(n,o)*q)+.18*np.sin(PI2*hz(n,o)*1.5*q)+.12*np.sin(PI2*hz(n,o)*.5*q))*e; put(y,pan(x,.35*np.sin(i)),a)
    return fade(y,.005,.3)
def grains(d=4.,seed=0,up=False,f=98.):
    """paint falling away: pings running down the harmonic series"""
    r=np.random.RandomState(seed); y=np.zeros((int((d+.4)*SR),2))
    for _ in range(int(38*d)): k=r.rand(); h=int(np.clip((4+44*(k if up else 1-k)**1.5)*r.uniform(.7,1.3),2,60)); w=T(.16); put(y,pan(np.sin(PI2*f*h*w)*np.exp(-w/.022)*(1-np.exp(-w/.001)),r.uniform(-.9,.9)),k*d,r.uniform(.2,.9))
    return fade(y,.01,.2)
def stars(d=6.,n=30,seed=0,lo=8,hi=48,line_=0.):
    """small gold stars: glass pings on multiples of G; line_=1 makes them fall into step"""
    r=np.random.RandomState(seed); y=np.zeros((int((d+1.5)*SR),2)); q=T(1.4); H=[h for h in(8,9,10,12,15,16,18,20,24,27,30,32,36,40,48) if lo<=h<=hi]
    for i in range(n): k=(i+r.uniform(0,1)*(1-line_))/n; f=98*r.choice(H); x=(np.sin(PI2*f*q)+.25*np.sin(PI2*f*2.76*q)*np.exp(-q/.05))*np.exp(-q/r.uniform(.12,.4))*(1-np.exp(-q/.0015)); put(y,pan(x,r.uniform(-.9,.9)),k*d,r.uniform(.2,.8))
    return fade(y,.002,.8)
def dot():
    """one full stop"""
    t=T(.5); return fade(st(np.sin(PI2*D_*t)*np.exp(-t/.016)*.8+np.sin(PI2*G/8*t)*np.exp(-t/.075)*1.3+np.sin(PI2*D_*4*t)*np.exp(-t/.004)*.4),.0004,.08)
def ghost(src='sfx_skylark_malton',a=10.,d=6.,rate=.25): return fade(decode(src,a,d,rate),.8,1.2)
# ------------------------------------------------------------ second round: what the finished pictures asked for
def many(kind='step',at=(0,.125),g=None,seed=0,l=0.,r=0.,p=1.,dp=0.,**k):
    """the same small sound at a list of moments, a little different each time: many('hop',[0,.5,.9])"""
    F=globals()[kind]; import inspect; q=inspect.signature(F).parameters; n=len(at); y=np.zeros((int((max(at)+1.8)*SR),2)); e=0
    for i,t in enumerate(at):
        w=dict(k); 
        if 'seed' in q: w['seed']=seed+i
        if 'p' in q: w['p']=p+dp*i/max(1,n-1)
        x=np.asarray(F(**w)); x=x if x.ndim==2 else st(x); a=l+(r-l)*i/max(1,n-1); put(y,x*np.array([np.cos((a+1)*np.pi/4),np.sin((a+1)*np.pi/4)])*1.414,t,(g[i] if g else 1.)); e=max(e,int(t*SR)+len(x))
    return fade(y[:e],.0004,.05)
def wet(p=1.,seed=0):
    """a wet eyelid opening: a lip click with a drop in it"""
    t=T(.12); x=np.sin(gl(p*(1500*np.exp(-t/.012)+520)))*np.exp(-t/.014)+band(len(t),seed,1800,8000)*np.exp(-t/.0016)*.7; put(x,damp(T(.05),((980*p,.5,.006),(2300*p,.25,.004))),.028); return fade(st(x),.0004,.03)
def tock(p=1.): t=T(.3); return fade(st(damp(t,((640*p,1,.022),(1490*p,.5,.012),(210*p,.8,.03),(2900*p,.2,.005)))+band(len(t),17,900,6000)*np.exp(-t/.0022)*.8),.0004,.08)
def tink(f=2960.,q=.09): t=T(max(.3,q*5)); return fade(st(damp(t,((f,1,q),(f*1.503,.5,q*.7),(f*2.76,.35,q*.35)))+band(len(t),23,4000,12000)*np.exp(-t/.0012)*.5),.0004,.06)
def crack(seed=0,p=1.):
    """a dry stick breaking: fibres first, then the snap"""
    r=np.random.RandomState(seed); y=np.zeros((int(.5*SR),2)); t=T(.2)
    put(y,st(damp(t,((880*p,1,.012),(2150*p,.7,.007),(390*p,.8,.02)))+band(len(t),seed,900,9000)*np.exp(-t/.004)*1.2),.012)
    for i in range(7): put(y,pan(band(int(.006*SR),r.randint(9999),1500,9000)*np.exp(-T(.006)/.0014),r.uniform(-.3,.3)),.012+r.exponential(.03),r.uniform(.15,.5))
    return fade(y,.001,.1)
def throat(d=.5,f0=90.,f1=80.,F=(500,1100,2400),rough=0.,breathy=.1,seed=0,a=.03,r=.08,v0=1.,v1=1.):
    """an animal's or a painted creature's throat: pulses through three resonances (v0 to v1 moves them). It has no words"""
    n=int(d*SR); t=np.arange(n)/SR; k=t/d; q=np.random.RandomState(seed); f=np.interp(k,[0,1],[f0,f1])*(1+.03*np.interp(t,np.arange(0,d+.05,.03),q.normal(0,1,len(np.arange(0,d+.05,.03))))); ph=gl(f)/PI2; x=np.where((ph%1)<.12,1.,0)*(1+rough*.8*np.sin(gl(27+4*np.sin(5*t)))); x=np.diff(x,prepend=0)+breathy*noise(n,seed+1)*.4
    m=8; y=np.zeros(n); h=n//m+1
    for i in range(m+1):   # resonances in small steps, crossfaded
        v=v0+(v1-v0)*i/m; w=np.clip(1-np.abs(np.arange(n)/h-i),0,1); z=sum(g*sosfilt(butter(1,[max(60,c*v*.88),c*v*1.13],'bandpass',fs=SR,output='sos'),x) for c,g in zip(F,(1.,.7,.35))); y+=z*w
    return fade(st(y),a,r)
def growl(d=.7,p=1.,seed=0): return throat(d,72*p,88*p,(420*p,980*p,2300),1.,.5,seed,.06,.12,.9,1.15)
def grunt(p=1.,seed=0): return throat(.17,115*p,78*p,(380,900,1900),.6,.6,seed,.008,.07,1.2,.8)
def groan(p=1.,seed=0,d=.32): return throat(d,150*p,118*p,(520,950,2300),.15,.25,seed,.03,.1,.85,1.1)
def laugh(n=4,p=1.,seed=0,every=.13):
    y=np.zeros((int((n*every+.25)*SR),2))
    for i in range(n): put(y,throat(.1,230*p*(1-.06*i),190*p*(1-.06*i),(760,1250,2600),.1,.9,seed+i,.012,.05),i*every,1-.13*i)
    return y
def belch(d=.7,seed=0): return throat(d,62,44,(330,760,1700),1.,.35,seed,.02,.15,1.25,.7)
def gulp(): t=T(.3); x=np.sin(gl(340*np.exp(-t/.05)+110+260*smooth((t-.12)/.05)*np.exp(-np.maximum(t-.14,0)/.04)))*(np.exp(-((t-.04)/.03)**2)+.8*np.exp(-((t-.16)/.03)**2)); return fade(st(x),.003,.05)
def cough(seed=0):
    y=np.zeros((int(.6*SR),2))
    for i,t0 in enumerate((0,.23)): t=T(.16); put(y,st(band(len(t),seed+i,500,3200)*np.exp(-t/.035)*(1-np.exp(-t/.002)))*.7+throat(.16,170,110,(600,1200,2500),.5,1.,seed+i,.004,.08)*.5,t0,1-.25*i)
    return y
def breath(d=.5,up=1,seed=0,lo=500,hi=2600): n=int(d*SR); k=np.linspace(0,1,n); return fade(moving(np.stack([noise(n,seed),noise(n,seed)*.8+noise(n,seed+1)*.3],1),[[0,lo if up else lo*1.6],[d,lo*1.8 if up else lo]],[[0,hi*.6 if up else hi],[d,hi*1.3 if up else hi*.5]],2)*(np.sin(np.pi*k**(1.6 if up else .55))**1.5)[:,None],.01,.06)
def flutter(d=1.5,r0=9.,r1=7.,seed=0,size=1.):
    """wings or a cloth line: soft claps of air"""
    n=int(d*SR); t=T(d); f=np.interp(t,[0,d],[r0,r1]); e=np.maximum(np.sin(gl(f)),0)**3; return fade(np.stack([band(n,seed,180/size,2600/size,1)*e,band(n,seed+1,180/size,2600/size,1)*np.roll(e,int(.004*SR))],1),.05,.2)
import threading
_SL={}; _LK=threading.Lock()
def slices(names=(('sfx_paper_rattling',11.2,5.6),('sfx_paper_rattling',23.2,6.4),('sfx_paper_heavy_crumple',0.,12.),('sfx_sheet_movement',11.5,5.2)),l=.12):
    """the crispest moments of three real sheets of paper, cut out at their attacks"""
    with _LK:
      if not _SL:
        o=[]
        for nm,a,d in names:
            x=decode(nm,a,d); e=np.sqrt((filt(x,1500,None)**2).sum(1)); m=len(e)//240; E=e[:m*240].reshape(m,240).max(1); D=E-np.maximum.accumulate(np.concatenate([[E[0]],E[:-1]])*0+np.concatenate([[E[0]],E[:-1]])); last=-99
            for i in np.argsort(D)[::-1][:60]:
                j=max(0,i*240-60); s=x[j:j+int(.26*SR)]
                if len(s)==int(.26*SR) and all(abs(i-q)>14 for q,_ in o if _ is nm) : o.append((i,nm)); _SL.setdefault('s',[]).append(s/(np.abs(s).max()+1e-9))
    return _SL['s']
def crease(size=1.,seed=0,sharp=1.):
    """ONE FOLD in a big sheet: the paper gives (real paper), the crease runs along it, and it locks with a dry card click. size 2 = a hill, .3 = a matchbox"""
    r=np.random.RandomState(seed); S=slices(); d=.10+.26*min(size,2.2)**.8; n=int((d+.35)*SR); y=np.zeros((n,2)); t=0.; m=0
    while t<d: s=S[r.randint(len(S))]; rate=np.clip(1.15/size**.45,.55,2.)*r.uniform(.9,1.12); i=np.arange(0,min(len(s),int(.13*SR*rate))-1,rate); q=np.stack([np.interp(i,np.arange(len(s)),s[:,c]) for c in(0,1)],1)*np.exp(-np.arange(len(i))/SR/.03)[:,None]; put(y,q,t,.18+.5*(t/d)**1.5); t+=r.uniform(.016,.034)*(1.5-t/d)*size**.35
    t=T(.12); f=(520/size**.6)*r.uniform(.9,1.1); k=damp(t,((f,1.,.011*size**.3),(f*2.3,.6,.006),(f*4.1,.3,.003)))+band(len(t),seed+3,1300/size**.4,9000)*np.exp(-t/.0028)*1.1*sharp; put(y,st(k),d,.95); s=S[r.randint(len(S))]; put(y,s[:int(.09*SR)]*np.exp(-np.arange(int(.09*SR))/SR/.02)[:,None],d+.004,.5)
    if size>1.2: put(y,thud(80/size,.3,seed),d,.35)
    return fade(y,.004,.08)
def folds(at=(0,.5),size=(1.,.5),seed=0,l=-.5,r=.5,g0=.8,g1=1.):
    """a sequence of creases. at = the moments they LOCK; size runs from the first to the last value; they jump from side to side like the picture"""
    n=len(at); q=np.random.RandomState(seed); y=np.zeros((int((max(at)+1.)*SR),2))
    for i,t in enumerate(at):
        k=i/max(1,n-1); z=size[0]*(size[1]/size[0])**k; x=crease(z,seed*100+i); d=.10+.26*min(z,2.2)**.8; j=int((t-d)*SR); x=x[max(0,-j):]; w=(l+r)/2+(r-l)/2*(1 if i%2 else -1)*q.uniform(.4,1); put(y,x*np.array([np.cos((w+1)*np.pi/4),np.sin((w+1)*np.pi/4)])*1.414,max(0,j)/SR,(g0+(g1-g0)*k)*q.uniform(.75,1.))
    return y
def lace(at=(0,.25),notes=None,seed=0):
    """the Marotte sews: a prick on every moment, the thread zips after it, each zip pulled a little higher"""
    n=len(at); y=np.zeros((int((max(at)+1.6)*SR),2)); F=notes or [294*2**(q/12) for q in (0,2,4,5,7,9,10,12,14,16,17,19,21,22,24,26,28,29,31,33)]
    for i,t in enumerate(at): r=np.random.RandomState(seed+i); z=np.zeros(int(1.3*SR)); put(z,damp(T(.1),((310*r.uniform(.9,1.1),1.,.014),(820,.5,.007)))+band(int(.1*SR),seed+i,800,5200)*np.exp(-T(.1)/.004)*.8,0); q=T(.1); put(z,band(len(q),seed+i+40,1500+90*i,6500+120*i)*np.sin(np.pi*(q/.1)**.7)**2*(.6+.4*np.sin(gl(80+150*q/.1))),.03,.25); z=st(z); put(z,pluck(F[i%len(F)],.7,seed+i,soft=.35),.055,.6); put(y,pan(z[:,0],.25*(1 if i%2 else -1)),t,.8+.2*i/n)
    return y
def bloom(d=1.2,f=G): 
    """a closed ring lighting up the room: the fifth G and D in five octaves, struck soft and left to ring"""
    t=T(d+3.); L=0; R=0
    for i,(h,g) in enumerate(((.25,.8),(.5,.9),(.75,.6),(1,1),(1.5,.8),(2,.5),(3,.35),(4,.18),(6,.1))): e=(1-np.exp(-t/(.006+.004*i)))*np.exp(-t/(d*(1.8-.14*i))); L=L+g*e*np.sin(PI2*f*h*t+i); R=R+g*e*np.sin(PI2*f*h*t*1.0004+i*1.3)
    return fade(st(L,R),.002,1.)
def flat(d=12.,f=G*3,g=(1,.35)): t=T(d); return fade(st(sum(a*np.sin(PI2*f*h*t+h) for a,h in zip(g,(1,2,3)))),1.,1.)
def shimmer(d=1.,seed=0): r=np.random.RandomState(seed); return fade(goldleaf(d,seed),.01,.02)
def gust(d=3.,seed=0,lo=120,hi=1400,peak=.6): return whoosh(d,seed,True,lo,hi,0,0,peak)
def cricket(d=3.,seed=0,rate=3.1):
    """a few crickets, each at its own pace: three quick chirrs of a high tone"""
    y=np.zeros((int(d*SR),2),np.float32); r=np.random.RandomState(seed); t=T(.12)
    for i,(f,p) in enumerate(((4150,-.6),(4630,.5),(3880,.1))):
        x=np.sin(PI2*f*t)*np.maximum(0,np.sin(PI2*25*t))**2*np.sin(np.pi*t/.12)**.5; u=r.uniform(0,.3)
        while u<d-.13: put(y,pan(x,p),u,.5*r.uniform(.7,1)*(1-.2*i)); u+=(1/rate)*r.uniform(.9,1.1)*(1+.13*i)
    return fade(y,.02,.05)
def spade(seed=0):
    """a spade goes into earth, and what was on it lands a quarter of a second later"""
    t=T(.55); n=len(t); r=np.random.RandomState(seed).uniform(.9,1.1); x=band(n,seed,500*r,4200)*np.exp(-t/.03)*np.minimum(t/.004,1)+np.sin(PI2*120*r*t)*np.exp(-t/.03)*.9+np.sin(PI2*1450*r*t)*np.exp(-t/.02)*.12
    q=np.maximum(t-.26,0); return fade(st(x+band(n,seed+9,250,2200)*np.exp(-q/.05)*(t>.26)*np.minimum(q/.01,1)*.35),.001,.08)
def make(name,**k):
    x=np.asarray(globals()[name](**k)); return level(x if x.ndim==2 else st(x))
