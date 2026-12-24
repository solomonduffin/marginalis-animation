"""s10: parts for the tug of war. heads: the singer's jaw drops (three heads made from the cast's own); sky3: the lapis with the stars taken out round the singer.
notes: the square notes as painted scraps of vellum
python scenes/s10/bake5.py heads sky3 notes"""
import sys,numpy as np,cv2
cv2.setNumThreads(4); G='assets/cut/cast/golden/'; C='assets/cut/s10/'; P='assets/plates/s10/'
rd=lambda f:cv2.imread(f,cv2.IMREAD_UNCHANGED)
def jaw(im,y0,d):
    """the chin goes down by d: the cheek from the nose to the chin stretches softly, the neck gives way. Hair and halo stay as they are"""
    h,w=im.shape[:2]; Y=np.arange(h,dtype=np.float32); a0,a1,y1=y0-20.,y0+46.,h-26.; src=np.interp(Y,[0,a0,a1+d,y1,h],[0,a0,a1,y1,h]).astype(np.float32)
    X=np.arange(w,dtype=np.float32); wd=np.clip(1-(np.abs(X-236)-58)/26.,0,1); wd=wd*wd*(3-2*wd); base=np.repeat(Y[:,None],w,1); M0=np.repeat(X[None],h,0); M1=base+(src[:,None]-base)*wd[None,:]
    a=im.astype(np.float32); a[...,:3]*=a[...,3:]/255; o=cv2.remap(a,M0,M1.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT); al=np.clip(o[...,3:],1,255); o[...,:3]=np.clip(o[...,:3]*255/al,0,255); return np.clip(o,0,255).astype(np.uint8)
