"""plates for the stave: page (real ink of two leaves on the film's vellum), page with the bar line only, the small world, the hole pictures. python out/check/colossus/plates.py"""
import cv2,numpy as np,sys
sys.path.insert(0,'out/check/colossus')
R='research/raw/colossus3/'; O='out/check/colossus/w/'; rng=np.random.default_rng(5)
K=3.; Z0,Z1,Y0,Y1=-360,460,-250,210; W,H=int((Z1-Z0)*K),int((Y1-Y0)*K)
def X(z): return (z-Z0)*K
def Y(y): return (Y1-y)*K
def warm(n,s): return cv2.GaussianBlur(rng.normal(size=n).astype('f4'),(0,0),s)*s*3.5
leaf=cv2.imread(R+'gradual_leaf_staves.jpg').astype('f4'); q=leaf.shape[1]/1100.
def crop(x0,y0,x1,y1): return leaf[int(y0*q):int(y1*q),int(x0*q):int(x1*q)].copy()
def paperof(c):
    """what the vellum under the ink looks like: bright local colour"""
    s=cv2.resize(c,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA); s=cv2.dilate(s,np.ones((15,15))); return cv2.resize(cv2.GaussianBlur(s,(0,0),6),c.shape[1::-1])
# ---- vellum
v=cv2.imread('assets/cut/page/vellum.png').astype('f4')[...,:3]; hv,wv=v.shape[:2]; s=max(W/wv,H/hv); v=cv2.resize(v,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)[:H,:W]; v=v*(np.array((182,214,232),'f4')/v.mean((0,1)))*.5+v*.5
page=v.copy()
def mul(img,r,x,y):
    h,w=r.shape[:2]; x,y=int(round(x)),int(round(y)); x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,img.shape[1]),min(y+h,img.shape[0]); img[y0:y1,x0:x1]*=r[y0-y:y1-y,x0-x:x1-x]
# ---- red lines: four real ones that no note touches, straightened only to a line, their wobble stays
sc=60*K/(39*q)
for i,(yy,xa,xb) in enumerate(((247,222,905),(468,250,900),(693,250,910),(922,215,935))):
    c=crop(xa,yy-14,xb,yy+14); red=cv2.GaussianBlur(c[...,2]-.5*c[...,0]-.5*c[...,1],(0,0),2); cy=red.argmax(0).astype('f4'); xs=np.arange(len(cy)); ok=red.max(0)>np.percentile(red.max(0),15); a,b=np.polyfit(xs[ok],cy[ok],1)
    for _ in range(3): d=abs(cy-(a*xs+b)); ok&=d<9; a,b=np.polyfit(xs[ok],cy[ok],1)
    half=int(3.6*q); my,mx=np.mgrid[-half:half+1,0:len(cy)].astype('f4'); st=cv2.remap(c,mx,my+(a*xs+b).astype('f4')[None],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    r=np.clip(st/np.maximum(paperof(c).mean((0,1)),1),0,1.0); 
    lum=(st[...,2]-.5*st[...,0]-.5*st[...,1]); w=np.clip((lum-np.percentile(lum,30))/30,0,1)[...,None]; w=cv2.GaussianBlur(w,(0,0),1.2)[...,None]*np.clip(1.25*np.exp(-(np.arange(-half,half+1)/(half*.62))**6),0,1)[:,None,None]
    cm=cv2.GaussianBlur((((r*w).sum(0)+.02*(r*w).sum((0,1))/w.sum())/(w.sum(0)+.02))[None].astype('f4'),(0,0),sigmaX=9,sigmaY=.1); r=r*(np.median(cm,(0,1))/np.maximum(cm,.05))**.85
    r=1-w*(1-np.clip(r*np.array((.78,.80,.98)),0,1)); r=cv2.resize(r,(int(r.shape[1]*sc),int(r.shape[0]*sc*1.55)),interpolation=cv2.INTER_AREA)
    if r.shape[1]<W+80: r=np.hstack([r,r[:,::-1]])
    o=int(rng.integers(0,r.shape[1]-W+1)); r=r[:,o:o+W]; mul(page,r,0,Y((1.5-i)*60)-r.shape[0]/2)
# ---- notes
SRC=[(498,170),(613,170),(358,616),(427,616),(498,170),(328,410),(637,432),(775,449)]
def ink(cx,cy,hw,hh,open_=0,th=.82):
    c=crop(cx-hw,cy-hh,cx+hw,cy+hh); p=paperof(c); lum=c.max(2)/np.maximum(p.max(2),1); a=np.clip((th-lum)/.24,0,1)
    if open_:
        b=(cv2.GaussianBlur(a,(0,0),4)>.45).astype('u1'); b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((15,15),'u1')); b=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((open_,open_),'u1')); n,l,stt,_=cv2.connectedComponentsWithStats(b); k=1+stt[1:,4].argmax(); m=cv2.dilate((l==k).astype('u1'),np.ones((5,5))); a=a*cv2.GaussianBlur(m.astype('f4'),(0,0),1.)
    ys,xs=np.where(a>.5); return a,c,(xs.min(),xs.max(),ys.min(),ys.max())
