"""The Fool's free arm for the close-up of the crown (round 2, 24 December). Whole sleeves and whole hands by the painter of the Fool himself, from other cards of the same pack (Cloisters Playing Cards, Met, CC0):
  sleeve R  the bent arm of the Knave of Tethers (shoulder band, puffed sleeve, gathers, gold cuff);  sleeve L  his other, stretched arm
  hands     the hand on the breast of the King of Horns; and one hand drawn new in his pen on his bare card, in two states: groping with spread fingers, hooked over the band of the crown
They become extra parts of a copy of the rig: assets/cut/s05/fool_big (all other parts are read from the shared rig). Groups: aBreast, aReach, aLift."""
import os,json,numpy as np,cv2; cv2.setNumThreads(4)
O='assets/cut/s05/fool_big/'; os.makedirs(O,exist_ok=True); F='assets/cut/fool/motley/'; ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1)); bl=lambda a,s:cv2.GaussianBlur(a,(0,0),s); A=lambda *c:np.array(c,np.float32)
card=lambda n:cv2.imread(f'research/raw/cards/deck_{n}.jpg').astype(np.float32)[...,::-1]/255
def smooth_poly(p,n=12):
    p=np.array(p,float); q=[]; N=len(p)
    for i in range(N):
        a,b,c,d=p[i-1],p[i],p[(i+1)%N],p[(i+2)%N]
        for k in range(n): t=k/n; q.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(q)
def cut(img,poly,pad=14,rim=4,ink=2.6,open_=None,tint=None,fn=None,draw=None):
    q=smooth_poly(poly); x0,y0=np.floor(q.min(0)).astype(int)-pad; x1,y1=np.ceil(q.max(0)).astype(int)+pad; c=img[y0:y1,x0:x1].copy(); h,w=c.shape[:2]
    m=np.zeros((h*4,w*4),np.uint8); cv2.fillPoly(m,[((q-[x0,y0])*4).round().astype(np.int32)],255); m=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    if fn is not None: c=fn(c,m,x0,y0)
    if tint is not None: c=np.clip(c*A(*tint),0,1)
    if draw is not None: c=draw(c,x0,y0)
    di=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); do=cv2.distanceTransform((m<=.5).astype(np.uint8),cv2.DIST_L2,5); n=bl(np.random.RandomState(2).randn(h,w).astype(np.float32),5); n/=n.std()
    k=ss(ink*1.7,ink*.6,di+n*.5)*(m>.5); 
    if open_ is not None: k=k*open_(x0,y0,h,w)
    l=c.mean(-1); c=c*(1-k[...,None])+np.minimum(c,A(.25,.165,.10)+.10*(l[...,None]-.5))*k[...,None]                    # his brown pen line closes the shape
    a=np.maximum(m,ss(rim+1.,rim-1.,do+n*.5)); c=np.where((m>.5)[...,None],c,A(.60,.47,.33)*(1+.05*n[...,None]))
    return np.clip(c,0,1),a,(x0,y0)
