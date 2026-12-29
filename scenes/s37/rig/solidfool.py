"""The solid Fool for Blender scripts.   from solidfool import *;  F=Fool(faces=('calm','shock')); F.place(x,y,turn); F.pose(dict(...)); F.face('shock')
Pose keys -> (plane, swing, twist) in degrees or one number for plane. plane: as in his drawing, positive = clockwise on screen. swing: positive = forward, towards the one he faces (head: nods, torso: bows). twist: round the long axis.
s37 added: compass=True hangs the Compass at his belt (joint compass); F.swell({joint or part: thickness, 'nose': 0..1}) puffs single parts; torso twist etc. as before.
s37 round 1: shoulders and elbows are closed: round painted sleeve heads (caps()), forearms are fitted sleeves with a gold cuff, the cap is filled under the crown, the crown sits on the head, both shoes are red. More of these forms: XTRA.
s37 round 2: real folds are carved into chest, thighs, shins and upper arms (folds()), the shoulder is a gathered sleeve that runs down the arm, a pleated skirt of the doublet (basque) covers waist and hip joint; BALL torso is smaller.
29 December: the hollow of the back is a carved trough with a raised rim (trough()): the old one is cut out of the torso mesh when it is loaded; bb('breech') under the skirt closes his seat from behind (shown by r37.py only while we see his back).
Joints: hips torso head armL foreL handL armR foreR handR legL shinL footL legR shinR footR crest earL earR tasL tasR tasA tasB tasC tasD. L is the BLUE arm (screen left) and the BLUE leg (screen right), as in docs/cast/FOOL.md."""
import sys,os; sys.path[:0]=['scenes/s37/rig','kit']; from common3d import *; from quality import cap
from mathutils import Matrix,Vector
PT='assets/plates/s37/rig/parts/'; TX='assets/plates/s37/rig/tex/'; PX=1/3130.
HAND=('open','relaxed','fist','point')
J=dict(hips=(None,(0,0,0)),torso=('hips',(-.0058,0,.026)),collar=('torso',(.0085,.004,.181)),head=('torso',(.0085,.006,.186)),
 armL=('torso',(-.076,-.002,.146)),foreL=('armL',(0,0,-.1242)),handL=('foreL',(0,0,-.0735)),armR=('torso',(.095,-.002,.146)),foreR=('armR',(0,0,-.1024)),handR=('foreR',(0,0,-.0690)),
 legR=('hips',(-.034,0,-.066)),shinR=('legR',(0,0,-.1716)),footR=('shinR',(0,0,-.2435)),legL=('hips',(.029,0,-.066)),shinL=('legL',(0,0,-.1716)),footL=('shinL',(0,0,-.2435)),
 crown=('head',(0,-.010,.0935)),crest=('head',(.012,-.004,.104)),earL=('head',(-.043,.004,.083)),earR=('head',(.041,.006,.083)),tasL=('earL',(-.020,0,.022)),tasR=('earR',(.024,0,.018)),
 tasA=('foreL',(-.016,.004,.004)),tasB=('foreR',(.018,.004,.002)),tasC=('hips',(-.075,-.002,-.143)),tasD=('hips',(.092,-.002,-.120)),compass=('hips',(-.058,-.052,.004)))
SC=dict(handL=1.14,handR=1.14,head=1.16,tasL=.62,tasR=.62,tasA=.50,tasB=.50,tasC=.72,tasD=.72,crown=1.02)
REST=dict(footL=(0,0,14),footR=(0,0,-14),handL=(180,0,90),handR=(180,0,-90))
BALL=dict(torso=.0170,shinL=.0212,shinR=.0212)
def attr(m,n): a=N(m,'ShaderNodeAttribute'); a.attribute_name=n; return a
def ramp(m,x,a,b): return rng(m,x,a,b)
def sr(c): return tuple(((x/255)/12.92 if x/255<=.04045 else (((x/255)+.055)/1.055)**2.4) for x in c)
def vec(m,scale): tc=N(m,'ShaderNodeTexCoord'); mp=N(m,'ShaderNodeMapping'); link(m,tc.outputs['Object'],mp.inputs[0]); mp.inputs['Scale'].default_value=scale; return mp.outputs[0]
def woodnodes(m,f='lime.jpg',sx=8.,tone=(1.,1.,1.),off=0.):
    v=vec(m,(sx,sx,sx*.43)); t=img(m,TX+f,'MIRROR',vec=v); t.projection='BOX'; t.projection_blend=.25; g=noise(m,1.,5,.65,vec=vec(m,(420,420,14))); c=mix(m,.55,t.outputs[0],mix(m,rng(m,g,.3,.72),sr((92,58,32)),sr((196,148,98))),'OVERLAY'); return mix(m,1.,c,tone,'MULTIPLY'),g
