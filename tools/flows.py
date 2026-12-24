"""python tools/flows.py   which agents of which workflow are done or running (reads the journals on disk)"""
import json,glob,os,time
R=glob.glob(os.path.expanduser('~/.claude/projects/C--Users-Solomon-Documents-Projects-marginalis-animation/*/subagents/workflows/wf_*/journal.jsonl'))
for f in sorted(R,key=os.path.getmtime)[-12:]:
    n={}; d=set()
    for l in open(f,encoding='utf-8'):
        try: j=json.loads(l)
        except ValueError: continue
        if j['type']=='started': n[j['agentId']]=j.get('label')
        if j['type']=='result': d.add(j['agentId'])
    run=[v for k,v in n.items() if k not in d]
    if time.time()-os.path.getmtime(f)<7200 or run: print(os.path.basename(os.path.dirname(f)),'| running:',', '.join(map(str,run)) or '-','| done:',', '.join(str(v) for k,v in n.items() if k in d))
