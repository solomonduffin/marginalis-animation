"""Cuts the painted leaves, flowers, gold dots and stems of two real borders into one atlas for kit/page.py.
 acanthus family: Leaf from a Book of Hours, Saint James (Cleveland, CC0). ivy family: Hours of Charles the Noble f. 3r and 80r (Cleveland, CC0).
 python tools/page/leaves.py   -> assets/cut/page/atlas.png, atlas.json, stem_*.png and a check sheet out/frames/_page/atlas.jpg"""
import json,math,os,sys
import numpy as np, cv2
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
B='research/raw/book/'; O='assets/cut/page/'
src={k:np.asarray(Image.open(B+f).convert('RGB')) for k,f in dict(J='page_landscape_james_acanthus.jpg',N='page_noble_3r_calendar.jpg',M='throng_noble_80r.jpg').items()}
VW=dict(z3=('J',1.5538,0,200),z2=('J',1/.6,0,4100),z6=('J',1/.65,0,2400),z4=('J',1/.7,1700,4900),z5=('J',1/.7,2800,100),n2=('N',1/.6,500,150),n1=('M',1/.6,900,150))
def bg(img):
    """local vellum colour: a big median of the light pixels"""
    s=cv2.resize(img,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA).astype(np.float32); l=s.max(-1); sat=l-s.min(-1); ok=((l>165)&(sat<62)).astype(np.float32)[...,None]
    n=cv2.GaussianBlur(s*ok,(0,0),16); d=cv2.GaussianBlur(ok[...,0],(0,0),16)[...,None]; b=n/np.maximum(d,1e-3); return cv2.resize(b,(img.shape[1],img.shape[0]),interpolation=cv2.INTER_LINEAR)
BG={k:bg(v) for k,v in src.items()}
def alpha(S,x0,y0,x1,y1,lo=26,hi=70):
    a=src[S][y0:y1,x0:x1].astype(np.float32); b=BG[S][y0:y1,x0:x1]; d=np.sqrt(((a-b)**2*np.array([1.,1.15,.9])).sum(-1)); al=np.clip((d-lo)/(hi-lo),0,1)
    fg=np.clip((a-b*(1-al[...,None]))/np.maximum(al[...,None],.25),0,255); return fg,al
def finish(fg,al,m,keep=1,near=None,raw=None):
    al=al*m; n,lab,st,ce=cv2.connectedComponentsWithStats((al>.35).astype(np.uint8),connectivity=8)
    if n<2: return None
    if near is not None:
        d=cv2.distanceTransform((lab==0).astype(np.uint8),cv2.DIST_L2,3); order=sorted(range(1,n),key=lambda i:-st[i,4]/(1+np.hypot(*(ce[i]-near))/40.))
    else: order=sorted(range(1,n),key=lambda i:-st[i,4])
    k=np.isin(lab,order[:keep]).astype(np.uint8); k=cv2.dilate(k,np.ones((5,5),np.uint8)); al=al*k
    # solid inside
    h=(al>.5).astype(np.uint8); inv=1-h; n2,l2,s2,_=cv2.connectedComponentsWithStats(inv,connectivity=4)
    for i in range(1,n2):
        if s2[i,4]<240 and s2[i,0]>0 and s2[i,1]>0:
            q=cv2.dilate((l2==i).astype(np.uint8),np.ones((3,3),np.uint8))>0; al[q]=1
            if raw is not None: fg[q]=raw[q]
    if raw is not None: q=(al>.93)[...,None]; fg=np.where(q&(np.abs(fg-raw).max(-1,keepdims=True)>25)&(fg.min(-1,keepdims=True)<6),raw,fg)
    e=cv2.dilate((al>.9).astype(np.uint8),np.ones((3,3),np.uint8)); return np.dstack([fg,al*255]).clip(0,255).astype(np.uint8)
def noink(al,rw,dd,ss):
    """rub out the little ink rings and squiggles that stand on bare skin inside a piece (they look like eyes)"""
    k=((rw.max(-1)<118)&(rw.max(-1)-rw.min(-1)<48)).astype(np.uint8); k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(k,connectivity=8); skin=((dd<60)&(ss<16)).astype(np.uint8); out=np.zeros_like(k)
    for i in range(1,n):
        if not 25<st[i,4]<1700: continue
        c=(l==i).astype(np.uint8); r=(cv2.dilate(c,np.ones((17,17),np.uint8))-cv2.dilate(c,np.ones((7,7),np.uint8)))>0
        if skin[r].mean()>.3: out|=cv2.dilate(c,np.ones((9,9),np.uint8))
    return al*(1-cv2.GaussianBlur(out.astype(np.float32),(0,0),1.2))
