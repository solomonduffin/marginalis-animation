"""Shared helpers for the drollery puppets."""
import sys,os,json,math,numpy as np,cv2,skia
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); sys.path[:0]=[R+'/tools',R+'/tools/fool']
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
from faces import spl,stroke,fill,disc,rough
from cut import call
T='assets/cut/_tmp/drol/'; CAST='assets/cut/cast/'; os.makedirs(T,exist_ok=True)
PAGE=np.array([234,222,196],np.float32)
def polym(sh,p,s=1.,off=(0,0)):
    z=np.zeros(sh[:2],np.uint8); cv2.fillPoly(z,[np.round((np.array(p,float)-off)*s*16).astype(np.int32)],255,lineType=cv2.LINE_AA,shift=4); return z.astype(np.float32)/255
def smoothpoly(p,n=10): q=[np.array(v,float) for v in p]; return spl(q+[q[0]],n)
def circ(sh,c,r,s=1.): z=np.zeros(sh[:2],np.uint8); cv2.circle(z,(int(c[0]*s*16),int(c[1]*s*16)),int(r*s*16),255,-1,cv2.LINE_AA,4); return z.astype(np.float32)/255
def dil(m,r):
    d=cv2.distanceTransform((m<.5).astype(np.uint8),cv2.DIST_L2,5); d=cv2.GaussianBlur(d,(0,0),max(1,r*.35)); rs=np.random.RandomState(3); h,w=m.shape; nz=cv2.resize(rs.normal(0,1,(h//60+2,w//60+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); return np.maximum(np.clip(r*(1+.16*nz)-d+.5,0,1),m)
def lama(rgb,m,tag):
    f=T+tag; Image.fromarray(rgb).save(f+'_i.png',compress_level=1); Image.fromarray((np.clip(m,0,1)*255).astype(np.uint8)).save(f+'_m.png'); r=call('patch',dict(src=f+'_i.png',mask=f+'_m.png',out=f+'_o.png'))
    if 'error' in r: print(r)
    return np.asarray(Image.open(f+'_o.png').convert('RGB')).copy()
def vector(w,h,fn,scale=1.,seed=1,amt=.35):
    """fn(canvas) in units; returns float rgb, alpha"""
    a=np.zeros((h,w,4),np.uint8); s=skia.Surface(a); c=s.getCanvas(); c.scale(scale,scale); fn(c); del c,s
    if skia.kN32_ColorType==skia.kBGRA_8888_ColorType: a=a[...,[2,1,0,3]].copy()
    return rough(a,seed,amt)
def over(dst,rgb,al): return dst*(1-al[...,None])+rgb*al[...,None]
class Rig:
    def __init__(s,name): s.out=CAST+name; os.makedirs(s.out,exist_ok=True); s.p={}; s.o={}; s.name=name; [os.remove(s.out+'/'+f) for f in os.listdir(s.out) if f.endswith('.png')]
    def png(s,fn,rgb,m,box): x0,y0,x1,y1=box; Image.fromarray(np.clip(np.dstack([rgb[y0:y1,x0:x1],m[y0:y1,x0:x1]*255]),0,255).astype(np.uint8)).save(f'{s.out}/{fn}.png',compress_level=3)
    def add(s,name,rgb,m,pivot,parent=None,z=0,faces=None,**k):
        """pivot in full-canvas pixels. faces={name:(rgb,m)} share the box of the main picture"""
        al=[m]+[f[1] for f in (faces or {}).values()]; u=np.maximum.reduce(al); ys,xs=np.where(u>.02); b=(max(0,xs.min()-4),max(0,ys.min()-4),xs.max()+5,ys.max()+5); s.png(name,rgb,m,b); d=dict(img=name+'.png',pivot=[float(pivot[0]-b[0]),float(pivot[1]-b[1])],z=z,_p=pivot,**k); s.o[name]=b
        if parent: d['parent']=parent
        if faces: d['faces']={'calm':name+'.png'}; [(s.png(f'{name}_{f}',q[0],q[1],b),d['faces'].__setitem__(f,f'{name}_{f}.png')) for f,q in faces.items()]
        s.p[name]=d
    def save(s,foot,height,**meta):
        for n,d in s.p.items():
            q=d.get('parent')
            if q: d['at']=[float(d['_p'][0]-s.o[q][0]),float(d['_p'][1]-s.o[q][1])]
        root=next(n for n,d in s.p.items() if not d.get('parent')); json.dump(dict(parts={n:{k:v for k,v in d.items() if k[0]!='_'} for n,d in s.p.items()},foot=[float(foot[0]-s.o[root][0]),float(foot[1]-s.o[root][1])],height=float(height),**meta),open(s.out+'/rig.json','w'),indent=1); print('rig',s.out,list(s.p))
