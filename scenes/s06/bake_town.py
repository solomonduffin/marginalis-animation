"""Nuremberg Chronicle 1493: the town that is Damascus on one page and Naples on another, and one gable house from its front row."""
import cv2, numpy as np; cv2.setNumThreads(4)
from PIL import Image, ImageDraw; Image.MAX_IMAGE_PIXELS=None
O='assets/cut/s06/'; SP='C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/s06/'
A=Image.open('research/raw/architecture/city_schedel_116.jpg').convert('RGB'); a=A.crop((1100,2980,4540,5860)).resize((1720,1440),Image.LANCZOS); im=np.asarray(a).copy(); k=1720/1500
hsv=cv2.cvtColor(im,cv2.COLOR_RGB2HSV); H,S,V=[hsv[...,i].astype(int) for i in range(3)]; yy,xx=np.mgrid[:1440,:1720]
wall=(V<135)|((S>95)&~((H>92)&(H<125)&(yy<215*k)))
wall=cv2.dilate(wall.astype(np.uint8),np.ones((3,3),np.uint8)); free=(1-wall).astype(np.uint8); free[:int(38*k)]=1; free[int(700*k):]=0
n,l,st,_=cv2.connectedComponentsWithStats(free,connectivity=4); sky=np.isin(l,[l[int(80*k),int(800*k)],l[int(60*k),int(300*k)],l[int(100*k),int(1300*k)],l[int(20*k),int(700*k)]]+[i for i in range(1,n) if st[i,4]>4200 and st[i,1]<520*k and st[i,1]+st[i,3]<560*k and st[i,2]>st[i,3]*.6 and np.mean(S[l==i])<60])
sky=cv2.dilate(sky.astype(np.uint8),np.ones((3,3),np.uint8))
keep=1-sky; keep[:int(39*k)]=0; keep[:, :int(38*k)]=0; keep[:, int(1464*k):]=0; keep[int(1203*k):]=0
n,l,st,_=cv2.connectedComponentsWithStats(keep.astype(np.uint8)); keep=(l==1+int(np.argmax(st[1:,4]))).astype(np.float32)
al=np.clip((cv2.GaussianBlur(keep,(0,0),1.)-.4)/.35,0,1); c=im.astype(np.float32); c=np.clip((c-128)*1.08+124,0,255)*np.array([1.,.965,.88])
out=np.dstack([c,al*255]).clip(0,255).astype(np.uint8)[int(36*k):int(1206*k),int(34*k):int(1468*k)]; Image.fromarray(out).save(O+'town.png'); print('town',out.shape)
# --- the house: gable three of the front row, its roof edges painted with the red of its neighbour
g=np.asarray(A.crop((2900,4980,3480,5440)).resize((1160,920),Image.LANCZOS)).astype(np.float32); W,Hh=560,760; ox,oy=448,60   # frame in the 2x crop
m=Image.new('L',(1160,920),0); d=ImageDraw.Draw(m); body=[(508,762),(508,402),(716,158),(738,158),(950,362),(950,762)]; d.polygon(body,fill=255)
out=np.zeros((920,1160,4),np.float32); mm=np.asarray(m)[...,None]/255.; out[...,:3]=g*mm; out[...,3:]=mm
tex=g[195:290,370:560]; tex=np.tile(np.concatenate([tex,tex[::-1]],0),(6,8,1))[:920,:1160]
for poly in ([(480,428),(727,128),(727,176),(512,436)],[(727,128),(980,392),(946,400),(727,176)]):
    r=Image.new('L',(1160,920),0); ImageDraw.Draw(r).polygon(poly,fill=255); r=np.asarray(r)[...,None]/255.; out[...,:3]=out[...,:3]*(1-r)+tex*r; out[...,3:]=np.maximum(out[...,3:],r)
I=Image.fromarray((np.dstack([out[...,:3],out[...,3:]*255])).clip(0,255).astype(np.uint8)); d=ImageDraw.Draw(I); ink=(34,26,24,255)
for p in ([(480,428),(727,128),(980,392)],[(480,428),(512,438),(727,178),(946,402),(980,392)],[(508,430),(508,762)],[(950,400),(950,762)],[(500,762),(958,762)]): d.line(p,fill=ink,width=8,joint='curve')
d.rectangle((676,590,772,760),fill=(58,34,24,255),outline=ink,width=7)     # a door, dead centre
I=I.crop((468,112,992,772)); I=I.resize((I.width*2//3,I.height*2//3),Image.LANCZOS); I.save(O+'house.png'); print('house',I.size)
S=Image.new('RGB',(1900,1000),(96,140,110)); t=Image.open(O+'town.png'); t.thumbnail((1300,1000)); S.paste(t,(0,0),t); S.paste(I,(1400,300),I); S.save(SP+'town.png')
S=Image.new('RGB',(1900,640),(98,128,96)); x=10
for q in 'abcdefgh': i=Image.open(O+f'ph_{q}.png'); S.paste(i,(x,630-i.height),i); x+=i.width+10
S.save(SP+'trees.png')
