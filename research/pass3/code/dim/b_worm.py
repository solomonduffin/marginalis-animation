import sys; sys.path[:0]=['out/check/dim']; from common3d import *
s=start(1280,720,112); z=np.load('out/check/dim/worm.npz'); V,F,C=z['V'],z['F'],z['C']; Nt,H,W=int(z['Nt']),int(z['H']),int(z['W'])
u=V[:,0]/Nt; X=(V[:,2]-W*.52)/350.; Zc=(H-14-V[:,1])/350.; LEN=9.0
S=np.linspace(0,LEN,4000); hd=np.radians(np.interp(S,[0,1.0,2.8,4.8,6.8,9.0],[24,34,88,66,-10,-60])); from numpy import cumsum
k=np.ones(300)/300; hd=np.convolve(np.pad(hd,150,'edge'),k,'same')[150:-150]; dx=np.sin(hd); dy=np.cos(hd); cx=cumsum(dx)*LEN/4000-1.02; cy=cumsum(dy)*LEN/4000-1.0
def place(u,X,Zc): q=u*LEN; g=lambda a:np.interp(q,S,a); T=np.stack([g(dx),g(dy)],1); T/=np.linalg.norm(T,axis=1,keepdims=True); return np.stack([g(cx)+X*T[:,1],g(cy)-X*T[:,0],Zc],1)
m,b=mat('worm',.7,.2); a=N(m,'ShaderNodeVertexColor',layer_name='Col'); uv=N(m,'ShaderNodeUVMap'); sp=N(m,'ShaderNodeSeparateXYZ'); link(m,uv.outputs[0],sp.inputs[0])
L=rng(m,math2(m,'PINGPONG',math2(m,'MULTIPLY',sp.outputs[0],7*8.),.5),0,.07,1.,0.); no=noise(m,22,6,.65); gm=N(m,'ShaderNodeGamma'); gm.inputs[1].default_value=2.2; link(m,a.outputs[0],gm.inputs[0]); c=mix(m,math2(m,'MULTIPLY',L,.62),gm.outputs[0],(.03,.018,.01)); c=mix(m,rng(m,no,.62,.72,0,.55),c,(.62,.5,.33)); link(m,c,b.inputs['Base Color']); bump(m,b,math2(m,'ADD',math2(m,'MULTIPLY',L,-.8),no),.3,.006)
mesh('worm',place(u,X,Zc),F[:,::-1],np.stack([u,Zc],1),[m],col=C)
# the present: the flat picture itself, on the cut face
mf,b=mat('now',.7,.15); t=img(mf,'out/check/dim/worm_front.png','CLIP'); link(mf,t.outputs[0],b.inputs['Base Color']); link(mf,t.outputs[1],b.inputs['Alpha']); x0,x1=(-W*.52)/350.,(W*.48)/350.; z0,z1=(-14)/350.,(H-14)/350.; q=place(np.array([-1e-9]*4),np.array([x0,x1,x1,x0]),np.array([z0,z0,z1,z1])); f=np.array([dx[0],dy[0],0]); q=q-f*.012; mesh('now',q,[[0,1,2,3]],[(0,0),(1,0),(1,1),(0,1)],[mf])
mg,b=mat('floor',.85,.1); t=img(mg,'assets/plates/s01/vel_a.jpg','MIRROR'); g=N(mg,'ShaderNodeUVMap'); sx=N(mg,'ShaderNodeSeparateXYZ'); link(mg,g.outputs[0],sx.inputs[0]); r=rng(mg,math2(mg,'PINGPONG',math2(mg,'MULTIPLY',sx.outputs[1],34.),.5),0,.018,1.,0.); link(mg,mix(mg,math2(mg,'MULTIPLY',r,.35),t.outputs[0],(.25,.08,.05)),b.inputs['Base Color']); bump(mg,b,noise(mg,3,6,.6),.3,.02)
mesh('floor',[(-12,-6,0),(16,-6,0),(16,18,0),(-12,18,0)],[[0,1,2,3]],[(0,0),(3,0),(3,2.6),(0,2.6)],[mg])
mb,bb=mat('bg',1,0); em=N(mb,'ShaderNodeEmission'); t=img(mb,'out/check/dim/s13bg.png','MIRROR'); link(mb,t.outputs[0],em.inputs[0]); em.inputs[1].default_value=.45; link(mb,em.outputs[0],mb.node_tree.nodes['Material Output'].inputs[0]); mesh('bg',[(-20,17.9,-1),(24,17.9,-1),(24,17.9,12),(-20,17.9,12)],[[0,1,2,3]],[(0,0),(2,0),(2,.62),(0,.62)],[mb])
world((.10,.12,.18),.45); area((-4.5,-4,5.2),.8,620,(.5,1.,.4),(1,.87,.68)); area((6,-1,3),3,140,(1,2,.4),(.6,.72,1)); area((2,9,3),2,260,(1,4,.4),(1,.75,.45))
camera((-.62,-5.4,1.8),(.36,.6,.46),46); shoot(os.environ.get('OUT','out/check/dim/worm.png'))
