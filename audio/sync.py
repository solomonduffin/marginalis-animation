"""Does the sound land on the picture? Every cue with "key":"name of the hit" is looked for in the finished mix.
  python audio/sync.py            all scenes      python audio/sync.py s09 s12      some      --all prints every key hit, not only the misses
Planned = the time in the picture ("at", else "t"). Measured = the nearest clear attack in out/audio/mix.wav within 0.15 s of it (clear = at least 40 % as steep as the steepest there), listened to only in the bands where this cue is stronger than what is around it.
own = the attack of the cue by itself. "covered": the cue is there on time, but something else hides its attack, so the mix gives no answer."""
import sys,json; sys.argv,A=sys.argv[:1],sys.argv[1:]
import mix; from mix import *
W=512; H=96; f=np.fft.rfftfreq(W,1/SR); ED=np.geomspace(60,16000,25); IX=[np.flatnonzero((f>=a)&(f<max(b,a+100))) for a,b in zip(ED,ED[1:])]; WIN=np.hanning(W)
def db(x):
    i=np.arange(0,len(x)-W,H); P=np.zeros((len(i),len(IX)))
    for c in(0,1): S=np.abs(np.fft.rfft(x[i[:,None]+np.arange(W),c]*WIN,axis=1))**2; P+=np.stack([S[:,q].sum(1) for q in IX],1)
    return P
def rise(P,w,floor):
    L=10*np.log10(P+floor); k=4; d=np.maximum(L[2*k:]-L[:-2*k],0); return np.concatenate([np.zeros(k),(d*w).sum(1)/w.sum(),np.zeros(k)])
def check(ids=None,every=False,quiet=False):
    G=10**(json.load(open('out/audio/gain.json'))['dB']/20); F=sf.SoundFile('out/audio/mix.wav'); rows=[]
    for s in scenes():
        if ids and s['id'] not in ids: continue
        s0=s['start']-s['a']
        for c in json.load(open(f"audio/cues/{s['id']}.json",encoding='utf-8')):
            if 'key' not in c or c.get('off') or c['s'] in('mute','hold'): continue
            at=c.get('at',c['t']); x=render(c)*10**(c.get('g',0)/20)*G; t=c['t']-(c['hit']-c.get('in',0))/c.get('rate',1.) if 'hit' in c else c['t']; R=.15; a0=int((s0+at-R-.1)*SR); n=int((2*R+.2)*SR); F.seek(max(0,a0)); m=F.read(n,dtype='float32'); m=np.pad(m,((max(0,-a0),0),(0,0)))[:n]
            y=np.zeros((n,2),np.float32); i=int((s0+t)*SR)-a0; a=max(0,-i); q=x[a:a+max(0,n-max(i,0))]; y[max(i,0):max(i,0)+len(q)]=q; Pm=db(m); Py=db(y); tt=(np.arange(len(Pm))*H+W/2)/SR-R-.1; ok=np.abs(tt)<=R
            rest=np.maximum(np.median(Pm,0)-0*Py.mean(0),1e-9); ry=rise(Py,np.maximum(Py.max(0)/Py.max(),1e-6),1e-4*Py.max()+1e-9); own=tt[ok][ry[ok].argmax()]
            j=np.abs(tt-own)<.05; pk=Py[j].max(0); before=Pm[(tt>own-.09)&(tt<own-.02)].mean(0)+1e-9; w=np.clip(10*np.log10(pk/before+1e-9),0,30)*(pk>pk.max()*1e-3)
            if w.sum()<1: rows.append((s['id'],at,c['key'],c['s'],own,None,0.)); continue
            r=rise(Pm,w,1e-3*Pm.max()+1e-9); q=np.flatnonzero(ok); u=[i for i in q[1:-1] if r[i]>=r[i-1] and r[i]>r[i+1] and r[i]>.4*r[q].max()] or [q[r[q].argmax()]]; k=min(u,key=lambda i:abs(tt[i])); rows.append((s['id'],at,c['key'],c['s'],own,tt[k],r[k]))
    miss=[r for r in rows if r[5] is None or abs(r[5])>.06 or abs(r[4])>.06]; good=[abs(r[5]) for r in rows if r[5] is not None and abs(r[5])<=.06]
    if not quiet:
        print(f'{len(rows)} key hits, {len(good)} within 60 ms (half of them within {1000*np.median(good) if good else 0:.0f} ms), {len(miss)} to look at'); print('scene planned  measured   off    own   hit')
        for r in (rows if every else miss): print(f"{r[0]}  {r[1]:7.3f}  {'covered' if r[5] is None else f'{r[1]+r[5]:7.3f}'}  {'   -  ' if r[5] is None else f'{1000*r[5]:+4.0f}ms'} {1000*r[4]:+4.0f}ms  {r[2]} [{r[3]}]")
    return rows
if __name__=='__main__': check([a for a in A if not a.startswith('-')] or None,'--all' in A)
