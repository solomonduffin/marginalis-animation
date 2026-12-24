"""Cuts the wood of s03 out of the scans, grades it to blue-green dusk and makes a light map for every piece.
python scenes/s03/bake.py [name ...]   -> assets/cut/s03/NAME.png, NAME_l.png (lit from left) NAME_r.png (lit from right) or NAME_g.png (leaves), sheet in scratch"""
import sys,os,math,numpy as np,cv2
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
PAL=np.array([[0,.016,.044,.060],[.22,.045,.128,.142],[.45,.130,.292,.268],[.70,.345,.525,.395],[1,.82,.86,.60]],np.float32)
def grade(a,g=.55,lo=None,hi=None,keep=.40,sat=.85):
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
def leafy(polys,s=70,lo=.10,hi=.62,mn=500,holes=6000,dim=0):
    '''scissor line that follows the leaves: solid in the middle, only bright leaf clusters survive near the edge'''
    def f(m,a,L,b,k):
        if dim: L=L-3*ss(dim,dim+.08,G(lum(a),2.5))
        q=G(polymask(m.shape,polys,b,k),s*k); thr=np.interp(q,[0,.12,.5,.86,1],[2,1.05,hi,lo,-1]).astype(np.float32); b2=(G(L,1.6)>thr).astype(np.uint8)
        b2=cv2.morphologyEx(b2,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); n,lab,st,_=cv2.connectedComponentsWithStats(b2,connectivity=8); kp=np.zeros(n,bool); kp[1:]=st[1:,4]>mn; b2=fillholes(kp[lab].astype(np.uint8),holes); return ss(.25,.75,G(b2.astype(np.float32),1.))
    return f
def ext(n,raw,k=1.,med=0,g=.6,keep=.45,sat=.9,lo=None,hi=None,rimlight=True):
    '''grade a cut made by tools/cut.py'''
    a=np.asarray(Image.open(OUT+'raw/'+raw+'.png').convert('RGBA'),np.float32)/255; 
    if med: a[...,:3]=np.stack([cv2.medianBlur((a[...,i]*255).astype(np.uint8),med) for i in range(3)],-1).astype(np.float32)/255
    if k!=1: a=np.clip(cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4 if k>1 else cv2.INTER_AREA),0,1)
    m=a[...,3]; c=a[...,:3]; L=lum(c)**g; lo=np.percentile(L[m>.5],2) if lo is None else lo; hi=np.percentile(L[m>.5],98.5) if hi is None else hi; c,L=grade(c,g,lo,hi,keep,sat); save(n,clean(c,m),m,L,False); print(n,m.shape[::-1])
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
def cut(n,src,box,polys=None,k=1.,trunk=False,key=None,dark=None,sub=(),g=.55,keep=.4,feather=1.,lo=None,hi=None,fades=None,trim=None,smooth=0,median=0,amp=1.6,keyarea=None,fn=None,relief=0.,pre=None):
    """key=(lo,close,min): light leaves on dark. dark=(thr0,thr1): dark leaves on a light sky, only inside keyarea polygons"""
    x0,y0,x1,y1=box; a=scan(src)[y0:y1,x0:x1]
    if k!=1: a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LANCZOS4); a=np.clip(a,0,1)
    if median: a=np.stack([cv2.medianBlur((a[...,i]*255).astype(np.uint8),median) for i in range(3)],-1).astype(np.float32)/255
    if smooth: a=cv2.bilateralFilter(a.astype(np.float32),0,smooth,2.2)
    if pre: a=pre(a)
    h,w=a.shape[:2]; P=lambda p,s=():polymask((h,w),p,box,k,s); m=np.ones((h,w),np.float32) if polys is None else G(rough(P(polys,sub),amp),.7)
    c,L=grade(a,g,lo,hi,keep)
    if key: kk=leafkey(G(L,1.2*k),*key[:1],1,*key[1:]); m=np.maximum(m*0 if polys is None else m,0) if False else m*kk
    if dark:
        d=1-ss(dark[0],dark[1],G(lum(a),.8)); q=P(keyarea) if keyarea else np.ones((h,w),np.float32); d=cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); m=np.maximum(m if polys is not None else 0,q*d)
    if fn: m=fn(m,a,L,box,k)
    if trim:
        b=(G(lum(a),2.2)<trim).astype(np.uint8)*(m>.5); b=cv2.morphologyEx(b,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))); nn,lab,st,_=cv2.connectedComponentsWithStats(b); b=(lab==1+st[1:,4].argmax()).astype(np.uint8); b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41))); b=fillholes(b,10**7); m=m*ss(.3,.7,G(b.astype(np.float32),1.6))
    if fades:
        X,Y=np.meshgrid((np.arange(w)+.5)/w,(np.arange(h)+.5)/h)
        for s,d in fades.items(): m=m*ss(0,d,{'l':X,'r':1-X,'t':Y,'b':1-Y}[s])
    if m.min()<.5:
        q=lum(a)**g; q=q[m>.6]; c,L2=grade(a,g,np.percentile(q,1.2) if lo is None else lo,np.percentile(q,98.8) if hi is None else hi,keep); L=L2 if not key else L
    c=clean(c,m) if (dark or polys or fn) else c
    save(n,c,m,L,trunk); print(n,(w,h),'cover %.2f'%m.mean()); return n
