"""The hero book, the table and the candle, for scenes 01 and 19. Run through tools/blend.py:
  python tools/blend.py "s01 still" scenes/s01/book3d.py s01 --t 1.0,3.9 --w 960 --samples 24 --out out/frames3d/s01_test
  python tools/blend.py "s01 frames" scenes/s01/book3d.py s01 --a 0 --b 204 --w 1920 --samples 64 --out out/frames3d/s01
Writes one .npz per frame: rgb (linear light, half float) and page (u, v, coverage of the hero page), so the painted page can change without rendering again."""
import bpy,bmesh,sys,os,math,time,argparse,importlib
import numpy as np
ROOT=os.getcwd(); sys.path[:0]=[os.path.join(ROOT,'tools'),os.path.join(ROOT,'scenes','s01')]; sys.path.append(os.path.join(ROOT,'kit'))
from blend_common import gpu
import path as PT
from path import *
a=argparse.ArgumentParser(); a.add_argument('which'); a.add_argument('--t'); a.add_argument('--a',type=int,default=0); a.add_argument('--b',type=int,default=0); a.add_argument('--w',type=int,default=960); a.add_argument('--h',type=int); a.add_argument('--samples',type=int,default=24); a.add_argument('--out',required=True); a.add_argument('--chunk',type=float,default=110); a.add_argument('--step',type=int,default=1); a.add_argument('--blend'); a.add_argument('--dry',action='store_true'); a.add_argument('--patch',action='store_true'); a.add_argument('--snail',action='store_true')
o=a.parse_args(sys.argv[sys.argv.index('--')+1:]); LATE=True; TX=os.path.join(ROOT,'assets','plates','s01')
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; rng=np.random.default_rng(7)
# ------------------------------------------------------------ helpers
def img(p,data=False):
    p=p if os.path.isabs(p) else os.path.join(TX,p); i=bpy.data.images.load(p,check_existing=True)
    if data: i.colorspace_settings.name='Non-Color'
    return i
class Mat:
    def __init__(s,name):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.b=s.t.nodes['Principled BSDF']; s.out=s.t.nodes['Material Output']
    def n(s,k,**p):
        n=s.t.nodes.new('ShaderNode'+k)
        for a,v in p.items():
            if a[0]=='_': 
                key=a[1:]; key=int(key) if key.isdigit() else key.replace('_',' ')
                n.inputs[key].default_value=v
            else: setattr(n,a,v)
        return n
    def l(s,a,b): s.t.links.new(a,b)
    def set(s,**k):
        for a,v in k.items(): s.b.inputs[a.replace('_',' ')].default_value=v
        return s
    def tex(s,p,data=False,scale=None,ext='EXTEND'):
        n=s.n('TexImage'); n.image=img(p,data); n.extension=ext; n.interpolation='Cubic'
        if scale: c=s.n('TexCoord'); m=s.n('Mapping'); m.inputs['Scale'].default_value=scale; s.l(c.outputs['UV'],m.inputs[0]); s.l(m.outputs[0],n.inputs[0])
        return n
    def bump(s,sock,strength,dist,prev=None):
        b=s.n('Bump',_Strength=strength,_Distance=dist); s.l(sock,b.inputs['Height'])
        if prev: s.l(prev.outputs[0],b.inputs['Normal'])
        s.l(b.outputs[0],s.b.inputs['Normal']); return b
def mesh(name,V,F,mat=None,uv=None,smooth=True,col=None):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in np.asarray(V,float)],[],[tuple(map(int,f)) for f in F]); me.update()
    if uv is not None:
        L=me.uv_layers.new(name='UV'); vi=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',vi); L.data.foreach_set('uv',np.asarray(uv,np.float32)[vi].ravel())
    if smooth: me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
    ob=bpy.data.objects.new(name,me); S.collection.objects.link(ob)
    if mat: me.materials.append(mat.m if isinstance(mat,Mat) else mat)
    return ob
def grid(name,P,mat,uv=None,closed=False,flip=False):
    r,c=P.shape[:2]; F=[]
    for j in range(r-1):
        for i in range(c if closed else c-1): i2=(i+1)%c; q=(j*c+i,j*c+i2,(j+1)*c+i2,(j+1)*c+i); F.append(q[::-1] if flip else q)
    if uv is None: uv=np.stack(np.meshgrid(np.linspace(0,1,c),np.linspace(0,1,r)),-1)
    return mesh(name,P.reshape(-1,3),F,mat,np.asarray(uv).reshape(-1,2))
def lathe(name,prof,mat,at=(0,0,0),seg=96,jit=None,sub=6):
    p=np.asarray(prof,float); q=[]
    for i in range(len(p)-1):
        a,b,c,d=p[max(i-1,0)],p[i],p[i+1],p[min(i+2,len(p)-1)]; u=np.linspace(0,1,sub,endpoint=False)[:,None]; q.append(b+u*(c-b) if sub<3 else .5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u**2+(3*b-a-3*c+d)*u**3))
    p=np.vstack(q+[p[-1:]]); p[:,0]=np.maximum(p[:,0],0); th=np.linspace(0,2*np.pi,seg,endpoint=False); R=p[:,0][:,None]*np.ones(seg)[None]; Z=p[:,1][:,None]*np.ones(seg)[None]
    if jit: R,Z=jit(R,Z,th[None])
    ob=grid(name,np.stack([R*np.cos(th)+at[0],R*np.sin(th)+at[1],Z+at[2]],-1),mat,closed=True); return ob
def tube(name,C,r,mat,seg=8,uvl=1.):
    C=np.asarray(C,float); r=np.broadcast_to(r,(len(C),)); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; n=np.cross(T[0],(0,0,1.)); n=n/np.linalg.norm(n) if np.linalg.norm(n)>.1 else np.array([1.,0,0]); P=[]
    for i in range(len(C)):
        n=n-T[i]*(n@T[i]); n/=np.linalg.norm(n); b=np.cross(T[i],n); th=np.linspace(0,2*np.pi,seg,endpoint=False)[:,None]; P.append(C[i]+r[i]*(np.cos(th)*n+np.sin(th)*b))
    return grid(name,np.array(P),mat,closed=True)
def setv(ob,P): ob.data.vertices.foreach_set('co',np.asarray(P,np.float32).ravel()); ob.data.update()
# ------------------------------------------------------------ materials
leather=Mat('cover'); c=leather.tex('cover.jpg'); h=leather.tex('cover_h.png',True); m=leather.tex('cover_m.png',True); leather.l(c.outputs[0],leather.b.inputs['Base Color']); leather.l(m.outputs[0],leather.b.inputs['Metallic'])
mr=leather.n('MapRange',**{'_To_Min':.40,'_To_Max':.30}); leather.l(m.outputs[0],mr.inputs[0]); ns=leather.n('TexNoise',_Scale=38.,_Detail=6.); ad=leather.n('Math',operation='MULTIPLY_ADD'); ad.inputs[1].default_value=.22; leather.l(ns.outputs[0],ad.inputs[0]); leather.l(mr.outputs[0],ad.inputs[2]); sb=leather.n('Math',operation='SUBTRACT',_1=.08); leather.l(ad.outputs[0],sb.inputs[0]); leather.l(sb.outputs[0],leather.b.inputs['Roughness'])
gr=leather.n('TexVoronoi',_Scale=420.); b0=leather.bump(gr.outputs[0],.10,.0006); leather.bump(h.outputs[0],1.,.022,b0); leather.set(Specular_IOR_Level=.55)
spine=Mat('spine'); c=spine.tex('spine.jpg'); h=spine.tex('spine_h.png',True); spine.l(c.outputs[0],spine.b.inputs['Base Color']); spine.bump(h.outputs[0],1.,.02); spine.set(Roughness=.42)
plain=Mat('leatherplain').set(Base_Color=(.050,.015,.008,1),Roughness=.45); n=plain.n('TexNoise',_Scale=60.,_Detail=8.); plain.bump(n.outputs[0],.35,.004)
inside=Mat('inside'); c=inside.tex('inside.jpg'); inside.l(c.outputs[0],inside.b.inputs['Base Color']); inside.set(Roughness=.7); n=inside.n('TexNoise',_Scale=25.,_Detail=6.); inside.bump(n.outputs[0],.2,.004)
def metal(name,col,ro,scr=.25):
    M=Mat(name).set(Base_Color=(*col,1),Metallic=1.,Roughness=ro); n=M.n('TexNoise',_Scale=9.,_Detail=9.,_Roughness=.7); r=M.n('ValToRGB'); r.color_ramp.elements[0].position=.36; r.color_ramp.elements[1].position=.66; r.color_ramp.elements[0].color=(*(x*.30 for x in col),1); r.color_ramp.elements[1].color=(*col,1); M.l(n.outputs[0],r.inputs[0]); M.l(r.outputs[0],M.b.inputs['Base Color'])
    q=M.n('Math',operation='MULTIPLY_ADD',_1=-.30,_2=ro+.20); M.l(n.outputs[0],q.inputs[0]); M.l(q.outputs[0],M.b.inputs['Roughness']); n2=M.n('TexNoise',_Scale=70.,_Detail=3.); M.bump(n2.outputs[0],scr,.0016); return M
brass=metal('brass',(.70,.45,.16),.27); pewter=metal('pewter',(.32,.31,.29),.34)
strap=Mat('strap'); c=strap.tex('strap.jpg'); strap.bump(c.outputs[0],.45,.004); strap.set(Roughness=.36); tc=strap.n('TexCoord'); sx=strap.n('SeparateXYZ'); strap.l(tc.outputs['UV'],sx.inputs[0]); lt=strap.n('Math',operation='LESS_THAN',_1=.855); strap.l(sx.outputs[0],lt.inputs[0]); strap.l(lt.outputs[0],strap.b.inputs['Metallic']); mxs=strap.n('MixRGB'); mxs.inputs[1].default_value=(.10,.025,.010,1); strap.l(lt.outputs[0],mxs.inputs[0]); hs=strap.n('HueSaturation',_Hue=.485,_Saturation=.95,_Value=1.45); strap.l(c.outputs[0],hs.inputs['Color']); strap.l(hs.outputs[0],mxs.inputs[2]); strap.l(mxs.outputs[0],strap.b.inputs['Base Color'])
edge=Mat('edge'); c=edge.tex('edge.jpg'); hs=edge.n('HueSaturation',_Saturation=.80,_Value=1.05); edge.l(c.outputs[0],hs.inputs['Color']); edge.l(hs.outputs[0],edge.b.inputs['Base Color']); edge.bump(c.outputs[0],1.,.016); edge.set(Roughness=.72)
def paper(name,front,back,hero=False):
    """two-sided vellum that lets a little candle through"""
    M=Mat(name); g=M.n('NewGeometry'); tc=M.n('TexCoord')
    def side(p,mir=False):
        if p is None: r=M.n('RGB'); r.outputs[0].default_value=(.75,.75,.75,1); return r.outputs[0]
        n=M.tex(p)
        if mir and LATE: c=M.n('TexCoord'); m=M.n('Mapping'); m.inputs['Scale'].default_value=(-1,1,1); m.inputs['Location'].default_value=(1,0,0); M.l(c.outputs['UV'],m.inputs[0]); M.l(m.outputs[0],n.inputs[0])
        return n.outputs[0]
    A,B=side(front),side(back,True); mx=M.n('MixRGB'); M.l(g.outputs['Backfacing'],mx.inputs[0]); M.l(A,mx.inputs[1]); M.l(B,mx.inputs[2]); M.l(mx.outputs[0],M.b.inputs['Base Color']); M.set(Roughness=.62,Specular_IOR_Level=0. if hero else .25)
    n=M.n('TexNoise',_Scale=7.,_Detail=8.); b=M.bump(n.outputs[0],.32 if not hero else .22,.012); tr=M.n('BsdfTranslucent'); bl=M.n('MixRGB',blend_type='MULTIPLY',_0=1.); M.l(A,bl.inputs[1]); M.l(B,bl.inputs[2]); M.l(bl.outputs[0],tr.inputs[0]); M.l(b.outputs[0],tr.inputs['Normal']); ms=M.n('MixShader',_0=.0 if hero and not LATE else .22); M.l(M.b.outputs[0],ms.inputs[1]); M.l(tr.outputs[0],ms.inputs[2]); M.l(ms.outputs[0],M.out.inputs[0])
    if hero:
        sp=M.n('SeparateXYZ'); M.l(tc.outputs['UV'],sp.inputs[0]); inv=M.n('Math',operation='SUBTRACT',_0=1.); M.l(g.outputs['Backfacing'],inv.inputs[1]); cb=M.n('CombineXYZ',_2=1.) if False else M.n('CombineColor'); mu=M.n('Math',operation='MULTIPLY'); mv=M.n('Math',operation='MULTIPLY'); M.l(sp.outputs[0],mu.inputs[0]); M.l(inv.outputs[0],mu.inputs[1]); M.l(sp.outputs[1],mv.inputs[0]); M.l(inv.outputs[0],mv.inputs[1]); M.l(mu.outputs[0],cb.inputs[0]); M.l(mv.outputs[0],cb.inputs[1]); M.l(inv.outputs[0],cb.inputs[2]); ao=M.n('OutputAOV'); ao.aov_name='page'; M.l(cb.outputs[0],ao.inputs['Color'])
    return M