def wr(n,c,a): cv2.imwrite(O+n,(np.dstack([c[...,::-1],a])*255).round().astype(np.uint8)); print(n,c.shape[:2])
KT,KH=card('knave_tethers'),card('king_horns')
SR=[(1334,1266),(1324,1238),(1342,1208),(1382,1181),(1440,1164),(1490,1160),(1511,1172),(1523,1208),(1538,1240),(1562,1290),(1592,1360),(1622,1430),(1648,1510),(1668,1580),(1679,1640),(1673,1690),(1660,1745),(1635,1798),(1600,1826),(1555,1838),(1500,1841),(1450,1833),(1400,1811),(1350,1773),(1300,1727),(1270,1692),(1252,1687),(1241,1670),(1248,1640),(1247,1600),(1243,1566),(1256,1556),(1276,1552),(1300,1525),(1340,1503),(1379,1491),(1377,1440),(1367,1370),(1358,1300),(1348,1280)]
SL=[(756,1252),(757,1222),(775,1205),(812,1207),(826,1232),(821,1264),(821,1330),(821,1400),(827,1470),(847,1540),(869,1590),(890,1617),(895,1680),(892,1728),(873,1770),(862,1820),(861,1860),(844,1895),(800,1918),(755,1938),(705,1950),(650,1942),(612,1923),(596,1927),(585,1918),(590,1890),(578,1855),(562,1832),(553,1817),(568,1801),(573,1775),(590,1730),(612,1695),(640,1650),(665,1610),(690,1570),(705,1530),(718,1480),(724,1430),(735,1370),(745,1320),(751,1285)]
lsl=KT[1250:1940,560:890]; worn=ss(.42,.66,lsl[...,0]); PX=lsl[395:660,75:300]; PW=worn[395:660,75:300]; warp=lambda c,h,w:np.pad(np.rot90(c),((0,max(0,h-c.shape[1])),(0,max(0,w-c.shape[0])))+(((0,0),) if c.ndim==3 else ()),mode='symmetric')[:h,:w]
def wear(c,m,x0,y0):
    """the bent sleeve gets the same rubbed places as the stretched one and as his jacket"""
    h,w=m.shape; yy,xx=np.mgrid[y0:y0+h,x0:x0+w]; rd=ss(.05,.14,c[...,0]-c[...,2])*(xx>1490)*(yy>1180)*(yy<1330)*(np.abs(c[...,0]-c[...,1])>.06); rd=np.clip(bl(rd.astype(np.float32),2.)*1.8,0,1)[...,None]; c=c*(1-rd)+c[:,::-1].mean()*0*rd+A(.10,.30,.42)*(.75+.6*c.mean(-1,keepdims=True))*rd; W=warp(PW,h,w); L=warp(PX,h,w); b=ss(.0,.12,c[...,2]-c[...,0])*m; n=bl(np.random.RandomState(5).randn(h,w).astype(np.float32),60); n/=n.std(); k=(W*b*ss(-.9,.7,n)*.85)[...,None]*ss(.12,.30,c.mean(-1))[...,None]
    c=np.clip(c*np.where((b>.3)[...,None],A(1.06,1.10,1.10),1),0,1); return c*(1-k)+L*k
c,a,oR=cut(KT,SR,fn=wear); wr('sleeveR.png',c,a); wr('sleeveRm.png',c[:,::-1],a[:,::-1]); wR=c.shape[1]
def widen(img):
    """his stretched sleeve is thin at the shoulder; the bent one is not: 2.3 times wider at the top, nothing changed from the elbow down"""
    h,w=img.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); f=1+1.3*ss(1640,1290,yy); cx=788-(yy-1240)*.03; return cv2.remap(img,cx+(xx-cx)/f,yy,cv2.INTER_CUBIC)
SL=[(float((788-(y-1240)*.03)+(x-(788-(y-1240)*.03))*(1+1.3*ss(1640,1290,np.float32(y)))),y) for x,y in SL]
def calm(c,m,x0,y0):
    """the rubbed places of the stretched sleeve go half back to blue, so that it is as blue as the bent one"""
    k=ss(.40,.66,c[...,0])*ss(.45,.25,c[...,0]-c[...,2])*m; w=bl(((c[...,2]-c[...,0]>.12)*m).astype(np.float32),30); B=np.dstack([bl(c[...,i]*(c[...,2]-c[...,0]>.12)*m,30)/np.maximum(w,.02) for i in range(3)]); g=c.mean(-1,keepdims=True); q=B*(.55+.9*g); return c*(1-.55*k[...,None])+np.clip(q,0,1)*.55*k[...,None]
c,a,oL=cut(widen(KT[:2100]),SL,fn=calm); wr('sleeveL.png',c,a)
BD=[(1334,1268),(1323,1238),(1342,1208),(1382,1181),(1440,1164),(1490,1159),(1512,1172),(1521,1203),(1480,1206),(1432,1216),(1385,1237),(1352,1270)]
c,a,oD=cut(KT,BD,ink=2.2); wr('band.png',c,a)      # his gold shoulder band, the same piece for every pose
SK=(1.10,.93,.84)          # the bare card becomes flesh, like his face
def flesh(c,m,x0,y0):
    h,w=m.shape; g=bl(np.random.RandomState(8).randn(h,w).astype(np.float32),26); g/=g.std(); r=(.5+.5*ss(-1,1.6,g))[...,None]; return c*(1-r*A(0,.045,.05))