JOBS={}
def J(f): JOBS[f.__name__]=f; return f
L_,R_,AN,SP,BT,BJ='david_forest_left','david_forest_right','antwerp_rest_flight_met','spinola_woods_baptist','bening_gathering_twigs','bles_john_baptist_cleveland'
# ---- trunks
@J
def t_spin(): cut('t_spin',SP,(628,430,1130,3240),[[(628,430),(745,430),(790,470),(880,430),(1000,430),(1060,470),(1130,430),(1130,470),(1060,560),(1035,650),(1000,800),(990,950),(975,1100),(960,1200),(945,1400),(940,1600),(950,1800),(962,2000),(985,2200),(997,2400),(1006,2600),(1012,2800),(1006,3000),(992,3240),(628,3240)]],trunk=True,g=.8,sub=[[(745,1450),(785,1440),(782,1800),(770,2090),(745,2100),(720,2060),(735,1850)],[(745,2330),(775,2330),(778,2700),(765,3080),(752,3090),(750,2700)],[(705,620),(760,560),(860,500),(960,520),(930,680),(890,800),(870,840),(800,760)]])
@J
def t_spin1(): cut('t_spin1',SP,(770,1250,1020,3240),[[(805,1250),(960,1250),(945,1400),(940,1600),(950,1800),(962,2000),(985,2200),(997,2400),(1006,2600),(1012,2800),(1006,3000),(992,3240),(772,3240),(785,3000),(792,2700),(795,2400),(788,2200),(775,2000),(780,1800),(785,1600),(798,1400)]],trunk=True,g=.8)
GT=[(320,300),(480,300),(506,420),(514,560),(548,700),(570,850),(592,1000),(612,1150),(600,1300),(592,1450),(610,1600),(640,1750),(655,1900),(660,2060),(672,2120),(470,2120),(440,2000),(400,1800),(370,1620),(300,1560),(285,1480),(280,1200),(300,1000),(330,800),(330,600)]
@J
def t_giant():
    lf=leafy([[(170,-40),(1700,-40),(1700,420),(1010,480),(700,480),(560,440),(420,500),(330,760),(330,1240),(300,1400),(190,1420),(150,1200),(150,820),(230,560),(150,440)]],s=30,lo=.02,hi=.30,mn=2000,holes=10**6)
    def f(m,a,L,b,k):
        T=np.maximum(polymask(m.shape,[GT],b,k),lf(m,a,L,b,k)); sky=ss(.115,.20,G(lum(a),.8))*(1-polymask(m.shape,[GT],b,k)); return np.clip(T*(1-sky),0,1)
    cut('t_giant',AN,(100,66,1560,2120),None,g=.62,k=1.15,fn=f,median=7,hi=.60)
