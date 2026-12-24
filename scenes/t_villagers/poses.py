"""Step 4: work out, from the pictures, how far each arm must turn to be up, pointing or at the side; stored in rig.json as up / point / side. python scenes/t_villagers/poses.py"""
import json,math,os,glob; import numpy as np; from PIL import Image
FWD=dict(vil_overseer=(-30,-62),vil_redhood=(-34,-66),vil_pilgrim=(-34,-58),vil_yellow=(-58,-80),sol_red=(-128,-100),wrk_hod=(-30,-70),vil_pinkrobe=(-20,-40))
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
            if pose=='up' and os.path.basename(d) in FWD and P[a]['z']>2: tg=FWD[os.path.basename(d)]
            if f in P: v=np.array(P[f]['at'])-P[a]['pivot']; r1=wrap(tg[0]-an(v)); o[a]=round(r1,1); o[f]=round(wrap(tg[1]-an(tip(f))-r1),1)
            else: o[a]=round(wrap((tg[0]+tg[1]*2)/3-an(tip(a))),1)
        if pose=='point' and len({k for k in o if k[:3]=='arm'})>1:   # only one arm points: the far one if it is free, else the near one
            far_=[k[-1] for k in o if k[:3]=='arm' and P[k]['z']<=2]; keep=(far_ or ['R'])[0]; o={k:v for k,v in o.items() if k[-1]==keep}
        out[pose]=o
    if os.path.basename(d).startswith('trm'): out['up']={k:v*.12 for k,v in out['up'].items()}
    if 'spear' in P:
        s=P['spear']['parent'][-1]
        for q in out.values(): q.pop('arm'+s,None); q.pop('fore'+s,None)
    b=os.path.basename(d); r['leg0']={}   # how far each painted leg stands forward (+) or back (-), hip to foot, degrees
    for L in 'LR':
        l,q='leg'+L,'shin'+L
        if l in P and q in P:
            a=np.asarray(Image.open(f"{d}/{P[q]['img']}"))[...,3]; ys,xs=np.where(a>128); k=ys>np.percentile(ys,86); f=np.array([np.percentile(xs[k],25),ys[k].mean()])-P[q]['pivot']; g=math.radians(P[q].get('rest',0)); f=np.array([f[0]*math.cos(g)-f[1]*math.sin(g),f[0]*math.sin(g)+f[1]*math.cos(g)])*P[q].get('scale',1); v=np.array(P[q]['at'],float)-P[l]['pivot']+f; r['leg0'][l]=round(math.degrees(math.atan2(v[0],v[1]))-P[l].get('rest',0),1)
    if len(r['leg0'])==2: g=(P['legR']['at'][0]-P['legL']['at'][0])/2*.85; r['hip']={'legL':round(g,1),'legR':round(-g,1)}   # brings both hips together for a walk
    far={k for k in list(P) if k[:3]=='arm' and P[k]['z']<=2}
    out['side']={k:v for k,v in out['side'].items() if 'fore'+k[-1] in P and k not in far and 'arm'+k[-1] not in far}
    if b in('vil_orange','vil_rosegown','vil_astronomer'): out['up']={'armR':out['up']['armR']}; out['side']={}
    if b=='vil_green': r1=out['point']; out['point']={k.replace('R','L'):0 for k in r1}; v=np.array(P['foreL']['at'])-P['armL']['pivot']; g=wrap(6-an(v)); out['point']={'armL':round(g,1),'foreL':round(wrap(-12-an(tip('foreL'))-g),1)}
    if b=='wrk_mason': out.update(up={'torso':-9,'head':-12},point={'torso':6},side={})
    if b in('wrk_hod','vil_pilgrim'): out['side']={}
    if b.startswith('trm'): out.update(side={},point={'torso':-6,'head':-4})
    if b.startswith('sol'): out['point']={'torso':-3}
    if b=='vil_pointer': r['foot']=[299.0,914.0]   # weight between the flat foot and the pointed toe
    r.update(out); json.dump(r,open(d+'/rig.json','w'),indent=1); print(os.path.basename(d),out)
