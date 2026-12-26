"""round 1 of repairs: his lowered right arm in colour is made of the same painted sleeve as the arm of the hug (hugR.png), so that hugging arm and resting arm are ONE arm; the open hand gets the skin of the hugging hand; no white paper between chin and beard.
   Same names, sizes, joints. The old pictures: assets/cut/_inputs/s17/emb_col. python scenes/s17/build_down.py [check.png]"""
import sys,numpy as np,cv2
from PIL import Image
A='assets/cut/s17/emb_col/'; O='assets/cut/_inputs/s17/emb_col/'
rd=lambda p:np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)
def sim(s0,s1,d0,d1):
    a=complex(*(np.array(d1)-d0))/complex(*(np.array(s1)-s0)); L=np.array([[a.real,-a.imag],[a.imag,a.real]]); t=np.array(d0)-L@np.array(s0); return np.c_[L,t]
def warp(a,M,wh): b=a.copy(); b[...,:3]*=b[...,3:]/255; b=cv2.warpAffine(b,M,wh,flags=cv2.INTER_CUBIC); b=b.clip(0,255); return b          # premultiplied
def over(d,s): al=s[...,3:]/255; return s+d*(1-al)
def save(d,p): al=np.maximum(d[...,3:],1e-3)/255; c=np.concatenate([d[...,:3]/al,d[...,3:]],2); Image.fromarray(c.clip(0,255).astype(np.uint8)).save(p)
H=rd(A+'hugR.png'); h,w=H.shape[:2]; Y,X=np.mgrid[0:h,0:w].astype(np.float32)
def seg(p,q):          # distance from the line p-q
    p,q=np.array(p,float),np.array(q,float); u=((X-p[0])*(q-p)[0]+(Y-p[1])*(q-p)[1])/((q-p)@(q-p)); u=np.clip(u,0,1); return np.hypot(X-p[0]-u*(q-p)[0],Y-p[1]-u*(q-p)[1])
