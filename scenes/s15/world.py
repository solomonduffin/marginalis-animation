"""s15 in Blender. python tools/blend.py "s15 ..." scenes/s15/world.py MODE args
   still OUTDIR W H SAMPLES t0,t1,..      |      frames OUTDIR W H SAMPLES f0 f1 [step] [chunk_s]"""
import sys; sys.path[:0]=['tools','scenes/s15']
from blend_common import *
import math,os,time,json,numpy as np
from mathutils import Matrix,Vector
from geo import *
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; col=s.collection
def dusk(t): return float(ss(t,15.2,18.9))
# ---------------------------------------------------------------- materials
IM={}
def img(p,cs='sRGB'):
    if p not in IM: IM[p]=bpy.data.images.load(AP(p)); IM[p].colorspace_settings.name=cs
    return IM[p]
HAZE=[]; DYN={}
class Mat:
    def __init__(m,name,rough=.85,spec=.12):
        m.m=bpy.data.materials.new(name); m.m.use_nodes=True; m.t=m.m.node_tree; m.n=m.t.nodes; m.b=m.n['Principled BSDF']; m.b.inputs['Roughness'].default_value=rough; m.b.inputs['Specular IOR Level'].default_value=spec; m.out=m.n['Material Output']
    def N(m,ty,**k):
        n=m.n.new(ty)
        for a,b in k.items(): setattr(n,a,b)
        return n
    def L(m,a,b): m.t.links.new(a,b)
    def tex(m,p,vec=None,ext='REPEAT',cs='sRGB',interp='Cubic'):
        n=m.N('ShaderNodeTexImage',extension=ext,interpolation=interp); n.image=img(p,cs)
        if vec is not None: m.L(vec,n.inputs[0])
        return n
    def val(m,key,v=0.): n=m.N('ShaderNodeValue'); n.outputs[0].default_value=v; DYN.setdefault(key,[]).append(n); return n.outputs[0]
    def math(m,op,a,b=None,clamp=False):
        n=m.N('ShaderNodeMath',operation=op,use_clamp=clamp)
        for k,x in enumerate((a,b)):
            if x is None: continue
            if isinstance(x,(int,float)): n.inputs[k].default_value=x
            else: m.L(x,n.inputs[k])
        return n.outputs[0]
    def mix(m,f,a,b,mode='MIX'):
        n=m.N('ShaderNodeMix',data_type='RGBA',blend_type=mode); 
        for k,x in((0,f),(6,a),(7,b)):
            if isinstance(x,(int,float)): n.inputs[k].default_value=x
            elif isinstance(x,tuple): n.inputs[k].default_value=(*x,1)
            else: m.L(x,n.inputs[k])
        return n.outputs[2]
    def color(m,c):
        if isinstance(c,tuple): m.b.inputs['Base Color'].default_value=(*c,1)
        else: m.L(c,m.b.inputs['Base Color'])
    def haze(m,dist,shader=None,swallow=False):
        """air: everything far away goes to the colour of the horizon"""
        cd=m.N('ShaderNodeCameraData'); e=m.N('ShaderNodeEmission'); HAZE.append((e,m.n is not None and getattr(m,'cool',False))); f=m.math('SUBTRACT',1.,m.math('EXPONENT',m.math('MULTIPLY',cd.outputs['View Distance'],-1./dist))); lp=m.N('ShaderNodeLightPath'); f=m.math('MAXIMUM',f,m.val('night')) if swallow else f; f=m.math('MULTIPLY',f,lp.outputs['Is Camera Ray']); x=m.N('ShaderNodeMixShader'); m.L(f,x.inputs[0]); m.L(shader or m.b.outputs[0],x.inputs[1]); m.L(e.outputs[0],x.inputs[2]); m.L(x.outputs[0],m.out.inputs[0]); return m
