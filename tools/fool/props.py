"""Marotte, compass, crown, robe, and the ink-outline Fool. Run after build.py and faces.py."""
from common import *
from faces import eye,brow,mouth,part_png,stroke,fill,grain,PRE,presets,U,INK,RED,canvas,rough
import skia,shutil,sys
I=card('deck_knave_nooses'); big=lambda a:cv2.resize(a,None,fx=U,fy=U,interpolation=cv2.INTER_LANCZOS4)
def soft(m,g=6):
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*g+1,)*2); return cv2.GaussianBlur(cv2.dilate((m>.5).astype(np.uint8),k).astype(np.float32),(0,0),1.2)
PM=dict(crest=[(1548,1078),(1562,1030),(1620,950),(1680,908),(1758,908),(1762,960),(1732,1016),(1690,1008),(1668,985),(1656,1030),(1670,1070),(1688,1086),(1660,1098),(1612,1064),(1562,1094)],earL=[(1482,966),(1498,964),(1512,985),(1514,1008),(1545,1075),(1545,1102),(1517,1112),(1494,1060),(1490,1010)],earR=[(1692,1085),(1692,1060),(1720,1030),(1750,1006),(1806,984),(1810,1008),(1760,1036),(1752,1080),(1728,1126),(1700,1130)],head=[(1520,1102),(1545,1085),(1610,1063),(1665,1095),(1690,1078),(1716,1118),(1710,1160),(1690,1228),(1658,1300),(1638,1380),(1630,1456),(1587,1458),(1580,1380),(1568,1312),(1548,1252),(1525,1190),(1520,1140)],stick=[(1583,1400),(1634,1400),(1652,1640),(1664,2400),(1668,3170),(1602,3170),(1590,2400),(1584,1640)])
hole=np.maximum.reduce([polym(I.shape,[(1550,1108),(1596,1108),(1600,1160),(1575,1174),(1550,1160)]),polym(I.shape,[(1610,1108),(1652,1108),(1662,1160),(1612,1162)]),polym(I.shape,[(1562,1192),(1650,1192),(1648,1240),(1605,1246),(1568,1238)])])
plate=lama(I,hole,'mpl'); stk=lama(I,polym(I.shape,[(1530,1432),(1700,1432),(1700,1642),(1530,1642)])*polym(I.shape,PM['stick']),'mst0')
seg=I[1650:1860,1560:1690]; stk[1430:1640,1556:1686]=seg[::-1]   # the stick's own paint, continued under the hand
PAPER=np.median(I[2300:2700,1750:1850].reshape(-1,3),0)
def clean(rgb,poly,g=3):
    """keep the paint inside poly, plain card paper around it"""
    m=cv2.GaussianBlur(cv2.dilate((polym(rgb.shape,poly)>.5).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*g+1,)*2)).astype(np.float32),(0,0),1.6)[...,None]; r=np.random.RandomState(3); n=cv2.GaussianBlur(r.normal(0,1,rgb.shape[:2]).astype(np.float32),(0,0),1.6); n=n/n.std()*3.2; return np.clip(rgb*m+(PAPER+n[...,None])*(1-m),0,255).astype(np.uint8)
