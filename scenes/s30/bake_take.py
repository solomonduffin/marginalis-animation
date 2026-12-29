"""s30, last repair: the winged one that carries the woman in rose off. python scenes/s30/bake_take.py -> assets/cut/s30/take/
  body, arm, legN, legF, tail .png   Shambara, the demon who stole a child (demons3/in_dog_dragon, CC0), taken apart: the folded far arm is gone, the stretched near arm serves twice; without the wide paper edge
  wing.png                           the bat wing of the engraved fish_bat (hell3), dark
  shinA, shinB .png                  two shoes for her (cast/vil_yellow)
All parts of the body keep the pixels of the scan (SC times), so one matrix places them all."""
import os,numpy as np,cv2
from PIL import Image
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')); O='assets/cut/s30/take/'; os.makedirs(O,exist_ok=True); SC=.5
def poly(sh,P): m=np.zeros(sh,np.uint8); cv2.fillPoly(m,[np.array(P,np.int32)],255,cv2.LINE_AA); return m.astype('f4')/255
def save(a,n,sc=SC):
    a=a.copy(); al=a[...,3:]/255; p=np.dstack([a[...,:3]*al,a[...,3]]); p=cv2.resize(p,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA) if sc!=1 else p; p[...,:3]/=np.maximum(p[...,3:]/255,1e-3); Image.fromarray(np.clip(p,0,255).astype(np.uint8)).save(O+n); print(n,p.shape)
a=np.asarray(Image.open('assets/cut/demons3/in_dog_dragon.png').convert('RGBA')).astype('f4'); H,W=a.shape[:2]
# the paper edge: 36 px all round, and what is left of the plain cream between outline and edge
al=(np.pad(a[...,3],2)>128).astype(np.uint8); K=cv2.erode(al,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61)))[2:-2,2:-2]
rgb=a[...,:3]; cream=((rgb.min(2)>205)&(rgb[...,0]-rgb[...,2]>14)&(cv2.blur(rgb.mean(2),(5,5))>222)).astype(np.uint8); out=(1-K).astype(np.uint8); reach=out.copy()
for _ in range(30): reach=cv2.dilate(reach,np.ones((3,3),np.uint8))&(cream|out)
K=cv2.morphologyEx((1-reach).astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(K); K=(np.isin(l,[i for i in range(1,n) if st[i,4]>4000])).astype('f4'); K=np.clip((cv2.GaussianBlur(K,(0,0),1.6)-.3)*2,0,1)
# claws of the folded hand on his belly: covered with his own spotted skin
b=rgb.astype(np.uint8).copy(); m=(poly((H,W),[(840,1060),(900,1040),(1010,1110),(1075,1150),(1070,1295),(960,1290),(840,1262)])*255).astype(np.uint8); src=cv2.resize(b[620:860,660:900],(260,260)); c=np.zeros_like(b); c[1045:1305,830:1090]=src; wm=cv2.GaussianBlur(m.astype('f4')/255,(0,0),7)[...,None]; belt=poly((H,W),[(680,1115),(800,1215),(960,1272),(1100,1290),(1190,1240),(1230,1420),(680,1420)])[...,None]; ar=poly((H,W),[(640,860),(900,1040),(1200,1205),(1200,700),(640,700)])[...,None]; wm=wm*(1-belt)*(1-ar); shade=np.array([.80]); b=(b*(1-wm)+c*shade*wm)
K=K*(1-poly((H,W),[(1362,270),(1767,270),(1767,470),(1356,470)])*(rgb.min(2)>165))      # between tongue and edge
q=np.dstack([b,255*K])
far=poly((H,W),[(1092,500),(1160,585),(1192,660),(1206,740),(1190,790),(1150,850),(1112,858),(1235,985),(1420,1000),(1767,700),(1700,480),(1400,470),(1300,476),(1210,492)])
legs=poly((H,W),[(380,1600),(560,1700),(860,1745),(1000,1800),(1240,1720),(1500,1690),(1767,1690),(1767,2909),(0,2909),(0,1800)]); sash=poly((H,W),[(960,1380),(1190,1380),(1240,1960),(850,1935)]); tail=poly((H,W),[(0,600),(300,600),(330,1300),(395,1600),(420,1690),(470,1800),(300,1830),(0,1830)])
body=1-np.clip(np.maximum(far,np.maximum(legs*(1-sash),tail)),0,1)
im=q.copy(); im[...,3]*=body
g=im.astype(np.uint8).copy(); cv2.polylines(g,[np.array([(1092,505),(1160,585),(1192,660),(1206,740),(1190,790),(1150,850),(1118,862)],np.int32)],False,(38,28,30,255),9,cv2.LINE_AA); save(g.astype('f4'),'body.png')
ap=[(640,610),(760,560),(880,600),(960,690),(1112,858),(1240,985),(1480,1165),(1560,1200),(1767,1400),(1767,1520),(1500,1520),(1430,1345),(1300,1310),(1200,1250),(1040,1150),(900,1050),(700,890),(610,760)]; w=q.copy(); w[...,3]*=poly((H,W),ap); w=w.astype(np.uint8).copy(); save(w.astype('f4'),'arm.png')
nl=poly((H,W),[(380,1640),(960,1700),(965,2010),(960,2300),(960,2909),(200,2909),(300,1700)]); fl=poly((H,W),[(960,1700),(1450,1640),(1767,2500),(1767,2909),(955,2909),(966,2020)])
tri=lambda v,lo,hi:lo+np.abs((v-lo)%(2*(hi-lo))-(hi-lo))
yy,xx=np.mgrid[0:H,0:W]
for n,z,r in(('legN.png',nl,((xx>845)&(yy<1960),620,840)),('legF.png',fl,((xx<1235)&(yy<2000),1245,1330))):      # where shorts and sash lay over the thigh: the skin beside it
    w=q.copy(); w[...,3]*=z*poly((H,W),[(470,1735),(W,1735),(W,H),(0,H),(0,2200),(470,2000)]); X=np.where(r[0],tri(xx,r[1],r[2]),xx).astype('f4'); Y=np.where(yy<1840,3680-yy,yy).astype('f4'); w[...,:3]=cv2.remap(w[...,:3],X,Y,cv2.INTER_LINEAR); save(w,n)
w=q.copy(); w[...,3]*=tail; save(w,'tail.png')
f=np.asarray(Image.open('assets/cut/hell3/fish_bat.png').convert('RGBA')).astype('f4'); h_,w_=f.shape[:2]; f[...,3]*=poly((h_,w_),[(712,160),(762,122),(802,84),(806,0),(1276,0),(1276,150),(1165,152),(1172,235),(1062,212),(1030,203),(990,222),(962,266),(930,246),(888,258),(858,322),(826,298),(792,308),(772,336),(752,250)]); lu=f[...,:3].mean(2,keepdims=True)/255; col=np.array([196,70,52.])*lu**1.25+np.array([14,8,12.]); w=np.dstack([col,f[...,3]])[:340,700:]; w=cv2.resize(w,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC); save(w,'wing.png',1)
for n,p in(('shinA','shinL'),('shinB','shinR')):      # without the pale edge
    w=np.asarray(Image.open(f'assets/cut/cast/vil_yellow/{p}.png').convert('RGBA')).astype('f4'); w=np.pad(w,((4,4),(4,4),(0,0))); k=cv2.erode((w[...,3]>128).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))).astype('f4'); w[...,3]=cv2.GaussianBlur(k,(0,0),1.)*255; save(w,n+'.png',1)
