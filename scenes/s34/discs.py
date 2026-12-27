"""the red suns: true sections of the hand, painted like a sawn trunk with a gold rim; and the night"""
import math,numpy as np,cv2
from kit import *
import clock as K
PPU=520; BX=(-2.05,1.75,-.75,.85)
_n={}
def noise(h,w):
    if 'n' not in _n:
        r=np.random.default_rng(3); f=lambda s: (lambda a:a/a.std())(cv2.GaussianBlur(r.normal(size=(h,w)).astype(np.float32),(0,0),s)); _n['n']=f(11.)*.6+f(3.)*.4; _n['w']=f(16.); _n['f']=f(1.1)
    return _n['n'],_n['w'],_n['f']
def paint(L):
    """RGBA picture of the closed lines L (page units)"""
    w,h=round((BX[1]-BX[0])*PPU),round((BX[3]-BX[2])*PPU); m=np.zeros((h*2,w*2),np.uint8)
    for c in L: cv2.fillPoly(m,[np.int32(np.stack([(c[:,0]-BX[0])*PPU*2,(BX[3]-c[:,1])*PPU*2],1)*16)],255,cv2.LINE_AA,4)
    a=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA)/255.; m2=(m>127).astype(np.uint8); d=cv2.resize(cv2.distanceTransform(m2,cv2.DIST_L2,5)-cv2.distanceTransform(1-m2,cv2.DIST_L2,5),(w,h),interpolation=cv2.INTER_AREA)/2.      # px inside
    n,wv,fi=noise(h,w); D=d+wv*1.1+n*.7; o=np.zeros((h,w,4),np.float32); near=d>-26
    if not near.any(): return None
    ys,xs=np.where(near); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; s=np.s_[y0:y1,x0:x1]; d,D,n,fi=d[s],D[s],n[s],fi[s]
    sp=9.4; q=(D-12)/sp; i=np.floor(q); fr=q-i; j=(np.sin(i*12.9898)*43758.5453)%1; red=np.array([186,34,22.])*(1+.09*n+.05*fi)[...,None]*(.90+.22*j)[...,None]; red+=np.clip(D/90,0,1)[...,None]*np.array([26,8,-2.])
    ring=np.clip(1-abs(fr-.5)*2/(.30+.22*j),0,1); red=red*(1-.50*ring[...,None]); hi=np.clip(1-abs(fr-.12)*9,0,1); red+=hi[...,None]*np.array([26,14,8.])
    c=red; band=lambda a,b: (np.clip(D-a+.5,0,1)*np.clip(b-D+.5,0,1))[...,None]
    k=band(8.2,11.5); c=c*(1-k)+np.array([70,14,10.])*k; g=np.array([226,172,62.])*(1+.16*fi+.10*n)[...,None]+np.clip(1-abs(D-5.6)/1.6,0,1)[...,None]*np.array([30,40,60.]); k=np.clip(8.4-D,0,1)[...,None]; c=c*(1-k)+g*k; k=np.clip(1.9-D,0,1)[...,None]; c=c*(1-k)+np.array([66,34,14.])*k
    al=np.clip(D+1.,0,1); gl=.30*np.exp(-np.clip(-d,0,99)/7.)*(d<1); A=np.maximum(al,gl); cc=np.where((al>gl)[...,None],c,np.array([120,34,16.])); return np.dstack([cc.clip(0,255),A*255]).astype(np.uint8),(x0,y0)
_c={}
def tex(S,t,z):
    P=S.H.world(t); L=S.H.section(P,z); return paint(L) if L else None
def draw(S,t,z=0.):
    """on the page"""
    if K.level(t)>2.37: return
    r=tex(S,t,z)
    if r is None: return
    im,(x0,y0)=r; T=S.tex(im,key=('L','disc')); S.junk.append(('L','disc')); X=BX[0]+x0/PPU; Y=BX[3]-y0/PPU; S.sprite(T,X*360,-Y*360,scale=360/PPU,anchor=(0,0))
