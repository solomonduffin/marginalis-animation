"""Version 3: the people on the roof, the straw, the first thatch and the sparrows. -> assets/cut/s02/roof/
  the thatcher and the boy: the two reapers of spinola_reaping.jpg (Getty Ms. Ludwig IX 18, August; the same book as the other two builders), cut with cut_roof.json, taken apart, vest and apron repainted
  bundle.png: a sheaf of the same picture;  thatch0..3.png: straw laid on the rafters, in the pixels of house_half4.png, so that they are drawn exactly like the house (act2.roof)
  head_laugh.png: the lad with the plank laughs (written beside his other faces, in roof/ and used as a separate picture by act2)
  sparrow_*.png: drawn with the brush of scenes/s23/birds.py
  .venv/Scripts/python.exe scenes/s02/bake_roof.py [check.jpg]"""
import os,sys,json,math,numpy as np,cv2,skia
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); cv2.setNumThreads(4); Q='assets/cut/s02/roof/'
rd=lambda f:np.asarray(Image.open(f).convert('RGBA')).astype(np.float32)/255
def wr(f,a): os.makedirs(os.path.dirname(f),exist_ok=True); Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(f)
def pm(sh,pts,f=1.2): m=np.zeros(sh[:2],np.uint8); cv2.fillPoly(m,[np.array(pts,np.int32)],255,cv2.LINE_AA); return cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),f)
def fill(a,hole,r=9):
    """paint over a hole with what lies round it, and add the grain back"""
    rgb=(a[...,:3]*255).astype(np.uint8); h=(hole>.05).astype(np.uint8)*255; o=cv2.inpaint(rgb,h,r,cv2.INPAINT_TELEA).astype(np.float32)/255; n=cv2.GaussianBlur(np.random.RandomState(5).randn(*h.shape).astype(np.float32),(0,0),1.1); n/=n.std(); o=o*(1+.07*n[...,None]); k=hole[...,None]; return np.dstack([a[...,:3]*(1-k)+o*k,a[...,3]])
def dye(a,m,col,gold=.55):
    """another cloth: the drawing (light and dark) stays, the colour goes; the painter's gold hatching stays gold"""
    c=a[...,:3]; l=(c@np.array([.45,.40,.15],np.float32))[...,None]; warm=np.clip((c[...,0]-c[...,2]-.10)/.18,0,1); au=np.clip((c[...,1]-c[...,0]*.62)/.14,0,1)*np.clip((c[...,0]-.62)/.2,0,1); n=np.array(col,np.float32)*(l/.42)**1.15; n=n*(1-gold*au[...,None])+np.array([.90,.76,.42],np.float32)*gold*au[...,None]*(l/.55); k=(m*warm)[...,None]; return np.dstack([c*(1-k)+np.clip(n,0,1)*k,a[...,3]])
def cutout(a,m): b=a.copy(); b[...,3]*=m; return b
# ================================ the thatcher ================================
a=rd(Q+'rm_raw.png'); H,W=a.shape[:2]; D=Q+'thatcher/'
vest=[(95,100),(240,100),(262,200),(318,150),(345,130),(395,245),(395,262),(330,300),(312,330),(338,385),(200,412),(60,378),(60,350),(100,300),(100,250),(100,170),(66,142)]
a=dye(a,pm(a.shape,vest,1.),(.16,.30,.53))
strap=pm(a.shape,[(0,118),(30,150),(40,215),(0,215)],1.); a[...,3]*=1-strap
arm=[(0,100),(62,118),(74,146),(92,150),(101,180),(103,252),(82,262),(60,272),(30,266),(0,200)]          # the raised arm (left in the picture): it holds on to a rafter
lim=[(396,250),(425,300),(424,345),(478,385),(478,430),(440,428),(385,376),(352,388),(334,372),(312,322),(330,296)]      # the arm that works: sleeve, forearm, hand
head=[(160,60),(200,20),(300,0),(420,60),(420,104),(362,100),(352,128),(334,152),(300,160),(272,152),(252,120),(236,108),(180,96)]
mA,mL,mH=[pm(a.shape,p,1.) for p in(arm,lim,head)]
low=[(60,380),(110,394),(200,411),(262,410),(332,386),(352,392),(400,440),(478,769),(0,769),(40,372)]; mlow=pm(a.shape,low,1.)
up=np.clip((1-mlow)*(1-mA)*(1-mL),0,1)
# the skirt goes on a hand's breadth under the vest, and is whole behind the working arm
lo=cutout(a,mlow*(1-.0*mL)); s=lo.copy(); 
for y in range(300,412): 
    yy=815-y                                                      # mirrored about the hem
    row=a[min(yy,H-1)].copy(); k=float(np.clip((y-318)/30,0,1)); s[y]=np.where(lo[y,:,3:]>.5,lo[y],row*np.array([.86,.86,.86,1]))
    s[y,:,3]=np.maximum(lo[y,:,3],row[:,3]*(k>0))