wood=Mat('wood'); c=wood.tex('wood.jpg',ext='REPEAT'); hs=wood.n('HueSaturation',_Saturation=.72,_Value=.62); wood.l(c.outputs[0],hs.inputs['Color']); wood.l(hs.outputs[0],wood.b.inputs['Base Color']); wood.bump(c.outputs[0],.75,.012); inv=wood.n('Math',operation='MULTIPLY_ADD',_1=-.25,_2=.56); wood.l(c.outputs[0],inv.inputs[0]); wood.l(inv.outputs[0],wood.b.inputs['Roughness'])
wall=Mat('wall').set(Base_Color=(.115,.095,.075,1),Roughness=.9); n=wall.n('TexNoise',_Scale=2.2,_Detail=12.,_Roughness=.62); r=wall.n('ValToRGB'); r.color_ramp.elements[0].color=(.026,.021,.017,1); r.color_ramp.elements[1].color=(.105,.086,.066,1); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.72; wall.l(n.outputs[0],r.inputs[0]); wall.l(r.outputs[0],wall.b.inputs['Base Color']); n2=wall.n('TexNoise',_Scale=.8,_Detail=10.,_Roughness=.68,_Distortion=1.2); r3=wall.n('ValToRGB'); r3.color_ramp.elements[0].color=(.45,.42,.40,1); r3.color_ramp.elements[1].color=(1.25,1.2,1.1,1); r3.color_ramp.elements[0].position=.38; r3.color_ramp.elements[1].position=.62; wall.l(n2.outputs[0],r3.inputs[0]); mw=wall.n('MixRGB',blend_type='MULTIPLY',_0=.85); wall.l(r.outputs[0],mw.inputs[1]); wall.l(r3.outputs[0],mw.inputs[2]); wall.l(mw.outputs[0],wall.b.inputs['Base Color']); b1=wall.bump(n.outputs[0],.8,.09); wall.bump(n2.outputs[0],.8,.14,b1)
wax=Mat('wax').set(Base_Color=(.86,.72,.46,1),Roughness=.38,Subsurface_Weight=.45,Subsurface_Radius=(1.,.72,.45),Subsurface_Scale=.022); n=wax.n('TexNoise',_Scale=16.,_Detail=5.); wax.bump(n.outputs[0],.2,.006); g=wax.n('NewGeometry'); sx=wax.n('SeparateXYZ'); wax.l(g.outputs['Position'],sx.inputs[0]); WT=wax.n('Math',operation='MULTIPLY_ADD',_1=9.,_2=0.); wax.l(sx.outputs[2],WT.inputs[0]); ex=wax.n('Math',operation='EXPONENT'); wax.l(WT.outputs[0],ex.inputs[0]); ws=wax.n('Math',operation='MULTIPLY',_1=.55); wax.l(ex.outputs[0],ws.inputs[0]); wax.b.inputs['Emission Color'].default_value=(1.,.50,.17,1); wax.l(ws.outputs[0],wax.b.inputs['Emission Strength'])
black=Mat('black').set(Base_Color=(.012,.010,.009,1),Roughness=.26); n=black.n('TexNoise',_Scale=30.,_Detail=5.); black.bump(n.outputs[0],.25,.003)
ink=Mat('ink').set(Base_Color=(.004,.004,.006,1),Roughness=.05)
clay=Mat('clay').set(Base_Color=(.34,.085,.025,1),Roughness=.30,Coat_Weight=.35,Coat_Roughness=.12); n=clay.n('TexNoise',_Scale=11.,_Detail=7.); r=clay.n('ValToRGB'); r.color_ramp.elements[0].color=(.13,.030,.010,1); r.color_ramp.elements[1].color=(.42,.12,.035,1); r.color_ramp.elements[0].position=.32; r.color_ramp.elements[1].position=.6; clay.l(n.outputs[0],r.inputs[0]); clay.l(r.outputs[0],clay.b.inputs['Base Color']); clay.bump(n.outputs[0],.2,.006)
silk=Mat('silk').set(Base_Color=(.52,.012,.014,1),Roughness=.42,Sheen_Weight=.5)
def pig(name,col): 
    M=Mat(name).set(Base_Color=(*col,1),Roughness=.55); n=M.n('TexNoise',_Scale=22.,_Detail=6.); M.bump(n.outputs[0],.6,.01); return M
shellm=Mat('shell').set(Roughness=.27,Coat_Weight=.4,Coat_Roughness=.15); tc=shellm.n('TexCoord'); sx=shellm.n('SeparateXYZ'); shellm.l(tc.outputs['UV'],sx.inputs[0]); r=shellm.n('ValToRGB'); E=r.color_ramp; E.elements[0].position=0.; E.elements[0].color=(.50,.34,.17,1); E.elements[1].position=1.; E.elements[1].color=(.52,.36,.18,1)
for p,cc in((.30,(.55,.40,.22,1)),(.36,(.10,.040,.015,1)),(.42,(.12,.05,.02,1)),(.47,(.56,.40,.21,1)),(.62,(.52,.36,.19,1)),(.66,(.20,.09,.035,1)),(.71,(.55,.38,.20,1))): e=E.elements.new(p); e.color=cc
shellm.l(sx.outputs[0],r.inputs[0]); n=shellm.n('TexNoise',_Scale=14.,_Detail=5.); mm=shellm.n('MixRGB',blend_type='MULTIPLY',_0=.55); shellm.l(r.outputs[0],mm.inputs[1]); shellm.l(n.outputs[0],mm.inputs[2]); shellm.l(mm.outputs[0],shellm.b.inputs['Base Color'])
feather=Mat('feather').set(Base_Color=(.74,.70,.62,1),Roughness=.5); tr=feather.n('BsdfTranslucent'); tr.inputs[0].default_value=(.7,.6,.45,1); ms=feather.n('MixShader',_0=.35); feather.l(feather.b.outputs[0],ms.inputs[1]); feather.l(tr.outputs[0],ms.inputs[2]); feather.l(ms.outputs[0],feather.out.inputs[0])
quillm=Mat('quill').set(Base_Color=(.62,.50,.32,1),Roughness=.3,Subsurface_Weight=.3,Subsurface_Scale=.01)
# ------------------------------------------------------------ table and wall (turned with the first camera)
PSI=math.radians(31); ca,sa=math.cos(PSI),math.sin(PSI); PV=(.55,.0)
def tb(x,y,z=0.): """table space (x right, y away, as the first camera sees it) -> book space"""; return (PV[0]+x*ca-y*sa,PV[1]+x*sa+y*ca,z)
def plane(name,cs,mat,uv): return mesh(name,cs,[(0,1,2,3)],mat,uv,smooth=False)
X0,X1,Y0,Y1=-5.,5.,-1.36,2.35; U=3.1
plane('table',[tb(X0,Y0),tb(X1,Y0),tb(X1,Y1),tb(X0,Y1)],wood,[(X0/U,Y0/U+.07),(X1/U,Y0/U+.07),(X1/U,Y1/U+.07),(X0/U,Y1/U+.07)])
plane('table_front',[tb(X0,Y0,-.22),tb(X1,Y0,-.22),tb(X1,Y0,0),tb(X0,Y0,0)],wood,[(X0/U,.30),(X1/U,.30),(X1/U,.30+.22/U),(X0/U,.30+.22/U)])
plane('wall',[tb(X0*2,Y1+.35,-2),tb(X1*2,Y1+.35,-2),tb(X1*2,Y1+.35,7),tb(X0*2,Y1+.35,7)],wall,[(0,0),(1,0),(1,1),(0,1)])
# ------------------------------------------------------------ the book
def board(name,mats,flipuv=False):
    """a bevelled board, x 0..BW, y +-BH/2, z 0..BT"""
    bpy.ops.mesh.primitive_cube_add(size=1); ob=bpy.context.object; ob.name=name; me=ob.data; co=np.empty(24); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)*(BW,BH,BT)+(BW/2,0,BT/2); me.vertices.foreach_set('co',co.ravel()); bv=ob.modifiers.new('b','BEVEL'); bv.width=.016; bv.segments=5; bpy.ops.object.modifier_apply(modifier='b')
    me.update(); L=me.uv_layers.active or me.uv_layers.new(name='UV'); 
    for m in mats: me.materials.append(m.m)
    for p in me.polygons:
        p.use_smooth=True; p.material_index=0
        nx_,ny_=p.normal.x,p.normal.y
        for li in p.loop_indices:
            v=me.vertices[me.loops[li].vertex_index].co; uu,vv=v.x/BW,v.y/BH+.5
            if abs(ny_)>.45: e_=max(0.,BT-.008-v.z)/BH; vv=(1-e_-.004) if ny_>0 else e_+.004
            elif abs(nx_)>.45: e_=max(0.,BT-.008-v.z)/BW; uu=(1-e_-.004) if nx_>0 else e_+.004
            L.data[li].uv=(.012+.976*uu,.012+.976*vv)
    return ob
def plates(par,top,mat=leather):
    q=2324.; dim=(2324.,1579.); ob=[]
    for x,y,r in((118,125,47),(2198,140,45),(118,1455,47),(2198,1440,45),(1168,788,43)):
        r3=r/q*BW; prof=[(r3*1.12,0),(r3*1.0,r3*.10),(r3*.98,r3*.35),(r3*.80,r3*.68),(r3*.45,r3*.90),(r3*.16,r3*.97),(r3*.10,r3*.80),(0,r3*.78)]; k=lathe('boss',prof,brass,(x/dim[0]*BW,(.5-y/dim[1])*BH,BT+.001),48); ob.append(k)
    return ob
def curve_leaf(e,zr,seed=0,nx=56,ny=22,delta=TMAX-math.pi+.026,lay=0.,W=PW,cock=1.):
    """leaf from per-point progress e(ny,nx): 0 lies right on the block, 1 lies left on the open board"""
    s=np.linspace(0,W,nx); ds=s[1]; y=np.linspace(-.5,.5,ny)[:,None]; pr_=1.05*np.exp(-s/.036); pl=np.pi-1.30*np.exp(-s/.046)+delta*(1-np.exp(-s/.10)); phi=pr_+(pl-pr_)*e
    mid=np.sin(np.pi*np.clip(e,0,1)); phi=phi+mid*(.10*np.sin(s*4.2+y*2.6+seed)+.05*np.sin(s*9+seed*2-y*3.))
    x=np.cumsum(np.cos(phi),1)*ds; z=np.cumsum(np.sin(phi),1)*ds; x-=x[:,:1]; z-=z[:,:1]; P=np.stack([x+.004,np.broadcast_to(y,x.shape)*(1+0*x),z+H-.030+zr*(1-e)+lay*e],-1)
    fl=(1-mid)*cock; ed=np.clip((s/W-.86)/.14,0,1)**2; P[...,2]+=fl*(.008*ed*np.sin(y*7+1.2)+.0020*np.sin(s*7+.4)*np.sin(y*9+.8)*np.clip(s/.2,0,1)); return P
def prog_leaf(tau,seed,L=.40):
    s=np.linspace(0,1,56)[None]; y=np.linspace(-1,1,22)[:,None]; lead=L*(1-s**1.15)+.07*(1+y*(1 if seed%2 else -1)); u=np.clip(tau*(1+L+.14)-lead,0,1); return u*u*u*(u*(u*6-15)+10)
uvL=np.stack(np.meshgrid(np.linspace(0,1,56),np.linspace(0,1,22)),-1)
back=board('back',[leather]); back.location=(HX,0,0)
front=board('front',[leather]); 
hinge=bpy.data.objects.new('hinge',None); S.collection.objects.link(hinge); hinge.location=(HX,0,HZ); front.parent=hinge; front.location=(0,0,HO)
for k in plates(front,1): k.parent=hinge; k.location=(0,0,HO)
pdn=grid('pastedown',np.stack([*np.meshgrid(np.linspace(.008,BW-.012,30),np.linspace(-BH/2+.010,BH/2-.010,20)),np.full((20,30),-.0012)],-1),inside,flip=True); pdn.parent=hinge; pdn.location=(0,0,HO)
# spine: a swell of leather over four raised bands
ny,nx=160,40; yy=np.linspace(-BH/2+.004,BH/2-.004,ny)[:,None]; th=np.linspace(-math.pi/2,math.pi/2,nx)[None]; band=sum(np.exp(-((yy-c)/.026)**2) for c in(-.36,-.12,.12,.36)); zc=(H+BT)/2
def spinev(op):
    """the leather back folds down when the board falls open"""
    top=mix(H+BT-.002,H-.036,op); r=(.062+.020*op+.014*band); w=np.clip(np.cos(th),0,1)**.75; zz=.002+(np.sin(th)*.5+.5)*(top-.002); xx=HX+.010-w*r-.012*op*np.exp(-((th-1.1)/.4)**2); return np.stack([xx,np.broadcast_to(yy,(ny,nx)),np.broadcast_to(zz,(ny,nx))],-1)