# the hand itself, three drawings of one hand: groping open, and hooked over the band. Drawn with the pen and on the bare card of the King of Horns' hand, because no hand of the pack spreads its fingers
def hand(out,palm,fingers,creases,nails=(),W=300,H=330,ox=150,oy=290,K=4,line=4.3):
    """palm: outline; fingers: (x,y,angle,length,bend,r0,r1); all in card points, the wrist at 0,0, fingers upward"""
    import skia
    rs=np.random.RandomState(11); b=np.zeros((H*K,W*K,4),np.uint8); s=skia.Surface(b,colorType=skia.kRGBA_8888_ColorType); cv=s.getCanvas(); cv.scale(K,K); cv.translate(ox,oy); P=lambda *c:skia.Paint(AntiAlias=True,Color=skia.Color(*c))
    q=smooth_poly(palm,14); F=[]
    for x,y,a,L,bd,r0,r1 in fingers:
        z=[]
        for i in range(41):
            u=i/40; th=np.radians(a+bd*(u-.25)); 
            if i: x+=np.cos(th)*L/40; y+=np.sin(th)*L/40
            r=r0+(r1-r0)*u+1.5*np.exp(-((u-.52)/.10)**2)+1.0*np.exp(-((u-.88)/.10)**2); z.append((x,y,r,th))
        F.append(z)
    pa=skia.Path(); pa.moveTo(*q[0]); [pa.lineTo(*p) for p in q[1:]]; pa.close()
    st=P(255,0,0,255); st.setStyle(skia.Paint.kStroke_Style); st.setStrokeWidth(line*1.9); st.setStrokeJoin(skia.Paint.kRound_Join); cv.drawPath(pa,st)                 # red: the pen; green: the flesh
    for z in F: [cv.drawCircle(float(x),float(y),float(r+line*(.85+.22*np.sin(i*.31+x))),P(255,0,0,255)) for i,(x,y,r,_) in enumerate(z)]
    cv.drawPath(pa,P(0,255,0,255))
    for z in F: [cv.drawCircle(float(x),float(y),float(r),P(0,255,0,255)) for x,y,r,_ in z]
    def line_(pts,w):
        g=smooth_poly(pts,16)[:(len(pts)-1)*16+1]
        for i,p in enumerate(g): cv.drawCircle(float(p[0]),float(p[1]),float(w*.5*(.35+.65*np.sin(np.pi*i/len(g))**.6)),P(200,55,0,255))
    for pts,w in creases: line_(pts,w)
    for fi,(u0) in nails:
        x,y,r,th=F[fi][-1]; c,si=np.cos(th),np.sin(th); T=lambda a,b:(x+c*a-si*b,y+si*a+c*b); line_([T(-r*.9,-r*.62),T(r*.25,-r*.55),T(r*.5,0),T(r*.25,r*.55),T(-r*.9,r*.62)],3.0)
    m=cv2.resize(b,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); n1,n2=(bl(rs.randn(H,W).astype(np.float32),7) for _ in(0,1)); m=cv2.remap(m,xx+n1/n1.std()*1.25,yy+n2/n2.std()*1.25,cv2.INTER_LINEAR)
    sk=KH[1442:1498,1155:1205]; sk=np.pad(sk,((0,H),(0,W),(0,0)),mode='symmetric')[:H,:W]*A(1.07,.88,.78); a=m[...,3]; red=np.clip(m[...,0]/np.maximum(a,.02),0,1); g=bl(rs.randn(H,W).astype(np.float32),1.4); g/=g.std(); g2=bl(rs.randn(H,W).astype(np.float32),22); g2/=g2.std()
    ed=ss(16,3,cv2.distanceTransform(((red<.4)&(a>.5)).astype(np.uint8),cv2.DIST_L2,5)); c=sk*(1-(.10*ed+.05*ss(0,1.5,g2))[...,None]*A(.55,1.,1.05)); k=np.clip(red*(.86+.10*g),0,1)[...,None]; c=c*(1-k)+(A(.33,.225,.145)+.035*g[...,None])*k
    do=cv2.distanceTransform((a<=.5).astype(np.uint8),cv2.DIST_L2,5); al=np.maximum(a,ss(4.,2.,do)); c=np.where((a>.5)[...,None],c,A(.60,.47,.33)); wr(out,np.clip(c,0,1),al)