STICK=[(1586,1400),(1632,1400),(1634,1640),(1642,2400),(1650,3166),(1612,3166),(1604,2400),(1590,1640)]
def marotte(rig,parent=None,at=None,z=0,scale=1.,grp=None,px='',short=False):
    """adds the marotte to a rig; coordinates in card pixels"""
    k={} if not grp else dict(grp=grp); sm=soft(polym(I.shape,STICK),8)
    if short:
        y=np.arange(I.shape[0])[:,None]; X=np.arange(I.shape[1])[None]; jag=2060+26*np.sin(X*.23)+38*((X-1600)/34.)*np.sin(X*.11+1); sm=sm*np.clip(jag-y,0,1)
    rig.add(px+'stick',clean(stk,STICK,2),sm,(1612,1540),parent,z=z,**k)
    h=soft(polym(I.shape,PM['head']),6); ys,xs=slice(880,1480),slice(1440,1840); sub=grain(big(clean(plate,PM['head'],1)[ys,xs])); hm=np.clip(big(h[ys,xs]),0,1)
    rig.add(px+'head',sub,hm,(1610,1425),px+'stick',z=z+.4,up=U,off=(1440,880),**k)
    for n,pv,dz in(('crest',(1612,1078),.3),('earL',(1530,1088),.5),('earR',(1692,1108),.3)): rig.add(px+n,clean(I,PM[n],1),soft(polym(I.shape,PM[n]),6),pv,px+'head',z=z+dz,**k)
    # red silk: a coil round the neck and a loose end
    a,s,c=canvas(120,90); c.translate(-1550,-1370)
    for i in range(6): y=1392+i*10; stroke(c,[(1570+i,y+3),(1606,y+9),(1644,y-1)],12.5,col=(92,20,14),taper=.8); stroke(c,[(1570+i,y+2),(1606,y+8),(1644,y-2)],8.6,col=(228,64,40),taper=.8); stroke(c,[(1580+i,y+3),(1606,y+6),(1634,y-1)],2.2,col=(255,150,110),al=200)
    del c,s; rgb,al=rough(a[...,[2,1,0,3]].copy(),7,.1); rig.add(px+'coil',rgb,al,(1608,1425),px+'head',z=z+.6,up=U,off=(1550,1370),fx=dict(rim=0),**k)
    a,s,c=canvas(150,240); c.translate(-1610,-1410); q=[(1636,1424),(1668,1440),(1676,1478),(1654,1512),(1664,1552),(1694,1578),(1700,1616)]; stroke(c,q,11,col=(92,20,14),taper=.7); stroke(c,q,7.4,col=(228,64,40),taper=.7); stroke(c,q,2,col=(255,150,110),al=200)
    for d in(-7,0,7): stroke(c,[(1700,1614),(1701+d*.7,1628),(1700+d,1640)],3.4,col=(228,64,40))
    del c,s; rgb,al=rough(a[...,[2,1,0,3]].copy(),8,.1); rig.add(px+'thread',rgb,al,(1636,1424),px+'head',z=z+.7,up=U,off=(1610,1410),fx=dict(rim=0),**k)
    # face
    eb,bb,mb=(1545,1112,1668,1178),(1545,1080,1668,1152),(1555,1180,1658,1256); N={'eyes':{},'brows':{},'mouth':{}}; O=rig.out
    def orig(n,poly,b): m=cv2.GaussianBlur(polym(I.shape,poly),(0,0),2); x0,y0,x1,y1=b; Image.fromarray(np.dstack([grain(big(I[y0:y1,x0:x1])),np.clip(big(m[y0:y1,x0:x1])*255,0,255).astype(np.uint8)])).save(f'{O}/{px}{n}_orig.png'); N[n]['orig']=f'{px}{n}_orig.png'
    orig('eyes',[(1552,1114),(1660,1114),(1662,1160),(1640,1162),(1604,1150),(1575,1174),(1552,1162)],eb); orig('mouth',[(1564,1193),(1648,1193),(1646,1238),(1605,1244),(1570,1236)],mb)
    Image.fromarray(np.zeros((8,8,4),np.uint8)).save(f'{O}/{px}brows_orig.png'); N['brows']['orig']=f'{px}brows_orig.png'
    def at_(c,x,y,k): c.save(); c.translate(x,y); c.scale(k,k)
    for i,e in enumerate('fwd left right up down wide tiny half closed happy asleep tight gold goldwide'.split()):
        def fn(c):
            for x in(1579,1634): at_(c,x,1143,.66); eye(c,0,0,27,20,e); c.restore()
        f=f'{px}eyes_{e}.png'; part_png(f'{O}/{f}',eb,fn,i+40); N['eyes'][e]=f
    for i,e in enumerate('calm up sad angry one flat wild'.split()):
        def fn(c):
            for x,sd in((1579,-1),(1634,1)): at_(c,x,1121,.62); brow(c,0,0,28,e,sd); c.restore()
        f=f'{px}brows_{e}.png'; part_png(f'{O}/{f}',bb,fn,i+60); N['brows'][e]=f
    for i,e in enumerate('smile laugh grin mad o flat frown wobble smirk tongue'.split()):
        def fn(c): at_(c,1606,1213,.72); mouth(c,0,0,46,e); c.restore()
        f=f'{px}mouth_{e}.png'; part_png(f'{O}/{f}',mb,fn,i+80); N['mouth'][e]=f
    for n,b,dz,i in(('eyes',eb,.52,0),('brows',bb,.53,1),('mouth',mb,.51,2)):
        rig.p[px+n]=dict(img=N[n]['orig'],pivot=[(b[2]-b[0])/2*U,(b[3]-b[1])/2*U],z=z+dz,parent=px+'head',_piv=((b[0]+b[2])/2,(b[1]+b[3])/2),fx=dict(shadow=0,rim=0),faces={**N[n],**presets(N[n],i)},**k); rig.o[px+n]=b[:2]; rig.sc[px+n]=U
