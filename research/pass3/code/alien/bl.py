"""python tools/blend.py "alien proof" out/check/alien/bl.py reader|hand|loom|mirror [samples]"""
import sys,os; sys.path[:0]=['tools']; import bpy,math,numpy as np,bmesh,mathutils; from blend_common import *
A=sys.argv[sys.argv.index('--')+1:]; what=A[0]; W='out/check/alien/w/'; bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
gpu(s,int(A[1]) if len(A)>1 else 96,1920,1080,adaptive=.02); s.cycles.max_bounces=6; s.cycles.transparent_max_bounces=40; s.render.image_settings.color_mode='RGBA'
img=lambda f:bpy.data.images.load(os.path.abspath(f),check_existing=True)
def mat(n): m=bpy.data.materials.new(n); m.use_nodes=True; return m,m.node_tree.nodes,m.node_tree.links
def niello(holes=False,rough=.16):
    """black silver sulphide: near black, polished, a breath of violet and cyan at the grazing edge, gold ruled lines, punched holes"""
    m,N,L=mat('niello'); b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(.012,.010,.016,1); b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=.55
    lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; cr=N.new('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position=.45; e[0].color=(.010,.009,.014,1); e[1].position=1.; e[1].color=(.10,.55,.75,1); q=e.new(.78); q.color=(.10,.035,.22,1); L.new(lw.outputs['Facing'],cr.inputs[0])
    if holes:
        uv=N.new('ShaderNodeUVMap'); sp=N.new('ShaderNodeSeparateXYZ'); L.new(uv.outputs[0],sp.inputs[0])
        def M(op,a,b_=None):
            n=N.new('ShaderNodeMath'); n.operation=op
            for i,x in enumerate((a,b_)):
                if x is None: continue
                if isinstance(x,(int,float)): n.inputs[i].default_value=x
                else: L.new(x,n.inputs[i])
            return n.outputs[0]
        U,V=sp.outputs[0],sp.outputs[1]; fu,fv=M('FRACT',U),M('FRACT',V); du,dv=M('SUBTRACT',fu,.5),M('SUBTRACT',fv,.5); d=M('SQRT',M('ADD',M('MULTIPLY',du,du),M('MULTIPLY',dv,dv)))
        wn=N.new('ShaderNodeTexWhiteNoise'); wn.noise_dimensions='2D'; cb=N.new('ShaderNodeCombineXYZ'); L.new(M('FLOOR',U),cb.inputs[0]); L.new(M('FLOOR',V),cb.inputs[1]); L.new(cb.outputs[0],wn.inputs[0]); on=M('GREATER_THAN',wn.outputs[0],.52); hole=M('MULTIPLY',M('LESS_THAN',d,.27),on); ring=M('MULTIPLY',M('LESS_THAN',d,.34),on)
        line=M('MAXIMUM',ring,M('LESS_THAN',M('ABSOLUTE',dv),0.0))
        g=N.new('ShaderNodeBsdfPrincipled'); g.inputs['Base Color'].default_value=(.75,.42,.10,1); g.inputs['Metallic'].default_value=1; g.inputs['Roughness'].default_value=.3
        L.new(cr.outputs[0],b.inputs['Base Color']); mx=N.new('ShaderNodeMixShader'); L.new(line,mx.inputs[0]); L.new(b.outputs[0],mx.inputs[1]); L.new(g.outputs[0],mx.inputs[2]); tr=N.new('ShaderNodeBsdfTransparent'); m2=N.new('ShaderNodeMixShader'); L.new(hole,m2.inputs[0]); L.new(mx.outputs[0],m2.inputs[1]); L.new(tr.outputs[0],m2.inputs[2]); L.new(m2.outputs[0],N['Material Output'].inputs[0])
    else: L.new(cr.outputs[0],b.inputs['Base Color'])
    return m
def gold(r=.28,e=0.):
    m,N,L=mat('gold'); b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(.86,.52,.14,1); b.inputs['Metallic'].default_value=1; b.inputs['Roughness'].default_value=r
    if e: b.inputs['Emission Color'].default_value=(1,.62,.2,1); b.inputs['Emission Strength'].default_value=e
    return m
def world(f,k=1.):
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; N,L=w.node_tree.nodes,w.node_tree.links; t=N.new('ShaderNodeTexEnvironment'); t.image=img(f); L.new(t.outputs[0],N['Background'].inputs[0]); N['Background'].inputs[1].default_value=k
def sun(d,e=3.,ang=2.,c=(1,.95,.86)):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.angle=math.radians(ang); l.color=c; o=bpy.data.objects.new('s',l); s.collection.objects.link(o); o.rotation_euler=(-mathutils.Vector(d)).to_track_quat('-Z','Y').to_euler()
def cam(p,t,lens=50,sx=0,sy=0):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); s.collection.objects.link(o); c.lens=lens; c.sensor_width=36; o.location=p; o.rotation_euler=(mathutils.Vector(t)-mathutils.Vector(p)).to_track_quat('-Z','Y').to_euler(); c.shift_x=sx; c.shift_y=sy; c.clip_end=5000; s.camera=o; return o
def obj(n,V,F,m,uv=None,smooth=False,mi=None,mats=None):
    me=bpy.data.meshes.new(n); me.from_pydata([tuple(v) for v in V],[],[tuple(f) for f in F]); 
    for q in(mats or [m]): me.materials.append(q)
    if mi is not None: me.polygons.foreach_set('material_index',mi)
    if uv is not None: l=me.uv_layers.new(); idx=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',idx); l.data.foreach_set('uv',np.asarray(uv,'f4')[idx].ravel())
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    me.update(); o=bpy.data.objects.new(n,me); s.collection.objects.link(o); return o
def out(n): s.render.filepath=os.path.abspath(W+n+'.png'); bpy.ops.render.render(write_still=True); print('DONE',n); sys.stdout.flush()
def grid(nu,nv,wrap=False):
    F=[]; 
    for i in range(nu if wrap else nu-1):
        for j in range(nv-1): i2=(i+1)%nu; F.append((i*nv+j,i2*nv+j,i2*nv+j+1,i*nv+j+1))
    return F
