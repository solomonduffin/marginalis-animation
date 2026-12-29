"""s37 in Blender: python tools/blend.py "s37 solid" scenes/s37/r37.py out/frames3d/s37 [first-last[:step] | list of frames]   film frames 0..371 (24 a second); a frame that shows the same as the one before is not rendered but noted in same.json (made by plan.py)
TEST=1: a quarter of the pixels, 24 samples"""
import sys; sys.path[:0]=['scenes/s37','scenes/s37/rig','kit']; from solidfool import *; import act37 as A
from page37c import *
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; W,H,SPP=cap(1920,1080,160)

if os.environ.get('TEST'): W,H,SPP=640,360,24
s=start(W,H,SPP); s.cycles.adaptive_threshold=.03
if os.environ.get('CPU'):          # poses only, on the processor: python -m kit.gpuq cpu "s37 poses" -- BLENDER -b --factory-startup -P scenes/s37/r37.py -- OUT LIST
    s.cycles.device='CPU'; s.cycles.denoising_use_gpu=False; s.render.threads_mode='FIXED'; s.render.threads=10; s.cycles.samples=8; k_=int(os.environ.get('CPUW','512')); s.render.resolution_x,s.render.resolution_y=k_,round(k_*9/16)
def room():
    m,b=mat('page',.86,.08); up=N(m,'ShaderNodeUVMap'); up.uv_map='UVMap'; uu=N(m,'ShaderNodeUVMap'); uu.uv_map='unroll'; t1=img(m,PG+'page.jpg','MIRROR',vec=up.outputs[0]); t2=img(m,PG+'page_flat.jpg','MIRROR',vec=uu.outputs[0]); pv=N(m,'ShaderNodeValue'); pv.outputs[0].default_value=1.; c=mix(m,.5,t2.outputs[0],t1.outputs[0]); link(m,pv.outputs[0],c.node.inputs[0])
    h=img(m,PG+'hole.png','EXTEND','Non-Color',vec=uu.outputs[0]); sp=N(m,'ShaderNodeSeparateColor'); link(m,h.outputs[0],sp.inputs[0]); hv=N(m,'ShaderNodeValue'); hv.outputs[0].default_value=0.
    wall=rng(m,N(m,'ShaderNodeNewGeometry').outputs['Position'],0,1); gp=N(m,'ShaderNodeSeparateXYZ'); link(m,N(m,'ShaderNodeNewGeometry').outputs['Position'],gp.inputs[0]); on=math2(m,'MULTIPLY',hv.outputs[0],rng(m,gp.outputs[2],.004,.006)); rim=math2(m,'MULTIPLY',sp.outputs[0],math2(m,'MULTIPLY',on,.5)); sh=math2(m,'MULTIPLY',math2(m,'MULTIPLY',sp.outputs[1],on),.0)
    fi=noise(m,1,3,.6,vec=vec(m,(330,330,330))); fb=noise(m,1,2,.5,vec=vec(m,(60,60,520))); c=mix(m,1.,c,mix(m,math2(m,'ADD',math2(m,'MULTIPLY',fi,.6),math2(m,'MULTIPLY',fb,.4)),(.80,.80,.79),(1.20,1.20,1.21)),'MULTIPLY'); c=mix(m,1.,c,(GAIN,GAIN*1.10,GAIN*1.27),'MULTIPLY'); c=mix(m,sh,c,(.16,.09,.05)); c=mix(m,rim,c,(.90,.80,.60)); link(m,c,b.inputs['Base Color']); al=math2(m,'SUBTRACT',1.,math2(m,'MULTIPLY',on,math2(m,'SUBTRACT',1.,h.outputs[1]))); link(m,al,b.inputs['Alpha'])
    bump(m,b,math2(m,'ADD',math2(m,'MULTIPLY',fi,.35),math2(m,'MULTIPLY',rim,1.2)),.12,.004)
    # profile: wall, a small round, floor
    R=.05; prof=[(WY,z,z) for z in np.linspace(2.05,R,70)]; L=0
    for q in np.linspace(0,1,14)[1:]: th=q*math.pi/2; prof.append((WY-R+R*math.cos(th),R-R*math.sin(th),R-R*th))
    y0=WY-R; z0=R-R*math.pi/2; prof+=[(y,0.,z0-(y0-y)) for y in y0-np.geomspace(.01,7.2,150)]
    X=np.linspace(-2.6,7.0,111); V=[];U1=[];U2=[]
    for y,z,arc in prof:
        for x in X: k=(DA+WY)/max(.4,DA+y); V.append((x,y,z)); xp,zp=x*k,ZA+(z-ZA)*k; U1.append((.5+xp*PU/PW,.5+(zp-ZA)*PU/PH)); U2.append((.5+x*PU/PW,.5+(arc-ZA)*PU/PH))
    n,q=len(prof),len(X); ii=np.arange(n*q).reshape(n,q); F=np.stack([ii[:-1,:-1].ravel(),ii[1:,:-1].ravel(),ii[1:,1:].ravel(),ii[:-1,1:].ravel()],1); o=mesh('page',np.array(V),F,np.array(U1),[m]); u=o.data.uv_layers.new(name='unroll'); u.data.foreach_set('uv',np.array(U2,np.float32)[F.ravel()].ravel()); o.data.uv_layers['UVMap'].active_render=True
    md,b=mat('dark',.9,0); b.inputs['Base Color'].default_value=(.012,.008,.020,1); mesh('dark',[(-2.6,WY+.45,-.4),(9.0,WY+.45,-.4),(9.0,WY+.45,2.2),(-2.6,WY+.45,2.2)],[[0,1,2,3]],None,[md]); return pv.outputs[0],hv.outputs[0]
