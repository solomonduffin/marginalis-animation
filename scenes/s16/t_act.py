"""CPU look at the close shot, no GPU:  python scenes/s16/t_act.py out.jpg s1,s2,.."""
import sys,os; sys.path[:0]=['.','scenes/s16']; import numpy as np,json; from PIL import Image,ImageDraw; from kit.puppet import Puppet; import act,tl
from kit.hands import fists
class D:
    def tex(s,*a,**k): return None
S=D(); P=fists(S,Puppet(S,'assets/cut/fool/outline'),'outline'); C='assets/cut/fool/motley/h_compass.png'; W,H=960,540
hand='out/frames3d/s16/hand/%05d.png'
def shot(s):
    o=Image.new('RGBA',(W,H),(9,9,10,255)); bg=Image.open('out/frames3d/s16/hi/%05d.png'%round(tl.pl(s)*24)).convert('RGBA').resize((W,H)); bg=Image.fromarray((np.asarray(bg)*np.array([.6,.6,.6,1])).astype('u1')); o.alpha_composite(bg)
    def put(path,m,k=1.): im=Image.open(path).convert('RGBA'); T=np.array([[.5,0,W/2],[0,.5,H/2],[0,0,1.]]); q=np.linalg.inv(T@m); im=im.transform((W,H),Image.AFFINE,tuple(q[:2].ravel()),Image.BICUBIC); a=np.asarray(im).astype(float); a[...,:3]*=k; o.alpha_composite(Image.fromarray(a.clip(0,255).astype('u1')))
    a=act.state(s,P); M=P.solve(*act.PLACE,a['pose'],False,0,1.,0,5,0); hs=act.has(s); show=('crown',)+a['show']+(() if hs else ('openR',)); hid=set()
    if s>=act.HARR and os.path.exists(hand%0): o.alpha_composite(Image.open(hand%0).convert('RGBA').resize((W,H)))
    if not hs: put(C,act_lay(),1.1)
    for g in show: hid|=set(P.rig.get('hides',{}).get(g,()))
    def draw(names,k=.93):
        for n in sorted(names,key=lambda n:P.parts[n].get('z',0)):
            q=P.parts[n]
            if n in hid or(q.get('grp') and q['grp'] not in show): continue
            f=q.get('faces',{}); put(os.path.join(P.dir,f.get(a['swap'].get(n,a['face']),q['img']) if f else q['img']),M[n],k)
    draw(set(P.parts)-({'handR'} if hs else set()))
    if hs: put(C,M['h_compass'],1.1); draw({'handR'})
    d=ImageDraw.Draw(o); d.text((6,4),f'{s:.3f} {a["face"]}',fill=(255,200,90)); return o.convert('RGB')
def act_lay():
    a=act.state(act.OFF-.01,P); return P.solve(*act.PLACE,a['pose'],False,0,1.,0,5,0)['h_compass']
T=[float(x) for x in sys.argv[2].split(',')]; c=min(3,len(T)); r=(len(T)+c-1)//c; o=Image.new('RGB',(c*W,r*H))
for i,s in enumerate(T): o.paste(shot(s),((i%c)*W,(i//c)*H))
o.save(sys.argv[1],quality=90); print([(b['t'],round(b['err'],1)) for b in act.B if 'err' in b])
