"""Shared tools for mix.py, synth.py and look.py: decoding, loudness (BS.1770), filters that move, spaces, the limiter. Everything is float32 stereo (n,2) at 48 kHz."""
import os,glob,json,hashlib,subprocess as sp,numpy as np
from scipy.signal import butter,sosfilt,sosfiltfilt,oaconvolve,stft,istft
from scipy.ndimage import minimum_filter1d,uniform_filter1d
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); SR=48000; CA='audio/raw/.cache'; os.makedirs(CA,exist_ok=True)
LIC={}
for _f in glob.glob('research/sources/*.jsonl'):
    for _l in open(_f,encoding='utf-8'):
        if '"audio/raw' in _l: _d=json.loads(_l); LIC[os.path.splitext(os.path.basename(_d['file']))[0]]=_d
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
    x-=x.mean(0); t=f'{c}.{os.getpid()}.tmp.npy'; np.save(t,x); os.replace(t,c); return x
# ---- loudness, exactly as broadcast meters do it
_K=np.array([[1.53512485958697,-2.69169618940638,1.19839281085285,1.,-1.69065929318241,.73248077421585],[1.,-2.,1.,1.,-1.99004745483398,.99007225036621]])
def kw(x): return sosfilt(_K,x,axis=0)
def moment(x,win=.4,hop=.1):
    """K-weighted loudness in LUFS for every window"""
    n,h=int(win*SR),int(hop*SR); y=kw(np.concatenate([x,np.zeros((max(0,n-len(x)),2),x.dtype)]) if len(x)<n else x); c=np.concatenate([[0.],np.cumsum((y.astype(np.float64)**2).sum(1))]); i=np.arange(0,len(y)-n+1,h); return -.691+10*np.log10(np.maximum(c[i+n]-c[i],0)/n+1e-15)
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
    b=2400; n=len(x)//b*b; p=np.abs(x[:n]).max(1).reshape(-1,b).max(1); m=0.
    for i in np.argsort(p)[::-1][:400]:
        a=max(0,i*b-256); m=max(m,np.abs(resample_poly(x[a:i*b+b+256],4,1,axis=0)).max())
    return 20*np.log10(m+1e-9)
def limit(x,ceil=.84,look=.004,rel=.09):
    """look-ahead limiter without pumping: gain is the smoothed running minimum"""
    p=np.maximum(np.abs(x).max(1),1e-9); g=np.minimum(1.,ceil/p).astype(np.float32); k=int(look*SR); g=minimum_filter1d(g,2*k+1)
    h=int(rel*SR); s=minimum_filter1d(uniform_filter1d(minimum_filter1d(g,h),h),1); g=np.minimum(uniform_filter1d(g,k),np.maximum(s,0)); g=np.minimum(g,uniform_filter1d(g,2*k+1)); return x*g[:,None],-20*np.log10(g.min())
