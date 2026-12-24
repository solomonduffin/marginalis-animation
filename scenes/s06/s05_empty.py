"""Scene 5 without the Fool and without the Marotte: the painted cloth that is lifted away at the start of this scene.
render.py s05 --scene scenes/s06/s05_empty.py --at 15.958 --tag empty"""
import importlib.util,sys
sys.path.insert(0,'scenes/s05'); q=importlib.util.spec_from_file_location('s05real','scenes/s05/scene.py'); m=importlib.util.module_from_spec(q); q.loader.exec_module(m); DUR=m.DUR; setup=m.setup
class NoDraw:
    def __init__(s,P): s.P=P
    def __getattr__(s,n): return getattr(s.P,n)
    def draw(s,x,y,h,t=0,pose=None,flip=False,rot=0,squash=1.,jitter=1.,seed=0,**k): return s.P.solve(x,y,h,pose,flip,rot,squash,jitter,seed,t)
def draw(S,t):
    if not isinstance(S.fool,NoDraw): S.fool=NoDraw(S.fool); S.mar=NoDraw(S.mar); g=m.ground; m.ground=lambda S,x,y,*a,**k:None if abs(x-(m.MX+6))<1 or (abs(x)<8 and 170<y<200) else g(S,x,y,*a,**k)
    m.draw(S,t)
