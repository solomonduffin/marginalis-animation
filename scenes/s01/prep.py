"""Textures for the 3D book, from real scans. python scenes/s01/prep.py"""
import cv2,numpy as np,os
B='research/raw/book/'; O='assets/plates/s01/'
def rd(n): return cv2.imread(B+n+'.jpg').astype(np.float32)/255
def sv(n,a,q=94): cv2.imwrite(O+n,(np.clip(np.nan_to_num(a),0,1)*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,q] if n.endswith('jpg') else [])
def sst(a,b,x): u=np.clip((x-a)/(b-a),0,1); return u*u*(3-2*u)
def warp(im,quad,w,h): return cv2.warpPerspective(im,cv2.getPerspectiveTransform(np.float32(quad),np.float32([[0,0],[w,0],[w,h],[0,h]])),(w,h),flags=cv2.INTER_AREA)
k=4.002
f=rd('ljs300_front_cover')
def clone(im,box,dy,fe=14):
    x0,y0,x1,y1=[int(v*k) for v in box]; d=int(dy*k); m=np.zeros(im.shape[:2],np.float32); m[y0:y1,x0:x1]=1; m=cv2.GaussianBlur(m,(0,0),fe)[...,None]; s=np.roll(im,-d,0); return im*(1-m)+s*m
plates=[f[int(326*k):int(402*k),int(750*k):int(918*k)].copy(),f[int(829*k):int(903*k),int(757*k):int(912*k)].copy()]
g=clone(f,(742,318,925,408),104); g=clone(g,(748,820,925,910),-184)
# right part of the cover, mirrored about the centre boss: drops the plain joint, keeps four corners
W2,H2=1420,4180; r=warp(g,[[566*k,92*k],[919*k,93*k],[916.5*k,1139.5*k],[566*k,1138*k]],W2,H2); full=np.concatenate([r[:,::-1],r],1); cov=cv2.rotate(full,cv2.ROTATE_90_CLOCKWISE)      # 4180 x 2840, landscape
for p,cy in zip(plates,(.27,.73)):
    p=p[8:-8]; h,w=p.shape[:2]; y=int(cov.shape[0]*cy-h/2); x=cov.shape[1]-w-10; m=np.zeros((h,w),np.float32); m[8:-8,8:]=1; m=cv2.GaussianBlur(m,(0,0),3)[...,None]; cov[y:y+h,x:x+w]=cov[y:y+h,x:x+w]*(1-m)+p*m
def split(c):
    l=c.mean(-1); gr=cv2.GaussianBlur(c[...,1],(0,0),4)/(cv2.GaussianBlur(c[...,2],(0,0),4)+.02); return l,sst(.60,.74,gr)
