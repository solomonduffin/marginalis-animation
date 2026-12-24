"""s18 props: polyhedra as fruit (Jamnitzer 1568, coloured like an illuminator would), pyramids as birdhouses, playing cards, washing. Run once."""
import cv2,numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
O='assets/cut/s18/'; R=np.random.default_rng(5)
def nz(h,w,s): n=cv2.GaussianBlur(R.normal(0,1,(h,w)).astype(np.float32),(0,0),s); return n/n.std()
def save(f,a,h):
    a=a.astype(np.float32); a[...,:3]*=a[...,3:]/255; s=h/a.shape[0]; a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); a[...,:3]/=np.maximum(a[...,3:],1)/255; Image.fromarray(a.clip(0,255).astype(np.uint8)).save(O+f)
def rim(a,px,col=(224,208,172)):
    al=a[...,3].astype(np.float32)/255; k=int(px*2+1); d=cv2.GaussianBlur(cv2.dilate(al,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))),(0,0),px*.35); d=np.clip(d*1.4-.2,0,1); o=a.astype(np.float32).copy(); o[...,:3]=np.array(col)*(1-al[...,None])+o[...,:3]*al[...,None]; o[...,3]=np.maximum(d,al)*255; return o
S=dict(
 a=('_so5',(928,468),[(1150,480),(1240,520),(1290,570),(1302,650),(1354,687),(1306,783),(1235,869),(1141,907),(1062,862),(1018,838),(1018,772),(936,698),(1002,549),(1030,570)],(150,24,22),(246,150,110)),
 b=('_so6',(1388,468),[(1610,484),(1662,575),(1690,553),(1739,571),(1739,628),(1757,628),(1757,678),(1817,713),(1743,750),(1743,841),(1660,839),(1610,907),(1568,857),(1524,857),(1524,820),(1484,819),(1484,774),(1461,772),(1461,706),(1413,684),(1461,656),(1486,638),(1484,569),(1562,566)],(20,42,110),(160,200,240)),
 c=('_so4',(468,468),[(688,503),(738,575),(766,549),(839,551),(836,652),(879,703),(836,732),(828,806),(786,812),(780,863),(735,850),(697,887),(676,845),(612,853),(539,851),(539,773),(572,716),(508,688),(539,666),(537,597),(590,575),(588,543),(660,556)],(120,70,10),(250,214,110)),
 d=('_so0',(928,8),[(1160,22),(1215,38),(1282,66),(1310,112),(1338,162),(1346,190),(1338,250),(1325,318),(1300,372),(1245,424),(1200,438),(1130,436),(1060,418),(1000,380),(962,332),(944,262),(946,190),(968,136),(1010,84),(1080,40)],(14,62,48),(170,220,170)),
 e=('_so2',(1848,8),[(2064,22),(2100,70),(2145,45),(2200,110),(2226,170),(2251,180),(2244,240),(2255,270),(2226,335),(2205,383),(2160,397),(2130,427),(2050,418),(1955,386),(1960,335),(1895,305),(1880,195),(1925,150),(1925,75),(2010,58)],(96,30,90),(240,180,215)))
for k,(f,o,P,c0,c1) in S.items():
    im=np.asarray(Image.open(O+f+'.png').convert('RGBA')).astype(np.float32); s=444/max(im.shape[:2]); P=(np.array(P,float)-o)/s; m=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(P*16)],255,cv2.LINE_AA,4)
    l=im[...,:3].mean(-1)/235; g=cv2.GaussianBlur(l,(0,0),14); u=np.clip(l*.62+g*.42,0,1)[...,None]; n=nz(*m.shape,60)[...,None]*.05
    c=np.array(c0,float)*(1-u)+np.array(c1,float)*u; ink=np.clip((.50-l)/.34,0,1)[...,None]; c=c*(1+n)*(1-ink*.62); a=np.dstack([c,m.astype(np.float32)]); x,y,w,h=cv2.boundingRect(m); a=np.pad(a[y:y+h,x:x+w],((60,60),(60,60),(0,0))); a=rim(a,16); save(f'fruit_{k}.png',a,360)
