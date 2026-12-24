"""s22, round c1: the second set of cuts (after parts.py): whole arms for warp22, a clean chest, the head that looks round, jug, loaves, hay he sinks into, fork, butterflies.
python scenes/s22/parts2.py [names]"""
import cv2,numpy as np,json,sys,os,math,skia
sys.path.insert(0,'scenes/s22'); sys.path.insert(0,'tools'); cv2.setNumThreads(4)
import parts as Q
from parts import P,H,W,poly,line,PL,D,mask,smooth,un,cap,disc,part,out,NS,XX,YY,META
f32=np.float32; G=lambda a,s: cv2.GaussianBlur(a.astype(f32),(0,0),s)
inv=lambda *q: 255-np.maximum.reduce(q)
def nc(im,w,g): return G(im*w[...,None],g)/np.maximum(G(w,g),1e-4)[...,None]
def cleanred():
    """where rod and shaft were painted out the red stayed grey, blue and smeared: give it the tone of the cloth beside it and the grain of clean cloth"""
    c=NS.copy(); z=np.maximum.reduce([line([(1590,815),(1562,858),(1545,905),(1520,955),(1500,1000)],46),line([(1398,1000),(1450,990),(1476,1000)],38),line([(1545,880),(1500,935),(1450,1000),(1400,1060),(1352,1100)],22)]).astype(f32)/255
    body=smooth(mask('red'))>230; red=((c[...,2]-c[...,1])>40)&(c[...,2]-c[...,0]>40)&body; bad=np.clip((60-(c[...,2]-np.maximum(c[...,1],c[...,0])))/20,0,1)*G(z,3)
    ok=(red&(z<.02)).astype(f32); lo=G(c,9); tone=nc(c,ok,16); wt=np.clip(G(ok,16)*6,0,1)[...,None]; tone=tone*wt+nc(c,ok,40)*(1-wt); hi=c-lo
    grain=np.roll(hi,(-70,-95),(0,1)); k=np.clip(G(z,5)*1.25,0,1)[...,None]; b=np.clip(G(bad,1.2)*1.3,0,1)[...,None]; h2=hi*(1-b)+grain*b
    n=c*(1-k)+(tone*.98+h2*.9)*k
    # the line of the belt runs through again
    s=line([(1392,966),(1440,975),(1480,979),(1520,975),(1560,962)],4.5).astype(f32)/255*np.clip((XX-1420)/20,0,1)*np.clip((1565-XX)/20,0,1); s=G(s,1.)[...,None]*.55*(.8+.4*np.random.RandomState(1).rand(H,W,1).astype(f32)); return n*(1-s)+np.array([42,34,78],f32)*s
