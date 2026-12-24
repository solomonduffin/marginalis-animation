"""s17 the vellum: one continuous skin around the hero hole (Lucerne P 33, f. 27r, CC BY-NC, full-resolution detail), normalised and extended with its own margins.
World units: hole centre = (0,0). Plate covers x -1500..1000, y -760..760 at 1.56 px a unit.  -> assets/plates/s17/vellum.png (rgb + hole alpha), sdf.png, skin.png (tileable detail)"""
import numpy as np,cv2,os
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
O='assets/plates/s17/'; K=1.56; X0,X1,Y0,Y1=-1500,1000,-760,760; W,H=int((X1-X0)*K),int((Y1-Y0)*K)
G=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
def lowp(a,s): 
    k=max(1,int(s/8)); q=cv2.resize(a,None,fx=1/k,fy=1/k,interpolation=cv2.INTER_AREA); return cv2.resize(G(q,s/k),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC)
F=np.asarray(Image.open('research/raw/s17/hole_zhl_27r_foot.jpg').convert('RGB')).astype(np.float32)
Sd=np.asarray(Image.open('research/raw/s17/hole_zhl_27r_side.jpg').convert('RGB')).astype(np.float32)
# --- the hole
g=F.max(-1); sub=g[100:900,4400:5150]; m=(G(sub,1.2)<62).astype(np.uint8); n,l,st,ce=cv2.connectedComponentsWithStats(m); b=1+st[1:,4].argmax(); x,y,w,h,a=st[b]; cx,cy=4400+x+w/2,100+y+h/2; print('hole',w,h,'centre',cx,cy,'units',w/K,h/K)
hole=np.zeros(g.shape,np.uint8); hm=(l==b).astype(np.uint8); hm=cv2.morphologyEx(hm,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); hole[100:900,4400:5150]=hm
soft=np.clip((g-34)/46,0,1); near=cv2.dilate(hole,np.ones((25,25),np.uint8)); alpha=np.where(near>0,soft,1.); core=cv2.erode(hole,np.ones((7,7),np.uint8)); alpha[core>0]=0
# --- detail = scan / its own slow tone
def ratio(a,valid,s=150):
    v=valid.astype(np.float32); lo=lowp(a*v[...,None],s)/np.maximum(lowp(v,s),.02)[...,None]; return np.where(v[...,None]>.5,a/np.maximum(lo,20),1.)
fv=np.ones(g.shape); fv[near>0]=0; fv[:, :75]=0; fv[:,5540:]=0; fv[1088:]=0
fv[(near>0)&(cv2.dilate(hole,np.ones((3,3),np.uint8))==0)]=1
rF=ratio(F,fv.astype(np.uint8)); rF=np.where((alpha<.6)[...,None]&(near>0)[...,None],np.maximum(rF,.30),rF)
S2=cv2.rotate(Sd,cv2.ROTATE_90_CLOCKWISE)                    # 6700 x 1060
sv=np.ones(S2.shape[:2]); sg=S2.max(-1); 
# keep only the clean strip between the writing and the edge
sx0=0
P=np.zeros((H,W,3),np.float32); V=np.zeros((H,W),np.float32); WW=np.zeros((H,W),np.float32)
hx,hy=int(round(-X0*K)),int(round(-Y0*K))
def put(r,v,ox,oy,fe=90):
    """paste detail with a soft edge; blends keep the variance"""
    h,w=r.shape[:2]; x0,y0=max(0,ox),max(0,oy); x1,y1=min(W,ox+w),min(H,oy+h)
    if x1<=x0 or y1<=y0: return
    d=cv2.distanceTransform(np.pad((v>.5).astype(np.uint8),1),cv2.DIST_L2,5)[1:-1,1:-1]; k=np.clip(d/fe,0,1); k=k*k*(3-2*k); k=k[y0-oy:y1-oy,x0-ox:x1-ox]; q=r[y0-oy:y1-oy,x0-ox:x1-ox]-1; P[y0:y1,x0:x1]+=q*k[...,None]; V[y0:y1,x0:x1]+=k*k; WW[y0:y1,x0:x1]+=k
