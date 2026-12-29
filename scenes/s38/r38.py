"""s38 in Blender. python tools/blend.py "s38 frames" scenes/s38/r38.py out/frames3d/s38 [all | 0-60:3 | 1,2,3]     number = film frame. SMALL=640 smaller, SPP=16, CPU=1 on the processor"""
import sys; sys.path[:0]=['scenes/s38','scenes/s38/rig','kit']; from solidfool import *; import act38 as A, bmesh
from mathutils.geometry import tessellate_polygon
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; W_,H_,SPP=cap(1920,1080,160); AS='assets/plates/s38/'
if os.environ.get('SMALL'): W_=int(os.environ['SMALL']); H_=round(W_*9/32)*2
SPP=int(os.environ.get('SPP',SPP)); s=start(W_,H_,SPP); s.cycles.adaptive_threshold=.03
if os.environ.get('CPU'): s.cycles.device='CPU'; s.cycles.denoising_use_gpu=False; s.render.threads_mode='FIXED'; s.render.threads=10
DX,DY,LAM=A.DX,A.DY,A.LAM; coll=s.collection
# ------------------------------------------------ floor: lapis, polished, with fine gold circles let in round both doors; the light runs through them
m,b=mat('floor',.4,.35); geo=N(m,'ShaderNodeNewGeometry'); V={}
def val(k): n=N(m,'ShaderNodeValue'); V[k]=n.outputs[0]; return n.outputs[0]
for k in('f1','f2','tail','ph','px','pr','dim','q'): val(k)
def dist(sg): v=N(m,'ShaderNodeVectorMath',operation='DISTANCE'); link(m,geo.outputs['Position'],v.inputs[0]); v.inputs[1].default_value=(sg*DX,DY,0); return v.outputs['Value']
M=lambda op,x,y=None:math2(m,op,x,y); d1,d2=dist(-1),dist(1); wob=M('MULTIPLY',M('SUBTRACT',noise(m,1.6,4,.6),.5),.03)
a1=rng(m,M('SUBTRACT',V['f1'],d1),0,.5); a2=M('MULTIPLY',rng(m,M('SUBTRACT',V['f2'],d2),0,.5),rng(m,M('SUBTRACT',d2,V['tail']),0,.5))
co=M('COSINE',M('MULTIPLY',M('SUBTRACT',d1,d2),2*math.pi/LAM)); I=M('MULTIPLY',M('ADD',M('ADD',M('MULTIPLY',a1,a1),M('MULTIPLY',a2,a2)),M('MULTIPLY',M('MULTIPLY',a1,a2),M('MULTIPLY',co,2.))),.25)          # 1 in the roads, 0 between them, 1/4 with one door
br=M('POWER',M('MAXIMUM',rng(m,I,.10,1.),0.),.62)
cd=N(m,'ShaderNodeCameraData').outputs['View Distance']; foot=M('DIVIDE',V['px'],M('MULTIPLY',cd,cd)); fine=rng(m,foot,1.6,4.2)          # how many pixels lie between two lines: far away they melt into a tone
def ring(d,a_):
    u=M('DIVIDE',M('ADD',d,wob),LAM); cr=M('ADD',M('MULTIPLY',M('COSINE',M('MULTIPLY',M('SUBTRACT',u,V['ph']),2*math.pi)),.5),.5); cr=M('POWER',cr,1.6)          # the swell that runs
    q=M('PINGPONG',M('MULTIPLY',u,5.),.5); w=M('ADD',.045,M('MULTIPLY',cr,.33)); ln=rng(m,M('SUBTRACT',w,q),-.035,.035); flat=M('MULTIPLY',w,1.9); return M('MULTIPLY',M('ADD',M('MULTIPLY',ln,fine),M('MULTIPLY',flat,M('SUBTRACT',1.,fine))),a_)
