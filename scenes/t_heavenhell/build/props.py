"""run after d1.py laundry: hangs the basket (optional group 'basket') on the laundry demon; also cuts the tub the Sitter sits on"""
import json,shutil
import numpy as np
from PIL import Image
C='assets/cut/cast/'; r=json.load(open(C+'laundry/rig.json')); shutil.copy(C+'basket.png',C+'laundry/basket.png')
r['parts']['basket']=dict(img='basket.png',pivot=[256,560],parent='torso',at=[62,-190],z=3.5,rest=-9,scale=1.0,grp='basket'); json.dump(r,open(C+'laundry/rig.json','w'),indent=1)
a=np.asarray(Image.open(C+'basket.png')).copy(); y=np.arange(a.shape[0])[:,None]-128; a[...,3]=(a[...,3]*np.clip(y/2.,0,1)).astype(np.uint8); Image.fromarray(a[126:]).save(C+'tub.png'); print(a.shape)
# where every angel's paint comes from (the enlarged working copies are not sources)
V='research/raw/heavenhell/cloisters_vial_angels.jpg'; B='research/raw/heavenhell/beatus_met_seventh_angel.jpg'
for n,s in dict(little=V,violet=V,helper=V,waver=V,golden=B,trumpeter=B).items():
    p=C+n+'/rig.json'; r=json.load(open(p)); r['src']=s; json.dump(r,open(p,'w'),indent=1)
# giant: scales over the small hip face, no slivers of leg or arm left on the torso
import cv2
p=C+'giant/torso.png'; a=np.asarray(Image.open(p)).astype(np.float32).copy(); h,w=a.shape[:2]
if (h,w)==(955,467):
    k=np.zeros((h,w),np.uint8); cv2.fillPoly(k,[np.int32([(140,418),(262,418),(284,470),(262,498),(222,508),(200,512),(176,508),(140,498),(116,470)])],255); k=cv2.GaussianBlur(k,(0,0),5)[...,None]/255.
    s=np.roll(a,138,0); a[...,:3]=a[...,:3]*(1-k)+s[...,:3]*k; a[545:,:,3]=0; a[100:,392:,3]=0; a[134:200,:18,3]=0; Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(p)
# hairlines left by neighbours: opened away; pinholes painted shut
el=lambda k: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))
def tidy(part,k=9,grow=7,hole=900):
    p=C+part; a=np.asarray(Image.open(p)).copy(); b=a[...,3]>100; pad=np.pad(b.astype(np.uint8),20); o=cv2.morphologyEx(pad,cv2.MORPH_OPEN,el(k)); keep=cv2.dilate(o,el(grow))[20:-20,20:-20]
    a[...,3]=(a[...,3]*cv2.GaussianBlur(keep.astype(np.float32),(0,0),.8)).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats((a[...,3]<128).astype(np.uint8),connectivity=4); m=np.zeros(b.shape,np.uint8)
    for i in range(1,n):
        x,y,w,h,q=s[i]
        if q<hole and x>0 and y>0 and x+w<b.shape[1] and y+h<b.shape[0]: m[l==i]=1
    if m.any(): m=cv2.dilate(m,el(7)); a[...,:3]=cv2.inpaint(a[...,:3].copy(),m,5,cv2.INPAINT_TELEA); a[...,3]=np.where(m>0,255,a[...,3])
    Image.fromarray(a).save(p); print(part,int(b.sum()-(a[...,3]>100).sum()),int(m.sum()))
for q in('whome/torso.png','helper/body.png','worrier/armR.png','golden/wingL.png','golden/wingR.png','trumpeter/wingL.png'): tidy(q,hole=2500 if 'whome' in q else 0)
# last hairlines, by hand
for q,l in [('whome/torso.png', [[259, -26], [303, -27], [297, 125], [283, 125], [268, 96]]), ('helper/body.png', [[680, 128], [918, 127], [918, 179], [680, 189]]), ('helper/armR.png', [[418, -87], [654, -122], [661, -71], [480, -44]]), ('worrier/armR.png', [[347, 238], [412, 160], [425, 189], [354, 282]]), ('worrier/torso.png', [[799, 361], [864, 282], [877, 311], [806, 405]])]:
    p=C+q; a=np.asarray(Image.open(p)).copy(); m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(l)],255); a[...,3]=np.where(m>0,0,a[...,3]); Image.fromarray(a).save(p)
for q,l in [('whome/foreL.png', [[185, -6], [224, -12], [238, 129], [214, 133]])]:
    p=C+q; a=np.asarray(Image.open(p)).copy(); m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(l)],255); a[...,3]=np.where(m>0,0,a[...,3]); Image.fromarray(a).save(p)
import glob
for p in glob.glob(C+'helper/head*.png'):
    a=np.asarray(Image.open(p)).copy(); m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32([[411, 385], [631, 360], [631, 424], [424, 424]])],255); a[...,3]=np.where(m>0,0,a[...,3]); Image.fromarray(a).save(p)