def lay(img,a,c,x,y,s,dark=.72):
    a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); c=cv2.resize(c,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); x,y=int(round(x)),int(round(y)); h,w=a.shape; x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,img.shape[1]),min(y+h,img.shape[0])
    if x1<=x0 or y1<=y0: return
    A=np.clip(a,0,1)[y0-y:y1-y,x0-x:x1-x,None]*.97; img[y0:y1,x0:x1]=img[y0:y1,x0:x1]*(1-A)+np.clip(c[y0-y:y1-y,x0-x:x1-x]*dark,0,255)*A
from r_notes import NOTES
ghost=np.ones((H,W,3),'f4')*255
for i,(z,hs) in enumerate(NOTES):
    a,c,(xa,xb,ya,yb)=ink(*SRC[i%len(SRC)],24,20,open_=51); s=60*K/((xb-xa+yb-ya)/2)
    lay(page,a,c,X(z)-(xa+xb)/2*s,Y((hs*.5-1.5)*60)-(ya+yb)/2*s,s); lay(ghost,a,c,X(z+47)-(xa+xb)/2*s,Y((3.2-hs*.5-1.5)*60)-(ya+yb)/2*s,s)
g=cv2.GaussianBlur(ghost[:,::-1]/255,(0,0),5); page*=1-.055*(1-g)
# ---- clef: small square and two lozenges
a,c,(xa,xb,ya,yb)=ink(230,393,18,50,th=.66); lay(page,a,c,X(-300),Y(30)-(a.shape[0]*sc)/2,sc)
# ---- initial of leaves, cut by the frame
f=cv2.imread(R+'antiphonary_floral_initial.jpg'); qf=f.shape[1]/1100.; x0,y0,x1,y1=486,415,818,800; c=f[int(y0*qf):int(y1*qf),int(x0*qf):int(x1*qf)]; sm=cv2.resize(c,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA); qs=qf*.25
def P(*p): return ((np.array(p,'f4')-(x0,y0))*qs).astype('i4')
poly=P((548,470),(790,468),(808,478),(806,520),(796,560),(797,722),(590,724),(576,760),(552,772),(500,768),(494,735),(500,690),(506,640),(520,628),(552,634),(550,566),(512,562),(494,530),(494,470),(500,440),(520,424),(556,432),(560,462))
gm=np.full(sm.shape[:2],cv2.GC_BGD,'u1'); cv2.fillPoly(gm,[poly],cv2.GC_PR_FGD); core=P((556,482),(790,482),(788,708),(556,708)); cv2.fillPoly(gm,[core],cv2.GC_FGD); cv2.grabCut(sm,gm,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK); al=((gm==1)|(gm==3)).astype('u1'); al=cv2.morphologyEx(al,cv2.MORPH_CLOSE,np.ones((7,7))); n,l,stt,_=cv2.connectedComponentsWithStats(al); al=(l==1+stt[1:,4].argmax()).astype('f4'); al=cv2.GaussianBlur(cv2.resize(al,(c.shape[1],c.shape[0])),(0,0),3); al=np.clip((al-.4)*4,0,1)
s=158*K/(250*qf); sh=cv2.GaussianBlur(cv2.resize(al,None,fx=s,fy=s,interpolation=cv2.INTER_AREA),(0,0),5); ix,iy=X(-378),Y(-101); mul(page,1-.16*np.dstack([sh]*3),ix+3,iy+5); lay(page,al,c.astype('f4'),ix,iy,s,dark=.97)
# ---- bar line, a pen stroke
def bar(img):
    yy=np.arange(int(Y(97)),int(Y(-97))); wob=np.interp(yy,yy[::40],rng.normal(size=len(yy[::40]))*.5).astype('f4'); wd=5.2+np.interp(yy,yy[::25],rng.normal(size=len(yy[::25]))*.45); x=np.arange(W)[None]; m=np.clip(wd[:,None]-abs(x-X(300)-wob[:,None])+.5,0,1); m=m*np.clip((yy-yy[0])/3,0,1)[:,None]*np.clip((yy[-1]-yy)/3,0,1)[:,None]; m*=.90+.08*np.clip(warm(m.shape,7),-1,1); img[yy]=img[yy]*(1-m[...,None])+np.array((26,30,36),'f4')*m[...,None]
