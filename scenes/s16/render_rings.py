"""s16 version 3, first half without the Fool: rings, wings, the eye opens.  python tools/blend.py "s16 rings" scenes/s16/render_rings.py run a b [step] | at 0,2.4,4 | push
-> out/frames3d/s16/v5/NNNNN.png (number = new screen second x 24), v3at/. The plaster itself, lights and camera come from render3d.py (its first part is read in), size and samples from kit/quality.py"""
import sys,os; sys.path[:0]=['tools','scenes/s16']; sys.path.append('kit'); from quality import cap
A0=sys.argv[sys.argv.index('--')+1:]; sys.argv=sys.argv[:sys.argv.index('--')+1]+['c1']; src=open('scenes/s16/render3d.py',encoding='utf-8').read(); exec(compile(src[:src.index("OUT='out/frames3d/s16/'")],'render3d','exec'))
import rings as R, numpy as np
s.render.resolution_x,s.render.resolution_y,_=cap(1920,1080,64); s.cycles.samples=min(_,int(os.environ.get('SPP','32'))); s.cycles.transparent_max_bounces=24
FV=[]
def fillable(m,mode):
    """the plaster runs in between the rings: transparent except within `fill` of the nearest ring line"""
    nt=m.node_tree; l=nt.links; b=nt.nodes['Principled BSDF']; out=nt.nodes['Material Output']; u=N(m,'ShaderNodeUVMap').outputs[0]; q=N(m,'ShaderNodeSeparateXYZ'); l.new(u,q.inputs[0]); U,V=q.outputs[0],q.outputs[1]; f=N(m,'ShaderNodeValue'); FV.append(f)
    if mode=='wing':
        w=math2(m,'SUBTRACT',1.,math2(m,'MULTIPLY',2.,math2(m,'ABSOLUTE',math2(m,'SUBTRACT',math2(m,'MULTIPLY',U,2.),1.)))); v=math2(m,'MAXIMUM',math2(m,'DIVIDE',math2(m,'SUBTRACT',V,.03),.955),.002); k=math2(m,'ADD',v,math2(m,'DIVIDE',math2(m,'MULTIPLY',w,w),math2(m,'MULTIPLY',v,4.)))
        x=math2(m,'MULTIPLY',math2(m,'SUBTRACT',k,.16),(R.KL-1)/.84); d=math2(m,'PINGPONG',math2(m,'MINIMUM',math2(m,'MAXIMUM',x,0.),R.KL-1.),.5); d=math2(m,'ADD',math2(m,'MULTIPLY',d,2.),math2(m,'MULTIPLY',math2(m,'MAXIMUM',math2(m,'SUBTRACT',x,R.KL-1.),0.),.10))
    else: d=math2(m,'MULTIPLY',math2(m,'PINGPONG',math2(m,'MULTIPLY',U if mode=='lid' else V,24. if mode=='lid' else 12.),.5),2.)
    a=math2(m,'LESS_THAN',d,f.outputs[0]); tr=N(m,'ShaderNodeBsdfTransparent'); mx=N(m,'ShaderNodeMixShader'); l.new(a,mx.inputs[0]); l.new(tr.outputs[0],mx.inputs[1]); l.new(b.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],out.inputs[0]); out_[m.name]=(mx,b,out)
out_={}
for m,k in((Mw,'wing'),(Mb,'v'),(Mc,'v'),(Ml,'lid')): fillable(m,k)
def solidify(on):
    for mx,b,out in out_.values(): out.id_data.links.new((b if on else mx).outputs[0],out.inputs[0])
for m in(Mw,Mb,Mc,Me,Ml):      # old plaster in raking light: deeper scrapes and small chips
    for n in m.node_tree.nodes:
        if n.type=='BUMP': n.inputs['Strength'].default_value=.62; n.inputs['Distance'].default_value=.034
