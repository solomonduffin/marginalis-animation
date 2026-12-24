"""s24 plates. python scenes/s24/bake.py masks|fill|layers|...   All coordinates are pixels of the scan bening_gathering_twigs.jpg (4872 x 2872)."""
import sys,os,json; import numpy as np,cv2; from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); sys.path[:0]=[R,R+'/tools']; cv2.setNumThreads(4); Image.MAX_IMAGE_PIXELS=None
from cut import call
SRC='research/raw/landscapes/bening_gathering_twigs.jpg'; W='assets/plates/s24/work/'; P='assets/plates/s24/'; C='assets/cut/s24/'; os.makedirs(W,exist_ok=True)
def rd(p): return np.asarray(Image.open(p))
def wr(p,a): Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(p,compress_level=2)
H0,W0=2872,4872
def poly(*ps):
    z=np.zeros((H0,W0),np.uint8)
    for p in ps: cv2.fillPoly(z,[np.array(p,np.int32)],255,lineType=cv2.LINE_AA)
    return z
def dil(m,k): return cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*k+1,)*2))
L_TRUNK=[(985,790),(980,930),(965,1130),(960,1400),(934,1475),(907,1760),(866,1880),(1100,1900),(1042,1760),(1056,1475),(1060,1230),(1050,1030),(1062,870),(1135,790)]
O_TRUNK=[(3030,262),(3025,460),(3020,530),(2980,615),(3000,710),(3005,850),(3015,1030),(3045,1230),(3060,1400),(3085,1500),(3080,1680),(3065,1750),(3110,1830),(3125,2000),(3155,2150),(3155,2350),(3150,2450),(3140,2600),(3390,2600),(3365,2560),(3355,2450),(3350,2300),(3345,2150),(3320,2000),(3300,1890),(3260,1500),(3240,1400),(3190,1130),(3175,830),(3165,650),(3165,470),(3185,262)]
ORN_L=[(262,255),(262,860),(330,860),(345,800),(365,700),(345,560),(545,480),(545,440),(520,330),(610,300),(835,310),(840,250)]
ORN_R=[(4020,255),(4020,345),(4100,365),(4180,355),(4200,320),(4330,330),(4330,400),(4320,480),(4470,460),(4500,560),(4460,680),(4460,730),(4510,800),(4640,800),(4640,255)]
STAIN=[(3690,430),(3710,370),(3780,340),(3920,345),(4010,380),(4035,450),(4020,530),(3950,560),(3800,560),(3710,510)]
COT=[(3308,1470),(3560,1520),(3600,1440),(3790,1250),(3860,1140),(3920,1085),(3990,1040),(4090,1025),(4205,1030),(4205,880),(4240,870),(4400,870),(4400,1030),(4470,1020),(4560,1050),(4700,1050),(4700,2230),(4440,2240),(4180,2210),(3930,2170),(3930,2120),(4000,2000),(3950,2000),(3730,1985),(3560,1965),(3560,1800),(3580,1600),(3520,1540),(3430,1600),(3308,1590)]
if __name__=='__main__': A=np.ascontiguousarray(rd(SRC)[...,:3])
STAMPS=[
 ([(1625,1440),(1765,1440),(1770,1605),(1660,1605)],128,-62,True),                                                         # bushes behind the fence
 ([(1690,1600),(1835,1595),(1838,1752),(1690,1755)],150,-2),                                                            # the wattle fence goes on to the left
 ([(1475,1640),(1680,1600),(1700,1800),(1480,1800)],-195,10),([(1680,1735),(1915,1735),(1915,1800),(1690,1800)],430,8), # meadow
 ([(1515,1790),(1745,1790),(1745,1990),(1530,1990)],-222,0), # bank with leaves
 ([(1510,1975),(1770,1975),(1770,2150),(1500,2150)],450,8),([(1750,1975),(1945,1975),(1955,2150),(1750,2150)],330,14,True),     # grass
 ([(1500,2130),(1930,2130),(1940,2280),(1885,2430),(1560,2440),(1485,2300)],840,-14),
 ([(2690,1650),(2900,1640),(2900,1800),(2690,1800)],-1395,10),([(2885,1690),(3060,1690),(3060,1800),(2885,1800)],-1580,14,True),
 ([(2690,1790),(2935,1790),(2935,2000),(2700,2000)],-800,0,True),([(2925,1790),(3150,1800),(3150,2010),(2925,2000)],-1625,0,True),
 ([(2660,1985),(3110,1985),(3120,2140),(2650,2140)],-730,6,True),([(2590,2120),(3150,2120),(3160,2300),(3160,2440),(2900,2425),(2640,2320),(2585,2200)],-425,0,True),
 ([(1738,1790),(1905,1790),(1905,1995),(1738,1995)],832,-4)]