s[...,3]*=1-pm(a.shape,[(0,280),(478,280),(478,330),(0,330)],3); s[300:392,345:,3]=0
wr(D+'lower.png',s)
# trunk with the vest; behind the head the shirt and collar go on
t=fill(a,np.clip(mH*pm(a.shape,[(225,100),(340,100),(345,165),(225,165)],2),0,1)); t[...,3]*=up*(1-mH*(1-pm(a.shape,[(240,122),(345,122),(335,175),(250,175)],2))); wr(D+'trunk.png',t)
wr(D+'head.png',cutout(a,mH))
# upper arms go on a little under the vest
b=cutout(a,mA); g=np.zeros_like(b); src=a[150:250,72:100]; g[150:250,100:128]=src[:,::-1]; g[...,3]*=pm(a.shape,[(98,150),(126,176),(126,236),(98,250)],2); al=b[...,3:]; b=np.dstack([b[...,:3]*al+g[...,:3]*(1-al),np.maximum(b[...,3],g[...,3])]); wr(D+'hold.png',b)
b=cutout(a,mL); g=np.zeros_like(b); src=a[262:322,340:400]; g[206:266,332:392]=src[::-1]; g[...,3]*=pm(a.shape,[(336,214),(380,214),(394,270),(334,300)],3); al=b[...,3:]; b=np.dstack([b[...,:3]*al+g[...,:3]*(1-al),np.maximum(b[...,3],g[...,3])]); wr(D+'work.png',b)
# a mallet of the same wood as the timber
tm=rd('assets/plates/s02/timber.png'); hh,ww=tm.shape[:2]; yy,xx=np.unravel_index(np.argmax(cv2.boxFilter((tm[...,3]>.99).astype(np.float32),-1,(210,40))),(hh,ww)); wood=tm[max(0,yy-20):yy+20,max(0,xx-105):xx+105,:3]
def block(w,h,shade=1.):
    q=cv2.resize(wood,(w,h),interpolation=cv2.INTER_AREA if w<210 else cv2.INTER_CUBIC); u=np.linspace(-1,1,h)[:,None,None]; return np.clip(q*(1.12-.42*np.abs(u+.25))*shade,0,1)
def slab(can,x0,y0,q,r=6):
    h,w=q.shape[:2]; m=np.zeros((h,w),np.uint8); cv2.rectangle(m,(r,0),(w-r-1,h-1),255,-1); cv2.rectangle(m,(0,r),(w-1,h-r-1),255,-1); [cv2.circle(m,c,r,255,-1,cv2.LINE_AA) for c in((r,r),(w-r-1,r),(r,h-r-1),(w-r-1,h-r-1))]; al=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),.7)[...,None]; e=cv2.erode(m,np.ones((5,5),np.uint8)).astype(np.float32)/255; q=q*(.35+.65*cv2.GaussianBlur(e,(0,0),1.)[...,None]); d=can[y0:y0+h,x0:x0+w]; d[...,:3]=d[...,:3]*(1-al)+q*al; d[...,3:]=np.maximum(d[...,3:],al)
m=np.zeros((130,230,4),np.float32); slab(m,6,56,block(180,17),5); slab(m,158,12,np.rot90(block(104,56,.96)).copy(),9); wr(D+'mallet.png',m)
json.dump(dict(parts=dict(
    lower=dict(img='lower.png',pivot=[215,560],z=0),
    trunk=dict(img='trunk.png',pivot=[215,385],parent='lower',at=[215,385],z=3),
    head=dict(img='head.png',pivot=[292,140],parent='trunk',at=[292,140],z=6),
    hold=dict(img='hold.png',pivot=[112,205],parent='trunk',at=[112,205],z=2),
    work=dict(img='work.png',pivot=[362,262],parent='trunk',at=[362,262],z=2),
    mallet=dict(img='mallet.png',pivot=[26,64],parent='work',at=[446,398],z=1,rest=20)),src='spinola_reaping',foot=[230,735],height=769),open(D+'rig.json','w'))
