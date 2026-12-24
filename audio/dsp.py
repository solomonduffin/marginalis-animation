"""Shared tools for mix.py, synth.py and look.py: decoding, loudness (BS.1770), filters that move, spaces, the limiter. Everything is float32 stereo (n,2) at 48 kHz."""
import os,glob,json,hashlib,uuid,subprocess as sp,numpy as np
from scipy.signal import butter,sosfilt,sosfiltfilt,oaconvolve,stft,istft
from scipy.ndimage import minimum_filter1d,uniform_filter1d
from numba import njit
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); SR=48000; CA='audio/raw/.cache'; os.makedirs(CA,exist_ok=True)
LIC={}
for _f in glob.glob('research/sources/*.jsonl'):
    for _l in open(_f,encoding='utf-8'):
        if '"audio/raw' in _l: _d=json.loads(_l); LIC[os.path.splitext(os.path.basename(_d['file']))[0]]=_d
def keep(p,x):
    """write a cache file whole; two threads making the same sound do not get in each other's way"""
    t=f'{p}.{uuid.uuid4().hex}.npy'; np.save(t,x)
    try: os.replace(t,p)
    except OSError: os.path.exists(t) and os.remove(t)
def path(name):
    p=[q for q in glob.glob(f'audio/raw/{glob.escape(name)}.*')]
    if not p: raise FileNotFoundError('no recording '+name)
    if LIC.get(name,{}).get('use')!='film': raise PermissionError(name+' is not licensed for the film')
    return p[0]
def decode(name,a=0.,l=None,rate=1.):
    """l seconds of RESULT (l*rate seconds of the file) starting at a seconds in the file; rate>1 is higher and faster, like tape"""
    p=path(name); c=f"{CA}/d_{hashlib.md5(f'{name}|{a:.4f}|{l}|{rate:.5f}|{os.path.getmtime(p):.0f}'.encode()).hexdigest()}.npy"
    if os.path.exists(c): return np.load(c)
    r=sp.run(['ffmpeg','-loglevel','error','-ss',f'{a:.4f}',*(['-t',f'{l*rate+.05:.4f}'] if l else []),'-i',p,'-ac','2','-ar',str(round(SR/rate)),'-f','f32le','-'],capture_output=True).stdout
    x=np.frombuffer(r,np.float32).reshape(-1,2).copy()
    if len(x)<100: raise ValueError(f'{name}: nothing at {a}s')
    if l: x=x[:int(l*SR)]
    x-=x.mean(0); keep(c,x); return x
# ---- loudness, exactly as broadcast meters do it
_K=np.array([[1.53512485958697,-2.69169618940638,1.19839281085285,1.,-1.69065929318241,.73248077421585],[1.,-2.,1.,1.,-1.99004745483398,.99007225036621]])
@njit(cache=True,nogil=True)
def _bq(x,sos,y):
    for c in range(x.shape[1]):
        for s in range(sos.shape[0]):
            b0,b1,b2,_,a1,a2=sos[s]; z1=0.; z2=0.
            for i in range(x.shape[0]):
                v=x[i,c] if s==0 else y[i,c]; o=b0*v+z1; z1=b1*v-a1*o+z2; z2=b2*v-a2*o; y[i,c]=o
