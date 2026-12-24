"""s22: figures -> parts. Every number is a P pixel. Parts are written to assets/cut/s22/<figure>/<part>.png and parts.json holds origin (P pixel of the part's upper left corner)."""
import cv2,numpy as np,json,os,sys
sys.path.insert(0,'tools'); sys.path.insert(0,'scenes/s22'); from cut import call
from tools_mask import P,H,W,poly,line,PL,D
from plate import mask,HAY,WARM,HOOK
NS=cv2.imread(PL+'P_ns2.png').astype(np.float32); META={}
if os.path.exists(D+'parts.json'): META={k:v for k,v in json.load(open(D+'parts.json')).items() if os.path.exists(D+k+'.png')}
def smooth(m):   # take the pixel raggedness out of a machine cut
    f=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),2.2); return (np.clip((f-.52)*3.2+.5,0,1)*255)
def un(*q): return np.maximum.reduce([poly(p) for p in q]).astype(np.float32)
def out(fig,name,rgb,a,pad=4):
    ys,xs=np.where(a>3); x0,y0,x1,y1=max(0,xs.min()-pad),max(0,ys.min()-pad),min(W,xs.max()+pad+1),min(H,ys.max()+pad+1); os.makedirs(D+fig,exist_ok=True); cv2.imwrite(f'{D}{fig}/{name}.png',np.dstack([np.clip(rgb,0,255),np.clip(a,0,255)])[y0:y1,x0:x1].astype(np.uint8)); META[f'{fig}/{name}']=[int(x0),int(y0)]
def biggest(a,share=.10):
    n,l,st,_=cv2.connectedComponentsWithStats((a>40).astype(np.uint8)); m=st[1:,4].max(); keep=np.isin(l,[i for i in range(1,n) if st[i,4]>=share*m]); keep=cv2.dilate(keep.astype(np.uint8),np.ones((5,5),np.uint8)); return a*keep
def part(fig,name,own,ext=None,rgb=None,share=.10):
    """own: alpha of what is really painted; ext: area to be painted new (hidden most of the time): the part's own strokes, turned over at its edge"""
    from scipy.ndimage import distance_transform_edt as edt
    rgb=(NS if rgb is None else rgb).copy(); a=biggest(own.astype(np.float32),share)
    if ext is not None:
        e=ext.astype(np.float32); ys,xs=np.where((e>0)|(a>0)); y0,y1,x0,x1=max(0,ys.min()-9),min(H,ys.max()+9),max(0,xs.min()-9),min(W,xs.max()+9); A=a[y0:y1,x0:x1]; c=rgb[y0:y1,x0:x1]; sure=cv2.erode((A>220).astype(np.uint8),np.ones((9,9),np.uint8))>0
        sf=(A>220).astype(np.float32)*cv2.erode((A>220).astype(np.uint8),np.ones((9,9),np.uint8)); nc=lambda im,w,g: cv2.GaussianBlur(im*w[...,None],(0,0),g)/np.maximum(cv2.GaussianBlur(w,(0,0),g),1e-4)[...,None]
        cc=c-nc(c,sf,9)   # only the grain of the strokes is turned over; the tone comes from a wide average
        _,(iy,ix)=edt(~sure,return_indices=True); yy,xx=np.mgrid[0:y1-y0,0:x1-x0]; o=cc[iy,ix]
        for f in(1.,.6,.3,.1):   # reflected point if it lies on the figure, else nearer to the edge
            ry=np.clip((iy+(iy-yy)*f).round().astype(int),0,y1-y0-1); rx=np.clip((ix+(ix-xx)*f).round().astype(int),0,x1-x0-1); ok=sure[ry,rx]
            if f==1.: got=ok; o=np.where(ok[...,None],cc[ry,rx],o)
            else: new=ok&~got; o=np.where(new[...,None],cc[ry,rx],o); got=got|ok
        
        lo=nc(c,sf,9); wt=cv2.GaussianBlur(sf,(0,0),9)[...,None]
        for g in(18,36,80): w2=cv2.GaussianBlur(sf,(0,0),g)[...,None]; q=np.clip(wt*3,0,1); lo=lo*q+nc(c,sf,g)*(1-q); wt=np.maximum(wt,w2)
        lo=cv2.GaussianBlur(lo,(0,0),7); o=(lo+o*.9)*.97; k=np.clip((A-120)/100,0,1)[...,None]*1.; k=np.where((e[y0:y1,x0:x1]>0)[...,None],k,1); rgb[y0:y1,x0:x1]=c*k+o*(1-k); a=np.maximum(a,cv2.GaussianBlur(e,(0,0),1.))
    out(fig,name,rgb,a)
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
def disc(c,r): return np.clip(r-np.hypot(XX-c[0],YY-c[1])+.5,0,1)*255
def cap(m,c,r,away):
    '''round off a limb at its joint c: what lies beyond the joint (seen from the point `away` on the limb) and further than r is given back to the neighbour'''
    v=np.array(away,float)-c; v/=np.linalg.norm(v); return np.where((XX-c[0])*v[0]+(YY-c[1])*v[1]<0,np.minimum(m,disc(c,r)),m)