PIN,EL,CU=(592,114),(556,392),(222,222)
up=H.copy(); m=seg((592,60),EL)<92; m&=~((X<470)&(Y>250)&(seg(EL,CU)<60)&(np.hypot(X-EL[0],Y-EL[1])>88)); up[...,3]*=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.2)
a0=rd(O+'armR.png'); save(warp(up,sim(PIN,EL,(96,85),(203,387)),(a0.shape[1],a0.shape[0])),A+'armR.png')
# the forearm: a plain tapering sleeve cut from the same cloth, the pen line of the same width, three folds at the elbow, and the gold band of the hugging arm
WH=(448,748); yy_,xx=np.mgrid[0:WH[1],0:WH[0]].astype(np.float32); v=np.clip((yy_-84)/(384-84),0,1); rn=np.interp(v,[0,.12,.45,.8,1],[79,80,68,54,49]); wob=2.2*np.sin(yy_*.045)+1.3*np.sin(yy_*.11+1.); dist=np.where(yy_<84,np.hypot(xx-234,yy_-84)-79,np.abs(xx-234-wob)-rn); sm=lambda d:np.clip(.5-d,0,1)
px=490+(np.abs(((xx-234)/150.+.5)%2-1))*112; py=168+np.abs(((yy_-5)/190.)%2-1)*165; tx=cv2.remap(H[...,:3],px.astype(np.float32),py.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); tx=cv2.GaussianBlur(tx,(0,0),7)*.62+.38*tx; tx+=(cv2.remap(H[...,:3],(495+(xx*1.)%105).astype(np.float32),(172+(yy_*1.)%150).astype(np.float32),cv2.INTER_LINEAR)-cv2.GaussianBlur(cv2.remap(H[...,:3],(495+(xx*1.)%105).astype(np.float32),(172+(yy_*1.)%150).astype(np.float32),cv2.INTER_LINEAR),(0,0),5))*.8
tx*=(1-.20*np.clip((xx-234)/80.,0,1)**2)[...,None]; pen=np.array([104,70,46],np.float32); ln=np.clip(1-np.abs(dist+6)/4.2,0,1)*(yy_>70); 
fl=Image.new('L',WH,0); from PIL import ImageDraw; dr=ImageDraw.Draw(fl)
for b,a0_,a1_ in(((168,60,292,176),18,100),((180,104,300,214),20,95),((186,206,262,262),30,120),((206,286,284,336),60,150)): dr.arc(b,a0_,a1_,fill=255,width=5)
ln=np.maximum(ln,np.asarray(fl.filter(__import__('PIL.ImageFilter',fromlist=['x']).GaussianBlur(1.1))).astype(np.float32)/255*.75); tx=tx*(1-ln[...,None]*.85)+pen*ln[...,None]*.85; slv=np.concatenate([tx,(sm(dist)*(yy_<392))[...,None]*255],2); slv[...,:3]*=slv[...,3:]/255
u_=np.array(CU,float)-EL; u_/=np.hypot(*u_); al_=(X-CU[0])*u_[0]+(Y-CU[1])*u_[1]; ac_=-(X-CU[0])*u_[1]+(Y-CU[1])*u_[0]; band=H.copy(); band[...,3]*=cv2.GaussianBlur(((np.abs(al_)<19)&(np.abs(ac_)<54)).astype(np.float32),(0,0),.8)
f0=rd(O+'foreRo.png'); W=(f0.shape[1],f0.shape[0]); hand=f0.copy(); yy=np.arange(W[1])[:,None]; hand[...,3]*=(yy>398)
# the skin: same lightness steps, the hue of the hugging hand, a darker pen
sk=(X<190)&(Y>20)&(Y<230)&(H[...,3]>250); lum=H[...,:3].mean(-1); tgt=np.median(H[sk&(lum>np.percentile(lum[sk],45))][:,:3],0); hm=hand[...,3]>200; l2=hand[...,:3].mean(-1); src=np.median(hand[hm&(l2>np.percentile(l2[hm],45))][:,:3],0); k=l2/src.mean(); c=tgt[None,None]*np.clip(k,0,1.12)[...,None]**1.25; hand[...,:3]=c
rim=cv2.erode((hand[...,3]>128).astype(np.uint8),np.ones((3,3),np.uint8),iterations=6); hand[...,3]*=cv2.GaussianBlur(cv2.erode((hand[...,3]>128).astype(np.uint8),np.ones((3,3),np.uint8),iterations=2).astype(np.float32),(0,0),1.)          # the pale paper rim goes, a pen line comes
e=(cv2.GaussianBlur(rim.astype(np.float32),(0,0),1.6))[...,None]; hand[...,:3]=hand[...,:3]*(.52+.48*e)
hp=hand.copy(); hp[...,:3]*=hp[...,3:]/255
hp=cv2.warpAffine(hp,np.array([[1,0,-14.],[0,1,-14.]]),W)          # the wrist sits under the cuff
bs=warp(band,sim(CU,(CU[0]+u_[0]*100,CU[1]+u_[1]*100),(234,388),(234,388+108)),W); save(over(over(hp,slv),bs),A+'foreRo.png')
# chin: near-white paper on the lower rim of the head becomes the ochre of the hood
hd=rd(O+'head.png'); c=hd[...,:3]; yy,xx=np.mgrid[0:hd.shape[0],0:hd.shape[1]]; pale=(c.mean(-1)>168)&(c[...,0]-c[...,2]<78)&(c[...,2]>112)&(xx<330)&(yy>985)&(hd[...,3]>0); a=cv2.GaussianBlur(cv2.dilate(pale.astype(np.float32),np.ones((5,5))),(0,0),2.5)[...,None].clip(0,1); hd[...,:3]=c*(1-a)+a*np.array([150,104,66],np.float32)*(c.mean(-1,keepdims=True)/205); Image.fromarray(hd.clip(0,255).astype(np.uint8)).save(A+'head.png')
if len(sys.argv)>1:
    o=Image.new('RGB',(2300,1000),(120,170,120)); x=0
    for p,k in((A+'armR.png',1),(A+'foreRo.png',1),(O+'head.png',.62),(A+'head.png',.62)):
        im=Image.open(p); im=im.resize((int(im.width*k),int(im.height*k))); o.paste(im,(x,0),im); x+=im.width+15
    o.save(sys.argv[1])
