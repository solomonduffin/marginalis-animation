"""Does the sound land on the picture? Every cue with "key":"name of the hit" is looked for in the finished mix.
  python audio/sync.py            all scenes      python audio/sync.py s09 s12      some      --all prints every key hit, not only the misses
  python audio/sync.py --control  how easily the measurement is fooled: the same search at wrong places
Planned = the time in the picture ("at", else "t"). Two measurements are added up:
  place = where the cue's own waveform sits in out/audio/mix.wav (matched filter, both sides whitened with the spectrum of the mix there, searched 0.4 s to each side)
  own   = where, inside the cue by itself, its first clear attack is
A question mark = the best match does not stand out (less than 1.25 times the next best place or 6 times the usual level): something covers the cue, or it is a steady tone, or the same sound comes again within 0.4 s. These are not counted as found.
This says when a sound happens. It does not say that anybody notices it (mix.py --check lists buried cues), nor that the time in the table is the right one for the picture."""
import sys,json; sys.argv,A=sys.argv[:1],sys.argv[1:]
import mix; from mix import *
W=512; H=96; f=np.fft.rfftfreq(W,1/SR); ED=np.geomspace(60,16000,25); IX=[np.flatnonzero((f>=a)&(f<max(b,a+100))) for a,b in zip(ED,ED[1:])]; WIN=np.hanning(W); R=.4
def attack(x):
    """seconds from the start of x to its first clear attack (at least 40 % as steep as its steepest)"""
    x=np.pad(x[:int(.6*SR)],((int(.05*SR),W),(0,0))); i=np.arange(0,len(x)-W,H); P=np.zeros((len(i),len(IX)))
    for c in(0,1): S=np.abs(np.fft.rfft(x[i[:,None]+np.arange(W),c]*WIN,axis=1))**2; P+=np.stack([S[:,q].sum(1) for q in IX],1)
    L=10*np.log10(P+1e-4*P.max()+1e-12); k=4; w=P.max(0)/P.max(); d=(np.maximum(L[2*k:]-L[:-2*k],0)*w).sum(1); j=next(i for i in range(len(d)) if d[i]>=.4*d.max() and d[i]==d[max(0,i-6):i+7].max()); return (j+k)*H/SR+W/2/SR-.05
def place(x,m):
    """lag in seconds of x inside m (m starts R before the planned start), and how far the peak stands out"""
    n=2**int(np.ceil(np.log2(len(m)+len(x)))); y=np.zeros(int(2*R*SR)+1)
    for c in(0,1):
        X=np.fft.rfft(x[:,c],n); M=np.fft.rfft(m[:,c],n); p=np.abs(M)**2; k=max(3,int(60*n/SR)); s=np.convolve(p,np.ones(k)/k,'same')+1e-6*p.max()+1e-20; y+=np.fft.irfft(M*np.conj(X)/s,n)[:len(y)]
    a=np.abs(y); i=int(a.argmax()); far=np.abs(np.arange(len(a))-i)>int(.004*SR); return i/SR-R,a[i]/(a[far].max()+1e-20),a[i]/(np.median(a)+1e-20)
def check(ids=None,every=False,quiet=False,shift=0.):
    F=sf.SoundFile('out/audio/mix.wav'); rows=[]
    for s in scenes():
        if ids and s['id'] not in ids: continue
        s0=s['start']-s['a']
        for c in json.load(open(f"audio/cues/{s['id']}.json",encoding='utf-8')):
            if not c.get('key') or c.get('off') or c['s'] in('mute','hold'): continue
            at=c.get('at',c['t']); x=render(c); t=c['t']-(c['hit']-c.get('in',0))/c.get('rate',1.) if 'hit' in c else c['t']; lead=int(max(0,at-t-.1)*SR); own=t-at+attack(x[int(max(0,at-t-.15)*SR):])+max(0,int(max(0,at-t-.15)*SR)/SR)
            x=x[lead:lead+int(.7*SR)]; a0=int((s0+t+shift-R)*SR)+lead; a0=min(a0,F.frames-1); F.seek(max(0,a0)); m=F.read(len(x)+int(2*R*SR)+1-max(0,-a0),dtype='float32'); m=np.pad(m,((max(0,-a0),0),(0,0))); m=np.pad(m,((0,max(0,len(x)+int(2*R*SR)+1-len(m))),(0,0))); lag,r2,z=place(x,m); rows.append((s['id'],at,c['key'],c['s'],lag,own,r2>=1.25 and z>=6))
    found=[r for r in rows if r[6]]; good=[r for r in found if abs(r[4]+r[5])<=.06]; look=[r for r in rows if not r[6] or abs(r[4]+r[5])>.06]
    if not quiet:
        print(f'{len(rows)} key hits: {len(found)} found in the mix, {len(good)} of them within 60 ms (half within {1000*np.median([abs(r[4]+r[5]) for r in good]) if good else 0:.0f} ms), {len(found)-len(good)} further off, {len(rows)-len(found)} uncertain (for {sum(1 for r in rows if not r[6] and abs(r[4])<=.005)} of those the best match is also exactly in place)'); print('scene planned   place    own    hit')
        for r in (rows if every else look): print(f"{r[0]}  {r[1]:7.3f}  {1000*r[4]:+5.0f}ms{' ' if r[6] else '?'} {1000*r[5]:+5.0f}ms  {r[2]} [{r[3]}]")
    return rows
if __name__=='__main__':
    ids=[a for a in A if not a.startswith('-')] or None
    if '--control' in A:
        for d in(0,-.2,-.1,.1,.2,3.7): Q=check(ids,quiet=True,shift=d); print(f'looking {1000*d:+5.0f} ms away: {sum(r[6] for r in Q)} of {len(Q)} found, {sum(1 for r in Q if r[6] and abs(r[4]+r[5])<=.06)} pass, {sum(1 for r in Q if r[6] and abs(r[4]+d)<=.005)} found at their true place')
    else: check(ids,'--all' in A)