# ================================ the boy ================================
a=rd(Q+'lb_raw.png'); H,W=a.shape[:2]; D=Q+'boy/'
apron=[(40,345),(100,300),(160,292),(230,300),(312,335),(312,380),(300,450),(278,540),(240,562),(222,545),(214,440),(205,376),(110,372),(95,420),(80,470),(84,570),(50,572),(38,460)]; a=dye(a,pm(a.shape,apron,1.2)*(1-pm(a.shape,[(0,280),(78,280),(78,322),(58,352),(0,352)],1.)),(.16,.40,.33),.5)
aL=[(0,205),(60,190),(106,178),(104,250),(98,300),(70,345),(0,345)]; aR=[(300,175),(352,190),(438,320),(440,360),(488,370),(488,430),(400,430),(360,410),(322,356),(300,335),(306,270)]
mL,mR=pm(a.shape,aL,1.),pm(a.shape,aR,1.); mAp=pm(a.shape,apron,1.); mT=pm(a.shape,[(90,120),(330,120),(350,200),(320,345),(230,304),(160,294),(100,302),(60,345),(60,230)],1.); mHd=pm(a.shape,[(80,0),(400,0),(400,105),(340,120),(312,152),(220,146),(165,138),(150,105),(80,100)],1.)
L1=[(64,410),(160,410),(168,460),(160,600),(170,650),(170,700),(80,700),(70,560)]; L2=[(165,410),(300,410),(330,480),(332,600),(312,670),(345,690),(345,746),(240,746),(230,600),(200,520),(170,470)]
nap=fill(a,np.clip(mAp*(1-pm(a.shape,[(0,280),(488,280),(488,372),(0,372)],1)),0,1),7); leg=lambda P:np.clip(pm(a.shape,P,1.5),0,1)
lil=nap.copy(); base=a[400:440,120:200,:3].mean((0,1)); k=np.clip(mAp*1.4,0,1)[...,None]; n=cv2.GaussianBlur(np.random.RandomState(8).randn(H,W).astype(np.float32),(0,0),1.3); n/=n.std(); lil[...,:3]=nap[...,:3]*(1-k)+base*(1+.09*n[...,None])*k
wr(D+'legL.png',cutout(lil,leg(L1))); wr(D+'legR.png',cutout(lil,leg(L2)))
wr(D+'apron.png',cutout(a,np.clip(np.maximum(mAp,pm(a.shape,[(98,360),(222,360),(222,455),(165,462),(100,452)],2)),0,1)))
t=fill(a,np.clip(np.maximum(np.maximum(mL,mR),mAp),0,1)); mt=np.clip(mT*(1-mHd),0,1); wr(D+'trunk.png',cutout(t,np.maximum(mt,pm(a.shape,[(170,120),(310,120),(320,170),(160,170)],3)*(1-0*mHd)*(a[...,3]>.9)*.0)))
wr(D+'head.png',cutout(a,mHd)); wr(D+'armL.png',cutout(a,mL)); wr(D+'armR.png',cutout(a,mR))
json.dump(dict(parts=dict(
    apron=dict(img='apron.png',pivot=[200,400],z=3),
    legL=dict(img='legL.png',pivot=[122,440],parent='apron',at=[122,440],z=1),
    legR=dict(img='legR.png',pivot=[258,440],parent='apron',at=[258,440],z=1),
    trunk=dict(img='trunk.png',pivot=[200,325],parent='apron',at=[200,325],z=2),
    head=dict(img='head.png',pivot=[238,140],parent='trunk',at=[238,140],z=5),
    armL=dict(img='armL.png',pivot=[92,222],parent='trunk',at=[92,222],z=0),
    armR=dict(img='armR.png',pivot=[326,225],parent='trunk',at=[326,225],z=0)),src='spinola_reaping',foot=[205,715],height=746),open(D+'rig.json','w'))