def red():
    A=smooth(mask('red')); f=np.float32
    hat=un([(1380,595),(1662,595),(1662,652),(1650,653),(1612,672),(1562,686),(1510,695),(1460,697),(1420,694),(1408,688),(1383,680)]); 
    hd=un([(1440,668),(1442,722),(1456,735),(1472,741),(1480,752),(1500,763),(1530,765),(1556,756),(1574,737),(1586,718),(1598,722),(1608,725),(1622,708),(1622,668),(1440,668)])
    uR=un([(1402,752),(1404,866),(1396,890),(1362,912),(1335,902),(1300,900),(1276,892),(1270,870),(1330,785),(1370,758)]); fR=un([(1276,888),(1300,896),(1335,898),(1362,908),(1366,922),(1342,967),(1302,1030),(1300,1062),(1285,1077),(1240,1097),(1200,1104),(1200,1075),(1240,1015),(1258,930)])
    uL=un([(1600,736),(1702,736),(1702,900),(1652,925),(1610,915),(1560,918),(1558,880),(1572,820),(1586,772)]); fL=un([(1560,914),(1610,911),(1654,921),(1642,946),(1612,985),(1562,1025),(1564,1050),(1530,1072),(1482,1070),(1473,1045),(1500,1003),(1520,998),(1535,965),(1553,925)])
    uR=cap(uR,(1378,800),44,(1318,900)); uL=cap(uL,(1628,785),50,(1608,915)); uL=cap(uL,(1608,900),46,(1628,785)); uR=cap(uR,(1318,892),44,(1378,800))
    fR=cap(fR,(1320,898),43,(1255,1055)); fL=cap(fL,(1608,918),45,(1515,1036))
    rp=np.clip(((NS[...,2]-NS[...,1])-50)/14,0,1); rp=cv2.dilate(rp,np.ones((3,3),np.uint8)); hd=hd*np.where((XX>1582)|(XX<1462),1-rp,1)
    lg=un([(1286,1100),(1312,1104),(1345,1114),(1400,1129),(1425,1137),(1425,1405),(1190,1405),(1190,1250),(1286,1120)],[(1553,1102),(1590,1073),(1640,1057),(1676,1054),(1702,1060),(1692,1235),(1550,1235)])
    m=lambda *q: A*np.minimum.reduce([x/255 for x in q]); inv=lambda *q: 255-np.maximum.reduce(q)
    part('red','legs',m(lg),un([(1350,1058),(1396,1070),(1403,1128),(1400,1132),(1345,1116),(1310,1106),(1316,1096)],[(1575,1000),(1664,1000),(1676,1058),(1590,1077),(1566,1100)]))
    noblue=np.where(XX>1600,np.clip((NS[...,2]-NS[...,0]-20)/20,0,1),1)*255
    part('red','torso',m(noblue,inv(hat,hd,uR,fR,uL,fL,lg,un([(1330,845),(1383,860),(1386,900),(1382,935),(1330,962)]))),un([(1586,722),(1612,726),(1645,750),(1656,800),(1660,870),(1650,950),(1640,1010),(1560,1072),(1476,1072),(1470,1010),(1540,900)],[(1470,735),(1590,715),(1590,770),(1480,775)]))
    part('red','armR',m(uR),disc((1384,806),42)); part('red','foreR',m(fR),disc((1320,898),42))
    melt=np.clip((np.hypot(XX-1585,YY-765)-22)/38,0,1)*255; part('red','armL',np.minimum(m(uL),melt),np.minimum(disc((1612,800),44),melt)); skin=np.clip((66-(NS[...,2]-NS[...,1]))/12,0,1)*255; skin[1000:1022]=np.maximum(skin[1000:1022],0); skin=cv2.morphologyEx(skin.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)).astype(np.float32); hz=un([(1470,1000),(1492,1006),(1522,1008),(1545,1018),(1562,1034),(1570,1080),(1470,1080)]); fL=np.where(hz>0,np.minimum(fL,cv2.GaussianBlur(skin,(0,0),1)),fL); part('red','foreL',m(fL),disc((1608,918),43))
    part('red','hat',m(hat))
    # the head: his own mouth, nose and cheeks; the brow and eyes the hat hid come from the same painter's sheep shearer in green (June page)
    ap=cv2.imread('research/raw/landscapes/spinola_jun_sheep.jpg').astype(np.float32); th=np.radians(9); sc=1.30; c_,s_=np.cos(th)*sc,np.sin(th)*sc; F=np.float32([[c_,-s_,0],[s_,c_,0]]); q=F[:,:2]@np.float32([1448,4766]); F[0,2]=1509-q[0]; F[1,2]=714-q[1]; don=cv2.warpAffine(ap,F,(W,H),flags=cv2.INTER_CUBIC)
    np.save(PL+'_don.npy',don[560:800,1400:1660]); own=m(hd,inv(hat))
    face=un([(1466,705),(1468,680),(1474,655),(1500,640),(1540,640),(1566,652),(1578,680),(1580,705)]); br=np.interp(np.arange(W),[1383,1408,1420,1460,1510,1562,1612],[680,688,694,698,697,689,674]); k=np.clip((br[None]+9-np.arange(H)[:,None])/9,0,1); own=own*np.where(XX>1580,np.clip((YY-br[None]-3)/3,0,1),1); sel=(own>200); mu=lambda a,b: a[b].mean(0)
    skin=poly([(1490,706),(1550,706),(1550,725),(1490,725)])>0; dsk=poly([(1488,672),(1550,672),(1550,682),(1488,682)])>0; gain=mu(NS,skin)/np.maximum(mu(don,skin),1); don=don*gain; rgb=don*k[...,None]+NS*(1-k[...,None]); hair=un([(1452,725),(1452,690),(1458,662),(1474,645),(1500,636),(1545,636),(1575,645),(1592,664),(1606,700),(1612,728),(1590,720),(1580,700),(1566,652),(1480,650),(1468,700),(1464,730)]); 
    out('red','head',rgb,np.maximum(own,np.maximum(cv2.GaussianBlur(face,(0,0),1.2),0)*np.clip((704-np.arange(H))/4,0,1)[:,None]))
