"""s15, version 3, in Blender: the land, the pop-ups and the light of world.py on a bare ruled page; no moon, no stones, no rocks. Draft or full by kit/quality.py.
   python tools/blend.py "s15 v3" scenes/s15/world3.py OUTDIR all | 2400,2406,2430-2440,... [size factor] [samples]"""
import sys; sys.path[:0]=['tools','scenes/s15']; sys.path.append('kit')
from quality import cap
src=open('scenes/s15/world.py',encoding='utf-8').read().split('FT_OVER=[None]')[0]
PAGE='''
def painted(m):
    """bare vellum, ruled by a scribe: brown lines across, two pairs of margin lines"""
    c=vellum(m,1/9.,tint=lin((1.,.968,.905)),k=.34); g=m.N('ShaderNodeNewGeometry').outputs['Position']; sp=m.N('ShaderNodeSeparateXYZ'); m.L(g,sp.inputs[0]); cd=m.N('ShaderNodeCameraData'); nr=m.math('EXPONENT',m.math('MULTIPLY',cd.outputs['View Distance'],-1./95))
    def ln(a,pos,per,w): x=m.math('ABSOLUTE',m.math('SUBTRACT',m.math('PINGPONG',m.math('ADD',a,1000*per-pos),per/2),0.)); return m.math('SUBTRACT',1.,m.math('DIVIDE',x,w),True)
    f=m.math('MULTIPLY',ln(sp.outputs[1],-22.4,1.25,.034),.80)
    for p_ in (-13.5,-13.0,13.9,14.4): f=m.math('MAXIMUM',f,m.math('MULTIPLY',ln(sp.outputs[0],p_,400.,.034),.85))
    return m.mix(m.math('MULTIPLY',f,nr),c,lin((.40,.21,.15)))
'''
src=src.replace("def painted(m):","def painted_old(m):").replace("mP=Mat('plain',.92,.06)",PAGE+"mP=Mat('plain',.92,.06)").replace("m.mix(.34,t.outputs[0],lin((.60,.56,.48)))","m.mix(.06,t.outputs[0],lin((.60,.56,.48)))")
src=src.replace("mB.haze(900)","_bt=mB.tex('assets/plates/s15/land2.jpg',mB.N('ShaderNodeUVMap').outputs[0],ext='EXTEND'); mB.color(mB.mix(.30,vellum(mB,1.0,world=False,tint=lin((.88,.80,.66)),k=.8),_bt.outputs[0])); mB.haze(900)",1)      # the painting shows through the skin, as it does in real books: one sees what has been turned over
exec(src)
import geo3
mb=bpy.data.meshes.new('landb'); mb.from_pydata(geo3.BP.reshape(-1,3).tolist(),[],geo3.BT.tolist()); ub=mb.uv_layers.new(name='UVMap'); vb=np.zeros(len(mb.loops),'i4'); mb.loops.foreach_get('vertex_index',vb); ub.data.foreach_set('uv',geo3.BUV.reshape(-1,2)[vb].ravel().astype('f4'))
for m in(mL,mB,mR): mb.materials.append(m.m)
landb=bpy.data.objects.new('landb',mb); col.objects.link(landb); sb=landb.modifiers.new('t','SOLIDIFY'); sb.thickness=.02; sb.offset=-1; sb.material_offset=1; sb.material_offset_rim=2
moon.hide_render=True; strip.hide_render=True
for o in SH+HOR: o.hide_render=True
NOW=[0]
def update3(n):
    q=geo3.state(n); t=q['t']; CF=q['cam']; V=q['V']; B=q['kind']=='B'; me.vertices.foreach_set('co',V.reshape(-1).astype('f4')); me.update(); land.matrix_world=Matrix(q['M'].tolist()); d=dusk(t); k=q['k']
    for i,(p,cc) in enumerate(SKY): a=np.array(lin(cc)); b=np.array(lin(NIGHT[i])); el[i].color=(*(a**(1-d)*b**d),1)
    hz=np.array(lin((.80,.77,.69)))**(1-d)*np.array(lin(NIGHT[0]))**d; bs=1.-.2*d; hz=hz*(1-d+d*bs)
    for h,cool in HAZE: h.inputs[0].default_value=(*hz,1)
    bg.inputs[1].default_value=1.75 if B else 1.-.2*d; _mx.inputs[0].default_value=(1.-float(ss(d,.15,.8))); sun.energy=3.9 if B else 4.7-.2*d
    DV=dict(night=float(ss(t,15.8,18.9)),line=-1e5,wear=float(.34*ss(t,7.6,11.5)),ring=ringN(k) if q['kind']=='N' else 1e5,ringo=(ringN(k) if q['kind']=='N' else 1e5)*1.012+.045)
    for a,ns in DYN.items():
        for x in ns: x.outputs[0].default_value=DV.get(a,0.)
    p,tg,ln=CF; CO.location=p; CO.rotation_euler=(Vector(tg)-Vector(p)).to_track_quat('-Z','Y').to_euler(); C.lens=ln
    land.hide_render=B or k==KE; landb.hide_render=not B; so.thickness=.003 if KE<=k<=KR1 else .05 if t>9.3 else .003+.047*float(ss(t,7.,8.))
    if B: mb.vertices.foreach_set('co',geo3.sheetB(k).reshape(-1).astype('f4')); mb.update()
    props(t,q['tp'],V,CF[0])
    for w_ in WK:
        if w_['name']=='marotte' or q['kind'] in 'NBF': w_['o'].hide_render=True
    if B:
        for w_ in POP: w_['o'].hide_render=True
a=sys.argv[sys.argv.index('--')+1:]
if a[0].endswith('/t1'): a=['out/frames3d/s15_v3','all']      # the first test took the place of the real run in the line
out=a[0]; L=geo3.need() if a[1]=='all' else []
for x in a[1].split(',') if a[1]!='all' else []: u=x.split('-'); L+=list(range(int(u[0]),int(u[-1])+1))
kf=float(a[2]) if len(a)>2 else 1.; W_,H_,SMP=cap(1920,1080,48); W_,H_=int(W_*kf),int(H_*kf); SMP=int(a[3]) if len(a)>3 else min(SMP,24)
s.render.image_settings.compression=2; gpu(s,SMP,W_,H_,adaptive=.03); s.cycles.max_bounces=5; s.cycles.diffuse_bounces=3; s.cycles.glossy_bounces=2; s.cycles.transparent_max_bounces=24; s.cycles.sample_clamp_indirect=4; s.view_settings.view_transform='Standard'; os.makedirs(AP(out),exist_ok=True); t0=time.time()
for n in L:
    p=AP(f'{out}/{n:05d}.png')
    if os.path.exists(p): continue
    if time.time()-t0>110: print('CHUNK DONE',n,flush=True); os._exit(3)
    q=time.time(); update3(n); s.render.filepath=p[:-4]+'.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(p[:-4]+'.tmp.png',p); print('FRAME',n,round(time.time()-q,2),flush=True)
print('ALL DONE',flush=True); os._exit(0)
