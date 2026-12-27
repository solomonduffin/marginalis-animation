"""python tools/blend.py "reader loom" out/check/reader/bl_loom.py still NAME T [w spp] | seq OUT a b [w spp]. Only the being, the threads and the woven land; the painted ground is laid under it in the film engine (comp_loom.py)."""
import sys,os; sys.argv=sys.argv[:sys.argv.index('--')+1]+['d2']+sys.argv[sys.argv.index('--')+1:]
src=open('out/check/reader/bl_reader.py',encoding='utf-8').read(); i=src.index('if still:\n    place('); exec(compile(src[:i],'bl_reader','exec'))
from rrig import *
YD=30.; RD=3.95; HL=3.0; NL=16; GX,GY,GRX,GRY=800,935,545,80
px1=lambda sx,sy,y:world(sx,sy,y)
def disc_pose(t):
    c=px1(1105,452-10*ease(t/4),YD); f=np.array([-.16,-.97,-.02+.10*ease(t/5)]); f/=np.linalg.norm(f); u=np.array([0,0,1.])-f*f[2]; u/=np.linalg.norm(u); r=np.cross(u,f); return c,np.stack([r,u,f],1),math.radians(-10+13*t),.30+.76*ease((t+.45)/4.2)
def leaf_pose(t,k):
    c,B,_,_=disc_pose(t); an=2*math.pi*(k+.5)/NL-math.radians(6*t); ra=B[:,0]*math.cos(an)+B[:,1]*math.sin(an); ta=np.cross(B[:,2],ra); q=t*.62-((k*5)%NL)/NL*.0-(k/NL)*1.0+1.; turn=math.floor(q)+ease((q%1.)/.42); ph=math.pi*turn+.16*math.sin(1.1*t+k*1.7); wv=ta*math.cos(ph)+B[:,2]*math.sin(ph); lift=.10*math.sin(1.6*t+k*2.4)
    p=c+ra*(RD+HL*.5+.16+lift); return p,-ra,wv,p-ra*HL*.215      # middle, long axis (knot toward the round), across, the opening
# ---- the woven round
n=200; me_=bpy.data.meshes.new('round'); V=[(0,0,0)]+[(math.cos(2*math.pi*i/n),math.sin(2*math.pi*i/n),0) for i in range(n)]; me_.from_pydata(V,[],[(0,1+i,1+(i+1)%n) for i in range(n)]); l_=me_.uv_layers.new(); ix=np.empty(len(me_.loops),int); me_.loops.foreach_get('vertex_index',ix); l_.data.foreach_set('uv',(np.array(V)[ix,:2]*.5+.5).astype('f4').ravel())
m=bpy.data.materials.new('woven'); m.use_nodes=True; N_,L_=m.node_tree.nodes,m.node_tree.links; b=N_['Principled BSDF']; b.inputs['Roughness'].default_value=.95; b.inputs['Specular IOR Level'].default_value=.08
def TX(f,cs,it='Linear'): q=N_.new('ShaderNodeTexImage'); q.image=img(W+f,cs); q.interpolation=it; return q.outputs[0]
def MM(op,a_,b_=None):
    q=N_.new('ShaderNodeMath'); q.operation=op
    for i_,x in enumerate((a_,b_)):
        if x is None: continue
        if isinstance(x,(int,float)): q.inputs[i_].default_value=x
        else: L_.new(x,q.inputs[i_])
    return q.outputs[0]
