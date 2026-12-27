"""python tools/blend.py "crumpleA" scenes/s27/wayA/world.py OUTDIR W H SAMPLES f0 f1 [step] [chunk_s]      frames at 24 a second, 0..108"""
import sys,os; sys.path[:0]=['tools','kit','scenes/s27/wayA']
from blend_common import *; import numpy as np,json,math,time; from mathutils import Matrix,Vector; from quality import cap
import geo; from geo import *
A=sys.argv[sys.argv.index('--')+1:]; OUT=A[0]; W,H_,SPP=[int(v) for v in A[1:4]]; w2,h2,s2=cap(1920,1080,160); W,H_,SPP=min(W,w2),min(H_,h2),min(SPP,s2); F0,F1=int(A[4]),int(A[5]); STEP=int(A[6]) if len(A)>6 else 1; CH=float(A[7]) if len(A)>7 else 90
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; col=sc.collection; PRE='assets/plates/s27/wayA_'; PT=json.load(open(PRE+'parts.json')); AP=lambda p:os.path.abspath(p)
Q=np.load('scenes/s27/wayA/fold.npz'); VF,P,T=Q['V'],Q['P'].astype(float),Q['T']; TRI=P[T]
# ---------------------------------------------------------------- finding a spot of the land again
def locate(u,v):
    p=np.array([u,v]); e1,e2=TRI[:,1]-TRI[:,0],TRI[:,2]-TRI[:,0]; d=p-TRI[:,0]; D=e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]; b=(d[:,0]*e2[:,1]-d[:,1]*e2[:,0])/D; c=(e1[:,0]*d[:,1]-e1[:,1]*d[:,0])/D; m=np.minimum(np.minimum(b,c),1-b-c); i=int(np.argmax(m)); return i,np.array([1-b[i]-c[i],b[i],c[i]])
class Spot:
    def __init__(s,u,v): s.u,s.v=u,v; s.i,s.w=locate(u,min(max(v,.02),LV-.02)); s.off=rest(u,v)-s.w@rest(*P[T[s.i]].T)
    def at(s,X): return s.w@X[T[s.i]]+s.off
    def n(s,X): a,b,c=X[T[s.i]]; n=np.cross(b-a,c-a); return n/np.linalg.norm(n)
def frameV(t): f=min(max(t*24,0),len(VF)-1); i=int(f); g=f-i; return VF[i]*(1-g)+VF[min(i+1,len(VF)-1)]*g
# ---------------------------------------------------------------- materials
def mat(name,img,gain=1.,alpha=True,paper=False,cracks=False,bump=0.,back=True,ext='CLIP',tint=(1,1,1),emit=0.,peel=False):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; L=m.node_tree.links; n.clear(); o=n.new('ShaderNodeOutputMaterial'); d=n.new('ShaderNodeBsdfDiffuse'); tx=n.new('ShaderNodeTexImage'); tx.image=bpy.data.images.load(AP(img),check_existing=True); tx.extension=ext; tx.interpolation='Cubic'
    uv=n.new('ShaderNodeUVMap'); uv.uv_map='UVMap'; L.new(uv.outputs[0],tx.inputs[0]); g=n.new('ShaderNodeVectorMath'); g.operation='MULTIPLY'; g.inputs[1].default_value=[gain*q for q in tint]; L.new(tx.outputs[0],g.inputs[0]); c=g.outputs[0]
    if cracks or bump:
        uv2=n.new('ShaderNodeUVMap'); uv2.uv_map='mat'; cr=n.new('ShaderNodeTexImage'); cr.image=bpy.data.images.load(AP(PRE+'crumple.png'),check_existing=True); cr.image.colorspace_settings.name='Non-Color'; cr.extension='MIRROR'; L.new(uv2.outputs[0],cr.inputs[0])
        dm=n.new('ShaderNodeAttribute'); dm.attribute_name='dmg'
    if cracks:
        ed=n.new('ShaderNodeAttribute'); ed.attribute_name='ed'; no=n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=30.; no.inputs['Detail'].default_value=4.; L.new(uv2.outputs[0],no.inputs['Vector'])
        M=lambda op,a,b:(lambda q:([L.new(x,q.inputs[i]) if not isinstance(x,(int,float)) else setattr(q.inputs[i],'default_value',x) for i,x in enumerate((a,b))],q.outputs[0])[1])(n.new('ShaderNodeMath')) if False else None
        def ma(op,a,b=0.):
            q=n.new('ShaderNodeMath'); q.operation=op
            for i,x in enumerate((a,b)):
                if isinstance(x,(int,float)): q.inputs[i].default_value=x
                else: L.new(x,q.inputs[i])
            return q.outputs[0]
        rag=ma('MULTIPLY',ma('POWER',ma('MAXIMUM',ma('SUBTRACT',no.outputs[0],.50),0.),1.3),1.35); wd=ma('MULTIPLY',dm.outputs['Fac'],ma('ADD',rag,.006)); df=ma('SUBTRACT',wd,ed.outputs['Fac']); k=ma('MULTIPLY',df,40.); k2=n.new('ShaderNodeClamp'); L.new(k,k2.inputs[0]); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(k2.outputs[0],mx.inputs[0]); L.new(c,mx.inputs[6]); mx.inputs[7].default_value=(.70,.55,.35,1); c=mx.outputs[2]
    if peel:       # where the river has torn itself out the raw skin is left
        wm=n.new('ShaderNodeTexImage'); wm.image=bpy.data.images.load(AP(PRE+'watermask.png'),check_existing=True); wm.image.colorspace_settings.name='Non-Color'; L.new(uv.outputs[0],wm.inputs[0]); pe=n.new('ShaderNodeAttribute'); pe.attribute_name='peel'; k3=ma('MULTIPLY',wm.outputs[0],pe.outputs['Fac']); fib=n.new('ShaderNodeTexImage'); fib.image=bpy.data.images.load(AP(PRE+'vellum.png'),check_existing=True); fib.extension='MIRROR'; L.new(uv2.outputs[0],fib.inputs[0]); fg=n.new('ShaderNodeVectorMath'); fg.operation='MULTIPLY'; fg.inputs[1].default_value=(.62,.47,.29); L.new(fib.outputs[0],fg.inputs[0]); m2=n.new('ShaderNodeMix'); m2.data_type='RGBA'; L.new(k3,m2.inputs[0]); L.new(c,m2.inputs[6]); L.new(fg.outputs[0],m2.inputs[7]); c=m2.outputs[2]
    L.new(c,d.inputs[0]); sh=d.outputs[0]
    if bump: b=n.new('ShaderNodeBump'); b.inputs['Distance'].default_value=bump; L.new(cr.outputs[0],b.inputs['Height']); L.new(dm.outputs['Fac'],b.inputs['Strength']); L.new(b.outputs[0],d.inputs['Normal'])
    if back:       # the other side of the leaf: bare skin
        v=n.new('ShaderNodeBsdfDiffuse'); vt=n.new('ShaderNodeTexImage'); vt.image=bpy.data.images.load(AP(PRE+'vellum.png'),check_existing=True); vt.extension='MIRROR'; vv=n.new('ShaderNodeVectorMath'); vv.operation='MULTIPLY'; vv.inputs[1].default_value=(3,2,1); L.new(uv.outputs[0],vv.inputs[0]); L.new(vv.outputs[0],vt.inputs[0]); vg=n.new('ShaderNodeVectorMath'); vg.operation='MULTIPLY'; vg.inputs[1].default_value=(.86,.74,.55); L.new(vt.outputs[0],vg.inputs[0]); L.new(vg.outputs[0],v.inputs[0]); ge=n.new('ShaderNodeNewGeometry'); mi=n.new('ShaderNodeMixShader'); L.new(ge.outputs['Backfacing'],mi.inputs[0]); L.new(sh,mi.inputs[1]); L.new(v.outputs[0],mi.inputs[2]); sh=mi.outputs[0]
    if emit: e=n.new('ShaderNodeEmission'); L.new(c,e.inputs[0]); e.inputs[1].default_value=emit; ad=n.new('ShaderNodeAddShader'); L.new(sh,ad.inputs[0]); L.new(e.outputs[0],ad.inputs[1]); sh=ad.outputs[0]
    if alpha: tr=n.new('ShaderNodeBsdfTransparent'); mi=n.new('ShaderNodeMixShader'); L.new(tx.outputs[1],mi.inputs[0]); L.new(tr.outputs[0],mi.inputs[1]); L.new(sh,mi.inputs[2]); sh=mi.outputs[0]
    L.new(sh,o.inputs[0]); return m
