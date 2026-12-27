p='out/check/alien/bl.py'; c=open(p).read()
c=c.replace("n=76;","n=46;").replace("face=math.radians(-68); gapw=math.radians(26)","face=math.radians(-97); gapw=math.radians(50)")
c=c.replace("return .10+1.02*(z**.85)*(1.-.55*max(0,(z-.86)/.14)**2)*(1+.10*math.sin(2*a+.7)+.06*math.sin(3*a))","return (.30+.72*z**1.5)*(1.-.42*max(0,(z-.80)/.20)**2.2)*(1+.16*math.sin(2*a+.4)+.10*math.sin(3*a+1.))*(1+.05*math.sin(a*17))")
c=c.replace("cu.bevel_depth=.017","cu.bevel_depth=.0095").replace("r1=k*prof(z,a)*1.55; r0=.24*r1+.05","r1=k*prof(z,a)*1.75; r0=.20*r1+.06")
c=c.replace("radius=.028,depth=H*.93","radius=.012,depth=H*.93").replace("c=.22*math.exp(-((d-gapw)/.35)**2)","c=.34*math.exp(-((d-gapw)/.5)**2)")
# hand: slanted slices, black faces toward us, wider gaps toward the arm
a=c.index("    step=.098; fill=.060"); b=c.index("    c=cam((-.4,-11.")
c=c[:a]+'''    fill=.020; no=np.array([math.cos(math.radians(40)),-math.sin(math.radians(40)),.10]); no/=np.linalg.norm(no); rng=np.random.default_rng(3)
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
'''+c[b:].replace("c=cam((-.4,-11.,3.6),(.3,0,-.15),52)","c=cam((-.2,-11.6,4.2),(.7,0,.1),44)",1)
open(p,'w').write(c)
