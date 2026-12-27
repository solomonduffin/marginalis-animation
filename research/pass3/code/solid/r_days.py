"""all his days: r_days.py out mode [frames]"""
import sys; sys.path[:0]=['out/check/solid']; from solidfool import *
a=sys.argv[sys.argv.index('--')+1:]; out,mode=a[0],a[1]; only=[int(x) for x in a[2].split(',')] if len(a)>2 else None; W_,H_,SP=(1920,1080,144) if mode=='still' else (960,540,72)
s=start(W_,H_,int(os.environ.get('SPP',SP))); z=np.load('out/check/solid/days.npz'); V,F_,C=z['V'],z['F'],z['C']; Nt,H,W,S_,T_=int(z['Nt']),int(z['H']),int(z['W']),float(z['S']),float(z['T'])
VS=1.25; TILE=T_*VS; NT=11; LEN=TILE*NT
SS=np.linspace(-1,LEN+2,30000); hd=np.radians(np.interp(SS,[0,1.2,3,6,9,13,17,22,28,34,42,52,60],[38,58,84,74,30,-38,-62,-20,44,52,4,-26,-10])); ker=np.hanning(1100); ker/=ker.sum(); hd=np.convolve(np.pad(hd,550,'edge'),ker,'same')[550:-550]; dx,dy=np.sin(hd),np.cos(hd); ds=SS[1]-SS[0]; cx=np.cumsum(dx)*ds; cy=np.cumsum(dy)*ds; i0=np.searchsorted(SS,0); cx-=cx[i0]; cy-=cy[i0]
def at(q): return np.array([np.interp(q,SS,cx),np.interp(q,SS,cy)]),np.array([np.interp(q,SS,dx),np.interp(q,SS,dy)])
HGT=lambda y:.0105*np.clip(np.asarray(y,float)-4.5,0,40)**1.95          # the page itself rises far away, so that every bend is seen
def place(q,X,Z): c,t=at(q); t=t/np.linalg.norm(t,axis=0); return np.stack([c[0]+X*t[1],c[1]-X*t[0],Z+HGT(c[1]-X*t[0])],1)
HAZE=(.0075,.018,.105)
def haze(m,a=7.,b=33.,p=1.25):
    """things far away sink into the blue of the sky"""
    m.use_transparent_shadow=False; nt=m.node_tree; o=nt.nodes['Material Output']; sh=o.inputs[0].links[0].from_socket; cd=N(m,'ShaderNodeCameraData'); f=math2(m,'MULTIPLY',math2(m,'POWER',rng(m,cd.outputs['View Distance'],a,b),p),1.); em=N(m,'ShaderNodeBsdfTransparent'); mx=N(m,'ShaderNodeMixShader'); link(m,f,mx.inputs[0]); link(m,sh,mx.inputs[1]); link(m,em.outputs[0],mx.inputs[2]); link(m,mx.outputs[0],o.inputs[0])
