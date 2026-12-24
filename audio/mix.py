"""The whole soundtrack, tied to the edit: cue times are inside a scene, so sound follows any change in edit/film.json.
  python audio/mix.py            -> out/audio/mix.wav (48 kHz stereo) + out/audio/report.txt with measured levels
Cues live in audio/cues/sNN.json (or audio/cues/film.json with "scene": null and film time): a list of
 {"t":3.2,"s":"bell_small","in":0,"len":1.5,"g":-6,"pan":0,"a":0.01,"r":0.3,"rate":1,"rev":0.2,"hp":0,"lp":0,"bus":"fx","note":"..."}
 s: a name in audio/raw, or "syn:bell" with "k":{...} for audio/synth.py. g in dB relative to the sound normalised to -20 LUFS-like RMS (synth is not normalised). bus: music | amb | fx.
 "env":[[t,dB],...] optional volume curve inside the cue. "rep":n,"every":s repeats. Music is ducked a little under "fx" cues with "duck":true.
Any cue may start before 0 or run past the scene's end: sound bridges cuts, picture does not."""
import json,os,sys,glob,subprocess as sp,numpy as np,hashlib,concurrent.futures as cf
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); sys.path[:0]=['audio','edit']; import synth; from film import scenes; from scipy.signal import fftconvolve,butter,sosfiltfilt,resample_poly
SR=48000; CA='audio/raw/.cache'; os.makedirs(CA,exist_ok=True); os.makedirs('out/audio',exist_ok=True)
LIC={}
for f in glob.glob('research/sources/*.jsonl'):
    for l in open(f,encoding='utf-8'):
        if '"audio/raw' in l: d=json.loads(l); LIC[os.path.splitext(os.path.basename(d['file']))[0]]=d
def load(name,a,l,rate):
    """decode just the part we need, level it, cache it"""
    p=(glob.glob(f'audio/raw/{name}.*') or [None])[0]
    if not p: raise FileNotFoundError('no recording '+name)
    if LIC.get(name,{}).get('use')!='film': raise PermissionError(name+' is not licensed for the film')
    c=f"{CA}/{hashlib.md5(f'{name}{a}{l}{rate}'.encode()).hexdigest()}.npy"
    if os.path.exists(c): return np.load(c)
    r=sp.run(['ffmpeg','-loglevel','error','-ss',str(a),'-t',str(l*rate+.05),'-i',p,'-ac','2','-ar',str(int(SR/rate)),'-f','f32le','-'],capture_output=True).stdout; x=np.frombuffer(r,np.float32).reshape(-1,2).copy()
    if len(x)<100: raise ValueError(f'{name}: nothing at {a}s')
    w=max(1,int(.4*SR)); e=np.sqrt(np.convolve((x**2).mean(1),np.ones(w)/w,'same')[::480]+1e-12); lvl=np.percentile(e,90); pk=np.abs(x).max(); x*=min(.1/lvl,.7/pk); np.save(c,x); return x
def ir(sec,seed,lp): r=np.random.RandomState(seed); n=int(sec*SR); t=np.arange(n)/SR; x=r.normal(0,1,(n,2))*np.exp(-6.9*t/sec)[:,None]; x=sosfiltfilt(butter(1,lp,fs=SR,output='sos'),x,axis=0); x[:int(.012*SR)]=0; return (x/np.sqrt((x**2).sum(0))).astype(np.float32)
def render(c):
    l=c.get('len'); 
    if c['s'].startswith('syn:'): x=synth.make(c['s'][4:],**c.get('k',{})); x=x[:int(l*SR)] if l else x
    else: x=load(c['s'],c.get('in',0),l or 4,c.get('rate',1.))
    if c.get('rate',1.)!=1 and c['s'].startswith('syn:'): q=c['rate']; i=np.arange(0,len(x)-1,q); x=np.stack([np.interp(i,np.arange(len(x)),x[:,k]) for k in(0,1)],1)
    x=synth.fade(x,c.get('a',.008),c.get('r',.12)).astype(np.float32)
    if c.get('hp') or c.get('lp'): x=synth.filt(x,c.get('hp') or None,c.get('lp') or None)
    if c.get('env'): t=np.arange(len(x))/SR; q=np.array(c['env'],float); x=x*(10**(np.interp(t,q[:,0],q[:,1])/20))[:,None]
    p=c.get('pan',0.); x=x*np.array([np.cos((p+1)*np.pi/4),np.sin((p+1)*np.pi/4)])*1.414*10**(c.get('g',0)/20); return x.astype(np.float32)