def mk(name,V,Fc,uv,m,uv2=None,attrs={}):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V],[],[tuple(int(i) for i in f) for f in Fc]); li=np.zeros(len(me.loops),int); me.loops.foreach_get('vertex_index',li)
    for nm,q in(('UVMap',uv),('mat',uv2)):
        if q is not None: l=me.uv_layers.new(name=nm); l.data.foreach_set('uv',np.asarray(q)[li].astype('f4').ravel())
    for a,q in attrs.items(): at=me.attributes.new(a,'FLOAT','POINT'); at.data.foreach_set('value',np.asarray(q,'f4'))
    me.materials.append(m); o=bpy.data.objects.new(name,me); col.objects.link(o); return o
def setv(o,V): o.data.vertices.foreach_set('co',np.asarray(V,'f4').ravel()); o.data.update()
# ---------------------------------------------------------------- the land
class Land:
    def __init__(s,n=6):
        B=np.array([(1-(i+j)/n,i/n,j/n) for i in range(n+1) for j in range(n+1-i)]); ix={(i,j):k for k,(i,j) in enumerate((i,j) for i in range(n+1) for j in range(n+1-i))}; sub=[]
        for i in range(n):
            for j in range(n-i):
                sub.append((ix[i,j],ix[i+1,j],ix[i,j+1]))
                if i+j<n-1: sub.append((ix[i+1,j],ix[i+1,j+1],ix[i,j+1]))
        sub=np.array(sub); nt=len(T); nb=len(B); uvm=np.einsum('bk,tkc->tbc',B,TRI).reshape(-1,2); key=np.round(uvm*2000).astype(np.int64); _,first,inv=np.unique(key[:,0]*10**7+key[:,1],return_index=True,return_inverse=True); s.first=first; Fc=inv[(sub[None]+np.arange(nt)[:,None,None]*nb)].reshape(-1,3); s.B=B; s.nb=nb
        e=TRI; hgt=np.stack([np.abs(np.cross(np.c_[e[:,(k+1)%3]-e[:,k],np.zeros(nt)],np.c_[e[:,(k+2)%3]-e[:,k],np.zeros(nt)])[:,2])/np.linalg.norm(e[:,(k+1)%3]-e[:,(k+2)%3],axis=1) for k in range(3)],1); s.dist=B[None]*hgt[:,None]      # to the edge opposite k
        ED={}
        for ti,tr in enumerate(T):
            for k in range(3): ED.setdefault(tuple(sorted((tr[(k+1)%3],tr[(k+2)%3]))),[]).append((ti,k))
        s.eid=np.zeros((nt,3),int); s.pairs=np.full((len(ED),2),-1); 
        for i,q in enumerate(ED.values()):
            for a,(ti,k) in enumerate(q[:2]): s.eid[ti,k]=i; s.pairs[i,a]=ti
        s.uv=uvm[first]; r=rest(*s.uv.T); px=pix(r); x0,y0,w,h=PT['ground']; tu=np.stack([(px[:,0]-x0)/w,1-(px[:,1]-y0)/h],1)
        import cv2_free as cf
        s.h=cf.height(PRE+'crumple.png',s.uv/8.); s.dm=cumulative(s); s.o=mk('land',r,Fc,tu,mat('land',PRE+'ground2.png',1.,False,cracks=True,bump=.45,ext='EXTEND',peel=True),s.uv/8.,dict(dmg=np.zeros(len(first)),peel=np.zeros(len(first)),ed=s.dist.min(2).reshape(-1)[first]))
        so=s.o.modifiers.new('paper','SOLIDIFY'); so.thickness=.07; so.offset=-1; so.use_even_offset=False; s.o.data.materials.append(rimmat()); so.material_offset_rim=1; so.use_rim=True
    def set(s,t):
        X=frameV(t); q=X[T]; n=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]); vn=np.zeros_like(X); [np.add.at(vn,T[:,k],n) for k in range(3)]; vn/=np.linalg.norm(vn,axis=1,keepdims=True)+1e-9
        p=np.einsum('bk,tkc->tbc',s.B,q).reshape(-1,3)[s.first]; m=np.einsum('bk,tkc->tbc',s.B,vn[T]).reshape(-1,3)[s.first]; f=min(int(round(t*24)),len(VF)-1); de=s.dm[f][s.eid]; w=1/(s.dist+.04); d=(w*de[:,None]).sum(2)/w.sum(2); d=d.reshape(-1)[s.first]
        near=np.clip(s.dist.min(2).reshape(-1)[s.first]*3,0,1); p=p+m*((s.h-.5)*.85*np.clip(d,0,1)*(.35+.65*near))[:,None]; s.o.data.attributes['dmg'].data.foreach_set('value',d.astype('f4')); s.o.data.attributes['peel'].data.foreach_set('value',sm(min(front(t),15.6)-s.uv[:,0],-.9,-.7).astype('f4') if t>GO else np.zeros(len(d),'f4')); setv(s.o,p); return X
