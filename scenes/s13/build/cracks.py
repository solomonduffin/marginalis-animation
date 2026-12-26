"""Closes the panel cracks that cross the necks and the forehead of the two angels nearest the lens. Works from the backups in assets/cut/_inputs/s13/cracks. Run from the project root."""
import numpy as np,cv2
from PIL import Image
B='assets/cut/_inputs/s13/cracks/'; D='assets/cut/s13/parts/'; W=[[(98,349),(130,355),(160,365),(195,370),(236,377)]]
for n,LL in(('h_wreath',W),('h_wreath_shut',W),('h_red',[[(12,194),(60,188),(110,172),(150,160),(200,145),(262,120)],[(18,414),(60,395),(100,382),(140,368),(176,358)],[(50,262),(75,245),(98,230)]])):
    im=np.asarray(Image.open(B+n+'.png').convert('RGBA')).copy(); c=im[...,:3]; g=cv2.cvtColor(c,cv2.COLOR_RGB2GRAY); band=np.zeros(g.shape,np.uint8); [cv2.polylines(band,[np.array(L,np.int32)],False,1,15) for L in LL]
    bh=cv2.morphologyEx(g,cv2.MORPH_BLACKHAT,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11))); m=((bh>13)&(band>0)&(im[...,3]>240)).astype(np.uint8); k,l,s,_=cv2.connectedComponentsWithStats(cv2.dilate(m,np.ones((3,3),np.uint8)),connectivity=8); m=np.isin(l,[i for i in range(1,k) if s[i,2]>14 or s[i,4]>60]).astype(np.uint8); m=cv2.dilate(m,np.ones((3,3),np.uint8))&(im[...,3]>240)
    u=cv2.inpaint(c,m,4,cv2.INPAINT_TELEA).astype(np.float32); hi=c.astype(np.float32)-cv2.GaussianBlur(c.astype(np.float32),(0,0),2.5); hi=np.roll(np.roll(hi,14,0),5,1); f=cv2.GaussianBlur(m.astype(np.float32),(0,0),1)[...,None]; o=c*(1-f)+(u+np.clip(hi,-14,14)*.8)*f; im[...,:3]=np.clip(o,0,255); Image.fromarray(im,'RGBA').save(D+n+'.png'); print(n,int(m.sum()))