l=cov.mean(-1); H,W=l.shape; Q=W/2324.; Hd=1579
PL=[[(4,4),(240,4),(255,110),(290,295),(20,262),(4,262)],[(2085,6),(2320,6),(2320,262),(2042,290),(2065,110)],[(977,790),(1050,720),(1080,690),(1085,660),(1105,640),(1168,587),(1230,630),(1240,700),(1310,715),(1378,790),(1310,862),(1240,875),(1230,945),(1168,992),(1105,940),(1085,920),(1080,885),(1050,860)],[(1957,350),(2312,360),(2312,498),(1957,494)],[(1990,1084),(2310,1084),(2310,1222),(1990,1222)]]
PL+=[[(x,Hd-y) for x,y in PL[0]],[(x,Hd-y) for x,y in PL[1]]]
br=np.zeros((H,W),np.float32)
for p in PL: cv2.fillPoly(br,[np.int32(np.array(p)*Q)],1.)
br=cv2.GaussianBlur(br,(0,0),2.5); cov=np.clip(cov,0,1)
hp=l/ (cv2.GaussianBlur(l,(0,0),40)+.03); ht=np.clip(.35+.28*(cv2.GaussianBlur(hp,(0,0),2)-1),0,1)*(1-br)+br*np.clip(.62+.25*(cv2.GaussianBlur(hp,(0,0),2)-1),0,1)
lift=cov**.80*1.25; lift[...,2]*=1.04; sv('cover.jpg',lift*(1-br[...,None])+np.clip(cov*1.75,0,1)*br[...,None]); sv('cover_h.png',ht); sv('cover_m.png',br)
s=rd('ljs300_spine'); sp=warp(s,[[262*k,345*k],[795*k,345*k],[795*k,860*k],[262*k,860*k]],1000,2100); sv('spine.jpg',sp**.8*1.25); ls=sp.mean(-1); sv('spine_h.png',.5+.3*(ls/(cv2.GaussianBlur(ls,(0,0),40)+.03)-1))
# straps: cut from the back cover, metal side up
b=rd('ljs300_back_cover_straps'); kb=3.999
st=warp(b,[[24*kb,356*kb],[540*kb,300*kb],[546*kb,395*kb],[33*kb,424*kb]],2048,340); sv('strap_raw.jpg',st)
st2=warp(b,[[77*kb,776*kb],[545*kb,790*kb],[545*kb,900*kb],[77*kb,850*kb]],2048,430); sv('strap2_raw.jpg',st2)
e=rd('w10_fore_edge'); e=cv2.resize(e[150:5850,330:1920],None,fx=.4,fy=.4)[150:2150,62:585]; e=cv2.rotate(e,cv2.ROTATE_90_CLOCKWISE)**.72; sv('edge.jpg',e*np.array([1.12,1.02,1.10])*1.05)
al=cv2.GaussianBlur(st.mean(-1),(0,0),3); a1=cv2.morphologyEx((al>.13).astype(np.float32),cv2.MORPH_CLOSE,np.ones((45,45))); a1=cv2.GaussianBlur(cv2.morphologyEx(a1,cv2.MORPH_OPEN,np.ones((21,21))),(0,0),2); sv('strap.jpg',np.clip(st**.8*1.5,0,1)[34:276,860:2040])
w=cv2.imread(B+'table_wood_worn.jpg'); sv('wood.jpg',cv2.resize(w,(4096,4096),interpolation=cv2.INTER_AREA)/255.)
def land(n,box,out,w=2400,rot=True,g=1.):
    a=rd(n); x0,y0,x1,y1=box; a=a[y0:y1,x0:x1]; a=cv2.rotate(a,cv2.ROTATE_90_CLOCKWISE) if rot else a; h=int(w/1.4224); s=max(w/a.shape[1],h/a.shape[0]); a=cv2.resize(a,None,fx=s*1.001,fy=s*1.001,interpolation=cv2.INTER_AREA); y=(a.shape[0]-h)//2; x=(a.shape[1]-w)//2; sv(out,a[y:y+h,x:x+w]**g)
land('vellum_ljs101_flyleaf2r',(200,300,2800,3450),'vel_a.jpg'); land('vellum_ljs101_flyleaf2v',(700,250,3150,3450),'vel_b.jpg'); land('vellum_w478_lowerboard',(80,150,2650,4100),'vel_c.jpg'); land('vellum_ljs225_endleaf',(450,350,3750,5500),'vel_d.jpg')

c=cv2.imread(O+'cover.jpg').astype(np.float32)/255; v=cv2.resize(cv2.imread(O+'vel_c.jpg').astype(np.float32)/255,(2324,1579)); L=cv2.resize(c[330:800,900:3000],(2324,1579))*.8; m=np.zeros((1579,2324),np.float32); rng=np.random.default_rng(3)
poly=[]
for x,y,n,dx,dy in((95,85,20,1,0),(2235,85,14,0,1),(2235,1494,20,-1,0),(95,1494,14,0,-1)):
    for i in range(n): u=i/n; poly.append((x+dx*u*2140+rng.normal(0,3),y+dy*u*1409+rng.normal(0,3)))
cv2.fillPoly(m,[np.int32(poly)],1.); m=cv2.GaussianBlur(m,(0,0),1.5)[...,None]; sh=cv2.GaussianBlur(m[...,0],(0,0),14)[...,None]; o=L*(1-m)+v*.92*(.55+.45*np.clip(sh*2-1,0,1))*m; sv('inside.jpg',o)

# the scans carry letters on the brass; the film has none
import runpy; runpy.run_path('scenes/s01/ornament.py')
