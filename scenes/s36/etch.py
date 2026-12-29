"""Drawn 3D: exact forms by ray marching, coloured like a print (flat inks, two tones, ruled lines whose width follows the light), then a pen contour.
Copied from out/check/colossus (the research), changed for s36. Used by stave.py."""
import moderngl,numpy as np,cv2,sys,os,argparse,time,math
D='scenes/s36/'
VS="#version 430\nin vec2 p; void main(){gl_Position=vec4(p,0,1);}"
COMMON=open(D+'common.glsl').read()
def norm(v): v=np.array(v,float); return v/np.linalg.norm(v)
def basis(pos,look,roll=0.,up=(0,1,0)):
    f=norm(np.array(look,float)-np.array(pos,float)); r=norm(np.cross(f,up)); u=np.cross(r,f); a=math.radians(roll); return f,r*math.cos(a)+u*math.sin(a),u*math.cos(a)-r*math.sin(a)
class Etch:
    def __init__(s,scene,w,h,ss=2,tiles=6):
        s.g=moderngl.create_standalone_context(require=430); s.w,s.h,s.ss,s.tiles=w,h,ss,tiles; W,H=round(w*ss),round(h*ss); s.W,s.H=W,H
        a,b=open(D+scene+'.glsl').read().split('//#SHADE'); src=COMMON.replace('//SCENE',a).replace('//SHADE',b); s.p=s.g.program(vertex_shader=VS,fragment_shader=src)
        s.q=s.g.buffer(np.array([-1,-1,1,-1,-1,1,1,1],'f4').tobytes()); s.va=s.g.vertex_array(s.p,[(s.q,'2f','p')])
        s.c=s.g.texture((W,H),4,dtype='f2'); s.n=s.g.texture((W,H),4,dtype='f4'); s.fb=s.g.framebuffer([s.c,s.n])
        s.p2=s.g.program(vertex_shader=VS,fragment_shader=open(D+'ink.glsl').read()); s.va2=s.g.vertex_array(s.p2,[(s.q,'2f','p')])
        s.o=s.g.texture((W,H),4,dtype='f2'); s.fo=s.g.framebuffer([s.o]); s.tx={}
        for t in (s.c,s.n): t.filter=(moderngl.NEAREST,)*2; t.repeat_x=t.repeat_y=False
    def tex(s,name,path,unit,gray=False,rgba=False,flip=True):
        if name not in s.p: return
        a=cv2.imread(path,cv2.IMREAD_UNCHANGED) if not isinstance(path,np.ndarray) else path
        if a.ndim==2: a=a[...,None]
        if a.shape[2]>=3: a=a[...,[2,1,0]+([3] if a.shape[2]==4 else [])]
        a=np.ascontiguousarray(a[::-1] if flip else a); t=s.g.texture(a.shape[1::-1],a.shape[2],a.tobytes(),alignment=1); t.build_mipmaps(); t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR); t.anisotropy=8; t.use(unit); s.p[name]=unit; s.tx[name]=t
    def set(s,p,**k):
        for a,v in k.items():
            if a in p: p[a]=v if np.ndim(v)==0 else ([float(x) for x in v] if a=='OP' else tuple(float(x) for x in v)) if np.ndim(v)==1 else [tuple(map(float,x)) for x in v]
    def frame(s,cam,ink={},glow=0.,**u):
        f,r,up=cam['f'],cam['r'],cam['u']; s.set(s.p,RO=cam['pos'],F=f,Rr=r,U=up,TAN=cam.get('tan',.5),ORTHO=cam.get('ortho',0.),RES=(s.W,s.H),SS=float(s.ss),**u)
        for n,(unit) in ((k,v) for k,v in zip(s.tx,range(99))): pass
        s.fb.use(); s.g.disable(moderngl.BLEND); n=s.tiles
        for j in range(n):
            for i in range(n):
                s.fb.scissor=(s.W*i//n,s.H*j//n,s.W*(i+1)//n-s.W*i//n,s.H*(j+1)//n-s.H*j//n); s.va.render(moderngl.TRIANGLE_STRIP); s.g.finish()
        s.fb.scissor=None; s.fo.use(); s.c.use(14); s.n.use(15); s.set(s.p2,C=14,N=15,RES=(s.W,s.H),SS=float(s.ss),**ink); s.va2.render(moderngl.TRIANGLE_STRIP)
        a=np.frombuffer(s.fo.read(components=3,dtype='f2'),'f2').reshape(s.H,s.W,3)[::-1].astype('f4'); b=~np.isfinite(a).all(2)
        if b.any(): print('points without a value:',int(b.sum()),np.argwhere(b)[:3].tolist(),flush=True); a=a.copy(); a[b]=cv2.medianBlur(np.where(b[...,None],0,a).astype('f4'),5)[b]
        a=cv2.resize(np.clip(a,0,4),(s.w,s.h),interpolation=cv2.INTER_AREA)
        if glow>0: # air round the lights in the windows (marked .98 in the fourth channel)
            s.fb.use(); m=np.frombuffer(s.fb.read(components=4,dtype='f2'),'f2').reshape(s.H,s.W,4)[::-1,:,3].astype('f4'); m=((m%1>.93)&(m>2)&(m<3)).astype('f4'); m=cv2.resize(m,(s.w,s.h),interpolation=cv2.INTER_AREA); k=s.w/1920.
            g=.55*cv2.GaussianBlur(m,(0,0),7*k)+.75*cv2.GaussianBlur(m,(0,0),34*k); g=np.clip(g*glow,0,1)[...,None]*(1-m[...,None]); a=1-(1-np.clip(a,0,1))*(1-g*np.array((1.,.66,.27),'f4'))
        return a
def finish(a,grain=.05,seed=0,plate=None):
    """print colours are written as they shall look (sRGB); paper tooth, slight misregistration"""
    h,w=a.shape[:2]; a=np.clip(a,0,1)
    if plate is None: plate=vell(w,h)
    a=a*(1-grain+grain*2*plate[...,None]); y,x=np.mgrid[0:h,0:w]; v=1-.22*(((x/w-.5)**2+(y/h-.5)**2)/.5)**1.4; return np.clip(a*v[...,None],0,1)
_V={}
def vell(w,h):
    if (w,h) not in _V:
        r=np.random.default_rng(3); n=sum(cv2.resize(r.normal(size=(h//k+2,w//k+2)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)*q for k,q in ((1,.5),(2,.5),(5,.35),(17,.3),(60,.3))); _V[(w,h)]=np.clip(.5+n*.28,0,1)
    return _V[(w,h)]
def save(p,a): cv2.imwrite(p,(np.clip(a,0,1)[...,::-1]*255+.5).astype('u1'),[1,95] if p.endswith('jpg') else [])
