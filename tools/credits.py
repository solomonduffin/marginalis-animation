"""python tools/credits.py   writes docs/CREDITS.md from the scans and recordings the code really names; fails loudly if anything is not cleared"""
import json,glob,re,os,sys,collections
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); rec={}
for f in sorted(glob.glob('research/sources/*.jsonl')):
    for l in open(f,encoding='utf-8'):
        if l.strip():
            r=json.loads(l); n=r.get('name') or os.path.splitext(os.path.basename(r.get('file') or r.get('path') or ''))[0]; r['_kind']='sound' if 'sound' in os.path.basename(f) else 'picture'; rec[n]=r
code=[f for p in('scenes/**/*.py','scenes/**/*.json','tools/**/*.py','kit/*.py','audio/**/*.py','audio/**/*.json') for f in glob.glob(p,recursive=True) if 'fetch' not in f]; used=collections.defaultdict(set)
for f in code:
    for w in set(re.findall(r'[A-Za-z0-9_\-]{5,}',open(f,encoding='utf-8',errors='ignore').read())):
        if w in rec: used[w].add(re.sub(r'\\','/',f))
bad=[w for w in used if rec[w].get('use')!='film']; out=['# Credits and sources','','The film is shared under CC BY-NC-SA 4.0. Every picture and recording that the film is built from is listed here, taken automatically from the code (`tools/credits.py`).','']
for kind,t in(('picture','Pictures'),('sound','Recordings')):
    G=collections.defaultdict(list)
    for w in used:
        if rec[w]['_kind']==kind: G[rec[w].get('holder') or rec[w].get('creator') or 'Unknown'].append(w)
    out+=[f'## {t}','']
    for h in sorted(G):
        out+=[f'### {h}','']
        for w in sorted(G[h]):
            r=rec[w]; out.append(f"- {r.get('title') or w}"+(f", {r['creator']}" if r.get('creator') and r['creator']!=h else '')+(f", {r['date']}" if r.get('date') else '')+f". {r.get('license')}. "+(f"<{r.get('page') or r.get('url')}>" if r.get('page') or r.get('url') else ''))
        out.append('')
open('docs/CREDITS.md','w',encoding='utf-8').write('\n'.join(out)); print(len(used),'sources credited;',collections.Counter(rec[w].get('license') for w in used).most_common()); 
if bad: print('NOT CLEARED:',[(w,rec[w].get('license'),sorted(used[w])[:2]) for w in bad]); sys.exit(1)
