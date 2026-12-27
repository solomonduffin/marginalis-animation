"""the house one sees into, and the bare page's own pieces. Processor only, some seconds. -> assets/plates/s34/house.png  (units: 640 px a unit; the room and the walls at the places given in clock/village)"""
import numpy as np,cv2; from PIL import Image
K=640; X0,X1,Y0,Y1=-2.62,-.72,-.42,1.20      # part of the page this picture covers
W,H=round((X1-X0)*K),round((Y1-Y0)*K); rng=np.random.default_rng(5)
px=lambda x,y:((x-X0)*K,(Y1-y)*K)
C=np.zeros((H,W,4),np.float32)
def load(p): a=np.asarray(Image.open(p).convert('RGBA')).astype(np.float32); a[...,3]/=255.; return a
def over(a,x,y):
    """a at pixel x,y (left top)"""
    x,y=int(round(x)),int(round(y)); h,w=a.shape[:2]; x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h); s=a[y0-y:y1-y,x0-x:x1-x]; d=C[y0:y1,x0:x1]; al=s[...,3:4]; o=al+d[...,3:4]*(1-al); d[...,:3]=(s[...,:3]*al+d[...,:3]*d[...,3:4]*(1-al))/np.maximum(o,1e-4); d[...,3:4]=o
def noise(h,w,s): return cv2.GaussianBlur(rng.normal(size=(h,w)).astype(np.float32),(0,0),s)*s*3.4
beam=load('assets/cut/s02/roof/beam_v3.png')
def timber(x0,y0,x1,y1,k=1.):
    """a painted beam in the box, ink round it"""
    (a,b),(c,d)=px(x0,y1),px(x1,y0); w,h=int(c-a),int(d-b); v=h>w; L,T=(h,w) if v else (w,h); src=beam[8:-8,20:-20,:3]; o=int(rng.integers(0,200)); n=min(src.shape[1]-o-1,int(L*src.shape[0]/T*.55)); t=cv2.resize(src[:,o:o+max(60,n)],(L,T),interpolation=cv2.INTER_CUBIC)*k; t=np.rot90(t).copy() if v else t
    t=np.dstack([t,np.ones(t.shape[:2],np.float32)]); e=4; t[:e,:,:3]=t[-e:,:,:3]=(44,24,14); t[:,:e,:3]=t[:,-e:,:3]=(44,24,14); t[e:e+3,e:-e,:3]=t[e:e+3,e:-e,:3]*.5+110; over(t,a,b)