def mouth(im,cx,cy,rx,ry,tilt=-6,tongue=True):
    """an open mouth in the hand of the page: ink outline, vermilion lips, dark inside, a tongue, a row of teeth"""
    K=8; h,w=im.shape[:2]; L=np.zeros((h*K//2,w*K//2,4),np.uint8); k=K/2; t=np.linspace(0,2*np.pi,90); r=np.radians(tilt); rng=np.random.default_rng(4); wob=1+.035*np.convolve(rng.normal(size=96),np.ones(7)/7,'valid')
    def ell(a,b,dx=0,dy=0,top=1.):
        x=np.cos(t)*a*wob; y=np.sin(t)*b*wob; y=np.where(y<0,y*top,y); x=x*(1-.16*(y/b)); return np.stack([(cx+dx+x*np.cos(r)-y*np.sin(r))*k,(cy+dy+x*np.sin(r)+y*np.cos(r))*k],1).round().astype(np.int32)
    F=lambda p,c:cv2.fillPoly(L,[p],c,cv2.LINE_AA)
    F(ell(rx+6.5,ry+6.5),(30,34,58,255)); F(ell(rx+4.5,ry+4.5),(58,72,206,255)); F(ell(rx+.8,ry+.8),(28,24,52,255)); F(ell(rx,ry),(26,18,44,255))
    m=np.zeros(L.shape[:2],np.uint8); cv2.fillPoly(m,[ell(rx,ry)],255); n=np.zeros_like(m)
    if tongue: cv2.fillPoly(n,[ell(rx*.74,ry*.42,-1,ry*.70)],255); q=(cv2.min(m,n)>0); L[q]=(74,82,196,255)
    n[:]=0; cv2.fillPoly(n,[ell(rx*.86,ry*.24,0,-ry*.88)],255); q=(cv2.min(m,n)>0); L[q]=(206,226,236,255)
    s=cv2.resize(L,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32); a=s[...,3:]/255; o=im.astype(np.float32); o[...,:3]=o[...,:3]*(1-a)+s[...,:3]/np.maximum(a,1e-3)*a*a; o[...,3:]=np.maximum(o[...,3:],s[...,3:]); return np.clip(o,0,255).astype(np.uint8)
def heads():
    s,m=rd(G+'head_sing.png'),rd(G+'head_smile.png'); MX,MY=262,293
    out={'wide':mouth(jaw(s,MY,40),MX-3,MY+19,24,31),'half':mouth(jaw(s,MY,20),MX-1,MY+9,19,19),'oh':mouth(jaw(m,MY,14),MX,MY+7,11,13,tongue=False)}
    for n,i in out.items(): cv2.imwrite(C+f'golden_{n}.png',i)
    V=np.concatenate([np.where(i[...,3:]>127,i[...,:3],np.uint8([120,60,30])) for i in out.values()],1); cv2.imwrite(sys.argv[-1] if sys.argv[-1].endswith('.png') else C+'../../plates/s10/heads_check.png',cv2.resize(V,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC))
def sky3():
    """whole stars go, none is cut in half. the ellipse is in world units of the shot (sky 2360 wide, centre 0,0)"""
    s=rd(P+'sky.jpg'); b=np.load(P+'_blue.npy'); print(s.shape,b.shape,b.dtype); d=np.abs(s.astype(int)-b.astype(int)).sum(2); d2=np.abs(s.astype(int)-b[...,::-1].astype(int)).sum(2)
    if d2.mean()<d.mean(): b=b[...,::-1]; d=d2
    m=(cv2.GaussianBlur(d.astype(np.float32),(0,0),2)>46).astype(np.uint8); m=cv2.dilate(m,np.ones((9,9),np.uint8)); n,lab,st,ce=cv2.connectedComponentsWithStats(m); k=2360/3600.; h=s.shape[0]; kill=np.zeros(n,bool)
    for i in range(1,n): x,y=(ce[i][0]-1800)*k,(ce[i][1]-h/2)*k; kill[i]=((x-640)/430)**2+((y+225)/225)**2<1
    a=cv2.GaussianBlur(cv2.dilate(kill[lab].astype(np.uint8),np.ones((13,13),np.uint8)).astype(np.float32),(0,0),3)[...,None]; o=np.clip(s*(1-a)+b*a,0,255).astype(np.uint8); cv2.imwrite(P+'sky3.jpg',o,[cv2.IMWRITE_JPEG_QUALITY,95]); print('stars out',kill.sum(),'of',n-1,'mean diff',d.mean())
    cv2.imwrite(P+'sky3_check.jpg',cv2.resize(o,(1200,int(1200*h/3600)),interpolation=cv2.INTER_AREA))
def notes():
    """square notes, drawn by script like the ones on the scroll, as painted scraps of vellum: vermilion (sung) and ink (knocked off), each plain and with a stem"""
    import scipy.ndimage as nd
    rng=np.random.default_rng(11)
    N=lambda sg,sh:(lambda n:(n-n.mean())/n.std())(cv2.GaussianBlur(rng.normal(size=sh).astype(np.float32),(0,0),sg))
    for k,(stem,col,name) in enumerate(((0,(40,58,196),'red_a'),(1,(40,58,196),'red_b'),(0,(30,30,42),'ink_a'),(1,(30,30,42),'ink_b'))):
        h,w=330,220; m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.int32([[44,46],[172,40],[178,150],[50,156]])],255)
        if stem: cv2.fillPoly(m,[np.int32([[158,120],[178,118],[176,284],[162,288]])],255)
        d=nd.distance_transform_edt(m>0)-nd.distance_transform_edt(m==0)+1.1*N(9,(h,w))+.7*N(2.5,(h,w)); paint=np.clip(d/1.6+.5,0,1); paper=np.clip((d+13+2.*N(14,(h,w)))/1.6+.5,0,1)
        base=np.float32([176,206,224])*(1+.035*N(22,(h,w))+.02*N(1.2,(h,w)))[...,None]
        edge=np.clip(1-(d+13)/7,0,1)[...,None]; base=base*(1-.42*edge)
        X=np.arange(w,dtype=np.float32)[None]; stroke=N(1.,(h,w)); stroke=cv2.GaussianBlur(stroke,(0,0),sigmaX=14,sigmaY=.9); stroke/=stroke.std()
        pig=np.float32(col)*(1+.10*stroke+.09*N(10,(h,w))+.05*N(1.2,(h,w)))[...,None]; pig=pig*(1-.38*np.clip(1-d/7,0,1))[...,None]; wear=np.clip((N(2.2,(h,w))+.55*N(8,(h,w))-2.0)*1.3,0,1)*.75
        p=(paint*(1-wear))[...,None]; o=base*(1-p)+pig*p; cv2.imwrite(C+f'note_{name}.png',np.dstack([np.clip(o,0,255),paper*255]).astype(np.uint8))
    V=np.concatenate([(lambda i:i[...,:3]*(i[...,3:]/255.)+np.float32([120,62,24])*(1-i[...,3:]/255.))(rd(C+f'note_{n}.png').astype(np.float32)) for n in('red_a','red_b','ink_a','ink_b')],1); cv2.imwrite(sys.argv[-1] if sys.argv[-1].endswith('.png') else P+'notes_check.png',V.astype(np.uint8))
for f in sys.argv[1:]:
    if f in globals(): globals()[f]()
