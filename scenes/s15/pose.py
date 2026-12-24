"""the Fool on the finished 3D frames without the GPU, to judge poses: python scenes/s15/pose.py out.jpg t,t,.. [cols] [cell] [zoom, 0: whole picture]"""
import sys,os,re,importlib; sys.path.insert(0,'.'); sys.path.insert(0,'scenes/s15')
import numpy as np,skia
from PIL import Image
import act,geo; from ik import F,Puppet
o=sys.argv[1]; T=[float(x) for x in sys.argv[2].split(',')]; C=int(sys.argv[3]) if len(sys.argv)>3 else 4; W=int(sys.argv[4]) if len(sys.argv)>4 else 480; K=float(sys.argv[5]) if len(sys.argv)>5 else 1.7; IM={}
src=open('scenes/s15/scene.py',encoding='utf8').read(); ns=dict(np=np,skia=skia,geo=geo); exec(src[src.index('def before('):src.index('def fool(')],ns)
def img(p,s):
    k=(p,round(s,2))
    if k not in IM: im=Image.open(p).convert('RGBA'); q=max(1,int(.5/s)); im=im.reduce(q) if q>1 else im; IM[k]=(skia.Image.fromarray(np.ascontiguousarray(np.asarray(im)),skia.kRGBA_8888_ColorType,skia.kUnpremul_AlphaType),q)
    return IM[k]
def one(t):
    a=act.fool(t); a['z']=a['depth']; bg=Image.open((lambda n:f'out/frames3d/s15_ink/{n:05d}.jpg' if os.path.exists(f'out/frames3d/s15_ink/{n:05d}.jpg') else f'out/frames3d/s15_d2/{n:05d}.png')(min(int(round(t*24)),431))).convert('RGBA').resize((1920,1080)); S=skia.Surface(1920,1080); c=S.getCanvas(); c.drawImage(skia.Image.fromarray(np.ascontiguousarray(np.asarray(bg)),skia.kRGBA_8888_ColorType),0,0); c.translate(960,540); so=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
    c.saveLayer()
    if 'isl' in a:
        q=img('assets/cut/s15/last_scrap.png',.3); w=a['iw']; c.save(); c.translate(a['x'],a['y']); c.rotate(a['irot']); k=w/q[0].width(); c.scale(k,k); c.drawImage(q[0],-.60*q[0].width(),-.455*q[0].height(),so); c.restore()
    M=F.solve(a['x'],a['y'],a['h'],a['pose'],flip=a.get('flip',False),rot=a['rot'],jitter=.6,seed=3,t=t); hid=set()
    for g in a['show']: hid|=set(F.rig.get('hides',{}).get(g,()))
    for n in sorted(F.parts,key=lambda n:F.parts[n].get('z',0)):
        p=F.parts[n]
        if n in hid or (p.get('grp') and p['grp'] not in a['show']): continue
        f=p.get('faces',{}); im=f.get(a['swap'].get(n,a['face']),p['img']) if f else p['img']; m=M[n]; s=float(np.hypot(m[0,0],m[1,0])); im,q=img(os.path.join(F.dir,im),s); c.save(); c.concat(skia.Matrix([float(v) for v in m.reshape(-1)])); c.scale(q,q); c.drawImage(im,0,0,so); c.restore()
    if a['shot']=='C' and 'isl' not in a:
        fn=ns['before'](None,a,t,geo.camF(t))
        if fn: c.saveLayer(None,skia.Paint(BlendMode=skia.BlendMode.kDstOut)); fn(c); c.restore()
    c.restore(); im=Image.fromarray(S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).convert('RGB')
    if K<=0: Q=Image.new('RGB',(W,W)); Q.paste(im.resize((W,W*9//16),Image.LANCZOS)); return Q
    h=a['h']*K/2; x,y=a['x']+960,a['y']+540-a['h']*.42; return im.crop((int(x-h),int(y-h),int(x+h),int(y+h))).resize((W,W),Image.LANCZOS)
from PIL import ImageDraw
r=-(-len(T)//C); Z=Image.new('RGB',(C*(W+4),r*(W+4)))
for i,t in enumerate(T): q=one(t); ImageDraw.Draw(q).text((5,4),f'{t:.3f}',fill='white'); Z.paste(q,((i%C)*(W+4),(i//C)*(W+4)))
Z.save(o,quality=92)
