from PIL import Image; import numpy as np
Image.MAX_IMAGE_PIXELS=None
A='out/check/alien/w/'
L=Image.open('assets/plates/s15/land2.jpg').convert('RGB'); L.resize((3072,3072),Image.LANCZOS).save(A+'land.png')
g=np.asarray(L.crop((0,2700,8192,8192)).resize((3072,2058),Image.LANCZOS)); Image.fromarray(g).save(A+'ground.png')
for n,f in dict(castle='assets/plates/s02/castle.png',house='assets/cut/s02/house.png',tree1='assets/plates/s02/clump_a.png',tree2='assets/plates/s02/clump_b.png',tree3='assets/cut/s02/tree_flora3.png',sky='assets/plates/s02/sky2.png',far='assets/plates/s02/far3.png',back='assets/plates/s15/land_back.jpg',s15sky='assets/plates/s15/sky_strokes.jpg').items():
    im=Image.open(f); print(n,im.size,im.mode, im.getbbox() if im.mode!='RGBA' else im.getchannel('A').getbbox())
