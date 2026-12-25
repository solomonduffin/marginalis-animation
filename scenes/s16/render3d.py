"""Scene 16, the plaster. python tools/blend.py "s16" scenes/s16/render3d.py lo|hi t0 t1 [step]      frames -> out/frames3d/s16/lo|hi/NNNNN.png (RGBA, 24 per second, number = scene time * 24)
                       python tools/blend.py "s16" scenes/s16/render3d.py at 14.5,20.9 [name]      stills -> out/frames3d/s16/at/"""
import sys,os; sys.path[:0]=['tools','scenes/s16']; import bpy,math,time,numpy as np,mathutils; from blend_common import *; from mathforms import grid_mesh,set_grid; import tl
A=sys.argv[sys.argv.index('--')+1:]; mode=A[0]; big=mode in('hi','at','pose','knot','v2','c1'); bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
gpu(s,16 if mode in('hi','at','knot','v2','c1') else 10,1920 if big else 960,1080 if big else 540,adaptive=.03); s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'; s.cycles.max_bounces=2; s.cycles.diffuse_bounces=1; s.cycles.glossy_bounces=2; s.cycles.sample_clamp_indirect=4; s.cycles.debug_bvh_type='DYNAMIC_BVH'; s.cycles.debug_use_spatial_splits=False
def N(m,t,**k):
    n=m.node_tree.nodes.new(t)
    for a,b in k.items(): setattr(n,a,b)
    return n
def math2(m,op,a,b=None,c=None):
    n=N(m,'ShaderNodeMath',operation=op)
    for i,x in enumerate((a,b,c)):
        if x is None: continue
        if isinstance(x,(int,float)): n.inputs[i].default_value=x
        else: m.node_tree.links.new(x,n.inputs[i])
    return n.outputs[0]
