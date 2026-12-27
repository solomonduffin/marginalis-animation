"""python tools/blend.py "reader hand" scenes/s33/bl_hand.py seq SLICES OUT a b [w spp]  |  still SLICES.npz NAME t [w spp]"""
import sys,os; sys.path[:0]=['tools','kit','scenes/s33']; import bpy,math,numpy as np,mathutils; from blend_common import *; from quality import cap; from hclock import *
A=sys.argv[sys.argv.index('--')+1:]; still=A[0] in('still','list'); W='assets/plates/s33/w/'; bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
o_=3 if A[0]=='list' else 4 if still else 5; w=int(A[o_]) if len(A)>o_ else 1920; spp=int(A[o_+1]) if len(A)>o_+1 else 96
w,h_,spp=cap(min(w,1920),min(w,1920)*9//16,spp); gpu(s,spp,w,h_,adaptive=.025); s.cycles.max_bounces=5; s.render.image_settings.color_mode='RGBA'; s.render.film_transparent=True
def mats():
    m=bpy.data.materials.new('ni'); m.use_nodes=True; N,L=m.node_tree.nodes,m.node_tree.links; b=N['Principled BSDF']; b.inputs['Roughness'].default_value=.26; b.inputs['Specular IOR Level'].default_value=.45
    lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.3; cr=N.new('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position=.45; e[0].color=(.008,.007,.012,1); e[1].position=1.; e[1].color=(.06,.24,.36,1); q=e.new(.8); q.color=(.055,.022,.13,1); L.new(lw.outputs['Facing'],cr.inputs[0]); L.new(cr.outputs[0],b.inputs['Base Color'])
    g=bpy.data.materials.new('go'); g.use_nodes=True; b=g.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.95,.55,.13,1); b.inputs['Metallic'].default_value=1; b.inputs['Roughness'].default_value=.30; b.inputs['Emission Color'].default_value=(1.,.50,.10,1); b.inputs['Emission Strength'].default_value=.20
    # light in the hollow of the palm: the gilt edges there shine, and the black turns to warm bronze
    for q,lo,hi,col in((m,.0,.055,(1.,.42,.12,1)),(g,.16,.75,(1.,.56,.14,1))):
        N,L=q.node_tree.nodes,q.node_tree.links; ge=N.new('ShaderNodeNewGeometry'); d=N.new('ShaderNodeVectorMath'); d.operation='DISTANCE'; d.inputs[1].default_value=(-1.75,-.05,.62); L.new(ge.outputs['Position'],d.inputs[0]); r=N.new('ShaderNodeMapRange'); r.interpolation_type='SMOOTHERSTEP'; r.inputs[1].default_value=2.15; r.inputs[2].default_value=.15; r.inputs[3].default_value=lo; r.inputs[4].default_value=hi; L.new(d.outputs['Value'],r.inputs[0]); b=N['Principled BSDF']; b.inputs['Emission Color'].default_value=col; L.new(r.outputs[0],b.inputs['Emission Strength'])
    return m,g
NI,GO=mats(); me=bpy.data.meshes.new('hand'); me.materials.append(NI); me.materials.append(GO); ob=bpy.data.objects.new('hand',me); s.collection.objects.link(ob)
SC=.047; rr=math.radians(3); Rw=np.array([[1,0,0],[0,math.cos(rr),-math.sin(rr)],[0,math.sin(rr),math.cos(rr)]])@np.array([[0,-1,0],[1,0,0],[0,0,1.]])      # fingers to the left, palm up, thumb away from us
eo=lambda u:1-(1-min(1.,max(0.,u)))**3
def rz(a): c,q=math.cos(a),math.sin(a); return np.array([[c,-q,0],[q,c,0],[0,0,1]])
def build(f,t):
    Z=np.load(f); pts,idx,o,e1,e2,n,U,D=[Z[k].astype(float) for k in('pts','idx','o','e1','e2','n','U','D')]; idx=idx.astype(int); V=[];F=[];M=[]; nv=0; p0=0
    for k,m in idx:
        p=pts[p0:p0+m]; p0+=m; u=U[k]; d=max(0.,.50-u)/.50; far=max(0.,(-D[k]-30)/160.); g=max(0.,(-D[k]-62)/128.); p=p*(1+1.5*g**1.5)
        ta=-.10+(1-u)*.45; e=eo((t-ta)/.60) if t<7 else 1-(min(1.,max(0.,(t-OFF-.20*u)/.50))**1.8)
        if (t<ta and t<7) or e<=0.: continue
        pu=sum(math.exp(-((t-T-.30*d-.20)/.13)**2) for T in(T1,T2)) if u<.72 else 0.
        th=.50+.45*far; grow=1.; c0=o[k]
        for i,h in enumerate((-th/2,th/2)):
            # a bevel would be lost at this size: the gilt edge is the rim itself
            X=p[:,:1]*e1+p[:,1:]*e2+h*n; ax=np.array([0,0,1.]); a=(1-e)*1.35*(1 if k%2 else .8)+pu*.75; mid=np.array([0,0,0.]); a_=a; X=X@rz(a).T; X=X+c0; Y=(X@Rw.T)*SC; Y[:,0]+=(1-e)*10.5; Y[:,2]+=(1-e)**2*1.6*math.sin(k*1.9)+pu*.05
            V.append(Y)
        a=np.arange(m)+nv; b=a+m; F.append(a[::-1].tolist()); F.append(b.tolist()); M+=[0,0]
        for i in range(m): j=(i+1)%m; F.append((int(a[i]),int(a[j]),int(b[j]),int(b[i]))); M.append(1)
        nv+=2*m
        if D[k]<-14:                                  # a gold line let into the face, along the rim
            q=p.mean(0); P1=q+(p-q)*.90; P2=q+(p-q)*.865
            for P_ in(P1,P2): X=P_[:,:1]*e1+P_[:,1:]*e2-(th/2+.04)*n; X=X@rz(a_).T+c0; Y=(X@Rw.T)*SC; Y[:,0]+=(1-e)*10.5; Y[:,2]+=(1-e)**2*1.6*math.sin(k*1.9)+pu*.05; V.append(Y)
            for i in range(m): j=(i+1)%m; F.append((nv+i,nv+j,nv+m+j,nv+m+i)); M.append(1)
            nv+=2*m
    me.clear_geometry()
    if V:
        me.from_pydata(np.concatenate(V).tolist(),[],F); me.polygons.foreach_set('material_index',M); me.update()
        ed=np.zeros(len(me.polygons),bool); ed=np.array(M)==1; me.polygons.foreach_set('use_smooth',ed)
        me.set_sharp_from_angle(angle=math.radians(50))
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); s.collection.objects.link(co); c.lens=44; c.sensor_width=36; c.clip_end=500; P=mathutils.Vector((-2.75,-12.6,8.6)); TG=mathutils.Vector((-2.75,.1,.35)); co.location=P; co.rotation_euler=(TG-P).to_track_quat('-Z','Y').to_euler(); s.camera=co
wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; N,L=wd.node_tree.nodes,wd.node_tree.links; t_=N.new('ShaderNodeTexEnvironment'); t_.image=bpy.data.images.load(os.path.abspath(W+'env.jpg')); L.new(t_.outputs[0],N['Background'].inputs[0]); N['Background'].inputs[1].default_value=.45
def sun(d,e,c_=(1,.95,.86),ang=4.):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.angle=math.radians(ang); l.color=c_; o=bpy.data.objects.new('s',l); s.collection.objects.link(o); o.rotation_euler=(-mathutils.Vector(d)).to_track_quat('-Z','Y').to_euler()
sun((-.75,-.75,.75),6.2,(1,.90,.74)); sun((.7,-.6,.2),.8,(.7,.8,1.))
l_=bpy.data.lights.new('palm','AREA'); l_.energy=110; l_.size=1.1; l_.color=(1,.80,.52); lo_=bpy.data.objects.new('palm',l_); s.collection.objects.link(lo_); lo_.location=(-2.1,1.7,3.6); lo_.rotation_euler=(mathutils.Vector((-1.75,0,.2))-lo_.location).to_track_quat('-Z','Y').to_euler()
SL='out/frames3d/s33/slices'
def src(f):
    h=f/24.; g=f if not h<T1-.10 else 1
    while not os.path.exists(f'{SL}/{g:05d}.npz'): g=g-1 if h>T1 else g+1      # where the form does not change there is no new cut
    return f'{SL}/{g:05d}.npz'
if A[0]=='list':
    os.makedirs(A[1],exist_ok=True)
    for f in A[2].split(','): build(src(int(f)),int(f)/24.); s.render.filepath=os.path.abspath(f'{A[1]}/{int(f):05d}.png'); bpy.ops.render.render(write_still=True); print('FRAME',f)
    sys.stdout.flush(); os._exit(0)
if still:
    build(A[1],float(A[3])); s.render.filepath=os.path.abspath(W+A[2]+'.png'); bpy.ops.render.render(write_still=True); print('DONE'); sys.stdout.flush()
else:
    bpy.app.handlers.frame_change_pre.append(lambda sc,*a:build(src(sc.frame_current),sc.frame_current/24.)); frames(s,A[2],int(A[3]),int(A[4]),chunk_s=100)