PALM=[(-37,18),(-39,-8),(-44,-38),(-52,-68),(-55,-96),(-40,-112),(-14,-120),(14,-118),(38,-108),(50,-84),(52,-58),(44,-28),(37,-6),(36,18)]
hand('handO.png',PALM,[(-41,-92,-119,84,10,12.5,9),(-15,-106,-101,98,4,13.5,9.5),(13,-106,-84,102,-6,13.5,9.5),(37,-96,-66,90,-14,13.,9.5),(34,-42,-24,86,-34,16,10.5)],
     [([(-40,-78),(-18,-88),(6,-84),(26,-74)],4.),([(-44,-52),(-20,-64),(8,-60),(20,-44),(24,-22)],4.2),([(12,-10),(6,-32),(14,-54)],3.4),([(-58,-126),(-47,-130)],3.),([(-26,-152),(-12,-154)],3.),([(12,-156),(26,-154)],3.),([(48,-138),(60,-131)],3.),([(78,-72),(84,-58)],3.),([(-30,4),(0,10),(28,3)],3.2)])
hand('handG.png',PALM,[(-40,-94,-97,72,16,13.5,11.5),(-13,-106,-93,84,12,14.,12),(14,-106,-89,86,8,14.,12),(40,-98,-85,76,4,13.5,11.5),(36,-40,-38,72,-44,16,11.5)],
     [([(-46,-98),(-38,-88),(-29,-97)],4.),([(-24,-108),(-13,-97),(-2,-108)],4.),([(3,-108),(14,-97),(25,-107)],4.),([(29,-100),(39,-89),(49,-97)],4.),([(-26,-22),(-22,-50),(-26,-74)],3.2),([(0,-18),(2,-48),(0,-78)],3.),([(26,-22),(24,-44)],3.),([(-52,-134),(-38,-137)],3.),([(-24,-150),(-8,-152)],3.),([(6,-152),(22,-151)],3.),([(34,-142),(48,-140)],3.),([(-30,4),(0,10),(28,3)],3.2)],nails=[(0,0),(1,0),(2,0),(3,0)])
HB=[(1252,1503),(1243,1522),(1232,1548),(1222,1566),(1205,1562),(1180,1540),(1150,1518),(1115,1497),(1080,1480),(1050,1470),(1028,1460),(1012,1448),(1004,1440),(1012,1432),(1035,1424),(1065,1420),(1100,1419),(1128,1417),(1118,1400),(1112,1380),(1113,1366),(1126,1360),(1138,1364),(1150,1385),(1165,1405),(1185,1420),(1203,1434),(1222,1460),(1240,1480)]
c,a,oB=cut(KH,HB,rim=3,ink=1.5,tint=(1.06,.90,.80),fn=flesh); wr('handB.png',c,a); wr('handBm.png',c[:,::-1],a[:,::-1]); wB=c.shape[1]
r=json.load(open(F+'rig.json',encoding='utf-8')); P=r['parts']
for p in P.values():
    p['img']='../../fool/motley/'+p['img']
    if p.get('faces'): p['faces']={k:'../../fool/motley/'+v for k,v in p['faces'].items()}
