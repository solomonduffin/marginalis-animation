"""Blind pairs for critics.
 python tools/blind.py make sNN --frame out/frames/x.png --bench research/raw/.../y.jpg [--crop x0,y0,x1,y1]   -> out/blind/<code>/A.jpg and B.jpg, order random, same size, no names. Prints ONLY the folder.
 (leave out --bench to use the scene's official benchmark from edit/bench.json)
 python tools/blind.py make sNN --frame new.png --bench old.png --kind versus
 python tools/blind.py reveal <code>       (never run by the critic) -> which letter was which
 python tools/blind.py record <code> A|B "reason"   -> appends the verdict to history/blind_comparisons.jsonl"""
import sys,os,json,random,time,argparse
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); K='logs/blind_keys.json'
def keys(): return json.load(open(K)) if os.path.exists(K) else {}
a=argparse.ArgumentParser(); a.add_argument('cmd'); a.add_argument('x'); a.add_argument('rest',nargs='*'); a.add_argument('--frame'); a.add_argument('--bench'); a.add_argument('--crop'); a.add_argument('--kind',default='benchmark'); o=a.parse_args()
if o.cmd=='make':
    if not o.bench: q=json.load(open('edit/bench.json'))[o.x]; o.bench=f'research/raw/{q[0]}.jpg'; o.crop=o.crop or (','.join(map(str,q[1])) if q[1] else None)
    c=os.urandom(4).hex(); d=f'out/blind/{c}'; os.makedirs(d); f,b=Image.open(o.frame).convert('RGB'),Image.open(o.bench).convert('RGB')
    if o.crop: b=b.crop([int(v) for v in o.crop.split(',')])
    ims=[('frame',f),('bench',b)]; random.SystemRandom().shuffle(ims); k={}
    for L,(n,i) in zip('AB',ims):
        i=i.copy(); s=(1920*1080/(i.size[0]*i.size[1]))**.5
        if s<1: i=i.resize((round(i.size[0]*s),round(i.size[1]*s)),Image.LANCZOS)
        i.save(f'{d}/{L}.jpg',quality=93); k[L]=n
    q=keys(); q[c]=dict(scene=o.x,kind=o.kind,frame=o.frame,bench=o.bench,**k); os.makedirs('logs',exist_ok=True); json.dump(q,open(K,'w')); print(d)
elif o.cmd=='reveal': print(keys()[o.x])
elif o.cmd=='record':
    k=keys()[o.x]; r=dict(at=time.strftime('%H:%M'),code=o.x,scene=k['scene'],kind=k['kind'],picked=k[o.rest[0]],frame=k['frame'],bench=k['bench'],reason=o.rest[1]); open('history/blind_comparisons.jsonl','a',encoding='utf-8').write(json.dumps(r)+'\n'); print('picked:',r['picked'])
