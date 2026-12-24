import sys; sys.path[:0]=['tools','scenes/s15']; from blend_common import *; import math,os,time,numpy as np,mathutils; from fold import *
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; gpu(s,48,1920,1080)
NI,NJ=26,22
def sheet(theta):
    P=miura(NI,NJ,1.,1.,theta=theta); U=flat_uv(NI,NJ); m=bpy.data.meshes.new('land'); f=[(i*NJ+j,(i+1)*NJ+j,(i+1)*NJ+j+1,i*NJ+j+1) for i in range(NI-1) for j in range(NJ-1)]; m.from_pydata(P.reshape(-1,3).tolist(),[],f); uv=m.uv_layers.new(); 
    for l in m.loops: uv.data[l.index].uv=U.reshape(-1,2)[l.vertex_index]
    o=bpy.data.objects.new('land',m); s.collection.objects.link(o); mod=o.modifiers.new('t','SOLIDIFY'); mod.thickness=.035; bev=o.modifiers.new('b','BEVEL'); bev.width=.012; return o
mat=bpy.data.materials.new('p'); mat.use_nodes=True; n=mat.node_tree.nodes; b=n['Principled BSDF']; b.inputs['Roughness'].default_value=.85; b.inputs['Specular IOR Level'].default_value=.15; t=n.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(os.path.abspath(sys.argv[sys.argv.index('--')+1])); mat.node_tree.links.new(t.outputs[0],b.inputs['Base Color'])
def flatmat(c,r=.9): m=bpy.data.materials.new('m'); m.use_nodes=True; q=m.node_tree.nodes['Principled BSDF']; q.inputs['Base Color'].default_value=(*c,1); q.inputs['Roughness'].default_value=r; q.inputs['Specular IOR Level'].default_value=.1; return m
i,j=np.meshgrid(np.arange(NI),np.arange(NJ),indexing='ij'); th=.10+1.05*np.clip((i/NI*1.0+j/NJ*.5-.25)*1.2,0,1); L=sheet(th); L.data.materials.append(mat); L.scale=(1.1,1.1,1.1)
bpy.ops.mesh.primitive_plane_add(size=4000,location=(0,0,-1.2)); bpy.context.object.data.materials.append(flatmat((.56,.50,.40)))
dk=flatmat((.055,.06,.07),.55)
def ship(x,y,z,k,r): m=bpy.data.meshes.new('s'); m.from_pydata([(0,0,-1.9),(.62,.36,1),(-.62,.36,1),(0,-.72,1)],[],[(0,1,3),(0,3,2),(0,2,1),(1,2,3)]); o=bpy.data.objects.new('s',m); m.materials.append(dk); s.collection.objects.link(o); o.location=(x,y,z); o.scale=(k,k,k); o.rotation_euler=(math.radians(8),0,r)
for q in [(-20,60,17,5.2,.3),(10,85,24,7.5,.9),(38,70,15,4.2,.1),(-48,110,26,7,.5),(62,130,29,8,1.2),(-2,140,20,5,.2)]: ship(*q)
sun=bpy.data.lights.new('sun','SUN'); sun.energy=4.2; sun.angle=.012; sun.color=(1,.86,.68); so=bpy.data.objects.new('sun',sun); so.rotation_euler=(math.radians(76),0,math.radians(-62)); s.collection.objects.link(so)
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; wn=w.node_tree.nodes; bg=wn['Background']; tc=wn.new('ShaderNodeTexCoord'); sp=wn.new('ShaderNodeSeparateXYZ'); r=wn.new('ShaderNodeValToRGB'); w.node_tree.links.new(tc.outputs['Generated'],sp.inputs[0]); w.node_tree.links.new(sp.outputs[2],r.inputs[0]); w.node_tree.links.new(r.outputs[0],bg.inputs[0]); e=r.color_ramp.elements; e[0].position=.0; e[0].color=(.72,.66,.54,1); e[1].position=.42; e[1].color=(.12,.19,.27,1); k=r.color_ramp.elements.new(.12); k.color=(.42,.47,.47,1); bg.inputs[1].default_value=.75
c=bpy.data.cameras.new('c'); c.lens=32; co=bpy.data.objects.new('c',c); co.location=(-6,-24,8.5); co.rotation_euler=(mathutils.Vector((2,14,3.8))-co.location).to_track_quat('-Z','Y').to_euler(); s.collection.objects.link(co); s.camera=co
s.render.filepath=os.path.abspath('out/frames/s15_look.png'); q=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',round(time.time()-q,2))
