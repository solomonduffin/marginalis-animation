"""Round 3 drawings: quieter costumes and thinner cut edges for the cast of s02 (assets/cut/s02/cast3, the shared cast is not touched), the digger's bald head, his two faces and
the arm that feels it, the carrier's fright, the white butterfly the dog is after, a trunk with roots for the poet's tree, a clean bush, the rocks without the pillar, and the wood that closes the scene."""
import os,sys,json,math,shutil,numpy as np,cv2,skia; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from bakelib import *; from bake_rim import noise; cv2.setNumThreads(4)
P='assets/plates/s02/'; K='assets/cut/cast/'; C='assets/cut/s02/'; O=C+'cast3/'; INK=(52,30,26)
def sk(w,h,fn):
    a=np.zeros((int(h),int(w),4),np.uint8); s=skia.Surface(a); c=s.getCanvas(); fn(c); del c,s; a=a[...,[2,1,0,3]] if skia.kN32_ColorType==skia.kBGRA_8888_ColorType else a; return a.astype(np.float32)      # skia gives straight alpha for numpy surfaces
def lay(F,T,m=None):
    """straight alpha T over straight alpha F"""
    t=T[...,3:]/255*(1 if m is None else m[...,None]); f=F[...,3:]/255; o=t+f*(1-t); F=F.copy(); F[...,:3]=np.where(o>1e-3,(T[...,:3]*t+F[...,:3]*f*(1-t))/np.maximum(o,1e-3),F[...,:3]); F[...,3:]=o*255; return F
def big(a,k): p=a.copy(); p[...,:3]*=p[...,3:]/255; p=cv2.resize(p,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC if k>1 else cv2.INTER_AREA); p=np.clip(p,0,255); p[...,:3]=np.where(p[...,3:]>1,p[...,:3]*255/np.maximum(p[...,3:],1),0); return p
def thin(a,px,keep=.42,dark=.86):
    """take most of the vellum rim off (px = its width in this picture), darken what stays"""
    m=a[...,3]/255; d=cv2.distanceTransform((np.pad(m,1)>.5).astype(np.uint8),cv2.DIST_L2,5)[1:-1,1:-1]; g=cv2.GaussianBlur(a[...,:3],(0,0),.8); V=np.array([202,180,138],np.float32); near=np.clip(1.7-np.abs(g-V).max(-1)/30,0,1)*np.clip((px*1.8-d)/2+.5,0,1); near=cv2.GaussianBlur(near,(0,0),.7); b=a.copy(); h,w=m.shape
    b[...,:3]*=1-(1-dark)*near[...,None]; cut=px*(1-keep)*(1+.35*noise(h,w,int(px*8+6),3)); b[...,3]=255*np.minimum(m,np.where(near>.25,np.clip(d-cut+.5,0,1),1)); return b
def dye(a,ramp_,lo=12,hi=40):
    """blue cloth to another colour; the painter's light and folds stay"""
    c=a[...,:3]; w=np.clip((c[...,2]-np.maximum(c[...,0],c[...,1]*.92)-lo)/(hi-lo),0,1); w=cv2.GaussianBlur(w,(0,0),.7)[...,None]; l=np.clip((c@np.array([.25,.40,.35],np.float32))/255,0,1); xs=[q[0] for q in ramp_]; n=np.stack([np.interp(l,xs,[q[1][i] for q in ramp_]) for i in range(3)],-1); b=a.copy(); b[...,:3]=c*(1-w)+n*w; return b
ROSE=[(0,(30,16,16)),(.18,(74,38,34)),(.34,(140,82,66)),(.5,(178,122,98)),(.75,(226,190,160)),(1,(250,232,210))]; SAGE=[(0,(20,22,16)),(.18,(48,52,38)),(.34,(98,100,68)),(.5,(142,142,102)),(.75,(206,204,168)),(1,(246,240,220))]
def st(w,col=INK,a=255): return skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,Color=skia.Color(*col,a),StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
def fl(col,a=255): return skia.Paint(AntiAlias=True,Color=skia.Color(*[int(q) for q in col],a))
def path(p,close=False):
    q=skia.Path(); q.moveTo(*p[0])
    for i in range(1,len(p)-1): q.quadTo(*p[i],(p[i][0]+p[i+1][0])/2,(p[i][1]+p[i+1][1])/2) if not close else q.lineTo(*p[i])
    q.lineTo(*p[-1]); (q.close() if close else None); return q