def biquads(x,sos): y=np.empty(x.shape,np.float64); _bq(x,np.asarray(sos,np.float64),y); return y
def kw(x): return biquads(x,_K)
@njit(cache=True,nogil=True)
def _hops(x,sos,h):
    m=(x.shape[0]+h-1)//h; e=np.zeros(m)
    for c in range(x.shape[1]):
        z=np.zeros((2,2))
        for i in range(x.shape[0]):
            v=float(x[i,c])
            for s in range(2): b0,b1,b2,_,a1,a2=sos[s]; o=b0*v+z[s,0]; z[s,0]=b1*v-a1*o+z[s,1]; z[s,1]=b2*v-a2*o; v=o
            e[i//h]+=v*v
    return e
def moment(x,win=.4,hop=.1):
    """K-weighted loudness in LUFS for every window"""
    h=int(round(hop*SR)); k=int(round(win/hop)); e=_hops(np.ascontiguousarray(x),_K,h); full=len(x)//h; e=e[:max(full,1)]
    if len(e)<k: e=np.pad(e,(0,k-len(e)))
    c=np.concatenate([[0.],np.cumsum(e)]); return -.691+10*np.log10(np.maximum(c[k:]-c[:-k],0)/(k*h)+1e-15)
def lufs(x):
    m=moment(x); e=lambda q:10*np.log10(np.mean(10**(q/10))+1e-15) if len(q) else -99.; g=m[m>-70]; return e(g[g>e(g)-10]) if len(g) else -99.
def level(x,target=-20.,peak=.7):
    """one loudness for everything: the loudest passages (90th percentile of 0.4 s windows) sit at target, short knocks are held by their peak"""
    m=moment(x) if len(x)>.45*SR else moment(x)[:1]; q=np.percentile(m[m>m.max()-30],90); return (x*min(10**((target-q)/20),peak/(np.abs(x).max()+1e-9))).astype(np.float32)
# ---- filters
def filt(x,lo=None,hi=None,o=2):
    if lo: x=sosfilt(butter(o,lo,'highpass',fs=SR,output='sos'),x,axis=0)
    if hi and hi<SR/2: x=sosfilt(butter(o,hi,'lowpass',fs=SR,output='sos'),x,axis=0)
    return x
def moving(x,hp=None,lp=None,o=4):
    """filters whose corner moves: hp / lp are [[seconds,Hz],...]"""
    n=2048; f,t,Z=stft(x.T,SR,nperseg=n,noverlap=n-512,padded=True); f=np.maximum(f,1.)[:,None]
    for q,s in((hp,-1),(lp,1)):
        if q: q=np.array(q,float); fc=np.exp(np.interp(t,q[:,0],np.log(q[:,1])))[None]; Z*=1/np.sqrt(1+(f/fc)**(2*o*s))
    y=istft(Z,SR,nperseg=n,noverlap=n-512)[1].T; return y[:len(x)].astype(np.float32) if len(y)>=len(x) else np.pad(y,((0,len(x)-len(y)),(0,0))).astype(np.float32)
# ---- spaces: decaying noise with its own colour, first echoes and pre-delay
SPACES=dict(room=(.55,5200,.004,((.007,.5),(.011,.4),(.017,.35),(.023,.25)),180),hall=(3.2,4200,.012,((.019,.3),(.031,.25),(.047,.2)),90),stone=(5.5,2600,.03,((.041,.5),(.067,.4),(.103,.35),(.151,.25)),60),
 air=(1.1,3200,.06,((.085,.5),(.19,.3),(.31,.2)),250),page=(.28,7500,.002,((.0031,.6),(.0067,.5),(.0109,.4)),300),cosmos=(9.,7000,.05,(),120))
def ir(space='hall'):
    d,lp,pre,early,hp=SPACES[space]; r=np.random.RandomState(sum(map(ord,space))); n=int(d*1.15*SR); t=np.arange(n)/SR; x=r.normal(0,1,(n,2))
    bright=filt(x,hp,lp,1)*np.exp(-6.9*t/(d*.55))[:,None]; dark=filt(x,hp,lp*.35,1)*np.exp(-6.9*t/d)[:,None]*1.5; y=bright+dark
    if space=='cosmos': y*=(1-np.exp(-t/.5))[:,None]
    y/=np.sqrt((y**2).sum(0)); z=np.zeros((n+int(pre*SR),2)); z[int(pre*SR):]=y
    for i,(s,g) in enumerate(early): z[int(s*SR),0]+=g*(.9 if i%2 else .5); z[int((s*1.07)*SR),1]+=g*(.5 if i%2 else .9)
    z[-2400:]*=np.linspace(1,0,2400)[:,None]; return z.astype(np.float32)
def reverb(x,space):
    h=ir(space); return np.stack([oaconvolve(x[:,c],h[:,c])[:len(x)] for c in(0,1)],1).astype(np.float32)
# ---- the last stage
def truepeak(x):
    """4 times oversampled peak, looking only where it can matter"""
    from scipy.signal import resample_poly
    b=2400; n=len(x)//b*b; p=np.maximum(np.abs(x[:n,0]),np.abs(x[:n,1])).reshape(-1,b).max(1); m=0.
    for i in np.argsort(p)[::-1][:400]:
        a=max(0,i*b-256); m=max(m,np.abs(resample_poly(x[a:i*b+b+256],4,1,axis=0)).max())
    return 20*np.log10(m+1e-9)
@njit(cache=True,nogil=True)
def _lim(x,ceil,k,rel):
    n=x.shape[0]; g=np.ones(n+k,np.float32); 
    for i in range(n):
        p=max(abs(x[i,0]),abs(x[i,1])); 
        if p>ceil: g[i]=ceil/p
    q=np.ones(n+k,np.float32); dq=np.zeros(k+2,np.int64); h=0; t=0   # running minimum of the next k samples
    for i in range(n+k):
        while t>h and g[dq[(t-1)%(k+2)]]>=g[i]: t-=1
        dq[t%(k+2)]=i; t+=1
        if dq[h%(k+2)]<=i-k: h+=1
        q[i]=g[dq[h%(k+2)]]
    c=np.exp(-1./(rel*48000)); e=1.; s=float(k); buf=np.ones(k,np.float32); y=np.empty_like(x); m=np.ones(n//4800+1)   # slow release, then a moving average so that the gain never jumps
    for i in range(n+k):
        e=min(q[i],1.-(1.-e)*c); j=i%k; s+=e-buf[j]; buf[j]=e
        if i>=k-1 and i-k+1<n: a=min(s/k,1.); y[i-k+1,0]=x[i-k+1,0]*a; y[i-k+1,1]=x[i-k+1,1]*a; j=(i-k+1)//4800; m[j]=min(m[j],a)
    return y,m
def limit(x,ceil=.84,look=.005,rel=.12):
    """look-ahead limiter: the gain is already down when the peak comes, and recovers slowly. Returns the sound and the reduction in dB for every 0.1 s"""
    y,m=_lim(x.astype(np.float32),ceil,int(look*SR),rel); return y,-20*np.log10(m)
# ---- no words: the film has none, in any language. The mixer sends every singer and every crowd through one of these
def nowords_song(x):
    """a choir keeps its notes and its breath and loses its words: every vowel is given the same shape of mouth, and everything quicker than a sixth of a second (all consonants) dissolves"""
    from scipy.ndimage import gaussian_filter1d
    n=8192; h=2048; f,t,Z=stft(x.T,SR,nperseg=n,noverlap=n-h,padded=True); P=gaussian_filter1d((np.abs(Z)**2).mean(0),1.6,axis=1)+1e-12; e=np.log(gaussian_filter1d(P,46,axis=0)+1e-12)/2; v=(f>200)&(f<3000); L=e[v].mean(0); w=np.exp(L-L.max())**1.5
    mean=((e-L)*w).sum(1)/w.sum(); g=np.clip(mean[:,None]+L[None]-e,-3.5,2.3); M=np.sqrt(P)*np.exp(g)*(1/np.sqrt(1+(f/3600)**6))[:,None]; q=np.exp(2j*np.pi*np.random.RandomState(1).rand(*P.shape)); U=Z/np.sqrt((np.abs(Z)**2).mean(0)+1e-12); U/=np.exp(1j*np.angle(U[:1]))
    y=istft(M[None]*U*q[None],SR,nperseg=n,noverlap=n-h)[1].T.real; y=y[:len(x)]; return np.pad(y,((0,len(x)-len(y)),(0,0))).astype(np.float32)
def nowords_crowd(x,seg=.21):
    """a crowd keeps its size and its mood, and nobody can be understood: every fifth of a second is turned round on the spot (speech is lost from about 0.13 s upwards)"""
    n=int(seg*SR); c=int(.03*SR); w=np.ones(n+c); w[:c]=np.sin(np.linspace(0,np.pi/2,c))**2; w[-c:]=w[:c][::-1]; y=np.zeros((len(x)+n+c,2),np.float32); p=np.concatenate([x,np.zeros((n+c,2),x.dtype)])
    for i in range(0,len(x),n): y[i:i+n+c]+=(p[i:i+n+c][::-1]*w[:,None]).astype(np.float32)
    return y[:len(x)]
CROWDS=('amb_crowd_','sfx_children','sfx_demons','amb_wind_voices','sfx_battle')
def nowords(name,x): return nowords_song(x) if name.startswith('vox_') else nowords_crowd(x) if name.startswith(CROWDS) else x