spineo=grid('spine',spinev(0),spine,uv=np.stack(np.meshgrid(np.linspace(0,1,nx),np.linspace(0,1,ny)),-1)); caps=[]
def capv(op,j):
    """ring of leather, rolled over; then the hollow"""
    P=spinev(op)[j]; sg=1. if j==0 else -1.; yc=P[0,1]; k_=np.arange(0,nx); O=np.c_[P[k_,0],P[k_,2]]; top=min(P[-1,2],H+.03); cen=np.array([.006,(top+.002)/2]); T=np.gradient(O,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; Nn=np.stack([-T[:,1],T[:,0]],1); Nn*=np.sign(((cen-O)*Nn).sum(1))[:,None]; rows=[]
    for d_,y_ in((0.,.0),(.0015,-.0035),(.005,-.0065),(.010,-.0062),(.0140,-.003),(.0150,.004),(.0150,.022)): q=O+Nn*d_; q[:,0]=np.minimum(q[:,0],.012); q[:,1]=np.clip(q[:,1],.001+d_*.6,top-d_*.4); rows.append(np.c_[q[:,0],np.full(nx,yc+sg*y_),q[:,1]])
    return np.array(rows)
def fillv(op,j):
    """the backs of the gatherings in the hollow"""
    P=spinev(op)[j]; sg=1. if j==0 else -1.; yc=P[0,1]+sg*.018; top=min(P[-1,2],H+.03); m_=16; zz=np.linspace(.010,top-.008,120); xl=np.interp(zz,P[:,2],P[:,0])+.010; q=np.linspace(0,1,m_)[None]; X=xl[:,None]*(1-q)+.02*q; gt=np.abs(np.sin(zz*math.pi/.0215))**.5; return np.stack([X,np.broadcast_to((yc+sg*.010*(1-gt))[:,None],X.shape),np.broadcast_to(zz[:,None],X.shape)],-1)
gath=Mat('gath').set(Roughness=.8); n=gath.n('TexNoise',_Scale=60.,_Detail=6.); r=gath.n('ValToRGB'); r.color_ramp.elements[0].color=(.10,.062,.030,1); r.color_ramp.elements[1].color=(.40,.29,.16,1); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.7; gath.l(n.outputs[0],r.inputs[0]); gath.l(r.outputs[0],gath.b.inputs['Base Color']); gath.bump(n.outputs[0],.5,.004)
for j in(0,ny-1): caps.append((grid('cap',capv(0,j),plain),j,capv)); caps.append((grid('gatherings',fillv(0,j),gath),j,fillv))
hb=Mat('headband').set(Roughness=.6); tc=hb.n('TexCoord'); sx=hb.n('SeparateXYZ'); hb.l(tc.outputs['UV'],sx.inputs[0]); w1=hb.n('Math',operation='MULTIPLY',_1=22.); hb.l(sx.outputs[1],w1.inputs[0]); w2=hb.n('Math',operation='FRACT'); hb.l(w1.outputs[0],w2.inputs[0]); w3=hb.n('Math',operation='GREATER_THAN',_1=.5); hb.l(w2.outputs[0],w3.inputs[0]); mxh=hb.n('MixRGB'); mxh.inputs[1].default_value=(.42,.030,.018,1); mxh.inputs[2].default_value=(.50,.38,.21,1); hb.l(w3.outputs[0],mxh.inputs[0]); hb.l(mxh.outputs[0],hb.b.inputs['Base Color'])
for y_ in(-.503,.503): u_=np.linspace(0,1,130); tube('headband',np.c_[np.full(130,-.004)-.010*np.sin(np.pi*u_),np.full(130,y_),.055+(H-.072)*u_],.0085+.0012*np.sin(u_*22*2*np.pi*2),hb,12)
# page block sides, with real wandering edges
def side(name,A,B,n,uv0=0.,uv1=1.,hollow=0.):
    rz,cx=70,260; z=np.linspace(BT-.002,H-.001,rz); u=np.linspace(0,1,cx); A,B=np.array(A,float),np.array(B,float); q=A+(B-A)*u[:,None]; R=np.random.default_rng(len(name)); lay=np.cumsum(R.normal(0,1,(rz,)))*.0; k=R.normal(0,1,(rz,9)); wob=sum(k[:,i:i+1]*np.cos(np.pi*i*u)[None] for i in range(9))/3.; wob=.0030*wob+.0035*R.normal(0,1,(rz,1)); dep=-hollow*np.sin(np.pi*(z-BT)/(H-BT))[:,None]
    P=np.zeros((rz,cx,3)); P[...,:2]=q[None]+(wob+dep)[...,None]*np.array(n)[None,None]; P[...,2]=z[:,None]; return grid(name,P,edge,uv=np.stack(np.meshgrid(np.linspace(uv0,uv1,cx),np.linspace(0,1,rz)),-1))
side('tail',(.0,-.496),(PW-.004,-.496),(0,-1.)); side('head_',(PW-.004,.496),(.0,.496),(0,1.)); side('fore',(PW-.004,-.496),(PW-.004,.496),(1.,0),.1,.78,.022)
grid('blocktop',np.stack([*np.meshgrid(np.linspace(.05,PW-.012,20),np.linspace(-.49,.49,14)),np.full((14,20),H-.010)],-1),paper('bt',*([os.path.join(ROOT,'assets/plates/s19/school2.jpg')]*2 if LATE else ['vel_d.jpg']*2)),uv=np.stack(np.meshgrid(np.linspace(.035,.99,20),np.linspace(.01,.99,14)),-1))
# leaves, top first
if LATE: import json; LV=json.load(open(os.path.join(ROOT,'scenes','s19','leaves2.json')))
else: LV=[['vel_d.jpg','vel_a.jpg'],['vel_b.jpg','vel_c.jpg'],['vel_a.jpg','vel_b.jpg'],[None,'vel_c.jpg']]
leaves=[]
for i,(f,b) in enumerate(LV):
    pth=lambda p:p if p is None or '/' not in p else os.path.join(ROOT,p)
    M=paper(f'leaf{i}',pth(f),pth(b),hero=f is None)
    leaves.append(grid(f'leaf{i}',curve_leaf(prog_leaf(0,i),0),M,uv=uvL))
hero=[i for i,l in enumerate(LV) if l[0] is None][0]
# clasps
SL=.405; SWD=.108; ns_=44
def strapmesh(e,sgn=1):
    s=np.linspace(0,SL,ns_); ds=s[1]; up=H+BT-.02; pc=np.where(s<up-.012,math.pi/2+.02,math.pi); pc=np.interp(s,[0,.01,up-.030,up+.012,SL],[math.pi/2-.45,math.pi/2,math.pi/2,math.pi,math.pi+.02]); po=np.interp(s,[0,.03,.16,SL],[-.55,-.35,-.02,0.]); cl_=math.sin(math.pi*min(max(e,0),1)); phi=pc+(po-pc)*np.clip(e+.10*cl_*(s/SL-.5),0,1.); x=np.cumsum(np.cos(phi))*ds; z=np.cumsum(np.sin(phi))*ds; x=np.r_[0,x[:-1]]; z=np.r_[0,z[:-1]]; P=np.zeros((9,ns_,3)); w=np.linspace(-.5,.5,9)*SWD; P[...,0]=BW+HX-.004+x; P[...,1]=w[:,None]; P[...,2]=np.maximum(.026+z,.0045); return P
straps=[]
for cy in(.27,.73):
    ob=grid('strap',strapmesh(0),strap,uv=np.stack(np.meshgrid(np.linspace(1,0,ns_),np.linspace(0,1,9)),-1)); ob.location=(0,(.5-cy)*BH,0); so=ob.modifiers.new('s','SOLIDIFY'); so.thickness=.007; so.offset=0; bv=ob.modifiers.new('b','BEVEL'); bv.width=.0016; bv.segments=2; straps.append(ob)
# ------------------------------------------------------------ candle
cx,cy=CANDLE
lathe('stick',[(0,.0),(.20,.0),(.205,.012),(.19,.024),(.13,.034),(.085,.048),(.052,.075),(.036,.10),(.034,.118),(.058,.136),(.060,.150),(.036,.168),(.028,.19),(.026,.215),(.040,.235),(.075,.246),(.118,.252),(.128,.262),(.126,.270),(.112,.266),(.062,.262),(.052,.275),(.050,.33),(.056,.345),(.055,.352),(.044,.350),(.043,.30)],brass,(cx,cy,0),128)
CH=PT.s01(0)['candle_h'] if not LATE else PT.s19(12.)['candle_h']; z0=.30; ztop=.40+CH; WT.inputs[2].default_value=-9.*ztop
def drip(R,Z,th):
    R=R.copy(); Z=Z.copy(); G=np.random.default_rng(5 if not LATE else 9); top=ztop-Z
    for i in range(11 if not LATE else 16):
        a0=G.uniform(0,6.28); L=G.uniform(.05,.75)*(CH+.03); w=G.uniform(.13,.26); am=G.uniform(.006,.014); d=(th-a0+np.pi)%(2*np.pi)-np.pi; prof=np.clip((L-top)/.02,0,1)*np.clip(top/.012,0,1); tip=np.exp(-((top-L+.012)/.014)**2)*.9; R+=am*np.exp(-(d/w)**2)*(prof*(.75+.25*np.sin(top*40+i))+tip)*(R>.03)
    R*=1+.02*np.sin(th*3+Z*9); Z+=(R>.02)*(top<.02)*.010*np.sin(th*2+1.); return R,Z
rc=.045; pr2=[(rc*1.10,z0)]+[(rc*(1.03-.05*i/40),z0+(ztop-z0-.004)*i/40) for i in range(41)]+[(rc*.93,ztop+.004),(rc*.82,ztop+.002),(rc*.6,ztop-.012),(rc*.3,ztop-.018),(0,ztop-.019)]
lathe('candle',pr2,wax,(cx,cy,0),120,drip,3)
lathe('puddle',[(.0,.268),(.10,.269),(.106,.274),(.085,.284),(.060,.300),(.05,.33)],wax,(cx,cy,0),96,lambda R,Z,th:(R*(1+.08*np.sin(th*2+1)+.05*np.sin(th*5)),Z),6)
wick=Mat('wick').set(Base_Color=(.008,.006,.005,1),Roughness=.9); ember=wick.b.inputs['Emission Color']; ember.default_value=(1,.18,.02,1)
wk=tube('wick',[(cx+.004*math.sin(i*.5),cy+.003*i/9.,ztop-.02+.052*i/9.) for i in range(10)],[.0042]*9+[.003],wick,10)
fm=Mat('flame'); fm.t.nodes.remove(fm.b); em=fm.n('Emission'); tp=fm.n('BsdfTransparent'); ads=fm.n('AddShader'); lw=fm.n('LayerWeight',_Blend=.42); tc=fm.n('TexCoord'); sx=fm.n('SeparateXYZ'); fm.l(tc.outputs['UV'],sx.inputs[0]); r=fm.n('ValToRGB'); E=r.color_ramp; E.elements[0].position=.0; E.elements[0].color=(.05,.10,.55,1); E.elements[1].position=1.; E.elements[1].color=(1.,.36,.06,1)
for p,cc in((.13,(.10,.12,.45,1)),(.24,(.75,.34,.10,1)),(.42,(1.,.74,.34,1)),(.72,(1.,.70,.28,1))): e=E.elements.new(p); e.color=cc
fm.l(sx.outputs[1],r.inputs[0]); fm.l(r.outputs[0],em.inputs[0]); g=fm.n('Math',operation='SUBTRACT',_0=1.); fm.l(lw.outputs['Facing'],g.inputs[1]); pw=fm.n('Math',operation='POWER',_1=1.5); fm.l(g.outputs[0],pw.inputs[0]); r2=fm.n('ValToRGB'); r2.color_ramp.elements[0].position=.05; r2.color_ramp.elements[0].color=(.05,)*3+(1,); r2.color_ramp.elements[1].position=.38; fm.l(sx.outputs[1],r2.inputs[0]); mu=fm.n('Math',operation='MULTIPLY'); fm.l(pw.outputs[0],mu.inputs[0]); fm.l(r2.outputs[0],mu.inputs[1]); fs=fm.n('Math',operation='MULTIPLY',_1=16.); fm.l(mu.outputs[0],fs.inputs[0]); fm.l(fs.outputs[0],em.inputs[1]); fm.l(em.outputs[0],ads.inputs[0]); fm.l(tp.outputs[0],ads.inputs[1]); fm.l(ads.outputs[0],fm.out.inputs[0])
FN,FS_=60,40
def flameverts(P):
    v=np.linspace(0,1,FN)[:,None]; th=np.linspace(0,2*np.pi,FS_,endpoint=False)[None]; k=max(P['flame'],.001); r=.0200*(np.sin(np.pi*np.minimum(v,1)**.62)**.9)*(1-.25*v)*1.0; h=.140*min(1.15,k**1.3); bx,by=P['bend']; off=v**1.6; return np.stack([cx+r*np.cos(th)*min(1,k*1.4)+bx*off*.10,cy+.003+r*np.sin(th)*min(1,k*1.4)+by*off*.10,np.broadcast_to(ztop+.004+v*h*(1-.35*min(1,abs(bx))*v),(FN,FS_))],-1)
P0=PT.s01(0.) if not LATE else PT.s19(12.); flame=grid('flame',flameverts(P0),fm,uv=np.stack(np.meshgrid(np.linspace(0,1,FS_),np.linspace(0,1,FN)),-1),closed=True)
for k in('visible_shadow','visible_diffuse'): setattr(flame,k,False)
ld=bpy.data.lights.new('candle','POINT'); ld.color=(1.,.545,.215); ld.shadow_soft_size=.028; lo_=bpy.data.objects.new('candle',ld); S.collection.objects.link(lo_); lo_.visible_camera=False; lo_.visible_glossy=True
# a breath of cool room light, so that the shadows are air and not holes
def area(name,loc,to,size,e,col):
    d=bpy.data.lights.new(name,'AREA'); d.energy=e; d.color=col; d.size=size; q=bpy.data.objects.new(name,d); q.location=loc; import mathutils; q.rotation_euler=(mathutils.Vector(to)-mathutils.Vector(loc)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(q); q.visible_camera=False; return q
FL=[(area('fill',tb(-3.0,-3.2,2.2),tb(.1,-.3,.1),1.8,1.,(1.,.82,.62)),44.),(area('cool',tb(3.6,-2.2,3.2),tb(.3,0,0),2.4,1.,(.55,.70,1.)),9.),(area('wallfill',tb(3.4,.9,2.4),tb(1.9,2.7,.9),1.4,1.,(.90,.80,.66)),8.)]
W_=bpy.data.worlds.new('w'); S.world=W_; W_.use_nodes=True; W_.node_tree.nodes['Background'].inputs[0].default_value=(.0016,.0019,.0026,1)
# ------------------------------------------------------------ quiet objects
def inkpot(x,y):
    p=tb(x,y); lathe('pot',[(0,0),(.082,0),(.088,.008),(.080,.020),(.074,.035),(.078,.06),(.080,.09),(.072,.115),(.060,.125),(.062,.133),(.098,.137),(.106,.142),(.104,.149),(.060,.150),(.040,.148),(.036,.140),(.035,.10),(0,.10)],black,p,120,lambda R,Z,th:(np.where((R>.085)&(Z>.13),R*(1+.055*np.abs(np.sin(th*7))**.6-.03),R),Z)); lathe('ink',[(0,.112),(.036,.112)],ink,p,40,None,2)
def quill(A,B,arch=.05,L=1.,seed=1,face=(0,0,1.)):
    """a goose feather: shaft, and some 700 separate barbs that part here and there"""
    A,B=np.array(A,float),np.array(B,float); D=B-A; Ln=np.linalg.norm(D); D/=Ln; Sd=np.cross(D,face); Sd/=np.linalg.norm(Sd); Up=np.cross(Sd,D); n=60; u=np.linspace(0,1,n); C=A+D*(u*Ln)[:,None]+Up*(arch*np.sin(np.pi*u*.9))[:,None]+Sd*(.05*u**2)[:,None]; tube('shaft',C,.0085*(1-.80*u)+.0012,quillm,10); R=np.random.default_rng(seed); V=[];F=[]
    tipn=C[:1]+D*0; nb=430
    for sg,wd in((1,.092),(-1,.052)):
        gaps=R.uniform(.35,.95,5); 
        for i in range(nb):
            v=.27+.73*i/nb; k=v*(n-1); i0=min(int(k),n-2); c=C[i0]+(C[i0+1]-C[i0])*(k-i0); T=C[i0+1]-C[i0]; T/=np.linalg.norm(T); w=wd*min(1,(v-.27)/.10)**.6*(1-max(0,(v-.80)/.20)**2.2)*1.0+.004; an=math.radians(38-14*v); 
            for g in gaps: an+=.20*math.exp(-abs(v-g)/.010)*(1 if v>g else -1)*.8
            an+=R.normal(0,.012); lift=.012*math.sin(v*23+sg)+R.normal(0,.0012); m_=7; q=np.linspace(0,1,m_); lenb=w/math.sin(max(an,.2))*R.uniform(.93,1.03); curl=np.cumsum(np.cos(an-.35*q))*lenb/m_; out=np.cumsum(np.sin(an-.35*q))*lenb/m_; Pn=c+T*np.r_[0,curl[:-1]][:,None]+sg*Sd*np.r_[0,out[:-1]][:,None]+Up*(lift*q**1.5-.010*q**2+.004)[:,None]; hw=.0016*(1-.75*q); b=len(V)
            for j in range(m_): V+=[Pn[j]-T*hw[j],Pn[j]+T*hw[j]]
            F+=[(b+2*j,b+2*j+1,b+2*j+3,b+2*j+2) for j in range(m_-1)]
    mesh('barbs',V,F,feather)
def snailshell(p,R0=.092,rot=.6,lean=62):
    """a garden snail: fast growing whorls that overlap, a low spire, growth ridges"""
    nt,ns=520,48; T=np.linspace(0,2*np.pi*4.6,nt); g=np.exp(-.118*(T[-1]-T)); th=np.linspace(0,2*np.pi,ns,endpoint=False)[None]; r=R0*g; c=(r*.52)[:,None]; tr_=r*.56*(1+.010*np.sin(T*31)+.006*np.sin(T*77)); tr_=tr_*(1+.07*np.clip((T-T[-1]+.35)/.35,0,1)); X=c+tr_[:,None]*np.cos(th); Z=tr_[:,None]*np.sin(th)*1.06+(R0-r)[:,None]*.80; co,si=np.cos(T)[:,None],np.sin(T)[:,None]; P=np.stack([X*co,X*si,Z],-1); a,b=math.cos(math.radians(lean)),math.sin(math.radians(lean)); P=np.stack([P[...,0],P[...,1]*a-P[...,2]*b,P[...,1]*b+P[...,2]*a],-1); q,w=math.cos(rot),math.sin(rot); P=np.stack([P[...,0]*q-P[...,1]*w,P[...,0]*w+P[...,1]*q,P[...,2]],-1); P[...,2]-=P[...,2].min()+.002; P+=np.array(p); uv=np.stack([np.broadcast_to(np.linspace(0,1,ns)[None],(nt,ns)),np.broadcast_to(T[:,None],(nt,ns))],-1); grid('snail',P,shellm,uv=uv,closed=True); return P,T
def spool(p,ax=.4,full=1.):
    a,b=math.cos(ax),math.sin(ax); Q=[(0,-.085),(.050,-.085),(.054,-.080),(.054,-.070),(.046,-.066),(.024,-.060),(.022,0),(.024,.060),(.046,.066),(.054,.070),(.054,.080),(.050,.085),(0,.085)]; ob=lathe('spool',Q,Mat('sp').set(Base_Color=(.23,.115,.045,1),Roughness=.5),(0,0,0),64,None,4); co=np.empty(len(ob.data.vertices)*3); ob.data.vertices.foreach_get('co',co); co=co.reshape(-1,3); tr=lambda c:np.stack([c[:,2]*a-c[:,1]*b,c[:,2]*b+c[:,1]*a,c[:,0]+.054],-1)+np.array(p); setv(ob,tr(co)); R=np.random.default_rng(2)
    n=int(46*full); t=np.linspace(0,n*2*np.pi,n*26); layer=.041*full+.0; z=.056*np.sin(t*.0285*(1+.0)) ; r=.028+layer*.36+.0035*np.sin(t*.031+1)+.0012*np.sin(t*.5); c=np.stack([r*np.cos(t),r*np.sin(t),z],-1); tube('wound',tr(c),.0030,silk,6); return tr(c)[-1]
def thread(P,mat=silk,r=.0026):
    P=np.asarray(P,float); q=[]
    for i in range(len(P)-1):
        a,b,c,d=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)]; u=np.linspace(0,1,18,endpoint=False)[:,None]; q.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u**2+(3*b-a-3*c+d)*u**3))
    tube('thread',np.vstack(q+[P[-1:]]),r,mat,7)
