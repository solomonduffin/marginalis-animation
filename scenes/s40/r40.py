"""s40 the rose window: the exact 120-cell of gold and glass, turned in four dimensions. Made from out/check/solid/r_rose.py.
python tools/blend.py "s40 look" scenes/s40/r40.py look OUT.png "th=60;th=90;t=3.5" [width] [samples]      a sheet of small pictures
python tools/blend.py "s40 frames" scenes/s40/r40.py film A B                                              frames A..B -> out/frames3d/s40/
THE PATH. Ten rooms stand in a ring through the middle; every one opens into the next by a five-sided door. The turn goes along this ring and the lens stands on its axis, so it always passes through the middle of a door (doors have no glass) and never through a wall."""
import sys,os; sys.path[:0]=['scenes/s40','out/check/dim','kit','tools']; from common3d import *; from quality import cap; from four import *; import tl
a=sys.argv[sys.argv.index('--')+1:]; mode=a[0]; W_,H_,SP=cap(1920,1080,160); SP=min(SP,int(os.environ.get('SPP','48')) if SP<=64 else SP); PL='assets/plates/s40/'
if mode=='look': W_=int(a[3]) if len(a)>3 else 480; W_=min(W_,1280); H_=W_*9//16; SP=min(64,int(a[4]) if len(a)>4 else 20)
s=start(W_,H_,SP); s.cycles.transparent_max_bounces=40
def sr(c): return tuple(((x/255)/12.92 if x/255<=.04045 else (((x/255)+.055)/1.055)**2.4) for x in c)
def attr(m,n): q=N(m,'ShaderNodeAttribute'); q.attribute_name=n; return q
NB={k:set() for k in range(120)}
for x,y in fc: NB[x].add(y); NB[y].add(x)
lay=np.full(120,99); lay[red]=0; q=[red]
while q:
    k=q.pop(0)
    for j in NB[k]:
        if lay[j]==99: lay[j]=lay[k]+1; q.append(j)
FL=lay[fc].min(1); FC0=np.array([V0[f].mean(0) for f in F]); FC0/=np.linalg.norm(FC0,axis=1,keepdims=True); door=np.hypot(FC0[:,0],FC0[:,2])<1e-3
ETA=np.round(np.degrees(np.arctan2(np.hypot(FC0[:,0],FC0[:,2]),np.hypot(FC0[:,1],FC0[:,3])))).astype(int); PH=np.degrees(np.arctan2(FC0[:,3],FC0[:,1]))%360
# colour and drawing go by rings round the axis, as in a real rose. The turn keeps every pane in its ring, so the window stays a rose while its rooms go through it. Only one room is red
RING={0:'gold1',16:'gold0',27:'sky1',32:'blue0',44:'gold2',46:'sky2',58:'sky0',63:'gold2',90:'gold1'}
key=[('ruby0' if e<45 else 'ruby2') if l==0 else (('blue1','green0')[int(round(p_/36.))%2]) if e==74 else RING[e] for l,e,p_ in zip(FL,ETA,PH)]
# beams: a cast moulding, not a rope
NA,NS=15,10; ea,eb=V0[E[:,0]],V0[E[:,1]]; w=np.arccos(np.clip((ea*eb).sum(1),-1,1))[:,None,None]; tt=np.linspace(0,1,NA); t=tt[None,:,None]; ARC=(np.sin((1-t)*w)*ea[:,None]+np.sin(t*w)*eb[:,None])/np.sin(w); prof=1+.55*np.exp(-((tt-.5)/.035)**2)+.35*np.exp(-((tt-.09)/.05)**2)+.35*np.exp(-((tt-.91)/.05)**2)
an=np.arange(NS)/NS*2*np.pi; sect=1+.16*np.cos(an*5)
i,j=np.meshgrid(np.arange(NA-1),np.arange(NS),indexing='ij'); fa=np.stack([(i*NS+j).ravel(),(i*NS+(j+1)%NS).ravel(),((i+1)*NS+(j+1)%NS).ravel(),((i+1)*NS+j).ravel()],1); FB=(fa[None]+np.arange(len(E))[:,None,None]*NA*NS).reshape(-1,4); rngs=np.random.default_rng(3); off=rngs.uniform(0,20,(len(E),2))
UB=np.stack(np.broadcast_arrays(tt[None,:,None]*1.0+off[:,None,None,0],(np.arange(NS)/NS*.55)[None,None,:]+off[:,None,None,1]),-1).reshape(-1,2)
# knots
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1); ob=bpy.context.object; bv=np.array([v.co for v in ob.data.vertices]); bF=np.array([p.vertices for p in ob.data.polygons]); bpy.data.objects.remove(ob); ph=np.arctan2(bv[:,1],bv[:,0]); bv=bv*(1+.10*np.cos(6*ph)*(1-bv[:,2]**2))[:,None]; FK=(bF[None]+np.arange(600)[:,None,None]*len(bv)).reshape(-1,3); UK=((bv[None,:,:2]+bv[None,:,2:]*np.array([.7,-.6]))*.3+rngs.uniform(0,20,(600,1,2))).reshape(-1,2)
# panes
g=8; pts=[];tri=[]; idx={}
for a_ in range(5):
    for i in range(g+1):
        for j in range(g+1-i): idx[a_,i,j]=len(pts); pts.append((a_,(g-i-j)/g,i/g,j/g))
    for i in range(g):
        for j in range(g-i):
            tri.append((idx[a_,i,j],idx[a_,i+1,j],idx[a_,i,j+1]))
            if i+j<g-1: tri.append((idx[a_,i+1,j],idx[a_,i+1,j+1],idx[a_,i,j+1]))