@J
def t_trunk(): cut('t_trunk',AN,(270,560,690,2120),[GT],trunk=True,g=.62,k=1.2,median=7,hi=.60)
@J
def t_birch(): cut('t_birch',AN,(560,380,870,2120),[[(752,700),(800,700),(806,860),(803,1000),(800,1200),(802,1400),(800,1600),(795,1750),(790,1900),(792,2000),(830,2050),(800,2120),(720,2120),(705,2040),(710,1900),(715,1750),(735,1600),(742,1450),(735,1300),(738,1200),(742,1100),(745,900)]],trunk=False,dark=(.12,.20),keyarea=[[(570,395),(800,395),(860,640),(850,740),(800,860),(740,850),(570,760),(560,700),(630,560)]],g=.7,k=1.2)
DRM=[(1420,1300),(1530,1300),(1532,1800),(1530,2100),(1530,2700),(1535,3000),(1548,3400),(1545,3800),(1540,4100),(1545,4400),(1555,4800),(1575,5000),(1602,5200),(1660,5310),(1765,5390),(1790,5450),(1740,5560),(1700,5640),(1680,5700),(1660,5560),(1600,5560),(1540,5520),(1490,5420),(1455,5300),(1430,5200),(1410,5000),(1404,4800),(1398,4400),(1398,4000),(1395,3600),(1400,3200),(1410,2900),(1428,2600),(1424,2300),(1412,2000)]
@J
def t_main(): cut('t_main',R_,(1380,2700,1800,5720),[DRM],trunk=True,g=.6)
@J
def t_pale(): cut('t_pale',R_,(600,3480,1420,5560),[[(868,4350),(1012,4350),(1003,4800),(1020,5000),(1045,5200),(1085,5350),(1130,5400),(1040,5480),(960,5470),(930,5560),(700,5560),(700,5440),(780,5380),(836,5390),(850,5200),(856,5000),(868,4800)]],g=.55,fn=lambda m,a,L,b,k:np.maximum(m,polymask(m.shape,[[(600,3480),(1420,3480),(1420,4180),(1330,4280),(1200,4280),(1190,4420),(1020,4560),(930,4660),(870,4560),(880,4300),(680,4200),(610,4100),(690,3900),(680,3700),(620,3600)]],b,k)*leafkey(G(L,1.2),.50,1,11,240)))
@J
def t_dl(): cut('t_dl',L_,(28,2300,262,5330),[[(100,2300),(200,2300),(180,2420),(215,2600),(200,2750),(190,3000),(193,3400),(200,4000),(204,4400),(214,4750),(224,4860),(240,5330),(28,5330),(28,4900),(35,4000),(45,3000),(60,2700)]],trunk=True,g=.6,trim=.30)
@J
def t_dl2(): cut('t_dl2',L_,(210,2700,460,4900),[[(300,2700),(410,2700),(405,3000),(400,3600),(405,4000),(415,4400),(440,4700),(455,4900),(262,4900),(240,4650),(275,4450),(285,4200),(290,3800),(298,3400),(305,3000)]],trunk=True,g=.6,trim=.23)
@J
def t_ivy(): cut('t_ivy',L_,(400,2950,660,4960),[[(530,2950),(600,2950),(612,3300),(618,3800),(640,3950),(618,4200),(620,4500),(640,4800),(645,4960),(465,4960),(462,4700),(475,4300),(485,3950),(405,3940),(440,3880),(490,3860),(488,3650),(520,3600),(530,3300)]],trunk=True,g=.55,trim=.15)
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
def f_crown():
    q=leafy([[(560,-60),(1960,-60),(1960,1180),(1700,1330),(1450,1240),(1150,1380),(900,1200),(560,1180)]],s=80)
    cut('f_crown',R_,(560,26,2027,1500),None,g=.55,k=.9,fn=lambda m,a,L,b,k:np.minimum(q(m,a,L,b,k),1-ss(-.03,.05,a[...,2]-a[...,0]-.10)))
@J
def f_wallA(): cut('f_wallA',R_,(0,1100,1400,3500),None,g=.6,k=.8,fn=leafy([[(140,1290),(700,1240),(1250,1290),(1270,2100),(1200,3000),(820,3320),(500,3000),(160,2700)]],s=75))
@J
def f_wallB(): cut('f_wallB',R_,(1100,1000,2027,3560),None,g=.6,k=.8,fn=leafy([[(1230,1150),(1920,1150),(1960,2200),(1900,3200),(1700,3400),(1450,3330),(1230,3000)]],s=65))
@J
def f_wallC(): cut('f_wallC',L_,(600,1000,2090,4400),None,g=.6,k=.75,fn=leafy([[(950,1160),(1980,1160),(1990,3800),(1800,4000),(1450,3800),(1100,3700),(930,3300),(790,2900),(1020,2500)]],s=70))
def dome(cx,cy,rx,ry,n=26,seed=0,flat=.55):
    r=np.random.default_rng(seed); return [(cx+rx*math.cos(a)*(1+.10*r.normal()),cy+(ry if math.sin(a)<0 else ry*flat)*math.sin(a)*(1+.08*r.normal())) for a in np.linspace(0,2*math.pi,n,endpoint=False)]