RX0,RX1,RY0,RY1=-2.44,-.90,-.095,.640
# --- the room: deep blue like the ground of a miniature, with small gold quatrefoils
(a,b),(c,d)=px(RX0,RY1),px(RX1,RY0); a,b,c,d=map(int,(a,b,c,d)); h,w=d-b,c-a; yy,xx=np.mgrid[:h,:w].astype(np.float32); g=np.array([38,66,128.])*(1+.10*noise(h,w,14)[...,None]+.07*noise(h,w,2)[...,None])
g*=(1.04-.30*(yy/h))[...,None]; p=46.; u=((xx+(np.floor(yy/p)%2)*p/2)%p)-p/2; v=(yy%p)-p/2; r=np.hypot(u,v); q=np.minimum.reduce([np.hypot(u-4.2,v),np.hypot(u+4.2,v),np.hypot(u,v-4.2),np.hypot(u,v+4.2)]); m=np.clip(3.4-q,0,1)*(.75+.25*np.clip(noise(h,w,1.2),-1,1)); g=g*(1-m[...,None])+np.array([214,168,72.])*m[...,None]
dg=np.minimum(abs((u+v))%p,p-abs(u+v)%p); m=np.clip(1.4-abs(abs(u)+abs(v)-p/2),0,1)*.28; g=g*(1-m[...,None])+np.array([16,28,70.])*m[...,None]
sh=np.clip(yy/26,0,1)*np.clip(xx/22,0,1)*np.clip((w-xx)/22,0,1); g*=(.45+.55*sh)[...,None]; over(np.dstack([g,np.ones((h,w))]).astype(np.float32),a,b)
# floor boards
(a,b),(c,d)=px(RX0,RY0+.055),px(RX1,RY0); timber(RX0,RY0-.01,RX1,RY0+.050,1.18)
# --- the door in the wall at the left, a bar across it
fr=load('assets/cut/gags/door/frame.png'); lf=load('assets/cut/gags/door/leaf.png'); dh=.555*K; k=dh/760; F=cv2.resize(fr,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); Lf=cv2.resize(lf,None,fx=k*1.02,fy=k*1.0,interpolation=cv2.INTER_AREA); x,y=px(-2.415,RY0+.05); over(Lf,x+44*k,y-712*k); over(F,x,y-F.shape[0])
for yb in(.26,): timber(-2.44,yb-.032,-2.075,yb+.032,1.3)
for xb in(-2.405,-2.125): timber(xb-.022,.205,xb+.022,.315,.72)
# --- shelf with bread, a pot
timber(-1.20,.375,-.93,.402,1.1); lo=load('assets/cut/s05/loaf1.png'); q=.10*K/lo.shape[1]; lo=cv2.resize(lo,None,fx=q,fy=q,interpolation=cv2.INTER_AREA); x,y=px(-1.18,.402); over(lo,x,y-lo.shape[0]+3); po=load('assets/cut/s02/pot.png'); q=.115*K/po.shape[1]; po=cv2.resize(po,None,fx=q,fy=q,interpolation=cv2.INTER_AREA); x,y=px(-1.05,.402); over(po,x,y-po.shape[0]+3)
# --- walls: sill, posts, lintel
timber(RX0-.085,RY0-.095,RX1+.075,RY0,.85); timber(RX0-.075,RY0,RX0,RY1,1.); timber(RX1,RY0,RX1+.065,RY1,.95); timber(RX0-.11,RY1,RX1+.10,RY1+.075,1.1)
# chimney
timber(-1.36,1.00,-1.20,1.185,.80); timber(-1.385,1.155,-1.175,1.19,.95)
# --- the roof: wooden shingles, each one drawn
y0,y1=RY1+.070,1.10; tl,tr,br,bl=[np.array(q) for q in(px(-2.30,y1),px(-1.03,y1),px(-.745,y0),px(-2.60,y0))]; mk=np.zeros((H,W),np.uint8); cv2.fillPoly(mk,[np.int32(np.array([tl,tr,br+[0,0],bl])*16)],255,cv2.LINE_AA,4); R=np.zeros((H,W,3),np.float32); al=np.zeros((H,W),np.float32); rows=8; grain=noise(H,W,1.1)*.05+cv2.GaussianBlur(rng.normal(size=(H,W)).astype(np.float32),(0,0),sigmaX=1.0,sigmaY=16)*4.2*.10; PALS=np.array([(168,118,66),(186,138,80),(142,96,56),(160,122,84),(128,100,74),(198,150,88)],float)
for r in range(rows):
    u0,u1=r/rows,(r+1.38)/rows; n=25; 
    for i in range(-1,n+1):
        e=[]; o=.5*(r%2); w0,w1=(i+o+.02)/n,(i+o+.98)/n
        if w1<=0 or w0>=1: continue
        w0,w1=max(0.,w0),min(1.,w1); P=lambda u,w: (tl*(1-u)+bl*u)*(1-w)+(tr*(1-u)+br*u)*w; j=rng.normal()*.010; q=np.array([P(u0,w0),P(u0,w1),P(u1+j,w1),P(u1+j+.007,(w0+w1)/2),P(u1+j,w0)]); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32(q*16)],255,cv2.LINE_AA,4)
        x0,y0_=np.maximum(q.min(0).astype(int)-4,0); x1,y1_=q.max(0).astype(int)+5; m=m[y0_:y1_,x0:x1]; f=m/255.; D=cv2.distanceTransform((m>128).astype(np.uint8),cv2.DIST_L2,5); col=PALS[rng.integers(0,6)]*rng.uniform(.88,1.10); yy_=(np.arange(m.shape[0])/m.shape[0])[:,None]; T=col*((.62+.50*yy_)*(1+grain[y0_:y1_,x0:x1][:m.shape[0],:m.shape[1]]))[...,None]; ink=np.clip(3.0-D,0,1)[...,None]; T=T*(1-ink)+np.array([46,26,16.])*ink; R[y0_:y1_,x0:x1]=R[y0_:y1_,x0:x1]*(1-f[...,None])+T*f[...,None]; al[y0_:y1_,x0:x1]=np.maximum(al[y0_:y1_,x0:x1],f)
over(np.dstack([R,al]).astype(np.float32),0,0); timber(-2.33,1.085,-1.00,1.125,.92)
# a hand drew it: nothing is quite straight
gx,gy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32)); wx=cv2.GaussianBlur(rng.normal(size=(H,W)).astype(np.float32),(0,0),34); wy=cv2.GaussianBlur(rng.normal(size=(H,W)).astype(np.float32),(0,0),34); C[...,:3]*=C[...,3:4]; C=cv2.remap(C,gx+wx/wx.std()*2.6,gy+wy/wy.std()*2.6,cv2.INTER_CUBIC).clip(0,255); C[...,3]=C[...,3].clip(0,1); C[...,:3]/=np.maximum(C[...,3:4],1e-3)
o=C.copy(); o[...,3]*=255; Image.fromarray(o.clip(0,255).astype(np.uint8)).save('assets/plates/s34/house.png'); bg=np.full((H,W,3),(222,206,170),np.float32); v=bg*(1-C[...,3:4])+C[...,:3]*C[...,3:4]; Image.fromarray(v.clip(0,255).astype(np.uint8)).save('out/check/s34_r1/house.jpg',quality=92); print(W,H)
