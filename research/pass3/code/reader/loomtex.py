"""The rewoven land: a round of the painted ground, every ring turned further than the one outside it, the horizon with its castles all round the rim with the sky outside; then really woven: warp and weft, one colour for every crossing."""
import cv2,numpy as np; from PIL import Image
Image.MAX_IMAGE_PIXELS=None; cv2.setNumThreads(4); W='out/check/reader/w/'; L=np.asarray(Image.open('assets/plates/s15/land2.jpg').convert('RGB'))
# ---- the bird's-eye picture behind everything (1920 x 1080 x 2)
X0,Y0,WW=600,1330,7000; HH=WW*9//16; bg=cv2.resize(L[Y0:Y0+HH,X0:X0+WW],(3840,2160),interpolation=cv2.INTER_AREA); Image.fromarray(bg).save(W+'loom_bg.jpg',quality=95)
PC=(480,850); PR=(330,172)            # the round that is taken out, in picture coordinates of 1920 x 1080: centre and half axes
N=4096; yy,xx=np.mgrid[0:N,0:N].astype('f4'); x=(xx+.5)/N*2-1; y=(yy+.5)/N*2-1; r=np.hypot(x,y); a=np.arctan2(y,x)
k=WW/1920.; tw=np.radians(235)*np.clip(1-r/.60,0,1)**1.0
q=a+tw; rr=r/.60; u=(X0+(PC[0]+PR[0]*rr*np.cos(q))*k).astype('f4'); v=(Y0+(PC[1]+PR[1]*rr*np.sin(q))*k).astype('f4'); land=cv2.remap(L,u,v,cv2.INTER_AREA if 0 else cv2.INTER_LINEAR)
B=L[1010:2860]; S=np.concatenate([B[:,900:6750],B[:,900:6750][:,::-1]],1)            # the horizon and its mirror: no seam
S=cv2.resize(S,None,fx=.52,fy=.52,interpolation=cv2.INTER_AREA); th=((a/(2*np.pi)+.13)%1.*S.shape[1]).astype('f4'); up=((1-(r-.52)/(.97-.52))*(S.shape[0]-1)).astype('f4'); ring=cv2.remap(S,th,up,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype('f4')
SK=np.concatenate([L[0:900],L[0:900][:,::-1]],1); SK=cv2.resize(SK,None,fx=.60,fy=.60,interpolation=cv2.INTER_AREA); sk=cv2.remap(SK,((a/(2*np.pi)+.4)%1.*SK.shape[1]).astype('f4'),((1-(r-.60)/(1.-.60))*(SK.shape[0]-1)).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype('f4'); sk=sk*np.array([.80,.88,1.02])*(1.05-.35*np.clip((r-.6)/.4,0,1))[...,None]
g=np.clip((r-.60)/.09,0,1)[...,None]; ring=ring*np.array([.80,.86,.92])*(1-g)+sk*g
rng=np.random.default_rng(3); ph=rng.random(6)*6.28; edge=.565+.012*sum(np.sin((3+2*i)*a+ph[i])/(1+.4*i) for i in range(6)); m=np.clip((r-edge)/.018,0,1)[...,None]; im=(land*(1-m)+ring*m).astype('f4')
sky=L[330:360,2000:6000].mean((0,1)); 
# things stand with their feet to the middle
def put(f,ang,rad,h,flip=0):
    global im
    p=np.asarray(Image.open(f).convert('RGBA')).astype('f4'); H,Wd=p.shape[:2]; s=h*N/2/H; c,q_=np.cos(ang),np.sin(ang); cx,cy=N/2+c*rad*N/2,N/2+q_*rad*N/2      # foot point; up = outward
    M=np.array([[-q_*s*(-1 if flip else 1),-c*s],[c*s*(-1 if flip else 1),-q_*s]]); o=np.array([cx,cy])-M@np.array([Wd/2,H*.97]); w=cv2.warpAffine(p,np.c_[M,o],(N,N),flags=cv2.INTER_AREA); al=w[...,3:]/255; im=im*(1-al)+w[...,:3]*al
K='assets/cut/s02/'; P='assets/plates/s02/'
for i,(f,ang,rad,h,fl) in enumerate([(P+'castle.png',-1.75,.535,.33,0),(P+'house_done.png',-.62,.53,.17,0),(P+'clump_a.png',.05,.55,.15,0),(K+'moathouse.png',.72,.54,.15,0),(P+'clump_b.png',1.45,.54,.20,0),(P+'patmos.png',2.35,.53,.27,0),(P+'clump_a.png',3.05,.55,.13,1),(K+'church_cliff.png',-2.62,.535,.24,0),(K+'tree_round.png',-1.12,.545,.12,0),(K+'tree_flora3.png',.38,.545,.14,0),(K+'tree_round.png',1.92,.55,.10,1),(K+'city.png',.02,.54,.20,0),(K+'spire.png',2.72,.54,.24,0),(P+'castle.png',1.02,.53,.24,1),(K+'tree_flora3.png',-2.28,.55,.14,1),(K+'tree_flora3.png',-.33,.55,.13,0),(K+'tree_patmos.png',1.72,.55,.13,0),(K+'church_cliff.png',-.05,.54,.0001,0),
    (K+'sheep1.png',-.9,.40,.045,0),(K+'sheep3.png',-.75,.42,.05,0),(K+'whitehorse.png',2.6,.40,.06,0),(K+'ploughman.png',1.1,.40,.075,0),(K+'tree_round.png',2.0,.36,.08,0),(K+'house.png',-2.2,.36,.08,0),(K+'tree_round.png',.3,.34,.07,0)]): put(f,ang,rad,h,fl)
# ---- weaving
rw=9.; rc=(r*N/2/rw); ri=np.floor(rc); circ=2*np.pi*np.maximum(ri+.5,1)*rw; dv=2**np.round(np.log2(np.maximum(circ/15.,8))); ac=(a/(2*np.pi)+.5)*dv; ai=np.floor(ac)
R_=(ri+.5)*rw; A_=((ai+.5)/dv-.5)*2*np.pi; im=np.clip(im,0,255); sm=cv2.blur(im,(9,9)); C=cv2.remap(sm,(N/2+R_*np.cos(A_)).astype('f4'),(N/2+R_*np.sin(A_)).astype('f4'),cv2.INTER_NEAREST)
fr,fa=rc-ri,ac-ai; over=((ri+ai)%2)<1; bulge=np.where(over,np.sin(np.pi*fr)**.6*(.72+.28*np.sin(np.pi*fa)),np.sin(np.pi*fr)**.5*(.45+.55*np.abs(np.cos(np.pi*fa))))
h_=np.sin(ri*12.9898+ai*78.233)*43758.5453; h_-=np.floor(h_); h2=np.sin(ri*3.17)*991.7; h2-=np.floor(h2)
C=C/255.; C=C*(.42+.72*bulge)[...,None]*(.90+.16*h_+.07*h2)[...,None]*1.10; C=np.clip((C-.5)*1.22+.5,0,1)
Image.fromarray((C*255).astype('u1')).save(W+'loom_disc.png')
# when each crossing is woven (0 middle .. 1 rim), in steps, and the bare warp
sw=np.sin(np.floor(ai/dv*96)*17.13)*4391.7; sw-=np.floor(sw); arr=np.clip((ri*rw/(N/2))*.93+.05*sw+.02*h_,0,1); warp=((np.abs(((a/(2*np.pi)+.5)*300)%1-.5)<np.clip(.0022/np.maximum(r,.05)*300/6.283,0,.4)))&(r<.995)
Image.fromarray(np.dstack([(arr*255).astype('u1'),(warp*255).astype('u1'),((r<.985)*255).astype('u1')])).save(W+'loom_arr.png')
# vellum round for the ground
g=np.asarray(Image.open('assets/plates/s15/land_back.jpg').convert('RGB').resize((2048,2048),Image.LANCZOS)).astype('f4')[:1500,:1500]; o=np.zeros((900,1500,4),'f4'); Y,X=np.mgrid[0:900,0:1500]; ax=np.arctan2((Y-450)/PR[1],(X-750)/PR[0]); el=np.hypot((X-750)/(PR[0]*2),(Y-450)/(PR[1]*2))*(1+.010*np.sin(ax*9)+.008*np.sin(ax*23+1)+.006*np.sin(ax*41+2)); al=np.clip((1-el)*160,0,1); o[...,:3]=g[:900]/g.mean((0,1))*np.array([.90,.835,.70])*255
sh=np.clip(1-(1-np.roll(el,(10,6),(0,1)))*9,0,1); o[...,:3]*=(1-.55*sh)[...,None]
src=cv2.resize(bg,(1920*2,1080*2))[PC[1]*2-450:PC[1]*2+450,max(0,PC[0]*2-750):PC[0]*2+750]; lum=src.mean(2).astype('f4'); lum=np.pad(lum,((0,0),(1500-lum.shape[1],0)),mode='edge') if lum.shape[1]<1500 else lum; hp=np.clip((cv2.GaussianBlur(lum,(0,0),5)-lum)/40,0,1); o[...,:3]*=(1-.30*hp)[...,None]; o[...,3]=al*255; Image.fromarray(np.clip(o,0,255).astype('u1')).save(W+'loom_hole.png')
p=np.hstack([cv2.resize((C*255).astype('u1'),(1080,1080),interpolation=cv2.INTER_AREA),cv2.resize(bg,(1920,1080))]); Image.fromarray(p).save('out/check/reader/q.jpg',quality=92)