def right():
    A=smooth(mask('right')); m=lambda *q: A*np.minimum.reduce([x/255 for x in q]); inv=lambda *q: 255-np.maximum.reduce(q)
    hd=un([(2262,595),(2570,595),(2570,742),(2502,747),(2482,792),(2466,795),(2445,783),(2405,786),(2370,777),(2335,772),(2316,745),(2326,712),(2280,728),(2262,718)]); lg=un([(2190,990),(2236,992),(2300,1000),(2360,1006),(2424,1006),(2470,1040),(2660,1140),(2660,1460),(2190,1460)])
    up=un([(2446,806),(2480,812),(2565,880),(2561,955),(2546,989),(2500,1012),(2474,1011),(2456,988),(2447,900)]); fn=un([(2478,1010),(2500,1010),(2546,988),(2558,980),(2566,1040),(2604,1060),(2604,1112),(2572,1128),(2500,1124),(2518,1080),(2502,1040)]); ff=un([(2556,900),(2665,885),(2665,980),(2558,968),(2558,940)])
    up=cap(up,(2475,845),44,(2520,985)); ff=ff
    part('right','legs',m(lg,inv(fn)),un([(2236,955),(2422,965),(2428,1012),(2360,1010),(2232,998)])); part('right','torso',m(inv(hd,lg,up,fn,ff)),un([(2325,735),(2424,735),(2446,768),(2476,793),(2476,800),(2330,800)],[(2432,792),(2478,798),(2494,824),(2505,900),(2470,962),(2445,985)]))
    part('right','head',m(hd)); part('right','armN',m(up),disc((2474,850),40)); part('right','foreN',m(fn),disc((2522,985),30)); part('right','foreF',m(ff),un([(2425,915),(2560,913),(2560,966),(2425,975)]))
