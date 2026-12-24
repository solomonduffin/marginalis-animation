"""run every frame of the scene without a GPU, to catch errors early"""
import sys,contextlib; sys.path.insert(0,'.'); sys.path.insert(0,'scenes/s04')
import scene as m
class D(dict):
    def __getattr__(s,k): return lambda *a,**q:None
class S:
    def __init__(s): s.post={}; s.cam=(0,0,0,1.,0.); s.T=0
    def camera(s,x=0,y=0,z=0,zoom=1,rot=0): s.cam=(x,y,z,zoom,rot); s.zm=zoom
    def project(s,x,y,z=0): d=max(1.,1600+z-s.cam[2]); f=1600/d*getattr(s,'zm',1); return (x-s.cam[0])*f,(y-s.cam[1])*f
    @contextlib.contextmanager
    def group(s,**k): yield {'tex':None}
    def __getattr__(s,k):
        if k in('floor','fpx'): raise AttributeError(k)
        return lambda *a,**q:None
s=S(); m.setup(s)
for i in range(round(m.DUR*24)): s.T=i/24; m.draw(s,i/24)
print('504 frames ok')
