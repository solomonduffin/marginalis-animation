"""Loads scene.py only when the render slot is granted, so a job that waited in the queue draws the newest version. render.py s11 --scene scenes/s11/late.py ..."""
import importlib.util,os,sys
DUR=17.0; HERE=os.path.dirname(os.path.abspath(__file__)); M=None
def setup(S):
    global M
    sys.path.insert(0,HERE); sp=importlib.util.spec_from_file_location('s11_scene',os.path.join(HERE,'scene.py')); M=importlib.util.module_from_spec(sp); sp.loader.exec_module(M); assert M.DUR==DUR; M.setup(S)
def draw(S,t): M.draw(S,t)
