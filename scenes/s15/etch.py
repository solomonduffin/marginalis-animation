"""s15: the painted sky and the etched paper of the hanging forms. python scenes/s15/etch.py -> assets/plates/s15/sky_strokes.jpg, etched.jpg
Sky: Herri met de Bles, Landscape with Saint John the Baptist (Cleveland, CC0): only its brush marks and clouds, the colour stays ours.
Etched paper: Piranesi, Villa of Maecenas and Temple of Apollo (Art Institute of Chicago, CC0): masonry and hatching, no lettering."""
import numpy as np,cv2,sys; from PIL import Image; Image.MAX_IMAGE_PIXELS=None; cv2.setNumThreads(4)
L='research/raw/'; S='assets/plates/s15/'
a=np.asarray(Image.open(L+'landscapes/bles_john_baptist_cleveland.jpg').convert('RGB').crop((3000,60,9000,880))).astype('f4')/255
h,w=a.shape[:2]; el=lambda k:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)); a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,el(9))      # the cracks of the panel go, the marks of the brush stay
big=cv2.morphologyEx(a,cv2.MORPH_CLOSE,el(41)); m=((big-a).mean(-1)>.13).astype('f4'); m=cv2.GaussianBlur(cv2.dilate(m,el(13)),(0,0),4)[...,None]; a=a*(1-m)+cv2.GaussianBlur(big,(0,0),9)*m; a=cv2.bilateralFilter(a,0,.03,2)      # and the birds: they would hang still
low=cv2.resize(cv2.resize(a,(w//500,max(2,h//500)),interpolation=cv2.INTER_AREA),(w,h),interpolation=cv2.INTER_CUBIC); fine=a-cv2.GaussianBlur(a,(0,0),14); mid=cv2.GaussianBlur(a,(0,0),14)-low; l=np.array([.3,.59,.11],'f4')
d=(fine@l)*2.6+(mid@l)*1.0; col=(mid-(mid@l)[...,None])*.35; o=np.clip(.5+d[...,None]*.62+col,0,1); o=np.concatenate([o,o[::-1]],0)        # mirrored upwards so that the top closes
cv2.imwrite(S+'sky_strokes.jpg',(o*255).astype('u1')[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,94]); print('sky',o.shape,o.mean((0,1)),o.std())
# four triangles, one per face of a form, in the quarters of a square: each filled with another piece of etched wall, dark contour, pale worn rim
P=np.asarray(Image.open(L+'architecture/ruin_piranesi_maecenas_vault.jpg').convert('L')).astype('f4')/255; Q=np.asarray(Image.open(L+'architecture/ruin_piranesi_apollo.jpg').convert('L')).astype('f4')/255
crops=[(P,(1180,980,1660,1560),1),(Q,(170,1330,560,1800),1),(P,(1040,180,1640,760),0),(P,(1180,980,1660,1560),1)]
N=2048; H=N//2; out=np.zeros((N,N,3),'f4'); rg=np.random.default_rng(3)
for k,(src,(x0,y0,x1,y1),_) in enumerate(crops):
    c=src[y0:y1,x0:x1]; c=cv2.resize(c,(int(c.shape[1]*1.5),int(c.shape[0]*1.5)),interpolation=cv2.INTER_CUBIC); t=np.tile(np.block([[c,c[:,::-1]],[c[::-1],c[::-1,::-1]]]),(2,2))[:H,:H]; g=cv2.GaussianBlur(t,(0,0),70); t=np.clip(.60+(t-g)*1.25+(g-g.mean())*.35,0,1)
    yy,xx=np.mgrid[0:H,0:H].astype('f4'); u=xx/H; v=yy/H                                   # apex at the bottom middle, base along the top
    wob=cv2.resize(rg.normal(0,1,(40,40)).astype('f4'),(H,H),interpolation=cv2.INTER_CUBIC)*2.2; e=np.minimum(np.minimum(u-v*.5,(1-v*.5)-u)*.894,v)*H+wob
    hat=.5+.5*np.sin((xx*.55+yy)*2*np.pi/11+wob*.6); t=t*(1-.26*np.clip(1-e/170,0,1)*(hat>.55)); ink=np.clip(1-np.abs(e-7)/4.,0,1); t=t*(1-.85*ink); t=np.where(e<3,np.maximum(t,.80),t)
    p=t[...,None]*np.array([1.,.985,.94],'f4')+(1-t[...,None])*np.array([.10,.115,.14],'f4'); out[(k//2)*H:(k//2+1)*H,(k%2)*H:(k%2+1)*H]=p
cv2.imwrite(S+'etched.jpg',(np.clip(out,0,1)*255).astype('u1')[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,95])
z=np.zeros((1024,2048,3),'u1'); z[:,:1024]=cv2.resize((np.clip(out,0,1)*255).astype('u1'),(1024,1024),interpolation=cv2.INTER_AREA); q=(o[:950,:3000]*255).astype('u1'); q=cv2.resize(q,(1024,324),interpolation=cv2.INTER_AREA); z[:324,1024:]=q; Image.fromarray(z).save(sys.argv[1])
