"""s17: the special drawings for the turn and the embrace (16.5 to 27.3 s). New rigs; sit_* and crest_col stay as they are, s18 uses them.
 turn = three quarters from behind, on his way round (bare ink only is ever seen).
 emb  = the seated Fool with drawn arms: rest (hands on the knees), open (palms out), hug (one hand closed round the shaft, one spread flat on the little back).
Also redraws the bare ink of the head, the ears and the tassels with the same pen as the body.   python scenes/s17/build_turn.py [turn emb ink]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import build_fool as B
from build_fool import *
def clothA(col,seed,amt=1.):
    n=.045*nz(1500,1500,70,seed)+.04*nz(1500,1500,16,seed+1)+.022*nz(1500,1500,5,seed+2); g=np.tile(skin[:750,:750],(2,2)); return np.array(col,np.float32)*(1+amt*n)[...,None]*(1+(g[...,None]-1)*.8)*(1+np.tanh(nz(1500,1500,100,seed+3))[...,None]*np.array([.02,.045,.08],np.float32))
PG['ochreA']=clothA((226,170,112),71,.8); PG['ochreB']=clothA((196,146,88),75); PG['fleshA']=clothA((246,188,146),79,.7)
_w=np.clip((nz(1500,1500,22,91)+.8*nz(1500,1500,7,92)-1.5)/.6,0,1)          # where the paint has rubbed thin
GRAIN=np.clip(1+.045*nz(1500,1500,3.2,93)+.050*nz(1500,1500,1.2,94)+.035*nz(1500,1500,9,95)+.10*_w,.72,1.22).astype(np.float32)
def paper(q,w,h): sk=skin[:h,:w,None] if h<=skin.shape[0] and w<=skin.shape[1] else 1.; return ((PAPER*(1+(sk-1)*.55))*(1-q[...,None])+INK*q[...,None]).clip(0,255)
def inked(fn):
    def f(al,o,k):
        h,w=al.shape; hh,ww=int(np.ceil(h/k)),int(np.ceil(w/k)); d=Sheet((0,0,ww,hh)); T=lambda p:[(x-o[0],y-o[1]) for x,y in p]; fn(d,T); g=np.clip(1-.16*np.clip(nz(hh,ww,2.2,11),-1,2)-.12*nz(hh,ww,26,12),.45,1.08); q=cv2.resize(np.clip(d.ink*g,0,1),(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1); return paper(q,w,h) if k==1 else cv2.resize(paper(np.zeros((hh,ww),np.float32),ww,hh),(w,h))*(1-q[...,None])+INK*q[...,None]
    return f
HO=(961.7,615.3); Hd=lambda *p:[(HO[0]+(x-10)/1.5,HO[1]+(y-10)/1.5) for x,y in p]; To=lambda *p:[(833+x-671,940+y-10) for x,y in p]
def head_ink(d,T):
    L=lambda q,w=9.,a=.92,t=.35:d.line(T(Hd(*q)),w,a,t)
    L([(62,150),(54,200),(64,262),(46,300),(35,336),(42,372),(60,398),(60,440),(78,484),(110,520),(150,538),(192,530),(232,502)]); L([(112,294),(92,335),(79,376),(92,402),(126,400),(160,381),(186,352),(185,323),(163,317),(148,333)],8.5); L([(118,350),(108,362),(112,374)],6,.8); L([(252,372),(256,420),(240,466)],5.5,.6,.1); L([(228,420),(236,442),(230,462)],4.5,.45,.1)
    L([(205,58),(262,84),(312,135),(345,205),(360,280),(355,355),(332,425),(290,485),(232,522)],10); L([(64,152),(120,120),(190,120),(258,148),(316,198),(348,250)],6,.75)
    for i in range(26):
        u=i/25; a=np.array([np.interp(u,[0,.25,.5,.75,1],[70,130,200,270,340]),np.interp(u,[0,.25,.5,.75,1],[148,118,120,156,226])]); b=np.array([np.interp(u,[0,.25,.5,.75,1],[112,176,244,308,350]),np.interp(u,[0,.25,.5,.75,1],[78,58,76,126,210])]); m=(a+b)/2+np.array([-5,3]); L([tuple(a),tuple(m),tuple(a+(b-a)*(.72+.24*(i%3)/2))],5.2,.85,.2)
    L([(122,72),(94,108),(62,150)],8); L([(122,72),(160,62),(205,58)],6,.7); L([(458,28),(472,95),(450,160),(420,205),(408,258),(428,306),(462,345),(474,402),(530,462),(598,528),(652,586)]); L([(652,586),(560,574),(470,592),(340,640),(230,690),(165,726)],10); L([(618,574),(556,560),(464,578),(330,626),(226,672)],4.5,.55); L([(128,556),(142,640),(165,724)],9); L([(110,522),(120,540),(128,556)],7)
    d.hatch(T(Hd((466,60),(462,130),(432,196),(414,250))),34,12,118,seed=61); d.hatch(T(Hd((462,352),(476,410),(536,472),(610,545))),36,12,118,seed=62); L([(300,520),(292,570),(270,610)],6,.6,.1); L([(380,470),(400,520),(400,560)],6,.6,.1); L([(405,120),(380,190),(380,260)],5.5,.5,.1)
def torso_ink(d,T):
    L=lambda q,w=9.5,a=.92,t=.35:d.line(T(To(*q)),w,a,t)
    L([(886,68),(800,96),(744,142),(714,230),(692,330),(686,430),(694,510),(717,570),(768,618)]); L([(768,618),(835,632),(918,648),(1008,642),(1080,622)],8); L([(1240,84),(1165,26),(1040,32),(920,40),(886,68)],7,.8)
    for q,w,a in STROKES['torso']: d.line(T(q),w,a,.2)
    [d.line(T([(x+12*np.cos(t),y+12*np.sin(t)) for t in np.linspace(.4,6.5,9)]),6,.9) for x,y in((1036,1322),(1016,1381))]; d.hatch(T(To((700,350),(694,450),(706,540),(745,600))),30,14,-62,seed=63)
def ear_ink(n):
    def f(al,o,k): h,w=al.shape; q=contour_ink(al,k,8,7,seed=len(n)*7); d=Sheet((0,0,w,h)); [d.line([(w*a,h*b) for a,b in q2],5.5,.7,.1) for q2 in ([[(.35,.2),(.42,.45),(.45,.72)],[(.6,.22),(.58,.45),(.5,.66)]] if n=='earL' else [[(.30,.80),(.42,.52),(.66,.28)],[(.52,.72),(.62,.52),(.82,.34)]])]; return paper(np.maximum(q,d.ink).clip(0,1),w,h)
    return f
def tas_ink(n):
    def f(al,o,k): h,w=al.shape; q=cord_ink(n); return paper(q,w,h)
    return f
DRAWN.update(head=inked(head_ink),torso=inked(torso_ink),earL=ear_ink('earL'),earR=ear_ink('earR'),**{n:tas_ink(n) for n in('tasL','tasR','tasA','tasB','tasC','tasD')})
def smoothink(rgba,s=2.0): a=rgba.astype(np.float32); q=np.clip((PAPER.sum()-a[...,:3].sum(-1))/(PAPER.sum()-INK.sum()),0,1); q=np.clip((G(q,s)-.36)/.2,0,1); m=(q>.4).astype(np.uint8); n,lb,st,_=cv2.connectedComponentsWithStats(m,connectivity=8); kp=np.ones(n,bool); kp[1:]=np.hypot(st[1:,2],st[1:,3])>20; q=q*kp[lb]; h,w=q.shape; return np.dstack([paper(q*.94,w,h),a[...,3]]).clip(0,255).astype(np.uint8)
# ------------------------------------------------ forms: a filled shape that hides what is behind it, with an even pen line round it
def form(d,m,pig,w=8.5,shade=.18,rim=5,al=.92,seed=1):
    ct,_=cv2.findContours((m>.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); f=np.zeros((d.h,d.w),np.uint8); cv2.drawContours(f,ct,-1,1,-1); m=np.maximum(m,cv2.erode(f,np.ones((3,3),np.uint8)).astype(np.float32))
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*rim+1,)*2); d.al=np.maximum(d.al,G(cv2.dilate(m,k),.9)); mi=lambda a:np.where(a%3000<1500,a%3000,2999-a%3000); t=PG[pig][mi(np.arange(d.h)+d.y)][:,mi(np.arange(d.w)+d.x)]; b=(m>.5).astype(np.uint8); di=cv2.distanceTransform(b,cv2.DIST_L2,5); do=cv2.distanceTransform(1-b,cv2.DIST_L2,5); t=t*GRAIN[mi(np.arange(d.h)+d.y)][:,mi(np.arange(d.w)+d.x)][...,None] if pig[-1] in 'AB' else t*(1+(GRAIN[mi(np.arange(d.h)+d.y)][:,mi(np.arange(d.w)+d.x)][...,None]-1)*.4); edge=np.exp(-di/16.)*shade; d.col=d.col*(1-m[...,None])+t*(1-edge[...,None])*m[...,None]; d.ink*=1-m
    sd=di-do; ww=w*(1+.13*nz(d.h,d.w,34,seed)); d.ink=np.maximum(d.ink,np.clip((ww*.5-np.abs(sd-w*.30))/1.3+.5,0,1)*al); return m
def tube(d,p,r,ss=3):
    c=spl(p,20); u=np.linspace(0,1,len(c)); R=np.interp(u,np.linspace(0,1,len(r)),r); z=np.zeros((d.h*ss,d.w*ss),np.uint8)
    for (x,y),q in zip(c,R): cv2.circle(z,(int(round((x-d.x)*ss)),int(round((y-d.y)*ss))),int(round(q*ss)),255,-1,cv2.LINE_AA)
    return cv2.resize(z,(d.w,d.h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
class At:
    """hand coordinates: the wrist is (0,0), the fingers point up; placed on the card"""
    def __init__(s,x,y,deg,k=1.,flip=False): a=np.radians(deg); s.R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])@np.diag([-k if flip else k,k]); s.o=np.array([x,y]); s.k=k
    def __call__(s,*p): return [tuple(s.R@np.array(q,float)+s.o) for q in p]
def hand_open(d,A,seed=1):
    """the palm, offered: five fingers spread. thumb on +x"""
    k=A.k; m=d.poly(spl(A((-26,16),(-40,-30),(-48,-78),(-38,-104),(0,-112),(40,-104),(50,-70),(42,-26),(26,16)),closed=True))
    for p,r in((((-34,-84),(-52,-128),(-66,-164)),(16,14.5,12)),(((-14,-92),(-24,-150),(-30,-198)),(17,15.5,12.5)),(((12,-94),(13,-156),(15,-212)),(17.5,16,13)),(((36,-88),(48,-144),(60,-194)),(17,15.5,12.5)),(((28,-26),(66,-58),(92,-104)),(23,18,13))): m=np.maximum(m,tube(d,A(*p),[q*k for q in r]))
    m=np.clip((G(m,1.6)-.5)*3+.5,0,1); form(d,m,'fleshA',7.5,seed=seed); L=lambda *p,w=5.,a=.7:d.line(A(*p),w,a,.1)
    L((-38,-72),(-6,-86),(34,-90)); L((-42,-46),(-8,-58),(24,-76)); L((10,2),(8,-34),(26,-62),(46,-72))
    for p in(((-46,-128),(-60,-124)),((-18,-150),(-32,-146)),((4,-152),(22,-152)),((40,-146),(56,-140)),((66,-72),(76,-64))): L(*p,w=4,a=.55)
def hand_flat(d,A,spread=1.,seed=2,nails=True):
    """the back of the hand, laid flat. thumb on +x"""
    k=A.k; m=d.poly(spl(A((-26,16),(-42,-34),(-48,-84),(-36,-106),(0,-114),(38,-106),(48,-70),(40,-26),(26,16)),closed=True)); s=spread
    F=[(((26,-24),(62,-60),(84,-112)),(22,17,12.5)),(((-34,-86),(-34-22*s,-134),(-34-34*s,-176)),(16,14.5,12)),(((38,-88),(38+13*s,-146),(38+20*s,-196)),(17,15.5,12.5)),(((-12,-94),(-12-9*s,-154),(-12-15*s,-206)),(17,15.5,12.5)),(((13,-96),(13+2*s,-160),(13+3*s,-218)),(17.5,16,13))]
    m=np.zeros_like(m); 
    for p,r in F: m=np.maximum(m,tube(d,A(*p),[q*k for q in r]))
    pm=d.poly(spl(A((-26,16),(-40,-34),(-46,-84),(-34,-100),(0,-106),(36,-100),(46,-70),(38,-26),(26,16)),closed=True)); m=np.maximum(m,pm); n,lb,st,_=cv2.connectedComponentsWithStats((m<.5).astype(np.uint8)); m=np.where(np.isin(lb,[i for i in range(1,n) if st[i,4]<400]),1.,m).astype(np.float32); m=np.clip((G(m,1.6)-.5)*3+.5,0,1); d.ink*=1-m; form(d,m,'fleshA',7.5,seed=seed); L=lambda *p,w=5.,a=.7:d.line(A(*p),w,a,.1)
    for x in(-34,-12,13,37): L((x-8,-92),(x,-100),(x+8,-93),w=4.5,a=.6)
    for p,r in F[1:]: a,b,c=[np.array(q) for q in p]; e=c-b; e=e/np.hypot(*e); n=np.array([-e[1],e[0]]); L(tuple(b+n*8),tuple(b-n*8),w=4,a=.5); (L(tuple(c+n*7-e*3),tuple(c+e*5),tuple(c-n*7-e*3),w=4,a=.55) if nails else 0)
def hand_fist(d,A,seed=3):
    """closed round a shaft that runs through (0,0) up and down; the arm comes from -x. the four fingers lie across the front"""
    k=A.k; form(d,d.poly(spl(A((-118,-26),(-84,-52),(-48,-62),(-26,-40),(-22,30),(-46,62),(-86,52),(-122,26)),closed=True)),'fleshA',7.5,seed=seed)
    for i,(y,x1) in enumerate(((54,34),(27,41),(0,44),(-27,40))): form(d,tube(d,A((-52,y-6),(-14,y+3),(x1,y)),[16.5*k,16*k,14*k]),'fleshA',7,seed=seed+i); d.line(A((-22,y-9),(-18,y),(-21,y+9)),4.5,.55,.1); d.line(A((x1-5,y-8),(x1+4,y),(x1-5,y+7)),4,.5,.1)
    form(d,tube(d,A((-74,-34),(-36,-62),(8,-74)),[19*k,16.5*k,13*k]),'fleshA',7,seed=seed+7); d.line(A((-36,-72),(-30,-62),(-33,-52)),4.5,.5,.1)
def sleeve(d,o,pig,mouth,lin,folds,hat,seed):
    form(d,d.poly(spl(mouth,closed=True)),lin,8,shade=.42,seed=seed); form(d,d.poly(spl(o,closed=True)),pig,9.3,seed=seed+1); [d.line(q,6,.62,.1) for q in folds]; [d.hatch(q,ln,13,an,seed=seed+3+i) for i,(q,ln,an) in enumerate(hat)]
def cuff(d,a,b,r,pig,seed=5):
    form(d,tube(d,[a,((a[0]+b[0])/2,(a[1]+b[1])/2),b],[r*1.12,r,r*.92]),pig,7.5,seed=seed)
MX=lambda sg:(lambda x:x if sg<0 else 2286-x)          # the other arm is the mirror image, about x=1143
def arms(s):
    for sg,n in((-1,'aL'),(1,'aR')):
        X=MX(sg); P=lambda *q:[(X(x),y) for x,y in q]; pig,lin,un=('blue','ochreB','blue2') if sg<0 else ('ochreA','blue2','ochreB'); pv=(888,1128) if sg<0 else (1398,1128); bx=lambda a,b,c,e:(a,b,c,e) if sg<0 else (2286-c,b,2286-a,e)
        def rest(d):
            hand_flat(d,At(X(716),1628,205*(1 if sg<0 else -1),.92,flip=sg<0),.7,seed=11); cuff(d,P((760,1580))[0],P((722,1622))[0],34,un)
            sleeve(d,P((908,1086),(838,1106),(782,1206),(738,1330),(702,1460),(676,1572),(716,1606),(790,1640),(850,1690),(884,1640),(886,1520),(884,1390),(896,1260),(912,1170)),pig,P((676,1572),(690,1612),(752,1664),(850,1690),(796,1632),(724,1592)),lin,[P((850,1150),(800,1270),(770,1400)),P((872,1240),(836,1370),(826,1500)),P((742,1400),(800,1440),(862,1440)),P((730,1480),(790,1520),(860,1530))],[(P((772,1232),(734,1350),(700,1476),(682,1560)),38,-62*(1 if sg<0 else -1))],20)
        draw(s,n+'_rest',bx(520,1040,960,1900),rest,pv,'torso',9 if sg<0 else 8,(X(720),1600,.12,X(888),1100,.36))
        def opn(d):
            hand_open(d,At(X(508),1086,-34*(1 if sg<0 else -1),1.12,flip=sg>0),seed=12); cuff(d,P((600,1160))[0],P((522,1100))[0],36,un)
            sleeve(d,P((908,1084),(826,1112),(730,1160),(650,1170),(588,1138),(548,1100),(556,1190),(572,1290),(610,1400),(662,1452),(742,1404),(826,1336),(884,1270),(908,1180)),pig,P((548,1100),(524,1150),(524,1250),(556,1360),(610,1436),(662,1452),(612,1380),(584,1270),(570,1170)),lin,[P((850,1140),(760,1200),(670,1230)),P((860,1210),(770,1290),(690,1330)),P((620,1200),(630,1290),(660,1380)),P((880,1160),(840,1200),(820,1250))],[(P((900,1226),(836,1324),(748,1394),(672,1444)),42,62*(1 if sg<0 else -1)),(P((640,1176),(700,1172),(790,1134)),26,-70*(1 if sg<0 else -1))],30)
        draw(s,n+'_open',bx(300,760,970,1500),opn,pv,'torso',9 if sg<0 else 8,(X(510),1090,.05,X(888),1130,.36))
    def hu(d): form(d,d.poly(spl([(910,1086),(836,1104),(764,1190),(690,1310),(640,1420),(668,1500),(760,1500),(830,1400),(880,1290),(914,1180)],closed=True)),'blue',9.3,seed=40); d.line([(850,1150),(770,1270),(720,1390)],6,.6,.1); d.line([(872,1240),(810,1350),(770,1440)],6,.55,.1); d.hatch([(756,1204),(690,1318),(648,1420)],38,13,-62,seed=41)
    draw(s,'aL_hugU',(600,1040,960,1540),hu,(888,1128),'torso',9,(720,1450,.10,888,1100,.36))
    def hl(d):
        cuff(d,(830,1520),(890,1552),38,'blue2'); hand_fist(d,At(980,1560,-6,1.12))
        sleeve(d,[(652,1384),(716,1366),(790,1418),(856,1480),(894,1516),(880,1600),(850,1690),(806,1780),(748,1744),(690,1650),(644,1530),(632,1440)],'blue',[(894,1516),(916,1556),(908,1640),(874,1730),(806,1780),(846,1690),(876,1600)],'ochreB',[[(700,1430),(780,1500),(850,1560)],[(690,1500),(760,1580),(820,1630)],[(676,1440),(700,1540),(750,1640)]],[([(640,1520),(690,1642),(746,1736),(800,1770)],42,-64),([(720,1374),(790,1424),(850,1480)],24,70)],42)
    draw(s,'aL_hug',(590,1330,1090,1820),hl,(690,1420),'aL_hugU',9.6,(980,1560,.0,660,1500,.16))
    def hr(d):
        hand_flat(d,At(1000,1178,-66,1.14),1.05,seed=14); cuff(d,(1080,1222),(1008,1184),38,'ochreB')
        sleeve(d,[(1392,1086),(1452,1112),(1502,1226),(1530,1364),(1512,1480),(1444,1546),(1350,1566),(1250,1590),(1160,1640),(1112,1596),(1080,1480),(1056,1350),(1040,1240),(1052,1172),(1130,1212),(1230,1250),(1318,1274),(1350,1220),(1362,1140)],'ochreA',[(1052,1172),(1012,1230),(1012,1340),(1040,1470),(1090,1580),(1160,1640),(1108,1560),(1076,1440),(1054,1310)],'blue2',[[(1420,1160),(1450,1290),(1440,1420)],[(1470,1240),(1486,1370),(1450,1470)],[(1330,1290),(1390,1330),(1440,1400)],[(1100,1260),(1200,1320),(1320,1350)],[(1100,1330),(1190,1410),(1310,1450)],[(1130,1440),(1200,1500),(1290,1510)]],[([(1500,1240),(1526,1364),(1506,1476),(1440,1540),(1340,1562),(1240,1590)],44,62)],50)
    draw(s,'aR_hug',(700,960,1560,1680),hr,(1398,1128),'torso',9.3,(900,1130,.0,1440,1200,.34))
def emb():
    B.CLEAN=True; s=B.sit('emb',arms=False,rim=0)
    def flank(d): form(d,d.poly(spl([(1250,985),(1370,1000),(1440,1070),(1446,1170),(1424,1300),(1384,1430),(1304,1532),(1244,1550),(1180,1520),(1180,1000)],closed=True)),'blue',9.3,seed=60); d.hatch([(1440,1180),(1420,1300),(1380,1430),(1320,1535)],50,13,62,seed=61)
    draw(s,'flank',(1140,950,1480,1640),flank,(1112,1600),'torso',6.9,(1130,1610,.10,1130,1000,.44)); arms(s); s.save((1130,1850),1250)
    for n in('shoeL','shoeR'): f=f'{OUT}emb_line/{n}.png'; Image.fromarray(smoothink(np.asarray(Image.open(f)))).save(f)
    for n in('tasC','tasD'): f=f'{OUT}emb_line/{n}.png'; a=np.asarray(Image.open(f)); al=a[...,3]/255.; q=np.clip((9-np.abs(cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5)-9)*2.2)/3,0,1)*.9; h,w=al.shape; b=smoothink(a)[...,:3]; Image.fromarray(np.dstack([np.minimum(paper(q,w,h),b),a[...,3]]).clip(0,255).astype(np.uint8)).save(f)
def turn():
    B.CLEAN=True; s=Set('turn')
    def seat(d):
        form(d,d.poly(spl([(1120,1640),(1290,1650),(1430,1700),(1500,1780),(1470,1846),(1330,1856),(1160,1850),(1060,1760)],closed=True)),'blue2',9.3,seed=70); d.hatch([(1496,1784),(1462,1836),(1330,1848)],38,13,70,seed=71)
        form(d,d.poly(spl([(1100,1630),(940,1628),(780,1664),(660,1726),(610,1796),(660,1850),(820,1862),(1000,1852),(1180,1850),(1240,1740)],closed=True)),'ochre2',9.3,seed=72); d.line([(760,1690),(700,1742),(680,1800)],6,.55,.1); d.line([(980,1660),(880,1690),(800,1740)],6,.5,.1); d.hatch([(640,1836),(800,1854),(980,1846),(1140,1846)],36,14,-70,seed=73)
    draw(s,'seat',(560,1580,1560,1910),seat,(1130,1700),None,1,(0,0,.1,1,1,.3))
    def skirt(d):
        o=[(1010,1556),(960,1620),(880,1690),(800,1748),(870,1790),(980,1800),(1100,1842),(1230,1868),(1360,1850),(1500,1862),(1440,1760),(1360,1650),(1300,1556),(1150,1580)]; form(d,d.poly(spl(o,closed=True)),'ochre',9.5,seed=74); [d.line(f,6.5,.72,.12) for f in([(1060,1600),(1010,1690),(930,1770)],[(1120,1606),(1090,1710),(1030,1800)],[(1180,1606),(1190,1720),(1170,1840)],[(1230,1600),(1280,1720),(1310,1840)],[(1270,1590),(1350,1700),(1430,1830)])]; d.hatch([(1316,1580),(1390,1700),(1470,1830)],44,13,118,seed=75)
        b=[(1004,1594),(1080,1618),(1170,1622),(1250,1610),(1312,1586)]; q=np.vstack([spl(b),spl([(x,y+24) for x,y in b])[::-1]]); form(d,d.poly(q),'gold',6,seed=76); [d.line([(x,y+3),(x+7,y+21)],4,.7) for x,y in [(np.interp(u,[0,.25,.5,.75,1],[p[0] for p in b]),np.interp(u,[0,.25,.5,.75,1],[p[1] for p in b])) for u in np.linspace(.04,.96,15)]]
    draw(s,'skirt',(760,1500,1550,1910),skirt,(1130,1600),'seat',6,(0,0,.1,1,1,.3))
    def far(d): hand_flat(d,At(790,1640,212,.86),.6,seed=77); form(d,d.poly(spl([(980,1120),(900,1200),(840,1340),(790,1480),(760,1590),(820,1650),(900,1640),(960,1500),(1010,1300)],closed=True)),'blue',9.3,seed=78); d.line([(930,1240),(880,1380),(840,1520)],6,.6,.1); d.hatch([(886,1220),(832,1350),(778,1500),(766,1580)],34,13,-62,seed=79)
    draw(s,'armF',(640,1060,1060,1860),far,(985,1140),'torso',5.5,(0,0,.1,1,1,.3))
    def torso(d):
        o=[(1040,1000),(972,1050),(938,1140),(930,1260),(952,1390),(984,1500),(1008,1596),(1150,1622),(1306,1594),(1330,1490),(1364,1370),(1380,1240),(1366,1120),(1318,1040),(1240,1000),(1130,985)]; form(d,d.poly(spl(o,closed=True)),'ochre',9.5,seed=80); d.line([(1290,1050),(1310,1180),(1296,1320),(1262,1460),(1240,1600)],6.5,.8); [d.line(q,6,.6,.1) for q in([(960,1200),(990,1300),(1000,1400)],[(1000,1500),(1060,1540),(1130,1550)],[(1330,1420),(1290,1500),(1220,1540)])]; d.hatch([(1376,1160),(1372,1290),(1340,1420),(1312,1540)],48,13,62,seed=81)
    draw(s,'torso',(890,950,1420,1660),torso,(1130,1600),'seat',7,(0,0,.1,1,1,.3))
    def near(d):
        hand_flat(d,At(968,1628,-128,.98),.7,seed=82); cuff(d,(1040,1590),(976,1624),36,'ochre2'); sleeve(d,[(1150,1076),(1090,1110),(1058,1210),(1048,1340),(1030,1450),(990,1540),(972,1590),(1040,1640),(1120,1690),(1190,1680),(1240,1580),(1262,1440),(1262,1290),(1246,1160),(1210,1090)],'ochre',[(972,1590),(966,1622),(1020,1676),(1100,1706),(1190,1680),(1110,1672),(1030,1626)],'blue2',[[(1130,1150),(1110,1290),(1110,1420)],[(1190,1180),(1200,1330),(1170,1480)],[(1080,1430),(1140,1470),(1210,1460)],[(1040,1520),(1110,1570),(1200,1570)]],[([(1240,1180),(1256,1310),(1252,1450),(1226,1580)],46,62)],83)
    draw(s,'armN',(740,1040,1300,1760),near,(1170,1120),'torso',9,(0,0,.1,1,1,.3))
    U=lambda *q:[(x+282,y-8) for x,y in q]
    def give(op):
        def f(d):
            if op: hand_open(d,At(790,1078,-52,1.08,flip=False),seed=12)
            cuff(d,U((600,1160))[0],U((522,1100))[0],36,'ochreB'); sleeve(d,U((908,1084),(826,1112),(730,1160),(650,1170),(588,1138),(548,1100),(556,1190),(572,1290),(610,1400),(662,1452),(742,1404),(826,1336),(884,1270),(908,1180)),'ochreA',U((548,1100),(524,1150),(524,1250),(556,1360),(610,1436),(662,1452),(612,1380),(584,1270),(570,1170)),'blue2',[U((850,1140),(760,1200),(670,1230)),U((860,1210),(770,1290),(690,1330)),U((620,1200),(630,1290),(660,1380))],[(U((900,1226),(836,1324),(748,1394),(672,1444)),42,62)],30)
            if not op: hand_fist(d,At(752,1050,218,1.05,flip=True))
        return f
    draw(s,'armH',(560,820,1260,1500),give(False),(1170,1120),'torso',9,(0,0,.1,1,1,.3)); draw(s,'armG',(560,760,1260,1500),give(True),(1170,1120),'torso',9,(0,0,.1,1,1,.3))
    s.node('neck',(1150,1040),'torso'); d0=[(1034,1010),(980,1036),(916,1080),(1010,1128),(1140,1152),(1280,1136),(1386,1086),(1326,1034),(1270,1004),(1200,1024),(1120,1030)]
    def cape(d): form(d,d.poly(spl(d0,closed=True)),'ochre',9.5,seed=90); d.line([(940,1080),(1016,1114),(1140,1136),(1276,1120),(1360,1084)],4.5,.55); d.hatch([(1378,1078),(1322,1040),(1280,1014)],32,13,-80,seed=91); d.hatch([(1060,1036),(1130,1042),(1200,1034)],20,14,-8,seed=92,al=.45); d.line([(1290,1020),(1306,1070),(1300,1126)],6,.7)
    draw(s,'cape',(880,960,1430,1190),cape,(1150,1040),'torso',12.8,(0,0,.4,1,1,.5))
    s.kitpart('head','neck',12,(1150,1060,.44,1150,620,.60),pivot=(1150,1040),clip=[(860,560),(1500,560),(1500,900),(1300,960),(1262,1010),(1262,1060),(1010,1060),(1010,1010),(960,940),(860,900)]); s.faces(12); headgear(s)
    s.kitpart('earL','neck',11,(1024,668,.58,970,600,.64)); s.kitpart('tasL','earL',14,(957,600,.64,870,860,.74)); s.kitpart('earR','neck',11,(1255,782,.58,1340,700,.64)); s.kitpart('tasR','earR',14,(1370,692,.64,1500,980,.74)); s.save((1130,1850),1250)
def ink():
    import os; src=OUT+'crest_line_r1.png'; (None if os.path.exists(src) else shutil.copy(OUT+'crest_line.png',src)); Image.fromarray(smoothink(np.asarray(Image.open(src)),1.7)).save(OUT+'crest_line.png')
    for n in('head','earL','earR','tasL','tasR'): kit(n); f=f'{OUT}back_line/{n}.png'; g=f'{OUT}turn_line/{n}.png'; print(n,Image.open(f).size,Image.open(g).size); (shutil.copy(g,f) if Image.open(f).size==Image.open(g).size else print('size differs, kept'))
if __name__=='__main__':
    for f in sys.argv[1:] or ['turn','emb','ink']: globals()[f](); print('done',f)
