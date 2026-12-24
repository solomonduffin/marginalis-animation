"""one-time edit of bake_folk.py for round 3"""
import re
f='scenes/s08/bake_folk.py'; s=open(f,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:80]; s=s.replace(a,b) if n==0 else s.replace(a,b,n)
# thinner, darker vellum edge
rep("def edge(c,r=2.4,col=(.60,.47,.33)):","def edge(c,r=2.4,col=(.44,.32,.21)):")
# gold keeps the brush strokes and the cracks of real leaf
rep("v=cv2.GaussianBlur(v.astype(np.float32),(0,0),max(.6,H*.0007));","v+=np.clip((L-nb(L,H*.005))*1.5,-.22,.16); v=cv2.GaussianBlur(v.astype(np.float32),(0,0),max(.6,H*.0007));")
rep("G*=(.90+.10*np.clip(lf,.4,1.6))[...,None]","G*=(.74+.26*np.clip(lf,.35,1.5))[...,None]")
# the fool's caps
rep("def person(n,name,pose,stand,H=800,order=True,**kw):",'''CAPS=[]
def caps():
    """three caps of the king's own striped cloth, two horns with bells and a fur band; the same livery, never the same fall. pivot (260,330) on a 520x380 sheet"""
    raw=load(FOOL+'robe.png'); red=np.ascontiguousarray(raw[330:1330,235:560]); fur=np.ascontiguousarray(raw[2150:2300,260:470]); l=lum(red[...,:3].astype(np.float32))/255; l=np.clip((l-l.mean())*1.5+.60,0,1); och=np.ascontiguousarray(np.dstack([(np.stack([l*235,l*170,l*62],-1)).astype(np.uint8),red[...,3]])); blk=np.ascontiguousarray(np.dstack([(np.stack([l*92,l*50,l*48],-1)).astype(np.uint8),red[...,3]])); rng=np.random.default_rng(4)
    def horn(C,P,w,tx): t,e,an=tube(520,380,P,w,tx,ink=(.13,.05,.04),st=5.,vs=1.3); C.over(t,.45,bl=5,off=(2,4)); return e,an
    for L_,R_,ta,tb in ((((232,300),(150,40),(40,196)),((292,300),(372,70),(470,222)),red,och),(((236,300),(120,90),(66,250)),((286,300),(350,-10),(462,150)),och,red),(((230,300),(190,-40),(62,120)),((290,300),(420,110),(440,262)),red,blk)):
        C=Cv(520,380); ends=[horn(C,R_,[150,128,74,30],tb),horn(C,L_,[150,132,78,30],ta)]
        for (x,y),an in ends:
            buf=np.zeros((380,520,4),np.uint8); sf=skia.Surface(buf,colorType=skia.kRGBA_8888_ColorType); c=sf.getCanvas(); P=lambda col,st=None:skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*col),**({} if st is None else dict(Style=skia.Paint.kStroke_Style,StrokeWidth=st,StrokeCap=skia.Paint.kRound_Cap))); y+=12; c.drawCircle(x,y,22,P((.80,.55,.16,1))); c.drawCircle(x-6,y-7,8,P((.98,.84,.46,1))); c.drawArc(skia.Rect.MakeLTRB(x-20,y-20,x+20,y+20),20,120,False,P((.45,.24,.06,1),5)); c.drawCircle(x,y,22,P((.13,.05,.04,1),5)); c.drawLine(x-11,y+5,x+11,y+5,P((.13,.05,.04,1),4.5)); c.drawCircle(x,y+11,3.5,P((.13,.05,.04,1))); sf.flushAndSubmit(); C.over(buf.astype(np.float32)/255,.35,bl=4,off=(1,3))
        b,_,_=tube(520,380,((140,318),(260,372),(380,318)),[40,54,40],fur,ink=(.16,.08,.06),st=5.,vs=1.4); C.over(b,.5,bl=6,off=(0,5)); CAPS.append(C.c.copy())
def person(n,name,pose,stand,H=800,order=True,**kw):''')
rep("        img=part(P,q.get('faces',{}).get('order',q['img']),col); k=math.hypot(M[m][0,0],M[m][1,0]); w=C.warp(img,M[m],k); C.over(","        D=M[m]; k=math.hypot(D[0,0],D[1,0]); img=part(P,q.get('faces',{}).get('order',q['img']),col,24 if m[:4]=='shin' else 17) if m!='order_hat' else CAPS[FOLK_I(n)%3]; D=D if m!='order_hat' else D@mat(*q['pivot'],-q.get('rest',0)*.45+HATR.get(n,0),HATS*(-1 if FOLK_I(n)%2 else 1),HATS,260,330-HATY); k=k if m!='order_hat' else k*HATS; w=C.warp(img,D,k); C.over(")
rep("FOLK='vil_overseer","HATS,HATY=.86,-4.; HATR={}; FOLK_I=lambda n:(FOLK+TR).index(n)\nFOLK='vil_overseer")
rep("def crowd():\n","def crowd():\n    caps()\n")
rep("jobs.append((n,n+'_t',{**pose,'head':-13,'torso':-3},None))","jobs.append((n,n+'_t',{**pose,'head':-13,'torso':-3},None)); up=P.rig.get('up',{}); jobs.append((n,n+'_f',{**pose,**{k:v*(.42 if k.startswith('arm') else .7) for k,v in up.items()},'torso':-9,'head':-8},None)); jobs.append((n,n+'_d',{**pose,'head':15,'torso':4},None))")
# ---- the man in blue: the coat bends as cloth bends
rep("    hm=np.zeros(A.shape[:2],np.uint8);",'''    tu=np.ascontiguousarray((np.clip(tf,0,1)*255).round().astype(np.uint8)); Y0,Y1=860.,470.
    def coat(M,bend):
        """the whole coat on one curve: straight below Y0, turned by bend above Y1. returns the picture and the matrix of the chest"""
        ys=np.concatenate([np.arange(0,Y1,60.),np.arange(Y1,Y0,13.),np.arange(Y0,hh+59,60.)]); xs=np.linspace(0,ww,15); yy=np.linspace(Y0,Y1,200); th=math.radians(bend)*ss(Y0,Y1,yy); st=(Y0-Y1)/199; px=PIV[0]+np.concatenate([[0],np.cumsum(np.sin(th[1:])*st)]); py=Y0-np.concatenate([[0],np.cumsum(np.cos(th[1:])*st)]); c=mat(float(px[-1]),float(py[-1]),bend,1,1,PIV[0],Y1); V=[]; T_=[]
        for y_ in ys:
            for x_ in xs:
                if y_>=Y0: v=np.array([x_,y_,1.])
                elif y_<=Y1: v=c@np.array([x_,y_,1.])
                else: a=float(np.interp(Y0-y_,Y0-yy,th)); v=np.array([np.interp(Y0-y_,Y0-yy,px)+(x_-PIV[0])*math.cos(a),np.interp(Y0-y_,Y0-yy,py)+(x_-PIV[0])*math.sin(a),1.])
                v=M@v; V.append(skia.Point(float(v[0]),float(v[1]))); T_.append(skia.Point(float(x_),float(y_)))
        n=len(xs); ix=[]; [ix.extend([j*n+i,j*n+i+1,(j+1)*n+i,(j+1)*n+i,j*n+i+1,(j+1)*n+i+1]) for j in range(len(ys)-1) for i in range(n-1)]; buf=np.zeros((H_,W_,4),np.uint8); s_=skia.Surface(buf,colorType=skia.kRGBA_8888_ColorType); im=skia.Image.fromarray(tu,colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kPremul_AlphaType) if False else skia.Image.fromarray(tu,colorType=skia.kRGBA_8888_ColorType); s_.getCanvas().drawVertices(skia.Vertices(skia.Vertices.kTriangles_VertexMode,V,T_,[skia.ColorWHITE]*len(V),ix),skia.Paint(Shader=im.makeShader(skia.TileMode.kDecal,skia.TileMode.kDecal,skia.SamplingOptions(skia.FilterMode.kLinear)),AntiAlias=True),skia.BlendMode.kModulate); s_.flushAndSubmit(); return buf.astype(np.float32)/255,M@c
    # the outstretched arm gets a hand that closes: the fist of his other arm, turned into the wrist
    hd0=np.zeros(A.shape[:2],np.uint8); cv2.fillPoly(hd0,[np.array([(0,300),(40,236),(84,228),(132,300),(128,322),(80,433),(0,433)])],255); ag=(af*(1-cv2.GaussianBlur(hd0.astype(np.float32)/255,(0,0),1.5))[...,None]); fw=cv2.warpAffine(fs,mat(104,266,-68,1.02,1.02,116,82)[:2],(A.shape[1],A.shape[0]),flags=cv2.INTER_CUBIC); ag=(ag*(1-fw[...,3:])+fw)[:,::-1].copy(); fw=fw[:,::-1].copy()
    hm=np.zeros(A.shape[:2],np.uint8);''')
