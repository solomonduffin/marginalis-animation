f='scenes/s11/scene.py'; s=open(f,encoding='utf-8').read()
def cut(a,b,new):
    global s
    i=s.index('\n'+a)+1; j=s.index('\n'+b,i)+1; s=s[:i]+new.strip('\n')+'\n'+s[j:]
def rep(a,b):
    global s
    assert a in s,a[:60]; s=s.replace(a,b)
rep("o=add(vm.TREMBLE({},p) if 0 else {},{}); h0=","h0=")
rep("if a<0 or a>=1.5: return","n=.75*NTH[i]\n    if a<0 or a>=n: return")
rep("order=(2,3,4,5,0,1); m=order[j]; return","m=(2,3,4,5,0,1)[j]\n    if m<2 and (c+1)*.75>=n: return K[5],None,c\n    return")
rep("HAT0=6.375 ","NTH=(2,2,2,3)     # how many handfuls each of them throws\nHAT0=6.375 ")
rep("for c in(0,1):\n            t0,(x0,y0)","for c in range(NTH[i]):\n            t0,(x0,y0)")
cut('BODY=(','def hunt',"BODY=('body','head','earL','earR','legR','legL','tail','eye','spear')\nBLAST=(1.875,3.0)       # the horn rabbit walks backwards and blows into the face of the first carrier")
cut('def hunt','# ------------------------------------------------ gag 3',r'''
def turnk(p,a):
    """paper figure turning round at time a: thin for one pose"""
    return .35 if a<=p<a+.125 else 1.
def hunt(S,t):
    """four rabbits, four tempers. The horn turns round and blows into the first carrier's face; he loses his step and the pole shakes; the one behind looks at us; the last one discovers the Marotte"""
    p=step(t); x=march(p); mv=p<5.75; g=402; z=gz(g); h=262; f=FX(t,1.,shadow=.42,shadow_blur=10,shadow_off=(5,8)); fa={**f,'shadow':.2}; late=p>14.4
    def w(q,rate,amp=1.): return dm.beast_walk(p+q,rate,amp) if mv else dict(head=2*sin(p*2+q*9),earL=5*sin(p*3+q*5),root=(0,0,0))
    bl=BLAST[0]<=p<BLAST[1]; hit=2.<=p<3.; n=int(p*8+1e-6); py0=g-190; bob=-7*abs(sin(2*pi*p*1.25)) if mv else 0
    dip=((14,-6,16,4,12,-4,8,0)[int((p-2.)*8+1e-6)] if hit else 0); py=py0+bob; sw=4.*sin(2*pi*(p-.18)*1.25) if mv else 1.4*sin(p*2); sw+=(9*sin(p*19) if hit else 0); roll=dip*.32+.8*sin(p*5)
    for dx,w_ in((-385,90),(-205,95),(228,95),(392,90),(10,250)): contact(S,x+dx,g+2,w_,16,.42 if dx!=10 else .22,z=z)
    # the last one, with the spear: gloomy, ears down, looks round, there is a stick with a face behind him
    lk=3.75<=p<4.625; q=add(w(.3,1.0,.9) if not lk else dict(head=(-6,2)[n%2] if p<4.25 else 8,earL=48,earR=40),dict(head=7,earL=-26,earR=-20,spear=6)); q['root']=(q.get('root',(0,0,0))[0]-(5 if lk else 0),0,0,turnk(p,3.625)*turnk(p,4.625),1)
    S.rabbit_spear.draw(x-385,g-3,h*.93,t=t,pose=q,face=pick(p,[(0,'angry'),(3.75,'shock'),(4.125,'us'),(4.5,'blink'),(4.625,'angry'),(14.4,'shock')]),flip=lk,z=z,seed=5,**f)
    # carriers: in front a proud one with upright ears, behind a tired one with one ear down
    e=8*sin(p*31); pa=add(w(.0,1.5,1.25),dict(head=-6,earL=52,earR=44)) if not hit else dict(root=(-9 if n%2 else -5,0,0),head=-15+(4 if n%2 else 0),earL=-20+e,earR=-14-e,legL=20*(1 if n%4<2 else -1),legR=-18*(1 if n%4<2 else -1),armR=3)
    if 3.<=p<3.375: pa=dict(root=(3,0,0),head=8,earL=10,earR=4,legL=4,legR=-4)
    fr=pick(p,[(0,'calm'),(3.,'front'),(3.375,'front_blink'),(3.5,'front'),(3.75,'front_happy'),(4.25,'calm'),(9,'front'),(10,'calm'),(14.375,'front_shock'),(14.75,'calm')]); fw=pick(p,[(0,'smug'),(2.,'shock'),(2.25,'blink'),(2.5,'shock'),(2.625,'blink'),(2.875,'shock'),(3.,'angry'),(3.75,'smug'),(14.4,'shock')])
    pb=add(w(.4,1.25,.8),dict(head=5 if fr=='calm' else 0,earL=0 if fr!='calm' else 30,earR=0 if fr!='calm' else -34))
    cr=((S.rabbit_spear,228,pa,fw,6,h*1.04),(S.rabbit,-205,pb,fr,3,h*.98))
    for P_,dx,po,fc,sd,hh_ in cr: P_.draw(x+dx,g,hh_,t=t,pose=po,face=fc,hide=('spear',),z=z,seed=sd,**f)
    # the hunter hangs by hands and feet, his seat the lowest point; the feet come out of the hem of his coat
    k=sin(p*13)*(1 if 1.75<p<3.1 or 3.6<p<4.4 else .15); A=HUNT; pose={**{n_:v for n_,v in A['pose'].items()}}; pose=add(pose,dict(armL=3*k,armR=3*k,legL=-3*k,legR=3*k,head=7*sin(p*3.1)+5*k,torso=2*k))
    hf=pick(p,[(0,'scared'),(2.,'shock'),(3.,'scared'),(3.625,'sad'),(3.75,'blink'),(3.875,'sad'),(4.25,'scared'),(14.4,'shock')]); q=S.vil_pointer; M=q.draw(x+A['x'],py+A['y']+dip*.4,A['h'],t=t,pose=pose,face=hf,rot=A['rot']+sw*.6,z=z,seed=8,**f)
    S.sprite(C+'pole.png',x+8,py+dip*.3,w=580,rot=roll,z=z,**FX(t,1.,shadow=.4,shadow_blur=8,shadow_off=(4,8)))
    for pt,pr in A['ties']: a=q.point(M,pt,*pr); S.sprite(C+'rope.png',a[0],py+dip*.3+(a[0]-x-8)*math.tan(math.radians(roll)),h=44,rot=roll,z=z,**f)
    for P_,dx,po,fc,sd,hh_ in cr: P_.draw(x+dx,g,hh_,t=t,pose=po,face=fc,hide=BODY,z=z,seed=sd,**fa)
    # the horn: small and fat, blows with the whole body
    b=(n%4)<2; po=add(w(.2,1.6,1.2),dm.play(p,'rabbit_horn') if not late else {}); po['root']=(po.get('root',(0,0,0))[0]+(-7 if bl and b else 3 if bl else 0),0,po.get('root',(0,0,0))[2] if mv else 0,turnk(p,BLAST[0])*turnk(p,BLAST[1])*1.08,1.04 if bl and b else 1.)
    if bl: po=add(po,dict(earL=26 if b else -10,earR=20 if b else -12,horn=(0,0,0,1.10 if b else 1.,1.22 if b else 1.)))
    hx,hy=x+(392 if not bl else 408),g+4; S.rabbit_horn.draw(hx,hy,h*.92,t=t,pose=po,face='happy' if not late else 'shock',flip=bl,z=z,seed=4,**f)
    if bl and b and 2.<=p: blast(S,hx-168,hy-216,z)
HUNT=dict(x=150,y=128,h=390,rot=-128,pose=dict(torso=44,head=-6,armL=66,armR=-128,foreR=-4,legL=-6,shinL=-4,legR=4,shinR=0),ties=(('foreR',(60,190)),('shinR',(70,190))))
def blast(S,x,y,z):
    """three short ink strokes in front of the horn, as a penman would draw a noise"""
    def f(c):
        g=skia.Paint(AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap,StrokeWidth=4.4,Color=0xFF2A1612)
        for a in(-34,0,34): r=math.radians(180+a); c.drawLine(44+16*cos(r),16*sin(r),44+(46 if a else 56)*cos(r),(46 if a else 56)*sin(r),g)
    S.draw2d(f,key='blast',w=140,h=120,x=x,y=y,z=z)
''')
rep("(751,-146,58,0,ZT,13.25)]","(751,-146,58,0,ZT,13.125)]")
rep("last=i==len(EYES)-1; ","")
rep("if a<0 or again or (last and .5<=a<1.):","if a<0 or again:")
rep("            if last and .5<=a<1.: lx,ly=(-1,0) if a<.75 else (1,0)\n","")
cut('HOPS=[','# ------------------------------------------------ birds',r'''
HOPS=[(2.625,-1290),(3.125,-1190),(3.625,-1095),(4.125,-1000),(4.625,-900)]            # behind the hunt, on the clock of the gags
WIDE=[(10.5,-540,508),(10.875,-390,508),(11.25,-240,508),(11.625,-85,508),(12.0,60,508),(15.25,60,508),(15.625,26,438),(16.0,-4,374),(16.375,-24,322),(99,-24,322)]   # in the wide shot, on the scene's own clock: she comes, stands, and sets off into the picture towards the tower
def marotte(S,t):
    """The Marotte hops after the hunt. In the wide shot the violet light flares; she stops, turns, sees him on his tower; after the insert she sets off towards him, the only one who does not turn to the sun"""
    p=step(t); R=S.R_; q=step(R); H=300
    if p<2.625: return
    j=0; sq=1.; wide=q>=10.5; g=508; p_=q if wide else p; L=WIDE if wide else [(a,b,508) for a,b in HOPS]+[(5.1,-800,508),(99,-800,508)]; x,g=L[-1][1:]
    for (a,xa,ya),(b,xb,yb) in zip(L,L[1:]):
        if a<=p_<b: u=min(1,(p_-a)/.3) if b<99 else 1; mv=xb!=xa; x=lerp(xa,xb,smooth(u)) if mv else xa; g=lerp(ya,yb,smooth(u)) if mv else ya; j=sin(pi*u) if mv else 0; sq=.86 if (mv and 1<=(p_-a)/.3<1.5) or (not mv and p_-a<.12) else 1.; break
    H*=lerp(1,.60,clamp((508-g)/186)); z=gz(g); lean=9*(j-.3) if j else 0; flip=False; face='worry'; ear=0; up=0; th=1.
    if wide and q>=12.0:      # away from the hunt: what was that light?
        face=pick(q,[(12.,'worry'),(12.125,'us'),(12.25,'blink'),(12.375,'shock'),(12.5,'wonder'),(CUT1,'sad'),(15.,'happy'),(15.125,'delight')]); flip=q>=12.375; th=.45 if 12.25<=q<12.375 else 1.
        if 12.375<=q<CUT0: ear=26; lean=(4,-7,-15,-17,-17,-16,-17)[min(6,int((q-12.375)*8+1e-6))]; up=(10,0,0,0,0,0,0)[min(6,int((q-12.375)*8+1e-6))]
        elif CUT1<=q<15.25: i=int((q-CUT1)*8+1e-6); lean=(-14,8,-10)[min(2,i)]; up=(0,0,16)[min(2,i)]; ear=(10,-14,24)[min(2,i)]; sq=(1.,.88,1.04)[min(2,i)]
        elif q>=15.25: lean=-lean-7
    k=H/300.; f=FX(t,1.,shadow=.42,shadow_blur=9,shadow_off=(5,8)); contact(S,x,g+2,80*k*(1-.4*j),16*k,.5,z=z); S.mar.draw(x,g-(66*j+up)*k,H,t=t,squash=sq,face=face,flip=flip,pose=dict(root=(lean,0,0,th,1),head=lean*.7,crest=-14*j+6-ear*.5,earL=16*j-5-ear*.4,earR=-16*j+5+ear*.4,thread=12*sin(p*7)),z=z,seed=9,**f)
# ------------------------------------------------ the insert: he wants to be seen
def insert(S,R):
    """13.25-14.875. The Fool on his tower, crown on, Compass held up high: look at me! The last house with open eyes looks at him, and shuts them. His face drops."""
    u=R-CUT0; p=step(R); v=step(u); S.camera(8*smooth(u/1.6),0,0,1.+.035*smooth(u/1.6)); S.post.update(vig=.36,vcol=(.34,.26,.34),bloom=.42,paper=.45,sat=1.05,contrast=1.02); cpu=getattr(S,'cpu',0); tx,ty,k=-300,262,.92
    S.sprite(P+'sky_day.png',120,-330,w=2700,z=2600)
    if not cpu:
        if S.w10 is None: S.w10=_mod('s11_w10','scenes/s10/world.py')
        with S.group(keep=True) as g: S.w10.rift(S,-640,-210,560,side=1.)
        S.w10.tear(S,-640,-210,330,R,.85,5,g)
    S.sprite('assets/plates/s02/far3.png',200,200,w=2700,anchor=(.5,0),z=1800,flat=.30,flatcol=(.62,.76,.88)); S.sprite(P+'middle.png',420,640,w=1300,anchor=(.5,1),z=900,flat=.22,flatcol=(.50,.62,.76))
    # the house
    hx,hy,hk=195,-300,1.42; f=dict(shadow=.4,shadow_blur=22,shadow_off=(10,12)); S.sprite(C+'pcity.png',hx,hy,scale=hk,anchor=(0,0),tint=(1.0,.97,.92),sat=1.2,contrast=1.1,z=60,**f)
    for i,(ex,ey,w,ts) in enumerate(((234,252,150,.625),(330,252,150,.75))):
        X,Y=hx+ex*hk,hy+ey*hk; S.points([[X,Y]],[[w*1.25,w*.95]],(.05,.02,.03,.85),z=60)
        if v<ts:
            wd=1.1 if v>=ts-.25 else 1.; S.sprite(C+'eye_white.png',X,Y,w=w*wd,z=60); lx,ly=(-.9,.05) if v<.375 else (-.55,-.6); S.sprite(C+'eye_pup.png',X+lx*w*.15,Y+ly*w*.07,w=w*wd,z=60,glint=.5); S.sprite(C+'eye_lid.png',X,Y+(w*.07 if v>=ts-.125 else 0),w=w*wd,z=60)
        else: n=v<ts+.125; S.sprite(C+'eye_shut.png',X,Y,w=w*(1.26 if n else 1.),sy=.8 if n else 1.,z=60)
    S.sprite(C+'bushB.png',330,640,w=420,anchor=(.5,1),z=30,tint=(.72,.78,.70),shadow=.3); S.sprite(C+'bushA.png',820,650,w=520,anchor=(.5,1),z=30,tint=(.72,.78,.70),shadow=.3)
    # him
    if v<.875: n=int(v*8+1e-6); w=(0,16,-6,16,-4,6,2)[n]; ps=dict(root=(3 if n%2 else 0,0,-10 if n in(1,3) else 0),torso=2,head=-6 if n<5 else -2,armR=-112+w,foreR=-30+w*.7,h_compass=18-w,armL=34+w*.5,foreL=22,crest=-8); fc='delight' if n<5 else 'happy' if n<6 else 'blank'
    if .75<=v<.875: ps.update(head=0,torso=0); fc='shock'
    if v>=.875: n=int((v-.875)*8+1e-6); a=(.45,.9,1.06,1.,1.,1.)[min(n,5)]; ps=dict(root=(2*a,0,0),torso=5*a,head=13*a,crest=24*a,armR=lerp(-112,-14,a),foreR=lerp(-30,-12,a),h_compass=lerp(18,64,a),armL=lerp(34,9,a),foreL=lerp(22,4,a)); fc='worry' if n<1 else 'sad'
    ll=dict(shadow=.4,shadow_blur=11,shadow_off=(6,10),rim=.35)
    ftower(S,R,tx,ty,k,0,dict(shadow=.42,shadow_blur=20,shadow_off=(14,18)),ll,add(dangle(R,1.2 if v<.875 else .4,1.5),ps),fc,True,hf=1.16,back='tower_back',front='tower_front',d='assets/cut/s10/',parts_fx=dict(crown=dict(glint=.5)),swap={'eyes':'down'} if v>=1.25 else None)
    S.sprite('assets/plates/s02/near_branch.png',1000+4*sin(R*.7),-690,w=560,anchor=(.05,0),flip=True,rot=-3,screen=True,sharp=1.6,flat=.40,flatcol=(.03,.025,.035))
''')
cut('def shell(S,t):','def draw(S,t):',r'''
VSH=1400.      # the contract with s10: the spiral centre slides left in a straight line, x=-VSH*t, and never stops
def shell(S,R):
    if VSH*R<3300: dm.shell_fill(S,3600,x=-VSH*R,screen=True,shadow=.55 if R>.01 else 0,shadow_blur=40,shadow_off=(34,20))
''')
i=s.index('\ndef draw(S,t):')+1
s=s[:i]+'''def draw(S,t):
    S.R_=R=t
    if CUT0<=R<CUT1: insert(S,R); return
    t=TT(R); S.T_=t; x,y,zm=cam(t); S.camera(x,y,0,zm); v=ramp(R,.05,1.2); d=dusk(t); S.post.update(vig=.34*v,vcol=(.34,.26,.34),bloom=.42,paper=.45,sat=1.05,contrast=1.02)
    back(S,t); birds(S,t); middle(S,t); castle(S,t); town(S,t); eyes(S,t); ground(S,t); missiles(S,t)
    far=wide_far(R)
    if far: marotte(S,t)
    sitting(S,t); hunt(S,t); near(S,t)
    if not far: marotte(S,t)
    spot(S,t); shell(S,R)
def wide_far(R): return R>=15.75      # she is behind the others now
'''
open(f,'w',encoding='utf-8').write(s)
