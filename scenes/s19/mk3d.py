"""python scenes/s19/mk3d.py   scene 19's own 3D set: scenes/s01/book3d.py with the changes below -> scenes/s19/book3d19.py (scene 1 stays untouched)"""
s=open('scenes/s01/book3d.py',encoding='utf-8').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:80]; s=s.replace(a,b) if n==0 else s.replace(a,b,n)
sub("LATE=o.which.startswith('s19') or o.which=='plate'","LATE=True")
sub("'scenes','s19','leaves.json'","'scenes','s19','leaves2.json'"); sub("assets/plates/s19/school.jpg","assets/plates/s19/school2.jpg")
# the leather and the corner plates fold over the edge of the board (the pattern goes on, no streaks)
sub("for li in p.loop_indices: v=me.vertices[me.loops[li].vertex_index].co; L.data[li].uv=(.012+.976*v.x/BW,.012+.976*(v.y/BH+.5))",
"""nx_,ny_=p.normal.x,p.normal.y
        for li in p.loop_indices:
            v=me.vertices[me.loops[li].vertex_index].co; uu,vv=v.x/BW,v.y/BH+.5
            if abs(ny_)>.45: e_=max(0.,BT-.008-v.z)/BH; vv=(1-e_-.004) if ny_>0 else e_+.004
            elif abs(nx_)>.45: e_=max(0.,BT-.008-v.z)/BW; uu=(1-e_-.004) if nx_>0 else e_+.004
            L.data[li].uv=(.012+.976*uu,.012+.976*vv)""")
