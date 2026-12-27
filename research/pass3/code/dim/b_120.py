import sys; sys.path[:0]=['out/check/dim']; from common3d import *
s=start(1280,720,112); z=np.load('out/check/dim/c120.npz'); V,E,C,F,ring,fc=[z[k] for k in('V','E','C','F','ring','fc')]
def R4(a,b,t): M=np.eye(4); c,q=np.cos(t),np.sin(t); M[a,a]=c; M[b,b]=c; M[a,b]=-q; M[b,a]=q; return M
A=float(os.environ.get('A','.07'))
own=z['own']; c0=C[np.argmax(C[:,0])]; f0=next(i for i,cc in enumerate(fc) if np.argmax(C[:,0]) in cc); m=V[F[f0]].mean(0); m[0]=0; n3=m[1:]/np.linalg.norm(m[1:])
def turnto(a,b): v=np.cross(a,b); c=a@b; K_=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K_+K_@K_/(1+c)
R3=turnto(n3,np.array([.10,-.99,.09])/np.linalg.norm([.10,-.99,.09]))      # one five-sided window of the middle room looks at us
W=lambda X:np.concatenate([X[:,1:]@R3.T,-X[:,:1]],1)@R4(1,3,A).T@R4(0,3,A*.5).T
def st(X): return X[...,:3]/(1-X[...,3:]+1e-9)
def arc(p,q,n): 
    w=np.arccos(np.clip(p@q,-1,1)); t=np.linspace(0,1,n)[:,None]; return (np.sin((1-t)*w)*p+np.sin(t*w)*q)/np.sin(w)
V4=W(V); C4=W(C); NS=8; vs=[];fs=[];n0=0; ORB=float(os.environ.get('MAXR','2.6')); vr=np.linalg.norm(st(V4),axis=1); keep=[k for k in range(120) if vr[own[k]].max()<ORB]; cs=[set(np.flatnonzero(own[k])) for k in keep]; print('rooms',len(keep))
for a,b in E:
    P=arc(V4[a],V4[b],13); X=st(P); r=.021/(1-P[:,3]); 
    if not any(a in q and b in q for q in cs): continue
    T=np.gradient(X,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); up=np.array([.3,.5,.81]); B=np.cross(T,up); B/=np.linalg.norm(B,axis=1,keepdims=True); D=np.cross(T,B); an=np.arange(NS)/NS*2*np.pi+np.pi/8
    ring_=X[:,None]+r[:,None,None]*(np.cos(an)[None,:,None]*B[:,None]+np.sin(an)[None,:,None]*D[:,None]); vs.append(ring_.reshape(-1,3)); i,j=np.meshgrid(np.arange(12),np.arange(NS),indexing='ij'); k=(i*NS+j).ravel(); k2=(i*NS+(j+1)%NS).ravel(); fs.append(np.stack([k,k2,k2+NS,k+NS],1)+n0); n0+=13*NS
mg,b=mat('gold',.33,.5); b.inputs['Metallic'].default_value=1.; nn=noise(mg,60,5,.65); link(mg,mix(mg,rng(mg,nn,.35,.7),(.80,.47,.13),(.98,.74,.32)),b.inputs['Base Color']); wv=N(mg,'ShaderNodeTexWave'); wv.inputs['Scale'].default_value=60; wv.inputs['Distortion'].default_value=2; bump(mg,b,math2(mg,'ADD',wv.outputs[1],nn),.35,.004)
mesh('ribs',np.concatenate(vs),np.concatenate(fs),None,[mg],smooth=False)
# knots
bs=[];bf=[];n0=0
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1); ob=bpy.context.object; bv=np.array([v.co for v in ob.data.vertices]); bF=np.array([p.vertices for p in ob.data.polygons]); bpy.data.objects.remove(ob)
for iv,p in enumerate(V4):
    x=st(p)
    if not any(iv in q for q in cs): continue
    bs.append(x+bv*.036/(1-p[3])); bf.append(bF+n0); n0+=len(bv)
