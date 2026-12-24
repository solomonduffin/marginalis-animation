"""the picture that was painted on this page before it burst (scene 9), alone, without its Fool: rendered once with scene 9's own code.
   python render.py s17 --scene scenes/s17/lost_pic.py --at 0 --tag lost ; then the frame is copied to assets/plates/s17/lost.png"""
import sys,os,importlib.util
R=os.getcwd(); sys.path.insert(0,os.path.join(R,'scenes','s09'))
sp=importlib.util.spec_from_file_location('s09_pic',os.path.join(R,'scenes','s09','scene.py')); X=importlib.util.module_from_spec(sp); sp.loader.exec_module(X)
DUR=1.
def setup(S): X.setup(S)
def draw(S,t):
    S.post.update(paper=0,vig=0,bloom=0,grain=0); S.camera(0,0,0,1); q,dy=X.world_pic(S,12.7,1.); X.night(S,12.7,q,.9); X.Wd.tower(S,12.7,0,1.,'front')