# stray ink and scraps to rub out, in fractions of the finished piece (the box stays, so laid-out borders stay valid)
RUB=dict(bluehook=[[(.46,.07),(.53,.07),(.525,.17),(.46,.17)],[(.975,.26),(1,.26),(1,.43),(.93,.43),(.94,.36)],[(.88,.375),(.92,.375),(.92,.41),(.88,.41)],[(.785,.68),(.83,.68),(.83,.76),(.785,.76)]],
 berryL=[[(.695,.48),(.82,.48),(.82,.57),(.72,.57)],[(.835,.64),(.93,.64),(.93,.73),(.875,.73)],[(.905,.74),(1,.74),(1,.81),(.93,.81)],[(.76,.86),(.84,.86),(.88,.95),(.76,.95)]],
 redblue=[[(.24,.45),(.32,.45),(.32,.51),(.24,.51)],[(.59,.44),(.68,.44),(.68,.488),(.59,.488)]], goldball=[[(.71,.91),(.79,.86),(.96,.86),(.96,1),(.71,1)],[(.60,0),(.86,0),(.86,.05),(.74,.1),(.60,.1)]],
 crown=[[(.07,0),(.22,0),(.22,.055),(.13,.062),(.07,.066)]], bluearc=[[(0,.56),(.04,.6),(.075,.72),(.1,.85),(0,.87)],[(0,.41),(.045,.41),(.03,.5),(0,.52)]])
items=[]
def put(name,kind,rgba,base,tip):
    a=rgba[...,3]; ys,xs=np.where(a>12); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; c=rgba[y0:y1,x0:x1]
    if name in RUB:
        q=np.zeros(c.shape[:2],np.float32)
        for p in RUB[name]: cv2.fillPoly(q,[np.int32(np.array(p,float)*[c.shape[1],c.shape[0]])],1.)
        c=c.copy(); c[...,3]=(c[...,3]*(1-cv2.GaussianBlur(q,(0,0),1.3))).astype(np.uint8)
    # bleed colour outwards so scaling never picks up vellum
    items.append(dict(name=name,kind=kind,img=c,base=(base[0]-x0,base[1]-y0),ang=math.atan2(tip[1]-base[1],tip[0]-base[0])))
def poly(name,kind,view,pts,base,tip,sub=(),keep=1,sl=None):
    if sl is None: sl=4 if 'pink' in name or name=='trumpet' else 11
    S,f,ox,oy=VW[view]; P=np.array(pts,float)*f+[ox,oy]; x0,y0=np.floor(P.min(0)).astype(int)-14; x1,y1=np.ceil(P.max(0)).astype(int)+14; x0=max(x0,0); y0=max(y0,0)
    fg,al=alpha(S,x0,y0,x1,y1,30,72); rw=src[S][y0:y1,x0:x1].astype(np.float32); bb=BG[S][y0:y1,x0:x1]; ss=cv2.GaussianBlur(rw.max(-1)-rw.min(-1),(0,0),1.)-(bb.max(-1)-bb.min(-1)); al=np.maximum(al,np.clip((ss-sl)/(sl+2),0,1)); fg=np.clip((rw-bb*(1-al[...,None]))/np.maximum(al[...,None],.3),0,255); m=np.zeros(al.shape,np.float32); cv2.fillPoly(m,[np.int32(P-[x0,y0])],1.)
    for s in sub: cv2.fillPoly(m,[np.int32(np.array(s,float)*f+[ox,oy]-[x0,y0])],0.)
    el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)); m=cv2.dilate(m,el(5)); m=np.clip((cv2.GaussianBlur(m,(0,0),7)-.5)*5+.5,0,1)
    hard=((al*m)>.45).astype(np.uint8); hard=cv2.morphologyEx(hard,cv2.MORPH_CLOSE,el(11 if 'pink' in name else 4)); op=cv2.morphologyEx(hard,cv2.MORPH_OPEN,el(6)); keepm=cv2.GaussianBlur(cv2.dilate(op,el(2)).astype(np.float32),(0,0),1.); inn=cv2.erode(op,el(2)).astype(np.float32); inn=cv2.GaussianBlur(inn,(0,0),.8)
    raw=src[S][y0:y1,x0:x1].astype(np.float32); al=np.maximum(al*m*keepm,inn); rb=cv2.GaussianBlur(rw,(0,0),2.2); dd=np.sqrt(((rb-bb)**2).sum(-1)); sr=(rb.max(-1)-rb.min(-1)); sb=bb.max(-1)-bb.min(-1); vel=((dd<(36 if "pink" in name else 48))&(sr-sb<(9 if "pink" in name else 15))&(rb.max(-1)>150)).astype(np.uint8)
    n,l,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(vel,cv2.MORPH_OPEN,el(3)),connectivity=8); big=np.isin(l,[i for i in range(1,n) if st[i,4]>420]).astype(np.uint8); vel=cv2.dilate(big,el(3))&cv2.dilate(vel,el(1)); al=al*(1-cv2.GaussianBlur(vel.astype(np.float32),(0,0),1.1)); al=noink(al,rw,dd,ss); fg=fg*(1-inn[...,None])+raw*inn[...,None]; r=finish(fg,al,np.ones_like(al),keep,raw=raw)
    if r is None: print('empty',name); return
    g=lambda p:np.array(p,float)*f+[ox,oy]-[x0,y0]; put(name,kind,r,g(base),g(tip))