def dish(x,y,mat,s=1.,seed=0):
    p=tb(x,y); lathe('dish',np.array([(0,.0),(.040,.0),(.046,.006),(.075,.022),(.096,.042),(.100,.050),(.095,.051),(.070,.032),(.035,.018),(0,.016)])*s,clay if seed else pewter,p,72); lathe('pig',np.array([(0,.030),(.03,.029),(.055,.031),(.078,.037)])*s,mat,p,60,lambda R,Z,th:(R*(1+.10*np.sin(th*3+seed)+.05*np.sin(th*7)),Z+.004*np.sin(th*4+seed)*R/.08),6)
inkpot(-1.30,-.24); quill(tb(-1.262,-.25,.085),tb(-1.62,-.10,.98),.07,face=np.array(tb(.35,1.))-np.array(tb(0,0))); dish(-1.60,-.60,pig('lapis',(.012,.045,.36)),.90,0); RD=(-1.10,-1.04) if not LATE else (-1.43,-1.00); dish(*RD,pig('vermilion',(.62,.050,.015)),.72,1)
SNP=(.02,-1.08) if not LATE else (-1.10,-.80); SK=1.32;          # scene 19: in the strip of candlelight between the shadow of the inkwell and the shadow of the book
STK=[]; SNV=np.zeros((0,3))
if not LATE: snailshell(tb(-.86,-.74),.088,.5)
SNOB={}
Z_=np.load(os.path.join(ROOT,'assets/plates/s19/snail3d.npz')); K_=1.685e-4; XC=1300.; LX=lambda p:(XC-np.asarray(p,float))*K_; LZ=lambda p:(685.-np.asarray(p,float))*K_
def sstep(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def bendv(V,q,all_=False):
    """x forward, y away, z up, from the middle of the snail: the neck lifts (a), turns (b), stretches (f), is pulled in (d)"""
    V=np.asarray(V,float); x0,z0=LX(560.),LZ(420.); k=sstep((V[...,0]-x0)/(LX(-330.)-x0)); d=q['d']; a_=k*(q['a']-.42*d); b_=k*q['b']; dx=(V[...,0]-x0)*(1-.34*k*d)+k*q['f']; dz=(V[...,2]-z0)*(1-.18*k*d); y=V[...,1]; x1=dx*np.cos(a_)-dz*np.sin(a_); z1=dx*np.sin(a_)+dz*np.cos(a_); x2=x1*np.cos(b_)-y*np.sin(b_); y2=x1*np.sin(b_)+y*np.cos(b_); return np.stack([x0+x2,y2,np.maximum(z0+z1,.0014)],-1)
def wld(V): V=np.asarray(V,float); q0=np.array(tb(*SNP)); e1=np.array(tb(1,0))-np.array(tb(0,0)); e2=np.array(tb(0,1))-np.array(tb(0,0)); return q0+V[...,:1]*e1+V[...,1:2]*e2+V[...,2:3]*np.array([0,0,1.])
NTH=40; BTH=np.linspace(0,2*np.pi,NTH,endpoint=False)[None]; BX_=Z_['X']; BM,BHf=(Z_['top']+Z_['bot'])/2,(Z_['bot']-Z_['top'])/2; BW_=np.interp(BX_,[-689,-655,-600,-450,-300,-73,240,587,1000,1600,2200,2600,2753],[14,75,130,182,172,176,225,280,300,262,175,75,6])
def bodyv(q):
    gr_=np.clip(1-LZ(Z_['bot'])/.016,0,1)[:,None]; si,co=np.sin(BTH),np.cos(BTH); lo=np.clip(-si,0,1); rip=1+gr_*lo*(.05*np.sin(BX_/62.)[:,None]+.05*np.sin(BX_/31.+q['c'])[:,None]); y=BW_[:,None]*K_*co*(1+.42*gr_*lo**.6)*rip; z=LZ(BM)[:,None]+BHf[:,None]*K_*np.sign(si)*np.abs(si)**(.9); z=np.where((si<0),np.maximum(z,.0014+.0*z),z); x=np.repeat(LX(BX_)[:,None],NTH,1); return bendv(np.stack([x,y,z],-1),q)
def shellv(q):
    r_=lambda k:np.asarray(Z_['s_'+k]); X=LX(Z_['sx']+r_('px')); Zz=LZ(Z_['sy']+r_('py')-45.); F_=np.stack([X,-r_('H')*K_,Zz],-1); B_=np.stack([X,r_('back')*K_,Zz],-1); V=np.vstack([F_,B_[::-1][1:]]); zb,xb=LZ(330.),LX(1150.); t1=.20; dz=V[...,2]-zb; y=V[...,1]*math.cos(t1)+dz*math.sin(t1); z=zb+dz*math.cos(t1)-V[...,1]*math.sin(t1); dx=V[...,0]-xb; w=-q['s']; return np.stack([xb+dx*math.cos(w)-(z-zb)*math.sin(w)+.25*q['f'],y,zb+dx*math.sin(w)+(z-zb)*math.cos(w)],-1)
def tubev(C,r,seg=12):
    C=np.asarray(C,float); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; n=np.cross(T[0],(.3,1.,0.)); n/=np.linalg.norm(n); P=[]
    for i in range(len(C)): n=n-T[i]*(n@T[i]); n/=np.linalg.norm(n); b=np.cross(T[i],n); th=np.linspace(0,2*np.pi,seg,endpoint=False)[:,None]; P.append(C[i]+r[i]*(np.cos(th)*n+np.sin(th)*b))
    return np.array(P)
HORN=[('eyeL',-.022,.40,-.22,.092,.0074,.0047),('eyeR',.016,.02,.20,.096,.0074,.0047),('feelL',-.014,1.05,-.35,.034,.0046,.0030),('feelR',.014,1.15,.40,.034,.0046,.0030)]
def hornv(i,q):
    n,y,lean,spl,L_,r0,r1=HORN[i]; e=Z_['e_'+n]; h=(q['h1'],q['h2'],.5+.5*q['h1'],.5+.5*q['h2'])[i]; ex_=q['e'][i%2] if i<2 else 0.; v=np.linspace(0,1,12)[:,None]; d=np.array([math.sin(lean+ex_),spl,math.cos(lean+ex_)]); d/=np.linalg.norm(d); L_=L_*(.10+.90*h); C=np.array([LX(e[0]),y,LZ(e[1]+40.)])+v*L_*d+v**2*np.array([.010*(1 if i%2==0 else -.6),0,.004])*h; C=bendv(C,q); return C,(r0+(r1-r0)*v[:,0]**.7)*(1.+.25*(1-h))
def cap(name,rad,a0,a1,mat):
    t=np.linspace(a0,a1,14)[:,None]; p=np.linspace(0,2*np.pi,28,endpoint=False)[None]; return grid(name,np.stack([rad*np.sin(t)*np.cos(p),rad*np.sin(t)*np.sin(p),rad*np.cos(t)*np.ones_like(p)],-1),mat,closed=True)
def snailpose(t,c):
    """t: film time, c: the clock of the 3D frames. Every event where the sound has it (NOTES.md)"""
    q=PT.snail19(c); S0,S1=sm,smr; hold=S0(pr(t,12.45,12.7)); us=S1(pr(t,12.96,13.08))*(1-S1(pr(t,13.42,13.54))); bk=S1(pr(t,12.0,12.1))*(1-S1(pr(t,12.42,12.6))); br=S1(pr(t,13.79,14.0))*(1-S1(pr(t,14.03,14.11))); bl=S1(pr(t,14.03,14.12))*(1-.7*S1(pr(t,14.2,14.42))); bed=S1(pr(t,14.36,14.62)); ca_=q['cand']
    calm=.5+.5*math.sin(t*1.7); duck=q['duck'] if t<14.3 else .45*bed
    g=np.array([.80,-.02,.62]); flm=np.array([.22,.78,.60]); usv=np.array([-.05,.02,1.]); g=g*(1-ca_)+flm*ca_; g=g*(1-us)+usv*us; g=g*(1-bed)+np.array([-.1,-.45,.9])*bed; tl=.16*us
    return dict(a=.035*math.sin(t*1.25)+.20*ca_+.13*br-.20*bl-.20*bed-.10*us,b=.10*math.sin(t*.7)*(1-ca_)+.62*ca_-.50*us*ca_+.10*bl,f=-.040*br+.052*bl+q['head']*.8*(0 if t>13.7 else 1),d=duck,h1=q['h1'] if t<14.3 else 1-.6*bed,h2=q['h2'] if t<14.3 else 1-.6*bed,s=.035*br*1.6-.05*bl+.10*duck,c=t*5.,e=(.05*math.sin(t*1.9)+tl+.18*bl-.12*br,.05*math.sin(t*1.5+1)-tl*1.5+.18*bl-.12*br),g=g/np.linalg.norm(g),blink=(t%1. <0) or 13.17<=t<13.29 or 9.33<=t<9.43 or 12.17<=t<12.27 or t>14.62)
def livesnail():
    skin=Mat('snailskin').set(Roughness=.30,Coat_Weight=.85,Coat_Roughness=.07,Subsurface_Weight=.12,Subsurface_Scale=.012); c=skin.tex(os.path.join(ROOT,'assets/plates/s19/snail_body.png')); hs=skin.n('HueSaturation',_Saturation=1.10,_Value=1.45); skin.l(c.outputs[0],hs.inputs['Color']); skin.l(hs.outputs[0],skin.b.inputs['Base Color']); vo=skin.n('TexVoronoi',_Scale=95.); b0=skin.bump(vo.outputs[0],.32,.0026); n=skin.n('TexNoise',_Scale=26.,_Detail=5.); skin.bump(n.outputs[0],.35,.006,b0)
    plainskin=Mat('hornskin').set(Base_Color=(.20,.235,.115,1),Roughness=.32,Coat_Weight=.8,Coat_Roughness=.08); n=plainskin.n('TexNoise',_Scale=150.,_Detail=3.); r=plainskin.n('ValToRGB'); r.color_ramp.elements[0].position=.40; r.color_ramp.elements[1].position=.56; r.color_ramp.elements[0].color=(.045,.058,.030,1); r.color_ramp.elements[1].color=(.27,.33,.165,1); plainskin.l(n.outputs[0],r.inputs[0]); plainskin.l(r.outputs[0],plainskin.b.inputs['Base Color'])
    shl=Mat('shell19').set(Roughness=.26,Coat_Weight=.75,Coat_Roughness=.09); c=shl.tex(os.path.join(ROOT,'assets/plates/s19/snail_shell.png')); hs=shl.n('HueSaturation',_Saturation=1.12,_Value=1.55); shl.l(c.outputs[0],hs.inputs['Color']); shl.l(hs.outputs[0],shl.b.inputs['Base Color']); shl.bump(c.outputs[0],.35,.0035)
    q=snailpose(9.,PT.s19(9.) and 16.); BV=bodyv(q); uvb=np.stack([(np.repeat(BX_[:,None],NTH,1)+float(Z_['ox']))/float(Z_['bw']),1-(BM[:,None]-BHf[:,None]*np.sin(BTH)*.93+float(Z_['oy']))/float(Z_['bh'])],-1); SNOB['skin']=grid('snailbody',wld(BV),skin,uv=uvb,closed=True)
    r_=lambda k:np.asarray(Z_['s_'+k]); us_=np.stack([r_('px')/float(Z_['s_w']),1-r_('py')/float(Z_['s_h'])],-1); SNOB['shell']=[grid('snail',wld(shellv(q)),shl,uv=np.vstack([us_,us_[::-1][1:]]),closed=True,flip=True)]
    for i in range(4): C,r=hornv(i,q); SNOB.setdefault('horn',[]).append(grid('horn',wld(tubev(C,r)),plainskin,closed=True)); 
    white=Mat('eyewhite').set(Base_Color=(.86,.80,.66,1),Roughness=.18,Coat_Weight=1.,Coat_Roughness=.03,Subsurface_Weight=.2,Subsurface_Scale=.006); iris=Mat('iris').set(Base_Color=(.16,.062,.018,1),Roughness=.2,Coat_Weight=1.,Coat_Roughness=.03); pup=Mat('pupil').set(Base_Color=(.004,.003,.003,1),Roughness=.05,Coat_Weight=1.,Coat_Roughness=.02); RB=.0132
    for i in(0,1): e_=[cap('ball',RB,.0001,math.pi-.0001,white),cap('iris',RB*1.012,.0001,.66,iris),cap('pupil',RB*1.024,.0001,.47,pup),cap('lid',RB*1.05,.0001,math.pi-.0001,plainskin)]; SNOB.setdefault('eye',[]).append(e_)
    for i in(2,3): SNOB.setdefault('knob',[]).append(cap('knob',.0042,.0001,math.pi-.0001,plainskin))
    ink_=Mat('mouthline').set(Base_Color=(.012,.010,.006,1),Roughness=.4); SNOB['mouth']=grid('mouth',wld(tubev(mouthv(q),np.full(14,.0024)*np.sin(np.linspace(.35,np.pi-.35,14)),8)),ink_,closed=True)
    # its wet way: down the foot of the book, over the wood, round to its tail
    wet=Mat('wet'); wet.t.nodes.remove(wet.b); gl=wet.n('BsdfGlossy',_Roughness=.24); gl.inputs[0].default_value=(1,.97,.90,1); tp=wet.n('BsdfTransparent'); tp.inputs[0].default_value=(.80,.80,.80,1); nn=wet.n('TexNoise',_Scale=34.,_Detail=4.); bp=wet.n('Bump',_Strength=.55,_Distance=.006); wet.l(nn.outputs[0],bp.inputs['Height']); wet.l(bp.outputs[0],gl.inputs['Normal']); fr=wet.n('MapRange',**{'_From_Min':.34,'_From_Max':.62,'_To_Min':.14,'_To_Max':.52}); wet.l(nn.outputs[0],fr.inputs[0]); ms=wet.n('MixShader'); wet.l(fr.outputs[0],ms.inputs[0]); df_=wet.n('BsdfDiffuse'); df_.inputs[0].default_value=(.62,.58,.48,1); md=wet.n('MixShader',_0=.45); wet.l(df_.outputs[0],md.inputs[1]); wet.l(gl.outputs[0],md.inputs[2]); wet.l(tp.outputs[0],ms.inputs[1]); wet.l(md.outputs[0],ms.inputs[2]); wet.l(ms.outputs[0],wet.out.inputs[0])
    Pw=np.array([tb(*v) for v in((.01,-.665,.0016),(-.10,-.655,.0016),(-.26,-.60,.0016),(-.52,-.50,.0016),(-.82,-.445,.0016),(-1.10,-.45,.0016),(-1.31,-.52,.0016),(-1.425,-.65,.0016),(-1.41,-.765,.0016),(-1.33,-.80,.0016),(-1.22,-.80,.0016))]); n_=len(Pw); u=np.linspace(0,n_-1.001,260); i0=u.astype(int); f_=(u-i0)[:,None]; G=lambda i:Pw[np.clip(i,0,n_-1)]; a_,b_,c_,d_=G(i0-1),G(i0),G(i0+1),G(i0+2); C=.5*(2*b_+(c_-a_)*f_+(2*a_-5*b_+4*c_-d_)*f_**2+(3*b_-a_-3*c_+d_)*f_**3); T=np.gradient(C,axis=0); N_=np.stack([-T[:,1],T[:,0],0*T[:,0]],1); N_/=np.linalg.norm(N_,axis=1)[:,None]; w=.026*(1+.22*np.sin(np.arange(260)*.21)+.12*np.sin(np.arange(260)*.53+1)); SNOB['trail']=grid('trail',np.stack([C+N_*w[:,None]*k for k in np.linspace(-1,1,7)],1),wet)
    xe=float(C[0][0]); V=[]; 
    for y_,z_ in((-.4995,H+.001),(-.5015,H-.004),(-.5015,BT+.004),(-.504,BT+.0025),(-.528,BT+.0022),(-.5335,BT-.006),(-.5345,.004),(-.540,.0016),(float(C[0][1]),.0016)): V.append([(xe+(.024+.004*math.sin(z_*60+k))*k,y_,z_) for k in np.linspace(-1,1,7)])
    SNV=None
    def coll(n,obs): c=bpy.data.collections.new(n); [c.objects.link(x) for x in obs]; return c
    me=[SNOB['skin'],*SNOB['shell'],*SNOB['horn'],*[x for e in SNOB['eye'] for x in e],*SNOB['knob'],SNOB['mouth']]; cs,cb=coll('snail_only',me),coll('snail_wood',[bpy.data.objects['table']])
    for nm,at,E_,ang,sz,rc in(('snailkey',(-.55,-1.15,.95),SNL[0],36,.10,cs),('snailpool',(-.75,-1.15,.75),SNL[1],30,.12,cb)):
        L_=bpy.data.lights.new(nm,'SPOT'); L_.color=(1.,.66,.34); L_.spot_size=math.radians(ang); L_.spot_blend=1.; L_.shadow_soft_size=sz; q=bpy.data.objects.new(nm,L_); a_=mathutils.Vector(tb(SNP[0]+at[0],SNP[1]+at[1],at[2])); q.location=a_; q.rotation_euler=(mathutils.Vector(tb(SNP[0]+.05,SNP[1],.09))-a_).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(q); q.visible_camera=False; q.light_linking.receiver_collection=rc; q.light_linking.blocker_collection=cs; SNOB.setdefault('lights',[]).append((L_,E_))
def mouthv(q):
    px=np.linspace(-668,-520,14); u=(px+668)/148.; py=-232+62*np.sin(np.pi*np.clip(u*.8+.05,0,1))-18*u; i=lambda A:np.interp(px,BX_,A); s_=np.clip((i(BM)-py)/i(BHf),-.95,.95); y=-i(BW_)*np.sqrt(1-s_**2)*K_*1.025; return bendv(np.stack([LX(px),y,LZ(py)],-1),q)
def posesnail(P):
    q=snailpose(P.get('film',9.),P.get('now',16.)); setv(SNOB['skin'],wld(bodyv(q))); setv(SNOB['shell'][0],wld(shellv(q))); setv(SNOB['mouth'],wld(tubev(mouthv(q),np.full(14,.0024)*np.sin(np.linspace(.35,np.pi-.35,14)),8))); c,r,u,b=[np.array(v) for v in eye(P)]; g=r*q['g'][0]+u*q['g'][1]+b*q['g'][2]; rot=mathutils.Vector(g).to_track_quat('Z','Y')
    for i in range(4):
        C,rr=hornv(i,q); setv(SNOB['horn'][i],wld(tubev(C,rr))); tip=wld(C[-1:])[0]
        if i<2:
            for k,o_ in enumerate(SNOB['eye'][i]): o_.location=tuple(tip+np.array([0,0,.006])); o_.rotation_mode='QUATERNION'; o_.rotation_quaternion=rot; h=(q['h1'],q['h2'])[i]; o_.scale=(.55+.45*h,)*3; o_.hide_render=(k==3)!=bool(q['blink'] or h<.25)
        else: SNOB['knob'][i-2].location=tuple(tip)
    for L_,E_ in SNOB['lights']: L_.energy=E_*P['flame']
if LATE: import mathutils; SNL=[float(v) for v in os.environ.get('SNL','46,5').split(',')]; livesnail()
e=spool(tb(1.50,-.02),PSI+.35,1. if not LATE else .55); q=[e]+[np.array(tb(*v)) for v in(((1.36,-.20,.03),(1.50,-.42,.004),(1.62,-.70,.003),(1.36,-.86,.003),(1.44,-1.10,.003),(1.18,-1.22,.003),(.86,-1.10,.003),(.60,-1.24,.004)) if not LATE else ((1.36,-.20,.03),(1.50,-.42,.004),(1.62,-.70,.003),(1.36,-.86,.003),(1.44,-1.10,.003),(1.10,-1.20,.003),(.62,-1.06,.003),(.16,-1.20,.003),(-.20,-1.08,.003),(-.48,-.92,.003),(-.60,-.68,.003),(-.84,-.54,.003),(-1.14,-.56,.003),(-1.345,-.75,.003),(-1.26,-.98,.003),(-1.03,-1.035,.004)))]
thread(q); nd=np.array([tb(.60,-1.24,.006),tb(.33,-1.17,.005)] if not LATE else [tb(-1.03,-1.035,.008),tb(-.64,-.985,.008)]); tube('needle',np.vstack([nd[0]+(nd[1]-nd[0])*u for u in np.linspace(0,1,14)]),[.0036]*2+list(np.linspace(.0038,.0006,12)) if not LATE else [.0072]*2+list(np.linspace(.0070,.0012,12)),metal('steel',(.62,.60,.56),.2) if not LATE else Mat('steel').set(Base_Color=(.90,.87,.80,1),Metallic=.75,Roughness=.38),10)
if LATE:
    # the glare of the candle on the leather is its own light, so that it can be turned down until the tooling shows
    cf=bpy.data.collections.new('cover_only'); cf.objects.link(front); cr=bpy.data.collections.new('all_but_cover'); [cr.objects.link(x) for x in list(S.objects) if x.type=='MESH' and x!=front]; lo_.light_linking.receiver_collection=cr; CV=[]
    for nm in('cover_d','cover_g'):
        L_=bpy.data.lights.new(nm,'POINT'); L_.color=ld.color; L_.shadow_soft_size=.028; q_=bpy.data.objects.new(nm,L_); S.collection.objects.link(q_); q_.visible_camera=False; q_.light_linking.receiver_collection=cf; CV.append((L_,q_))
    CV[0][1].visible_glossy=False; CV[1][1].visible_diffuse=False
    WB=area('bounce',tb(-2.5,-2.3,.95),tb(-.2,-.5,.12),1.1,0.,(1.,.62,.32)); BNC=float(os.environ.get('BNC','15'))          # warm light thrown back by the table and the wall on the left: page edges, clasps, the shadow side of the shell
# ------------------------------------------------------------ camera and one frame
cam=bpy.data.cameras.new('cam'); co_=bpy.data.objects.new('cam',cam); S.collection.objects.link(co_); S.camera=co_; cam.sensor_width=36; cam.clip_start=.01
import mathutils
def pose(P):
    c,r,u,b=eye(P); co_.matrix_world=mathutils.Matrix(((r[0],u[0],b[0],c[0]),(r[1],u[1],b[1],c[1]),(r[2],u[2],b[2],c[2]),(0,0,0,1))); cam.lens=P['lens']; cam.dof.use_dof=P['fstop']<20; cam.dof.aperture_fstop=P['fstop']*.030/ (1/ .30) if False else P['fstop']; cam.dof.focus_distance=P.get('focus',P['dist']*.94)
    hinge.rotation_euler=(0,-P['theta'],0); op=sm(P['theta']/2.6); setv(spineo,spinev(op)); [setv(q,f_(op,j)) for q,j,f_ in caps]
    n=len(leaves)
    for i,ob in enumerate(leaves):
        E=P['leaves'][i] if i<len(P['leaves']) else 0.
        if P.get('close',0)>0: s=np.linspace(0,1,56)[None]; fE=min(1.,P['theta']/TMAX); e=np.clip(fE**(1.+.07*(i+1)+.30*s*(1-fE))*np.ones((22,1)),0,1)*(1. if E>.5 else 0.)
        else: e=prog_leaf(E,i)
        setv(ob,curve_leaf(e,.030-.0016*i-.0005,i*1.9+.4,lay=.004+.0022*i))
    for ob,e in zip(straps,P['straps']): setv(ob,strapmesh(e))
    setv(flame,flameverts(P)); flame.hide_render=P['flame']<.02; fp=flame_pos(P); bx,by=P['bend']; lo_.location=(fp[0]+bx*.03,fp[1]+by*.03,fp[2]-.02*(1-min(1,P['flame']))); ld.energy=105.*P['flame']*P.get('lit',1.); w_=P.get('warm',0.); ld.shadow_soft_size=mix(.028,.075,w_)
    if LATE:
        for (L_,q_),e in zip(CV,(1.,mix(1.,.34,w_))): L_.energy=ld.energy*e; L_.shadow_soft_size=ld.shadow_soft_size; q_.location=lo_.location
        WB.data.energy=BNC*w_*P['flame']
    for q,e in FL: q.data.energy=e*P.get('fill',1.)
    posesnail(P)
    ws.inputs[1].default_value=.55*P['flame']; wick.b.inputs['Emission Strength'].default_value=P.get('ember',2.)
nodes=None
def outputs(tmp):
    S.use_nodes=True; vl=S.view_layers[0]; 
    if 'page' not in [x.name for x in vl.aovs]: q=vl.aovs.add(); q.name='page'; q.type='COLOR'
    nt=S.node_tree; nt.nodes.clear(); rl=nt.nodes.new('CompositorNodeRLayers'); fo=nt.nodes.new('CompositorNodeOutputFile'); fo.base_path=tmp; fo.format.file_format='OPEN_EXR'; fo.format.color_depth='32'; fo.format.exr_codec='NONE'; fo.file_slots.clear(); fo.file_slots.new('rgb_'); fo.file_slots.new('page_'); nt.links.new(rl.outputs['Image'],fo.inputs[0]); nt.links.new(rl.outputs['page'],fo.inputs[1])
if o.dry:
    for x in((0.,1.3,3.7,4.3,5.,8.) if not LATE else (11.,12.6,14.,16.,17.3,19.,19.5)): pose(getattr(PT,o.which)(x))
    print('DRY OK'); sys.stdout.flush(); os._exit(0)
if o.which=='s01' and o.a==0 and os.path.exists('logs/s01_samples'): o.samples=int(open('logs/s01_samples').read()); o.chunk=118
HH=o.h or round(o.w*9/16); gpu(S,o.samples,o.w,HH,adaptive=.05); S.cycles.max_bounces=5; S.cycles.diffuse_bounces=3; S.cycles.glossy_bounces=3; S.cycles.transmission_bounces=2; S.cycles.transparent_max_bounces=6; S.cycles.caustics_reflective=False; S.cycles.caustics_refractive=False; S.cycles.sample_clamp_indirect=3.; S.view_settings.view_transform='Raw'
S.render.image_settings.file_format='PNG'; S.render.use_compositing=True
sys.path.insert(0,os.path.join(ROOT,'scenes','s19')); import clock19
def fn(t):
    c=clock19.clock(t); P=PT.s19(min(c,PT.TEND)); P['film']=t; P['now']=min(c,PT.TEND); h=clock19.hold(t)
    if h>0: P['bend']=(P['bend'][0]+h*(.34*PT.nz(t*1.6,31)+.16*PT.nz(t*4.3,32)),P['bend'][1]+h*.2*PT.nz(t*2.2,33)); P['flame']*=1+(PT.flick(t)-1)*h
    return P
os.makedirs(o.out,exist_ok=True); tmp=os.path.abspath(os.path.join(o.out,'_tmp' if o.which not in('s19pull','s19snail','s19leaves') else f'_tmp{os.getpid()}')); os.makedirs(tmp,exist_ok=True); outputs(tmp)
if o.blend: pose(fn(1.)); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(o.blend))
def boxes(P):
    ST=straps if not o.snail else []
    if o.snail: P=dict(P,theta=9.)
    """what changed since these frames were rendered: the clasps, and in scene 19 the snail. In fractions of the picture, y from the top"""
    c,r,u,b=[np.array(x) for x in eye(P)]; F_=P['lens']/36; o_=[]; V=[]
    for ob in ST: co=np.empty(len(ob.data.vertices)*3); ob.data.vertices.foreach_get('co',co); V.append(co.reshape(-1,3)+np.array(ob.location))
    if P['theta']<1.75:                               # and the two plates on the cover
        R_=np.array(mathutils.Euler((0,-P['theta'],0)).to_matrix()); h_=np.array(hinge.location); V.append(np.array([R_@(np.array([BW*x_+HX,(.5-cy_)*BH+dy_,H+BT+dz_])-h_)+h_ for cy_ in(.27,.73) for x_ in(.80,1.02) for dy_ in(-.075,.075) for dz_ in(-.04,.012)]))
    for v in(([np.vstack(V)] if V else [])+([SNV] if len(SNV) else [])):
        q=v-c; z=-(q@b); k=z>.03
        if not k.any(): continue
        x=.5+F_*(q@r)[k]/z[k]; y=.5-F_*(q@u)[k]/z[k]*16/9; x0,x1,y0,y1=max(0,x.min()-.014),min(1,x.max()+.014),max(0,y.min()-.022),min(1,y.max()+.022)
        if x1-x0>.012 and y1-y0>.012 and x1>0 and y1>0 and x0<1 and y0<1: o_.append((x0,x1,y0,y1))
    if len(o_)==2:
        a,b_=o_; j=(min(a[0],b_[0]),max(a[1],b_[1]),min(a[2],b_[2]),max(a[3],b_[3])); A=lambda q:(q[1]-q[0])*(q[3]-q[2])
        if A(j)<1.25*(A(a)+A(b_)): o_=[j]
    return o_