def paint_mat(name,tex=None,texb=None,skin=False,crack=1.,gold=False,worn=0.):
    """egg paint on chalk on limewood: attributes Col, W (front picture), B (bare wood), GL (gold leaf), JW (stones)"""
    m,b=mat(name,.46,.40); col=attr(m,'Col').outputs['Color']; gm=N(m,'ShaderNodeGamma'); gm.inputs[1].default_value=2.2; link(m,col,gm.inputs[0]); cc=gm.outputs[0]
    patch=noise(m,1,7,.72,vec=vec(m,(38,38,30))); big=noise(m,7,3,.5)
    if not skin and not gold: cc=mix(m,rng(m,patch,.60-worn,.66-worn,0,.80),cc,sr((214,200,170)))                      # thin places on the sides, as in the scan
    if not gold: cc=mix(m,.75,cc,mix(m,rng(m,noise(m,1,6,.7,vec=vec(m,(150,150,60))),.3,.7),(.62,.60,.56),(1.2,1.2,1.2)),'MULTIPLY')
    if tex:
        t=img(m,tex,'EXTEND',vec=N(m,'ShaderNodeUVMap').outputs[0]); cc=mix(m,attr(m,'W').outputs['Fac'],cc,t.outputs[0])
        if texb: t2=img(m,texb,'EXTEND',vec=N(m,'ShaderNodeUVMap').outputs[0]); cc=mix(m,attr(m,'Wb').outputs['Fac'],cc,t2.outputs[0])
    geo=N(m,'ShaderNodeNewGeometry'); pt=geo.outputs['Pointiness']; cav=rng(m,pt,.40,.49,1.,0.); edge=rng(m,math2(m,'ADD',pt,math2(m,'MULTIPLY',math2(m,'SUBTRACT',patch,.5),.10)),.545,.575)
    # craquelure: a net of fine cracks, stronger in some places
    dv=N(m,'ShaderNodeVectorMath',operation='ADD'); link(m,vec(m,(1,1,.72)),dv.inputs[0]); nn=N(m,'ShaderNodeTexNoise'); nn.inputs['Scale'].default_value=60; link(m,vec(m,(1,1,1)),nn.inputs['Vector']); sv=N(m,'ShaderNodeVectorMath',operation='SCALE'); link(m,nn.outputs['Color'],sv.inputs[0]); sv.inputs['Scale'].default_value=.010; link(m,sv.outputs[0],dv.inputs[1])
    vo=N(m,'ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value=88; link(m,dv.outputs[0],vo.inputs['Vector']); cr=math2(m,'MULTIPLY',rng(m,vo.outputs['Distance'],.004,.030,1.,0.),rng(m,big,.40,.60,.12,1.))
    chipn=noise(m,1,8,.70,vec=vec(m,(52,52,40))); chip=math2(m,'MAXIMUM',rng(m,chipn,.655,.662),math2(m,'MULTIPLY',edge,.9)); deep=math2(m,'MAXIMUM',rng(m,chipn,.685,.692),0.)
    if skin: chip=rng(m,chipn,.690,.697); deep=rng(m,chipn,.72,.727)
    W_,grain=woodnodes(m); bare=attr(m,'B').outputs['Fac']; W_=mix(m,rng(m,noise(m,1,6,.65,vec=vec(m,(30,30,7))),.35,.68),mix(m,1.,W_,(1.55,1.66,1.60),'MULTIPLY'),mix(m,1.,W_,(.76,.72,.66),'MULTIPLY')); W_=mix(m,math2(m,'MULTIPLY',cav,.75),W_,sr((38,22,14)))
    wo=N(m,'ShaderNodeTexVoronoi'); wo.inputs['Scale'].default_value=95; link(m,vec(m,(1,1,1)),wo.inputs['Vector']); worm=math2(m,'MULTIPLY',rng(m,wo.outputs['Distance'],.10,.13,1.,0.),rng(m,noise(m,16,3,.5),.56,.60)); W_=mix(m,worm,W_,sr((20,11,7)))
    pc=mix(m,math2(m,'MULTIPLY',cr,(.42 if skin else .55)*crack),cc,sr((58,36,22))); pc=mix(m,math2(m,'MULTIPLY',cav,.45 if skin else .55),pc,sr((62,34,20))); pc=mix(m,math2(m,'MULTIPLY',rng(m,big,.45,.75),.20),pc,sr((120,88,48)))
    if gold:                                                                                                 # leaf over red bole, rubbed through on the edges
        gl=attr(m,'GL').outputs['Fac']; gv=img(m,TX+'goldworn.jpg','MIRROR',vec=vec(m,(14,14,14))); gv.projection='BOX'; gv.projection_blend=.3; wear=rng(m,math2(m,'ADD',noise(m,1,7,.7,vec=vec(m,(60,60,60))),math2(m,'MULTIPLY',edge,.22)),.56,.66)
        leaf=mix(m,.55,sr((226,170,72)),gv.outputs[0]); leaf=mix(m,math2(m,'MULTIPLY',wear,.85),leaf,sr((124,48,26))); leaf=mix(m,math2(m,'MULTIPLY',cav,.8),leaf,sr((48,24,12))); pc=mix(m,gl,pc,leaf); met=math2(m,'MULTIPLY',gl,rng(m,wear,0,1,.92,.12)); link(m,met,b.inputs['Metallic']); jw=attr(m,'JW').outputs['Fac']; ro=math2(m,'SUBTRACT',rng(m,wear,0,1,.30,.62),math2(m,'MULTIPLY',jw,.16)); link(m,ro,b.inputs['Roughness'])
    pc=mix(m,chip,pc,sr((222,208,178))); pc=mix(m,deep,pc,W_); C=mix(m,bare,pc,W_)
    if gold: C=mix(m,bare,pc,W_)
    link(m,C,b.inputs['Base Color'])
    if not gold: link(m,rng(m,bare,0,1,.44 if not skin else .40,.72),b.inputs['Roughness'])
    h=math2(m,'ADD',math2(m,'MULTIPLY',cr,-.45),math2(m,'MULTIPLY',chip,-.8)); h=math2(m,'ADD',h,math2(m,'MULTIPLY',bare,math2(m,'SUBTRACT',math2(m,'SUBTRACT',math2(m,'MULTIPLY',grain,.9),1.1),math2(m,'MULTIPLY',worm,1.5))))
    if tex and not skin: bw=N(m,'ShaderNodeRGBToBW'); link(m,cc,bw.inputs[0]); h=math2(m,'ADD',h,math2(m,'MULTIPLY',bw.outputs[0],.35))
    bump(m,b,h,.45,.0011); return m
def folds(part,z):
    """cloth carved into the wood: deep pleats with a sharp valley. chest: they run from the shoulders together to the belt; limbs: creases at the joints, pulling to one side"""
    if part not in('torso','legL','legR','shinL','shinR','armL','armR'): return z['V']
    V=z['V'].astype(np.float64); F=z['F']; fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); n=np.stack([sum(np.bincount(F[:,k],fn[:,c],len(V)) for k in range(3)) for c in range(3)],1); n/=np.linalg.norm(n,axis=1)[:,None]+1e-12
    x,y,h=V.T; b=lambda q,a,c:np.clip((q-a)/(c-a),0,1)**2*(3-2*np.clip((q-a)/(c-a),0,1)); R=lambda ph,k=.55:np.abs(np.cos(ph))**k          # ridge with a sharp valley
    if part=='torso':
        zz=np.arange(0,.19,.01); w=np.interp(h,zz,np.array([.050,.060,.067,.073,.0775,.081,.084,.086,.087,.0875,.087,.086,.084,.080,.077,.076,.074,.068,.055])); u=np.clip((x-.004-.05*np.clip(h-.10,0,1))/w,-1,1); th=np.arcsin(u)          # th: round the chest, so that the pleats close up at the belt
        ph=th*4.6+.55*np.sin(h*24+1.)+.9*(h-.05)*8*u*np.abs(u); d=(R(ph)-.62)*.0135*b(h,.150,.095)*(.55+.45*b(h,.01,.05))*(.45+.55*np.abs(u)**.7)
        for sg,x0,z0 in((-1,-.072,.142),(1,.086,.142)):          # and pulls that fan out of the armholes
            dx,dz=(x-x0)*-sg,h-z0; r=np.hypot(dx,dz); a=np.arctan2(dz,dx); d+=(R(a*6.2+.6,.6)-.62)*.0090*b(r,.012,.028)*b(r,.085,.040)*b(a,.5,.1)
        f=b(y,.022,-.004)
    elif part[:3]=='leg': sg=1 if part[3]=='L' else -1; d=(R((h*1.+x*sg*1.1)*75+.8*np.sin(x*90),.5)-.6)*.0040*(b(h,-.075,-.02)+.8*b(h,-.130,-.160)); f=b(y,.016,-.004)
    elif part[:4]=='shin': sg=1 if part[4]=='L' else -1; d=(R((h-x*sg*.7)*88+.9*np.sin(x*80),.5)-.6)*.0030*(b(h,-.085,-.030)+b(h,-.170,-.215)); f=b(y,.014,-.004)
    else: sg=1 if part[3]=='L' else -1; d=(R((h+x*sg*1.2)*105+.7*np.sin(x*120),.5)-.6)*.0046*b(h,-.060,-.095); f=b(y,.012,-.002)
    return (V+n*(d*f)[:,None]).astype(np.float32)