# ---------------- acanthus family -----------------
poly('crown','big','z3',[(75,200),(250,160),(390,165),(400,270),(458,308),(456,332),(395,335),(370,440),(410,590),(406,612),(388,608),(330,520),(260,500),(205,560),(195,505),(95,490),(75,400)],(408,610),(200,290))
poly('pinktop','leaf','z3',[(400,262),(480,268),(590,340),(610,440),(600,575),(570,580),(540,520),(470,520),(400,420),(440,380),(470,345),(475,310)],(585,570),(430,300))
poly('bluehook','leaf','z3',[(515,495),(540,500),(590,560),(620,575),(620,480),(670,470),(665,420),(730,385),(815,400),(820,480),(760,490),(785,520),(720,600),(620,615),(540,570)],(575,585),(780,440))
poly('orangeflower','flower','z3',[(560,740),(570,660),(738,660),(746,740),(738,850),(570,865),(590,810),(560,800)],(570,768),(750,768))
poly('goldpink','leaf','z3',[(125,520),(190,500),(215,570),(300,590),(290,640),(350,660),(345,730),(390,790),(380,900),(270,985),(235,960),(190,1020),(120,1010),(120,880),(220,855),(240,780),(150,780),(130,640)],(260,975),(180,560))
if 0: poly('hookorange','leaf','z3',[(220,985),(290,970),(360,1030),(360,1110),(330,1160),(300,1212),(255,1295),(215,1290),(210,1170),(240,1060),(225,1010)],(232,1290),(290,1000))
poly('bluearc','big','z3',[(185,1165),(215,1290),(255,1300),(290,1230),(300,1330),(420,1410),(426,1498),(426,1530),(410,1500),(385,1480),(390,1540),(350,1560),(370,1590),(300,1680),(210,1700),(165,1695),(165,1790),(115,1780),(60,1560),(65,1460),(140,1370),(95,1310),(175,1300)],(428,1510),(150,1440),sub=[[(40, 1500), (60, 1515), (72, 1580), (92, 1640), (104, 1700), (108, 1745), (40, 1745)]])
if 0: poly('pinkarc','big','z3',[(445,1500),(520,1440),(540,1350),(560,1220),(600,1270),(640,1290),(735,1270),(740,1310),(680,1390),(715,1405),(738,1450),(728,1500),(740,1560),(727,1620),(738,1690),(728,1735),(740,1710),(730,1700),(650,1800),(525,1820),(490,1700),(485,1580),(590,1550),(600,1530),(470,1530)],(450,1490),(700,1500))
poly('goldleafR','leaf','z3',[(515,1110),(560,1045),(600,1000),(630,990),(640,1040),(672,1080),(664,1180),(645,1290),(610,1270),(605,1190),(550,1170),(515,1140)],(640,1285),(590,1020))
poly('berryL','berry','z3',[(95,1830),(250,1820),(260,1960),(330,2110),(290,2130),(210,1990),(110,1980)],(312,2115),(178,1910))
poly('goldball','berry','z3',[(300,1790),(470,1790),(470,1900),(440,1910),(440,2000),(320,2000),(320,1910)],(383,1990),(383,1800))
poly('redflower','flower','z6',[(550,800),(600,830),(660,884),(700,860),(738,838),(750,852),(751,885),(738,905),(752,935),(750,965),(736,990),(700,1048),(650,960),(632,930),(622,1030),(612,960),(590,880)],(562,805),(730,960))
poly('goldleafM','leaf','z6',[(500,955),(560,960),(600,915),(612,960),(612,1160),(530,1190),(500,1110),(440,1100),(490,1030)],(545,1180),(590,950))
poly('greenred','leaf','z6',[(265,1000),(330,1000),(370,1080),(370,1160),(410,1155),(400,1250),(420,1340),(480,1370),(470,1385),(330,1340),(245,1190),(265,1070)],(475,1378),(320,1030))
poly('trumpet','flower','z6',[(100,730),(200,752),(205,680),(240,690),(255,800),(270,840),(270,1080),(255,1160),(190,950),(100,810)],(256,1150),(160,740))
poly('darkflower','flower','z6',[(75,1190),(200,1190),(200,1240),(160,1270),(230,1265),(250,1350),(300,1360),(312,1400),(290,1450),(250,1440),(240,1590),(245,1640),(180,1650),(125,1580),(75,1520),(75,1350),(100,1300),(100,1240)],(308,1405),(90,1425),sub=[[(60, 1170), (100, 1170), (106, 1225), (116, 1275), (146, 1312), (100, 1334), (60, 1345)], [(60, 1375), (98, 1378), (130, 1392), (90, 1398), (60, 1400)], [(60, 1478), (92, 1478), (125, 1492), (108, 1520), (150, 1560), (60, 1570)]])
poly('blueberry','berry','z6',[(588+82*math.cos(a),1348+82*math.sin(a)) for a in np.linspace(0,6.28,24)],(640,1405),(545,1290))
poly('greentip','leaf','z4',[(225,120),(262,62),(335,70),(340,120),(330,150),(375,120),(425,170),(430,195),(500,170),(545,100),(548,30),(590,40),(590,200),(578,262),(540,215),(520,240),(420,290),(290,375),(290,330),(330,285),(250,250)],(570,45),(280,220))
poly('bluepink','big','z4',[(625,20),(700,10),(690,60),(725,30),(790,30),(820,100),(880,170),(880,330),(895,390),(700,395),(640,460),(560,340),(515,230),(540,210),(570,240),(600,290),(650,200),(670,250),(760,220),(790,300),(790,220),(680,200),(735,160),(640,120)],(528,215),(860,330))
poly('pinkswirl','big','z4',[(1040,110),(1200,95),(1215,130),(1250,60),(1296,65),(1298,130),(1370,190),(1500,245),(1535,275),(1530,320),(1400,385),(1290,330),(1160,480),(1005,400),(1085,330)],(1268,75),(1150,340))
poly('cigar','bud','z4',[(1300,100),(1360,95),(1580,185),(1660,265),(1640,275),(1440,230),(1350,170)],(1310,108),(1650,268))
poly('pinkfl1','flower','z2',[(1055,160),(1240,185),(1250,245),(1195,300),(1150,240),(1150,290),(1090,295),(1070,260)],(1090,280),(1190,195))
poly('pinkfl2','flower','z2',[(860,375),(920,355),(970,360),(985,370),(1040,370),(1040,425),(1070,410),(1050,490),(1050,545),(985,550),(870,420)],(1035,378),(930,500))
poly('goldleafB','leaf','z2',[(635,360),(720,335),(715,290),(830,360),(878,370),(868,548),(850,578),(780,500),(690,482),(640,480),(710,430),(640,370)],(850,575),(680,380))
poly('bluelong','big','z2',[(595,680),(770,600),(745,515),(790,520),(840,590),(1010,605),(940,650),(985,700),(1030,830),(940,840),(880,870),(795,840),(800,800),(880,790),(890,680),(850,780),(810,775),(800,680),(600,705)],(605,692),(980,760))
poly('orangehook','leaf','z2',[(612,240),(640,235),(720,270),(700,340),(640,330),(690,420),(618,395),(588,330)],(684,412),(660,250),sub=[[(640,343),(662,343),(702,410),(676,416),(630,372)]])
poly('blueRed','big','z2',[(1640,340),(1700,210),(1800,170),(1930,195),(1985,240),(1950,275),(1955,320),(2012,345),(1925,365),(1860,460),(1675,435),(1700,395),(1725,390),(1700,345),(1745,295),(1700,275),(1660,350)],(1650,335),(1930,330))
poly('redblue','leaf','z2',[(90,520),(190,495),(190,570),(240,570),(290,560),(340,460),(370,410),(372,560),(330,650),(200,700),(140,790),(130,770),(170,700),(95,600)],(358,430),(130,600))
poly('pinkleaf','leaf','z2',[(345,600),(370,540),(430,520),(430,580),(510,565),(510,610),(580,640),(560,690),(690,685),(600,735),(440,730),(360,660)],(690,694),(390,560))
poly('greenberry','berry','z2',[(310,740),(385,730),(395,700),(415,705),(405,740),(435,780),(420,840),(360,850),(312,810)],(398,708),(355,820))
poly('bluespray','big','z5',[(380,230),(480,210),(520,180),(560,170),(575,240),(640,210),(700,290),(810,310),(800,345),(700,360),(550,395),(540,375),(470,330),(460,300),(450,345),(430,375),(385,340)],(805,325),(420,290))
poly('bluespray2','big','z5',[(780,380),(810,390),(830,480),(940,495),(920,570),(860,580),(935,650),(930,680),(855,685),(850,740),(780,810),(650,790),(645,740),(770,760),(775,690),(720,710),(750,580)],(796,385),(760,770))
poly('redbud','bud','z5',[(790,345),(765,400),(595,548),(585,535),(640,450),(700,370)],(785,350),(595,540))
# gold dots with ink rays, squiggles and little rings: found by themselves in the clean parts of the James border
def auto():
    im=src['J']; H,W=im.shape[:2]; fg,al=alpha('J',0,0,W,H,40,95); m=np.zeros((H,W),np.uint8)
    for x0,y0,x1,y1 in((130,380,1140,4000),(130,4000,1130,5500),(1130,4330,4250,5560),(3300,300,4260,1100),(3700,1000,4350,4300)): m[y0:y1,x0:x1]=1
    f=im.astype(np.float32); D=[];Q=[]; r,g,b=f[...,0],f[...,1],f[...,2]
    au=((r-b>38)&(r>118)&(g>.62*r)&(g<.93*r)&(al>.5)&(m>0)).astype(np.uint8); au=cv2.morphologyEx(cv2.morphologyEx(au,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)),cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); n,lab,st,ce=cv2.connectedComponentsWithStats(au)
    ink=(f.max(-1)<95)&(f.max(-1)-f.min(-1)<45)
    for i in range(1,n):
        x,y,w,h,a=st[i]
        if a<420 or max(w,h)>125 or min(w,h)<20: continue
        cx,cy=ce[i]; R=max(w,h)*.5+21; x0,y0=int(cx-R-3),int(cy-R-3); x1,y1=int(cx+R+3),int(cy+R+3)
        if x0<0 or y0<0 or x1>W or y1>H: continue
        yy,xx=np.mgrid[y0:y1,x0:x1]; dd=np.hypot((xx-cx),(yy-cy)); M=np.clip(R-dd,0,1).astype(np.float32); rgb=f[y0:y1,x0:x1]; sat=rgb.max(-1)-rgb.min(-1); go=(rgb[...,0]-rgb[...,2]>30)&(rgb[...,1]>.6*rgb[...,0])&(rgb[...,1]<rgb[...,0]); A=al[y0:y1,x0:x1]
        colr=((sat>55)&~go&(A>.5)&(M>0)).sum()/max(1,((A>.5)&(M>0)).sum()); iq=ink[y0:y1,x0:x1][(A>.5)&(M>0)].mean()
        gr=((rgb[...,1]>rgb[...,0]+4)&(rgb[...,1]>rgb[...,2]+8)&(M>0)).mean(); ed=ink[y0:y1,x0:x1][(dd>R-24)&(dd<R-8)].mean()
        if colr>.08 or iq<.24 or gr>.02 or ed<.12 or (max(w,h)/min(w,h)>1.45 and i%3) or max(w,h)>95: continue
        F=fg[y0:y1,x0:x1].copy(); l=F.max(-1); gg=(np.clip((l-85)/40,0,1)*np.clip((F[...,0]-F[...,2]-14)/26,0,1))[...,None]; l2=np.clip((l-90)/130,0,1)[...,None]; F=F*(1-gg*.7)+gg*.7*(np.array([160,106,32.])*(1-l2)+np.array([253,212,116.])*l2)
        R2=finish(F,A,M,1,near=np.array([cx-x0,cy-y0]),raw=rgb)
        if R2 is not None: D.append((a,R2))
    n,lab,st,ce=cv2.connectedComponentsWithStats(((al>.4)&(m>0)).astype(np.uint8),connectivity=8)
    for i in range(1,n):
        x,y,w,h,a=st[i]
        if a<150 or a>2600 or max(w,h)>150 or max(w,h)<=24 or x<140: continue
        k=lab[y:y+h,x:x+w]==i; c=f[y:y+h,x:x+w][k]
        if ((c.max(-1)<120)&(c.max(-1)-c.min(-1)<45)).mean()>.62: Q.append((a,np.dstack([fg[y:y+h,x:x+w],al[y:y+h,x:x+w]*k*255]).astype(np.uint8)))
    D.sort(key=lambda v:-v[0]); Q.sort(key=lambda v:-v[0]); print('dots',len(D),'squiggles',len(Q)); return D,Q
