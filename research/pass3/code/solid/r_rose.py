"""the rose window that turns through itself: the exact 120-cell. r_rose.py out_dir mode [frames]. mode: test (960x540, 120 frames) or still
THE PATH. Ten rooms stand in a ring through the middle; every one opens into the next by a five-sided door. The turn goes along this ring and the lens stands on its axis, so it always passes through the middle of a door (doors have no glass) and never through a wall."""
import sys; sys.path[:0]=['out/check/solid']; from solidfool import *
a=sys.argv[sys.argv.index('--')+1:]; out,mode=a[0],a[1]; only=[int(x) for x in a[2].split(',')] if len(a)>2 else None; W_,H_,SP=(1920,1080,160) if mode=='still' else (960,540,72)
s=start(W_,H_,int(os.environ.get('SPP',SP))); s.cycles.transparent_max_bounces=40; z=np.load('out/check/dim/c120.npz'); V,E,C,F,fc,own=[z[k] for k in('V','E','C','F','fc','own')]
red=int(np.argmax(C[:,0])); f0=next(i for i,cc in enumerate(fc) if red in cc); m=V[F[f0]].mean(0); m[0]=0; n3=m[1:]/np.linalg.norm(m[1:])
def turnto(a,b): v=np.cross(a,b); c=a@b; K_=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K_+K_@K_/(1+c)
R3=turnto(n3,np.array([0,-1.,0]))
def R4(a,b,t): M=np.eye(4); c,q=np.cos(t),np.sin(t); M[a,a]=c; M[b,b]=c; M[a,b]=-q; M[b,a]=q; return M
base=lambda X:np.concatenate([X[...,1:]@R3.T,-X[...,:1]],-1)
V0=base(V); C0=base(C)
# layers of rooms round the red one
adj=[[set(),] for _ in range(120)]; NB={k:set() for k in range(120)}
for x,y in fc: NB[x].add(y); NB[y].add(x)
lay=np.full(120,99); lay[red]=0; q=[red]
while q:
    k=q.pop(0)
    for j in NB[k]:
        if lay[j]==99: lay[j]=lay[k]+1; q.append(j)
print('layers',np.bincount(lay)); FL=lay[fc].min(1); FC0=np.array([V0[f].mean(0) for f in F]); FC0/=np.linalg.norm(FC0,axis=1,keepdims=True); door=np.hypot(FC0[:,0],FC0[:,2])<1e-3; print('doors',door.sum())
PAL=['ruby','blue','gold','sky','green','ruby','blue','gold','blue']; key=[f'{PAL[l]}{(i*7)%2}' for i,l in enumerate(FL)]
# beams: a cast moulding, not a rope
NA,NS=15,10; ea,eb=V0[E[:,0]],V0[E[:,1]]; w=np.arccos(np.clip((ea*eb).sum(1),-1,1))[:,None,None]; t=np.linspace(0,1,NA)[None,:,None]; ARC=(np.sin((1-t)*w)*ea[:,None]+np.sin(t*w)*eb[:,None])/np.sin(w); tt=np.linspace(0,1,NA); prof=1+.55*np.exp(-((tt-.5)/.035)**2)+.35*np.exp(-((tt-.09)/.05)**2)+.35*np.exp(-((tt-.91)/.05)**2); prof=prof*1.0
an=np.arange(NS)/NS*2*np.pi; sect=1+.16*np.cos(an*5)
i,j=np.meshgrid(np.arange(NA-1),np.arange(NS),indexing='ij'); fa=np.stack([(i*NS+j).ravel(),(i*NS+(j+1)%NS).ravel(),((i+1)*NS+(j+1)%NS).ravel(),((i+1)*NS+j).ravel()],1); FB=(fa[None]+np.arange(len(E))[:,None,None]*NA*NS).reshape(-1,4); rngs=np.random.default_rng(3); off=rngs.uniform(0,20,(len(E),2))
UB=np.stack(np.broadcast_arrays(tt[None,:,None]*1.0+off[:,None,None,0],(np.arange(NS)/NS*.55)[None,None,:]+off[:,None,None,1]),-1).reshape(-1,2)
# knots
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1); ob=bpy.context.object; bv=np.array([v.co for v in ob.data.vertices]); bF=np.array([p.vertices for p in ob.data.polygons]); bpy.data.objects.remove(ob); ph=np.arctan2(bv[:,1],bv[:,0]); bv=bv*(1+.10*np.cos(6*ph)*(1-bv[:,2]**2))[:,None]; FK=(bF[None]+np.arange(600)[:,None,None]*len(bv)).reshape(-1,3); UK=((bv[None,:,:2]+bv[None,:,2:]*np.array([.7,-.6]))*.3+rngs.uniform(0,20,(600,1,2))).reshape(-1,2)
# panes
g=8; pts=[];tri=[];uvp=[]; idx={}
for a_ in range(5):
    for i in range(g+1):
        for j in range(g+1-i): idx[a_,i,j]=len(pts); pts.append((a_,(g-i-j)/g,i/g,j/g))
    for i in range(g):
        for j in range(g-i):
            tri.append((idx[a_,i,j],idx[a_,i+1,j],idx[a_,i,j+1]))
            if i+j<g-1: tri.append((idx[a_,i+1,j],idx[a_,i+1,j+1],idx[a_,i,j+1]))
