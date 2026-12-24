"""Sounds that no recording can give: made from pure mathematics on purpose, because in this film the outsiders ARE mathematics.
make(name, **k) -> stereo float32 (n,2) at 48 kHz. Everything is deterministic."""
import numpy as np
SR=48000
def T(d): return np.arange(int(d*SR))/SR

def fade(x,a=.01,r=.05):
    n=len(x); i=min(int(a*SR),n); j=min(int(r*SR),n); x=x.copy(); s=(slice(None),)+(None,)*(x.ndim-1)
    if i: x[:i]*=(np.sin(np.linspace(0,np.pi/2,i))**2)[s]
    if j: x[n-j:]*=(np.cos(np.linspace(0,np.pi/2,j))**2)[s]
    return x
def st(l,r=None): return np.stack([l,l if r is None else r],1).astype(np.float32)
def noise(n,seed=0): return np.random.RandomState(seed).normal(0,1,n)
def filt(x,lo=None,hi=None,o=2):
    from scipy.signal import butter,sosfilt
    if lo: x=sosfilt(butter(o,lo,'highpass',fs=SR,output='sos'),x,axis=0)
    if hi: x=sosfilt(butter(o,hi,'lowpass',fs=SR,output='sos'),x,axis=0)
    return x
def bell(f=1480,d=2.6,seed=1,bright=1.):
    """the Marotte: one small crotal bell with its loose pea"""
    t=T(d); x=np.zeros_like(t)
    for r,a,q in((1,1,.9),(2.03,.55,.55),(2.76,.42,.42),(4.12,.25,.24),(5.43,.18,.16),(8.2,.07*bright,.07)):
        for dt in(-.0012,.0011): x+=a*np.sin(2*np.pi*f*r*(1+dt)*t+r)*np.exp(-t/q)
    c=filt(noise(len(t),seed),3000,9000)*np.exp(-t/.012)*.5; j=int(.085*SR); y=x+c; y[j:]+=.33*(x+c)[:-j]; return fade(st(y,np.roll(y,17)),.001,.3)*.22
def ring(d=6,f=220,rise=1.5):
    """the gold ring drawing itself: a wet finger on glass, in just thirds"""
    t=T(d); L=np.zeros_like(t); R=np.zeros_like(t)
    for i,(r,a) in enumerate(((1,.5),(1.5,.45),(2,.5),(2.5,.3),(3,.25),(4,.16),(5,.09),(6.02,.05))):
        v=1+.0016*np.sin(2*np.pi*(4.1+.3*i)*t+i); g=np.clip((t-rise*i/8)/1.,0,1)**1.5; ph=2*np.pi*np.cumsum(f*r*v)/SR; L+=a*g*np.sin(ph); R+=a*g*np.sin(ph+.7+i)
    return fade(st(L,R),.4,1.6)*.16
def outsider(d=4,f=110,seed=3,shep=1):
    """anything from outside the page: endlessly rising tones (Shepard), perfectly smooth"""
    t=T(d); o=[]
    for c in(0,1):
        x=np.zeros_like(t)
        for k in range(9): p=((k+t*.055*shep+c*.004)%9); fr=55*2**p; a=np.exp(-((p-3.6)/1.7)**2); x+=a*np.sin(2*np.pi*np.cumsum(fr)/SR+k)
        o.append(x)
    return fade(st(*o),.6,.9)*.13
def rift(d=8,seed=5):
    """light coming through the page: a chord of noise bands opening upward with a low floor"""
    t=T(d); k=np.clip(t/d,0,1); L=np.zeros_like(t); R=np.zeros_like(t); rs=np.random.RandomState(seed)
    for i in range(26): f=65.4*2**(rs.uniform(0,5.5)); f=65.4*2**(round(np.log2(f/65.4)*12/1)/12) if i%2 else f; a=np.clip(k*3-i/12.,0,1)*.9/(1+i*.12); vib=1+.004*np.sin(2*np.pi*rs.uniform(.1,.5)*t+i); ph=2*np.pi*np.cumsum(f*vib*(1+.02*k*k))/SR; L+=a*np.sin(ph+rs.uniform(0,6)); R+=a*np.sin(ph+rs.uniform(0,6))
    n=filt(noise(len(t),seed),200,6000)*k**2*.6; sub=np.sin(2*np.pi*np.cumsum(38+8*k)/SR)*k*1.6; return fade(st(np.tanh((L+n+sub)*.33),np.tanh((R+np.roll(n,900)+sub)*.33)),.05,.7)*.5
