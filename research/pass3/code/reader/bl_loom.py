"""python tools/blend.py "reader loom" out/check/reader/bl_loom.py still NAME T [w spp] | seq OUT a b [w spp]. Only the being, the threads and the woven land; the painted ground is laid under it in the film engine (comp_loom.py)."""
import sys,os; sys.argv=sys.argv[:sys.argv.index('--')+1]+['d2']+sys.argv[sys.argv.index('--')+1:]
src=open('out/check/reader/bl_reader.py',encoding='utf-8').read(); i=src.index('if still:\n    place('); exec(compile(src[:i],'bl_reader','exec'))
from rrig import *
PC=(480,850); PR=(330,172); Y0=34.; RD=6.0
def ease_(u): return ease(u)
def gp(r,a):      # a place in the round on the ground
    sx,sy=PC[0]+PR[0]*r*np.cos(a),PC[1]+PR[1]*r*np.sin(a); y=Y0-4.5*(sy-PC[1])/PR[1]; return np.stack([(sx-960)/F*y,y,-(sy-540)/F*y],-1)
def disc_pose(t):
    k=ease((t+.6)/4.4); c=world(1350-30*k,415+15*k,36-2.*k); f=np.array([-.34+.16*k,-.62-.18*k,.70-.25*k]); f/=np.linalg.norm(f); u=np.array([0,0,1.])-f*f[2]; u/=np.linalg.norm(u); r=np.cross(u,f); return c,np.stack([r,u,f],1),math.radians(-16+9*t),.50+.50*ease((t+.9)/4.6)
def on_disc(t,r,a,off=0.):
    c,B,sp,_=disc_pose(t); return c+RD*r[:,None]*(np.cos(a-sp)[:,None]*B[:,0]-np.sin(a-sp)[:,None]*B[:,1])+off*B[:,2]
# ---- the woven round
n=200; me_=bpy.data.meshes.new('round'); V=[(0,0,0)]+[(math.cos(2*math.pi*i/n),math.sin(2*math.pi*i/n),0) for i in range(n)]; me_.from_pydata(V,[],[(0,1+i,1+(i+1)%n) for i in range(n)]); l_=me_.uv_layers.new(); ix=np.empty(len(me_.loops),int); me_.loops.foreach_get('vertex_index',ix); l_.data.foreach_set('uv',(np.array(V)[ix,:2]*.5+.5).astype('f4').ravel())
m=bpy.data.materials.new('woven'); m.use_nodes=True; N_,L_=m.node_tree.nodes,m.node_tree.links; b=N_['Principled BSDF']; b.inputs['Roughness'].default_value=.9; b.inputs['Specular IOR Level'].default_value=.08
def TX(f,cs,it='Linear'): q=N_.new('ShaderNodeTexImage'); q.image=img(W+f,cs); q.interpolation=it; return q.outputs[0]
def MM(op,a_,b_=None):
    q=N_.new('ShaderNodeMath'); q.operation=op
    for i_,x in enumerate((a_,b_)):
        if x is None: continue
        if isinstance(x,(int,float)): q.inputs[i_].default_value=x
        else: L_.new(x,q.inputs[i_])
    return q.outputs[0]