def eye(c,x,y,w,h,dx,dy,brow=0):
    c.drawOval(skia.Rect.MakeXYWH(x-w/2,y-h/2,w,h),fl((238,230,210))); c.save(); c.clipPath(skia.Path().addOval(skia.Rect.MakeXYWH(x-w/2,y-h/2,w,h)),True); c.drawCircle(x+dx,y+dy,h*.30,fl((44,26,20))); c.restore(); c.drawOval(skia.Rect.MakeXYWH(x-w/2,y-h/2,w,h),st(4.2)); c.drawPath(path([(x-w*.62,y-h*.80-brow*.3),(x,y-h*1.15-brow),(x+w*.62,y-h*.80-brow*.2)]),st(6.,(70,44,32)))
def rig(n,keep=.42,px=7,f=lambda k,a:a):
    d=O+n+'/'; os.makedirs(d,exist_ok=True); r=json.load(open(K+n+'_rig/rig.json'))
    for k,v in r['parts'].items(): a=f(k,src(K+n+'_rig/'+v['img'])); save(d+v['img'],thin(a,px,keep))
    return d,r
def cast():
    d,r=rig('poet',px=13,f=lambda k,a:dye(a,ROSE)); json.dump(r,open(d+'rig.json','w'))
    d,r=rig('painter',px=13); json.dump(r,open(d+'rig.json','w'))
    # the carrier: sage coat, a frightened face
    d,r=rig('builder2',px=7,f=lambda k,a:dye(a,SAGE)); a=big(src(d+'head.png'),3); h,w=a.shape[:2]
    def fright(c): skin=(196,160,126); [c.drawOval(skia.Rect.MakeXYWH(x-26,y-22,52,40),fl(skin)) for x,y in((432,246),(514,254))]; eye(c,432,250,46,36,10,2,8); eye(c,514,258,38,34,8,2,8); c.drawOval(skia.Rect.MakeXYWH(418,362,46,30),fl((70,22,20))); c.drawOval(skia.Rect.MakeXYWH(418,362,46,30),st(4))
    q=r['parts']['head']; save(d+'head.png',a); save(d+'head_fright.png',lay(a,sk(w,h,fright))); q.update(pivot=[v*3 for v in q['pivot']],scale=1/3,faces=dict(calm='head.png',fright='head_fright.png')); json.dump(r,open(d+'rig.json','w'))
    # the digger: a clean bald head at three times the size, three faces; a torso with one arm free, and that arm lifted to the head
    d,r=rig('builder1',px=7); a=big(src(K+'builder1_rig/head.png'),3); h,w=a.shape[:2]; dome=a[130:280,170:380,:3]; tile=np.tile(np.concatenate([np.concatenate([dome,dome[:,::-1]],1),np.concatenate([dome[::-1],dome[::-1,::-1]],1)],0),(3,2,1))[:h,:w]; tile=tile-cv2.GaussianBlur(tile,(0,0),30)
    base=np.zeros_like(a); yy,xx=np.mgrid[0:h,0:w].astype(np.float32); sh=np.clip(1.10-.42*np.hypot((xx-275)/215,(yy-190)/270),.5,1.1)[...,None]; base[...,:3]=np.array([214,172,134])*sh+tile*.9; patch=poly((h,w),[(40,205),(150,200),(158,300),(128,330),(122,440),(46,412)],5); patch=np.maximum(patch,poly((h,w),[(120,120),(170,120),(170,300),(120,300)],10)*.8); a[...,:3]=a[...,:3]*(1-patch[...,None])+base[...,:3]*patch[...,None]
    line=np.exp(-((yy-295)/9)**2)*((xx>120)&(xx<400)); bl=cv2.GaussianBlur(a[...,:3],(0,0),9); a[...,:3]=a[...,:3]*(1-.75*line[...,None])+bl*.75*line[...,None]
    def ear(c):
        c.drawOval(skia.Rect.MakeXYWH(74,300,54,86),fl((170,132,104))); c.drawOval(skia.Rect.MakeXYWH(74,300,54,86),st(4.,(84,56,44))); c.drawPath(path([(112,318),(88,330),(96,352),(108,368)]),st(3.5,(120,74,54)))
        for x,y,dx in((66,284,-14),(80,270,-10),(60,300,-18),(74,392,-14),(88,402,-8)): c.drawPath(path([(x+20,y+8),(x+6,y),(x+dx,y+12)]),st(5,(96,86,80)))
        for y,k in((262,1.),(240,.8)): c.drawPath(path([(200,y+4),(275,y-8*k),(360,y+4)]),st(3.2,(150,104,80),170))
    a=lay(a,sk(w,h,ear)); a=thin(a,20,.42)
    lid=lambda c:[c.drawOval(skia.Rect.MakeXYWH(x-34,y-26,68,50),fl((202,164,130))) for x,y in((203,322),(345,334))]
    def feel(c): lid(c); eye(c,203,322,58,40,2,-9,6); eye(c,345,334,52,38,2,-9,6); c.drawOval(skia.Rect.MakeXYWH(196,444,66,26),fl((84,30,26))); c.drawOval(skia.Rect.MakeXYWH(196,444,66,26),st(4.5))
    def see(c): lid(c); eye(c,203,320,66,54,16,13,20); eye(c,345,332,60,52,14,13,20); c.drawOval(skia.Rect.MakeXYWH(202,436,60,62),fl((66,20,18))); c.drawOval(skia.Rect.MakeXYWH(202,436,60,62),st(5.5))
    save(d+'head.png',a); save(d+'head_feel.png',lay(a,sk(w,h,feel))); save(d+'head_see.png',lay(a,sk(w,h,see))); q=r['parts']['head']; q.update(pivot=[v*3 for v in q['pivot']],scale=1/3,faces=dict(calm='head.png',feel='head_feel.png',see='head_see.png')); q=r['parts']['cap']; q.update(at=[v*3 for v in q['at']],scale=3)
    T=src(d+'torso.png'); T[560:]=0; h,w=T.shape[:2]; B=T.copy(); B[...,3]*=1-poly((h,w),[(322,30),(383,30),(383,420),(246,420),(262,330),(248,236),(290,228),(300,150)],1.2); robe=np.zeros_like(T); skirt=T[215:400,24:150][:,::-1]; robe[215:400,206:332]=skirt; robe[...,:3]*=.86; m=poly((h,w),[(238,212),(292,212),(304,300),(318,388),(256,404),(188,408),(214,330),(244,300)],1.); B=lay(B,robe,m*(robe[...,3]>40)); hand=poly((h,w),[(160,238),(206,240),(246,292),(246,322),(206,334),(164,300)],1.5); B=lay(B,T,hand)
    def hem(c): c.drawPath(path([(292,214),(304,300),(318,390)]),st(2.4,(92,24,22))); c.drawPath(path([(270,230),(280,310),(284,396)]),st(1.8,(120,34,30))); c.drawPath(path([(244,330),(250,360),(248,398)]),st(1.8,(120,34,30)))
    save(d+'torso_b.png',lay(B,sk(w,h,hem))); r['parts']['torso']['faces']=dict(two='torso.png',one='torso_b.png')
    k=2; W,H=360*k,320*k; cloth=T[62:196,66:150,:3]; cloth=np.concatenate([np.concatenate([cloth,cloth[:,::-1]],1),np.concatenate([cloth[::-1],cloth[::-1,::-1]],1)],0); cloth=cv2.resize(np.tile(cloth,(2,4,1)),None,fx=1.8,fy=1.5)[:H,:W]; cloth=np.pad(cloth,((0,max(0,H-cloth.shape[0])),(0,max(0,W-cloth.shape[1])),(0,0)),mode='reflect')
    S0,E0,W0=(128,226),(222,122),(134,72); Y,X=np.mgrid[0:H,0:W].astype(np.float32)/k; best=np.full((H,W),-99,np.float32)
    for (ax,ay),(bx,by),r0,r1 in((S0,E0,33,30),(E0,W0,30,25)): n=(bx-ax)**2+(by-ay)**2; u=np.clip(((X-ax)*(bx-ax)+(Y-ay)*(by-ay))/n,0,1); best=np.maximum(best,r0+(r1-r0)*u-np.hypot(X-ax-u*(bx-ax),Y-ay-u*(by-ay)))
    m=np.clip(best*k+.5,0,1); s=np.clip(.62+.5*np.clip(best/22,0,1),0,1.08)[...,None]; A=np.dstack([np.clip(cloth*s,0,255),m*255])
    def fingers(c):
        c.scale(k,k); skin=(182,143,112)
        for x0,y0,x1,y1 in((104,62,58,46),(102,70,48,62),(102,78,50,78),(106,86,62,93),(116,60,96,34)): c.drawLine(x0,y0,x1,y1,st(17,INK)); 
        c.drawOval(skia.Rect.MakeXYWH(84,48,52,50),fl(INK))
        for x0,y0,x1,y1 in((104,62,58,46),(102,70,48,62),(102,78,50,78),(106,86,62,93),(116,60,96,34)): c.drawLine(x0,y0,x1,y1,st(12.5,skin))
        c.drawOval(skia.Rect.MakeXYWH(87,51,46,44),fl(skin))
        for x0,y0,x1,y1 in((100,66,58,55),(100,74,52,70),(102,83,58,86)): c.drawLine(x0,y0,x1,y1,st(1.8,(120,74,54)))
    def folds(c): c.scale(k,k); [c.drawPath(path(q),st(2.2,(104,26,24))) for q in([(196,120),(214,134),(232,140)],[(188,106),(200,120),(206,142)],[(150,190),(168,206),(180,204)],[(160,84),(158,98),(166,108)],[(132,206),(150,226),(160,226)])]; c.drawLine(140,46,122,96,st(5,(120,36,30)))
    F=lay(lay(sk(W,H,fingers),A),sk(W,H,folds)); al=F[...,3]/255; d1=cv2.distanceTransform((al<.5).astype(np.uint8),cv2.DIST_L2,5); rim=np.dstack([np.tile(np.array([176,152,112],np.float32),(H,W,1)),np.clip(5.5-d1+.5,0,1)*255]); ink=np.dstack([np.tile(np.array([84,22,22],np.float32),(H,W,1)),np.clip(1-np.abs(best*k-2)/2.4,0,1)*220*(al>.5)]); sh_=np.clip((np.hypot(X-S0[0]+8,Y-S0[1]-8)-40)/16,0,1); rim[...,3]*=sh_; ink[...,3]*=sh_; F=lay(lay(rim,F),ink); F[...,3]*=np.clip(np.hypot(X-S0[0]+26,Y-S0[1]-26)/16-.6,0,1); save(d+'arm_up.png',F)
    r['parts']['arm_up']=dict(img='arm_up.png',pivot=[S0[0]*k,S0[1]*k],parent='torso',at=[312.,76.],scale=1/k,z=8,rest=0,grp='feel'); r.setdefault('hides',{})['feel']=[]; json.dump(r,open(d+'rig.json','w'))
