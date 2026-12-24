"""Last hand on the bare plates, after bake6: the sky above the painting's edge joined on without a line, no bird heads left on the ridge, no grey haze round the roofs, grain where a fill was flat.
Reads back.png / mid.png once into work/ and always starts from there. python scenes/s23/bake7.py [fresh]   (fresh = take the plates bake6 has just made)"""
import cv2,numpy as np,os,sys,shutil
PL='assets/plates/s23/'; W=PL+'work/'
for n in('back','mid'):
    if 'fresh' in sys.argv or not os.path.exists(W+n+'6.png'): shutil.copy(PL+n+'.png',W+n+'6.png')
G=lambda a,s: cv2.GaussianBlur(a,(0,0),s)
B=cv2.imread(W+'back6.png').astype(np.float32); M=cv2.imread(W+'mid6.png',-1).astype(np.float32); H,Wd=B.shape[:2]; R=np.random.RandomState(4)
def wob(n,s,a,b): v=G(R.randn(1,n).astype(np.float32),s)[0]; v=(v-v.min())/(np.ptp(v)+1e-6); return a+(b-a)*v
yy,xx=np.mgrid[0:H,0:Wd].astype(np.float32)
# ---- sky: what is really painted sky
XE=1612; top=np.where(xx<XE,352,232); mid=(M[:H,:,3]>20).astype(np.uint8); near=cv2.dilate(mid,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(49,49)))
real=(yy>top)&(near==0)&(xx>1010)&(xx<2690)&~((xx>980)&(xx<1235)&(yy>555))&~((abs(xx-2130)<34)&(yy>250)); real&=~((yy>455)&(xx>1400))
for x0 in(1393,1568):                       # two ruled lines of the page show through the sky
    b=B[352:640,x0-14:x0+15]; ex=b[:,9:20].mean(1)-np.concatenate([b[:,:7],b[:,22:]],1).mean(1); ex=G(ex.reshape(-1,1,3),12).reshape(-1,3); k=np.exp(-((np.arange(29)-14)/4.)**2)[None,:,None]; b-=ex[:,None]*k
v=real.astype(np.float32); lf=np.zeros_like(B); done=np.zeros((H,Wd),np.float32)
for s in(9,22,60,160):
    w=G(v,s); q=G(B*v[...,None],s)/np.maximum(w,1e-4)[...,None]; a=np.clip((w-.12)/.2,0,1)*(1-done); lf+=q*a[...,None]; done+=a
lf+=B*(1-done)[...,None]
src=B[236:392,1640:2090]; src=np.clip(src-G(src,6),-15,15)
def grain(src,H,Wd,seed,ph=70,pw=110):
    """pieces of the real paint's grain laid at random, ragged seams: no pattern to be seen"""
    r=np.random.RandomState(seed); out=np.zeros((H+ph,Wd+pw,3),np.float32); h,w=src.shape[:2]; qh,qw=ph+20,pw+24; Y,X=np.mgrid[0:qh,0:qw]
    for y in range(-10,H,ph):
        for x in range(-12,Wd,pw):
            b=src[(sy:=r.randint(0,h-qh+1)):sy+qh,(sx:=r.randint(0,w-qw+1)):sx+qw]; b=b[:,::-1] if r.rand()<.5 else b; e=np.minimum(np.minimum(Y,qh-1-Y)/10.,np.minimum(X,qw-1-X)/12.)+.35*np.sin(Y*.5+r.rand()*6)*np.cos(X*.4); m=(e>.5)[...,None]
            y0,x0=max(0,y),max(0,x); o=out[y0:y+qh,x0:x+qw]; k=(y0-y,x0-x); bb=b[k[0]:k[0]+o.shape[0],k[1]:k[1]+o.shape[1]]; mm=m[k[0]:k[0]+o.shape[0],k[1]:k[1]+o.shape[1]]; o[:]=o*(1-mm)+bb*mm
    return out[:H,:Wd]
hf=grain(src,H,Wd,3)
hole=(~real)&(yy>top)&(xx>1010)&(xx<2690)&~((xx>980)&(xx<1235)&(yy>545))&(yy<640); hw=G(cv2.dilate(hole.astype(np.uint8),np.ones((5,5))).astype(np.float32),3)[...,None]; O=B*(1-hw)+(lf+hf)*hw
up=(yy<=top).astype(np.float32); u=G(up,1.2)[...,None]*(xx>900)[...,None]; O=O*(1-u)+(G(B,3)+hf)*u          # the sky made new gets the same grain
def refl(O,axis,edge,lo,hi,a,b,soft):
    """the paint next to the edge, folded over it, with a wandering far side"""
    P=O.copy(); n=hi-lo; w=wob(n,38,a,b)
    if axis==0: d=edge-yy; mx=xx+1.6*d; my=edge+d
    else: d=edge-xx; mx=edge+d; my=yy+.15*d
    F=cv2.remap(O,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); i=xx if axis==0 else yy; ww=np.interp(i,np.arange(lo,hi),w); m=np.clip((ww-d)/soft,0,1)*(d>=-1)*(i>=lo)*(i<hi); m=m*np.clip((i-lo+1)/50,0,1) if axis==0 and lo<1100 else m; m=m*m*(3-2*m); return O*(1-m[...,None])+F*m[...,None]
