"""Figures of s28 painted new or painted over in their own size -> assets/cut/s28: sow_0..3 (the painted pig of s23, four times as large, nearer in front), sowhead_0,1 (she comes straight at us), tool_*_0,1 (the tools of the yard with an eye and legs), divarm.png, fist.png
 python scenes/s28/bake_fig.py [sow head tool arm]"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from paint import *; from PIL import Image
C='assets/cut/s28/'; what=sys.argv[1:] or 'sow head tool arm'.split(); RIM=(3,(.80,.70,.52))
rd=lambda f:np.asarray(Image.open(f).convert('RGBA')).astype(np.float32)/255
def up(f,k,g=1.15,pad=20):
    a=rd(f); a[...,:3]*=a[...,3:]; a=np.pad(a,((pad,pad),(pad,pad),(0,0))); b=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); al=np.clip((b[...,3]-.35)/.3,0,1); al=cv2.GaussianBlur(al,(0,0),1.2); rgb=np.clip(b[...,:3]/np.maximum(b[...,3:],.05),0,1); q=cv2.GaussianBlur(rgb,(0,0),k*.8); return np.clip((rgb+(rgb-q)*.9)*g,0,1).astype(np.float32),al
def eye(c,x,y,a,b,px=0,py=0,ro=0,lid=0,iris=(.42,.30,.16)):
    R=lambda q:[(x+(u*a)*math.cos(ro)-(w*b)*math.sin(ro),y+(u*a)*math.sin(ro)+(w*b)*math.cos(ro)) for u,w in q]; F=[(-1.1,.1),(-.6,-.75),(.05,-1),(.7,-.7),(1.1,.05),(.6,.8),(0,1),(-.65,.8)]; poly(c,R([(u*1.25,w*1.3) for u,w in F]),(.30,.13,.09),.6,True,a*.12); E=poly(c,R(F),(.93,.88,.76),1.); c.save(); c.clipPath(E,doAntiAlias=True)
    for r,k in((.60,(.10,.06,.04)),(.52,iris),(.27,(.03,.02,.02))): c.drawCircle(x+px*a*.45,y+py*b*.45,r*b,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*k,1)))
    c.drawCircle(x+px*a*.45-b*.2,y+py*b*.45-b*.22,b*.15,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(1,1,.95,1)))
    if lid: poly(c,R([(-1.4,-1.4),(1.4,-1.4),(1.3,-1+2*lid),(0,-.85+2*lid),(-1.3,-1+2*lid)]),(.62,.40,.26),1.)
    c.restore(); q=R(F); ink(c,q+[q[0]],max(2.,a*.13),ends=(.02,.02))
if 'sow' in what:
    for i in range(4):
        im,al=up(f'assets/cut/s23/live/pigC_t{i}.png',4,1.12); h,w=al.shape; Y,X=np.mgrid[0:h,0:w].astype(np.float32)          # nearer in front: the head end grows, the tail end shrinks towards the line of the feet
        f=lambda u:.62+.76*u; W2,H2=w,int(h*1.45); Yo,Xo=np.mgrid[0:H2,0:W2].astype(np.float32); u=Xo/W2; us=u**.78; k=f(u); gy=(H2-40-(1-u)*150); my=(Yo-gy)/k+(h-30); mx=us*w; q=cv2.remap(np.dstack([im*al[...,None],al]),mx.astype(np.float32),my.astype(np.float32),cv2.INTER_CUBIC); al=np.clip(q[...,3],0,1); im=np.clip(q[...,:3]/np.maximum(q[...,3:],.02),0,1); l=im.mean(-1,keepdims=True); im=np.clip((l+(im-l)*1.5)*np.array([1.12,.98,.84]),0,1); low=np.clip((Yo-gy+330)/330,0,1)[...,None]; im=im*(1-.42*low**1.6)
        im=strokes(im.astype(np.float32),al,field(im,3.,16.),[(7,6,34,.40,2,.06,0),(6,2.,26,.45,1.5,.03,.28)],i); a,c,s=canvas(W2,H2); np.save(C+'_sow.npy',al) if 0 else None
        m=(al>.5).astype(np.uint8); cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
        for z in cs:
            if len(z)<200: continue
            z=z[:,0][::14]; [ink(c,z[j:j+9],6.,(.16,.08,.05),.9,j,(.15,.15),6) for j in range(0,len(z)-8,8)]
        eye(c,1186,905,30,25,.2,-.2,.3); ink(c,[(1140,868),(1180,850),(1225,868)],9,al=.8); im=on(im,a,s); J=save(C+f'sow_{i}.png',im,al,(3,(.62,.48,.32))); print(i,J)
if 'head' in what:
    W,H=1700,1700
    for fr in(0,1):
        j=30*fr; EL=[(520,430),(400,330),(230,330),(90,440-j),(20,640-j*3),(60,770-j*4),(190,740-j*3),(340,700-j),(470,650)]; ER=[(1700-x,y) for x,y in EL]
        SK=[(420,540),(520,360),(690,270),(850,250),(1010,270),(1180,360),(1280,540),(1330,740),(1360,920),(1320,1110),(1230,1290+j),(1050,1450+j),(850,1490+j),(650,1450+j),(470,1290+j),(380,1110),(340,920),(370,740)]
        MO=[(720,1130),(980,1130),(1085,1220),(1112,1330+j),(1060,1395+j),(960,1372+j),(850,1362+j),(740,1372+j),(640,1395+j),(588,1330+j),(615,1220)]
        SN=[(560,860),(600,760),(720,700),(850,690),(980,700),(1100,760),(1140,860),(1130,1000),(1060,1110),(940,1160),(850,1168),(760,1160),(640,1110),(570,1000)]; PS=[(9,10,56,.45,3,.07,0),(8,4,40,.45,2,.06,0),(8,2.2,36,.55,2,.03,.36)]
        b=np.zeros((H,W,3),np.float32)+np.array([.40,.25,.14],np.float32); a,c,s=canvas(W,H)
        for sd,q in((-1,EL),(1,ER)): poly(c,q,(.46,.28,.16),1.); poly(c,[(850+(x-850)*.95+sd*4,y*.88+72) for x,y in q],(.76,.42,.33),.8,True,24); poly(c,[(850+sd*430,520),(850+sd*330,450),(850+sd*340,700)],(.20,.10,.07),.8,True,30)
        b=on(b,a,s); A1=np.maximum(mask(W,H,EL,1.4),mask(W,H,ER,1.4)); b=strokes(b.astype(np.float32),cv2.dilate(A1,np.ones((9,9))),field(b,4.,34.),PS,fr+5); a,c,s=canvas(W,H); [ink(c,q+[q[0]],10,ends=(.02,.02)) for q in(EL,ER)]
        for sd in(-1,1):
            for k in range(6): ink(c,[(850+sd*(420+k*30),560+k*8),(850+sd*(560+k*28),500+k*34-j),(850+sd*(720+k*8),560+k*34-j*2)],3.4,(.42,.14,.11),.7,k)
        b=on(b,a,s); K=mask(W,H,SK,1.4); d=np.zeros((H,W,3),np.float32)+np.array([.60,.40,.22],np.float32); a,c,s=canvas(W,H)
        poly(c,SK,(.66,.45,.25),1.); poly(c,[(500,480),(700,310),(900,290),(1000,420),(900,600),(700,640),(520,640)],(.90,.68,.40),.75,True,70); poly(c,[(1250,560),(1360,900),(1280,1250),(1100,1400),(1130,1000),(1140,700)],(.33,.18,.11),.65,True,70); poly(c,[(380,900),(480,800),(560,980),(560,1180),(440,1120)],(.86,.60,.38),.6,True,50); poly(c,[(400,1200),(600,1440),(850,1500),(1100,1440),(1300,1200),(1250,1500),(500,1500)],(.26,.14,.09),.6,True,50)
        poly(c,[(850+(x-850)*1.10,1240+(y-1240)*1.10) for x,y in MO],(.36,.19,.12),.7,True,20); poly(c,MO,(.11,.035,.04),1.); poly(c,[(700,1372+j),(730,1270+j),(800,1225+j),(850,1240+j),(900,1225+j),(970,1270+j),(1000,1372+j),(960,1430+j*2),(850,1470+j*2),(740,1430+j*2)],(.80,.27,.26),1.,True,3); poly(c,[(760,1350),(780,1280),(820,1255),(835,1400),(790,1430)],(.95,.50,.44),.6,True,14)
        poly(c,[(850+(x-850)*1.16,930+(y-930)*1.18) for x,y in SN],(.40,.22,.14),.7,True,40); poly(c,SN,(.80,.52,.40),1.); poly(c,[(620,850),(720,750),(860,735),(930,790),(800,860),(680,960),(620,960)],(.98,.78,.64),.75,True,40); poly(c,[(1130,880),(1110,1040),(960,1140),(850,1150),(980,1040),(1060,900)],(.52,.28,.22),.7,True,40)
        for sd in(-1,1): x=850+sd*135; poly(c,[(x-78,930),(x-50,850),(x+14,838),(x+72,880),(x+80,980),(x+36,1050),(x-34,1050),(x-74,1000)],(.42,.18,.15),.8,True,14); poly(c,[(x-58,935),(x-36,875),(x+10,862),(x+54,898),(x+60,972),(x+26,1026),(x-26,1026),(x-55,990)],(.07,.02,.03),1.,True,4)
        d=on(d,a,s); d=strokes(d.astype(np.float32),cv2.dilate(K,np.ones((9,9))),field(d,4.,34.),PS,fr); a,c,s=canvas(W,H)
        for q in(SK,SN): ink(c,q+[q[0]],9,ends=(.02,.02))
        ink(c,MO[1:]+[MO[0]],8,ends=(.02,.02)); ink(c,[(850,1260+j),(846,1340+j),(850,1430+j)],5,(.45,.10,.10),.8)
        for i,(x,w,h,up_) in enumerate([(650,42,60,1),(1050,46,64,1),(700,44,48,-1),(1000,48,52,-1)]): y0=(1385+j) if up_>0 else 1168; q=[(x-w/2,y0),(x-w*.4,y0-h*up_),(x+w*.3,y0-h*1.05*up_),(x+w/2,y0)]; poly(c,q,(.86,.74,.50),1.); ink(c,q,4.5)
        for k in range(7): e=k*22; ink(c,[(660+e*.4,690-e),(850,650-e*1.12),(1040-e*.4,690-e)],5,al=.6-.05*k,seed=k)
        for sd,x in((-1,590),(1,1110)): eye(c,x,555,100,94,-sd*.25,.15,sd*.16); ink(c,[(x-sd*110,405-0),(x,415),(x+sd*130,500)],13,al=.75); ink(c,[(x-95,690),(x,715),(x+100,685)],6,al=.6); ink(c,[(x-70,728),(x,742),(x+75,722)],4,al=.5)
        r=np.random.RandomState(9)
        for k in range(620):
            t=r.uniform(0,6.28); x,y=850+r.uniform(0,510)*math.cos(t),860+r.uniform(0,610)*math.sin(t)
            if (x-850)**2/330**2+(y-940)**2/270**2<1 or y>1150 and abs(x-850)<300 or (abs(x-590)<140 or abs(x-1110)<140) and abs(y-555)<140: continue
            e=(x-850)/520; l=r.uniform(26,54); g=k%3; ink(c,[(x,y),(x+e*l*.5,y+(.4+.4*(y>800))*l-(y<420)*l),(x+e*l,y+(y>420)*l-(y<=420)*l)],3.4 if g else 3.,(.24,.13,.08) if g else (.97,.82,.50),.75,k)
        d=on(d,a,s); k_=K[...,None]; b=b*(1-k_)+d*k_; A=np.maximum(A1,K); a,c,s=canvas(W,H)
        for k in range(22): x=580+k*26; z=math.sin(k/21*3.14); ink(c,[(x,330-60*z),(x+(k-10)*3,235-60*z),(x+(k-10)*9,150-70*z+8*(k%3))],8,(.20,.11,.07),.95,k)
        b=on(b,a,s); A=np.maximum(A,get(a,s)[1][...,0]); print(save(C+f'sowhead_{fr}.png',b,A,(5,(.62,.48,.32))))
def legs(c,x,y,w,fr,col=(.72,.50,.38)):
    """two thin legs under a thing; fr 0,1: the step"""
    for sd in(-1,1):
        up_=(sd>0)==(fr==0); hx=x+sd*w*.22; kx,ky=(hx+22,y+34) if up_ else (hx+2,y+44); fx,fy=(hx-6,y+66) if up_ else (hx-4+0,y+92)
        ink(c,[(hx,y-6),(kx,ky),(fx,fy)],17,(.16,.08,.06),1,ends=(.01,.01)); ink(c,[(hx,y-6),(kx,ky),(fx,fy)],11,col,1,ends=(.01,.01)); ink(c,[(fx-6,fy),(fx+14,fy+3),(fx+30,fy+2)],15,(.16,.08,.06),1,ends=(.05,.2)); ink(c,[(fx-5,fy),(fx+13,fy+2),(fx+27,fy+1)],9,col,1,ends=(.05,.2))
if 'tool' in what:
    W,H=460,620
    def out(n,fr,fn,ly,lw,ex,ey,ea,**k):
        a,c,s=canvas(W,H); legs(c,W/2,ly,lw,fr); b,al=get(a,s); im,A=fn(); im=im*A[...,None]; al=al[...,0]; q=b*al[...,None]*(1-A[...,None])+im; al=np.maximum(al,A); q=q/np.maximum(al,1e-3)[...,None]; a,c,s=canvas(W,H); eye(c,ex,ey,ea,ea*.72,**k); q=on(q,a,s); al=np.maximum(al,get(a,s)[1][...,0]); save(C+f'tool_{n}_{fr}.png',q,al,(3,(.72,.60,.42)))
    def put(f,k,x,y,ro=0,g=1.2):
        def fn():
            im,al=up(f,k,g,14); h,w=al.shape; im=strokes(im,al,field(im,2.,9.),[(5,3,20,.4,1,.05,0),(5,1.6,16,.4,1,.03,.3)],1); t=math.radians(ro); M=np.array([[math.cos(t),-math.sin(t),0],[math.sin(t),math.cos(t),0]],np.float32); M[:,2]=[x-M[0,0]*w/2-M[0,1]*h/2,y-M[1,0]*w/2-M[1,1]*h/2]; q=cv2.warpAffine(np.dstack([im*al[...,None],al]).astype(np.float32),M,(W,H)); return q[...,:3]/np.maximum(q[...,3:],1e-3),q[...,3]
        return fn
    def pole(y0,y1,x=W/2):
        a,c,s=canvas(W,H); ink(c,[(x,y0),(x+5,(y0+y1)/2),(x,y1)],22,(.15,.09,.06),1,ends=(.01,.01)); ink(c,[(x,y0),(x+5,(y0+y1)/2),(x,y1)],15,(.56,.42,.26),1,ends=(.01,.01))
        for k in range(8): ink(c,[(x-4+k,y0+20+k*22),(x-1+k*.6,y0+60+k*24),(x-3+k*.6,y0+90+k*25)],1.6,(.30,.20,.12),.8,k)
        b,al=get(a,s); return b,al[...,0]
    def both(f,g):
        def fn(): (a,A),(b,B)=f(),g(); q=a*A[...,None]*(1-B[...,None])+b*B[...,None]; al=np.maximum(A,B); return q/np.maximum(al,1e-3)[...,None],al
        return fn
    def sheaf():
        a,c,s=canvas(W,H); r=np.random.RandomState(3); poly(c,[(150,120),(230,90),(310,120),(262,300),(300,480),(230,500),(160,480),(198,300)],(.52,.38,.16),1.)
        for k in range(190): u=r.uniform(-1,1); x=230+u*30; g=((.90,.74,.38),(.70,.52,.22),(.42,.28,.12),(.97,.86,.55))[k%4]; ink(c,[(230+u*76+r.uniform(-10,10),484+r.uniform(-14,14)),(x,300),(230+u*96+r.uniform(-14,14),96+r.uniform(-40,30))],4.,g,.95,k)
        for y in(288,300,312): ink(c,[(186,y),(230,y+9),(274,y)],9,(.40,.22,.10),1,ends=(.02,.02))
        b,al=get(a,s); return b,al[...,0]
    def basket():
        a,c,s=canvas(W,H); r=np.random.RandomState(2); ink(c,[(120,240),(130,90),(230,30),(330,90),(340,240)],20,(.20,.12,.07),1,ends=(.01,.01)); ink(c,[(120,240),(130,90),(230,30),(330,90),(340,240)],12,(.62,.44,.24),1,ends=(.01,.01)); poly(c,[(84,226),(376,226),(346,470),(114,470)],(.30,.19,.11),1.,False); poly(c,[(84,226),(230,204),(376,226),(230,252)],(.12,.07,.05),1.)
        for j in range(12):
            y=244+j*19.5; w=146-j*2.6
            for k in range(11): x=230-w+k*2*w/11; up_=(k+j)%2; g=((.74,.55,.31),(.62,.44,.23),(.84,.66,.40))[r.randint(3)]; ink(c,[(x-3,y+(4 if up_ else 9)),(x+w/11,y+(0 if up_ else 11)),(x+2*w/11+3,y+(4 if up_ else 9))],16,g,1,k,(.12,.12)); ink(c,[(x-3,y+(12 if up_ else 17)),(x+w/11,y+(8 if up_ else 19)),(x+2*w/11+3,y+(12 if up_ else 17))],2.4,(.18,.10,.06),.9,k)
        for y in(222,232): ink(c,[(80,y),(230,y+26),(380,y)],11,(.70,.50,.28),1,ends=(.02,.02)); ink(c,[(80,y+6),(230,y+32),(380,y+6)],3,(.2,.11,.06),.9,ends=(.02,.02))
        b,al=get(a,s); return b,al[...,0]
    def stool():
        a,c,s=canvas(W,H)
        for x,d in((150,-26),(200,-6),(262,8),(312,28)): ink(c,[(x,330),(x+d,480)],24,(.14,.08,.06),1,ends=(.01,.01)); ink(c,[(x,330),(x+d,478)],16,(.50,.35,.22),1,ends=(.01,.01))
        poly(c,[(120,300),(230,262),(340,300),(330,352),(230,372),(130,352)],(.52,.37,.23),1.); poly(c,[(124,298),(230,264),(336,298),(230,334)],(.74,.56,.36),1.)
        for k in range(16): ink(c,[(140+k*5,300-k*1.5),(220+k*3,292+k*2),(300+k*1.5,300+k)],2,(.36,.22,.13),.7,k)
        q=[(120,300),(230,262),(340,300),(330,352),(230,372),(130,352)]; ink(c,q+[q[0]],7,ends=(.02,.02)); b,al=get(a,s); return b,al[...,0]
    for fr in(0,1):
        out('basket',fr,basket,470,150,230,345,46); out('shovel',fr,both(lambda:pole(190,500),put('assets/cut/s23/red_beater.png',1.7,230,130,-150)),490,60,232,135,40); out('rake',fr,both(lambda:pole(170,500),put('assets/cut/s23/blue_beater.png',1.7,230,120,28)),490,60,232,238,34); out('sheaf',fr,sheaf,484,120,230,190,44); out('stool',fr,stool,372,0,230,316,36) if 0 else None
    import glob; print(len(glob.glob(C+'tool_*')))
if 'arm' in what:
    W,H=320,900; a,c,s=canvas(W,H); poly(c,[(90,40),(170,20),(235,60),(232,220),(205,380),(196,520),(186,640),(140,645),(118,520),(100,380),(84,210)],(.17,.15,.16),1.); poly(c,[(110,80),(160,60),(170,220),(150,400),(128,380),(112,220)],(.34,.30,.31),.7,True,16); b,al=get(a,s); al=al[...,0]; b=strokes((b*al[...,None]+(1-al[...,None])*.17).astype(np.float32),al,np.full((H,W),math.pi/2,np.float32),[(7,3.4,34,.5,2,.12,0),(6,1.8,24,.6,1,.05,.5)],2); a,c,s=canvas(W,H)
    for y,w in((250,66),(278,64),(590,42),(612,41)): poly(c,[(158-w,y-9),(158,y+4),(158+w+4,y-9),(158+w+4,y+9),(158,y+22),(158-w,y+9)],(.80,.58,.20),1.); ink(c,[(158-w,y-9),(158,y+4),(158+w+4,y-9)],3); ink(c,[(158-w,y+9),(158,y+22),(158+w+4,y+9)],4); ink(c,[(158-w*.6,y-2),(158-10,y+6)],4,(1,.88,.52),.9)
    q=[(108,640),(150,628),(206,640),(226,690),(222,750),(180,782),(128,776),(98,730)]; poly(c,q,(.18,.155,.16),1.); poly(c,[(120,660),(160,648),(190,670),(150,700)],(.40,.36,.36),.8,True,9)
    for k in range(4): x=112+k*27; f=[(x,690),(x+13,678),(x+27,690),(x+27,748),(x+13,764),(x+1,750)]; poly(c,f,(.22,.19,.20),1.); ink(c,f+[f[0]],4,ends=(.02,.02)); g=[(x+4,752),(x+13,744),(x+23,752),(x+13,790)]; poly(c,g,(.78,.66,.42),1.); ink(c,g+[g[0]],3,ends=(.02,.02))
    A=np.maximum(al,get(a,s)[1][...,0]); b=on(b,a,s); print(save(C+'divarm.png',b,np.clip(A,0,1),(4,(.62,.48,.40))))
