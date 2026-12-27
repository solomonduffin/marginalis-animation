"""s16 version 3: the wooden Fool.  python tools/blend.py "s16 fool" scenes/s16/render_fool.py stand|open [frame numbers]
stand -> out/frames3d/s16/v4s/NNNNN.png  three poses before the great eye; the picture is the piece BOX of the screen (middle x, y, width, height; scene.py: BOX), as many points as a whole draft picture, so that he is as sharp as the plaster
open  -> out/frames3d/s16/v4o/NNNNN.png  0..NOPEN: seen from all sides at once: his parts open round him in a circle, turn, and close. 560 px = his height, circle in the middle.
The rig is the one of s37 (copied into scenes/s16/rig), with the Compass at his belt."""
import sys,os; sys.path[:0]=['scenes/s16/rig','scenes/s16']; from solidfool import *; import tl
A=sys.argv[sys.argv.index('--')+1:]; W,H,SPP=cap(1920,1080,160); OUT='out/frames3d/s16/'
NOPEN=45
s=start(W,H,SPP); s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'; world((.10,.12,.17),.10)
def lens(px,d): return px*d*36/1920
if A[0]=='mirror':      # -> v5p/0,1: the whole small man as the eye sees him: he looks about, then he looks up. The light comes from the front left; 900 px = his height
    F=Fool(faces=('look','wonder'),hands=(('relaxed',),('relaxed',))); B=dict(hips=(0,0,-4),legL=(-7,2,0),legR=(6,-2,0),shinR=(0,-4,0),tasC=5,tasD=-4)
    L=[(dict(B,torso=(2,0,-10),head=(10,0,34),armL=(8,4,0),foreL=(6,20,0),armR=(-6,4,0),foreR=(-6,20,0),crest=4),'look'),(dict(B,torso=(-3,-2,2),head=(-9,-6,2),armL=(14,4,0),foreL=(8,24,0),armR=(-12,4,0),foreR=(-10,24,0),crest=-6),'wonder')]
    area((-1.7,-2.4,1.9),.7,150,(0,0,.6),(1,.985,.95)); area((2.2,-1.6,.9),1.6,14,(0,0,.6),(.70,.80,1)); area((.5,1.6,1.7),.6,40,(0,0,.8),(1,.95,.86))
    s.render.resolution_x,s.render.resolution_y=round(900*W/1920/2)*2,round(1100*W/1920/2)*2; d=7.; co=camera((0,-d,.53),(0,0,.53),900*d*36/900); co.data.sensor_fit='HORIZONTAL'; os.makedirs(OUT+'v5p',exist_ok=True)
    for i,(P,f) in enumerate(L): F.face(f); F.hand('relaxed','relaxed'); F.pose(P); F.place(0,0,0); s.render.filepath=os.path.abspath(f'{OUT}v5p/{i:05d}.png'); bpy.ops.render.render(write_still=True)
    os._exit(0)
ALLF=A[0]=='open' and len(A)==1      # open alone makes the three standing poses first, if they are not there
if A[0]=='stand' or ALLF and not all(os.path.exists(f'{OUT}v4s/{i:05d}.png') for i in(0,1,2,12)):
    F=Fool(faces=('wonder','shock'),hands=(('open','relaxed'),('relaxed','open')))
    SX,SY,HH=-150.,690.,930.
    B=dict(hips=(0,0,-6),legL=(-9,2,0),legR=(8,-2,0),shinR=(0,-4,0),tasC=5,tasD=-4)
    P0=dict(B,torso=(-3,-3,-8),head=(-6,-12,-14),armL=(10,4,0),foreL=(8,20,0),armR=(-8,4,0),foreR=(-10,24,0),crest=-4)
    P2=dict(B,torso=(-7,-6,-6),head=(-8,-10,-12),armL=(58,8,0),foreL=(20,14,0),handL=(0,-10,30),armR=(-26,16,0),foreR=(-46,40,0),handR=(0,-10,-30),crest=-14,earL=-12,earR=12,tasL=(-16,0,0),tasR=(14,0,0),tasA=-12,tasB=14)
    L=[(P0,'wonder',('relaxed','relaxed')),(lerp(P0,P2,.5),'shock',('open','open')),(P2,'shock',('open','open'))]
    area((1.9,-1.35,1.75),.30,120,(-.16,0,.62),(1,.985,.95))      # the light of the great eye, from the right, in front of him
    area((-2.2,-1.6,1.2),1.6,5,(-.16,0,.6),(.70,.80,1)); area((-.9,1.6,1.7),.5,26,(-.16,0,.8),(1,.95,.86))
    d=7.; BOX=(-165.,132.,760.,865.); co=camera((0,-d,SY/HH),(0,0,SY/HH),HH*d*36/BOX[2]); co.data.sensor_fit='HORIZONTAL'; co.data.shift_x=BOX[0]/BOX[2]; co.data.shift_y=-BOX[1]/BOX[2]
    n_=W*H; s.render.resolution_x=int(math.sqrt(n_*BOX[2]/BOX[3])/2)*2; s.render.resolution_y=round(s.render.resolution_x*BOX[3]/BOX[2])
    def setup(i):      # 12: pose 2, the Compass alone (the rest only hides it)
        P,f,h=L[i%10]; F.face(f); F.hand(*h); F.pose(P); F.place(SX/HH,0,-20)
        for o in bpy.data.objects:
            if o.type=='MESH': o.is_holdout=i>=10 and o not in F.M['compass'].values()
    import solidfool as sf; ex=os._exit; os.makedirs(OUT+'v4s',exist_ok=True)
    for i in(2,12,0,1): t=time.time(); setup(i); s.render.filepath=os.path.abspath(f'{OUT}v4s/{i:05d}.png'); bpy.ops.render.render(write_still=True); print('FRAME stand',i,round(time.time()-t,2),flush=True)
    if not ALLF: os._exit(0)
    sf._MESH.clear(); sf._MAT.clear(); s=start(W,H,SPP); s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'; world((.10,.12,.17),.10)