D,Q=auto()
for i,(a,R) in enumerate(D[:44]): h,w=R.shape[:2]; put(f'dot{i}','dot',R,(w/2,h/2),(w,h/2))
for i,(a,R) in enumerate(Q[:60]): h,w=R.shape[:2]; put(f'squig{i}','squig',R,(w/2,h/2),(w,h/2))
# ---------------- ivy family -----------------
def leaf(name,view,base,tip,kind='ivy',rf=.66,fill=500):
    S,f,ox,oy=VW[view]; b=np.array(base,float)*f+[ox,oy]; t=np.array(tip,float)*f+[ox,oy]; c=b+(t-b)*.5; L=np.hypot(*(t-b)); r=max(L*rf,30); x0,y0=np.int32(c-r-4); x1,y1=np.int32(c+r+4)
    fg,al=alpha(S,x0,y0,x1,y1,60 if S=='N' else 62,106 if S=='N' else 114); yy,xx=np.mgrid[y0:y1,x0:x1]; d=(t-b)/L; m=((np.hypot(xx-c[0],yy-c[1])<r)&((xx-b[0])*d[0]+(yy-b[1])*d[1]>-3)).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),1.)
    hard=((al*m)>.4).astype(np.uint8); el=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)); cl=cv2.morphologyEx(hard,cv2.MORPH_CLOSE,el if kind!='bell' else cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19))); core=cv2.erode(cv2.morphologyEx(cl,cv2.MORPH_OPEN,el),np.ones((3,3),np.uint8)).astype(np.float32); core=cv2.GaussianBlur(core,(0,0),.8)
    raw=src[S][y0:y1,x0:x1].astype(np.float32); al=np.maximum(al*m,core*m); fg=fg*(1-core[...,None])+raw*core[...,None]
    if 'gold' not in kind: hot=(core>.5)&(raw.min(-1)>0); fg[hot]=raw[hot]
    if 'gold' in kind:   # the leaf is real gold: show it lit, not in the shade it was photographed in
        l=fg.max(-1); g=.85*np.clip((l-68)/26,0,1)[...,None]*np.clip((fg[...,0]-fg[...,2]-8)/24,0,1)[...,None]; l2=np.clip((l-50)/110,0,1)[...,None]; gold=np.array([150,98,26.])*(1-l2)+np.array([250,206,104.])*l2; fg=fg*(1-g)+gold*g; raw=fg.copy()
    fg=fg.copy(); R=finish(fg,al,np.ones_like(al),1,near=c-[x0,y0],raw=raw)
    if R is not None: put(name,kind,R,b-[x0,y0],t-[x0,y0])