CXT,CZT,AT,BT,NT=.012,.079,.044,.081,2.8          # the trough in his back: middle, half width, half height, roundness (torso coordinates)
def supq(x,z): return (np.abs((x-CXT)/AT)**NT+np.abs((z-CZT)/BT)**NT)**(1/NT)
def cutback(V,F):
    """takes the old ragged hollow out of the torso"""
    k=(supq(V[:,0],V[:,2])<1.10)&(V[:,1]>-.024); return F[~k[F].any(1)]
def troughmat():
    """fresh limewood: long fibres, rings, the flat strokes of the gouge"""
    if 'trough' not in _MAT:
        m,b=mat('trough',.62,.3); w=noise(m,1,4,.6,vec=vec(m,(210,210,5))); g=noise(m,1,3,.55,vec=vec(m,(520,520,11)))
        wv=N(m,'ShaderNodeTexWave',wave_type='RINGS',rings_direction='Y'); wv.inputs['Scale'].default_value=1.; wv.inputs['Distortion'].default_value=2.2; wv.inputs['Detail'].default_value=2.; wv.inputs['Detail Scale'].default_value=.8; link(m,vec(m,(46,20,9)),wv.inputs['Vector']); rings=wv.outputs[1]
        c=mix(m,rng(m,w,.36,.62),sr((146,96,54)),sr((224,184,128))); c=mix(m,math2(m,'MULTIPLY',rng(m,rings,.60,.98),.72),c,sr((112,68,36))); c=mix(m,math2(m,'MULTIPLY',rng(m,g,.60,.72),.42),c,sr((84,50,27)))
        c=mix(m,rng(m,attr(m,'RIM').outputs['Fac'],0,1,0,.45),c,sr((206,158,98))); c=mix(m,rng(m,attr(m,'CUT').outputs['Fac'],0,1,0,.55),c,sr((82,48,26)))
        link(m,c,b.inputs['Base Color']); bump(m,b,math2(m,'ADD',math2(m,'MULTIPLY',w,.6),math2(m,'MULTIPLY',g,.4)),.35,.0009); _MAT['trough']=m
    return _MAT['trough']
