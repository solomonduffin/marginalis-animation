"""The pair of eyes that opens in the dark beside the first trunk (23.25 s): the owl of scene 03, the first pair that opens there, drawn by the code of that scene. Run from the project folder; writes assets/cut/s02/eyes_open.png, eyes_half.png, eyes_shut.png."""
import sys,types,importlib.util,numpy as np; sys.path[:0]=['.','scenes/s03']
from PIL import Image
sp=importlib.util.spec_from_file_location('s03','scenes/s03/scene.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
class F:
    _texs={}
    def tex(s,a,key=None): s._texs[key]=a; return a
S=F()
for n,shut in(('open',0),('half',1),('shut',2)):
    a=np.asarray(m.eyetex(S,'owl',shut,3,-.80,.45)); Image.fromarray(a).save(f'assets/cut/s02/eyes_{n}.png'); print(n,a.shape)      # they look down to the left, at him