def cumulative(s):
    out=[]; m=np.zeros(len(s.pairs)); ok=s.pairs[:,1]>=0; L=np.clip(np.sin(np.arange(len(m))*12.9898)*43758.5453%1,0,1)
    for X in VF: q=X[T]; n=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]); n/=np.linalg.norm(n,axis=1,keepdims=True); a=np.zeros(len(m)); a[ok]=np.arccos(np.clip((n[s.pairs[ok,0]]*n[s.pairs[ok,1]]).sum(1),-1,1)); m=np.maximum(m,np.clip((a-.25)/1.2,0,1)*(.45+.55*L)); out.append(m.copy())
    return out
def rimmat():
    m=bpy.data.materials.new('rim'); m.use_nodes=True; n=m.node_tree.nodes; n.clear(); o=n.new('ShaderNodeOutputMaterial'); d=n.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(.82,.70,.50,1); m.node_tree.links.new(d.outputs[0],o.inputs[0]); return m
# ---------------------------------------------------------------- standing cut-outs
CARDS=[]; R=np.random.RandomState(3); GC=1.40      # GC: an upright leaf gets less sun than the ground
def rot(axis,deg): return np.array(Matrix.Rotation(math.radians(deg),3,Vector(axis)))
class Card:
    """a small stiff piece: stands on one spot, tips with its piece of ground, may be thrown"""
    def __init__(s,n,foot,at=None,lean=.6,throw=None,scale=1.,seed=0,dx=0,sink=0.,gain=1.,tip=0.,wob=1.):
        x,y,w,h=PT[n]; s.t0=None; s.tip=tip; s.wb=wob; lx,ly=foot; d=depth(ly); u,v=on_ground(lx+dx,ly); s.sp=Spot(u,v); s.k=d/1600*scale; s.lean=lean; s.throw=throw; s.seed=seed; s.u=u; nx,ny=5,5; g=np.stack(np.meshgrid(np.linspace(0,1,nx),np.linspace(0,1,ny)),-1).reshape(-1,2); s.L=np.stack([(x+g[:,0]*w-lx)*s.k,(ly-y-g[:,1]*h)*s.k-sink],1); s.c=s.L.mean(0); s.b=R.uniform(-1,1,(4,))
        fc=[(j*nx+i,(j+1)*nx+i,(j+1)*nx+i+1,j*nx+i+1) for j in range(ny-1) for i in range(nx-1)]; s.o=mk(n,np.zeros((len(g),3)),fc,np.stack([g[:,0],1-g[:,1]],1),mat(n,PRE+n+'.png',GC*gain)); s.alt=None; CARDS.append(s)
        if os.path.exists(PRE+n+'_b.png'): s.bk=mk(n+'_b',np.zeros((len(g),3)),fc,np.stack([(g[:,0]*w+6)/(w+12),(h-g[:,1]*h+6)/(h+12)],1),mat(n+'_b',PRE+n+'_b.png',GC*.9))
        if n+'2' in PT and throw:
            x2,y2,w2,h2=PT[n+'2']; s.alt=(np.stack([(x2+g[:,0]*w2-lx)*s.k,(ly-y2-g[:,1]*h2)*s.k-sink],1),mat(n+'2',PRE+n+'2.png',GC*gain),mat(n+'2b',PRE+n+'2_b.png',GC*.9)); s.L0=s.L
    def put(s,V):
        """the painted side, and 5 mm behind it the bare skin with its paler edge"""
        setv(s.o,V)
        if hasattr(s,'bk'): a,b,c=V[0],V[4],V[20]; n=np.cross(b-a,c-a); n/=np.linalg.norm(n)+1e-9; n*=1 if n[1]>0 else -1; ctr=V.mean(0); setv(s.bk,ctr+(V-ctr)*1.0+n*.05)
    def set(s,t,X):
        if s.alt: q=t>float(when(s.u))-.02; s.L=s.alt[0] if q else s.L0; s.o.data.materials[0]=s.alt[1] if q else s.o.data.materials[0]; s.bk.data.materials[0]=s.alt[2] if q else s.bk.data.materials[0]
        p8=float(pose(t)); q=frameV(p8) if p8>GO else X; p=s.sp.at(X); n=s.sp.n(q); n0=np.array([0,-SA,CA]); hit=float(when(s.u)); a=float(sm(p8,hit-.12,hit+.25))
        up=np.array([0,0,1.])+s.lean*a*(n-n0)*np.array([1.,.55,.3]); up/=np.linalg.norm(up); ex=np.cross(np.array([0,1.,0]),up); ex/=np.linalg.norm(ex); wob=s.wb*a*np.exp(-max(0,p8-hit)/.9)*14*math.sin((p8-hit)*17+s.b[0]*3)
        if s.throw and t>hit:
            vx,vz,sp=s.throw[:3]; vy=s.throw[3] if len(s.throw)>3 else -1.; tt=max(0,p8-hit+.04); P0=s.sp.at(frameV(hit)); c=P0+np.array([s.L[:,0].mean()*0,0,s.c[1]])+np.array([vx*tt,vy*tt,vz*tt-6.5*tt*tt]); g=p; 
            M=rot((0,1,0),sp*tt)@rot((1,0,0),(s.b[1]*90)*tt)@rot((0,0,1),(s.b[2]*70)*tt); Lc=s.L-np.array([0,s.c[1]]); s.put(c+(M@np.stack([Lc[:,0],0*Lc[:,0],Lc[:,1]])).T); return
        M=rot((0,1,0),wob+s.tip*a); ex=M@ex; up=M@up; hop=[.32,.10,0][int((t-HIT)*8+1e-6)] if HIT<=t<HIT+.37 else 0; s.put(p+s.L[:,:1]*ex+s.L[:,1:]*up+np.array([0,-.02,hop*(1+.5*s.b[3])]))