# ================================ straw ================================
s=rd(Q+'sheaf_raw.png'); c=s[...,:3]; l=(c@np.array([.4,.45,.15],np.float32))[...,None]; l=(l-.40)*1.45+.50; col=np.where(l<.5,np.array([.34,.20,.08])+(np.array([.80,.58,.24])-np.array([.34,.20,.08]))*np.clip(l/.5,0,1),np.array([.80,.58,.24])+(np.array([.98,.88,.56])-np.array([.80,.58,.24]))*np.clip((l-.5)/.4,0,1)); s=np.dstack([col.astype(np.float32),s[...,3]])
def turn(im,deg,sc=1.):
    h,w=im.shape[:2]; p=im.copy(); p[...,:3]*=p[...,3:]; r=math.radians(deg); W2=int((abs(w*math.cos(r))+abs(h*math.sin(r)))*sc)+4; H2=int((abs(h*math.cos(r))+abs(w*math.sin(r)))*sc)+4; M=cv2.getRotationMatrix2D((w/2,h/2),-deg,sc); M[:,2]+=[W2/2-w/2,H2/2-h/2]; o=cv2.warpAffine(cv2.GaussianBlur(p,(0,0),.45/sc) if sc<.7 else p,M,(W2,H2),flags=cv2.INTER_LINEAR); o[...,:3]/=np.maximum(o[...,3:],1e-3); ys,xs=np.where(o[...,3]>.3); return o[ys.min():ys.max()+1,xs.min():xs.max()+1]
