"""Round 1 of repairs, 24 Dec 13:10. Run from the project root, then build/fold.py.
head_b.png: his head without the white sliver of paper beside the goatee. hand_offer.png: her open hand without panel cracks and with a clean lower edge (original: assets/cut/_inputs/s13/offer)."""
import numpy as np,cv2
from PIL import Image,ImageDraw
def soft(size,poly,s): m=Image.new('L',size,0); ImageDraw.Draw(m).polygon(poly,fill=255); return cv2.GaussianBlur(np.asarray(m).astype(np.float32)/255,(0,0),s)
h=np.asarray(Image.open('assets/cut/fool/motley/head.png').convert('RGBA')).astype(np.float32); f=lambda P:[(60+x/2,1000+y/2) for x,y in P]
m=soft((h.shape[1],h.shape[0]),f([(210,170),(300,176),(380,186),(470,176),(498,172),(512,215),(548,290),(520,300),(420,336),(352,366),(200,350)]),1.); h[...,3]*=1-m; Image.fromarray(h.astype(np.uint8),'RGBA').save('assets/cut/s13/fool13v3/head_b.png')
B='assets/cut/_inputs/s13/offer/'; D='assets/cut/s13/parts/'
im=np.asarray(Image.open(B+'hand_offer.png').convert('RGBA')).copy(); a0=im[...,3].astype(np.float32); K=4
big=cv2.resize(im[...,:3],None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC); g=cv2.cvtColor(big,cv2.COLOR_RGB2GRAY); bh=cv2.morphologyEx(g,cv2.MORPH_BLACKHAT,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)))
A=cv2.resize(a0,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC); inn=cv2.erode((A>200).astype(np.uint8),np.ones((13,13),np.uint8)); mk=((bh>16)&(inn>0)).astype(np.uint8); k,l,s,_=cv2.connectedComponentsWithStats(mk,connectivity=8); mk=np.isin(l,[i for i in range(1,k) if s[i,4]>25]).astype(np.uint8)
H,W=g.shape; yy,xx=np.mgrid[:H,:W]; fingers=(xx<88*K)&(yy>20*K)&(yy<105*K) # the lines between the fingers are drawing, not cracks: only the black ones go
mk[(fingers)&(bh<46)]=0; mk=cv2.dilate(mk,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
low=((yy>104*K)&(g<118)&(A>30)).astype(np.uint8); mk|=cv2.dilate(low,np.ones((7,7),np.uint8)) # the dark crust along the lower edge
o=cv2.inpaint(big,mk,9,cv2.INPAINT_TELEA).astype(np.float32); hi=big.astype(np.float32)-cv2.GaussianBlur(big.astype(np.float32),(0,0),7); hi=np.roll(np.roll(hi,40,0),36,1); w=cv2.GaussianBlur(mk.astype(np.float32),(0,0),3)[...,None]; o=o+np.clip(hi,-14,14)*.6*w
# edge: smoother, and its lower side cut back a little; a painted shade under the hand
e=cv2.GaussianBlur((A>128).astype(np.float32),(0,0),9); cut=.5+.10*np.clip((yy-100*K)/(14.*K),0,1); al=np.clip((e-cut)*9+.5,0,1); sh=np.clip((yy-(96+.02*xx/K)*K)/(26.*K),0,1)[...,None]; o=o*(1-sh*np.array([.16,.24,.30]))
o=np.concatenate([np.clip(o,0,255),al[...,None]*255],-1); o[...,:3]*=o[...,3:]/255; o=cv2.resize(o,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_AREA); o[...,:3]/=np.maximum(o[...,3:]/255,1e-3); Image.fromarray(np.clip(o,0,255).astype(np.uint8),'RGBA').save(D+'hand_offer.png')