def lin(c): return tuple(((x+.055)/1.055)**2.4 if x>.04045 else x/12.92 for x in c)
BONE=lin((.90,.865,.79))
def vellum(m,scale,world=True,tint=None,k=.75):
    g=m.N('ShaderNodeNewGeometry').outputs['Position'] if world else m.N('ShaderNodeTexCoord').outputs['UV']; v=m.N('ShaderNodeMapping'); v.inputs['Scale'].default_value=(scale,)*3; m.L(g,v.inputs[0]); t=m.tex('assets/plates/s15/land_back.jpg',v.outputs[0],ext='MIRROR'); return m.mix(k,tint or BONE,m.mix(1.,t.outputs[0],tuple(x/.62 for x in (tint or BONE)),'MULTIPLY'))
# the plain: one enormous leaf, ruled as a scribe would rule it
def ruled(m,c):
    g=m.N('ShaderNodeNewGeometry').outputs['Position']; sp=m.N('ShaderNodeSeparateXYZ'); m.L(g,sp.inputs[0]); x=m.math('ABSOLUTE',m.math('SUBTRACT',m.math('PINGPONG',m.math('ADD',sp.outputs[0],1003.6),7.),7.)); 
    f=m.math('SUBTRACT',1.,m.math('DIVIDE',x,.045),True); return m.mix(m.math('MULTIPLY',f,.42),c,lin((.40,.30,.27)))
def painted(m):
    '''the ground: the brushwork of plain.jpg at the size of the brush marks on the land, and once more, much larger, for the far ground'''
    g=m.N('ShaderNodeNewGeometry').outputs['Position']; o=[]
    for sc,an in ((1/40.,.0),(1/310.,.9)): v=m.N('ShaderNodeMapping'); v.inputs['Scale'].default_value=(sc,)*3; v.inputs['Rotation'].default_value=(0,0,an); m.L(g,v.inputs[0]); o.append(m.tex('assets/plates/s15/plain.jpg',v.outputs[0],ext='MIRROR').outputs[0])
    return m.mix(.62,o[0],m.mix(1.,o[1],tuple(1.12*g/x for x,g in zip(lin((.849,.824,.759)),(1.03,1.,.93))),'MULTIPLY'),'MULTIPLY')
