"""The last picture of s05 without the Fool (for scene 06, which lifts the village away behind him):
python render.py s05 --scene scenes/s05/last_nofool.py --at 19.458 --tag nofool"""
import scene
from scene import *
def draw(S,t):
    keep=scene.fool; scene.fool=lambda *a,**k:None
    try: scene.draw(S,t)
    finally: scene.fool=keep