rep("W_,H_=2200,1950; OX,OY=1000.,1790.","W_,H_=2300,1950; OX,OY=1000.,1790.")
# order of definitions: W_,H_ and K are needed inside coat only when called
rep("face='down',lL=0","face='down',el=0,grip=False,lL=0")
rep("q(sk,r,.55); c=r@mat(*PIV,bend,1,1,*PIV); \n        if armF is not None and armF<-1000: pass\n        w=C.warp(ch,c,K); C.over(w,.10);","w,c=coat(r,bend); C.over(w,.5);")
rep("fm=c@mat(588,483,foreR,1,1,94,236); q(au,c@mat(548,236,14+foreR*.5,.86,.92,A.shape[1]-261,58),.40)","ea=math.radians(el); ex,ey=548+40*math.cos(ea)-247*math.sin(ea),236+40*math.sin(ea)+247*math.cos(ea); fm=c@mat(ex,ey,foreR,1,1,94,236); q(au,c@mat(548,236,14+foreR*(.5 if el==0 else .12)+el,.86,.92,A.shape[1]-261,58),.40)")
rep("q(ar,fa,.42)","q(ag if grip else ar,fa,.42)")
rep("pts['hand']=P2(fa,A.shape[1]-58,352); O.over(O.warp(hf,fa,K),0)","pts['hand']=P2(fa,A.shape[1]-1-78,318) if grip else P2(fa,A.shape[1]-58,352); O.over(O.warp(fw if grip else hf,fa,K),0)")
rep("if kind in('look','dread','last'): cv2","if kind in('look','dread','last','lift'): cv2")
rep("'last':(6,2)}[kind]","'last':(6,2),'lift':(6.5,-2.5)}[kind]"); rep("'last':.95}[kind]","'last':.95,'lift':1.08}[kind]"); rep("for k in('shut','look','dread','last')","for k in('shut','look','dread','last','lift')")
rep("('grip',dict(bend=45,dy=180,head=10,armL=34,armF=-11,","('grip',dict(bend=45,dy=180,head=4,armL=34,armF=-11,grip=True,"); rep("('tug',dict(bend=36,dy=150,head=0,armL=44,armF=-6,","('tug',dict(bend=34,dy=150,head=-4,armL=44,armF=-6,grip=True,"); rep("('free',dict(bend=17,dy=60,head=4,armL=20,armF=-52,","('free',dict(bend=15,dy=60,head=0,armL=20,armF=-52,grip=True,")
rep("('pick',dict(bend=42,dy=178,head=6,","('pick',dict(bend=42,dy=178,head=0,")
rep("      ('turn',dict(bend=8","""      ('sq',dict(bend=17,dy=62,head=2,armL=26,foreR=6,face='dread',g=True,lL=-4,lR=4)),('hv1',dict(bend=-9,rot=-7,dy=-22,dx=-6,head=-8,armL=62,foreR=2,face='shut',g=True,lL=-6,lR=-3)),('hv2',dict(bend=-7,rot=-9,dy=-16,dx=-14,head=-6,armL=70,foreR=4,face='shut',g=True,lL=-8,lR=-4)),
      ('lift1',dict(bend=6,dy=6,head=-4,armL=22,foreR=8,el=-14,face='dread',g=True)),('lift2',dict(bend=1,dy=-4,head=-12,armL=14,foreR=18,el=-34,face='lift',g=True)),('hold',dict(bend=2,dy=-6,head=-15,armL=8,foreR=24,el=-50,face='lift',g=True)),
      ('turn',dict(bend=8""")
