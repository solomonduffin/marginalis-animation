from common import *
I=card('deck_knave_nooses'); H,W=I.shape[:2]
# ---- 1. figure = everything enclosed by ink or pigment on the card
ink=None   # set below, once the part outlines are known
def part(poly,grow=8,extra=None,loops=False):
    pm=polym(I.shape,poly); f=(ink>0)&(pm>.5); g=np.zeros((H,W),np.uint8); g[f]=1; g=cv2.morphologyEx(np.pad(g,60),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9) if loops else (27,27)))[60:-60,60:-60]
    inv=(1-g).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(inv)
    for i in range(1,n):
        x,y,w,h,a=s[i]
        if x>0 and y>0 and x+w<W and y+h<H and not(loops and a>1500): g[l==i]=1
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*grow+1,)*2); g=cv2.dilate(g,k).astype(np.float32); g=np.clip((cv2.GaussianBlur(g,(0,0),4)-.5)*7+.5,0,1); m=np.minimum(g,pm)
    if extra is not None: m=np.maximum(m,extra)
    return m
def disc(c,r): z=np.zeros((H,W),np.float32); cv2.circle(z,c,r,1.,-1,cv2.LINE_AA); return z
P=dict(
 crest=[(1035,615),(1060,555),(1120,485),(1200,435),(1360,425),(1370,395),(1462,415),(1468,620),(1390,612),(1308,602),(1300,540),(1278,570),(1272,650),(1200,664),(1118,648),(1100,636),(1050,622)],
 earL=[(945,566),(1008,562),(1050,592),(1058,625),(1036,660),(1012,712),(990,728),(972,690),(955,625)],
 tasL=[(930,562),(985,566),(978,632),(964,740),(957,868),(890,890),(850,866),(845,806),(785,808),(778,740),(845,676),(900,600)],
 earR=[(1258,700),(1300,672),(1350,655),(1352,760),(1312,796),(1290,815),(1262,838),(1246,852),(1226,790),(1238,740)],
 tasR=[(1333,652),(1425,642),(1436,740),(1465,820),(1552,900),(1545,957),(1492,961),(1447,935),(1450,990),(1424,1022),(1388,1013),(1362,985),(1350,930),(1372,850),(1358,745),(1336,725)],
 head=[(1000,700),(1035,655),(1050,618),(1110,636),(1272,626),(1277,700),(1262,700),(1240,745),(1232,790),(1247,850),(1264,835),(1280,880),(1338,935),(1392,1002),(1255,1008),(1150,1054),(1064,1094),(1036,1000),(1000,988),(955,955),(955,760),(972,715)],
 torso=[(900,1050),(975,1010),(1040,990),(1064,1090),(1150,1052),(1255,1006),(1330,985),(1392,1000),(1440,1060),(1450,1092),(1400,1088),(1364,1116),(1343,1180),(1332,1290),(1348,1328),(1385,1360),(1335,1440),(1275,1520),(1243,1560),(1170,1584),(1080,1590),(985,1566),(925,1556),(872,1495),(842,1400),(838,1330),(850,1250),(866,1170),(886,1100)],
 hips=[(985,1553),(1080,1574),(1170,1574),(1250,1538),(1286,1574),(1300,1558),(1334,1600),(1338,1650),(1382,1730),(1424,1850),(1448,1960),(1462,2105),(1405,2125),(1345,2062),(1326,2032),(1332,1960),(1318,1900),(1285,1852),(1240,1830),(1195,1840),(1150,1882),(1102,1940),(1096,1988),(1000,2072),(918,2172),(872,2172),(858,2090),(825,2010),(782,1945),(778,1890),(835,1835),(850,1810),(822,1730),(806,1660),(845,1618),(915,1568)],
 armL=[(912,1040),(860,1068),(790,1160),(725,1262),(675,1368),(632,1470),(628,1492),(826,1492),(822,1425),(842,1400),(850,1330),(856,1250),(868,1170),(892,1096)],
 foreL=[(632,1474),(826,1474),(818,1560),(816,1650),(858,1800),(905,1802),(940,1820),(908,1839),(906,1890),(930,1900),(932,1950),(944,2004),(926,2018),(888,1978),(860,1932),(836,1908),(800,1916),(700,1922),(618,1934),(560,1934),(556,1890),(572,1760),(592,1620)],
 tasA=[(500,1905),(545,1885),(615,1890),(640,1930),(668,1985),(660,2035),(615,2055),(608,2140),(655,2210),(655,2300),(600,2325),(545,2285),(530,2240),(515,2310),(480,2325),(425,2320),(428,2250),(480,2130),(495,2050),(462,2040),(465,1980)],
 armR=[(1322,1120),(1358,1080),(1402,1070),(1460,1084),(1512,1155),(1568,1258),(1600,1366),(1446,1540),(1390,1445),(1355,1362),(1332,1290),(1338,1180)],
 foreR=[(1598,1362),(1650,1392),(1712,1430),(1735,1470),(1758,1560),(1782,1700),(1778,1800),(1778,1915),(1735,1938),(1690,1905),(1630,1812),(1600,1775),(1545,1755),(1490,1650),(1440,1532)],
 hand=[(1555,1455),(1590,1440),(1640,1440),(1676,1468),(1692,1545),(1688,1612),(1650,1636),(1570,1634),(1540,1590),(1545,1500)],
 tasB=[(1690,1945),(1725,1905),(1785,1900),(1800,1935),(1870,1925),(1850,1990),(1800,2010),(1810,2080),(1895,2200),(1920,2280),(1880,2320),(1820,2310),(1792,2240),(1775,2330),(1745,2355),(1690,2345),(1680,2280),(1710,2150),(1722,2030),(1655,2035)],
 tasC=[(845,2200),(870,2160),(925,2160),(950,2225),(955,2290),(915,2300),(930,2390),(990,2450),(985,2530),(945,2560),(895,2530),(870,2440),(850,2470),(815,2545),(760,2560),(715,2530),(735,2440),(790,2370),(835,2290),(798,2285),(800,2235)],
 tasD=[(1385,2105),(1430,2085),(1475,2100),(1495,2145),(1545,2160),(1530,2195),(1480,2200),(1510,2280),(1560,2290),(1595,2360),(1592,2445),(1540,2465),(1490,2350),(1470,2260),(1465,2400),(1470,2500),(1430,2535),(1378,2520),(1375,2430),(1410,2330),(1412,2210),(1350,2225),(1355,2180),(1390,2145)],
 thigh=[(1240,1812),(1292,1846),(1330,1908),(1341,1990),(1338,2060),(1310,2140),(1292,2250),(1254,2330),(1252,2400),(1262,2446),(1052,2446),(1094,2330),(1097,2200),(1093,2080),(1094,1990),(1110,1930),(1155,1868),(1195,1826)],
 shin=[(1052,2430),(1262,2430),(1258,2520),(1238,2595),(1218,2700),(1199,2800),(1204,2950),(1186,3060),(1200,3120),(1188,3200),(1196,3260),(1206,3350),(1196,3435),(1152,3484),(1100,3503),(1062,3528),(1040,3548),(1008,3550),(984,3500),(966,3440),(992,3388),(1026,3318),(1036,3232),(1018,3150),(1034,3085),(1052,3050),(1066,2900),(1076,2750),(1062,2600),(1052,2520)])
