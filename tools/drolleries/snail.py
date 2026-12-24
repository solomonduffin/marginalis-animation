"""THE SNAIL. Ormesby Psalter (Bodleian MS Douce 366, f. 38r). The drawing is only 150 px across in the scan, so it is enlarged ten times and
every pen stroke and dot is drawn again in ink over the scan's own light and dark."""
from lib import *
NAME=sys.argv[1] if len(sys.argv)>1 else 'snail'; BLUE=NAME!='snail'
K=2; W,H=1960,960          # grid units; canvas is K times bigger
a=np.asarray(Image.open('research/raw/book/throng_ormesby_38r.jpg').convert('RGB')); M=cv2.getRotationMatrix2D((900,220),11,5); M[0,2]+=900-900; M[1,2]+=1100*.62-220
lo=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
SH=[(742,502),(770,400),(800,320),(835,250),(890,180),(960,115),(1040,75),(1120,57),(1200,57),(1280,75),(1350,110),(1420,165),(1470,230),(1502,310),(1513,390),(1497,480),(1468,560),(1424,620),(1378,662),(1330,690),(1250,712),(1150,714),(1050,698),(980,668),(920,622),(860,565),(800,524)]
BODY=[(168,345),(190,322),(235,306),(300,300),(360,318),(402,345),(418,398),(470,435),(540,465),(610,482),(700,492),(800,510),(950,560),(1150,600),(1350,640),(1480,668),(1600,682),(1720,700),(1830,735),(1895,790),(1830,806),(1650,812),(1400,814),(1100,816),(850,818),(760,816),(690,806),(620,780),(560,745),(500,700),(465,655),(410,612),(340,580),(295,545),(272,490),(235,440),(205,400),(178,372)]
sh=polym((H*K,W*K),smoothpoly(SH),K); bd=polym((H*K,W*K),smoothpoly(BODY),K)
sl=polym((H,W),smoothpoly(SH)); bl=polym((H,W),smoothpoly(BODY))
# ---- low resolution colour, with everything that is not snail filled in
realbody=polym((H,W),[(168,345),(235,306),(330,325),(402,345),(418,398),(540,465),(700,492),(745,510),(860,575),(980,675),(1100,712),(1300,705),(1420,675),(1600,695),(1790,700),(1700,728),(1500,745),(1350,745),(1250,775),(1000,782),(850,800),(700,790),(600,745),(500,675),(400,592),(290,530),(235,440)])
kb=lama(lo,np.clip(1-cv2.erode(realbody,np.ones((7,7))),0,1)*(cv2.dilate(bl,np.ones((41,41)))>0),'snb').astype(np.float32)
ks=cv2.inpaint(lo,((cv2.erode(sl,np.ones((9,9)))<.5)&(cv2.dilate(sl,np.ones((45,45)))>.5)).astype(np.uint8),9,cv2.INPAINT_TELEA).astype(np.float32)
up=lambda i:cv2.resize(i,(W*K,H*K),interpolation=cv2.INTER_CUBIC)
rs=np.random.RandomState(11); hh,ww=H*K,W*K
def noise(sig,seed): r=np.random.RandomState(seed); n=cv2.GaussianBlur(r.normal(0,1,(hh,ww)).astype(np.float32),(0,0),sig); return n/n.std()
g1,g2,g3=noise(1.1,1),noise(3,2),noise(18,3)
lum=lambda i:i@np.array([.3,.59,.11],np.float32)
# ================= shell: strokes of dark brown and ochre, laid across the whorl
src=cv2.bilateralFilter(up(ks),9,30,9); L=lum(cv2.GaussianBlur(src,(0,0),5)); lo_,hi_=np.percentile(L[sh>.5],[3,97]); tone=np.clip((L-lo_)/(hi_-lo_),0,1)
C0=np.array([52,31,17],np.float32); C1=np.array([139,98,45],np.float32); C2=np.array([219,184,108],np.float32)
if BLUE: C0,C1,C2=[np.array(v,np.float32) for v in((36,40,58),(92,112,142),(186,200,206))]
def ramp3(t): t=t[...,None]; return np.where(t<.5,C0+(C1-C0)*t*2,C1+(C2-C1)*(t*2-1))
wash=ramp3(np.clip(cv2.GaussianBlur(tone,(0,0),9)*.72+.20+g3*.02,0,1)); shell=wash*.72+cv2.GaussianBlur(src,(0,0),4)*.28 if not BLUE else wash
cx,cy=1235*K,478*K
def strokes(img,n,seed,lens,wid,dark):
    r=np.random.RandomState(seed); ys,xs=np.where(sh>.5); i=r.randint(0,len(ys),n); y=ys[i].astype(float); x=xs[i].astype(float); t=tone[ys[i],xs[i]]; p=(1-t)**1.25 if dark else t**1.5; k=r.rand(n)<p*1.02; x,y,t=x[k],y[k],t[k]; m=len(x); an=np.arctan2(y-cy,x-cx)+r.normal(0,.34,m)+.25; l=r.uniform(*lens,m); w=r.randint(wid[0],wid[1]+1,m); lay=np.zeros((hh,ww),np.float32); u8=np.zeros((hh,ww),np.uint8)
    for j in range(m):
        dx,dy=math.cos(an[j])*l[j]/2,math.sin(an[j])*l[j]/2; bx,by=-dy*r.uniform(-.25,.25),dx*r.uniform(-.25,.25); q=np.array([[x[j]-dx,y[j]-dy],[x[j]+bx,y[j]+by],[x[j]+dx,y[j]+dy]]); cv2.polylines(u8,[(q*8).astype(np.int32)],False,int(r.randint(150,255)),int(w[j]),cv2.LINE_AA,3)
    return u8.astype(np.float32)/255
