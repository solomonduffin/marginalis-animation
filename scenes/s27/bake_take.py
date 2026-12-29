"""s27, finishing round: what the ploughman being taken and the straining king need. python scenes/s27/bake_take.py
  red_body, red_wing, red_arm .png   the winged red one of the horde (beast_red) for the close view: without the paper rim, his wing loose, the forearm that lies IN FRONT of the ploughman once more on its own
  gown1..3.png                        the king's gown, the seam at the waist torn open a little further each time; under it his old blue cloth
  fist.png                            the closed hand, turned so that it sits in the cuff"""
import os,numpy as np,cv2
from PIL import Image
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')); D='assets/cut/s27/'
def save(a,n): Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(D+n); print(n,a.shape)
def poly(sh,P,blur=0): m=np.zeros(sh,np.uint8); cv2.fillPoly(m,[np.array(P,np.int32)],255,cv2.LINE_AA); m=m.astype('f4')/255; return cv2.GaussianBlur(m,(0,0),blur) if blur else m
# ---- the red one
a=np.asarray(Image.open('assets/cut/demons3/beast_red.png').convert('RGBA')).astype('f4'); H,W=a.shape[:2]; lum=a[...,:3].mean(2); al=a[...,3]
pale=((lum>112)&(al>8)).astype(np.uint8); out=(al<=8).astype(np.uint8); reach=cv2.dilate(out,np.ones((3,3),np.uint8))
for _ in range(26): reach=cv2.dilate(reach,np.ones((3,3),np.uint8))&(pale|out)
keep=1-np.maximum(reach,out); n,l,st,_=cv2.connectedComponentsWithStats(keep.astype(np.uint8)); keep=(l==1+np.argmax(st[1:,4])).astype('f4'); keep=np.clip((cv2.GaussianBlur(cv2.erode(keep,np.ones((2,2))),(0,0),.9)-.25)*1.6,0,1)
lift=(lum>112)&(keep>.3); b=a[...,:3].copy(); b[lift]=cv2.medianBlur(a[...,:3].astype(np.uint8),21)[lift]          # rubbed places in the paint
wing=poly((H,W),[(0,0),(462,0),(468,196),(440,262),(396,326),(340,330),(0,330)]); ap=[(524,236),(548,222),(582,240),(622,300),(664,356),(700,372),(790,372),(879,390),(879,485),(640,475),(590,430),(548,340)]; arm=poly((H,W),ap,1.2)
b2=b.copy().astype(np.uint8).copy(); cv2.polylines(b2,[np.array(ap[:6],np.int32)],False,(22,12,12),7,cv2.LINE_AA); cv2.polylines(b2,[np.array(ap[-2:]+ap[:1],np.int32)],False,(22,12,12),7,cv2.LINE_AA)          # upper arm and forearm; the inner side of the upper arm gets its line
save(np.dstack([b,255*keep*(1-wing)]),'red_body.png'); save(np.dstack([b,255*keep*wing])[:345,:480],'red_wing.png'); save(np.dstack([b2.astype('f4'),255*keep*arm]),'red_arm.png')
# ---- the gown: the seam at the waist gives way at his left side
g=np.asarray(Image.open('assets/cut/s09/king/gown.png').convert('RGBA')).astype('f4'); H,W=g.shape[:2]; t=np.asarray(Image.open('assets/cut/fool/motley/torso.png').convert('RGBA')).astype('f4'); print('torso',t.shape)
r=np.random.RandomState(4); X=np.arange(W); yy=np.arange(H)[:,None].astype('f4'); seam=np.interp(X,[200,300,400,520,640,790],[790,825,850,860,848,800])
blue=np.array([38.,92.,128.])*(.72+.30*np.sin(X/17.+1.2*np.sin(X/41.)))[None,:,None]*np.ones((H,1,1))*(.8+.5*cv2.GaussianBlur(r.rand(H,W).astype('f4'),(0,0),1.5))[...,None]
for i,(x0,h) in enumerate(((560,120),(440,215),(330,300))):
    u=np.clip((X-x0)/(800-x0),0,1); n=lambda k,s,sd:np.interp(X,np.linspace(200,820,k),np.random.RandomState(sd).normal(0,s,k)); o=u**.75*h; tp=seam-o*.42+(n(46,9,3)+n(16,8,5))*np.minimum(1,u*4); bt=seam+o*.58+(n(50,9,7)+n(14,8,9))*np.minimum(1,u*4); d=np.minimum(yy-tp[None],bt[None]-yy); d=np.where(u[None]>0,d,-99.)
    hole=np.clip(d/2.5,0,1)[...,None]; rim=np.exp(-((d+5)/5.)**2)[...,None]*(u[None]>0)[...,None]; c=g[...,:3]; c=c*(1-.55*rim)+np.array([246,196,150.])*.55*rim; dark=np.clip(d/34.,.18,1)[...,None]; c=c*(1-hole)+blue*dark*hole
    im=c.astype(np.uint8).copy()
    for q in range(5+4*i):          # threads that still hold
        x=int(x0+30+(770-x0)*r.rand()); y0,y1=int(tp[x]),int(bt[min(W-1,x+8)]); 
        if y1-y0>12: L=y0+(y1-y0)*(1 if q%3==0 else .35+.2*r.rand()); cv2.line(im,(x,y0-6),(x+int(r.uniform(-9,9)),int(L)),(225,165,110),3,cv2.LINE_AA)
    save(np.dstack([im.astype('f4'),g[...,3]]),f'gown{i+1}.png')