# ---------------------------------------------------------------- opened
F=Fool(faces=('shock','look','calm'),hands=(('open',),('open',)))
B=dict(armL=(16,0,0),foreL=(4,6,0),armR=(-16,0,0),foreR=(-4,6,0),legL=(-4,0,0),legR=(4,0,0)); F.pose(B); F.place(0,0,0); F.face('shock'); bpy.context.view_layer.update()
G={}      # part -> (objects, middle)
extra=dict(foreL=('tasA',),foreR=('tasB',),hips=('tasC','tasD'),head=('crown','crest','earL','earR','tasL','tasR'),torso=('collar',))
def objs(j): o=[q for q in F.M[j].values() if not q.hide_render]; b=bpy.data.objects.get('Fball'+j); return o+([b] if b else [])
ALL=[]
for j in('head','torso','hips','compass','armL','foreL','handL','legR','shinR','footR','armR','foreR','handR','legL','shinL','footL'):
    o=objs(j); 
    for e in extra.get(j,()): o+=objs(e)
    bb=np.array([(q.matrix_world@Vector(c)) for q in F.M[j].values() if not q.hide_render for c in q.bound_box]); G[j]=(o,(bb.min(0)+bb.max(0))/2,[q.matrix_world.copy() for q in o])
MID=np.array([0,0,.50])
R1=.735
ring=['compass','armR','foreR','handR','footL','shinL','legL',None,'legR','shinR','footR','handL','foreL','armL']; ring=[x for x in ring]
N=len(ring); TG={}
for i,j in enumerate(ring):
    if j: a=2*math.pi*i/N; TG[j]=(a,np.array([math.sin(a)*R1,0,.50+math.cos(a)*R1]))
TG['head']=(None,np.array([0,0,.50+.300])); TG['torso']=(None,np.array([0,0,.50-.015])); TG['hips']=(None,np.array([0,0,.50-.335]))
for o,_,_ in G.values():
    for q in o: M=q.matrix_world.copy(); q.parent=None; q.matrix_world=M
def setup(i):
    t=i/24.; 
    for n,(j,(o,c0,M0)) in enumerate(G.items()):
        a,p=TG[j]; k=(ring.index(j)/N if a is not None else .0); u=tl.ramp(t,.0+.24*k,.60+.24*k,0,1,lambda x:tl.cl(1-(1-tl.cl(x))**3)); v=1-tl.ramp(t,1.12+.10*k,1.66+.08*k,0,1,lambda x:tl.cl(x)**2.4); e=min(u,v)
        c=c0*(1-e)+p*e; 
        if a is not None:
            r=c-MID; r0=c0-MID; c=c+np.array([0,-.10*math.sin(math.pi*e),0])
            up=a if j in('compass','armR','foreR','armL','foreL') else a          # the limb lies along its ray, its top towards the middle
            R=Matrix.Rotation(((up+math.pi+math.pi)%(2*math.pi)-math.pi)*e,4,'Y') if True else Matrix()
            R=R@Matrix.Rotation(math.pi,4,'Y') if False else R
            sp=Matrix.Rotation(2*math.pi*tl.ramp(t,.15,1.70,0,1,tl.sm),4,'Z')
        else: R=Matrix(); sp=Matrix.Rotation((2*math.pi*tl.ramp(t,.15,1.70,0,1,tl.sm)) if j!='head' else 0,4,'Z')
        X=Matrix.Translation(Vector(c))@R@sp@Matrix.Scale(1+(.28 if j in('torso','hips') else .42 if j=='head' else .55)*e,4)@Matrix.Translation(-Vector(c0))
        for q,m in zip(o,M0): q.matrix_world=X@m
area((-2.4,-3.2,2.6),.9,260,(0,0,.5),(1,.97,.90)); area((2.8,-2.4,.6),2.0,26,(0,0,.5),(.70,.80,1)); area((0,2.6,1.6),1.4,60,(0,0,.6),(1,.95,.86))
d=8.; camera((0,-d,.5),(0,0,.5),lens(560,d))
loop(NOPEN,setup,OUT+'v4o',only=[int(x) for x in A[1].split(',')] if len(A)>1 else None)
