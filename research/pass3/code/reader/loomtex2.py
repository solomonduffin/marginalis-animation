"""Second attempt. The rewoven land hangs in the sky like a round window and faces us; under it the painted land, seen from high up, whose colour is drawn off by the threads."""
import cv2,numpy as np; from PIL import Image
Image.MAX_IMAGE_PIXELS=None; cv2.setNumThreads(4); W='out/check/reader/w/'; L=np.asarray(Image.open('assets/plates/s15/land2.jpg').convert('RGB'))
rs=lambda a,w,h:cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA).astype('f4')
# ---- the picture behind, 3840 x 2160: deep sky, horizon at 690 of 1080, fields getting larger toward us
A,B=900,7100; sky=rs(L[0:900,A:B],3840,1420); hor=rs(L[1240:2700,900:6750],3840,958); F_=L[2760:7600,300:7900]; hs=hor.shape[0]; y0=740
bg=np.zeros((2160,3840,3),'f4'); g=np.linspace(0,1,1420)[:,None,None]; bg[:1420]=sky*(np.array([.30,.40,.62])*(1-g)+np.array([.80,.88,.96])*g)
yf=y0+hs-70; H=2160-yf; z=np.arange(H)/H; d=1/(1.0-.60*z); src=(d-d[0])/(d[-1]-d[0]); src=1-(1/(.42+.58*z)-1)/(1/.42-1)     # perspective: rows close up toward the horizon
mx=(np.arange(3840)-1920)[None]*(1.45-.75*z[:,None])*7600/3840/1.45+3800; my=np.repeat((src*4700)[:,None],3840,1); fld=cv2.remap(cv2.GaussianBlur(F_,(0,0),1.6),mx.astype('f4'),my.astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype('f4')
m=np.clip((np.arange(hs)-20)/420.,0,1)[:,None,None]; m=m*m*(3-2*m); bg[y0:y0+hs]=np.where(np.arange(y0,y0+hs)[:,None,None]<1420,bg[y0:y0+hs]*(1-m)+hor*m,hor); e=np.clip((np.arange(H)+0.)/70,0,1)[:,None,None]; lo=bg[yf:].copy(); lo[hs-(yf-y0):]=fld[hs-(yf-y0):]; bg[yf:]=lo*(1-e)+fld*e
clean=bg.copy()
# the ground gives up its colour: a broad pool of bare vellum, the drawing still in it
Y,X=np.mgrid[0:2160,0:3840].astype('f4'); CX,CY,RX,RY=2*800,2*935,2*560,2*88; an=np.arctan2((Y-CY)/RY,(X-CX)/RX); el=np.hypot((X-CX)/RX,(Y-CY)/RY)*(1+.02*np.sin(an*7)+.016*np.sin(an*17+1)+.013*np.sin(an*43+2)); al=np.clip((1-el)*90,0,1)[...,None]
v=np.asarray(Image.open('assets/plates/s15/land_back.jpg').convert('RGB').resize((3840,3840),Image.LANCZOS)).astype('f4')[600:2760]; v=v/v.mean((0,1))*np.array([.90,.835,.70])*255; lum=bg.mean(2); hp=np.clip((cv2.GaussianBlur(lum,(0,0),6)-lum)/38,0,1); v*=(1-.34*hp)[...,None]; v*=(1-.45*np.clip(1-(1-np.roll(el,(14,8),(0,1)))*10,0,1))[...,None]; bg=bg*(1-al)+v*al
sh=np.exp(-(((X-2*1130)/(2*560))**2+((Y-2*930)/(2*110))**2)**1.5); bg*=(1-.38*sh)[...,None]             # the shadow of the round on the land
Image.fromarray(np.clip(bg,0,255).astype('u1')).save(W+'loom2_bg.jpg',quality=95); Image.fromarray(np.clip(clean,0,255).astype('u1')).save(W+'loom2_clean.jpg',quality=95)
# ---- the round
N=4096; yy,xx=np.mgrid[0:N,0:N].astype('f4'); x=(xx+.5)/N*2-1; y=(yy+.5)/N*2-1; r=np.hypot(x,y); a=np.arctan2(y,x); ph=np.random.default_rng(3).random(6)*6.28; G=.63
q=a+np.radians(150)*np.clip(1-r/G,0,1); rr=r/G; land=cv2.remap(L,(3550+1750*rr*np.cos(q)).astype('f4'),(4750+1750*rr*np.sin(q)).astype('f4'),cv2.INTER_LINEAR).astype('f4')
SK=np.concatenate([L[0:900],L[0:900][:,::-1]],1); SK=cv2.resize(SK,None,fx=.60,fy=.60,interpolation=cv2.INTER_AREA); sk=cv2.remap(SK,((a/(2*np.pi)+.4)%1.*SK.shape[1]).astype('f4'),((1-(r-G)/(1.-G))*(SK.shape[0]-1)).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype('f4'); sk*=(np.array([1.05,1.02,.96])*(1-.0)-np.clip((r-G)/(1-G),0,1)[...,None]*np.array([.55,.42,.16]))
edge=G+.010*sum(np.sin((3+2*i)*a+ph[i])/(1+.4*i) for i in range(6)); m=np.clip((r-edge)/.006,0,1)[...,None]; im=land*(1-m)+sk*m; im*=(1-.30*np.exp(-((r-edge)/.02)**2)*(r<edge))[...,None]; TM=np.zeros((N,N),'f4')
def put(f,ang,rad,h,flip=0):
    global im,TM
    p=np.asarray(Image.open(f).convert('RGBA')).astype('f4'); H_,Wd=p.shape[:2]; s=h*N/2/H_; c,q_=np.cos(ang),np.sin(ang); cx,cy=N/2+c*rad*N/2,N/2+q_*rad*N/2; e=-1 if flip else 1
    if s<.5: p=cv2.resize(p,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); H_,Wd=p.shape[:2]; s=1.
    M=np.array([[-q_*s*e,-c*s],[c*s*e,-q_*s]]); o=np.array([cx,cy])-M@np.array([Wd/2,H_*.97]); T=np.c_[M,o]; w=cv2.warpAffine(p,T,(N,N),flags=cv2.INTER_LINEAR); al=w[...,3:]/255; sh=cv2.GaussianBlur(np.roll(al[...,0],(14,14),(0,1)),(0,0),12)[...,None]*.35; im=im*(1-sh*(1-al)); im=im*(1-al)+w[...,:3]*al; TM=np.maximum(TM*(1-al[...,0]*0),al[...,0])
K='assets/cut/s02/'; P='assets/plates/s02/'
for q_ in [(P+'castle.png',-1.62,.60,.36,0),(K+'tree_round.png',-1.20,.61,.13,0),(P+'house_done.png',-.80,.60,.19,0),(K+'tree_flora3.png',-.42,.61,.19,0),(P+'clump_a.png',.0,.62,.17,0),(K+'moathouse.png',.48,.60,.19,0),(K+'tree_round.png',.86,.61,.13,1),(P+'patmos.png',1.35,.60,.29,0),(K+'tree_flora3.png',1.85,.61,.18,1),(K+'church_cliff.png',2.35,.60,.28,0),(P+'clump_b.png',2.92,.61,.20,0),(K+'tree_round.png',-2.86,.61,.13,0),(K+'house.png',-2.50,.61,.13,0),(K+'tree_flora3.png',-2.14,.61,.17,0),
    (K+'sheep1.png',-.55,.42,.062,0),(K+'sheep3.png',-.38,.45,.066,0),(K+'whitehorse.png',2.7,.44,.085,0),(K+'ploughman.png',.75,.45,.10,0),(K+'tree_round.png',1.75,.42,.10,0),(K+'tree_round.png',-1.5,.36,.09,0),(K+'house.png',-2.6,.38,.10,0),(K+'tree_round.png',.2,.30,.08,0)]: put(*q_)
rw=17.; rc=r*N/2/rw; ri=np.floor(rc); circ=2*np.pi*np.maximum(ri+.5,1)*rw; dv=2**np.round(np.log2(np.maximum(circ/20.,8))); ac=(a/(2*np.pi)+.5)*dv; ai=np.floor(ac); R_=(ri+.5)*rw; A_=((ai+.5)/dv-.5)*2*np.pi; im=np.clip(im,0,255).astype('f4'); sm=cv2.blur(im,(11,11)); C=cv2.remap(sm,(N/2+R_*np.cos(A_)).astype('f4'),(N/2+R_*np.sin(A_)).astype('f4'),cv2.INTER_NEAREST)
fr,fa=rc-ri,ac-ai; over=((ri+ai)%2)<1; bulge=np.where(over,np.sin(np.pi*fr)**.6*(.72+.28*np.sin(np.pi*fa)),np.sin(np.pi*fr)**.5*(.45+.55*np.abs(np.cos(np.pi*fa)))); h_=np.sin(ri*12.9898+ai*78.233)*43758.5453; h_-=np.floor(h_); h2=np.sin(ri*3.17)*991.7; h2-=np.floor(h2)
t=(cv2.GaussianBlur(TM,(0,0),3)*.75)[...,None]; C=(C*(1-t)+im*t)/255.; C=C*(.50+.66*bulge)[...,None]*(.92+.13*h_+.06*h2)[...,None]*1.06; C=np.clip((C-.5)*1.12+.5,0,1); Image.fromarray((C*255).astype('u1')).save(W+'loom2_disc.png')
sw=np.sin(np.floor(ai/dv*64)*17.13)*4391.7; sw-=np.floor(sw); arr=np.clip((ri*rw/(N/2))*.93+.05*sw+.02*h_,0,1); warp=((np.abs(((a/(2*np.pi)+.5)*192)%1-.5)<np.clip(.0030/np.maximum(r,.05)*192/6.283,0,.4)))&(r<.995); Image.fromarray(np.dstack([(arr*255).astype('u1'),(warp*255).astype('u1'),((r<.985)*255).astype('u1')])).save(W+'loom2_arr.png')
Image.fromarray(np.hstack([cv2.resize((C*255).astype('u1'),(1080,1080),interpolation=cv2.INTER_AREA),cv2.resize(np.clip(bg,0,255).astype('u1'),(1920,1080),interpolation=cv2.INTER_AREA)])).save('out/check/reader/q.jpg',quality=92)