pts=np.array(pts); tri=np.array(tri); A5=np.array([[np.sin(k*2*np.pi/5),np.cos(k*2*np.pi/5)] for k in range(6)]); ka=pts[:,0].astype(int); uvp=(pts[:,2:3]*A5[ka]+pts[:,3:4]*A5[ka+1])*.5*.985+.5
def pane4(Q):   # Q: n x 5 x 4
    c=Q.mean(1,keepdims=True); P=c*pts[None,:,1,None]+Q[:,ka]*pts[None,:,2,None]+Q[:,(ka+1)%5]*pts[None,:,3,None]; return P/np.linalg.norm(P,axis=-1,keepdims=True)
PA=pane4(V0[F])                      # panes in four dimensions, turned every frame
def st(X): return X[...,:3]/(1-X[...,3:]+1e-7)
mg,b=mat('gold',.33,.5); uv=N(mg,'ShaderNodeUVMap').outputs[0]; t1=img(mg,TX+'goldworn.jpg','MIRROR',vec=uv); mp=N(mg,'ShaderNodeMapping'); link(mg,uv,mp.inputs[0]); mp.inputs['Scale'].default_value=(1.7,1.7,1); n1=noise(mg,3.2,8,.72,vec=mp.outputs[0]); wear=rng(mg,n1,.52,.64); geo=N(mg,'ShaderNodeNewGeometry'); 
gc=mix(mg,.60,sr((232,176,78)),t1.outputs[0]); gc=mix(mg,rng(mg,noise(mg,1.1,3,.5,vec=mp.outputs[0]),.35,.65,0,.5),gc,sr((250,214,140))); gc=mix(mg,math2(mg,'MULTIPLY',wear,.9),gc,sr((112,40,24))); link(mg,gc,b.inputs['Base Color']); link(mg,rng(mg,wear,0,1,.95,.10),b.inputs['Metallic']); link(mg,math2(mg,'ADD',rng(mg,noise(mg,6,4,.6,vec=mp.outputs[0]),.3,.7,.20,.44),math2(mg,'MULTIPLY',wear,.25)),b.inputs['Roughness']); bump(mg,b,math2(mg,'SUBTRACT',noise(mg,7,6,.62,vec=mp.outputs[0]),math2(mg,'MULTIPLY',wear,.5)),.55,.02)
ribs=mesh('ribs',np.zeros((len(E)*NA*NS,3)),FB,UB,[mg]); knots=mesh('knots',np.zeros((600*len(bv),3)),FK,UK,[mg]); PO={}
def attrset(o,n,v): 
    at=o.data.attributes.get(n) or o.data.attributes.new(n,'FLOAT','POINT'); at.data.foreach_set('value',np.asarray(v,np.float32))
