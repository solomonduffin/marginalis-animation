"""Round c1r1: (1) the pale paper rim is taken off cap, ears and tassels of the Fool and off the Marotte (it shone like a halo against the light);
(2) the Marotte's head in five turns (-2..2), so that she can shake it: the hood keeps its outline, the face slides round inside it. Writes assets/cut/s03/p_t9_*.png"""
import cv2,numpy as np
D='assets/cut/fool/motley/'; O='assets/cut/s03/p_t9_'
def trim(n,W,up):
    a=cv2.imread(D+n+'.png',-1).astype(np.float32)/255; a=cv2.copyMakeBorder(a,0,0,0,0,cv2.BORDER_CONSTANT)
    b=a[...,:3]; al=a[...,3]; Y=b@np.array([.11,.59,.3],np.float32); S=b.max(-1)-b.min(-1); d=cv2.distanceTransform((cv2.copyMakeBorder(al,1,1,1,1,cv2.BORDER_CONSTANT,value=0)>.5).astype(np.uint8),cv2.DIST_L2,5)[1:-1,1:-1]
    pale=((Y>.52)&(S<.42)).astype(np.uint8); out=(al<=.5).astype(np.uint8); g=out.copy()
    for i in range(W+3): g=np.maximum(g,cv2.dilate(cv2.copyMakeBorder(g,1,1,1,1,cv2.BORDER_CONSTANT,value=1),np.ones((3,3),np.uint8))[1:-1,1:-1]*np.maximum(pale,(d<1.6).astype(np.uint8))*(d<=W+1))
    k=1-g; k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); k=cv2.GaussianBlur(k.astype(np.float32),(0,0),1.6 if n=='m_head' else 2.6 if n[:2]=='m_' else 1.1); k=np.clip((k-.35)/.4,0,1); d2=cv2.distanceTransform((k>.5).astype(np.uint8),cv2.DIST_L2,5)
    e=np.clip(1-d2/(6.3 if n=='m_head' else 2.3),0,1)[...,None]; c=b*(1-.72*e*np.array([1,1,1],np.float32))      # a thin dark pen line in its place
    o=np.dstack([c,al*k]); print(n,a.shape,'kept',float((al*k).sum()/al.sum())); return (o.clip(0,1)*255).astype(np.uint8)
for n in 'crest earL earR tasL tasR tasC tasD m_crest m_earL m_earR'.split(): cv2.imwrite(O+n+'.png',trim(n,dict(m_crest=60,m_earL=11,m_earR=11).get(n,5),1))
h=trim('m_head',14,1); H,Wd=h.shape[:2]; Y,X=np.mgrid[0:H,0:Wd].astype(np.float32); al=h[...,3]>128
L=np.array([np.argmax(r) if r.any() else 0 for r in al],np.float32); R=np.array([Wd-1-np.argmax(r[::-1]) if r.any() else Wd-1 for r in al],np.float32); L=cv2.GaussianBlur(L[:,None],(1,0),1,sigmaY=20) if 0 else L; vy=np.clip((820-Y)/260,0,1); vy=vy*vy*(3-2*vy)
C=275.
f=h.astype(np.float32)/255; ms=(f[...,3]<.98).astype(np.uint8); nb=cv2.distanceTransformWithLabels(ms,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)[1]; lut=np.zeros((nb.max()+1,3),np.float32); lut[nb[ms==0]]=f[ms==0][:,:3]; col=lut[nb]      # the colours go on past the edge, so that no black gets in
for i in(-2,-1,0,1,2):
    s=52.*i; xl=L[:,None]+18; xr=R[:,None]-18; c=np.clip(C+s,xl+40,xr-40)      # piecewise: what lies at C now lies at C+s; the outline stays
    u=np.where(X<c,xl+(X-xl)*(C-xl)/(c-xl),xr-(xr-X)*(xr-C)/(xr-c)); core=s*1.; w=np.exp(-((X-c)/170.)**4); u2=w*(X-s)+(1-w)*u; u2=np.where((X<xl)|(X>xr),X,u2); u2=X+(u2-X)*vy
    o=np.dstack([cv2.remap(col,u2.astype(np.float32),Y,cv2.INTER_CUBIC),f[...,3]]); cv2.imwrite(O+f'm_head_{i}.png',(o.clip(0,1)*255).astype(np.uint8))
k=cv2.imread('assets/cut/s03/k_m_head.png',-1).astype(np.float32); Yk,Xk=np.mgrid[0:k.shape[0],0:k.shape[1]]; e=np.clip(1.5-((Xk-285)/250.)**2-((Yk-330)/340.)**2,0,1); k[...,:3]=np.maximum(k[...,:3],(e*.82*255)[...,None]*k[...,3:]/255); cv2.imwrite('assets/cut/s03/k_t9_m_head.png',k.clip(0,255).astype(np.uint8))      # the light falls on her whole face
# the stump without its flat brown disc (the owl used to hide it): the cut face gets rings and the colour of old wood
a=cv2.imread('assets/cut/s03/p_stump2.png',-1); g=cv2.imread('assets/cut/s03/p_stump2_g.png',-1); f=a.astype(np.float32); Y,X=np.mgrid[0:a.shape[0],0:a.shape[1]].astype(np.float32); m=((f[...,2]>f[...,1]*.92)&(f[...,2]>28)&(a[...,3]>128)&(Y<520)&(X>380)&(X<860)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); m=cv2.dilate(m,np.ones((7,7),np.uint8)); w=cv2.GaussianBlur(m.astype(np.float32),(0,0),2.)[...,None]
r=np.random.default_rng(4); N=lambda s:(lambda n:n/n.std())(cv2.GaussianBlur(r.normal(size=a.shape[:2]).astype(np.float32),(0,0),s)); th=np.radians(-32); u=(X-625)*np.cos(th)+(Y-325)*np.sin(th); v=(-(X-625)*np.sin(th)+(Y-325)*np.cos(th))*1.75; d=np.hypot(u,v)+N(14)*5+N(4)*1.5; ring=.5+.5*np.sin(d/5.2); L=np.clip(.62+.30*ring+N(1.6)*.10-.25*np.clip(d/250-.5,0,1),.2,1.2)[...,None]*np.array([42,57,43],np.float32)
f[...,:3]=f[...,:3]*(1-w)+L*w; cv2.imwrite('assets/cut/s03/p_stump9.png',f.clip(0,255).astype(np.uint8)); q=g.astype(np.float32); q[...,:3]*=(1-.72*w); cv2.imwrite('assets/cut/s03/p_stump9_g.png',q.clip(0,255).astype(np.uint8)); print('disc',int(m.astype(int).sum()))