if what=='reader':
    s.render.film_transparent=True; world(W+'s02_alien_1.50.png',1.1); sun((-.55,-.75,.55),3.2)
    ni,go=niello(True),gold(e=.05); n=46; rng=np.random.default_rng(4); face=math.radians(-97); gapw=math.radians(50)      # face: where the opening looks; seen from the camera at -y
    def prof(z,a):      # z 0 foot .. 1 top: narrow foot, long slow swelling, broad shoulder
        return (.30+.72*z**1.5)*(1.-.42*max(0,(z-.80)/.20)**2.2)*(1+.16*math.sin(2*a+.4)+.10*math.sin(3*a+1.))*(1+.05*math.sin(a*17))
    H=9.; Z0=1.05
    def leaf(a,z0,z1,lift=0.,out_=0.,curl=.0,k=1.):
        m=60; zz=np.linspace(z0,z1,m); ca,sa=math.cos(a),math.sin(a); th=.014; V=[];U=[]; tx,ty=-sa,ca
        for z in zz:
            r1=k*prof(z,a)*1.75; r0=.20*r1+.06
            for r in np.linspace(r0,r1,9): c=curl*((r-r0)/(r1-r0+1e-6))**2*r1; V.append(((r+out_)*ca+c*tx,(r+out_)*sa+c*ty,Z0+lift+z*H)); U.append((r/.115,z*H/.115+37*a))
        F=[(i*9+j,(i+1)*9+j,(i+1)*9+j+1,i*9+j+1) for i in range(m-1) for j in range(8)]; o=obj('leaf',V,F,ni,uv=U); 
        # gilt fore-edge: a thin band along the whole outline
        ring=[V[i*9+8] for i in range(m)]+[V[(m-1)*9+j] for j in range(7,-1,-1)]+[V[i*9] for i in range(m-2,-1,-1)]+[V[j] for j in range(1,8)]
        cu=bpy.data.curves.new('e','CURVE'); cu.dimensions='3D'; sp=cu.splines.new('POLY'); sp.points.add(len(ring)-1); sp.points.foreach_set('co',np.c_[np.array(ring),np.ones(len(ring))].ravel()); sp.use_cyclic_u=True; cu.bevel_depth=.0095; cu.bevel_resolution=1; cu.materials.append(go); q=bpy.data.objects.new('e',cu); s.collection.objects.link(q)
    for i in range(n):
        a=2*math.pi*(i+.5)/n; d=abs((a-face+math.pi)%(2*math.pi)-math.pi)
        if d<gapw: continue
        c=.34*math.exp(-((d-gapw)/.5)**2)*(1 if ((a-face+math.pi)%(2*math.pi)-math.pi)>0 else -1)      # the leaves beside the opening bend like turned pages
        leaf(a,.02,.735,curl=c); leaf(a,.775,1.,lift=.10,curl=c)       # two bodies, nothing holds them together
    # the heart: nothing there, only light
    m,N,L=mat('light'); N.remove(N['Principled BSDF']); em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(.42,.30,1,1); em.inputs[1].default_value=9.; L.new(em.outputs[0],N['Material Output'].inputs[0])
    bpy.ops.mesh.primitive_cylinder_add(radius=.012,depth=H*.93,location=(0,0,Z0+H*.5),vertices=12); bpy.context.object.data.materials.append(m)
    cam((0,-34,3.2),(0,0,3.2),58,0,.075); out('reader')
