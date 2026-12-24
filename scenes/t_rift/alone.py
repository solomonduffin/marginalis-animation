from kit import *
import importlib,kit.riftlight as rl
importlib.reload(rl); DUR=18.
def setup(S): pass
def draw(S,t): S.camera(0,0,0,1.); rl.rift(S,420,-400,1000.)
