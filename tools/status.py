"""python tools/status.py   one look at everything: clock, machine, GPU queue, scenes, cast, disk"""
import os,sys,time,json,subprocess,glob
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sh=lambda c: subprocess.run(c,capture_output=True,text=True).stdout.strip()
now=time.time(); start=time.mktime((2026,12,23,18,40,56,0,0,-1)); print(time.strftime('%H:%M:%S'),f'  hour {(now-start)/3600:.2f} of 10   left {(36000-(now-start))/3600:.2f} h')
p=sh(['powershell','-NoProfile','-Command',"$o=Get-CimInstance Win32_OperatingSystem; $c=(Get-Counter '\\Processor(_Total)\\% Processor Time' -SampleInterval 1 -MaxSamples 3).CounterSamples.CookedValue; 'RAM free {0:N1} GB   CPU {1:N0} %   disk free {2:N0} GB' -f ($o.FreePhysicalMemory/1MB),(($c|Measure-Object -Average).Average),((Get-PSDrive C).Free/1GB)"]); print(p); print('GPU',sh(['nvidia-smi','--query-gpu=memory.used,utilization.gpu,temperature.gpu','--format=csv,noheader']))
try:
    J=[json.loads(l) for l in open('logs/gpu_jobs.jsonl',encoding='utf-8')][-200:]; h=time.strftime('%H:%M:%S',time.localtime(now-900)); R=[j for j in J if j['at']>=h]; print(f"GPU queue, last 15 min: {len(R)} jobs, busy {sum(j['run'] for j in R)/9:.0f} %, longest wait {max([j['wait'] for j in R] or [0]):.0f} s")
except Exception as e: print('queue?',e)
film=json.load(open('edit/film.json')); S=film['scenes'] if isinstance(film,dict) else film
row=[]
for s in S:
    i=s['id'] if isinstance(s,dict) else (s[0] if isinstance(s,(list,tuple)) else s); k='-'
    for n,d in(('FINAL','out/scenes'),('prev','out/preview')):
        f=f'{d}/{i}.mp4'
        if os.path.exists(f): k=n+time.strftime(' %H:%M',time.localtime(os.path.getmtime(f))); break
    st=sorted(glob.glob(f'out/frames/{i}_*.png'),key=os.path.getmtime); row.append(f"{i} {k:<11} stills {len(st):>3} {'last '+time.strftime('%H:%M',time.localtime(os.path.getmtime(st[-1]))) if st else '':<11} code {'yes' if os.path.exists(f'scenes/{i}/scene.py') else 'no'}")
print('\n'.join(row)); print('cast',len([d for d in glob.glob('assets/cut/cast/*') if os.path.isdir(d)]),'docs/cast:',' '.join(os.listdir('docs/cast')),' research:',' '.join(sorted(os.path.basename(f) for f in glob.glob('research/*.md'))))