# ink and pigment = what differs from the bare card. The card's own colour is sampled only OUTSIDE every part, locally, so stains do not count as ink.
def find_ink(thr=15,k=2):
    raw=np.asarray(Image.open('research/raw/cards/deck_knave_nooses.jpg').convert('RGB')); r=cv2.resize(raw,(W//k,H//k),interpolation=cv2.INTER_AREA); lab=cv2.cvtColor(r,cv2.COLOR_RGB2LAB).astype(np.float32); h,w=r.shape[:2]; al=np.zeros((h,w),np.uint8)
    for q in P.values(): cv2.fillPoly(al,[(np.array(q)/k).astype(np.int32)],1)
    out=(cv2.dilate(al,np.ones((21,21),np.uint8))==0)&(cv2.erode((cv2.GaussianBlur(lab[...,0],(0,0),3)>120).astype(np.uint8),np.ones((41,41),np.uint8))>0); med=np.median(lab[out],0)   # card only, not the black backdrop
    o=(out&(np.abs(lab-med).sum(-1)<30)).astype(np.float32); sm=lambda z:cv2.resize(cv2.GaussianBlur(cv2.resize(z,(w//8,h//8),interpolation=cv2.INTER_AREA),(0,0),20),(w,h)); den=sm(o)+.02; bg=np.dstack([(sm(lab[...,c]*o)+med[c]*.02)/den for c in range(3)])
    d=cv2.resize(np.sqrt((((cv2.GaussianBlur(lab,(0,0),1.2)-bg)*[.9,1.3,1.1])**2).sum(-1)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); m=(d>thr).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(m); keep=np.zeros(n,bool); keep[1:]=st[1:,4]>400; m=keep[l].astype(np.uint8); print('ink cover',round(float(m.mean()),3)); return cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
ink=find_ink()
# the rim of bare card round the figure: warm and a little dark, never a white sticker line
_f=cv2.morphologyEx(ink,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))); _n,_l,_s,_=cv2.connectedComponentsWithStats((1-_f).astype(np.uint8)); _big=_s[:,4]>14000; _big[0]=False; _e=cv2.GaussianBlur((_big[_l]).astype(np.float32),(0,0),2.5)[...,None]; I=np.clip(I*(1-_e)+I*np.array([.80,.76,.68],np.float32)*_e,0,255).astype(np.uint8)
# ---- 2. clean plates for places hidden by other parts
hand=polym(I.shape,P['foreL'][11:]+[]) if 0 else None
stick=polym(I.shape,[(1566,1340),(1650,1340),(1648,1450),(1658,1625),(1656,1830),(1586,1830),(1582,1625),(1575,1450)])
noHand=lama(I,np.maximum(polym(I.shape,[(1536,1440),(1700,1440),(1704,1640),(1534,1644)]),np.maximum(stick,polym(I.shape,[(1478,950),(1560,1000),(1700,900),(1860,980),(1720,1250),(1665,1400),(1575,1400),(1590,1366),(1562,1262),(1520,1165),(1490,1100)]))),'fr0'); noHand=lama(noHand,cv2.dilate(polym(I.shape,[(1500,1130),(1585,1300),(1600,1372),(1640,1395),(1600,1240),(1540,1100)]),np.ones((9,9),np.uint8)),'fr')            # right sleeve without hand or stick
hipP=lama(I,polym(I.shape,[(795,1800),(906,1796),(950,1816),(912,1836),(908,1892),(936,1896),(952,2010),(924,2026),(880,1985),(835,1915),(780,1905)]),'hp')
torP=lama(I,polym(I.shape,[(1010,900),(1120,930),(1400,900),(1402,1000),(1255,1012),(1150,1058),(1064,1098),(1034,1002)]),'tp')
plain=lama(I,polym(I.shape,[(1095,1880),(1335,1880),(1338,2200),(1270,2240),(1120,2240),(1092,2110)]),'th')     # thigh without its inscription
rig=Rig(OUT+'/motley'); up=lambda m,o:np.maximum(m,o)
hipm=part(P['hips']); rig.add('hips',hipP,hipm,(1130,1700),z=4)
# torso, with cloth continuing up under the collar
tm=part(P['torso']); tm=up(tm,polym(I.shape,[(1042,1002),(1080,960),(1330,945),(1385,1000),(1255,1010),(1150,1056),(1064,1092)])); rig.add('torso',torP,tm,(1112,1562),'hips',z=5)
# legs: extend the thigh upward so it can swing under the skirt
def leg(src):
    s=src.copy(); y0=1960; h=170; s[y0-h:y0]=cv2.addWeighted(src[y0:y0+h][::-1],1,src[y0:y0+h][::-1],0,0); return s
ext=polym(I.shape,[(1110,1960),(1120,1850),(1170,1800),(1255,1800),(1312,1850),(1334,1960)])
blue=leg(I); thm=up(np.minimum(part(P['thigh']),1),0); lo=polym(I.shape,[(0,1955),(W,1955),(W,H),(0,H)]); thm=up(thm*lo,ext); thm=up(thm,disc((1156,2440),92)*polym(I.shape,[(1050,2300),(1262,2300),(1262,2600),(1050,2600)])); shm=up(part(P['shin']),disc((1156,2440),90)*(ink>0))
shm=np.minimum(shm,1-polym(I.shape,[(1192,3180),(1260,3180),(1260,3300),(1200,3300)]))
def tan(rgb):
    """repaint blue cloth as the card's own ochre cloth, keeping ink and brushwork"""
    L=cv2.cvtColor(rgb,cv2.COLOR_RGB2LAB).astype(np.float32); isb=np.clip((141-L[...,2:3])/9,0,1); isb=cv2.GaussianBlur(isb,(0,0),2)[...,None]; w=np.clip((L[...,0:1]-38)/105,0,1); ink_=np.array([104,78,48],np.float32); och=np.array([198,158,102],np.float32); lig=np.array([219,190,144],np.float32); c=ink_*(1-np.clip(w*2.6,0,1))+och*np.clip(w*2.6,0,1); c=c+(lig-och)*np.clip(w*2-1,0,1); g=rgb.astype(np.float32).mean(-1,keepdims=True); hp=g-cv2.GaussianBlur(g,(0,0),6)[...,None]; return np.clip(rgb*(1-isb)+(c+hp*1.1)*isb,0,255).astype(np.uint8)
tb=tan(leg(plain)); hp=(1205,1905); kn=(1156,2440); dx=-95
rig.add('legR',np.clip(tb*.93,0,255).astype(np.uint8),thm,hp,'hips',z=0); rig.add('shinR',np.clip(tan(I)*.95,0,255).astype(np.uint8),shm,kn,'legR',z=1)
rig.add('legL',blue,thm,hp,'hips',z=2); rig.add('shinL',I,shm,kn,'legL',z=3)
sh=I.copy(); pat=I[1190:1410,1150:1330]; cx,cy=888,1128; r=66
sh[cy-r-14:cy+r+14,cx-r-14:cx+r+14]=np.where(((polym(I.shape,P['armL'])>.5)&(ink>0))[cy-r-14:cy+r+14,cx-r-14:cx+r+14,None],I[cy-r-14:cy+r+14,cx-r-14:cx+r+14],pat[:2*r+28,:2*r+28]); ring=disc((cx,cy),r)-disc((cx,cy),r-5); ring=ring*(1-(polym(I.shape,P['armL'])>.5)); sh=np.clip(sh*(1-.75*ring[...,None])+np.array([52,40,40])*.75*ring[...,None],0,255).astype(np.uint8)
rig.add('armL',sh,np.maximum(disc((cx,cy),r),up(part(P['armL']),disc((727,1482),90)*(part(P['foreL'],extra=part(P['armL']))))),(888,1128),'torso',z=8); rig.add('foreL',I,up(part(P['foreL']),disc((727,1482),88)*(ink>0)*0),(727,1482),'armL',z=9)
rig.add('armR',noHand,up(part(P['armR']),disc((1505,1437),70)),(1398,1135),'torso',z=6); frm=part(P['foreR']); frm=up(frm,stick*polym(I.shape,P['foreR'])); rig.add('foreR',noHand,up(frm,disc((1505,1437),58)),(1505,1437),'armR',z=7); rig.add('handR',I,part(P['hand'],grow=4),(1612,1540),'foreR',z=12)
for n,pv,pa,z in(('tasA',(572,1925),'foreL',8),('tasB',(1750,1925),'foreR',6),('tasC',(902,2180),'hips',3),('tasD',(1432,2105),'hips',3)): rig.add(n,I,part(P[n],grow=6,loops=True),pv,pa,z=z)
hm=part(P['head']); rig.add('head',I,hm,(1150,1015),'torso',z=14); rig.add('crest',I,up(part(P['crest']),disc((1192,628),58)*(ink>0)),(1190,625),'head',z=13)
rig.add('earL',I,part(P['earL']),(1024,668),'head',z=15); rig.add('tasL',I,part(P['tasL'],grow=6,loops=True),(957,600),'earL',z=16); rig.add('earR',I,part(P['earR']),(1255,782),'head',z=13); rig.add('tasR',I,part(P['tasR'],grow=6,loops=True),(1370,692),'earR',z=16)
# legs sit side by side when at rest
rig.p['legR']['_piv']=(hp[0]-70,hp[1]-6)
rig.save((1110,3530),3130,faces_note='see README'); import pickle; pickle.dump(dict(o=rig.o,p=rig.p,sc=rig.sc),open(T+'/motley.pkl','wb')); print('ok',len(rig.p))
