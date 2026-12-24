import sys; sys.path[:0]=['tools']; import bpy,math,numpy as np; from blend_common import *; from mathforms import *
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; gpu(s,48,1600,1000)
def plaster(lines=(48,24),line=.55):
    m=bpy.data.materials.new('plaster'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']; b.inputs['Roughness'].default_value=.62; b.inputs['Specular IOR Level'].default_value=.35
    uv=n.new('ShaderNodeUVMap'); sep=n.new('ShaderNodeSeparateXYZ'); l.new(uv.outputs[0],sep.inputs[0]); outs=[]
    for i,k in enumerate(lines):
        a=n.new('ShaderNodeMath'); a.operation='MULTIPLY'; a.inputs[1].default_value=k; l.new(sep.outputs[i],a.inputs[0]); f=n.new('ShaderNodeMath'); f.operation='PINGPONG'; f.inputs[1].default_value=.5; l.new(a.outputs[0],f.inputs[0]); c=n.new('ShaderNodeMapRange'); c.inputs[1].default_value=.0; c.inputs[2].default_value=.035; c.inputs[3].default_value=1; c.inputs[4].default_value=0; l.new(f.outputs[0],c.inputs[0]); outs.append(c.outputs[0])
    mx=n.new('ShaderNodeMath'); mx.operation='MAXIMUM'; l.new(outs[0],mx.inputs[0]); l.new(outs[1],mx.inputs[1]); mix=n.new('ShaderNodeMix'); mix.data_type='RGBA'; mix.inputs[6].default_value=(.80,.78,.73,1); mix.inputs[7].default_value=(.80*(1-line),.78*(1-line),.73*(1-line),1); l.new(mx.outputs[0],mix.inputs[0]); l.new(mix.outputs[2],b.inputs['Base Color']); bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.25; bp.invert=True; l.new(mx.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal']); return m
M=plaster(); N=['kuen','dini','pseudosphere','breather','helix','enneper','catenoid','boy','torus','wave']
for i,k in enumerate(N):
    me=grid_mesh(k,420,300); set_grid(me,form(k,420,300)); o=bpy.data.objects.new(k,me); s.collection.objects.link(o); o.location=((i%5-2)*2.15,0,1.1-(i//5)*2.25); o.rotation_euler=(math.radians(18 if k not in('wave','torus','enneper') else 55),0,math.radians(35)); me.materials.append(M)
def area(loc,size,e,to=(0,0,0)):
    L=bpy.data.lights.new('a','AREA'); L.size=size; L.energy=e; o=bpy.data.objects.new('a',L); o.location=loc; s.collection.objects.link(o); import mathutils; o.rotation_euler=(mathutils.Vector(to)-o.location).to_track_quat('-Z','Y').to_euler()
area((-9,-7,7),3.,2600); area((10,-3,-2),5,120)
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.004,.004,.005,1)
c=bpy.data.cameras.new('c'); c.lens=70; co=bpy.data.objects.new('c',c); co.location=(0,-22,0); co.rotation_euler=(math.pi/2,0,0); s.collection.objects.link(co); s.camera=co
s.render.filepath=os.path.abspath('out/frames/s16_forms.png'); t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',time.time()-t)
