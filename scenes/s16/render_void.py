"""s16 version 4, the void in Blender: the way into the hole and the net of 246 lines. All numbers from void.py.
python tools/blend.py "s16 void" scenes/s16/render_void.py at 2.0,2.8 | run a b [step]      (at: scene seconds -> out/frames3d/s16/v6at/ ; run: scene second x 24 -> out/frames3d/s16/v6/NNNNN.png, pictures that exist are kept)"""
import sys,os; a0=sys.argv[sys.argv.index('--')+1:]; sys.argv=sys.argv[:sys.argv.index('--')+1]+['run','0','0']; sys.path[:0]=['tools','scenes/s16']; sys.path.append('kit')
import rings as R; NS_=R.NS; R.NS=576      # threads with four times the points: only the mesh (faces) is made with it
src=open('scenes/s16/render_rings.py',encoding='utf-8').read(); exec(compile(src[:src.index('def frame(t):')],'render_rings','exec')); R.NS=NS_
src=open('scenes/s16/render_rings.py',encoding='utf-8').read(); BEING=src[src.index('def frame(t):'):src.index('    P,rr,g=R.rings(t)')].replace('def frame(t):','def being(t):').replace('T=R.clock(t);','T=V.wings(t);'); assert 'V.wings' in BEING; exec(compile(BEING,'being','exec'))      # the plaster of the being at the inner second t, with the wing clock of void.py
import void as V
s.render.use_border=False; s.cycles.transparent_max_bounces=24
for n,(o,_,_) in O.items(): o.hide_render=True
for q in SOL: q.hide_render=True
for v in WIRE: v.outputs[0].default_value=0.
FIL.data.energy=0
ae=me.attributes.new('lit','FLOAT','POINT'); el=N(mr,'ShaderNodeAttribute',attribute_name='lit').outputs['Fac']; l=mr.node_tree.links; b=mr.node_tree.nodes['Principled BSDF']; l.new(math2(mr,'MULTIPLY_ADD',el,1.1,.012),b.inputs['Emission Strength'])      # a thread that has become a line of light
# the skin between the lines: plaster that runs out (fill), under it a dark body; `gone`: not there
NV=246*V.SUB+1; sk=grid_mesh('skin',V.NU+1,NV); SK=bpy.data.objects.new('skin',sk); s.collection.objects.link(SK); Mk=plaster('skin',(36,24),scr=.7,line=0.); sk.materials.append(Mk); ag=sk.attributes.new('gone','FLOAT','POINT')
l=Mk.node_tree.links; pb=Mk.node_tree.nodes['Principled BSDF']; mo=Mk.node_tree.nodes['Material Output']; uvn=N(Mk,'ShaderNodeUVMap').outputs[0]; sx=N(Mk,'ShaderNodeSeparateXYZ'); l.new(uvn,sx.inputs[0]); pp=math2(Mk,'MULTIPLY',math2(Mk,'PINGPONG',math2(Mk,'MULTIPLY',sx.outputs[1],246.),.5),2.); fv=N(Mk,'ShaderNodeValue'); f3=N(Mk,'ShaderNodeValue'); th=math2(Mk,'LESS_THAN',math2(Mk,'MODULO',math2(Mk,'FLOOR',math2(Mk,'ADD',math2(Mk,'MULTIPLY',sx.outputs[1],246.),.5)),3.),.5); vis=math2(Mk,'LESS_THAN',math2(Mk,'SUBTRACT',1.,pp),math2(Mk,'MINIMUM',fv.outputs[0],math2(Mk,'ADD',f3.outputs[0],math2(Mk,'MULTIPLY',math2(Mk,'SUBTRACT',1.,th),2.)))); dk=N(Mk,'ShaderNodeBsdfDiffuse'); dk.inputs[0].default_value=(.006,.006,.007,1); gl=N(Mk,'ShaderNodeValue'); tg=N(Mk,'ShaderNodeBsdfTransparent'); mg=N(Mk,'ShaderNodeMixShader'); l.new(gl.outputs[0],mg.inputs[0]); l.new(dk.outputs[0],mg.inputs[1]); l.new(tg.outputs[0],mg.inputs[2]); m1=N(Mk,'ShaderNodeMixShader'); l.new(vis,m1.inputs[0]); l.new(mg.outputs[0],m1.inputs[1]); l.new(pb.outputs[0],m1.inputs[2])
gn=N(Mk,'ShaderNodeAttribute',attribute_name='gone').outputs['Fac']; tr=N(Mk,'ShaderNodeBsdfTransparent'); m2=N(Mk,'ShaderNodeMixShader'); se=N(Mk,'ShaderNodeValue'); l.new(math2(Mk,'MAXIMUM',math2(Mk,'GREATER_THAN',gn,.5),se.outputs[0]),m2.inputs[0]); l.new(m1.outputs[0],m2.inputs[1]); l.new(tr.outputs[0],m2.inputs[2]); l.new(m2.outputs[0],mo.inputs[0])
def sun(n,to,an,col): o=bpy.data.objects.new(n,bpy.data.lights.new(n,'SUN')); s.collection.objects.link(o); o.data.angle=an; o.data.color=col; o.rotation_euler=mathutils.Vector(to).to_track_quat('-Z','Y').to_euler(); return o
SUN=sun('sun',(.72,.45,-.53),.12,(1,.985,.96)); FI2=sun('fill',(-.45,.85,.25),.6,(.95,.97,1.))
def camera(K): C,r,u,f,F=K; co.matrix_world=mathutils.Matrix(((r[0],u[0],-f[0],C[0]),(r[1],u[1],-f[1],C[1]),(r[2],u[2],-f[2],C[2]),(0,0,0,1))); c.lens=F*36/1920
def frame(t):
    at_=at; r0=tl.root(18.9); aim(KEY,np.array([-14.5,-3.6,7.])+r0*.8,r0*.8+[0,0,-.6]); KEY.data.size=2.8; gz=1-V.ramp(t,6.3,7.1); SUN.rotation_euler=mathutils.Vector((.72+.10*gz,.45-.20*gz,-.53)).to_track_quat('-Z','Y').to_euler()
    if t<V.DV+.3:
        P,w,v,K,g,fa=V.dive(t); SK.hide_render=True; camera(K); lit=np.repeat(v[:,None],V.NT,1); w=w*(1+(1-g)*(1.25*(1-fa)**2.2-.62*fa)); gr=.96*np.clip((fa-.22)/.55,0,1)**.8*(1-g)*(1-lit); KEY.data.energy=4300*1.9*(1-.45*g); BNC.data.energy=46; RIM.data.energy=500; SUN.data.energy=FI2.data.energy=0; RO.hide_render=False
    else:
        ti=V.inner(t); late=t>V.FOLD[1]-.3
        if late: being(ti)
        X,gone,P,w,fil,m,K=V.form(t); camera(K); q=V.ramp(t,V.FOLD[0]-.1,V.FOLD[1]-.3); gr=lit=np.zeros_like(w); SUN.data.energy=5.0*(1-q); FI2.data.energy=(.10+.85*V.ramp(t,9.6,10.1)*(1-V.ramp(t,10.75,11.1)))*(1-q); 
        if not late: KEY.data.energy=4300*1.4*q; BNC.data.energy=26*q; RIM.data.energy=0
        SK.hide_render=late or bool(gone.min()>.5) or V.see(t)>.999; se.outputs[0].default_value=V.see(t); gl.outputs[0].default_value=V.glass(t)
        if not SK.hide_render: set_grid(sk,X); fv.outputs[0].default_value=fil[0]*1.01; f3.outputs[0].default_value=fil[1]*1.01; ag.data.foreach_set('value',gone.astype(np.float32).ravel()); sk.update()
        RO.hide_render=False
    me.vertices.foreach_set('co',R.tubes(P,w).astype(np.float32).ravel()); at_.data.foreach_set('value',np.repeat(gr.ravel(),R.NC).astype(np.float32)); ae.data.foreach_set('value',np.repeat(lit.ravel(),R.NC).astype(np.float32)); me.update(); bpy.context.view_layer.update()
OUT='out/frames3d/s16/'
def shot(p,t):
    q=time.time(); frame(t); q1=time.time(); s.render.filepath=os.path.abspath(p[:-4]+f'.{os.getpid()}.tmp.png'); bpy.ops.render.render(write_still=True); os.replace(s.render.filepath,p); print('FRAME',p,'setup',round(q1-q,2),'render',round(time.time()-q1,2),flush=True)
t0=time.time()
if a0[0]=='at':
    os.makedirs(OUT+'v6at',exist_ok=True); frame(float(a0[1].split(',')[0]))
    for x in a0[1].split(','): shot(f'{OUT}v6at/{float(x):05.2f}.png',float(x))
    os._exit(0)
os.makedirs(OUT+'v6',exist_ok=True)
for f in range(int(a0[1]),int(a0[2]),int(a0[3]) if len(a0)>3 else 1):
    p=f'{OUT}v6/{f:05d}.png'
    if os.path.exists(p): continue
    if time.time()-t0>90: print('CHUNK DONE',flush=True); os._exit(3)
    shot(p,f/24)
print('ALL DONE',flush=True); os._exit(0)
