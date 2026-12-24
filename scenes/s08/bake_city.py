"""the ring city at dusk: scissors, painted night colours under the woodcut line, windows found for the eyes"""
import cv2,json,numpy as np,sys; cv2.setNumThreads(4); D='assets/plates/s08/'; C='assets/cut/s08/'
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def lum(a): return a@np.array([.114,.587,.299],np.float32)
def noise(h,w,s,seed):
    r=np.random.default_rng(seed); o=np.zeros((h,w),np.float32)
    for k,a in((1,.5),(2,.3),(4,.2)): o+=a*cv2.resize(r.random((max(2,int(h*k/s)+2),max(2,int(w*k/s)+2))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
    return o
def night(a,far=None,wall_hi=(.86,.56,.27),wall_lo=(.30,.155,.115),top=0.,bot=1.,k=1.,goldmask=None,seed=1):
    """a: BGR uint8 crop of a coloured woodcut. returns RGB float: ink stays black, paper becomes plastered wall in the last light, red blood red, blue and green nearly black"""
    h,w=a.shape[:2]; f=a.astype(np.float32)/255; B,G,Rr=f[...,0],f[...,1],f[...,2]; L=lum(f); ink=ss(.62,.24,L)
    soft=cv2.GaussianBlur(L,(0,0),11*k); soft2=cv2.GaussianBlur(L,(0,0),26*k); lit=ss(.50,.86,soft*.65+soft2*.35)
    red=ss(.22,.42,cv2.GaussianBlur(np.clip(Rr-G,0,1),(0,0),1.2))*(B<.45); blue=ss(.05,.22,cv2.GaussianBlur(B-Rr,(0,0),1.5)); green=ss(.03,.12,cv2.GaussianBlur(G-Rr,(0,0),1.5)); wash=ss(.18,.42,cv2.GaussianBlur(np.clip(Rr-B,0,1),(0,0),2))*(1-red)
    y=np.linspace(0,1,h,dtype=np.float32)[:,None]; g=np.clip((y-top)/(bot-top),0,1); n=noise(h,w,180*k,seed); n2=noise(h,w,40*k,seed+1); hi=np.array(wall_hi,np.float32); lo=np.array(wall_lo,np.float32); wl=hi+(hi*np.array([.42,.33,.34],np.float32)-hi)*g[...,None]**.8; wd=lo+(lo*.55-lo)*g[...,None]
    c=wd+(wl-wd)*(lit*(.78+.44*(n-.5)*2*.5+.22))[...,None]; c*=(.84+.32*n2)[...,None]; c=c*(1-.35*wash[...,None])+np.array([.72,.30,.08],np.float32)*.35*wash[...,None]*(1-.5*g[...,None])
    shade=(.45+.75*soft)[...,None]; c+=(np.array([.60,.075,.045],np.float32)*shade*(1-.35*g[...,None])*(.8+.4*n2[...,None])-c)*red[...,None]; dk=np.clip(blue+green,0,1)*(1-red); c+=(np.array([.10,.045,.055],np.float32)*(.8+.6*soft[...,None])-c)*dk[...,None]
    if goldmask is not None: lg=np.clip(L*1.05,0,1)[...,None]; gd=np.array([.30,.13,.03],np.float32)+(np.array([1.02,.68,.20],np.float32)-np.array([.30,.13,.03],np.float32))*(ss(.15,.72,soft*.6+L*.4)[...,None]); c+=(gd*(.8+.4*n2[...,None])-c)*goldmask[...,None]
    c=c*(1-ink[...,None]*.93)+np.array([.035,.018,.022],np.float32)*ink[...,None]*.93
    return np.clip(c,0,1.2)
def windows(a,mask,amin,amax,boxes=None):
    L=lum(a.astype(np.float32)); b=((L<95)&(mask>.5)).astype(np.uint8); n,lab,st,ce=cv2.connectedComponentsWithStats(b,connectivity=4); o=[]
    for i in range(1,n):
        x,y,w,h,s=st[i]
        if amin<=s<=amax and .3<w/h<2.2 and s/(w*h)>.68:
            m=6; q=L[max(0,y-m):y+h+m,max(0,x-m):x+w+m]; ring=np.ones(q.shape,bool); ring[min(m,y):min(m,y)+h,min(m,x):min(m,x)+w]=0
            if q[ring].mean()>150: o.append((float(ce[i][0]),float(ce[i][1]),int(w),int(h)))
    return o
def out(p,rgb,al): cv2.imwrite(p,np.dstack([np.clip(rgb[...,::-1],0,1)*255,al*255]).round().astype(np.uint8),[16,3])
def trim(a,poly,band=26):
    h,w=a.shape[:2]; m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.round(np.array(poly)).astype(np.int32)],1); L=lum(a.astype(np.float32)); L=cv2.GaussianBlur(L,(0,0),.8); d=cv2.distanceTransform(m,cv2.DIST_L2,3); ok=((L>120)&(d<band)).astype(np.uint8); s=1-m; k=np.ones((3,3),np.uint8)
    for _ in range(band+20): s=np.maximum(cv2.dilate(s,k)&ok,1-m)
    s=cv2.morphologyEx(s,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); return cv2.GaussianBlur((1-np.maximum(s,1-m)).astype(np.float32),(0,0),.8)
