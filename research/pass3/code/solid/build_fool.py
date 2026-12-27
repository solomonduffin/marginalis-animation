"""carves the solid Fool. build_fool.py [part ...] -> parts/*.npz + parts/*.png. Units: 1 = 3130 px of his drawing. Every limb hangs straight down from its joint, faces -y."""
import sys,os,json,time; sys.path[:0]=['.','out/check/solid']
import numpy as np; from geo import *; from PIL import Image; import hand as HD
D='assets/cut/fool/motley/'; O='out/check/solid/parts/'; os.makedirs(O,exist_ok=True); PX=1/3130.
OCH,BLU,SKN,RED,CRM,HAIR,GLD=[np.array(c,float) for c in((203,158,92),(24,88,130),(230,176,136),(205,58,34),(226,208,172),(84,56,44),(176,128,54))]
want=sys.argv[1:] if os.path.basename(sys.argv[0])=="build_fool.py" else ["-"]
def go(n): return not want or n in want or any(n.startswith(w[:-1]) for w in want if w.endswith('*'))
def save(n,V,F,uv,W,C,B,**k): np.savez(O+n+'.npz',V=V.astype(f32),F=F.astype(np.int32),U=uv.astype(f32),W=W.astype(f32),C=(np.clip(C,0,255)/255).astype(f32),B=B.astype(f32),**k); print(n,len(V),len(F),V.min(0).round(3),V.max(0).round(3),flush=True)
def run(img,er,hull=False,cut=None,fill=None):
    """mask without the pale paper rim, and the paint run past its edge"""
    a=np.asarray(Image.open(D+img).convert('RGBA')).astype(f32); m0=a[...,3]>128; m=nd.binary_erosion(m0,iterations=er); 
    if cut: Y,X=np.mgrid[:m.shape[0],:m.shape[1]]; m&=cut(X,Y)
    core=nd.binary_erosion(m,iterations=4)
    if hull: from skimage.morphology import convex_hull_image as ch; m=ch(m)
    if fill: m=fill(m)
    d,idx=nd.distance_transform_edt(~core,return_indices=True); H,W=m.shape; Y,X=np.mgrid[:H,:W]; g=np.zeros((H,W,3),f32); w=0.   # the paint runs on past its edge: mirrored at the edge, so that no streaks are drawn out
    for k in(1.,.45,.15): yy=np.clip(idx[0]+(idx[0]-Y)*k,0,H-1).astype(int); xx=np.clip(idx[1]+(idx[1]-X)*k,0,W-1).astype(int); ok=core[yy,xx][...,None]*(w==0 if np.ndim(w) else 1.); g=g+a[yy,xx,:3]*ok; w=w+ok
    g=np.where(w>0,g,a[idx[0],idx[1],:3]); C=np.where((d>0)[...,None],g,a[...,:3]); return m,C,np.stack([nd.gaussian_filter(C[...,c],16,mode='nearest') for c in range(3)],-1)
