"""hair3.png, only for the fall (22.625 on), when the tower no longer stands before it: the small red face low in the breast is covered with the painting's own strands
from just above it, and six slits in the strands are closed. Run after bake_hair.py."""
import cv2,numpy as np
cv2.setNumThreads(4); D='assets/cut/s12/form/'; h=cv2.imread(D+'hair2.png',-1); o=h.copy()
x0,x1,y0,y1,dy=846,1000,1036,1246,184
m=np.zeros(h.shape[:2],np.float32); hole=(h[...,3]<250).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(hole,connectivity=8)
c=l[1150,925]; assert c>0 and 5000<s[c,4]<40000,s[c]; print('face',s[c]); m=cv2.GaussianBlur(cv2.dilate((l==c).astype(np.uint8),np.ones((15,15),np.uint8)).astype(np.float32),(0,0),3.5)[...,None]
src=np.roll(h,dy,0); ok=src[...,3:].astype(np.float32)/255; print('source open',float((ok*m).sum()/m.sum()))
o=(h*(1-m)+src*m); o[...,3:]=np.maximum(h[...,3:],src[...,3:]*m); 
rgb=np.where(m>0,o[...,:3],h[...,:3]); f=(h[...,3:]/255.)*(1-m); rgb=np.where(m>0,(h[...,:3]*f+src[...,:3]*m)/np.maximum(f+m,1e-3),h[...,:3]); o=np.concatenate([rgb,np.clip(np.maximum(o[...,3:],h[...,3:]),0,255)],2).clip(0,255).astype(np.uint8)
t=np.zeros(h.shape[:2],np.uint8)
for i in range(1,n):
    if 3<s[i,4]<400 and 600<s[i,0]<1300 and 300<s[i,1]<1000: t[l==i]=1
t=cv2.dilate(t,np.ones((7,5),np.uint8)); fill=cv2.inpaint(o[...,:3],t,5,cv2.INPAINT_TELEA); o[...,:3]=np.where(t[...,None]>0,fill,o[...,:3]); o[...,3]=np.where(t>0,255,o[...,3])
# thorns of the old ground colour at the edges of the hands: strands laid over them. (centre, polygon round it, where the strands come from)
for (x,y),P,(dx,dy_) in (((489,578),[(-14,16),(3,-10),(7,9),(-4,11)],(-14,-14)),((441,611),[(-7,-4),(4,-1),(2,6),(-1,8)],(-14,-6)),((1197,704),[(-7,10),(-5,3),(5,-10),(7,-2),(0,11)],(-14,0)),((595,906),[(-7,-4),(5,-3),(4,3),(1,10)],(-12,-12)),
    ((1056,914),[(-6,-7),(-1,-6),(2,7),(-3,6)],(-14,0)),((1292,576),[(-7,-3),(0,-3),(1,3),(-6,3)],(-14,4)),((713,922),[(1,-30),(5,-30),(5,5),(-4,15),(-3,8),(0,-5)],(14,0))):
    k=np.zeros((60*8,60*8),np.uint8); cv2.fillPoly(k,[((np.array(P,np.float32)+30)*8).astype(np.int32)],255); k=cv2.GaussianBlur(cv2.resize(k,(60,60),interpolation=cv2.INTER_AREA),(0,0),.7).astype(np.float32)[...,None]/255
    w=o[y-30:y+30,x-30:x+30].astype(np.float32); v=o[y-30+dy_:y+30+dy_,x-30+dx:x+30+dx].astype(np.float32); al=w[...,3:]/255; vk=k*v[...,3:]/255; na=vk+al*(1-vk); rgb=(v[...,:3]*vk+w[...,:3]*al*(1-vk))/np.maximum(na,1e-3); o[y-30:y+30,x-30:x+30]=np.concatenate([np.where(na>.004,rgb,w[...,:3]),na*255],2).clip(0,255).astype(np.uint8)
cv2.imwrite(D+'hair3.png',o); q=o[300:1300,560:1300]; a=q[...,3:]/255.; cv2.imwrite('C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/s12/hair3.jpg',(q[...,:3]*a+np.array([200,0,200])*(1-a)).astype(np.uint8))
