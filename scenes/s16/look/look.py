import sys; sys.path[:0]=['tools','scenes/s16']; from blend_common import *; import math,os,time; from geometer import *
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; gpu(s,64,1920,1080)
G=Geometer(s); area(s,(-11,-10,10),2.6,3600); area(s,(12,-4,-3),6,200,col=(.55,.7,1)); area(s,(3,9,6),5,900,col=(1,.86,.7))
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.0015,.0016,.0022,1)
c=bpy.data.cameras.new('c'); c.lens=50; co=bpy.data.objects.new('c',c); co.location=(0,-21,-1.6); co.rotation_euler=(math.radians(93),0,0); s.collection.objects.link(co); s.camera=co
for i,(t,k) in enumerate([(1.,dict()),(3.,dict(reach=1.,look=(.25,-.6),tilt=9))]): G.pose(t,**k); s.render.filepath=os.path.abspath(f'out/frames/s16_geo{i}.png'); q=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',round(time.time()-q,2))