for k in sorted(set(key)):
    ids=np.array([i for i in range(720) if key[i]==k]); n=len(pts); FF=(tri[None]+np.arange(len(ids))[:,None,None]*n).reshape(-1,3); mm,b=mat('glass'+k,.38,.12); t=img(mm,TX+f'glass_{k}.png','EXTEND',vec=N(mm,'ShaderNodeUVMap').outputs[0]); al=attr(mm,'A').outputs['Fac']; lead=t.outputs[1]
    em=N(mm,'ShaderNodeEmission'); link(mm,t.outputs[0],em.inputs[0]); link(mm,attr(mm,'G').outputs['Fac'],em.inputs[1]); link(mm,t.outputs[0],b.inputs['Base Color']); ad=N(mm,'ShaderNodeAddShader'); link(mm,b.outputs[0],ad.inputs[0]); link(mm,em.outputs[0],ad.inputs[1]); tr=N(mm,'ShaderNodeBsdfTransparent'); link(mm,mix(mm,math2(mm,'MULTIPLY',al,.6),(1,1,1),t.outputs[0]),tr.inputs[0]); mx=N(mm,'ShaderNodeMixShader'); link(mm,al,mx.inputs[0]); link(mm,tr.outputs[0],mx.inputs[1]); link(mm,ad.outputs[0],mx.inputs[2]); link(mm,mx.outputs[0],mm.node_tree.nodes['Material Output'].inputs[0]); bump(mm,b,noise(mm,20,4,.6,vec=N(mm,'ShaderNodeUVMap').outputs[0]),.4,.01)
    PO[k]=(ids,mesh('pane'+k,np.zeros((len(ids)*n,3)),FF,np.tile(uvp,(len(ids),1)),[mm]))
