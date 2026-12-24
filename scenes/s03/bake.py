"""Cuts the wood of s03 out of the scans, grades it to blue-green dusk and makes a light map for every piece.
python scenes/s03/bake.py [name ...]   -> assets/cut/s03/NAME.png, NAME_l.png (lit from left) NAME_r.png (lit from right) or NAME_g.png (leaves), sheet in scratch"""
import sys,os,numpy as np,cv2
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
RAW='research/raw/landscapes/'; OUT='assets/cut/s03/'
_c={}
def scan(n):
    if n not in _c: _c.clear(); _c[n]=np.asarray(Image.open(RAW+n+'.jpg').convert('RGB'),np.float32)/255
    return _c[n]
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def lum(a): return a@np.array([.299,.587,.114],np.float32)
G=lambda a,s: cv2.GaussianBlur(a,(0,0),s) if s>0 else a
PAL=np.array([[0,.018,.050,.066],[.22,.055,.150,.165],[.45,.150,.325,.315],[.70,.360,.560,.470],[1,.80,.86,.66]],np.float32)
def grade(a,g=.55,lo=None,hi=None,keep=.30,sat=.8):
    L=lum(a)**g; p0,p1=(np.percentile(L,1.5) if lo is None else lo),(np.percentile(L,99) if hi is None else hi); L=np.clip((L-p0)/(p1-p0),0,1.1)
    m=np.stack([np.interp(L,PAL[:,0],PAL[:,i+1]) for i in range(3)],-1).astype(np.float32)
    o=a**g; ol=lum(o)[...,None]; o=(ol+(o-ol)*sat); o=o/(ol+1e-3)*lum(m)[...,None]
    return np.clip(m*(1-keep)+o*keep,0,1),L
def polymask(sh,polys,box,k,sub=()):
    m=np.zeros(sh,np.uint8); S=8
    for ps,v in ((polys,255),(sub,0)):
        for p in ps: cv2.fillPoly(m,[np.round((np.array(p,np.float32)-[box[0],box[1]])*k*S).astype(np.int32)],v,cv2.LINE_AA,3)
    return m.astype(np.float32)/255
def rough(m,amp,seed=1):
    """makes a scissor line slightly uneven"""
    r=np.random.default_rng(seed); h,w=m.shape; n=lambda s:cv2.resize(r.normal(size=(max(2,int(h/s)),max(2,int(w/s)))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
    X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); return cv2.remap(m,X+(n(26)*.6+n(9)*.4)*amp,Y+(n(23)*.6+n(8)*.4)*amp,cv2.INTER_LINEAR)
def fillholes(m,mx):
    n,lab,st,_=cv2.connectedComponentsWithStats((m<1).astype(np.uint8),connectivity=4); h,w=m.shape
    for i in range(1,n):
        x,y,ww,hh,ar=st[i]
        if ar<mx and x>0 and y>0 and x+ww<w and y+hh<h: m[lab==i]=1
    return m
def leafkey(L,lo,hi,close=9,mn=60,holes=0):
    """leaves are lighter than the gaps: a jagged leafy edge with a solid inside"""
    m=(L>lo).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(close,close))); n,lab,st,_=cv2.connectedComponentsWithStats(m,connectivity=8); keep=np.zeros(n,bool); keep[1:]=st[1:,4]>mn; m=keep[lab].astype(np.uint8); m=fillholes(m,holes).astype(np.float32) if holes else m.astype(np.float32); return ss(.25,.75,G(m,.9))
def clean(c,a,r=3):
    inn=cv2.erode((a>.95).astype(np.uint8),np.ones((r,r),np.uint8)).astype(np.float32); s=max(2.,r*.9); w=G(inn,s)+G(inn,s*4)*.02+1e-5; f=(G(c*inn[...,None],s)+G(c*inn[...,None],s*4)*.02)/w[...,None]; return c*inn[...,None]+f*(1-inn[...,None])