class Strip:
    """a long upright leaf (hedge, hills): when the ground under it gets shorter it folds like a screen"""
    def __init__(s,n,foot,v=None,d=None,w=(1.,2.2),amp=.8,seed=1,x0=None,x1=None,keep=(),gain=1.,lift=1.,ny=6,off=0.,comp=1.,anc=.5,snap=()):
        x,y,ww,h=PT[n]; d=d or depth(foot); s.d=d; s.k=d/1600; r=np.random.RandomState(seed); c=[0.]; W_=ww*s.k
        while c[-1]<W_: c.append(c[-1]+r.uniform(*w))
        c[-1]=W_; c=np.array(c)
        for a,b in keep: a,b=a*s.k,b*s.k; c=np.sort(np.concatenate([c[(c<a)|(c>b)],[a,b]]))
        
        for i in snap: c=np.insert(c,i,c[i])
        s.c=c; s.v=LV-.05 if v is None else v; us=x*s.k+c+off; s.u=us; s.sp=[Spot(float(np.clip(u,U0+.1,U1-.1)),s.v) for u in us]; s.out=np.array([u-np.clip(u,U0+.1,U1-.1) for u in us]); s.y0=d-16; s.f=-foot*s.k; s.top=(foot-y)*s.k; s.bot=(foot-y-h)*s.k; s.sg=(-1.)**np.arange(len(c)); s.n=r.uniform(-1,1,(len(c),3)); s.amp=amp; s.lift=lift; s.comp=comp; s.ia=int(anc*len(c)); hs=np.linspace(s.top,s.bot,ny); s.hs=hs; nx=len(c)
        g=[(a/W_,1-j/(ny-1)) for j in range(ny) for a in c]; s.jit=r.uniform(-1,1,(ny,nx)); fc=[]
        for j in range(ny-1):
            for i in range(nx-1): a=j*nx+i; fc+=[] if i in snap else [(a,a+nx,a+nx+1),(a,a+nx+1,a+1)] if (i+j)%2 else [(a,a+nx,a+1),(a+1,a+nx,a+nx+1)]
        s.snap=snap; s.o=mk(n,np.zeros((len(g),3)),fc,g,mat(n,PRE+n+'.png',GC*gain)); CARDS.append(s)
    def set(s,t,X):
        B=np.array([q.at(X) for q in s.sp]); r=rest(np.array([q.u for q in s.sp]),np.array([q.v for q in s.sp])); dz=(B-r)[:,2]; x=B[:,0]+s.out; x=x[s.ia]+(x-x[s.ia])*s.comp+(s.u-s.u[s.ia])*(1-s.comp); w=np.diff(s.c); dx=np.diff(x); off=np.sqrt(np.maximum(w*w-dx*dx,0)); y=np.concatenate([[0],np.cumsum(off*s.sg[:-1])]); k=np.ones(9)/9; ym=np.convolve(np.pad(y,4,'edge'),k,'valid') if len(y)>9 else y.mean(); y=(y-ym)*s.amp; hit=when(s.u); a=sm(t,hit-.1,hit+.4)
        dz=np.convolve(np.pad(dz,1,'edge'),[.25,.5,.25],'valid')*s.lift; 
        for i in s.snap:      # it snaps like a string: both ends whip up and swing out
            j=np.arange(len(x)); b=sm(t,hit[i]-.02,hit[i]+.18); w0=np.exp(-max(0,t-hit[i])/.5)*math.cos((t-hit[i])*13); up=(1.6+1.2*w0)*b; dz=dz+up*np.where(j<=i,np.exp(-(i-j)/1.1),np.exp(-(j-i-1)/1.1)*.7)
        tx=s.n[:,0]*.30*a; ty=s.n[:,1]*.18*a-.08*a; V=[]
        for j,h in enumerate(s.hs): V.append(np.stack([x+h*tx+s.jit[j]*.12*a,s.y0+y+h*ty+s.jit[j]*.22*a,s.f+dz+h*(1-.06*a*(1+s.n[:,2]))],1))
        setv(s.o,np.concatenate(V))
