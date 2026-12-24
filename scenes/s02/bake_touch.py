"""Last touch, 24 Dec 06:23: the poet in the blue coat of scenes 08 and 18 (assets/cut/s02/cast5/poet). The same parts as the shared rig (assets/cut/cast/poet_rig, which scenes 08 and 18 use), not dyed,
only with the thin cut edge of this scene; the raised sleeve that holds the book in front of his face is sewn again from the blue cloth.   python bake_touch.py"""
import os,sys,json,shutil; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from bakelib import *; from bake_r3 import thin; import bake_r7
A='assets/cut/cast/poet_rig/'; B='assets/cut/s02/cast4/poet/'; D='assets/cut/s02/cast5/poet/'
os.makedirs(D,exist_ok=True); shutil.copy(B+'rig.json',D+'rig.json')
for f in('torso','armL','foreR','legL','legR','head','book'): save(D+f+'.png',thin(src(A+f+'.png'),13,.42))
bake_r7.poet(D,rimc=(22,28,50),crease=(22,40,78))
