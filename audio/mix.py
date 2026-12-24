"""The whole soundtrack, tied to the edit: cue times are inside a scene, so sound follows any change in edit/film.json.
  python audio/mix.py             -> out/audio/mix.wav (48 kHz, 24 bit) + stems + out/audio/report.txt with measured levels
  python audio/mix.py --check     also says which cues are buried under others, and in which band they would need room
  python audio/mix.py --credits   -> rewrites the credit list in docs/SOUND.md from the cues as they are now
  python audio/mix.py --only s09  -> out/audio/s09.wav: one scene alone with 2 s before and after, same gain as the last full mix
  python audio/mix.py --patch s09 -> renders only that scene and sets it into out/audio/mix.wav (about 8 s). Run the full mix once before the final film.
To move cues: python audio/retime.py s09 12.0=12.25 14.5=14.75   To check them: python audio/sync.py s09
Cues live in audio/cues/sNN.json (or audio/cues/film.json with film time): a list of
 {"t":3.2,"s":"bell_small","in":0,"len":1.5,"g":-6,"pan":0,"a":0.01,"r":0.3,"rate":1,"rev":0.2,"hp":0,"lp":0,"bus":"fx","note":"..."}
 t      when it sounds, in seconds from the scene's own start. May be negative, or run past the end: sound bridges cuts, picture does not.
 s      a name in audio/raw, or "syn:circle" with "k":{...} for audio/synth.py. Both are levelled the same way: loudest passages at -20 LUFS, knocks at most -3 dBFS. g is dB from there.
 in,len seconds in the file; len is how long it sounds. "hit":7.11 = this second of the file is what lands on t (the file still starts at "in").
 rate   tape speed: 0.5 is half speed and an octave down. "back":true plays it backwards.
 a,r    fade in and out (never 0: nothing clicks). "env":[[t,dB],...] a volume curve inside the cue.
 pan    -1..1, or a curve [[t,p],...]. hp, lp: a filter in Hz, or a curve [[t,Hz],...].
 rev    how much goes to a space, "sp": room | hall | stone | air | page | cosmos (default hall).
 bus    music | amb | fx | solo. rep,every: repeats. duck: true (5.5 dB) or a number of dB: music steps back under this cue, ambience half as much.
 off    true = left out, kept for later.
 key    the name of a hit in the picture. audio/sync.py measures it in the finished mix. "at" = its time in the picture, if that is not t.
Singers (vox_*) and crowds lose their words on the way in (dsp.nowords): the film has none, in any language.
Two cues make no sound, they protect silence:
 {"s":"mute","t":12,"len":1,"a":0.03,"r":0.05,"of":["music","amb","fx"]}   everything stops, echoes too (bus "solo" does not). What rang before does not come back.
 {"s":"hold","t":10,"len":5,"max":-45}   nothing may be louder than max here; the report complains if something is."""
import json,os,sys,glob,argparse,time,hashlib,concurrent.futures as cf,numpy as np,soundfile as sf
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); sys.path[:0]=['audio','edit']; import synth; from dsp import *; from film import scenes,total
os.makedirs('out/audio/stems',exist_ok=True); BUS=('music','amb','fx','solo'); PRE=4; POST=12
def slate(c):
    """does this excerpt touch seconds where the log hears a voice announcing the take?"""
    if c['s'].startswith('syn:') or c.get('voice'): return None
    import re; n=re.search(r'VOICE or slate at seconds ([\d,\- ]+)',LIC.get(c['s'],{}).get('notes') or ''); a=c.get('in',0); b=a+(c.get('len') or 4)*c.get('rate',1.)
    for q in (n[1].split(',') if n else []):
        q=q.strip().split('-')
        if len(q)==2 and q[0] and q[1] and a<float(q[1])+.0 and b>float(q[0]): return f"{c['s']} {a:g}-{b:.1f} s touches a spoken slate at {q[0]}-{q[1]}"
