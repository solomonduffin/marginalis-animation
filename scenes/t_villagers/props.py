"""Trumpet, banner and spear, all made from pixels of the same manuscript. python scenes/t_villagers/props.py"""
from build import *
def load(f): return np.asarray(Image.open(W+f+'.jpg').convert('RGB'))
def strip(A,a,b,hw):
    """straighten a strip of the scan running from a to b, half width hw -> array (2hw, len)"""
    a,b=np.array(a,float),np.array(b,float); L=int(np.linalg.norm(b-a)); u=(b-a)/L; v=np.array([-u[1],u[0]]); S_,V=np.meshgrid(np.arange(L),np.arange(-hw,hw)); return cv2.remap(A,(a[0]+S_*u[0]+V*v[0]).astype(np.float32),(a[1]+S_*u[1]+V*v[1]).astype(np.float32),cv2.INTER_LANCZOS4)
def finish(rgb,m,out,rim=6,inkw=0,seed=2):
    p=rim+6; rgb=cv2.copyMakeBorder(rgb.astype(np.float32),p,p,p,p,cv2.BORDER_REPLICATE); m=np.pad(m.astype(np.float32),p)
    if inkw: d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); k=np.clip(inkw*(1+.25*noise(m.shape,8,seed))-d+.5,0,1)[...,None]*.93; rgb=rgb*(1-k)+INK*k
    d=cv2.GaussianBlur(cv2.distanceTransform((m<.5).astype(np.uint8),cv2.DIST_L2,5),(0,0),1.4); al=np.maximum(np.clip(rim*(1+.16*noise(m.shape,22,seed+1))-d+.5,0,1),m); mm=m[...,None]; rgb=rgb*mm+(PAPER+(noise(m.shape,1.2,5)*5)[...,None])*(1-mm); Image.fromarray(np.dstack([np.clip(rgb,0,255),al*255]).astype(np.uint8)).save(out); print(out,m.shape); return p
C='assets/cut/cast/'; T_='assets/cut/_tmp/vil/'
def trumpet():
    A=load('grapes_giant'); s=grade(strip(A,(2275,1213),(2560,1262),13)); L=640; H=170; base=np.concatenate([s,s[:,::-1],s],1)[:,:L]; base=cv2.resize(base,(L,52),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    x=np.arange(L); u=x/L; r=8+7*u+44*np.clip((u-.80)/.20,0,1)**2.1; r+=5*np.exp(-((x-14)/9.)**2)+4*np.exp(-((x-250)/9.)**2)+5*np.exp(-((x-500)/10.)**2); Y,X=np.mgrid[0:H,0:L].astype(np.float32); v=(Y-H/2)/r[None]; M=(np.abs(v)<1).astype(np.float32); G=cv2.remap(base,X,(v*25*.86+26).astype(np.float32),cv2.INTER_LINEAR); G*=(1.10-.38*np.clip(v,0,1)**2-.10*(v<-.6))[...,None]
    ring=np.zeros_like(M)
    for cx in(250,500): ring=np.maximum(ring,np.exp(-((X-cx-10)/2.2)**4)+np.exp(-((X-cx+10)/2.2)**4))
    bell=((X-(L-9))/9.)**2+((Y-H/2)/r[-1])**2; k=np.clip(ring,0,1)[...,None]*.8; G=G*(1-k)+INK*k; dark=np.clip((1-bell)*4,0,1)[...,None]; G=G*(1-dark)+np.array([92,58,28],np.float32)*dark; edge=np.clip(1-np.abs(np.sqrt(np.maximum(bell,0))-1)*r[-1]/4*.35,0,1)[...,None]*(X>L-24)[...,None]; G=G*(1-edge*.85)+INK*edge*.85
    M=np.maximum(M*(X<L-9),(bell<1)*1.); return finish(G,cv2.GaussianBlur(M,(0,0),.8),C+'trumpet.png',6,3.2)
def banner():
    A=load('two_walkers'); q=grade(load('grapes_giant')[1860:2150,3440:3700]); h,w=q.shape[:2]; m=pm((h,w),f"6,4 {w-6},4 {w-10},{h-40} {w-20},{h-8} {w*.75},{h-70} {w/2},{h-14} {w*.25},{h-66} 20,{h-6} 10,{h-40}",np.array([0,0])); return finish(q,cv2.GaussianBlur(m,(0,0),.8),C+'trumpet_banner.png',6,5)
def spear():
    A=load('log_hut'); s=grade(strip(A,(3083,40),(2835,905),60)); Image.fromarray(np.rot90(s,-1).astype(np.uint8)).save(T_+'spear_strip.png'); s=np.rot90(s,-1).astype(np.float32); L=1820; W2=s.shape[1]; out=np.zeros((L,W2,3),np.float32); m=np.zeros((L,W2),np.float32); y0,y1=450,790; per=y1-y0; Y=np.arange(L); X=np.arange(W2)
    out[:450]=s[:450]; hw=12.5
    for y in range(440,L):
        q=(y-y0)%per; sy=y0+q; c=lambda a:44.5+(a-440)*.013
        row=lambda a:np.stack([np.interp(np.clip(X-46,-hw,hw)+c(a),X,s[min(int(a),s.shape[0]-1),:,k]) for k in range(3)],1)
        r=row(sy)
        if q>per-24: w=(q-(per-24))/24.; r=r*(1-w)+row(max(y0,sy-per))*w
        out[y]=r; m[y]=np.clip(hw+1.5-np.abs(X-46),0,1)
    m=np.maximum(m,pm(m.shape,"61,8 67,30 79,110 89,190 89,220 77,320 73,392 79,408 105,420 102,434 70,440 58,446 32,446 28,438 2,420 8,406 25,411 27,395 15,250 7,200 21,120 44,45 56,30",np.array([0,0]))); d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); k=np.clip(3.2-d+.5,0,1)[...,None]*(Y>446)[:,None,None]; out=out*(1-k*.85)+INK*k*.85
    return finish(out,cv2.GaussianBlur(m,(0,0),.8),C+'spear.png',6,0)
if __name__=='__main__': trumpet(); banner(); spear()
