"""round 1 of repairs: the crooked house of scene 5 for the valley, the castle without its straight-cut corner, the land without the cut teal block. python scenes/s15/repair_art.py"""
import numpy as np,cv2; from PIL import Image,ImageEnhance; Image.MAX_IMAGE_PIXELS=None
h=Image.open('assets/cut/s05/h2_done.png').convert('RGBA'); a=h.getchannel('A'); q=ImageEnhance.Color(h.convert('RGB')).enhance(.86); q=ImageEnhance.Brightness(q).enhance(1.10); q=q.convert('RGBA'); q.putalpha(a); bb=a.getbbox(); q.crop(bb).save('assets/cut/s15/p_house.png'); print('house',bb)
c=np.asarray(Image.open('assets/cut/s15/p_castle.png').convert('RGBA')).copy(); H,W=c.shape[:2]; y,x=np.mgrid[:H,:W].astype(np.float32); rg=np.random.default_rng(3)
n=np.interp(np.arange(W),np.arange(0,W+40,22),rg.normal(0,1,len(np.arange(0,W+40,22)))); edge=H*.725+(np.clip((np.arange(W)-W*.885)/(W*.112),0,1)**1.9)*H*.30+n*6      # a grassy slope that runs out, in place of the corner
top=np.where(np.arange(W)>W*.885,edge,0.); m=np.clip((y-top[None])/3+.5,0,1)*(np.arange(W)>W*.885)+(np.arange(W)<=W*.885); keep=(c[...,3]>0)&(y<H*.655); m=np.where(keep,1,m)
c[...,3]=(c[...,3]*m).astype(np.uint8); Image.fromarray(c).save('assets/cut/s15/p_castle2.png')
L=Image.open('assets/plates/s15/land.jpg').convert('RGB'); X,Y=4590,7531; B=np.asarray(L.crop((X,Y,X+600,Y+600))).copy(); M=np.zeros((600,600),np.uint8); cv2.fillPoly(M,[np.array([(206,178),(300,172),(372,182),(418,240),(436,410),(400,446),(212,440),(196,360)])],255)
s=cv2.resize(B,(150,150),interpolation=cv2.INTER_AREA); ms=cv2.resize(M,(150,150))>20; f=cv2.inpaint(s,ms.astype(np.uint8)*255,9,cv2.INPAINT_TELEA); f=cv2.resize(f,(600,600),interpolation=cv2.INTER_CUBIC).astype(np.float32); g=B.astype(np.float32); hi=g-cv2.GaussianBlur(g,(0,0),7); hi=np.roll(hi,(-20,190),(0,1)); f+=hi*.8; w=cv2.GaussianBlur(M.astype(np.float32)/255,(0,0),4)[...,None]; B=(g*(1-w)+f*w).clip(0,255).astype(np.uint8)
P=Image.fromarray(B); t=Image.open('assets/cut/s15/p_tree_round.png').convert('RGBA')
for tx,ty,tw in ((205,250,190),(330,330,105)): b=t.resize((tw,int(tw*t.height/t.width)),3); P.paste(b,(tx,ty),b)
L.paste(P,(X,Y)); L.save('assets/plates/s15/land2.jpg',quality=96,subsampling=0); P.save('out/frames/s15_land2.png')
