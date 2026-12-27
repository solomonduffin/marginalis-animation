"""Version 3: the softer nose of the king (scenes/s08/nose.py) in his painted portraits. Run last, after bake_r2.py; no graphics card, 5 seconds.
Paints the portrait of bake_portrait.py twice, with the old and with the soft nose, and lays only the difference over the finished pictures, so that eyes, brows, mouth and robe stay as they are.
port0_soft.png smiling, portal_soft.png / portar_soft.png angry. New names on purpose: s11 reads the old port0.png"""
import sys; sys.path[:0]=['scenes/s06','.']; sys.path.append('scenes/s08')
import numpy as np; from PIL import Image
from bake_portrait import pic,O; from nose import soft_nose
d=pic('power',1,None,nose=lambda S,P:soft_nose(S,P,always=True)).astype(float)-pic('power',1,None)
for n in('port0','portal','portar'): Image.fromarray((np.asarray(Image.open(O+n+'.png').convert('RGBA')).astype(float)+d).clip(0,255).round().astype(np.uint8)).save(O+n+'_soft.png'); print(n+'_soft')
