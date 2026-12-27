import sys,os; sys.path[:0]=['tools','out/check/dim']; import bpy,math,time,numpy as np,mathutils; from blend_common import *
def start(w=1280,h=720,spp=96,bounces=4):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; gpu(s,spp,w,h,adaptive=.02); s.cycles.max_bounces=bounces+4; s.cycles.diffuse_bounces=bounces; s.cycles.transparent_max_bounces=32; s.cycles.sample_clamp_indirect=4; return s
def N(m,t,**k):
    n=m.node_tree.nodes.new(t)
    for a,b in k.items(): setattr(n,a,b)
    return n
def mat(name,rough=.7,spec=.2): m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=spec; return m,b
def img(m,path,ext='REPEAT',cs='sRGB',vec=None):
    n=N(m,'ShaderNodeTexImage'); n.image=bpy.data.images.load(os.path.abspath(path),check_existing=True); n.image.colorspace_settings.name=cs; n.extension=ext; n.interpolation='Cubic'
    if vec is not None: m.node_tree.links.new(vec,n.inputs[0])
    return n
def noise(m,scale,detail=5,rough=.6,vec=None,stretch=None):
    n=N(m,'ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=detail; n.inputs['Roughness'].default_value=rough; v=vec or N(m,'ShaderNodeTexCoord').outputs['Object']
    if stretch: mp=N(m,'ShaderNodeMapping'); m.node_tree.links.new(v,mp.inputs[0]); mp.inputs['Scale'].default_value=stretch; v=mp.outputs[0]
    m.node_tree.links.new(v,n.inputs['Vector']); return n.outputs[0]
def rng(m,x,a,b,c=0.,d=1.): r=N(m,'ShaderNodeMapRange'); m.node_tree.links.new(x,r.inputs[0]); [setattr(r.inputs[i+1],'default_value',v) for i,v in enumerate((a,b,c,d))]; return r.outputs[0]
def mix(m,f,a,b,mode='MIX'):
    n=N(m,'ShaderNodeMix',data_type='RGBA',blend_type=mode)
    for i,v in((0,f),(6,a),(7,b)):
        if isinstance(v,(int,float)): n.inputs[i].default_value=v
        elif isinstance(v,tuple): n.inputs[i].default_value=(*v,1)[:4]
        else: m.node_tree.links.new(v,n.inputs[i])
    return n.outputs[2]
def math2(m,op,a,b=None):
    n=N(m,'ShaderNodeMath',operation=op)
    for i,x in enumerate((a,b)):
        if x is None: continue
        if isinstance(x,(int,float)): n.inputs[i].default_value=x
        else: m.node_tree.links.new(x,n.inputs[i])
    return n.outputs[0]
def bump(m,b,h,strength=.3,dist=.01): n=N(m,'ShaderNodeBump'); n.inputs['Strength'].default_value=strength; n.inputs['Distance'].default_value=dist; m.node_tree.links.new(h,n.inputs['Height']); m.node_tree.links.new(n.outputs[0],b.inputs['Normal'])
def link(m,a,b): m.node_tree.links.new(a,b)
def mesh(name,V,F,U=None,mats=(),smooth=True,col=None):
    me=bpy.data.meshes.new(name); F=np.asarray(F); k=F.shape[1]; me.vertices.add(len(V)); me.vertices.foreach_set('co',np.asarray(V,np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,k,dtype=np.int32)); me.polygons.foreach_set('loop_total',np.full(len(F),k,np.int32)); me.polygons.foreach_set('use_smooth',np.full(len(F),smooth))
    if U is not None: u=me.uv_layers.new(name='UVMap'); u.data.foreach_set('uv',np.asarray(U,np.float32)[F.ravel()].ravel())
    if col is not None: a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.concatenate([col,np.ones((len(col),1))],1).astype(np.float32).ravel())
    me.update(calc_edges=True); me.validate(); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    for m in mats: me.materials.append(m)
    return o
def aim(o,loc,to): o.location=loc; o.rotation_euler=(mathutils.Vector(to)-mathutils.Vector(loc)).to_track_quat('-Z','Y').to_euler()
def area(loc,size,e,to=(0,0,0),col=(1,1,1)): L=bpy.data.lights.new('a','AREA'); L.size=size; L.energy=e; L.color=col; o=bpy.data.objects.new('a',L); bpy.context.scene.collection.objects.link(o); aim(o,loc,to); return o
def world(col,e=1.): w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(*col,1); w.node_tree.nodes['Background'].inputs[1].default_value=e
def camera(loc,to,lens=50,dof=None): c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); bpy.context.scene.collection.objects.link(o); aim(o,loc,to); bpy.context.scene.camera=o; return o
def shoot(path): s=bpy.context.scene; s.render.filepath=os.path.abspath(path); t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',path,round(time.time()-t,2)); sys.stdout.flush(); os._exit(0)