pts=np.array(pts); tri=np.array(tri); A5=np.array([[np.sin(k*2*np.pi/5),np.cos(k*2*np.pi/5)] for k in range(6)]); ka=pts[:,0].astype(int); uvp=(pts[:,2:3]*A5[ka]+pts[:,3:4]*A5[ka+1])*.5*.985+.5
def pane4(Q): c=Q.mean(1,keepdims=True); P=c*pts[None,:,1,None]+Q[:,ka]*pts[None,:,2,None]+Q[:,(ka+1)%5]*pts[None,:,3,None]; return P/np.linalg.norm(P,axis=-1,keepdims=True)
PA=pane4(V0[F])
mg,b=mat('gold',.33,.5); uv=N(mg,'ShaderNodeUVMap').outputs[0]; t1=img(mg,PL+'goldworn.jpg','MIRROR',vec=uv); mp=N(mg,'ShaderNodeMapping'); link(mg,uv,mp.inputs[0]); mp.inputs['Scale'].default_value=(1.7,1.7,1); n1=noise(mg,3.2,8,.72,vec=mp.outputs[0]); wear=rng(mg,n1,.52,.64)
gc=mix(mg,.60,sr((232,176,78)),t1.outputs[0]); gc=mix(mg,rng(mg,noise(mg,1.1,3,.5,vec=mp.outputs[0]),.35,.65,0,.5),gc,sr((250,214,140))); gc=mix(mg,math2(mg,'MULTIPLY',wear,.9),gc,sr((112,40,24))); link(mg,gc,b.inputs['Base Color']); link(mg,rng(mg,wear,0,1,.95,.10),b.inputs['Metallic']); link(mg,math2(mg,'ADD',rng(mg,noise(mg,6,4,.6,vec=mp.outputs[0]),.3,.7,.20,.44),math2(mg,'MULTIPLY',wear,.25)),b.inputs['Roughness']); bump(mg,b,math2(mg,'SUBTRACT',noise(mg,7,6,.62,vec=mp.outputs[0]),math2(mg,'MULTIPLY',wear,.5)),.55,.02)
NA2,NS2=121,6; an2=np.arange(NS2)/NS2*2*np.pi; i,j=np.meshgrid(np.arange(NA2-1),np.arange(NS2),indexing='ij'); fa2=np.stack([(i*NS2+j).ravel(),(i*NS2+(j+1)%NS2).ravel(),((i+1)*NS2+(j+1)%NS2).ravel(),((i+1)*NS2+j).ravel()],1); FB2=(fa2[None]+np.arange(1200)[:,None,None]*NA2*NS2).reshape(-1,4); UB2=np.stack(np.broadcast_arrays(np.linspace(0,8,NA2)[None,:,None]+off[:,None,None,0],(np.arange(NS2)/NS2*.55)[None,None,:]+off[:,None,None,1]),-1).reshape(-1,2)
hoops=mesh('hoops',np.zeros((1200*NA2*NS2,3)),FB2,UB2,[mg]); hoops.hide_render=True
ribs=mesh('ribs',np.zeros((len(E)*NA*NS,3)),FB,UB,[mg]); knots=mesh('knots',np.zeros((600*len(bv),3)),FK,UK,[mg]); PO={}
def attrset(o,n,v): at=o.data.attributes.get(n) or o.data.attributes.new(n,'FLOAT','POINT'); at.data.foreach_set('value',np.asarray(v,np.float32))
for k in sorted(set(key)):
    ids=np.array([i for i in range(720) if key[i]==k]); n=len(pts); FF=(tri[None]+np.arange(len(ids))[:,None,None]*n).reshape(-1,3); mm,b=mat('glass'+k,.38,.12); t=img(mm,PL+f'glass_{k}.png','EXTEND',vec=N(mm,'ShaderNodeUVMap').outputs[0]); al=attr(mm,'A').outputs['Fac']
    em=N(mm,'ShaderNodeEmission'); link(mm,t.outputs[0],em.inputs[0]); link(mm,attr(mm,'G').outputs['Fac'],em.inputs[1]); link(mm,t.outputs[0],b.inputs['Base Color']); ad=N(mm,'ShaderNodeAddShader'); link(mm,b.outputs[0],ad.inputs[0]); link(mm,em.outputs[0],ad.inputs[1]); tr=N(mm,'ShaderNodeBsdfTransparent'); link(mm,mix(mm,math2(mm,'MULTIPLY',al,.6),(1,1,1),t.outputs[0]),tr.inputs[0]); mx=N(mm,'ShaderNodeMixShader'); link(mm,al,mx.inputs[0]); link(mm,tr.outputs[0],mx.inputs[1]); link(mm,ad.outputs[0],mx.inputs[2]); link(mm,mx.outputs[0],mm.node_tree.nodes['Material Output'].inputs[0]); bump(mm,b,noise(mm,20,4,.6,vec=N(mm,'ShaderNodeUVMap').outputs[0]),.4,.01)
    PO[k]=(ids,mesh('pane'+k,np.zeros((len(ids)*n,3)),FF,np.tile(uvp,(len(ids),1)),[mm]))
