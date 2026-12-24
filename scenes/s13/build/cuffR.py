"""The gold cuff of his right sleeve without the zigzag that looked like a letter: a plain gold band with a row of pearls (the girdle of Starnina's golden angel, parts/girdle.png). Writes fool13v3/foreR_b.png."""
import numpy as np,cv2
from PIL import Image
D='assets/cut/s13/'; f=Image.open(D+'fool13v3/foreR.png').convert('RGBA'); g=Image.open(D+'parts/girdle.png').convert('RGBA'); print(g.size)
a=np.asarray(g).astype(np.float32); h,w=a.shape[:2]; row=np.where((a[...,3]>250).mean(1)>.6)[0]; y0,y1=row.min(),row.max()+1; k=26/(y1-y0); cw=int(88/k); x0=(w-cw)//2; b=g.crop((x0,y0,x0+cw,y1)).convert('RGB').resize((88,26),Image.LANCZOS)
b=np.asarray(b).astype(np.float32); u=np.linspace(-1,1,88)[None,:,None]; b*=1.06-.42*np.abs(u)**2.4; o=np.asarray(f).astype(np.float32).copy(); o[377:403,175:263,:3]=np.clip(b,0,255); o[375:377,175:263,:3]*=.45; o[402:404,175:263,:3]*=.55
Image.fromarray(o.astype(np.uint8),'RGBA').save(D+'fool13v3/foreR_b.png')
