"""s15 in Blender. python tools/blend.py "s15 ..." scenes/s15/world.py MODE args
   still OUTDIR W H SAMPLES t0,t1,..      |      frames OUTDIR W H SAMPLES f0 f1 [step] [chunk_s]"""
import sys; sys.path[:0]=['tools','scenes/s15']
from blend_common import *
import math,os,time,json,numpy as np
from mathutils import Matrix,Vector
R=os.getcwd(); AP=lambda p:os.path.join(R,p)
ss=lambda x,a=0.,b=1.: (lambda q:q*q*q*(q*(6*q-15)+10))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
def keys(t,ks,ease=True):
    for (a,u),(b,v) in zip(ks,ks[1:]):
        if t<=b or (b,v)==ks[-1]:
            q=min(max((t-a)/(b-a),0),1); q=q*q*(3-2*q) if ease else q; return np.asarray(u,float)*(1-q)+np.asarray(v,float)*q
def spline(t,ks):
    """monotone cubic through keys (no overshoot), all channels"""
    T=np.array([k[0] for k in ks],float); V=np.array([np.atleast_1d(k[1]) for k in ks],float); h=np.diff(T); d=np.diff(V,axis=0)/h[:,None]; m=np.zeros_like(V)
    for a in range(1,len(T)-1):
        s=(d[a-1]*d[a]>0); w1,w2=2*h[a]+h[a-1],h[a]+2*h[a-1]; m[a]=np.where(s,(w1+w2)/(w1/np.where(s,d[a-1],1)+w2/np.where(s,d[a],1)),0)
    t=min(max(t,T[0]),T[-1]); a=min(max(np.searchsorted(T,t)-1,0),len(h)-1); x=(t-T[a])/h[a]; r=(1+2*x)*(1-x)**2*V[a]+x*(1-x)**2*h[a]*m[a]+x*x*(3-2*x)*V[a+1]+x*x*(x-1)*h[a]*m[a+1]; return r if len(r)>1 else float(r[0])
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; col=s.collection
# ---------------------------------------------------------------- the fold
D=np.load(AP('scenes/s15/fold12.npz' if os.path.exists(AP('scenes/s15/fold12.npz')) else 'scenes/s15/fold.npz')); FV=D['V'].astype(float); FT=D['t']; NI,NJ=FV.shape[1:3]; FPS=round(1/(FT[1]-FT[0])); TR=D['tris']; UV=D['uv']; X0,Y0=FV[0,...,0],FV[0,...,1]
def fold(t):
    a=min(max(t,0),FT[-1]-1e-6)*FPS; i=int(a); x=a-i; g=lambda k:FV[min(max(k,0),len(FV)-1)]
    if t<=7.: return FV[0]
    p0,p1,p2,p3=g(i-1),g(i),g(i+1),g(i+2); return .5*((2*p1)+(p2-p0)*x+(2*p0-5*p1+4*p2-p3)*x*x+(3*p1-p0-3*p2+p3)*x**3)
VEND=FV[-1].reshape(-1,3); BC=.5*(VEND.max(0)+VEND.min(0))
def body(t):
    """the whole land leaves the ground and turns, very slowly; the turn goes on into the next scene"""
    u=ss(t,14.9,19.3); lift=12.8*u; a=math.radians(-58)*ss(t,14.8,22.); tilt=math.radians(24)*ss(t,15.6,19.8); c=Matrix.Translation(Vector(BC)); return Matrix.Translation((0,0,lift))@c@Matrix.Rotation(tilt,4,'Y')@Matrix.Rotation(a,4,'Z')@c.inverted()
def dusk(t): return float(ss(t,15.2,18.9))
# ---------------------------------------------------------------- light line: runs from the horizon to the lens
def line_y(t):
    if t<LN[0]: return 1e5
    q=(t-LN[0])/(LN[1]-LN[0]); q=q**1.25; sx=6+q*1000; return CAM0[1]+CAM0[2]*1560/sx