def woman():
    A=np.maximum(smooth(mask('woman')),cv2.GaussianBlur(un(WARM,HOOK),(0,0),1)); A=A*(1-un([(1189,462),(1203,462),(1207,520),(1200,520),(1193,500)])/255); m=lambda *q: A*np.minimum.reduce([x/255 for x in q]); inv=lambda *q: 255-np.maximum.reduce(q)
    au=un([(1180,382),(1196,386),(1206,402),(1217,432),(1214,441),(1200,443),(1196,428),(1185,416)]); af=un([(1199,436),(1216,434),(1222,452),(1228,499),(1206,503),(1203,470)]); jg=un([(1205,498),(1229,496),(1266,560),(1266,602),(1240,626),(1213,622),(1209,600),(1208,585),(1207,560),(1202,540),(1200,515)])
    gap=un([(1195,436),(1204,440),(1207,520),(1199,518),(1186,490),(1190,465)],[(1201,512),(1207,560),(1209,600),(1213,626),(1240,626),(1240,500)])
    dark=np.clip((34-(NS[...,1]-NS[...,2]))/10,0,1)*np.clip((112-NS.mean(-1))/12,0,1)*255; s1=cv2.GaussianBlur(np.minimum(dark,un([(1106,702),(1138,702),(1140,738),(1106,738)])),(0,0),1.4); s2=cv2.GaussianBlur(np.minimum(dark,un([(1170,702),(1196,702),(1196,733),(1170,733)])),(0,0),1.4)
    part('woman','shoeA',s1); part('woman','shoeB',s2); part('woman','body',m(inv(au,af,jg,gap)),un([(1176,386),(1190,388),(1196,402),(1196,440),(1176,440)])); part('woman','armU',m(au),disc((1194,399),12)); part('woman','armF',m(af),disc((1207,439),8)); part('woman','jug',m(jg))
def man():
    A=np.maximum(smooth(mask('man')),cv2.GaussianBlur(un([(408,398),(452,394),(463,412),(442,432),(410,430)]),(0,0),1)); A[:, :189]=0; m=lambda *q: A*np.minimum.reduce([x/255 for x in q]); inv=lambda *q: 255-np.maximum.reduce(q)
    hd=un([(278,215),(408,215),(408,292),(374,294),(362,312),(346,320),(328,317),(304,301),(292,286),(280,262)]); ar=un([(338,322),(362,309),(372,304),(400,309),(462,343),(502,365),(502,396),(468,402),(465,427),(440,437),(400,434),(360,422),(322,404),(316,372)]); lg=un([(170,458),(200,460),(262,461),(300,454),(332,443),(370,500),(330,520),(272,510),(272,552),(170,552)])
    part('man','legs',m(lg),un([(205,410),(325,410),(332,450),(300,459),(262,466),(200,464)])); part('man','body',m(inv(ar,lg,hd)),un([(300,290),(352,305),(366,316),(362,372),(330,410),(312,402)])); part('man','arms',m(ar)); part('man','head',m(hd))