def trough(V0):
    """a clean carved rim and a trough with rows of gouge strokes; V0: the torso, on whose back the rim lies"""
    if 'trough' in _MESH: return _MESH['trough']
    bk=V0[(supq(V0[:,0],V0[:,2])>1.10)&(V0[:,1]>.0)&(supq(V0[:,0],V0[:,2])<1.6)]
    n=420; a=np.arange(n)*2*math.pi/n; ca,sa=np.cos(a),np.sin(a); R=1/(np.abs(ca)**NT+np.abs(sa)**NT)**(1/NT); q=np.concatenate([[1.20,1.165,1.15,1.135,1.11,1.08,1.05,1.03,1.02,1.01],np.linspace(1.0,.80,14)[0:],np.linspace(.79,.004,70)])
    X=CXT+AT*q[:,None]*(R*ca)[None]; Z=CZT+BT*q[:,None]*(R*sa)[None]
    def on(x,z):          # the back beside it, the outermost points near by
        o=np.zeros(len(x))
        for i,(p,r) in enumerate(zip(x,z)):
            d=np.hypot(bk[:,0]-p,bk[:,2]-r); k=d<.007
            if not k.any(): k=d<d.min()+.004
            o[i]=np.percentile(bk[k,1],85)
        return o
    e=on(X[0],Z[0]); ker=np.exp(-.5*(np.arange(-24,25)/9.)**2); ker/=ker.sum(); e=np.convolve(np.pad(e,24,'wrap'),ker,'valid')          # height of the back round the rim, even
    P=np.array([(1.20,-.007),(1.165,.0005),(1.15,.0030),(1.135,.0044),(1.11,.0052),(1.08,.0052),(1.05,.0044),(1.03,.0030),(1.02,.0010),(1.01,-.0016),(1.0,-.0050)]); rim=np.interp(-q,-P[:,0],P[:,1])
    fl=.006; s_=np.clip(q,0,1); dep=1-s_**4.          # steep wall, round bottom
    Y=np.where(q[:,None]>=1.,e[None]+rim[:,None],(e[None]-.005)*(1-dep[:,None])+fl*dep[:,None]+.0)
    w=np.clip((.985-q)/.10,0,1)[:,None]; XW=X+.0022*np.sin(Z*61+1.)+.0012*np.sin(Z*140); G_=.0165; col=np.floor(XW/G_); rs=np.random.RandomState(4); off=rs.rand(64)*.06; kk=(col.astype(int)%64); L=.050; zz=(Z+off[kk])/L; u=(XW/G_)%1-.5; v=zz%1          # strokes of a round gouge: narrow troughs side by side, each ends in a little step
    sc=(u*u*4)*.0015+(v**6)*.0005; hh=rs.rand(64,64)*.0008; sc=sc+hh[kk,np.floor(zz).astype(int)%64]; Y=Y+w*sc
    ed=np.clip((np.abs(u)-.46)/.04,0,1)*.35; st=np.clip((v-.97)/.03,0,1)*.12; CUT=np.maximum(ed,st)*w; RIM=np.repeat(((q>=1.0)&(q<1.2)).astype(float)[:,None],n,1)
    m=len(q); V=np.stack([X,Y,Z],-1).reshape(-1,3); ii=np.arange(m*n).reshape(m,n); F=np.stack([ii[:-1].ravel(),ii[1:].ravel(),np.roll(ii[1:],-1,1).ravel(),np.roll(ii[:-1],-1,1).ravel()],1)
    o=mesh('trough',V,F,np.zeros((len(V),2)),[troughmat()])
    for at,d in(('RIM',RIM),('CUT',CUT)): x=o.data.attributes.new(at,'FLOAT','POINT'); x.data.foreach_set('value',d.ravel().astype(np.float32))
    _MESH['trough']=o.data; bpy.data.objects.remove(o); return _MESH['trough']