mesh('knots',np.concatenate(bs),np.concatenate(bf),None,[mg])
# panes: painted horn in the cells of three of the twelve rings
kp=set(keep); FC=np.array([st(V4[f].mean(0)/np.linalg.norm(V4[f].mean(0))) for f in F]); bound=np.array([len(kp&set(cc))==1 for cc in fc]); rad=np.hypot(FC[:,0],FC[:,2]); PAL=[(.80,.05,.03),(.02,.11,.60),(.95,.55,.07),(.03,.30,.20)]
back=np.flatnonzero(bound&(FC[:,1]>.12)); lev=np.zeros(len(F),int)-1; order=back[np.argsort(rad[back])]; lv=0; last=None
for i in order:
    if last is not None and rad[i]-last>.10: lv+=1
    last=rad[i]; lev[i]=lv
cols={k:PAL[k%4] for k in range(lv+1)}; print('levels',lv+1)
for r,col in cols.items():
    vs=[];fs=[];us=[];n0=0
    for iF,f in enumerate(F):
        if lev[iF]!=r: continue
        Q=V4[f]; m=Q.mean(0); m/=np.linalg.norm(m); G=[m]; g=6; idx={}
        pts=[]; tri=[]
        for a in range(5):
            p,q=Q[a],Q[(a+1)%5]
            for i in range(g+1):
                for j in range(g+1-i): w=m*(g-i-j)+p*i+q*j; idx[a,i,j]=len(pts); pts.append(w/np.linalg.norm(w))
            for i in range(g):
                for j in range(g-i):
                    tri.append((idx[a,i,j],idx[a,i+1,j],idx[a,i,j+1]))
                    if i+j<g-1: tri.append((idx[a,i+1,j],idx[a,i+1,j+1],idx[a,i,j+1]))
        X=st(np.array(pts)); 
        
        vs.append(X); fs.append(np.array(tri)+n0); n0+=len(pts)
    mm,b=mat(f'pane{r}',.25,.5); no=noise(mm,9,6,.65); C_=mix(mm,rng(mm,no,.3,.75),tuple(x*.45 for x in col),tuple(min(1,x*1.35+.02) for x in col)); tl=N(mm,'ShaderNodeBsdfTranslucent'); tr=N(mm,'ShaderNodeBsdfTransparent'); link(mm,C_,tl.inputs[0]); link(mm,C_,b.inputs['Base Color']); link(mm,C_,tr.inputs[0]); a1=N(mm,'ShaderNodeMixShader'); a1.inputs[0].default_value=.6; link(mm,b.outputs[0],a1.inputs[1]); link(mm,tl.outputs[0],a1.inputs[2]); a2=N(mm,'ShaderNodeMixShader'); a2.inputs[0].default_value=.30; link(mm,a1.outputs[0],a2.inputs[1]); link(mm,tr.outputs[0],a2.inputs[2]); link(mm,a2.outputs[0],mm.node_tree.nodes['Material Output'].inputs[0]); bump(mm,b,no,.4,.02)
    mesh(f'panes{r}',np.concatenate(vs),np.concatenate(fs),None,[mm],smooth=True)
L=bpy.data.lights.new('mid','POINT'); L.energy=float(os.environ.get('MID','25')); L.shadow_soft_size=.05; L.color=(1,.86,.6); lo=bpy.data.objects.new('mid',L); s.collection.objects.link(lo); lo.location=(0,0,0)
mb,bb=mat('bg',1,0); em=N(mb,'ShaderNodeEmission'); t=img(mb,'out/check/dim/s13bg.png','EXTEND'); link(mb,t.outputs[0],em.inputs[0]); em.inputs[1].default_value=.55; link(mb,em.outputs[0],mb.node_tree.nodes['Material Output'].inputs[0]); mesh('bg',[(-16,9,-9),(16,9,-9),(16,9,9),(-16,9,9)],[[0,1,2,3]],[(0,0),(1,0),(1,1),(0,1)],[mb])
world((.42,.33,.22),.55); area((-4,-5,5),1.2,900,(0,0,0),(1,.9,.72)); area((5,-3,-2),3,160,(0,0,0),(.45,.55,1)); area((0,7.5,0),7,1500,(0,0,0),(1,.95,.85)).visible_camera=False
camera((float(os.environ.get('CX','.0')),-float(os.environ.get('CY','9.4')),.5),(0,0,0),float(os.environ.get('LENS','46'))); shoot(os.environ.get('OUT','out/check/dim/c120.png'))
