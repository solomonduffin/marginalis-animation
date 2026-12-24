"""The Geometer: character design by the director. Import in Blender: from geometer import Geometer
G=Geometer(scene); G.pose(t, open=0..1, look=(x,y), tilt=deg, reach=0..1, lid=0..1)  -> sets all meshes. Smooth 24, never stepped.
Six wings of Dini and Kuen surfaces, one eye, a helical body, hands of pseudospheres, a ring halo with small solids. Units: eye radius 1, whole being about 16 wide."""
import sys; sys.path[:0]=['tools']; import bpy,math,numpy as np,mathutils; from mathforms import *
def plaster(name='plaster',lines=(48,24),line=.5,col=(.82,.80,.75),width=.035,rough=.6):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']; b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=.35
    uv=n.new('ShaderNodeUVMap'); sep=n.new('ShaderNodeSeparateXYZ'); l.new(uv.outputs[0],sep.inputs[0]); outs=[]
    for i,k in enumerate(lines):
        a=n.new('ShaderNodeMath'); a.operation='MULTIPLY'; a.inputs[1].default_value=k; l.new(sep.outputs[i],a.inputs[0]); f=n.new('ShaderNodeMath'); f.operation='PINGPONG'; f.inputs[1].default_value=.5; l.new(a.outputs[0],f.inputs[0]); c=n.new('ShaderNodeMapRange'); c.inputs[1].default_value=0; c.inputs[2].default_value=width; c.inputs[3].default_value=1; c.inputs[4].default_value=0; l.new(f.outputs[0],c.inputs[0]); outs.append(c.outputs[0])
    mx=n.new('ShaderNodeMath'); mx.operation='MAXIMUM'; l.new(outs[0],mx.inputs[0]); l.new(outs[1],mx.inputs[1]); mix=n.new('ShaderNodeMix'); mix.data_type='RGBA'; mix.inputs[6].default_value=(*col,1); mix.inputs[7].default_value=(*[v*(1-line) for v in col],1); l.new(mx.outputs[0],mix.inputs[0]); l.new(mix.outputs[2],b.inputs['Base Color']); bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.22; bp.invert=True; l.new(mx.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal']); return m
def emit(name,col,e):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; n.remove(n['Principled BSDF']); q=n.new('ShaderNodeEmission'); q.inputs[0].default_value=(*col,1); q.inputs[1].default_value=e; m.node_tree.links.new(q.outputs[0],n['Material Output'].inputs[0]); return m
def rot(ax,a):
    c,s=math.cos(a),math.sin(a); return np.array(dict(x=[[1,0,0],[0,c,-s],[0,s,c]],y=[[c,0,s],[0,1,0],[-s,0,c]],z=[[c,-s,0],[s,c,0],[0,0,1]])[ax])
def wing(nu,nv,curl=0.,flare=1.,L=7.,tw=1.,ph=0.):
    """a twisted ruled horn growing along +x from the origin: Dini's surface laid on its side, opening outward"""
    u,v=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv),indexing='ij'); a=-.35+u*(2*np.pi*1.25)+ph; s=v; r=(.10+1.55*flare*s**2.3)*(1-.10*u); x=L*s**.80*(1-.20*u*(s**1.5)); y=r*np.cos(a+tw*s*1.6); z=r*np.sin(a+tw*s*1.6)+.9*curl*s**2*L*.35; return np.stack([x,y,z],-1)