_MESH={}; _MAT={}; NOSE=(0.,.052,.014,.022,-.041)      # x, z, half width, half height, depth of the face behind the nose (from look at head_calm.npz)
def pm(key,*a,**k):
    if key not in _MAT: _MAT[key]=paint_mat(key,*a,**k)
    return _MAT[key]
def cord():
    """the red silk cord: twice round a point of the belt, two strands down to the ring of the Compass"""
    if 'cord' not in _MAT:
        m,b=mat('cord',.75,.2); w=N(m,'ShaderNodeTexWave'); w.inputs['Scale'].default_value=260; w.inputs['Distortion'].default_value=1.; tc=N(m,'ShaderNodeTexCoord'); mp=N(m,'ShaderNodeMapping'); link(m,tc.outputs['Object'],mp.inputs[0]); mp.inputs['Rotation'].default_value=(.0,.8,0); link(m,mp.outputs[0],w.inputs['Vector']); link(m,mix(m,w.outputs[1],sr((92,14,16)),sr((196,40,34))),b.inputs['Base Color']); bump(m,b,w.outputs[1],.4,.001); _MAT['cord']=m
        V=[];F=[]
        def tube(P,r):
            P=np.array(P,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; o=len(V)
            for p,t in zip(P,T):
                a=np.cross(t,(0.,1.,.1)); a/=np.linalg.norm(a); c=np.cross(t,a)
                for k in range(8): V.append(p+r*(a*math.cos(k*math.pi/4)+c*math.sin(k*math.pi/4)))
            for i in range(len(P)-1):
                for k in range(8): F.append([o+i*8+k,o+i*8+(k+1)%8,o+i*8+8+(k+1)%8,o+i*8+8+k])
        u=np.linspace(0,1,24)
        for sg in(-1,1): tube(np.stack([sg*.0062*np.sin(u*math.pi)**.6,-.004-.003*np.sin(u*math.pi),-.052*u],1),.0021)
        a=np.linspace(0,2*math.pi,26)
        for dz in(0,.0042): tube(np.stack([.0052*np.cos(a),.002-.0075*np.sin(a/2),dz+.0030*np.sin(a)],1),.0023)
        for sg in(-1,1): tube(np.stack([sg*(.004+.012*u),-.006+0*u,-.002-.020*u**1.5],1),.0017)
        o=mesh('cord',np.array(V),np.array(F),None,[m]); _MESH['cord']=o.data; bpy.data.objects.remove(o)
    o=bpy.data.objects.new('cord',_MESH['cord']); bpy.context.scene.collection.objects.link(o); return o
def goldmat():
    if 'compass' not in _MAT:
        m,b=mat('compass',.34,.5); t=img(m,PT+'compass.png','EXTEND',vec=N(m,'ShaderNodeUVMap').outputs[0]); link(m,mix(m,1.,t.outputs[0],(1.75,1.55,1.25),'MULTIPLY'),b.inputs['Base Color']); b.inputs['Metallic'].default_value=.72; bw=N(m,'ShaderNodeRGBToBW'); link(m,t.outputs[0],bw.inputs[0]); bump(m,b,bw.outputs[0],.5,.004); _MAT['compass']=m
    return _MAT['compass']
BLU,OCH,GLD=[tuple(x/255 for x in c) for c in((24,88,130),(203,158,92),(196,150,64))]
def lathe(name,prof,col,mats,sq=.92,fold=0,amp=0.,back=.010,cuts=(),half=None,seed=0,gold=None):
    """a turned and carved form round the z axis. prof: (z,radius) from top to bottom, closed at both ends; sq: depth/width; fold,amp: carved pleats; back: behind this y bare wood; half: (colour) of the right side; gold: z range of leaf"""
    if name in _MESH: return _MESH[name]
    z,r=np.array(prof,float).T; q=np.concatenate([[0],np.cumsum(np.hypot(np.diff(z),np.diff(r)))]); u=np.linspace(0,q[-1],72); z=np.interp(u,q,z); r=np.interp(u,q,r); k=np.ones(5)/5; pad=lambda a:np.convolve(np.pad(a,2,'edge'),k,'valid'); zs,rs=pad(z),pad(r); rs[0]=rs[-1]=.0002; n=240 if fold>10 else 96; a=np.arange(n)*2*math.pi/n; Zz=np.repeat(zs[:,None],n,1); f=np.cos(a[None]*fold+3.*np.sin(zs[:,None]*60+seed)) if fold else np.zeros((72,n)); f=np.where(f>0,f*.5,-np.abs(f)**.6); rr=rs[:,None]*(1+amp*f*np.clip(rs[:,None]/max(rs.max(),1e-6),0,1)); fac=.0007*np.sin(a[None]*7+zs[:,None]*130+seed)+.0005*np.sin(a[None]*13-zs[:,None]*230); rr=np.maximum(rr+fac*(rs[:,None]>.004),.0001)
    V=np.stack([rr*np.cos(a)[None],rr*np.sin(a)[None]*sq,Zz],-1).reshape(-1,3); ii=np.arange(72*n).reshape(72,n); F=np.stack([ii[:-1].ravel(),ii[1:].ravel(),np.roll(ii[1:],-1,1).ravel(),np.roll(ii[:-1],-1,1).ravel()],1)[:,::-1]
    C=np.tile(np.array(col),(len(V),1)); 
    if half is not None: C[V[:,0]>.002]=half
    B=np.clip((V[:,1]-back-.004*np.sin(V[:,2]*170+seed)-.002*np.sin(V[:,0]*390))/.0016+.5,0,1); G=np.zeros(len(V))
    if gold: G=((V[:,2]<gold[1])&(V[:,2]>gold[0])).astype(float); B=B*(1-G); C[G>0]=GLD
    o=mesh(name,V,F,np.zeros((len(V),2)),mats,col=C); me=o.data
    for at,v in(('W',0*B),('B',B),('GL',G),('JW',0*B),('Wb',0*B)): x=me.attributes.new(at,'FLOAT','POINT'); x.data.foreach_set('value',v.astype(np.float32))
    _MESH[name]=me; bpy.data.objects.remove(o); return me
def XTRA(j):
    """the closed forms at the joints: (name, mesh, place)"""
    P=pm('cloth',worn=.07,crack=1.6); G=pm('clothgold',gold=True); ball=lambda r,h:[(h*math.cos(t),r*math.sin(t)) for t in np.linspace(0,math.pi,24)]
    puff=lambda r:[(.031,.0),(.030,r*.42),(.024,r*.74),(.012,r*.96),(-.004,r*1.03),(-.020,r*1.01),(-.036,r*.93),(-.050,r*.86),(-.0555,r*.84),(-.0565,r*.92),(-.0625,r*.93),(-.0650,r*.86),(-.0640,.0)]          # a gathered sleeve that runs down the arm to a band
    if j=='torso': return [('trough',_MESH['trough'],(0,0,0))]
    if j=='armL': return [('cap',lathe('capL',puff(.0322),BLU,[P],.96,7,.20,.012,seed=1),(.003,0,.000))]
    if j=='armR': return [('cap',lathe('capR',puff(.0340),OCH,[P],.94,7,.20,.012,seed=2),(-.003,0,.001))]
    if j=='hips': return [('basque',lathe('basque',[(.052,.0),(.0515,.050),(.047,.0535),(.042,.053),(.034,.0605),(.022,.0725),(.008,.083),(-.004,.0895),(-.0085,.0905),(-.0110,.088),(-.0100,.080),(.004,.060),(.012,.0)],OCH,[G],.46,15,.13,.012,half=BLU,seed=6,gold=(-.02,-.0045)),(-.008,.002,.0)),
        ('breech',lathe('breech',[(.012,.0),(.010,.060),(-.010,.072),(-.030,.0775),(-.055,.079),(-.080,.0755),(-.0985,.0695),(-.1000,.0680),(-.1010,.0715),(-.1085,.0720),(-.1110,.0690),(-.1100,.060),(-.1060,.0)],OCH,[G],.50,11,.10,.004,half=BLU,seed=9,gold=(-.115,-.0995)),(.003,.002,.0))]          # short breeches carved in one piece: his seat is whole
    fore=lambda r:[(.0245,.0),(.0235,.010),(.016,.0200),(.004,r),(-.012,r*.985),(-.030,r*.84),(-.045,r*.74),(-.0455,r*.70),(-.0465,r*.90),(-.0535,r*.93),(-.0560,r*.88),(-.0565,r*.60),(-.0545,.0)]
    if j=='foreL': return [('sleeve',lathe('slL',fore(.0250),(.14,.40,.56),[G],.94,6,.035,.013,seed=3,gold=(-.06,-.0457)),(0,0,0))]
    if j=='foreR': return [('sleeve',lathe('slR',fore(.0285),OCH,[G],.92,6,.035,.013,seed=4,gold=(-.06,-.0457)),(0,0,0))]
    if j=='crown': return [('cap',lathe('hood',[(.034*math.sin(t),.0485*math.cos(t)) for t in np.linspace(math.pi/2,0,20)]+[(-.003,.0485),(-.005,.047),(-.005,.0)],BLU,[P],1.0,0,0,.020,half=OCH,seed=5),(0,0,0))]
    return []
class Fool:
    def __init__(s,faces=('calm',),hands=(('relaxed',),('relaxed',)),crown=True,crest=True,name='F',compass=True):
        sc=bpy.context.scene; s.n=name; s.root=bpy.data.objects.new(name+'root',None); sc.collection.objects.link(s.root); s.E={}; s.M={}; s.sw=1.
        def load(part,mats):
            if part in _MESH: o=bpy.data.objects.new(name+part,_MESH[part]); sc.collection.objects.link(o); return o
            z=dict(np.load(PT+part+'.npz'))
            if part in('footL','footR'): w_=np.clip((z['V'][:,2]-.001)/.002,0,1)[:,None]; z['C']=(np.array((205,58,34))/255*(1-w_)+np.array((226,208,172))/255*w_).astype(np.float32)          # both shoes are red all round, with a pale lining
            V_=folds(part,z)
            if part=='torso': trough(V_); z['F']=cutback(V_,z['F'])
            o=mesh(name+part,V_,z['F'],z['U'],mats,col=z['C']); _MESH[part]=o.data
            for a in('W','B','GL','JW','Wb'):
                at=o.data.attributes.new(a,'FLOAT','POINT'); at.data.foreach_set('value',z[a] if a in z else np.zeros(len(z['V']),np.float32))
            return o
        for j,(p,at) in J.items():
            if j=='crown' and not crown or j=='crest' and not crest or j=='compass' and not compass: continue
            e=bpy.data.objects.new(name+j+'_j',None); sc.collection.objects.link(e); e.parent=s.root if p is None else s.E[p]; s.E[j]=e
        def add(j,key,o): o.parent=s.E[j]; o.scale=(SC.get(j,1),)*3 if j!='head' else (1,1,1); s.M.setdefault(j,{})[key]=o
        for j in s.E:
            if j=='head':
                for f in faces: add(j,f,load('head_'+f,[pm('m_'+f,PT+f'head_{f}.png',skin=True)]))
            elif j in('handL','handR'):
                for h in hands[j=='handR']: add(j,h,load(f'{j}_{h}',[pm(j+h,PT+f'hand_{h}_p.png',PT+f'hand_{h}_b.png',skin=True,crack=2.2)]))
            elif j=='compass': add(j,'',load(j,[goldmat()])); s.M[j][''].location=(0,0,-.058); c_=cord(); c_.parent=s.E[j]; s.cord=c_
            elif j in('crown',): add(j,'',load(j,[pm(j,gold=True)]))
            elif j in('collar','footL','footR'): add(j,'',load(j,[pm(j)]))
            elif j not in('foreL','foreR'): add(j,'',load(j,[pm(j,PT+j+'.png')]))
            for k,me,at in XTRA(j): o=bpy.data.objects.new(name+j+k,me); sc.collection.objects.link(o); add(j,k,o); o.location=at; o['at']=at
        
        if 'ball' not in _MAT: wm,wb=mat('ball',.6,.3); W_,g=woodnodes(wm,'lime.jpg',1.0,tone=(.80,.72,.62)); link(wm,W_,wb.inputs['Base Color']); bump(wm,wb,g,.3,.02); _MAT['ball']=wm; z=np.load(PT+'ball.npz'); o=mesh('ball',z['V'],z['F'],None,[wm]); _MESH['ball']=o.data; bpy.data.objects.remove(o)
        for j,r in BALL.items(): o=bpy.data.objects.new(name+'ball'+j,_MESH['ball']); sc.collection.objects.link(o); o.parent=s.E[j]; o.scale=(r,)*3; o.location=(0,.008 if j=='torso' else 0,0); o.rotation_euler=(.3,.4,0)
        s.face(faces[0]); s.hand(hands[0][0],hands[1][0]); s.pose({}); s.place(0,0,0)
    def swell(s,T,base=1.):
        """T: {part: thickness or (thickness, width)}, 1 = carved, .03 = paper. 'nose': 0 flat .. 1 his nose. Parts not named take base"""
        for j,d in s.M.items():
            k=SC.get(j,1) if j!='head' else 1.; th=T.get(j,base); wd=1.
            if isinstance(th,tuple): th,wd=th
            th=max(.02,th)
            for o in d.values(): o.scale=(k*wd,k*th,k*(1+(wd-1)*.35))
            for o in d.values():
                if 'at' in o: o.location=(o['at'][0]*wd,o['at'][1],o['at'][2])
            if j=='crown':
                for o in d.values(): o.location=(0,-.004*max(0,1-th),o.location[2])
            if j=='head':
                for o in d.values():
                    if o.data.shape_keys is None:
                        o.shape_key_add(name='Basis'); V=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); q=V.copy(); r=np.hypot((V[:,0]-NOSE[0])/NOSE[2],(V[:,2]-NOSE[1])/NOSE[3]); w=np.clip(1.25-r,0,.25)*4; w=w*w*(3-2*w); q[:,1]+=w*np.maximum(0,NOSE[4]-V[:,1])*.92; sk=o.shape_key_add(name='nonose'); sk.slider_min=-2.; sk.data.foreach_set('co',q.ravel())
                    o.data.shape_keys.key_blocks['nonose'].value=1-T.get('nose',1.)
        for j in BALL:
            th=T.get(j,base); th=th[0] if isinstance(th,tuple) else th; bpy.data.objects[s.n+'ball'+j].scale=(BALL[j],BALL[j]*max(.02,min(th,1.)),BALL[j])
    def _show(s,j,k):
        for q,o in s.M[j].items(): o.hide_render=q!=k
    def face(s,f): s._show('head',f)
    def hand(s,l=None,r=None):
        if l: s._show('handL',l)
        if r: s._show('handR',r)
    def pose(s,P,flat=None):
        """flat: {joint: thickness 0..1} or one number: how far he has swollen out of the page"""
        for j,e in s.E.items():
            v=P.get(j,0); v=tuple(v) if isinstance(v,(tuple,list)) else (v,0,0); v=v+(0,)*(3-len(v)); r=REST.get(j,(0,0,0)); a,b,c=[math.radians(x+y) for x,y in zip(v,r)]
            if j in('hips','torso','head'): b=-b
            R=Matrix.Rotation(a,4,'Y')@Matrix.Rotation(-b,4,'X')@Matrix.Rotation(c,4,'Z'); off=Vector(J[j][1]); d=P.get('d_'+j)
            if d: off=off+Vector(d)
            e.matrix_parent_inverse=Matrix(); e.matrix_local=Matrix.Translation(off)@R@Matrix.Scale(SC['head'] if j=='head' else 1.,4)
        bpy.context.view_layer.update()
        if not P.get('toe'):
            for j in('footL','footR'):
                M=s.root.matrix_world.inverted()@s.E[j].matrix_world; f=M.to_3x3()@Vector((0,-1,0)); yaw=math.atan2(f.x,-f.y); loc=M.to_translation(); G=Matrix.Translation(loc)@Matrix.Rotation(yaw,4,'Z')@(Matrix.Rotation(-math.radians(P.get('heel_'+j,0)),4,'X')); s.E[j].matrix_local=(s.root.matrix_world.inverted()@s.E[J[j][0]].matrix_world).inverted()@G
            bpy.context.view_layer.update()
    def soles(s):
        """lowest point of the two shoes, in root space"""
        inv=s.root.matrix_world.inverted(); lo=9
        for j in('footL','footR'):
            M=inv@s.E[j].matrix_world
            for q in((0,-.078,-.030),(0,-.03,-.0315),(0,.022,-.0315)): lo=min(lo,(M@Vector(q)).z)
        return lo
    def place(s,x,y,turn=0,z=None,scale=1.,thick=1.,lean=0):
        """stands on z=0 with the lower shoe; turn: 0 = faces us, positive = he turns to screen left. thick: 1 = carved, .02 = flat as paper"""
        s.root.matrix_world=Matrix(); bpy.context.view_layer.update(); lo=s.soles(); s.root.matrix_world=Matrix.Translation((x,y,0 if z is None else z))@Matrix.Rotation(math.radians(-turn),4,'Z')@Matrix.Rotation(math.radians(lean),4,'Y')@Matrix.Diagonal((scale,scale*thick,scale,1))@Matrix.Translation((0,0,-lo)); bpy.context.view_layer.update()