g=M('MAXIMUM',ring(d1,a1),ring(d2,a2)); pul=M('MAXIMUM',*[rng(m,M('ABSOLUTE',M('SUBTRACT',d,V['pr'])),.55,.0,0.,1.) for d in(d1,d2)]); worn=rng(m,noise(m,26,5,.7),.36,.46,.45,1.); gold=M('MULTIPLY',M('MULTIPLY',g,worn),br); gold=M('MULTIPLY',M('MULTIPLY',gold,attr(m,'sh').outputs['Fac']),M('SUBTRACT',1.,M('MULTIPLY',V['q'],.75)))
tc=N(m,'ShaderNodeTexCoord'); mp=N(m,'ShaderNodeMapping'); link(m,tc.outputs['Object'],mp.inputs[0]); mp.inputs['Scale'].default_value=(.9,1.6,1); gt=img(m,TX+'goldworn.jpg','MIRROR',vec=mp.outputs[0])
lap=mix(m,rng(m,noise(m,5,8,.7),.3,.72),(.005,.014,.085),(.014,.045,.24)); lap=mix(m,rng(m,noise(m,40,3,.6),.70,.76),lap,(.30,.22,.08))
link(m,mix(m,gold,lap,mix(m,.5,sr((244,196,96)),gt.outputs[0])),b.inputs['Base Color']); link(m,M('MULTIPLY',gold,.5),b.inputs['Metallic']); link(m,rng(m,noise(m,9,5,.6),.3,.7,.13,.30),b.inputs['Roughness'])
# q: how far the engraved net melts into one tone of old gold
em=mix(m,g,(.010,.040,.22),mix(m,rng(m,noise(m,3,4,.6),.35,.65),(1.0,.50,.12),(1.0,.68,.26))); em=mix(m,V['q'],em,mix(m,rng(m,noise(m,2.2,5,.6),.3,.7),(.46,.205,.050),(.62,.32,.095))); link(m,em,b.inputs['Emission Color']); fall=rng(m,M('MINIMUM',d1,d2),.2,4.6,1.35,.52); lit=attr(m,'lit').outputs['Fac']; link(m,M('MULTIPLY',M('MULTIPLY',M('MULTIPLY',M('MULTIPLY',fall,br),lit),V['dim']),M('ADD',.80,M('MULTIPLY',pul,1.5))),b.inputs['Emission Strength']); bump(m,b,M('MULTIPLY',g,-1.),.25,.006)
GX,GY=np.meshgrid(np.arange(-5.6,5.61,.024),np.arange(-3.9,DY+.75,.024)); _i=np.arange(GX.size).reshape(GX.shape)
FL=mesh('floor',np.stack([GX,GY,0*GX],-1).reshape(-1,3),np.stack([_i[:-1,:-1],_i[:-1,1:],_i[1:,1:],_i[1:,:-1]],-1).reshape(-1,4),None,[m]); LIT=FL.data.attributes.new('lit','FLOAT','POINT'); FL.data.attributes.new('sh','FLOAT','POINT')
def swell(t,o):
    h,q=A.height(GX,GY,t,True); g_=A.lit(GX,GY,t,o); FL.data.attributes['sh'].data.foreach_set('value',np.clip(g_,.12,1).astype(np.float32).ravel()); FL.data.vertices.foreach_set('co',np.stack([GX,GY,h],-1).astype(np.float32).ravel()); FL.data.attributes['lit'].data.foreach_set('value',(np.clip(1+2.6*q*(1-.75*A.quiet(t)),.35,2.2)*g_).astype(np.float32).ravel()); FL.data.update()
