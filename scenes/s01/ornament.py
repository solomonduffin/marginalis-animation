"""The brass of the clasps carried gothic letters. No letters in this film: the panel gets a vine with leaves and a bead border, cut into the same scanned brass."""
import cv2,numpy as np
P='assets/plates/s01/'; a=cv2.imread(P+'strap_letters_old.jpg').astype(np.float32); h,w=a.shape[:2]; r=np.random.default_rng(8); x0,x1,y0,y1=0,756,31,211; K=4
def nz(h,w,s): return cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),s)*s*1.8
m=np.zeros(((y1-y0)*K,(x1-x0)*K),np.uint8); H,W=m.shape; cy=H/2; per=252*K; amp=43*K; X=np.arange(-per,W+per,4.); Y=cy+amp*np.sin(X/per*2*np.pi); cv2.polylines(m,[np.stack([X,Y],1).astype(np.int32)],False,255,11*K,cv2.LINE_AA)
def leaf(x,y,ang,L,wd):
    u=np.linspace(0,1,24); q=wd*np.sin(np.pi*u**.8)*(1+.22*np.cos(u*18)); pts=np.r_[np.stack([u*L,q],1),np.stack([u*L,-q],1)[::-1]]; c,s=np.cos(ang),np.sin(ang); pts=pts@np.array([[c,s],[-s,c]])+[x,y]; cv2.fillPoly(m,[pts.astype(np.int32)],255,cv2.LINE_AA)
for k in range(-1,5):
    for sg,ph in((-1,.25),(1,.75)):
        xc=(k+ph)*per; yc=cy+amp*np.sin(ph*2*np.pi); C=np.array([xc+4*K,cy-(yc-cy)*.42]); q=xc-.235*per; S0=np.array([q,cy+amp*np.sin(q/per*2*np.pi)]); d=S0-C; r0=np.hypot(*d); a0=np.arctan2(d[1],d[0]); u=np.linspace(0,1,90); th=a0-sg*u*7.6*(1 if sg else 1); rr=r0*(1-u)**1.0*(1-.35*np.sin(np.pi*u))+9*K*u
        pts=np.stack([C[0]+rr*np.cos(th),C[1]+rr*np.sin(th)],1); cv2.polylines(m,[pts.astype(np.int32)],False,255,8*K,cv2.LINE_AA); cv2.circle(m,(int(pts[-1,0]),int(pts[-1,1])),8*K,255,-1,cv2.LINE_AA)
        for da in(-.9,.9): leaf(xc+da*62*K,cy+amp*np.sin((ph+da*62*K/per)*2*np.pi),(-np.pi/2 if yc<cy else np.pi/2)+da*.35,30*K,9*K)
for x in range(9*K,W,18*K): [cv2.circle(m,(x,yy),5*K,255,-1,cv2.LINE_AA) for yy in(8*K,H-8*K)]
m=cv2.resize(m,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA).astype(np.float32)/255; m=np.clip(cv2.GaussianBlur(m+.10*nz(*m.shape,3),(0,0),.9)*1.6-.3,0,1)[...,None]
sm=a[60:200,772:884]; t=np.hstack([sm,sm[:,::-1]]); t=np.tile(t,(2,1+(x1-x0)//t.shape[1],1)); t[140:280]=t[140:280][::-1]; hi=t[:y1-y0,:x1-x0]*(1+.05*nz(y1-y0,x1-x0,40))[...,None]
lo=np.array([72,86,92.])*(1+.16*nz(y1-y0,x1-x0,1.2)+.10*np.sign(np.sin(np.arange(y1-y0)*1.15))[:,None])[...,None]; b=hi*m+lo*(1-m); e=cv2.GaussianBlur(m[...,0],(0,0),2.2); gy,gx=np.gradient(e); b*=(1+np.clip(-(gx*.7+gy*1.)*3.2,-.45,.45))[...,None]
f=np.ones((y1-y0,x1-x0),np.float32); f[:3]=np.linspace(0,1,3)[:,None]; f[-3:]=np.linspace(1,0,3)[:,None]; f[:,-3:]*=np.linspace(1,0,3); o=a.copy(); o[y0:y1,x0:x1]=b*f[...,None]+a[y0:y1,x0:x1]*(1-f[...,None])
o[:y0-2,:762]=a[:y0-2,:762]; cv2.imwrite(P+'strap.jpg',o.clip(0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95])
# the two plates on the cover carried letters too
import os
if not os.path.exists(P+'cover_letters_old.jpg'): os.rename(P+'cover.jpg',P+'cover_letters_old.jpg'); os.rename(P+'cover_h.png',P+'cover_h_letters_old.png')
c=cv2.imread(P+'cover_letters_old.jpg').astype(np.float32); hh=cv2.imread(P+'cover_h_letters_old.png',0).astype(np.float32); s=c.shape[1]/1400.
for bx in((1181,217,1339,289),(1201,658,1343,729)):
    X0,Y0,X1,Y1=[int(v*s) for v in bx]; w_,h_=X1-X0,Y1-Y0; mm=cv2.resize(m[:,118:118+504],(w_,h_),interpolation=cv2.INTER_AREA); mm=mm if mm.ndim==3 else mm[...,None]
    pl=c[int(240*s):int(265*s),int(1344*s):int(1362*s)].reshape(-1,3); col=np.percentile(pl,62,axis=0); hi=col*(1+.07*nz(h_,w_,9)+.035*nz(h_,w_,1.2))[...,None]; lo=np.array([38,58,72.])*(1+.18*nz(h_,w_,1.3)+.10*np.sign(np.sin(np.arange(h_)*1.0))[:,None])[...,None]; b=hi*mm+lo*(1-mm); e=cv2.GaussianBlur(mm[...,0],(0,0),2.2); gy,gx=np.gradient(e); b*=(1+np.clip(-(gx*.7+gy)*3.4,-.45,.5))[...,None]
    f=np.minimum(np.minimum(np.arange(w_),w_-1-np.arange(w_))[None],np.minimum(np.arange(h_),h_-1-np.arange(h_))[:,None]); f=np.clip(f/6.,0,1)[...,None]; c[Y0:Y1,X0:X1]=b*f+c[Y0:Y1,X0:X1]*(1-f); hh[Y0:Y1,X0:X1]=(255*(.47+.26*cv2.GaussianBlur(mm[...,0],(0,0),1.6)))*f[...,0]+hh[Y0:Y1,X0:X1]*(1-f[...,0])
cv2.imwrite(P+'cover.jpg',c.clip(0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,94]); cv2.imwrite(P+'cover_h.png',hh.clip(0,255).astype(np.uint8))