def butterfly():
    """the white butterfly of July (Isabella Hours, CC0): wing keyed out of the blue border; the second wing is the same one, darker, behind"""
    a=src('research/raw/book/border_isabella_8v_blue.jpg',(500,4040,760,4440)); c=cv2.GaussianBlur(a[...,:3],(0,0),1.2); m=1-np.clip((c[...,2]-c[...,0]-14)/26,0,1); m*=poly(m.shape,[(20,10),(80,10),(170,90),(205,190),(222,330),(190,352),(110,340),(60,300),(20,180)],2); q=np.clip((c[...,0]-c[...,1]-38)/14,0,1); m=specks(m*(1-q),2500); a=defringe(a,m,2); a=grade(a,(1.06,1.04,.98),.9,1.05,10); save(C+'bfly.png',a,m)
def tree():
    """the poet's tree gets a foot: the dark square patches go, the trunk widens into roots that run into the grass"""
    a=big(src(C+'tree_flora.png'),1.); h,w=a.shape[:2]; pad=90; F=np.zeros((h+30,w,4),np.float32); F[:h]=a; xs=np.arange(w); yq=np.mgrid[0:h+30,0:w][0]; xq=np.mgrid[0:h+30,0:w][1]; F[...,3]*=np.where((yq>520)&(xq>300),np.clip(np.interp(yq,[520,600,745],[404,394,402])-xq+4*np.sin(yq*.05),0,1),1)
    Y0=700; a=F[:h].copy(); F[Y0+34:]=0; bark=a[600:700,300:410]; b=bark[...,3]>200; ok=b.all(0); L,Rr=np.where(ok)[0].min(),np.where(ok)[0].max(); bark=bark[:,L:Rr+1,:3]; H2=F.shape[0]-Y0; row=a[Y0-2]; k=np.where(row[:,3]>128)[0]; k=k[(k>300)&(k<410)]; x0,x1=float(k.min()),float(k.max()); mid=(x0+x1)/2-4
    yy,xx=np.mgrid[0:H2,0:w].astype(np.float32); u=yy/H2; lx=x0-14*u-150*u**5-10*np.sin(u*7)*u; rx=x1+4*u+120*u**6+6*np.sin(u*9+1)*u; v=np.clip((xx-lx)/(rx-lx),0,1); gy=np.abs((yy*.9+0)%(2*bark.shape[0]-2)-(bark.shape[0]-1)); tex=cv2.remap(bark.astype(np.float32),(v*(bark.shape[1]-1)).astype(np.float32),gy.astype(np.float32),cv2.INTER_LINEAR); 
    bottom=H2-16-26*np.abs(np.sin(xx*.055+.6))*(np.abs(xx-mid)>26)+8*np.sin(xx*.02); m=np.clip(xx-lx,0,1)*np.clip(rx-xx,0,1)*np.clip(bottom-yy,0,1); e=np.minimum(np.minimum(xx-lx,rx-xx),bottom-yy); f0=np.clip(yy/70,0,1); s=1-f0*(1-np.clip(.55+.45*np.clip(e/9,0,1),0,1)*(1.05-.40*np.clip((v-.45)/.55,0,1))); m*=np.clip((yy-2)/30,0,1)
    for q in(.30,.55,.78): s=s*(1-.45*np.exp(-((v-q-.05*np.sin(u*5+q*9))*(rx-lx)/3.2)**2)*np.clip((u-.35)/.3,0,1))
    N=np.dstack([np.clip(tex*s[...,None],0,255),m*255]); G=np.zeros_like(F); G[Y0:]=N; F=lay(F,G); save(C+'tree_flora3.png',F); print('tree size',F.shape,'foot mid',mid)