def red():
    C=cleanred(); A=smooth(mask('red'))
    hat=un([(1380,595),(1662,595),(1662,652),(1650,653),(1612,672),(1562,686),(1510,695),(1460,697),(1420,694),(1408,688),(1383,680)]); hd=un([(1440,668),(1442,722),(1456,735),(1472,741),(1480,752),(1500,763),(1530,765),(1556,756),(1574,737),(1586,718),(1598,722),(1608,725),(1622,708),(1622,668),(1440,668)])
    uR=un([(1402,752),(1404,866),(1396,890),(1362,912),(1335,902),(1300,900),(1276,892),(1270,870),(1330,785),(1370,758)]); fR=un([(1276,884),(1300,884),(1335,884),(1362,890),(1366,922),(1342,967),(1302,1030),(1300,1062),(1285,1077),(1240,1097),(1200,1104),(1200,1075),(1240,1015),(1258,930)])
    uL=un([(1600,736),(1702,736),(1702,900),(1652,925),(1610,915),(1560,918),(1558,880),(1566,836),(1572,800),(1586,772)]); fL=un([(1560,904),(1610,900),(1654,910),(1642,946),(1612,985),(1562,1025),(1564,1050),(1530,1072),(1482,1070),(1473,1045),(1500,1003),(1520,998),(1535,965),(1553,925)])
    lg=un([(1286,1100),(1312,1104),(1345,1114),(1400,1129),(1425,1137),(1425,1405),(1190,1405),(1190,1250),(1286,1120)],[(1553,1102),(1590,1073),(1640,1057),(1676,1054),(1702,1060),(1692,1235),(1550,1235)])
    m=lambda *q: A*np.minimum.reduce([x/255 for x in q]); noblue=np.where(XX>1600,np.clip((NS[...,2]-NS[...,0]-20)/20,0,1),1)*255
    part('red','torso',m(noblue,inv(hat,hd,uR,fR,uL,fL,lg,un([(1330,845),(1383,860),(1386,900),(1382,935),(1330,962)]))),un([(1586,722),(1612,726),(1645,750),(1656,800),(1660,870),(1650,950),(1640,1010),(1560,1072),(1476,1072),(1470,1010),(1540,900)],[(1470,735),(1590,715),(1590,770),(1480,775)],[(1390,760),(1406,752),(1408,870),(1392,900),(1384,880)]),rgb=C)
    a=cv2.imread(D+'red/torso.png',-1).astype(f32); x,y=META['red/torso']; h,w=a.shape[:2]; a[...,3]*=1-G(un([(1424,690),(1484,690),(1486,746),(1468,744),(1448,739),(1424,748)]),1.2)[y:y+h,x:x+w]/255; cv2.imwrite(D+'red/torso.png',a.astype(np.uint8))      # the hair stood there
    hip()
    a=cv2.imread(D+'raw/red_scythe.png',-1).astype(f32); x,y=json.load(open(D+'raw/red_scythe.json'))['origin']; h,w=a.shape[:2]; k=G(un([(1468,1008),(1520,1022),(1520,1060),(1480,1050),(1462,1030)]),2)[y:y+h,x:x+w,None]/255; L=a[...,:3].mean(-1,keepdims=True); a[...,:3]=a[...,:3]*(1-k)+np.minimum(L*.62,92)*np.array([.66,.92,1.16],f32)*k; cv2.imwrite(D+'red/scythe.png',a.astype(np.uint8)); META['red/scythe']=[x,y]      # the end of the grip was painted with the hand on it
    part('red','armRw',m(np.maximum(uR,fR)))
    # the left arm grows out of the shoulder without an edge
    melt=np.clip((XX-(1566+np.clip((846-YY)*.55,0,60)))/26,0,1)*255; melt=np.where(YY>880,255,np.where(YY>846,np.maximum(melt,np.clip((YY-846)/34,0,1)*255),melt))
    skin=np.clip((66-(NS[...,2]-NS[...,1]))/12,0,1)*255; skin=cv2.morphologyEx(skin.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)).astype(f32); hz=un([(1470,1000),(1492,1006),(1522,1008),(1545,1018),(1562,1034),(1570,1080),(1470,1080)]); fL=np.where(hz>0,np.minimum(fL,G(skin,1)),fL)
    part('red','armLw',np.minimum(m(np.maximum(uL,fL)),melt.astype(f32)))
def hip():
    """the cloth under his left arm, seen only when the arm swings away: tone from round about, strokes from the clean side of the skirt, and the belt"""
    a=cv2.imread(D+'red/torso.png',-1).astype(f32); x,y=META['red/torso']; h,w=a.shape[:2]; X,Y=XX[:h,:w]+x,YY[:h,:w]+y; z=G(un([(1486,985),(1535,905),(1590,870),(1664,884),(1652,985),(1596,1040),(1540,1062),(1486,1060)]),4)[y:y+h,x:x+w]/255; c=a[...,:3]; al=(a[...,3]>200).astype(f32); ok=al*(z<.05); t=nc(c,ok,22); wt=np.clip(G(ok,22)*5,0,1)[...,None]; t=t*wt+nc(c,ok,60)*(1-wt)
    src=(c-nc(c,al,8)); g=np.zeros_like(c); dx,dy=-92,-98; yy=np.clip(np.arange(h)+dy,0,h-1); xx=np.clip(np.arange(w)+dx,0,w-1); g=src[yy][:,xx]; shade=1-.16*np.clip((X-1500)/140,0,1); n=t*shade[...,None]+g*.8; b=line([(1500,979),(1545,975),(1600,966),(1662,946)],4.)[y:y+h,x:x+w].astype(f32)/255*.5; n=n*(1-b[...,None])+np.array([42,34,78],f32)*b[...,None]; a[...,:3]=c*(1-z[...,None])+n*z[...,None]; cv2.imwrite(D+'red/torso.png',np.clip(a,0,255).astype(np.uint8))
