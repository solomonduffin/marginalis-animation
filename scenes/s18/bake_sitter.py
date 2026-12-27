"""the painter's sitter, small, in the lower corner of her finished panel: only what differs between the two pictures of the easel (kit/gags.py, easel/healed.png). No graphics card. -> assets/cut/s18/panel_sitter.png (half the size of easel_4.png)"""
import numpy as np,cv2
from PIL import Image
a=np.asarray(Image.open('assets/cut/s02/easel_4.png').convert('RGBA').resize((635,1112),3)).astype(float); b=np.asarray(Image.open('assets/cut/gags/easel/healed.png').convert('RGBA')).astype(float)
d=np.abs(a-b)[...,:3].sum(2); d[a[...,3]<250]=0; m=cv2.morphologyEx((cv2.GaussianBlur(d,(0,0),2)>34).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9))); n,l,s,_=cv2.connectedComponentsWithStats(m); k=1+int(np.argmax(s[1:,4])); print(s[k]); m=cv2.GaussianBlur((l==k).astype(np.float32),(0,0),1.2)
Image.fromarray(np.dstack([b[...,:3],m*255]).astype(np.uint8)).save('assets/cut/s18/panel_sitter.png')
