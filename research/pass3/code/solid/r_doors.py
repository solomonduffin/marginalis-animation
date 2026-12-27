"""two doors: rings of gold spread from two lit doors over a floor of lapis; where they strengthen each other he stands, seven times. r_doors.py out.png"""
import sys; sys.path[:0]=['out/check/solid']; from solidfool import *
out=sys.argv[sys.argv.index('--')+1]; s=start(1920,1080,int(os.environ.get('SPP','160')))
DX,DY,GAP=1.42,4.6,.53                          # doors at x=+-DX, y=DY; he stands on y=0, GAP apart
r=lambda x,y,sg:np.hypot(x-sg*DX,y-DY); lam=r(GAP,0,-1)-r(GAP,0,1)           # wave length that puts the bands exactly there
XS=[]
for k in range(-3,4):
    g=np.linspace(-4,4,80001); XS.append(g[np.argmin(abs(r(g,0,-1)-r(g,0,1)-k*lam))])
print('lambda',round(lam,3),'x',np.round(XS,2))
def dist(m,sg):
    g=N(m,'ShaderNodeNewGeometry'); v=N(m,'ShaderNodeVectorMath',operation='DISTANCE'); link(m,g.outputs['Position'],v.inputs[0]); v.inputs[1].default_value=(sg*DX,DY,0); return v.outputs['Value']
# floor: ground lapis, polished, with rings let in in gold
m,b=mat('floor',.5,.2); d1,d2=dist(m,-1),dist(m,1); tc=N(m,'ShaderNodeTexCoord'); wob=math2(m,'MULTIPLY',math2(m,'SUBTRACT',noise(m,1.6,4,.6),.5),.05*lam/.2)
def ring(d):
    """an engraver's wave: five thin lines to a wave, and they swell on its crest"""
    u=math2(m,'DIVIDE',math2(m,'ADD',d,wob),lam); q=math2(m,'PINGPONG',math2(m,'MULTIPLY',u,5.),.5); cr=math2(m,'ADD',math2(m,'MULTIPLY',math2(m,'COSINE',math2(m,'MULTIPLY',u,2*math.pi)),.5),.5); w=math2(m,'ADD',.035,math2(m,'MULTIPLY',math2(m,'POWER',cr,2.),.24)); return rng(m,math2(m,'SUBTRACT',w,q),-.03,.03)