LN=(5.0,7.35)
# ---------------------------------------------------------------- camera
CAM0=np.array([-7.5,-31.,7.6]); az,elv=math.radians(-7.),math.radians(10.8); MD=1200.; MOON=CAM0+MD*np.array([math.sin(az)*math.cos(elv),math.cos(az)*math.cos(elv),math.sin(elv)]); MR=70.
BEND=np.array(body(20.)@Vector(BC)); 
def cam(t):
    p=spline(t,[(0,CAM0),(5,CAM0),(8.6,CAM0+[-.6,-.8,.6]),(12.6,(-14.5,-32.5,5.)),(15.,(-15.,-33.5,4.8)),(18.6,(-14.5,-34.,5.4)),(20,(-14.5,-34.,5.4))])
    e=float(ss(t,14.9,19.2)); dirv=np.array([-.37,-.86,-.352]); dirv/=np.linalg.norm(dirv); pe=BEND+dirv*DEND; p=p*(1-e)+pe*e; p[2]=max(p[2],1.2)      # the final distance is set by the size of the solid
    tg=spline(t,[(0,(1.5,5.,8.6)),(5.0,(1.5,5.,8.6)),(7.6,(1.5,3.,4.2)),(9.,(1.5,3.,4.4)),(12.6,(-2.4,1.,7.8)),(15.,(-2.8,1.,8.4)),(20,(-1.,1.,8.4))]); tg=tg*(1-e)+BEND*e
    a=float(ss(t,.25,3.4)); d1=(MOON-p)/np.linalg.norm(MOON-p); d2=(tg-p)/np.linalg.norm(tg-p); d=d1*(1-a)+d2*a; tg=p+d/np.linalg.norm(d)*40
    lens=math.exp(keys(t,[(.0,math.log(L0)),(.15,math.log(L0)),(3.5,math.log(29.)),(5,math.log(29.)),(20,math.log(29.))])); return p,tg,lens
L0=300/1920*36*MD/MR; SOLR=4.62; DEND=29/36*1920*SOLR/200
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
mP=Mat('plain',.92,.06); mP.color(ruled(mP,vellum(mP,1/70.,k=.38))); mP.haze(900,swallow=True)
bpy.ops.mesh.primitive_plane_add(size=1,location=(0,0,-.012)); pl=bpy.context.object; pl.scale=(6000,6000,1); pl.data.materials.append(mP.m)
# the painted face
mL=Mat('land',.82,.14); uvn=mL.N('ShaderNodeUVMap').outputs[0]; tx=mL.tex('assets/plates/s15/land.jpg',uvn,ext='EXTEND'); su=mL.N('ShaderNodeSeparateXYZ'); mL.L(uvn,su.inputs[0])
cr=mL.tex('assets/plates/s15/crease.png',uvn,ext='EXTEND',cs='Non-Color'); c=mL.mix(mL.math('MULTIPLY',cr.outputs[0],mL.val('wear')),tx.outputs[0],lin((.86,.80,.68)))
pv=ruled(mL,vellum(mL,1/70.,k=.38)); wy=mL.math('ADD',mL.math('MULTIPLY',su.outputs[1],float(np.ptp(Y0))),float(Y0.min())); pf=mL.math('GREATER_THAN',wy,mL.val('line')); c=mL.mix(pf,pv,c); mL.color(c)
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
bpy.ops.mesh.primitive_uv_sphere_add(segments=160,ring_count=80,radius=MR,location=MOON); moon=bpy.context.object; bpy.ops.object.shade_smooth(); moon.data.materials.append(mM.m); moon.rotation_euler=(.5,.4,.2)
mD=Mat('ship',.7,.12); mD.cool=True
def shipmat():
    tc=mD.N('ShaderNodeTexCoord').outputs['Object']; mp=mD.N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.5,.5,.09); mD.L(tc,mp.inputs[0]); n=mD.N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=9.; n.inputs['Detail'].default_value=8.; mD.L(mp.outputs[0],n.inputs[0])
    w=mD.N('ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE'); w.inputs['Scale'].default_value=2.2; mp2=mD.N('ShaderNodeMapping'); mp2.inputs['Scale'].default_value=(1.,1.,.33); mD.L(tc,mp2.inputs[0]); mD.L(mp2.outputs[0],w.inputs[0]); l=mD.math('LESS_THAN',w.outputs[0],.012)
    c=mD.mix(n.outputs[0],lin((.20,.215,.235)),lin((.33,.345,.36))); mD.color(mD.mix(mD.math('MULTIPLY',l,.55),c,lin((.12,.13,.15)))); mD.haze(2300,swallow=True)