d1=strokes(None,26000,1,(12,34),(2,4),True); l1=strokes(None,15000,2,(10,26),(2,4),False); d2=strokes(None,9000,3,(10,24),(2,3),True)
shell=over(shell,C0*.9+C1*.1,d1*.62); shell=over(shell,C2,l1*.62); shell=over(shell,C0*.75,d2*.80)
INK=(38,25,18)
SPI=[(1238,470),(1222,474),(1212,488),(1220,506),(1258,519),(1296,505),(1314,465),(1310,420),(1286,384),(1240,364),(1188,368),(1140,398),(1110,450),(1099,510),(1105,570),(1130,625),(1175,662),(1240,683),(1310,680),(1370,655),(1425,610),(1470,545),(1499,465),(1509,400)]
SUT=[(1509,392),(1482,312),(1430,246),(1350,196),(1270,172),(1190,164),(1100,180),(1012,232),(948,318),(908,425),(902,520),(925,602),(975,662)]
def ink(c):
    s=spl(SPI,10); n=len(s); w=np.interp(np.arange(n)/n,[0,.08,.3,.7,1],[13,15,12,14,10])
    for i in range(n-1): c.drawLine(*s[i],*s[i+1],skia.Paint(AntiAlias=True,Color=skia.Color(*INK,240),StrokeWidth=float(w[i]),Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap))
    c.drawCircle(1236,474,13,skia.Paint(AntiAlias=True,Color=skia.Color(*INK)))
    stroke(c,SUT,8,INK,150,.6); q=smoothpoly(SH); stroke(c,list(q[::9])+[q[0]],11,INK,245,.9)
rg,al=vector(ww,hh,ink,K,4,.45); 
shade=cv2.GaussianBlur((al>.5).astype(np.float32),(0,0),15); shell=shell*(1-.42*np.clip(shade*1.6,0,1)[...,None]); shell=over(shell,rg,al)
if BLUE:   # paired white bands across every whorl, as on the snail of Walters W.90 f. 134r
    ap=lambda P_,cl:[(math.atan2(y-478,x-1235),math.hypot(y-478,x-1235)) for x,y in (smoothpoly(P_,16) if cl else spl(P_,16))]; pol=ap(SPI,0)+ap(SUT,0)+ap(SH,1)
    def ribs(q):
        for i in range(11):
            t=-math.pi+i*2*math.pi/11+.12; rr=sorted(r_ for a_,r_ in pol if abs((a_-t+math.pi)%(2*math.pi)-math.pi)<.035); cl=[]
            for v in rr:
                if not cl or v-cl[-1][-1]>22: cl.append([v])
                else: cl[-1].append(v)
            cl=[sum(v)/len(v) for v in cl]
            for u_,v_ in zip(cl,cl[1:]):
                if v_-u_>45:
                    for o in(-.026,.026): b_=o*260/((u_+v_)/2+60); stroke(q,[(1235+math.cos(t+b_)*(u_+9),478+math.sin(t+b_)*(u_+9)),(1235+math.cos(t+b_+.03)*(u_+v_)/2,478+math.sin(t+b_+.03)*(u_+v_)/2),(1235+math.cos(t+b_)*(v_-9),478+math.sin(t+b_)*(v_-9))],8,(226,230,224),225,.8)
    shell=over(shell,*vector(ww,hh,ribs,K,21,.5))