MB=os.environ.get('MB','1')=='1'; RA=.88; W0,W1=.45,.535; REDE=REDV[E[:,0]]&REDV[E[:,1]]
L=bpy.data.lights.new('mid','POINT'); L.energy=5; L.shadow_soft_size=.05; L.color=(1,.80,.55); lo=bpy.data.objects.new('mid',L); s.collection.objects.link(lo)
mb,bb=mat('bg',1,0); em=N(mb,'ShaderNodeEmission'); t=img(mb,'out/check/dim/s13bg.png','MIRROR')
sepc=N(mb,'ShaderNodeSeparateColor'); link(mb,t.outputs[0],sepc.inputs[0]); star=rng(mb,math2(mb,'SUBTRACT',sepc.outputs[0],math2(mb,'MULTIPLY',sepc.outputs[2],.35)),.02,.16)                # what is gold in the sky stays gold
bl=sepc.outputs[2]; rubyc=mix(mb,rng(mb,bl,.05,.40),(.16,.004,.006),(.62,.018,.016)); rubyc=mix(mb,rng(mb,noise(mb,.55,6,.6),.35,.7,0,.6),rubyc,(.30,.006,.02)); dm=img(mb,PL+'skyglass.jpg','MIRROR'); rubyc=dm.outputs[0]; rubyc=mix(mb,star,rubyc,(1.0,.60,.16)); SKY=N(mb,'ShaderNodeMix',data_type='RGBA'); link(mb,t.outputs[0],SKY.inputs[6]); link(mb,rubyc,SKY.inputs[7]); link(mb,SKY.outputs[2],em.inputs[0]); em.inputs[1].default_value=.8; link(mb,em.outputs[0],mb.node_tree.nodes['Material Output'].inputs[0]); mesh('bg',[(-20,11,-11.3),(20,11,-11.3),(20,11,11.3),(-20,11,11.3)],[[0,1,2,3]],[(0,0),(1,0),(1,1),(0,1)],[mb]); SE=em
world((.42,.33,.24),.36); area((-4,-7,5),1.2,900,(0,0,0),(1,.9,.72)); fil=area((5,-5,-3),3,160,(0,0,0),(.45,.55,1))
cam=camera((0,-7.6,0),(0,0,0),tl.LENS); GONE=np.array([0,60.,0])
def tubes(P,r,an,sect):
    d=np.gradient(P,axis=1); d/=np.linalg.norm(d,axis=-1,keepdims=True)+1e-9; up=np.array([.3,.5,.81]); B=np.cross(d,up); B/=np.linalg.norm(B,axis=-1,keepdims=True)+1e-9; Dv=np.cross(d,B); return P[:,:,None]+r[:,:,None,None]*sect[None,None,:,None]*(np.cos(an)[None,None,:,None]*B[:,:,None]+np.sin(an)[None,None,:,None]*Dv[:,:,None])