def carve(n,img,pivot,down=None,er=10,kf=1.,kb=1.,hull=False,cut=None,fill=None,step=.0011,yc=0.,back=None,balls=(),extra=None,bare=.0,seed=0,facet=.0030,thick=None):
    """a drawing blown up to a carving. down: the point (px) of the next joint, turned to hang straight. back: y of the flat cut behind. balls: ((x,z,r),...) hollowed for wooden balls, px"""
    if not go(n): return
    m,C,LC=run(img,er,hull,cut,fill); H,W=m.shape; q=2; ms=m[::q,::q]; u=poisson(ms); h=np.sqrt(np.maximum(u,0))*q
    if thick: h=np.minimum(h,thick)*1.; 
    dout=nd.distance_transform_edt(~ms)*q; hf=np.where(ms,h,-dout)*PX; hf=nd.gaussian_filter(hf,1.2)
    lo=[-(pivot[0]+8)*PX,-(h.max()*kf+14)*PX+yc,-(H-pivot[1]+8)*PX]; hi=[(W-pivot[0]+8)*PX,(h.max()*kb+14)*PX+yc,(pivot[1]+8)*PX]; g=grid(lo,hi,step); P=pts(g); x,y,z=P
    cx=(g[0]/PX+pivot[0])/q; cy=(pivot[1]-g[2]/PX)/q; hh=nd.map_coordinates(hf,np.meshgrid(cy,cx,indexing='ij'),order=1,mode='constant',cval=-.02).T[:,None,:]; hp=np.maximum(hh,0); neg=np.minimum(hh,0)
    F=np.maximum(-(y-yc)-hp*kf-neg,(y-yc)-hp*kb-neg)
    F0=F
    if back is not None: F=smax(F,y-back+facet*(1-1.6*scoops(x,z,.013,.022,seed)),.004)
    for bx,bz,r in balls: F=smax(F,-(sph(P,((bx-pivot[0])*PX,0,(pivot[1]-bz)*PX),(r+3.)*PX)),.0025)
    if extra: F=extra(F,P)
    V,T=march(F,g); V=V+N0(V,T)*0; no=vnormals(V,T); uv=np.stack([(V[:,0]/PX+pivot[0])/W,1-(pivot[1]-V[:,2]/PX)/H],1)
    px=np.clip((V[:,0]/PX+pivot[0]).astype(int),0,W-1); py=np.clip((pivot[1]-V[:,2]/PX).astype(int),0,H-1); lc=LC[py,px]; w=sm(.12,.50,-no[:,1]); lim=back if back is not None else .016; b=sm(-.0018,.0018,V[:,1]-lim*.62-.006*lownoise(V,190,seed)-.003*lownoise(V,600,seed+1))
    f0=nd.map_coordinates(np.broadcast_to(F0,F.shape),[(V[:,i]-g[i][0])/step for i in range(3)],order=1); b=np.maximum(b,sm(.0012,.0026,-f0-.0006*lownoise(V,500,seed)))      # whatever was cut away shows wood
    if down is not None: a=np.arctan2((down[0]-pivot[0]),(down[1]-pivot[1])); R=HD.roty(a); V=V@R.T; L=np.hypot(down[0]-pivot[0],down[1]-pivot[1])*PX
    else: L=0
    Image.fromarray(C.clip(0,255).astype(np.uint8)).save(O+n+'.png'); save(n,V,T,uv,w,lc,b,L=L)
def N0(V,T): return np.zeros_like(V)
# ---------- trunk
def trough(cx,w,z0,z1,y0,depth,seed=1):
    def f(F,P):
        x,y,z=P; zt=np.minimum(z,z1-w); r=np.sqrt((x-cx)**2+(z-zt)**2); ang=(x-cx); s=scoops(ang,z+.004*np.sin(x*150),.0125,.021,seed); wall=r-w+.0035*(s-.35); floor=(y0-depth)+.0085*(s-.3)+.35*np.maximum(r-w*.55,0); cutr=smax(smax(wall,floor-y,.004),z0-z,.004); return smax(F,-cutr,.003)
    return f
def hood_neck(F,P): return F
def torso_extra(F,P):
    x,y,z=P; F=trough(.012,.036,-.02,.17,.040,.058)(F,P); return smax(F,-np.maximum(np.maximum(np.abs(x+.052-.0025*np.sin(z*60)-.0012*np.sin(z*190))-.0011*np.clip((.135-z)/.09,0,1),z-.135),.022-y),.0006)
carve('torso','torso.png',(280,623),er=11,kf=.74,kb=.74,hull=True,back=.040,balls=((44,196,62),(590,203,62),(340,640,0)),extra=torso_extra,step=.0012)
def hips_extra(F,P): x,y,z=P; F=smax(F,-(ell(P,(-.004,0,-.150),(.060,.036,.090))),.004); return trough(-.002,.032,-.2,.035,.036,.050,2)(F,P)
carve('hips','hips.png',(358,168),er=10,kf=.56,kb=.56,back=.036,extra=hips_extra,step=.0012,seed=3)
# ---------- limbs
carve('armL','armL.png',(265,82),(104,436),er=11,back=.0155,balls=((265,82,50),(104,436,56)),seed=4,step=.0010)
carve('armR','armR_v3.png',(82,71),(189,373),er=11,kf=.92,kb=.92,back=.0165,balls=((82,71,50),(189,373,54)),seed=5,step=.0010)
carve('foreL','foreL_v3.png',(81,81),(152,300),er=9,back=.0150,balls=((81,81,56),),seed=6,step=.0009)
carve('foreR','foreR_v3.png',(82,82),(238,232),er=9,back=.0150,balls=((82,82,54),),seed=7,step=.0009)
for s in 'LR':
    carve('leg'+s,f'leg{s}.png',(159,111),(110,646),er=12,back=.0215,balls=((159,60,0),(110,646,66)),seed=8+(s=='L'),step=.0011)
    carve('shin'+s,f'shin{s}.png',(194,95),(146,852),er=13,back=.0195,balls=((194,95,66),),cut=lambda X,Y:Y<846,seed=10+(s=='L'),step=.0010)