class Sheet:
    """far hills and sky: a big leaf behind everything that crumples where the wave has gone by"""
    def __init__(s,n,d,amp,span,rows=1,gain=1.):
        x,y,w,h=PT[n]; s.k=d/1600; q=Q['bq'].astype(float); g=np.stack([q[:,0]/4,q[:,1]],1); X0,X1=span; s.X=X0+g[:,0]*(X1-X0); s.Z=(-(y+g[:,1]*h)*s.k); s.d=d-16; s.h=Q['bh']; s.amp=amp; s.hit=when(np.clip(s.X/d*16,U0,U1-1))+.12; edge=(q[:,1]<.001)|(q[:,1]>.999); s.on=np.where(edge,.3,1.)
        s.o=mk(n,np.zeros((len(g),3)),Q['bt'][:,::-1],np.stack([(s.X/s.k-x)/w,1-g[:,1]],1),mat(n,PRE+n+'.png',GC*gain,ext='MIRROR',alpha=n=='far2')); CARDS.append(s)
    def set(s,t,X): tau=t-s.hit; a=sm(tau,-.1,.3)*(1+.4*np.exp(-np.maximum(tau,0)/.3)*np.cos(np.maximum(tau,0)*12))*s.amp*s.on; b=sm(t,HIT,HIT+.04)*(1-sm(t,HIT+.05,HIT+.25))*.10*s.amp; setv(s.o,np.stack([s.X+s.h[:,1]*a*.6,s.d+s.h[:,0]*(a+b),s.Z+s.h[:,2]*a*.45],1))
class River:
    """the water tears out of the ground as one strip, stands up behind the crest like a ribbon and falls over"""
    def __init__(s,n=34):
        r=np.random.RandomState(6); ds=r.uniform(.6,1.25,n); s.s=np.concatenate([[0],np.cumsum(ds)]); s.u=2.6+s.s; s.j=r.uniform(-1,1,(n+1,3)); s.sp=[Spot(min(u,U1-.2),8.6) for u in s.u]; m=n+1; s.wd=2.15; uv=[];w=3780*.0100
        for q in s.s: uv+=[(q/w,1),(q/w,0)]
        fc=[]
        for i in range(n): a=2*i; fc+=[(a,a+1,a+2),(a+1,a+3,a+2)] if i%2 else [(a,a+1,a+3),(a,a+3,a+2)]
        s.o=mk('river',np.zeros((2*m,3)),fc,uv,mat('river',PRE+'river.png',1.12,ext='MIRROR',tint=(.72,.94,1.02))); s.up=None
    def curve(s,t,X):
        """edge points (n,2,3): lying on the ground ahead of the wave, rising behind it"""
        fx=float(front(t))-.6; fx=fx if fx<11 else 11+4.*(1-math.exp(-(fx-11)/4.)); G=np.array([q.at(X) for q in s.sp]); G[:,2]+=.05; m=len(s.u); out=np.zeros((m,2,3)); W0=np.array([0,CA,SA])*s.wd/2; i0=int(np.searchsorted(s.u,fx)); i0=min(i0,m-1)
        for i in range(i0,m): sk=np.array([0,0,-1.2 if i>i0 else 0]); out[i]=[G[i]+W0+sk,G[i]-W0+sk]
        if i0==0: return out
        h=float(sm(t,when(3.4),when(3.4)+.5)); fall=float(sm(t,2.7,4.3)); p=G[i0].copy(); 
        for i in range(i0-1,-1,-1):
            sg=s.u[i0]-s.u[i]; l=s.u[i+1]-s.u[i]; ph=180-(118-26*fall)*float(sm(sg,0,2.4))+(150+20*fall)*float(sm(sg,4.6,9.))-(235-175*fall)*float(sm(sg,11,17))+s.j[i,0]*16; ph=180+(ph-180)*h; a=math.radians(ph); tw=float(sm(sg,.2,2.6))*h; d=np.array([math.cos(a),+.10*tw,math.sin(a)]); p=p+d*l; nrm=np.array([d[2],0,-d[0]]); wv=W0*(1-tw)+tw*(nrm*s.wd/2+np.array([0,s.j[i,1]*.45,0])); wv*=s.wd/2/np.linalg.norm(wv); out[i]=[p+wv,p-wv]
        out[:i0,:,2]=np.maximum(out[:i0,:,2],Z0+(out[:i0,:,1]+4)*SL+.3); return out
    def set(s,t,X): s.E=s.curve(t,X); setv(s.o,s.E.reshape(-1,3)); s.o.hide_render=t<=GO