# the rings
me=bpy.data.meshes.new('rings'); F=R.faces(); me.vertices.add(R.NR*R.NS*R.NC); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32)); me.polygons.foreach_set('loop_total',np.full(len(F),4,np.int32)); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); at=me.attributes.new('g','FLOAT','POINT'); me.update(calc_edges=True); RO=bpy.data.objects.new('rings',me); s.collection.objects.link(RO)
mr=bpy.data.materials.new('ringm'); mr.use_nodes=True; l=mr.node_tree.links; b=mr.node_tree.nodes['Principled BSDF']; g=N(mr,'ShaderNodeAttribute',attribute_name='g').outputs['Fac']; tc=N(mr,'ShaderNodeTexCoord').outputs['Object']; nz=N(mr,'ShaderNodeTexNoise'); l.new(tc,nz.inputs[0]); nz.inputs['Scale'].default_value=9; nz.inputs['Detail'].default_value=5
mx=N(mr,'ShaderNodeMix',data_type='RGBA'); l.new(g,mx.inputs[0]); mx.inputs[6].default_value=(.86,.84,.79,1); mx.inputs[7].default_value=(.035,.040,.055,1); ml=N(mr,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY'); ml.inputs[0].default_value=.6; l.new(mx.outputs[2],ml.inputs[6]); l.new(nz.outputs[0],ml.inputs[7]); 
rp=N(mr,'ShaderNodeMapRange'); l.new(nz.outputs[0],rp.inputs[0]); rp.inputs[1].default_value=.35; rp.inputs[2].default_value=.6; rp.inputs[3].default_value=.55; rp.inputs[4].default_value=1.; l.new(rp.outputs[0],ml.inputs[7]); l.new(ml.outputs[2],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.6      # g: how far away (rings.far)
l.new(mx.outputs[2],b.inputs['Emission Color']); EM=N(mr,'ShaderNodeValue'); l.new(EM.outputs[0],b.inputs['Emission Strength']); me.materials.append(mr)
SP=[x for x in SP if x[3] not in('palm','finger')]
RIM=area((8,9,3),4,0,col=(.86,.92,1.))
def frame(t):
    """everything at the new screen second t"""
    T=R.clock(t); tl.LIDK[0]=R.lid(t); setup(max(T,19.03)); s.render.use_border=False       # setup(): camera, lights, eye, halo, solids of the old scene at T
    C,r,u,f,F=R.cam(t); co.matrix_world=mathutils.Matrix(((r[0],u[0],-f[0],C[0]),(r[1],u[1],-f[1],C[1]),(r[2],u[2],-f[2],C[2]),(0,0,0,1))); c.lens=F*36/1920
    e=tl.ramp(t,R.LIE[0],R.LIE[1]); KEY.data.energy=4300*(1+.9*(1-e)+.40*e*(1-tl.ramp(t,4.3,5.15))); BNC.data.energy=26+20*(1-e); RIM.data.energy=500*(1-e); EM.outputs[0].default_value=.012+.05*(1-tl.ramp(t,.1,1.1))
    fl=tl.ramp(t,*R.FILL,0,1.02,lambda u:tl.cl(u)**1.3); solidify(t>=R.FILL[1]+.4)
    for v in FV: v.outputs[0].default_value=fl if fl<1 else 9.
    for n,(o,_,_) in O.items():
        if n in('halo','halo2'): o.hide_render=t<R.FILL[1]-.3
        elif t<R.FILL[0]: o.hide_render=True
        elif n in('eye','iris','pupil') and t<R.FILL[1]+.1 or n=='collar' and t<4.4: o.hide_render=True
    for q in SOL: k=tl.ramp(t,R.FILL[1]-.4,R.FILL[1]+.4); q.hide_render=k<=0; q.scale=(k,k,k)
    P,rr,g=R.rings(t); fa,fe=R.far(t,P); rr=rr[:,None]*(1+fe*(1.25*(1-fa)**2.2-.62*fa)); g=fe*.96*np.clip((fa-.22)/.55,0,1)**.8; RO.hide_render=bool(rr[:200].max()<.0015)
    if not RO.hide_render: me.vertices.foreach_set('co',R.tubes(P,rr).astype(np.float32).ravel()); at.data.foreach_set('value',np.repeat(g.ravel(),R.NC).astype(np.float32)); me.update()
OUT='out/frames3d/s16/'
if os.environ.get('TEST'): s.cycles.device='CPU'; s.cycles.samples=5; s.render.resolution_x,s.render.resolution_y=480,270; s.render.threads_mode='FIXED'; s.render.threads=5; OUT=os.environ['TEST']+'/'      # a quick look at the motion on the processor, only through kit.gpuq cpu
def shot(p,t):
    q=time.time(); frame(t); q1=time.time(); s.render.filepath=os.path.abspath(p[:-4]+f'.{os.getpid()}.tmp.png'); bpy.ops.render.render(write_still=True); os.replace(s.render.filepath,p); print('FRAME',p,'setup',round(q1-q,2),'render',round(time.time()-q1,2),flush=True)
t0=time.time()
if A0[0]=='at':
    os.makedirs(OUT+'v5at',exist_ok=True)
    for x in A0[1].split(','): shot(f'{OUT}v5at/{float(x):05.2f}.png',float(x))
    os._exit(0)
os.makedirs(OUT+'v5',exist_ok=True)
for f in range(int(A0[1]),int(A0[2]),int(A0[3]) if len(A0)>3 else 1):
    p=f'{OUT}v5/{f:05d}.png'
    if os.path.exists(p): continue
    if time.time()-t0>(9e9 if os.environ.get('TEST') else 100): print('CHUNK DONE',flush=True); os._exit(3)
    shot(p,f/24)
print('ALL DONE',flush=True); os._exit(0)
