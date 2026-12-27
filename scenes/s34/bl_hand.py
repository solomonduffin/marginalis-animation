"""Blender: the hand in white clay and the sheet in white paper, frame by frame.  blend.py "s34" scenes/s34/bl_hand.py OUT first last [step]   (frames 24 a second of the scene)
For every frame n: hNNNNN.png the hand (light only, with alpha, the page cuts it), pNNNNN.png the sheet (light and shadow of the hand), qNNNNN.png where every spot of the hand lies in its rest pose (16 bit: x, y, z). Colour and engraving come later, bake_hand.py."""
import sys,os; sys.path[:0]=['scenes/s34','out/check/dim','tools','kit']
from common3d import *; from quality import cap
import clock as K, handmesh as HM
a=sys.argv[sys.argv.index('--')+1:]; OUT=a[0]; F0,F1=int(a[1]),int(a[2]); ST=int(a[3]) if len(a)>3 else 1; W_,H_,SPP=cap(1920,1080,96); s=start(W_,H_,SPP,3); os.makedirs(OUT,exist_ok=True); s.render.film_transparent=True; s.cycles.transparent_max_bounces=24
H=HM.Hand(); LO=np.array([-1.7,-1.1,-3.]); HI=np.array([1.4,.8,2.7])
def clipnode(m,surf):
    """nothing above the height clip"""
    g=N(m,'ShaderNodeNewGeometry'); sp=N(m,'ShaderNodeSeparateXYZ'); link(m,g.outputs['Position'],sp.inputs[0]); c=N(m,'ShaderNodeValue'); c.name='CLIP'; k=math2(m,'GREATER_THAN',sp.outputs[2],c.outputs[0]); mx=N(m,'ShaderNodeMixShader'); link(m,k,mx.inputs[0]); link(m,surf,mx.inputs[1]); link(m,N(m,'ShaderNodeBsdfTransparent').outputs[0],mx.inputs[2]); link(m,mx.outputs[0],m.node_tree.nodes['Material Output'].inputs[0])
clay,b=mat('clay',.62,.18); b.inputs['Base Color'].default_value=(.8,.8,.8,1); bump(clay,b,noise(clay,46,4,.6),.10,.008); clipnode(clay,b.outputs[0])
pos=bpy.data.materials.new('pos'); pos.use_nodes=True; e=N(pos,'ShaderNodeEmission'); at=N(pos,'ShaderNodeAttribute'); at.attribute_name='rest'; link(pos,at.outputs['Color'],e.inputs[0]); clipnode(pos,e.outputs[0])
paper,b=mat('paper',.9,.05); b.inputs['Base Color'].default_value=(.8,.8,.8,1)
hold=bpy.data.materials.new('hold'); hold.use_nodes=True; link(hold,N(hold,'ShaderNodeHoldout').outputs[0],hold.node_tree.nodes['Material Output'].inputs[0])
hd=mesh('hand',H.V,H.T,None,[clay]); r=hd.data.attributes.new('rest','FLOAT_COLOR','POINT'); r.data.foreach_set('color',np.concatenate([(H.V-LO)/(HI-LO),np.ones((len(H.V),1))],1).astype(np.float32).ravel())
hh=mesh('handhold',H.V,H.T,None,[hold]); clipnode(hold,hold.node_tree.nodes['Holdout'].outputs[0]); hh.visible_shadow=False; hh.visible_diffuse=False
X,Y=np.meshgrid(np.linspace(-2.667,2.667,440),np.linspace(-1.5,1.5,250),indexing='ij'); ii=np.arange(X.size).reshape(X.shape); F2=np.stack([ii[:-1,:-1].ravel(),ii[1:,:-1].ravel(),ii[1:,1:].ravel(),ii[:-1,1:].ravel()],1)
pg=mesh('page',np.stack([X.ravel(),Y.ravel(),0*X.ravel()],1),F2,None,[paper]); ph=mesh('pagehold',np.stack([X.ravel(),Y.ravel(),0*X.ravel()],1),F2,None,[hold2:=hold.copy()])
ex=mesh('dark',np.array([[-9,-9,-.10],[9,-9,-.10],[9,-1.42,-.10],[-9,-1.42,-.10]],float),np.array([[0,1,2,3]]),None,[paper]); ex.visible_camera=False; ex.visible_diffuse=False; ex.visible_glossy=False       # the great light from above never reaches the wrist: no pale band across it
hold2.node_tree.nodes['CLIP'].outputs[0].default_value=99
world((.20,.25,.42),.34); L=[area((-4.6,-3.9,4.0),.45,560,(0,0,.3),(1,.93,.80)),area((4.6,-1.2,.9),2.2,55,(.3,0,-.2),(.42,.56,1)),area((4.2,-1.0,-2.6),2.2,70,(.3,0,-1.2),(.45,.58,1)),area((-4.6,-2.6,-1.4),.8,230,(0,-.2,-1.4),(1,.82,.62))]
cd=bpy.data.cameras.new('c'); cd.sensor_width=36; cd.lens=44; cam=bpy.data.objects.new('c',cd); s.collection.objects.link(cam); s.camera=cam
def put(o,V): o.data.vertices.foreach_set('co',np.asarray(V,np.float32).ravel()); o.data.update()
def shot(path,raw=False,spp=SPP,dn=True):
    s.view_settings.view_transform='Raw' if raw else 'Standard'; s.render.image_settings.color_mode='RGBA'; s.render.image_settings.color_depth='16'; s.cycles.samples=spp; s.cycles.use_denoising=dn; s.cycles.use_adaptive_sampling=not raw; s.render.filepath=os.path.abspath(path[:-4]+'.tmp.png'); os.environ.get('DRY') or bpy.ops.render.render(write_still=True); os.environ.get('DRY') or os.replace(path[:-4]+'.tmp.png',path)
if os.environ.get('DRY'): F1=F0+1
t0=time.time()
for f in range(F0,F1,ST):
    fs=[f'{OUT}/{k}{f:05d}.png' for k in 'hpq']
    if all(os.path.exists(x) for x in fs): continue
    if time.time()-t0>110: print('CHUNK DONE'); sys.stdout.flush(); os._exit(3)
    t=f/24; t1=time.time(); P=H.world(t); put(hd,P); put(hh,P); Q=np.stack(K.place(X,Y,t,H.rings(t)),-1).reshape(-1,3); put(pg,Q); put(ph,Q); c=K.clip(t) if K.clip(t)>.004 else .004
    for m in(clay,pos,hold): m.node_tree.nodes['CLIP'].outputs[0].default_value=c
    e_,r_,u_,f_=K.cam(t); cam.matrix_world=mathutils.Matrix([[r_[i],u_[i],-f_[i],e_[i]] for i in range(3)]+[[0,0,0,1]])
    hd.hide_render=False; pg.hide_render=False; pg.visible_camera=False; ph.hide_render=False; hh.hide_render=True; ph.visible_shadow=False; ph.visible_diffuse=False; hd.visible_camera=True; hd.data.materials[0]=clay; shot(fs[0])
    hd.data.materials[0]=pos; shot(fs[2],True,16,False); hd.data.materials[0]=clay
    pg.visible_camera=True; ph.hide_render=True; hd.visible_camera=False; hh.hide_render=False; shot(fs[1]); print('FRAME',f,round(time.time()-t1,2)); sys.stdout.flush()
print('ALL DONE'); sys.stdout.flush(); os._exit(0)
