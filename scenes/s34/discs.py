"""the golden suns: true sections of the hand, painted as burnished gold leaf with engraved rings and rays; and the night"""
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
    """RGBA picture of the closed lines L (page units): suns of burnished gold leaf, engraved with fine rings and rays, dark blue outline"""
    w,h=round((BX[1]-BX[0])*PPU),round((BX[3]-BX[2])*PPU); O=np.zeros((h,w,4),np.float32); n,wv,fi=noise(h,w); any_=False
    for l in L:
        q=np.stack([(l[:,0]-BX[0])*PPU,(BX[3]-l[:,1])*PPU],1); x0,y0=np.maximum(np.floor(q.min(0)).astype(int)-8,0); x1,y1=np.minimum(np.ceil(q.max(0)).astype(int)+9,(w,h))
        if x1-x0<4 or y1-y0<4: continue
        any_=True; m=np.zeros(((y1-y0)*2,(x1-x0)*2),np.uint8); cv2.fillPoly(m,[np.int32((q-[x0,y0])*32)],255,cv2.LINE_AA,4); m2=(m>127).astype(np.uint8); d=cv2.resize(cv2.distanceTransform(m2,cv2.DIST_L2,5)-cv2.distanceTransform(1-m2,cv2.DIST_L2,5),(x1-x0,y1-y0),interpolation=cv2.INTER_AREA)/2.
        M=cv2.moments(m); c=np.array([M['m10'],M['m01']])/max(M['m00'],1)/2; yy,xx=np.mgrid[:y1-y0,:x1-x0].astype(np.float32); r=np.hypot(xx-c[0],yy-c[1]); th=np.arctan2(yy-c[1],xx-c[0]); R=np.maximum(r+np.maximum(d,0),1); rho=r/R; S_=float(np.sqrt(max(M['m00'],1)/4/255/np.pi)); s=np.s_[y0:y1,x0:x1]; f_=fi[s]; n_=n[s]     # rho: 0 middle, 1 rim, follows the outline
        sheen=.5+.5*np.cos(((xx-c[0])*.8+(yy-c[1])*1.0)/max(S_,8)*1.9+.75); g=np.array([222,160,38.])+sheen[...,None]*np.array([33,66,92.])+f_[...,None]*3.; g*=(1+.030*n_)[...,None]; pj=((xx-c[0])*.62+(yy-c[1])*.78)/max(S_,4); g+=(np.exp(-((pj+.42)/.20)**2)+.45*np.exp(-((pj-.50)/.10)**2))[...,None]*np.array([26,44,74.])      # the glint of burnished leaf
        inner=.40; outer=.84; band=(rho>inner)&(rho<outer); u=(rho-inner)/(outer-inner); k=16; ph=th/(2*np.pi)*k; tri=abs(ph-np.floor(ph)-.5)*2     # 16 rays, 0 on the axis of a ray, 1 between two
        edge=(1-u)*.98; px=2*np.pi*r/k/2; e=(tri-edge)*px; gap=np.clip(e+.5,0,1)*band                                                          # the ground between the rays is a deeper gold with fine rings
        g=g*(1-gap[...,None]*np.array([.20,.30,.52])); rl=np.clip(1.05-abs((r%5.2)-2.6)*1.0,0,1)*gap*.5; ln_=np.maximum(rl,np.clip(1.5-abs(e),0,1)*band*(S_>16)); ln_=np.maximum(ln_,np.clip(.95-abs(tri*px),0,1)*band*(u<.8)*.55*(S_>30))
        for a_,wd in((inner,1.5),(inner*.86,.9),(outer,1.5),(outer+.045,.9)): ln_=np.maximum(ln_,np.clip(wd-abs(rho-a_)*R,0,1)*(S_>12))
        ln_=np.maximum(ln_,np.clip(1.-abs((r%6.)-3.),0,1)*(rho<inner*.8)*.45*(S_>30)); g=g*(1-.72*ln_[...,None])+np.array([112,66,16.])*.72*ln_[...,None]
        ow=min(4.6,1.2+S_*.09); o=np.clip(ow-d-.0+.5+.5*n_,0,1)[...,None]; g=g*(1-o)+np.array([16,25,68.])*o; al=np.clip(d+1.2,0,1); P=O[s]; al3=al[...,None]; P[...,:3]=P[...,:3]*(1-al3)+g*al3; P[...,3]=np.maximum(P[...,3],al)
    if not any_: return None
    ys,xs=np.where(O[...,3]>0)
    if not len(ys): return None
    y0,y1,x0,x1=max(ys.min()-1,0),ys.max()+2,max(xs.min()-1,0),xs.max()+2; Z=O[y0:y1,x0:x1].copy(); Z[...,3]*=255; Z[...,:3]/=np.maximum(Z[...,3:]/255,.02); return Z.clip(0,255).astype(np.uint8),(x0,y0)