class Scraps:
    """paint and torn paper thrown up where the wave runs through"""
    def __init__(s,n=2600):
        r=np.random.RandomState(12); s.u=r.uniform(U0+2,28,n); s.v=r.uniform(.5,LV-.3,n); s.sp=[Spot(a,b) for a,b in zip(s.u,s.v)]; s.t0=when(s.u)+r.uniform(-.05,.22,n)
        s.P0=np.array([q.at(frameV(t)) for q,t in zip(s.sp,s.t0)]); z=r.rand(n)**3.; s.sz=.035+.30*z; s.vel=np.stack([r.uniform(0,7,n),r.uniform(-3,1.2,n),r.uniform(2.5,11.5,n)],1); s.ax=r.normal(0,1,(n,3)); s.ax/=np.linalg.norm(s.ax,axis=1,keepdims=True); s.om=r.uniform(4,14,n)*r.choice([-1,1],n); s.ph=r.uniform(0,6.28,n); 
        b=np.arange(n)<16; s.sz[b]=r.uniform(.45,.95,16); s.u[b]=np.linspace(-2,19,16); s.v[b]=r.uniform(1.5,4.5,16); s.t0[b]=when(s.u[b]); s.P0[b]=rest(s.u[b],s.v[b])+[0,0,1.]; s.vel[b]=np.stack([r.uniform(3,9,16),r.uniform(-3.5,-1.,16),r.uniform(8,12.5,16)],1); z[b]=.8      # a few large torn pieces that come near the lens
        s.drag=.5+1.6*(1-z); an=np.sort(r.uniform(0,6.28,(n,5)),1); rr=r.uniform(.45,1.,(n,5)); s.loc=np.stack([np.cos(an)*rr*1.3,np.sin(an)*rr*.8,r.uniform(-.25,.25,(n,5))],-1)*s.sz[:,None,None]
        px=pix(rest(s.u,s.v)); x0,y0,w,h=PT['ground']; uv=np.stack([(px[:,0]-x0)/w,1-(px[:,1]-y0)/h],1)[:,None]+s.loc[...,:2]*np.array([90/w,90/h]); s.o=mk('scraps',np.zeros((n*5,3)),np.arange(n*5).reshape(n,5),uv.reshape(-1,2),mat('scraps',PRE+'ground2.png',1.15,False,ext='EXTEND'))
    def set(s,t,X):
        ta=t-s.t0; on=ta>0; ta=np.maximum(ta,0)[:,None]; dr=s.drag[:,None]; g=np.array([0,0,-13.]); e=(1-np.exp(-dr*ta))/dr; p=s.P0+(s.vel-g/dr)*e+g/dr*ta; a=s.om*ta[:,0]+s.ph; K=s.ax; c,si=np.cos(a)[:,None,None],np.sin(a)[:,None,None]; L=s.loc; kx=np.cross(K[:,None],L); kd=(K[:,None]*L).sum(-1,keepdims=True)*K[:,None]; V=p[:,None]+(L*c+kx*si+kd*(1-c))*on[:,None,None]; V[~on]=-50; setv(s.o,V.reshape(-1,3))