# the end of the spine: turned-in leather, a hollow, the backs of the gatherings, a sewn headband in red and cream
a=s.index("def capv(op,j):"); b=s.index("# page block sides"); s=s[:a]+'''def capv(op,j):
    """ring of leather, rolled over; then the hollow"""
    P=spinev(op)[j]; sg=1. if j==0 else -1.; yc=P[0,1]; k_=np.arange(0,nx); O=np.c_[P[k_,0],P[k_,2]]; top=min(P[-1,2],H+.03); cen=np.array([.006,(top+.002)/2]); T=np.gradient(O,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; Nn=np.stack([-T[:,1],T[:,0]],1); Nn*=np.sign(((cen-O)*Nn).sum(1))[:,None]; rows=[]
    for d_,y_ in((0.,.0),(.0015,-.0035),(.005,-.0065),(.010,-.0062),(.0140,-.003),(.0150,.004),(.0150,.022)): q=O+Nn*d_; q[:,0]=np.minimum(q[:,0],.012); q[:,1]=np.clip(q[:,1],.001+d_*.6,top-d_*.4); rows.append(np.c_[q[:,0],np.full(nx,yc+sg*y_),q[:,1]])
    return np.array(rows)
def fillv(op,j):
    """the backs of the gatherings in the hollow"""
    P=spinev(op)[j]; sg=1. if j==0 else -1.; yc=P[0,1]+sg*.018; top=min(P[-1,2],H+.03); m_=16; zz=np.linspace(.010,top-.008,120); xl=np.interp(zz,P[:,2],P[:,0])+.010; q=np.linspace(0,1,m_)[None]; X=xl[:,None]*(1-q)+.02*q; gt=np.abs(np.sin(zz*math.pi/.0215))**.5; return np.stack([X,np.broadcast_to((yc+sg*.010*(1-gt))[:,None],X.shape),np.broadcast_to(zz[:,None],X.shape)],-1)
gath=Mat('gath').set(Roughness=.8); n=gath.n('TexNoise',_Scale=60.,_Detail=6.); r=gath.n('ValToRGB'); r.color_ramp.elements[0].color=(.10,.062,.030,1); r.color_ramp.elements[1].color=(.40,.29,.16,1); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.7; gath.l(n.outputs[0],r.inputs[0]); gath.l(r.outputs[0],gath.b.inputs['Base Color']); gath.bump(n.outputs[0],.5,.004)
for j in(0,ny-1): caps.append((grid('cap',capv(0,j),plain),j,capv)); caps.append((grid('gatherings',fillv(0,j),gath),j,fillv))
hb=Mat('headband').set(Roughness=.6); tc=hb.n('TexCoord'); sx=hb.n('SeparateXYZ'); hb.l(tc.outputs['UV'],sx.inputs[0]); w1=hb.n('Math',operation='MULTIPLY',_1=22.); hb.l(sx.outputs[1],w1.inputs[0]); w2=hb.n('Math',operation='FRACT'); hb.l(w1.outputs[0],w2.inputs[0]); w3=hb.n('Math',operation='GREATER_THAN',_1=.5); hb.l(w2.outputs[0],w3.inputs[0]); mxh=hb.n('MixRGB'); mxh.inputs[1].default_value=(.42,.030,.018,1); mxh.inputs[2].default_value=(.50,.38,.21,1); hb.l(w3.outputs[0],mxh.inputs[0]); hb.l(mxh.outputs[0],hb.b.inputs['Base Color'])
for y_ in(-.503,.503): u_=np.linspace(0,1,130); tube('headband',np.c_[np.full(130,-.004)-.010*np.sin(np.pi*u_),np.full(130,y_),.055+(H-.072)*u_],.0085+.0012*np.sin(u_*22*2*np.pi*2),hb,12)
'''+s[b:]
sub("[setv(q,capv(op,j)) for q,j in caps]","[setv(q,f_(op,j)) for q,j,f_ in caps]")
# old plaster: cracks and trowel marks that the candle finds
sub("wall.bump(n.outputs[0],.6,.05)","n2=wall.n('TexNoise',_Scale=.8,_Detail=10.,_Roughness=.68,_Distortion=1.2); r3=wall.n('ValToRGB'); r3.color_ramp.elements[0].color=(.45,.42,.40,1); r3.color_ramp.elements[1].color=(1.25,1.2,1.1,1); r3.color_ramp.elements[0].position=.38; r3.color_ramp.elements[1].position=.62; wall.l(n2.outputs[0],r3.inputs[0]); mw=wall.n('MixRGB',blend_type='MULTIPLY',_0=.85); wall.l(r.outputs[0],mw.inputs[1]); wall.l(r3.outputs[0],mw.inputs[2]); wall.l(mw.outputs[0],wall.b.inputs['Base Color']); b1=wall.bump(n.outputs[0],.8,.09); wall.bump(n2.outputs[0],.8,.14,b1)")
sub("dish(-1.46,-.70,pig('lapis',(.012,.045,.36)),.90,0)","dish(-1.60,-.60,pig('lapis',(.012,.045,.36)),.90,0)")
# ---------------------------------------------------------------- the snail
a=s.index("def livesnail():"); b=s.index("if LATE: import mathutils; SNL="); s=s[:a]+r'''Z_=np.load(os.path.join(ROOT,'assets/plates/s19/snail3d.npz')); K_=1.685e-4; XC=1300.; LX=lambda p:(XC-np.asarray(p,float))*K_; LZ=lambda p:(685.-np.asarray(p,float))*K_
def sstep(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def bendv(V,q,all_=False):
    """x forward, y away, z up, from the middle of the snail: the neck lifts (a), turns (b), stretches (f), is pulled in (d)"""
    V=np.asarray(V,float); x0,z0=LX(560.),LZ(420.); k=sstep((V[...,0]-x0)/(LX(-330.)-x0)); d=q['d']; a_=k*(q['a']-.42*d); b_=k*q['b']; dx=(V[...,0]-x0)*(1-.34*k*d)+k*q['f']; dz=(V[...,2]-z0)*(1-.18*k*d); y=V[...,1]; x1=dx*np.cos(a_)-dz*np.sin(a_); z1=dx*np.sin(a_)+dz*np.cos(a_); x2=x1*np.cos(b_)-y*np.sin(b_); y2=x1*np.sin(b_)+y*np.cos(b_); return np.stack([x0+x2,y2,np.maximum(z0+z1,.0014)],-1)
def wld(V): V=np.asarray(V,float); q0=np.array(tb(*SNP)); e1=np.array(tb(1,0))-np.array(tb(0,0)); e2=np.array(tb(0,1))-np.array(tb(0,0)); return q0+V[...,:1]*e1+V[...,1:2]*e2+V[...,2:3]*np.array([0,0,1.])
NTH=40; BTH=np.linspace(0,2*np.pi,NTH,endpoint=False)[None]; BX_=Z_['X']; BM,BHf=(Z_['top']+Z_['bot'])/2,(Z_['bot']-Z_['top'])/2; BW_=np.interp(BX_,[-689,-655,-600,-450,-300,-73,240,587,1000,1600,2200,2600,2753],[14,75,130,182,172,176,225,280,300,262,175,75,6])
def bodyv(q):
    gr_=np.clip(1-LZ(Z_['bot'])/.016,0,1)[:,None]; si,co=np.sin(BTH),np.cos(BTH); lo=np.clip(-si,0,1); rip=1+gr_*lo*(.05*np.sin(BX_/62.)[:,None]+.05*np.sin(BX_/31.+q['c'])[:,None]); y=BW_[:,None]*K_*co*(1+.42*gr_*lo**.6)*rip; z=LZ(BM)[:,None]+BHf[:,None]*K_*np.sign(si)*np.abs(si)**(.9); z=np.where((si<0),np.maximum(z,.0014+.0*z),z); x=np.repeat(LX(BX_)[:,None],NTH,1); return bendv(np.stack([x,y,z],-1),q)
def shellv(q):
    r_=lambda k:np.asarray(Z_['s_'+k]); X=LX(Z_['sx']+r_('px')); Zz=LZ(Z_['sy']+r_('py')-45.); F_=np.stack([X,-r_('H')*K_,Zz],-1); B_=np.stack([X,r_('back')*K_,Zz],-1); V=np.vstack([F_,B_[::-1][1:]]); zb,xb=LZ(330.),LX(1150.); t1=.20; dz=V[...,2]-zb; y=V[...,1]*math.cos(t1)+dz*math.sin(t1); z=zb+dz*math.cos(t1)-V[...,1]*math.sin(t1); dx=V[...,0]-xb; w=-q['s']; return np.stack([xb+dx*math.cos(w)-(z-zb)*math.sin(w)+.25*q['f'],y,zb+dx*math.sin(w)+(z-zb)*math.cos(w)],-1)
def tubev(C,r,seg=12):
    C=np.asarray(C,float); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; n=np.cross(T[0],(.3,1.,0.)); n/=np.linalg.norm(n); P=[]
    for i in range(len(C)): n=n-T[i]*(n@T[i]); n/=np.linalg.norm(n); b=np.cross(T[i],n); th=np.linspace(0,2*np.pi,seg,endpoint=False)[:,None]; P.append(C[i]+r[i]*(np.cos(th)*n+np.sin(th)*b))
    return np.array(P)
HORN=[('eyeL',-.022,.40,-.22,.092,.0074,.0047),('eyeR',.016,.02,.20,.096,.0074,.0047),('feelL',-.014,1.05,-.35,.034,.0046,.0030),('feelR',.014,1.15,.40,.034,.0046,.0030)]
def hornv(i,q):
    n,y,lean,spl,L_,r0,r1=HORN[i]; e=Z_['e_'+n]; h=(q['h1'],q['h2'],.5+.5*q['h1'],.5+.5*q['h2'])[i]; ex_=q['e'][i%2] if i<2 else 0.; v=np.linspace(0,1,12)[:,None]; d=np.array([math.sin(lean+ex_),spl,math.cos(lean+ex_)]); d/=np.linalg.norm(d); L_=L_*(.10+.90*h); C=np.array([LX(e[0]),y,LZ(e[1]+40.)])+v*L_*d+v**2*np.array([.010*(1 if i%2==0 else -.6),0,.004])*h; C=bendv(C,q); return C,(r0+(r1-r0)*v[:,0]**.7)*(1.+.25*(1-h))
def cap(name,rad,a0,a1,mat):
    t=np.linspace(a0,a1,14)[:,None]; p=np.linspace(0,2*np.pi,28,endpoint=False)[None]; return grid(name,np.stack([rad*np.sin(t)*np.cos(p),rad*np.sin(t)*np.sin(p),rad*np.cos(t)*np.ones_like(p)],-1),mat,closed=True)
def snailpose(t,c):
    """t: film time, c: the clock of the 3D frames. Every event where the sound has it (NOTES.md)"""
    q=PT.snail19(c); S0,S1=sm,smr; hold=S0(pr(t,12.45,12.7)); us=S1(pr(t,12.96,13.08))*(1-S1(pr(t,13.42,13.54))); bk=S1(pr(t,12.0,12.1))*(1-S1(pr(t,12.42,12.6))); br=S1(pr(t,13.79,14.0))*(1-S1(pr(t,14.03,14.11))); bl=S1(pr(t,14.03,14.12))*(1-.7*S1(pr(t,14.2,14.42))); bed=S1(pr(t,14.36,14.62)); ca_=q['cand']
    calm=.5+.5*math.sin(t*1.7); duck=q['duck'] if t<14.3 else .45*bed
    g=np.array([.80,-.02,.62]); flm=np.array([.22,.78,.60]); usv=np.array([-.05,.02,1.]); g=g*(1-ca_)+flm*ca_; g=g*(1-us)+usv*us; g=g*(1-bed)+np.array([-.1,-.45,.9])*bed; tl=.16*us
    return dict(a=.035*math.sin(t*1.25)+.20*ca_+.13*br-.20*bl-.20*bed-.10*us,b=.10*math.sin(t*.7)*(1-ca_)+.62*ca_-.50*us*ca_+.10*bl,f=-.040*br+.052*bl+q['head']*.8*(0 if t>13.7 else 1),d=duck,h1=q['h1'] if t<14.3 else 1-.6*bed,h2=q['h2'] if t<14.3 else 1-.6*bed,s=.035*br*1.6-.05*bl+.10*duck,c=t*5.,e=(.05*math.sin(t*1.9)+tl+.18*bl-.12*br,.05*math.sin(t*1.5+1)-tl*1.5+.18*bl-.12*br),g=g/np.linalg.norm(g),blink=(t%1. <0) or 13.17<=t<13.29 or 9.33<=t<9.43 or 12.17<=t<12.27 or t>14.62)
def livesnail():
    skin=Mat('snailskin').set(Roughness=.30,Coat_Weight=.85,Coat_Roughness=.07,Subsurface_Weight=.12,Subsurface_Scale=.012); c=skin.tex(os.path.join(ROOT,'assets/plates/s19/snail_body.png')); hs=skin.n('HueSaturation',_Saturation=1.10,_Value=1.45); skin.l(c.outputs[0],hs.inputs['Color']); skin.l(hs.outputs[0],skin.b.inputs['Base Color']); vo=skin.n('TexVoronoi',_Scale=95.); b0=skin.bump(vo.outputs[0],.32,.0026); n=skin.n('TexNoise',_Scale=26.,_Detail=5.); skin.bump(n.outputs[0],.35,.006,b0)
    plainskin=Mat('hornskin').set(Base_Color=(.20,.235,.115,1),Roughness=.32,Coat_Weight=.8,Coat_Roughness=.08); n=plainskin.n('TexNoise',_Scale=150.,_Detail=3.); r=plainskin.n('ValToRGB'); r.color_ramp.elements[0].position=.40; r.color_ramp.elements[1].position=.56; r.color_ramp.elements[0].color=(.045,.058,.030,1); r.color_ramp.elements[1].color=(.27,.33,.165,1); plainskin.l(n.outputs[0],r.inputs[0]); plainskin.l(r.outputs[0],plainskin.b.inputs['Base Color'])
    shl=Mat('shell19').set(Roughness=.26,Coat_Weight=.75,Coat_Roughness=.09); c=shl.tex(os.path.join(ROOT,'assets/plates/s19/snail_shell.png')); hs=shl.n('HueSaturation',_Saturation=1.12,_Value=1.55); shl.l(c.outputs[0],hs.inputs['Color']); shl.l(hs.outputs[0],shl.b.inputs['Base Color']); shl.bump(c.outputs[0],.35,.0035)
    q=snailpose(9.,PT.s19(9.) and 16.); BV=bodyv(q); uvb=np.stack([(np.repeat(BX_[:,None],NTH,1)+float(Z_['ox']))/float(Z_['bw']),1-(BM[:,None]-BHf[:,None]*np.sin(BTH)*.93+float(Z_['oy']))/float(Z_['bh'])],-1); SNOB['skin']=grid('snailbody',wld(BV),skin,uv=uvb,closed=True)
    r_=lambda k:np.asarray(Z_['s_'+k]); us_=np.stack([r_('px')/float(Z_['s_w']),1-r_('py')/float(Z_['s_h'])],-1); SNOB['shell']=[grid('snail',wld(shellv(q)),shl,uv=np.vstack([us_,us_[::-1][1:]]),closed=True,flip=True)]
    for i in range(4): C,r=hornv(i,q); SNOB.setdefault('horn',[]).append(grid('horn',wld(tubev(C,r)),plainskin,closed=True)); 
    white=Mat('eyewhite').set(Base_Color=(.86,.80,.66,1),Roughness=.18,Coat_Weight=1.,Coat_Roughness=.03,Subsurface_Weight=.2,Subsurface_Scale=.006); iris=Mat('iris').set(Base_Color=(.16,.062,.018,1),Roughness=.2,Coat_Weight=1.,Coat_Roughness=.03); pup=Mat('pupil').set(Base_Color=(.004,.003,.003,1),Roughness=.05,Coat_Weight=1.,Coat_Roughness=.02); RB=.0132
    for i in(0,1): e_=[cap('ball',RB,.0001,math.pi-.0001,white),cap('iris',RB*1.012,.0001,.66,iris),cap('pupil',RB*1.024,.0001,.47,pup),cap('lid',RB*1.05,.0001,math.pi-.0001,plainskin)]; SNOB.setdefault('eye',[]).append(e_)
    for i in(2,3): SNOB.setdefault('knob',[]).append(cap('knob',.0042,.0001,math.pi-.0001,plainskin))
    ink_=Mat('mouthline').set(Base_Color=(.012,.010,.006,1),Roughness=.4); SNOB['mouth']=grid('mouth',wld(tubev(mouthv(q),np.full(14,.0024)*np.sin(np.linspace(.35,np.pi-.35,14)),8)),ink_,closed=True)
    # its wet way: down the foot of the book, over the wood, round to its tail
    wet=Mat('wet'); wet.t.nodes.remove(wet.b); gl=wet.n('BsdfGlossy',_Roughness=.24); gl.inputs[0].default_value=(1,.97,.90,1); tp=wet.n('BsdfTransparent'); tp.inputs[0].default_value=(.80,.80,.80,1); nn=wet.n('TexNoise',_Scale=34.,_Detail=4.); bp=wet.n('Bump',_Strength=.55,_Distance=.006); wet.l(nn.outputs[0],bp.inputs['Height']); wet.l(bp.outputs[0],gl.inputs['Normal']); fr=wet.n('MapRange',**{'_From_Min':.34,'_From_Max':.62,'_To_Min':.14,'_To_Max':.52}); wet.l(nn.outputs[0],fr.inputs[0]); ms=wet.n('MixShader'); wet.l(fr.outputs[0],ms.inputs[0]); df_=wet.n('BsdfDiffuse'); df_.inputs[0].default_value=(.62,.58,.48,1); md=wet.n('MixShader',_0=.45); wet.l(df_.outputs[0],md.inputs[1]); wet.l(gl.outputs[0],md.inputs[2]); wet.l(tp.outputs[0],ms.inputs[1]); wet.l(md.outputs[0],ms.inputs[2]); wet.l(ms.outputs[0],wet.out.inputs[0])
    Pw=np.array([tb(*v) for v in((.01,-.665,.0016),(-.10,-.655,.0016),(-.26,-.60,.0016),(-.52,-.50,.0016),(-.82,-.445,.0016),(-1.10,-.45,.0016),(-1.31,-.52,.0016),(-1.425,-.65,.0016),(-1.41,-.765,.0016),(-1.33,-.80,.0016),(-1.22,-.80,.0016))]); n_=len(Pw); u=np.linspace(0,n_-1.001,260); i0=u.astype(int); f_=(u-i0)[:,None]; G=lambda i:Pw[np.clip(i,0,n_-1)]; a_,b_,c_,d_=G(i0-1),G(i0),G(i0+1),G(i0+2); C=.5*(2*b_+(c_-a_)*f_+(2*a_-5*b_+4*c_-d_)*f_**2+(3*b_-a_-3*c_+d_)*f_**3); T=np.gradient(C,axis=0); N_=np.stack([-T[:,1],T[:,0],0*T[:,0]],1); N_/=np.linalg.norm(N_,axis=1)[:,None]; w=.026*(1+.22*np.sin(np.arange(260)*.21)+.12*np.sin(np.arange(260)*.53+1)); SNOB['trail']=grid('trail',np.stack([C+N_*w[:,None]*k for k in np.linspace(-1,1,7)],1),wet)
    xe=float(C[0][0]); V=[]; 
    for y_,z_ in((-.4995,H+.001),(-.5015,H-.004),(-.5015,BT+.004),(-.504,BT+.0025),(-.528,BT+.0022),(-.5335,BT-.006),(-.5345,.004),(-.540,.0016),(float(C[0][1]),.0016)): V.append([(xe+(.024+.004*math.sin(z_*60+k))*k,y_,z_) for k in np.linspace(-1,1,7)])
    SNV=None
    def coll(n,obs): c=bpy.data.collections.new(n); [c.objects.link(x) for x in obs]; return c
    me=[SNOB['skin'],*SNOB['shell'],*SNOB['horn'],*[x for e in SNOB['eye'] for x in e],*SNOB['knob'],SNOB['mouth']]; cs,cb=coll('snail_only',me),coll('snail_wood',[bpy.data.objects['table']])
    for nm,at,E_,ang,sz,rc in(('snailkey',(-.55,-1.15,.95),SNL[0],36,.10,cs),('snailpool',(-.75,-1.15,.75),SNL[1],30,.12,cb)):
        L_=bpy.data.lights.new(nm,'SPOT'); L_.color=(1.,.66,.34); L_.spot_size=math.radians(ang); L_.spot_blend=1.; L_.shadow_soft_size=sz; q=bpy.data.objects.new(nm,L_); a_=mathutils.Vector(tb(SNP[0]+at[0],SNP[1]+at[1],at[2])); q.location=a_; q.rotation_euler=(mathutils.Vector(tb(SNP[0]+.05,SNP[1],.09))-a_).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(q); q.visible_camera=False; q.light_linking.receiver_collection=rc; q.light_linking.blocker_collection=cs; SNOB.setdefault('lights',[]).append((L_,E_))
def mouthv(q):
    px=np.linspace(-668,-520,14); u=(px+668)/148.; py=-232+62*np.sin(np.pi*np.clip(u*.8+.05,0,1))-18*u; i=lambda A:np.interp(px,BX_,A); s_=np.clip((i(BM)-py)/i(BHf),-.95,.95); y=-i(BW_)*np.sqrt(1-s_**2)*K_*1.025; return bendv(np.stack([LX(px),y,LZ(py)],-1),q)
def posesnail(P):
    q=snailpose(P.get('film',9.),P.get('now',16.)); setv(SNOB['skin'],wld(bodyv(q))); setv(SNOB['shell'][0],wld(shellv(q))); setv(SNOB['mouth'],wld(tubev(mouthv(q),np.full(14,.0024)*np.sin(np.linspace(.35,np.pi-.35,14)),8))); c,r,u,b=[np.array(v) for v in eye(P)]; g=r*q['g'][0]+u*q['g'][1]+b*q['g'][2]; rot=mathutils.Vector(g).to_track_quat('Z','Y')
    for i in range(4):
        C,rr=hornv(i,q); setv(SNOB['horn'][i],wld(tubev(C,rr))); tip=wld(C[-1:])[0]
        if i<2:
            for k,o_ in enumerate(SNOB['eye'][i]): o_.location=tuple(tip+np.array([0,0,.006])); o_.rotation_mode='QUATERNION'; o_.rotation_quaternion=rot; h=(q['h1'],q['h2'])[i]; o_.scale=(.55+.45*h,)*3; o_.hide_render=(k==3)!=bool(q['blink'] or h<.25)
        else: SNOB['knob'][i-2].location=tuple(tip)
    for L_,E_ in SNOB['lights']: L_.energy=E_*P['flame']
'''+s[b:]
sub("os.environ.get('SNL','26,5')","os.environ.get('SNL','46,5')")
a=s.index("    if STK:\n"); b=s.index("    ws.inputs[1].default_value=.55*P['flame']"); s=s[:a]+"    posesnail(P)\n"+s[b:]
# film frames: 1000 + number of the frame in the film
sub("fn=getattr(PT,o.which.split('_')[0])","""sys.path.insert(0,os.path.join(ROOT,'scenes','s19')); import clock19
def fn(t):
    c=clock19.clock(t); P=PT.s19(min(c,PT.TEND)); P['film']=t; P['now']=min(c,PT.TEND); h=clock19.hold(t)
    if h>0: P['bend']=(P['bend'][0]+h*(.34*PT.nz(t*1.6,31)+.16*PT.nz(t*4.3,32)),P['bend'][1]+h*.2*PT.nz(t*2.2,33)); P['flame']*=1+(PT.flick(t)-1)*h
    return P""")
