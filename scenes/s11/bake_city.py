"""parts for the first seconds, made from pieces that are in the film already: the red hat in one clear red, the man's laughing head (jaw let down, the open mouth of the Fool's set), his own hair blown out in four poses.
.venv/Scripts/python.exe scenes/s11/bake_city.py"""
import numpy as np,cv2,os
O='assets/cut/s11/'; K='assets/cut/cast/'
rd=lambda p:cv2.imread(p,-1).astype(np.float32)
def save(n,a): cv2.imwrite(O+n,np.clip(a,0,255).astype(np.uint8))
def over(dst,src,x,y):
    h,w=src.shape[:2]; r=dst[y:y+h,x:x+w]; a=src[...,3:]/255; b=r[...,3:]/255; al=a+b*(1-a); r[...,:3]=(src[...,:3]*a+r[...,:3]*b*(1-a))/np.maximum(al,1e-4); r[...,3:]=al*255
# ---- the hat: vermilion above, dark crimson below (it was half pink)
h=rd(K+'hat_of_order.png'); L=h[...,:3]@np.array([.114,.587,.299],np.float32)/255; al=(h[...,3]>128).astype(np.uint8); d=cv2.distanceTransform(cv2.copyMakeBorder(al,1,1,1,1,cv2.BORDER_CONSTANT),cv2.DIST_L2,3)[1:-1,1:-1]
pink=np.clip((h[...,0]/np.maximum(h[...,2],1)-.42)/.22,0,1)                       # much blue in it: the pale lining
ramp=lambda L,cs:np.stack([np.interp(L,[0,.25,.45,.7,1.],[c[i] for c in cs]) for i in range(3)],-1)      # BGR
red=ramp(L,[(8,6,30),(18,14,120),(26,34,208),(60,96,240),(160,190,255)]); low=ramp(L*.62,[(10,6,26),(20,12,84),(30,20,142),(44,34,176),(90,90,220)])
c=red*(1-pink[...,None])+low*pink[...,None]; e=np.clip((d-3.5)/2.5,0,1)[...,None]*(1-0); keep=(h[...,2]>190)&(h[...,1]>170)&(d<7); e=np.where(keep[...,None],0,np.maximum(e,1-keep[...,None]*1.)); o=h.copy(); o[...,:3]=h[...,:3]*(1-e)+c*e; save('redhat.png',o)
# ---- the laughing head
g=rd(K+'vil_green/head_happy.png'); H,W=g.shape[:2]; J=30; o=np.zeros((H+J+14,W+10,4),np.float32); xx,yy=np.meshgrid(np.arange(W),np.arange(H)); cut=182+.10*(xx-150)               # everything under this line, from x=150 on, is the jaw with the beard
jaw=np.clip((yy-cut)/3,0,1)*np.clip((xx-146)/5,0,1); jw=g.copy(); jw[...,3]*=jaw; over(o,g,0,0); over(o,jw,0,J)
m=rd('assets/cut/fool/motley/mouth_laugh.png'); a=m[...,3]; ys,xs=np.where(a>20); m=m[90:ys.max()+1,80:400]; m=cv2.resize(m,(104,106),interpolation=cv2.INTER_AREA); M=cv2.getRotationMatrix2D((52,53),-5,1); M[:,2]+=5; m=cv2.warpAffine(m,M,(116,118)); m[...,:3]*=np.array([.92,.94,.98]); over(o,m,141,139); save('laugh_green.png',o)
# ---- his hair, blown out: a strip of the painted hair bent into waving locks
s=rd(K+'vil_green/head.png'); strip=cv2.resize(s[62:212,42:92,:3],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); sh,sw=strip.shape[:2]
def lock(LN,w0,ph,am,n):
    hh=170; o=np.zeros((hh,LN+20,4),np.float32); x=np.arange(LN+20)[None].repeat(hh,0).astype(np.float32); y=np.arange(hh)[:,None].repeat(LN+20,1).astype(np.float32); u=np.clip((x-8)/LN,0,1)
    yc=hh/2+am*np.sin(u*6.6-ph)*u**.8+.18*am*np.sin(u*15-ph*1.7+n)*u; w=w0*(1-u**2.2)*(.82+.18*np.sin(u*3+.6))+2.0; v=(y-yc)/np.maximum(w,.1); c=cv2.remap(strip,np.float32(np.clip((v*.5+.5)*(sw-2),0,sw-2)),np.float32((u*.96+.02)*(sh-2)),cv2.INTER_LINEAR); lines=np.abs(np.sin(v*4.2+u*3+n))**10; c=c*(1-.55*lines[...,None])
    ed=np.clip((w-np.abs(y-yc)),-9,99); ink=np.clip((3.6-ed)/1.6,0,1)[...,None]; c=c*(1-ink)+np.array([18,24,34],np.float32)*ink; rim=np.clip((-.6-ed)/1.2,0,1)[...,None]; c=c*(1-rim)+np.array([150,186,204],np.float32)*rim; o[...,:3]=c; o[...,3]=255*np.clip((ed+4.2)/1.4,0,1)*np.clip((x-2)/6,0,1)*(u<1); return o
for ph in range(4):
    C=np.zeros((620,760,4),np.float32)          # double size: head pixel (x,y) lies at (2x-260, 2y+120)
    for n,(x,y,LN,w0,an,am) in enumerate(((236,122,200,24,18,20),(168,22,300,32,-27,28),(226,94,260,29,3,24),(208,50,300,34,-12,30))):
        k=lock(LN,w0,ph*1.571+n*1.1,am,n); q=np.zeros((700,900,4),np.float32); M=cv2.getRotationMatrix2D((8,85),-an,1); M[:,2]+=(2*x-260-8+60,2*y+120-85+40); k[...,:3]*=k[...,3:]/255; w=cv2.warpAffine(k,M,(900,700),flags=cv2.INTER_LINEAR); w[...,:3]/=np.maximum(w[...,3:]/255,1e-3); over(C,w[40:660,60:820],0,0)
    save(f'hair_{ph}.png',C)
