"""s16, finishing order: eyes, brows and mouth of the drawn Fool a little firmer in line (his own drawing, the same strokes, thicker and darker; the white of the eye a breath lighter).
python scenes/s16/firm_face.py   -> assets/cut/s16/firm/*.png, used by scene.py only"""
import os,numpy as np,cv2
from PIL import Image
D='assets/cut/fool/outline/'; O='assets/cut/s16/firm/'; os.makedirs(O,exist_ok=True); INK=np.array([52,30,20],np.float32)
for f in sorted(os.listdir(D)):
    if not f.startswith(('eyes_','brows_','mouth_')): continue
    a=np.asarray(Image.open(D+f).convert('RGBA')).astype(np.float32); al=a[...,3]/255.; lum=a[...,:3].mean(-1)/255.; k=3 if f.startswith('eyes_') else 7
    line=np.clip(al*np.clip((.86-lum)/.30,0,1)*1.25,0,1); pad=8; L=cv2.copyMakeBorder(line,pad,pad,pad,pad,cv2.BORDER_CONSTANT); E=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
    L=cv2.morphologyEx(L,cv2.MORPH_CLOSE,E(5)); L=cv2.dilate(L,E(k)); L=cv2.GaussianBlur(L,(0,0),.9)[pad:-pad,pad:-pad]; L=np.clip(L*1.12,0,1)*.96      # pin holes of the scan closed, then a thicker stroke
    pa=al*(1-L); A=L+pa; c=(INK*L[...,None]+a[...,:3]*pa[...,None])/np.maximum(A,1e-3)[...,None]; Image.fromarray(np.dstack([c,A*255]).clip(0,255).astype(np.uint8)).save(O+f)