_c={}
def tex(S,t,z):
    P=S.H.world(t,z>0); L=S.H.section(P,z); return paint(L) if L else None
def draw(S,t,z=0.):
    """on the page"""
    if K.level(t)>2.37 or K.C1<t<8.7: return
    r=tex(S,t,z)
    if r is None: return
    im,(x0,y0)=r; T=S.tex(im,key=('L','disc')); S.junk.append(('L','disc')); X=BX[0]+x0/PPU; Y=BX[3]-y0/PPU; S.sprite(T,X*360,-Y*360,scale=360/PPU,anchor=(0,0))
def torn(S,t):
    """while the fingers stand in the sheet: the vellum torn and turned up round each of them, dark where it touches"""
    k=K.sm(K.C0,6.85,t)*(1-K.sm(8.95,9.2,t))
    if k<.01: return
    L=S.H.section(S.H.world(t,False),0.); w,h=round((BX[1]-BX[0])*PPU),round((BX[3]-BX[2])*PPU); m=np.zeros((h,w),np.uint8); q=[np.stack([(c[:,0]-BX[0])*PPU,(BX[3]-c[:,1])*PPU],1) for c in L]
    for c in q: cv2.fillPoly(m,[np.int32(c*16)],255,cv2.LINE_AA,4)
    d=cv2.distanceTransform(255-m,cv2.DIST_L2,5).astype(np.float32); n,wv,fi=noise(h,w); yy,xx=np.mgrid[:h,:w].astype(np.float32); W=np.full((h,w),-9.,np.float32); I=np.zeros((h,w),np.float32); r=np.random.default_rng(8)
    for i,c in enumerate(sorted((c for c in q if len(c)>12),key=lambda c:c[:,0].mean())):
        o=(c.max(0)+c.min(0))/2; R=(c.max(0)-c.min(0)).mean()/2
        if R<26: continue
        nt=6+i%3; g=np.cumsum(r.uniform(.45,1.55,nt)); g=g/g[-1]*6.2832+r.uniform(0,1); hp=r.uniform(.45,1.35,nt); th=np.mod(np.arctan2(yy-o[1],xx-o[0])-g[-1]+6.2832,6.2832); q_=np.concatenate([[0.],g-g[-1]+6.2832]); j=np.clip(np.searchsorted(q_,th.ravel(),'right')-1,0,nt-1).reshape(th.shape); u=(th-q_[j])/(q_[j+1]-q_[j]); pk=r.uniform(.3,.7,nt)[j]; saw=np.minimum(u/pk,(1-u)/(1-pk)).clip(0,1)**.75
        near=np.hypot(xx-o[0],yy-o[1])<R*1.9; W=np.where(near,(5+36*saw*hp[j])*min(1.,R/90)*(.35+.65*k)*(1+.10*n),W)      # torn flaps of unequal width, straight-edged
        for a_ in q_[:-1]+g[-1]:                                             # the tears run on into the picture between the flaps
            l=R*r.uniform(1.18,1.6); P=[o+np.array([np.cos(a_+e),np.sin(a_+e)])*f for f,e in((R*1.02,0),(R*1.14,r.normal()*.05),(l,r.normal()*.10))]; [cv2.line(I,tuple(int(v*8) for v in P[j_]),tuple(int(v*8) for v in P[j_+1]),1.,3-j_,cv2.LINE_AA,3) for j_ in(0,1)]
    e=W+n*1.6-d; lip=np.clip(e+.5,0,1)*(d>0); D=np.clip(-e,0,99); f=np.clip(d/np.maximum(W,1),0,1); c=np.array([244,228,190.])*(.62+.40*f+.03*n+.03*fi)[...,None]; ink=np.clip(2.2-abs(e),0,1)*(d>0); c=c*(1-ink[...,None])+np.array([62,40,22.])*ink[...,None]; ct=np.exp(-d/4.5); c=c*(1-.8*ct[...,None])+np.array([30,26,24.])*.8*ct[...,None]
    al=np.maximum(np.maximum(lip,ink),0); sh=.62*np.exp(-D/17.)*(e<=0); a2=np.maximum(sh,I*.85); A_=np.maximum(al,a2); c=np.where((al>=a2)[...,None],c,np.array([26,26,16.])); ins=np.clip(1-d,0,1); c=np.where((m>0)[...,None],np.array([20,22,34.]),c); A_=np.where(m>0,.92,A_)*k
    T=S.tex(np.dstack([c.clip(0,255),A_*255]).astype(np.uint8),key=('L','torn')); S.junk.append(('L','torn')); S.sprite(T,BX[0]*360,-BX[3]*360,scale=360/PPU,anchor=(0,0))