class Geometer:
    def __init__(s,sc,NU=260,NV=180):
        s.sc=sc; s.nu,s.nv=NU,NV; s.root=bpy.data.objects.new('geometer',None); sc.collection.objects.link(s.root); s.M=plaster(lines=(40,26)); s.Me=plaster('eye',lines=(72,30),line=.55,width=.05); s.parts={}
        for i in range(6): s.add(f'wing{i}',s.M)
        s.add('body',s.M); s.add('collar',s.M)
        for h in 'LR':
            for i in range(5): s.add(f'f{h}{i}',s.M)
        s.eye=s.add('eye',s.Me); s.base_eye=form('sphere',NU,NV)
        def tor(R,r,mat,n): bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=256,minor_segments=16); o=bpy.context.object; o.name=n; o.data.materials.append(mat); o.parent=s.root; [setattr(p,'use_smooth',True) for p in o.data.polygons]; return o
        s.light=emit('ring',(1,.93,.78),7.); s.black=bpy.data.materials.new('pupil'); s.black.use_nodes=True; b=s.black.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Roughness'].default_value=.04
        s.iris=tor(.50,.014,s.light,'iris'); s.halo=tor(4.9,.028,s.M,'halo'); s.halo2=tor(5.25,.012,s.light,'halo2')
        bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=48,radius=.485); s.pupil=bpy.context.object; s.pupil.data.materials.append(s.black); s.pupil.parent=s.root; [setattr(p,'use_smooth',True) for p in s.pupil.data.polygons]
        s.sol=[]
        for i in range(10):
            f=[bpy.ops.mesh.primitive_ico_sphere_add,bpy.ops.mesh.primitive_cube_add][i%2]; f(**(dict(subdivisions=1,radius=.17) if i%2==0 else dict(size=.24))); o=bpy.context.object; o.data.materials.append(s.M); o.parent=s.root; s.sol.append(o)
    def add(s,n,mat): me=grid_mesh(n,s.nu,s.nv); me.materials.append(mat); o=bpy.data.objects.new(n,me); s.sc.collection.objects.link(o); o.parent=s.root; s.parts[n]=o; return o
    def pose(s,t,open=1.,look=(0,0),tilt=0.,reach=0.,lid=0.,breathe=1.):
        """camera looks along +y; x right, z up"""
        nu,nv=s.nu,s.nv; W=[(62,1.0,1.02,.55),(118,1.0,1.02,.55),(8,1.12,1.0,.3),(172,1.12,1.0,.3),(-46,.92,.92,-.35),(226,.92,.92,-.35)]
        for i,(ang,L,fl,cu) in enumerate(W):
            b=breathe*math.sin(t*.9+i*1.1); rgt=i%2==0; a=math.radians(ang+(1 if rgt else -1)*(b*2.2-(1-open)*(70 if i<2 else 95 if i<4 else 40)*(-1 if i<4 else 1)*.55)); P=wing(nu,nv,curl=cu,flare=fl*(.35+.65*open),L=6.6*L*(.55+.45*open),tw=(1 if rgt else -1)*(1+.10*b),ph=t*.12*(1 if rgt else -1)); 
            if not rgt: P=P*[1,-1,1]
            P=P@rot('x',.5+.15*b).T; P=P+[.72,0,0]; P=P@rot('y',-a).T; P[...,1]+=.55+.35*(i//2); set_grid(s.parts[f'wing{i}'].data,P)
        H=form('helix',nu,nv,raw=True,R=.40,r=.52,h=12,turns=6); k=np.linspace(0,1,nv)[None,:,None]; c,sn=math.cos(t*.5),math.sin(t*.5); H=H@np.array([[c,-sn,0],[sn,c,0],[0,0,1]]).T; H[...,:2]*=(1.0-.35*(1-k)); H[...,2]-=6.9; H[...,1]+=1.1; set_grid(s.parts['body'].data,H)
        E=form('enneper',nu,nv,R=1.35,n=2)*1.9; E=E@rot('x',math.radians(90)).T@rot('y',t*.15).T; E[...,1]+=.75; set_grid(s.parts['collar'].data,E)
        for j,h in enumerate('LR'):
            sx=-1 if h=='L' else 1; r=reach if h=='R' else reach*.35; base=np.array([sx*(2.7-.7*r),-1.0-3.0*r,-3.3+.5*r])
            for i in range(5):
                P=form('pseudosphere',nu,nv,raw=True); P[...,2]/=3.2; P[...,:2]*=(.20-.015*abs(i-2)); cur=.45*P[...,2]**2*(1-.6*r); P[...,2]*=(1.75-.22*abs(i-1.6)); P[...,1]-=cur; sp=math.radians((i-2)*13*(1+.4*r)+3*math.sin(t*1.3+i)); P=P@rot('x',math.radians(150-88*r)).T@rot('y',sp+math.radians(-sx*12)).T; P+=base+np.array([(i-2)*.24,0,-.05*abs(i-2)]); set_grid(s.parts[f'f{h}{i}'].data,P)
        lx,ly=look; Rl=rot('z',math.radians(-lx*26))@rot('x',math.radians(ly*22)); B=s.base_eye@rot('x',math.radians(90)).T; B=B*1.0@Rl.T; set_grid(s.eye.data,B)
        d=Rl@np.array([0,-1,0]); q=mathutils.Vector(d).to_track_quat('Z','Y'); s.iris.rotation_mode='QUATERNION'; s.iris.rotation_quaternion=q; s.iris.location=d*.872; s.iris.scale=(1,1,1); s.pupil.location=d*.60; s.pupil.scale=(1,1,1); s.pupil.rotation_mode='QUATERNION'; s.pupil.rotation_quaternion=q
        for o,v,y in((s.halo,.10,1.9),(s.halo2,-.07,2.0)): o.rotation_euler=(math.pi/2+.10*math.sin(t*.4),0,v*math.sin(t*.3)); o.location=(0,y,0)
        for i,o in enumerate(s.sol): a=2*math.pi*i/10+t*.10; o.location=(5.07*math.cos(a),1.95,5.07*math.sin(a)); o.rotation_euler=(t*.7+i,t*.5+i*2,0)
        s.root.rotation_euler=(0,math.radians(tilt),0)
def area(sc,loc,size,e,to=(0,0,0),col=(1,1,1)):
    L=bpy.data.lights.new('a','AREA'); L.size=size; L.energy=e; L.color=col; o=bpy.data.objects.new('a',L); o.location=loc; sc.collection.objects.link(o); o.rotation_euler=(mathutils.Vector(to)-o.location).to_track_quat('-Z','Y').to_euler(); return o