sub("d=os.path.abspath(os.path.join(o.out,f'{f:05d}'))\n        if fresh","d=os.path.abspath(os.path.join(o.out,f'{1000+f:05d}'))\n        if fresh")
sub("shoot(fn(t),os.path.abspath(os.path.join(o.out,f'{o.which}_{t:.2f}')),1)","shoot(fn(t),os.path.abspath(os.path.join(o.out,f'{1000+round(t*24):05d}')),1)")
open('scenes/s19/book3d19.py','w',encoding='utf-8').write(s); print('ok',len(s))
# ---- a list of jobs in one turn: scenes/s19/jobs.txt, one a line: first last step [x0,x1,y0,y1] (film frames; the box in parts of the picture, y from the top). OLD_LEAVES=1: the leaves of the older frames
s=open('scenes/s19/book3d19.py',encoding='utf-8').read()
s=s.replace("adaptive=.04","adaptive=.05")
s=s.replace("t0=time.time()\nif o.patch:","""t0=time.time()
if o.which=='s19jobs':
    for l in open('scenes/s19/jobs.txt'):
        if not l.strip(): continue
        w_=l.split(); bx=tuple(float(v) for v in w_[3].split(',')) if len(w_)>3 else None
        for f in range(int(w_[0]),int(w_[1]),int(w_[2])):
            d=os.path.abspath(os.path.join(o.out,f'{1000+f:05d}'))
            if os.path.exists(d+'.npz'): continue
            if time.time()-t0>o.chunk: print('CHUNK DONE'); sys.stdout.flush(); os._exit(3)
            if bx is None: shoot(fn(f/24),d,f+1,f/24); continue
            t1=time.time(); D,_=shoot(fn(f/24),d,f+1,f/24,bx); N=D['rgb']
            if N.shape[:2]!=(HH,o.w): full=np.zeros((HH,o.w,3),np.float32); X_,Y_=int(round(bx[0]*o.w)),int(round(bx[2]*HH)); full[Y_:Y_+N.shape[0],X_:X_+N.shape[1]]=N[:HH-Y_,:o.w-X_]; N=full
            np.savez(d+'.tmp.npz',p=np.int8(3),box=np.array(bx),rgb=N.astype(np.float16)); os.replace(d+'.tmp.npz',d+'.npz'); print('FRAME',f,round(time.time()-t1,2),flush=True)
elif o.patch:""",1)
assert 's19jobs' in s; open('scenes/s19/book3d19.py','w',encoding='utf-8').write(s)