# a few flicks of lead white, as in the original
hl=vector(ww,hh,lambda c:[stroke(c,p,3.4,(240,222,172),170) for p in([(1010,128),(1060,104),(1120,96)],[(842,300),(862,262),(890,225)],[(1200,390),(1240,384),(1272,398)],[(1010,270),(1050,228),(1100,206)],[(1140,470),(1136,520),(1146,560)])],K,9,.8); shell=over(shell,*hl); shell+= (g1*5+g2*3)[...,None]
# ================= body: thousands of black dots on green
bs=cv2.GaussianBlur(up(kb),(0,0),9); BL=lum(bs); l0,l1_=np.percentile(BL[bd>.5],[4,95]); bt=np.clip((BL-l0)/(l1_-l0),0,1)
dx=cv2.distanceTransform((bd>.5).astype(np.uint8),cv2.DIST_L2,5); topd=np.clip(1-dx/70,0,1); bt=np.clip(bt*.85+.18-.30*topd,0,1)
G0=np.array([44,52,38],np.float32); G1=np.array([132,146,108],np.float32); G2=np.array([204,214,180],np.float32)
if BLUE: G0,G1,G2=[np.array(v,np.float32) for v in((66,42,36),(168,122,96),(234,208,178))]
tt=bt[...,None]; body=np.where(tt<.5,G0+(G1-G0)*tt*2,G1+(G2-G1)*(tt*2-1)); body=body*.62+bs*.38 if not BLUE else body
u8=np.zeros((hh,ww),np.uint8); ys,xs=np.where(bd>.5); i=rs.randint(0,len(ys),34000); p=(1-bt[ys[i],xs[i]])**1.1*.95+.10; k=rs.rand(len(i))<p
for x,y,r in zip(xs[i][k],ys[i][k],rs.uniform(1.3,4.2,k.sum())): cv2.circle(u8,(int(x)*8,int(y)*8),int(r*8),int(rs.randint(150,255)),-1,cv2.LINE_AA,3)
body=over(body,np.array([26,28,20],np.float32),u8.astype(np.float32)/255*.86); u8[:]=0; i=rs.randint(0,len(ys),5000); k=rs.rand(len(i))<bt[ys[i],xs[i]]**2
for x,y,r in zip(xs[i][k],ys[i][k],rs.uniform(1.5,3.4,k.sum())): cv2.circle(u8,(int(x)*8,int(y)*8),int(r*8),200,-1,cv2.LINE_AA,3)
body=over(body,np.array([232,238,212],np.float32),u8.astype(np.float32)/255*.55)
q=smoothpoly(BODY); nb=len(BODY)
def bink(c):
    pts=list(q[::8])+[q[0]]; stroke(c,pts,12,(30,30,22),245,.9); stroke(c,[(205,404),(240,455),(278,505),(300,552),(345,588),(412,622),(468,664),(505,708),(565,754),(622,788),(692,812)],17,(30,30,22),230,.4); stroke(c,[(402,350),(420,402),(472,440),(542,470),(612,488),(700,498)],15,(30,30,22),220,.4)
    stroke(c,[(700,828),(900,830),(1200,829),(1500,826),(1700,822)],3.,(30,30,22),0)
br,ba=vector(ww,hh,bink,K,6,.35); body=over(body,br,ba)
# slime folds on the foot and rings on the neck
fr,fa=vector(ww,hh,lambda c:[stroke(c,p,3.6,(30,32,22),150) for p in([(640,770),(760,786),(900,792)],[(980,790),(1130,794),(1290,788)],[(1380,790),(1500,790),(1640,784)],[(300,470),(340,440),(368,398)],[(372,540),(420,500),(446,452)],[(455,606),(505,556),(528,500)])],K,8,.5); body=over(body,fr,fa); body+=(g1*4.5+g2*2.5)[...,None]
# snout: a line for a mouth, a nostril
page=PAGE+(g1*3.2+g2*2.6)[...,None]+g3[...,None]*2.5
def cutout(rgb,sil,edge=11):
    m=dil(sil,edge); k=np.clip(sil,0,1)[...,None]; return rgb*k+page*(1-k),m
