"""Who of the workflow agents is working, who has handed in, and what they said.
  python tools/crew.py                         the last six workflow runs of the newest session: who is at work, last sign of life
  python tools/crew.py wf_xxxxxxxx             one run
  python tools/crew.py wf_xxxxxxxx "build s09" the report of one agent (its label), as soon as it has handed in"""
import json,os,sys,time,glob,re
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); B=os.path.join(os.path.expanduser('~'),'.claude','projects',re.sub(r'[^A-Za-z0-9]','-',R)); a=sys.argv[1:]
W=glob.glob(os.path.join(B,'*','subagents','workflows',a[0] if a else 'wf_*')); W=sorted(W,key=os.path.getmtime)[-6:]
if not W: sys.exit(f'no workflow runs under {B}')
for w in W:
    p=os.path.join(w,'journal.jsonl')
    if not os.path.exists(p): continue
    ev=[json.loads(l) for l in open(p,encoding='utf-8')]; lab={e['agentId']:e.get('label') or '?' for e in ev if e.get('type')=='started'}; res={e['agentId']:e.get('result') for e in ev if e.get('type')=='result'}
    if len(a)>1:
        for i,r in res.items():
            if lab.get(i)==a[1]: print(r if isinstance(r,str) else '\n'.join(f"## {k}: {v if isinstance(v,str) else json.dumps(v,ensure_ascii=False)}" for k,v in (r or {}).items()))
        continue
    f=lambda i:os.path.join(w,f'agent-{i}.jsonl'); now=[f"{l}: last sign {int(time.time()-os.path.getmtime(f(i)))} s ago" if os.path.exists(f(i)) else f'{l}: waiting' for i,l in lab.items() if i not in res]
    print(os.path.basename(w),'| at work:',' ; '.join(now) or 'nobody','| handed in:',len(res))