def geo(q,big):
    """all points of one moment: beams (or hoops), knots, panes"""
    M=turn(np.radians(q['th']),np.radians(q['tw'])); X=lambda Q:Q@M; cp=np.array(q['cam']); thin=1-.86*q['thin']
    if not big:
        A=X(ARC); P=st(A); vis=np.where(REDE,1.,ss(W1,W0,A[...,3].max(1))); r=np.where(REDE,.0150,.0112)[:,None]/(1-A[...,3])*prof[None]; r=np.minimum(r,.24)*vis[:,None]; far=np.where(vis<.02,99,np.linalg.norm(P,axis=-1).max(1)); Q=np.where((far>45)[:,None,None,None],GONE,tubes(P,r,an,sect))
    else:
        A=X(rings(q['grow'],q['hopf'],NA2)); P=st(A); lim=W1+.30*ss(0,.6,q['grow']); vis=ss(lim,lim-.12,A[...,3]); fl=(np.linspace(-1,1,NA2)*(HALF+(np.pi-HALF)*q['grow'])/HALF+1)/2; pr=np.interp(fl,tt,prof,1,1); pr=1+(pr-1)*(1-q['thin']); r=np.minimum(np.where(REDE,.0150,.0112)[:,None]/(1-A[...,3]),.10)*pr[None]*vis*thin*ss(.8,3.,np.linalg.norm(P-cp,axis=-1)); P=np.where(A[...,3:]>.93,P/np.linalg.norm(P,axis=-1,keepdims=True)*5.2,P); Q=tubes(P,r,an2,np.ones(NS2))
    v=X(V0); p=st(v); kv=np.where(REDV,1.,ss(W1,W0,v[:,3])); rk=np.minimum(np.where(REDV,.030,.0215)/(1-v[:,3]),.42)*kv*max(0.,1-1.25*q['thin']); fr=(np.linalg.norm(p,axis=1)>45)|(kv<.02); p=np.where(fr[:,None],GONE,p); G={'hoops' if big else 'ribs':Q,'knots':p[:,None]+bv[None]*rk[:,None,None]}
    for k,(ids,o) in PO.items(): Q=st(X(PA[ids])); bad=np.abs(Q).max((1,2))>60; G[k]=np.where(bad[:,None,None],GONE,Q)
    return G