m,b=mat('days',.55,.3); col=N(m,'ShaderNodeVertexColor',layer_name='Col'); uv=N(m,'ShaderNodeUVMap'); sp=N(m,'ShaderNodeSeparateXYZ'); link(m,uv.outputs[0],sp.inputs[0]); gm=N(m,'ShaderNodeGamma'); gm.inputs[1].default_value=2.2; link(m,col.outputs[0],gm.inputs[0]); hs=N(m,'ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=1.18; hs.inputs['Value'].default_value=1.05; link(m,gm.outputs[0],hs.inputs['Color'])
slat=rng(m,math2(m,'PINGPONG',math2(m,'MULTIPLY',sp.outputs[0],36.),.5),0,.055,1.,0.); fine=rng(m,math2(m,'PINGPONG',math2(m,'MULTIPLY',sp.outputs[0],108.),.5),0,.10,1.,0.)
gv=N(m,'ShaderNodeMapping'); link(m,uv.outputs[0],gv.inputs[0]); gv.inputs['Scale'].default_value=(5,60,1); gr=noise(m,1,6,.65,vec=gv.outputs[0]); no=noise(m,30,7,.7); big=noise(m,3,3,.5)
vo=N(m,'ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value=34; tc=N(m,'ShaderNodeTexCoord'); link(m,tc.outputs['Object'],vo.inputs['Vector']); cr=math2(m,'MULTIPLY',rng(m,vo.outputs['Distance'],.006,.030,1.,0.),rng(m,big,.42,.6,.1,1.)); geo=N(m,'ShaderNodeNewGeometry'); edge=rng(m,math2(m,'ADD',geo.outputs['Pointiness'],math2(m,'MULTIPLY',math2(m,'SUBTRACT',no,.5),.12)),.55,.58); cav=rng(m,geo.outputs['Pointiness'],.40,.49,1.,0.)
c=mix(m,math2(m,'MULTIPLY',gr,.35),hs.outputs[0],(.30,.22,.13),'MULTIPLY'); chip=math2(m,'MAXIMUM',rng(m,no,.645,.655),math2(m,'MULTIPLY',edge,.7)); c=mix(m,math2(m,'MULTIPLY',cr,.5),c,sr((58,36,22))); c=mix(m,chip,c,sr((220,204,172))); c=mix(m,rng(m,no,.69,.70),c,sr((150,104,62))); c=mix(m,math2(m,'MULTIPLY',cav,.55),c,sr((58,32,18))); c=mix(m,math2(m,'MULTIPLY',fine,.22),c,sr((52,30,18))); c=mix(m,math2(m,'MULTIPLY',slat,.62),c,sr((38,22,14))); link(m,c,b.inputs['Base Color']); bump(m,b,math2(m,'ADD',math2(m,'ADD',math2(m,'MULTIPLY',slat,-1.),math2(m,'MULTIPLY',chip,-.4)),gr),.4,.006); haze(m)
X=(V[:,2]-W*.52)/S_; Z=(H-14-V[:,1])/S_
for k in range(NT):
    q=(V[:,0]/Nt+k)*TILE; mesh(f'days{k}',place(q,X,np.maximum(Z,0)),F_,np.stack([V[:,0]/Nt+k,Z],1),[m],col=C)
mg,b=mat('floor',.85,.1); tc=N(mg,'ShaderNodeTexCoord'); mp=N(mg,'ShaderNodeMapping'); link(mg,tc.outputs['Object'],mp.inputs[0]); mp.inputs['Scale'].default_value=(.22,.36,1); t=img(mg,'assets/plates/s01/vel_a.jpg','MIRROR',vec=mp.outputs[0]); mp.inputs['Location'].default_value=(.3,.2,0); sx=N(mg,'ShaderNodeSeparateXYZ'); link(mg,tc.outputs['Object'],sx.inputs[0]); w_=math2(mg,'ADD',sx.outputs[0],math2(mg,'MULTIPLY',noise(mg,.6,2,.5),.05)); r=rng(mg,math2(mg,'PINGPONG',math2(mg,'MULTIPLY',w_,2.2),.5),0,.018,1.,0.); link(mg,mix(mg,math2(mg,'MULTIPLY',r,.5),mix(mg,1.,t.outputs[0],(.80,.76,.70),'MULTIPLY'),(.25,.08,.05)),b.inputs['Base Color']); bump(mg,b,noise(mg,3,6,.6),.3,.02); haze(mg,6.,30.,1.15); gy=np.linspace(-9,48,115); q=np.array([[x,y,HGT(y)] for y in gy for x in(-70,70)]); ii=np.arange(114)*2; mesh('floor',q,np.stack([ii,ii+1,ii+3,ii+2],1),None,[mg])
mb,bb=mat('bg',1,0); em=N(mb,'ShaderNodeEmission'); t=img(mb,'out/check/dim/s13bg.png','MIRROR'); sx=N(mb,'ShaderNodeSeparateXYZ'); link(mb,N(mb,'ShaderNodeTexCoord').outputs['UV'],sx.inputs[0]); link(mb,mix(mb,1.,t.outputs[0],(.60,.62,.66),'MULTIPLY'),em.inputs[0]); link(mb,em.outputs[0],mb.node_tree.nodes['Material Output'].inputs[0])
# the sky is a wide round wall
an=np.linspace(-1.9,1.9,60); R=84; q=np.array([[R*np.sin(x),R*np.cos(x)-6,zz] for x in an for zz in(-34,40)]); ii=np.arange(59)*2; mesh('bg',q,np.stack([ii,ii+2,ii+3,ii+1],1),np.array([[(x+1.9)*R/88.,v] for x in an for v in(-.80,.92)]),[mb])
# he himself, at the front
FC=('calm','shock','delight','sad','wonder','happy','worry','curious','laugh','look','blink')
H0=Fool(faces=('wonder','look'),hands=(('open',),('relaxed',)),name='H'); 
ROW=[(1.75,'laugh',1,dict(torso=(3,26,0),head=(6,-8,-6),armL=(58,30,0),foreL=(52,50,0),armR=(-26,46,0),foreR=(16,58,0),crest=-8,tasL=22,tasR=14),('open','relaxed')),
 (2.62,'sad',1,dict(torso=(-3,34,0),head=(-9,14,8),armL=(8,46,0),foreL=(-26,66,0),armR=(-8,46,0),foreR=(26,66,0),crest=16),('relaxed','relaxed')),
 (3.45,'shock',1,dict(torso=(2,20,0),head=(4,-10,-14),armL=(22,40,0),foreL=(-24,108,0),armR=(-22,40,0),foreR=(24,108,0),crest=-12,tasL=20,tasR=-20),('open','open')),
 (4.30,'happy',0,dict(torso=(5,28,0),head=(10,-2,0),armL=(-8,40,0),foreL=(-20,84,0),armR=(-66,20,0),foreR=(-54,40,0),crest=-14,tasL=20,tasR=18),('fist','open')),
 (5.15,'blink',0,dict(torso=(-6,40,0),head=(-16,20,0),armL=(4,52,0),foreL=(-34,40,0),armR=(-4,52,0),foreR=(34,40,0),crest=26,tasL=-10,tasR=-10),('relaxed','relaxed')),
 (6.0,'curious',0,dict(torso=(0,32,18),head=(4,-6,30),armL=(12,44,0),foreL=(-10,60,0),armR=(-10,30,0),foreR=(10,30,0)),('relaxed','relaxed')),
 (6.9,'delight',0,dict(torso=(4,22,0),head=(-6,-6,0),armL=(66,20,0),foreL=(60,40,0),armR=(-66,20,0),foreR=(-60,40,0),crest=-8,tasL=20,tasR=-20),('open','open')),
 (7.8,'worry',0,dict(torso=(0,30,0),head=(5,6,-20),armL=(8,46,0),foreL=(-26,80,0),armR=(-8,46,0),foreR=(26,80,0)),('relaxed','relaxed')),
 (8.8,'laugh',0,dict(torso=(5,26,0),head=(6,-8,-6),armL=(58,30,0),foreL=(52,50,0),armR=(-26,46,0),foreR=(16,58,0)),('open','relaxed')),
 (9.9,'wonder',0,dict(torso=(-4,20,0),head=(4,-18,0),armL=(20,40,0),foreL=(-14,90,0),armR=(-20,30,0)),('open','relaxed'))]
SF=[]
for i,(q,f,cr,p,h) in enumerate(ROW): SF.append(Fool(faces=(f,),hands=((h[0],),(h[1],)),crown=bool(cr),name=f'S{i}'))
import solidfool as SFM
for mm in SFM._MAT.values(): haze(mm)
TOW=[44,40,30,36,26,30,22,24,20,18]; LIFT=.0; OUTW=.215
def rowset(k):
    """k: pose count, 8 a second: every day goes on moving in its own moment"""
    for i,((q,f,cr,p,h),F) in enumerate(zip(ROW,SF)):
        w=math.sin((k+i*2.3)*.85); w2=math.sin((k+i*1.7)*1.7); d=lambda n,a,b=0: tuple(np.array((tuple(p.get(n,0))+(0,))[:3] if isinstance(p.get(n,0),tuple) else (p.get(n,0),0,0))+np.array([a,b,0])); pp={**p,'torso':d('torso',3*w,2*w2),'head':d('head',5*w,0),'foreL':d('foreL',12*w2 if i in(0,6,8) else 2*w),'foreR':d('foreR',-12*w2 if i in(3,6) else 2*w),'crest':d('crest',9*w),'tasL':d('tasL',12*w2),'tasR':d('tasR',12*w2),}
        F.pose(pp); c,t=at(q); r=np.array([t[1],-t[0]]); F.place(c[0]+r[0]*OUTW,c[1]+r[1]*OUTW,-math.degrees(math.atan2(r[0],-r[1]))+TOW[i],z=LIFT+float(HGT(c[1])))
def himself(k):
    c,t=at(-.05); p=walk(k/4.); p.update(armL=(26,40,0),foreL=(20,64,0),handL=(0,-6,60),head=(-6,-6,10)); H0.pose(p); H0.face('wonder'); H0.place(c[0],c[1],math.degrees(math.atan2(t[0],t[1]))*1.0-8)
world((.10,.12,.20),.55); area((-5.5,-5,6.0),.9,1050,(1.5,1.2,.3),(1,.86,.66)); area((9,-5,3.4),3,260,(4,1.5,.4),(.6,.72,1)); area((3.,8,4),2,420,(3,2,.4),(1,.75,.45)); area((13,2,7),2,900,(9,7,.3),(1,.86,.68))
cam=camera((-.62,-2.55,1.16),(1.42,.5,.60),29)
if mode=='still': rowset(3); himself(1); shoot(out)
LAST=[-1]
def setup(i):
    k=i//3
    if k!=LAST[0]: rowset(k); himself(k); LAST[0]=k          # only when he takes a new pose: a new pose costs 10 s of preparation, a new view 2 s
    u=i/95.; e=u*u*(3-2*u)*.6+u*.4; q=.2+7.4*e; c,t=at(q); r=np.array([t[1],-t[0]]); L=c+r*(1.62-.25*np.sin(u*3.1)); c2,_=at(q+2.0+.5*u); aim(cam,(L[0],L[1],1.02+.16*np.sin(u*3.1)+float(HGT(L[1]))),(c2[0]-r[0]*.30,c2[1]-r[1]*.30,.50+float(HGT(c2[1])))); cam.data.lens=27
loop(96,setup,out,100,only)