CODE=hashlib.md5(open('audio/synth.py','rb').read()).hexdigest()[:8]+hashlib.md5(open('audio/dsp.py','rb').read()).hexdigest()[:8]
SRC=('s','in','len','rate','k','a','r','hp','lp','env','pan','back')
def curve(q,n): q=np.array(q,float); return np.interp(np.arange(n)/SR,q[:,0],q[:,1])
def render(c):
    l=c.get('len'); syn=c['s'].startswith('syn:'); key=hashlib.md5((json.dumps({k:c[k] for k in SRC if k in c},sort_keys=True)+(CODE if syn else CODE[8:]+str(os.path.getmtime(path(c['s']))))).encode()).hexdigest(); p=f'{CA}/c_{key}.npy'
    if os.path.exists(p): return np.load(p)
    if syn:
        x=synth.make(c['s'][4:],**c.get('k',{})); q=c.get('rate',1.)
        if q!=1: i=np.arange(0,len(x)-1,q); x=np.stack([np.interp(i,np.arange(len(x)),x[:,k]) for k in(0,1)],1)
        i=int(c.get('in',0)*SR); x=x[i:i+int(l*SR) if l else None]
    else: x=level(nowords(c['s'],decode(c['s'],c.get('in',0),l or 4,c.get('rate',1.))))
    if c.get('back'): x=x[::-1]
    for k in('hp','lp'):
        v=c.get(k)
        if v: x=moving(x,**{k:v}) if isinstance(v,list) else filt(x,**{'lo' if k=='hp' else 'hi':v})
    x=synth.fade(x,c.get('a',.0005 if syn else .008),c.get('r',.03 if syn else .12))
    if c.get('env'): x=x*(10**(curve(c['env'],len(x))/20))[:,None]
    p_=c.get('pan',0.); a=(curve(p_,len(x)) if isinstance(p_,list) else np.float64(p_))+1; w=np.stack(np.broadcast_arrays(np.cos(a*np.pi/4),np.sin(a*np.pi/4)),-1)*1.414
    if np.any(np.abs(a-1)>.02): m=x.mean(1,keepdims=True); d=np.minimum(np.abs(a-1),1)[...,None]; x=x*(1-d*.75)+m*d*.75   # a wide recording must narrow before it can be placed
    x=(x*w).astype(np.float32); keep(p,x); return x
FR=2400; EDGE=40*2**(np.arange(19)*.5)
def bands(x):
    """energy in 18 half-octave bands for every 50 ms: what the ear would sort it into"""
    n=len(x)//FR+1; m=np.zeros((n*FR,2),np.float32); m[:len(x)]=x; P=np.zeros((n,18),np.float32); f=np.fft.rfftfreq(FR,1/SR); k=np.searchsorted(EDGE,f)-1; g=(k>=0)&(k<18)
    for c in(0,1): S=np.abs(np.fft.rfft(m[:,c].reshape(n,FR)*np.hanning(FR),axis=1))**2; np.add.at(P.T,k[g],S[:,g].T.astype(np.float32))
    return P