rel=lambda o,x,y:[float(x-o[0]),float(y-o[1])]; mir=lambda w,q:[float(w-1-q[0]),q[1]]
def cap():
    """the shoulder: the tan half of his jacket goes on into a rounded cap, as on the Knave's own card, and the sleeve with its gold band comes out of it. Tan paint and pen line of the jacket itself"""
    t=cv2.imread(F+'torso.png',-1).astype(np.float32)/255; c0,a0=t[...,2::-1],t[...,3]; Q=100; h,w=520,420; T=np.zeros((h,w),np.uint8); T[Q:,Q:]=(a0[:h-Q,:w-Q]>.5)*255
    D=T.copy(); cv2.circle(D,(Q+58,Q+172),76,255,-1); e=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(181,181)); D=cv2.copyMakeBorder(D,100,100,100,100,cv2.BORDER_REPLICATE); D=cv2.morphologyEx(D,cv2.MORPH_CLOSE,e)[100:-100,100:-100]; m=ss(.35,.65,bl(D.astype(np.float32)/255,3.))
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32); X,Y=xx-Q,yy-Q; tx=np.clip(52+np.abs(np.mod(X+34,176)-88),0,624); ty=np.clip(158+(Y+20)*.9,0,657); c=cv2.remap(c0,tx,ty,cv2.INTER_CUBIC)
    n=bl(np.random.RandomState(4).randn(h,w).astype(np.float32),7); n/=n.std(); di=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); k=ss(6.2,3.,di+n*.7)*(m>.5); l=c.mean(-1); c=c*(1-k[...,None])+(A(.30,.20,.13)+.08*(l[...,None]-.5))*k[...,None]
    do=cv2.distanceTransform((m<=.5).astype(np.uint8),cv2.DIST_L2,5); a=np.maximum(m,ss(5.,3.,do+n*.5)); c=np.where((m>.5)[...,None],c,A(.60,.47,.33))
    d=np.hypot(X-50,(Y-178)*.9)+n*5; a=a*ss(150,122,d)*ss(212,186,X+n*3); wr('cap.png',c,a); return [float(Q+52),float(Q+156)]
AT=[52.,156.]; CAP=cap()                                   # the shoulder on his jacket
P['sB']=dict(img='sleeveRm.png',pivot=mir(wR,rel(oR,1440,1215)),z=8.2,parent='torso',at=AT,scale=.9,grp='aBreast'); P['hB']=dict(img='handBm.png',pivot=mir(wB,rel(oB,1240,1535)),z=8.1,parent='sB',at=mir(wR,rel(oR,1262,1620)),scale=1.15,grp='aBreast')
P['sL']=dict(img='sleeveR.png',pivot=rel(oR,1440,1215),z=18.2,parent='torso',at=AT,scale=.9,grp='aLift'); P['hG']=dict(img='handG.png',pivot=[150.,288.],z=18.1,parent='sL',at=rel(oR,1264,1620),scale=1.25,grp='aLift')
P['sO']=dict(img='sleeveL.png',pivot=rel(oL,790,1240),z=8.2,parent='torso',at=AT,scale=.9,grp='aReach'); P['hO']=dict(img='handO.png',pivot=[150.,288.],z=8.1,parent='sO',at=rel(oL,580,1866),scale=1.25,grp='aReach')
P['bO']=dict(img='band.png',pivot=rel(oD,1428,1192),z=8.3,parent='sO',at=rel(oL,790,1226),scale=1.,rest=27,grp='aReach')
for g,s in(('aBreast','sB'),('aLift','sL'),('aReach','sO')): r['hides'][g]=['armL','foreL','handL','tasA']; r['hides'].setdefault('cap',[])
P['hO2']=dict(P['hO'],parent='sL',at=P['hG']['at'],z=18.05,scale=1.25,grp='aFind')
r['hides']['aFind']=['hG']
for k,p,at,g in(('tB','sB',mir(wR,rel(oR,1652,1762)),'aBreast'),('tL','sL',rel(oR,1652,1762),'aLift'),('tO','sO',rel(oL,884,1745),'aReach')): P[k]=dict(img='../../fool/motley/tasA.png',pivot=[153.,45.],z=P[p]['z']-.12,parent=p,at=at,scale=1/.9,grp=g)      # the bell loops of his own sleeve hang at the elbow
P['cap']=dict(img='cap.png',pivot=CAP,z=5.5,parent='torso',at=AT,scale=1.,grp='cap')
json.dump(r,open(O+'rig.json','w',encoding='utf-8')); print('rig',len(P))
