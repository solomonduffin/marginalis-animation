"""Version 2 (24 December): what the people do together. *_k bowed to the statue, *_j half-way down; *_w turned away and afraid, no hands raised, *_v the first pose of it.
   .venv/Scripts/python.exe -m kit.gpuq cpu "s08 bows" -- .venv/Scripts/python.exe scenes/s08/bake_v2.py [names]   -> assets/cut/s08/bk/*_{j,k,v,w}.png, bk_v2.json"""
import sys,os,json; sys.path[:0]=['.','scenes/s08','scenes/t_villagers']
import bake_folk as F
from kit.puppet import Puppet
from concurrent.futures import ThreadPoolExecutor
#        torso, head, left arm, left forearm, right arm, right forearm (added to how the figure stands)
BOW={'':(50,16,-34,0,-30,0),'vil_pilgrim':(40,10,-30,-6,0,0),'vil_orange':(46,16,-20,0,-20,0),'vil_rosegown':(46,16,-20,0,-20,0),'vil_redlady':(46,14,-26,0,-20,0),'sol_red':(38,16,-26,0,-30,0),'sol_green':(38,16,-20,0,-30,0),'trm_red':(40,10,-20,0,20,0),'trm_pink':(40,10,-20,0,20,0)}
AWAY={'':(20,24,-14,-10,-12,-8)}
ALL=F.FOLK+F.TR
_glow=F.glow
def glow(name,c,H):
    'they show him their backs: the light lies on the left of the drawing'
    _glow(name,c[:,::-1].copy(),H); f=F.OUT+name+'_r.png'; im=F.Image.open(f).transpose(F.Image.FLIP_LEFT_RIGHT); im.load(); im.save(f,compress_level=1)
F.glow=glow
def one(j):
    n,k,(to,he,al,fl,ar,fr),fc,u=j; P=Puppet(F._D,F.CAST+n); q={**P.rig.get('side',{})}; st=None
    if u is not None: g,st=F.gait(P,u,.8); g.pop('root',None); q.update(g)
    for a,b in dict(torso=to,head=he,armL=al,foreL=fl,armR=ar,foreR=fr).items():
        if a in P.parts: q[a]=((q[a][0]+b,)+tuple(q[a][1:]) if isinstance(q.get(a),tuple) else q.get(a,0)+b)
    if 'spear' in P.parts: a=q.get('arm'+P.parts['spear']['parent'][-1],0); q['spear']=-(a[0] if isinstance(a,tuple) else a)-to+(14 if k in 'jk' else 0)
    F.person(n,f'{n}_{k}',q,st,face=fc,rim=k in 'vw')
def main():
    ns=sys.argv[1].split(',') if len(sys.argv)>1 else ALL; F.CAPS.clear(); F.caps(); p=F.OUT+'bk_v2.json'; F.J.clear(); F.J.update(json.load(open(p)) if os.path.exists(p) else {}); J=[]
    for n in ns:
        b=BOW.get(n,BOW['']); w=AWAY.get(n,AWAY['']); J+=[(n,'j',tuple(v*.45 for v in b),'calm' if n not in F.TR else 'order',None),(n,'k',b,'calm' if n not in F.TR else 'order',None),(n,'v',tuple(v*.5 for v in w),'shock',.1),(n,'w',w,'scared',.62)]
    with ThreadPoolExecutor(4) as ex: list(ex.map(one,J))
    json.dump(F.J,open(p,'w')); print(len(F.J))
if __name__=='__main__': main()