VER=6 if o.snail else 3
def shoot(P,dst,f,t=None,box=None):
    hinge.animation_data_clear(); S.render.use_motion_blur=False
    if t is not None and abs(fn(t+.02)['theta']-fn(t-.02)['theta'])>.02:                      # the heavy board blurs as it falls
        S.render.use_motion_blur=True; S.render.motion_blur_shutter=.5
        for k in(-1,0,1): hinge.rotation_euler=(0,-fn(t+k/24)['theta'],0); hinge.keyframe_insert('rotation_euler',frame=f+k)
    S.frame_set(f); pose(P); t=time.time(); S.render.use_border=box is not None; S.render.use_crop_to_border=False
    if box: S.render.border_min_x,S.render.border_max_x,S.render.border_min_y,S.render.border_max_y=box[0],box[1],1-box[3],1-box[2]
    S.render.filepath=os.path.join(tmp,'x.png'); bpy.ops.render.render(); D={}
    for k in('rgb','page'):
        p=os.path.join(tmp,f'{k}_{f:04d}.exr'); i=bpy.data.images.load(p); i.colorspace_settings.name='Non-Color'; iw,ih=i.size; q=np.empty(iw*ih*4,np.float32); i.pixels.foreach_get(q); D[k]=q.reshape(ih,iw,4)[::-1,:,:3]; bpy.data.images.remove(i); os.remove(p)
    if box: return D,time.time()-t
    np.savez(dst+'.tmp.npz',p=np.int8(3),rgb=D['rgb'].astype(np.float16),page=np.clip(D['page']*65535,0,65535).astype(np.uint16)); os.replace(dst+'.tmp.npz',dst+'.npz'); print('FRAME',os.path.basename(dst),round(time.time()-t,2),flush=True)
