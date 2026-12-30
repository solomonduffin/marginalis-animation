"""s40 the rose window: the exact 120-cell of gold and glass, turned in four dimensions. Made from out/check/solid/r_rose.py.
python tools/blend.py "s40 look" scenes/s40/r40.py look OUT.png "th=60;th=90;t=3.5" [width] [samples]      a sheet of small pictures
python tools/blend.py "s40 frames" scenes/s40/r40.py film A B                                              film pictures A..B -> out/frames3d/s40/g2/ (0 to 189 are in g/, made before the cut of 1.75 s)
THE PATH. Ten rooms stand in a ring through the middle; every one opens into the next by a five-sided door. The turn goes along this ring and the lens stands on its axis, so it always passes through the middle of a door (doors have no glass) and never through a wall."""
import sys,os; sys.path[:0]=['scenes/s40','out/check/dim','kit','tools']; from common3d import *; from quality import cap; from four import *; import tl
a=sys.argv[sys.argv.index('--')+1:]; mode=a[0]; W_,H_,SP=cap(1920,1080,160); SP=min(SP,int(os.environ.get('SPP','48')) if SP<=64 else SP); PL='assets/plates/s40/'
if mode=='look': W_=int(a[3]) if len(a)>3 else 480; W_=min(W_,1280); H_=W_*9//16; SP=min(64,int(a[4]) if len(a)>4 else 20)
s=start(W_,H_,SP); s.cycles.transparent_max_bounces=40
if os.environ.get('SMALL'): s.cycles.device='CPU'; s.render.threads_mode='FIXED'; s.render.threads=8; s.cycles.denoising_use_gpu=False      # tiny looks on the processor while the graphics card is busy
def sr(c): return tuple(((x/255)/12.92 if x/255<=.04045 else (((x/255)+.055)/1.055)**2.4) for x in c)
def attr(m,n): q=N(m,'ShaderNodeAttribute'); q.attribute_name=n; return q
NB={k:set() for k in range(120)}
for x,y in fc: NB[x].add(y); NB[y].add(x)
lay=np.full(120,99); lay[red]=0; q=[red]
while q:
    k=q.pop(0)
    for j in NB[k]:
        if lay[j]==99: lay[j]=lay[k]+1; q.append(j)