# ---------------------------------------------------------------- hell, the other painting
def hx(t): return float(frameV(t)[P[:,0]<U0+.01,0].mean())
class Hell:
    def __init__(s):
        r=np.random.RandomState(8); n=40; v=np.linspace(-1.5,LV+1.5,n); e=np.cumsum(r.uniform(-1,1,n))*.25; e-=np.linspace(e[0],e[-1],n); e+=r.uniform(-.22,.22,n); m=26; g=np.linspace(0,1,m)
        s.v,s.e=v,e; V=[];uv=[]
        for i in range(n):
            for j in range(m): u=e[i]-g[j]**1.5*30; V.append((u,v[i])); uv.append((1-(-u)/21.,v[i]/(LV+3)*.92+.12))
        s.P=np.array(V); fc=[(i*m+j+1,i*m+j,(i+1)*m+j,(i+1)*m+j+1) for i in range(n-1) for j in range(m-1)]; s.r=r.uniform(-1,1,len(V)); mm=mat('hellground',PRE+'h_ground.png',.52,False,ext='EXTEND'); s.o=mk('hell',np.zeros((len(V),3)),fc,uv,mm); s.o.data.materials.append(rimmat()); so=s.o.modifiers.new('p','SOLIDIFY'); so.thickness=.42; so.offset=-1; so.material_offset_rim=1; s.items=[]
        for n,foot,dx,sc,d in(('h_mid_house',.6,-18.8,1.0,21.),('h_mid_rock',.0,-21.,1.0,19.),('h_near_left',0,-15.,1.,14.5)):
            x,y,w,h=PT[n]; k=sc*d/1600; g=[(0,0),(1,0),(1,1),(0,1)]; o=mk(n,np.zeros((4,3)),[(3,2,1,0)],[(a,1-b) for a,b in g],mat(n,PRE+n+'.png',GC*.62)); z=Z0+(d-D0)*SL; s.items.append((o,np.array([(a*w*k+dx,d-16,z+h*k*(1-b)-foot) for a,b in g])))
        s.far=[]
        for n,d,ytop,lead in(('h_far',27.5,-330,0.),('h_sky',37.,-620,1.)):
            x,y,w,h=PT[n]; k=d/1600*1.25; nn=60; zz=np.linspace(0,1,nn); ed=np.cumsum(r.uniform(-1,1,nn)); ed-=np.linspace(ed[0],ed[-1],nn); ed=ed*.02+r.uniform(-.008,.008,nn); V=[];uv=[]
            for i in range(nn): V+=[(-w*k,zz[i]),(ed[i]*w*k-.03*w*k,zz[i])]; uv+=[(0,1-zz[i]),(.97+ed[i],1-zz[i])]
            o=mk(n,np.zeros((len(V),3)),[(2*i,2*i+2,2*i+3,2*i+1) for i in range(nn-1)],uv,mat(n,PRE+n+'.png',GC*.72,ext='EXTEND')); o.data.materials.append(rimmat()); 
            if lead: q=o.modifiers.new('p','SOLIDIFY'); q.thickness=.45; q.offset=0; q.material_offset_rim=1
            s.far.append((o,np.array(V),d,h*k,-ytop*d/1600,lead))
    def set(s,t):
        x=hx(t); k=float(sm(t,HIT-.02,HIT+.02)); tl=.9*float(sm(t,GO,1.5)); lift=.75+1.0*np.exp(-np.maximum(-s.P[:,0],0)/3.)*tl; p=rest(s.P[:,0]+x+1.5,np.clip(s.P[:,1],-9,99)); p[:,2]+=lift+s.r*.10; setv(s.o,p)
        for o,V in s.items: setv(o,V+np.array([x+.3,0,.35]))
        for o,V,d,hh,zt,lead in s.far: xx=(x+15)*(1.25 if not lead else 1.35)-d*.62-1.2+(0 if not lead else -.5); setv(o,np.stack([V[:,0]+xx,np.full(len(V),d-16.),zt-V[:,1]*hh],1))
# ---------------------------------------------------------------- the set
land=Land()
Strip('hedge2',150,v=on_ground(0,150)[1],w=(.7,1.5),amp=1.,seed=4,snap=(8,),gain=1.1)
Strip('hill',150,d=23.6,w=(1.4,2.8),amp=.9,seed=5,comp=.45,anc=.4,lift=1.2,gain=1.2)
Card('keep',(-770,-20),lean=.9) if False else None
Strip('patmos',120,d=23.9,w=(1.4,2.6),amp=.9,seed=6,comp=.6,lift=1.2)
hl=Hell()
Sheet('far2',32.,1.1,(-24,46)); Sheet('sky2',40.,1.7,(-34,58)); RV=River(); SC=Scraps()
class Swan(Card):
    """swims on, straight up the ribbon and over the top"""
    def __init__(s,n,foot,at): super().__init__(n,foot); s.a=at; s.g=s.sp.u
    def set(s,t,X):
        E=RV.E; q=s.a-.35*max(0,float(pose(t))-1.6); i=int(np.clip(np.searchsorted(RV.u,s.g+q)-1,0,len(RV.u)-2)); g=(s.g+q-RV.u[i])/(RV.u[i+1]-RV.u[i]); g=min(max(g,0),1); a=E[i]*(1-g)+E[i+1]*g; c=a.mean(0); wv=a[0]-a[1]; wv/=np.linalg.norm(wv); tx=E[i+1].mean(0)-E[i].mean(0); tx/=np.linalg.norm(tx); f=float(sm(t,when(s.g)-.1,when(s.g)+.4)); up=np.array([0,0,1.])*(1-f)+wv*f*(1 if wv[2]>-2 else 1); up/=np.linalg.norm(up); ex=np.array([1.,0,0])*(1-f)+tx*f; ex/=np.linalg.norm(ex); P0=s.sp.at(X) if f==0 else c; s.put(P0+s.L[:,:1]*ex+s.L[:,1:]*up+np.array([0,-.12,0]))
class Keep(Card):
    """the castle: one stiff board behind the hill, it leans and slides with it"""
    def __init__(s):
        super().__init__('keep',(-800,140),lean=.0,gain=1.17); s.sp=Spot(-800/1600*23.6,LV-.1); s.k=23.6/1600; x,y,w,h=PT['keep']; g=np.stack(np.meshgrid(np.linspace(0,1,5),np.linspace(0,1,5)),-1).reshape(-1,2); s.L=np.stack([(x+g[:,0]*w+800)*s.k,-(y+g[:,1]*h)*s.k],1); s.X0=-800*s.k
    def set(s,t,X): B=s.sp.at(X)-rest(s.sp.u,s.sp.v); hit=float(when(s.sp.u)); a=float(sm(t,hit,hit+.5)); an=a*19+10*float(sm(pose(t),2.9,3.1)*.5+sm(pose(t),3.6,3.8)*.6+sm(pose(t),4.1,4.25)*.5)+a*9*math.exp(-max(0,t-hit)/.6)*math.sin((t-hit)*9); M=rot((0,1,0),an)@rot((1,0,0),-6*a); q=M@np.stack([s.L[:,0],0*s.L[:,0],s.L[:,1]]); s.put(q.T+np.array([s.X0+B[0],7.72+1.*a*0,-.5*0+max(B[2]*1.25,-.6)*a+1.3*a]))