def solo():
    for nm,sh,foot,hh in(('marotte',False,(1634,3166),2262),('marotte_short',True,(1622,2060),1156)): r=Rig('assets/cut/fool/'+nm); marotte(r,short=sh); r.save(foot,hh)
def gold(rgb,m):
    l=rgb.astype(np.float32)@np.array([.299,.587,.114],np.float32); q=np.percentile(l[m>.5],[2,97]); l=np.clip((l-q[0])/(q[1]-q[0]),0,1); d=l-cv2.GaussianBlur(l,(0,0),14); l=np.clip(l*.72+.18+d*.9,0,1)[...,None]; r=np.interp(l,[0,.3,.62,.85,1],[44,140,214,250,255]); g=np.interp(l,[0,.3,.62,.85,1],[20,84,154,212,246]); b=np.interp(l,[0,.3,.62,.85,1],[6,18,46,112,196]); return np.concatenate([r,g,b],-1).astype(np.uint8)
def compass():
    a=np.asarray(Image.open('assets/cut/fool/_compass.png')); ox,oy=601,503; rgb,al=a[...,:3].copy(),a[...,3].astype(np.float32)/255; o=lambda p:[(x-ox,y-oy) for x,y in p]
    B=[(1400,770),(1412,838),(1455,832),(1474,900),(1522,1035),(1620,1062),(1700,1330),(1800,1668),(1842,1800),(2270,3200),(2440,3200),(2330,2760),(2290,2500),(2230,2300),(2010,1850),(1962,1688),(1905,1480),(1765,985),(1716,962),(1660,955),(1622,790),(1668,752),(1650,690),(1590,690),(1470,770)]
    bm=polym(rgb.shape,o(B)); disc=np.zeros(al.shape,np.float32); cv2.circle(disc,(1472-ox,632-oy),139,1.,-1,cv2.LINE_AA); G=gold(rgb,al); f=lama(rgb,cv2.dilate(np.maximum(bm,disc),np.ones((9,9),np.uint8)),'cmp'); GA=gold(f,al)
    arc=polym(rgb.shape,o([(1790,1672),(1960,1610),(1990,1660),(1900,1705),(1800,1752)])); neck=polym(rgb.shape,o([(1340,740),(1440,700),(1500,760),(1500,900),(1440,1045),(1330,1045),(1300,980)])); am=np.maximum(np.maximum(al*(1-np.maximum(bm,disc)),arc),neck*1.)
    r=Rig('assets/cut/fool/compass'); r.add('legA',GA,am,(1472-ox,632-oy),z=0); r.add('legB',G,al*bm,(1472-ox,632-oy),'legA',z=1); r.add('joint',G,np.minimum(al,disc),(1472-ox,632-oy),'legA',z=2); r.save((617-ox,3155-oy),2660); whole=np.dstack([G,(al*255).astype(np.uint8)]); Image.fromarray(whole).save('assets/cut/fool/compass_flat.png'); return whole
