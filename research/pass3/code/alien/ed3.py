p='out/check/alien/bl.py'; c=open(p).read()
c=c.replace("if what=='hand':","""if what=='body':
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
if what=='hand':""",1)
open(p,'w').write(c)