def look():
    """the August reaper of the same book, in the same straw hat: mirrored he looks to the left"""
    a=cv2.imread('research/raw/landscapes/spinola_aug_reaping.jpg').astype(f32); x0,y0=1710,4540; c=a[y0:y0+220,x0:x0+320]; h,w=c.shape[:2]
    pg=[(1732,4622),(1736,4612),(1750,4603),(1772,4597),(1789,4594),(1797,4585),(1806,4575),(1820,4566),(1842,4561),(1866,4561),(1890,4565),(1910,4572),(1926,4581),(1940,4596),(1948,4612),(1956,4628),(1970,4641),(1985,4654),(2000,4667),(1996,4671),(1984,4668),(1960,4660),(1944,4657),(1930,4654),(1927,4664),(1923,4677),(1915,4690),(1903,4701),(1890,4712),(1875,4720),(1857,4722),(1840,4718),(1826,4708),(1816,4694),(1806,4682),(1792,4676),(1774,4668),(1758,4659),(1748,4652),(1739,4643),(1732,4632)]
    k=8; al=np.zeros((h*k,w*k),np.uint8); q=np.array(pg,float)-[x0,y0]; from scipy.interpolate import splprep,splev
    cv2.fillPoly(al,[(q*k).astype(np.int32)],255); al=cv2.resize(al,(w,h),interpolation=cv2.INTER_AREA).astype(f32); al=np.clip((G(al,1.6)/255-.5)*2.2+.5,0,1)*255
    # skin of the July man
    yy,xx=np.mgrid[0:h,0:w]; face=poly_(h,w,[(1826,4664),(1850,4640),(1880,4660),(1905,4660),(1915,4680),(1890,4706),(1860,4714),(1838,4704)],x0,y0); me=NS[706:745,1476:1560].reshape(-1,3).mean(0); he=c[face>0].mean(0); fk=G(poly_(h,w,[(1818,4650),(1850,4622),(1930,4640),(1928,4668),(1905,4706),(1865,4724),(1835,4716),(1815,4690)],x0,y0),3)[...,None]/255; g=1+(me/he-1)*.75; c=c*(1-fk)+c*g*fk
    lum=c.mean(-1,keepdims=True); c=lum+(c-lum)*1.08; c=(c-105)*1.06+105
    c=c[:,::-1]; al=al[:,::-1]
    rgb=np.zeros((H,W,3),f32); av=np.zeros((H,W),f32); rgb[600:600+h,1300:1300+w]=np.clip(c,0,255); av[600:600+h,1300:1300+w]=al; out('red','look',rgb,av); print('chin of look at',1300+w-1-(1870-x0),600+4722-y0)
def poly_(h,w,p,x0,y0): z=np.zeros((h,w),np.uint8); cv2.fillPoly(z,[(np.array(p)-[x0,y0]).astype(np.int32)],255); return z
class Brush:
    """a small canvas in P pixels, 4 times as fine"""
    def __init__(s,x0,y0,w,h,k=4): s.o=(x0,y0); s.k=k; s.a=np.zeros((h*k,w*k,4),np.uint8); s.f=skia.Surface(s.a); s.c=s.f.getCanvas(); s.c.scale(k,k); s.c.translate(-x0,-y0); s.w,s.h=w,h
    def path(s,pts,closed=True):
        n=len(pts); p=skia.Path(); g=lambda i: pts[i%n] if closed else pts[max(0,min(n-1,i))]; p.moveTo(*pts[0])
        for i in range(n if closed else n-1): a,b,c,d=g(i-1),g(i),g(i+1),g(i+2); p.cubicTo(b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6,c[0]-(d[0]-b[0])/6,c[1]-(d[1]-b[1])/6,*c)
        if closed: p.close()
        return p
    def fill(s,p,col,al=1.): s.c.drawPath(p,skia.Paint(AntiAlias=True,Color=skia.Color(*col,int(al*255))))
    def ink(s,p,col,w,al=1.): s.c.drawPath(p,skia.Paint(AntiAlias=True,Color=skia.Color(*col,int(al*255)),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap))
    def done(s,grain=.10,seed=1):
        s.f.flushAndSubmit(); a=s.a.astype(f32); a=a[...,[2,1,0,3]] if skia.kN32_ColorType!=skia.kBGRA_8888_ColorType else a; a=cv2.resize(a,(s.w,s.h),interpolation=cv2.INTER_AREA); al=a[...,3]; c=a[...,:3]; pm=c   # skia raster: premultiplied
        n=G(np.random.RandomState(seed).normal(0,1,(s.h,s.w)),.7); n/=n.std(); c=pm/np.maximum(al,1)[...,None]*255*(1+grain*n)[...,None]; rgb=np.zeros((H,W,3),f32); av=np.zeros((H,W),f32); x,y=s.o; rgb[y:y+s.h,x:x+s.w]=np.clip(c,0,255); av[y:y+s.h,x:x+s.w]=al; return rgb,av