def shorten(im,k): return cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
def outfit():
    import pickle; O='assets/cut/fool/motley'; r=json.load(open(O+'/rig.json')); pk=pickle.load(open(T+'/motley.pkl','rb')); g=Rig(O); g.o,g.sc=dict(pk['o']),dict(pk['sc']); 
    before=set(g.p); marotte(g,'foreR',z=10,grp='marotte',px='m_')
    P=r['parts']; local={k:v for k,v in g.p.items()}
    # held compass: closed a little, gripped below the joint
    c=np.asarray(Image.open('assets/cut/fool/compass_flat.png')); c=shorten(c,.44); Image.fromarray(c).save(O+'/h_compass.png'); g.p['h_compass']=dict(img='h_compass.png',pivot=[(1440-601)*.44,(1130-503)*.44],parent='foreR',_piv=(1612,1540),z=10,grp='compass',scale=.86,rest=0); g.o['h_compass']=(0,0); g.sc['h_compass']=1
    K=card('deck_king_horns')
    # crown
    cp=[(906,404),(922,420),(944,420),(952,438),(945,462),(968,450),(1000,452),(1012,440),(1026,430),(1032,410),(1060,400),(1080,402),(1076,385),(1064,372),(1070,355),(1084,346),(1086,326),(1105,318),(1124,330),(1126,348),(1144,355),(1146,376),(1128,392),(1122,408),(1156,398),(1174,412),(1200,416),(1206,434),(1192,448),(1172,468),(1200,472),(1236,488),(1228,464),(1218,446),(1236,430),(1254,426),(1264,414),(1284,420),(1296,440),(1302,418),(1298,400),(1316,392),(1336,374),(1354,376),(1366,398),(1372,424),(1362,438),(1350,450),(1362,458),(1366,480),(1374,496),(1364,520),(1334,534),(1316,530),(1302,560),(1296,604),(1318,626),(1312,654),(1296,674),(1288,702),(1262,700),(1210,686),(1160,662),(1100,650),(1040,652),(990,670),(966,686),(952,650),(940,620),(944,596),(954,590),(950,546),(920,540),(890,540),(884,506),(898,490),(908,474),(886,462),(876,444),(888,430)]
    lab=cv2.cvtColor(K,cv2.COLOR_RGB2LAB).astype(np.float32); bg=np.median(lab[2000:2200,1690:1800].reshape(-1,3),0); d=np.sqrt((((cv2.GaussianBlur(lab,(0,0),1.5)-bg)*[.9,1.3,1.1])**2).sum(-1)); ink=(d>21).astype(np.uint8)
    def pt(poly,close=25,gw=8):
        pm=polym(K.shape,poly); q=((ink>0)&(pm>.5)).astype(np.uint8); q=cv2.morphologyEx(np.pad(q,60),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(close,close)))[60:-60,60:-60]; n,l,s,_=cv2.connectedComponentsWithStats((1-q).astype(np.uint8))
        for i in range(1,n):
            x,y,w,h,_a=s[i]
            if x>0 and y>0 and x+w<K.shape[1] and y+h<K.shape[0]: q[l==i]=1
        return np.minimum(cv2.GaussianBlur(cv2.dilate(q,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*gw+1,)*2)).astype(np.float32),(0,0),1.5),pm)
    def put(n,rgb,m,pv,parent,at,z,grp,sc=1.): g.add(n,rgb,m,pv,z=z,grp=grp); g.p[n]['parent']=parent; g.p[n]['scale']=sc; g.p[n]['_piv']=at
    put('crown',K,soft(polym(K.shape,cp),3),(1125,690),'head',(1128,688),17,'crown',.80)
    arms=np.maximum.reduce([polym(K.shape,q) for q in([(440,1420),(640,1430),(735,1530),(748,1740),(600,1745),(430,1830)],[(985,1330),(1150,1325),(1250,1480),(1400,1500),(1470,1270),(1550,1480),(1560,1690),(1400,1712),(1240,1660),(1170,1560),(985,1480)])]); rb=lama(K,arms,'robe')
    RP=[(1000,955),(1330,955),(1350,985),(1425,1008),(1510,1060),(1570,1160),(1595,1300),(1605,1600),(1612,2440),(1560,2488),(1500,2500),(1530,2560),(1625,2850),(1740,2925),(1842,3050),(1800,3130),(1640,3350),(1580,3352),(1440,3250),(1300,3262),(1236,3262),(1224,3330),(1150,3430),(1060,3502),(990,3510),(950,3490),(950,3420),(880,3420),(772,3370),(795,3230),(826,3090),(795,2800),(788,2476),(700,2494),(598,2474),(604,1750),(640,1560),(700,1450),(745,1300),(790,1180),(870,1080),(955,1000)]
    put('robe',rb,pt(RP,45),(1180,1000),'torso',(1160,1036),7.4,'robe',1.03)
    for n,q in g.p.items():
        if n in P: continue
        q=dict(q); pa=q['parent']; po,ps=g.o[pa],g.sc[pa]; q['at']=[(q['_piv'][0]-po[0])*ps,(q['_piv'][1]-po[1])*ps]
        if not(n in('crown','robe','h_compass')): q['scale']=q.get('scale',1)*ps/g.sc[n]
        else: q['scale']=q.get('scale',1)*ps
        q['pivot']=[float(v) for v in q['pivot']]; P[n]={a:b for a,b in q.items() if a[0]!='_'}
    H=r['parts']['head']; hz=3   # head image is stored 3x, so children sit in 3x pixels
    c=P['crown']; ho=g.o['head']; c['at']=[(1128-ho[0])*hz,(688-ho[1])*hz]; c['scale']=.80*hz
    r['hides']=dict(robe=['legL','shinL','legR','shinR','hips','tasC','tasD']); P['armL']['z']=8.2; P['foreL']['z']=9
    json.dump(r,open(O+'/rig.json','w'),indent=1)