def cap(S,t):
    """the slice at the height above which nothing is seen yet"""
    z=K.clip(t); r=tex(S,t,z)
    if r is None: return
    im,(x0,y0)=r; T=S.tex(im,key=('L','cap')); S.junk.append(('L','cap')); h,w=im.shape[:2]; X,Y=np.meshgrid(BX[0]+(x0+np.linspace(0,w,14))/PPU,BX[3]-(y0+np.linspace(0,h,8))/PPU); P,_=K.project(np.stack([X,Y,0*X+z],-1),t); S.mesh(T,P)
STAR='assets/cut/s13/parts/star.png'
def _stars():
    if 'st' not in _n:
        r=np.random.default_rng(12); P=[]; k=0
        for n,s0,s1,sep in((70,1.7,2.3,.20),(330,.70,1.15,.10),(700,.30,.50,.055)):
            i=0
            while i<n and k<60000:
                k+=1; v=r.normal(size=3); v/=np.linalg.norm(v)
                if v[2]>.6: continue
                if P and (np.array([q[0] for q in P])@v).max()>math.cos(sep): continue
                P.append((v,r.uniform(s0,s1),r.uniform(0,90),r.uniform(0,6.28))); i+=1
        _n['st']=(np.array([p[0] for p in P]),np.array([p[1] for p in P]),np.array([p[2] for p in P]),np.array([p[3] for p in P])); r=np.random.default_rng(5); v=r.normal(size=(5200,3)); v/=np.linalg.norm(v,axis=1)[:,None]; g=np.array([.25,.35,.9]); g/=np.linalg.norm(g); keep=(abs(v@g+.12*np.sin(v[:,0]*7))<.17)|(r.uniform(size=5200)<.18); _n['du']=(v[keep],r.uniform(2.2,6.5,keep.sum()),r.uniform(.25,.9,keep.sum()))
    return _n['st']
def sky(S,t):
    """ground lapis and gold stars, far away on a sphere"""
    e,r,u,f=K.cam(t); S.shader('''uniform vec3 r,u,f; vec4 image(vec2 p){ vec3 d=normalize(f*1.2222*1.7778+r*p.x+u*p.y); vec2 q=vec2(atan(d.x,-d.y+1e-4*0.+ (d.y>0.?-0.:0.)),d.z); q=vec2(d.x/(1.2+abs(d.y)),d.z)*3.;
 float a=fbm(q*1.6+3.1),b=fbm(q*6.+9.),c=vnoise(q*vec2(90.,70.)),g=vnoise(q*260.); vec3 k=mix(vec3(.018,.034,.125),vec3(.050,.105,.330),smoothstep(.25,.75,a)); k=mix(k,vec3(.085,.20,.46),smoothstep(.55,.85,b)*.30); k*=.86+.20*c+.16*g; k*=1.-.35*smoothstep(.35,1.05,length(p*vec2(.62,1.))); return vec4(k,1.);} ''',dict(r=tuple(r),u=tuple(u),f=tuple(f)))
    V,s,ro,ph=_stars(); D,ds,da=_n['du']; z=D@f; ok=z>.25; k=1920*K.FOC/z[ok]; S.points(np.stack([D[ok]@r*k,-(D[ok]@u)*k],1),ds[ok],np.stack([1.15*da[ok]/da[ok],.86+0*da[ok],.46+0*da[ok],da[ok]],1))
    z=V@f; ok=z>.25; k=1920*K.FOC/z[ok]; xy=np.stack([V[ok]@r*k,-(V[ok]@u)*k],1); tw=1+.10*np.sin(t*2.+ph[ok]); S.points(xy,s[ok]*62*tw,np.stack([1.25*tw,1.12*tw,.92*tw,0*tw+1],1),rot=ro[ok]+0*t,img=STAR)
