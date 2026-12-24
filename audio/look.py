"""Looking at sound, for an editor who cannot hear it. NAME is a recording, or a .wav path (out/audio/mix.wav), or syn:bell.
  python audio/look.py spec NAME [in] [len] [out.png] [--rate r] [--max hz]   log-frequency spectrogram with loudness curve and onsets
  python audio/look.py on NAME [in] [len]       onsets: time, strength, brightness
  python audio/look.py key NAME [in] [len]      strongest pitches, tuning offset in cents, best tonic
  python audio/look.py tune NAME [in] [len]     melody line as notes (predominant pitch)
  python audio/look.py beat NAME [in] [len]     steady pulse in seconds and its first beat"""
import sys,os,argparse,numpy as np,soundfile as sf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from dsp import *
from scipy.signal import find_peaks,medfilt
N_=['C','C#','D','Eb','E','F','F#','G','Ab','A','Bb','B']
def get(name,a=0,l=None,rate=1.):
    if name.startswith('syn:'): import synth; x=synth.make(name[4:]); return x[int(a*SR):int((a+l)*SR) if l else None]
    if name.endswith('.wav'): x,_=sf.read(name,start=int(a*SR),frames=int(l*SR) if l else -1,dtype='float32',always_2d=True); return x
    return decode(name,a,l,rate)
