"""Small props painted from scans: brush, dabs of red paint, the initial. python scenes/s19/props.py"""
import cv2,numpy as np
O='assets/cut/s19/'; r=np.random.default_rng(4)
def nz(h,w,s): return cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),s)*s*1.8
# paint: the vermilion of the Marotte's own stick
st=cv2.imread('assets/cut/fool/marotte/stick.png',-1); m=st[...,3]>250; red=np.median(st[m][:,:3],0)
for i in range(4):
    n=260; yy,xx=np.mgrid[-1:1:n*1j,-1:1:n*1j]; th=np.arctan2(yy,xx); R=.62+.07*np.sin(th*3+i)+.05*np.sin(th*5+i*2)+.03*np.sin(th*9); d=np.hypot(xx*(1+.15*(i%2)),yy)+.02*nz(n,n,6); a=np.clip((R-d)/.035,0,1); rim=np.clip(1-(R-d)/.12,0,1); c=red[None,None]*(1.02+.10*nz(n,n,12)-.32*rim)[...,None]; hl=np.exp(-((xx+.2)**2+(yy+.25)**2)/.05); c=c+hl[...,None]*np.array([40,50,60.]); cv2.imwrite(O+f'dab{i}.png',np.dstack([c.clip(0,255),a*255]).astype(np.uint8))
# brush: handle from the wood scan, hair, wet tip
w=cv2.imread('research/raw/book/table_wood_worn.jpg')[1000:1060,0:1200].astype(np.float32); W,H=900,90; b=np.zeros((H,W,4),np.float32); x=np.linspace(0,1,W); half=np.interp(x,[0,.10,.16,.24,.30,.5,1],[1,9,17,14,11,15,5]); y=np.arange(H)-H/2+.5; a=np.clip(half[None]-np.abs(y)[:,None],0,1); wd=cv2.resize(w,(W,H)); sh=1-.55*(y[:,None]/np.maximum(half[None],1))**2; c=wd*1.55*sh[...,None]
hair=x<.17; c[:,hair]=np.array([48,66,92.])*(sh[:,hair,None]*(.9+.2*np.sin(np.arange(H)*2.1)[:,None,None])); tip=x<.115; c[:,tip]=red*(sh[:,tip,None]*1.05); fer=(x>=.17)&(x<.25); c[:,fer]=np.array([95,170,205.])*sh[:,fer,None]*(.8+.3*(np.sin(x[fer]*260)>0))[None,:,None]; b[...,:3]=c; b[...,3]=a*255; cv2.imwrite(O+'brush.png',b.clip(0,255).astype(np.uint8))
# the initial: Douce 5 f.26v, its gold O cleared to make a window for the small thing from outside
i=cv2.imread('research/raw/drolleries/d5_f26v_ape_axe.jpg'); print(i.shape)