@J
def f_low(): cut('f_low',R_,(1560,4840,2027,5420),None,g=.56,k=1.3,fn=leafy([dome(1800,5150,185,170,seed=2)],s=30,lo=.12,hi=.55,mn=300))
@J
def f_low2(): cut('f_low2',R_,(170,4800,720,5260),None,g=.56,k=1.2,fn=leafy([dome(430,5080,215,130,seed=4)],s=26,lo=.12,hi=.55,mn=300))
@J
def b_a(): cut('b_a',BJ,(1180,2520,2220,3900),None,g=.6,k=.9,fn=leafy([dome(1700,3180,400,470,seed=6,flat=1.05)],s=46,lo=.10,hi=.50,mn=1500,dim=.22),lo=.05)
@J
def b_b(): cut('b_b',BJ,(1900,2800,2680,3900),None,g=.6,k=.9,fn=leafy([dome(2260,3330,290,420,seed=7,flat=1.05)],s=40,lo=.10,hi=.50,mn=1500,dim=.22),lo=.05)
@J
def b_c(): cut('b_c',BJ,(500,2900,1350,4300),None,g=.55,k=.9,fn=leafy([dome(920,3560,330,540,seed=8,flat=1.1)],s=46,lo=.10,hi=.50,mn=1500,dim=.20),lo=.03)
# ---- walls and ground
@J
def w_far(): cut('w_far',R_,(0,3900,2027,5230),None,g=.58,k=1.)
@J
def g_slope():
    Q=[(40,5330),(200,5190),(420,5130),(700,5120),(1080,5105),(1200,5135),(1310,5185),(1440,5262),(1560,5262),(1661,5250),(1927,5222),(2050,5226),(2050,6200),(40,6200)]
    cut('g_slope','../../../assets/plates/s03/slope',(40,5040,2050,6200),[Q],g=.72,k=1.1,amp=1.,smooth=.032,lo=.03,hi=.52,keep=.42,fn=grassedge,pre=lambda a:np.clip(unstripe(a)*blades(a.shape[0],a.shape[1],3)[...,None],0,1).astype(np.float32))
    a=np.asarray(Image.open(OUT+'g_slope.png')).astype(np.float32)/255; L=lum(a[...,:3]); q=ss(.20,.42,G(L,9))*(.55+1.2*G(L,1.2)); q=np.maximum(q,ss(.18,.5,G(L,3))*.35); Image.fromarray((np.dstack([np.clip(q,0,1)]*3+[a[...,3]])*255).astype('uint8')).save(OUT+'g_slope_g.png')
def unstripe(a,k=.85):
    """takes out the vertical stains that look like drips when the panel is lit"""
    a=a.astype(np.float32); s=cv2.GaussianBlur(a,(0,0),sigmaX=5,sigmaY=130)-cv2.GaussianBlur(a,(0,0),sigmaX=80,sigmaY=130); return np.clip(a-s*k,0,1)
def blades(h,W,seed):
    """short upright grass strokes"""
    r=np.random.default_rng(seed); n=r.normal(size=(h,W)).astype(np.float32); n=cv2.GaussianBlur(n,(0,0),sigmaX=.9,sigmaY=5.5); n/=n.std(); q=cv2.GaussianBlur(r.normal(size=(h,W)).astype(np.float32),(0,0),42); q/=q.std(); return 1+.13*n*ss(-.6,1.,q)
