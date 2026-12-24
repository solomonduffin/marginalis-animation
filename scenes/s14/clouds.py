"""Clouds cut from Durer's Apocalypse woodcuts (Cleveland Museum of Art, CC0). Stored as: r = ink, g = height gradient inside the cloud, a = shape. Scissors polygons follow the outer contour; the ink line itself closes the edge."""
import numpy as np, cv2, json, sys
from PIL import Image
R='research/raw/s14/'; O='assets/cut/s14/'
# name: (scan, polygon just outside the contour)
C=dict(
 a=('durer_rev3',[(1545,150),(1600,90),(1700,95),(1765,140),(1780,195),(1850,190),(1930,230),(1990,215),(2080,200),(2170,240),(2210,320),(2210,395),(2290,420),(2340,520),(2350,640),(2330,740),(2290,790),(2360,900),(2330,960),(2210,900),(2120,820),(2040,760),(1960,720),(1880,690),(1810,600),(1790,500),(1720,460),(1650,380),(1640,270),(1580,230)]),
 b=('durer_rev3',[(1400,2560),(1430,2470),(1500,2440),(1590,2435),(1680,2470),(1720,2560),(1770,2610),(1790,2690),(1740,2790),(1650,2830),(1500,2790),(1400,2740),(1380,2660)]),
 c=('durer_horsemen_cma',[(500,900),(480,780),(545,720),(640,690),(690,640),(780,640),(860,600),(940,640),(970,730),(1060,730),(1100,800),(1050,880),(1035,960),(960,1000),(880,960),(830,1000),(760,960),(700,900),(620,870),(560,930)]),
 d=('durer_horsemen_cma',[(1690,800),(1710,750),(1790,730),(1820,685),(1880,690),(1920,730),(1990,725),(2040,770),(2030,830),(1960,860),(1880,850),(1800,870),(1720,860),(1650,850)]),
 e=('durer_rev6',[(590,1540),(600,1470),(660,1430),(760,1425),(860,1430),(930,1460),(960,1500),(920,1560),(870,1600),(790,1640),(700,1610),(620,1580)]),
 f=('durer_rev6',[(1430,1390),(1440,1330),(1500,1310),(1550,1340),(1600,1290),(1690,1300),(1730,1380),(1720,1450),(1740,1510),(1820,1500),(1850,1560),(1930,1590),(2000,1640),(2030,1720),(2010,1790),(1940,1810),(1860,1790),(1760,1780),(1670,1740),(1620,1680),(1560,1690),(1470,1640),(1450,1540)]),
 g=('durer_rev6',[(880,1190),(920,1120),(1000,1080),(1090,1090),(1130,1150),(1130,1230),(1060,1300),(1040,1400),(980,1440),(920,1470),(830,1440),(750,1380),(740,1300),(790,1270),(870,1290)]),
 h=('durer_rev6',[(210,1700),(230,1640),(280,1640),(300,1580),(370,1560),(440,1590),(470,1500),(540,1490),(600,1560),(570,1640),(560,1720),(470,1740),(400,1720),(320,1760),(240,1750)]),
 i=('durer_rev3',[(80,320),(100,230),(200,170),(260,90),(370,50),(480,60),(560,110),(640,110),(760,110),(860,140),(880,230),(800,300),(720,330),(700,440),(640,560),(560,640),(500,740),(420,800),(340,860),(200,900),(110,860),(60,760),(40,600),(60,460)]))
OP={}; CL={}
def plume(n,box,name,thr=.42):
    g=cv2.imread(R+n+'.jpg',0)[box[1]:box[3],box[0]:box[2]].astype('f4')/255; m=(cv2.GaussianBlur(g,(0,0),9)>thr*.62).astype('u1'); k,l,s,_=cv2.connectedComponentsWithStats(m); b=1+np.argmax(s[1:,4]); m=(l==b).astype('f4'); m=cv2.GaussianBlur(m,(0,0),2.5); lo,hi=np.percentile(g[m>.5],[4,90]); ink=1-np.clip((g-lo)/(hi-lo),0,1); save(name,ink,np.clip((m-.35)/.3,0,1))
