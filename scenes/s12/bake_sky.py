"""plates from the painting's own ground: the slate blue sky, its hatched rim, the gold rays; plus the tower."""
import os,cv2,math; import numpy as np; cv2.setNumThreads(4)
O='assets/plates/s12/'; os.makedirs(O,exist_ok=True); R=np.random.default_rng(5)
im=cv2.imread('research/raw/asia/vishvarupa_mia.jpg').astype(np.float32)
# ---- blue ground: overlapping real patches, low tones evened out
PT=[(1060,1380,420,480),(4600,1000,600,650),(1720,1000,330,700),(4780,1300,520,560),(1050,4330,360,380),(4420,900,420,520)]
ps=[]
for x,y,w,h in PT:
    p=np.clip(im[y:y+h,x:x+w],0,150); p=p-cv2.GaussianBlur(p,(0,0),60); p=cv2.resize(p,None,fx=.55,fy=.55,interpolation=cv2.INTER_AREA); ps+=[p,p[:,::-1],p[::-1]]
W,H=2560,1500; acc=np.zeros((H,W,3),np.float32); w2=np.zeros((H,W,1),np.float32)
for i in range(420):
    p=ps[R.integers(len(ps))]; h,w=p.shape[:2]; x,y=int(R.integers(-w//2,W-w//2)),int(R.integers(-h//2,H-h//2)); yy,xx=np.mgrid[0:h,0:w]; m=np.clip(np.minimum(np.minimum(xx,w-xx)/(w*.3),np.minimum(yy,h-yy)/(h*.3)),0,1).astype(np.float32); m=(m*m*(3-2*m))[...,None]
    X0,Y0,X1,Y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h); 
    if X1<=X0 or Y1<=Y0: continue
    a=m[Y0-y:Y1-y,X0-x:X1-x]; acc[Y0:Y1,X0:X1]=acc[Y0:Y1,X0:X1]*np.sqrt(1-a*a*.999)+p[Y0-y:Y1-y,X0-x:X1-x]*a
base=np.array([122,110,84],np.float32); lo=cv2.GaussianBlur(R.normal(0,1,(H,W)).astype(np.float32),(0,0),110); lo/=lo.std(); sky=base*(1+.055*lo[...,None])+acc*1.25
cv2.imwrite(O+'blue.jpg',np.clip(sky,0,255),[1,93])
# ---- hatched rim, straightened from the right side of the painting (rows 1900..4300), dark line on the outside
ys=np.arange(1700,4300); col=[]
strip=im[1700:4300,5380:5600]; cx=np.interp(ys,[1700,2200,2700,3200,3700,4300],[5505,5538,5555,5550,5540,5470]); mapx=(cx[:,None]-150+np.arange(190)[None]).astype(np.float32); mapy=np.repeat(ys[:,None],190,1).astype(np.float32); s=cv2.remap(im,mapx,mapy,cv2.INTER_LINEAR); lum=s.mean(2); ref=cv2.GaussianBlur(lum,(0,0),40); al=np.clip((ref-6-lum)/38,0,1); 
cv2.imwrite(O+'rim_strip.png',np.dstack([s*.8,al*255]).clip(0,255).astype(np.uint8)); cv2.imwrite(O+'_rim_look.jpg',np.vstack([s[:1200].transpose(1,0,2),np.repeat((al[:1200]*255)[...,None],3,2).transpose(1,0,2)]))
# ---- gold rays: three rings of hand-laid tapering strokes
def rays(n,r0,r1,wd,seed,size=2200,wav=.0):
    q=np.random.default_rng(seed); ss=2; a=np.zeros((size,size),np.float32); c=size/2; sh=np.zeros((size,size),np.float32)
    for i in range(n):
        th=2*math.pi*(i+q.normal(0,.05))/n; b=r1*(1-(.16 if i%2 else 0)+q.normal(0,.012)); a0=r0*(1+q.normal(0,.01)); N=28; u=np.linspace(0,1,N); r=a0+(b-a0)*u; an=th+wav*np.sin(u*math.pi*2.6)*.016*u; w=wd*(1-u)**.7*(1+.12*np.sin(u*9+i))*(r/r1*.6+.4)+.7; x=c+r*np.cos(an); y=c+r*np.sin(an); nx,ny=-np.sin(an),np.cos(an); P=np.concatenate([np.stack([x+nx*w,y+ny*w],1),np.stack([x-nx*w,y-ny*w],1)[::-1]]); l=.72+.28*q.uniform(); cv2.fillPoly(a,[np.round(P*8).astype(np.int32)],float(l),cv2.LINE_AA,3)
    return a
mott=cv2.GaussianBlur(R.normal(0,1,(2200,2200)).astype(np.float32),(0,0),14); mott/=mott.std(); fine=cv2.GaussianBlur(R.normal(0,1,(2200,2200)).astype(np.float32),(0,0),1.3); fine/=fine.std()
for k,(n,r0,r1,wd,wav) in enumerate([(112,300,790,5.0,0.),(112,560,980,5.6,1.),(224,800,1095,3.0,0.)]):
    a=rays(n,r0,r1,wd,k+1,wav=wav); l=np.clip(a*(.86+.10*mott+.10*fine),0,1.1); wear=np.clip(1.08-.35*np.clip(fine*.6+mott*.5-1.,0,1.5),0,1); alpha=np.clip(a*1.4,0,1)*wear; rgb=np.dstack([62*l,158*l,222*l]); cv2.imwrite(O+f'rays{k}.png',np.dstack([rgb,alpha*255]).clip(0,255).astype(np.uint8))
# ---- tower: storeys of the Weltchronik tower stacked, crown course without the masons
t=cv2.imread('research/raw/architecture/babel_weltchronik_tall.jpg'); t=t[120:1850,60:640]
cv2.imwrite(O+'_tw_src.png',t)
# ---- the dome: the blue ground cut as a great arch with the painted hatched rim along its edge
W,H=2800,1560; b=cv2.resize(cv2.imread(O+'blue.jpg'),(W,H)).astype(np.float32); y,x=np.mgrid[0:H,0:W].astype(np.float32); rx,ry,n=1390.,1550.,2.4; X=(x-W/2)/rx; Y=(H-y)/ry; rho=(np.abs(X)**n+np.abs(Y)**n)**(1/n); g=np.hypot(np.gradient(rho,axis=0),np.gradient(rho,axis=1)); d=(1-rho)/np.maximum(g,1e-5) # pixels inside the edge
th=np.arctan2(Y,X); s_=th*1450.; st=cv2.imread(O+'rim_strip.png',-1).astype(np.float32); k=.62; u=(150-(d-9)/k).astype(np.float32); v=np.mod(s_/k,2400.).astype(np.float32); q=cv2.remap(st,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)); fade=np.clip(u/50,0,1); a=(q[...,3]/255*fade)[...,None]; b=b*(1-.12*np.clip(1-d/260,0,1)[...,None]); b=b*(1-a*.9)+np.array([48,40,30],np.float32)*a*.9
gl=np.exp(-((d-4)/2.2)**2)[...,None]*(.85+.15*np.sin(s_*.21))[...,None]; b=b*(1-gl)+np.array([70,165,228],np.float32)*gl; al=np.clip(d,0,1); cv2.imwrite(O+'dome.png',np.dstack([b,al*255]).clip(0,255).astype(np.uint8))
# ---- blank backs of the folded book
for i in range(5):
    p=cv2.imread(f'assets/cut/cast/screenfold/p{i}.png',-1).astype(np.float32); c=np.array([172,201,217],np.float32); l=cv2.GaussianBlur(p[...,:3],(0,0),1.2)[:,::-1]; o=c*(1+.0*l)+ (l-l.mean((0,1)))*.10; o+=R.normal(0,2.2,o.shape[:2])[...,None]; o+=cv2.GaussianBlur(R.normal(0,1,o.shape[:2]).astype(np.float32),(0,0),40)[...,None]*180; cv2.imwrite(f'assets/cut/s12/back{i}.png',np.dstack([o,p[...,3]]).clip(0,255).astype(np.uint8))
print('ok')