if __name__=='__main__':
    a=cv2.imread(D+'raw_jer.png'); h,w=a.shape[:2]; q=2.0234
    P=[(46,1090),(46,718),(44,664),(58,618),(82,562),(116,510),(156,456),(182,432),(186,386),(146,381),(143,314),(286,311),(292,322),(338,274),(343,268),(343,162),(329,157),(327,100),(466,97),(470,160),(449,166),(450,206),(480,188),(479,145),(600,142),(601,99),(699,93),(703,150),(733,147),(731,95),(743,67),(780,48),(830,38),(882,48),(918,70),(934,100),(934,152),(996,160),(994,96),(1100,96),(1101,176),(1163,178),(1164,171),(1170,184),(1230,184),(1192,162),(1190,102),(1338,98),(1339,163),(1319,168),(1322,252),(1398,312),(1397,278),(1554,274),(1555,349),(1539,353),(1539,452),(1566,484),(1606,548),(1636,608),(1648,655),(1648,1062),(1590,1068),(1500,1168),(1440,1238),(1380,1282),(1312,1350),(462,1350),(452,1292),(352,1302),(346,1272),(238,1252),(202,1232),(160,1152),(92,1084)]
    PP=[(x*q,y*q+40) for x,y in P]; m=trim(a,PP,28); m9=trim(a,PP,9)
    for r in[(715,118,745,170),(1360,122,1415,190),(1355,215,1400,300),(1590,312,1645,480),(1680,740,1740,1150),(480,1190,1400,1503)]: r=[int(v/.52) for v in r]; m[r[1]:r[3],r[0]:r[2]]=m9[r[1]:r[3],r[0]:r[2]]
    # lettering out: the temple band and the gate plaques become plain
    f=a.copy(); Y=lambda y:int(y*q+40); X=lambda x:int(x*q)
    band=np.zeros((h,w),np.uint8); cv2.fillPoly(band,[np.array([(1368,768),(1420,752),(1500,744),(1590,741),(1680,743),(1760,750),(1900,764),(2030,778),(2049,783),(2049,902),(1960,884),(1860,868),(1760,856),(1660,850),(1560,850),(1460,858),(1370,871)])],1); Lf=lum(f.astype(np.float32)); 
    for bb in[(205,968,395,1002),(207,1022,332,1052)]: cv2.rectangle(band,(X(bb[0]),Y(bb[1])),(X(bb[2]),Y(bb[3])),2,-1)
    cv2.fillPoly(band,[np.array([(X(1303),Y(998)),(X(1440),Y(1000)),(X(1440),Y(1040)),(X(1375),Y(1046)),(X(1372),Y(1088)),(X(1303),Y(1086))])],2)
    f[band==1]=(120,205,235); f[band==2]=(222,226,236); f=np.where((band>0)[...,None],cv2.GaussianBlur(f,(0,0),1.2),f)
    gm=np.zeros((h,w),np.float32); cv2.fillPoly(gm,[np.array([(X(728),Y(118)),(X(728),Y(30)),(X(940),Y(30)),(X(938),Y(118))])],1.); red=(f[...,2].astype(int)-f[...,1]>40); gm*=cv2.GaussianBlur(cv2.morphologyEx(red.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)).astype(np.float32),(0,0),1); gm=np.maximum(gm,(band==1).astype(np.float32)); c2=np.zeros_like(gm); cv2.fillPoly(c2,[np.array([(X(665),Y(345)),(X(700),Y(290)),(X(830),Y(280)),(X(970),Y(290)),(X(1008),Y(345)),(X(835),Y(325))])],1.); gm=np.maximum(gm,c2*cv2.GaussianBlur(cv2.morphologyEx(red.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)).astype(np.float32),(0,0),1))
    for o,pp in((3,[(1368,768),(1420,752),(1500,744),(1590,741),(1680,743),(1760,750),(1900,764),(2030,778),(2049,783)]),(5,[(1370,871),(1460,858),(1560,850),(1660,850),(1760,856),(1860,868),(1960,884),(2049,902)])): cv2.polylines(f,[np.array(pp)],False,(30,30,34),o,cv2.LINE_AA)
    cv2.polylines(f,[np.array([(1372,858),(1460,846),(1560,838),(1660,838),(1760,844),(1860,856),(1960,872),(2049,889)])],False,(30,30,34),3,cv2.LINE_AA)
    c=night(f,goldmask=gm,top=.05,bot=.80); bb=cv2.GaussianBlur((band==1).astype(np.float32),(0,0),2)[...,None]; c=c*(1-bb*np.array([.42,.50,.55],np.float32)); W=windows(f,m,70,1500); s=.8; low=c[1180:2790,380:3130]; out(C+'low.png',low,m[1180:2790,380:3130]); out(C+'city.png',cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_AREA),cv2.resize(m,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)); json.dump([[round(v*s,1) for v in q] for q in W],open('scenes/s08/win_auto.json','w')); print(len(W))
    v=np.dstack([np.clip(c,0,1)[...,::-1]*255]).copy(); v=v*m[...,None]+(1-m[...,None])*np.array([40,40,110.]); 
    for x,y,ww,hh in W: cv2.circle(v,(int(x),int(y)),14,(0,255,255),3)
    cv2.imwrite(sys.argv[1]+'/city.jpg',cv2.resize(v,None,fx=.52,fy=.52,interpolation=cv2.INTER_AREA)); cv2.imwrite(sys.argv[1]+'/city1.jpg',v[60:1200,1100:2700])
