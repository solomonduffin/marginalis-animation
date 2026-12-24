"""foreground tree and branch in their own colours, turned soil, the page the dog steals. Run after bake5"""
from bakelib import *
P='assets/plates/s02/'; K='assets/cut/s02/'; SP=sys.argv[1]; W=set(sys.argv[2:]); on=lambda n: not W or n in W; rs=np.random.RandomState(12)
def nz(h,w,s,seed=0): r=np.random.RandomState(seed); n=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),s); return n/n.std()
if on('tree'):
    a=src(P+'frametree.png',(0,0,1292,1500)); h,w=a.shape[:2]; r,g,b=a[...,0],a[...,1],a[...,2]; yy,xx=np.arange(h)[:,None],np.arange(w)[None]
    leaf=np.clip((g*1.02-b-2)/12,0,1)*np.clip((190-g)/30,0,1); wood=poly(a.shape,[[0,20],[60,28],[150,110],[150,-9],[196,-9],[200,130],[330,40],[520,0],[620,20],[780,45],[880,95],[640,45],[470,62],[420,80],[300,290],[236,430],[236,700],[234,900],[243,1000],[246,1500],[191,1500],[186,1210],[178,1150],[176,1000],[170,900],[172,480],[164,250],[0,268],[0,250],[160,245],[158,170]],1.2)
    m=a[...,3]/255*np.maximum(leaf*(yy<560),wood)*(xx>15); m=specks(cv2.GaussianBlur(m.astype(np.float32),(0,0),.7),30); a=defringe(a,m,1.5); lf=np.clip((xx-26-np.maximum(0,yy-150)*.42-16*nz(h,w,7,21))/9,0,1); m=np.where((xx<164)&(yy<570),np.maximum(m*lf,np.minimum(m,wood*(yy<270))),m); m*=np.clip((yy-7)/3,0,1); a[...,3]=m*255
    can=a[:480,236:].copy(); can[...,3]*=np.clip((np.arange(can.shape[1])[None]+8*nz(480,can.shape[1],6,1)-14)/10,0,1)
    L=cv2.resize(can[:,::-1],None,fx=.72,fy=.84,interpolation=cv2.INTER_AREA); c=np.zeros((h,w+640,4),np.float32); c[:,640:]=a; q=L[34:]; X=640+186-q.shape[1]; q=q[:,max(0,-X):]; X=max(0,X); d=c[:q.shape[0],X:X+q.shape[1]]; al=q[...,3:]/255; bot=d.copy(); o=bot[...,3:]/255+al*(1-bot[...,3:]/255); d[...,:3]=(bot[...,:3]*bot[...,3:]/255+q[...,:3]*al*(1-bot[...,3:]/255))/np.maximum(o,1e-3); d[...,3:]=o*255
    def night(z,s=1.3): z=grade(z,(.60,.62,.50),.95,1.05,-6); z[...,3]=cv2.GaussianBlur(z[...,3],(0,0),s); z[...,:3]=cv2.GaussianBlur(z[...,:3],(0,0),s*.8); return z
    save(P+'near_tree.png',night(c))
    B=a[:330,430:].copy(); hh,ww=B.shape[:2]; B[...,3]*=np.clip((34+1.15*np.arange(ww)[None]+30*nz(hh,ww,7,22)-np.arange(hh)[:,None])/9,0,1); B=cv2.copyMakeBorder(B,260,260,60,60,cv2.BORDER_CONSTANT); M=cv2.getRotationMatrix2D((ww/2,hh/2+260),-17,1.); pm=B[...,3:]/255; Z=cv2.warpAffine(np.dstack([B[...,:3]*pm,B[...,3]]),M,(B.shape[1],B.shape[0])); Z[...,:3]*=255/np.maximum(Z[...,3:],1); save(P+'near_branch.png',night(Z))
if on('grass'):
    v=src(P+'verge.png'); v=grade(v,(.80,.86,.70),1.05,1.05); v[...,3]=cv2.GaussianBlur(v[...,3],(0,0),1.4); v[...,:3]=cv2.GaussianBlur(v[...,:3],(0,0),1.1); save(P+'near_grass.png',v)
if on('furrow'):
    h,w=110,1500; f=np.tile(src(P+'field2.png',(200,220,1700,330))[...,:3],1); y=np.arange(h)[:,None]; c=55+3*nz(1,w,40,3)[0][None]; d=y-c; tr=np.exp(-(d/11)**2); rg=np.exp(-((d+21)/10)**2)+np.exp(-((d-22)/11)**2)
    H=rg*(1+.55*nz(h,w,5,4)+.4*nz(h,w,2.6,5))-tr*1.5+.12*nz(h,w,3,6); gy,gx=np.gradient(cv2.GaussianBlur(H.astype(np.float32),(0,0),1.1)); sh=np.clip(1+2.6*(gy*.9+gx*.5),.35,1.7); base=f*.62+np.array([18,8,0]); o=base*sh[...,None]*(1-.55*np.clip(tr*1.2,0,1))[...,None]; m=np.clip((np.clip(rg*(1+.5*nz(h,w,6,7)),0,2)+tr*1.6-.28)/.25,0,1); m*=np.minimum(ramp(w,0,20),1)[None]; save(P+'furrow.png',np.clip(o,0,255),cv2.GaussianBlur(m.astype(np.float32),(0,0),.8))
if on('page'):
    b=src('assets/cut/cast/poet_rig/book.png'); M=cv2.getPerspectiveTransform(np.float32([[95,38],[166,10],[262,150],[180,184]]),np.float32([[6,6],[124,6],[124,170],[6,170]])); q=cv2.warpPerspective(b,M,(130,176),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); m=poly(q.shape,[[5,7],[60,4],[125,8],[122,60],[126,120],[121,170],[70,167],[8,171],[10,90]],.8); save(P+'page.png',grade(q,(1.04,1.03,1.0),1.,1.08,8),m)
look(SP+'/k10.jpg',*[P+n+'.png' for n in('near_tree','near_branch','near_grass','furrow','page')],H=700)