def bush():
    a=src(P+'clump_b.png'); c=a[...,:3]; g=c.mean(-1); lin=cv2.morphologyEx(g,cv2.MORPH_TOPHAT,np.ones((7,1),np.uint8)); lin=cv2.morphologyEx(lin,cv2.MORPH_OPEN,np.ones((1,17),np.uint8)); y=np.mgrid[0:a.shape[0],0:a.shape[1]][0]; warm=(c[...,0]>c[...,1]*.86)&(c[...,0]-c[...,2]>30); m=((lin>9)|(warm&(cv2.morphologyEx(warm.astype(np.uint8),cv2.MORPH_OPEN,np.ones((1,13),np.uint8))>0)))&(y>380)&(y<800)
    x=np.mgrid[0:a.shape[0],0:a.shape[1]][1]; m&=~((x<480)&(y>500)); pale=(g>150)&(x>500)&(y>480)&(y<760); m|=pale; m[448:505,60:760]|=(c[448:505,60:760,0]>c[448:505,60:760,1]*.80); m=cv2.dilate(m.astype(np.uint8),np.ones((5,5),np.uint8)); L=cv2.GaussianBlur(c,(0,0),14); s=np.roll(c-L,(-74,37),(0,1)); f=L+s; k=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.)[...,None]; a[...,:3]=np.clip(c*(1-k)+f*k,0,255); save(P+'clump_b3.png',a)
