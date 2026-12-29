"""plates for the stave: page (real ink of two leaves on the film's vellum), page with the bar line only, the small world, the hole pictures. python scenes/s36/plates.py. sky.npy (the Milky Way, one plate without seams) is a copy of out/check/colossus/w/sky.npy"""
import cv2,numpy as np,sys
sys.path.insert(0,'scenes/s36')
R='research/raw/colossus3/'; O='assets/plates/s36/'; rng=np.random.default_rng(5)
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
from notes_ import NOTES
ghost=np.ones((H,W,3),'f4')*255
for i,(z,hs) in enumerate(NOTES):
    a,c,(xa,xb,ya,yb)=ink(*SRC[i%len(SRC)],24,20,open_=51); s=60*K/((xb-xa+yb-ya)/2)
    lay(page,a,c,X(z)-(xa+xb)/2*s,Y((hs*.5-1.5)*60)-(ya+yb)/2*s,s); lay(ghost,a,c,X(z+47)-(xa+xb)/2*s,Y((3.2-hs*.5-1.5)*60)-(ya+yb)/2*s,s)
# ---- two notes more have a dot, black: so the coloured one is seen as the dot of its note
for i in (2,6):
    z,hs=NOTES[i]; a,c,(xa,xb,ya,yb)=ink(*SRC[(i+1)%len(SRC)],24,20,open_=51); R_=min(xb-xa,yb-ya)*.42; yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]].astype('f4'); an=np.arctan2(yy-(ya+yb)/2,xx-(xa+xb)/2); a=a*np.clip(R_*(1+.035*np.sin(3*an+i)+.03*np.sin(5*an+2*i))-np.hypot(xx-(xa+xb)/2,yy-(ya+yb)/2)+.5,0,1); s=9.2*K/R_
    lay(page,a,c,X(z+42)-(xa+xb)/2*s,Y((hs*.5-1.5)*60-16)-(ya+yb)/2*s,s)
g=cv2.GaussianBlur(ghost[:,::-1]/255,(0,0),5); page*=1-.0*(1-g)      # the notes of the other side shone through as grey squares; nobody read them as that, so they are switched off
# ---- clef: small square and two lozenges
a,c,(xa,xb,ya,yb)=ink(230,393,18,50,th=.66); lay(page,a,c,X(-300),Y(30)-(a.shape[0]*sc)/2,sc)
# ---- bar line, a pen stroke
def bar(img):
    yy=np.arange(int(Y(97)),int(Y(-97))); wob=np.interp(yy,yy[::40],rng.normal(size=len(yy[::40]))*.5).astype('f4'); wd=5.2+np.interp(yy,yy[::25],rng.normal(size=len(yy[::25]))*.45); x=np.arange(W)[None]; m=np.clip(wd[:,None]-abs(x-X(300)-wob[:,None])+.5,0,1); m=m*np.clip((yy-yy[0])/3,0,1)[:,None]*np.clip((yy[-1]-yy)/3,0,1)[:,None]; m*=.90+.08*np.clip(warm(m.shape,7),-1,1); img[yy]=img[yy]*(1-m[...,None])+np.array((26,30,36),'f4')*m[...,None]