FL=lay[fc].min(1); FC0=np.array([V0[f].mean(0) for f in F]); FC0/=np.linalg.norm(FC0,axis=1,keepdims=True); door=np.hypot(FC0[:,0],FC0[:,2])<1e-3
ETA=np.round(np.degrees(np.arctan2(np.hypot(FC0[:,0],FC0[:,2]),np.hypot(FC0[:,1],FC0[:,3])))).astype(int); PH=np.degrees(np.arctan2(FC0[:,3],FC0[:,1]))%360
# colour and drawing go by rings round the axis, as in a real rose. The turn keeps every pane in its ring, so the window stays a rose while its rooms go through it. Only one room is red
RING={0:'gold1',16:'gold0',27:'sky1',32:'blue0',44:'gold2',46:'sky2',58:'sky0',63:'gold2',90:'gold1'}
key=[('ruby0' if e<45 else 'ruby2') if l==0 else (('blue1','green0')[int(round(p_/36.))%2]) if e==74 else RING[e] for l,e,p_ in zip(FL,ETA,PH)]
RVAL={0:1.5,16:1.4,27:.95,32:.9,44:1.15,46:.62,58:.72,63:.95,74:.72,90:.5}      # the light comes from the middle of the window; the rim is deep
# which panel of the atlas (glass.py: 0-2 flowers, 3 leaf, 4-7 beasts) and how it is turned: every second pane of a ring keeps the ring's flower, so the rose stays a rose
XA=np.degrees(np.arctan2(FC0[:,2],FC0[:,0]))%360; VARI=np.zeros(720,int); rv=np.random.default_rng(21); TONE=rv.uniform(.62,1.12,720)
for gk in {(l==0,e,round(p_)) for l,e,p_ in zip(FL,ETA,PH)}:
    ids=[i for i in range(720) if (FL[i]==0,ETA[i],round(PH[i]))==gk]; ids.sort(key=lambda i:XA[i])
    for j_,i in enumerate(ids): b_=int(key[i][-1]); VARI[i]=b_ if j_%2==0 or door[i] else ((4+(j_//2+gk[1])%4) if (gk[1] in(58,63,74,90) or gk[0]) and j_%4==1 else (3 if gk[1]<44 else (b_+1+j_//4)%3)); TONE[i]=1. if gk[0] else TONE[i]
_r=[i for i in range(720) if FL[i]==0 and not door[i]]; _r.sort(key=lambda i:(ETA[i],PH[i],XA[i]))
for n_,i in enumerate(_r): VARI[i]={1:4,3:7,6:5,8:6}.get(n_,(0,2)[n_%2])      # the red room: ruby flowers, and in four of its panes a stag, a goose, a jay, an owl
def upright(t_):      # the corner of each pane that looks up at this moment
    q_=tl.state(t_); p_=V0[F]@turn(np.radians(q_['th']),np.radians(q_['tw'])); p_=st(p_); d_=p_[...,1]+8.5; xy=p_[...,[0,2]]/d_[...,None]; xy=xy-xy.mean(1,keepdims=True); return np.argmax(xy[...,1]/np.linalg.norm(xy,axis=-1),1)
UPK=np.where(FL==0,upright(5.2),upright(1.0))
# beams: a cast moulding, not a rope
NA,NS=15,10; ea,eb=V0[E[:,0]],V0[E[:,1]]; w=np.arccos(np.clip((ea*eb).sum(1),-1,1))[:,None,None]; tt=np.linspace(0,1,NA); t=tt[None,:,None]; ARC=(np.sin((1-t)*w)*ea[:,None]+np.sin(t*w)*eb[:,None])/np.sin(w); prof=1+.55*np.exp(-((tt-.5)/.035)**2)+.35*np.exp(-((tt-.09)/.05)**2)+.35*np.exp(-((tt-.91)/.05)**2)
an=np.arange(NS)/NS*2*np.pi; sect=1+.16*np.cos(an*5)
i,j=np.meshgrid(np.arange(NA-1),np.arange(NS),indexing='ij'); fa=np.stack([(i*NS+j).ravel(),(i*NS+(j+1)%NS).ravel(),((i+1)*NS+(j+1)%NS).ravel(),((i+1)*NS+j).ravel()],1); FB=(fa[None]+np.arange(len(E))[:,None,None]*NA*NS).reshape(-1,4); rngs=np.random.default_rng(3); off=rngs.uniform(0,20,(len(E),2))
UB=np.stack(np.broadcast_arrays(tt[None,:,None]*1.0+off[:,None,None,0],(np.arange(NS)/NS*.55)[None,None,:]+off[:,None,None,1]),-1).reshape(-1,2)
# knots
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1); ob=bpy.context.object; bv=np.array([v.co for v in ob.data.vertices]); bF=np.array([p.vertices for p in ob.data.polygons]); bpy.data.objects.remove(ob); ph=np.arctan2(bv[:,1],bv[:,0]); bv=bv*(1+.10*np.cos(6*ph)*(1-bv[:,2]**2))[:,None]; FK=(bF[None]+np.arange(600)[:,None,None]*len(bv)).reshape(-1,3); UK=((bv[None,:,:2]+bv[None,:,2:]*np.array([.7,-.6]))*.3+rngs.uniform(0,20,(600,1,2))).reshape(-1,2)
# panes
g=8; pts=[];tri=[]; idx={}
for a_ in range(5):
    for i in range(g+1):
        for j in range(g+1-i): idx[a_,i,j]=len(pts); pts.append((a_,(g-i-j)/g,i/g,j/g))
    for i in range(g):
        for j in range(g-i):
            tri.append((idx[a_,i,j],idx[a_,i+1,j],idx[a_,i,j+1]))
            if i+j<g-1: tri.append((idx[a_,i+1,j],idx[a_,i+1,j+1],idx[a_,i,j+1]))
pts=np.array(pts); tri=np.array(tri); A5=np.array([[np.sin(k*2*np.pi/5),np.cos(k*2*np.pi/5)] for k in range(6)]); ka=pts[:,0].astype(int); CW=pts[:,1]
def paneuv(ids): k=UPK[ids][:,None]; uv=(pts[None,:,2:3]*A5[(ka[None]-k)%5]+pts[None,:,3:4]*A5[(ka[None]+1-k)%5])*.5*.985+.5; c=VARI[ids]; return np.stack([(uv[...,0]+(c%4)[:,None])/4,(uv[...,1]+1-(c//4)[:,None])/2],-1).reshape(-1,2)
def pane4(Q): c=Q.mean(1,keepdims=True); P=c*pts[None,:,1,None]+Q[:,ka]*pts[None,:,2,None]+Q[:,(ka+1)%5]*pts[None,:,3,None]; return P/np.linalg.norm(P,axis=-1,keepdims=True)
PA=pane4(V0[F])
def val(m,x): n=N(m,'ShaderNodeValue'); n.outputs[0].default_value=x; return n
SKYK=[]; CAMV=[]; NEARV=[]
def nearmap(m,uv): mp_=N(m,'ShaderNodeMapping'); link(m,uv,mp_.inputs[0]); NEARV.append(mp_); return mp_.outputs[0]
def vec(m,op,a_,b_=None,out=0):
    n=N(m,'ShaderNodeVectorMath'); n.operation=op; link(m,a_,n.inputs[0])
    if b_ is not None: link(m,b_,n.inputs[3 if op=='SCALE' else 1])
    return n.outputs[out]
def stars(m):
    '''the gold stars of the painted night, seen THROUGH the glass, at their own places: where the line of sight meets the ball of the sky'''
    C=N(m,'ShaderNodeCombineXYZ'); CAMV.append(C); C=C.outputs[0]; d=vec(m,'NORMALIZE',vec(m,'SUBTRACT',N(m,'ShaderNodeNewGeometry').outputs['Position'],C)); cd=vec(m,'DOT_PRODUCT',C,d,1); cc=vec(m,'DOT_PRODUCT',C,C,1); q_=math2(m,'SQRT',math2(m,'ADD',math2(m,'SUBTRACT',math2(m,'MULTIPLY',cd,cd),cc),144.)); h=vec(m,'ADD',C,vec(m,'SCALE',d,math2(m,'SUBTRACT',q_,cd))); x_=N(m,'ShaderNodeSeparateXYZ'); link(m,h,x_.inputs[0]); u_=N(m,'ShaderNodeCombineXYZ'); link(m,math2(m,'ADD',math2(m,'MULTIPLY',math2(m,'ARCTAN2',x_.outputs[0],x_.outputs[1]),.3),.5),u_.inputs[0]); link(m,math2(m,'ADD',math2(m,'MULTIPLY',N_asin(m,math2(m,'DIVIDE',x_.outputs[2],12.)),12/22.6),.5),u_.inputs[1]); sp_=N(m,'ShaderNodeSeparateColor'); link(m,img(m,'out/check/dim/s13bg.png','MIRROR',vec=nearmap(m,u_.outputs[0])).outputs[0],sp_.inputs[0]); return rng(m,sp_.outputs[0],.06,.34)
def N_asin(m,a_): n=N(m,'ShaderNodeMath'); n.operation='ARCSINE'; link(m,a_,n.inputs[0]); return n.outputs[0]
mg,b=mat('gold',.33,.5); uv=N(mg,'ShaderNodeUVMap').outputs[0]; t1=img(mg,PL+'goldworn.jpg','MIRROR',vec=uv); mp=N(mg,'ShaderNodeMapping'); link(mg,uv,mp.inputs[0]); mp.inputs['Scale'].default_value=(1.7,1.7,1); n1=noise(mg,3.2,8,.72,vec=mp.outputs[0]); wear=rng(mg,n1,.52,.64)
gc=mix(mg,.60,sr((232,176,78)),t1.outputs[0]); gc=mix(mg,rng(mg,noise(mg,1.1,3,.5,vec=mp.outputs[0]),.35,.65,0,.5),gc,sr((250,214,140))); gc=mix(mg,math2(mg,'MULTIPLY',wear,.9),gc,sr((112,40,24))); DK=attr(mg,'D').outputs['Fac']; gc=mix(mg,DK,gc,(.020,.011,.006,1)); link(mg,gc,b.inputs['Base Color']); link(mg,math2(mg,'MULTIPLY',rng(mg,wear,0,1,.95,.10),math2(mg,'SUBTRACT',1.,math2(mg,'MULTIPLY',DK,.75))),b.inputs['Metallic']); link(mg,math2(mg,'ADD',rng(mg,noise(mg,6,4,.6,vec=mp.outputs[0]),.3,.7,.20,.44),math2(mg,'MULTIPLY',wear,.25)),b.inputs['Roughness']); bump(mg,b,math2(mg,'SUBTRACT',noise(mg,7,6,.62,vec=mp.outputs[0]),math2(mg,'MULTIPLY',wear,.5)),.55,.02)
EMG=b.inputs['Emission Strength']; b.inputs['Emission Color'].default_value=(1.,.43,.08,1)
NA2,NS2=121,6; an2=np.arange(NS2)/NS2*2*np.pi; i,j=np.meshgrid(np.arange(NA2-1),np.arange(NS2),indexing='ij'); fa2=np.stack([(i*NS2+j).ravel(),(i*NS2+(j+1)%NS2).ravel(),((i+1)*NS2+(j+1)%NS2).ravel(),((i+1)*NS2+j).ravel()],1); FB2=(fa2[None]+np.arange(1200)[:,None,None]*NA2*NS2).reshape(-1,4); UB2=np.stack(np.broadcast_arrays(np.linspace(0,8,NA2)[None,:,None]+off[:,None,None,0],(np.arange(NS2)/NS2*.55)[None,None,:]+off[:,None,None,1]),-1).reshape(-1,2)
hoops=mesh('hoops',np.zeros((1200*NA2*NS2,3)),FB2,UB2,[mg]); hoops.hide_render=True
ribs=mesh('ribs',np.zeros((len(E)*NA*NS,3)),FB,UB,[mg]); knots=mesh('knots',np.zeros((600*len(bv),3)),FK,UK,[mg]); PO={}; FD=8.5; W_FULL=1920; PRND=np.random.default_rng(8).uniform(0,1,720)*.6+.4*np.clip(1.6-ETA/60.,0,1); PRN2=np.random.default_rng(5).uniform(0,1,720); VAL=np.array([RVAL.get((e,int(round(p_/36.))%2),RVAL.get(e,1.)) for e,p_ in zip(ETA,PH)])
def attrset(o,n,v): at=o.data.attributes.get(n) or o.data.attributes.new(n,'FLOAT','POINT'); at.data.foreach_set('value',np.asarray(v,np.float32))
class Out:
    def __init__(s,o): s.outputs=[o]
TINTN=[]; SPB=[]; KCOL=np.array([k_[:-1] for k_ in key])
for k in sorted(set(KCOL)):
    ids=np.where(KCOL==k)[0]; n=len(pts); FF=(tri[None]+np.arange(len(ids))[:,None,None]*n).reshape(-1,3); mm,b=mat('glass'+k,.38,.12); uvm=N(mm,'ShaderNodeUVMap').outputs[0]; far_=mix(mm,attr(mm,'S').outputs['Fac'],img(mm,PL+f'atlas_{k}.png','EXTEND',vec=uvm).outputs[0],img(mm,PL+f'bold_{k}.png','EXTEND',vec=uvm).outputs[0]); T_=N(mm,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY'); T_.inputs[0].default_value=0; link(mm,far_,T_.inputs[6]); T_.inputs[7].default_value=(1,.40,.32,1); t=T_.outputs[2]
    if k=='ruby':      # the glass that is the sky: every light in it becomes deep ruby, the drawing of the leaves stays, and the stars of the night shine through
        K_=val(mm,0.); SKYK.append(K_); SPB.append(b.inputs['Specular IOR Level']); bw=N(mm,'ShaderNodeRGBToBW'); link(mm,t,bw.inputs[0]); cc_=N(mm,'ShaderNodeCombineColor'); lu=math2(mm,'POWER',bw.outputs[0],.55)
        for c_,w_ in enumerate((.62,.008,.022)): link(mm,math2(mm,'MULTIPLY',lu,w_),cc_.inputs[c_])
        t=mix(mm,K_.outputs[0],t,cc_.outputs[0]); st_=math2(mm,'MULTIPLY',stars(mm),K_.outputs[0]); t=mix(mm,st_,t,(1.5,.86,.27,1))
    else: TINTN.append(T_)
    al=rng(mm,math2(mm,'SUBTRACT',math2(mm,'MULTIPLY',attr(mm,'A').outputs['Fac'],1.08),attr(mm,'C').outputs['Fac']),0.,.045)      # a pane opens and closes like an iris: the glass grows out of its frame. It is never half there
    em=N(mm,'ShaderNodeEmission'); link(mm,t,em.inputs[0]); link(mm,attr(mm,'G').outputs['Fac'],em.inputs[1]); link(mm,t,b.inputs['Base Color']); ad=N(mm,'ShaderNodeAddShader'); link(mm,b.outputs[0],ad.inputs[0]); link(mm,em.outputs[0],ad.inputs[1]); tr=N(mm,'ShaderNodeBsdfTransparent'); mx=N(mm,'ShaderNodeMixShader'); link(mm,al,mx.inputs[0]); link(mm,tr.outputs[0],mx.inputs[1]); link(mm,ad.outputs[0],mx.inputs[2]); link(mm,mx.outputs[0],mm.node_tree.nodes['Material Output'].inputs[0]); bump(mm,b,noise(mm,20,4,.6,vec=uvm),.4,.01)
    mm.cycles.emission_sampling='NONE'
    PO[k]=(ids,mesh('pane'+k,np.zeros((len(ids)*n,3)),FF,paneuv(ids),[mm])); attrset(PO[k][1],'C',np.tile(CW,len(ids))); PO[k][1].visible_shadow=False      # glass lets the lamps through: the gold in front of the red walls stays gold
MB=os.environ.get('MB','1')=='1'; RA=.88; W0,W1=.45,.535; REDE=REDV[E[:,0]]&REDV[E[:,1]]
L=bpy.data.lights.new('mid','POINT'); L.energy=5; L.shadow_soft_size=.05; L.color=(1,.80,.55); lo=bpy.data.objects.new('mid',L); s.collection.objects.link(lo)
mb,bb=mat('bg',1,0); em=N(mb,'ShaderNodeEmission'); t=img(mb,'out/check/dim/s13bg.png','MIRROR',vec=nearmap(mb,N(mb,'ShaderNodeUVMap').outputs[0])); sepc=N(mb,'ShaderNodeSeparateColor'); link(mb,t.outputs[0],sepc.inputs[0])
# the same painted sky in ruby: what was blue is red, the gold of the stars is the same gold at the same place
r_,b_=sepc.outputs[0],sepc.outputs[2]; cl=rng(mb,noise(mb,.35,5,.6),.3,.7,.45,1.5); cc=N(mb,'ShaderNodeCombineColor'); link(mb,math2(mb,'ADD',math2(mb,'MULTIPLY',math2(mb,'MULTIPLY',b_,2.5),cl),math2(mb,'MULTIPLY',r_,1.5)),cc.inputs[0]); link(mb,math2(mb,'MULTIPLY',r_,1.0),cc.inputs[1]); link(mb,math2(mb,'ADD',math2(mb,'MULTIPLY',r_,.26),math2(mb,'MULTIPLY',b_,.05)),cc.inputs[2])
wx=N(mb,'ShaderNodeSeparateXYZ'); link(mb,N(mb,'ShaderNodeTexCoord').outputs['Window'],wx.inputs[0]); dx=math2(mb,'MULTIPLY',math2(mb,'SUBTRACT',wx.outputs[0],.5),2.); dy=math2(mb,'MULTIPLY',math2(mb,'SUBTRACT',wx.outputs[1],.5),1.125); rad=math2(mb,'SQRT',math2(mb,'ADD',math2(mb,'MULTIPLY',dx,dx),math2(mb,'MULTIPLY',dy,dy))); rad=math2(mb,'ADD',rad,rng(mb,noise(mb,.5,5,.65),.3,.7,-.12,.12)); WIPE=N(mb,'ShaderNodeMapRange'); link(mb,rad,WIPE.inputs[0])
link(mb,t.outputs[0],em.inputs[0]); SKS=val(mb,.8); link(mb,math2(mb,'MULTIPLY',SKS.outputs[0],rng(mb,rad,.30,1.15,1.12,.34)),em.inputs[1]); link(mb,em.outputs[0],mb.node_tree.nodes['Material Output'].inputs[0]); SE=em
mb.cycles.emission_sampling='NONE'
ga,ge=np.meshgrid(np.radians(np.linspace(-150,150,61)),np.radians(np.linspace(-50,50,35)),indexing='ij'); SV=12*np.stack([np.sin(ga)*np.cos(ge),np.cos(ga)*np.cos(ge),np.sin(ge)],-1).reshape(-1,3); SU=np.stack([ga*12/40+.5,ge*12/22.6+.5],-1).reshape(-1,2); i,j=np.meshgrid(np.arange(60),np.arange(34),indexing='ij'); mesh('bg',SV,np.stack([(i*35+j).ravel(),((i+1)*35+j).ravel(),((i+1)*35+j+1).ravel(),(i*35+j+1).ravel()],1),SU,[mb])
# the round rim of the window: two gold rolls, a band of dark blue enamel and 50 gold beads. It stays where it is, so one sees what is before the window and what is behind it
NR,NQ=300,14
def torus(R,r,fl=0.): u=np.arange(NR)/NR*2*np.pi; w=np.arange(NQ)/NQ*2*np.pi; rr=r*(1+fl*np.cos(w*3+u[:,None]*40)); q_=R+rr*np.cos(w); return np.stack([q_*np.sin(u)[:,None],-rr*np.sin(w)*1.35,q_*np.cos(u)[:,None]],-1).reshape(-1,3)
i,j=np.meshgrid(np.arange(NR),np.arange(NQ),indexing='ij'); TF=np.stack([(i*NQ+j).ravel(),(i*NQ+(j+1)%NQ).ravel(),(((i+1)%NR)*NQ+(j+1)%NQ).ravel(),(((i+1)%NR)*NQ+j).ravel()],1); TU=np.stack([i/NR*16,j/NQ*.5],-1).reshape(-1,2)
rimA=mesh('rimA',torus(1.53,.036),TF,TU,[mg]); rimB=mesh('rimB',torus(1.71,.05),TF,TU,[mg]); mn,bn=mat('enamel',.25,.5); bn.inputs['Base Color'].default_value=(.006,.018,.16,1); bn.inputs['Emission Color'].default_value=(.005,.016,.15,1); bn.inputs['Emission Strength'].default_value=.7
u=np.arange(NR)/NR*2*np.pi; BA=np.stack([np.sin(u),0*u,np.cos(u)],-1); i=np.arange(NR); band=mesh('band',np.concatenate([BA*1.53,BA*1.71]),np.stack([i,(i+1)%NR,(i+1)%NR+NR,i+NR],1),None,[mn]); KA=np.arange(50)/50*2*np.pi; KC=np.stack([np.sin(KA),0*KA-.03,np.cos(KA)],-1)*[1.62,1,1.62]; beads=mesh('beads',(KC[:,None]+bv[None]*.040).reshape(-1,3),(bF[None]+np.arange(50)[:,None,None]*len(bv)).reshape(-1,3),(bv[None,:,:2]*.2+np.linspace(0,9,50)[:,None,None]).repeat(1,0).reshape(-1,2),[mg])
RIM_=[False]
def rimset(q):
    k=q['rim']; a_=np.radians(q['tw']); 
    for o in(rimA,rimB,band,beads): o.rotation_euler=(0,a_,0); o.hide_render=k<.02 or (o in(band,beads) and k<.5)
    if k<.999 or RIM_[0]:      # also back again when a later picture was made before an earlier one
        RIM_[0]=k<.999
        rimA.data.vertices.foreach_set('co',torus(1.53,.036*k).astype(np.float32).ravel()); rimB.data.vertices.foreach_set('co',torus(1.71,.05*k).astype(np.float32).ravel()); rimA.data.update(); rimB.data.update(); g_=ss(.5,1.,k); beads.data.vertices.foreach_set('co',(KC[:,None]+bv[None]*.040*g_).astype(np.float32).ravel()); beads.data.update(); band.data.vertices.foreach_set('co',np.concatenate([BA*(1.53+.09*(1-g_)),BA*(1.71-.09*(1-g_))]).astype(np.float32).ravel()); band.data.update()
world((.42,.33,.24),.36); area((-4,-7,5),1.2,900,(0,0,0),(1,.9,.72)); fil=area((5,-5,-3),3,160,(0,0,0),(.45,.55,1))
cam=camera((0,-7.6,0),(0,0,0),tl.LENS); GONE=np.array([0,60.,0])
def tubes(P,r,an,sect):
    d=np.gradient(P,axis=1); d/=np.linalg.norm(d,axis=-1,keepdims=True)+1e-9; up=np.array([.3,.5,.81]); B=np.cross(d,up); B/=np.linalg.norm(B,axis=-1,keepdims=True)+1e-9; Dv=np.cross(d,B); return P[:,:,None]+r[:,:,None,None]*sect[None,None,:,None]*(np.cos(an)[None,None,:,None]*B[:,:,None]+np.sin(an)[None,None,:,None]*Dv[:,:,None])
PV=[[] for _ in E]; _ei={tuple(sorted(e)):i for i,e in enumerate(E)}
for i,f in enumerate(F):
    for a_,b_ in zip(f,np.roll(f,-1)): PV[_ei[tuple(sorted((a_,b_)))]].append(i)
PV=np.array(PV)
VE=np.zeros((600,4),int); _c=np.zeros(600,int)
for i,(a_,b_) in enumerate(E):
    for k in(a_,b_): VE[k,_c[k]]=i; _c[k]+=1
def beside(al): return ss(.30,.95,al[PV].max(1))      # a beam is seen only as far as there is glass beside it: no empty loops of wire
def when(t):
    '''the clock for the glass: 'th' is the turn of the window, 'thr' the turn of the rings (72 degrees more: the same cell, but the beams have the names under which they become rings)'''
    q=tl.state(t); q['thr']=q['th']; q['th']=q['tha']
    if q['dark']: q['bars']=0.; q['rim']=0.; q['glass']=0.      # after the fall there is nothing but black and the forty rings
    return q
def vdir(q): c=-np.array(q['cam'],float); c/=np.linalg.norm(c); k=.45*float(ss(.4,.8,q['flat'])) if q['t']<4 else 1.; v=np.array([0,1.,0])*(1-k)+c*k; return v/np.linalg.norm(v)
def before(P,q,M):
    """1 for what stands between the lens and the red room when that comes back from behind: the window opens there first, then the room fills the place"""
    if q['iris']<=0: return np.zeros(P.shape[:-1])
    cp=np.array(q['cam'],float); rp=st(V0[REDV]@M); rc=rp.mean(0); v=rc-cp; d=np.linalg.norm(v); v/=d; e=rp-cp; h=e@v; Rr=min(1.08*(np.linalg.norm(e-h[:,None]*v,axis=1)/h).max(),.10); e=P-cp; h=e@v; g_=np.linalg.norm(e-h[...,None]*v,axis=-1)/np.maximum(h,.1); return q['iris']*ss(.94*Rr,.80*Rr,g_)*(h<d+.1)
def lighter(P,q): n=np.linalg.norm(P,axis=-1); return 1-.5*ss(.02,.50,-(P@vdir(q))/(n+1e-6))*ss(2.6,1.9,n)      # beams on our side carry no glass: they are slim, so that nothing crosses the painted panes
A36=min((-36,36),key=lambda g_:abs((g_+.3*20+180)%360-180)) if not os.environ.get('A36') else int(os.environ['A36'])
SIG=np.diag([1.,-1.,1.,1.])@R4(0,2,np.radians(A36)); assert np.abs((V0[REDV]@SIG)[:,None]-V0[REDV][None]).max(-1).min(1).max()<1e-6      # the mirror turn that takes the red room into itself, its last door into its first
RIMR=1.80
def redpos(Q,q):
    """points of the red room -> (place, 1/(1-w)). First it stands before the window (the turn as it is). Then the window comes in through its last door and the same walls close behind the window: there the turn goes on. No wall is ever changed for another one"""
    m=q['morph']; tw=np.radians(q['tw']); A=None
    if m<1:
        th0=float(tl.TH(tl.M0)); s_=min(1.,m/.46); T_=(float(tl.TH(tl.M0+.01))-th0)*100*.46*(tl.M1-tl.M0); tha=q['th'] if m<=0 else th0+(171.-th0)*s_*s_*(3-2*s_)+T_*s_*(1-s_)**2; a_=Q@turn(np.radians(tha),tw); A=st(a_); ka_=1/(1-a_[...,3]+1e-6)
        if m<=0: return A,ka_
    thb=188+3*np.log1p(np.exp((q['th']-188)/3)) if q['th']<230 else q['th']; b_=Q@SIG@turn(np.radians(thb),tw); B=st(b_); kb_=1/(1-b_[...,3]+1e-6)
    if m>=1: return B,kb_
    cp=np.array(q['cam'],float); da,db=A-cp,B-cp; la,lb=np.linalg.norm(da,axis=-1,keepdims=True),np.linalg.norm(db,axis=-1,keepdims=True); u=ss(.36,.90,m); v=ss(.44,1.,m); n_=da/la*(1-v)+db/lb*v; n_/=np.linalg.norm(n_,axis=-1,keepdims=True); return cp+n_*np.exp(np.log(la)*(1-u)+np.log(lb)*u),np.exp(np.log(ka_)*(1-u)+np.log(kb_)*u)
HT,HR,_HA=5.6,float(os.environ.get('HR','.62')),None
def palpha(q,X,cp):
    """how much glass every pane shows"""
    v=X(V0); fcn=X(FC0); fp=st(fcn); redp=FL==0; fp[redp]=redpos(FC0[redp],q)[0]; m=q['morph']; size=.33/(1-fcn[:,3]); dist=np.linalg.norm(fp-cp,axis=1); fn=np.linalg.norm(fp,axis=1); nr=(fp@vdir(q))/(fn+1e-6); wm=np.where(REDV[F],-1,v[F][...,3]).max(1); back=m>0
    al=ss(-.08,.14,nr); al=np.maximum(al,ss(.34,.20,fn)); al=al*np.where(redp,1,ss(W1,W0,wm)**1.5); al=np.where(redp,1.,al); al=al*ss(.45,1.5,dist/np.maximum(size,1e-3)); al=np.where(door,ss(.05,.30,fp[:,1])*ss(W1,W0,v[F][...,3].max(1))**1.5,al); al=np.where(fn>30,0,al)
    if back:      # all walls stand; the door shuts behind the window; when the room draws together the walls between us and the window open
        kb=ss(7.5,7.9,q['t']); r_=np.where(door,ss(.62,.97,m),1.); al=np.where(redp,r_*(1-kb)+kb*1.02*ss(-.5,1.5,fp[:,1]),al)
    al=ss(.12,.50,al); al=np.where(al<.15,0,al)
    if q.get('hold'):      # the glass in the middle of the window that stood there at HT stays: no pane opens there while we look (it was seen as breaking)
        global _HA
        if _HA is None: q0=when(HT); M0_=turn(np.radians(q0['th']),np.radians(q0['tw'])); _HA=palpha(q0,lambda Q:Q@M0_,np.array(q0['cam']))[0]
        rad=np.hypot(fp[:,0],fp[:,2])/np.maximum(fp[:,1]-cp[1],.1)*tl.LENS/36*1280/360; al=np.where(redp,al,np.maximum(al,q['hold']*_HA*ss(HR+.12,HR,rad)))
    return al,v,fp,dist,redp,back
def press(Q,q):
    """the window begins as a flat thing: every point slides along its line of sight (seen from the front) into the plane of the rim, so from the front nothing changes"""
    if q['flat']>.999: return Q
    y=Q[...,1:2]; k=(q['flat']*y+FD)/np.maximum(y+FD,.5); return np.where(np.abs(Q).max(-1,keepdims=True)>40,Q,np.array([0,-FD,0])+(Q-np.array([0,-FD,0]))*k)
def geo(q,big):
    """all points of one moment: beams (or hoops), knots, panes"""
    M=turn(np.radians(q['th']),np.radians(q['tw'])); X=lambda Q:Q@M; cp=np.array(q['cam']); al_=palpha(q,X,cp)[0]; bes=beside(al_); kbes=bes[VE].max(1)
    A=X(ARC); P=st(A); kw=1/(1-A[...,3]); P[REDE],kw[REDE]=redpos(ARC[REDE],q); vis=np.where(REDE,1.,bes)*q['bars']; r=np.where(REDE,.0150,.0100)[:,None]*kw*prof[None]; r=np.minimum(r,.24-.08*ss(0,.6,q['morph']))*vis[:,None]*np.where(REDE[:,None],1.,lighter(P,q)*(1-before(P,q,M))); r=np.minimum(r,.022*np.linalg.norm(P-cp,axis=-1)); far=np.where(vis<.02,99,np.linalg.norm(P,axis=-1).max(1)); Q=np.where((far>45)[:,None,None,None],GONE,tubes(P,r,an,sect)); G={'ribs':Q}
    if big:      # only the forty; each one comes out of its own beam when its time has come
        g_=np.broadcast_to(q['grow'],(1200,))[tl.MAIN]; A=(rings(q['grow'],q['hopf'],NA2)[tl.MAIN])@turn(np.radians(q['thr']),np.radians(q['tw'])); P=st(A); lim=(W1+.30*ss(0,.6,g_))[:,None]; vis=ss(lim,lim-.12,A[...,3])*ss(0,.10,g_)[:,None]; r=np.minimum(.0112/(1-A[...,3]),.10)*vis*(1-.86*q['thin'])*(1+.6*q['few'])*ss(.8,3.,np.linalg.norm(P-cp,axis=-1)); P=np.where(A[...,3:]>.93,P/np.linalg.norm(P,axis=-1,keepdims=True)*5.2,P); QQ=np.broadcast_to(GONE,(1200,NA2,NS2,3)).copy(); QQ[tl.MAIN]=np.where((g_<=0)[:,None,None,None],GONE,tubes(P,r,an2,np.ones(NS2))); G['hoops']=QQ
    v=X(V0); p=st(v); kw=1/(1-v[:,3]); p[REDV],kw[REDV]=redpos(V0[REDV],q); kv=np.where(REDV,1.,ss(W1,W0,v[:,3])); rk=np.minimum(np.minimum(np.where(REDV,.030,.0190)*kw,.42-.14*ss(0,.6,q['morph'])),.036*np.linalg.norm(p-cp,axis=1))*kv*q['bars']*np.where(REDV,1.,kbes*lighter(p,q)*(1-before(p,q,M))); fr=(np.linalg.norm(p,axis=1)>45)|(kv<.02); p=np.where(fr[:,None],GONE,p); G['knots']=p[:,None]+bv[None]*rk[:,None,None]
    for k,(ids,o) in PO.items(): Q=redpos(PA[ids],q)[0] if k=='ruby' else st(X(PA[ids])); bad=(np.abs(Q).max((1,2))>(60 if k!='ruby' else 400))|(al_[ids]<=0); G[k]=np.where(bad[:,None,None],GONE,Q)      # an open pane is taken away: a great unseen one would steal the light of the lamps
    return {k:press(Q,q) for k,Q in G.items()}
def setup(q,q2=None):
    """q2: the state a 24th later; then fast things are blurred by their own speed"""
    M=turn(np.radians(q['th']),np.radians(q['tw'])); X=lambda Q:Q@M; aim(cam,q['cam'],q['to']); cp=np.array(q['cam']); big=q['t']>tl.G0; ribs.hide_render=q['bars']<=0; knots.hide_render=q['bars']<=0; hoops.hide_render=not big; G=geo(q,big); G2=geo(q2,big) if q2 else None; s.render.use_motion_blur=bool(q2); s.render.motion_blur_shutter=.34 if not 7.4<q['t']<9.6 else .2
    OB=dict(ribs=ribs,hoops=hoops,knots=knots,**{k:o for k,(_,o) in PO.items()})
    for k,Q in G.items():
        me=OB[k].data; Q=Q.astype(np.float32); me.vertices.foreach_set('co',Q.ravel())
        if q2: vel=(G2[k]-Q)*24; vel=np.where(np.linalg.norm(vel,axis=-1,keepdims=True)>120,0,vel); at=me.attributes.get('velocity') or me.attributes.new('velocity','FLOAT_VECTOR','POINT'); at.data.foreach_set('vector',vel.astype(np.float32).ravel())
        elif me.attributes.get('velocity'): me.attributes.remove(me.attributes['velocity'])
        me.update()
    al,v,fp,dist,redp,back=palpha(q,X,cp)
    go=1-ss(9.74+.34*PRND,9.92+.34*PRND,q['t']); goR=1-ss(9.88+.22*PRN2,10.12+.22*PRN2,q['t']); al=al*np.where(redp,goR,go); al=np.where(redp,al,al*(1-before(fp,q,M)))*(q['glass']>0)       # the panes go out one after the other, like lamps
    pn=st(v[F]); pn[redp]=redpos(V0[F[redp]],q)[0]; nn=np.cross(pn[:,1]-pn[:,0],pn[:,2]-pn[:,0]); nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9; vv=fp-cp; vv/=np.linalg.norm(vv,axis=1,keepdims=True); face=np.abs((nn*vv).sum(1)); px=(np.linalg.norm(pn-fp[:,None],axis=-1).mean(1)/np.maximum(dist,.1))*W_FULL*tl.LENS/36*(.35+.65*face)
    kb=ss(0,1,q['morph']); gl=1.35*VAL*TONE*np.where(redp,1.02*(1-kb)+kb*(.42+.75*face)*(.72+.4*ss(200,240,q['th']))*(1-.40*q['sky']),1.); gl=np.where(redp,gl/VAL,gl); soft=ss(95,45,px); dk=.86*(1-ss(9.8,10.2,q['t'])); attrset(ribs,'D',np.repeat(np.where(REDE,0,dk),NA*NS)); attrset(knots,'D',np.repeat(np.where(REDV,0,.6*dk),len(bv)))
    for k,(ids,o) in PO.items(): n=len(pts); attrset(o,'A',np.repeat(al[ids],n)); attrset(o,'G',np.repeat(gl[ids],n)); attrset(o,'S',np.repeat(soft[ids],n))
    for n_ in TINTN: n_.inputs[0].default_value=.30*q['lit']
    pole=X(C0)[red][3];  L.energy=float(2.2+2.5*ss(.6,1,pole)); SKS.outputs[0].default_value=.8*(1-q['dark'])
    for n_ in SKYK: n_.outputs[0].default_value=q['sky']
    for n_ in SPB: n_.default_value=.12*(1-ss(0,.6,q['morph']))
    for n_ in NEARV: n_.inputs['Scale'].default_value=(1/q['near'],1/q['near'],1); n_.inputs['Location'].default_value=(.5-.5/q['near'],.5-.5/q['near'],0)
    for n_ in CAMV:
        for i_ in range(3): n_.inputs[i_].default_value=float(q['cam'][i_])
    li=q['lit']; bpy.context.scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.42+.35*li,.33-.23*li,.24-.18*li,1)
    rimset(q); EMG.default_value=.22*float(ss(10.0,10.5,q['t']))      # the gold begins to be light
if mode=='look':
    L_=[]; tmp=a[1][:-4]+'_%02d.png'
    for n_,sp in enumerate(a[2].split(';')):
        kv={x.split('=')[0]:float(x.split('=')[1]) for x in sp.split(',')}; t_=kv.pop('t',None); t_=None if t_ is None else tl.clock(t_); q=when(t_ or 0.); q['tw']=.3*kv['th'] if 'th' in kv else q['tw']; q.update(kv); setup(q,when(t_+1/24.) if t_ is not None and MB and 'lens' not in kv else None); cam.data.lens=kv.get('lens',tl.LENS); s.render.filepath=os.path.abspath(tmp%n_); t0=time.time(); bpy.ops.render.render(write_still=True); print('LOOK',sp,round(time.time()-t0,2))
    sys.stdout.flush(); os._exit(0)
if mode=='tiles':      # sharp still plates for the endless loop (loop.py): python tools/blend.py "s40 tiles" scenes/s40/r40.py tiles SET ; a plate is a mosaic of pictures of draft size, each with a longer lens and a shifted middle. Units: half heights of the picture at 45 mm
    SETS=dict(room1=(92/24.,135,3,4,1.12,.64),room2=(92/24.,405,3,4,.37,.21),room3=(92/24.,900,3,4,.17,.096),win=(6.5,135,3,5,1.12,.64),pause=(7.75,90,2,2,1.7,.97)); SETS.update({k+'_g':v for k,v in SETS.items() if k!='pause'}); od='out/frames3d/s40/loop/'; os.makedirs(od,exist_ok=True); t0=time.time()
    for nm in a[1].split(','):
        t_,ln,nx,ny,dx_,dy_=SETS[nm]; q=when(tl.clock(t_)); q.update(dict(glass=0.,dark=1.) if nm.endswith('_g') else dict(hold=1.) if nm=='pause' else {}); setup(q,None); cam.data.lens=ln; wu=3.5555556*45/ln
        for i in range(nx):
            for j in range(ny):
                p=os.path.abspath(f'{od}{nm}_{i}_{j}.png')
                if os.path.exists(p): continue
                if time.time()-t0>95: print('CHUNK DONE'); sys.stdout.flush(); os._exit(3)
                t1=time.time(); cam.data.shift_x=(i-(nx-1)/2)*dx_/wu; cam.data.shift_y=(j-(ny-1)/2)*dy_/wu; s.render.filepath=p[:-4]+'.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(p[:-4]+'.tmp.png',p); print('TILE',nm,i,j,round(time.time()-t1,2))
    print('ALL DONE'); sys.stdout.flush(); os._exit(0)
if mode=='slow':      # the room closes behind the window, slowly: python tools/blend.py "s40 slow" scenes/s40/r40.py slow A B ; film pictures A..B at the moments loop.moment(f/24) of the clock
    import loop; od='out/frames3d/s40/g4/'; os.makedirs(od,exist_ok=True); t0=time.time()
    for f in sorted(range(int(a[1]),int(a[2])),key=lambda f:(f%8!=0,f%4!=0,f)):
        p=os.path.abspath(f'{od}{f:05d}.png')
        if os.path.exists(p): continue
        if time.time()-t0>95: print('CHUNK DONE'); sys.stdout.flush(); os._exit(3)
        t1=time.time(); q=when(loop.moment(f/24.)); q2=when(loop.moment(f/24.)+1/24.); q['hold']=q2['hold']=1.; setup(q,q2); s.render.motion_blur_shutter=.34*max(.1,(loop.moment((f+1)/24.)-loop.moment(f/24.))*24); s.render.filepath=p[:-4]+'.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(p[:-4]+'.tmp.png',p); print('FRAME',f,round(time.time()-t1,2))
    print('ALL DONE'); sys.stdout.flush(); os._exit(0)
if mode=='dry':      # no picture, no graphics card: does the program run at every moment?
    for f in range(0,240,int(a[1])): setup(when(tl.clock(f/24.)),when(tl.clock((f+1)/24.)) if 3.<f/24.<9.45 else None); print('DRY',f,sys.stdout.flush())
    os._exit(0)
A_,B_=int(a[1]),int(a[2]); fd='out/frames3d/s40/g3/'; os.makedirs(fd,exist_ok=True); t0=time.time()
MBT=lambda f:MB and 3.<f/24.<9.45
for f in sorted(range(A_,B_),key=lambda f:(f%12!=0,f%4!=0,f)):
    p=os.path.abspath(f'{fd}{f:05d}.png')
    if os.path.exists(p): continue
    if time.time()-t0>120: print('CHUNK DONE'); sys.stdout.flush(); os._exit(3)
    t1=time.time(); setup(when(tl.clock(f/24.)),when(tl.clock((f+1)/24.)) if MBT(f) else None); s.render.filepath=p[:-4]+'.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(p[:-4]+'.tmp.png',p); print('FRAME',f,round(time.time()-t1,2))
print('ALL DONE'); sys.stdout.flush(); os._exit(0)
