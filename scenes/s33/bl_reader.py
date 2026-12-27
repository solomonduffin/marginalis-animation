"""python tools/blend.py "reader still" scenes/s33/bl_reader.py DESIGN still NAME T [w samples]   |   DESIGN seq OUTDIR a b [w samples]
DESIGN = module name of the choreography: leaves(t) -> list of dict(c=centre, B=3x3 basis, h=height, k=knot 0..2, a=picture, b=picture, m=mix 0..1, bend=.., th=..)"""
import sys,os,importlib; sys.path[:0]=['tools','kit','scenes/s33']; import bpy,math,numpy as np,mathutils; from blend_common import *
A=sys.argv[sys.argv.index('--')+1:]; D=importlib.import_module(A[0]); W='assets/plates/s33/w/'; bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
still=A[1] in('still','list'); w=int(A[4 if still else 5]) if len(A)>(4 if still else 5) else 9999; spp=int(A[5 if still else 6]) if len(A)>(5 if still else 6) else 99
from quality import cap; w,h_,spp=cap(min(w,1920),min(w,1920)*9//16,spp); gpu(s,spp,w,h_,adaptive=.03); s.cycles.max_bounces=5; s.cycles.transparent_max_bounces=48; s.render.image_settings.color_mode='RGBA'; s.render.film_transparent=True
img=lambda f,c='Non-Color':(lambda i:(setattr(i.colorspace_settings,'name',c),i)[1])(bpy.data.images.load(os.path.abspath(f),check_existing=True))
NX,NY,NP=15,20,14
def haze(N,L,sh):
    "what is far takes the colour of the air: the row stands behind the leaf that acts"
    cd=N.new('ShaderNodeCameraData'); mr=N.new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'
    for i,v in((1,36.),(2,96.),(3,0.),(4,.62)): mr.inputs[i].default_value=v
    L.new(cd.outputs['View Z Depth'],mr.inputs[0]); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(.16,.33,.52,1); m=N.new('ShaderNodeMixShader'); L.new(mr.outputs[0],m.inputs[0]); L.new(sh,m.inputs[1]); L.new(e.outputs[0],m.inputs[2]); return m.outputs[0]
def niello(k):
    m=bpy.data.materials.new('niello'); m.use_nodes=True; N,L=m.node_tree.nodes,m.node_tree.links; b=N['Principled BSDF']
    def M(op,a,b_=None,c=None):
        n=N.new('ShaderNodeMath'); n.operation=op
        for i,x in enumerate((a,b_,c)):
            if x is None: continue
            if isinstance(x,(int,float)): n.inputs[i].default_value=x
            else: L.new(x,n.inputs[i])
        return n.outputs[0]
    uv=N.new('ShaderNodeUVMap').outputs[0]
    def T(f,vec=uv,interp='Linear'): t=N.new('ShaderNodeTexImage'); t.image=img(f); t.interpolation=interp; t.extension='CLIP'; L.new(vec,t.inputs[0]); return t.outputs[0]
    att=lambda n:(lambda q:(setattr(q,'attribute_type','OBJECT'),setattr(q,'attribute_name',n),q.outputs['Fac'])[2])(N.new('ShaderNodeAttribute'))
    gold=T(W+f'gold{k}.png'); shape=T(W+'shape.png')
    sp=N.new('ShaderNodeSeparateXYZ'); L.new(uv,sp.inputs[0]); U,V=sp.outputs[0],sp.outputs[1]
    x=M('MULTIPLY',M('DIVIDE',M('SUBTRACT',U,.105),.79),NX); y=M('MULTIPLY',M('DIVIDE',M('SUBTRACT',V,.075),.4213),NY)          # square cells: .79*1024/15 = 53.9 px, .4213*2560/20 = 53.9 px
    inside=M('MULTIPLY',M('MULTIPLY',M('GREATER_THAN',x,0.),M('LESS_THAN',x,float(NX))),M('MULTIPLY',M('GREATER_THAN',y,0.),M('LESS_THAN',y,float(NY))))
    du,dv=M('SUBTRACT',M('FRACT',x),.5),M('SUBTRACT',M('FRACT',y),.5); d=M('SQRT',M('ADD',M('MULTIPLY',du,du),M('MULTIPLY',dv,dv))); cx,cy=M('ADD',M('FLOOR',x),.5),M('DIVIDE',M('ADD',M('FLOOR',y),.5),float(NY))
    def P(n): c=N.new('ShaderNodeCombineXYZ'); L.new(M('DIVIDE',M('ADD',cx,M('MULTIPLY',att(n),float(NX))),float(NX*NP)),c.inputs[0]); L.new(cy,c.inputs[1]); return T(W+'atlas.png',c.outputs[0],'Closest')
    mx=att('m'); row=M('SUBTRACT',M('MULTIPLY',mx,1.6),M('MULTIPLY',cy,.6)); row=M('MINIMUM',M('MAXIMUM',row,0.),1.)            # a new picture comes in row by row, from below
    v=M('ADD',M('MULTIPLY',P('a'),M('SUBTRACT',1.,row)),M('MULTIPLY',P('b'),row)); R=M('MULTIPLY',M('POWER',v,.6),.43); big=M('GREATER_THAN',R,.10)
    hole=M('MULTIPLY',M('MULTIPLY',M('LESS_THAN',d,R),big),inside); rim=M('MULTIPLY',M('MULTIPLY',M('LESS_THAN',d,M('ADD',R,.075)),big),inside); dot=M('MULTIPLY',M('MULTIPLY',M('LESS_THAN',d,.055),M('SUBTRACT',1.,big)),inside)
    g=M('MAXIMUM',M('MAXIMUM',gold,rim),dot)
    lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.3; cr=N.new('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position=.5; e[0].color=(.008,.007,.012,1); e[1].position=1.; e[1].color=(.06,.24,.36,1); q=e.new(.82); q.color=(.055,.022,.13,1); L.new(lw.outputs['Facing'],cr.inputs[0])
    b.inputs['Roughness'].default_value=.34; b.inputs['Specular IOR Level'].default_value=.32; L.new(cr.outputs[0],b.inputs['Base Color'])
    G=N.new('ShaderNodeBsdfPrincipled'); G.inputs['Base Color'].default_value=(.90,.56,.16,1); G.inputs['Metallic'].default_value=1; G.inputs['Roughness'].default_value=.34; G.inputs['Emission Color'].default_value=(.95,.56,.16,1); G.inputs['Emission Strength'].default_value=.22
    a=N.new('ShaderNodeMixShader'); L.new(g,a.inputs[0]); L.new(b.outputs[0],a.inputs[1]); L.new(G.outputs[0],a.inputs[2])
    op=M('MULTIPLY',shape,M('SUBTRACT',1.,hole)); tr=N.new('ShaderNodeBsdfTransparent'); z=N.new('ShaderNodeMixShader'); L.new(op,z.inputs[0]); L.new(tr.outputs[0],z.inputs[1]); L.new(haze(N,L,a.outputs[0]),z.inputs[2]); L.new(z.outputs[0],N['Material Output'].inputs[0]); return m
def dmat(k):
    m=niello(k).copy(); N,L=m.node_tree.nodes,m.node_tree.links; ims=[n for n in N if n.type=='TEX_IMAGE']; d=N.new('ShaderNodeTexImage'); d.image=img(W+f'disc{k}.png'); uv=[n for n in N if n.type=='UVMAP'][0]; L.new(uv.outputs[0],d.inputs[0]); sp=N.new('ShaderNodeSeparateColor'); L.new(d.outputs[0],sp.inputs[0]); mix=[n for n in N if n.type=='MIX_SHADER']
    for x in mix: L.new(sp.outputs[1 if any(l.from_node.type=='BSDF_TRANSPARENT' for l in x.inputs[1].links) else 0],x.inputs[0])
    return m
def goldm():
    m=bpy.data.materials.new('gold'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.90,.56,.16,1); b.inputs['Metallic'].default_value=1; b.inputs['Roughness'].default_value=.3; b.inputs['Emission Color'].default_value=(.95,.56,.16,1); b.inputs['Emission Strength'].default_value=.35; N,L=m.node_tree.nodes,m.node_tree.links; L.new(haze(N,L,b.outputs[0]),N['Material Output'].inputs[0]); return m
MAT=[niello(k) for k in(1,2,5)]; GO=goldm()
hw=lambda v:.5-.050*math.sin(math.pi*v)
def shape(nu=13,nv=33):
    """unit leaf: x -.2...2, y -.5...5 (long), z 0 +-.5 = thickness. Returns verts, faces, uv, material index"""
    V=[];UV=[]
    for z in(-.5,.5):
        for j in range(nv):
            v=j/(nv-1)
            for i in range(nu):
                q=i/(nu-1); u=.5+(q-.5)*2*hw(v); e=.016*math.sin(math.pi*q); vv=e+v*(1-2*e); V.append(((u-.5)/2.5,vv-.5,z)); UV.append((u,vv))
    n=nu*nv; F=[];MI=[]
    for j in range(nv-1):
        for i in range(nu-1): a=j*nu+i; F.append((a+1,a,a+nu,a+nu+1)); MI.append(0); F.append((n+a,n+a+1,n+a+nu+1,n+a+nu)); MI.append(0)
    ring=[i for i in range(nu)]+[j*nu+nu-1 for j in range(1,nv)]+[(nv-1)*nu+i for i in range(nu-2,-1,-1)]+[j*nu for j in range(nv-2,0,-1)]
    for a,b in zip(ring,ring[1:]+ring[:1]): F.append((a,b,n+b,n+a)); MI.append(1)
    return np.array(V),F,np.array(UV),MI
V0,F0,UV0,MI0=shape()
def mesh(k):
    me=bpy.data.meshes.new('leaf'); me.from_pydata(V0.tolist(),[],F0); me.materials.append(MAT[k]); me.materials.append(GO); me.polygons.foreach_set('material_index',MI0); l=me.uv_layers.new(name='UVMap'); idx=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',idx); l.data.foreach_set('uv',UV0[idx].astype('f4').ravel()); me.update(); return me
FLAT=[mesh(k) for k in range(3)]; O=[]
def dmesh(k,n=128,ri=.22):
    V=[];F=[];U=[];MI=[]
    for z in(-.5,.5):
        for r in(ri,1.):
            for i in range(n): a=2*math.pi*i/n; V.append((r*math.cos(a),r*math.sin(a),z)); U.append((.5+.4969*r*math.cos(a),.5+.4969*r*math.sin(a)))
    for i in range(n):
        j=(i+1)%n; F+=[(i,n+i,n+j,j),(2*n+j,3*n+j,3*n+i,2*n+i),(n+i,3*n+i,3*n+j,n+j),(2*n+i,i,j,2*n+j)]; MI+=[0,0,1,1]
    me=bpy.data.meshes.new('disc'); me.from_pydata(V,[],F); me.materials.append(dmat((1,2,5)[k])); me.materials.append(GO); me.polygons.foreach_set('material_index',MI); l=me.uv_layers.new(name='UVMap'); idx=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',idx); l.data.foreach_set('uv',np.array(U)[idx].astype('f4').ravel()); me.update(); return me
DISC=[dmesh(k) for k in range(3)] if getattr(D,'DISCS',0) else []
def place(t):
    Ls=D.leaves(t); x_,y_,z_=D.cam(t) if hasattr(D,'cam') else (0.,0.,1.); c.lens=50*z_; c.shift_x=z_*x_/1920.; c.shift_y=-z_*y_/1920.
    while len(O)<len(Ls): i=len(O); o=bpy.data.objects.new(f'l{i}',FLAT[0]); s.collection.objects.link(o); O.append(o); [o.__setitem__(q,0.) for q in 'abm']
    for i,o in enumerate(O):
        if i>=len(Ls): o.hide_render=True; continue
        q=Ls[i]; o.hide_render=False; bend=q.get('bend',0.); h=q.get('h',D.H); th=q.get('th',.02)
        if 'disc' in q: o.data=DISC[q['disc']]; sz=th/h
        elif abs(bend)>.004:
            if o.data in FLAT: o.data=mesh(q['k'])
            P=V0.copy(); y=P[:,1]+.5; a=bend*(1-y)**2; P[:,2]=P[:,2]*th/h+a*.5; P[:,1]-=np.sign(1.)*a*a*.18; o.data.vertices.foreach_set('co',P.astype('f4').ravel()); o.data.update(); sz=1.     # the free end swings after, like paper
        else:
            if o.data not in FLAT or o.data!=FLAT[q['k']]: o.data=FLAT[q['k']]
            sz=th/h
        M=np.eye(4); M[:3,:3]=q['B']*np.array([h,h,h*sz])[None]; M[:3,3]=q['c']; o.matrix_world=mathutils.Matrix(M.tolist())
        for n in 'abm': o[n]=float(q.get(n,0))
        o.update_tag()
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); s.collection.objects.link(co); c.lens=50; c.sensor_width=36; c.clip_end=5000; co.rotation_euler=(math.pi/2,0,0); s.camera=co
wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; N,L=wd.node_tree.nodes,wd.node_tree.links; t_=N.new('ShaderNodeTexEnvironment'); t_.image=img(W+'env.jpg','sRGB'); L.new(t_.outputs[0],N['Background'].inputs[0]); lp=N.new('ShaderNodeLightPath'); mr=N.new('ShaderNodeMapRange'); mr.inputs[3].default_value=1.; mr.inputs[4].default_value=.42; L.new(lp.outputs['Is Glossy Ray'],mr.inputs[0]); L.new(mr.outputs[0],N['Background'].inputs[1])
def sun(d,e,c_=(1,.95,.86),ang=3.):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.angle=math.radians(ang); l.color=c_; o=bpy.data.objects.new('s',l); s.collection.objects.link(o); o.rotation_euler=(-mathutils.Vector(d)).to_track_quat('-Z','Y').to_euler()
sun((-.6,-.9,.7),3.4); sun((.7,-.6,.3),.9,(.7,.8,1.))
if A[1]=='list':
    os.makedirs(A[2],exist_ok=True)
    for f in A[3].split(','): s.frame_set(int(f)); place(int(f)/24.); s.render.filepath=os.path.abspath(f'{A[2]}/{int(f):05d}.png'); t_0=__import__('time').time(); bpy.ops.render.render(write_still=True); print('FRAME',f,round(__import__('time').time()-t_0,2))
    sys.stdout.flush(); os._exit(0)
if still:
    place(float(A[3])); s.render.filepath=os.path.abspath(W+A[2]+'.png'); bpy.ops.render.render(write_still=True); print('DONE'); sys.stdout.flush()
else:
    bpy.app.handlers.frame_change_pre.append(lambda sc,*a:place(sc.frame_current/24.)); frames(s,A[2],int(A[3]),int(A[4]),chunk_s=100)