# ---------------------------------------------------------------- the ships of scene 15, pensioned off: bone and dusty blue, a round door, a perch
sk=np.asarray(Image.open('assets/cut/page/vellum.png').convert('RGB')).astype(np.float32); ha=np.asarray(Image.open(O+'_so5.png').convert('L')).astype(np.float32)/235
for i,(ap,l,mid,r,ca,cb) in enumerate((((330,20),(30,560),(400,640),(620,520),(232,220,196),(104,122,140)),((300,16),(24,600),(250,668),(590,560),(222,204,178),(88,104,126)),((350,30),(40,540),(470,628),(640,500),(236,226,206),(120,132,142)))):
    H,W=700,660; A=np.zeros((H,W,4),np.float32); t=cv2.resize(sk[500:1200,900:1560],(W,H))/np.array([228,215,186.]); 
    for face,c,hx in(((ap,l,mid),ca,.12),((ap,mid,r),cb,.45)):
        m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32(np.array(face)*16)],255,cv2.LINE_AA,4); yy,xx=np.mgrid[0:H,0:W]; sh=1.06-.22*(yy/H); hat=(.5+.5*np.sin((yy+.35*xx)*(.55)+nz(H,W,9)*1.2))**3; q=np.array(c,float)*t*sh[...,None]*(1-hx*hat*(.4+.6*(yy/H)))[...,None]*(1+.05*nz(H,W,3))[...,None]; b=(m/255.)[...,None]; A[...,:3]=A[...,:3]*(1-b)+q*b; A[...,3]=np.maximum(A[...,3],m)
    for p,q in((ap,l),(l,mid),(mid,r),(r,ap),(ap,mid)): cv2.line(A,p,q,(52,38,32,255),7,cv2.LINE_AA)
    cx,cy=int((ap[0]+l[0]+mid[0])/3+14),int((ap[1]+l[1]+mid[1])/3+30); cv2.ellipse(A,(cx,cy),(70,82),-4,0,360,(120,92,60,255),-1,cv2.LINE_AA); cv2.ellipse(A,(cx+5,cy+4),(60,72),-4,0,360,(30,20,24,255),-1,cv2.LINE_AA)
    cv2.line(A,(cx+4,cy+112),(cx-46,cy+140),(70,42,24,255),17,cv2.LINE_AA); cv2.line(A,(cx+2,cy+109),(cx-46,cy+136),(170,116,66,255),8,cv2.LINE_AA); A=np.pad(A,((40,40),(40,40),(0,0))); save(f'house{i}.png',rim(A,11),400)
# ---------------------------------------------------------------- real cards of 1475
for i,f in enumerate(('king_collars','queen_nooses','knave_horns','queen_tethers','king_horns')):
    im=np.asarray(Image.open(f'research/raw/fool/cloisters_{f}.jpg').convert('RGB')).astype(np.float32); m=(cv2.GaussianBlur(im.mean(-1),(0,0),6)>60).astype(np.uint8); n,lb,st,_=cv2.connectedComponentsWithStats(m); j=1+st[1:,4].argmax(); c=(lb==j).astype(np.uint8); ct=max(cv2.findContours(c,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len); c=cv2.fillPoly(np.zeros_like(c),[ct],1); c=cv2.erode(c,np.ones((9,9),np.uint8)); x,y,w,h=cv2.boundingRect(c); a=np.dstack([im*1.06,cv2.GaussianBlur(c*255.,(0,0),2)])[y:y+h,x:x+w]; save(f'card{i}.png',a,300)
a=cv2.imread(O+'card0.png',-1).astype(np.float32); h,w=a.shape[:2]; yy,xx=np.mgrid[0:h,0:w]; pat=(((xx+yy)//13+(xx-yy)//13)%2)[...,None]; b=np.where(pat>0,np.array([40,44,150.]),np.array([60,66,190.]))*(1+.06*nz(h,w,2))[...,None]; e=cv2.erode((a[...,3]>128).astype(np.uint8),np.ones((15,15),np.uint8))[...,None]; a[...,:3]=a[...,:3].clip(200,232)*(1-e)*np.array([.82,.93,1.])+b*e; cv2.imwrite(O+'cardback.png',a.clip(0,255).astype(np.uint8))
# ---------------------------------------------------------------- washing: a blue sheet from the demon's own basket, robe and crown smaller
bs=np.asarray(Image.open('assets/cut/cast/basket.png').convert('RGBA')).astype(np.float32); c=cv2.resize(bs[20:120,140:380],(420,300),interpolation=cv2.INTER_CUBIC); H,W=300,300; q=c[:, 60:360].copy(); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32([(12,8),(288,12),(280,150),(290,262),(214,250),(150,276),(80,254),(14,270),(24,140)])],255,cv2.LINE_AA); fold=1+.16*np.sin(np.mgrid[0:H,0:W][1]*.085+.6*np.sin(np.mgrid[0:H,0:W][0]*.02)); base=np.array([44,122,158.])*(.82+.36*(q[...,:3].mean(-1,keepdims=True)/140-.5))*fold[...,None]*(1+.05*nz(H,W,2))[...,None]; e=cv2.erode(m,np.ones((9,9),np.uint8))[...,None]/255.; base=base*(.45+.55*e); save('sheet.png',rim(np.dstack([base,m.astype(np.float32)]),4),300)
Image.open('assets/cut/fool/motley/robe.png').resize((314,642),Image.LANCZOS).crop((0,0,314,560)).save(O+'robe_s.png')
import glob
fs=sorted(glob.glob(O+'fruit_*.png')+glob.glob(O+'house*.png')+glob.glob(O+'card*.png')+[O+'sheet.png',O+'robe_s.png']); X=Image.new('RGB',(6*250,3*260),(222,208,178))
for i,f in enumerate(fs): im=Image.open(f).convert('RGBA'); im.thumbnail((240,250)); X.paste(im,((i%6)*250,(i//6)*260),im)
X.save('C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/p2.jpg')