PROJ,HOLE=room()
def edge():
    """the torn edge of the hole: a real lip of parchment, curled a little towards us, with the thickness of the sheet behind it (edge.npz from hole37.py)"""
    z=np.load(PG+'edge.npz'); m,b=mat('edge',.9,.05); fi=noise(m,1,4,.65,vec=vec(m,(260,260,260))); link(m,mix(m,fi,(.60,.46,.29),(.90,.79,.60)),b.inputs['Base Color']); bump(m,b,fi,.5,.003); return mesh('edge',z['V'],z['F'],None,[m])
EDGE=edge()
F_=sorted({b[2] for b in A.B+A.B2}|{'curious','happy'}); F=Fool(faces=F_,hands=(('open','relaxed','fist'),('open','relaxed','point')))
def sun(d,e,col,ang): L=bpy.data.lights.new('sun','SUN'); L.energy=e; L.color=col; L.angle=math.radians(ang); o=bpy.data.objects.new('sun',L); bpy.context.scene.collection.objects.link(o); aim(o,(0,0,0),d); return o
sun((.84,.60,-.70),SUN,(1,.93,.80),3.); fill=area((3.2,-3.0,1.0),2.2,FILL,(1.2,0,.5),(.64,.76,1)); top=area((.4,.05,2.3),.5,RIML,(1.2,-.1,.7),(1,.9,.72)); world((.66,.68,.72),AMB)
cm=camera((0,-DA,ZA),(0,0,ZA),64)
def lift(t):
    h=A.hipz(t)
    if h: M=F.root.matrix_world.copy(); M.translation.z+=h-F.E['hips'].matrix_world.translation.z; F.root.matrix_world=M; bpy.context.view_layer.update()
def setup(i):
    t=i/24.; P,f,l,r,(x,y,tn),sw=A.act(max(t,A.T3D)); F.face(f); F.hand(l,r); F.pose(P); F.swell(sw); F.place(x,y,tn); lift(t); e,to=A.cam(t); aim(cm,e,to); PROJ.default_value=1. if t<8.9 else 0.; EDGE.hide_render=t<HOLE_ON; HOLE.default_value=1. if t>=HOLE_ON else 0.
    empty=i==78 or bool(os.environ.get('EMPTY')); F.cord.hide_render=empty          # 78 is the room without him; every other picture has to bring all of him back
    for j,d in F.M.items():
        for k,o in d.items():
            if empty: o.hide_render=True
            elif j not in('head','handL','handR'): o.hide_render=False
    F.M['hips']['breech'].hide_render=empty or not A.BREECH[0]<=t<A.BREECH[1]
    for j in BALL: bpy.data.objects['Fball'+j].hide_render=empty
L=None
if len(a)>1:
    if '-' in a[1]: q,_,st=a[1].partition(':'); lo,hi=map(int,q.split('-')); L=list(range(lo,hi+1,int(st or 1)))
    elif a[1] in('render','poses'): import json; L=json.load(open('scenes/s37/plan.json'))[a[1]]
    else: L=[int(x) for x in a[1].split(',')]
loop(372,setup,out,115,L)
