"""one-off: writes the living snail of 23:33 into scenes/s01/path.py and scenes/s01/book3d.py (kept as a record of the change)"""
import os
def sub(p,pairs):
    s=open(p,encoding='utf8').read()
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p+'.new','w',encoding='utf8',newline='\n').write(s)
sub('scenes/s01/path.py',[("# ================================================================ s19 as it is cut now",'''def snail19(t):
    """the real snail on the desk, on the clock of the 3D frames. h1,h2: how far each eye horn is out; look: the near horn turns to us; head, body: how far each has moved on; duck: head pulled in"""
    a=THUD19+.05; inn=smr(pr(t,a,a+.10)); h1=1-inn*(1-smr(pr(t,18.00,18.26))); h2=1-inn*(1-smr(pr(t,18.24,18.50))); d=pr(t,OUTAT+.05,OUTAT+.5); duck=inn*(1-smr(pr(t,18.02,18.30)))
    return dict(h1=h1*(1-.45*d),h2=h2*(1-.45*d),look=sm(pr(t,18.24,18.42))-.5*sm(pr(t,18.62,18.80)),head=.052*smr(pr(t,18.38,18.72)),body=.052*smr(pr(t,18.56,18.92)),duck=duck)

# ================================================================ s19 as it is cut now''')])
sub('scenes/s01/book3d.py',[
("a.add_argument('--patch',action='store_true')","a.add_argument('--patch',action='store_true'); a.add_argument('--snail',action='store_true')"),
# its own shell: dark streaks along the growth lines, warm horn below; the same shell shape as in scene 1
("def livesnail():\n    global SNV\n","SNOB={}\ndef livesnail():\n    global SNV,shellm\n    old=shellm; shellm=Mat('shell19').set(Roughness=.24,Coat_Weight=.5,Coat_Roughness=.10); q_=shellm; tc=q_.n('TexCoord'); mp=q_.n('Mapping'); mp.inputs['Scale'].default_value=(1.1,2.6,1.); q_.l(tc.outputs['UV'],mp.inputs[0]); n=q_.n('TexNoise',_Scale=2.4,_Detail=6.); q_.l(mp.outputs[0],n.inputs[0]); r=q_.n('ValToRGB'); E=r.color_ramp; E.elements[0].position=.40; E.elements[0].color=(.075,.030,.012,1); E.elements[1].position=.60; E.elements[1].color=(.70,.45,.20,1); e=E.elements.new(.48); e.color=(.26,.115,.042,1); q_.l(n.outputs[0],r.inputs[0]); q_.l(r.outputs[0],q_.b.inputs['Base Color'])\n"),
("SP_,ST_=snailshell(tb(SNP[0]-.012,SNP[1],.021),.088,1.1); skin=","SP_,ST_=snailshell(tb(SNP[0]-.012,SNP[1],.021),.088,1.1); shellm=old; SNOB['shell']=[bpy.data.objects['snail']]; skin="),
("r.color_ramp.elements[0].color=(.045,.060,.034,1); r.color_ramp.elements[1].color=(.27,.30,.185,1)","r.color_ramp.elements[0].color=(.105,.090,.052,1); r.color_ramp.elements[1].color=(.50,.44,.29,1)"),
("ex,ey=np.array(tb(1,0))-Q,np.array(tb(0,1))-Q; Pb=","ex,ey=np.array(tb(1,0))-Q,np.array(tb(0,1))-Q\n    def body(q=dict(head=0.,body=0.,duck=0.,look=0.)):\n        k=np.clip((xx+.02)/.19,0,1); k=k*k*(3-2*k); X_=xx+q['body']+(q['head']-q['body']-.030*q['duck'])*k; Y_=YY-(.016*q['look']*np.clip((xx-.08)/.16,0,1)**2)[:,None]; B_=np.array(tb(*SNP))+(X_[:,None]*np.ones((1,28)))[...,None]*ex+Y_[...,None]*ey; B_[...,2]=ZZ*(1-.35*q['duck']*k[:,None]); return B_\n    SNOB.update(body=body,ex=ex,ey=ey)\n    Pb="),
("Pb[...,2]=ZZ; grid('snailbody',Pb,skin,closed=True)","Pb[...,2]=ZZ; SNOB['skin']=grid('snailbody',Pb,skin,closed=True)"),
("((.212,.013,.078,.080,.0042,.0064,.30,.34),(.214,-.013,.078,.074,.0042,.0064,.42,-.30),(.232,.011,.060,.026,.0030,.0036,1.25,.45),(.232,-.011,.060,.026,.0030,.0036,1.30,-.45))","((.212,.013,.076,.092,.0056,.0088,.24,.34),(.214,-.013,.076,.086,.0056,.0088,.46,-.30),(.232,.011,.060,.030,.0038,.0046,1.25,.45),(.232,-.011,.060,.030,.0038,.0046,1.30,-.45))"),
("base=np.array(tb(SNP[0]+x,SNP[1]+y,z)); ob.location=base;","base=np.array(tb(SNP[0]+x,SNP[1]+y,z)); ob.location=base; SNOB.setdefault('base',[]).append(base);"),
("rows=[o_+n_*h_","rows=[o_+n_*h_"),
("grid('dot',np.array(rows),red,closed=True)","SNOB['shell'].append(grid('dot',np.array(rows),red,closed=True))"),
("(.42,-.17,0),(.42,.10,0),(.2,-.2,0))])])\nif LATE: livesnail()","(.48,-.22,0),(.46,.20,0),(.2,-.28,0),(-.30,-.22,0),(-.30,.20,0))])])\n    # candlelight that comes round the corner of the book: it touches the snail, and a little of the wood it sits on\n    def coll(n,obs): c=bpy.data.collections.new(n); [c.objects.link(x) for x in obs]; return c\n    me=[SNOB['skin'],*SNOB['shell'],*[x[0] for x in STK],*[c for x in STK for c in x[0].children]]; cs,cb=coll('snail_only',me),coll('snail_wood',[bpy.data.objects['table']])\n    for nm,at,E_,ang,sz,rc in(('snailkey',(-1.15,.60,.85),SNL[0],34,.05,cs),('snailpool',(-1.15,.60,.85),SNL[1],24,.05,cb)):\n        L_=bpy.data.lights.new(nm,'SPOT'); L_.color=(1.,.60,.27); L_.spot_size=math.radians(ang); L_.spot_blend=1.; L_.shadow_soft_size=sz; q=bpy.data.objects.new(nm,L_); a_=mathutils.Vector(tb(SNP[0]+at[0],SNP[1]+at[1],at[2])); q.location=a_; q.rotation_euler=(mathutils.Vector(tb(SNP[0]+.05,SNP[1],.05))-a_).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(q); q.visible_camera=False; q.light_linking.receiver_collection=rc; q.light_linking.blocker_collection=cs; SNOB.setdefault('lights',[]).append((L_,E_))\nif LATE: import mathutils; SNL=[float(v) for v in os.environ.get('SNL','15,5').split(',')]; livesnail()"),
("        t_=P.get('now',19.); d_=t_-PT.THUD19-.05; hide=0. if d_<0 else min(1.,d_/.10) if d_<.45 else max(0.,1-(d_-.45)/1.1); hide=max(hide,.55*PT.sm(PT.pr(t_,PT.OUTAT+.05,PT.OUTAT+.5)))\n        for ob,big,i in STK: ob.scale=(1-.25*hide,1-.25*hide,1-.80*hide if big else 1-.6*hide); ob.rotation_euler=(.10*math.sin(t_*1.3+i*2.1),.12*math.sin(t_*.9+i*1.3),0)",
"""        t_=P.get('now',19.); q=PT.snail19(t_); setv(SNOB['skin'],SNOB['body'](q)); ex,ey=SNOB['ex'],SNOB['ey']; still=1-.75*PT.sm(PT.pr(t_,PT.THUD19,PT.THUD19+.1))
        for ob in SNOB['shell']: ob.location=tuple(ex*q['body'])
        for (ob,big,i),b0 in zip(STK,SNOB['base']):
            h=q['h2'] if i%2==0 else q['h1']; lk=q['look'] if i==1 else .35*q['look']; ob.location=tuple(b0+ex*(q['head']-.030*q['duck'])-ey*.014*q['look']-np.array([0,0,.022*q['duck']])); w_=.45+.55*h; ob.scale=(w_ if big else 1.,w_ if big else 1.,.12+.88*h if big else .4+.6*h)
            ax=ex*1.; ob.rotation_mode='AXIS_ANGLE'; ob.rotation_axis_angle=(still*.10*math.sin(t_*1.3+i*2.1)+(.62*lk if big else 0.),ax[0],ax[1],ax[2])
        for L_,E_ in SNOB['lights']: L_.energy=E_*P['flame']"""),
("def boxes(P):\n","def boxes(P):\n    ST=straps if not o.snail else []\n    if o.snail: P=dict(P,theta=9.)\n"),
("    for ob in straps: co=np.empty","    for ob in ST: co=np.empty"),
("for v in([np.vstack(V)]+","for v in(([np.vstack(V)] if V else [])+"),
("def shoot(P,dst,f,t=None,box=None):\n","VER=4 if o.snail else 3\ndef shoot(P,dst,f,t=None,box=None):\n"),
("        if not os.path.exists(d): continue\n        z=np.load(d)\n        if 'p' in z.files and int(z['p'])>=3: continue\n","""        if os.path.exists(d): z=np.load(d)
        elif o.snail and all(os.path.exists(os.path.join(o.out,f'{g:05d}.npz')) for g in(f-1,f+1)):          # only the snail moves here: the rest is the mean of the two neighbours
            q=[np.load(os.path.join(o.out,f'{g:05d}.npz')) for g in(f-1,f+1)]; z=dict(rgb=((q[0]['rgb'].astype(np.float32)+q[1]['rgb'])*.5).astype(np.float16),page=((q[0]['page'].astype(np.uint32)+q[1]['page'])//2).astype(np.uint16)); [x.close() for x in q]
        else: continue
        if 'p' in getattr(z,'files',()) and int(z['p'])>=VER: continue
"""),
("np.savez(d+'.tmp.npz',p=np.int8(3),rgb=rgb.astype(np.float16),page=pg); z.close();","np.savez(d+'.tmp.npz',p=np.int8(VER),rgb=rgb.astype(np.float16),page=pg); getattr(z,'close',int)();"),
])
