"""the vellum room: a wall of ruled vellum with the hole of his shape, a floor of vellum, one warm light"""
from solidfool import *
def room(hole=None,dark=(.012,.009,.02),wall_y=.75,key=1.,wallx=0):
    s=bpy.context.scene; sc=1.
    def vell(name,path,alpha=False,tone=(1,1,1)):
        m,b=mat(name,.85,.1); t=img(m,path,'EXTEND'); link(m,mix(m,1.,t.outputs[0],tone,'MULTIPLY'),b.inputs['Base Color'])
        if alpha: link(m,t.outputs[1],b.inputs['Alpha'])
        bump(m,b,noise(m,12,6,.6),.25,.008); return m
    if hole:
        mp=vell('page',hole,True); nx,nz=160,90; X,Z=np.meshgrid(np.linspace(-1.6,1.6,nx),np.linspace(-.0,1.8,nz),indexing='ij'); Y=wall_y+.012*np.sin(X*2.1+.4)+.03*(Z-.6)**2; ii=np.arange(nx*nz).reshape(nx,nz); F=np.stack([ii[:-1,:-1].ravel(),ii[1:,:-1].ravel(),ii[1:,1:].ravel(),ii[:-1,1:].ravel()],1); U=np.stack([(X.ravel()+1.6)/3.2,Z.ravel()/1.8],1)
        pg=mesh('page',np.stack([X.ravel()+wallx,Y.ravel(),Z.ravel()],1),F,U,[mp]); sd=pg.modifiers.new('s','SOLIDIFY'); sd.thickness=.006
        md,b=mat('dark',.9,0); b.inputs['Base Color'].default_value=(*dark,1); mesh('dark',[(-1.9,wall_y+.45,-.2),(1.9,wall_y+.45,-.2),(1.9,wall_y+.45,1.9),(-1.9,wall_y+.45,1.9)],[[0,1,2,3]],None,[md])
    mf=vell('floor','assets/plates/s01/vel_a.jpg',tone=(.74,.70,.64)); mesh('floor',[(-3,-3.4,0),(3,-3.4,0),(3,wall_y+.03,0),(-3,wall_y+.03,0)],[[0,1,2,3]],[(.05,.02),(.95,.02),(.95,.98),(.05,.98)],[mf])
    world((.10,.12,.17),.7)