# ------------------------------------------------ wall: the painted night of s39, two pointed doors in gold mouldings with beads
def arch(w,h,n=22): R=w*2.5; an=np.arccos((R-w)/R); th=np.linspace(0,an,n); L=np.stack([-w+R-R*np.cos(th),h+R*np.sin(th)],1); return np.concatenate([[[-w,0]],L,(L*[-1,1])[::-1][1:],[[w,0]]])
OUT_=arch(A.W,A.HD); w=A.W
mw,bw=mat('wall',.75,.15); t=img(mw,AS+'night.jpg','EXTEND'); link(mw,mix(mw,1.,t.outputs[0],(.8,.8,.85),'MULTIPLY'),bw.inputs['Base Color']); link(mw,t.outputs[0],bw.inputs['Emission Color']); wz=N(mw,'ShaderNodeSeparateXYZ'); link(mw,N(mw,'ShaderNodeNewGeometry').outputs['Position'],wz.inputs[0]); link(mw,rng(mw,wz.outputs[2],.2,3.4,.62,.16),bw.inputs['Emission Strength'])
outer=[(-9,-.08),(-DX-w,-.08)]+[(x-DX,z) for x,z in OUT_[1:-1]]+[(-DX+w,-.08),(DX-w,-.08)]+[(x+DX,z) for x,z in OUT_[1:-1]]+[(DX+w,-.08),(9,-.08),(9,7),(-9,7)]
tri=tessellate_polygon([[Vector((x,z,0)) for x,z in outer]]); mesh('wall',[(x,DY,z) for x,z in outer],[list(q) for q in tri],[((x+7.2)/14.4,(z-3.5)/6.075+1) for x,z in outer],[mw])
def goldm(n,met=.9,col=(236,180,84)): mg,bg=mat(n,.32,.5); gt=img(mg,TX+'goldworn.jpg','MIRROR',vec=N(mg,'ShaderNodeTexCoord').outputs['Object']); gt.projection='BOX'; link(mg,mix(mg,.6,sr(col),gt.outputs[0]),bg.inputs['Base Color']); bg.inputs['Metallic'].default_value=met; bump(mg,bg,noise(mg,18,5,.6),.3,.01); return mg
mg=goldm('gm',.8); mb=goldm('beads',.8,(250,200,110))
ml,bl=mat('light',1,0); el=N(ml,'ShaderNodeEmission'); gx=N(ml,'ShaderNodeSeparateXYZ'); link(ml,N(ml,'ShaderNodeTexCoord').outputs['Object'],gx.inputs[0]); cz=N(ml,'ShaderNodeCombineXYZ'); link(ml,gx.outputs[0],cz.inputs[0]); link(ml,gx.outputs[2],cz.inputs[1]); gl=img(ml,TX+'goldleaf.jpg','MIRROR',vec=cz.outputs[0]); link(ml,mix(ml,.5,mix(ml,rng(ml,gx.outputs[2],0,1.7),(1,.50,.10),(1,.84,.46)),mix(ml,1.,gl.outputs[0],(1.6,1.25,.7),'MULTIPLY')),el.inputs[0]); GLOW=el.inputs[1]; GCOL=N(ml,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY'); GCOL.inputs[0].default_value=0.; link(ml,el.inputs[0].links[0].from_socket,GCOL.inputs[6]); GCOL.inputs[7].default_value=(1.,.50,.16,1); link(ml,GCOL.outputs[2],el.inputs[0]); link(ml,el.outputs[0],ml.node_tree.nodes['Material Output'].inputs[0])
# door wings: the two halves of an old book cover
mwg,bwg=mat('wing',.5,.35); uvn=N(mwg,'ShaderNodeUVMap').outputs[0]; tw=img(mwg,AS+'wing.jpg','EXTEND',vec=uvn); gi=N(mwg,'ShaderNodeNewGeometry'); at_=attr(mwg,'inner').outputs['Fac']
gt2=img(mwg,TX+'goldleaf.jpg','MIRROR',vec=uvn); link(mwg,mix(mwg,at_,tw.outputs[0],mix(mwg,1.,tw.outputs[0],(.62,.50,.50),'MULTIPLY')),bwg.inputs['Base Color']); link(mwg,M_:=math2(mwg,'MULTIPLY',at_,.0),bwg.inputs['Metallic']); bwn=N(mwg,'ShaderNodeRGBToBW'); link(mwg,tw.outputs[0],bwn.inputs[0]); bump(mwg,bwg,bwn.outputs[0],.6,.01)
link(mwg,tw.outputs[0],bwg.inputs['Emission Color']); link(mwg,rng(mwg,at_,0,1,.30,.10),bwg.inputs['Emission Strength'])
WING={}; LAMP={}
sph=None
for sg in(-1,1):
    mesh('lt',[(sg*DX-.95,DY+.62,0),(sg*DX+.95,DY+.62,0),(sg*DX+.95,DY+.62,2.6),(sg*DX-.95,DY+.62,2.6)],[[0,1,2,3]],None,[ml])
    # the reveal: the thickness of the wall
    Q=np.array(OUT_); n=len(Q); RV=np.concatenate([np.c_[Q[:,0]+sg*DX,np.full(n,DY),Q[:,1]],np.c_[Q[:,0]+sg*DX,np.full(n,DY+.16),Q[:,1]]]); mesh('rev',RV,[[i,i+1,n+i+1,n+i] for i in range(n-1)],None,[mg])
    for k,(off,rad) in enumerate(((.012,.020),(.050,.012),(.115,.026))):
        cu=bpy.data.curves.new('mo','CURVE'); cu.dimensions='3D'; cu.bevel_depth=rad; cu.bevel_resolution=4; Ar=arch(w+off,A.HD); sp=cu.splines.new('POLY'); sp.points.add(len(Ar)-1)
        for p,(x,z) in zip(sp.points,Ar): p.co=(x+sg*DX,DY-.01-.02*(k==1),z,1)
        cu.materials.append(mg); o=bpy.data.objects.new('mo',cu); coll.objects.link(o)
    Ar=arch(w+.082,A.HD,60); q=np.r_[0,np.cumsum(np.hypot(*np.diff(Ar,axis=0).T))]
    for l in np.arange(.02,q[-1],.066):
        if sph is None: bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=.0155); sph=bpy.context.object.data; sph.materials.append(mb); sph.polygons.foreach_set('use_smooth',[True]*len(sph.polygons)); bpy.data.objects.remove(bpy.context.object)
        o=bpy.data.objects.new('bd',sph); coll.objects.link(o); o.location=(np.interp(l,q,Ar[:,0])+sg*DX,DY-.018,np.interp(l,q,Ar[:,1]))
    top=A.HD+math.sqrt((w*2.5)**2-(w*1.5)**2)
    for side in(-1,1):
        half=[(x,z) for x,z in OUT_ if x*side>=-1e-6]; half=half if side>0 else half; pts=[(x-side*w,z) for x,z in half]+[(-side*w,0.)]          # hinge at x=0
        if side<0: pts=[(x-side*w,z) for x,z in half]+[(-side*w,0.)]
        tr=[list(q) for q in tessellate_polygon([[Vector((x,z,0)) for x,z in pts]])]; VV=[(x,0,z) for x,z in pts]+[(x,.022,z) for x,z in pts]; n=len(pts); FF=tr+[[n+c for c in q] for q in tr]; UU=[(1-abs(x+side*w)/w,z/top) for x,z in pts]*2
        o=mesh('wing',VV,FF,UU,[mwg],smooth=False); at=o.data.attributes.new('inner','FLOAT','POINT'); at.data.foreach_set('value',np.r_[np.zeros(n),np.ones(n)].astype(np.float32)); edge=mesh('we',VV,[[i,(i+1)%n,n+(i+1)%n,n+i] for i in range(n)],None,[mg]); edge.parent=o
        o.location=(sg*DX+side*w,DY-.03,0); WING[sg,side]=o
    L=bpy.data.lights.new('door','AREA'); L.shape='RECTANGLE'; L.size=.66; L.size_y=1.5; L.color=(1,.74,.38); o=bpy.data.objects.new('door',L); coll.objects.link(o); aim(o,(sg*DX,DY+.10,.82),(sg*DX*.35,0,.30)); o.visible_camera=False; o.visible_glossy=False; LAMP[sg]=L