if what=='body':
    s.render.film_transparent=True; world(W+'s02_alien_1.50.png',1.15); sun((-.5,-.8,.6),3.6); ni,go=niello(True),gold(.28,.05); n=33
    def path(u): return np.array([-15.5+17.2*u, -9.+13.*u, 9.6-5.0*u+1.1*math.sin(3.0*u+.3)])
    def env(u): return np.interp(u,[0,.15,.35,.55,.70,.80,.88,.94,.985,1.],[3.1,3.45,3.3,2.45,1.42,1.02,1.22,1.12,.62,.25])
    for i in range(n):
        u=1-(1-(i+.5)/n)**1.0; p=path(u); tg=path(u+.01)-path(u-.01); tg/=np.linalg.norm(tg); nn=tg*.75+np.array([.10,-.62,.05]); nn/=np.linalg.norm(nn); up=np.array([0,0,1.])-nn*nn[2]; up/=np.linalg.norm(up); sd=np.cross(up,nn); e=env(u); m=72; V=[];U=[]
        out_=[]
        for a in np.linspace(0,2*np.pi,m,endpoint=False):
            r=1+.10*math.cos(2*a+u*3)+.07*math.cos(3*a-u*7)+.03*math.cos(5*a+u*9); x,y=e*.62*r*math.cos(a),e*r*math.sin(a); out_.append((x,y))
        for k,q in enumerate((-.011,.011)): V+=[tuple(p+sd*x+up*y+nn*q) for x,y in out_]; U+=[(x/.155+13*i,y/.155+7) for x,y in out_]
        F=[tuple(range(m-1,-1,-1)),tuple(range(m,2*m))]+[(j,(j+1)%m,m+(j+1)%m,m+j) for j in range(m)]; obj('sl',V,F,None,uv=U,mi=[0,0]+[1]*m,mats=[ni,go])
        cu=bpy.data.curves.new('e','CURVE'); cu.dimensions='3D'; sp=cu.splines.new('POLY'); sp.points.add(m-1); sp.points.foreach_set('co',np.array([(*(p+sd*x+up*y),1) for x,y in out_]).ravel()); sp.use_cyclic_u=True; cu.bevel_depth=.020 if u<.6 else .014; cu.materials.append(go); q=bpy.data.objects.new('e',cu); s.collection.objects.link(q)
    cam((0,-34,3.2),(0,0,3.2),58,0,.075); out('body')