IV=[('gold',(483,285),(493,160)),('gold',(1108,352),(1115,262)),('gold',(1387,350),(1400,245)),('blue',(1232,362),(1240,262)),('blue',(978,370),(960,270)),('blue',(930,440),(938,525)),('gold',(790,435),(770,512)),('gold',(1045,425),(1060,505)),('red',(1180,432),(1168,520)),('red',(715,378),(592,398)),('gold',(705,270),(600,215)),('blue',(778,215),(770,95)),('gold',(865,262),(995,235)),('red',(1655,175),(1610,90)),('gold',(1780,160),(1830,50)),('pink',(1830,215),(1915,185)),('red',(1757,310),(1755,395)),('gold',(1630,240),(1515,215)),('pink',(1640,365),(1535,340)),('blue',(1640,540),(1535,540)),('gold',(1715,555),(1815,510)),('gold',(1625,645),(1520,625)),('blue',(1680,655),(1780,690)),('red',(1600,775),(1495,770)),('gold',(1650,770),(1735,830)),('gold',(1600,900),(1495,900))]
for i,(c,b,t) in enumerate(IV):
    if i in(12,18,25,20,3,10,14,1,15,4,9): continue
    leaf(f'ivy_{c}{i}','n2',b,t,'ivy_'+c,rf=.55 if i in(9,11,19,22) else .62)