def jug():
    """an earthen jug in the reds and gold strokes of the leather flask that hung there; its handle is where her hand is: (1215,500)"""
    b=Brush(1195,460,110,130); R=np.random.RandomState(4)
    b.ink(b.path([(1243,488),(1226,482),(1214,490),(1213,508),(1224,524),(1238,530)],False),(58,30,22),9.5); b.ink(b.path([(1243,488),(1226,482),(1214,490),(1213,508),(1224,524),(1238,530)],False),(132,78,56),5.5)
    body=b.path([(1239,474),(1262,472),(1266,482),(1262,494),(1272,506),(1284,524),(1285,546),(1274,566),(1258,574),(1240,573),(1226,562),(1219,543),(1222,522),(1234,506),(1240,494),(1236,484)]); b.fill(body,(128,74,54)); b.c.save(); b.c.clipPath(body,True)
    b.fill(b.path([(1262,500),(1290,515),(1292,560),(1262,580),(1236,578),(1262,566),(1272,540)]),(84,46,38),.7)
    for i in range(46):   # hatching that follows the belly
        u=R.uniform(-.9,.9); y=R.uniform(504,566); r=31*math.sqrt(max(0,1-((y-543)/40)**2)); x=1252+u*r; L=R.uniform(7,13); d=u*5; dark=u>.25; b.ink(b.path([(x-d*.3,y-L/2),(x+d*.6,y),(x-d*.2,y+L/2)],False),(74,34,28) if dark else (174,114,78),R.uniform(1.,1.7),.6)
    for i in range(16): y=R.uniform(512,556); x=1236+R.uniform(-5,5)+abs(y-540)*.12; b.ink(b.path([(x,y-4),(x-1.5,y),(x,y+4)],False),(226,192,128),1.0,.7)
    b.ink(b.path([(1236,497),(1250,501),(1264,496)],False),(84,44,36),1.8,.7); b.c.restore()
    b.fill(b.path([(1237,473),(1250,469),(1264,472),(1266,477),(1251,481),(1237,478)]),(66,32,26)); b.ink(b.path([(1237,474),(1250,470),(1264,473)],False),(214,160,102),1.8); b.ink(body,(70,38,32),1.3,.6)
    out('woman','jug2',*b.done(.07,2))
def loaves():
    """three round loaves that look over the rim of the basket"""
    b=Brush(1085,222,140,90); R=np.random.RandomState(7)
    for x,y,w,h in((1136,284,18,14),(1180,285,18,13),(1158,277,19,15)):
        p=b.path([(x-w,y+2),(x-w*.8,y-h*.55),(x-w*.2,y-h),(x+w*.45,y-h*.85),(x+w*.95,y-h*.2),(x+w,y+8),(x+w*.6,y+h*1.2),(x-w*.6,y+h*1.2)]); b.fill(p,(158,120,80)); b.c.save(); b.c.clipPath(p,True); b.fill(b.path([(x+w*.2,y-h),(x+w*1.1,y-h*.3),(x+w*1.1,y+h),(x+w*.3,y+h),(x+w*.7,y)]),(124,82,50),.7); b.fill(b.path([(x-w*.75,y-h*.3),(x-w*.1,y-h*.85),(x+w*.15,y-h*.7),(x-w*.5,y)]),(188,152,104),.75)
        for i in range(9): u=R.uniform(-.7,.7); b.ink(b.path([(x+u*w,y-h*.7+abs(u)*6),(x+u*w*1.12,y-h*.2)],False),(236,204,140) if u<.1 else (112,66,38),1.3,.75)
        b.c.restore(); b.ink(p,(96,60,36),1.3,.7)
    out('woman','loaves',*b.done(.06,5))