def rocks():
    a=src(P+'patmos.png'); h,w=a.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32); e=1222+16*noise(h,w,46,5)+7*noise(h,w,12,6); a[...,3]*=np.clip((e-x)/1.5,0,1); save(P+'patmos3.png',a)
def trunk(H,wt,seed,flare=1.,lean=0,tint=(1.,1.,1.),W=None):
    """one tree of the dark wood, painted at its size on screen: the grain of closing.png runs down it and out along the roots; round light from the left, an ink edge"""
    W=W or int(wt*2.9); g=src(P+'closing.png')[...,:3]; r=np.random.RandomState(seed); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); u=yy/H; c=W*.5+lean*(u-.8)*H; n=lambda s,k:np.interp(yy[:,0],np.linspace(0,H,s),r.normal(0,k,s)).astype(np.float32)[:,None]; n1=cv2.GaussianBlur(n(9,1.),(1,0),sigmaX=1,sigmaY=30); n2=cv2.GaussianBlur(n(9,1.),(1,0),sigmaX=1,sigmaY=30); z=np.clip((u-.70)/.30,0,1)*flare
    lx=c-wt*.5+wt*.07*n1-wt*(.16*z+.62*z**4); rx=c+wt*.5+wt*.07*n2+wt*(.14*z+.58*z**5); v=(xx-lx)/(rx-lx); vv=np.clip(v,0,1); X0=260+r.randint(0,1500); GW=wt*1.25; mx=(X0+vv*GW+6*np.sin(yy*.011+seed)).astype(np.float32); my=((yy*.92+r.randint(0,120))%(g.shape[0]-4)).astype(np.float32); t=cv2.remap(g,mx,my,cv2.INTER_LINEAR)
    toe=H-34-56*np.abs(np.sin((vv-.02)*math.pi*3.2))*z; toe=np.where(z>0,toe,H+9); m=np.clip(xx-lx,0,1)*np.clip(rx-xx,0,1)*np.clip(toe-yy,0,1); q=np.sqrt(np.clip(1-(2*vv-.80)**2/1.5,0,1)); s=.42+1.35*q*np.clip(1.15-vv*.95,.25,1.2); 
    for j in range(1,4): k=j/4+.04*math.sin(j*5+seed); s=s*(1-.62*np.exp(-((vv-k)*(rx-lx)/(9+16*z))**2)*np.clip((u-.72)/.16,0,1))
    e=np.minimum(np.minimum(xx-lx,rx-xx),toe-yy); s=s*(.30+.70*np.clip(e/7,0,1)); lit=np.exp(-((xx-lx-15)/9)**2)*(.55+.45*np.sin(yy*.02+n1*3)); t=t*s[...,None]*np.array(tint)+lit[...,None]*np.array([44,64,30])*m[...,None]; return np.dstack([np.clip(t,0,255),m*255])