def masks():
    a=A.astype(np.float32); mn=a[...,2].astype(np.uint8); hsky=cv2.morphologyEx(mn,cv2.MORPH_CLOSE,np.ones((45,131),np.uint8)); hsky=cv2.GaussianBlur(hsky,(0,0),12); d=hsky.astype(int)-mn
    small=cv2.morphologyEx(mn,cv2.MORPH_CLOSE,np.ones((31,31),np.uint8)).astype(int)-mn
    skyL=poly([(290,268),(2010,268),(2010,930),(1620,940),(1560,990),(1250,985),(1000,960),(760,900),(290,880)]); lowL=poly([(740,880),(1330,880),(1300,1100),(1250,1200),(1290,1300),(1360,1760),(1200,1890),(860,1890),(780,1500),(700,1300),(700,1000)])
    lt=((d>26)&(skyL>0))|((small>30)&(lowL>0)); lt=lt.astype(np.uint8)*255; lt=np.maximum(lt,poly(L_TRUNK))
    n,lab,st,_=cv2.connectedComponentsWithStats((lt>0).astype(np.uint8),connectivity=8); keep=st[:,4]>26; keep[0]=False; lt=(keep[lab]*255).astype(np.uint8)
    skyO=poly([(1950,268),(4140,268),(4140,600),(3560,560),(3420,900),(3180,960),(2700,985),(2450,930),(1950,930)]); ok=((d>26)&(skyO>0)).astype(np.uint8)*255
    # the thin trees behind the cottage stay in the far plate: keep only what belongs to the oak on the right side
    ok[dil(poly([(3440,520),(4300,470),(4300,1000),(3230,1000),(3230,800),(3400,610)]),1)>0]=0
    n,lab,st,_=cv2.connectedComponentsWithStats((ok>0).astype(np.uint8),connectivity=8); keep=st[:,4]>26; keep[0]=False; ok=(keep[lab]*255).astype(np.uint8); ok=np.maximum(ok,poly(O_TRUNK))
    wr(W+'m_ltree.png',lt); wr(W+'m_oak.png',ok); orn=np.maximum(poly(ORN_L,ORN_R),0); lt[orn>0]=0; ok[orn>0]=0
    f=np.zeros((H0,W0),np.uint8)
    for n,g in(('red_raw',14),('blue_raw',14),('bundle_raw',10)):
        i=rd(C+n+'.png')[...,3]; o=json.load(open(C+n+'.json'))['origin']; f[o[1]:o[1]+i.shape[0],o[0]:o[0]+i.shape[1]]=np.maximum(f[o[1]:o[1]+i.shape[0],o[0]:o[0]+i.shape[1]],i)
    f=dil((f>20).astype(np.uint8)*255,14); f=np.maximum(f,poly([(1635,1455),(1720,1455),(1790,1560),(1850,1620),(1860,1700),(1780,1700),(1650,1590)],[(1890,1860),(1960,1860),(1970,1900),(1930,1990),(1960,2060),(1965,2180),(1890,2080),(1870,1990),(1600,2280),(1430,2480),(1390,2480),(1500,2300),(1840,1990)],[(2600,2170),(2790,2180),(2900,2280),(3150,2360),(3150,2480),(3000,2470),(2820,2420),(2600,2300)],[(3080,1880),(3160,1960),(3160,2030),(3080,2010)]))
    wr(W+'m_fig.png',f); allm=np.maximum.reduce([dil(lt,7),dil(ok,7),dil(orn,8),dil(poly(STAIN),10),poly([(1330,915),(1660,915),(1660,984),(1330,988)]),dil(poly(COT),16),f]); wr(W+'m_all.png',allm)
    v=A.copy(); v[allm>0]=(v[allm>0]*.45+np.array([255,0,120])*.55).astype(np.uint8); Image.fromarray(v).resize((1624,957),Image.LANCZOS).save(sys.argv[2])
def fill():
    m=rd(W+'m_all.png').copy(); a=A.copy(); m[:,4640:]=0; frame=np.zeros((H0,W0),np.uint8); frame[:268]=255; frame[2655:]=255; frame[:,:290]=255; frame[:,4552:]=255; m=np.maximum(m,frame); m[:150]=0; m[2790:]=0; m[:,:170]=0; m[:,4680:]=0
    a[:150]=a[268+40]; a[2790:]=a[2600]; T=700; ctx=330; cells=[(y,x) for y in range(150,2790,T) for x in range(170,4680,T)]
    cells.sort(key=lambda c:m[c[0]:c[0]+T,c[1]:c[1]+T].mean())      # easy ones first: the hard ones then lean on good neighbours
    for y,x in cells:
        y1,x1=min(2790,y+T),min(4680,x+T)
        if not m[y:y1,x:x1].any(): continue
        Y0,X0,Y1,X1=max(150,y-ctx),max(170,x-ctx),min(2790,y1+ctx),min(4680,x1+ctx); wr(W+'t.png',a[Y0:Y1,X0:X1]); wr(W+'tm.png',m[Y0:Y1,X0:X1]); r=call('patch',dict(src=W+'t.png',mask=W+'tm.png',out=W+'to.png',maxs=1400))
        if 'error' in r: print(r); continue
        o=rd(W+'to.png'); a[y:y1,x:x1]=o[y-Y0:y1-Y0,x-X0:x1-X0]; m[y:y1,x:x1]=0
    wr(W+'bg0.png',a); Image.fromarray(a).resize((1624,957),Image.LANCZOS).save(sys.argv[2],quality=93)