shipmat(); SH=[]
def ship(x,y,z,k,r,h=2.9):
    m=bpy.data.meshes.new('s'); m.from_pydata([(0,0,-h*.62),(.95,.5,h*.38),(-.95,.5,h*.38),(0,-1.05,h*.38)],[],[(0,1,3),(0,3,2),(0,2,1),(1,2,3)]); o=bpy.data.objects.new('s',m); m.materials.append(mD.m); col.objects.link(o); o.location=(x,y,z); o.scale=(k,)*3; o.rotation_euler=(math.radians(4),0,r); SH.append(o); return o
def sky_at(az,el,d,k,dl):
    """a ship by where it hangs in the picture: azimuth and height in degrees, distance, size"""
    A,E=math.radians(az),math.radians(el); return (CAM0[0]+d*math.sin(A),CAM0[1]+d*math.cos(A),CAM0[2]+d*math.tan(E),k,math.radians(-az-1.5+dl))   # dl 0: an edge towards us, sunlit face left, dark face right
FLEET=[sky_at(18.,10.6,170,13.5,-27.),sky_at(9.6,9.2,330,13,8.),sky_at(29.5,8.4,300,15,-14.),sky_at(14.2,6.2,600,14,16.),sky_at(-2.2,2.5,900,14,-10.),sky_at(24.2,5.6,680,15,5.),sky_at(3.4,3.0,1000,14,18.),sky_at(37.,4.8,620,15,-6.),sky_at(41.,9.2,330,14,12.),sky_at(49.,6.4,480,15,-12.),
 (-100,-26,31,8,.2),(-128,30,44,10,.6),(-42,-75,33,8,1.)]    # the last three are never seen, only their shadows
for q in FLEET: ship(*q)
# folded strips standing far out on the plain, like books left open: scale, and shadows
mF=Mat('leaf',.92,.08); mF.color(vellum(mF,1/9.,tint=lin((.74,.71,.64)))); mF.haze(700,swallow=True)
def leporello(x,y,h,w,n,r,k=.80):
    vs,fs=[],[]
    for a in range(n+1): q=(a*w*math.cos(k),(a%2)*w*math.sin(k)); vs+=[(*q,0),(*q,h)]
    for a in range(n): fs.append((2*a,2*a+2,2*a+3,2*a+1))
    m=bpy.data.meshes.new('l'); m.from_pydata(vs,[],fs); o=bpy.data.objects.new('l',m); m.materials.append(mF.m); q=o.modifiers.new('t','SOLIDIFY'); q.thickness=.3; col.objects.link(o); o.location=(x,y,-.02); o.rotation_euler=(0,0,r)
for q in [(48,92,6.5,5.5,4,.25),(-60,120,8,6,3,-.3),(-10,260,9,8,4,.4),(-150,240,12,10,4,.2)]: leporello(*q)
# ---------------------------------------------------------------- pop-ups and people: paper with thickness
CUT={}
def cutmat(p,wrap=False):
    if p in CUT: return CUT[p]
    ms=[]
    for k in range(2):
        m=Mat(os.path.basename(p)+str(k),.88,.08); u=m.N('ShaderNodeUVMap').outputs[0]; t=m.tex(p,u,ext='CLIP'); t.image.alpha_mode='STRAIGHT' if hasattr(t.image,'alpha_mode') else None; m.color(t.outputs[0] if k==0 else lin((.80,.735,.60))); m.haze(900); tr=m.N('ShaderNodeBsdfTransparent'); x=m.N('ShaderNodeMixShader'); m.L(m.math('GREATER_THAN',t.outputs[1],.5),x.inputs[0]); m.L(tr.outputs[0],x.inputs[1]); prev=m.out.inputs[0].links[0].from_socket; m.L(prev,x.inputs[2]); m.L(x.outputs[0],m.out.inputs[0]); ms.append(m.m)
    CUT[p]=ms; return ms