col=TX('loom2_disc.png','sRGB'); sp=N_.new('ShaderNodeSeparateColor'); L_.new(TX('loom2_arr.png','Non-Color'),sp.inputs[0]); at=N_.new('ShaderNodeAttribute'); at.attribute_type='OBJECT'; at.attribute_name='w'
done=MM('LESS_THAN',sp.outputs[0],at.outputs['Fac']); fresh=MM('MULTIPLY',MM('GREATER_THAN',sp.outputs[0],MM('SUBTRACT',at.outputs['Fac'],.018)),done); mx=N_.new('ShaderNodeMix'); mx.data_type='RGBA'; L_.new(done,mx.inputs[0]); mx.inputs[6].default_value=(.80,.58,.24,1); L_.new(col,mx.inputs[7]); L_.new(mx.outputs[2],b.inputs['Base Color']); L_.new(mx.outputs[2],b.inputs['Emission Color']); L_.new(MM('ADD',MM('MULTIPLY',fresh,.9),.16),b.inputs['Emission Strength'])
L_.new(MM('MULTIPLY',MM('MAXIMUM',done,sp.outputs[1]),sp.outputs[2]),b.inputs['Alpha']); me_.materials.append(m); RO=bpy.data.objects.new('round',me_); s.collection.objects.link(RO); RO['w']=.6
# ---- the threads: a sheaf for every leaf, each thread in the colour of its own spot of ground
bgi=img(W+'loom2_clean.jpg','Non-Color'); bw,bh=bgi.size; px=np.empty(bw*bh*4,'f4'); bgi.pixels.foreach_get(px); px=px.reshape(bh,bw,4)[::-1,:,:3]; lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
rng=np.random.default_rng(5); PER=64; NT=NL*PER; kk=np.repeat(np.arange(NL),PER); a0=2*np.pi*(kk+.5)/NL; ii=np.tile(np.arange(PER),NL); aa=a0+((ii//4)/(PER/4-1.)-.5)*2*np.pi/NL*.98+rng.normal(0,.008,NT); rr_=np.array([.95,.74,.52,.30])[ii%4]+rng.normal(0,.012,NT); sx=GX+GRX*rr_*np.cos(aa); sy=GY-GRY*rr_*np.sin(aa); P0=np.stack([px1(sx[i],sy[i],YD+4.6-2.6*(sy[i]-GY)/GRY) for i in range(NT)])
cx=np.clip((GX+(sx-GX)*1.5).astype(int)*2,0,bw-1); cy=np.clip((850+(sy-(GY-GRY))*1.35).astype(int)*2,0,bh-1); cc=lin(px[cy,cx]); lu=cc.mean(1,keepdims=True); cc=np.clip(lu+(cc-lu)*1.25,0.01,1)*1.15; rnd_=rng.random(NT); thr=.0085*(1+1.0*rng.random(NT)**2); jit=rng.normal(0,1,(NT,3))
ra_=2*np.pi*rng.random(NT); SEG=3                       # ground -> opening -> rim of the round
th_=bpy.data.meshes.new('warp'); VV=[];FF=[];
for i in range(NT):
    b0=i*12
    for s0 in(0,6): FF+=[[b0+s0+q for q in f] for f in([0,1,4,3],[1,2,5,4],[2,0,3,5])]
th_.from_pydata(np.zeros((NT*12,3)).tolist(),[],FF); ca=th_.color_attributes.new('c','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',np.c_[np.repeat(cc,12,0),np.repeat(rnd_,12)].astype('f4').ravel()); al=th_.attributes.new('v','FLOAT','POINT'); al.data.foreach_set('value',np.tile([0,0,0,.8,.8,.8,.8,.8,.8,1,1,1],NT).astype('f4')); TH=bpy.data.objects.new('warp',th_); s.collection.objects.link(TH); TH['t']=0.
m=bpy.data.materials.new('silk'); m.use_nodes=True; N_,L_=m.node_tree.nodes,m.node_tree.links; b=N_['Principled BSDF']; b.inputs['Roughness'].default_value=.45; ac=N_.new('ShaderNodeAttribute'); ac.attribute_name='c'; av=N_.new('ShaderNodeAttribute'); av.attribute_name='v'; tt=N_.new('ShaderNodeAttribute'); tt.attribute_type='OBJECT'; tt.attribute_name='t'
run=MM('FRACT',MM('ADD',MM('SUBTRACT',MM('MULTIPLY',av.outputs['Fac'],1.6),MM('MULTIPLY',tt.outputs['Fac'],1.5)),MM('MULTIPLY',ac.outputs['Alpha'],7.3))); pulse=MM('MULTIPLY',MM('LESS_THAN',run,.10),MM('MULTIPLY',run,10.)); hs=N_.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=1.12; L_.new(MM('ADD',1.12,MM('MULTIPLY',pulse,1.1)),hs.inputs['Value']); L_.new(ac.outputs['Color'],hs.inputs['Color']); L_.new(hs.outputs[0],b.inputs['Base Color']); L_.new(hs.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.10; th_.materials.append(m)
AX=[]
def tube(A_,B_): d=B_-A_; d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9; e1=np.cross(d,[0,1,.2]); e1/=np.linalg.norm(e1,axis=1,keepdims=True); e2=np.cross(d,e1); O_=[(e1*math.cos(k)+e2*math.sin(k))*thr[:,None] for k in(0,2.094,4.189)]; return [A_+o for o in O_]+[B_+o for o in O_]
def loom(t):
    c,B,sp_,w=disc_pose(t); M=np.eye(4); C=np.array([[math.cos(sp_),-math.sin(sp_),0],[math.sin(sp_),math.cos(sp_),0],[0,0,1]]); M[:3,:3]=B@C*RD; M[:3,3]=c; RO.matrix_world=mathutils.Matrix(M.tolist()); RO['w']=w; RO.update_tag()
    L_=[leaf_pose(t,k) for k in range(NL)]; O=np.stack([l[3] for l in L_])[kk]+jit*.022; fan=((ii//4+(ii%4)/4.)/(PER/4.)-.5+1/(2.*PER))*2*math.pi/NL; an=2*np.pi*(kk+.5)/NL-math.radians(6*t)+fan; re=RD*min(1.,w*1.01)*.985; E_=c+re*(np.cos(an)[:,None]*B[:,0]+np.sin(an)[:,None]*B[:,1])+B[:,2]*.03
    th_.vertices.foreach_set('co',np.stack(tube(P0,O)+tube(O,E_),1).astype('f4').ravel()); th_.update(); TH['t']=float(t); TH.update_tag()
    return [dict(c=p,B=np.stack([wv,ax,np.cross(wv,ax)],1),k=k%3,a=(k*3)%11,b=0,m=0.,h=HL,th=.03) for k,(p,ax,wv,_) in enumerate(L_)]
for o_ in [o for o in s.objects if o.type=='LIGHT']: o_.data.energy*=.8; o_.visible_glossy=False      # no white glare on a leaf that happens to face the sun
class DD: H=HL; leaves=staticmethod(loom)
D=DD
if still: place(float(A[3])); s.render.filepath=os.path.abspath(W+A[2]+'.png'); bpy.ops.render.render(write_still=True); print('DONE'); sys.stdout.flush()
else: bpy.app.handlers.frame_change_pre.append(lambda sc,*a:place(sc.frame_current/24.)); frames(s,A[2],int(A[3]),int(A[4]),chunk_s=100)
