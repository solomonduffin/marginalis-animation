"""Step 4: work out, from the pictures, how far each arm must turn to be up, pointing or at the side; stored in rig.json as up / point / side. python scenes/t_villagers/poses.py"""
import json,math,os,glob; import numpy as np; from PIL import Image
wrap=lambda a:(a+180)%360-180; an=lambda v:math.degrees(math.atan2(v[1],v[0]))
for d in sorted(glob.glob('assets/cut/cast/vil_*')+glob.glob('assets/cut/cast/wrk_*')+glob.glob('assets/cut/cast/trm_*')+glob.glob('assets/cut/cast/sol_*')+glob.glob('assets/cut/cast/crown_bearer*')+glob.glob('assets/cut/cast/kneel_*')):
    r=json.load(open(d+'/rig.json')); P=r['parts']; arms={}
    def tip(n):
        a=np.asarray(Image.open(f"{d}/{P[n]['img']}"))[...,3]; ys,xs=np.where(a>128); v=np.stack([xs,ys],1)-np.array(P[n]['pivot']); q=np.hypot(*v.T); return v[q>=np.percentile(q,97)].mean(0)
    out={}; T=dict(up=((-62,-92),(-48,-74)),side=((86,80),(97,90)),point=((8,-14),(2,-16)))
    for pose,(near,far) in T.items():
        o={}
        for L in 'LR':
            a,f='arm'+L,'fore'+L
            if a not in P: continue
            tg=near if P[a]['z']>2 else far
            if f in P: v=np.array(P[f]['at'])-P[a]['pivot']; r1=wrap(tg[0]-an(v)); o[a]=round(r1,1); o[f]=round(wrap(tg[1]-an(tip(f))-r1),1)
            else: o[a]=round(wrap((tg[0]+tg[1]*2)/3-an(tip(a))),1)
        if pose=='point' and len({k for k in o if k[:3]=='arm'})>1:   # only one arm points: the far one if it is free, else the near one
            far_=[k[-1] for k in o if k[:3]=='arm' and P[k]['z']<=2]; keep=(far_ or ['R'])[0]; o={k:v for k,v in o.items() if k[-1]==keep}
        out[pose]=o
    if os.path.basename(d).startswith('trm'): out['up']={k:v*.12 for k,v in out['up'].items()}
    if 'spear' in P:
        s=P['spear']['parent'][-1]
        for q in out.values(): q.pop('arm'+s,None); q.pop('fore'+s,None)
    b=os.path.basename(d); far={k for k in list(P) if k[:3]=='arm' and P[k]['z']<=2}
    out['side']={k:v for k,v in out['side'].items() if 'fore'+k[-1] in P and k not in far and 'arm'+k[-1] not in far}
    if b in('vil_orange','vil_astronomer'): out['up']={'armR':out['up']['armR']}; out['side']={}
    if b=='wrk_mason': out.update(up={'torso':-9,'head':-12},point={'torso':6},side={})
    if b.startswith('trm'): out.update(side={},point={'torso':-6,'head':-4})
    if b.startswith('sol'): out['point']={'torso':-3}
    r.update(out); json.dump(r,open(d+'/rig.json','w'),indent=1); print(os.path.basename(d),out)