def woman():
    """her free arm in one piece, drawn darker at its edges so that it stands off from the sky; jug and bread"""
    A=np.maximum(smooth(mask('woman')),G(un(Q.WARM,Q.HOOK),1)); au=un([(1176,380),(1196,386),(1206,402),(1217,432),(1214,441),(1200,443),(1194,428),(1183,416)]); af=un([(1199,436),(1216,434),(1222,452),(1228,499),(1206,503),(1203,470)])
    a=A*np.maximum(au,af)/255; a=np.maximum(a,np.maximum(disc((1217,500),9),un([(1206,488),(1228,488),(1225,506),(1209,506)]))); c=NS.copy(); hand=np.clip((YY-486)/5,0,1)[...,None]*(a>0)[...,None]; c=c*(1-hand)+(np.array([112,146,186],f32)+(NS-G(NS,4)))*hand     # a hand at the end of the sleeve
    d=cv2.distanceTransform((a>110).astype(np.uint8),cv2.DIST_L2,5); e=np.clip((4.2-d)/3.,0,1)[...,None]; side=np.clip((XX-1207-(YY-440)*.12)/12,-.2,1)[...,None]; slv=np.clip((YY-436)/6,0,1)[...,None]*(1-hand)
    c=c*(1-.10*slv)*(1-.20*np.clip(side,0,1)*slv); ink=np.where(YY[...,None]>484,np.array([52,70,104],f32),np.array([92,82,98],f32)); c=c*(1-e*.78)+ink*e*.78; a=G(np.clip(a,0,255),.6); mx=np.float32([[1.3,-.3*.2,-.3*(1194-390*.2)],[0,1,0]]); c=cv2.warpAffine(c,mx,(W,H),flags=cv2.INTER_CUBIC); a=cv2.warpAffine(a,mx,(W,H)); out('woman','armw',c,a); jug(); loaves()
def second():
    A=smooth(mask('right')); m=lambda *q: A*np.minimum.reduce([x/255 for x in q])
    up=un([(2446,806),(2480,812),(2565,880),(2561,955),(2546,989),(2500,1012),(2474,1011),(2456,988),(2447,900)]); fn=un([(2478,1000),(2500,1000),(2546,980),(2558,975),(2566,1040),(2604,1060),(2604,1112),(2572,1128),(2500,1124),(2518,1080),(2502,1040)]); part('right','armNw',m(np.maximum(up,fn)))
def second2():
    A=smooth(mask('right')); inn=lambda q: 255-q; fn=un([(2478,1010),(2500,1010),(2546,988),(2558,980),(2566,1040),(2604,1060),(2604,1112),(2572,1128),(2500,1124),(2518,1080),(2502,1040)]); lg=un([(2190,990),(2236,992),(2300,1000),(2360,1006),(2424,1006),(2470,1040),(2660,1140),(2660,1460),(2190,1460)])
    part('right','legs',A*np.minimum(lg,inn(fn))/255,un([(2236,955),(2422,965),(2428,1012),(2360,1010),(2232,998)],[(2484,1088),(2500,1102),(2517,1123),(2529,1143),(2508,1152),(2480,1112)]))
    inv_=lambda *q: 255-np.maximum.reduce(q); hd=un([(2262,595),(2570,595),(2570,742),(2502,747),(2482,792),(2466,795),(2445,783),(2405,786),(2370,777),(2335,772),(2316,745),(2326,712),(2280,728),(2262,718)]); up=cap(un([(2446,806),(2480,812),(2565,880),(2561,955),(2546,989),(2500,1012),(2474,1011),(2456,988),(2447,900)]),(2475,845),44,(2520,985)); ff=un([(2556,900),(2665,885),(2665,980),(2558,968),(2558,940)])
    part('right','torso',A*np.minimum(inv_(hd,lg,up,fn,ff),255-un([(2478,792),(2520,792),(2520,1010),(2452,1010),(2470,940)]))/255,un([(2325,735),(2424,735),(2446,768),(2476,793),(2476,800),(2330,800)],[(2432,792),(2474,798),(2484,824),(2485,880),(2474,930),(2456,968),(2440,985)]))
    a=cv2.imread(D+'right/foreF.png',-1).astype(f32); x,y=META['right/foreF']; h,w=a.shape[:2]; k=np.clip((2556-(XX[:h,:w]+x))/8,0,1)[...,None]; n=G(np.random.RandomState(2).normal(0,1,(h,w)),1.6); n/=n.std(); d=cv2.distanceTransform((a[...,3]>120).astype(np.uint8),cv2.DIST_L2,5); q=np.array([150,166,172],f32)*(.62+.026*np.minimum(d,12)+.045*n)[...,None]; a[...,:3]=a[...,:3]*(1-k)+q*k; a[...,3]*=np.clip((XX[:h,:w]+x-2500)/9,0,1); cv2.imwrite(D+'right/foreF.png',np.clip(a,0,255).astype(np.uint8))      # the far sleeve