def cyl(a):
    """how far right of the trunk's middle each pixel is, -1..1, row by row"""
    h,w=a.shape; b=a>.5; X=np.arange(w,dtype=np.float32); l=np.where(b.any(1),b.argmax(1),0).astype(np.float32); r=np.where(b.any(1),w-1-b[:,::-1].argmax(1),w).astype(np.float32); l=cv2.GaussianBlur(l[:,None],(0,0),25)[:,0]; r=cv2.GaussianBlur(r[:,None],(0,0),25)[:,0]
    return (X[None]-(l+r)[:,None]/2)/np.maximum(1,(r-l)[:,None]/2)
def save(n,c,a,L,trunk,rgb8=True):
    f=lambda c,a: Image.fromarray((np.dstack([np.clip(c,0,1),np.clip(a,0,1)])*255+.5).astype('uint8'))
    f(c,a).save(OUT+n+'.png',compress_level=3); t=np.clip(L,0,1)
    if trunk:
        u=cyl(a); rel=.35+.9*t
        for s,k in ((1,'_r'),(-1,'_l')): q=ss(.05,1.,u*s)**1.6*rel; f(np.repeat(q[...,None],3,2),a).save(OUT+n+k+'.png',compress_level=3)
    else: q=ss(.30,1.,t)**1.1; f(np.repeat(q[...,None],3,2),a).save(OUT+n+'_g.png',compress_level=3)
def cut(n,src,box,polys=None,k=1.,trunk=False,key=None,dark=None,sub=(),g=.55,keep=.3,feather=1.,lo=None,hi=None,fades=None,amp=1.6,keyarea=None,fn=None,relief=0.):
    """key=(lo,close,min): light leaves on dark. dark=(thr0,thr1): dark leaves on a light sky, only inside keyarea polygons"""
    x0,y0,x1,y1=box; a=scan(src)[y0:y1,x0:x1]
    if k!=1: a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LANCZOS4); a=np.clip(a,0,1)
    h,w=a.shape[:2]; P=lambda p,s=():polymask((h,w),p,box,k,s); m=np.ones((h,w),np.float32) if polys is None else G(rough(P(polys,sub),amp),.7)
    c,L=grade(a,g,lo,hi,keep)
    if key: kk=leafkey(G(L,1.2*k),*key[:1],1,*key[1:]); m=np.maximum(m*0 if polys is None else m,0) if False else m*kk
    if dark:
        d=1-ss(dark[0],dark[1],G(lum(a),.8)); q=P(keyarea) if keyarea else np.ones((h,w),np.float32); d=cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); m=np.maximum(m if polys is not None else 0,q*d)
    if fn: m=fn(m,a,L,box,k)
    if fades:
        X,Y=np.meshgrid((np.arange(w)+.5)/w,(np.arange(h)+.5)/h)
        for s,d in fades.items(): m=m*ss(0,d,{'l':X,'r':1-X,'t':Y,'b':1-Y}[s])
    c=clean(c,m) if (dark or polys) else c
    save(n,c,m,L,trunk); print(n,(w,h),'cover %.2f'%m.mean()); return n