LEAD=820
def closing():
    """right to left: the trunk that scene 03 opens on (unchanged, in its old place), then two trees with roots, the leaf wall of the wood in the dark between them, a crown of leaves that hangs from above the frame"""
    H=1290; a=big(src(P+'closing.png'),.86)[:H]; F=np.zeros((H,LEAD+a.shape[1],4),np.float32); W3='assets/cut/s03/'
    def put(b,x,y,mul=(1,1,1)):
        nonlocal F; b=b.copy(); b[...,:3]=np.clip(b[...,:3]*np.array(mul),0,255); h,w=b.shape[:2]; x0,y0,x1,y1=max(0,x),max(0,y),min(F.shape[1],x+w),min(H,y+h); F[y0:y1,x0:x1]=lay(F[y0:y1,x0:x1],b[y0-y:y1-y,x0-x:x1-x])
    dark=np.zeros((H,LEAD+200,4),np.float32); dark[...,:3]=(9,20,14); X=np.arange(LEAD+200,dtype=np.float32)[None]; dark[...,3]=255*np.clip((X-330-26*np.sin(np.arange(H)[:,None]*.013))/60,0,1); put(dark,0,0); wall=big(src(W3+'f_wallB.png'),.8); put(wall,430,-140,(.34,.42,.32)); put(big(src(W3+'f_wallC.png'),.8),470,420,(.24,.32,.26)); 
    put(trunk(H,150,31,.8),560-140,0-60,(.62,.66,.6)); put(a,LEAD,0); T=trunk(H,250,12,1.); put(T,300-T.shape[1]//2,0,(1.,1.,1.)); 
    cr=big(src(W3+'f_crown.png'),.62); put(cr[:, ::-1],20,-470,(.92,1.,.62)); put(cr,330,-520,(.8,.9,.55)); g=big(src(P+'near_grass.png'),.62); g[...,3]*=1-np.clip((np.arange(g.shape[1])-560)/330,0,1)[None]; put(g,30,H-132,(.34,.42,.34)); save(P+'closing3.png',F)
if __name__=='__main__':
    w=sys.argv[2:] or ['cast','butterfly','tree','bush','rocks','closing']; [globals()[n]() for n in w]; D=O+'builder1/'
    it=dict(cast=[D+'head.png',D+'head_feel.png',D+'head_see.png',D+'torso.png',D+'torso_b.png',D+'arm_up.png',O+'builder2/head.png',O+'builder2/head_fright.png',O+'builder2/torso.png',O+'poet/torso.png',O+'poet/head.png'],butterfly=[C+'bfly.png'],tree=[C+'tree_flora3.png'],bush=[P+'clump_b3.png'],rocks=[P+'patmos3.png'],closing=[P+'closing3.png'])
    for n in w: look(sys.argv[1]+f'/r3_{n}.jpg',*it[n],H=820)