BR,BM=cutout(body,bd); SR,SM=cutout(shell,sh)
rig=Rig(NAME); S=lambda p:(p[0]*K,p[1]*K); C=lambda c,r:circ((hh,ww),c,r,K); P=lambda p:polym((hh,ww),p,K)
bdt=cv2.distanceTransform((bd>.5).astype(np.uint8),cv2.DIST_L2,5); Yg,Xg=np.mgrid[0:hh,0:ww].astype(np.float32)
def ridge(c,rad): m=np.where((Xg-c[0]*K)**2+(Yg-c[1]*K)**2<(rad*K)**2,bdt,0); y,x=np.unravel_index(m.argmax(),m.shape); return (x/K,y/K),bdt[y,x]/K
def half(J,d): n=math.hypot(*d); return np.clip(((Xg-J[0]*K)*d[0]+(Yg-J[1]*K)*d[1])/n+.5,0,1)
J1,r1=ridge((640,640),34); J2,r2=ridge((398,492),26); d1=(J2[0]-J1[0],J2[1]-J1[1]); d2=(250-J2[0],368-J2[1]); print('joints',J1,r1,J2,r2)
foot=np.maximum(half(J1,(-d1[0],-d1[1])),C(J1,r1+5))*BM; neck=np.maximum.reduce([half(J1,d1)*half(J2,(-d2[0],-d2[1])),C(J1,r1+5),C(J2,r2+5)])*BM; head=np.maximum(half(J2,d2),C(J2,r2+5))*BM
rig.add('foot',BR,foot,S((1100,824)),z=3); rig.add('neck',BR,neck,S(J1),'foot',z=4); rig.add('shell',SR,SM,S((1090,712)),'foot',z=6)
mb=lambda fn,s:vector(ww,hh,fn,K,s,.3)
DK=(24,24,18)
rig.add('head',BR,head,S(J2),'neck',z=5)
# mouths
def mouth(k):
    def f(c):
        if k=='calm': stroke(c,[(182,382),(206,378),(232,386)],6,DK,210)
        if k=='smile': stroke(c,[(184,376),(204,392),(232,394),(256,374)],7,DK,235); stroke(c,[(252,366),(262,378)],4,DK,200)
        if k=='flat': stroke(c,[(184,384),(214,384),(248,384)],7,DK,235)
        if k=='sad': stroke(c,[(188,398),(212,382),(248,390)],7,DK,235)
        if k=='o': fill(c,[(196,384),(214,368),(232,384),(214,404)],(70,30,24)); stroke(c,[(196,384),(214,367),(233,384),(214,405),(196,385)],5,DK,235)
    return f