rep("list(ex.map(lambda j:one(j[0],**j[1]),jobs))","list(ex.map(lambda j:one(j[0],**j[1]),[j for j in jobs if not ONLY or j[0] in ONLY]))")
rep("J={}\ndef save","J={}; ONLY=set()\ndef save")
# ---- the king: the sleeve starts inside the robe; he bends less, like a man with hips
rep("def arm(S0,q,fist,shade=.45):\n","def arm(S0,q,fist,shade=.45):\n        if S0[0]<100: q=[(a_-92,b_-6) for a_,b_ in q]; S0=(S0[0]+92,S0[1]+6)\n")
rep("dict(torso=14,head=18,crest=30","dict(torso=8,head=16,crest=30"); rep("dict(torso=17,head=13,","dict(torso=10,head=12,"); rep("dict(torso=15,head=15,crest=10)","dict(torso=9,head=14,crest=10)")
rep("     ('k_grin1',","     ('k_rec1',dict(torso=4,head=8,crest=8),'worry',((-440,240),(-560,-160)),((400,250),(560,60)),-14),('k_rec2',dict(torso=-3,head=0,crest=-4),'curious',((-400,330),(-470,250)),((330,340),(420,480)),-4),('k_rec3',dict(torso=-9,head=-6,crest=-6),'smug',((-400,350),(-450,330)),((280,390),(330,650)),3),('k_glad',dict(torso=-8,head=-3,crest=4),'power',((-400,350),(-450,330)),((280,390),(330,650)),3),\n     ('k_grin1',")
s=s.replace("if __name__=='__main__':\n","if __name__=='__main__':\n    if len(sys.argv)>2: ONLY|=set(sys.argv[2].split(','))\n")
rep("J.clear(); globals()[j]()","J.clear(); J.update(json.load(open(OUT+f'bk_{j}.json')) if ONLY and os.path.exists(OUT+f'bk_{j}.json') else {}); globals()[j]()")
open(f,'w',encoding='utf-8').write(s)