BU=[('n2',(425,162),(443,104)),('n2',(1492,205),(1497,131)),('n2',(1012,148),(931,143)),('n2',(588,112),(668,98)),('n1',(596,158),(511,167)),('n1',(363,165),(372,238)),('n1',(1608,152),(1532,136)),('n1',(938,196),(934,266)),('n1',(1118,228),(1130,300)),('n1',(1630,366),(1703,350)),('n1',(1668,480),(1588,470))]
for i,(v,b,t) in enumerate(BU):
    if i in(1,2): continue
    leaf(f'bell{i}',v,b,t,'bell',.62)
# ---------------- pack -----------------
W=4096; pad=14; x=y=pad; row=0; items.sort(key=lambda d:-d['img'].shape[0]); place=[]
for d in items:
    h,w=d['img'].shape[:2]
    if x+w+pad>W: x=pad; y+=row+pad*2; row=0
    d['at']=(x,y); x+=w+pad*2; row=max(row,h)
H=int(math.ceil((y+row+pad)/64)*64); A=np.zeros((H,W,4),np.uint8); J={}
for d in items:
    x,y=d['at']; h,w=d['img'].shape[:2]; A[y:y+h,x:x+w]=d['img']; c=d['img'].astype(float); al=c[...,3:]/255; J[d['name']]=dict(kind=d['kind'],box=[x,y,w,h],base=[round(float(v),1) for v in d['base']],ang=round(math.degrees(d['ang']),1),area=int(al.sum()))
