"""s39 in Blender. python tools/blend.py "s39 frames" scenes/s39/r39.py out/frames3d/s39 [all | 0-60:3 | 1,2,3]     number = film frame. SMALL=640 smaller, SPP=16, CPU=1 on the processor"""
import sys; sys.path[:0]=['scenes/s39','scenes/s39/rig','kit']; from solidfool import *; import act39 as A, life39 as L
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; W,H,SPP=cap(1920,1080,160); AS='assets/plates/s39/'
if os.environ.get('SMALL'): W=int(os.environ['SMALL']); H=round(W*9/32)*2
SPP=int(os.environ.get('SPP',SPP)); s=start(W,H,SPP); s.cycles.adaptive_threshold=.03
if os.environ.get('CPU'): s.cycles.device='CPU'; s.cycles.denoising_use_gpu=False; s.render.threads_mode='FIXED'; s.render.threads=10
T0=time.time()
# ---------------------------------------------------------------- the body
def bodymat(face=None):
    m,b=mat('days',.52,.32); col=N(m,'ShaderNodeVertexColor',layer_name='Col'); uv=N(m,'ShaderNodeUVMap'); uv.uv_map='UVMap'; gm=N(m,'ShaderNodeGamma'); gm.inputs[1].default_value=2.2; link(m,col.outputs[0],gm.inputs[0]); src=gm.outputs[0]
    if face is not None:
        u2=N(m,'ShaderNodeUVMap'); u2.uv_map='face'; t2=img(m,AS+f'face_{face}.jpg','EXTEND',vec=u2.outputs[0]); src=mix(m,attr(m,'fr').outputs['Fac'],src,t2.outputs[0])
    hs=N(m,'ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=1.16; hs.inputs['Value'].default_value=1.05; link(m,src,hs.inputs['Color'])
    gv=N(m,'ShaderNodeMapping'); link(m,uv.outputs[0],gv.inputs[0]); gv.inputs['Scale'].default_value=(.9,60,1); gr=noise(m,1,6,.65,vec=gv.outputs[0]); no=noise(m,24,7,.7); big=noise(m,2.4,3,.5)
    vo=N(m,'ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value=44; link(m,N(m,'ShaderNodeTexCoord').outputs['Object'],vo.inputs['Vector']); cr=math2(m,'MULTIPLY',rng(m,vo.outputs['Distance'],.006,.030,1.,0.),rng(m,big,.45,.62,.05,1.))
    sp=N(m,'ShaderNodeSeparateXYZ'); link(m,uv.outputs[0],sp.inputs[0]); fr=math2(m,'PINGPONG',sp.outputs[0],.5); sl=math2(m,'MULTIPLY',rng(m,fr,.0,.045,1.,0.),rng(m,noise(m,5,2,.5),.35,.6,.25,1.))          # the joint between two poses, strong in one place and lost in another
    wn=N(m,'ShaderNodeTexWhiteNoise',noise_dimensions='1D'); fl=math2(m,'FLOOR',sp.outputs[0]); link(m,fl,wn.inputs['W'])
    c=mix(m,1.,hs.outputs[0],mix(m,wn.outputs[0],(.80,.80,.82),(1.12,1.10,1.06)),'MULTIPLY'); c=mix(m,math2(m,'MULTIPLY',gr,.32),c,(.30,.22,.13),'MULTIPLY'); chip=rng(m,no,.655,.665); c=mix(m,math2(m,'MULTIPLY',cr,.5),c,sr((58,36,22))); c=mix(m,chip,c,sr((220,204,172))); c=mix(m,rng(m,no,.70,.71),c,sr((150,104,62))); c=mix(m,math2(m,'MULTIPLY',sl,.72),c,sr((38,22,14))); link(m,c,b.inputs['Base Color']); bump(m,b,math2(m,'ADD',math2(m,'ADD',math2(m,'MULTIPLY',sl,-1.2),math2(m,'MULTIPLY',chip,-.4)),gr),.4,.006); return m
BM=bodymat()
def ground(x,Z):
    """every shoe stands on the page: the legs of a slat reach down until its lowest shoe touches"""
    k=np.floor(x).astype(int); k0=k.min(); f=x-k; m=np.full(k.max()-k0+1,9.); i=(f>.25)&(f<.75); np.minimum.at(m,(k-k0)[i],Z[i]); ok=m<9; m=np.interp(np.arange(len(m)),np.where(ok)[0],m[ok]); q=m[k-k0]; j=np.clip(k-k0+np.sign(f-.5).astype(int),0,len(m)-1); w=np.clip((np.abs(f-.5)-.3)/.4,0,.5); q=q*(1-w)+m[j]*w; return Z-q*np.clip((.55-Z)/(.55-q),0,1)
def body(name,z,suf='',face=None,off=0.):
    z={k:z[k+suf] for k in('x','X','Z','F','C')}; z['Z']=ground(z['x'],np.maximum(z['Z'],0)); suf=''
    x=z['x'+suf]+off; q=np.interp(x,np.arange(L.NS+1),L.EDGE)+np.minimum(x,0)*L.SL; sc=L.size(q); return mesh(name,L.put(q,z['X'+suf]*sc,np.maximum(z['Z'+suf],0)*sc),z['F'+suf],np.stack([x,z['Z'+suf]],1),[BM if face is None else bodymat(face)],col=z['C'+suf]/255.)
def sharp(o,z,k,x):
    """the sharp drawing on the front of a slat; x: 0 front .. 1 back"""
    X,Z,F_=(z[n+str(k)] for n in('X','Z','F')); p3=np.stack([x*L.SL,X,Z],1).astype(np.float64); fn=np.cross(p3[F_[:,1]]-p3[F_[:,0]],p3[F_[:,2]]-p3[F_[:,0]]); n=np.stack([sum(np.bincount(F_[:,i],fn[:,c],len(X)) for i in range(3)) for c in range(3)],1); n/=np.linalg.norm(n,axis=1)[:,None]+1e-12; lo=x<.5; sg=np.sign(np.median(n[lo&(np.abs(n[:,0])>.9),0])); w=np.clip((n[:,0]*sg-.45)/.3,0,1)*lo; at=o.data.attributes.new('fr','FLOAT','POINT'); at.data.foreach_set('value',w.astype(np.float32)); u=o.data.uv_layers.new(name='face'); u.data.foreach_set('uv',np.stack([(X*470+520*.52)/520,(14+Z*470)/620],1).astype(np.float32)[F_.ravel()].ravel()); o.data.uv_layers['UVMap'].active_render=True
z=np.load(AS+'grow.npz'); GROW=[]
for k in range(A.NG): GROW.append(body(f'grow{k}',z,str(k),f'g{k}',off=-2.*k-1)); sharp(GROW[-1],z,k,z[f'x{k}']-k)
z=np.load(AS+'front.npz'); SLAT=[]
for k in range(L.FRONT):
    o=body(f'slat{k}',z,str(k),k if k<17 else None); SLAT.append(o)
    if k<17: sharp(o,z,k,z[f'x{k}']-k)
import glob; BODY=[body(f'b{c}',np.load(AS+f'body_{c}.npz')) for c in range(len(glob.glob(AS+'body_*.npz')))]
# ---------------------------------------------------------------- the globe: a page rolled into a ball
def globe():
    m,b=mat('globe',.82,.12); uv=N(m,'ShaderNodeUVMap').outputs[0]; t=img(m,AS+'globe.jpg','EXTEND',vec=uv); g=img(m,AS+'globe_gold.png','EXTEND','Non-Color',vec=uv); c=mix(m,1.,t.outputs[0],(.86,.86,.84),'MULTIPLY'); fi=noise(m,90,4,.62); c=mix(m,1.,c,mix(m,fi,(.84,.83,.81),(1.14,1.14,1.15)),'MULTIPLY'); gb=N(m,'ShaderNodeRGBToBW'); link(m,g.outputs[0],gb.inputs[0]); gg=gb.outputs[0]
    c=mix(m,math2(m,'MULTIPLY',gg,.6),c,sr((214,158,62))); link(m,c,b.inputs['Base Color']); link(m,math2(m,'MULTIPLY',gg,.75),b.inputs['Metallic']); link(m,rng(m,gg,0,1,.82,.34),b.inputs['Roughness']); bump(m,b,math2(m,'ADD',math2(m,'ADD',math2(m,'MULTIPLY',fi,.5),math2(m,'MULTIPLY',noise(m,5,3,.5),2.5)),math2(m,'MULTIPLY',gg,.5)),.20,.02)
    nq,ny=721,181; f=np.linspace(0,2*math.pi,nq); y=np.linspace(-6.6,6.6,ny); la=y/L.R; F,LA=np.meshgrid(f,la,indexing='ij'); V=L.R*np.stack([np.sin(LA),np.cos(LA)*np.sin(F),np.cos(LA)*np.cos(F)],-1).reshape(-1,3); U=np.stack([np.repeat(f/(2*math.pi),ny),np.clip(.5+np.tile(y,nq)/8.,.004,.996)],1); ii=np.arange(nq*ny).reshape(nq,ny); mesh('globe',V,np.stack([ii[:-1,:-1].ravel(),ii[:-1,1:].ravel(),ii[1:,1:].ravel(),ii[1:,:-1].ravel()],1),U,[m])
globe()
def sky():
    m,b=mat('sky',1,0); em=N(m,'ShaderNodeEmission'); t=img(m,AS+'sky.png','MIRROR',vec=N(m,'ShaderNodeUVMap').outputs[0]); link(m,mix(m,1.,t.outputs[0],(.62,.64,.70),'MULTIPLY'),em.inputs[0]); link(m,em.outputs[0],m.node_tree.nodes['Material Output'].inputs[0]); m.cycles.emission_sampling='NONE'
    nq,ny=241,81; f=np.linspace(0,2*math.pi,nq); la=np.linspace(-1.45,1.45,ny); F,LA=np.meshgrid(f,la,indexing='ij'); V=70*np.stack([np.sin(LA),np.cos(LA)*np.sin(F),np.cos(LA)*np.cos(F)],-1).reshape(-1,3); k=6/(2*math.pi); U=np.stack([np.repeat(f*k,ny),np.tile(la*k*16/9,nq)+.35],1); ii=np.arange(nq*ny).reshape(nq,ny); o=mesh('sky',V,np.stack([ii[:-1,:-1].ravel(),ii[:-1,1:].ravel(),ii[1:,1:].ravel(),ii[1:,:-1].ravel()],1),U,[m]); o.visible_shadow=False; o.visible_diffuse=False
sky()
# ---------------------------------------------------------------- he and his days
def loc(q,X=0.,Z=0.):
    """a place beside the body as a matrix: x right, y towards the past, z up"""
    c,t,r,up=L.frame(q); p=L.put(np.array([q]),np.array([X]),np.array([Z]))[0]; u=p/np.linalg.norm(p); r=np.cross(t,u); r/=np.linalg.norm(r); t=np.cross(u,r); return Matrix(((r[0],t[0],u[0],p[0]),(r[1],t[1],u[1],p[1]),(r[2],t[2],u[2],p[2]),(0,0,0,1)))
def stand(F,q,X,Z,turn,sc=1.,lean=0): F.place(0,0,turn,None,sc,1,lean); F.root.matrix_world=loc(q,X,Z)@F.root.matrix_world; bpy.context.view_layer.update()
HF=Fool(faces=('calm','shock','wonder','delight'),hands=(('open','relaxed'),('open','relaxed')),name='H'); FAT={'torso':(1.30,1.0),'hips':(1.18,1.0)}; HF.swell(FAT)
D=[]
for i,d in enumerate(A.DAYS):
    F=Fool(faces=(d['face'],),hands=((d['hands'][0],),(d['hands'][1],)),crown=bool(d['crown']),compass=bool(d['crown']),name=f'D{i}'); hk=d['head']; F.E['head']['k']=hk; D.append(F); ch=min(1,max(0,(hk-1)/.45)); F.swell({**FAT,'head':(1,1)},1+.22*ch)
def boxed(name):
    z=np.load(AS+f'prop_{name}.npz'); m,b=mat(name,.45,.4); t=img(m,AS+f'prop_{name}.png','EXTEND',vec=N(m,'ShaderNodeUVMap').outputs[0]); fi=noise(m,60,6,.7); c=mix(m,rng(m,fi,.64,.66),t.outputs[0],sr((214,196,160))); link(m,c,b.inputs['Base Color']); bump(m,b,fi,.3,.003); return mesh(name,z['V'],z['F'],z['U'],[m])
MARO=boxed('marotte'); SNAIL=boxed('snail')
def orb(name,c,r=.047):
    m,b=mat(name,.30,.5); fi=noise(m,30,6,.7); link(m,mix(m,rng(m,fi,.63,.65),c,sr((214,196,160))),b.inputs['Base Color']); z=np.load(PT+'ball.npz'); o=mesh(name,z['V']/np.abs(z['V']).max(),z['F'],None,[m]); o['r']=r; return o
ORB=[orb('orbR',sr((196,44,30))),orb('orbG',sr((222,168,60))),orb('orbB',sr((40,96,160)))]
def turned(prof,fold,amp,sq,seed):
    """a robe with straight carved pleats"""
    z,r=np.array(prof,float).T; q=np.concatenate([[0],np.cumsum(np.hypot(np.diff(z),np.diff(r)))]); u=np.linspace(0,q[-1],110); z=np.interp(u,q,z); r=np.interp(u,q,r); n=360; a=np.arange(n)*math.tau/n; f=1-np.abs(np.cos(a[None]*fold/2+.35*np.sin(z[:,None]*9+seed)+.5*np.sin(a[None]*2+seed)))**.55; k=np.clip((z.max()-z)/.16,0,1)[:,None]; rr=np.maximum(r[:,None]*(1-amp*2*(f-.3)*k)+.0008*np.sin(a[None]*17+z[:,None]*140),.0002); V=np.stack([rr*np.cos(a)[None],rr*np.sin(a)[None]*sq,np.repeat(z[:,None],n,1)],-1).reshape(-1,3); ii=np.arange(110*n).reshape(110,n); return V,np.stack([ii[:-1].ravel(),ii[1:].ravel(),np.roll(ii[1:],-1,1).ravel(),np.roll(ii[:-1],-1,1).ravel()],1)[:,::-1]
def gown(F):
    """the red gown of the king with its hem and cape of ermine, and red sleeves"""
    P=pm('gown',worn=-.05,crack=1.); red=(.72,.07,.05); fur=(.93,.89,.80)
    def dress(o,C):
        if 'Col' not in o.data.color_attributes: o.data.color_attributes.new('Col','FLOAT_COLOR','POINT')
        o.data.color_attributes['Col'].data.foreach_set('color',np.concatenate([C,np.ones((len(C),1))],1).astype(np.float32).ravel())
    for nm,prof,fold,amp,sq,par in(('gown',[(.190,.0),(.189,.040),(.175,.078),(.150,.096),(.110,.094),(.060,.084),(.015,.088),(-.06,.108),(-.18,.140),(-.30,.166),(-.40,.186),(-.500,.200),(-.508,.194),(-.490,.160),(-.440,.0)],15,.16,.70,'hips'),('cape',[(.206,.0),(.205,.036),(.196,.056),(.176,.086),(.150,.108),(.120,.118),(.112,.112),(.122,.080),(.150,.0)],9,.04,.76,'torso')):
        V,F_=turned(prof,fold,amp,sq,3); C=np.tile(np.array(red if nm=='gown' else fur),(len(V),1)); an=np.arctan2(V[:,1],V[:,0]); e=V[:,2]<-.415 if nm=='gown' else np.ones(len(V),bool); C[e]=fur; row=np.floor(V[:,2]/.032); u=an*(24 if nm=='gown' else 16)/math.tau+.5*(row%2); d=np.hypot((u-np.floor(u)-.5)*1.5,V[:,2]/.032-row-.5); C[e&(d<.25)]=(.05,.035,.03)
        o=mesh(nm,V,F_,np.zeros((len(V),2)),[P],col=C); o.parent=F.E[par]; o.location=(0,0,0) if par=='hips' else (.004,0,-.020); F.M.setdefault('gown',{})[nm]=o
    for j in('armL','armR','foreL','foreR'):
        for o in F.M[j].values():
            o.data=o.data.copy(); n=len(o.data.vertices); V=np.empty(n*3,np.float32); o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); C=np.tile(np.array(red),(n,1))
            if j[:4]=='fore': C[V[:,2]<-.044]=fur
            dress(o,C); [o.data.attributes[k].data.foreach_set('value',np.zeros(n,np.float32)) for k in('W','GL','B') if k in o.data.attributes]
    for j in('legL','legR','shinL','shinR','footL','footR','tasA','tasB','tasC','tasD','compass'):
        for o in F.M.get(j,{}).values(): o.hide_render=True
        if j=='compass': F.cord.hide_render=True
        if F.n+'ball'+j in bpy.data.objects: bpy.data.objects[F.n+'ball'+j].hide_render=True
gown(D[0])
def objs(F): return [o for d in F.M.values() for o in d.values()]+[bpy.data.objects[F.n+'ball'+j] for j in BALL]
VIS={F.n:[(o,o.hide_render) for o in objs(F)]+([(F.cord,F.cord.hide_render)] if hasattr(F,'cord') else []) for F in D+[HF]}
def see(F,on):
    for o,h in VIS[F.n]: o.hide_render=h or not on
_pose=Fool.pose
def pose(F,P):
    """as in the rig, with a larger head for the young ones"""
    _pose(F,P); k=F.E['head'].get('k',1.)
    if k!=1: F.E['head'].matrix_local=F.E['head'].matrix_local@Matrix.Scale(k,4); bpy.context.view_layer.update()
# ---------------------------------------------------------------- light: goes with the lens, so that it is always the same hour
def sun(e,col,ang): Lg=bpy.data.lights.new('sun','SUN'); Lg.energy=e; Lg.color=col; Lg.angle=math.radians(ang); o=bpy.data.objects.new('sun',Lg); bpy.context.scene.collection.objects.link(o); return o
KEY=sun(3.7,(1,.90,.74),3.); FILL=sun(.95,(.50,.64,1),40); RIM=sun(1.1,(.62,.74,1),8); world((.10,.13,.24),.50)
cm=camera((0,0,9),(0,0,0),30)
def lights(q,sd):
    M=loc(q); R3=M.to_3x3()
    for o,d in((KEY,(-.80*sd,.62,-.72)),(FILL,(.8*sd,.5,-.35)),(RIM,(.35*sd,-.9,-.42))): d=R3@Vector(d); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
LAST=[None]
def lens(t):
    c,to,mm=A.cam(t); p=L.pole(*c); g=L.pole(*to); up=p/np.linalg.norm(p); f=(g-p)/np.linalg.norm(g-p); r=np.cross(f,up); r/=np.linalg.norm(r); u=np.cross(r,f); return Matrix(((r[0],u[0],-f[0],p[0]),(r[1],u[1],-f[1],p[1]),(r[2],u[2],-f[2],p[2]),(0,0,0,1))),mm,c
cm.rotation_mode='QUATERNION'; q_=None          # the lens on the time line, only so that Blender can blur the flight
for i in range(-1,314):
    M,mm,c=lens(i/24.); cm.location=M.to_translation(); q=M.to_quaternion()
    if q_ and q.dot(q_)<0: q.negate()
    cm.rotation_quaternion=q; q_=q; cm.data.lens=mm; cm.keyframe_insert('location',frame=i); cm.keyframe_insert('rotation_quaternion',frame=i); cm.data.keyframe_insert('lens',frame=i)
s.render.use_motion_blur=True; s.render.motion_blur_shutter=.14
def setup(i):
    t=i/24.; n=i//3; s.frame_set(i); c=lens(t)[2]; cq=c[0]; lights(cq+1.0,1)
    if n==LAST[0]: return
    LAST[0]=n
    for k,o in enumerate(SLAT): o.hide_render=k<A.front(n) or (6.6<t<8.6)
    for k,o in enumerate(BODY):
        q0,q1=(L.EDGE[min(L.NS,L.FRONT+42*x)] for x in(k,k+1)); o.hide_render=not(2.2<t<5.3 or any(q0+w<cq+9.5 and q1+w>cq-1.6 for w in((0,) if t<6 else (0,L.LAP))))
    on=t<5.4 or t>8.8; see(HF,on)
    if on: P,fc,l,r_,q,tn=A.himself(n); pose(HF,P); stand(HF,q,0,0,tn,1.1); [setattr(o,'hide_render',k!=fc) for k,o in HF.M['head'].items()]; [setattr(o,'hide_render',k!=l) for k,o in HF.M['handL'].items()]; [setattr(o,'hide_render',k!=r_) for k,o in HF.M['handR'].items()]
    for g_,o in enumerate(GROW): o.hide_render=n<int(A.T_STEP*8)+g_
    for k,F in enumerate(D):
        d=A.DAYS[k]; P,o_,h=A.day(k,n); vis=o_>0 and d['q']>cq-1.5 and d['q']<cq+7; see(F,vis)
        for x in((MARO,) if d['kind']=='dance' else ORB if d['kind']=='balls' else (SNAIL,) if d['kind']=='snail' else ()): x.hide_render=not vis
        if not vis: continue
        sc=float(L.size(d['q'])); X=d['side']*(.10+(.36*sc+.10)*o_); v_=(loc(d['q'],X,up0:=sc*d.get('top',0)).inverted()@cm.matrix_world.translation); look=max(-115,min(115,math.degrees(math.atan2(v_.x,-v_.y)))); tn=-look*(.35+.55*o_); pose(F,P)
        if d['kind']=='first': tn=-60; X=-.45
        up_=0.; tn+=0
        if 'top' in d: up_=sc*d['top']-.9*sc*d['big']*(1-o_); X=0.; tn=-look*.9
        if d['kind']=='snail': tn=-look*.7
        if d['kind']=='crawl': tn=-look+38
        stand(F,d['q'],X,h*sc+up_,tn,sc*d['big']*((.45+.55*o_) if 'top' in d else 1),0 if 'top' in d else d['side']*((1-o_)*22+(7 if d['kind']!='first' else 0)))
        if d['kind']=='crawl':
            M=loc(d['q'],X,up_); low=min((M.inverted()@F.E[j].matrix_world.translation).z for j in('shinL','shinR')); F.root.matrix_world=Matrix.Translation(M.to_3x3()@Vector((0,0,.03*sc*d['big']-low)))@F.root.matrix_world; bpy.context.view_layer.update()
        if d['kind']=='dance': M=F.E['handR'].matrix_world.translation; Rm=loc(d['q'],X)@Matrix.Rotation(math.radians(-tn),4,'Z')@Matrix.Rotation(math.radians(10*(1 if (n+k*3)%4<2 else -1)),4,'Y'); Rm.translation=M; MARO.matrix_world=Rm@Matrix.Scale(d['big'],4)@Matrix.Translation((0,-.006,-.36))
        if d['kind']=='balls':
            for O,(x,z_) in zip(ORB,A.balls(k,n)): O.matrix_world=F.root.matrix_world@Matrix.Translation((x,-.20,z_-.5))@Matrix.Scale(O['r'],4)
        if d['kind']=='snail': SNAIL.matrix_world=loc(d['q'],X)@Matrix.Rotation(math.radians(-tn),4,'Z')@Matrix.Translation((-.20-.004*(n%8),-.30*sc*d['big'],0))@Matrix.Rotation(math.radians(20),4,'Z')
print('BUILT',round(time.time()-T0,1)); sys.stdout.flush()
Q=a[1] if len(a)>1 else 'all'
if Q=='all': Ls=[i for i in range(0,312,12)]+[i for i in range(0,312) if i%12]
elif '-' in Q: q,_,st=Q.partition(':'); lo,hi=map(int,q.split('-')); Ls=list(range(lo,hi+1,int(st or 1)))
else: Ls=[int(x) for x in Q.split(',')]
if Q=='all': Ls=list(range(0,312,6))+[i for i in range(312) if i%6]
loop(312,setup,out,110,Ls)