st=rng.bit_generator.state; bar(page); blank=v.copy(); rng.bit_generator.state=st; bar(blank)
cv2.imwrite(O+'page_plate.png',np.clip(page,0,255).astype('u1')); cv2.imwrite(O+'bar_plate.png',np.clip(blank,0,255).astype('u1'))
# ---- the small world: one river, one castle, one wood
N=1024; w=np.zeros((N,N,3),'f4'); yy,xx=np.mgrid[0:N,0:N].astype('f4'); u,vv=xx/N*2-1,yy/N*2-1
mead=cv2.imread('assets/plates/s02/meadow2.png',-1); print('meadow',mead.shape)
n=cv2.GaussianBlur(rng.normal(size=(N,N)).astype('f4'),(0,0),5)*18; n2=cv2.GaussianBlur(rng.normal(size=(N,N)).astype('f4'),(0,0),40)*140
hor=-.30+.10*np.cos(u*2.2)-.10; w[:]=np.array((62,150,122)); w+=(np.clip(n,-1,1)*14+np.clip(n2,-1,1)*14)[...,None]*np.array((.6,1,.9)); w*=(1.12-.32*np.clip((vv+.3)/1.3,0,1))[...,None]
sky=np.stack([200-60*np.clip(-(vv+.2)/.8,0,1),150-55*np.clip(-(vv+.2)/.8,0,1),92-52*np.clip(-(vv+.2)/.8,0,1)],-1)+np.clip(cv2.GaussianBlur(n,(0,0),1),-1,1)[...,None]*8; 
m=np.clip((hor-vv)*60+.5,0,1)[...,None]; w=w*(1-m)+sky*m
c0=.10+.34*np.sin((vv+.38)*3.4)*np.clip((vv+.4)*1.6,0,1)+.12; wd=.030+.17*np.clip((vv+.38)/1.3,0,1)**1.15; dist=abs(u-c0)-wd
rv=np.clip(-dist*70+.5,0,1)[...,None]*(1-m); bk=np.clip(-(dist-.022)*70+.5,0,1)[...,None]*(1-m); w=w*(1-bk)+np.array((120,196,206))*bk; flow=.5+.5*np.sin((u-c0)/wd*7+np.clip(n,-1,1)*2); w=w*(1-rv)+(np.array((176,120,44))+flow[...,None]*np.array((40,44,40)))*rv
def put(img,p,cx,by,hh,boost=1.):
    a=cv2.imread(p,-1); ys,xs=np.where(a[...,3]>40); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]; return puta(img,a,cx,by,hh,boost)
def puta(img,a,cx,by,hh,boost=1.):
    s=hh*N/2/a.shape[0]; a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); h,wd=a.shape[:2]; x,y=int((cx+1)*N/2-wd/2),int((by+1)*N/2-h); A=a[...,3:]/255.; x0,y0,x1,y1=max(x,0),max(y,0),min(x+wd,N),min(y+h,N); A=A[y0-y:y1-y,x0-x:x1-x]; C=np.clip((a[y0-y:y1-y,x0-x:x1-x,:3].astype('f4')-90)*1.25*boost+100*boost,0,255); img[y0:y1,x0:x1]=img[y0:y1,x0:x1]*(1-A)+C*A

T='assets/plates/s02/'; C2='assets/cut/s02/'
def cutout(p,box=None):
    a=cv2.imread(p,-1); a=a if box is None else a[box[1]:box[3],box[0]:box[2]]; ys,xs=np.where(a[...,3]>60); return a[ys.min():ys.max()+1,xs.min():xs.max()+1].copy()