def boy():
    """his head by itself (it can look round); his coat runs on behind the grey, so no meadow shines through between them"""
    A=smooth(mask('boy')); m=lambda *q: A*np.minimum.reduce([x/255 for x in q]); hd=un([(704,652),(712,636),(728,624),(746,615),(768,615),(788,625),(806,643),(822,664),(842,690),(836,697),(824,696),(822,716),(806,722),(794,716),(774,727),(757,723),(743,711),(740,699),(733,688),(727,672),(727,657),(710,661)]); hk=np.maximum(hd,un([(690,600),(850,600),(850,700),(824,722),(794,718),(774,729),(757,726),(740,716),(716,700),(690,690)])); ar=un([(605,635),(655,635),(662,676),(700,700),(728,716),(727,796),(700,780),(655,728),(610,705)])
    ho=cv2.dilate(np.maximum(mask('white'),mask('brown')),np.ones((5,5),np.uint8)); ys=np.arange(H)[:,None]; near=cv2.dilate(((A>120)&(ys>830)).astype(np.uint8),np.ones((37,37),np.uint8)); ex=((near>0)&(ho>0)&(XX<900)&(YY>835)&(YY<1216)).astype(np.uint8)*255; ex=cv2.morphologyEx(ex,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
    part('boy','body2',m(inv(ar,hk)),np.maximum(ex,un([(706,730),(740,724),(740,800),(712,790)],[(754,708),(800,706),(804,726),(758,729)]))); part('boy','head2',m(hd))
def gaps():
    """slivers of the painting that the cuts of boy, bay and grey had lost between them go back into the layer of the horses"""
    a=cv2.imread(D+'hay/horses.png',-1).astype(f32); x,y=META['hay/horses']; h,w=a.shape[:2]; al=np.zeros((H,W),f32); al[y:y+h,x:x+w]=a[...,3]; U=np.maximum.reduce([al,smooth(mask('boy')),mask('white').astype(f32),mask('brown').astype(f32)])>110; C=cv2.morphologyEx(U.astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(45,45)))>0
    s_=G(NS,1.2); green=(s_[...,1]>s_[...,2]*1.12)&(s_[...,1]>s_[...,0]+4); zone=((XX>786)&(XX<900)&(YY>846)&(YY<1172))|((XX>528)&(XX<640)&(YY>985)&(YY<1118)); boy=smooth(mask('boy'))>150
    g=(C&zone&~green&~boy); g=cv2.morphologyEx(g.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); k=G(g*255.,.9)[y:y+h,x:x+w]; miss=k>a[...,3]; c=NS[y:y+h,x:x+w]; m=(g[y:y+h,x:x+w]>0)&(a[...,3]<250); a[...,:3]=np.where((m|miss)[...,None],c,a[...,:3]); a[...,3]=np.maximum(a[...,3],k); cv2.imwrite(D+'hay/horses.png',np.clip(a,0,255).astype(np.uint8))
def cart():
    """the front of the load: he sinks in behind it when he sits down"""
    a=cv2.imread(D+'hay/hay.png',-1).astype(f32); x,y=META['hay/hay']; h,w=a.shape[:2]; X=np.arange(w)+x; R=np.random.RandomState(6); al=np.zeros((h*2,w*2),np.float32); top=508
    z=np.zeros((h,w),np.uint8)
    for i in range(420):   # its upper rim is a row of stalks
        u=R.uniform(x+6,430); v=top+18+R.uniform(-4,26); L=R.uniform(18,40); t=math.radians(R.uniform(-150,-30)); cv2.line(z,(int((u-x)*8),int((v-y)*8)),(int((u-x+L*math.cos(t))*8),int((v-y+L*math.sin(t)*.8)*8)),255,2,cv2.LINE_AA,3)
    z[top+20-y:]=255; a[...,3]=np.minimum(a[...,3],z); a[:, 440-x:,3]*=0; cv2.imwrite(D+'hay/front.png',a.astype(np.uint8)); META['hay/front']=[x,y]