f=Image.open('assets/cut/fool/motley/handR_v4.png').convert('RGBA'); f=f.transpose(Image.FLIP_LEFT_RIGHT).rotate(-90,expand=True); f.save(D+'fist.png'); print('fist',f.size)
# ---- his thigh without the white scrap of the old page
a=np.asarray(Image.open(D+'ploughman/legL.png').convert('RGBA')).copy(); m=((a[...,:3].min(2)>120)&(a[...,3]>0)); m[90:]=0; q=((a[...,:3].max(2)<62)&(a[...,3]>0)); q[:60]=0; q[125:]=0; m|=q; m=cv2.dilate(m.astype(np.uint8)*255,np.ones((13,13),np.uint8)); a[...,:3]=cv2.inpaint(a[...,:3].copy(),m,7,cv2.INPAINT_TELEA); Image.fromarray(a).save(D+'legL.png'); print('legL',int((m>0).sum()))
# ---- his coat without the black slit where the arm was cut off
a=np.asarray(Image.open(D+'ploughman/torso.png').convert('RGBA')).copy(); l=a[...,:3].astype('f4').mean(2); w=a[...,:3].min(2); m=((l<46)&(a[...,3]>0)); m[:176]=0; m[310:]=0; m2=((w>185)&(a[...,3]>0)); m2[:370]=0; m2[425:]=0; m2[:,180:]=0; m=cv2.dilate((m|m2).astype(np.uint8)*255,np.ones((9,9),np.uint8)); a[...,:3]=cv2.inpaint(a[...,:3].copy(),m,5,cv2.INPAINT_TELEA); Image.fromarray(a).save(D+'torso.png'); print('torso',int((m>0).sum()))
# ---- his bare crown: near to us the round of hair looked like a halo; lower, and of the same hair as the rest
a=np.asarray(Image.open(D+'man_fright.png').convert('RGBA')).astype('f4'); H,W=a.shape[:2]; k=808/600; X=np.arange(W); yb=np.interp(X,np.array([195,215,250,300,350,400,440,490,540,590,632,660])*k,np.array([296,280,250,222,206,200,202,222,246,272,304,330])*k); yy=np.arange(H)[:,None]; src=np.where(yy<yb,yb-(yb-yy)/.46,yy).astype('f4'); mx=np.repeat(X[None],H,0).astype('f4'); pm=a.copy(); pm[...,:3]*=a[...,3:]/255; o=cv2.remap(pm,mx,src,cv2.INTER_LINEAR,borderValue=0); o[...,:3]/=np.maximum(o[...,3:]/255,1e-3)
xs=np.where(X<300,X,300+(X-300)*.40).astype('f4'); ybs=np.interp(xs,X,yb); up=np.clip((yb+10-yy)/16.,0,1)[...,None]; hair=cv2.remap(a[...,:3],np.repeat(xs[None],H,0).astype('f4'),(ybs+16+.75*np.maximum(0,yb+10-yy)).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)          # his own hair, mirrored upwards
dark=np.clip((yb-yy)/150.,0,1)[...,None]
o[...,:3]=o[...,:3]*(1-up)+hair*(1-.42*dark)*up; e=cv2.GaussianBlur(cv2.erode((o[...,3]>128).astype('f4'),np.ones((9,9))),(0,0),3)[...,None]; o[...,:3]*=1-.55*(1-e)*up; save(o,'man_near.png')
