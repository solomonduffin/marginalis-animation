"""His real left arm for the flower (docs/cast/FOOL.md, 01:24): the fitted sleeve with the gold cuff and the open hand of foreL_open.png, twice as large and re-inked, with the brass pin of armL.png at the shoulder.
arm2.png: sleeve, cuff, palm and fingers. thumb2.png: the thumb alone, laid over the stem. Same frame, 840 x 1440; the pin sits at (400,140), the stem crosses the palm at (396,1010)."""
import sys; sys.path[:0]=['scenes/s06','.']
import numpy as np,cv2; from PIL import Image,ImageDraw; from bake_paint import stroke,noise
O='assets/cut/s06/'; K='assets/cut/fool/motley/'
I=Image.open(K+'foreL_open.png').convert('RGBA'); a=np.asarray(I).astype(np.float32); p=a.copy(); p[...,:3]*=p[...,3:]/255; p=cv2.resize(p,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); al=p[...,3].clip(0,255); c=np.where(al[...,None]>2,p[...,:3]*255/np.maximum(al[...,None],2),0).clip(0,255); H,W=al.shape
al=np.clip((cv2.GaussianBlur(al,(0,0),1.2)-90)/60,0,1)*255; c=c+(c-cv2.GaussianBlur(c,(0,0),3.2))*1.5; yy,xx=np.mgrid[:H,:W].astype(np.float32)
hand=np.clip((yy-782)/6,0,1)[...,None]; L=c@np.array([.3,.59,.11],np.float32); lo=cv2.GaussianBlur(L,(0,0),14); ink=np.clip((lo-L-7)/26,0,1)[...,None]*hand; c=c*(1-.62*ink)+np.array([92,48,26],np.float32)*.62*ink      # the pen lines of the hand, darker again
c+=noise((H,W),1.1,3)[...,None]*4.5+noise((H,W),5,4)[...,None]*2.2
wrist=(yy>776)&(yy<812)&(xx>300)&(xx<440); pale=(c[...,2]>150)&wrist; m=cv2.GaussianBlur(cv2.dilate(pale.astype(np.uint8),np.ones((9,9))).astype(np.float32),(0,0),2)[...,None]*(yy>786)[...,None]; c=c*(1-m)+(np.array([222,172,128],np.float32)+noise((H,W),2,5)[...,None]*6)*m
full=np.dstack([c.clip(0,255),al])
def mask(P,b=1.5): g=Image.new('L',(W,H),0); ImageDraw.Draw(g).polygon([(2*x,2*y) for x,y in P],fill=255); return cv2.GaussianBlur(np.asarray(g).astype(np.float32)/255,(0,0),b)
T=[(214,418),(236,410),(262,440),(312,545),(308,592),(246,592),(239,520),(231,499),(214,470)]; t=full.copy(); t[...,3]*=mask(T,2.); root=np.clip(np.hypot(xx-2*216,yy-2*440)/2-14,0,14)/14; 
ang=24; M=cv2.getRotationMatrix2D((2*224,2*442),-ang,1.); q=t.copy(); q[...,:3]*=q[...,3:]/255; q=cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_CUBIC); ta=q[...,3].clip(0,255); q[...,:3]=np.where(ta[...,None]>2,q[...,:3]*255/np.maximum(ta[...,None],2),0); q[...,3]=ta; Image.fromarray(q.clip(0,255).astype(np.uint8)).save(O+'thumb2.png')
b=full.copy(); keep=1-mask([(236,404),(266,436),(320,545),(314,600),(247,600),(238,522),(233,500),(228,470),(229,430)],1.5); b[...,3]*=keep
stroke(b,[(2*x,2*y) for x,y in((224,402),(229,430),(230,470),(233,500),(238,522))],4.2,(96,52,28),seed=5,alpha=.9,dry=.2,hairs=4)
s=np.asarray(Image.open(K+'armL.png').convert('RGBA')).astype(np.float32); R=27; pin=s[82-R-2:82+R+3,265-R-2:265+R+3]; n=pin.shape[0]; pin=cv2.resize(pin,(n*2,n*2),interpolation=cv2.INTER_CUBIC); g=np.hypot(*np.mgrid[-n:n,-n:n]+.5); k=np.clip(2*R-3-g,0,1)[...,None]; y0,x0=140-n,400-n; D=b[y0:y0+2*n,x0:x0+2*n]; sh=np.clip(1-np.abs(g-2*R)/7,0,1)[...,None]*.5; D[...,:3]=D[...,:3]*(1-sh)+np.array([14,22,34])*sh; D[...,:3]=D[...,:3]*(1-k)+pin[...,:3].clip(0,255)*k; D[...,3]=np.maximum(D[...,3],k[...,0]*255)
Image.fromarray(b.clip(0,255).astype(np.uint8)).save(O+'arm2.png')