# ------------------------------------------------ figures, lines of light, lamps
FAT={'torso':(1.30,1.0),'hips':(1.18,1.0)}
FC=[('wonder','calm'),('curious','happy'),('shock','calm'),('calm','wonder','shock','curious','worry'),('shock','calm','worry'),('curious','happy'),('wonder','calm')]
F=[Fool(faces=FC[i],hands=(('open','relaxed','point'),('open','relaxed','point')),name=f'D{i}') for i in range(7)]
for f_ in F: f_.swell(FAT)
# lines of light: he, seen from the edge. A spindle that glows: core, halo that faces the lens, a lamp that lights the floor
mln,_=mat('line',1,0); e2=N(mln,'ShaderNodeEmission'); e2.inputs[0].default_value=(1,.72,.30,1); e2.inputs[1].default_value=5.; link(mln,e2.outputs[0],mln.node_tree.nodes['Material Output'].inputs[0])
mh,_=mat('halo',1,0); uv=N(mh,'ShaderNodeSeparateXYZ'); link(mh,N(mh,'ShaderNodeUVMap').outputs[0],uv.inputs[0]); H=lambda op,x,y=None:math2(mh,op,x,y)
hx=H('ABSOLUTE',H('SUBTRACT',uv.outputs[0],.5)); hw=H('MAXIMUM',H('SUBTRACT',1.,H('MULTIPLY',hx,2.)),0.); hz=H('MULTIPLY',rng(mh,uv.outputs[1],0,.06),rng(mh,uv.outputs[1],1.,.55)); he=N(mh,'ShaderNodeEmission'); he.inputs[0].default_value=(1,.50,.13,1); link(mh,H('MULTIPLY',H('MULTIPLY',H('POWER',hw,4.5),H('POWER',hz,1.7)),1.25),he.inputs[1]); ha=N(mh,'ShaderNodeAddShader'); link(mh,he.outputs[0],ha.inputs[0]); link(mh,N(mh,'ShaderNodeBsdfTransparent').outputs[0],ha.inputs[1]); link(mh,ha.outputs[0],mh.node_tree.nodes['Material Output'].inputs[0])
LN=[]
for i in range(10):
    zz=np.linspace(0,1.06,13); ww=.0105*np.clip((1.06-zz)/1.06+.02,0,1)**.45; V_=[(sx*w_,sy*w_,z_) for z_,w_ in zip(zz,ww) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]; o=mesh('ln',V_,[[k*4+j,k*4+(j+1)%4,k*4+4+(j+1)%4,k*4+4+j] for k in range(12) for j in range(4)],None,[mln],smooth=False)
    h=mesh('hl',[(-.2,0,-.02),(.2,0,-.02),(.2,0,1.3),(-.2,0,1.3)],[[0,1,2,3]],[(0,0),(1,0),(1,1),(0,1)],[mh],smooth=False); h.parent=o; h.visible_diffuse=False; h.visible_shadow=False; h.visible_glossy=False
    L=bpy.data.lights.new('ll','POINT'); L.shadow_soft_size=.05; L.color=(1,.70,.32); l=bpy.data.objects.new('ll',L); coll.objects.link(l); l.parent=o; l.location=(0,-.05,.22); LN.append((o,L))
