import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); import numpy as np,cv2; from PIL import Image; import tint as t; from tseeds import SEEDS
cv2.setNumThreads(4); O='assets/cut/hell3/tint/'; os.makedirs(O,exist_ok=True)
t.PIG={k:tuple(np.array(v)*.86+np.mean(v)*.0+np.array((150,128,100))*.14) for k,v in t.PIG.items()}; t.PIG['red']=(168,64,44); t.PIG['green']=(88,112,96)
def do(n):
    a=np.asarray(Image.open(f'assets/cut/hell3/{n}.png').convert('RGBA')); r=t.tint(a,seeds=SEEDS[n],seed=4,melt=.55); c=r[...,:3].astype(np.float32); g=c.mean(2,keepdims=True); c=g+(c-g)*.8; r[...,:3]=np.clip(c*np.array((1.02,.98,.9)),0,255); return Image.fromarray(r)
W=sys.argv[1:] or list(SEEDS); L=[]
for n in W: im=do(n); im.save(O+n+'.png'); L.append((n,im))
c=300; s=Image.new('RGB',(c*6,c*((len(L)+5)//6)),(30,20,18))
for i,(n,im) in enumerate(L): q=im.copy(); q.thumbnail((c-8,c-8),Image.LANCZOS); s.paste(q,(i%6*c+4,i//6*c+4),q)
s.save(H+'/tint2.jpg',quality=90)
MAP=dict(ember=dict(flesh='rust',pale='ochre',olive='umber',green='umber',blue='plum',bone='ochre',grey='umber',ochre='ochre'),cold=dict(flesh='bone',pale='bone',red='plum',rust='grey',ochre='grey',olive='green',umber='coal'))
if len(sys.argv)==1:
    N=['beak_official','fish_walker','moth_miser','egg_giant','fish_bat','bowl_beggar','giantess_barrel','snail']; c=230; s=Image.new('RGB',(c*8,c*4),(24,17,18))
    for i,n in enumerate(N):
        R=[Image.open(f'assets/cut/hell3/{n}.png').convert('RGBA'),do(n)]; k=SEEDS[n]
        for m in ('ember','cold'): SEEDS[n]=[(x,y,MAP[m].get(p,p)) for x,y,p in k]; R.append(do(n))
        SEEDS[n]=k
        for j,im in enumerate(R): im=im.copy(); im.thumbnail((c-12,c-12),Image.LANCZOS); s.paste(im,(i*c+(c-im.width)//2,j*c+(c-im.height)//2),im)
    s.save('research/pass3/img/hell_tint.jpg',quality=88)