def fork():
    """a stick with a painter's light on its left side and two prongs, always there"""
    from tools_mask import F_sh
    q=np.array(F_sh,float); v=(q[-1]-q[0])/np.linalg.norm(q[-1]-q[0]); b,k=(q[0],-v) if q[0][1]<q[-1][1] else (q[-1],v); n=np.array([-k[1],k[0]]); B=Brush(490,420,270,440); R=np.random.RandomState(3); pt=lambda u,w: tuple((b+k*u+n*w).tolist()); st=[tuple(p) for p in q]
    t=[[pt(-4,0),pt(6,8),pt(20,10),pt(52,6)],[pt(-4,0),pt(6,-8),pt(20,-10),pt(52,-6)]]
    for p in t: B.ink(B.path(p,False),(44,34,30),6.4)
    B.ink(B.path(st,False),(48,38,30),11)
    for p in t: B.ink(B.path(p,False),(112,96,80),3.0)
    B.ink(B.path(st,False),(104,84,62),6.6); 
    for i in range(150):
        u=R.uniform(0,1)*(len(q)-1); i0=int(min(len(q)-2,u)); p=q[i0]+(q[i0+1]-q[i0])*(u-i0); d=(q[i0+1]-q[i0])/np.linalg.norm(q[i0+1]-q[i0]); m=np.array([-d[1],d[0]]); w=R.uniform(-3.6,3.6); L=R.uniform(5,14); c=(66,50,38) if w*np.sign(-m[0])<-.3 else ((176,152,106) if R.rand()<.45 else (134,110,80)); B.ink(B.path([tuple(p+m*w),tuple(p+m*w+d*L)],False),c,R.uniform(.9,1.7),.75)
    out('hay','fork2',*B.done(.10,3))
def fly():
    """two small whites with a body, in the painter's dabs: one wing of each, one body; the scene folds the wings"""
    for n,base,sh,tip in(('a',(214,210,190),(150,150,138),(92,86,78)),('b',(222,196,120),(170,134,72),(116,78,46))):
        B=Brush(1000,1000,80,90,8); R=np.random.RandomState(9)      # root of the wing at (1006,1052)
        up=B.path([(1006,1050),(1012,1028),(1030,1008),(1052,1003),(1062,1010),(1056,1028),(1036,1046)]); lo=B.path([(1006,1052),(1028,1050),(1046,1058),(1050,1074),(1038,1084),(1020,1076),(1008,1060)])
        for p in(lo,up): B.fill(p,base); B.ink(p,sh,2.2,.8)
        B.c.save(); B.c.clipPath(up,True); B.fill(B.path([(1048,1000),(1066,1000),(1066,1022),(1054,1022),(1056,1012)]),tip,.75)
        B.c.restore()
        for e in((1050,1010),(1056,1022),(1040,1038),(1040,1062),(1040,1078),(1026,1072)): B.ink(B.path([(1007,1052),((1007+e[0])/2,(1052+e[1])/2-2),e],False),sh,1.1,.6)
        B.fill(B.path([(1040,1022),(1044,1024),(1041,1028),(1037,1026)]),tip,.8); out('fly','w'+n,*B.done(.03,3))
    B=Brush(1000,1100,40,70,8); B.fill(B.path([(1020,1116),(1024,1122),(1023,1136),(1021,1152),(1019,1152),(1017,1136),(1016,1122)]),(58,48,42)); B.ink(B.path([(1019,1117),(1013,1106),(1010,1104)],False),(70,58,50),1.1); B.ink(B.path([(1021,1117),(1027,1106),(1030,1104)],False),(70,58,50),1.1); B.ink(B.path([(1019,1122),(1018.5,1138)],False),(146,128,100),1.2,.8); out('fly','body',*B.done(.08,3))
if __name__=='__main__':
    for n in sys.argv[1:] or ['red','look','woman','second','second2','boy','gaps','cart','fork','fly']: globals()[n]()
    json.dump(META,open(D+'parts.json','w'),indent=0)
