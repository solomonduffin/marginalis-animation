"""python tools/lengths.py          reads the real length of every finished scene and writes it into edit/film.json (says what changed)
python tools/lengths.py --check   only says what differs"""
import json,os,subprocess as sp,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); P='edit/film.json'; F=json.load(open(P,encoding='utf-8')); n=0
for q in F['scenes']:
    v=f'out/scenes/{q[0]}.mp4'
    if not os.path.exists(v): print(q[0],'not rendered yet, keeps',q[1]); continue
    k=int(sp.run(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',v],capture_output=True,text=True).stdout.strip().strip(',')); d=round(k/F['fps'],4); d=int(d) if d==int(d) else d
    if abs(d-q[1])>1e-3: print(q[0],q[1],'->',d); q[1]=d; n+=1
T=sum(q[1] for q in F['scenes'] if q[0] not in F['skip'])+F.get('tail',0); print(f'{n} changed, film {int(T//60)}:{T%60:04.1f}')
if '--check' not in sys.argv:
    s='{"fps":%d,"scenes":[\n'%F['fps']+',\n'.join(json.dumps(q,ensure_ascii=False) for q in F['scenes'])+'],\n"tail":%s,"skip":%s,"trim":%s}\n'%tuple(json.dumps(F[k]) for k in('tail','skip','trim')); open(P,'w',encoding='utf-8',newline='\n').write(s)