half=math2(m,'COSINE',math2(m,'MULTIPLY',math2(m,'SUBTRACT',d1,d2),math.pi/lam)); I=math2(m,'MULTIPLY',half,half)         # 1 in the bands, 0 between them
Ic=rng(m,I,.30,.95); lw=.13
gold=math2(m,'MULTIPLY',math2(m,'MAXIMUM',ring(d1),ring(d2)),rng(m,noise(m,26,5,.7),.36,.46,.35,1.))
gs=N(m,'ShaderNodeSeparateXYZ'); gp=N(m,'ShaderNodeNewGeometry'); link(m,gp.outputs['Position'],gs.inputs[0]); far=rng(m,gs.outputs[1],1.6,4.2); gold=mix(m,far,gold,(.20,.20,.20))
t=img(m,'out/check/dim/s13bg.png','MIRROR',vec=None); mp=N(m,'ShaderNodeMapping'); link(m,tc.outputs['Object'],mp.inputs[0]); mp.inputs['Scale'].default_value=(.9,1.6,1); lap=mix(m,rng(m,noise(m,5,8,.7),.3,.72),(.006,.018,.115),(.016,.055,.30)); lap=mix(m,rng(m,noise(m,40,3,.6),.70,.76),lap,(.45,.33,.12)); gt=img(m,TX+'goldworn.jpg','MIRROR',vec=mp.outputs[0])
c=mix(m,math2(m,'MULTIPLY',gold,rng(m,Ic,0,1,.13,1.)),lap,mix(m,.5,sr((244,196,96)),gt.outputs[0])); link(m,c,b.inputs['Base Color']); link(m,math2(m,'MULTIPLY',gold,.55),b.inputs['Metallic']); link(m,rng(m,noise(m,9,5,.6),.3,.7,.42,.58),b.inputs['Roughness'])
em=mix(m,Ic,(0,0,0),mix(m,gold,(.012,.040,.20),(1.0,.58,.17))); link(m,em,b.inputs['Emission Color']); fall=math2(m,'MULTIPLY',rng(m,math2(m,'MINIMUM',d1,d2),.3,6.0,1.,.26),rng(m,far,0,1,1.,.55)); link(m,math2(m,'MULTIPLY',fall,.80),b.inputs['Emission Strength']); bump(m,b,math2(m,'MULTIPLY',gold,-1.),.35,.008)
mesh('floor',[(-9,-6,0),(9,-6,0),(9,DY,0),(-9,DY,0)],[[0,1,2,3]],None,[m])
# wall with two pointed doors cut out of it, gold mouldings
mw,b=mat('wall',.75,.2); t=img(mw,'out/check/dim/s13bg.png','MIRROR'); link(mw,mix(mw,1.,t.outputs[0],(.75,.75,.8),'MULTIPLY'),b.inputs['Base Color']); link(mw,t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.10
def arch(w,h,n=22):
    """pointed arch, from left foot over the point to right foot"""
    R=w*1.25*2; a=np.arccos((R-w)/R); th=np.linspace(0,a,n); L=np.stack([-w+R-R*np.cos(th),h+R*np.sin(th)],1); return np.concatenate([[[-w,0]],L,(L*[-1,1])[::-1][1:],[[w,0]]])
OUTL=arch(.27,.95); mg,bg=mat('gm',.3,.5); gt=img(mg,TX+'goldworn.jpg','MIRROR',vec=N(mg,'ShaderNodeTexCoord').outputs['Object']); link(mg,mix(mg,.6,sr((236,180,84)),gt.outputs[0]),bg.inputs['Base Color']); bg.inputs['Metallic'].default_value=.9; bump(mg,bg,noise(mg,18,5,.6),.3,.01)
import bmesh
from mathutils.geometry import tessellate_polygon
outer=[(-9,0),(-DX-.27,0)]+[(x-DX,z) for x,z in OUTL[1:-1]]+[(-DX+.27,0),(DX-.27,0)]+[(x+DX,z) for x,z in OUTL[1:-1]]+[(DX+.27,0),(9,0),(9,7),(-9,7)]
tri=tessellate_polygon([[Vector((x,z,0)) for x,z in outer]]); mesh('wall',[(x,DY,z) for x,z in outer],[list(q) for q in tri],[((x+9)/8.,z/4.5+.05) for x,z in outer],[mw])
ml,bl=mat('light',1,0); el=N(ml,'ShaderNodeEmission'); g_=N(ml,'ShaderNodeSeparateXYZ'); link(ml,N(ml,'ShaderNodeTexCoord').outputs['Object'],g_.inputs[0]); cz=N(ml,'ShaderNodeCombineXYZ'); link(ml,g_.outputs[0],cz.inputs[0]); link(ml,g_.outputs[2],cz.inputs[1]); gl=img(ml,TX+'goldleaf.jpg','MIRROR',vec=cz.outputs[0]); link(ml,mix(ml,.55,mix(ml,rng(ml,g_.outputs[2],0,1.5),(1,.50,.10),(1,.84,.46)),mix(ml,1.,gl.outputs[0],(1.6,1.25,.7),'MULTIPLY')),el.inputs[0]); el.inputs[1].default_value=1.25; link(ml,el.outputs[0],ml.node_tree.nodes['Material Output'].inputs[0])
for sg in(-1,1):
    q=[(x+sg*DX,DY+.22,z) for x,z in OUTL]; mesh('lt',q,[list(range(len(q)))],None,[ml])
    for k,(off,rad) in enumerate(((.0,.022),(.055,.014),(.10,.028))):
        cu=bpy.data.curves.new('mo','CURVE'); cu.dimensions='3D'; cu.bevel_depth=rad; cu.bevel_resolution=4; A=arch(.27+off,.95); sp=cu.splines.new('POLY'); sp.points.add(len(A)-1)
        for p,(x,z) in zip(sp.points,A): p.co=(x+sg*DX,DY-.01-.02*(k==1),z,1)
        cu.materials.append(mg); o=bpy.data.objects.new('mo',cu); s.collection.objects.link(o)
    area((sg*DX,DY-.05,.8),.5,13,(sg*DX*.6,0,.2),(1,.80,.46))
# seven of him
P=[('sad',dict(hips=(0,0,-20),torso=(0,34,0),head=(0,10,0),armL=(10,30,0),foreL=(-26,80,0),armR=(-10,-20,0),foreR=(0,10,0),legL=(-3,14,0),shinL=(0,-14,0),legR=(3,-6,0),tasL=6,tasR=6,crest=18),('relaxed','relaxed')),
 ('happy',dict(hips=(0,0,-14),torso=(2,24,0),head=(0,2,-10),armL=(14,20,0),foreL=(-30,88,0),armR=(-30,-6,0),foreR=(-10,20,0),legL=(-5,0,0),legR=(5,10,0),shinR=(0,-14,0),tasL=8,tasR=-4,crest=10),('relaxed','open')),
 ('look',dict(hips=(1,0,-8),torso=(4,4,0),head=(-4,-2,-18),armL=(12,10,0),foreL=(0,40,0),armR=(-20,36,0),foreR=(20,96,0),legL=(-5,5,0),legR=(6,-3,0),tasL=8,tasR=6,crest=-6),('relaxed','open')),
 ('shock',dict(hips=(-2,0,0),torso=(2,-5,0),head=(-4,-8,2),armL=(34,16,0),foreL=(22,44,0),handL=(0,0,60),armR=(-30,24,0),foreR=(-8,70,0),handR=(0,0,-60),legL=(-6,6,0),shinL=(0,-10,0),legR=(6,-2,0),tasL=18,tasR=-18,crest=-8),('open','open')),
 ('curious',dict(hips=(-1,0,8),torso=(-4,4,0),head=(8,0,18),armL=(20,36,0),foreL=(-20,96,0),armR=(-12,10,0),foreR=(0,40,0),legL=(-6,-3,0),legR=(5,5,0),tasL=-6,tasR=-8,crest=-6),('open','relaxed')),
 ('laugh',dict(hips=(0,0,14),torso=(-2,24,0),head=(0,2,10),armL=(30,-6,0),foreL=(10,20,0),armR=(-14,20,0),foreR=(30,88,0),legL=(-5,10,0),shinL=(0,-14,0),legR=(5,0,0),tasL=4,tasR=-8,crest=10),('open','relaxed')),
 ('calm',dict(hips=(0,0,20),torso=(0,34,0),head=(0,10,0),armL=(10,-20,0),foreL=(0,10,0),armR=(-10,30,0),foreR=(26,80,0),legL=(-3,-6,0),legR=(3,14,0),shinR=(0,-14,0),tasL=-6,tasR=-6,crest=18),('relaxed','relaxed'))]
for i,(f,p,h) in enumerate(P):
    x=XS[i]; F=Fool(faces=(f,),hands=((h[0],),(h[1],)),name=f'D{i}'); F.pose(p); k=i-3; F.place(x,0,-k*9)
    e=[.62,.85,1.1,1.5,1.1,.85,.62][i]                # each band is a sheet of light: narrow, from the front and above
    L=bpy.data.lights.new('sp','SPOT'); L.energy=1150*e; L.spot_size=math.radians(12.5); L.spot_blend=.55; L.shadow_soft_size=.05; L.color=(1,.90,.72); o=bpy.data.objects.new('sp',L); s.collection.objects.link(o); q=Vector((x-1.1,-4.6,3.1)); o.location=q; o.rotation_euler=(Vector((x,0,.52))-q).to_track_quat('-Z','Y').to_euler(); o.scale=(.46,1,1)
world((.05,.08,.18),.35)
camera((0,-5.2,2.05),(0,.75,.60),45.5); shoot(out)