JOBS={}
def J(f): JOBS[f.__name__]=f; return f
L_,R_,AN,SP,BT,BJ='david_forest_left','david_forest_right','antwerp_rest_flight_met','spinola_woods_baptist','bening_gathering_twigs','bles_john_baptist_cleveland'
# ---- trunks
@J
def t_spin(): cut('t_spin',SP,(628,430,1130,3240),[[(628,430),(745,430),(790,470),(880,430),(1000,430),(1060,470),(1130,430),(1130,470),(1060,560),(1035,650),(1000,800),(990,950),(975,1100),(960,1200),(945,1400),(940,1600),(950,1800),(962,2000),(985,2200),(997,2400),(1006,2600),(1012,2800),(1006,3000),(992,3240),(628,3240)]],trunk=True,g=.8,sub=[[(745,1450),(785,1440),(782,1800),(770,2090),(745,2100),(720,2060),(735,1850)],[(745,2330),(775,2330),(778,2700),(765,3080),(752,3090),(750,2700)],[(705,620),(760,560),(860,500),(960,520),(930,680),(890,800),(870,840),(800,760)]])
@J
def t_spin1(): cut('t_spin1',SP,(770,1250,1020,3240),[[(805,1250),(960,1250),(945,1400),(940,1600),(950,1800),(962,2000),(985,2200),(997,2400),(1006,2600),(1012,2800),(1006,3000),(992,3240),(772,3240),(785,3000),(792,2700),(795,2400),(788,2200),(775,2000),(780,1800),(785,1600),(798,1400)]],trunk=True,g=.8)
@J
def t_giant(): cut('t_giant',AN,(100,66,1560,2120),[[(320,300),(480,300),(510,420),(520,560),(560,700),(585,850),(600,1000),(612,1150),(600,1300),(592,1450),(610,1600),(640,1750),(655,1900),(660,2060),(672,2120),(470,2120),(440,2000),(400,1800),(370,1620),(300,1560),(285,1480),(280,1200),(300,1000),(330,800),(330,600)],[(100,700),(330,760),(330,1300),(290,1480),(100,1480)]],trunk=False,dark=(.115,.20),keyarea=[[(100,62),(1560,62),(1560,420),(1010,460),(700,440),(560,420),(590,620),(610,770),(400,800),(100,760)]],g=.55,k=1.15)
@J
def t_birch(): cut('t_birch',AN,(560,380,870,2120),[[(752,700),(800,700),(806,860),(803,1000),(800,1200),(802,1400),(800,1600),(795,1750),(790,1900),(792,2000),(830,2050),(800,2120),(720,2120),(705,2040),(710,1900),(715,1750),(735,1600),(742,1450),(735,1300),(738,1200),(742,1100),(745,900)]],trunk=False,dark=(.12,.20),keyarea=[[(570,395),(800,395),(860,640),(850,740),(800,860),(740,850),(570,760),(560,700),(630,560)]],g=.7,k=1.2)
DRM=[(1420,1300),(1530,1300),(1532,1800),(1530,2100),(1530,2700),(1535,3000),(1548,3400),(1545,3800),(1540,4100),(1545,4400),(1555,4800),(1575,5000),(1602,5200),(1660,5310),(1765,5390),(1790,5450),(1740,5560),(1700,5640),(1680,5700),(1660,5560),(1600,5560),(1540,5520),(1490,5420),(1455,5300),(1430,5200),(1410,5000),(1404,4800),(1398,4400),(1398,4000),(1395,3600),(1400,3200),(1410,2900),(1428,2600),(1424,2300),(1412,2000)]
@J
def t_main(): cut('t_main',R_,(1380,2700,1800,5720),[DRM],trunk=True,g=.6)
@J
def t_pale(): cut('t_pale',R_,(600,3480,1420,5560),[[(868,4350),(1012,4350),(1003,4800),(1020,5000),(1045,5200),(1085,5350),(1130,5400),(1040,5480),(960,5470),(930,5560),(700,5560),(700,5440),(780,5380),(836,5390),(850,5200),(856,5000),(868,4800)]],g=.55,fn=lambda m,a,L,b,k:np.maximum(m,polymask(m.shape,[[(600,3480),(1420,3480),(1420,4180),(1330,4280),(1200,4280),(1190,4420),(1020,4560),(930,4660),(870,4560),(880,4300),(680,4200),(610,4100),(690,3900),(680,3700),(620,3600)]],b,k)*leafkey(G(L,1.2),.50,1,11,240)))
@J
def t_dl(): cut('t_dl',L_,(28,2300,640,5330),[[(100,2300),(200,2300),(180,2420),(215,2600),(200,2750),(190,3000),(195,3400),(205,4000),(212,4400),(230,4750),(245,4860),(250,5330),(28,5330),(28,4900),(35,4000),(45,3000),(60,2700)]],trunk=True,g=.6)
@J
def t_dl2(): cut('t_dl2',L_,(210,2700,460,4900),[[(300,2700),(410,2700),(405,3000),(400,3600),(405,4000),(415,4400),(440,4700),(455,4900),(262,4900),(240,4650),(275,4450),(285,4200),(290,3800),(298,3400),(305,3000)]],trunk=True,g=.6)
@J
def t_ivy(): cut('t_ivy',L_,(400,2950,660,4960),[[(530,2950),(600,2950),(612,3300),(618,3800),(640,3950),(618,4200),(620,4500),(640,4800),(645,4960),(465,4960),(462,4700),(475,4300),(485,3950),(405,3940),(440,3880),(490,3860),(488,3650),(520,3600),(530,3300)]],trunk=True,g=.55)
@J
def t_left(): cut('t_left',R_,(20,3900,300,5260),[[(75,3900),(260,3900),(256,4200),(252,4700),(268,5000),(252,5150),(262,5245),(200,5240),(110,5240),(60,5230),(40,5000),(50,4800),(62,4400)]],trunk=True,g=.58)
@J
def t_two(): cut('t_two',R_,(380,4000,580,5010),[[(398,4000),(560,4000),(562,4400),(560,4800),(572,4990),(480,5005),(385,4985),(392,4700),(396,4300)]],trunk=True,g=.58)
@J
def t_thin(): cut('t_thin',R_,(670,4150,820,5190),[[(690,4150),(795,4150),(788,4500),(785,4800),(800,5170),(740,5185),(678,5170),(690,4900),(688,4500)]],trunk=True,g=.55)
@J
def t_beh(): cut('t_beh',R_,(1010,4350,1160,5220),[[(1045,4350),(1105,4350),(1110,4600),(1115,4900),(1135,5120),(1150,5205),(1030,5215),(1020,4900),(1015,4600)]],trunk=True,g=.55)
@J
def t_r(): cut('t_r',R_,(1700,4050,1910,5010),[[(1735,4050),(1865,4050),(1872,4500),(1880,4850),(1900,4995),(1800,5005),(1705,4985),(1715,4700),(1720,4300)]],trunk=True,g=.55)
@J
def t_twigL(): cut('t_twigL',BT,(330,288,2000,1960),[[(995,800),(1060,800),(1045,1000),(1050,1300),(1022,1600),(1015,1800),(1060,1930),(920,1930),(945,1800),(962,1600),(972,1400),(978,1100)]],trunk=False,dark=(.30,.47),keyarea=[[(560,288),(2000,288),(2000,900),(1500,1000),(1200,980),(930,1050),(700,930),(560,800),(340,760),(340,640),(560,560)]],g=.7,k=1.)
@J
def t_twigR(): cut('t_twigR',BT,(1980,288,4130,2540),[[(3010,288),(3165,288),(3165,700),(3178,1100),(3205,1400),(3235,1700),(3260,1900),(3290,2150),(3350,2480),(3300,2540),(3090,2540),(3105,2300),(3100,1950),(3085,1700),(3055,1300),(3000,900),(2990,640)]],trunk=False,dark=(.32,.50),keyarea=[[(1980,288),(4130,288),(4130,480),(3500,820),(3180,1000),(2700,980),(2500,820),(1980,800)]],g=.7,k=.8)
# ---- leaves
@J
def f_big(): cut('f_big',L_,(700,1150,2090,4350),[[(1300,1150),(2090,1150),(2090,4350),(1900,4350),(1700,4100),(1300,3900),(1050,3930),(980,3700),(960,3300),(720,3050),(720,2900),(1000,2700),(960,2400),(1250,1800)]],key=(.37,13,420,500),g=.6,k=.8)
@J
def f_hang(): cut('f_hang',R_,(300,2350,1430,4650),[[(300,2350),(1430,2350),(1430,4300),(1200,4400),(900,4650),(600,4250),(330,3650)]],key=(.45,11,320,300),g=.6,k=.9)
@J
def f_hang2(): cut('f_hang2',R_,(900,1550,2027,3560),[[(900,1550),(2027,1550),(2027,3560),(900,3560)]],key=(.43,13,420,400),g=.6,k=.9)
@J
def f_crown(): cut('f_crown',R_,(640,0,2027,1500),None,dark=(.13,.20),g=.55,k=.9,fades=None,fn=lambda m,a,L,b,k:np.clip(1-ss(-.03,.05,a[...,2]-a[...,0]*1.0-.10),0,1))
# ---- walls and ground
@J
def w_far(): cut('w_far',R_,(0,3900,2027,5230),None,g=.58,k=1.)
@J
def w_leaf(): cut('w_leaf',R_,(0,1300,1400,3500),None,g=.6,k=.7)
@J
def g_slope(): cut('g_slope',L_,(40,5040,2050,6200),[[(40,5230),(300,5200),(700,5130),(1080,5110),(1300,5130),(1500,5270),(1700,5230),(2050,5190),(2050,6200),(40,6200)]],g=.62,k=1.1,amp=3)
@J
def g_tuss1(): cut('g_tuss1',R_,(1120,5130,1560,5800),[[(1120,5130),(1440,5130),(1470,5330),(1560,5520),(1560,5650),(1400,5800),(1200,5790),(1120,5600)]],key=(.36,15,900,9000),g=.58,k=1.2)
@J
def g_tuss2(): cut('g_tuss2',R_,(1640,5360,2027,5860),[[(1780,5390),(2027,5380),(2027,5860),(1700,5820),(1650,5600)]],key=(.36,15,900,9000),g=.58,k=1.2)
@J
def g_tuss0(): cut('g_tuss0',R_,(630,5250,1240,5590),[[(640,5380),(760,5330),(900,5260),(930,5380),(1100,5350),(1240,5360),(1240,5560),(930,5580),(640,5560)]],key=(.34,13,900,9000),g=.58,k=1.2)
@J
def g_under(): cut('g_under',R_,(0,4940,2027,5400),[[(0,5000),(120,4960),(250,4970),(420,4975),(600,4960),(760,4975),(1000,4950),(1200,4965),(1420,4950),(1600,4955),(1750,4965),(1900,4950),(2027,4960),(2027,5400),(0,5400)]],g=.56,k=1.,amp=5)
@J
def p_dock(): cut('p_dock',AN,(880,2440,1370,3245),[[(900,3150),(980,3080),(960,3000),(950,2870),(1020,2850),(1040,2780),(960,2600),(920,2500),(960,2470),(1040,2560),(1100,2700),(1130,2920),(1180,2940),(1230,2920),(1230,2990),(1330,3020),(1290,3120),(1360,3200),(1290,3245),(960,3245)]],g=.6,k=1.2,amp=2,fn=lambda m,a,L,b,k:m*(1-ss(.10,.16,G(lum(a),2))))
@J
def p_blue(): cut('p_blue',AN,(1400,2900,1800,3240),[[(1410,3130),(1500,3110),(1480,3030),(1560,3040),(1530,2960),(1600,2910),(1690,2920),(1720,3000),(1660,3040),(1730,3050),(1710,3100),(1790,3080),(1720,3160),(1790,3200),(1720,3240),(1480,3240),(1500,3170)]],g=.6,k=1.2,amp=2)
@J
def p_stump(): cut('p_stump',AN,(3190,2460,3930,3240),[[(3200,3190),(3330,3060),(3420,3030),(3500,2960),(3400,2920),(3420,2850),(3500,2870),(3540,2800),(3490,2740),(3200,2690),(3300,2670),(3400,2680),(3480,2740),(3480,2650),(3560,2590),(3680,2530),(3720,2560),(3730,2700),(3760,2900),(3850,2850),(3900,2900),(3890,3050),(3900,3240),(3200,3240)]],g=.6,k=1.2,amp=2)
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); names=sys.argv[1:] or list(JOBS)
    for n in names: JOBS[n]()
    c=430; r=(len(names)+5)//6; S=Image.new('RGB',(6*c,r*c),(120,132,136))
    for i,n in enumerate(names): im=Image.open(OUT+n+'.png'); im.thumbnail((c-10,c-10),Image.LANCZOS); S.paste(im,((i%6)*c+5,(i//6)*c+5),im)
    S.save('C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/bake.jpg',quality=90)
