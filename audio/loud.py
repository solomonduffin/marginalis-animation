"""The loudest moments of the whole mix (0.4 s windows, K-weighted), to see that the tear in s09 is the loudest one.   python audio/loud.py [n]   reads out/audio/mix.wav"""
import json,sys,os,numpy as np,soundfile as sf; from scipy.signal import lfilter
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); y,SR=sf.read('out/audio/mix.wav'); F=json.load(open('edit/film.json',encoding='utf-8')); st={}; t=0; assert SR==48000
for s,l,_ in F['scenes']:
    if s not in F['skip']: a,b=F['trim'].get(s,[0,l]); st[s]=t; t+=b-a
z=lfilter([1.53512485958697,-2.69169618940638,1.19839281085285],[1,-1.69065929318241,.73248077421585],y,axis=0); z=lfilter([1,-2,1],[1,-1.99004745483398,.99007225036621],z,axis=0)
p=(z**2).sum(1); c=np.concatenate([[0],np.cumsum(p)]); w=int(.4*SR); i=np.arange(0,len(p)-w,int(.1*SR)); L=-.691+10*np.log10((c[i+w]-c[i])/w+1e-12); used=[]
for j in np.argsort(-L):
    a=i[j]/SR
    if all(abs(a-u)>1.5 for u in used): used.append(a); s=max((q for q in st if st[q]<=a+.2),key=lambda q:st[q]); print(f'{s} at {a-st[s]:.1f} s (film {int(a//60)}:{a%60:04.1f})  {L[j]:.1f} LUFS')
    if len(used)>=(int(sys.argv[1]) if sys.argv[1:] else 10): break