def main():
    S=scenes(); T=S[-1]['start']+S[-1]['len']; pre=2*SR; N=int(T*SR)+pre+4*SR; bus={k:np.zeros((N,2),np.float32) for k in('music','amb','fx','rev')}; duck=np.zeros(N//480+1,np.float32); J=[]
    for s in S:
        p=f"audio/cues/{s['id']}.json"
        if os.path.exists(p): J+=[(s['start']-s['a'],c,s['id']) for c in json.load(open(p,encoding='utf-8'))]
    if os.path.exists('audio/cues/film.json'): J+=[(0,c,'film') for c in json.load(open('audio/cues/film.json',encoding='utf-8'))]
    bad=[]; 
    def job(j):
        try: return j,render(j[1])
        except Exception as e: return j,e
    with cf.ThreadPoolExecutor(4) as ex:
        for (s0,c,sid),x in ex.map(job,J):
            if isinstance(x,Exception): bad.append(f"{sid} {c.get('t')} {c['s']}: {x}"); continue
            for r in range(c.get('rep',1)):
                i=int((s0+c['t']+r*c.get('every',0))*SR)+pre; a=max(0,-i); y=x[a:a+max(0,N-max(i,0))]; i=max(i,0)
                if i>=N or not len(y): continue
                bus[c.get('bus','fx')][i:i+len(y)]+=y
                if c.get('rev'): bus['rev'][i:i+len(y)]+=y*c['rev']
                if c.get('duck'): duck[i//480:(i+len(y))//480]=1
    k=np.hanning(61); k/=k.sum(); d=np.convolve(duck,k,'same'); g=10**(-5.5*np.interp(np.arange(N)/480,np.arange(len(d)),d)/20); m=bus['music']*g[:,None].astype(np.float32)
    wet=np.stack([fftconvolve(bus['rev'][:,c],ir(3.2,11,4200)[:,c])[:N] for c in(0,1)],1)*.55; x=m+bus['amb']+bus['fx']+wet; x=x[pre:pre+int(T*SR)]
    x=sosfiltfilt(butter(2,28,'highpass',fs=SR,output='sos'),x,axis=0); raw='out/audio/_raw.wav'; import soundfile as sf; sf.write(raw,(x*.5).astype(np.float32),SR,subtype='FLOAT')
    def meas(p): e=sp.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,errors='replace').stderr; e=e[e.rfind('Summary:'):]; import re; return {k:float(re.search(k+r':\s+(-?[\d.]+)',e)[1]) for k in('I','LRA','Peak')}
    a=meas(raw); G=-16.-a['I']; tmp='out/audio/_mix.wav'; sp.run(['ffmpeg','-y','-loglevel','error','-i',raw,'-af',f'volume={G:.2f}dB,alimiter=limit=0.82:attack=4:release=120:level=false','-ar','48000','-c:a','pcm_s24le',tmp],check=True); b=meas(tmp); os.replace(tmp,'out/audio/mix.wav'); y,_=sf.read('out/audio/mix.wav')
    L=[f"length {len(y)/SR:.3f} s (film {T:.3f})",f"loudness {b['I']} LUFS, range {b['LRA']} LU, true peak {b['Peak']} dBTP",f"cues {len(J)}, failed {len(bad)}"]+['  FAILED '+q for q in bad]
    for s in S:
        z=y[int(s['start']*SR):int((s['start']+s['len'])*SR)]; w=[20*np.log10(np.sqrt((z[i:i+SR]**2).mean())+1e-9) for i in range(0,len(z)-SR//2,SR)]; L.append(f"{s['id']} rms per second: "+' '.join(f'{v:.0f}' for v in w))
    open('out/audio/report.txt','w').write('\n'.join(L)); print('\n'.join(L))
if __name__=='__main__': main()
