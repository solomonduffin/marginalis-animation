"""s16 version 4, the void in Blender: the way into the hole (dive) and the knot of 246 lines (knot). Numbers from void.py.
python tools/blend.py "s16 void" scenes/s16/render_void.py at A 2.0,2.8 | run A a b [step]      (seconds of the scene; run: frame numbers) -> out/frames3d/s16/v6at/ or v6/NNNNN.png"""
import sys,os; a0=sys.argv[sys.argv.index('--')+1:]; sys.argv=sys.argv[:sys.argv.index('--')+1]+['run','0','0']; sys.path[:0]=['tools','scenes/s16']; sys.path.append('kit')
src=open('scenes/s16/render_rings.py',encoding='utf-8').read(); exec(compile(src[:src.index('def frame(t):')],'render_rings','exec'))
import void as V; V.use(a0[1])
s.render.use_border=False
for n,(o,_,_) in O.items(): o.hide_render=True
for q in SOL: q.hide_render=True
for v in WIRE: v.outputs[0].default_value=0.
FIL.data.energy=0; BNC.data.energy=30
ae=me.attributes.new('lit','FLOAT','POINT'); el=N(mr,'ShaderNodeAttribute',attribute_name='lit').outputs['Fac']; l=mr.node_tree.links; b=mr.node_tree.nodes['Principled BSDF']; l.new(math2(mr,'MULTIPLY_ADD',el,1.1,.012),b.inputs['Emission Strength'])      # a thread that has become a line of light
# the skin between the lines: plaster that runs out (fill), under it a dark body; where the lines are loose it is gone
SUB=2; sk=grid_mesh('skin',V.NS+1,246*SUB+1); SK=bpy.data.objects.new('skin',sk); s.collection.objects.link(SK); Mk=plaster('skin',(36,24),scr=.7,line=0.); sk.materials.append(Mk); ag=sk.attributes.new('gone','FLOAT','POINT')
l=Mk.node_tree.links; pb=Mk.node_tree.nodes['Principled BSDF']; mo=Mk.node_tree.nodes['Material Output']; uvn=N(Mk,'ShaderNodeUVMap').outputs[0]; sx=N(Mk,'ShaderNodeSeparateXYZ'); l.new(uvn,sx.inputs[0]); pp=math2(Mk,'MULTIPLY',math2(Mk,'PINGPONG',math2(Mk,'MULTIPLY',sx.outputs[1],246.),.5),2.); fv=N(Mk,'ShaderNodeValue'); vis=math2(Mk,'LESS_THAN',math2(Mk,'SUBTRACT',1.,pp),fv.outputs[0]); dk=N(Mk,'ShaderNodeBsdfDiffuse'); dk.inputs[0].default_value=(.010,.010,.012,1); m1=N(Mk,'ShaderNodeMixShader'); l.new(vis,m1.inputs[0]); l.new(dk.outputs[0],m1.inputs[1]); l.new(pb.outputs[0],m1.inputs[2])
gn=N(Mk,'ShaderNodeAttribute',attribute_name='gone').outputs['Fac']; tr=N(Mk,'ShaderNodeBsdfTransparent'); m2=N(Mk,'ShaderNodeMixShader'); l.new(math2(Mk,'GREATER_THAN',gn,.5),m2.inputs[0]); l.new(m1.outputs[0],m2.inputs[1]); l.new(tr.outputs[0],m2.inputs[2]); l.new(m2.outputs[0],mo.inputs[0])
SUN=bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN')); s.collection.objects.link(SUN); SUN.data.angle=.12; SUN.rotation_euler=mathutils.Vector((.72,.45,-.53)).to_track_quat('-Z','Y').to_euler()
def camera(K): C,r,u,f,F=K; co.matrix_world=mathutils.Matrix(((r[0],u[0],-f[0],C[0]),(r[1],u[1],-f[1],C[1]),(r[2],u[2],-f[2],C[2]),(0,0,0,1))); c.lens=F*36/1920
def frame(t):
    k0,k1,k2,k3=V.Z['kn']; at_=at
    if t<8:
        P,w,v,K,g=V.dive(t); SK.hide_render=True; camera(K); lit=np.repeat(v[:,None],V.NS,1); fa=np.clip(((P-K[0])@K[3])/9.-(1-g)*1.4+.1,0,1); gr=.96*np.clip((fa-.22)/.55,0,1)**.8*(1-lit); aim(KEY,(-9,-4,3),(0,0,0)); KEY.data.energy=4300*1.9*(1-.55*g); BNC.data.energy=46; RIM.data.energy=500; SUN.data.energy=0; RO.hide_render=False
    else:
        B,w,fil,m,K=V.knot(t); camera(K); P=B; w=np.repeat(w[:,None],V.NS,1); q=V.ramp(t,k2,k3); d=(P-K[0])@K[3]; o0=float(-K[0]@K[3]); fa=np.clip((d-o0)/9.+.5,0,1); gr=q*.96*np.clip((fa-.22)/.55,0,1)**.8; w=w*(1+q*(1.25*(1-fa)**2.2-.62*fa)); lit=np.zeros_like(w); SUN.data.energy=4.*(1-q); aim(KEY,(-9,-4,3),(0,0,0)); KEY.data.energy=4300*1.9*q; BNC.data.energy=46*q; RIM.data.energy=500*q
        SK.hide_render=m.min()>.02
        if not SK.hide_render: set_grid(sk,V.skin(t,V.NS+1,SUB)); fv.outputs[0].default_value=fil*1.01; ag.data.foreach_set('value',np.tile(np.repeat(np.append(m,m[-1:]*0+m[-1]) ,SUB)[:246*SUB+1]>.02,V.NS+1).astype(np.float32)); sk.update()
        RO.hide_render=False
    me.vertices.foreach_set('co',R.tubes(P,w).astype(np.float32).ravel()); at_.data.foreach_set('value',np.repeat(gr.ravel(),R.NC).astype(np.float32)); ae.data.foreach_set('value',np.repeat(lit.ravel(),R.NC).astype(np.float32)); me.update(); bpy.context.view_layer.update()
OUT='out/frames3d/s16/'
def shot(p,t):
    q=time.time(); frame(t); q1=time.time(); s.render.filepath=os.path.abspath(p[:-4]+f'.{os.getpid()}.tmp.png'); bpy.ops.render.render(write_still=True); os.replace(s.render.filepath,p); print('FRAME',p,'setup',round(q1-q,2),'render',round(time.time()-q1,2),flush=True)
t0=time.time()
if a0[0]=='at':
    os.makedirs(OUT+'v6at',exist_ok=True)
    for x in a0[2].split(','): shot(f'{OUT}v6at/{float(x):05.2f}.png',float(x))
    os._exit(0)
os.makedirs(OUT+'v6',exist_ok=True)
for f in range(int(a0[2]),int(a0[3]),int(a0[4]) if len(a0)>4 else 1):
    p=f'{OUT}v6/{f:05d}.png'
    if os.path.exists(p): continue
    if time.time()-t0>90: print('CHUNK DONE',flush=True); os._exit(3)
    shot(p,f/24)
print('ALL DONE',flush=True); os._exit(0)
