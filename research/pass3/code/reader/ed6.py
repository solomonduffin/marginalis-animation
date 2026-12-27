p='out/check/reader/loomtex2.py'; s=open(p).read()
i=s.index("A,B=900,7100"); j=s.index("clean=bg.copy()")
s=s[:i]+'''A,B=900,7100; sky=rs(L[0:900,A:B],3840,1420); b_=L[960:2700,900:6750]; hor=np.concatenate([b_[:,::-1],b_],1); hor=rs(hor,int(hor.shape[1]*.40),int(1740*.40))[:,2050:5890]; hor=hor if hor.shape[1]==3840 else np.concatenate([hor,hor[:,::-1]],1)[:,:3840]; F_=L[2760:7600,300:7900]; hs=hor.shape[0]; y0=960
bg=np.zeros((2160,3840,3),'f4'); g=np.linspace(0,1,1420)[:,None,None]; bg[:1420]=sky*(np.array([.30,.40,.62])*(1-g)+np.array([.80,.88,.96])*g)
yf=y0+hs-70; H=2160-yf; z=np.arange(H)/H; d=1/(1.0-.60*z); src=(d-d[0])/(d[-1]-d[0]); src=1-(1/(.42+.58*z)-1)/(1/.42-1)     # perspective: rows close up toward the horizon
mx=(np.arange(3840)-1920)[None]*(1.45-.75*z[:,None])*7600/3840/1.45+3800; my=np.repeat((src*4700)[:,None],3840,1); fld=cv2.remap(cv2.GaussianBlur(F_,(0,0),1.6),mx.astype('f4'),my.astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype('f4')
m=np.clip((np.arange(hs)-20)/230.,0,1)[:,None,None]; m=m*m*(3-2*m); bg[y0:y0+hs]=np.where(np.arange(y0,y0+hs)[:,None,None]<1420,bg[y0:y0+hs]*(1-m)+hor*m,hor); e=np.clip((np.arange(H)+0.)/70,0,1)[:,None,None]; lo=bg[yf:].copy(); lo[hs-(yf-y0):]=fld[hs-(yf-y0):]; bg[yf:]=lo*(1-e)+fld*e
'''+s[j:]
s=s.replace("2*800,2*930,2*560,2*105","2*800,2*935,2*560,2*88").replace("sh=np.exp(-(((X-2*1130)/(2*470))**2+((Y-2*915)/(2*95))**2)**1.5); bg*=(1-.40*sh)[...,None]","sh=np.exp(-(((X-2*1130)/(2*560))**2+((Y-2*930)/(2*110))**2)**1.5); bg*=(1-.38*sh)[...,None]")
open(p,'w').write(s)
b=open('out/check/reader/bl_loom.py',encoding='utf-8').read()
i=b.index('from rrig import *'); j=b.index('# ---- the woven round'); k=b.index('# ---- the threads, each'); l=b.index('m=bpy.data.materials.new(\'silk\')'); n=b.index('AX=[]'); o=b.index('if still: place(')
new='''from rrig import *
YD=30.; RD=3.95; HL=3.0; NL=16; GX,GY,GRX,GRY=800,935,545,80
px1=lambda sx,sy,y:world(sx,sy,y)
def disc_pose(t):
    c=px1(1105,452-10*ease(t/4),YD); f=np.array([-.16,-.97,-.02+.10*ease(t/5)]); f/=np.linalg.norm(f); u=np.array([0,0,1.])-f*f[2]; u/=np.linalg.norm(u); r=np.cross(u,f); return c,np.stack([r,u,f],1),math.radians(-10+13*t),.60+.46*ease((t+.8)/4.6)
def leaf_pose(t,k):
    c,B,_,_=disc_pose(t); an=2*math.pi*(k+.5)/NL-math.radians(6*t); ra=B[:,0]*math.cos(an)+B[:,1]*math.sin(an); ta=np.cross(B[:,2],ra); q=t*.62-((k*5)%NL)/NL*.0-(k/NL)*1.0+1.; turn=math.floor(q)+ease((q%1.)/.42); ph=math.pi*turn+.16*math.sin(1.1*t+k*1.7); wv=ta*math.cos(ph)+B[:,2]*math.sin(ph); lift=.10*math.sin(1.6*t+k*2.4)
    p=c+ra*(RD+HL*.5+.16+lift); return p,-ra,wv,p-ra*HL*.215      # middle, long axis (knot toward the round), across, the opening
'''
thr='''# ---- the threads: a sheaf for every leaf, each thread in the colour of its own spot of ground
bgi=img(W+'loom2_clean.jpg','Non-Color'); bw,bh=bgi.size; px=np.empty(bw*bh*4,'f4'); bgi.pixels.foreach_get(px); px=px.reshape(bh,bw,4)[::-1,:,:3]; lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
rng=np.random.default_rng(5); PER=64; NT=NL*PER; kk=np.repeat(np.arange(NL),PER); a0=2*np.pi*(kk+.5)/NL; aa=a0+rng.normal(0,.20,NT); rr_=np.sqrt(rng.random(NT))*.95; sx=GX+GRX*rr_*np.cos(aa); sy=GY-GRY*rr_*np.sin(aa); P0=np.stack([px1(sx[i],sy[i],YD+4.6-2.6*(sy[i]-GY)/GRY) for i in range(NT)])
cx=np.clip((GX+(sx-GX)*1.5).astype(int)*2,0,bw-1); cy=np.clip((850+(sy-(GY-GRY))*1.35).astype(int)*2,0,bh-1); cc=lin(px[cy,cx]); lu=cc.mean(1,keepdims=True); cc=np.clip(lu+(cc-lu)*1.25,0.01,1)*1.15; rnd_=rng.random(NT); thr=.0085*(1+1.0*rng.random(NT)**2); jit=rng.normal(0,1,(NT,3))
ra_=2*np.pi*rng.random(NT); SEG=3                       # ground -> opening -> rim of the round
th_=bpy.data.meshes.new('warp'); VV=[];FF=[];
for i in range(NT):
    b0=i*12
    for s0 in(0,6): FF+=[[b0+s0+q for q in f] for f in([0,1,4,3],[1,2,5,4],[2,0,3,5])]
th_.from_pydata(np.zeros((NT*12,3)).tolist(),[],FF); ca=th_.color_attributes.new('c','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',np.c_[np.repeat(cc,12,0),np.repeat(rnd_,12)].astype('f4').ravel()); al=th_.attributes.new('v','FLOAT','POINT'); al.data.foreach_set('value',np.tile([0,0,0,.8,.8,.8,.8,.8,.8,1,1,1],NT).astype('f4')); TH=bpy.data.objects.new('warp',th_); s.collection.objects.link(TH); TH['t']=0.
'''
fin='''AX=[]
def tube(A_,B_): d=B_-A_; d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9; e1=np.cross(d,[0,1,.2]); e1/=np.linalg.norm(e1,axis=1,keepdims=True); e2=np.cross(d,e1); O_=[(e1*math.cos(k)+e2*math.sin(k))*thr[:,None] for k in(0,2.094,4.189)]; return [A_+o for o in O_]+[B_+o for o in O_]
def loom(t):
    c,B,sp_,w=disc_pose(t); M=np.eye(4); C=np.array([[math.cos(sp_),-math.sin(sp_),0],[math.sin(sp_),math.cos(sp_),0],[0,0,1]]); M[:3,:3]=B@C*RD; M[:3,3]=c; RO.matrix_world=mathutils.Matrix(M.tolist()); RO['w']=w; RO.update_tag()
    L_=[leaf_pose(t,k) for k in range(NL)]; O=np.stack([l[3] for l in L_])[kk]+jit*.022; fan=(np.tile(np.arange(PER),NL)/(PER-1.)-.5)*2*math.pi/NL*1.02; an=2*np.pi*(kk+.5)/NL-math.radians(6*t)+fan; re=RD*min(1.,w*1.01)*.985; E_=c+re*(np.cos(an)[:,None]*B[:,0]+np.sin(an)[:,None]*B[:,1])+B[:,2]*.03
    th_.vertices.foreach_set('co',np.stack(tube(P0,O)+tube(O,E_),1).astype('f4').ravel()); th_.update(); TH['t']=float(t); TH.update_tag()
    return [dict(c=p,B=np.stack([wv,ax,np.cross(wv,ax)],1),k=k%3,a=(k*3)%11,b=0,m=0.,h=HL,th=.03) for k,(p,ax,wv,_) in enumerate(L_)]
class DD: H=HL; leaves=staticmethod(loom)
D=DD
'''
rd=b[j:k].replace('loom_disc','loom2_disc').replace('loom_arr','loom2_arr').replace("b.inputs['Roughness'].default_value=.9","b.inputs['Roughness'].default_value=.95")
open('out/check/reader/bl_loom2.py','w',encoding='utf-8').write(b[:i]+new+rd+thr+b[l:n]+fin+b[o:])
c=open('out/check/reader/comp_loom.py').read().replace("loom_bg","loom2_bg").replace("S.sprite(W+'loom_hole.png',480-960,850-540,scale=.5); ","").replace("shadow=.36,shadow_off=(-60,110),shadow_blur=40","shadow=.30,shadow_off=(-10,18),shadow_blur=18"); open('out/check/reader/comp_loom2.py','w').write(c)
q=open('out/check/reader/lstill.sh').read().replace('bl_loom','bl_loom2').replace('comp_loom','comp_loom2').replace('lm_$t','lm2_$t').replace('l_$t','l2_$t'); open('out/check/reader/lstill2.sh','w').write(q)