def card(name,mats,w,h,crop=(0,0,1,1),n=3,th=.045):
    """n sheets glued together: painted front, bare edges; stands on its bottom middle, faces -y"""
    u0,v0,u1,v1=crop; vs,fs,uv=[],[],[]
    for k in range(n+1): y=k*th/n; b=len(vs); vs+=[(-w/2,y,0),(w/2,y,0),(w/2,y,h),(-w/2,y,h)]; fs.append((b,b+1,b+2,b+3)); uv+=[(u0,v0),(u1,v0),(u1,v1),(u0,v1)]
    m=bpy.data.meshes.new(name); m.from_pydata(vs,[],fs); l=m.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',np.array(uv,'f4').ravel())
    for a in mats: m.materials.append(a)
    m.polygons.foreach_set('material_index',np.array([0]+[1]*n,'i4')); o=bpy.data.objects.new(name,m); col.objects.link(o); return o
exec(open(AP('scenes/s15/props.py')).read())
# ---------------------------------------------------------------- light and sky
sun=bpy.data.lights.new('sun','SUN'); sun.energy=4.6; sun.angle=.010; sun.color=(1,.925,.82); so_=bpy.data.objects.new('sun',sun); so_.rotation_euler=(math.radians(73),0,math.radians(-58)); col.objects.link(so_)
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; wt=w.node_tree; wn=wt.nodes; bg=wn['Background']; tc=wn.new('ShaderNodeTexCoord'); sp=wn.new('ShaderNodeSeparateXYZ'); wt.links.new(tc.outputs['Generated'],sp.inputs[0])
nz=wn.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=2.2; nz.inputs['Detail'].default_value=9.; nz.inputs['Roughness'].default_value=.62; mp=wn.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.,1.,14.); wt.links.new(tc.outputs['Generated'],mp.inputs[0]); wt.links.new(mp.outputs[0],nz.inputs[0])
ad=wn.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.075; wt.links.new(nz.outputs[0],ad.inputs[0]); ad2=wn.new('ShaderNodeMath'); ad2.operation='SUBTRACT'; ad2.inputs[1].default_value=.0375; wt.links.new(sp.outputs[2],ad2.inputs[0]); wt.links.new(ad2.outputs[0],ad.inputs[2])
rp=wn.new('ShaderNodeValToRGB'); wt.links.new(ad.outputs[0],rp.inputs[0]); wt.links.new(rp.outputs[0],bg.inputs[0]); rp.color_ramp.interpolation='B_SPLINE'
SKY=[(.0,(.83,.79,.70)),(.05,(.72,.725,.69)),(.14,(.50,.575,.61)),(.28,(.31,.41,.475)),(.48,(.15,.235,.30)),(.80,(.045,.085,.125))]; NIGHT=[(.030,.040,.050),(.029,.039,.049),(.027,.037,.047),(.025,.034,.044),(.022,.031,.040),(.020,.028,.036)]
el=rp.color_ramp.elements
while len(el)<len(SKY): el.new(.5)
for k,(p,cc) in enumerate(SKY): el[k].position=p
C=bpy.data.cameras.new('c'); C.sensor_width=36; C.clip_end=20000; CO=bpy.data.objects.new('c',C); col.objects.link(CO); s.camera=CO
# ---------------------------------------------------------------- one frame
def update(sc,dg=None):
    t=sc.frame_current/24. if FT_OVER[0] is None else FT_OVER[0]
    V=fold(t); me.vertices.foreach_set('co',V.reshape(-1).astype('f4')); me.update(); Mw=body(t); land.matrix_world=Mw
    d=dusk(t); 
    for k,(p,cc) in enumerate(SKY): a=np.array(lin(cc)); b=np.array(lin(NIGHT[k])); x=a**(1-d)*b**d; el[k].color=(*x,1)
    hz=np.array(lin((.80,.77,.69)))**(1-d)*np.array(lin(NIGHT[0]))**d
    hc=np.array(lin((.585,.63,.64)))**(1-d)*np.array(lin(NIGHT[1]))**d
    for h,cool in HAZE: h.inputs[0].default_value=(*(hc if cool else hz),1)
    bg.inputs[1].default_value=1.0-.2*d; sun.energy=4.7-.2*d
    yl=line_y(t); on=LN[0]<=t<LN[1]
    DYNV=dict(night=float(ss(t,15.8,18.9)),line=yl if t<LN[1] else -1e5,wear=float(.34*ss(t,7.6,11.5)))
    for k,ns in DYN.items():
        for n in ns: n.outputs[0].default_value=DYNV.get(k,0.)
    p,tg,ln=cam(t); CO.location=p; CO.rotation_euler=(Vector(tg)-Vector(p)).to_track_quat('-Z','Y').to_euler(); C.lens=ln
    strip.hide_render=not on; dist=max(yl-CAM0[1],1.); strip.location=(0,yl,.02); strip.scale=(max(60,6*dist),max(.035,.0042*dist),1); LE.inputs[1].default_value=7.
    for k,o in enumerate(SH):
        q=FLEET[k]; o.rotation_euler=(math.radians(4),0,q[4]+(math.radians(19)*float(ss(t,3.5,5.0)) if k==0 else 0.)); o.location=(q[0],q[1],q[2]+.35*math.sin(t*.35+k*1.7)); o.hide_render=d>.995
    props(t,V,Mw,np.array(p),yl)