col=TX('loom_disc.png','sRGB'); sp=N_.new('ShaderNodeSeparateColor'); L_.new(TX('loom_arr.png','Non-Color'),sp.inputs[0]); at=N_.new('ShaderNodeAttribute'); at.attribute_type='OBJECT'; at.attribute_name='w'
done=MM('LESS_THAN',sp.outputs[0],at.outputs['Fac']); fresh=MM('MULTIPLY',MM('GREATER_THAN',sp.outputs[0],MM('SUBTRACT',at.outputs['Fac'],.018)),done); mx=N_.new('ShaderNodeMix'); mx.data_type='RGBA'; L_.new(done,mx.inputs[0]); mx.inputs[6].default_value=(.80,.58,.24,1); L_.new(col,mx.inputs[7]); L_.new(mx.outputs[2],b.inputs['Base Color']); L_.new(mx.outputs[2],b.inputs['Emission Color']); L_.new(MM('ADD',MM('MULTIPLY',fresh,.9),.16),b.inputs['Emission Strength'])
L_.new(MM('MULTIPLY',MM('MAXIMUM',done,sp.outputs[1]),sp.outputs[2]),b.inputs['Alpha']); me_.materials.append(m); RO=bpy.data.objects.new('round',me_); s.collection.objects.link(RO); RO['w']=.6
# ---- the threads, each in the colour of its own spot of ground
bgi=img(W+'loom_bg.jpg','Non-Color'); bw,bh=bgi.size; px=np.empty(bw*bh*4,'f4'); bgi.pixels.foreach_get(px); px=px.reshape(bh,bw,4)[::-1,:,:3]; lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
rng=np.random.default_rng(2); NT=2100; r=np.sqrt(rng.random(NT)); r[:420]=.985; a=rng.random(NT)*2*np.pi; a[:420]=np.arange(420)/420*2*np.pi; r[420:]=np.clip((np.floor(r[420:]*5)+.5)/5,.05,.95); P0=gp(r,a); sx,sy=PC[0]+PR[0]*r*np.cos(a),PC[1]+PR[1]*r*np.sin(a); cc=lin(px[np.clip((sy*2).astype(int),0,bh-1),np.clip((sx*2).astype(int),0,bw-1)]); rnd_=rng.random(NT); thr=.0105*(1+1.1*rng.random(NT)**2)
TWI=math.radians(168); th_=bpy.data.meshes.new('warp'); b0=np.arange(NT)[:,None]*6; FF=np.concatenate([b0+[0,1,4,3],b0+[1,2,5,4],b0+[2,0,3,5]]); th_.from_pydata(np.zeros((NT*6,3)).tolist(),[],FF.tolist()); ca=th_.color_attributes.new('c','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',np.c_[np.repeat(cc,6,0),np.repeat(rnd_,6)].astype('f4').ravel()); al=th_.attributes.new('v','FLOAT','POINT'); al.data.foreach_set('value',np.tile([0,0,0,1,1,1],NT).astype('f4')); TH=bpy.data.objects.new('warp',th_); s.collection.objects.link(TH); TH['t']=0.
m=bpy.data.materials.new('silk'); m.use_nodes=True; N_,L_=m.node_tree.nodes,m.node_tree.links; b=N_['Principled BSDF']; b.inputs['Roughness'].default_value=.45; ac=N_.new('ShaderNodeAttribute'); ac.attribute_name='c'; av=N_.new('ShaderNodeAttribute'); av.attribute_name='v'; tt=N_.new('ShaderNodeAttribute'); tt.attribute_type='OBJECT'; tt.attribute_name='t'
run=MM('FRACT',MM('ADD',MM('SUBTRACT',MM('MULTIPLY',av.outputs['Fac'],1.6),MM('MULTIPLY',tt.outputs['Fac'],1.5)),MM('MULTIPLY',ac.outputs['Alpha'],7.3))); pulse=MM('MULTIPLY',MM('LESS_THAN',run,.10),MM('MULTIPLY',run,10.)); hs=N_.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=1.12; L_.new(MM('ADD',1.12,MM('MULTIPLY',pulse,1.1)),hs.inputs['Value']); L_.new(ac.outputs['Color'],hs.inputs['Color']); L_.new(hs.outputs[0],b.inputs['Base Color']); L_.new(hs.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.10; th_.materials.append(m)
AX=[]
def loom(t):
    c,B,sp_,w=disc_pose(t); M=np.eye(4); C=np.array([[math.cos(sp_),-math.sin(sp_),0],[math.sin(sp_),math.cos(sp_),0],[0,0,1]]); M[:3,:3]=B@C*RD; M[:3,3]=c; RO.matrix_world=mathutils.Matrix(M.tolist()); RO['w']=w; RO.update_tag()
    r1=np.minimum(r*w*1.03,.99); a1=a+TWI; P1=on_disc(t,r1,-a1,-.05); d=P1-P0; d/=np.linalg.norm(d,axis=1,keepdims=True); e1=np.cross(d,[0,1,.2]); e1/=np.linalg.norm(e1,axis=1,keepdims=True); e2=np.cross(d,e1); O_=[(e1*math.cos(k)+e2*math.sin(k))*thr[:,None] for k in(0,2.094,4.189)]
    th_.vertices.foreach_set('co',np.stack([P0+O_[0],P0+O_[1],P0+O_[2],P1+O_[0],P1+O_[1],P1+O_[2]],1).astype('f4').ravel()); th_.update(); TH['t']=float(t); TH.update_tag()
    # the narrowest place of the bundle, and eight leaves of the Reader round it, turning by quarters like the tablets of a tablet weaver
    q=np.linspace(.15,.85,36); PP=P0[:420][None]+(P1[:420]-P0[:420])[None]*q[:,None,None]; ce=PP.mean(1); rad=np.linalg.norm(PP-ce[:,None],axis=2).max(1); i=int(rad.argmin()); wc=ce[i]; ax=(ce[min(35,i+3)]-ce[max(0,i-3)]); ax/=np.linalg.norm(ax); R0=rad[i]; u=np.cross(ax,[0,1,0]); u/=np.linalg.norm(u); v=np.cross(ax,u); out=[]
    for k in range(8):
        turn=math.floor(t*1.0+k*.125)+ease(((t*1.0+k*.125)%1.)/.55); an=2*math.pi*(k+.5)/8+.10*t; ra=u*math.cos(an)+v*math.sin(an); ta=np.cross(ax,ra); ph=math.pi/2*turn; wv=ra*math.cos(ph)+ta*math.sin(ph)
        out.append(dict(c=wc+ra*(R0+.62)+ax*.12*math.sin(1.3*t+k),B=np.stack([wv,ax,np.cross(wv,ax)],1),k=k%3,a=k%3,b=0,m=0.,h=2.5,th=.03))
    return out
for o_ in [o for o in s.objects if o.type=='LIGHT']: o_.data.energy*=.62
class DD: H=2.5; leaves=staticmethod(loom)
D=DD
if still: place(float(A[3])); s.render.filepath=os.path.abspath(W+A[2]+'.png'); bpy.ops.render.render(write_still=True); print('DONE'); sys.stdout.flush()
else: bpy.app.handlers.frame_change_pre.append(lambda sc,*a:place(sc.frame_current/24.)); frames(s,A[2],int(A[3]),int(A[4]),chunk_s=100)