if what=='hand':
    s.render.film_transparent=True; world(W+'s02_alien_1.50.png',1.0); sun((-.7,-.8,.75),4.); ni,go=niello(False,.2),gold(.3,.04); D=np.load(W+'hand.npz')
    R=np.array([[1,0,0],[0,1,0],[0,0,1.]])
    def closed(P):
        nu,nv=P.shape[:2]; V=P.reshape(-1,3).tolist(); F=grid(nu,nv,True); V+= [P[:,0].mean(0).tolist(),P[:,-1].mean(0).tolist()]; a,b=nu*nv,nu*nv+1; F+=[(a,((i+1)%nu)*nv,i*nv) for i in range(nu)]+[(b,i*nv+nv-1,((i+1)%nu)*nv+nv-1) for i in range(nu)]; return V,F
    def T(v): x,y,z=v; return (-z*3.0,-x*3.0,-y*3.0+0.)            # fingers to the left (-X), palm up (+Z), thumb toward the camera
    fill=.020; no=np.array([math.cos(math.radians(40)),-math.sin(math.radians(40)),.10]); no/=np.linalg.norm(no); rng=np.random.default_rng(3)
    zs=[]; q=-5.2
    while q<9.5: zs.append(q); q+=.088 if q<1.4 else .088+.11*(q-1.4)**1.15
    for k in range(6):
        V,F=closed(D[f'p{k}']); V=[T(v) for v in V]; bm=bmesh.new(); vs=[bm.verts.new(v) for v in V]
        for f in F: bm.faces.new([vs[i] for i in f])
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces); X=np.array(V)@no
        for j,x in enumerate(zs):
            if x+fill<X.min() or x>X.max(): continue
            b=bm.copy()
            for px,n_ in((x,-no),(x+fill,no)):
                g=b.verts[:]+b.edges[:]+b.faces[:]; r=bmesh.ops.bisect_plane(b,geom=g,plane_co=tuple(no*px),plane_no=tuple(n_),clear_outer=True); ed=[e for e in r['geom_cut'] if isinstance(e,bmesh.types.BMEdge)]
                if ed: bmesh.ops.holes_fill(b,edges=ed)
            if len(b.faces)<4: b.free(); continue
            me=bpy.data.meshes.new('sl'); b.to_mesh(me); b.free(); me.materials.append(ni); me.materials.append(go)
            for p in me.polygons: p.material_index=0 if abs(p.normal.dot(mathutils.Vector(no)))>.8 else 1
            o=bpy.data.objects.new('sl',me); s.collection.objects.link(o)
            f=max(0,x-1.6)/6; o.location=(0,0,.35*f*math.sin(j*1.7)+1.1*f*f)
        bm.free()
    c=cam((-.2,-11.6,4.2),(.7,0,.1),44); out('hand')
if what in('loom','mirror'):
    def tex(f,emit=0.,col=None):
        m,N,L=mat('t'); b=N['Principled BSDF']; b.inputs['Roughness'].default_value=.95; b.inputs['Specular IOR Level'].default_value=.05; t=N.new('ShaderNodeTexImage'); t.image=img(f); L.new(t.outputs[0],b.inputs['Base Color']); L.new(t.outputs[1],b.inputs['Alpha']); return m
    GX,GY=60.,40.2; w2=lambda x,y:((x/GX+.5),(y/GY))      # ground: x -30..30, y 0 (near) .. 40 (far)
    s.render.film_transparent=False
    def bill(f,x,y,h,flip=False,vis=True):
        im=img(f); a=im.size[0]/im.size[1]; w=h*a; U=[(0,0),(1,0),(1,1),(0,1)]; U=[(1-u,v) for u,v in U] if flip else U; o=obj('b',[(x-w/2,y,0),(x+w/2,y,0),(x+w/2,y,h),(x-w/2,y,h)],[(0,1,2,3)],tex(f),uv=U); return o