WIRE=[]; NW=[False]
def plaster(name,lines,edge=(None,None),width=.013,line=.27,scr=1.,col=(.80,.785,.745),per=False):
    """old plaster: engraved curvature lines, the marks of the scraper, stains, small pits, and a breath of spectrum where it is thinnest"""
    m=bpy.data.materials.new(name); m.use_nodes=True; l=m.node_tree.links; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.62; b.inputs['Specular IOR Level'].default_value=.22
    u=N(m,'ShaderNodeUVMap').outputs[0]; q=N(m,'ShaderNodeSeparateXYZ'); l.new(u,q.inputs[0]); U,V=q.outputs[0],q.outputs[1]
    at=N(m,'ShaderNodeAttribute',attribute_name='met'); mq=N(m,'ShaderNodeSeparateXYZ'); l.new(at.outputs['Vector'],mq.inputs[0]); MU,MV=mq.outputs[0],mq.outputs[1]   # world length per unit u, v: lines keep one width
    def ln(x,k,M): f=math2(m,'MULTIPLY',math2(m,'PINGPONG',math2(m,'MULTIPLY',x,float(k)),.5),math2(m,'DIVIDE',M,float(k))); r=N(m,'ShaderNodeMapRange',interpolation_type='SMOOTHSTEP'); l.new(f,r.inputs[0]); r.inputs[1].default_value=0; r.inputs[2].default_value=width; r.inputs[3].default_value=1; r.inputs[4].default_value=0; return r.outputs[0]
    L=math2(m,'MAXIMUM',ln(U,lines[0],MU),ln(V,lines[1],MV))
    wv=N(m,'ShaderNodeValue'); wv.outputs[0].default_value=1.; WIRE.append(wv); L=math2(m,'MULTIPLY',L,wv.outputs[0])      # 0 in the close shot: there the engraving is drawn by scene.py and curves with the ball
    if per:      # the grain runs on across the join of the sheet: u goes round a circle
        a_=math2(m,'MULTIPLY',U,2*math.pi); cu,su=math2(m,'COSINE',a_),math2(m,'SINE',a_)
    def noise(sx,sy,det=4,ro=.6):
        if per: q_=N(m,'ShaderNodeCombineXYZ'); l.new(math2(m,'MULTIPLY',cu,sx/6.283),q_.inputs[0]); l.new(math2(m,'MULTIPLY',su,sx/6.283),q_.inputs[1]); l.new(math2(m,'MULTIPLY',V,sy),q_.inputs[2]); n=N(m,'ShaderNodeTexNoise'); l.new(q_.outputs[0],n.inputs['Vector']); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=ro; return n.outputs[0]
        mp=N(m,'ShaderNodeMapping'); l.new(u,mp.inputs[0]); mp.inputs['Scale'].default_value=(sx,sy,1); n=N(m,'ShaderNodeTexNoise'); l.new(mp.outputs[0],n.inputs['Vector']); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=ro; return n.outputs[0]
    k=lines[0]/40.; stain=noise(5*k,4,5,.62); scrape=noise(230*k,7,3,.7); scrape2=noise(16*k,150,3,.7); pits=noise(150*k,95,2,.5); pit=N(m,'ShaderNodeMapRange'); l.new(pits,pit.inputs[0]); pit.inputs[1].default_value=.70; pit.inputs[2].default_value=.76; pit.inputs[3].default_value=0; pit.inputs[4].default_value=1
    tone=math2(m,'MULTIPLY_ADD',stain,.42,.76); tone=math2(m,'MULTIPLY',tone,math2(m,'MULTIPLY_ADD',scrape,.16,.92)); tone=math2(m,'MULTIPLY',tone,math2(m,'SUBTRACT',1.,math2(m,'MULTIPLY',L,line))); tone=math2(m,'MULTIPLY',tone,math2(m,'SUBTRACT',1.,math2(m,'MULTIPLY',pit.outputs[0],.35)))
    mix=N(m,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY'); mix.inputs[0].default_value=1; mix.inputs[6].default_value=(*col,1); cb=N(m,'ShaderNodeCombineColor'); [l.new(tone,cb.inputs[i]) for i in range(3)]; l.new(cb.outputs[0],mix.inputs[7]); C=mix.outputs[2]
    # thin edge: v near 1 (or grazing view) turns into a spectrum
    lw=N(m,'ShaderNodeLayerWeight'); lw.inputs[0].default_value=.12; fz=math2(m,'POWER',lw.outputs['Facing'],5.) if False else math2(m,'POWER',math2(m,'SUBTRACT',lw.outputs['Facing'],0.),9.)
    if edge[0] is not None:
        e=N(m,'ShaderNodeMapRange'); l.new(math2(m,'MULTIPLY',math2(m,'SUBTRACT',1.,V),MV),e.inputs[0]); e.inputs[1].default_value=edge[1]; e.inputs[2].default_value=0.; hue=e.outputs[0]; amt=math2(m,'MULTIPLY',math2(m,'POWER',hue,.8),.85); amt=math2(m,'MAXIMUM',amt,math2(m,'MULTIPLY',fz,.5))
        hue=math2(m,'MAXIMUM',hue,math2(m,'MULTIPLY',fz,.9))
    else: hue=fz; amt=math2(m,'MULTIPLY',fz,.45)
    r=N(m,'ShaderNodeValToRGB'); E=r.color_ramp.elements; E[0].position=.0; E[0].color=(.80,.785,.745,1); E[1].position=1.; E[1].color=(.40,.10,.62,1)
    for p,c in((.22,(.95,.42,.30)),(.40,(.98,.80,.36)),(.58,(.36,.82,.50)),(.76,(.22,.58,.95))): E.new(p).color=(*c,1)
    l.new(hue,r.inputs[0]); mx=N(m,'ShaderNodeMix',data_type='RGBA'); l.new(amt,mx.inputs[0]); l.new(C,mx.inputs[6]); l.new(r.outputs[0],mx.inputs[7]); l.new(mx.outputs[2],b.inputs['Base Color'])
    l.new(r.outputs[0],b.inputs['Emission Color']); l.new(math2(m,'MULTIPLY',amt,.035 if edge[0] else .006),b.inputs['Emission Strength'])
    h=math2(m,'MULTIPLY',L,-.55); h=math2(m,'MULTIPLY_ADD',scrape,.42*scr,h); h=math2(m,'MULTIPLY_ADD',scrape2,.22*scr,h); h=math2(m,'MULTIPLY_ADD',pit.outputs[0],-.8*scr,h); h=math2(m,'MULTIPLY_ADD',stain,.8*scr,h); bp=N(m,'ShaderNodeBump'); bp.inputs['Strength'].default_value=.30; bp.inputs['Distance'].default_value=.02; l.new(h,bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal']); return m
def emit(name,col,e): m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; n.remove(n['Principled BSDF']); q=n.new('ShaderNodeEmission'); q.inputs[0].default_value=(*col,1); q.inputs[1].default_value=e; m.node_tree.links.new(q.outputs[0],n['Material Output'].inputs[0]); return m
O={}
def obj(n,nu,nv,mat): me=grid_mesh(n,nu,nv); me.materials.append(mat); o=bpy.data.objects.new(n,me); s.collection.objects.link(o); O[n]=(o,nu,nv); return o
Mm=plaster('main',(36,24),('v',.05),width=.006,per=True); Mw=plaster('wing',(32,15),('v',.16),scr=.8); Mb=plaster('body',(150,14),('v',.09)); Mc=plaster('collar',(48,14),('v',.14)); Me=plaster('eye',(72,30),width=.009,line=.5,scr=.5); Ml=plaster('lid',(24,24),scr=.5,width=.009); Mf=plaster('finger',(8,12),scr=.5,width=.008); Mh=plaster('hand',(8,12),scr=.35,line=0.)
obj('main',480,280,Mm); obj('Hp',96,200,Mh); obj('Ha',96,320,Mh); [obj(f'Hf{i}',48,110,Mh) for i in range(5)]; SP=tl.parts_spec()
for sp in SP: obj(sp[0],sp[1],sp[2],dict(eye=Me,wing=Mw,body=Mb,collar=Mc,lid=Ml,palm=Mh,finger=Mh)[sp[3]])
ring=emit('ring',(1,.95,.86),3.); ringh=emit('ringh',(1,.95,.86),3.); obj('iris',160,10,ring); obj('halo',420,10,Mf); obj('halo2',420,8,ringh)
blk=bpy.data.materials.new('pupil'); blk.use_nodes=True; b=blk.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.0,.0,.0,1); b.inputs['Roughness'].default_value=.05; b.inputs['Specular IOR Level'].default_value=.5; obj('pupil',80,60,blk)
SOL=[]
for i in range(tl.NSOL):
    if i%3==0: bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.155)
    elif i%3==1: bpy.ops.mesh.primitive_cube_add(size=.215)
    else: bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=.17,depth=.24)
    o=bpy.context.object; mm=bpy.data.materials.get('solid') or bpy.data.materials.new('solid'); mm.use_nodes=True; q=mm.node_tree.nodes['Principled BSDF']; q.inputs['Base Color'].default_value=(.78,.76,.72,1); q.inputs['Roughness'].default_value=.6; o.data.materials.append(mm); SOL.append(o)