def aac_peak(y):
    """true peak after the same AAC encoding edit/film.py uses"""
    import subprocess as sp; p=f'out/audio/_aac_{os.getpid()}'; sf.write(p+'.wav',y,SR,subtype='PCM_24'); sp.run(['ffmpeg','-y','-loglevel','error','-i',p+'.wav','-c:a','aac','-b:a','256k',p+'.m4a'],check=True)
    z=np.frombuffer(sp.run(['ffmpeg','-loglevel','error','-i',p+'.m4a','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2); [os.remove(p+q) for q in('.wav','.m4a')]; return truepeak(z)
def main(only=None,check=False,patch=False):
    t0=time.time(); S=scenes(); T=total(S); pre=PRE*SR; N=int((T+PRE+POST)*SR); J=[]; mutes=[]; holds=[]
    def read(p,s0,sid):
        for c in json.load(open(p,encoding='utf-8')):
            if c.get('off') or 's' not in c: continue
            if c['s']=='mute': mutes.append((s0+c['t'],c,sid))
            elif c['s']=='hold': holds.append((s0+c['t'],c,sid))
            else: J.append((s0,c,sid))
    for s in S:
        p=f"audio/cues/{s['id']}.json"
        if os.path.exists(p): read(p,s['start']-s['a'],s['id'])
    if os.path.exists('audio/cues/film.json'): read('audio/cues/film.json',0,'film')
    wrong=[f"{sid} {c['t']:.2f} {c['s']}: {w}" for _,c,sid in J for w in ([f"no echo space called {c['sp']}"] if c.get('sp') and c['sp'] not in SPACES else [])+([f"no such sound"] if (not hasattr(synth,c['s'][4:]) if c['s'].startswith('syn:') else c['s'] not in LIC) else [])]
    if wrong: sys.exit('Nothing was mixed. Mend these cues first:\n  '+'\n  '.join(wrong))
    if only: s=[q for q in S if q['id']==only][0]; A,B=s['start']-2,s['start']+s['len']+2; J=[j for j in J if j[0]+j[1]['t']<B+1 and j[0]+j[1]['t']>A-40]
    bus={k:np.zeros((N,2),np.float32) for k in BUS}; send={}; duck=np.zeros(N//480+2,np.float32); bad=[]; E=[]
    def job(j):
        try: return j,render(j[1])
        except Exception as e: return j,e
    with cf.ThreadPoolExecutor(8) as ex:
        for (s0,c,sid),x in ex.map(job,J):
            if isinstance(x,Exception): bad.append(f"{sid} t={c.get('t')} {c['s']}: {x}"); continue
            x=x*10**(c.get('g',0)/20); t=s0+c['t']-(c['hit']-c.get('in',0))/c.get('rate',1.) if 'hit' in c else s0+c['t']; b=c.get('bus','fx'); q=c.get('rev') and send.setdefault((c.get('sp','hall'),b),np.zeros((N,2),np.float32)); P=bands(x) if check else None
            for r in range(c.get('rep',1)):
                i=int(round((t+r*c.get('every',0))*SR))+pre; a=max(0,-i); y=x[a:a+max(0,N-max(i,0))]; i=max(i,0)
                if i>=N or not len(y): continue
                bus[b][i:i+len(y)]+=y
                if q is not None and c.get('rev'): q[i:i+len(y)]+=y*c['rev']
                if c.get('duck'): u=slice(i//480,(i+len(y))//480+1); duck[u]=np.maximum(duck[u],5.5 if c['duck'] is True else c['duck'])
                if check: E.append((i//FR,P,c,sid,t+r*c.get('every',0)-s0,b))
    t1=time.time(); k=np.hanning(61); k/=k.sum(); d=np.interp(np.arange(N)/480,np.arange(len(duck)),np.convolve(duck,k,'same')).astype(np.float32); dk={'music':1.,'amb':.5}
    # silence: every bus and every echo gets a curve; what was sent to a space before a mute stays dead after it
    edges={b:[0]+sorted(int((t+c['len'])*SR)+pre for t,c,_ in mutes if b in c.get('of',('music','amb','fx')))+[N] for b in BUS}; M={b:np.ones(N,np.float32) for b in BUS}
    for t,c,_ in mutes:
        i,j=int(t*SR)+pre,int((t+c['len'])*SR)+pre; a,r=max(48,int(c.get('a',.03)*SR)),max(48,int(c.get('r',.03)*SR)); z=np.ones(N,np.float32); z[i:j]=10**(c.get('g',-90)/20); z[max(0,i-a):i]=np.linspace(1,z[i],a)[-min(a,i):]; z[j:j+r]=np.linspace(z[i],1,r)[:max(0,N-j)]
        for b in c.get('of',('music','amb','fx')): M[b]*=z
    def wet(q):
        (sp_,b),x=q; o=np.zeros((N,2),np.float32); L=len(ir(sp_))
        for i,j in zip(edges[b],edges[b][1:]):
            y=x[i:j]; nz=np.flatnonzero(np.maximum(np.abs(y[:,0]),np.abs(y[:,1]))>1e-7)
            if len(nz): e=min(N,i+nz[-1]+1+L); s=np.zeros((e-i,2),np.float32); s[:min(j,e)-i]=y[:min(j,e)-i]; w=reverb(s,sp_); w[max(0,j-i):]*=(0 if j<N else 1); o[i:e]+=w
        return b,o
    with cf.ThreadPoolExecutor(4) as ex:
        for b,w in ex.map(wet,list(send.items())): bus[b]+=w*.9
    HP=butter(2,28,'highpass',fs=SR,output='sos')
    def shape(b): g=M[b]*10**(-dk[b]*d/20) if b in dk else M[b]; return b,biquads(bus[b]*g[:,None],HP)[pre:pre+int(T*SR)].astype(np.float32)
    with cf.ThreadPoolExecutor(4) as ex: bus.update(dict(ex.map(shape,BUS)))
    x=sum(bus.values()); t2=time.time()
    if only:
        try: G=json.load(open('out/audio/gain.json'))['dB']
        except Exception: G=0.
        C=json.load(open('out/audio/gain.json')).get('ceil',.80) if os.path.exists('out/audio/gain.json') else .80
        i,j=max(0,int(A*SR)),min(int(B*SR),len(x)); y,_=limit(x[i:j]*10**(G/20),C)
        if patch:
            import shutil; tmp='out/audio/_mix_patch.wav'; shutil.copyfile('out/audio/mix.wav',tmp); ok=True
            with sf.SoundFile(tmp,'r+') as F: ok=len(F)==len(x)
            if not ok: os.remove(tmp); sys.exit('the film has changed length: run the full mix')
            with sf.SoundFile(tmp,'r+') as F:
                F.seek(i); old=F.read(j-i,dtype='float32'); c=int(.25*SR); e=int(1.2*SR); w=np.ones(j-i,np.float32)
                if i: w[:e-c]=0; w[e-c:e]=np.linspace(0,1,c)
                if j<len(x): w[len(w)-e+c:]=0; w[len(w)-e:len(w)-e+c]=np.linspace(1,0,c)
                F.seek(i); F.write(old*(1-w[:,None])+y*w[:,None])
            swap(tmp)
            print(f'{only} set into out/audio/mix.wav, {lufs(y):.1f} LUFS, true peak {truepeak(y):.2f}, failed {len(bad)}, {time.time()-t0:.1f} s',*bad,sep='\n  '); return
        sf.write(f'out/audio/{only}.wav',y,SR,subtype='PCM_24'); print(f'out/audio/{only}.wav (starts at {max(0,A):.2f} s of the film)',f'{lufs(y):.1f} LUFS, failed {len(bad)}',*bad,sep='\n  '); return
    G=-16.-lufs(x)
    for _ in range(3): y,red=limit(x*10**(G/20)); e=-16.-lufs(y); G+=e;
    # the ceiling is judged on the AAC file, because that is what people hear: encoding lets peaks grow
    try: C=min(.84,json.load(open('out/audio/gain.json')).get('ceil',.80)*1.02)
    except Exception: C=.80
    for _ in range(4):
        for _ in range(2): y,red=limit(x*10**(G/20),C); G+=-16.-lufs(y)
        y,red=limit(x*10**(G/20),C); tp=truepeak(y); ap=aac_peak(y)
        if max(tp,ap)<=-1.52: break
        C*=10**((-1.65-max(tp,ap))/20)
    y=y.astype(np.float32); y[-7200:]*=np.linspace(1,0,7200,dtype=np.float32)[:,None]; sf.write('out/audio/_mix.wav',y,SR,subtype='PCM_24'); swap('out/audio/_mix.wav'); json.dump(dict(dB=float(G),ceil=float(C)),open('out/audio/gain.json','w')); g=10**(G/20)
    with cf.ThreadPoolExecutor(4) as ex: list(ex.map(lambda b:sf.write(f'out/audio/stems/{b}.flac',np.clip(bus[b]*g,-1,1),SR,subtype='PCM_24'),BUS))
    m=moment(y); act=lambda z:(lambda q:-99. if not len(q) else 10*np.log10(np.mean(10**(q/10))))((lambda q:q[q>-50])(moment(z)))
    L=[f"length {len(y)/SR:.3f} s (film {T:.3f})",f"loudness {lufs(y):.1f} LUFS, true peak {tp:.2f} dBTP (as AAC 256k: {ap:.2f}), loudest moment {m.max():.1f}, limiter at most {red.max():.1f} dB, gain {G:+.1f} dB",f"cues {len(J)}, failed {len(bad)}"]+['  FAILED '+q for q in bad]+[f'  SLATE? {i} t={c["t"]}: {slate(c)}' for _,c,i in J if slate(c)]
    w=[(float(red[i:i+10].max()),i/10) for i in range(0,len(red)-9,10)]; L.append('limiter above 3 dB: '+(' '.join(f"{[s for s in S if s['start']<=t+.5][-1]['id']}+{t-[s for s in S if s['start']<=t+.5][-1]['start']:.0f}({v:.0f})" for v,t in w if v>3) or 'nowhere'))
    L.append('while sounding: '+', '.join(f'{b} {act(bus[b]*g):.1f}' for b in BUS if np.abs(bus[b]).max()>0)+' LUFS'); L.append('scene   total  music    amb     fx'); q=lambda z:(lambda v:'     .' if v<-60 else f'{v:6.1f}')(lufs(z))
    for s in S: u=slice(int(s['start']*SR),int((s['start']+s['len'])*SR)); L.append(f"{s['id']}    {q(y[u])} {q(bus['music'][u]*g)} {q(bus['amb'][u]*g)} {q((bus['fx'][u]+bus['solo'][u])*g)}")
    for t,c,sid in holds: z=y[int((t+.05)*SR):int((t+c['len'])*SR)]; v=20*np.log10(np.sqrt((z**2).mean())+1e-9); p=20*np.log10(np.abs(z).max()+1e-9); mx=c.get('max',-45); L.append(f"silence {sid} {c['t']:g}+{c['len']:g} s: {v:.0f} dB rms, peak {p:.0f} {'ok' if v<=mx else f'TOO LOUD, wanted {mx}'}")
    hole=[]; quiet=[(t,t+c['len']) for t,c,_ in holds]
    for s in S:
        z=y[int(s['start']*SR):int((s['start']+s['len'])*SR)]; w=[20*np.log10(np.sqrt((z[i:i+SR]**2).mean())+1e-9) for i in range(0,len(z)-SR//2,SR)]; L.append(f"{s['id']} rms per second: "+' '.join(f'{v:.0f}' for v in w)); hole+=[f"{s['id']}+{i}" for i,v in enumerate(w) if v<-52 and not any(a-1<s['start']+i<b for a,b in quiet)]
    L.append('unplanned holes: '+(' '.join(hole) or 'none')); L+=jumps(y,m,S,J)
    if check: L+=buried(E,N)
    if os.path.exists('docs/SOUND.md') and not bad:
        d=open('docs/SOUND.md',encoding='utf-8').read(); a_,b_='<!-- measured start -->','<!-- measured end -->'
        if a_ in d: t_='\n'.join(['Written by the last full mix; the long version is out/audio/report.txt.','','| | |','|---|---|',f'| Loudness of the whole film | {lufs(y):.1f} LUFS |',f'| True peak | {tp:.2f} dBTP, and {ap:.2f} dBTP after AAC encoding |',*[f'| {n}, while sounding | {act(bus[b]*g):.1f} LUFS |' for n,b in(('Music','music'),('Effects','fx'),('Beds','amb'))],f'| Cues | {len(J)}, none failed |',f"| Unplanned holes | {', '.join(hole) or 'none'} |"]); open('docs/SOUND.md','w',encoding='utf-8',newline='\n').write(d[:d.index(a_)+len(a_)]+'\n'+t_+'\n'+d[d.index(b_):])
    L.append(f'time: cues {t1-t0:.1f} s, spaces {t2-t1:.1f} s, all {time.time()-t0:.1f} s'); open('out/audio/report.txt','w',encoding='utf-8').write('\n'.join(L)); print('\n'.join(L))
def swap(tmp,p='out/audio/mix.wav'):
    """the finished file takes the place of the old one in one step: nobody ever reads half a mix. Waits up to two minutes while a player or the film build holds the old one"""
    for k in range(120):
        try: os.replace(tmp,p); return
        except PermissionError: time.sleep(1)
    sys.exit(f'{p} is in use; the new mix is {tmp}')
def jumps(y,m,S,J):
    """short-term loudness (3 s): where does it move by more than 9 LU within a second, and is there a hit of the picture or a planned silence? And how loud is it on both sides of every cut?"""
    e=10**(np.asarray(m)/10); w=lambda a,b:(lambda q:-70. if not len(q) else max(-70.,10*np.log10(q.mean()+1e-9)))(e[max(0,int(round(a*10))):max(0,int(round(b*10)))]); T=len(y)/SR; st=np.array([w(t-3,t) for t in np.arange(0,T,.1)]); d=st[10:]-st[:-10]; K=[(s0+c.get('at',c['t']),sid,c['key']) for s0,c,sid in J if c.get('key')]; o=[]; i=0
    while i<len(d):
        if abs(d[i])>9 and st[i:i+11].max()>-45:
            n=i+int(np.argmax(np.abs(d[i:i+20]))); t=n/10; near=sorted((abs(k-(t+.5)),sid,key,k) for k,sid,key in K if t-1.2<k<t+1.3); s=[q for q in S if q['start']<=t+.6][-1]; old=sorted((abs(k-(t-2.5)),sid,key,k) for k,sid,key in K if d[n]<0 and abs(k-(t-2.5))<.6); o.append(f"  {s['id']}+{t+.5-s['start']:.1f}: {d[n]:+.1f} LU, "+(f'hit: {near[0][2]}' if near else f'the hit of three seconds ago leaves the measuring window: {old[0][2]}' if old else 'NO HIT THERE')); i=n+15
        else: i+=1
    return [f'short-term loudness moves more than 9 LU in a second ({len(o)}):']+o+['cuts, loudness 1 s before and after: '+' '.join(f"{s['id']} {w(s['start']-1,s['start']):.0f}/{w(s['start']+.1,s['start']+1.1):.0f}" for s in S[1:])]
def buried(E,N):
    tot=np.zeros((N//FR+3,18));
    for i,P,c,sid,t,b in E: n=min(len(P),len(tot)-i); tot[i:i+n]+=P[:n]*10**(0/10)
    o=[]
    for i,P,c,sid,t,b in E:
        if b=='amb': continue
        n=min(len(P),len(tot)-i); p=P[:n]; w=p.sum(1); top=np.argsort(w)[::-1][:max(1,int(.3*(w>w.max()*.03).sum()))]; q=10*np.log10((p[top]+1e-9)/(tot[i:i+n][top]-p[top]+1e-9)); share=p[top]/p[top].sum(1,keepdims=True); q=np.where(share>.04,q,-99).max(1); v=float(np.median(q))
        if v<2: o.append((v,f"  {sid} {t:6.2f} {c['s']:32s} best band {v:+.0f} dB against the rest ({EDGE[int(np.argmax(p[top].sum(0)))]:.0f} Hz) {c.get('note','')[:60]}"))
    return [f'buried cues ({len(o)}):']+[q for _,q in sorted(o)]
def credits():
    """rewrites the credit list in docs/SOUND.md from the cues as they are now"""
    used={}
    for s in scenes():
        for c in json.load(open(f"audio/cues/{s['id']}.json",encoding='utf-8')):
            if c.get('s','mute') in('mute','hold') or c.get('off'): continue
            n=c['s']; k=c.get('k',{}); q=[n] if not n.startswith('syn:') else {'freeze':[k.get('src','vox_dufay_ave_regina')],'hum':['vox_dufay_ave_regina'],'cluster':['vox_dufay_ave_regina'],'grid':['mus_branle_chandelier_chevaux'],'march':['sfx_marching_slow'],'rip':['sfx_paper_rips'],'gongrev':['perc_gong_crescendo'],'crease':['sfx_paper_rattling','sfx_paper_heavy_crumple','sfx_sheet_movement'],'folds':['sfx_paper_rattling','sfx_paper_heavy_crumple','sfx_sheet_movement'],'ghost':[k.get('src','sfx_skylark_malton')]}.get(n[4:],[])
            for x in q: used.setdefault(x,set()).add(s['id'][1:])
    need=[n for n in used if LIC[n]['license'].upper().startswith('CC BY') ]; free=[n for n in used if n not in need]; row=lambda n:f"| {LIC[n]['title'].split(':')[0][:90].replace('|','/')} | {LIC[n]['creator'].replace('|','/')} | {LIC[n]['license']} | [{LIC[n]['holder']}]({LIC[n]['page']}) | `{n}` | {', '.join(sorted(used[n]))} |"
    T=['| Recording | By | Licence | Source | File | Scenes |','|---|---|---|---|---|---|']; who={}
    for n in sorted(free): who.setdefault((LIC[n]['creator'],LIC[n]['license']),[]).append(n)
    out='\n'.join([f'**Must be credited ({len(need)}).**','',*T,*[row(n) for n in sorted(need)],'',f'**No credit required, thanked anyway ({len(free)} recordings).** Pages and titles are in research/sources/sound.jsonl.','','| By | Licence | Files |','|---|---|---|',*[f"| {w} | {l} | {', '.join(f'`{n}`' for n in q)} |" for (w,l),q in sorted(who.items(),key=lambda z:-len(z[1]))]])
    p='docs/SOUND.md'; d=open(p,encoding='utf-8').read(); a,b='<!-- credits start -->','<!-- credits end -->'; d=d[:d.index(a)+len(a)]+'\n'+out+'\n'+d[d.index(b):]; open(p,'w',encoding='utf-8',newline='\n').write(d); print(len(need),'to credit,',len(free),'free')
if __name__=='__main__': a=argparse.ArgumentParser(); a.add_argument('--check',action='store_true'); a.add_argument('--only'); a.add_argument('--patch'); a.add_argument('--credits',action='store_true'); o=a.parse_args(); credits() if o.credits else main(o.patch or o.only,o.check,bool(o.patch))