def fresh(d):
    """3 = rendered since the letters were taken off the clasps, the cover plates and the leaves; older frames are replaced in place"""
    if not os.path.exists(d): return False
    with np.load(d) as z: return 'p' in z.files and int(z['p'])>=3
t0=time.time()
if o.which=='s19wood':
    # the wood at the foot of the page once more, four times finer, seen by the camera of the big light picture (path.plate): for the close view of the snail on the table
    for x in [SNOB['skin'],*SNOB['shell'],*SNOB['horn'],*[x for e in SNOB['eye'] for x in e],*SNOB['knob'],SNOB['mouth'],SNOB['trail']]: x.hide_render=True
    bx=(.252,.675,.788,.956); r_=S.render; r_.resolution_x,r_.resolution_y,r_.resolution_percentage=9600,5400,100; r_.use_border=True; r_.use_crop_to_border=True; r_.border_min_x,r_.border_max_x,r_.border_min_y,r_.border_max_y=bx[0],bx[1],1-bx[3],1-bx[2]; S.frame_set(1); P=PT.plate(); P['lens']*=.8; P['film']=9.; P['now']=16.; pose(P)
    for x in [SNOB['skin'],*SNOB['shell'],*SNOB['horn'],*[x for e in SNOB['eye'] for x in e],*SNOB['knob'],SNOB['mouth'],SNOB['trail']]: x.hide_render=True
    r_.filepath=os.path.join(tmp,'x.png'); bpy.ops.render.render(); p=os.path.join(tmp,'rgb_0001.exr'); i=bpy.data.images.load(p); i.colorspace_settings.name='Non-Color'; iw,ih=i.size; q=np.empty(iw*ih*4,np.float32); i.pixels.foreach_get(q); np.savez(os.path.abspath('assets/plates/s19/wood_close.npz'),rgb=q.reshape(ih,iw,4)[::-1,:,:3].astype(np.float16),box=(np.array(bx)-.5)*1.25+.5); print('FRAME wood',iw,ih,round(time.time()-t0,1),flush=True)