def area(loc,size,e,to=(0,0,0),col=(1,1,1)): L=bpy.data.lights.new('a','AREA'); L.size=size; L.energy=e; L.color=col; o=bpy.data.objects.new('a',L); s.collection.objects.link(o); aim(o,loc,to); return o
def aim(o,loc,to): o.location=loc; o.rotation_euler=(mathutils.Vector(to)-mathutils.Vector(loc)).to_track_quat('-Z','Y').to_euler()
KEY=area((-9,-4,3),2.2,1500,col=(1,.985,.96)); BNC=area((6,-3,-7),7,14,col=(.80,.88,1)); FIL=area((7,-6,-4),5,0,col=(1,.93,.82))
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.0009,.00095,.0012,1)
c=bpy.data.cameras.new('c'); c.sensor_width=36; c.clip_start=.05; co=bpy.data.objects.new('c',c); s.collection.objects.link(co); s.camera=co
def put(n,P):
    o,a,b=O[n]; set_grid(o.data,P); o.hide_render=False; me=o.data; at=me.attributes.get('met') or me.attributes.new('met','FLOAT_VECTOR','POINT')
    du=np.linalg.norm(np.gradient(P,axis=0),axis=-1)*(a-1); dv=np.linalg.norm(np.gradient(P,axis=1),axis=-1)*(b-1); at.data.foreach_set('vector',np.stack([du,dv,du*0],-1).astype(np.float32).ravel())
