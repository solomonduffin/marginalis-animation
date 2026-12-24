"""Labelled sheet. 1) python scenes/t_world/sheet.py layout   measures every puppet and writes layout.json (rest outline, no GPU)
2) python render.py t_world --tag b --at 12.5,13.5,25.5   3) python scenes/t_world/sheet.py label -> out/frames/cast_world.jpg"""
import sys,json,os; sys.path.insert(0,'.'); sys.path.insert(0,'scenes/t_world')
import numpy as np
from PIL import Image,ImageDraw,ImageFont
HERE='scenes/t_world/'
ROWS=[[('oni',1),('red_one',.86),('cloak_one',.95),('rake_dog',.95),('mask_lady',.95),('tengu_toy',.95)],[('nurikabe',.9),('lantern',.92),('div',1.),('simurgh',1.15),('persian_wings',.62)],
      [('elephant_blue',1),('elephant_pink',1),('lord_plain',1),('lord_jaguar',1.02),('lord_feather',1),('borgia_earth',.95)],[('nasca_dancer',1),('paracas_flyer',1),('nasca_sun',.8),('ethiopian_green',.8),('ethiopian_halo',.8)]]
TITLE={'oni':'oni','red_one':'red_one','persian_wings':'persian_wings'}
def bbox(n):
    from kit.puppet import Puppet
    class D: tex=staticmethod(lambda *a:None)
    p=Puppet(D,f'assets/cut/cast/{n}'); M=p.solve(0,0,1000,{},jitter=0); q=[]
    for k,d in p.parts.items():
        a=np.asarray(Image.open(f"assets/cut/cast/{n}/{d['img']}").split()[-1]); y,x=np.nonzero(a[::6,::6]>90); q.append((M[k]@np.stack([x*6.,y*6.,np.ones(len(x))]))[:2])
    q=np.concatenate(q,1); return [float(v) for v in (q[0].min(),q[1].min(),q[0].max(),q[1].max())]
if __name__=='__main__' and sys.argv[1]=='layout':
    out=[]
    for r,row in enumerate(ROWS):
        B=[(n,bbox(n),f) for n,f in row]; H=[400*f/(b[3]-b[1])*1000 for n,b,f in B]; W=[(b[2]-b[0])*h/1000 for (n,b,f),h in zip(B,H)]
        k=min(1,(1920-60-26*len(row))/sum(W)); H=[h*k for h in H]; W=[w*k for w in W]; g=(1920-sum(W))/(len(row)+1); x=g
        for (n,b,f),h,w in zip(B,H,W):
            base=455 if r%2==0 else 985; out.append(dict(n=n,page=r//2,x=x-b[0]*h/1000,y=base-b[3]*h/1000,h=h,cx=x+w/2,ly=base+22)); x+=w+g
        print([o['n'] for o in out if 1][-len(row):],'fill',round(k,2))
    json.dump(out,open(HERE+'layout.json','w'),indent=0)
elif __name__=='__main__':
    L=json.load(open(HERE+'layout.json')); f=ImageFont.truetype('C:/Windows/Fonts/georgia.ttf',25); pg=[]
    for i,t in enumerate(('12.50','13.50')):
        im=Image.open(f'out/frames/t_world_b_{t}.png').convert('RGB'); d=ImageDraw.Draw(im)
        for o in L:
            if o['page']==i: d.text((o['cx'],o['ly']),o['n'],font=f,fill=(70,46,34),anchor='mm')
        pg.append(im)
    fr=Image.open('out/frames/t_world_b_25.50.png').convert('RGB').crop((0,330,1920,800)); d=ImageDraw.Draw(fr); d.text((960,440),'screenfold (five panels, opens one by one)',font=f,fill=(70,46,34),anchor='mm'); pg.append(fr)
    s=Image.new('RGB',(1920,sum(p.size[1] for p in pg))); y=0
    for p in pg: s.paste(p,(0,y)); y+=p.size[1]
    s.save('out/frames/cast_world.jpg',quality=92); print('out/frames/cast_world.jpg',s.size)