mP=Mat('plain',.92,.06); mP.color(painted(mP)); mP.haze(900,swallow=True)
bpy.ops.mesh.primitive_plane_add(size=1,location=(0,0,-.012)); pl=bpy.context.object; pl.scale=(6000,6000,1); pl.data.materials.append(mP.m)
# the painted face
mL=Mat('land',.82,.14); uvn=mL.N('ShaderNodeUVMap').outputs[0]; tx=mL.tex('assets/plates/s15/land2.jpg',uvn,ext='EXTEND'); su=mL.N('ShaderNodeSeparateXYZ'); mL.L(uvn,su.inputs[0])
cr=mL.tex('assets/plates/s15/crease.png',uvn,ext='EXTEND',cs='Non-Color'); hs=mL.N('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=.86; hs.inputs['Value'].default_value=1.04; mL.L(tx.outputs[0],hs.inputs['Color']); c=mL.mix(mL.math('MULTIPLY',cr.outputs[0],mL.val('wear')),hs.outputs[0],lin((.86,.80,.68)))
pv=painted(mL); wy=mL.math('ADD',mL.math('MULTIPLY',su.outputs[1],float(np.ptp(Y0))),float(Y0.min())); pf=mL.math('GREATER_THAN',wy,mL.val('line')); c=mL.mix(pf,pv,c)
_wx=mL.math('ADD',mL.math('MULTIPLY',su.outputs[0],float(np.ptp(X0))),float(X0.min())-float(ARC[0])); _wy=mL.math('SUBTRACT',wy,float(ARC[1])); _dd=mL.math('SQRT',mL.math('ADD',mL.math('MULTIPLY',_wx,_wx),mL.math('MULTIPLY',_wy,_wy)))      # version 4: the land runs out from his arc
c=mL.mix(mL.math('GREATER_THAN',_dd,mL.val('ring',1e5)),c,mL.mix(mL.math('LESS_THAN',_dd,mL.val('ringo',1e5)),pv,(1.9,1.72,1.40))); mL.color(c)
bp=mL.N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.10; bp.inputs['Distance'].default_value=.03; mL.L(tx.outputs[0],bp.inputs['Height']); mL.L(bp.outputs[0],mL.b.inputs['Normal']); mL.haze(900)
mB=Mat('back',.9,.1); mB.color(vellum(mB,1.0,world=False,tint=lin((.83,.775,.67)),k=.8)); mB.haze(900)
mR=Mat('rim',.9,.1); mR.color(lin((.86,.80,.68))); mR.haze(900)
me=bpy.data.meshes.new('land'); me.from_pydata(FV[0].reshape(-1,3).tolist(),[],TR.tolist()); ul=me.uv_layers.new(name='UVMap'); vi=np.zeros(len(me.loops),'i4'); me.loops.foreach_get('vertex_index',vi); ul.data.foreach_set('uv',UV[vi].ravel().astype('f4'))
for m in(mL,mB,mR): me.materials.append(m.m)
land=bpy.data.objects.new('land',me); col.objects.link(land); so=land.modifiers.new('t','SOLIDIFY'); so.thickness=.05; so.offset=-1; so.material_offset=1; so.material_offset_rim=2; so.use_even_offset=False
# line of light: a real strip, so it lights what it passes
mS=bpy.data.materials.new('line'); mS.use_nodes=True; nt=mS.node_tree; nt.nodes.clear(); e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1.,.93,.80,1); LE=e; o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0],o.inputs[0])
bpy.ops.mesh.primitive_plane_add(size=1); strip=bpy.context.object; strip.data.materials.append(mS); strip.visible_shadow=False
# ---------------------------------------------------------------- moon and ships
# the same moon as the last frame of scene 14: two greys and a bone, light from the upper left
mM=Mat('moon',1.,0.); fw=(MOON-CAM0)/MD; rt=np.cross(fw,[0,0,1.]); rt/=np.linalg.norm(rt); upv=np.cross(rt,fw); LV=-.62*rt+.42*upv-.66*fw; LV/=np.linalg.norm(LV)
gn=mM.N('ShaderNodeNewGeometry').outputs['Normal']; dt=mM.N('ShaderNodeVectorMath',operation='DOT_PRODUCT'); mM.L(gn,dt.inputs[0]); dt.inputs[1].default_value=LV; ml=mM.math('ADD',mM.math('MULTIPLY',dt.outputs['Value'],.5),.5)
def sst(a,b): n=mM.N('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP'); mM.L(ml,n.inputs[0]); n.inputs[1].default_value=a; n.inputs[2].default_value=b; return n.outputs[0]
mc=mM.mix(sst(.26,.42),lin((.60,.63,.63)),lin((.775,.77,.725))); mc=mM.mix(sst(.44,.66),mc,lin((.93,.90,.82))); vt=mM.tex('assets/plates/s15/land_back.jpg',mM.N('ShaderNodeTexCoord').outputs['UV'],ext='MIRROR'); mc=mM.mix(.35,mc,mM.mix(1.,vt.outputs[0],(1.6,1.6,1.62),'MULTIPLY'),'MULTIPLY'); em=mM.N('ShaderNodeEmission'); mM.L(mc,em.inputs[0]); em.inputs[1].default_value=1.; mM.haze(1e6,shader=em.outputs[0],swallow=True)
bpy.ops.mesh.primitive_uv_sphere_add(segments=160,ring_count=80,radius=MR,location=MOON); moon=bpy.context.object; bpy.ops.object.shade_smooth(); moon.data.materials.append(mM.m); moon.rotation_euler=(0,0,0)
from mathutils import Euler
MV0=np.zeros(len(moon.data.vertices)*3,'f4'); moon.data.vertices.foreach_get('co',MV0); MV0=MV0.reshape(-1,3)@np.array(Euler((.5,.4,.2)).to_matrix()).T
def moon_round(c_):
    """a wide lens draws a ball near the edge as an egg; an inked moon stays round"""
    p,_,_,f,_=viewc(c_); d=unit(MOON-p); c=float(d@f); e=d*c-f; n=float(np.linalg.norm(e)); v=MV0
    if n>1e-4: e/=n; v=MV0-(1-c)*np.outer(MV0@e,e)
    moon.data.vertices.foreach_set('co',(v*(c if n>1e-4 else 1.)).ravel().astype('f4')); moon.data.update()