SP=[]
for i in range(7):
    x,y=A.SPOT[i]; L=bpy.data.lights.new('sp','SPOT'); L.spot_size=math.radians(15); L.spot_blend=.6; L.shadow_soft_size=.06; L.color=(1,.88,.68); o=bpy.data.objects.new('sp',L); coll.objects.link(o); aim(o,(x-1.5,y-4.4,3.3),(x,y,.55)); o.scale=(.55,1,1); SP.append(L)
key=area((-2.2,-1.9,3.2),1.2,1,(0,1.0,.6),(.62,.74,1.)); key=key.data; fill=area((1.5,-6.5,3.),3.,1,(0,0,.4),(.55,.66,1.)).data
L=bpy.data.lights.new('him','SPOT'); L.spot_size=math.radians(30); L.spot_blend=.8; L.shadow_soft_size=.15; L.color=(.90,.94,1.); HIM=bpy.data.objects.new('him',L); coll.objects.link(HIM); aim(HIM,(-1.7,-2.2,2.5),(0,A.START[1],.70)); L=bpy.data.lights.new('backs','SPOT'); L.spot_size=math.radians(50); L.spot_blend=.8; L.shadow_soft_size=.2; L.color=(1.,.93,.82); BK=bpy.data.objects.new('backs',L); coll.objects.link(BK); aim(BK,(0,-1.6,2.6),(0,2.8,.5))
# what lights only the figures: the lamps in front, and the gold of the doors on their edges from behind
FIGS=bpy.data.collections.new('figs')
for f_ in F:
    for d_ in f_.M.values():
        for o_ in d_.values(): FIGS.objects.link(o_)
    FIGS.objects.link(f_.cord)
