"""run after d1.py laundry: hangs the basket (optional group 'basket') on the laundry demon; also cuts the tub the Sitter sits on"""
import json,shutil
import numpy as np
from PIL import Image
C='assets/cut/cast/'; r=json.load(open(C+'laundry/rig.json')); shutil.copy(C+'basket.png',C+'laundry/basket.png')
r['parts']['basket']=dict(img='basket.png',pivot=[256,560],parent='torso',at=[62,-190],z=3.5,rest=-9,scale=1.0,grp='basket'); json.dump(r,open(C+'laundry/rig.json','w'),indent=1)
a=np.asarray(Image.open(C+'basket.png')).copy(); y=np.arange(a.shape[0])[:,None]-128; a[...,3]=(a[...,3]*np.clip(y/2.,0,1)).astype(np.uint8); Image.fromarray(a[126:]).save(C+'tub.png'); print(a.shape)