# ---------- small things: crest, ears, bells
for n,i,pv,kw in(('crest','crest.png',(150,215),dict(er=10,kf=.9,kb=.9)),('earR','earR.png',(35,127),dict(er=7,kf=.55,kb=.55)),('earL','earL.png',(84,105),dict(er=7,kf=.6,kb=.6)),('tasL','tasL.png',(177,35),dict(er=9)),('tasR','tasR.png',(42,48),dict(er=9)),('tasA','tasA.png',(153,45),dict(er=9)),('tasC','tasC.png',(191,26),dict(er=9)),('tasD','tasD.png',(84,26),dict(er=9)),('tasB','tasB.png',(101,30),dict(er=9))): carve(n,i,pv,step=.0009,back=.010 if n=='crest' else .02,**kw)
# ---------- balls and pegs (bare turned wood)
if go('ball'):
    g=grid((-1.2,)*3,(1.2,)*3,.03); P=pts(g); F=sph(P,(0,0,0),1.); F=F+.03*np.exp(-(P[2]/.05)**2); V,T=march(F,g); n=len(V); save('ball',V,T,np.zeros((n,2)),np.zeros(n),np.tile(OCH*.8,(n,1)),np.ones(n))
# ---------- shoes: pointed, half cream half red, laces of gold beads
if go('foot*') or go('footL'):
    for s,sg in(('L',1),('R',-1)):
        g=grid((-.030,-.085,-.034),(.030,.030,.020),.0008); P=pts(g); x,y,z=P
        F=ell(P,(0,.004,-.016),(.0165,.021,.0165)); F=smin(F,ell(P,(0,-.026,-.0195),(.0175,.030,.0125)),.010); F=smin(F,cap(P,(0,-.045,-.0215),(0,-.078,-.0185),.0095,.0030),.012); F=smin(F,cap(P,(0,0,-.010),(0,.001,.004),.0150,.0168),.010); F=smax(F,-(z+.0315),.003); F=smax(F,z-.0085-.002*np.sin(np.arctan2(y,x)*5),.002); F=smax(F,-cap(P,(0,.001,.004),(0,.001,.03),.0125,.0125),.0015)
        seam=.0; F=F+.0007*np.exp(-((x-seam)/.0007)**2)*(z>-.02)
        bz=np.full(1,0)
        for i in range(6): yy=-.012-.0075*i; zz=[.0,-.0045,-.0072,-.0088,-.0105,-.0125][i]; F=np.minimum(F,sph(P,(0,yy,zz+.0012),.0029))
        V,T=march(F,g); n=len(V); no=vnormals(V,T); bead=np.min([np.linalg.norm(V-np.array([0,-.012-.0075*i,[.0,-.0045,-.0072,-.0088,-.0105,-.0125][i]+.0012]),axis=1) for i in range(6)],axis=0)<.0033
        t=sm(-.0012,.0012,sg*V[:,0]+.0015*lownoise(V,420,3))[:,None]; top=sm(.002,.003,V[:,2]+.0008*lownoise(V,500,4))[:,None]; C=CRM*(1-t)+RED*t; C=C*(1-top)+CRM*top; C[bead]=GLD; sole=sm(-.0300,-.0308,V[:,2]); save('foot'+s,V,T,np.zeros((n,2)),np.zeros(n),C,sole)
# ---------- hands
HS=.0315
if any(go('hand'+a) for a in('L*','R*','L','R')) or go('hand*'):
    for p in('open','relaxed','fist','point'):
        g=grid((-1.5,-1.35,-1.05),(1.1,.55,2.6),.026); F=HD.sdf(pts(g),p,wrist=.80); V,T=march(F,g); no=vnormals(V,T); lo,hi=(-1.45,-1.0),(1.05,2.55)
        for i,im in enumerate(HD.paint(1100,p,skin=(230,180,146),backline=.35)): Image.fromarray(im).save(O+f'hand_{p}_{"pb"[i]}.png')
        uv=np.stack([(V[:,0]-lo[0])/(hi[0]-lo[0]),(V[:,2]-lo[1])/(hi[1]-lo[1])],1); C=np.tile(SKN,(len(V),1)); C-=sm(.2,-.6,V[:,1])[:,None]*np.array([0,12,12]); b=np.zeros(len(V))
        for s,sg in(('R',1),('L',-1)):
            W=V*HS*np.array([sg,1,1]); T2=T if sg==1 else T[:,::-1]; save(f'hand{s}_{p}',W@np.diag([1,1,1.]),T2,uv,sm(.15,.45,-no[:,1]),C,b,Wb=sm(.15,.45,no[:,1]).astype(f32))