FT_OVER=[None]
def moon_px(t): p,tg,ln=cam(t); f=(tg-p)/np.linalg.norm(tg-p); r=np.cross(f,[0,0,1.]); r/=np.linalg.norm(r); u=np.cross(r,f); q=MOON-p; F=ln/36*1920; return [float(F*(q@r)/(q@f)),float(-F*(q@u)/(q@f)),float(F*MR/np.linalg.norm(q))]
json.dump(dict(body=[list(r) for r in body(20.)],cam=[list(map(float,x)) if hasattr(x,'__len__') else float(x) for x in cam(20.)]),open(AP('scenes/s15/last.json'),'w'))
json.dump([moon_px(k/24) for k in range(48)],open(AP('scenes/s15/moon.json'),'w'))
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; mode,out,W_,H_,SMP=a[0],a[1],int(a[2]),int(a[3]),int(a[4]); gpu(s,SMP,W_,H_,adaptive=.03 if SMP<40 else .015); s.cycles.max_bounces=5; s.cycles.diffuse_bounces=3; s.cycles.glossy_bounces=2; s.cycles.transparent_max_bounces=24; s.cycles.sample_clamp_indirect=4; s.cycles.use_fast_gi=False
    s.view_settings.view_transform='Standard'; os.makedirs(AP(out),exist_ok=True)
    if mode=='still':
        for t in a[5].split(','):
            q=time.time(); FT_OVER[0]=float(t); s.frame_set(int(float(t)*24)); update(s); s.render.filepath=AP(f'{out}/t{float(t):05.2f}.png'); bpy.ops.render.render(write_still=True); print('STILL',t,round(time.time()-q,2),flush=True)
    else:
        bpy.app.handlers.frame_change_pre.append(update); f0,f1=int(a[5]),int(a[6]); st=int(a[7]) if len(a)>7 else 1; ch=float(a[8]) if len(a)>8 else 85
        out=AP(out); t0=time.time()
        for f in range(f0,f1,st):
            p=os.path.join(out,f'{f:05d}.png')
            if os.path.exists(p): continue
            if time.time()-t0>ch: print('CHUNK DONE',f,flush=True); os._exit(3)
            q=time.time(); s.frame_set(f); s.render.filepath=p[:-4]+'.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(p[:-4]+'.tmp.png',p)
            if f%24==0: print('FRAME',f,round(time.time()-q,2),flush=True)
        print('ALL DONE',flush=True); os._exit(0)