def outline():
    src='assets/cut/fool/motley'; O='assets/cut/fool/outline'; os.makedirs(O,exist_ok=True)
    for f in os.listdir(src):
        if f.endswith('.json'): shutil.copy(f'{src}/{f}',f'{O}/{f}'); continue
        a=np.asarray(Image.open(f'{src}/{f}').convert('RGBA')).astype(np.float32); al=a[...,3]/255; s=3 if any(k in f for k in('head','eyes','brows','mouth')) else 1; l=cv2.cvtColor(np.clip(a[...,:3],0,255).astype(np.uint8),cv2.COLOR_RGB2LAB)[...,0].astype(np.float32); loc=cv2.GaussianBlur(l*al+205*(1-al),(0,0),16*s); dk=np.clip((loc-(l*al+205*(1-al))-7)/34,0,1)
        feat=any(k in f for k in('eyes_','brows_','mouth_')); inner=cv2.erode((al>.5).astype(np.uint8),np.ones((3,3),np.uint8),iterations=int(5*s)) if not feat else np.ones(al.shape,np.uint8); e=cv2.morphologyEx((al>.5).astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8)).astype(np.float32); ln=dk*(inner if not feat else 1)*al; paper=np.array([238,227,203],np.float32); c=paper*(1-ln[...,None])+np.array([84,60,44],np.float32)*ln[...,None]; aa=al if not feat else ln; Image.fromarray(np.dstack([c,aa*255]).astype(np.uint8)).save(f'{O}/{f}',compress_level=3)
if __name__=='__main__':
    w=sys.argv[1:] or ['solo','compass','outfit','outline']
    for f in w: globals()[f](); print('done',f)