for o_ in list(coll.objects):
    if o_.type=='LIGHT' and o_.name.split('.')[0] in('sp','him','backs'): o_.light_linking.receiver_collection=FIGS
RIM={}
for sg in(-1,1):
    L=bpy.data.lights.new('rim','AREA'); L.shape='RECTANGLE'; L.size=.8; L.size_y=1.4; L.color=(1,.66,.28); o=bpy.data.objects.new('rim',L); coll.objects.link(o); aim(o,(sg*DX*1.15,DY-.25,1.75),(0,-.2,.6)); o.visible_camera=False; o.visible_glossy=False; o.light_linking.receiver_collection=FIGS; RIM[sg]=L
world((.05,.08,.18),.35); camo=camera((0,-5,2),(0,0,.5),40); last=[None]
def setup(f):
    t=f/24; n=f//3; o=A.act(n)
    for i,Fi in enumerate(F):
        q=o.get(i)
        if q is None:
            if last[0]!=n: Fi.place(0,0,0,z=-30)
            continue
        if last[0]!=n: Fi.face(q['face']); Fi.hand(*q['hands']); Fi.pose(q['pose'])
        Fi.place(q['x'],q['y'],q['turn'],z=float(A.height(q['x'],q['y'],t))-.003,thick=q['thick'])          # he stands on the swell like a cork
    ln=A.lines(t)
    for i,(l,lp) in enumerate(LN):
        if i<len(ln): x,y,v,wd,core=ln[i]; l.location=(x,y,float(A.height(x,y,t))); l.scale=(wd,1,max(.01,v)); l.hide_render=not core; lp.energy=9*v*min(1,wd) if y<DY-.2 else 0
        else: l.location=(0,0,-30); lp.energy=0
    last[0]=n; swell(t,o)
    c=A.cam(t); aim(camo,c[0],c[1]); camo.data.lens=c[2]
    L=A.light(t); d=A.doors(t); fl=A.flash(t); ga=A.gather(t); GLOW.default_value=1.3*(1-.74*ga); GCOL.inputs[0].default_value=min(1.,ga*1.2)
    for k in('f1','f2','tail','ph','pr'): V[k].default_value=L[k]
    V['dim'].default_value=A.calm(t); V['q'].default_value=A.quiet(t); V['px'].default_value=LAM/5*c[0][2]*W_*c[2]/36
    for sg,op in zip((-1,1),d):
        LAMP[sg].energy=46*op*(1-.7*ga)*(1+.8*fl); RIM[sg].energy=380*op*A.ease(t,2.9,3.6)*(1-.5*ga)
        for side in(-1,1): WING[sg,side].rotation_euler=(0,0,math.radians(side*138*op))
    for i,sp in enumerate(SP): lv=float(A.level(*A.SPOT[i],t))**.6 if t>4.6 else 0; sp.energy=[1450,1500,1450,1420,1050,900,900][i]*(1.3+.35*A.ease(t,6.1,6.5) if i==3 else 1.35-.35*A.ease(t,6.1,6.6))*(max(lv,.92*A.ease(t,5.2,5.6)) if i==3 else lv)*A.ease(t,4.75,5.)
    HIM.data.energy=520*(1-A.ease(t,3.1,3.6)); BK.data.energy=950*A.ease(t,3.1,3.4)*(1-A.ease(t,3.7,3.95)); key.energy=45*(1-A.ease(t,3.1,4.4)); fill.energy=45*A.ease(t,3.1,4.6)
def frames_():
    q=a[1] if len(a)>1 else 'all'
    if q=='all': return [f for st in(12,3,1) for f in range(0,216,st)]
    if '-' in q: x,_,st=q.partition(':'); u,v=x.split('-'); return range(int(u),int(v)+1,int(st or 1))
    return [int(x) for x in q.split(',')]
loop(0,setup,out,100,only=list(dict.fromkeys(frames_())))