def save(name,ink,a):
    h,w=ink.shape; ys=np.where(a.max(1)>.1)[0]; xs=np.where(a.max(0)>.1)[0]; ink,a=ink[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1],a[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]; h,w=ink.shape; gr=np.repeat(np.linspace(0,1,h)[:,None],w,1); L=(cv2.GaussianBlur(ink,(0,0),2.2)>.45)|(a<.5); L=cv2.morphologyEx(L.astype('u1'),cv2.MORPH_OPEN,np.ones((3,3),'u1'))>0; run=np.zeros((h,w),'f4')
    for y in range(1,h): run[y]=np.where(L[y],0,run[y-1]+1)
    bel=np.clip(run/(.30*min(h,w)),0,1); k=max(6.,min(h,w)*.022); bel=cv2.GaussianBlur(bel,(0,0),k); wob=cv2.GaussianBlur(np.random.default_rng(3).normal(size=(h,w)).astype('f4'),(0,0),k*2.2); wob/=wob.std()+1e-6; gr=np.clip(.50*gr+.62*bel+.035*wob-.02,0,1); Image.fromarray((np.dstack([ink,gr,np.zeros_like(ink),a])*255).astype('u1')).save(O+f'cl_{name}.png'); print(name,w,h)
if __name__=='__main__':
    for n,(src,poly) in C.items():
        g=cv2.imread(R+src+'.jpg',0).astype('f4')/255; p=np.array(poly); x0,y0=np.maximum(p.min(0)-60,0); x1,y1=p.max(0)+60; g=g[y0:y1,x0:x1]; pts=(p-(x0,y0)).astype('f4'); M=np.zeros(g.shape,'u1')
        q=pts; t=np.linspace(0,1,14,endpoint=False)[:,None]; s=[]
        for i in range(len(q)): a,b,c,d=q[i-1],q[i],q[(i+1)%len(q)],q[(i+2)%len(q)]; s.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
        cv2.fillPoly(M,[np.concatenate(s).astype(np.int32)],1); base=cv2.GaussianBlur(cv2.dilate(g,np.ones((25,25))),(0,0),20); k=np.clip((g/base-.42)/.42,0,1); ink=1-k
        # the cloud = its big white bellies, joined up, plus the contour line around them (thin gaps between sky hatching do not survive the opening)
        E=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)); u=max(1.,min(g.shape)/420); wh=((cv2.GaussianBlur(k,(0,0),1.)>.55)&(M>0)).astype('u1'); wh=cv2.copyMakeBorder(wh,60,60,60,60,cv2.BORDER_CONSTANT); wh=cv2.morphologyEx(wh,cv2.MORPH_OPEN,E(OP.get(n,7))); wh=cv2.morphologyEx(wh,cv2.MORPH_CLOSE,E(CL.get(n,27)))
        nc,l,st,_=cv2.connectedComponentsWithStats(wh); wh=np.isin(l,[i for i in range(1,nc) if st[i,4]>.02*st[1:,4].max()]).astype('u1'); cs,_=cv2.findContours(wh,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); wh=np.zeros_like(wh); cv2.drawContours(wh,cs,-1,1,-1); wh=cv2.dilate(wh,E(4)); M=wh[60:-60,60:-60]
        m=cv2.GaussianBlur(M.astype('f4'),(0,0),1.6); save(n,ink,np.clip((m-.4)/.3,0,1))
    plume('pir_a',(1520,1290,2240,2170),'p1',.62); plume('pir_griffins',(1340,870,2320,1990),'p2'); plume('pir_steps',(1530,1490,2060,2230),'p3'); plume('pir_threes',(1540,1390,2190,2220),'p4',.60)
    from PIL import ImageDraw; import glob
    fs=sorted(glob.glob(O+'cl_*.png')); S=Image.new('RGB',(1750,1080),(196,96,40))
    for i,f in enumerate(fs): im=np.asarray(Image.open(f)).astype('f4')/255; c=np.array([255,226,170])*(1-im[...,:1])+np.array([50,24,30])*im[...,:1]; o=Image.fromarray(np.dstack([c,im[...,3:]*255]).astype('u1')); o.thumbnail((340,340)); S.paste(o,((i%5)*350,(i//5)*350),o)
    S.save(sys.argv[1],quality=90)
