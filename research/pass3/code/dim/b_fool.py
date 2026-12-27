import sys; sys.path[:0]=['out/check/dim']; from common3d import *
s=start(1280,720,128); z=np.load('out/check/dim/fool3d.npz'); T='out/check/dim/tex_fool/'
def wood(m,b=None):
    n1=noise(m,3.5,6,.6,stretch=(9,9,.8)); n2=noise(m,40,3,.5,stretch=(3,3,.25)); return mix(m,rng(m,n1,.35,.7),(.42,.26,.13),(.62,.43,.25)),n1,n2
objs=[]
for n in z['names']:
    m,b=mat(n,.42,.35); t=img(m,f'{T}{n}.png','EXTEND'); W,g1,g2=wood(m)
    hsv=N(m,'ShaderNodeHueSaturation'); hsv.inputs['Saturation'].default_value=1.12; hsv.inputs['Value'].default_value=1.02; link(m,t.outputs[0],hsv.inputs['Color'])
    v=N(m,'ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value=95; tc=N(m,'ShaderNodeTexCoord'); link(m,tc.outputs['Object'],v.inputs['Vector']); cr=rng(m,v.outputs['Distance'],.0,.035,1.,0.)      # craquelure
    chip=math2(m,'MULTIPLY',rng(m,noise(m,26,6,.7),.655,.675),1.)     # paint gone, wood shows
    C=mix(m,math2(m,'MULTIPLY',cr,.38),hsv.outputs[0],(.05,.03,.02)); C=mix(m,chip,C,W); link(m,C,b.inputs['Base Color'])
    bw=N(m,'ShaderNodeRGBToBW'); link(m,t.outputs[0],bw.inputs[0]); h=math2(m,'ADD',math2(m,'MULTIPLY',bw.outputs[0],.55),math2(m,'MULTIPLY',cr,-.5)); h=math2(m,'ADD',h,math2(m,'MULTIPLY',chip,-1.)); bump(m,b,h,.32,.0025)
    a=N(m,'ShaderNodeMath',operation='GREATER_THAN'); link(m,t.outputs[1],a.inputs[0]); a.inputs[1].default_value=.5; link(m,a.outputs[0],b.inputs['Alpha'])
    if n in('crown',): b.inputs['Metallic'].default_value=.8; b.inputs['Roughness'].default_value=.3
    mb,bb=mat(n+'_back',.75,.15); tb=img(mb,f'{T}{n}.png','EXTEND'); Wb,g1,g2=wood(mb); link(mb,Wb,bb.inputs['Base Color']); bump(mb,bb,math2(mb,'ADD',g2,g1),.5,.006); a=N(mb,'ShaderNodeMath',operation='GREATER_THAN'); link(mb,tb.outputs[1],a.inputs[0]); a.inputs[1].default_value=.5; link(mb,a.outputs[0],bb.inputs['Alpha'])
    for sd,mm in(('f',m),('b',mb)): o=mesh(f'{n}{sd}',z[f'{n}_{sd}_V'],z[f'{n}_{sd}_F'],z[f'{n}_{sd}_U'],[mm]); objs.append(o)
allV=np.concatenate([z[f'{n}_f_V'] for n in z['names']]); lo,hi=allV.min(0),allV.max(0); print('BOX',lo,hi)
piv=bpy.data.objects.new('p',None); s.collection.objects.link(piv)
for o in objs: o.parent=piv; o.location=(-(lo[0]+hi[0])/2,0,-lo[2])
TURN=float(os.environ.get('TURN','24')); piv.rotation_euler=(0,0,math.radians(TURN)); piv.location=(-.22,-.52,0)
# the page he came out of, standing behind, with the hole of his own shape
mp,b=mat('page',.85,.1); t=img(mp,'out/check/dim/page_hole.png','EXTEND'); link(mp,t.outputs[0],b.inputs['Base Color']); link(mp,t.outputs[1],b.inputs['Alpha']); bump(mp,b,noise(mp,14,6,.6),.25,.01)
nx,nz=160,90; X,Zz=np.meshgrid(np.linspace(-1.6,1.6,nx),np.linspace(-.18,1.62,nz),indexing='ij'); Y=.02*np.sin(X*2.1+.4)+.035*(Zz-.6)**2; ii=np.arange(nx*nz).reshape(nx,nz); F=np.stack([ii[:-1,:-1].ravel(),ii[1:,:-1].ravel(),ii[1:,1:].ravel(),ii[:-1,1:].ravel()],1); U=np.stack([(X.ravel()+1.6)/3.2,(Zz.ravel()+.18)/1.8],1)
pg=mesh('page',np.stack([X.ravel(),Y.ravel(),Zz.ravel()],1),F,U,[mp]); sd=pg.modifiers.new('s','SOLIDIFY'); sd.thickness=.006
# dark behind the hole, and the table of vellum in front
md,b=mat('dark',.9,0); b.inputs['Base Color'].default_value=(.012,.009,.02,1); mesh('dark',[(-1.7,.35,-.2),(1.7,.35,-.2),(1.7,.35,1.7),(-1.7,.35,1.7)],[[0,1,2,3]],None,[md])
mf,b=mat('floor',.85,.1); t=img(mf,'out/check/dim/floor.png','EXTEND'); link(mf,t.outputs[0],b.inputs['Base Color']); bump(mf,b,noise(mf,10,6,.6),.25,.01); mesh('floor',[(-3,-3,0),(3,-3,0),(3,.03,0),(-3,.03,0)],[[0,1,2,3]],[(0,0),(1,0),(1,.5),(0,.5)],[mf])
world((.10,.12,.17),.8); area((-2.9,-2.9,2.5),.35,190,(0,-.3,.5),(1,.88,.70)); area((2.8,-2.4,1.0),2.2,30,(0,-.3,.5),(.62,.74,1)); area((.8,.2,2.4),.5,28,(.1,-.6,.7),(1,.9,.7))
camera((-.10,-3.75,.86),(.06,-.3,.535),62); shoot(os.environ.get('OUT','out/check/dim/fool.png'))