elif o.which=='s19pull':
    # round 2: the one movement back (pull19.py). File 1000+k is film frame k. No trail; the modelled snail only from the join on (before it, scene.py paints the snail)
    import pull19 as QP
    ME_=[SNOB['skin'],*SNOB['shell'],*SNOB['horn'],*[x for e in SNOB['eye'] for x in e],*SNOB['knob'],SNOB['mouth']]; SNOB['trail'].hide_render=True; pose0=pose; fn0=fn; KJ=round(QP.TJ*24)
    def pose(P):
        for x in ME_: x.hide_render=False
        pose0(P)
        if P.get('snail')==0:
            for x in ME_: x.hide_render=True
    for k in (QP.frames() if not os.environ.get('REV') else QP.frames()[::-1]):          # REV: from the end (the CPU helps while the GPU line is long)
        d=os.path.abspath(os.path.join(o.out,f'{1000+k:05d}'))
        if os.path.exists(d+'.npz') or (o.t and str(k) not in o.t.split(',')): continue
        if time.time()-t0>o.chunk: print('CHUNK DONE'); sys.stdout.flush(); os._exit(3)
        if k<KJ: fn=QP.cam; shoot(fn(k/24),d,k+1,k/24)
        else: fn=fn0; v=QP.v1(k/24); shoot(fn(v),d,k+1,v)
elif o.which=='s19leaves':
    # version 3, round 2: the movement back with its slower leaves, one picture for each FILM frame (pull19.OTF); no snail in it. File: film frame
    import pull19 as QP; from quality import cap as qcap; W0_,H0_,SP_=qcap(1920,1080,int(os.environ.get('SPP','20'))); S.render.resolution_x,S.render.resolution_y=W0_,H0_; S.cycles.samples=SP_; fn=QP.cam; SNOB['trail'].hide_render=True; pose0=pose; ME_=[SNOB['skin'],*SNOB['shell'],*SNOB['horn'],*[x for e in SNOB['eye'] for x in e],*SNOB['knob'],SNOB['mouth']]
    def pose(P):
        pose0(P)
        for x in ME_: x.hide_render=True
    for k in range(QP.SEG0,QP.SEG0+QP.SEGN):
        d=os.path.abspath(os.path.join(o.out,f'{k:05d}'))
        if os.path.exists(d+'.npz') or (o.t and str(k) not in o.t.split(',')): continue
        if time.time()-t0>o.chunk: print('CHUNK DONE'); sys.stdout.flush(); os._exit(3)
        shoot(fn(QP.OTF[k]/24),d,k+1,None)