def setup(q,q2=None):
    """q2: the state a 24th later; then fast things are blurred by their own speed"""
    M=turn(np.radians(q['th']),np.radians(q['tw'])); X=lambda Q:Q@M; aim(cam,q['cam'],q['to']); cp=np.array(q['cam']); big=q['grow']>0; ribs.hide_render=big; hoops.hide_render=not big; G=geo(q,big); G2=geo(q2,big) if q2 else None; s.render.use_motion_blur=bool(q2); s.render.motion_blur_shutter=.5
    OB=dict(ribs=ribs,hoops=hoops,knots=knots,**{k:o for k,(_,o) in PO.items()})
    for k,Q in G.items():
        me=OB[k].data; Q=Q.astype(np.float32); me.vertices.foreach_set('co',Q.ravel())
        if q2: vel=(G2[k]-Q)*24; vel=np.where(np.linalg.norm(vel,axis=-1,keepdims=True)>120,0,vel); at=me.attributes.get('velocity') or me.attributes.new('velocity','FLOAT_VECTOR','POINT'); at.data.foreach_set('vector',vel.astype(np.float32).ravel())
        elif me.attributes.get('velocity'): me.attributes.remove(me.attributes['velocity'])
        me.update()
    v=X(V0); fcn=X(FC0); fp=st(fcn); size=.33/(1-fcn[:,3]); dist=np.linalg.norm(fp-cp,axis=1); nr=fp[:,1]/(np.linalg.norm(fp,axis=1)+1e-6)
    al=ss(-.22,.30,nr); al=np.maximum(al,ss(.34,.20,np.linalg.norm(fp,axis=1))); al=al*np.where(FL==0,1,ss(W1,W0,np.where(REDV[F],-1,v[F][...,3]).max(1))**1.5); al=np.where(FL==0,np.maximum(al,RA+(1-RA)*ss(-.5,.3,nr)),al); al=al*ss(.45,1.5,dist/np.maximum(size,1e-3)); al=np.where(door,ss(.05,.30,fp[:,1])*ss(W1,W0,v[F][...,3].max(1))**1.5,al); al=np.where(np.linalg.norm(fp,axis=1)>30,0,al)*.95*q['glass']
    D=-cp[1]; rp=st(v[REDV]); rc=rp.mean(0); f2=np.stack([fp[:,0],fp[:,2]],1)/(fp[:,1]+D)[:,None]; r2=np.hypot(rp[:,0],rp[:,2])/np.maximum(rp[:,1]+D,.1); Rr=r2.max(); clear=ss(1.35*Rr,.75*Rr,np.hypot(*f2.T))*ss(.24,.17,Rr)*(fp[:,1]<rc[1])*(rc[1]>-.2); al=np.where(FL==0,al,al*(1-.96*clear))      # when it comes back from behind, the glass before the red room gives way
    for k,(ids,o) in PO.items(): n=len(pts); gl=1.35*(1 if k[:4]!='ruby' else 1.02); attrset(o,'A',np.repeat(al[ids],n)); attrset(o,'G',np.repeat(gl*(.75+.25*al[ids]),n))
    pole=X(C0)[red][3]; SKY.inputs[0].default_value=float(ss(np.cos(np.radians(40)),np.cos(np.radians(20)),pole)); L.energy=float(2.2+2.5*ss(.6,1,pole)); SE.inputs[1].default_value=.8*(1-q['dark'])
if mode=='look':
    L_=[]; tmp=a[1][:-4]+'_%02d.png'
    for n_,sp in enumerate(a[2].split(';')):
        kv={x.split('=')[0]:float(x.split('=')[1]) for x in sp.split(',')}; t_=kv.pop('t',None); q=tl.state(t_ or 0.); q['tw']=.3*kv['th'] if 'th' in kv else q['tw']; q.update(kv); setup(q,tl.state(t_+1/24.) if t_ is not None and MB else None); s.render.filepath=os.path.abspath(tmp%n_); t0=time.time(); bpy.ops.render.render(write_still=True); print('LOOK',sp,round(time.time()-t0,2))
    sys.stdout.flush(); os._exit(0)
if mode=='dry':      # no picture, no graphics card: does the program run at every moment?
    for f in range(0,282,int(a[1])): setup(tl.state(f/24.),tl.state((f+1)/24.) if 3.4<f/24.<11. else None); print('DRY',f,sys.stdout.flush())
    os._exit(0)
A_,B_=int(a[1]),int(a[2]); fd='out/frames3d/s40/'; os.makedirs(fd,exist_ok=True); t0=time.time()
MBT=lambda f:MB and 3.4<f/24.<11.
for f in sorted(range(A_,B_),key=lambda f:(f%12!=0,f%4!=0,f)):
    p=os.path.abspath(f'{fd}{f:05d}.png')
    if os.path.exists(p): continue
    if time.time()-t0>120: print('CHUNK DONE'); sys.stdout.flush(); os._exit(3)
    t1=time.time(); setup(tl.state(f/24.),tl.state((f+1)/24.) if MBT(f) else None); s.render.filepath=p[:-4]+'.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(p[:-4]+'.tmp.png',p); print('FRAME',f,round(time.time()-t1,2))
print('ALL DONE'); sys.stdout.flush(); os._exit(0)