def stamp(a,pts,dx,dy,flip=False,mode=cv2.NORMAL_CLONE):
    """paint a hole shut with the painter's own strokes from (dx,dy) away, colours matched at the rim"""
    p=np.array(pts,np.int32); x0,y0=p.min(0)-6; x1,y1=p.max(0)+7; s=a[y0+dy:y1+dy,x0+dx:x1+dx].copy(); s=s[:,::-1].copy() if flip else s; m=np.zeros(s.shape[:2],np.uint8); cv2.fillPoly(m,[p-[x0,y0]],255)
    return cv2.seamlessClone(s,a,m,(int((x0+x1-1)//2),int((y0+y1-1)//2)),mode)
def mend():
    a=rd(W+'bg0.png').copy(); f=a.copy()
    for q in STAMPS: a=stamp(a,*q)
    wr(W+'bg1.png',a); Image.fromarray(a[1420:2660,1300:3260]).save(sys.argv[2],quality=92)
def matte(a,b,m,lo=9,hi=95):
    """what the brush laid over the clean ground b to give a: colour and cover, exact when laid back"""
    d=np.abs(a.astype(np.float32)-b.astype(np.float32)).max(2); al=np.clip((cv2.GaussianBlur(d,(0,0),.7)-lo)/(hi-lo),0,1)*(m>0); return al
def unmix(a,b,al):
    k=np.maximum(al,.25)[...,None]; return np.clip((a.astype(np.float32)-(1-k)*b.astype(np.float32))/k,0,255)
def sam(n):
    z=np.zeros((H0,W0),np.float32); i=rd(C+n+'.png')[...,3]; o=json.load(open(C+n+'.json'))['origin']; z[o[1]:o[1]+i.shape[0],o[0]:o[0]+i.shape[1]]=i/255.; return smooth(z)
def smooth(z,s=2.6):
    """scissors that follow the curve: no stairs along the cut"""
    return np.clip((cv2.GaussianBlur(z,(0,0),s)-.5)*2.4+.5,0,1)
def put(name,rgb,al,box=None):
    ys,xs=np.where(al>.01); x0,x1,y0,y1=box or (xs.min(),xs.max()+1,ys.min(),ys.max()+1); wr(name,np.dstack([rgb[y0:y1,x0:x1],al[y0:y1,x0:x1]*255])); json.dump(dict(x=int(x0),y=int(y0),w=int(x1-x0),h=int(y1-y0)),open(name[:-4]+'.json','w')); print(name,x0,y0,x1,y1)
def trees():
    b=rd(W+'bg0.png').astype(np.uint8)
    lt=rd(W+'m_ltree.png'); ok=rd(W+'m_oak.png'); orn=dil(poly(ORN_L,ORN_R),8); st=dil(poly(STAIN),10)
    al=matte(A,b,dil(lt,6)); al[(orn>0)]=0; al=np.maximum(al,sam('ltree_sam')); al[:268]=0; F=unmix(A,b,al)
    # the corner where the gold frame lay over the twigs: twigs of the same tree, turned round
    tw=(1500,300,2010,900); x0,y0,x1,y1=tw; pa=al[y0:y1,x0:x1][:,::-1]; pf=F[y0:y1,x0:x1][:,::-1]; X,Y=262,300; reg=np.zeros((H0,W0),np.float32); reg[Y:Y+600,X:X+510]=1; reg*=cv2.GaussianBlur((orn>0).astype(np.float32),(0,0),6)
    na=np.zeros_like(al); nf=np.zeros_like(F); na[Y:Y+600,X:X+510]=pa; nf[Y:Y+600,X:X+510]=pf; na*=np.clip(reg*3,0,1); k=(na>al)[...,None]; F=np.where(k,nf,F); al=np.maximum(al,na); put(P+'ltree.png',F,al)
    al=matte(A,b,dil(ok,6)); al[(orn>0)|(st>0)]=0; al=np.maximum(al,sam('oak_sam')); al[:268]=0; al[2608:]=0; put(P+'oak.png',unmix(A,b,al),al)
def loc(shape,*ps,o=(0,0)):
    z=np.zeros(shape[:2],np.uint8)
    for q in ps: cv2.fillPoly(z,[(np.array(q)-o).astype(np.int32)],255,lineType=cv2.LINE_AA)
    return z
def lama(rgb,m,n='q'):
    wr(W+n+'.png',rgb); wr(W+n+'m.png',m); r=call('patch',dict(src=W+n+'.png',mask=W+n+'m.png',out=W+n+'o.png')); return rd(W+n+'o.png')[...,:3] if 'out' in r else print(r)
def cutout(n,pad=0):
    i=rd(C+n+'.png').copy(); o=json.load(open(C+n+'.json'))['origin']; return i,o
def bleed(rgb,a):
    """the colour of the figure runs on under its edge, so that no light seam shows"""
    m=(a<.92).astype(np.uint8)*255; k=(a>=.92).astype(np.float32); f=rgb.astype(np.float32); w=cv2.GaussianBlur(k,(0,0),3)[...,None]; g=cv2.GaussianBlur(f*k[...,None],(0,0),3)/np.maximum(w,1e-3); return np.where((k>0)[...,None]|(w<.01),f,g)
def figs():
    from rig import build,check
    # ---- the older man, as painted
    i,o=cutout('red_raw'); o0=o; H,Wd=i.shape[:2]; rgb=A[o[1]:o[1]+H,o[0]:o[0]+Wd].copy(); al=smooth(i[...,3]/255.)
    al=np.maximum(al,loc(rgb.shape,[(345,440),(408,440),(404,700),(262,704),(160,700),(95,680),(88,620),(150,600)])/255.); al=np.maximum(al,loc(rgb.shape,[(58,935),(150,985),(95,1022),(42,1018),(30,985)])/255.); al=smooth(al,2.)
    st=loc(rgb.shape,[(335,452),(372,440),(402,452),(412,470),(330,560),(215,680),(150,735),(110,735),(190,620)],[(20,935),(48,940),(150,1012),(135,1040),(10,975)]); st=np.minimum(st,255); out=lama(np.where((al>.5)[...,None]|(st>0)[...,None],rgb,rgb),dil(st,3))
    red=np.dstack([bleed(out,al),al*255]); wr(C+'red.png',red)
    sp=dict(src=C+'red.png',out=C+'red_rig',foot=[215,985],height=1029,parts=dict(
     torso=dict(rest=True,pivot=[240,690],z=2,fill=['head','armU','armD'],fillpoly=[(72,212),(88,172),(236,150),(255,150),(285,136),(318,136),(345,152),(368,182),(384,226),(386,290),(376,360),(380,410),(392,458),(335,470),(320,300),(240,235),(160,240)]),
     legL=dict(poly=[(100,703),(262,703),(262,760),(225,830),(165,1000),(100,1029),(15,1029),(15,935),(60,900),(90,800)],pivot=[205,700],parent='torso',z=1,over=[(130,640),(255,640),(255,720),(120,720)]),
     legR=dict(poly=[(286,694),(405,694),(397,760),(372,830),(390,945),(290,962),(260,935),(284,850),(288,760)],pivot=[345,690],parent='torso',z=0,over=[(290,630),(395,630),(395,710),(290,710)]),
     head=dict(poly=[(-5,-5),(235,-5),(258,90),(256,130),(242,165),(217,212),(195,214),(150,216),(90,206),(45,196),(38,162),(-5,152)],pivot=[190,200],parent='torso',z=5),
     armU=dict(poly=[(262,15),(385,15),(385,112),(344,116),(345,180),(335,232),(300,262),(262,240),(247,190),(262,118)],pivot=[298,232],parent='torso',z=6,cap=30),
     armD=dict(poly=[(342,150),(427,235),(427,400),(424,468),(345,470),(337,420),(338,330),(330,220)],pivot=[372,200],parent='torso',z=4,cap=26)))
    build(sp)
    # ---- the billhook and the pole he trims
    h,oh=cutout('hook_raw'); ha=smooth(h[...,3]/255.,1.6); X=1640; Y=1450; hw=np.zeros((260,240),np.float32); hw[oh[1]-Y:oh[1]-Y+h.shape[0],oh[0]-X:oh[0]-X+h.shape[1]]=ha; hw=np.maximum(hw,loc(hw.shape,[(1728,1590),(1752,1578),(1800,1640),(1836,1662),(1838,1690),(1812,1690),(1768,1650)],o=(X,Y))/255.); wr(C+'hook.png',np.dstack([bleed(A[Y:Y+260,X:X+240],hw),smooth(hw,1.5)*255]))
    b=rd(W+'bg0.png'); al=np.zeros((H0,W0),np.float32); q,oq=cutout('pole_raw'); al[oq[1]:oq[1]+q.shape[0],oq[0]:oq[0]+q.shape[1]]=smooth(q[...,3]/255.,1.5)
    rt=poly([(1862,1955),(1900,1870),(1965,1880),(1945,1940),(1932,2020),(2045,2120),(2010,2150),(1965,2110),(1960,2180),(1930,2140),(1900,2090),(1888,1985)]); g=A.astype(np.float32).mean(2); rm=np.clip((95-g)/40,0,1)*(rt>0); al=np.maximum(al,rm); al=np.maximum(al,poly([(1808,2038),(1840,1990),(1880,1960),(1895,1975),(1850,2030),(1820,2055)])/255.); pf=bleed(A,al).astype(np.float32); lum=pf.mean(2,keepdims=True); hot=np.clip((pf[...,:1]-1.25*pf[...,1:2]-8)/20,0,1); pf=pf*(1-hot)+np.minimum(lum,86)*np.array([1.12,.98,.82])*hot; put(C+'pole.png',pf,al)
    # ---- the younger man, as painted
    i,o=cutout('blue_raw'); H,Wd=i.shape[:2]; rgb=A[o[1]:o[1]+H,o[0]:o[0]+Wd].copy(); al=i[...,3]/255.; k=lambda ps:[(x+1400-o[0],y+1500-o[1]) for x,y in ps]; al=np.maximum(al,loc(rgb.shape,k([(1332,800),(1372,778),(1400,790),(1452,790),(1446,822),(1400,834),(1350,824)]))/255.); al=smooth(al)
    wr(C+'blue.png',np.dstack([bleed(rgb,al),al*255]))
    build(dict(src=C+'blue.png',out=C+'blue_rig',foot=[250,660],height=677,parts=dict(
     lower=dict(poly=[(150,402),(195,398),(255,378),(330,398),(425,436),(460,677),(335,677),(240,525),(222,470),(175,620),(50,640),(50,560),(100,560),(125,480),(140,428)],over=[(235,320),(420,330),(430,445),(240,420)],pivot=[250,600],z=0),
     upper=dict(rest=True,pivot=[385,400],parent='lower',z=2,fill=['head'],fillpoly=[(62,228),(80,172),(205,140),(200,232)]),
     head=dict(poly=[(-5,-5),(180,-5),(200,60),(232,95),(238,150),(195,170),(168,215),(130,226),(70,215),(10,180),(-5,120)],pivot=[180,160],parent='upper',z=4))))
    # ---- the younger man on his feet: his brother from the companion picture (Ms. 50 recto), in the same coat
    V=rd('research/raw/architecture/village_getty_bening_church.jpg')[...,:3]; i,o=cutout('wblue_raw'); H,Wd=i.shape[:2]; rgb=V[o[1]:o[1]+H,o[0]:o[0]+Wd].copy(); al=smooth(i[...,3]/255.)
    m=loc(rgb.shape,[(232,350),(252,362),(215,420),(110,520),(55,570),(45,560),(150,450)],[(250,345),(320,295),(325,320),(262,360)]); rgb=lama(rgb,dil(m,4)); hsv=cv2.cvtColor(rgb.astype(np.uint8),cv2.COLOR_RGB2LAB).astype(np.float32); T=cv2.cvtColor(rd(C+'blue.png')[...,:3],cv2.COLOR_RGB2LAB).astype(np.float32); ref=T[230:340,240:360].reshape(-1,3)
    sl=loc(rgb.shape,[(15,212),(60,205),(95,215),(108,290),(120,335),(170,372),(165,405),(150,418),(60,395),(30,340),(15,280)],[(270,215),(320,270),(320,345),(290,385),(272,330)]); sl=cv2.GaussianBlur(sl.astype(np.float32)/255,(0,0),2)
    isb=((hsv[...,2]<118)&(al>.3)).astype(np.float32); isb=cv2.GaussianBlur(isb,(0,0),1.2); L=hsv[...,0]; Ls=(L-L[sl>.5].mean())*.95+ref[:,0].mean()-4; dyed=np.dstack([np.clip(Ls,40,235),np.full_like(L,ref[:,1].mean()),np.full_like(L,ref[:,2].mean())]); hsv=hsv*(1-sl[...,None])+dyed*sl[...,None]
    hsv[...,0]+=isb*(1-sl)*14; hsv[...,1]+=isb*(1-sl)*(ref[:,1].mean()-hsv[...,1])*.5; hsv[...,2]+=isb*(1-sl)*(ref[:,2].mean()-hsv[...,2])*.5
    rgb=cv2.cvtColor(np.clip(hsv,0,255).astype(np.uint8),cv2.COLOR_LAB2RGB); wr(C+'wblue.png',np.dstack([bleed(rgb,al),al*255])); hd=rd(C+'blue_rig/head.png')[:,::-1]; wr(C+'wblue_head.png',hd); hj=json.load(open(C+'blue_rig/rig.json'))['parts']['head']['pivot']
    build(dict(src=C+'wblue.png',out=C+'wblue_rig',foot=[190,880],height=894,parts=dict(
     torso=dict(rest=True,pivot=[185,640],z=2,fill=['own']), own=dict(poly=[(95,-5),(290,-5),(290,150),(262,160),(218,196),(150,186),(128,160),(95,140)],pivot=[185,170],parent='torso',z=-9),
     legL=dict(poly=[(40,668),(152,676),(142,780),(140,899),(90,899),(55,790)],pivot=[105,650],parent='torso',z=1,over=[(55,600),(150,600),(150,680),(55,680)]),
     legR=dict(poly=[(190,640),(290,645),(292,780),(345,855),(345,890),(250,885),(248,800),(200,725)],pivot=[240,640],parent='torso',z=0,over=[(200,590),(285,590),(285,650),(200,650)])),
     extra=dict(head=dict(img=C+'wblue_head.png',pivot=[hd.shape[1]-hj[0],hj[1]],parent='torso',at=[165,185],scale=.86,z=5))))
    j=json.load(open(C+'wblue_rig/rig.json')); j['parts'].pop('own'); json.dump(j,open(C+'wblue_rig/rig.json','w'),indent=1)
    for r in('red_rig/torso','red_rig/legL','red_rig/legR','blue_rig/upper','blue_rig/lower','wblue_rig/torso','wblue_rig/legL','wblue_rig/legR'):      # no crumbs beside the body
        q=rd(C+r+'.png').copy(); n,lab,st,_=cv2.connectedComponentsWithStats((q[...,3]>8).astype(np.uint8)); q[(lab!=1+np.argmax(st[1:,4]))]=0; wr(C+r+'.png',q)
    q=rd(C+'red_rig/torso.png').astype(np.float32); ddt=cv2.distanceTransform((q[...,3]>128).astype(np.uint8),cv2.DIST_L2,5); xx=np.arange(q.shape[1])[None]; yy=np.arange(q.shape[0])[:,None]; jt=json.load(open(C+'red_rig/rig.json'))['parts']['torso']['pivot']; lx,ly=xx-jt[0]+240,yy-jt[1]+690; w_=np.clip((lx-326)/16,0,1)*np.clip((ly-120)/25,0,1)*np.clip((475-ly)/16,0,1); n_=cv2.GaussianBlur(np.random.RandomState(8).normal(0,1,q.shape[:2]).astype(np.float32),(0,0),2,sigmaY=11); q[...,:3]*=(1-w_*(.50*np.clip(1-ddt/20,0,1)+.05-.10*n_/n_.std()))[...,None]; wr(C+'red_rig/torso.png',q)      # the side of the coat, in shadow
    # ---- the open hand: palm up when the arm is stretched out to the right (his own skin and brown line)
    q=rd(C+'red_rig/armD.png').copy(); pj=json.load(open(C+'red_rig/rig.json'))['parts']['armD']['pivot']; ox,oy=372-pj[0],200-pj[1]; Q=np.zeros((q.shape[0]+90,q.shape[1]+70,4),np.uint8); Q[:q.shape[0],20:20+q.shape[1]]=q; Q[int(392-oy):]=0; ox-=20
    import skia; L4=6; fist=A[o0[1]+400:o0[1]+455,o0[0]+355:o0[0]+400].reshape(-1,3).astype(np.float32); skin=np.array([190.,136.,107.]); arr=np.zeros((Q.shape[0]*L4,Q.shape[1]*L4,4),np.uint8); sf=skia.Surface(arr); c=sf.getCanvas(); c.scale(L4,L4); c.concat(skia.Matrix.MakeAll(0,-1.12,377-ox,1.12,0,398-oy,0,0,1))
    def col(k,al=255): v=np.clip(skin*k,0,255); return skia.Color(int(v[0]),int(v[1]),int(v[2]),al)
    INK=skia.Color(66,36,26); 
    def shape(ps,k0,k1,y0=-14,y1=20):
        q_=skia.Path(); q_.addPoly([skia.Point(*z) for z in ps],True); e=skia.CornerPathEffect.Make(9); c.drawPath(q_,skia.Paint(AntiAlias=True,PathEffect=e,Shader=skia.GradientShader.MakeLinear([(0,y0),(0,y1)],[col(k0),col(k1)]))); c.drawPath(q_,skia.Paint(AntiAlias=True,PathEffect=e,Style=skia.Paint.kStroke_Style,StrokeWidth=2.0,Color=INK))
    line=lambda x0,y0,x1,y1,w=1.3,cl=INK:c.drawLine(x0,y0,x1,y1,skia.Paint(AntiAlias=True,StrokeWidth=w,Color=cl,StrokeCap=skia.Paint.kRound_Cap))
    shape([(52,8),(78,-2),(98,-13),(106,-12),(104,-4),(88,8),(62,16)],.96,.74)                                           # the fingers behind
    shape([(-6,-15),(16,-13),(30,-6),(54,2),(80,3),(98,-3),(106,0),(102,8),(82,17),(54,23),(24,21),(-6,15)],1.10,.70)     # palm and first finger, a shallow bowl
    shape([(10,-12),(20,-18),(32,-29),(42,-35),(48,-31),(44,-20),(36,-8),(26,0),(14,-2)],1.14,.86,-34,0)                 # thumb
    for k in range(5): line(58+8*k,11-1.5*k,64+8*k,8.5-2*k,1.,col(.66,190))
    line(30,2,50,7,1.4,col(.62)); line(20,9,48,13,2.2,col(1.22,150)); line(60,6,92,3,1.8,col(1.24,170)); line(24,-16,38,-28,1.8,col(1.26,170))
    r_=np.array([134,42,34]); q_=skia.Path(); q_.addPoly([skia.Point(*z) for z in [(-16,-27),(-2,-23),(1,0),(-2,24),(-16,28)]],True); c.drawPath(q_,skia.Paint(AntiAlias=True,PathEffect=skia.CornerPathEffect.Make(5),Shader=skia.GradientShader.MakeLinear([(0,-20),(0,20)],[skia.Color(168,60,46),skia.Color(96,28,24)]))); line(-1,-20,-1,21,1.6,skia.Color(60,22,18)); [line(-14,-14+7*k,-3,-15+7.4*k,1.1,skia.Color(196,92,70,150) if k%2 else skia.Color(80,24,20,150)) for k in range(5)]
    sf.flushAndSubmit(); hb_=arr[...,[2,1,0,3]] if skia.kN32_ColorType==skia.kBGRA_8888_ColorType else arr; hb_=cv2.resize(hb_.astype(np.float32),(Q.shape[1],Q.shape[0]),interpolation=cv2.INTER_AREA); ka=hb_[...,3:4]/255; n_=cv2.GaussianBlur(np.random.RandomState(2).normal(0,1,Q.shape[:2]).astype(np.float32),(0,0),.9)[...,None]*14; hb_[...,:3]+=n_*ka; k0=Q[...,3:4]/255.*(1-ka); at=ka+k0; o4=np.dstack([(hb_[...,:3]+Q[...,:3]*k0)/np.maximum(at,1e-3),at*255]); wr(C+'red_rig/armD_open.png',o4)
    # both arm pictures get the same frame, so that they can be exchanged
    Q2=np.zeros_like(Q); Q2[:q.shape[0],20:20+q.shape[1]]=q; wr(C+'red_rig/armD.png',Q2); j=json.load(open(C+'red_rig/rig.json')); j['parts']['armD']['pivot'][0]+=20; j['parts']['armD']['faces']={'open':'armD_open.png'}; j['parts']['armD']['z']=4.2; hp=j['parts']['armU']; json.dump(j,open(C+'red_rig/rig.json','w'),indent=1)
    # ---- bundles
    i,o=cutout('bundle_raw'); H,Wd=i.shape[:2]; rgb=A[o[1]:o[1]+H,o[0]:o[0]+Wd].copy(); add=loc(rgb.shape,[(100,30),(150,78),(200,122),(300,108),(300,150),(120,120)]); al=smooth(np.maximum(i[...,3],add)/255.,1.6); f=lama(rgb,dil(np.where((add>0)&(i[...,3]<128),255,0).astype(np.uint8),16)); wr(C+'bundle.png',np.dstack([bleed(f,al),al*255]))
    i,o=cutout('roll_raw'); H,Wd=i.shape[:2]; al=smooth(i[...,3]/255.,2.); wr(C+'roll.png',np.dstack([bleed(A[o[1]:o[1]+H,o[0]:o[0]+Wd],al),al*255]))
    j=json.load(open(C+'red_rig/rig.json')); au=j['parts']['armU']; t0=j['parts']['torso']; ax,ay=298-au['pivot'][0],232-au['pivot'][1]; r=Image.open(C+'bundle.png').transpose(Image.FLIP_LEFT_RIGHT); r.save(C+'red_rig/bundle.png'); Image.open(C+'hook.png').save(C+'red_rig/hook.png'); tx,ty=au['at'][0]-298,au['at'][1]-232
    j['parts']['hook']=dict(img='hook.png',pivot=[320-(1640-1462),70-(1450-1573)],z=5.6,parent='armU',at=[320-ax,70-ay]); j['parts']['bundle']=dict(img='bundle.png',pivot=[262,140],z=4.6,parent='torso',at=[312+tx,100+ty],rest=8,scale=1.04); json.dump(j,open(C+'red_rig/rig.json','w'),indent=1)
    j=json.load(open(C+'wblue_rig/rig.json')); hd_=j['parts']['head']; r=Image.open(C+'bundle.png'); r.save(C+'wblue_rig/bundle.png'); j['parts']['bundle']=dict(img='bundle.png',pivot=[250,130],z=3.5,parent='torso',at=[hd_['at'][0]-70,hd_['at'][1]+34],rest=-4,scale=.95); json.dump(j,open(C+'wblue_rig/rig.json','w'),indent=1)
    check([C+'red_rig',C+'blue_rig',C+'wblue_rig'],sys.argv[2],H=560)
X0,Y0,X1,Y1=290,268,4552,2640
def house():
    b=rd(W+'bg0.png'); h=np.maximum(sam('house_sam'),sam('heap_sam')); sg=poly([(3300,1465),(3560,1500),(3600,1560),(3600,1660),(3570,1660),(3500,1580),(3440,1610),(3300,1600)]); h=np.maximum(h,matte(A,b,sg,14,70)); h=np.maximum(h,(poly([(3580,1880),(3950,1900),(4000,1960),(3930,1990),(3730,1985),(3585,1962)])>0)*1.); h=smooth(h,1.4)
    bad=poly([(4315,885),(4388,885),(4388,955),(4315,955)],[(4028,1100),(4200,1060),(4200,1165),(4028,1165)],[(3915,1200),(3970,1200),(3970,1245),(3915,1245)],[(4110,1700),(4200,1690),(4200,1780),(4110,1780)],[(3640,1770),(3700,1770),(3660,1830),(3620,1880),(3600,1870)]); a=lama(A,np.where(bad>0,255,0).astype(np.uint8))
    a=np.where(poly([(3560,860),(4640,860),(4640,2250),(3300,2250),(3300,1460)])[...,None]>0,a,A); put(P+'house.png',bleed(a,h),h,(3290,4640,860,2250))
    # the door without the woman
    m=poly([(3737,1672),(3825,1672),(3828,1800),(3737,1800)]); d=a.astype(np.float32).copy(); src=a[1655:1690,3745:3800].reshape(-1,3).mean(0); n=cv2.GaussianBlur(np.random.RandomState(1).normal(0,1,(H0,W0)).astype(np.float32),(0,0),6,sigmaY=22); n/=n.std(); d=np.where(m[...,None]>0,np.array([58,42,30])+n[...,None]*7,d); put(P+'door_dark.png',d,cv2.GaussianBlur(m/255.,(0,0),1.5))
    # lamplight behind the shutters and in the upper half of the door: the painter's own strokes, from dark amber to bright yellow
    w=poly([(3862,1642),(4035,1642),(4040,1750),(3862,1752)]); g=cv2.GaussianBlur(a.astype(np.float32).mean(2),(0,0),.8); lo,hi=np.percentile(g[w>0],[4,96]); u=np.clip((g-lo)/(hi-lo),0,1); yy,xx=np.mgrid[0:H0,0:W0]; ed=cv2.distanceTransform((m>127).astype(np.uint8),cv2.DIST_L2,5); dr=(.20+.50*np.exp(-np.hypot((xx-3806)/62.,(yy-1772)/88.)**2)+.045*n)*(.45+.55*np.clip(ed/13,0,1)); dr=np.where((yy>1690)&(yy<1697),dr*.55,dr); u=np.where(m>0,dr,.30+.70*u); u=u*np.where(m>0,1,1-.30*np.clip(np.hypot((xx-3950)/110.,(yy-1700)/75.),0,1))
    for x in(3862,3921,3978,4037): u=np.where((w>0)&(np.abs(xx-x-(yy-1700)*.02)<4.5),.10,u)
    u=np.where((w>0)&(np.abs(yy-1697)<3.5),.14,u); ramp_=np.array([[52,20,8],[168,74,18],[240,150,44],[255,206,96],[255,238,170]],np.float32); q=np.clip(u,0,.999)*4; i=q.astype(int); f=(q-i)[...,None]; c=ramp_[i]*(1-f)+ramp_[i+1]*f; put(P+'lit.png',c,cv2.GaussianBlur(np.maximum(w,m)/255.,(0,0),1.3))
    b1=rd(W+'bg1.png'); wr(P+'bg.png',b1[Y0:Y1,X0:X1]); wr(P+'preview.png',b1[Y0:Y1,X0:X1])
def cap(al,thick,up,rs,wave=18.,lo=.25,face=0):
    """snow on every upper edge: order 1 at the edge, less further down; grows with the amount"""
    h,w=al.shape; a=al.copy()
    if up: a=np.maximum(a,cv2.dilate(al,np.ones((up+1,1),np.uint8),anchor=(0,0)))
    b=a>.35; run=np.zeros((h,w),np.float32); c=np.zeros(w,np.float32); up_=np.ones((h,w),np.float32)
    if face: gx=cv2.Sobel(cv2.GaussianBlur(a.astype(np.float32),(0,0),face),cv2.CV_32F,1,0); gy=cv2.Sobel(cv2.GaussianBlur(a.astype(np.float32),(0,0),face),cv2.CV_32F,0,1); up_=np.clip((gy/(np.hypot(gx,gy)+1e-6)-.30)/.4,0,1)      # only edges that look up carry snow
    u=np.zeros(w,np.float32); U=np.zeros((h,w),np.float32)
    for y in range(h): c=np.where(b[y],c+1,0); u=np.where(c==1,up_[y],u); run[y]=c; U[y]=u
    n=cv2.GaussianBlur(rs.normal(0,1,(h,w)).astype(np.float32),(0,0),wave); n/=n.std(); t=np.maximum(2.,thick*(1+.38*n))*np.maximum(U,1e-3); o=.95*np.clip(1-(run-1)/t*(1-lo),0,1)*(run<=t)*b; return o
def dabs(shape,cnt,rs,ya,yb,big,allow,oy=0,lo=.12,hi=1.,flat=.42,fw=.27,keep=None):
    h,w=shape; o=np.zeros((h,w),np.float32); f=cv2.GaussianBlur(rs.normal(0,1,(h//8,w//8)).astype(np.float32),(0,0),9,sigmaY=4); f=cv2.resize(f/f.std(),(w,h),interpolation=cv2.INTER_CUBIC); L=[]
    if keep is not None: keep.append(f)
    for i in range(cnt):
        u=rs.rand()**.8; y=int(ya+(yb-ya)*u); x=int(rs.rand()*w)
        if not(0<=y<h) or allow[y,x]==0: continue
        s=big[0]+(big[1]-big[0])*(y-ya)/(yb-ya); L.append((float(np.clip(.47+fw*f[y,x]+.15*rs.normal(),lo,hi)),x,y,s*rs.uniform(.6,1.4)))
    for v,x,y,s in sorted(L): cv2.ellipse(o,(x*16,y*16),(int(s*16),int(s*flat*16)),float(rs.uniform(-14,14)),0,360,v,-1,cv2.LINE_AA,4)
    return o
def snow():
    rs=np.random.RandomState(24); tone=lambda sh,s:cv2.GaussianBlur(rs.normal(0,1,sh).astype(np.float32),(0,0),s)
    def out(n,o,st=None,veil=None):
        st=np.ones_like(o) if st is None else st
        al=np.clip(cv2.GaussianBlur((o>.03).astype(np.float32),(0,0),.8),0,1) if veil is None else np.maximum((veil>0)*1.,(o>.03)*1.); g=np.zeros_like(o) if veil is None else veil; wr(P+'sn_'+n+'.png',np.dstack([o*255,g*255,255*st,al*255])); print('snow',n,o.shape)
    q=rd(P+'ltree.png')[...,3]/255.; o=cap(q,13,3,rs); o[1100:]*=.8; o[:22]=0; out('ltree',o)
    q=rd(P+'oak.png')[...,3]/255.; o=cap(q,15,3,rs); o[560:,900:1500]*=0; o=np.maximum(o,dabs(q.shape,900,rs,300,2330,(5,9),(q>.9),flat=1.2)*(q>.6)*.55); ft=np.zeros(q.shape,np.uint8); ft[2255:,1130:1500]=255; o=np.maximum(o,dabs(q.shape,1500,rs,2262,2336,(9,14),ft,lo=.45)*(q>.4)); o[:22]=0; out('oak',o)
    j=json.load(open(P+'house.json')); q=rd(P+'house.png')[...,3]/255.; big=cap(q,34,5,rs,26.,face=7); lx,ly=lambda x:x-j['x'],lambda y:y-j['y']; Z=lambda *ps:loc(q.shape,*ps,o=(j['x'],j['y']))
    roof=Z([(3540,1500),(3800,1245),(3900,1110),(4000,1040),(4640,1040),(4640,1695),(4200,1695),(4130,1580),(4060,1500),(3800,1470)]); o=np.maximum(big,dabs(q.shape,11000,rs,150,840,(5,10),roof,hi=.86,flat=.5,fw=.12)*(roof>0)*(q>.5)); hm=sam('heap_sam')[j['y']:j['y']+q.shape[0],j['x']:j['x']+q.shape[1]]; hm=np.pad(hm,((0,q.shape[0]-hm.shape[0]),(0,q.shape[1]-hm.shape[1]))); hp=(hm>.5).astype(np.uint8)*255; o=np.where(cv2.dilate(hp,np.ones((9,9)))>0,0,o); o=np.maximum(o,cap(hm,34,3,rs,14.,face=7)); o=np.maximum(o,dabs(q.shape,900,rs,930,1330,(8,14),hp,hi=.7,flat=.35)*(q>.5)); o[:,-90:]=np.where(hp[:,-90:]>0,0,o[:,-90:]); out('house',o,None,np.where((roof>0)&(q>.5),.50,.004*(q>.5)).astype(np.float32))
    b=rd(W+'bg1.png')[Y0:Y1,X0:X1]; sh=b.shape[:2]; G=lambda *ps:loc(sh,*ps,o=(X0,Y0)); land=G([(290,900),(700,850),(1000,960),(1330,1010),(1560,960),(1700,1040),(2000,980),(2600,990),(3000,990),(3200,1060),(3600,1230),(4552,1300),(4552,2640),(290,2640)]); water=G([(290,1090),(700,1080),(960,1060),(1330,1090),(1200,1200),(900,1300),(620,1360),(420,1480),(290,1560)]); land=np.where(water>0,0,land)
    kf=[]; o=np.maximum(dabs(sh,15000,rs,620,1420,(2.6,5.5),land,hi=.9),dabs(sh,42000,rs,1380,2380,(4.5,12.5),land,hi=.95,keep=kf)); vl=np.clip(.45+.17*kf[0],.05,.82)*(land>0); g=b.astype(np.float32).mean(2); dk=np.clip(cv2.morphologyEx(g.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)).astype(np.float32)-g-24,0,40)/40; twig=(dk>.45).astype(np.float32); o=o*(1-.55*twig)      # twigs and leaves stay dark in the snow
    tw=G([(3200,470),(4400,470),(4400,1100),(3900,1100),(3600,1480),(3200,1480)]); o=np.maximum(o,cap(dk,4,2,rs)*.8*(tw>0)); fen=G([(1880,2360),(3150,2360),(3150,2640),(1880,2640)],[(300,2000),(1500,2000),(1500,2640),(300,2640)],[(3400,2000),(4552,2000),(4552,2640),(3400,2640)]); ny=cv2.GaussianBlur(rs.normal(0,1,sh).astype(np.float32),(0,0),22); fe=cv2.GaussianBlur((fen>0).astype(np.float32),(0,0),45)+.18*ny/ny.std()>.5; o=np.maximum(o,cap(dk,7,1,rs)*.92*fe)
    rf=G([(1990,1600),(2170,1420),(2430,1420),(2570,1590),(2470,1590),(2360,1500),(2230,1470),(2090,1610)],[(2440,1470),(2540,1465),(2700,1590),(2570,1590)]); o=np.maximum(o,dabs(sh,2600,rs,1130,1350,(5,8),rf,hi=.92))
    for cx,cy,rx,ry in((520,1735,90,40),(600,2110,104,48),(1035,2520,98,46),(2247,1905,76,52),(2480,1920,74,48),(3450,2010,60,30)):      # cushions on the stumps
        y0_,x0_=cy-Y0-ry-30,max(0,cx-X0-rx-30); yy,xx=np.mgrid[y0_:y0_+2*ry+60,x0_:x0_+2*rx+60]; nn=cv2.GaussianBlur(rs.normal(0,1,yy.shape).astype(np.float32),(0,0),7); r=np.hypot((xx-(cx-X0))/rx,(yy-(cy-Y0))/ry)+.10*nn/nn.std(); w_=o[y0_:y0_+yy.shape[0],x0_:x0_+yy.shape[1]]; w_[:]=np.where(r<.96,np.clip(.93-.42*(yy-(cy-Y0-ry))/(2*ry)-.10*r+.05*nn/nn.std(),.05,.93),w_)
    yy=np.arange(sh[0])[:,None]+Y0; out('bg',o,np.broadcast_to(np.interp(yy,[1000,1500,1900,2200],[.50,.66,.86,1.]).astype(np.float32),sh),vl)
if __name__=='__main__': globals()[sys.argv[1]]()