if what=='loom':
    G=img(W+'ground.png'); w,h=G.size; px=np.empty(w*h*4,'f4'); G.pixels.foreach_get(px); px=px.reshape(h,w,4)      # stored display values: linearise by hand for the threads
    lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
    world('assets/plates/s02/sky2.png',.75); sun((-.6,-.5,.7),3.0,1.5)
    C=np.array([1.,15.]); R=8.2; Hh=11.6; cam((0,-16.5,3.4),(0,20,6.7),30)
    gm=tex(W+'ground.png'); va=tex('assets/plates/s15/land_back.jpg')
    obj('g',[(-GX/2,0,0),(GX/2,0,0),(GX/2,GY,0),(-GX/2,GY,0)],[(0,1,2,3)],gm,uv=[(0,0),(1,0),(1,1),(0,1)])
    obj('g2',[(-GX/2,0,0),(GX/2,0,0),(GX/2,-GY,0),(-GX/2,-GY,0)],[(0,1,2,3)],gm,uv=[(0,0),(1,0),(1,1),(0,1)])
    an=np.linspace(0,2*np.pi,161)[:-1]; rr=R*(1+.012*np.sin(an*9)+.01*np.sin(an*23+1)); obj('v',[(C[0]+q*math.cos(a),C[1]+q*math.sin(a),.02) for q,a in zip(rr,an)],[tuple(range(160))],va,uv=[(.5+.3*math.cos(a),.5+.3*math.sin(a)) for a in an])
    # backdrop: the far blue land and the sky
    m=tex('assets/plates/s02/far3.png'); hh=24*1167/4237*4; obj('far',[(-48,GY,-7.2),(48,GY,-7.2),(48,GY,-7.2+96*1167/4237),(-48,GY,-7.2+96*1167/4237)],[(0,1,2,3)],m,uv=[(0,0),(1,0),(1,1),(0,1)])
    m,N,L=mat('sky'); N.remove(N['Principled BSDF']); e=N.new('ShaderNodeEmission'); t=N.new('ShaderNodeTexImage'); t.image=img('assets/plates/s02/sky2.png'); L.new(t.outputs[0],e.inputs[0]); L.new(e.outputs[0],N['Material Output'].inputs[0]); e.inputs[1].default_value=.95; obj('sky',[(-90,GY+30,-2),(90,GY+30,-2),(90,GY+30,42),(-90,GY+30,42)],[(0,1,2,3)],m,uv=[(0.1,0),(.9,0),(.9,1),(.1,1)])
    for f,x,y,q,fl in(('assets/plates/s02/castle.png',-17,33,11.,0),('assets/plates/s02/clump_a.png',-11.5,12,3.0,0),('assets/plates/s02/clump_b.png',14,17,4.6,0),('assets/plates/s02/clump_a.png',12.2,9,2.2,1),('assets/cut/s02/tree_flora3.png',-9.6,7,3.4,0),('assets/plates/s02/house_done.png',-13.5,18,4.2,0),('assets/plates/s02/cliff2.png',19,33,8,0)): bill(f,x,y,q,bool(fl))
    # the warp: every point of the round of land is pulled up on one straight thread; the sky end is turned, more in the middle than at the rim
    rng=np.random.default_rng(2); n=2300; u=rng.random(n); r=R*.985*np.sqrt(u); a=rng.random(n)*2*np.pi; r[:460]=R*.99; a[:460]=np.arange(460)/460*2*np.pi; k_=np.floor(r[460:]/R*3.99)/4+.2; r[460:]=R*np.clip(k_,.1,.98)
    tw=np.radians(152)+np.radians(60)*(1-r/R); P0=np.c_[C[0]+r*np.cos(a),C[1]+r*np.sin(a),np.zeros(n)+.03]; r2=r*1.16; P1=np.c_[C[0]+r2*np.cos(a+tw),C[1]+r2*np.sin(a+tw),np.full(n,Hh)]; U,V_=w2(P0[:,0],P0[:,1]); col=lin(px[np.clip((V_*h).astype(int),0,h-1),np.clip((U*w).astype(int),0,w-1),:3]); th=.013*(1+1.3*rng.random(n)**2)
    d=P1-P0; d/=np.linalg.norm(d,axis=1,keepdims=True); e1=np.cross(d,[0,1,.2]); e1/=np.linalg.norm(e1,axis=1,keepdims=True); e2=np.cross(d,e1); O=[e1*math.cos(k)+e2*math.sin(k) for k in(0,2.094,4.189)]
    V=np.stack([P0+O[0]*th[:,None],P0+O[1]*th[:,None],P0+O[2]*th[:,None],P1+O[0]*th[:,None],P1+O[1]*th[:,None],P1+O[2]*th[:,None]],1).reshape(-1,3); b=np.arange(n)[:,None]*6; F=np.concatenate([b+[0,1,4,3],b+[1,2,5,4],b+[2,0,3,5]]); me=bpy.data.meshes.new('warp'); me.from_pydata(V.tolist(),[],F.tolist()); at=me.color_attributes.new('c','FLOAT_COLOR','POINT'); cc=np.c_[np.repeat(col,6,0),np.ones(n*6)]; at.data.foreach_set('color',cc.astype('f4').ravel()); o=bpy.data.objects.new('warp',me); s.collection.objects.link(o)
    m,N,L=mat('silk'); b_=N['Principled BSDF']; b_.inputs['Roughness'].default_value=.45; c=N.new('ShaderNodeVertexColor'); c.layer_name='c'; hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=1.05; hs.inputs['Value'].default_value=1.15; L.new(c.outputs[0],hs.inputs['Color']); L.new(hs.outputs[0],b_.inputs['Base Color']); L.new(hs.outputs[0],b_.inputs['Emission Color']); b_.inputs['Emission Strength'].default_value=.22; me.materials.append(m)
    # the sky end: the same round of land, woven again, every ring turned further than the one outside it
    q1=np.linspace(.02,1,60); q2=np.linspace(0,2*np.pi,181)[:-1]; VV=[];UU=[]
    for f_ in q1:
        tt=np.radians(152)+np.radians(60)*(1-f_)
        for a_ in q2: rr_=R*f_; VV.append((C[0]+rr_*1.16*math.cos(a_+tt),C[1]+rr_*1.16*math.sin(a_+tt),Hh+.02)); UU.append(w2(C[0]+rr_*math.cos(a_),C[1]+rr_*math.sin(a_)))
    FF=[(i*180+j,i*180+(j+1)%180,(i+1)*180+(j+1)%180,(i+1)*180+j) for i in range(59) for j in range(180)]; o=obj('top',VV,FF,gm,uv=UU); gb=[n for n in gm.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]
    em_=bpy.data.lights.new('up','AREA'); em_.energy=900; em_.size=14; lo=bpy.data.objects.new('up',em_); s.collection.objects.link(lo); lo.location=(C[0],C[1]-3,1.); lo.rotation_euler=(math.pi,0,0); lo.visible_camera=False
    # the being: black blades round the waist of the warp, gilt on the inside, none touches a thread or another blade
    zc=np.linspace(0,Hh,60); P=P0[None]+(P1-P0)[None]*(zc/Hh)[:,None,None]; rad=np.sort(np.linalg.norm(P[:,:,:2]-C,axis=2),axis=1)[:,-1]; iw=int(rad.argmin()); print('waist',zc[iw],rad[iw],'rim top',rad[-1])
    ni,go=niello(False,.14),gold(.22,.06); r0=rad[iw]
    def blade(k,nk,z,Ri,Ro,hh,skew,m1=ni):
        a0=2*math.pi*k/nk; a1=a0+2*math.pi/nk*.80; q=np.linspace(a0,a1,14); V=[];mi=[]
        for t_,a in zip(np.linspace(0,1,14),q):
            tp=math.sin(math.pi*min(max(t_,.03),.97))**.55; zz=z+skew*(t_-.5)
            for R_,z_ in((Ri,-hh*tp),(Ro*(1-.10*(1-tp)),-hh*.12*tp),(Ro*(1-.10*(1-tp)),hh*.12*tp),(Ri,hh*tp)): V.append((C[0]+R_*math.cos(a),C[1]+R_*math.sin(a),zz+z_))
        F=[];mi=[]
        for i in range(13):
            for j in range(4): F.append((i*4+j,(i+1)*4+j,(i+1)*4+(j+1)%4,i*4+(j+1)%4)); mi.append(1 if j in(3,1) else 0)
        F+=[(0,1,2,3),(52,55,54,53)]; mi+=[0,0]; obj('bl',V,F,None,mi=mi,mats=[ni,go])
    for k in range(8): blade(k+.15,8,zc[iw],r0+.45,r0+4.4,.12,1.5)
    pass
    pass
    out('loom')