def spec(x,n=4096,hop=480):
    m=x.mean(1) if x.ndim>1 else x; m=np.pad(m,n//2); i=np.arange(0,len(m)-n,hop); w=np.hanning(n); out=np.empty((len(i),n//2+1),np.float32)
    for k in range(0,len(i),512): out[k:k+512]=np.abs(np.fft.rfft(m[i[k:k+512,None]+np.arange(n)]*w,axis=1))/(n/4)
    return out
def onsets(x,hop=240,thr=3.,gap=.05):
    S=np.log1p(1000*spec(x,1024,hop)); d=np.maximum(np.diff(S,axis=0,prepend=S[:1]),0).mean(1); from scipy.ndimage import median_filter; base=median_filter(d,101)+.02; p,_=find_peaks(d,height=base*thr,distance=max(1,int(gap*SR/hop))); f=np.fft.rfftfreq(1024,1/SR)
    o=[]; m=np.abs(x).max(1) if x.ndim>1 else np.abs(x)
    for i in p:   # refine to the steepest rise of the envelope
        a=max(0,i*hop-960); s=m[a:i*hop+960]; e=np.convolve(s,np.ones(48)/48,'same'); j=a+int(np.argmax(np.diff(e))) if len(e)>2 else i*hop; z=S[i]; o.append((j/SR,float(d[i]),float((f*np.expm1(z)).sum()/(np.expm1(z).sum()+1e-9)),20*np.log10(m[j:j+2400].max()+1e-9)))
    return o
def note(f): m=69+12*np.log2(f/440); k=int(round(m)); return f'{N_[k%12]}{k//12-1}{(m-k)*100:+.0f}'
def key(x):
    n=32768; S=spec(x,n,4800); P=(S**2).mean(0); f=np.fft.rfftfreq(n,1/SR); lo,hi=np.searchsorted(f,(60,4000)); L=20*np.log10(P[lo:hi]**.5+1e-9); p,_=find_peaks(L,height=L.max()-34,distance=3); fr=[]
    for i in p:
        i+=lo; a,b,c=np.log(P[i-1:i+2]+1e-20); fr.append((f[i]+f[1]*.5*(a-c)/(a-2*b+c),L[i-lo]))
    fr.sort(key=lambda q:-q[1]); fr=fr[:40]; w=np.array([10**(q[1]/20) for q in fr]); m=np.array([69+12*np.log2(q[0]/440) for q in fr]); z=(w*np.exp(2j*np.pi*m)).sum(); cents=np.angle(z)/2/np.pi*100; ch=np.zeros(12)
    for a,b in zip(m,w): ch[int(round(a-cents/100))%12]+=b
    T=[ch[t]+.7*ch[(t+7)%12]+.25*max(ch[(t+3)%12],ch[(t+4)%12]) for t in range(12)]; o=np.argsort(T)[::-1]; return fr,cents,ch/ch.max(),[(N_[k],round(T[k]/T[o[0]],2)) for k in o[:4]],abs(z)/w.sum()
def melody(x,lo=180,hi=1100,hop=960):
    """harmonic-sum salience and the smoothest path through it"""
    n=8192; S=spec(x,n,hop); S=S/(np.convolve(S.mean(0),np.ones(200)/200,'same')+1e-6); S=np.log1p(S*S.shape[1]**0*20); g=np.arange(12*np.log2(lo/440),12*np.log2(hi/440),.2); fr=440*2**(g/12); C=np.zeros((len(S),len(g)))
    for h,w in enumerate((1,.8,.6,.45,.35,.25),1): C+=w*np.stack([np.interp(fr*h,np.arange(n//2+1)*SR/n,s) for s in S])
    C-=C.mean(1,keepdims=True); D=np.zeros_like(C); B=np.zeros(C.shape,int); D[0]=C[0]; k=np.arange(len(g)); pen=np.minimum(.25*np.abs(k[:,None]-k[None])*.2,1.4)
    for t in range(1,len(C)): q=D[t-1][None]-pen; B[t]=q.argmax(1); D[t]=C[t]+q.max(1)
    p=[int(D[-1].argmax())]
    for t in range(len(C)-1,0,-1): p.append(B[t][p[-1]])
    p=np.array(p[::-1]); return g[p]+69,C[np.arange(len(p)),p]
def notes(m,hop=960,least=.07):
    m=medfilt(m,5); o=[]; s=0
    for i in range(1,len(m)+1):
        if i==len(m) or abs(m[i]-np.median(m[s:i]))>.55:
            if (i-s)*hop/SR>=least: o.append((s*hop/SR,(i-s)*hop/SR,float(np.median(m[s:i]))))
            s=i
    r=[]
    for q in o:
        if r and abs(r[-1][2]-q[2])<.4 and q[0]-r[-1][0]-r[-1][1]<.03: r[-1]=(r[-1][0],q[0]+q[1]-r[-1][0],r[-1][2])
        else: r.append(q)
    return r
def pulse(x,lo=.25,hi=1.3):
    S=np.log1p(1000*spec(x,1024,240)); d=np.maximum(np.diff(S,axis=0,prepend=S[:1]),0).mean(1); d-=uniform_filter1d(d,200); a=np.correlate(d,d,'full')[len(d)-1:]; a/=a[0]; i,j=int(lo*SR/240),int(hi*SR/240); p,_=find_peaks(a[i:j]); p=sorted(p+i,key=lambda k:-a[k])[:6]; out=[]
    for k in p:
        b=(0,-9)
        for per in np.arange(k-2,k+2,.02):   # a fine comb over the whole length, so that the period is exact
            ph=np.arange(0,per,1.); c=[d[np.minimum(np.round(np.arange(q,len(d),per)).astype(int),len(d)-1)].mean() for q in ph[::2]]; m=max(c)
            if m>b[1]: b=(per,m,ph[::2][int(np.argmax(c))])
        out.append((b[0]*240/SR,b[2]*240/SR,b[1]/d.std(),a[k]))
    return out
def picture(x,out,fmax=12000,t0=0.,ons=True,w=1800,h=620,marks=()):
    from PIL import Image,ImageDraw
    S=spec(x,4096,max(240,int(len(x)/w))); f=np.geomspace(40,fmax,h-120); L=20*np.log10(np.maximum(S,1e-7)); I=np.stack([np.interp(f,np.arange(2049)*SR/4096,l) for l in L]).T[::-1]; T=np.linspace(0,I.shape[1]-1,w).astype(int); I=np.clip((I[:,T]+100)/80,0,1)
    im=Image.fromarray((np.stack([np.clip(I*2.2-.6,0,1),np.clip(I*1.8-.9,0,1)+.0,np.clip(np.where(I<.5,I*1.4,1.4-I*1.4)+np.clip(I*3-2.2,0,1),0,1)],2)*255).astype(np.uint8)); c=Image.new('RGB',(w,h),(14,12,16)); c.paste(im,(0,0)); d=ImageDraw.Draw(c); dur=len(x)/SR; X=lambda t:t/dur*w
    for hz in(50,100,200,500,1000,2000,5000,10000):
        if hz<fmax: y=(h-120)*(1-np.log(hz/40)/np.log(fmax/40)); d.line((0,y,10,y),fill='white'); d.text((12,y-6),str(hz),fill='white')
    st=1 if dur<=30 else 5 if dur<=120 else 20
    for t in np.arange(np.ceil(t0/st)*st,t0+dur,st): d.line((X(t-t0),h-120,X(t-t0),h),fill=(70,70,80)); d.text((X(t-t0)+2,h-14),f'{t:g}',fill=(200,200,200))
    m=moment(x,.1 if dur<60 else .4,.02 if dur<60 else .1); q=[(X((i+.5)*(.02 if dur<60 else .1)+.03),h-8-np.clip((v+60)/55,0,1)*108) for i,v in enumerate(m)]
    for v in(-20,-40): y=h-8-(v+60)/55*108; d.line((0,y,w,y),fill=(60,40,40)); d.text((w-26,y-11),str(v),fill=(160,90,90))
    d.line(q,fill=(255,210,90),width=1)
    if ons and dur<60:
        for o in onsets(x): d.line((X(o[0]),h-120,X(o[0]),h-108),fill=(90,255,160))
    for t,s in marks: d.line((X(t-t0),0,X(t-t0),h-120),fill=(120,255,255)); d.text((X(t-t0)+2,2),s,fill=(120,255,255))
    c.save(out)
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('cmd'); a.add_argument('name'); a.add_argument('a',nargs='?',type=float,default=0); a.add_argument('l',nargs='?',type=float,default=None); a.add_argument('out',nargs='?',default=None); a.add_argument('--rate',type=float,default=1); a.add_argument('--max',type=float,default=12000); o=a.parse_args(); x=get(o.name,o.a,o.l,o.rate); print(f'{o.name} {len(x)/SR:.2f} s, {lufs(x):.1f} LUFS, peak {20*np.log10(np.abs(x).max()+1e-9):.1f}')
    if o.cmd=='spec': p=o.out or 'out/audio/look.png'; picture(x,p,o.max,o.a); print(p)
    if o.cmd=='on': print(' '.join(f'{o.a+t*o.rate:.2f}({p:.0f}dB,{c/1000:.1f}k)' for t,s,c,p in onsets(x)))
    if o.cmd=='key': f,c,ch,T,q=key(x); print(f'tuning {c:+.0f} cents (sure {q:.2f}), tonic {T}\n ',' '.join(f'{N_[i]}{v:.2f}' for i,v in enumerate(ch) if v>.12),'\n ',' '.join(f'{note(q[0])}({q[0]:.0f}Hz {q[1]-f[0][1]:.0f})' for q in f[:12]))
    if o.cmd=='tune': m,c=melody(x); print(' '.join(f'{o.a+t:.2f}:{N_[int(round(p))%12]}{int(round(p))//12-1}({d:.2f})' for t,d,p in notes(m)))
    if o.cmd=='beat': print('\n'.join(f'period {p:.4f} s ({60/p:.1f}/min) first at {o.a+s:.3f}, strength {v:.2f}, regular {r:.2f}' for p,s,v,r in pulse(x)))