def grassedge(m,a,L,box,k):
    """the scissor line along the hill becomes grass blades"""
    h,w=m.shape; r=np.random.default_rng(7); N=lambda s:np.interp(np.arange(w),np.arange(0,w+s,s),r.normal(size=len(np.arange(0,w+s,s)))); d=(np.abs(N(3.2))*8*(.35+.65*ss(-.6,1.,N(60)))+N(40)*5+N(140)*7).astype(np.float32); X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); return cv2.remap(m,X,Y+d[None],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def flat(n,seed,und):
    """a long, low swell of David's meadow with grass along the crest: the wood floor"""
    a=scan('../../../assets/plates/s03/slope')[5430:6120,640:2030].copy(); bm=np.zeros(a.shape[:2],np.uint8); cv2.ellipse(bm,(1131-640,5690-5430),(48,62),0,0,360,255,-1); a=cv2.inpaint((a*255).astype(np.uint8),bm,9,cv2.INPAINT_TELEA).astype(np.float32)/255; a=cv2.resize(a,None,fx=.8,fy=.8,interpolation=cv2.INTER_AREA); h,w=a.shape[:2]; ov=140; r=np.random.default_rng(seed); W=w*3-2*ov
    o=np.zeros((h,W,3),np.float32); wt=np.zeros((h,W,1),np.float32); win=np.minimum(ss(0,ov,np.arange(w,dtype=np.float32)),ss(0,ov,np.arange(w,dtype=np.float32)[::-1]))[None,:,None]+1e-4
    for i in range(3): b=a if (i+seed)%2 else a[:,::-1]; x=i*(w-ov); o[:,x:x+w]+=b*win; wt[:,x:x+w]+=win
    a=unstripe(cv2.bilateralFilter((o/wt).astype(np.float32),0,.03,2.))*blades(h,W,seed)[...,None]; lf=G(a,60); a=np.clip(a-lf*.55+lf.mean((0,1))*.55,0,1)      # evens out the big tiles
    X=np.arange(W)/W; top=70+und*(.5*np.sin(X*6.28*1.0+seed)+.3*np.sin(X*6.28*2.3+seed*2.1)+.2*np.sin(X*6.28*4.1+seed*.7))+150*(1-ss(0,.16,X))+150*(1-ss(0,.16,1-X)); N=lambda s:np.interp(np.arange(W),np.arange(0,W+s,s),r.normal(size=len(np.arange(0,W+s,s))))
    bl=np.abs(N(3))*7*(.35+.65*ss(-.4,1.,N(70)))+N(9)*2; Y=np.arange(h,dtype=np.float32)[:,None]; m=ss(-1.2,1.2,Y-(top-bl)[None]).astype(np.float32); m*=ss(0,.04,X)[None]**.5*0+1
    d=Y-top[None]; L0=lum(a)**.72; blade=1+.28*np.repeat(G(r.normal(size=(h,W)).astype(np.float32),1.)[::1],1,1)*3*np.exp(-np.maximum(d,0)/60); a=np.clip(a*(blade*(.62+.75*np.exp(-np.maximum(d,0)/70)))[...,None],0,1).astype(np.float32)
    c,L=grade(a,.72,.03,.56,.42); save(n,clean(c,m),m,L,False); q=(ss(.15,.6,L)*(.25+1.1*np.exp(-np.maximum(d,0)/55)))*m; Image.fromarray((np.dstack([np.clip(q,0,1)]*3+[m])*255).astype('uint8')).save(OUT+n+'_g.png'); print(n,(W,h))
@J
def g_flat(): flat('g_flat',1,55)
@J
def g_flat2(): flat('g_flat2',4,70)
@J
def g_tuss1(): cut('g_tuss1',R_,(1100,5090,1600,5840),None,g=.58,k=1.2,fn=leafy([[(1180,5210),(1290,5170),(1420,5180),(1440,5330),(1480,5480),(1540,5600),(1420,5760),(1220,5760),(1150,5560)]],s=26,lo=.12,hi=.55,mn=900))
@J
def g_tuss2(): cut('g_tuss2',R_,(1600,5320,2027,5900),None,g=.58,k=1.2,fn=leafy([[(1700,5500),(1790,5430),(1880,5420),(1980,5500),(1990,5700),(1900,5800),(1740,5800),(1680,5640)]],s=26,lo=.12,hi=.55,mn=900))
@J
def g_tuss0(): cut('g_tuss0',R_,(600,5230,1260,5620),None,g=.58,k=1.2,fn=leafy([[(670,5400),(760,5370),(860,5370),(930,5420),(1040,5370),(1160,5370),(1210,5450),(1200,5540),(930,5560),(680,5540)]],s=20,lo=.12,hi=.55,mn=900))
@J
def p_dock(): ext('p_dock','dock',1.3)
@J
def p_blue(): ext('p_blue','blue',1.3)
@J
def f_top():
    """the giant's crown goes on above the edge of the scan: the same leaves turned over"""
    for k in('','_g'): a=np.asarray(Image.open(OUT+'t_giant'+k+'.png')); h=int(a.shape[0]*.2); Image.fromarray(a[:h][::-1].copy()).save(OUT+'f_top'+k+'.png',compress_level=3)
@J
def in_trunk():
    """the trunk that closes s02, given a right edge so that it can slide on out of the frame here"""
    a=np.asarray(Image.open('assets/plates/s02/closing.png').convert('RGBA')).astype(np.float32)/255; a=a[:,:-20]; al=a[...,3]; r=np.roll(al[:,::-1],217,0); X=np.linspace(0,1,a.shape[1],dtype=np.float32)[None]; al2=np.minimum(al,r); d=G(al2,28); a[...,:3]*=(1-.75*ss(.86,1.,X)*1.)[...,None]*(.35+.65*ss(.5,.98,d))[...,None]**np.where(X>.5,1.,0.)[...,None]
    Image.fromarray((np.dstack([a[...,:3],al2])*255+.5).astype('uint8')).save(OUT+'in_trunk.png',compress_level=3); print('in_trunk')
@J
def p_stump(): ext('p_stump','stump',1.1,med=5)
@J
def p_mush(): ext('p_mush','mush',1.2,keep=.7)
@J
def p_stag():
    ext('p_stag','stag',1.,keep=.5,g=.8)
    for k,col in(('',(74,92,72)),('_g',(60,60,60))):      # the same head with its lid down
        a=np.asarray(Image.open(OUT+'p_stag'+k+'.png')).copy(); im=a[...,:3].copy(); m=np.zeros(im.shape[:2],np.uint8); cv2.ellipse(m,(445,430),(23,25),0,0,360,255,-1,cv2.LINE_AA); m=G(m.astype(np.float32)/255,1.3)[...,None]; tex=im[455:510,395:450].astype(np.float32); f=np.tile(tex,(20,20,1))[:im.shape[0],:im.shape[1]]*.6+np.array(col,np.float32)*.4
        im=(im*(1-m)+f*m).astype(np.uint8)
        if not k: im=im.copy(); cv2.ellipse(im,(446,428),(18,14),0,8,172,(12,20,20),4,cv2.LINE_AA); cv2.ellipse(im,(446,426),(20,24),0,195,345,(22,34,32),2,cv2.LINE_AA)
        a[...,:3]=im; Image.fromarray(a).save(OUT+'p_stag_shut'+k+'.png')
@J
def p_owl():
    """body, head (turns about the neck) and head with shut lids"""
    a=np.asarray(Image.open(OUT+'raw/owl.png').convert('RGBA')).astype(np.uint8).copy(); O=(389,157); h,w=a.shape[:2]; S=8
    hd=np.zeros((h,w),np.uint8); cv2.fillPoly(hd,[((np.array([(560,120),(900,120),(900,420),(842,452),(815,440),(790,462),(765,446),(738,466),(710,448),(684,466),(660,446),(632,462),(610,440),(560,430)],float)-O)*S).astype(np.int32)],255,cv2.LINE_AA,3)
    b=a.copy(); inn=np.zeros((h,w),np.uint8); cv2.fillPoly(inn,[((np.array([(612,100),(845,100),(845,400),(800,420),(740,428),(660,424),(620,400)],float)-O)*S).astype(np.int32)],255,cv2.LINE_AA,3); b[...,3]=(b[...,3].astype(int)*(255-inn)//255); b[:(300-O[1]),:,3]=0; b[(300-O[1]):(400-O[1]),:,3]=0
    Image.fromarray(b).save(OUT+'raw/owl_body.png'); c=a.copy(); c[...,3]=c[...,3].astype(int)*hd//255; c=c[:340]; Image.fromarray(c).save(OUT+'raw/owl_head.png')
    d=c.copy(); im=d[...,:3].copy()
    for ex,ey,rx,ry in ((728,280,40,31),(838,284,27,31)):
        m=np.zeros(im.shape[:2],np.uint8); cv2.ellipse(m,(ex-O[0],ey-O[1]),(rx,ry),0,0,360,255,-1,cv2.LINE_AA); m=G(m.astype(np.float32)/255,1.2)[...,None]; lid=np.array([150,143,104],np.float32)*(1+.06*np.random.default_rng(3).normal(size=im.shape[:2]))[...,None]; im=(im*(1-m)+lid*m).astype(np.uint8)
        cv2.ellipse(im,(ex-O[0],ey-O[1]-6),(rx-4,ry-6),0,12,168,(34,30,24),5,cv2.LINE_AA)
    d[...,:3]=im; Image.fromarray(d).save(OUT+'raw/owl_shut.png')
    for n in('owl_body','owl_head','owl_shut'): ext('p_'+n,n,.62,keep=.55,g=.85,lo=.02,hi=.80)
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); names=sys.argv[1:] or list(JOBS)
    for n in names: JOBS[n]()
    c=430; r=(len(names)+5)//6; S=Image.new('RGB',(6*c,r*c),(120,132,136))
    for i,n in enumerate(names): im=Image.open(OUT+(n if os.path.exists(OUT+n+'.png') else n+'_body')+'.png'); im.thumbnail((c-10,c-10),Image.LANCZOS); S.paste(im,((i%6)*c+5,(i//6)*c+5),im)
    S.save('C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/bake.jpg',quality=90)
