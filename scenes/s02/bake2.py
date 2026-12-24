"""hills, rocks, cliff, middle ground, river, meadow"""
from bakelib import *; import json
L='research/raw/landscapes/'; Q='research/raw/people/'; P='assets/plates/s02/'; K='assets/cut/s02/'; SP=sys.argv[1]; O=[]
def sam(name,box):
    j=json.load(open(K+name+'.json')); a=src(K+name+'.png'); ox,oy=j['origin']; M=np.zeros((box[3]-box[1],box[2]-box[0]),np.float32); x,y=ox-box[0],oy-box[1]; h,w=a.shape[:2]; X0,Y0=max(0,x),max(0,y); X1,Y1=min(M.shape[1],x+w),min(M.shape[0],y+h); M[Y0:Y1,X0:X1]=a[Y0-y:Y1-y,X0-x:X1-x,3]/255; return M
def put(name,a,m,scale=1.,g=None,n=150):
    m=specks(m,n); a=defringe(a,m); a=grade(a,**g) if g else a; save(P+name+'.png',a,m,scale); O.append(P+name+'.png')
def hill(name,f,s,box,solid=(),trees=(),lo=6,hi=22,scale=.8,g=None,cutoff=None):
    a=src(f,box); of=box[:2]; m=sam(s,box)
    for q in solid: m=np.maximum(m,poly(a.shape,q,2,of))
    if trees:
        k=skykey(a,lo,hi)
        for q in trees: m=np.maximum(m,k*poly(a.shape,q,3,of))
    if cutoff: m*=1-poly(a.shape,cutoff,3,of)
    put(name,a,m,scale,g)
G=dict(mul=(1.0,1.0,.97),sat=1.08,con=1.05)
hill('castle',P+'george_p.jpg','castle_hill',(1700,560,3440,2560),
 solid=[[[1700,1590],[1900,1600],[2030,1620],[2200,1640],[2600,1560],[3000,1440],[3280,1400],[3390,1480],[3385,1600],[3330,1720],[3240,1800],[3235,1960],[3330,2000],[3325,2230],[3300,2560],[1700,2560]]],
 trees=[[[2960,700],[3060,640],[3200,700],[3320,850],[3440,1180],[3440,1420],[2760,1500],[2700,1350],[2960,1150]],[[1705,1330],[1850,1330],[2010,1440],[2080,1560],[2000,1620],[1705,1610]]],g=G)
hill('knoll',P+'patmos_p.jpg','knoll',(1300,860,2760,2560),
 solid=[[[1310,2420],[1500,2230],[1700,1900],[1800,1650],[1950,1500],[2330,1500],[2620,1900],[2540,2400],[2320,2560],[1310,2560]]],
 trees=[[[2330,880],[2480,860],[2560,1100],[2470,1440],[2360,1440]],[[1300,2235],[1340,2175],[1450,2105],[1560,2055],[1640,2040],[1720,2060],[1800,2140],[1700,2560],[1300,2560]]],lo=4,hi=20,g=G)
hill('cliff',P+'christ_p.jpg','church_cliff',(2060,560,3125,3300),trees=[[[2080,900],[2180,620],[2420,580],[2640,580],[2640,760],[2500,1000],[2330,1200],[2150,1250]]],lo=10,hi=26,g=G)
hill('rock',P+'patmos_p.jpg','spire',(2640,860,3135,2900),g=G)
hill('leftcliff',P+'christ_p.jpg','left_cliff',(700,640,1420,2010),g=G)
# --- middle ground, Spinola. a) meadow hill with fence, barn and blue trees
b=(2085,4110,3890,4625); a=src(P+'july_p.jpg',b); y=np.arange(a.shape[0]); m=np.ones(a.shape[:2],np.float32); edge=[(1790,4310),(1860,4290),(2000,4300),(2060,4240),(2160,4240),(2210,4320),(2430,4310),(2440,4200),(2650,4180),(2700,4270),(2790,4310),(3180,4290),(3220,4240),(3500,4210),(3650,4170),(3790,4290),(3890,4280)]
yy=np.interp(np.arange(b[0],b[2]),[e[0] for e in edge],[e[1] for e in edge])-b[1]; reg=np.clip((y[:,None]-yy[None])/6,0,1); hillline=np.interp(np.arange(b[0],b[2]),[1790,1900,2150,2400,2600,2900,3100,3300,3480,3890],[4330,4345,4340,4325,4320,4290,4275,4275,4290,4290])-b[1]; sol=np.clip((y[:,None]-hillline[None]-8)/8,0,1)
dk=lambda a,l0,l1:np.clip((l1-cv2.GaussianBlur(a[...,:3]@np.array([.299,.587,.114],np.float32),(0,0),1.0))/(l1-l0),0,1)
m=np.maximum(sol,reg*dk(a,158,182)); put('july',a,m,1.,dict(mul=(1.16,1.04,.86),sat=1.05,con=1.08),60)
# b) hedge, gate, tree and farm at the back of the ploughed field
b=(60,60,2795,900); a=src(P+'field_p.jpg',b); y=np.arange(a.shape[0]); xs=np.arange(b[0],b[2]); top=np.interp(xs,[60,1320,1345,2150,2170,2250,2480,2530,2560,2620,2700,2795],[150,150,235,238,120,45,60,130,95,30,30,30])-b[1]; reg=np.clip((y[:,None]-top[None])/5,0,1); low=np.interp(xs,[60,400,900,2080,2100,2795],[260,300,265,265,270,270])-b[1]
m=np.maximum(np.clip((y[:,None]-low[None]-6)/6,0,1),reg*dk(a,140,166)); farm=poly(a.shape,[[2500,20],[2800,20],[2800,300],[2540,250],[2530,140]],3,b[:2]); m=m*(1-farm); far_=poly(a.shape,[[1330,60],[2170,60],[2170,240],[1330,240]],4,b[:2]); m=np.maximum(m*(1-far_),far_*reg*skykey(a,30,60)*0)
a=grade(a,(1.07,1.0,.88),1.12,1.10,4); f=ramp(a.shape[0],210,330)[:,None,None]; a[...,:3]=a[...,:3]*(1-f)+grade(a,(1.14,.985,.83),1.05,1.12,4)[...,:3]*f; put('hedge',a,m,1.,None,60)
# c) ploughed earth, near half: furrows quilted from the clean corners of the same field
F=src(P+'field_p.jpg',(60,430,2795,1440)); F=grade(F,(1.14,.985,.83),1.05,1.12,4); save(P+'field.png',F); O.append(P+'field.png')