bun=turn(s,-38,.62); h,w=bun.shape[:2]; bun=cv2.resize(bun,(w,int(h*.62)),interpolation=cv2.INTER_AREA); wr(Q+'bundle.png',bun); print('bundle',bun.shape)      # long and thin, ears to the left
st=turn(s,50,.5)                                             # stalks run down the slope, ears up under the course above
_o=(st[...,3]>.98).astype(np.float32); _b=max(((cv2.boxFilter(_o,-1,(w_,h_),normalize=True,borderType=cv2.BORDER_CONSTANT).max()>.999)*w_*h_,w_,h_) for w_ in range(40,200,10) for h_ in range(60,240,10)); _y,_x=np.unravel_index(np.argmax(cv2.boxFilter(_o,-1,(_b[1],_b[2]),borderType=cv2.BORDER_CONSTANT)),_o.shape); st=st[_y-_b[2]//2+1:_y+_b[2]//2-1,_x-_b[1]//2+1:_x+_b[1]//2-1].copy(); print('clean straw',st.shape)      # only the inside of the sheaf, no corner of nothing
hs=rd('assets/plates/s02/house_half4.png'); HH,HW=hs.shape[:2]
def course(can,x0,x1,y0,y1,seed,lean=9.):
    """one row of bundles side by side, tied down: uneven tops at y0, a ragged lower edge at y1, single stalks sticking out"""
    r=np.random.RandomState(seed); x=x0
    while x<x1:
        w=r.uniform(34,54); k=st[:,::-1] if r.rand()<.5 else st; hh=int((y1-y0)*r.uniform(.98,1.22)); u0=r.randint(0,max(1,k.shape[1]//3)); q=cv2.resize(k[:,u0:u0+k.shape[1]*2//3],(int(w*1.5),hh),interpolation=cv2.INTER_AREA).copy(); q[...,3]=1
        H_,W_=q.shape[:2]; X=np.linspace(-1,1,W_)[None]; Y=np.linspace(0,1,H_)[:,None]; e1=cv2.GaussianBlur(r.randn(1,W_).astype(np.float32),(3,1),.7); e1=np.abs(e1)*.13; e2=np.abs(cv2.GaussianBlur(r.randn(1,W_).astype(np.float32),(3,1),.7))*.07; sd=cv2.GaussianBlur(r.randn(H_,1).astype(np.float32),(1,9),2.); sd=sd/sd.std()*.07; pinch=.90+.10*np.clip(np.abs(Y-.24)/.2,0,1); side=np.clip((pinch-np.abs(X)+sd)*W_/5,0,1); q[...,3]=side*np.clip((1-e1-Y)*H_/2.,0,1)*np.clip((Y-e2)*H_/2.,0,1); q[...,:3]*=(1.08-.20*np.clip(np.abs(X)/pinch,0,1)**4-.14*Y)[...,None]*r.uniform(.88,1.06)*np.array([1,r.uniform(.98,1.03),r.uniform(.95,1.15)])
        b=np.exp(-((Y-.26)*H_/1.6)**2)*(np.abs(X)<pinch); q[...,:3]=q[...,:3]*(1-.45*b[...,None])+np.array([.40,.27,.13])*.45*b[...,None]      # each is tied once
        q=turn(q,-lean+r.uniform(-6,6)); hq,wq=q.shape[:2]; px,py=int(x-wq*.25),int(y0+r.uniform(-9,7)); X0,Y0=max(0,px),max(0,py); d=can[Y0:py+hq,X0:px+wq]; q=q[Y0-py:Y0-py+d.shape[0],X0-px:X0-px+d.shape[1]]; sh=cv2.GaussianBlur(np.pad(q[...,3],((2,0),(3,0)))[:q.shape[0],:q.shape[1]],(0,0),2.)[...,None]*.28; d[...,:3]*=1-sh; al=q[...,3:]; d[...,:3]=d[...,:3]*(1-al)+q[...,:3]*al; d[...,3:]=d[...,3:]*(1-al)+al; x+=w*.50      # (the canvas is premultiplied)
def rods(*a): pass
# in the pixels of house_half4: the wall plate is at y 411, the old thatch ends at x 625 to 680, the ridge beam is at y 120
C_=np.zeros((HH,HW,4),np.float32); Z_=[]
def snap(i): q=C_.copy(); q[...,:3]=np.clip(q[...,:3]/np.maximum(q[...,3:],.02),0,1)*np.array([.97,.93,.86]); wr(Q+f'thatch{i}.png',q); Z_.append(q)
course(C_,606,748,310,410,1); rods(C_,622,752,352); snap(0)
course(C_,748,802,312,410,2); rods(C_,740,812,350); course(C_,640,716,224,332,3); rods(C_,622,712,268); snap(1)
course(C_,716,800,226,332,4); rods(C_,700,812,266); snap(2)
# ================================ the laughing face ================================
h=rd('assets/cut/s02/cast4/builder2/head.png'); hh,ww=h.shape[:2]; f=fill(h,np.clip(pm(h.shape,[(395,215),(545,215),(545,285),(395,285)],4)*0+pm(h.shape,[(405,352),(480,345),(480,400),(405,402)],4),0,1),7)
buf=np.zeros((hh*3,ww*3,4),np.uint8); sf=skia.Surface(buf); cv=sf.getCanvas(); cv.scale(3,3); ink=skia.Color(48,28,26)
def P(*p):
    q=skia.Path(); q.moveTo(*p[0]); 
    for i in range(1,len(p),3): q.cubicTo(*p[i],*p[i+1],*p[i+2])
    return q
sk=lambda w,c=ink:skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,Color=c,StrokeCap=skia.Paint.kRound_Cap)
fl=lambda c:skia.Paint(AntiAlias=True,Color=c)
cv.drawPath(P((400,262),(406,226),(456,224),(466,262),(456,276),(410,276),(400,262)),fl(skia.Color(222,178,140))); cv.drawPath(P((488,268),(492,234),(536,236),(540,270),(530,282),(498,282),(488,268)),fl(skia.Color(204,158,124)))
cv.drawPath(P((406,264),(416,238),(446,236),(460,262)),sk(6)); cv.drawPath(P((493,270),(502,246),(526,246),(537,270)),sk(6)); cv.drawPath(P((400,226),(418,206),(446,206),(462,222)),sk(4.5,skia.Color(80,54,44))); cv.drawPath(P((492,230),(504,214),(528,216),(540,232)),sk(4.5,skia.Color(80,54,44)))
m=P((396,352),(420,364),(470,366),(494,346),(490,402),(424,412),(396,352)); cv.drawPath(m,fl(skia.Color(84,22,24))); cv.save(); cv.clipPath(m,True); cv.drawPath(P((396,348),(420,362),(470,364),(494,344),(492,362),(440,384),(398,364)),fl(skia.Color(238,226,204))); cv.drawOval(skia.Rect.MakeLTRB(424,392,476,424),fl(skia.Color(190,84,74))); cv.restore(); cv.drawPath(m,sk(4)); cv.drawPath(P((386,344),(390,352),(394,354),(400,354)),sk(4)); sf.flushAndSubmit()
o=cv2.resize(buf.astype(np.float32),(ww,hh),interpolation=cv2.INTER_AREA)/255; o=o if skia.kN32_ColorType==skia.kRGBA_8888_ColorType else o[...,[2,1,0,3]]; f=np.dstack([f[...,:3]*(1-o[...,3:])+o[...,:3],h[...,3]]); wr(Q+'head_laugh.png',f)
# ================================ sparrows ================================
sys.path.insert(0,'scenes/s23'); import birds as B
K=dict(body=(188,164,138),wing=(142,98,62),tip=(66,46,36),hi=(226,202,166),neck=(120,74,48),line=(58,40,32)); FB=[(58,-20),(56,14),(28,34),(-14,34),(-52,14),(-58,-4),(-24,-24),(20,-30),(40,-34)]; FH=[[(50,-10),(10,-16),(-44,-4)],[(48,10),(10,18),(-40,10)],[(40,22),(0,28),(-30,18)]]
def sp(d,n):
    if n=='up': d.wing((42,-20),(62,-84),(34,-148),(2,-22),True,5,12); d.tail((-48,2),(-104,-6),15); d.body(FB,(62,-32),(92,-24),24,FH); d.wing((26,-16),(20,-88),(-30,-150),(-26,-8),False,5,12)
    elif n=='mid': d.wing((42,-20),(70,-58),(20,-112),(0,-22),True,5,12); d.tail((-48,2),(-106,0),19); d.body(FB,(62,-30),(92,-22),24,FH); d.wing((32,-8),(44,38),(-34,92),(-26,8),False,5,12)
    elif n=='down': d.tail((-48,2),(-104,10),15); d.body(FB,(62,-34),(92,-28),24,FH); d.wing((32,-10),(36,64),(-16,132),(-26,6),False,5,12)
    elif n=='fold': d.tail((-50,4),(-108,4),11); d.body(FB,(62,-24),(92,-18),24,FH); q=B.smooth([(24,-20),(20,10),(-30,26),(-84,14),(-50,-8)]); d.fill(q,K['wing'],4.5); d.strokes(q,[[(18,-8+j*8),(-24,2+j*7),(-70,10+j*3)] for j in range(4)],[K['hi'],K['tip'],K['body']],(4,7),(.45,.8))
    else:
        u=0 if n=='sit' else 46; d.tail((-44,30),(-100,40 if n=='sit' else 6),11); d.feet(8,72); d.body([(38,-24+u*.3),(56,8),(46,42),(12,58),(-28,50),(-54,28),(-36,-6),(4,-26)],(38,-36+u),(68,-30+u*1.35),25,[[(34,-10),(42,14),(22,44)],[(20,-10),(28,18),(4,48)]]); q=B.smooth([(12,-14),(12,18),(-24,42),(-80,44),(-52,18),(-20,-8)]); d.fill(q,K['wing'],4.5); d.strokes(q,[[(8,-4+j*9),(-22,10+j*9),(-66,34+j*4)] for j in range(4)],[K['hi'],K['tip'],K['body']],(4,7),(.45,.85))
for i,n in enumerate(('up','mid','down','fold','sit','peck')):
    N=360; b=np.zeros((N*2,N*2,4),np.uint8); su=skia.Surface(b); cv=su.getCanvas(); cv.scale(2,2); cv.translate(N/2,N/2); sp(B.Draw(cv,K,60+i),n); su.flushAndSubmit(); b=cv2.resize(b.astype(np.float32),(N//2,N//2),interpolation=cv2.INTER_AREA)/255; b=b if skia.kN32_ColorType==skia.kRGBA_8888_ColorType else b[...,[2,1,0,3]]; al=np.maximum(b[...,3:],1e-3); wr(Q+f'sparrow_{n}.png',np.dstack([b[...,:3]/al,b[...,3]]))
if len(sys.argv)>1:
    S=Image.new('RGB',(1900,1500),(150,120,150)); x=y=rh=0
    im=lambda q:Image.fromarray((np.clip(q,0,1)*255).astype(np.uint8))
    hc=hs.copy(); 
    for q in Z_[-1:]: al=q[...,3:]; hc=np.dstack([hc[...,:3]*(1-al)+q[...,:3]*al,np.maximum(hc[...,3],q[...,3])])
    h0=hs.copy(); q=Z_[0]; al=q[...,3:]; h0=np.dstack([h0[...,:3]*(1-al)+q[...,:3]*al,np.maximum(h0[...,3],q[...,3])])
    L=[im(h0[60:460,560:960]),im(hc[60:460,560:960])]+[Image.open(Q+n) for n in('thatcher/lower.png','thatcher/trunk.png','thatcher/head.png','thatcher/hold.png','thatcher/work.png','thatcher/mallet.png','boy/apron.png','boy/legL.png','boy/legR.png','boy/trunk.png','boy/head.png','boy/armL.png','boy/armR.png','bundle.png','head_laugh.png')]+[Image.open(Q+f'sparrow_{n}.png') for n in('up','mid','down','fold','sit','peck')]
    for i,q in enumerate(L):
        q=q.convert('RGBA'); q.thumbnail((400,400) if i<2 else (300,300)); 
        if x+q.width>1900: x=0; y+=rh+6; rh=0
        S.paste(q,(x,y),q); x+=q.width+6; rh=max(rh,q.height)
    S.save(sys.argv[1],quality=90)