fvv=(fv>0)|(near>0); 
clean=F[:1088,75:3980]; cr=rF[:1088,75:3980].copy(); cv_=np.ones(clean.shape[:2])
for a,b,r_ in((3100-75,726,75),(2790-75,452,34),(2872-75,296,26),(2790-75,232,26),(2728-75,436,30),(160-75,420,30),(2080-75,5,30)):      # the few marks that would betray a repeat
    y0,y1,x0,x1=max(0,b-r_*2),min(1088,b+r_*2),max(0,a-r_*2),min(cr.shape[1],a+r_*2); yy_,xx_=np.mgrid[y0:y1,x0:x1]; k_=np.clip(1.6-np.hypot(yy_-b,xx_-a)/r_*.9,0,1)[...,None]; cr[y0:y1,x0:x1]=cr[y0:y1,x0:x1]*(1-k_)+cr[y0:y1,x0-420:x1-420]*k_ if x0>420 else cr[y0:y1,x0:x1]*(1-k_)+cr[y0:y1,x0+420:x1+420]*k_
band=rF[:1088]; put(band,fvv[:1088],int(hx-cx),int(hy-cy),fe=70)
top=cr[::-1]; put(top,cv_,int(hx-cx+75),int(hy-cy-1088+80)); put(top[:,::-1],cv_,int(hx-cx+75)-60+3600,int(hy-cy-1088+80))
put(top,cv_,int(hx-cx+75),int(hy-cy+1088-90)); put(top[:,::-1],cv_,int(hx-cx+75)+3500,int(hy-cy+1088-90)); put(cr,cv_,int(hx+5540-cx)-110,int(hy-cy))
R=1+P/np.sqrt(np.maximum(V,1e-3))[...,None]; R=np.where(V[...,None]<.02,1,R); print('uncovered',(V<.02).mean())
# --- slow tone: ivory with honey stains, from the scan's own tone and the shared page sheet
q=np.asarray(Image.open('assets/cut/page/vellum.png').convert('RGB')).astype(np.float32); q=q[700:2300,700:3400]; lo2=lowp(cv2.resize(q,(W//4,H//4),interpolation=cv2.INTER_AREA),14); lo2=lo2/np.median(lo2,axis=(0,1)); lo2=cv2.resize(lo2,(W,H),interpolation=cv2.INTER_CUBIC)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); d=np.hypot((xx-hx)/1.0,(yy-hy)/1.25)/K; halo=np.exp(-np.maximum(d-150,0)/95.)
base=np.array([236,223,193.],np.float32); stain=np.array([.93,.875,.78],np.float32); T=base*(1+(lo2-1)*.75)*(1-halo[...,None]*.55*(1-stain))
det=(R-1); lum=det.mean(-1,keepdims=True); im=T*(1+det*.55+lum*.55)
# --- ruling, brown lead, nearly gone. The Fool sits on one of these lines.
def noise(h,w,s,seed): r=np.random.default_rng(seed); k=max(1,int(s/3)); n=G(r.normal(size=(h//k+3,w//k+3)).astype(np.float32),max(.6,s/k)); n=(n-n.mean())/n.std(); return cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC)
L=np.zeros((H,W),np.float32)
for i in range(-9,8):
    yl=(212+i*92-Y0)*K; 
    if 0<yl<H: z=np.zeros((H,W),np.uint8); cv2.line(z,(0,int(yl*16)),(W*16,int((yl+4-(i%3)*3)*16)),255,2 if i else 3,cv2.LINE_AA,4); L=np.maximum(L,z/255.*(.95 if i==0 else .34))
for xl in(-1190,-1166,770,794): z=np.zeros((H,W),np.uint8); cv2.line(z,(int((xl-X0)*K*16),0),(int((xl-X0+3)*K*16),H*16),255,2,cv2.LINE_AA,4); L=np.maximum(L,z/255.*.5)
L*=np.clip(.62+.33*noise(H,W,7,11)+.28*noise(H,W,110,12),0,1)*np.clip((d-215)/60,0,1); L=G(L,.7); im*=1-L[...,None]*np.array([.24,.34,.40],np.float32)
A=np.ones((H,W),np.float32); ox,oy=int(hx-cx),int(hy-cy); x0,y0=max(0,ox),max(0,oy); x1,y1=min(W,ox+F.shape[1]),min(H,oy+1088); A[y0:y1,x0:x1]=alpha[y0-oy:y1-oy,x0-ox:x1-ox]
# the edge is not cut clean any more: it was torn, and has been worn since
r=np.random.default_rng(8); wx=noise(H,W,34,21)*5.5+noise(H,W,11,22)*2.6+noise(H,W,90,25)*7; wy=noise(H,W,34,23)*5.5+noise(H,W,11,24)*2.6+noise(H,W,90,26)*7; k=np.exp(-np.maximum(np.abs(d-0)*0+cv2.distanceTransform((A>.5).astype(np.uint8),cv2.DIST_L2,5)+cv2.distanceTransform((A<=.5).astype(np.uint8),cv2.DIST_L2,5),0)/26.)*(d<230); 
mx=(xx+wx*k).astype(np.float32); my=(yy+wy*k).astype(np.float32)
for (px_,py_,ang,ln,wd) in((-92,-128,222,62,9),(118,-62,-18,46,7),(62,138,38,54,8),(-108,60,168,34,6)):      # small rips running on into the skin: pull the hole outwards along a narrow tongue
    c_=np.array([px_*K+hx,py_*K+hy]); a_=np.radians(ang); t_=np.array([np.cos(a_),np.sin(a_)]); u=(xx-c_[0])*t_[0]+(yy-c_[1])*t_[1]; v=-(xx-c_[0])*t_[1]+(yy-c_[1])*t_[0]+noise(H,W,16,int(ln))*2.; q_=np.clip(1-np.maximum(u,0)/(ln*K),0,1); g_=np.exp(-(v/(wd*K*np.maximum(q_,.05)))**2)*np.clip((u+30)/30,0,1)*(q_>0); mx-=t_[0]*g_*np.maximum(u+14,0); my-=t_[1]*g_*np.maximum(u+14,0)
mx=mx.astype(np.float32); my=my.astype(np.float32); im=cv2.remap(im.astype(np.float32),mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); A=cv2.remap(A,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
out=np.dstack([im.clip(0,255),A*255]).astype(np.uint8); Image.fromarray(out).save(O+'vellum.png',compress_level=2)
inside=(A<.5).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(inside); big=(l==1+st[1:,4].argmax()).astype(np.uint8); sd=cv2.distanceTransform(1-big,cv2.DIST_L2,5)-cv2.distanceTransform(big,cv2.DIST_L2,5)
c,_=cv2.findContours(big,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(c,key=cv2.contourArea)[:,0].astype(np.float32); c=(c-[hx,hy])/K; np.save(O+'hole_contour.npy',c); print('contour',len(c),c.min(0),c.max(0))
s4=cv2.resize(sd,(W//3,H//3),interpolation=cv2.INTER_AREA)/K; enc=np.clip(s4/160*127.5+127.5,0,255); Image.fromarray(np.dstack([enc]*3+[np.full_like(enc,255)]).astype(np.uint8)).save(O+'sdf.png')
# --- detail as a mirrored tile for the long fall towards the dot
t=cr[20:1044,300:1324]-1; t=np.clip(1+t.mean(-1)*1.0,.5,1.5)*127.5; Image.fromarray(t.astype(np.uint8)).convert('RGBA').save(O+'skin.png')
v=Image.fromarray(np.where(out[...,3:]>127,out[...,:3],10).astype(np.uint8)); v.resize((1950,1185),Image.LANCZOS).save('out/frames/_s17/plate.jpg'); v.crop((hx-500,hy-480,hx+500,hy+480)).save('out/frames/_s17/plate_hole.jpg')