def cap(S,t):
    """the slice at the height above which nothing is seen yet"""
    z=K.clip(t); r=tex(S,t,z)
    if r is None: return
    im,(x0,y0)=r; T=S.tex(im,key=('L','cap')); S.junk.append(('L','cap')); h,w=im.shape[:2]; X,Y=np.meshgrid(BX[0]+(x0+np.linspace(0,w,14))/PPU,BX[3]-(y0+np.linspace(0,h,8))/PPU); P,_=K.project(np.stack([X,Y,0*X+z],-1),t); S.mesh(T,P)
STAR='assets/cut/s13/parts/star.png'
def _stars():
    if 'st' not in _n:
        r=np.random.default_rng(12); P=[]; k=0
        for n,s0,s1,sep in((64,1.5,2.7,.20),(300,.62,1.05,.080),(1300,.22,.46,.034)):
            i=0
            while i<n and k<200000:
                k+=1; v=r.normal(size=3); v/=np.linalg.norm(v)
                if v[2]>.6 or (n>64 and r.uniform()>np.clip(.5+.9*math.sin(v[0]*5.1+1.3*v[2]+.6)*math.sin(v[2]*6.3-2.2*v[0]+.4),.06,1)): continue
                if P and (np.array([q[0] for q in P])@v).max()>math.cos(sep): continue
                P.append((v,r.uniform(s0,s1),r.uniform(0,90),r.uniform(0,6.28))); i+=1
        _n['st']=(np.array([p[0] for p in P]),np.array([p[1] for p in P]),np.array([p[2] for p in P]),np.array([p[3] for p in P])); r=np.random.default_rng(5); v=r.normal(size=(5200,3)); v/=np.linalg.norm(v,axis=1)[:,None]; g=np.array([.25,.35,.9]); g/=np.linalg.norm(g); keep=(abs(v@g+.12*np.sin(v[:,0]*7))<.17)|(r.uniform(size=5200)<.18); _n['du']=(v[keep],r.uniform(4.,9.,keep.sum()),r.uniform(.25,.9,keep.sum()))
    return _n['st']
def sky(S,t):
    """ground lapis and gold stars, far away on a sphere"""
    e,r,u,f=K.cam(t); S.shader('''uniform vec3 r,u,f; vec4 image(vec2 p){ vec3 d=normalize(f*1.2222*1.7778+r*p.x+u*p.y); vec2 q=vec2(atan(d.x,-d.y+1e-4*0.+ (d.y>0.?-0.:0.)),d.z); q=vec2(d.x/(1.2+abs(d.y)),d.z)*3.;
 float a=fbm(q*1.6+3.1),b=fbm(q*6.+9.),c=vnoise(q*vec2(90.,70.)),g=vnoise(q*260.); vec3 k=mix(vec3(.018,.034,.125),vec3(.050,.105,.330),smoothstep(.25,.75,a)); k=mix(k,vec3(.085,.20,.46),smoothstep(.55,.85,b)*.30); k*=.86+.20*c+.16*g; k*=1.-.35*smoothstep(.35,1.05,length(p*vec2(.62,1.))); return vec4(k,1.);} ''',dict(r=tuple(r),u=tuple(u),f=tuple(f)))
    V,s,ro,ph=_stars(); D,ds,da=_n['du']; z=D@f; ok=z>.25; k=1920*K.FOC/z[ok]; S.points(np.stack([D[ok]@r*k,-(D[ok]@u)*k],1),ds[ok],np.stack([1.15*da[ok]/da[ok],.86+0*da[ok],.46+0*da[ok],da[ok]],1))
    z=V@f; ok=z>.25; k=1920*K.FOC/z[ok]; xy=np.stack([V[ok]@r*k,-(V[ok]@u)*k],1); tw=1+.10*np.sin(t*2.+ph[ok]); S.points(xy,s[ok]*76*tw,np.stack([1.25*tw,1.12*tw,.92*tw,0*tw+1],1),rot=ro[ok]+0*t,img=STAR)