O=refl(O,0,235,XE,2700,40,125,45); O=refl(O,1,XE+3,120,356,40,170,60); O=refl(O,0,355,1000,XE+3,50,150,55)
O[:46]=O[46:92][::-1]; cv2.imwrite(PL+'back.png',np.clip(O,0,255).astype(np.uint8))
# ---- the roofs and the yard
C=M[...,:3]
def clone(x,y,r,dx,dy,ry=None):
    ry=ry or r; p=r*2+20; a=C[y-p:y+p,x-p:x+p]; s=C[y-p+dy:y+p+dy,x-p+dx:x+p+dx].copy(); Y,X=np.mgrid[-p:p,-p:p]; d=np.sqrt((X/r)**2+(Y/ry)**2)+.10*np.sin(np.arctan2(Y,X)*5+x); m=np.clip((1.25-d)/.3,0,1)[...,None]
    ring=((d>1.15)&(d<1.6))[...,None]; s+=(a*ring).sum((0,1))/ring.sum()-(s*ring).sum((0,1))/ring.sum(); a[:]=a*(1-m)+s*m
for q in[(1486,522,23,8,52),(1545,524,24,-6,56),(1436,526,9,14,40),(1986,440,30,-62,74),(1785,497,20,52,48),(1598,493,30,-78,2,14),(1228,1040,9,40,8),(1603,1195,16,-44,10,22),(2282,468,34,40,66),(442,1197,13,-34,-6,20),(2832,1722,11,44,4,34),(1906,1364,22,-52,6),(2068,1644,15,-38,4)]: clone(*q)
g=C-G(C,2.2); sd=np.sqrt(G((g**2).mean(-1),9)); yard=np.zeros(C.shape[:2],np.float32); cv2.fillPoly(yard,[np.array([(700,1240),(1040,900),(1690,900),(1700,960),(2060,1075),(2390,1080),(2240,1210),(2180,1500),(2480,1560),(3000,1700),(3160,1690),(3160,1880),(0,1880),(0,1700),(420,1690)],np.int32)],1.); yard=G(yard,6)
ref=np.clip(g[904:992,1250:1540],-16,16); rs=float(np.sqrt((ref**2).mean())); n=grain(ref,1880,3160,5,60,100); print('grain',rs)
C+=n/rs*np.sqrt(np.maximum(0,(rs*.95)**2-sd**2))[...,None]*yard[...,None]
xs=np.arange(2966,3092); m=(np.clip((xs-2966)/12.,0,1)[None]*np.clip((np.arange(950,1200)-950)/14.,0,1)[:,None]*np.clip((1198-np.arange(950,1200))/5.,0,1)[:,None])[...,None]; C[950:1200,2966:3092]=C[950:1200,2966:3092]*(1-m)+C[950:1200,xs-122]*m          # brick over a piece of her skirt that the widening had mirrored
C[:46]=C[46:92][::-1]
o=cv2.imread(W+'canvas.png').astype(np.float32)[272:352,2104:2150]; q=G(np.clip((G(np.full_like(o,1)*np.median(o[:, :6],(0,1)),1).mean(-1)-o.mean(-1)-24)/26,0,1),.6); Y,X=np.mgrid[0:80,0:46]; q*=((X>7)&(X<40)&(Y>7)&~((X>29)&(Y>38))); t=M[272:352,2104:2150]; k=np.arange(80)[:,None]<76; q=q*k; t[...,:3]=t[...,:3]*(1-q[...,None])+o*q[...,None]; t[...,3]=np.maximum(t[...,3],q*255)          # the painter's bird on its iron, cut again whole
cv2.imwrite(PL+'mid.png',np.clip(M,0,255).astype(np.uint8))
# ---- two leftovers: a splinter of sleeve on the flax woman's shoulder
import json
J=json.load(open('assets/cut/s23/parts.json')); x,y,w,h=J['wL_body']; a=cv2.imread('assets/cut/s23/wL_body.png',-1); Y,X=np.mgrid[y:y+h,x:x+w]; a[...,3]=np.where((X>358)&(X<396)&(Y>1170)&(Y<1222)&(Y<1236-.62*(X-352)),0,a[...,3]); cv2.imwrite('assets/cut/s23/wL_body.png',a)
# ---- the woman with the basket: a line of the gold frame along her skirt, a rim of ground round her shoe
x,y,w,h=J['wR']; a=cv2.imread('assets/cut/s23/wR.png',-1); Y,X=np.mgrid[y:y+h,x:x+w]; c=a[...,:3].astype(np.float32); hot=c[...,2]-c[...,0]
k=((X>2944)&(Y>1480)&(hot>34))|(X>2956); k=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))*(X>2942); sh=(Y>1704)&(X<2880)&(c.mean(-1)>98)
a[...,3]=(a[...,3]*(1-G(np.maximum(k,sh).astype(np.float32),.7))).astype(np.uint8); cv2.imwrite('assets/cut/s23/wR.png',a)
