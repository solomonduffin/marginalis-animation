import sys; sys.path[:0]=['out/check/dim']; from common3d import *; from evert import evert
s=start(1280,720,112); TT=float(os.environ.get('T','.32')); P=evert(520,900,TT,2,eps=6e-3); nu,nv=P.shape[:2]; V=P.reshape(-1,3); c=(V.max(0)+V.min(0))/2; V=(V-c)/np.linalg.norm(V-c,axis=1).max()
i,j=np.meshgrid(np.arange(nu-1),np.arange(nv-1),indexing='ij'); a=(i*nv+j).ravel(); F=np.stack([a,a+nv,a+nv+1,a+1],1); u,v=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv),indexing='ij'); U=np.stack([v.ravel(),u.ravel()],1)
m,b=mat('two',.8,.12); g=N(m,'ShaderNodeNewGeometry'); uvn=N(m,'ShaderNodeUVMap'); mp=N(m,'ShaderNodeMapping'); link(m,uvn.outputs[0],mp.inputs[0]); mp.inputs['Scale'].default_value=(3,1.4,1); mp.inputs['Location'].default_value=(.1,.3,0)
land=img(m,'assets/plates/s15/land.jpg','MIRROR',vec=mp.outputs[0]); m2=N(m,'ShaderNodeMapping'); link(m,uvn.outputs[0],m2.inputs[0]); m2.inputs['Scale'].default_value=(5,2.2,1); sky=img(m,'out/check/dim/sky_tile.png','MIRROR',vec=m2.outputs[0])
# engraved lines of the solid: meridians and parallels, thin
sp=N(m,'ShaderNodeSeparateXYZ'); link(m,uvn.outputs[0],sp.inputs[0])
def ln(x,k,w): return rng(m,math2(m,'PINGPONG',math2(m,'MULTIPLY',x,float(k)),.5),0,w,1.,0.)
L=math2(m,'MAXIMUM',ln(sp.outputs[0],96,.022),ln(sp.outputs[1],48,.02)); C1=mix(m,math2(m,'MULTIPLY',L,.55),land.outputs[0],(.07,.05,.03)); C2=mix(m,math2(m,'MULTIPLY',L,1.),sky.outputs[0],(.85,.55,.16)); C=mix(m,g.outputs['Backfacing'],C1,C2); link(m,C,b.inputs['Base Color'])
bump(m,b,math2(m,'ADD',math2(m,'MULTIPLY',L,-.6),noise(m,30,5,.6)),.25,.006)
o=mesh('sph',V,F,U,[m]); o.rotation_euler=(math.radians(float(os.environ.get('RX','-22'))),0,math.radians(float(os.environ.get('RZ','20'))))
world((.02,.025,.045),.6); area((-3.2,-3,3.4),.9,420,(0,0,0),(1,.92,.78)); area((3,-2,-1.5),2.5,45,(0,0,0),(.55,.65,1)); area((1.5,3,2),1.,120,(0,0,0),(1,.8,.5))
mb,bb=mat('bg',1,0); t=img(mb,'assets/plates/s15/sky_strokes.jpg','EXTEND'); link(mb,mix(mb,.94,t.outputs[0],(.012,.013,.02)),bb.inputs['Base Color']); mesh('bg',[(-9,5,-6),(9,5,-6),(9,5,6),(-9,5,6)],[[0,1,2,3]],[(0,0),(1,0),(1,1),(0,1)],[mb])
camera((0,-4.6,.5),(0,0,0),62); shoot(os.environ.get('OUT','out/check/dim/evert3d.png'))