def walk(p):
    """p: steps (1 = one step). Six or eight poses a second. Heel, stand, push, swing, like a jointed doll"""
    s=math.sin(math.pi*p); c=math.cos(math.pi*p); k=lambda q:max(0.,math.sin(math.pi*q))
    A=24*s; up=max(0,c); un=max(0,-c)
    return dict(hips=(1.5*s,0,-5*s),torso=(-1.5*s,4,9*s),head=(2*c,-3,-4*s),legL=(0,A+10*up,0),legR=(0,-A+10*un,0),shinL=(0,-(8+34*up),0),shinR=(0,-(8+34*un),0),footL=(0,-A*.25+(14 if up>.5 else 0),0),footR=(0,A*.25+(14 if un>.5 else 0),0),armL=(9,-26*s,0),armR=(-9,26*s,0),foreL=(0,24-10*s,0),foreR=(0,24+10*s,0),crest=(9*c),earL=8*c,earR=-8*c,tasL=(14*c,0,0),tasR=(-14*c,0,0),tasA=(10*s,14*c,0),tasB=(-10*s,14*c,0),tasC=(8*s,-12*s,0),tasD=(8*s,12*s,0))

def loop(n,setup,out,chunk=100,only=None):
    """frames 0..n-1, setup(i) before each; finished files are kept, after chunk seconds the queue may serve others (exit 3)"""
    os.makedirs(out,exist_ok=True); t0=time.time(); s=bpy.context.scene; done=0
    for i in(only if only is not None else range(n)):
        p=os.path.abspath(f'{out}/{i:05d}.png')
        if os.path.exists(p): continue
        if time.time()-t0>chunk and done: print('CHUNK DONE'); sys.stdout.flush(); os._exit(3)
        t=time.time(); setup(i); t1=time.time(); s.render.filepath=p[:-4]+'.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(p[:-4]+'.tmp.png',p); done+=1; print('FRAME',i,'setup',round(t1-t,2),'render',round(time.time()-t1,2)); sys.stdout.flush()
    print('ALL DONE'); sys.stdout.flush(); os._exit(0)
def lerp(a,b,t):
    """between two poses"""
    v=lambda P,k:(tuple(P[k])+(0,)*3)[:3] if isinstance(P.get(k,0),(tuple,list)) else (P.get(k,0),0,0); return {k:tuple(x+(y-x)*t for x,y in zip(v(a,k),v(b,k))) for k in set(a)|set(b)}