mD=Mat('ship',.7,.12); mD.cool=True
def shipmat():
    """etched paper: every face another piece of a Piranesi wall, with a drawn contour"""
    t=mD.tex('assets/plates/s15/etched.jpg',mD.N('ShaderNodeUVMap').outputs[0],ext='EXTEND'); mD.color(mD.mix(1.,t.outputs[0],lin((.70,.73,.76)),'MULTIPLY')); mD.haze(2300,swallow=True)
shipmat(); SH=[]
for k in range(len(FLEET)):
    m=bpy.data.meshes.new('s'); m.from_pydata(SHIPV.tolist(),[],SHIPF); o=bpy.data.objects.new('s',m); m.materials.append(mD.m); col.objects.link(o); q_=m.uv_layers.new(name='UVMap'); q_.data.foreach_set('uv',np.array([((f_%2+u_)/2,1-(f_//2+v_)/2) for f_ in range(4) for u_,v_ in (((.5,1.),(0.,0.),(1.,0.)) if f_<3 else ((0.,0.),(.5,1.),(1.,0.)))],'f4').ravel()); o.scale=(FLEET[k][3],)*3; SH.append(o)
HOR=[]
# ---------------------------------------------------------------- pop-ups and people: paper with thickness
CUT={}
def cutmat(p,far=False):
    if p in CUT: return CUT[p]
    ms=[]
    for k in range(2):
        m=Mat(os.path.basename(p)+str(k),.88,.08); u=m.N('ShaderNodeUVMap').outputs[0]; t=m.tex(p,u,ext='CLIP'); t.image.alpha_mode='STRAIGHT' if hasattr(t.image,'alpha_mode') else None; m.color((t.outputs[0] if '/w_' not in p or 'marotte' in p else m.mix(.34,t.outputs[0],lin((.60,.56,.48)))) if k==0 else lin((.80,.735,.60))); m.haze(900,swallow=far); tr=m.N('ShaderNodeBsdfTransparent'); x=m.N('ShaderNodeMixShader'); m.L(m.math('GREATER_THAN',t.outputs[1],.5),x.inputs[0]); m.L(tr.outputs[0],x.inputs[1]); prev=m.out.inputs[0].links[0].from_socket; m.L(prev,x.inputs[2]); m.L(x.outputs[0],m.out.inputs[0]); ms.append(m.m)
    CUT[p]=ms; return ms
def card(name,mats,w,h,crop=(0,0,1,1),n=3,th=.045):
    """n sheets glued together: painted front, bare edges; stands on its bottom middle, faces -y"""
    u0,v0,u1,v1=crop; vs,fs,uv=[],[],[]
    for k in range(n+1): y=k*th/n; b=len(vs); vs+=[(-w/2,y,0),(w/2,y,0),(w/2,y,h),(-w/2,y,h)]; fs.append((b,b+1,b+2,b+3)); uv+=[(u0,v0),(u1,v0),(u1,v1),(u0,v1)]
    m=bpy.data.meshes.new(name); m.from_pydata(vs,[],fs); l=m.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',np.array(uv,'f4').ravel())
    for a in mats: m.materials.append(a)
    m.polygons.foreach_set('material_index',np.array([0]+[1]*n,'i4')); o=bpy.data.objects.new(name,m); col.objects.link(o); return o
for f,(x,y),h,hz_,fl in (('p_rock_pale',(-62,150),31,620,0),('p_rock_blue',(-24,900),74,900,0),('p_rock_pale',(150,330),19,520,1)):      # two real forms far out on the plain, cut from Patinir, and what they throw
    p_='assets/cut/s15/'+f+'.png'; o=card('hor',cutmat(p_,True),h*asp(p_),h,(1,0,0,1) if fl else (0,0,1,1),n=2,th=1.2); o.location=(x,y,-.3); o.rotation_euler=(0,0,-math.atan2(x-CAM0[0],y-CAM0[1])); HOR.append(o)
for q in POP: q['o']=card('pop',cutmat(q['tex']),q['w'],q['h'],q['crop'])
for q in WK:
    q['m']=[cutmat(q['tex']%k) for k in range(8)]; o=card('w_'+q['name'],[q['m'][0][0],q['m'][0][1]],q['w'],q['h'],n=3,th=.03); o.data.materials.append(q['m'][0][0]); o.data.polygons[3].material_index=2; q['o']=o
def props(t,tp,V,eye):
    for q,M,K in place(t,tp,V,eye):
        o=q['o']; o.hide_render=M is None
        if M is None: continue
        o.matrix_world=Matrix(M.tolist())
        if 'm' in q:
            for a,b in ((0,0),(1,1),(2,0)): o.data.materials[a]=q['m'][K][b]
# ---------------------------------------------------------------- light and sky
sun=bpy.data.lights.new('sun','SUN'); sun.energy=4.6; sun.angle=.010; sun.color=(1,.925,.82); so_=bpy.data.objects.new('sun',sun); so_.rotation_euler=(math.radians(73),0,math.radians(-58)); col.objects.link(so_)
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; wt=w.node_tree; wn=wt.nodes; bg=wn['Background']; tc=wn.new('ShaderNodeTexCoord'); sp=wn.new('ShaderNodeSeparateXYZ'); wt.links.new(tc.outputs['Generated'],sp.inputs[0])
nz=wn.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=2.2; nz.inputs['Detail'].default_value=9.; nz.inputs['Roughness'].default_value=.62; mp=wn.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.,1.,14.); wt.links.new(tc.outputs['Generated'],mp.inputs[0]); wt.links.new(mp.outputs[0],nz.inputs[0])
ad=wn.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.075; wt.links.new(nz.outputs[0],ad.inputs[0]); ad2=wn.new('ShaderNodeMath'); ad2.operation='SUBTRACT'; ad2.inputs[1].default_value=.0375; wt.links.new(sp.outputs[2],ad2.inputs[0]); wt.links.new(ad2.outputs[0],ad.inputs[2])
rp=wn.new('ShaderNodeValToRGB'); wt.links.new(ad.outputs[0],rp.inputs[0]); 
def _m(op,a,b=None):
    n=wn.new('ShaderNodeMath'); n.operation=op
    for k,x in enumerate((a,b)):
        if x is None: continue
        if isinstance(x,(int,float)): n.inputs[k].default_value=x
        else: wt.links.new(x,n.inputs[k])
    return n.outputs[0]
_az=_m('ARCTAN2',sp.outputs[0],sp.outputs[1]); _el=_m('ARCSINE',sp.outputs[2]); _cb=wn.new('ShaderNodeCombineXYZ'); wt.links.new(_m('ADD',_m('MULTIPLY',_az,57.2958/140.),.37),_cb.inputs[0]); wt.links.new(_m('ADD',_m('MULTIPLY',_el,57.2958/38.),.5),_cb.inputs[1])      # the painted sky: Bles' brush marks and clouds, laid over our colours
_ti=wn.new('ShaderNodeTexImage'); _ti.extension='MIRROR'; _ti.interpolation='Cubic'; _ti.image=img('assets/plates/s15/sky_strokes.jpg','Non-Color'); wt.links.new(_cb.outputs[0],_ti.inputs[0])
_mx=wn.new('ShaderNodeMix'); _mx.data_type='RGBA'; _mx.blend_type='MULTIPLY'; _mx.inputs[0].default_value=1.; wt.links.new(rp.outputs[0],_mx.inputs[6]); _g=wn.new('ShaderNodeMix'); _g.data_type='RGBA'; _g.blend_type='ADD'; _g.inputs[0].default_value=1.; wt.links.new(_ti.outputs[0],_g.inputs[6]); wt.links.new(_ti.outputs[0],_g.inputs[7]); wt.links.new(_g.outputs[2],_mx.inputs[7]); wt.links.new(_mx.outputs[2],bg.inputs[0]); rp.color_ramp.interpolation='B_SPLINE'
SKY=[(.0,(.83,.79,.70)),(.05,(.72,.725,.69)),(.14,(.50,.575,.61)),(.28,(.31,.41,.475)),(.48,(.15,.235,.30)),(.80,(.045,.085,.125))]; NIGHT=[(.026,.035,.044)]*6
el=rp.color_ramp.elements
while len(el)<len(SKY): el.new(.5)
for k,(p,cc) in enumerate(SKY): el[k].position=p
C=bpy.data.cameras.new('c'); C.sensor_width=36; C.clip_end=20000; CO=bpy.data.objects.new('c',C); col.objects.link(CO); s.camera=CO
# ---------------------------------------------------------------- one frame
B_HIDE=(2,5,7,8,9)      # in the closer shot nothing hangs behind his head
def update(sc,dg=None):
    T=sc.frame_current/24. if FT_OVER[0] is None else FT_OVER[0]
    t=told(T); sh=shot(T); CF=camF(T); V=paper(T); me.vertices.foreach_set('co',V.reshape(-1).astype('f4')); me.update(); land.matrix_world=Matrix(body(t).tolist())
    d=dusk(t); moon_round(CF)
    for k,(p,cc) in enumerate(SKY): a=np.array(lin(cc)); b=np.array(lin(NIGHT[k])); x=a**(1-d)*b**d; el[k].color=(*x,1)
    hz=np.array(lin((.80,.77,.69)))**(1-d)*np.array(lin(NIGHT[0]))**d
    bs=1.0-.2*d; hz=hz*(1-d+d*bs); hc=np.array(lin((.585,.63,.64)))**(1-d)*np.array(lin(NIGHT[1]))**d
    for h,cool in HAZE: h.inputs[0].default_value=(*(hc*(1-d+d*bs) if cool else hz),1)
    bg.inputs[1].default_value=1.0-.2*d; _mx.inputs[0].default_value=(1.-float(ss(d,.15,.8))); sun.energy=4.7-.2*d
    yl=line_y(t); on=LN[0]<=t<LN[1]
    DYNV=dict(night=float(ss(t,15.8,18.9)),line=yl if t<LN[1] else -1e5,wear=float(.34*ss(t,7.6,11.5)),ring=ringN(kN(T)),ringo=ringN(kN(T))*1.012+.045)
    for k,ns in DYN.items():
        for n in ns: n.outputs[0].default_value=DYNV.get(k,0.)
    p,tg,ln=CF; CO.location=p; CO.rotation_euler=(Vector(tg)-Vector(p)).to_track_quat('-Z','Y').to_euler(); C.lens=ln
    strip.hide_render=not on; dist=max(yl+45.6,1.); strip.location=(0,yl,.02); strip.scale=(max(60,6*dist),max(.035,.0042*dist),1); LE.inputs[1].default_value=7.
    so.thickness=.003+.047*float(ss(t,7.0,8.0)); land.hide_render=t<LN[0] or kN(T)==KE; so.thickness=.003 if KE<=kN(T)<=KR1 else .028 if 41<=kN(T)<=43 else .012 if 44<=kN(T)<=49 else so.thickness      # its edge must not catch the sun before the light has painted it
    for k,o in enumerate(SH): o.location,_,o.rotation_euler=ship(k,min(T,8.)); o.hide_render=d>.995 or (sh in 'BN' and k in B_HIDE)
    props(t,tpeople(T),V,CF[0])
    for q in WK:
        if q['name']=='marotte' and sh!='C': q['o'].hide_render=True      # it must not stand behind his back in the closer shot
    for o in HOR: o.hide_render=d>.99
FT_OVER=[None]
json.dump([[*map(float,pxc(MOON,camF(k/24))[:2]),float(viewc(camF(k/24))[4]*MR/np.linalg.norm(MOON-camF(k/24)[0]))] for k in range(48)],open(AP('scenes/s15/moon.json'),'w'))
json.dump(dict(body=body(20.).tolist(),cam=[list(map(float,x)) if hasattr(x,'__len__') else float(x) for x in cam(20.)]),open(AP('scenes/s15/last.json'),'w'))
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]
    if a[0]=='dry':
        for t in (0,2.5,3,4,6,7,9,12,15,17.9): FT_OVER[0]=t; update(s)
        print('DRY RUN OK'); sys.stdout.flush(); os._exit(0)
    mode,out,W_,H_,SMP=a[0],a[1],int(a[2]),int(a[3]),int(a[4]); SMP=min(SMP,14) if mode=='final' else SMP; s.render.image_settings.compression=2; gpu(s,SMP,W_,H_,adaptive=.03 if SMP<40 else .015); s.cycles.max_bounces=5; s.cycles.diffuse_bounces=3; s.cycles.glossy_bounces=2; s.cycles.transparent_max_bounces=24; s.cycles.sample_clamp_indirect=4; s.cycles.use_fast_gi=False
    s.view_settings.view_transform='Standard'; os.makedirs(AP(out),exist_ok=True)
    if mode=='still':
        for t in a[5].split(','):
            q=time.time(); FT_OVER[0]=float(t); s.frame_set(int(float(t)*24)); update(s); s.render.filepath=AP(f'{out}/t{float(t):05.2f}.png'); bpy.ops.render.render(write_still=True); print('STILL',t,round(time.time()-q,2),flush=True)
    else:
        if mode=='list' and not os.path.exists(AP(out+'/hr/t100.00.png')):      # the large still of the close view first
            os.makedirs(AP(out+'/hr'),exist_ok=True); s.render.resolution_x,s.render.resolution_y=3264,1836; FT_OVER[0]=100.; s.frame_set(2400); update(s); s.render.filepath=AP(out+'/hr/t100.00.png'); bpy.ops.render.render(write_still=True); FT_OVER[0]=None; s.render.resolution_x,s.render.resolution_y=W_,H_
        bpy.app.handlers.frame_change_pre.append(update); f0,f1=int(a[5]) if mode!='list' else 0,int(a[6]) if mode!='list' else 0; st=int(a[7]) if len(a)>7 else 1; ch=float(a[8]) if len(a)>8 else 110
        out=AP(out); t0=time.time()
        fr=[int(x) for x in open(AP(a[5])).read().split(',')] if mode=='list' else range(f0,f1,st) if mode=='frames' else sorted(range(f0,f1),key=lambda f:([k for k,q in enumerate((40,8,4,2,1)) if f%q==0][0],f))      # 'final': coarse first, so there is always a whole scene; the slow passages last
        for f in fr:
            p=os.path.join(out,f'{f:05d}.png')
            if os.path.exists(p): continue
            if time.time()-t0>ch: print('CHUNK DONE',f,flush=True); os._exit(0 if os.path.exists(os.path.join(out,'stop')) else 3)      # an empty file named stop ends the job after this visit
            q=time.time(); s.frame_set(f); s.render.filepath=p[:-4]+'.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(p[:-4]+'.tmp.png',p)
            if f%24==0: print('FRAME',f,round(time.time()-q,2),flush=True)
        print('ALL DONE',flush=True); os._exit(0)
