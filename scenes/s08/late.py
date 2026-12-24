"""Loads scene.py only when the render slot is granted, so a job that waited in the queue draws the newest version. render.py s08 --scene scenes/s08/late.py ..."""
import importlib.util,os,sys
DUR=18.0; HERE=os.path.dirname(os.path.abspath(__file__)); M=None
def setup(S):
    global M
    sys.path.insert(0,HERE); sp=importlib.util.spec_from_file_location('s08_scene',os.path.join(HERE,'scene.py')); M=importlib.util.module_from_spec(sp); sp.loader.exec_module(M); assert M.DUR==DUR; M.setup(S)
def draw(S,t): M.draw(S,t)