Keep(); Swan('swan1',(760,236),0.); Swan('swan2',(842,226),0.)
for n,f,k in(('clump_a',(455,155),dict(lean=.8)),('bush_a',(330,205),dict(lean=.8)),('bush_b',(392,198),dict(lean=.8)),('sower',(-452,157),dict(throw=(5,7.5,160,-1.5))),('man',(-690,330),dict(throw=(7.5,9.,150,-2.5))),('plough',(-340,340),dict(throw=(5,5.5,60,-2.5))),('horse',(60,334),dict(throw=(10.4,6.3,-34,-1.0))),
    ('painter',(1250,340),dict(lean=.45,dx=-120)),('house',(3052,318),dict(lean=.17,dx=-1330,tip=17,wob=.4)),('tree',(2206,394),dict(lean=.9,dx=-60,tip=9)),('reeds2',(620,352),dict(lean=.5)),('boat',(1185,214),dict(lean=1.,dx=90))): Card(n,f,**k)
for i in range(6): x,y,w,h=PT[f'sheep{i}']; Card(f'sheep{i}',(x+w/2,y+h-5),throw=(2.4+i%3*1.2,6.5+i%2*2,(-1)**i*150,-2.))
def under():      # what lies below the leaf: darkness with embers in it
    o=mk('under',[(-60,-9,-7.9),(80,-9,-7.9),(80,12,-1.2),(-60,12,-1.2)],[(0,1,2,3)],[(0,.1),(5,.1),(5,.95),(0,.95)],mat('under',PRE+'h_ground.png',.8,False,ext='REPEAT',tint=(1.7,.50,.14),emit=1.))
    return [n for n in o.data.materials[0].node_tree.nodes if n.type=='EMISSION'][0]
UN=under()
# ---------------------------------------------------------------- light
sun=bpy.data.lights.new('sun','SUN'); sun.energy=2.95; sun.angle=math.radians(2.5); sun.color=(1.,.955,.88); so=bpy.data.objects.new('sun',sun); col.objects.link(so); so.rotation_euler=Vector((-.66,-.44,.62)).to_track_quat('Z','Y').to_euler()
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; wd.node_tree.nodes['Background'].inputs[0].default_value=(.80,.92,1.12,1); wd.node_tree.nodes['Background'].inputs[1].default_value=.30
fire=bpy.data.lights.new('fire','AREA'); fire.size=9; fire.color=(1.,.30,.07); fo=bpy.data.objects.new('fire',fire); col.objects.link(fo)
cd=bpy.data.cameras.new('c'); cd.sensor_width=36; cd.lens=36*1600/1920; cd.clip_end=400; co=bpy.data.objects.new('c',cd); col.objects.link(co); sc.camera=co
glow=bpy.data.lights.new('glow','AREA'); glow.size=10; glow.size_y=2; glow.shape='RECTANGLE'; glow.color=(1.,.34,.08); go=bpy.data.objects.new('glow',glow); col.objects.link(go)      # the fire under the breaking edge
def frame(f):
    t=f/24.; X=land.set(t); hl.set(t); RV.set(t,X); SC.set(t,X)
    for c in CARDS: c.set(t,X)
    x,y,z,ya,pi,ro=cam(t); co.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(ya),4,'Z')@Matrix.Rotation(math.radians(90+pi),4,'X')@Matrix.Rotation(math.radians(ro),4,'Z')
    h=hx(t); fo.location=(h-2,-6,7); fo.rotation_euler=Vector((-.8,-.2,.5)).to_track_quat('Z','Y').to_euler(); fire.energy=900*float(sm(t,GO,1.6)); go.location=(h+3.5,-2.5,-6.6); go.rotation_euler=Vector((0,-.3,-1.)).to_track_quat('Z','Y').to_euler(); glow.energy=700*float(sm(t,GO+.2,1.6)); UN.inputs[1].default_value=.40*float(sm(t,.7,1.3))
if os.environ.get('DRY'):      # builds everything and moves it, draws nothing: finds mistakes without the graphics card
    [frame(f) for f in range(F0,F1,STEP)]; print('DRY OK'); sys.stdout.flush(); os._exit(0)
if os.environ.get('LOOK'):      # small rough looks on the processor (through kit.gpuq cpu), so that the graphics card stays free for others
    sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=SPP; sc.cycles.use_denoising=True; sc.cycles.denoiser='OPENIMAGEDENOISE'; sc.render.threads_mode='FIXED'; sc.render.threads=6; sc.render.resolution_x=W; sc.render.resolution_y=H_; sc.view_settings.view_transform='Standard'; sc.render.image_settings.file_format='PNG'; sc.render.use_persistent_data=True
else: gpu(sc,SPP,W,H_,adaptive=.04)
sc.cycles.max_bounces=4; sc.cycles.diffuse_bounces=2; sc.cycles.transparent_max_bounces=24; sc.render.film_transparent=False
os.makedirs(OUT,exist_ok=True); t0=time.time()
for f in range(F0,F1,STEP):
    p=os.path.abspath(os.path.join(OUT,f'{f:05d}.png'))
    if os.path.exists(p): continue
    if time.time()-t0>CH: print('CHUNK DONE'); sys.stdout.flush(); os._exit(3)
    a=time.time(); frame(f); sc.render.filepath=p[:-4]+'.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(p[:-4]+'.tmp.png',p); print('FRAME',f,round(time.time()-a,2),flush=True)
print('ALL DONE'); sys.stdout.flush(); os._exit(0)