os.makedirs(O,exist_ok=True); Image.fromarray(A).save(O+'atlas.png'); json.dump(dict(size=[W,H],items=J),open(O+'atlas.json','w'),indent=0); print('atlas',W,H,len(items))
im=Image.new('RGB',(W,H),(233,221,192)); a=Image.fromarray(A); im.paste(a,(0,0),a)
from PIL import ImageDraw,ImageFont
dr=ImageDraw.Draw(im); ft=ImageFont.truetype('arial.ttf',30)
for d in items:
    x,y=d['at']; bx,by=x+d['base'][0],y+d['base'][1]
    if d['kind'] not in('dot','squig'): dr.ellipse([bx-7,by-7,bx+7,by+7],fill=(255,0,200)); dr.line([bx,by,bx+60*math.cos(d['ang']),by+60*math.sin(d['ang'])],fill=(255,0,200),width=4); dr.text((x,y-12),d['name'],fill=(0,0,0),font=ft)
im.save('out/frames/_page/atlas.jpg',quality=88)
# ---------------- stems: straightened out of the painting -----------------
def strip(name,S,f,ox,oy,pts,half,L=640):
    P=np.array(pts,float)*f+[ox,oy]; seg=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; n=int(seg[-1]); s=np.linspace(0,seg[-1],n); from_=np.stack([np.interp(s,seg,P[:,0]),np.interp(s,seg,P[:,1])],1)
    k=max(3,int(n*.12)|1); pp=np.pad(from_,((k,k),(0,0)),'edge'); from_=np.stack([np.convolve(pp[:,i],np.ones(k)/k,'same')[k:-k] for i in(0,1)],1); T=np.gradient(from_,axis=0); T/=np.hypot(*T.T)[:,None]; N=np.stack([-T[:,1],T[:,0]],1); v=np.linspace(-half,half,64)
    M=(from_[:,None]+N[:,None]*v[None,:,None]).astype(np.float32); a=cv2.remap(src[S],M[...,0],M[...,1],cv2.INTER_CUBIC).astype(np.float32); b=cv2.remap(BG[S],M[...,0],M[...,1],cv2.INTER_LINEAR)
    d=np.sqrt(((a-b)**2).sum(-1)); al=np.clip((d-28)/50,0,1)
    # recentre each row on its paint, so the strip is straight
    for j in range(len(al)):
        w=al[j]; c=(w*np.arange(64)).sum()/max(w.sum(),1e-3) if w.sum()>8 else 31.5; sh=31.5-c
        if j: sh=osh*.93+sh*.07
        osh=sh; m=np.float32([[1,0,sh],[0,1,0]]); a[j]=cv2.warpAffine(a[j:j+1],m,(64,1),borderMode=cv2.BORDER_REPLICATE)[0].reshape(64,3); al[j]=cv2.warpAffine(al[j:j+1],m,(64,1))[0]
    Image.fromarray(np.dstack([a,al*255]).clip(0,255).astype(np.uint8)).save(O+f'raw_{name}.png'); print(name,a.shape)
strip('green','J',1/.6,0,4100,[(1330,422),(1440,447),(1500,462),(1600,475),(1720,486),(1835,503)],24)
strip('blue','J',1.5538,0,200,[(415,640),(440,720),(462,800),(478,870),(480,940),(470,1020),(450,1120)],24)
strip('green2','J',1/.65,0,2400,[(395,585),(400,700),(405,800),(410,900)],24)

def tile(name,raw,a,b):
    r=np.asarray(Image.open(O+f'raw_{raw}.png')).astype(np.float32)[a:b]; al=r[...,3:]/255; al=np.stack([cv2.GaussianBlur(al[...,0],(3,1),0)],-1)
    r=np.concatenate([r[...,:3],r[...,3:]],-1); m=np.zeros((len(r),64),np.float32); m[:,5:59]=1; m=cv2.GaussianBlur(m,(5,5),0); r[...,3]*=m; Image.fromarray(r.clip(0,255).astype(np.uint8)).save(O+f'stem_{name}.png'); os.remove(O+f'raw_{raw}.png') if raw!='green' else None