def geo(d=12,seed=7):
    """the Geometer: whole-number ratios entering one by one, each placed exactly; near silence between them"""
    t=T(d); L=np.zeros_like(t); R=np.zeros_like(t); R_=[1,2,3,4,5,6,8,9,10,12,15,16]; 
    for i,r in enumerate(R_): s=d*.72*i/len(R_); g=np.clip((t-s)/.8,0,1)*np.exp(-np.maximum(t-s,0)/(d*.55)); f=65.406*r; pn=.5+.45*np.sin(i*2.4); x=np.sin(2*np.pi*f*t+i)*g/(1+.22*r); L+=x*(1-pn); R+=x*pn
    return fade(st(L,R),.05,1.6)*.34
def dot(): t=T(.35); x=np.sin(2*np.pi*880*t)*np.exp(-t/.012)+np.sin(2*np.pi*55*t)*np.exp(-t/.09)*1.2; return fade(st(x),.0005,.05)*.5
def thud(f=48,d=1.4,seed=2): t=T(d); x=np.sin(2*np.pi*np.cumsum(f*(1+1.8*np.exp(-t/.03)))/SR)*np.exp(-t/.34)+filt(noise(len(t),seed),60,500)*np.exp(-t/.06)*.5; return fade(st(np.tanh(x*1.3)),.001,.2)*.7
def snap(seed=0,p=1.): t=T(.16); x=filt(noise(len(t),seed),900*p,7000)*np.exp(-t/.008)+np.sin(2*np.pi*330*p*t)*np.exp(-t/.02)*.7; return fade(st(x),.0005,.03)*.35
def pop(p=1.): t=T(.14); x=np.sin(2*np.pi*np.cumsum((260+900*t/.14)*p)/SR)*np.exp(-t/.035); return fade(st(x),.001,.03)*.4
def whoosh(d=1.2,seed=4,up=True):
    from scipy.signal import sosfilt,butter
    n=int(d*SR); x=noise(n,seed); k=np.linspace(0,1,n); e=np.sin(np.pi*k)**2; a=filt(x,150,900); b=filt(x,900,5000); m=k if up else 1-k; y=(a*(1-m)+b*m*.7)*e; p=.25+.5*k; return st(y*np.sqrt(1-p),y*np.sqrt(p))*.35
def stitch(seed=0): t=T(.42); r=np.random.RandomState(seed); x=filt(noise(len(t),seed),500,3800)*np.exp(-((t-.05)/.012)**2)*.8+filt(noise(len(t),seed+9),1500,6500)*np.clip((t-.12)/.05,0,1)*np.exp(-np.maximum(t-.17,0)/.07)*.35; return fade(st(x),.001,.05)*.35
def quill(d=.5,seed=0): t=T(d); x=filt(noise(len(t),seed),1800,7500)*(.5+.5*np.sin(2*np.pi*(17+3*np.sin(seed))*t))**2*np.sin(np.pi*t/d); return st(x)*.12
def pluck(f=440,d=2.,seed=0,damp=.996):
    """plucked gut string (psaltery) by string model"""
    n=int(d*SR); N=int(SR/f); r=np.random.RandomState(seed); b=r.uniform(-1,1,N); from scipy.signal import lfilter
    x=np.zeros(n); x[:N]=b; a=np.zeros(N+2); a[0]=1; a[N]=-damp*.5; a[N+1]=-damp*.5; y=lfilter([1],a,x); y=filt(y,80,6500); return fade(st(y,np.roll(y,11)),.001,.2)*.3
def make(name,**k): return globals()[name](**k)