import solid
def make_solid():
    V,Q,UV=solid.load(); Q=np.load(solid.BAKED)['tris']; me=bpy.data.meshes.new('solid'); me.from_pydata(V.tolist(),[],Q.tolist()); u=me.uv_layers.new(name='UVMap'); li=np.zeros(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',li); u.data.foreach_set('uv',UV[li].astype(np.float32).ravel()); o=bpy.data.objects.new('solid',me); s.collection.objects.link(o)
    md=o.modifiers.new('t','SOLIDIFY'); md.thickness=.0081; md.offset=-1; md.material_offset=1; md.material_offset_rim=2; md.use_even_offset=False; bv=o.modifiers.new('b','BEVEL'); bv.width=.0016
    rel=bpy.data.images.load(os.path.abspath('assets/plates/s16/release.png')); rel.colorspace_settings.name='Non-Color'; vs=[]
    for nm,src in(('front','assets/plates/s15/land.jpg'),('back','assets/plates/s15/land_back.jpg'),('rim',(.74,.66,.50,1))):
        m=bpy.data.materials.new('painted_'+nm); m.use_nodes=True; l=m.node_tree.links; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.8; b.inputs['Specular IOR Level'].default_value=.15; rl=N(m,'ShaderNodeTexImage'); rl.image=rel; rl.interpolation='Cubic'
        v=N(m,'ShaderNodeValue'); vs.append(v); k=N(m,'ShaderNodeMapRange'); l.new(math2(m,'SUBTRACT',rl.outputs[0],v.outputs[0]),k.inputs[0]); k.inputs[1].default_value=-.004; k.inputs[2].default_value=.004; k.inputs[3].default_value=0; k.inputs[4].default_value=1
        mx=N(m,'ShaderNodeMix',data_type='RGBA'); l.new(k.outputs[0],mx.inputs[0]); mx.inputs[6].default_value=(.80,.785,.745,1)
        if isinstance(src,str): pt=N(m,'ShaderNodeTexImage'); pt.image=bpy.data.images.load(os.path.abspath(src)); l.new(pt.outputs[0],mx.inputs[7])
        else: mx.inputs[7].default_value=src
        l.new(mx.outputs[2],b.inputs['Base Color']); bp=N(m,'ShaderNodeBump'); bp.inputs['Strength'].default_value=.5; bp.inputs['Distance'].default_value=.004; l.new(k.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal']); o.data.materials.append(m)
    return o,vs
SOLID=None
def setup(t):
    global SOLID
    s.render.use_border=t<5.4; s.render.use_crop_to_border=False; s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y=.385,.615,.295,.705      # the solid is small: only its part of the picture
    if t<5.4:
        for n,(o,_,_) in O.items(): o.hide_render=True
        for q in SOL: q.hide_render=True
        if SOLID is None: SOLID=make_solid()
        o,vs=SOLID; o.hide_render=False; ck=max(0.,(t-solid.T0)/(solid.T1-solid.T0))**(1/.72) if t<solid.T1 else 1.1
        for v in vs: v.outputs[0].default_value=ck if t>=solid.T0 else -.1
        z=max(solid.size(t),1e-3); o.matrix_world=mathutils.Matrix((*[(*[float(q) for q in r],0) for r in solid.turn(t)*z],(0,0,0,1))); o.hide_render=z<.01
        C,r,u,f,F=tl.cam(t); co.matrix_world=mathutils.Matrix(((r[0],u[0],-f[0],C[0]),(r[1],u[1],-f[1],C[1]),(r[2],u[2],-f[2],C[2]),(0,0,0,1))); c.lens=F*36/1920; aim(KEY,(-7.08,-8.22,7.15),(0,0,0)); z=tl.ramp(t,.1,3.2); KEY.data.energy=2150-250*z; KEY.data.color=(1,.925+.06*z,.82+.14*z); KEY.data.size=.5+1.1*z; BNC.data.energy=1.5+8.5*z; FIL.data.energy=600*(1-z); return
    for v in WIRE: v.outputs[0].default_value=0. if NW[0] or t>=tl.NOWIRE or tl.KS[0] is not None or tl.SPH[0] is not None else 1.
    if SOLID: SOLID[0].hide_render=True
    FIL.data.energy=0; KEY.data.color=(1,.985,.96)
    for n,(o,_,_) in O.items(): o.hide_render=True
    C,r,u,f,F=tl.cam(t); co.matrix_world=mathutils.Matrix(((r[0],u[0],-f[0],C[0]),(r[1],u[1],-f[1],C[1]),(r[2],u[2],-f[2],C[2]),(0,0,0,1))); c.lens=F*36/1920
    g=tl.ramp(t,16.9,19.4); lp=np.array([-9.,-2.6,2.2])*(1-g)+np.array([-14.5,-3.6,7.0])*g; R0=tl.root(t); aim(KEY,lp+R0*.8,R0*.8+[0,0,-.6*g]); KEY.data.energy=900*(1-g)+4300*g; KEY.data.size=1.9*(1-g)+2.8*g; BNC.data.energy=9*(1-g)+26*g
    if t<16.95 or tl.SPH[0] is not None and tl.SPH[0]<11.0:
        P=tl.main(t,O['main'][1],O['main'][2]); put('main',P); q=tl.project(P.reshape(-1,3),t)[0]; a0,b0=q.min(0)-14; a1,b1=q.max(0)+14; s.render.use_border=True; s.render.use_crop_to_border=False; k=lambda x:min(1.,max(0.,float(x)))
        s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y=k(.5+a0/1920),k(.5+a1/1920),k(.5-b1/1080),k(.5-b0/1080)
        if tl.KS[0] is not None or tl.SPH[0] is not None: s.render.use_border=False
    else:
        for sp in SP:
            P=tl.part(sp,t)
            if P is not None: put(sp[0],P)
    if tl.SPH[0] is not None and tl.SPH[0]<11.0: [setattr(q,'hide_render',True) for q in SOL]; return
    on=t>17.6; ringh.node_tree.nodes['Emission'].inputs[1].default_value=3.*(1-.965*tl.ramp(t,21.7,22.8)*(1-tl.ramp(t,28.2,29.0)))
    if on:
        E=tl.eye_rot(t); T=tl.ry(tl.tilt(t)*tl.D2R); e=tl.ramp(t,17.6,18.8); P=tl.tube(O['iris'][1],O['iris'][2],.535,.014,0,2*math.pi)+[0,-.858,0]; o=0
        put('iris',P@E.T@T.T+R0); O['iris'][0].hide_render=t<19.7 
        put('pupil',(tl.sphere(80,60,.51)*[1,.42,1]+[0,-.80,0])@E.T@T.T+R0); O['pupil'][0].hide_render=t<19.7
        a=tl.ramp(t,18.0,20.3); gap=.105; th=tl.ry(tl.tilt(t-.3)*tl.D2R*.6)
        if a>0:
            for n,R,rr,yy,gg in(('halo',tl.HALO_R,.022,1.7,gap),('halo2',tl.HALO_R+.30,.0095,1.75,0)): 
                L=math.pi-gg; put(n,(tl.tube(O[n][1],O[n][2],R,rr,-math.pi/2-L*a,-math.pi/2+L*a)+[0,yy,0])@th.T+R0)
        for i,q in enumerate(SOL):
            an=tl.HOME+2*math.pi*(i+1)/(tl.NSOL+1); d=abs(((an+math.pi/2+math.pi)%(2*math.pi))-math.pi)/math.pi; k=tl.ramp(t,18.2+1.9*d,18.7+1.9*d); q.hide_render=k<=0; q.scale=(k,k,k); q.location=mathutils.Vector(th@tl.halo_at(an)+R0); q.rotation_euler=(tl.tp(t)*.7+i,tl.tp(t)*.5+i*2,0)
    else:
        for q in SOL: q.hide_render=True
OUT='out/frames3d/s16/'
if mode=='time':
    for t in [float(x) for x in A[1].split(',')]: q=time.time(); setup(t); bpy.context.view_layer.update(); print('SETUP',t,round(time.time()-q,2),flush=True)
    os._exit(0)
if mode=='prof':     # how long everything but the light takes: tiny picture, CPU, one sample (never for real frames)
    s.cycles.device='CPU'; s.cycles.samples=1; s.cycles.use_denoising=False; s.render.resolution_x,s.render.resolution_y=64,36; s.render.threads_mode='FIXED'; s.render.threads=4; s.render.filepath=os.path.abspath(OUT+'prof.png')
    for a in A[2:]: k,v=a.split('='); setattr(s.cycles if hasattr(s.cycles,k) else s.render,k,eval(v))
    for t in [float(x) for x in A[1].split(',')]: q=time.time(); setup(t); q1=time.time(); bpy.ops.render.render(write_still=False); print('PROF',t,'setup',round(q1-q,2),'sync+render',round(time.time()-q1,2),flush=True)
    os._exit(0)
if mode in('hi','v2','c1') and os.environ.get('CPU'): s.cycles.device='CPU'; s.render.threads_mode='FIXED'; s.render.threads=5      # final frames on the CPU, on purpose, only through: python -m kit.gpuq cpu
if mode=='pose' and os.environ.get('CPU'): s.cycles.device='CPU'; s.cycles.samples=16; s.render.threads_mode='FIXED'; s.render.threads=6
if mode=='pose':     # pose name tilt,lean,size spin1,spin2,...   look at one form from many sides
    x,y,sz=[float(q) for q in A[2].split(',')]; os.makedirs(OUT+'at',exist_ok=True); s.render.resolution_x,s.render.resolution_y=(480,270) if os.environ.get('CPU') else (960,540); tt=dict(wave=10,cat=11.3,heli=12.25,enn=13.2,kuen=14.5,dini=15.85,boy=16.8)[A[1]]
    for z in A[3].split(','): tl.main_pose=lambda t,z=float(z):(tl.ry(y*tl.D2R)@tl.rx(x*tl.D2R)@tl.rz(z*tl.D2R),sz); setup(tt); s.render.filepath=os.path.abspath(f'{OUT}at/pose_{float(z):04.0f}.png'); bpy.ops.render.render(write_still=True)
    os._exit(0)
if mode=='cpu':     # small CPU stills; over 15 s of work they need kit.gpuq cpu: cpu t1,t2 name
    s.cycles.device='CPU'; s.cycles.samples=24; s.render.resolution_x,s.render.resolution_y=640,360; s.render.threads_mode='FIXED'; s.render.threads=6; mode='at'
if mode=='at':
    os.makedirs(OUT+'at',exist_ok=True)
    for t in [float(x) for x in A[1].split(',')]: q=time.time(); setup(t); print('SETUP',round(time.time()-q,2),flush=True); s.render.filepath=os.path.abspath(f'{OUT}at/{A[2] if len(A)>2 else ""}{t:05.2f}.png'); bpy.ops.render.render(write_still=True); print('RENDER',t,round(time.time()-q,2)); sys.stdout.flush()
    os._exit(0)
if os.environ.get('TEST'): OUT+='test/'; s.cycles.device='CPU'; s.cycles.samples=4; s.render.resolution_percentage=20; s.render.threads_mode='FIXED'; s.render.threads=4      # a quick look without the GPU
t0=time.time(); lim=(9e9 if os.environ.get('CPU') else 108.) if mode in('v2','c1') else 150. if A[1].endswith('plan_hand.txt') else float(os.environ.get('CHUNK','85'))
def knot_frames(): return [('knot',f) for f in range(math.ceil(tl.KN0*24),int(tl.KN1*24)+1)]      # the third form, numbered by the screen
JOB=[]
def clo_setup(f):
    """the rippled disc closes into the ball: same camera and light as before and after it, the thin grid fades"""
    u=f/tl.NCLO; setup(tl.clo_cam(u)); s.render.use_border=False
    for n,(o,_,_) in O.items(): o.hide_render=True
    for q in SOL: q.hide_render=True
    for v in WIRE: v.outputs[0].default_value=1-tl.ramp(u,0,.35)
    e=[n for n in Mm.node_tree.nodes if n.type=='MAP_RANGE' and n.interpolation_type=='LINEAR' and n.inputs[2].default_value==0. and n.inputs[3].default_value==0. and n.inputs[4].default_value==1.]; assert len(e)==1,len(e); e[0].inputs[1].default_value=max(1e-4,.05*(1-tl.ramp(u,.55,.85)))      # the coloured rim is gone when it meets itself
    put('main',tl.clo_mesh(O['main'][1],O['main'][2],u))
def arm_setup(phi,k,what):
    """the being's own arm: it comes from behind the ball (the ball stands in front of the shoulder), elbow in the picture, open hand"""
    s.render.use_border=False; setup(tl.LIDT)
    for n,(o,_,_) in O.items(): o.hide_render=True
    for q in SOL: q.hide_render=True
    put('eye',tl.part(next(x for x in SP if x[0]=='eye'),tl.LIDT)); O['eye'][0].is_holdout=True
    put('Ha',tl.harm(96,320,phi)); O['Ha'][0].is_holdout=what=='fing'
    for i in range(5): put(f'Hf{i}',tl.hturn(tl.hplace(tl.hfinger(48,110,i,k)),phi))
    c0=tl.hturn(tl.hplace(np.array([[[0,0,.2]]])),phi)[0,0]; aim(FIL,c0+[-1.5,-6.,1.5],c0); FIL.data.energy=120; FIL.data.size=4; BNC.data.energy=50
def hand_setup(k,what):
    s.render.use_border=False; setup(tl.LIDT)
    for n,(o,_,_) in O.items(): o.hide_render=True
    for q in SOL: q.hide_render=True
    put('Hp',tl.hplace(tl.hpalm(96,200))); O['Hp'][0].is_holdout=what=='fing'      # fingers only: what is behind the palm stays hidden
    for i in range(5): put(f'Hf{i}',tl.hplace(tl.hfinger(48,110,i,k)))
    c0=tl.hplace(np.array([[[0,0,.2]]]))[0,0]; aim(FIL,c0+[-1.5,-6.,1.5],c0); FIL.data.energy=120; FIL.data.size=4; BNC.data.energy=50      # a softer light for the hand: the closing fingers must not put the palm out
if mode=='c1':      # round 1 of repairs (24 December, 13:30): frames numbered by the old clock, T x 240, for slow passages. c1 spi|q plan.txt
    SPN=SP
    SP=[x for x in SP if x[3] not in('palm','finger')]      # the being has no hands of its own: its hand is seen once only, in the close shot
    JOB=[(q[0],int(x)) for q in [l.split() for l in open(A[2])] for x in q[1:]] if A[1]=='all' else [(A[1],int(l)) for l in open(A[2]).read().split()]
elif mode=='v2': JOB=[(A[1],f) for f in (range(math.ceil(tl.SB0*24),math.ceil(tl.SB1*24)) if A[1]=='sph' else range(0,(tl.NLID if A[1]=='lid' else 20)+1))]; JOB=JOB if len(A)<3 else [j for j in JOB if str(j[1]) in A[2].split(',')]
elif mode=='knot': JOB=knot_frames()
elif A[1].endswith('.txt'):      # a plan file: lines a:b:step, or the word knot
    for l in open(A[1]):
        l=l.split('#')[0].strip()
        if l=='knot': JOB+=knot_frames()
        elif l.startswith('nw '): a,b,st=l[3:].split(':'); JOB+=[('nw',f) for f in range(int(a),int(b),int(st))]      # frame numbers: the ball and the first wings without the grid
        elif l: a,b,st=l.split(':'); JOB+=[(mode,f) for f in range(round(float(a)*24),round(float(b)*24),int(st))]
else: JOB=[(mode,f) for f in range(round(float(A[1])*24),round(float(A[2])*24),int(A[3] if len(A)>3 else 1))]
for w,f in dict.fromkeys(JOB):
    d=OUT+w; os.makedirs(d,exist_ok=True); p=os.path.abspath(f'{d}/{f:05d}.png')
    if os.path.exists(p): continue
    if time.time()-t0>lim: print('CHUNK DONE'); sys.stdout.flush(); os._exit(int(os.environ.get('MORE','0')))
    q=time.time(); c.shift_x=c.shift_y=0; NW[0]=w in('nw','q','spi','scr')
    tl.SPH[0]=None; tl.LIDK[0]=None
    if w=='sph': tl.SPH[0]=f/24; setup(tl.W_(f/24)); z,ox,oy=tl.sz(f/24); c.lens*=z; c.shift_x=-ox/1920; c.shift_y=oy/1920
    elif w=='q': tl.SPH[0]=99. if f/240<18.45 else None; setup(f/240)      # before 18.45 the ball is a true ball already
    elif w=='clo': clo_setup(f)
    elif w=='scr':
        S_=f/24
        if S_<tl.C0-1e-6: setup(tl.W_(S_)); s.render.use_border=False
        elif S_<tl.C1-1e-6:
            clo_setup((S_-tl.C0)/(tl.C1-tl.C0)*tl.NCLO)
            for v in WIRE: v.outputs[0].default_value=0.
        else:
            T_=min(tl.W_(S_),23.62) if S_>=tl.S0 else tl.W_(S_)
            if S_>=tl.S0: T_=23.6
            tl.SPH[0]=99. if T_<18.45 else None; setup(T_)
            if T_>21.85:
                O['Ha'][0].is_holdout=False; put('Ha',tl.arm_wide(tl.harm(96,320,tl.swing(0.)),T_))
                for i in range(5): put(f'Hf{i}',tl.arm_wide(tl.hturn(tl.hplace(tl.hfinger(48,110,i,0.)),tl.swing(0.)),T_))
    elif w=='li2': tl.LIDK[0]=tl.lidk(tl.LID0+(tl.LID1-tl.LID0)*f/tl.NLID); setup(tl.LIDT)
    elif w=='swg': arm_setup(tl.swing(f/tl.NSWG),0.,'hand')
    elif w in('arm','fing3'): arm_setup(0.,f/24,'hand' if w=='arm' else 'fing')
    elif w=='spi': setup(f/240); z,ox,oy=tl.SPIZ; s.render.use_border=False; c.lens*=z; c.shift_x=-ox/1920; c.shift_y=oy/1920
    elif w=='lid': tl.LIDK[0]=tl.lidk(tl.LID0+(tl.LID1-tl.LID0)*f/tl.NLID); setup(tl.LIDT)
    elif w in('hand2','fing2'): hand_setup(f/24,w[:4])
    elif w in('hand','fing'): hand_setup(f/20,w)
    elif w=='knot': tl.KS[0]=f/24; setup(tl.kT(f/24)); z,ox,oy=tl.kz(f/24); c.lens*=z; c.shift_x=-ox/1920; c.shift_y=oy/1920
    else: tl.KS[0]=None; setup(f/24)
    s.render.filepath=p[:-4]+f'.{os.getpid()}.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(s.render.filepath,p); print('FRAME',w,f,round(time.time()-q,2)); sys.stdout.flush()
print('ALL DONE'); sys.stdout.flush(); os._exit(0)