st=rng.bit_generator.state; bar(page); blank=v.copy(); rng.bit_generator.state=st; bar(blank)
# ---- the third line had a hole right of the bar line, as on its leaf; it looked like a mistake: the piece 105 points further right lies over it
xs_=np.arange(2040,2136); wx=np.clip(np.minimum(xs_-2040,2135-xs_)/12.,0,1)[None,:,None]; ys_=slice(700,742); page[ys_,2040:2136]=page[ys_,2040:2136]*(1-wx)+wx*blank[ys_,2040:2136]*np.clip(page[ys_,2145:2241]/np.maximum(blank[ys_,2145:2241],1),0,1.05)
cv2.imwrite(O+'page_plate.png',np.clip(page,0,255).astype('u1')); cv2.imwrite(O+'bar_plate.png',np.clip(blank,0,255).astype('u1'))
# ---- the small world: the valley that was folded (s15/land.jpg) laid round a ball, longitude and latitude, with the red castle of s02 beside the river
NW,NH=4096,2048; PX=NW/360.; LON0=690/1600
land=cv2.resize(cv2.imread('assets/plates/s15/land.jpg'),(round(300*PX),round(172*PX)),interpolation=cv2.INTER_AREA).astype('f4'); lw=land.shape[1]
w=np.zeros((NH,NW,3),'f4'); x0=round(NW/2-LON0*lw); w[60:60+land.shape[0],x0:x0+lw]=land[:NH-60]; w[:60]=w[60:61]; w[60+land.shape[0]:]=w[60+land.shape[0]-1:60+land.shape[0]]
sky_=w[:560].copy(); br=np.clip((w[...,2]-w[...,1]-6)/26,0,1)[...,None]; gg=w.mean(2,keepdims=True); w=w*(1-br*.85)+br*.85*gg*np.array((.62,1.22,1.02)); g=w.mean(2,keepdims=True); w=g+(w-g)*1.55; w=(w-96)*1.22+112      # brown fields become stubble green: at 50 pixels the world must be blue, green and one red castle
yy,xx=np.mgrid[0:NH,0:NW].astype('f4'); k=np.clip((yy-330)/130,0,1)[...,None]; top=np.dstack([214-(1-np.clip(yy/420,0,1))*50,150-(1-np.clip(yy/420,0,1))*62,80-(1-np.clip(yy/420,0,1))*46]); tx=(sky_.mean(2)-cv2.GaussianBlur(sky_.mean(2),(0,0),14))[...,None]; top[:560]+=tx*1.3; w=top*(1-k)+w*k
bl=w[...,0]-w[...,2]; rv=np.clip((bl-18)/40,0,1)*np.clip((yy-640)/60,0,1); rv=rv[...,None]; w=w*(1-rv)+rv*(w.mean(2,keepdims=True)*np.array((1.75,1.12,.42)))
T='assets/plates/s02/'; C2='assets/cut/s02/'
def cutout(p,box=None):
    a=cv2.imread(p,-1); a=a if box is None else a[box[1]:box[3],box[0]:box[2]]; ys,xs=np.where(a[...,3]>60); return a[ys.min():ys.max()+1,xs.min():xs.max()+1].copy()
def lonlat(lo,la): return NW/2+lo*PX,NH/2-la*PX
def puta(img,a,lo,la,hh,boost=1.,sat=1.25):
    """stand a cut-out on the ball: foot at (lo,la) degrees, hh degrees high"""
    s=hh*PX/a.shape[0]; a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); h,wd=a.shape[:2]; cx,by=lonlat(lo,la); x,y=int(cx-wd/2),int(by-h); m=np.exp(-(((xx-cx)/(wd*.62))**2+((yy-by)/(12+h*.10))**2)**2)[...,None]*.42; img*=1-m
    A=a[...,3:]/255.; C=a[...,:3].astype('f4'); g=C.mean(2,keepdims=True); C=np.clip((g+(C-g)*sat-90)*1.25*boost+100*boost,0,255); img[y:y+h,x:x+wd]=img[y:y+h,x:x+wd]*(1-A)+C*A