elif o.which=='s19snail':
    # version 3, round 1: only the living snail, from the edge of the leaf to the join (walk19.py), with the light of the candle and its shadow: a small box round it, once with it (A), once without (B), and what it covers (m). scene.py lays it over the pictures that are there. File: OLD film clock * 24
    import walk19 as WK, pull19 as QP; from quality import cap as qcap; W0_,H0_,SP_=qcap(1920,1080,int(os.environ.get('SPP','40'))); S.cycles.samples=SP_
    if os.environ.get('CPUR'): S.cycles.device='CPU'; S.cycles.denoising_use_gpu=False; S.render.threads_mode='FIXED'; S.render.threads=6          # in the line for the processor (kit.gpuq cpu), when the one for the graphics card is long
    ME_=[SNOB['skin'],*SNOB['shell'],*SNOB['horn'],*[x for e in SNOB['eye'] for x in e],*SNOB['knob'],SNOB['mouth']]; SNOB['trail'].hide_render=True; TBL=bpy.data.objects['table']; REST_=[x for x in S.objects if x.type=='MESH' and x not in ME_ and x is not TBL and x is not SNOB['trail']]; LK=[(L_,E_,next(q for q in S.objects if q.data==L_)) for L_,E_ in SNOB['lights']]; LK=[(a_,e_,q_,np.array(q_.location),q_.rotation_euler.copy()) for a_,e_,q_ in LK]
    for m_ in {x.data.materials[0] for x in ME_}: n_=m_.node_tree.nodes.new('ShaderNodeOutputAOV'); n_.aov_name='snl'; n_.inputs['Color'].default_value=(1,1,1,1)
    q=S.view_layers[0].aovs.add(); q.name='snl'; q.type='COLOR'; nt=S.node_tree; fo=next(n for n in nt.nodes if n.type=='OUTPUT_FILE'); rl=next(n for n in nt.nodes if n.type=='R_LAYERS'); fo.file_slots.new('snl_'); nt.links.new(rl.outputs['snl'],fo.inputs[2]); NOW={}; BOX3=[]
    fl_=bpy.data.lights.new('snailfill','SPOT'); fl_.color=(1.,.72,.44); fl_.spot_size=math.radians(60); fl_.spot_blend=1.; fl_.shadow_soft_size=.5; fq_=bpy.data.objects.new('snailfill',fl_); S.collection.objects.link(fq_); fq_.visible_camera=False; fq_.light_linking.receiver_collection=bpy.data.collections['snail_only']; fq_.visible_glossy=False
    KD=[float(v) for v in os.environ.get('KD','.62,.42,.72').split(',')]; KE,FE,PE=[float(v) for v in os.environ.get('KFP','1.0,3.,.5').split(',')]          # from where the light of the candle comes to it at the end (table directions: right, away, up); strength of this light, of the soft one from the front, of the one on the wood
    def lamps(mid,j,P):
        """one light, from the side of the candle; a weak soft one from the front keeps the dark side alive"""
        D0=np.array([-.62,.66,.80]); D1=np.array(tb(KD[0],KD[1],0.))-np.array(tb(0.,0.,0.)); D1[2]=KD[2]; D=D0*(1-j)+D1*j; F=np.array(tb(-.35,-1.1,0.))-np.array(tb(0.,0.,0.)); F[2]=.55
        for (L_,E_,q_,at0,ro0) in LK: at=mid+D*(1. if L_.name=='snailkey' else .95); q_.location=tuple(at); q_.rotation_euler=(mathutils.Vector(mid)-mathutils.Vector(at)).to_track_quat('-Z','Y').to_euler(); L_.energy=E_*P['flame']*(KE*.9 if L_.name=='snailkey' else PE)
        at=mid+F; fq_.location=tuple(at); fq_.rotation_euler=(mathutils.Vector(mid)-mathutils.Vector(at)).to_track_quat('-Z','Y').to_euler(); fl_.energy=FE*P['flame']
    def latesnail(P):
        import snailgeo as SG
        t=NOW['t']; q=WK.late(t); st=WK.stand(t); w=lambda V:SG.place(V,st); B,Sh=w(bodyv(q)),w(shellv(q)); setv(SNOB['skin'],B); setv(SNOB['shell'][0],Sh); setv(SNOB['mouth'],w(tubev(mouthv(q),np.full(14,.0024)*np.sin(np.linspace(.35,np.pi-.35,14)),8))); c,rr_,u,b=[np.array(v) for v in eye(P)]; g=rr_*q['g'][0]+u*q['g'][1]+b*q['g'][2]; rot=mathutils.Vector(g).to_track_quat('Z','Y'); BOX3[:]=[B.reshape(-1,3),Sh.reshape(-1,3)]
        for i in range(4):
            Ch,rr=hornv(i,q); tv=w(tubev(Ch,rr)); setv(SNOB['horn'][i],tv); tip=w(Ch[-1:])[0]; BOX3.append(tv.reshape(-1,3))
            if i<2:
                for k,o_ in enumerate(SNOB['eye'][i]): o_.location=tuple(tip+np.array([0,0,.006])); o_.rotation_mode='QUATERNION'; o_.rotation_quaternion=rot; h=(q['h1'],q['h2'])[i]; o_.scale=(.55+.45*h,)*3; o_.hide_render=(k==3)!=bool(q['blink'] or h<.25)
            else: SNOB['knob'][i-2].location=tuple(tip); SNOB['knob'][i-2].scale=(1.,)*3
        lamps(np.array([*np.median(B.reshape(-1,3)[:,:2],0),.08]),1.,P)
    def posesnail(P):
        if NOW.get('late'): return latesnail(P)
        t=NOW['t']; tl=WK.clk(t); q=WK.life(tl); j=PT.sm(PT.pr(tl,9.55,9.95))
        if j>0:
            e=WK.late(tl)
            for k in q: q[k]=(tuple(a_*(1-j)+b_*j for a_,b_ in zip(q[k],e[k])) if isinstance(q[k],tuple) else (q[k] if j<.5 else e[k]) if k=='blink' else q[k]*(1-j)+e[k]*j)
        f,C,T,sd=WK.spine(tl); s=WK.scale(tl); r=WK.roll(tl); Nu=np.stack([T[:,1],-T[:,0]],1)*sd; cr,sr=math.cos(r),math.sin(r)
        def raw(V,rigid=None):
            V=np.asarray(V,float); fw=WK.PXA-(XC-V[...,0]/K_); a=fw if rigid is None else np.full(fw.shape,rigid); i=lambda A:np.stack([np.interp(a,f,A[:,k]) for k in(0,1)],-1); c=i(C); n=i(Nu); n/=np.linalg.norm(n,axis=-1)[...,None]
            if rigid is not None: c=c+i(T)*((fw-rigid)*K_*s)[...,None]
            y,z=V[...,1:2]*s,V[...,2:3]*s; return np.concatenate([c+n*(y*cr+z*sr),-y*sr+z*cr],-1)          # to us = -y; its up = z
        B,Sh=raw(bodyv(q)),raw(shellv(q),WK.PXA-WK.PXS); up=np.array([0,0,max(0.,.0012-min(B[...,2].min(),Sh[...,2].min()))]); w=lambda V:raw(V)+up; setv(SNOB['skin'],B+up); setv(SNOB['shell'][0],Sh+up); setv(SNOB['mouth'],w(tubev(mouthv(q),np.full(14,.0024)*np.sin(np.linspace(.35,np.pi-.35,14)),8)))
        c,rr_,u,b=[np.array(v) for v in eye(P)]; g=rr_*q['g'][0]+u*q['g'][1]+b*q['g'][2]; rot=mathutils.Vector(g).to_track_quat('Z','Y'); BOX3[:]=[(B+up).reshape(-1,3),(Sh+up).reshape(-1,3)]
        for i in range(4):
            Ch,rr=hornv(i,q); tv=w(tubev(Ch,rr)); setv(SNOB['horn'][i],tv); tip=w(Ch[-1:])[0]; BOX3.append(tv.reshape(-1,3))
            if i<2:
                for k,o_ in enumerate(SNOB['eye'][i]): o_.location=tuple(tip); o_.rotation_mode='QUATERNION'; o_.rotation_quaternion=rot; h=(q['h1'],q['h2'])[i]; o_.scale=((.55+.45*h)*s,)*3; o_.hide_render=NOW['b'] or (k==3)!=bool(q['blink'] or h<.25)
            else: SNOB['knob'][i-2].location=tuple(tip); SNOB['knob'][i-2].scale=(s,)*3
        lamps(np.array([*np.median(C[30:120],0),.05]),PT.sm(PT.pr(tl,8.,9.6)),P)
    def one(P,f,box):
        S.frame_set(f); pose(P); S.render.use_border=True; S.render.use_crop_to_border=True; S.render.border_min_x,S.render.border_max_x,S.render.border_min_y,S.render.border_max_y=box; S.render.filepath=os.path.join(tmp,'x.png'); bpy.ops.render.render(); D={}
        for k in('rgb','page','snl'):
            p=os.path.join(tmp,f'{k}_{f:04d}.exr'); i=bpy.data.images.load(p); i.colorspace_settings.name='Non-Color'; iw,ih=i.size; q=np.empty(iw*ih*4,np.float32); i.pixels.foreach_get(q); D[k]=q.reshape(ih,iw,4)[::-1,:,:3].copy(); bpy.data.images.remove(i); os.remove(p)
        return D
    if os.environ.get('LATE'):          # from the join on: the whole picture inside a box round the old and the new snail, in the room of that moment; scene.py lays it over the kept pictures. File: 1 + film frame
        old_=lambda P:np.vstack([wld(bodyv(q)).reshape(-1,3) for q in(snailpose(P['film'],P['now']),)]+[wld(shellv(snailpose(P['film'],P['now'])))])
        for k,(k0,tr,tp_) in WK.lateframes().items():
            d=os.path.abspath(os.path.join(o.out,f'1{k:05d}'))
            if k!=k0 or os.path.exists(d+'.npz') or (o.t and str(k) not in o.t.split(',')): continue
            if time.time()-t0>o.chunk: print('CHUNK DONE'); sys.stdout.flush(); os._exit(3)
            t1=time.time(); NOW.update(t=tp_,b=False,late=True); P=fn(QP.v1(tr)); S.render.resolution_x,S.render.resolution_y=1920,1080; pose(P); V=np.vstack(BOX3+[old_(P)]); c,r_,u,b=[np.array(x) for x in eye(P)]; q=V-c; z=-(q@b); F_=P['lens']/36*1920; X=960+F_*(q@r_)/z; Y=540-F_*(q@u)/z; x0,x1,y0,y1=max(0,int(X.min()-90)),min(1920,int(X.max()+70)),max(0,int(Y.min()-50)),min(1080,int(Y.max()+90))
            assert (x1-x0)*(y1-y0)<=W0_*H0_,(x0,x1,y0,y1); e=.01; A=one(P,1,((x0+e)/1920,(x1-e)/1920,(1080-y1+e)/1080,(1080-y0-e)/1080)); np.savez(d+'.tmp.npz',A=A['rgb'].astype(np.float16),m=(A['snl'][...,0].clip(0,1)*255).round().astype(np.uint8),page=np.clip(A['page']*65535,0,65535).astype(np.uint16),box=np.array((x0,x1,y0,y1),float)); os.replace(d+'.tmp.npz',d+'.npz'); print('FRAME',k,A['rgb'].shape,round(time.time()-t1,2),flush=True)
        print('ALL DONE'); sys.stdout.flush(); os._exit(0)
    for t in (WK.TIMES[::-1] if os.environ.get('REV') else WK.TIMES):
        k=WK.key(t); d=os.path.abspath(os.path.join(o.out,f'{k:05d}'))
        if os.path.exists(d+'.npz') or (o.t and str(k) not in o.t.split(',')): continue
        if time.time()-t0>o.chunk: print('CHUNK DONE'); sys.stdout.flush(); os._exit(3)
        t1=time.time(); NOW.update(t=t,b=False); top=t<QP.TN-1e-6; P=QP.cam(max(t,QP.TN)); W_,H_=(W0_,H0_) if top else (1920,1080); S.render.resolution_x,S.render.resolution_y=W_,H_
        for x in REST_: x.hide_render=t<8.2 or x.name.startswith('flame'); x.visible_shadow=not(t<float(os.environ.get('NOSH','9.6')))
        if top:
            tl=WK.clk(t); P.update(el=math.pi/2,az=0.,lens=220.,target=(0.,0.,0.),fstop=22,focus=2.); P['dist']=3.; P['film']=9.; pose(P); V=np.vstack(BOX3); U=1.5*2320/WK.KT; ML,MR,MT,MB=110,150,190,130; lo,hi=V[:,:2].min(0),V[:,:2].max(0); PXB=U*min(1.,(W_-6)/((hi[0]-lo[0])*U+ML+MR),(H_-6)/((hi[1]-lo[1])*U+MT+MB)); lo=lo-np.array([ML,MB])/U; hi=hi+np.array([MR,MT])/U          # all of the snail and of its shadow, however long it is: the scale gives way
            P['target']=(float(lo[0]+hi[0])/2,float(lo[1]+hi[1])/2,0.); P['dist']=220/36*W_/PXB; pose(P); q_=PXB/U; V=np.vstack(BOX3); X=W_/2+(V[:,0]-P['target'][0])*PXB; Y=H_/2-(V[:,1]-P['target'][1])*PXB; x0,x1,y0,y1=max(0,int(X.min()-ML*q_)),min(W_,int(X.max()+MR*q_)),max(0,int(Y.min()-MT*q_)),min(H_,int(Y.max()+MB*q_)); e=.01; bx=((x0+e)/W_,(x1-e)/W_,(H_-y1+e)/H_,(H_-y0-e)/H_); gx=lambda v:P['target'][0]+(v-W_/2)/PXB; gy=lambda v:P['target'][1]-(v-H_/2)/PXB; page_box=(gx(x0),gx(x1),gy(y1),gy(y0))
        else:
            pose(P); V=np.vstack(BOX3); c,r_,u,b=[np.array(x) for x in eye(P)]; q=V-c; z=-(q@b); F_=P['lens']/36*1920; X=960+F_*(q@r_)/z; Y=540-F_*(q@u)/z; x0,x1,y0,y1=max(0,int(X.min()-110)),min(1920,int(X.max()+190)),max(0,int(Y.min()-60)),min(1080,int(Y.max()+120)); x1-=(x1-x0)%2; y1-=(y1-y0)%2
            assert (x1-x0)*(y1-y0)<=W0_*H0_,(x0,x1,y0,y1); e=.01; bx=((x0+e)/1920,(x1-e)/1920,(1080-y1+e)/1080,(1080-y0-e)/1080); page_box=(x0,x1,y0,y1)
        A=one(P,1,bx); NOW['b']=True
        for x in ME_: x.hide_render=True
        B=one(P,1,bx)
        for x in ME_: x.hide_render=False
        np.savez(d+'.tmp.npz',A=A['rgb'].astype(np.float16),B=B['rgb'].astype(np.float16),m=(A['snl'][...,0].clip(0,1)*255).round().astype(np.uint8),box=np.array(page_box,float),top=top); os.replace(d+'.tmp.npz',d+'.npz'); print('FRAME',k,A['rgb'].shape,round(time.time()-t1,2),flush=True)
elif o.which=='s19jobs':
    for l in open('scenes/s19/jobs.txt'):
        if not l.strip(): continue
        w_=l.split(); bx=tuple(float(v) for v in w_[3].split(',')) if len(w_)>3 else None
        for f in range(int(w_[0]),int(w_[1]),int(w_[2])):
            d=os.path.abspath(os.path.join(o.out,f'{1000+f:05d}'))
            if os.path.exists(d+'.npz'): continue
            if time.time()-t0>o.chunk: print('CHUNK DONE'); sys.stdout.flush(); os._exit(3)
            if bx is None: shoot(fn(f/24),d,f+1,f/24); continue
            t1=time.time(); D,_=shoot(fn(f/24),d,f+1,f/24,bx); N=D['rgb']
            if N.shape[:2]!=(HH,o.w): full=np.zeros((HH,o.w,3),np.float32); X_,Y_=int(round(bx[0]*o.w)),int(round(bx[2]*HH)); full[Y_:Y_+N.shape[0],X_:X_+N.shape[1]]=N[:HH-Y_,:o.w-X_]; N=full
            np.savez(d+'.tmp.npz',p=np.int8(3),box=np.array(bx),rgb=N.astype(np.float16)); os.replace(d+'.tmp.npz',d+'.npz'); print('FRAME',f,round(time.time()-t1,2),flush=True)
elif o.patch:
    for f in range(o.a,o.b,o.step):
        d=os.path.abspath(os.path.join(o.out,f'{f:05d}.npz'))
        if os.path.exists(d): z=np.load(d)
        elif o.snail and all(os.path.exists(os.path.join(o.out,f'{g:05d}.npz')) for g in(f-1,f+1)):          # only the snail moves here: the rest is the mean of the two neighbours
            q=[np.load(os.path.join(o.out,f'{g:05d}.npz')) for g in(f-1,f+1)]; z=dict(rgb=((q[0]['rgb'].astype(np.float32)+q[1]['rgb'])*.5).astype(np.float16),page=((q[0]['page'].astype(np.uint32)+q[1]['page'])//2).astype(np.uint16)); [x.close() for x in q]
        else: continue
        if 'p' in getattr(z,'files',()) and int(z['p'])>=VER: continue
        if time.time()-t0>o.chunk: print('CHUNK DONE'); sys.stdout.flush(); os._exit(3)
        t1=time.time(); P=fn(f/24); rgb=z['rgb'].astype(np.float32); pg=z['page']; hh,ww=rgb.shape[:2]; assert (ww,hh)==(o.w,HH),(ww,hh); pose(P); BX=boxes(P)
        if not BX: continue
        for bx in BX:
            D,_=shoot(P,d,f+1,f/24,bx); N=D['rgb']; x0,x1,y0,y1=int(np.ceil(bx[0]*ww))+1,int(bx[1]*ww)-1,int(np.ceil(bx[2]*hh))+1,int(bx[3]*hh)-1
            if N.shape[:2]!=(hh,ww): full=np.zeros_like(rgb); X_,Y_=int(round(bx[0]*ww)),int(round(bx[2]*hh)); full[Y_:Y_+N.shape[0],X_:X_+N.shape[1]]=N[:hh-Y_,:ww-X_]; N=full
            w=np.zeros((hh,ww),np.float32); gx=np.minimum(np.arange(ww)-x0+1 if x0>2 else 99,x1-np.arange(ww) if x1<ww-3 else 99); gy=np.minimum(np.arange(hh)-y0+1 if y0>2 else 99,y1-np.arange(hh) if y1<hh-3 else 99); w=np.clip(np.minimum(np.broadcast_to(gx,(hh,ww)),np.broadcast_to(np.asarray(gy)[...,None] if np.ndim(gy) else gy,(hh,ww)))/12.,0,1)[...,None]; rgb=rgb*(1-w)+N*w
        np.savez(d+'.tmp.npz',p=np.int8(VER),rgb=rgb.astype(np.float16),page=pg); getattr(z,'close',int)(); os.replace(d+'.tmp.npz',d); print('PATCH',f,round(time.time()-t1,2),flush=True)
elif o.t:
    for x in o.t.split(','): t=float(x); shoot(fn(t),os.path.abspath(os.path.join(o.out,f'{1000+round(t*24):05d}')),1)
else:
    for f in range(o.a,o.b,o.step):
        d=os.path.abspath(os.path.join(o.out,f'{1000+f:05d}'))
        if fresh(d+'.npz'): continue
        if time.time()-t0>o.chunk: print('CHUNK DONE'); sys.stdout.flush(); os._exit(3)
        shoot(fn(f/24),d,f+1,f/24)
print('ALL DONE'); sys.stdout.flush(); os._exit(0)
