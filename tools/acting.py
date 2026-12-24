"""Is the acting readable? Runs a scene on its pose clock (no pictures, a few seconds) and measures how long each face and each pose of a figure is held.
  python tools/acting.py s08                      the Fool: timeline of his faces and PASS / FAIL (docs/ACTING.md)
  python tools/acting.py s08 --t0 14 --t1 20      only this part
  python tools/acting.py s07 --who king           another figure: every puppet whose folder name contains this word
A blink (eyes closed for one or two poses, then the same face again) does not count as a change."""
import argparse,importlib.util,json,os,re,statistics as st,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,R); os.chdir(R); sys.dont_write_bytecode=True
a=argparse.ArgumentParser(); a.add_argument('sid'); a.add_argument('--who',default='motley|outline|fool|king|emb_|sit_|sit2_|turn_|hug'); a.add_argument('--t0',type=float,default=0); a.add_argument('--t1',type=float); a.add_argument('--scene'); a.add_argument('--json'); o=a.parse_args()
import moderngl, kit, kit.puppet as kp
from kit.gpuq import gpu_slot,cpu_slot
from kit.engine import Stage
L=[]; T=[0.]; D0=kp.Puppet.draw
def draw(self,x,y,height,t=0,pose=None,face=None,swap=None,**k):
    c=getattr(self.S,'cam',None) or [0,0,0,1,0]
    L.append(dict(T=T[0],d=self.dir.replace('\\','/').lower(),h=float(height)*c[3],face=face,swap={p:str(v) for p,v in (swap or {}).items()},flip=bool(k.get('flip')),pose=dict(pose or {}))); return D0(self,x,y,height,t=t,pose=pose,face=face,swap=swap,**k)
kp.Puppet.draw=draw
def quick(self): self._gl.enable(moderngl.BLEND); self._pool+=self._stack; self._stack=[]
Stage.finish=quick
p=o.scene or f'scenes/{o.sid}/scene.py'
with gpu_slot(f'acting {o.sid} frames'):                      # only the set-up (textures) needs the graphics card
    sp=importlib.util.spec_from_file_location(o.sid,p); m=importlib.util.module_from_spec(sp); sys.path.insert(0,os.path.dirname(os.path.abspath(p))); sp.loader.exec_module(m); S=Stage(ss=1); m.setup(S); t1=o.t1 or m.DUR
nil=lambda *a_,**k_:None
moderngl.VertexArray.render=nil; moderngl.Framebuffer.clear=nil; moderngl.Texture.build_mipmaps=nil; moderngl.Texture.write=nil      # from here nothing is drawn: we only listen which poses and faces are asked for
with cpu_slot(f'acting {o.sid}'):
    for i in range(round(o.t0*8),round(t1*8)): T[0]=i/8+.02; S.begin(T[0]); m.draw(S,T[0]); S.finish()
if o.json: json.dump(L,open(o.json,'w'),default=str)
film={}; t=0.
for s,l,_ in json.load(open('edit/film.json'))['scenes']: film[s]=t; t+=l
ft=film.get(o.sid,0.); clock=lambda x:f"{x:6.2f}"
by={}
for e in L:
    if re.search(o.who,e['d']) and not re.search('marotte|compass',e['d']): by.setdefault(e['T'],[]).append(e)
if not by: sys.exit(f'no figure matching {o.who}; puppets here: '+', '.join(sorted({e["d"].split("assets/cut/")[-1] for e in L})))
seq=[(x,max(by[x],key=lambda e:(bool(e['face'] or e['swap']),e['h']))) for x in sorted(by)]; MAIN=('root','torso','head','armL','armR','foreL','foreR','foreLo','foreRo','legL','legR','shinL','shinR'); F=[]; H=[]; base=None
ang=lambda v: float(v[0] if isinstance(v,(tuple,list)) else v)
for x,e in seq:
    k=(str(e['face'])+''.join(f' {q}:{v}' for q,v in sorted(e['swap'].items()) if q in('eyes','mouth','brows','head'))); shut=e['face'] in('blink','asleep') or e['swap'].get('eyes') in('closed','asleep')
    if F and F[-1][0]==k and x-F[-1][2]<.2: F[-1][2]=x
    else: F.append([k,x,x,shut,e['h']])
    v={q:ang(e['pose'].get(q,0)) for q in MAIN}
    if base is None or x-H[-1][1]>.2 or e['flip']!=fl or max(abs(v[q]-base[q]) for q in MAIN)>8: base=v; fl=e['flip']; H.append([x,x])
    else: H[-1][1]=x
i=1
while i<len(F)-1:                                             # a blink belongs to the face around it
    if F[i][3] and F[i][2]-F[i][1]<.2 and F[i-1][0]==F[i+1][0]: F[i-1][2]=F[i+1][2]; del F[i:i+2]
    else: i+=1
bad=[]
for k,x0,x1,_,h in F:
    d=x1-x0+.125; edge=x0<=seq[0][0]+.01 or x1>=seq[-1][0]-.01; small=h<230; f=d<.74 and not edge and not small; bad.append(f); print(f"{clock(x0)}  film {int((ft+x0)//60)}:{(ft+x0)%60:04.1f}  {d:5.2f} s  {'TOO SHORT ' if f else '(small)   ' if small and d<.74 else '          '}{k}")
on=len(seq)/8; hold=sum(b-c+.125 for c,b in H if b-c+.125>=.6)/on; n=len(F)
print(f"\n{o.sid}: on screen {on:.1f} s, {n} faces ({n/on:.2f} a second, limit 0.70), {sum(bad)} too short, half of the faces last over {st.median([f[2]-f[1]+.125 for f in F]):.2f} s, body at rest {hold*100:.0f} % of the time (aim: 40 or more; walking and falling count as moving)")
print('PASS' if not any(bad) and n/on<=.70 else 'FAIL')