twn=cutout(T+'town0.png'); f=twn[...,:3].astype('f4'); lum=f.mean(2,keepdims=True); warmr=np.clip((f[...,2:3]-f[...,0:1]-18)/40,0,1); twn[...,:3]=np.clip(lum*np.array((.78,.95,1.04))*1.30+18,0,255)*(1-warmr)+np.clip(lum*np.array((.28,.55,1.45))*1.15,0,255)*warmr
tr=cutout(T+'clump_b.png'); tb=cutout(T+'clump.png'); tf=cutout(C2+'tree_flora3.png'); hs=cutout(T+'house_done.png'); sh=cutout(C2+'sheep1.png'); mo=cutout(C2+'moathouse.png')
puta(w,tb,-62,16,26,.9); puta(w,tf,40,10,34,1.); puta(w,tr,62,6,30,.9); puta(w,mo,96,14,34,1.15); puta(w,twn,-15,-12,72,1.,1.); puta(w,tr,-50,-22,30,.95); puta(w,hs,46,-24,22,1.1); puta(w,tb,-26,-38,22,.95); puta(w,sh,70,-26,12,1.2); puta(w,sh,-58,-34,12,1.2); puta(w,tb,20,-44,18,.95); puta(w,hs,-92,-8,26,1.1)
cv2.imwrite(O+'world.png',np.clip(w,0,255).astype('u1'))
# ---- pictures made of holes: 36 x 36 for each slab, sixteen slabs. The painting itself decides how wide each hole is (light = wide), so windows, wings and wheels stay dark. Never signs, and no swan: her neck is a 2 and an S.
G=36; at=np.zeros((G,G*16),'u1'); fl=lambda a:a[:,::-1]
def hol(i,a,hh,ww=34,gam=1.,base=2,V0=None):
    A=a[...,3].astype('f4')/255; L=cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2GRAY).astype('f4'); s_=min(hh/A.shape[0],ww/A.shape[1]); sz=(max(1,round(A.shape[1]*s_)),max(1,round(A.shape[0]*s_)))
    B=cv2.resize(A,sz,interpolation=cv2.INTER_AREA); M=cv2.resize(L*A,sz,interpolation=cv2.INTER_AREA)/np.maximum(B,1e-3); lo,hi=np.percentile(M[B>.5],(4,92)); V=np.clip((M-lo)/max(hi-lo,1),0,1)**gam; V=np.clip(V+1.3*(V-cv2.GaussianBlur(V*(B>.46),(0,0),2.2)/np.maximum(cv2.GaussianBlur((B>.46).astype('f4'),(0,0),2.2),.2)),0,1); r=np.where(B>.46,.30+.60*V+.10,0); r=np.where((B>.46)&(V<.10),.24,r)
    if V0 is not None: r=np.where(B>.46,V0(sz),0)
    x=(G-sz[0])//2; y=G-base-sz[1]; at[y:y+sz[1],i*G+x:i*G+x+sz[0]]=(np.clip(r,0,1)*255)
