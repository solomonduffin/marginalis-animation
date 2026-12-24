"""Classic plaster-model surfaces as grids, all the same topology so any one can morph into any other.
form(name, nu, nv) -> array (nu, nv, 3), centred, largest radius about 1, z up. morph(a, b, k). Used in Blender (grid_mesh) or anywhere else."""
import numpy as np
def _uv(nu,nv,u0,u1,v0,v1): return np.meshgrid(np.linspace(u0,u1,nu),np.linspace(v0,v1,nv),indexing='ij')
def _norm(P,s=1.):
    P=P-(P.reshape(-1,3).max(0)+P.reshape(-1,3).min(0))/2; return P/np.sqrt((P**2).sum(-1)).max()*s
def kuen(nu,nv):
    u,v=_uv(nu,nv,-4.4,4.4,.03,np.pi-.03); d=1+u**2*np.sin(v)**2; x=2*(np.cos(u)+u*np.sin(u))*np.sin(v)/d; y=2*(np.sin(u)-u*np.cos(u))*np.sin(v)/d; z=np.log(np.tan(v/2))+2*np.cos(v)/d; return np.stack([x,y,z],-1)
def dini(nu,nv,tw=.2,turns=2.):
    u,v=_uv(nu,nv,0,2*np.pi*turns,.02,1.9); return np.stack([np.cos(u)*np.sin(v),np.sin(u)*np.sin(v),np.cos(v)+np.log(np.tan(v/2))+tw*u],-1)
def pseudosphere(nu,nv):
    u,v=_uv(nu,nv,0,2*np.pi,0,4.2); s=1/np.cosh(v); return np.stack([np.cos(u)*s,np.sin(u)*s,v-np.tanh(v)],-1)
def breather(nu,nv,a=.4):
    w=np.sqrt(1-a*a); u,v=_uv(nu,nv,-13.2,13.2,-37.4,37.4); u,v=_uv(nu,nv,-7,7,-np.pi/w*2,np.pi/w*2); D=a*((w*np.cosh(a*u))**2+(a*np.sin(w*v))**2); x=-u+2*w*w*np.cosh(a*u)*np.sinh(a*u)/D; y=2*w*np.cosh(a*u)*(-w*np.cos(v)*np.cos(w*v)-np.sin(v)*np.sin(w*v))/D; z=2*w*np.cosh(a*u)*(-w*np.sin(v)*np.cos(w*v)+np.cos(v)*np.sin(w*v))/D; return np.stack([y,z,x],-1)
def helix(nu,nv,R=.42,r=.62,h=5.4,turns=3.5):
    u,v=_uv(nu,nv,0,2*np.pi,0,1); a=v*2*np.pi*turns; return np.stack([R*np.cos(a)+r*np.cos(u),R*np.sin(a)+r*np.sin(u),(v-.5)*h],-1)
def enneper(nu,nv,R=1.55,n=2):
    t,r=_uv(nu,nv,0,2*np.pi,0,R); u=r*np.cos(t); v=r*np.sin(t); return np.stack([u-u**3/3+u*v*v,v-v**3/3+v*u*u,u*u-v*v],-1)
def catenoid(nu,nv,k=0.):
    u,v=_uv(nu,nv,0,2*np.pi,-1.55,1.55); c,s=np.cos(k),np.sin(k); return np.stack([c*np.sinh(v)*np.sin(u)+s*np.cosh(v)*np.cos(u),-c*np.sinh(v)*np.cos(u)+s*np.cosh(v)*np.sin(u),u*c+v*s],-1)
def sphere(nu,nv): u,v=_uv(nu,nv,0,2*np.pi,1e-3,np.pi-1e-3); return np.stack([np.cos(u)*np.sin(v),np.sin(u)*np.sin(v),np.cos(v)],-1)
def torus(nu,nv,r=.34): u,v=_uv(nu,nv,0,2*np.pi,0,2*np.pi); return np.stack([(1+r*np.cos(v))*np.cos(u),(1+r*np.cos(v))*np.sin(u),r*np.sin(v)],-1)
def wave(nu,nv,t=0.):
    u,v=_uv(nu,nv,-1,1,-1,1); r1=np.hypot(u-.45,v); r2=np.hypot(u+.45,v); return np.stack([u*1.6,v*1.6,.085*(np.sin(30*r1-t)+np.sin(30*r2-t))/(1+1.2*r1*r2)],-1)
def boy(nu,nv):
    r,t=_uv(nu,nv,1e-3,.999,0,2*np.pi); z=r*np.exp(1j*t); z=np.swapaxes(z,0,1); d=z**6+np.sqrt(5)*z**3-1; g1=-1.5*np.imag(z*(1-z**4)/d); g2=-1.5*np.real(z*(1+z**4)/d); g3=np.imag((1+z**6)/d)-.5; g=g1**2+g2**2+g3**2
    P=np.stack([g1/g,g2/g,g3/g],-1); return np.stack([np.stack([np.interp(np.linspace(0,1,nu),np.linspace(0,1,P.shape[0]),P[:,j,c]) for j in np.linspace(0,P.shape[1]-1,nv).astype(int)],1) for c in range(3)],-1)
F=dict(kuen=kuen,dini=dini,pseudosphere=pseudosphere,breather=breather,helix=helix,enneper=enneper,catenoid=catenoid,sphere=sphere,torus=torus,wave=wave,boy=boy)
def form(name_,nu=360,nv=240,raw=False,**k):
    P=F[name_](nu,nv,**k); return P if raw else _norm(P)
def morph(a,b,k): k=k*k*(3-2*k); return a*(1-k)+b*k
def grid_mesh(name,nu,nv):
    """Blender mesh with uv = (u,v); then set_grid(mesh, P) every frame"""
    import bpy
    i,j=np.meshgrid(np.arange(nu-1),np.arange(nv-1),indexing='ij'); a=(i*nv+j).ravel(); f=np.stack([a,a+nv,a+nv+1,a+1],1).astype(np.int32); m=bpy.data.meshes.new(name); m.vertices.add(nu*nv); m.loops.add(f.size); m.polygons.add(len(f)); m.loops.foreach_set('vertex_index',f.ravel()); m.polygons.foreach_set('loop_start',np.arange(0,f.size,4,dtype=np.int32)); m.polygons.foreach_set('loop_total',np.full(len(f),4,np.int32)); uv=m.uv_layers.new(name='UVMap'); u,v=f.ravel()//nv,f.ravel()%nv; uv.data.foreach_set('uv',np.stack([u/(nu-1),v/(nv-1)],1).astype(np.float32).ravel()); m.polygons.foreach_set('use_smooth',np.ones(len(f),bool)); m.update(calc_edges=True); return m
def set_grid(m,P): m.vertices.foreach_set('co',P.astype(np.float32).ravel()); m.update()