def boy():
    A=smooth(mask('boy')); m=lambda *q: A*np.minimum.reduce([x/255 for x in q]); inv=lambda *q: 255-np.maximum.reduce(q)
    ar=un([(605,635),(655,635),(662,676),(700,700),(728,716),(727,796),(700,780),(655,728),(610,705)]); st=line([(880,868),(932,812)],8).astype(np.float32); part('boy','body',m(inv(ar)),un([(700,715),(740,715),(740,800),(712,790)])); part('boy','arm',m(ar))
def bundle():
    A=smooth(mask('bundle')); part('hay','bundle',A); fork()
def fork():
    from tools_mask import F_sh
    a=line(F_sh,10).astype(np.float32); q=np.array(F_sh,float); v=q[-1]-q[0]; v/=np.linalg.norm(v); u=XX*v[0]+YY*v[1]; w=-XX*v[1]+YY*v[0]; r=np.random.RandomState(3); g=cv2.GaussianBlur(r.normal(0,1,(900,60)).astype(np.float32),(0,0),sigmaX=.8,sigmaY=9); g/=g.std(); n=cv2.remap(g,(w-w[a>0].min()+3).astype(np.float32),(u-u[a>0].min()).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    d=cv2.distanceTransform((a>120).astype(np.uint8),cv2.DIST_L2,5); col=np.array([50,64,76],np.float32)*(.78+.075*np.minimum(d,5)+.13*n)[...,None]; out('hay','fork',col,a)
    # its two prongs, only seen when the hay is off them
    b=q[0] if q[0][1]<q[-1][1] else q[-1]; k=-v if q[0][1]<q[-1][1] else v; c=np.array([-k[1],k[0]]); P2=lambda *t: [tuple((b+k*u_+c*w_).tolist()) for u_,w_ in t]
    t=np.maximum(line(P2((-3,0),(6,8),(20,10),(50,7)),5),line(P2((-3,0),(6,-8),(20,-10),(50,-7)),5)).astype(np.float32); out('hay','tines',np.ones((H,W,3),np.float32)*np.array([44,56,66],np.float32)*(1+.1*n)[...,None],t)
def raker():
    A=smooth(mask('raker')); A=A*(1-un([(2690,430),(2712,425),(2716,455),(2690,460)])/255); m=lambda *q: A*np.minimum.reduce([x/255 for x in q]); inv=lambda *q: 255-np.maximum.reduce(q)
    part('raker','all',A)
    # the rake got lost behind the scythe in the painting: its head, in the wood of its own handle
    a=np.zeros((H,W),np.float32); rgb=NS.copy(); src=cv2.imread(D+'raw/rake.png',cv2.IMREAD_UNCHANGED); x,y=json.load(open(D+'raw/rake.json'))['origin']; h,w=src.shape[:2]; rgb[y:y+h,x:x+w]=src[...,:3]; a[y:y+h,x:x+w]=src[...,3]
    from tools_mask import line as ln; bar=ln([(2536,768),(2563,794),(2590,822)],9); teeth=np.maximum.reduce([ln([(2540+9.6*i,772+9.6*i),(2531+9.6*i,784+9.6*i)],4) for i in range(6)]); z=np.maximum(bar,teeth).astype(np.float32); col=np.array([52,72,88],np.float32)*(1+.18*cv2.resize(np.random.RandomState(1).normal(0,1,(H//3,W//3)).astype(np.float32),(W,H)))[...,None]; k=z[...,None]/255*(1-a[...,None]/255); rgb=rgb*(1-k)+col*k; rgb=np.where((z>0)[...,None]&(a<20)[...,None],col,rgb); out('raker','rake',rgb,np.maximum(a,z))
def cart():
    """hay without man and bundle (behind the boy), the two horses with the ground they stand on (before the boy), the grey's head"""
    L=cv2.imread(PL+'land.png').astype(np.float32); land=NS.copy(); land[0:1512,200:3140]=L[80:1592,0:2940]
    hay=cv2.imread(D+'raw/hay.png',cv2.IMREAD_UNCHANGED); x,y=json.load(open(D+'raw/hay.json'))['origin']; h,w=hay.shape[:2]; rgb=NS.copy(); rgb[y:y+h,x:x+w]=hay[...,:3]
    a=np.zeros((H,W),np.float32); a[y:y+h,x:x+w]=hay[...,3]; sm=cv2.GaussianBlur(rgb,(0,0),1.5); g=np.clip((sm[...,1]-sm[...,2]*1.03)/8,0,1)+np.clip((sm[...,0]-sm[...,2]*1.06)/8,0,1); g=cv2.dilate(np.clip(g,0,1).astype(np.float32),np.ones((5,5),np.uint8)); edge=(cv2.erode((a>128).astype(np.uint8),np.ones((45,45),np.uint8))==0)&(np.arange(W)[None]>300)&(np.arange(H)[:,None]<840)
    a2=np.where(edge,a*(1-np.clip(g,0,1)),a); k=cv2.morphologyEx((a2>120).astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); ys=np.arange(H)[:,None]; rag=cv2.resize(np.random.RandomState(4).normal(0,1,(H//6+2,W//9+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); f=cv2.GaussianBlur(k.astype(np.float32),(0,0),3)+rag*.10*(ys<840); a3=np.clip((f-.5)*4+.5,0,1)*255; a3[ys[:,0]>840]=a[ys[:,0]>840]; a3[:,:200]=np.maximum(a3[:,:200],a[:,:200])
    part('hay','hay',a3,None,rgb)
    hw=smooth(mask('white')); hb=smooth(mask('brown')); body=un([(170,903),(214,906),(255,922),(288,945),(297,918),(312,922),(322,960),(345,1000),(345,1262),(170,1275)]); legs=un([(560,1100),(660,1110),(780,1150),(800,1215),(700,1300),(520,1300),(420,1120)])
    gr=np.zeros((H,W),np.uint8); gr=poly([(170,1130),(780,1130),(800,1216),(948,1226),(940,1509),(170,1509)]); d=cv2.distanceTransform(np.pad(gr[:,1:],((0,0),(1,0)),constant_values=255)*0+gr,cv2.DIST_L2,5); n=cv2.resize(np.random.RandomState(2).normal(0,1,(H//10+2,W//10+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); rt=np.clip((938-np.arange(W)[None]+n*9)/26,0,1); bt=np.clip((1506-np.arange(H)[:,None]+n*4)/14,0,1); ga=gr*rt*bt
    boy=cv2.dilate(mask('boy'),np.ones((9,9),np.uint8)); ga=np.where((boy>0)&(np.arange(H)[:,None]<1222)&(np.arange(W)[None]>835),0,ga)
    nk=un([(735,985),(795,975),(860,1040),(915,1200),(915,1445),(768,1445),(778,1250),(757,1185),(764,1100),(746,1040)]); head=np.minimum(hw,nk); low=np.clip((np.arange(H)-1176)/10,0,1)[:,None]
    g_=gr*(1-np.clip(cv2.dilate(np.maximum.reduce([hw,hb,boy]).astype(np.uint8),np.ones((15,15),np.uint8)).astype(np.float32)/255,0,1)); w_=(g_>128).astype(np.float32)*(np.arange(H)[:,None]>1230); nc=lambda im,w,g: cv2.GaussianBlur(im*w[...,None],(0,0),g)/np.maximum(cv2.GaussianBlur(w,(0,0),g),1e-4)[...,None]; land=land-cv2.GaussianBlur(land,(0,0),28)+nc(NS,w_,34)
    rgb=NS.copy(); hh=cv2.GaussianBlur(cv2.dilate(head.astype(np.uint8),np.ones((17,17),np.uint8)).astype(np.float32),(0,0),2)/255*low; rgb=rgb*(1-hh[...,None])+land*hh[...,None]
    al=np.maximum.reduce([hw*(1-low*(head>0)),hb,body,np.minimum(legs,255),ga]); al[:, :172]=0; out('hay','horses',rgb,al); part('hay','head',head)
if __name__=='__main__':
    for n in sys.argv[1:] or ['red','right','woman','man','boy','bundle','raker','cart']: globals()[n]()
    json.dump(META,open(D+'parts.json','w'),indent=0)