twn=cutout(T+'town0.png'); f=twn[...,:3].astype('f4'); lum=f.mean(2,keepdims=True); warmr=np.clip((f[...,2:3]-f[...,0:1]-18)/40,0,1); f=np.clip(lum*np.array((.78,.95,1.04))*1.30+18,0,255)*(1-warmr)+np.clip(lum*np.array((.28,.55,1.45))*1.15,0,255)*warmr; H0=f.shape[0]; roof=np.zeros((H0,f.shape[1],1),'f4'); twn[...,:3]=f
def blob(img,cx,cy,rx,ry,k): m=np.exp(-(((u-cx)/rx)**2+((vv-cy)/ry)**2)**2)[...,None]*k; img*=1-m
blob(w,-.26,.16,.62,.10,.45); puta(w,twn,-.28,.20,1.12,1.); 
tr=cutout(T+'clump_b.png'); tb=cutout(T+'clump.png')
for a,cx,by,hh in ((tb,.70,.10,.52),(tr,.42,.12,.50),(tb,-.72,.40,.46),(tr,-.40,.56,.50),(tb,-.62,.80,.56)): blob(w,cx,by,.26,.06,.4); puta(w,a,cx,by,hh,.86)
g=w.mean(2,keepdims=True); w=np.clip(g+(w-g)*1.18,0,255); cv2.imwrite(O+'world.png',w.astype('u1'))
# ---- pictures made of holes, as on the leaves of the Reader: 26 x 26 holes for each slab
G=26; at=np.zeros((G,G*16),'u1')
S=[(T+'castle.png',(90,60,800,800),20),(C2+'sheep1.png',None,13),(T+'clump_a.png',None,14),(C2+'cow1.png',None,11),(T+'town0.png',None,19),(C2+'v2/sheep3.png',None,16),(T+'house_done.png',None,15),(T+'boat.png',None,10),(T+'clump_c.png',None,13)]
for i in range(16):
    a=cutout(*S[i%len(S)][:2]); hh=S[i%len(S)][2]; m=(a[...,3]>128).astype('f4'); s_=min(hh/m.shape[0],23/m.shape[1]); m=cv2.resize(m,(max(1,round(m.shape[1]*s_)),max(1,round(m.shape[0]*s_))),interpolation=cv2.INTER_AREA)>.5
    x=(G-m.shape[1])//2; y=G-3-m.shape[0]; at[y:y+m.shape[0],i*G+x:i*G+x+m.shape[1]]=m*255
cv2.imwrite(O+'holes.png',at)
# ---- one sky without seams: the Milky Way, mirrored where it ends, 1 px = 1/2300 rad
g=cv2.imread(R+'milkyway_core.jpg',0); g=cv2.medianBlur(g,11).astype('f4'); lon=np.linspace(-1.15,2.25,7820,dtype='f4'); lat=np.linspace(-.95,.95,4370,dtype='f4')[::-1]; mx,my=np.meshgrid((.30+.36*lon)*g.shape[1],(.5-.50*lat)*g.shape[0]); sk=cv2.remap(g,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
b1=cv2.GaussianBlur(cv2.resize(sk,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA),(0,0),12); b1=cv2.resize(b1,sk.shape[1::-1],interpolation=cv2.INTER_CUBIC); fine=sk-b1; print('sky',sk.min(),sk.max(),np.percentile(sk,(5,50,95)),np.percentile(fine,(2,98)))
np.save(O+'sky.npy',np.dstack([np.clip(sk/255,0,1),np.clip(b1/255,0,1)]).astype('f2'))
o=np.vstack([cv2.resize(w.astype('u1'),(600,600),interpolation=3)]); y,x=np.mgrid[0:600,0:600]; o[(x-300)**2+(y-300)**2>288**2]=20; sm=cv2.resize(cv2.resize(o,(52,52),interpolation=3),(300,300),interpolation=0); s1=np.full((600,300,3),20,'u1'); s1[:300]=sm; s1[420:472,120:172]=cv2.resize(o,(52,52),interpolation=3); cv2.imwrite(O+'_w.png',np.hstack([o,s1])); cv2.imwrite(O+'_h.png',cv2.resize(at,None,fx=5,fy=5,interpolation=0))
