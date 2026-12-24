"""Jointed paper puppets.
Rig file assets/cut/<set>/<name>/rig.json:
{"parts":{"torso":{"img":"torso.png","pivot":[x,y],"z":0},
          "head":{"img":"head.png","pivot":[x,y],"parent":"torso","at":[x,y],"z":5,"faces":{"calm":"head.png","shock":"head_shock.png"}}, ...},
 "height":1400, "foot":[x,y]}
pivot = the joint, in that part's own pixels. at = where that joint sits, in the PARENT's pixels. foot = ground point in ROOT part pixels.
Angles are degrees, positive = clockwise on screen. A pose value may be angle or (angle,dx,dy) or (angle,dx,dy,sx,sy)."""
import json,os,math
import numpy as np
from .motion import step,rnds
def mat(tx=0,ty=0,rot=0,sx=1,sy=1,px=0,py=0):
    r=math.radians(rot); c,s=math.cos(r),math.sin(r)
    return np.array([[c*sx,-s*sy,tx-(c*sx*px-s*sy*py)],[s*sx,c*sy,ty-(s*sx*px+c*sy*py)],[0,0,1.]])
class Puppet:
    def __init__(self,stage,path):
        self.S=stage; self.dir=path; r=json.load(open(os.path.join(path,'rig.json'),encoding='utf-8')); self.rig=r; self.parts=r['parts']; self.root=next(k for k,v in self.parts.items() if not v.get('parent'))
        self.h=r.get('height',1000); self.foot=r.get('foot',self.parts[self.root]['pivot'])
        for k,v in self.parts.items():
            for f in [v['img']]+list(v.get('faces',{}).values()): stage.tex(os.path.join(path,f))
    def solve(self,x,y,height,pose=None,flip=False,rot=0,squash=1.,jitter=1.,seed=0,t=0):
        """Returns {part:3x3 matrix in stage units}. (x,y) is where the foot point stands."""
        pose=pose or {}; s=height/self.h; k=step(t)
        j=(rnds(-.5,.5,seed,k,'r')*jitter,rnds(-.8,.8,seed,k,'x')*jitter,rnds(-.8,.8,seed,k,'y')*jitter)
        def pv(n):
            v=pose.get(n,0); v=v if isinstance(v,(tuple,list)) else (v,); v=tuple(v)+(0,0,0,1,1)[len(v):]; return v
        rp=pv('root'); fx=-1 if flip else 1
        base=mat(x+j[1]+rp[1]*fx,y+j[2]+rp[2],(rot+rp[0]*fx+j[0]),s*fx*rp[3]*(2-squash),s*rp[4]*squash,*self.foot); M={}
        def go(n):
            if n in M: return M[n]
            p=self.parts[n]; a=pv(n); jj=rnds(-.45,.45,seed,k,n)*jitter
            if not p.get('parent'): m=base@mat(p['pivot'][0]+a[1],p['pivot'][1]+a[2],a[0]+p.get('rest',0),a[3],a[4],*p['pivot'])
            else: m=go(p['parent'])@mat(p['at'][0]+a[1],p['at'][1]+a[2],a[0]+p.get('rest',0)+jj,a[3]*p.get('scale',1),a[4]*p.get('scale',1),*p['pivot'])
            M[n]=m; return m
        for n in self.parts: go(n)
        return M
    def point(self,M,part,px,py):
        v=M[part]@np.array([px,py,1.]); return float(v[0]),float(v[1])
    def draw(self,x,y,height,t=0,pose=None,face=None,swap=None,hide=(),show=(),mface=None,flip=False,z=0,rot=0,squash=1.,jitter=1.,seed=0,parts_fx=None,sleeves='behind',**fx):
        """face: name used by any part that has 'faces'. swap: {part:facename}. show: optional groups to switch on, e.g. ('marotte',) or ('robe','crown','compass'); mface: the marotte's own face when the Fool holds it. sleeves='front' puts his left arm over the robe. fx goes to Stage.sprite (tint, gild, shadow...). parts_fx:{part:{...}}"""
        M=self.solve(x,y,height,pose,flip,rot,squash,jitter,seed,t); swap=swap or {}; hidden=set(hide)
        for g in show: hidden|=set(self.rig.get('hides',{}).get(g,()))
        under='robe' in show and sleeves=='behind'      # with the robe on, his left arm comes from behind the cloth, like the right one
        for n in sorted(self.parts,key=lambda n:self.parts[n].get('zr' if under and 'zr' in self.parts[n] else 'z',0)):
            p=self.parts[n]
            if n in hidden or (p.get('grp') and p['grp'] not in show): continue
            f=p.get('faces',{}); img=f.get(swap.get(n,mface if p.get('grp')=='marotte' else face),p['img']) if f else p['img']
            self.S.sprite_m(os.path.join(self.dir,img),M[n],z=z,**{'edge':getattr(self.S,'edge',0.),**fx,**p.get('fx',{}),**(parts_fx or {}).get(n,{})})
        return M
