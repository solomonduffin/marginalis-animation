"""finishes the draft frames of Blender (1280 x 720): to 1920 x 1080, sharpened, a fine paper grain; and where version 2 has the same view at full size (P, N1, the close view) its sharp land is kept and only sky and page are new.
    python -m kit.gpuq cpu "s15 ink" -- .venv/Scripts/python.exe scenes/s15/ink3.py [n,n,.. | home]"""
import sys,os,glob; sys.path[:0]=['scenes/s15','.']
import numpy as np,cv2,geo,geo3
cv2.setNumThreads(4); A,B='out/frames3d/s15_v3/','out/frames3d/s15_v3k/'; os.makedirs(B,exist_ok=True); W,H=1920,1080
rd=lambda p:cv2.imread(p).astype(np.float32)
def up(a,w,h,k=.7):
    b=cv2.resize(a,(w,h),interpolation=cv2.INTER_LANCZOS4); return b+(b-cv2.GaussianBlur(b,(0,0),1.5*w/1920))*k
def grain(a,seed=0): n=cv2.GaussianBlur(np.random.default_rng(seed).normal(0,1,a.shape[:2]).astype(np.float32),(0,0),.8); return a*(1+n[...,None]*.030)
def same(n):
    """1280 x 720: where the land and what stands on it is, by geometry; there the sharp picture of version 2 is as good as the new one"""
    q=geo3.state(n); c,r,u,f,F=geo.viewc(q['cam']); s=1280/1920; X,Y=np.meshgrid((np.arange(1280)+.5)/s-960,(np.arange(720)+.5)/s-540); D=f+X[...,None]/F*r-Y[...,None]/F*u; k=np.where(D[...,2]<-1e-4,-c[2]/np.minimum(D[...,2],-1e-4),1e6); gx,gy=c[0]+D[...,0]*k,c[1]+D[...,1]*k; R_=geo.ringN(q['k']) if geo.KE<=q['k']<=geo.KR1 else 1e6
    m=((k<1e5)&(gx>geo.X0[0,0]+.1)&(gx<geo.X0[0,-1]-.1)&(gy>geo.Y0.min()+.06)&(gy<geo.Y0.max()-.3)&(np.hypot(gx-geo.ARC[0],gy-geo.ARC[1])<R_*.995)&(q['k']!=geo.KE)).astype(np.float32)
    for w,M,_ in geo.place(q['t'],q['tp'],q['V'],c):
        if M is None or 'path' in w: continue
        a=cv2.imread(w['tex'],cv2.IMREAD_UNCHANGED)[...,3]; h_,w_=a.shape; u0,v0,u1,v1=w.get('crop',(0,0,1,1)); P=np.array([(-w['w']/2,0,0),(w['w']/2,0,0),(w['w']/2,0,w['h']),(-w['w']/2,0,w['h'])])@M[:3,:3].T+M[:3,3]; e=geo.pxc(P,q['cam'])
        if e[:,2].min()<.3: continue
        lo,hi=sorted((int(u0*w_),int(u1*w_))); a=a.copy(); a[:,:lo]=0; a[:,hi:]=0; a=cv2.GaussianBlur(a,(0,0),3); m=np.maximum(m,cv2.warpPerspective(a,cv2.getPerspectiveTransform(np.float32([(u0*w_,h_),(u1*w_,h_),(u1*w_,0),(u0*w_,0)]),((e[:,:2]+[960,540])*s).astype(np.float32)),(1280,720),flags=cv2.INTER_AREA).astype(np.float32)/255)
    old=cv2.resize(rd(f'out/frames3d/s15_r1/{n:05d}.png'),(1280,720),interpolation=cv2.INTER_AREA); new=cv2.resize(rd(f'{A}{n:05d}.png'),(1280,720),interpolation=cv2.INTER_AREA); d=cv2.GaussianBlur(np.abs(cv2.blur(old,(5,5))-cv2.blur(new,(5,5))).max(-1),(0,0),1.5)
    return cv2.GaussianBlur(np.clip((m-.45)*3,0,1),(0,0),.8)*np.clip((34-d)/12,0,1)
def joints(n,a):
    """B and F: the castle stands on four strips; seen from here their dark sides show as black bars. They are filled with the wall beside them"""
    q=geo3.state(n); m=np.zeros((H,W),np.uint8); l=a.mean(-1)
    for w,M,_ in geo.place(q['t'],q['tp'],q['V'],q['cam'][0]):
        if M is None or 'castle' not in w['tex']: continue
        for s in (-1,1):
            e=geo.pxc(np.array([(s*w['w']/2,0,z) for z in (0.,w['h']*.86)])@M[:3,:3].T+M[:3,3],q['cam'])[:,:2]+[960,540]; r=max(abs(e[0,1]-e[1,1])*.024,4.); cv2.fillPoly(m,[np.int32([e[0]+[-r,0],e[0]+[r,0],e[1]+[r,0],e[1]+[-r,0]])],255)
    m[l>96]=0; m=cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,3),np.uint8)),np.ones((5,7),np.uint8)); return cv2.inpaint(a.clip(0,255).astype(np.uint8),m,5,cv2.INPAINT_TELEA).astype(np.float32) if m.any() else a
def frame(n):
    a=up(rd(f'{A}{n:05d}.png'),W,H)
    if 2600<=n<2700 or n>=3000: a=joints(n,a)
    if n in range(2400,2450) and os.path.exists(f'out/frames3d/s15_rk/{n:05d}.jpg'): m=cv2.resize(same(n),(W,H))[...,None]; o=rd(f'out/frames3d/s15_rk/{n:05d}.jpg'); a=grain(a)*(1-m)+o*m
    elif n<2745 or n>=3000: a=grain(a,n//3 if n>=2600 else 0)
    return a
def home():
    """the close view: 1970 x 1110 out of a picture 3264 wide"""
    big=rd('out/frames3d/s15_r1/hr/t100.00.png'); ink=rd('out/frames3d/s15_rk/02400.jpg'); raw=rd('out/frames3d/s15_r1/02400.png'); u=lambda a:cv2.resize(a,(3264,1836),interpolation=cv2.INTER_LANCZOS4)
    m=np.abs(ink-raw).max(-1); m=np.clip((cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8)),(0,0),1.6)-9)/14,0,1); m=u(m)[...,None]; a=big*(1-m)+u(ink)*m; s=cv2.resize(same(2400),(3264,1836))[...,None]; a=up(rd(A+'02400.png'),3264,1836)*(1-s)+a*s; a=a+(a-cv2.GaussianBlur(a,(0,0),2.4))*.45; return grain(a,5)[465:1575,566:2536]
def save(p,a): cv2.imwrite(p+'.tmp.jpg',a.clip(0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,96]); os.replace(p+'.tmp.jpg',p)
if __name__=='__main__':
    L=[int(x) for x in sys.argv[1].split(',') if x!='home'] if len(sys.argv)>1 else [int(os.path.basename(p)[:5]) for p in glob.glob(A+'?????.png')]
    for n in sorted(L):
        o=f'{B}{n:05d}.jpg'
        if len(sys.argv)>1 or not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(f'{A}{n:05d}.png'): save(o,frame(n))
    if os.path.exists(A+'02400.png') and (len(sys.argv)<2 or 'home' in sys.argv[1]): save(B+'home.jpg',home())