bar=None
tile('green','green',400,850); tile('blue','blue',0,240); os.remove(O+'raw_green2.png')
# ivy stems are painted exactly as on the page: ink edge, flat body, one white hair line, a little uneven
def paint(name,body,seed):
    rg=np.random.default_rng(seed); L=1024; w=64; y,x=np.mgrid[0:L,0:w].astype(np.float32); n=lambda s:cv2.GaussianBlur(rg.normal(size=(L,w)).astype(np.float32),(0,0),s)*s*3.5; wob=lambda s,a:(cv2.GaussianBlur(rg.normal(size=(L,1)).astype(np.float32),(0,0),sigmaX=1,sigmaY=s)*s**.5*1.9*a)
    c=31.5+wob(30,1.2); e=np.abs(x-c)-(21.5+wob(14,1.)); ink=np.clip(e/2.5+.5,0,1); out=np.clip((e-8.5-wob(10,1.2))/2.5+.5,0,1); col=np.array(body,np.float32)*(1+.10*n(2)[...,None]+.06*n(9)[...,None]); hl=np.clip(1-np.abs(x-c+7+wob(20,1.5))/(3.4+wob(8,.8)),0,1)*np.clip(1.+.5*n(5),.3,1); col=col*(1-hl[...,None]*.9)+np.array([246,240,232.])*hl[...,None]*.9
    I=np.array([44,36,33.])*(1+.2*n(3)[...,None]); col=col*(1-ink[...,None])+I*ink[...,None]; Image.fromarray(np.dstack([col,(1-out)*255]).clip(0,255).astype(np.uint8)).save(O+f'stem_{name}.png')
paint('ivyblue',(52,88,142),1); paint('ivypink',(134,84,98),2)
def ink(name,body,seed):
    rg=np.random.default_rng(seed); L=1024; w=32; y,x=np.mgrid[0:L,0:w].astype(np.float32); wob=lambda s,a:(cv2.GaussianBlur(rg.normal(size=(L,1)).astype(np.float32),(0,0),sigmaX=1,sigmaY=s)*s**.5*1.9*a); e=np.abs(x-15.5-wob(20,.8))-(9.5+wob(12,1.6)); n=cv2.GaussianBlur(rg.normal(size=(L,w)).astype(np.float32),(0,0),2)*7
    Image.fromarray(np.dstack([np.array(body)*(1+.14*n[...,None]),np.clip(.5-e/3,0,1)*(235+16*n)]).clip(0,255).astype(np.uint8)).save(O+f'stem_{name}.png')
ink('ink',(38,32,30.),3); ink('gold',(196,146,40.),4)
# the frame bar: gold, black, blue, white line, black  (straight piece of the James frame, right-hand side of the foot)
def bar():
    L=1900; x=np.arange(L); y1=4270+91+x*(103-92)/1950.; v=np.arange(96)            # row 0 = the outer black edge, going in
    M=np.repeat((1350+x)[None],96,0).astype(np.float32); N=(y1[None]+5-v[:,None]).astype(np.float32); a=cv2.remap(src['J'],M,N,cv2.INTER_CUBIC).astype(np.float32); o=a.copy()
    al=np.ones((96,L),np.float32); l=cv2.GaussianBlur(a.max(-1),(0,0),1.); al[:9]=np.clip((150-l[:9])/60,0,1); jag=cv2.GaussianBlur(np.random.default_rng(2).normal(size=(1,L)).astype(np.float32),(0,0),9)[0]*5; al*=np.clip((93+jag*1.2-v[:,None]-2)/3,0,1)
    ink=np.clip((v[:,None]-84-jag)/2.5,0,1)[...,None]; o=o*(1-ink)+np.array([30,26,28.])*ink; Image.fromarray(np.dstack([o,al*255]).clip(0,255).astype(np.uint8).transpose(1,0,2).copy()).save(O+'bar.png')
bar()

# sprigs of ivy, whole, for the wind (scene 09). Each is one real spray from f. 3r
def sprig(name,view,pts,base,tip):
    n=len(items); poly2(name,view,pts,base,tip)
def poly2(name,view,pts,base,tip):
    S,f,ox,oy=VW[view]; P=np.array(pts,float)*f+[ox,oy]; x0,y0=np.floor(P.min(0)).astype(int)-4; x1,y1=np.ceil(P.max(0)).astype(int)+4; fg,al=alpha(S,x0,y0,x1,y1,60,106); m=np.zeros(al.shape,np.float32); cv2.fillPoly(m,[np.int32(P-[x0,y0])],1.); al=al*m
    n,l,st,_=cv2.connectedComponentsWithStats((al>.4).astype(np.uint8)); k=np.isin(l,[i for i in range(1,n) if st[i,4]>500]).astype(np.uint8); al*=cv2.dilate(k,np.ones((5,5),np.uint8)); raw=src[S][y0:y1,x0:x1].astype(np.float32)
    # keep a scissor rim of the page round it
    rim=cv2.dilate((al>.4).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))); rim=cv2.GaussianBlur(cv2.morphologyEx(rim,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13))).astype(np.float32),(0,0),1.3); rim=np.clip((rim-.5)*2.5+.5,0,1); Image.fromarray(np.dstack([raw,rim*255]).clip(0,255).astype(np.uint8)).save(O+name+'.png'); print(name,raw.shape)