if what=='mirror':
    world('assets/plates/s02/sky2.png',.75); sun((-.6,-.5,.7),3.0,1.5); cam((0,-15.5,4.6),(0,20,7.0),30)
    gm=tex(W+'ground.png'); quad=[(0,0),(1,0),(1,1),(0,1)]
    A1=[obj('g',[(-GX/2,0,0),(GX/2,0,0),(GX/2,GY,0),(-GX/2,GY,0)],[(0,1,2,3)],gm,uv=quad),obj('g2',[(-GX/2,0,0),(GX/2,0,0),(GX/2,-GY,0),(-GX/2,-GY,0)],[(0,1,2,3)],gm,uv=quad)]
    A1+=[obj('far',[(-48,GY,-7.2),(48,GY,-7.2),(48,GY,-7.2+96*1167/4237),(-48,GY,-7.2+96*1167/4237)],[(0,1,2,3)],tex('assets/plates/s02/far3.png'),uv=quad)]
    def em(f,k=1.):
        m,N,L=mat('em'); N.remove(N['Principled BSDF']); e=N.new('ShaderNodeEmission'); t=N.new('ShaderNodeTexImage'); t.image=img(f); L.new(t.outputs[0],e.inputs[0]); tr=N.new('ShaderNodeBsdfTransparent'); x=N.new('ShaderNodeMixShader'); L.new(t.outputs[1],x.inputs[0]); L.new(tr.outputs[0],x.inputs[1]); L.new(e.outputs[0],x.inputs[2]); L.new(x.outputs[0],N['Material Output'].inputs[0]); e.inputs[1].default_value=k; return m
    A1+=[obj('sky',[(-90,GY+30,-2),(90,GY+30,-2),(90,GY+30,42),(-90,GY+30,42)],[(0,1,2,3)],em('assets/plates/s02/sky2.png',.95),uv=[(0.1,0),(.9,0),(.9,1),(.1,1)])]
    for f,x,y,q,fl in(('assets/plates/s02/castle.png',-17,33,11.,0),('assets/plates/s02/clump_a.png',-11.5,12,3.0,0),('assets/plates/s02/clump_b.png',14,17,4.6,0),('assets/cut/s02/tree_flora3.png',-9.6,7,3.4,0),('assets/plates/s02/house_done.png',-10.5,15,4.2,0),('assets/plates/s02/cliff2.png',19,33,8,0)): A1.append(bill(f,x,y,q,bool(fl)))
    for o in A1: o.visible_glossy=False
    Cc=mathutils.Vector((2.2,13,8.2)); Rr=5.6; bpy.ops.mesh.primitive_uv_sphere_add(segments=256,ring_count=128,radius=Rr,location=Cc); o=bpy.context.object; bpy.ops.object.shade_smooth(); m,N,L=mat('spec'); b=N['Principled BSDF']; b.inputs['Metallic'].default_value=1; b.inputs['Roughness'].default_value=.015; b.inputs['Base Color'].default_value=(.94,.86,.70,1); o.data.materials.append(m)
    # what only the mirror sees: the same castle, trees and house, standing in rings on a dome of night and all growing toward the middle
    B=[]; cx,cy,cz=Cc
    m=em('research/raw/cosmos/apian_star_map.jpg',.0) if 0 else None
    def onlymirror(o): o.visible_camera=o.visible_diffuse=o.visible_shadow=False; o.visible_glossy=True; B.append(o)
    V=[];U=[];nu,nv=96,48
    onlymirror(obj('gB',[(cx-70,cy-70,-3),(cx+70,cy-70,-3),(cx+70,cy+70,-3),(cx-70,cy+70,-3)],[(0,1,2,3)],em(W+'swirl.png',.95),uv=quad))
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=120,location=Cc); q=bpy.context.object; mm,N,L=mat('night'); N.remove(N['Principled BSDF']); e=N.new('ShaderNodeEmission'); t=N.new('ShaderNodeTexImage'); t.image=img('assets/plates/s02/sky2.png'); t.image=img(W+'night.png'); L.new(t.outputs[0],e.inputs[0]); L.new(e.outputs[0],N['Material Output'].inputs[0]); q.data.materials.append(mm); onlymirror(q)
    def std(f,ang,dist,h,z=-3):
        im=img(f); w=h*im.size[0]/im.size[1]; a=math.radians(ang); x,y=cx+dist*math.cos(a),cy+dist*math.sin(a); tx,ty=-math.sin(a),math.cos(a); onlymirror(obj('sB',[(x+tx*w/2,y+ty*w/2,z),(x-tx*w/2,y-ty*w/2,z),(x-tx*w/2,y-ty*w/2,z+h),(x+tx*w/2,y+ty*w/2,z+h)],[(0,1,2,3)],em(f,1.05),uv=[(0,0),(1,0),(1,1),(0,1)]))
    for k in range(9): std('assets/plates/s02/castle.png',k*40+8,30,26)
    for k in range(18): std('assets/cut/s02/tree_flora3.png',k*20,17,9)
    for k in range(12): std('assets/plates/s02/house_done.png',k*30+15,22.5,8)
    out('mirror')
