"""cut the Apian wheels into discs and rings (real scissors: circles). run: python scenes/s09/prep.py"""
import cv2,numpy as np,json,os,sys
R='research/raw/cosmos/apian_'; O='assets/cut/s09/'; os.makedirs(O,exist_ok=True)
C=json.load(open('scenes/s09/centres.json')); rng=np.random.default_rng(3)
def load(n): return cv2.imread(R+n+'.jpg')
def fit(im,c,r0,r1,span=60):
    a=np.linspace(0,2*np.pi,360,endpoint=False); f=.25; g=cv2.GaussianBlur(cv2.resize(im,None,fx=f,fy=f,interpolation=cv2.INTER_AREA).astype(np.float32).mean(2),(0,0),1.2); r=np.arange(r0*f,r1*f); c=np.array(c,float)*f
    def s(c): P=cv2.remap(g,(c[0]+np.cos(a)[:,None]*r).astype('f4'),(c[1]+np.sin(a)[:,None]*r).astype('f4'),cv2.INTER_LINEAR); m=np.abs(np.diff(P.mean(0))); return m.max(),r[m.argmax()]/f
    st=span*f/4
    while st>.1:
        b=max(((*s(c+np.array([i,j])*st),i,j) for i in range(-2,3) for j in range(-2,3)),key=lambda v:v[0])
        if b[2]==b[3]==0: st/=2
        else: c=c+np.array(b[2:])*st
    return c/f,s(c)[1]
def disc(im,c,r1,name,r0=0,size=None,rim=5,grow=1.):
    s=int(r1+12); M=np.float32([[1,0,s-c[0]],[0,1,s-c[1]]]); k=1. if not size else min(1.,size/(2*s)); n=int(2*s*k); M=M*k; q=cv2.warpAffine(im,M,(n,n),flags=cv2.INTER_AREA if k==1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE) if k==1 else cv2.resize(cv2.warpAffine(im,M/k,(2*s,2*s),borderMode=cv2.BORDER_REPLICATE),(n,n),interpolation=cv2.INTER_AREA)
    y,x=np.mgrid[0:n,0:n].astype(np.float32); x=x/k-s; y=y/k-s; d=np.hypot(x,y); th=np.arctan2(y,x)
    wob=min(1,r1/1400)*sum(a*np.sin(f*th+p) for f,a,p in[(7,1.6,.4),(13,1.1,2.),(29,.8,1.),(53,.6,4.)]); 
    a=np.clip((r1+wob-d)*k+.5,0,1); 
    if r0: a*=np.clip((d-r0-wob)*k+.5,0,1)
    f=q.astype(np.float32); e=np.clip(1-np.abs(d-(r1-rim*.6))/(rim),0,1)*.75; f=f*(1-e[...,None])+np.array([140,176,205.])*e[...,None]
    cv2.imwrite(O+name+'.png',np.dstack([f.clip(0,255),a*255]).astype(np.uint8)); print(name,n,'k',round(k,3))
if __name__=='__main__':
    im=cv2.imread('assets/plates/s09/black_clean.jpg'); c,r=fit(im,(2320,4240),1300,1600,120); print('black',c,r); disc(im,(2323,3965),1246,'d_black',rim=3); c2,r2=fit(im,(2324,4020),330,520,80); print('face',c2,r2); disc(im,c2,r2+2,'d_face')
    disc(load('concentric'),C['concentric'],2040,'d_band',1200,2400)
    disc(load('title'),C['title'],1522,'d_sun',400,2600)
    disc(load('planet_hours'),C['planet_hours'],1980,'d_hours',800,3000)
    disc(load('star_map'),C['star_map'],2130,'d_stars',900,3400)
    disc(load('star_wheel'),C['star_wheel'],2095,'d_wheel',0,1400)
    disc(load('wheel_red'),C['wheel_red'],2050,'d_floor',0,1500)
    im=load('eclipse_pink')
    for n,p in(('p_sun',(793,4336)),('p_moon',(3745,4066))): c,r=fit(im,p,330,520,80); print(n,c,r); disc(im,c,r+2,n)
    im=load('epicycle_grey')
    for n,p,a,b in(('p_half',(1350,3644),190,330),('p_half2',(3188,3779),190,330),('p_gear',(2210,4707),380,560)): c,r=fit(im,p,a,b,60); print(n,c,r); disc(im,c,r+2,n)
    im=load('epicycle_red'); c,r=fit(im,(1400,2969),480,680,60); print('p_red',c,r); disc(im,c,r+2,'p_red')
    f=load('wheel_red'); c=C['wheel_red']; x,y=int(c[0]),int(c[1]); cv2.imwrite(O+'hub.jpg',f[y-1100:y+1100,x-1100:x+1100],[1,94]); print('hub centre',c)
    for q in('city_l','city_r'):
        if not os.path.exists(O+q+'_s.png'): i=cv2.imread(O+q+'.png',-1); a=i[...,3:].astype(np.float32)/255; p=cv2.resize(i[...,:3]*a,None,fx=.52,fy=.52,interpolation=cv2.INTER_AREA); a=cv2.resize(a,None,fx=.52,fy=.52,interpolation=cv2.INTER_AREA); cv2.imwrite(O+q+'_s.png',np.dstack([(p/np.maximum(a,1e-3)[...,None]).clip(0,255),a*255]).astype(np.uint8))
    fs=['d_black','d_face','d_band','d_sun','d_hours','d_stars','d_wheel','d_floor','p_sun','p_moon','p_half','p_half2','p_gear','p_red']; S=np.full((3*420,5*420,3),70,np.uint8)
    for i,f in enumerate(fs): q=cv2.imread(O+f+'.png',-1); q=cv2.resize(q,(410,410),interpolation=cv2.INTER_AREA).astype(float); a=q[...,3:]/255; y,x=(i//5)*420,(i%5)*420; S[y:y+410,x:x+410]=(q[...,:3]*a+S[y:y+410,x:x+410]*(1-a)).astype(np.uint8)
    cv2.imwrite(sys.argv[1],S)