m0=mb(mouth('calm'),1); names=dict(patient='flat',happy='smile',sad='sad',shock='o',blink='calm',left='calm',right='calm',us='flat',down='calm',up='calm',asleep='flat'); mm={k:mb(mouth(k),1) for k in('smile','flat','sad','o','calm')}
rig.add('mouth',*m0,S((214,384)),'head',z=5.2,faces={k:mm[v] for k,v in names.items()},fx=dict(shadow=0,rim=0))
# feelers (short) and the two eye stalks
def stalk(c,x0,y0,x1,y1,w0,w1,bend=8):
    mx,my=(x0+x1)/2+bend,(y0+y1)/2; s=spl([(x0,y0),(mx,my),(x1,y1)],16); d=np.gradient(s,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; n=np.stack([-d[:,1],d[:,0]],1); t=np.linspace(0,1,len(s))[:,None]; w=w0+(w1-w0)*t; l=s+n*w; r=s-n*w; p=skia.Path(); p.moveTo(*l[0]); [p.lineTo(*v) for v in l[1:]]; [p.lineTo(*v) for v in r[::-1]]; p.close(); c.drawPath(p,skia.Paint(AntiAlias=True,Color=skia.Color(*((176,132,106) if BLUE else (142,150,112))))); 
    for v,a in((l,5.5),(r,5.5)): stroke(c,[tuple(z) for z in v[::4]]+[tuple(v[-1])],a,DK,235,.7)
    rr=np.random.RandomState(int(x0)); 
    for _ in range(int(60*w0/8)): j=rr.randint(0,len(s)); o=rr.uniform(-.8,.8)*w[j]; c.drawCircle(*(s[j]+n[j]*o),rr.uniform(.8,1.7),skia.Paint(AntiAlias=True,Color=skia.Color(*DK,220)))
def eyeball(c,x,y,k,r=31):
    H_=dict(shock=1.16).get(k,1)*r; c.drawCircle(x,y,H_,skia.Paint(AntiAlias=True,Color=skia.Color(238,230,206))); lk=dict(left=(-.42,0),right=(.42,0),down=(0,.42),up=(0,-.42),sad=(-.1,.34),patient=(-.18,.12),us=(0,0),calm=(-.26,0),shock=(0,0)).get(k,(0,0))
    if k in('blink','asleep','happy'):
        c.drawCircle(x,y,H_,skia.Paint(AntiAlias=True,Color=skia.Color(*((190,146,118) if BLUE else (156,162,122))))); s=-1 if k=='happy' else 1; stroke(c,[(x-r*.86,y),(x,y+s*r*.5),(x+r*.86,y)],6.5,DK,240)
    else:
        pr=r*(.26 if k=='shock' else .46); disc(c,x+lk[0]*r,y+lk[1]*r,pr*1.25,(98,74,40)); disc(c,x+lk[0]*r,y+lk[1]*r,pr,(24,18,14)); disc(c,x+lk[0]*r-pr*.35,y+lk[1]*r-pr*.4,pr*.26,(240,232,210))
        if k in('patient','sad'):
            c.save(); pt=skia.Path(); pt.addCircle(x,y,H_); c.clipPath(pt,skia.ClipOp.kIntersect,True); y0=y-r*.16 if k=='patient' else y+0; c.drawRect(skia.Rect.MakeLTRB(x-r*1.3,y-r*1.3,x+r*1.3,y0),skia.Paint(AntiAlias=True,Color=skia.Color(*((190,146,118) if BLUE else (156,162,122))))); stroke(c,[(x-r*1.05,y0),(x,y0-2),(x+r*1.05,y0)],6,DK,240); c.restore()
    n=[(x+H_*math.cos(b),y+H_*math.sin(b)) for b in np.linspace(0,2*math.pi,13)]; stroke(c,n,6.2,DK,240,.85)
def part(fn,seed):
    rg_,al_=vector(ww,hh,fn,K,seed,.18); k=np.clip(al_*1.15,0,1); m=dil((k>.4).astype(np.float32),8); m=np.maximum(m,k); return rg_*k[...,None]+page*(1-k[...,None]),m
F=['patient','happy','sad','shock','blink','left','right','us','down','up','asleep']
for nm,b,t_,bd_,sd in(('eyeL',(300,330),(262,120),-12,3),('eyeR',(372,342),(408,104),10,4)):
    f=lambda k:part(lambda c:(stalk(c,*b,*t_,17,9,bd_),eyeball(c,t_[0],t_[1]-22,k)),sd); rig.add(nm,*f('calm'),S(b),'head',z=4.6 if nm=='eyeR' else 4.7,faces={k:f(k) for k in F})
for nm,b,t_,sd in(('feelL',(226,318),(160,262),5),('feelR',(262,310),(222,240),6)):
    rig.add(nm,*part(lambda c:(stalk(c,*b,*t_,9,5,-4),disc(c,*t_,9,((190,146,118) if BLUE else (150,156,120))),stroke(c,[(t_[0]+9*math.cos(v),t_[1]+9*math.sin(v)) for v in np.linspace(0,6.28,9)],4,DK,235,.8)),sd),S(b),'head',z=4.5)
rig.save(S((1080,820)),(820-50)*K)
if BLUE:   # only ever seen mid-sized: store at half size
    j=json.load(open(rig.out+'/rig.json')); [Image.open(rig.out+'/'+f).resize([max(1,round(v/2)) for v in Image.open(rig.out+'/'+f).size],Image.LANCZOS).save(rig.out+'/'+f) for f in os.listdir(rig.out) if f.endswith('.png')]
    for d in j['parts'].values():
        for k_ in('pivot','at'):
            if k_ in d: d[k_]=[v/2 for v in d[k_]]
    j['foot']=[v/2 for v in j['foot']]; j['height']/=2; json.dump(j,open(rig.out+'/rig.json','w'),indent=1)