def punched(i,shapes,G=36,out=None):
    """a picture drawn by hand for the punch: ('p',points) or ('c',x,y,r) with the width of the holes; a later shape lies over the earlier ones, 0 = no hole"""
    q=20; a=np.zeros((G*q,G*q),'f4')
    for v,k,*r in shapes:
        if k=='p': cv2.fillPoly(a,[np.round(np.array(r[0])*q).astype('i4')],v)
        else: cv2.circle(a,(round(r[0]*q),round(r[1]*q)),round(r[2]*q),v,-1)
    if out is None: at[:,i*G:i*G+G]=a[q//2::q,q//2::q]*255
    else: out[:]=a[q//2::q,q//2::q]*255
R4=lambda x0,y0,x1,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
TREE=[(.6,'p',[(16,18),(20,18),(20.5,31),(24,34),(12,34),(15.5,31)]),(.6,'p',[(17,24),(9,17),(11,16),(18,21)]),(.6,'p',[(19,24),(27,17),(25,16),(18,21)]),(.55,'c',26,14,6.6),(.55,'c',18,13,8),(1.,'c',10,14,6.6),(1.,'c',16.5,8.5,7.4),(.8,'c',23,9.5,5.6),(0.,'c',18.5,17.5,1.6),(0.,'c',22.5,14.5,1.1),(0.,'c',12.5,11.5,1.1)]
HOUSE=[(.8,'p',R4(24,3,28,14)),(1.,'p',[(18,3),(34.5,18),(1.5,18)]),(.55,'p',R4(5,19,31,34)),(0.,'p',R4(15,25,21,34)),(0.,'p',R4(8,22,12,26)),(0.,'p',R4(24,22,28,26)),(0.,'c',18,12.5,1.9)]
BOAT=[(.6,'p',R4(17,2,19,26)),(1.,'p',[(20,4),(33,22),(20,22)]),(.6,'p',[(16,7),(16,22),(5,22)]),(.9,'p',[(1,25),(35,25),(29,33),(8,33)])]
swan=cutout(C2+'swan1.png'); wheel=cutout(C2+'wheel.png'); horse=cutout(C2+'whitehorse.png'); boat=cutout(T+'boat.png'); cas=cutout(T+'town1.png'); rnd=cutout(C2+'tree_round.png')
for i,(a,hh) in enumerate([(horse,33),(wheel,31),(horse,33),(boat,30),(cutout(T+'town0.png'),33),(tf,34),(hs,27),(rnd,29),(sh,26),(rnd,29),(cas,30),(wheel,31),(mo,33),(fl(horse),33),(boat,30),(sh,26)]): hol(i,a,hh)
punched(5,TREE); punched(6,HOUSE); punched(3,BOAT); at[:,7*G:8*G]=0; hol(7,fl(horse),33); punched(9,TREE); punched(14,BOAT)
# the great slab has 48 x 48 holes: the castle of the small world (big tower, thin spire, two low towers), free on all sides, every tower with its roof; windows and gate are no holes
W_,S_,O_=.62,.36,1.       # wall, shaded side of a tower, roof
CASTLE=[(S_,'p',[(3,47),(6,44),(14,42),(38,42),(44,44),(47,47)]),
 (W_,'p',R4(7,29,12.9,44)),(S_,'p',R4(12,29,13.9,44)),(O_,'p',[(10.4,18.5),(15,28.9),(5.9,28.9)]),
 (W_,'p',R4(26,24,31.9,44)),(S_,'p',R4(31,24,32.9,44)),(O_,'p',[(29.5,2),(30.4,12),(33.9,23.9),(25,23.9),(28.5,12)]),
 (W_,'p',R4(16,19,24.9,44)),(S_,'p',R4(23,19,25.9,44)),(O_,'p',[(21,5),(27.4,17.9),(14.6,17.9)]),
 (O_,'p',R4(26,31,37.9,32.9)),(W_,'p',R4(26,34,37.9,44)),
 (W_,'p',R4(38,29,43.9,44)),(S_,'p',R4(43,29,44.9,44)),(O_,'p',[(41.5,19),(46,28.9),(37,28.9)]),
 (O_,'p',R4(12.9,33,15.9,34.4)),(W_,'p',R4(12.9,36,15.9,44))]
for x,y,h in ((9,32,2),(9,38,2),(18,22,3),(21,22,3),(18,29,3),(21,29,3),(19,37,3),(28,27,3),(40,32,2),(40,38,2)): CASTLE.append((0.,'p',R4(x+.1,y+.1,x+.9,y+h-.1)))
CASTLE+=[(0.,'c',31.9,39.6,2.2),(0.,'p',R4(29.8,39.6,34,44))]
# boat, tree and house in the same 48 x 48 holes, with walls, shaded sides and windows like the castle
L_=.80; ar=lambda cx,cy,rx,ry,a,b:[(cx+rx*np.cos(np.radians(u)),cy+ry*np.sin(np.radians(u))) for u in np.linspace(a,b,24)]
GRD=[(S_,'p',[(2,47),(5,44.1),(43,44.1),(46,47)])]
def lobe(x,y,r): return [(S_,'c',x+.8,y+.8,r),(W_,'c',x-.2,y-.2,r-.9),(O_,'c',x-1.6,y-1.8,r*.52)]
TREE48=GRD+[(W_,'p',[(21,24),(25,24),(25,37),(28,42),(33,45),(15,45),(20,42),(21.4,37)]),(S_,'p',[(24,24),(27,24),(27,37),(30,42),(35,45),(27,45),(24.6,38)]),(W_,'p',[(21,33),(11,25),(13,24),(22,30)]),(S_,'p',[(26,32),(36,24),(38,25),(27,35)])]+lobe(35,21,7)+lobe(13,21,7)+lobe(24,22,6)+lobe(31,12.5,7)+lobe(17,11.5,7.4)+lobe(24.5,7,6)+[(0.,'c',24.5,14.6,1.5),(0.,'c',20.4,20.2,1.3),(0.,'c',29.6,19.4,1.3),(0.,'c',10.4,14.9,.9),(0.,'c',37.4,14.6,.9)]
HOUSE48=GRD+[(W_,'p',R4(33,6,36.9,20)),(S_,'p',R4(36,6,37.9,20)),(O_,'p',R4(32,4,38.9,5.9)),
 (S_,'p',R4(24,25,41.9,44)),(W_,'p',[(6,25),(15.5,11),(25,25),(25,44),(6,44)]),
 (0.,'p',R4(6,25.1,24.9,25.9)),(0.,'p',R4(6,33.1,24.9,33.9)),(0.,'p',R4(11,26,11.9,44)),(0.,'p',R4(19,26,19.9,44)),
 (O_,'p',[(16,8),(38,10),(45,27),(27,27)]),(0.,'p',[(15.2,10.6),(16.2,10.6),(27.2,27.9),(25.6,27.9)]),(O_,'p',[(15.2,7.2),(16.8,9.6),(5.2,28.2),(2.6,26.8)]),
 (0.,'c',15.5,20,1.7),(0.,'p',R4(13,36,17.9,44)),(0.,'p',R4(8,28,9.9,31)),(0.,'p',R4(21,28,22.9,31)),(0.,'p',R4(29,31,31.9,35)),(0.,'p',R4(36,31,38.9,35)),(0.,'p',R4(25,39.1,41.9,39.9))]
BOAT48=[(W_,'p',R4(23,2,24.9,34)),(O_,'p',[(25,1),(33,2.6),(25,4.6)]),(O_,'p',R4(9,7,39,8.4)),
 (W_,'p',[(10,9),(38,9)]+ar(37,18,4,9.5,-80,90)+[(24,25.5)]+ar(10,18,3,9.5,90,-80)),(S_,'p',[(32,9),(38,9)]+ar(37,18,4,9.5,-80,90)+[(33,27)]),
 *[(O_,'p',[(x,9.4),(x+2.9,9.4),(x+3.4,17),(x+2.9,25.4),(x,25.4),(x+.5,17)]) for x in (14,22,30)],
 (W_,'p',R4(2,27,10.9,33)),(0.,'p',R4(4,27,4.9,28.9)),(0.,'p',R4(8,27,8.9,28.9)),(W_,'p',R4(38,27,46,33)),(0.,'p',R4(40,27,40.9,28.9)),(0.,'p',R4(43,27,43.9,28.9)),
 (W_,'p',[(1,31),(11,33),(37,33),(47,31),(44,38),(39,43.5),(9,43.5),(4,38)]),(O_,'p',[(1,31),(11,33),(37,33),(47,31),(46.4,33),(37,35),(11,35),(1.6,33)]),(S_,'p',[(3.6,38),(44.4,38),(39,43.5),(9,43.5)]),
 (0.,'p',R4(6,37.1,42,37.9)),(0.,'c',14.5,36,.6),(0.,'c',24.5,36,.6),(0.,'c',34.5,36,.6)]+[(L_,'p',[(x,46.9),(x+2,44.8),(x+4,44.8),(x+6,46.9)]) for x in range(0,48,8)]
def pic48(s_): o=np.zeros((48,48),'u1'); punched(0,s_,48,o); return o
big=np.hstack([pic48(x) for x in (BOAT48,CASTLE,TREE48,HOUSE48)]); at36=at; at=np.vstack([np.zeros((12,G*16),'u1'),at36]); cv2.imwrite(O+'holes.png',np.hstack([at,big])); at=at36; cv2.imwrite(O+'_castle.png',cv2.resize(big,None,fx=14,fy=14,interpolation=0))
q=20; pv=np.full((G*q*2,G*q*8),14,'f4'); Y_,X_=np.mgrid[0:G*q,0:G*q*16]; rr=np.hypot((X_%q)-q/2+.5,(Y_%q)-q/2+.5)/q; vv=cv2.resize(at,None,fx=q,fy=q,interpolation=0)/255.*.46; im=np.where((vv>0)&(abs(rr-vv)<.07),230,14); pv=np.vstack([im[:,:G*q*8],im[:,G*q*8:]]); cv2.imwrite(O+'_h.png',cv2.resize(pv.astype('u1'),None,fx=.33,fy=.33,interpolation=cv2.INTER_AREA)); cv2.imwrite(O+'_w.jpg',cv2.resize(np.clip(w,0,255).astype('u1'),(1600,800),interpolation=3))