RA=float(os.environ.get('RA','.88')); W0,W1=.45,.535; REDV=own[red]; REDE=REDV[E[:,0]]&REDV[E[:,1]]
L=bpy.data.lights.new('mid','POINT'); L.energy=5; L.shadow_soft_size=.05; L.color=(1,.80,.55); lo=bpy.data.objects.new('mid',L); s.collection.objects.link(lo)
mb,bb=mat('bg',1,0); em=N(mb,'ShaderNodeEmission'); t=img(mb,'out/check/dim/s13bg.png','MIRROR'); hs=N(mb,'ShaderNodeHueSaturation'); link(mb,t.outputs[0],hs.inputs['Color']); rb=N(mb,'ShaderNodeRGBToBW'); link(mb,t.outputs[0],rb.inputs[0])
sepc=N(mb,'ShaderNodeSeparateColor'); link(mb,t.outputs[0],sepc.inputs[0]); star=rng(mb,math2(mb,'SUBTRACT',sepc.outputs[0],math2(mb,'MULTIPLY',sepc.outputs[2],.35)),.02,.16)                # what is gold in the sky stays gold
bl=sepc.outputs[2]; rubyc=mix(mb,rng(mb,bl,.05,.40),(.16,.004,.006),(.62,.018,.016)); rubyc=mix(mb,rng(mb,noise(mb,.55,6,.6),.35,.7,0,.6),rubyc,(.30,.006,.02)); rubyc=mix(mb,star,rubyc,(1.0,.60,.16)); SKY=N(mb,'ShaderNodeMix',data_type='RGBA'); link(mb,t.outputs[0],SKY.inputs[6]); link(mb,rubyc,SKY.inputs[7]); link(mb,SKY.outputs[2],em.inputs[0]); em.inputs[1].default_value=.8; link(mb,em.outputs[0],mb.node_tree.nodes['Material Output'].inputs[0]); mesh('bg',[(-20,11,-11.3),(20,11,-11.3),(20,11,11.3),(-20,11,11.3)],[[0,1,2,3]],[(0,0),(1,0),(1,1),(0,1)],[mb])
world((.42,.33,.24),.50); area((-4,-7,5),1.2,900,(0,0,0),(1,.9,.72)); fil=area((5,-5,-3),3,160,(0,0,0),(.45,.55,1))
D=float(os.environ.get('D','7.6')); cam=camera((0,-D,0),(0,0,0),float(os.environ.get('LENS','45'))); ss=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
def setup(i,th=None,tw=None):
    if th is None: u=i/119.; th=np.radians(92+90*(.15*u+.85*ss(-.05,1.05,u))); tw=.30*th
    # turn: the red room (at w=-1) travels towards us along the ring
    R=R4(1,3,-th).T@np.eye(4); T=R4(0,2,tw).T; X=lambda Q:Q@R@T
    A=X(ARC); P=st(A); vis=np.where(REDE,1.,ss(W1,W0,A[...,3].max(1))); r=.0150/(1-A[...,3])*prof[None]; r=np.minimum(r,.24)*vis[:,None]; far=np.where(vis<.02,99,np.linalg.norm(P,axis=-1).max(1)); r=np.where(far[:,None]>45,0,r); d=np.gradient(P,axis=1); d/=np.linalg.norm(d,axis=-1,keepdims=True)+1e-9; up=np.array([.3,.5,.81]); B=np.cross(d,up); B/=np.linalg.norm(B,axis=-1,keepdims=True)+1e-9; Dv=np.cross(d,B); q=P[:,:,None]+r[:,:,None,None]*sect[None,None,:,None]*(np.cos(an)[None,None,:,None]*B[:,:,None]+np.sin(an)[None,None,:,None]*Dv[:,:,None]); q=np.where((far>45)[:,None,None,None],np.array([0,60.,0]),q)
    ribs.data.vertices.foreach_set('co',q.astype(np.float32).ravel()); ribs.data.update()
    v=X(V0); p=st(v); rk=np.minimum(.030/(1-v[:,3]),.42); kv=np.where(REDV,1.,ss(W1,W0,v[:,3])); rk=rk*kv; fr=(np.linalg.norm(p,axis=1)>45)|(kv<.02); p=np.where(fr[:,None],np.array([0,60.,0]),p); knots.data.vertices.foreach_set('co',(p[:,None]+bv[None]*rk[:,None,None]).astype(np.float32).ravel()); knots.data.update()
    fcn=X(FC0); fp=st(fcn); size=.33/(1-fcn[:,3]); dist=np.linalg.norm(fp-np.array([0,-D,0]),axis=1); nr=fp[:,1]/(np.linalg.norm(fp,axis=1)+1e-6)
    al=ss(-.22,.30,nr); al=np.maximum(al,ss(.34,.20,np.linalg.norm(fp,axis=1))); al=al*np.where(FL==0,1,ss(W1,W0,np.where(REDV[F],-1,v[F][...,3]).max(1))**1.5); al=np.where(FL==0,np.maximum(al,RA+(1-RA)*ss(-.5,.3,nr)),al); al=al*ss(.45,1.5,dist/np.maximum(size,1e-3)); al=np.where(door,ss(.05,.30,fp[:,1])*ss(W1,W0,v[F][...,3].max(1))**1.5,al); al=np.where(np.linalg.norm(fp,axis=1)>30,0,al)*.95
    for k,(ids,o) in PO.items():
        Q=st(X(PA[ids])); bad=np.abs(Q).max((1,2))>60; Q=np.where(bad[:,None,None],np.array([0,60.,0]),Q); o.data.vertices.foreach_set('co',Q.astype(np.float32).ravel()); n=len(pts); gl=1.95*(1 if k[:4]!='ruby' else 1.75); attrset(o,'A',np.repeat(al[ids],n)); attrset(o,'G',np.repeat(gl*(.75+.25*al[ids]),n)); o.data.update()
    pole=X(C0)[red][3]; SKY.inputs[0].default_value=float(ss(np.cos(np.radians(40)),np.cos(np.radians(20)),pole)); L.energy=float(5+8*ss(.6,1,pole)); c=X(C0)[red]; print('theta',round(np.degrees(th),1),'pole',round(pole,3),'sky',round(SKY.inputs[0].default_value,2))
if mode=='still':
    th=float(os.environ.get('TH','70')); setup(0,np.radians(th),.30*np.radians(th)); shoot(out)
loop(120,setup,out,100,only)
