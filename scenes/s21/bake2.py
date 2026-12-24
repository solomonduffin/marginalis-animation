"""boat masks: hull, hoops, boughs, people"""
from lib21 import *
E=np.asarray(Image.open(F+'E.png').convert('RGB')).astype(np.float32); G=cv2.GaussianBlur(E,(0,0),.9); lum=G@np.array([.3,.59,.11],np.float32); r,g,b=G[...,0],G[...,1],G[...,2]
ss=lambda x,a,c: np.clip((x-a)/(c-a),0,1)
def line(pts,w):
    z=np.zeros((PH,PW),np.uint8); cv2.polylines(z,[np.array(np.array(pts)*8,np.int32)],False,255,w,cv2.LINE_AA,3); return z.astype(np.float32)/255
HULL=[(684,1020),(850,1046),(1040,1076),(1290,1074),(1360,1082),(1700,1088),(1960,1048),(2060,1036),(2200,1010),(2340,966),(2480,933),(2602,908),(2606,918),(2560,987),(2500,1052),(2400,1133),(2294,1198),(2180,1254),(2059,1299),(1900,1330),(1765,1346),(1550,1352),(1323,1352),(1180,1348),(1088,1339),(1000,1310),(941,1286),(860,1226),(794,1166),(730,1083),(684,1032)]
BAR=[([(1237,917),(1243,840),(1263,793),(1293,767),(1323,759),(1353,770),(1377,800),(1392,860),(1400,940),(1404,1140),(1404,1243)],20),([(1367,760),(1500,758),(1700,753),(1833,752),(1933,748)],16),([(1393,825),(1490,823),(1610,821),(1790,823)],11),([(1240,873),(1373,863)],9),([(1483,839),(1487,807),(1503,777),(1527,760)],14),([(1617,763),(1647,790),(1670,840),(1685,913),(1694,1007),(1696,1207)],22),([(1813,807),(1820,773),(1837,750)],14),([(1933,750),(1963,780),(1980,840),(1997,960),(2009,1113),(2010,1190)],22),([(1933,823),(1965,825)],10),([(1680,867),(1747,865)],8)]
BOUGH=dict(stern=[(440,860),(560,850),(745,865),(800,930),(845,950),(845,1000),(790,1040),(735,1040),(815,1170),(800,1200),(650,1200),(550,1170),(435,1080)],b2=[(850,890),(1010,890),(1064,960),(1064,1062),(1000,1110),(850,1090)],b3=[(1238,805),(1385,800),(1385,1130),(1260,1140)],b4=[(1560,835),(1605,800),(1640,775),(1730,775),(1750,803),(1800,812),(1790,960),(1700,1060),(1690,1100),(1560,1100)],b5=[(1920,797),(2100,797),(2100,1060),(1960,1060)],b6=[(2180,870),(2290,862),(2320,905),(2385,930),(2385,1020),(2200,1060)],bow=[(2330,955),(2480,1000),(2560,960),(2640,960),(2680,1010),(2680,1180),(2640,1240),(2560,1262),(2380,1215),(2330,1160)])
def bough(n):
    grn=g-.5*(r+b); k=np.maximum(ss(grn,7,15),0)*ss(230-lum,40,60); twig=ss(150-lum,10,30)*(1 if n not in('stern','b2') else 0)*(0 if n in('b4','b5','b3') else 1)
    k=k*(ss(grn/np.maximum(lum,30),.15,.24) if n not in('stern','b2') else 1)
    m=k*poly(BOUGH[n],1.); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); bb=(m>.5).astype(np.uint8); q,l,st,_=cv2.connectedComponentsWithStats(bb); keep=np.isin(l,[i for i in range(1,q) if st[i,4]>120]); return m*grow(keep.astype(np.float32),2)
def hoops():
    dark=np.maximum(ss(150-lum,8,34),ss(r-b,28,45)*ss(lum,90,120)); m=np.zeros((PH,PW),np.float32)
    for p,w in BAR: m=np.maximum(m,line(p,w)*dark)
    return cv2.GaussianBlur(m,(0,0),.6)
def hull():
    m=poly(HULL,1.); band=grow((m>.5).astype(np.float32),2)-grow((m>.5).astype(np.float32),-26); k=cv2.morphologyEx(ss(138-lum,0,22),cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); return np.where(band>0,m*k,m)
if __name__=='__main__':
    ppl=np.maximum.reduce([sam(n) for n in('lady','flut','orange','blue','boatman','pole','jug','bottle','swanpole')]); parts={n:bough(n) for n in BOUGH}; H=hull(); O=hoops(); fl=line([(1566,939),(1676,1020)],10); al=np.maximum.reduce([ppl,fl,H,O,*parts.values()])
    for n,m in dict(parts,hull=H,hoops=O,boatall=al).items(): Image.fromarray((np.clip(m,0,1)*255).astype(np.uint8)).save(F+'m_'+n+'.png')
    show('boat_a.png',over(np.full_like(E,(255,0,255)),E,al),(420,730,1560,1420),1.6); show('boat_b.png',over(np.full_like(E,(255,0,255)),E,al),(1540,730,2700,1420),1.6)
