"""The two arms of the close shot at the mirror (11.75-15.3 s), all by the painter of the Cloisters playing cards (CC0), who also painted his face and robe:
fist round a shaft = King of Tethers; gathered sleeve and gold cuff = Knave of Tethers; gilt knob = King of Horns; open hand = the shared cut (s13). The dark baton in the fist becomes the gold handle of the Compass.
Also the Compass itself without the steps in its arc. Writes assets/cut/s08/hold/*.png and hold.json (points in the pixels of each picture)."""
import cv2,numpy as np,json,math,os
cv2.setNumThreads(4)
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); O='assets/cut/s08/hold/'; R='research/raw/fool/cloisters_'; K=2; J={}
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1)); bl=lambda a,s:cv2.GaussianBlur(a,(0,0),s); rs=np.random.RandomState(8)
def noise(h,w,c,s=0): r=np.random.RandomState(s).rand(int(h/c)+3,int(w/c)+3).astype(np.float32); return cv2.resize(r,(int((int(w/c)+3)*c),int((int(h/c)+3)*c)),interpolation=cv2.INTER_CUBIC)[:h,:w]
def crop(n,x0,y0,x1,y1): return cv2.resize(cv2.imread(R+n+'.jpg')[y0:y1,x0:x1,::-1].astype(np.float32)/255,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC).clip(0,1)
def smooth_poly(P,n=10):      # closed Catmull-Rom: no straight facets
    P=np.array(P,float); m=len(P); o=[]
    for i in range(m):
        a,b,c,d=P[i-1],P[i],P[(i+1)%m],P[(i+2)%m]
        for u in np.linspace(0,1,n,endpoint=False): o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    return np.array(o)
def mask(shape,P,x0,y0,soft=1.,smooth=True): z=np.zeros(shape[:2],np.uint8); Q=(smooth_poly(P) if smooth else np.array(P,float)); cv2.fillPoly(z,[np.round((Q-[x0,y0])*K*16).astype(np.int32)],255,cv2.LINE_AA,4); return bl(z.astype(np.float32)/255,soft)
def out(n,rgb,a,pts,rim=5.):
    """thin old-vellum edge that follows the drawing"""
    p=14; rgb=cv2.copyMakeBorder(rgb,p,p,p,p,cv2.BORDER_REPLICATE); a=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_CONSTANT); d=cv2.distanceTransform((a<.5).astype(np.uint8),cv2.DIST_L2,5); w=rim*(.75+.5*noise(*a.shape,40,3)); A=np.maximum(a,ss(w+1,w-1,d)); V=np.array([.50,.41,.29])*(.85+.3*noise(*a.shape,6,4))[...,None]; c=rgb*a[...,None]+V*(1-a[...,None]); cv2.imwrite(O+n+'.png',(np.dstack([c[...,::-1],A]).clip(0,1)*255+.5).astype(np.uint8)); J[n]=dict(size=[A.shape[1],A.shape[0]],**{k:[float(v[0]+p),float(v[1]+p)] for k,v in pts.items()}); print(n,A.shape)
lum=lambda c:c@np.array([.30,.59,.11],np.float32)
# ---- his own skin, to tune the others to it
hd=cv2.imread('assets/cut/fool/motley/head.png',-1).astype(np.float32)/255; h_,w_=hd.shape[:2]; l=lum(hd[...,2::-1]); sel=(hd[...,3]>.99)&(l>.55)&(hd[...,2]-hd[...,0]>.12)&(hd[...,2]-hd[...,0]<.42)&(np.abs(np.mgrid[0:h_,0:w_][0]/h_-.55)<.2); SKIN=np.median(hd[sel][:,2::-1],0); print('skin',SKIN)
def tune(c,m,k=1.):      # skin to his skin, ink to his ink
    l=lum(c); s=np.median(c[(m>.9)&(l>.6)],0); g=SKIN/s; return (c*(1+(g-1)*k)*np.array([1.09,1.0,.90],np.float32)).clip(0,1)
# ---- a piece of the leg of the Compass, laid straight: gold for the handle
B=cv2.imread('assets/cut/fool/compass/legB.png',-1)
def bar(w,n):
    """n px long, w px wide; along y"""
    a,b=np.array([330.,560.]),np.array([610.,1370.]); d=(b-a)/np.hypot(*(b-a)); q=np.array([-d[1],d[0]]); L=np.hypot(*(b-a)); s=132/w; yy,xx=np.mgrid[0:n,0:w].astype(np.float32); v=(yy*s)%(2*L); v=np.where(v>L,2*L-v,v); u=(xx-w/2+.5)*s; return cv2.remap(B[...,2::-1].copy(),(a[0]+d[0]*v+q[0]*u).astype(np.float32),(a[1]+d[1]*v+q[1]*u).astype(np.float32),cv2.INTER_AREA).astype(np.float32)/255
# ---- the fist
X0,Y0,X1,Y1=440,1750,680,2130; c=crop('king_tethers',X0,Y0,X1,Y1); H,W=c.shape[:2]; P=lambda x,y:((x-X0)*K,(y-Y0)*K)
FIST=[(479,1849),(484,1838),(491,1829),(500,1821),(510,1815),(521,1811),(534,1812),(549,1813),(565,1817),(577,1820),(588,1826),(601,1835),(613,1845),(624,1856),(633,1869),(641,1882),(648,1891),(652,1903),(655,1925),(654,1948),(647,1957),(640,1963),(633,1970),(623,1977),(611,1981),(597,1979),(585,1976),(572,1972),(558,1968),(543,1968),(528,1968),(520,1965),(511,1960),(502,1952),(495,1943),(490,1933),(491,1925),(494,1917),(488,1909),(480,1901),(475,1894),(479,1887),(481,1880),(477,1869),(474,1856)]
mf=mask(c.shape,FIST,X0,Y0); l=lum(c)
# the dark baton out: where it lay the hand gets skin, then the handle goes in its place
shaft=np.maximum(mask(c.shape,[(524,1806),(571,1806),(568,1828),(564,1849),(549,1853),(537,1850),(530,1838)],X0,Y0),mask(c.shape,[(570,1902),(570,1972),(518,1972),(530,1965),(540,1958),(540,1941),(549,1937),(556,1930),(560,1916),(564,1903)],X0,Y0))
skin=tune(c,mf*(1-shaft)); fill=skin[int((1870-Y0)*K):int((1900-Y0)*K),int((585-X0)*K):int((625-X0)*K)]; fill=np.vstack([np.hstack([fill,fill[:,::-1]]),np.hstack([fill[::-1],fill[::-1,::-1]])]); fill=np.tile(fill,(H//fill.shape[0]+1,W//fill.shape[1]+1,1))[:H,:W]
ys,xs=np.mgrid[0:H,0:W].astype(np.float32); ax=lambda y:(548.5+(y/K+Y0-1830)*.030-X0)*K; hw=20.5*K      # the handle: middle line and half width
g=bar(int(hw*2),H); u=(xs-ax(ys))/hw; gx=((u+1)*hw).clip(0,g.shape[1]-1).astype(np.float32); G=cv2.remap(g,gx,ys,cv2.INTER_LINEAR); G=G*(.50+.62*np.exp(-((u+.28)/.55)**2))[...,None]*np.array([1.08,1.0,.86]); edge=ss(.80,.95,np.abs(u)); G=G*(1-.72*edge[...,None])+np.array([.20,.11,.05])*.72*edge[...,None]; body=ss(1.03,.97,np.abs(u))
rgb=skin*(1-shaft[...,None])+fill*.62*shaft[...,None]; under=mask(c.shape,[(480,1852),(500,1840),(524,1842),(537,1851),(550,1855),(563,1852),(590,1852),(592,1874),(572,1890),(572,1900),(563,1903),(559,1916),(555,1930),(548,1937),(540,1941),(539,1958),(530,1966),(480,1966),(460,1900)],X0,Y0,.8)
top=Y0+14; bot=2040; free=ss(top-1,top+1,ys/K+Y0)*ss(bot+1,bot-1,ys/K+Y0); hdl=body*free*(1-under*mf); near=bl(hdl,7)*(1-hdl)*mf*(1-under*.55)*.42      # a soft shadow of the handle on the palm
rgb=rgb*(1-near[...,None]); ctx=bl(under*mf,5)*(1-under*mf)*.55; G2=G*(1-ctx[...,None]); rgb=rgb*(1-hdl[...,None])+G2*hdl[...,None]
ink=np.zeros((H,W),np.uint8)      # his own lines, taken up again where the baton had covered them: the top of the first finger, the tips of the last two
for L,w in (([(526,1841),(536,1849),(549,1853),(566,1851)],7),([(541,1960),(540,1950),(541,1942),(549,1937),(556,1930),(560,1917),(563,1905)],6),([(571,1908),(570,1935),(567,1960)],3)):
    q=smooth_poly(L+L[::-1][1:-1],14)[:14*(len(L)-1)]; [cv2.line(ink,tuple(int(v*16) for v in P(*q[i])),tuple(int(v*16) for v in P(*q[i+1])),255,max(1,int(w*(.8+.4*rs.rand()))),cv2.LINE_AA,4) for i in range(len(q)-1)]
k=bl(ink.astype(np.float32)/255,1.)*.82*mf; rgb=rgb*(1-k[...,None])+np.array([.38,.24,.15])*(.8+.4*noise(H,W,5,9))[...,None]*k[...,None]
# ink deeper and a little hatching on the shadow side, like the lines of his face
li=lum(rgb); q_=(.62*ss(.62,.44,bl(li,1.2))*(1-hdl)*mf)[...,None]; rgb=rgb*(1-q_)+np.array([.36,.22,.14])*q_; d=cv2.distanceTransform((mf>.5).astype(np.uint8),cv2.DIST_L2,5); a=np.maximum(mf,hdl)
hs=mask(c.shape,[(598,1960),(640,1925),(650,1948),(632,1968),(610,1976)],X0,Y0,3); ha=ss(.62,.86,np.abs((((xs*.8+ys*.62)/11+noise(H,W,60,5)*.8)%1)-.5)*2)*hs*.42; rgb=rgb*(1-ha[...,None]*np.array([.55,.68,.78]))
# the knob at the end of the handle
kn=crop('king_horns',430,1744,540,1836); mk=mask(kn.shape,[(437,1789),(440,1772),(452,1758),(468,1750),(485,1748),(505,1751),(520,1762),(529,1780),(529,1800),(518,1815),(500,1825),(480,1826),(460,1819),(445,1806)],430,1744); kn=(kn*np.array([1.12,.98,.62])).clip(0,1); kn=kn*(.86+.5*np.exp(-(((np.mgrid[0:kn.shape[0],0:kn.shape[1]][1]-85)/45.)**2+((np.mgrid[0:kn.shape[0],0:kn.shape[1]][0]-70)/38.)**2)))[...,None]; s=.80; kn=cv2.resize(kn,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); mk=cv2.resize(mk,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
ky=int((2022-Y0)*K); kx=int(ax(np.float32(ky)))-int((483-430)*K*s); hh,ww=mk.shape; hh=min(hh,H-ky); rgb[ky:ky+hh,kx:kx+ww]=rgb[ky:ky+hh,kx:kx+ww]*(1-mk[:hh,:,None])+kn[:hh].clip(0,1)*mk[:hh,:,None]; a[ky:ky+hh,kx:kx+ww]=np.maximum(a[ky:ky+hh,kx:kx+ww],mk[:hh])
out('fist',rgb,a,dict(hinge=(float(ax(np.float32((top-Y0)*K))),(top-Y0)*K+8.),grip=P(549,1890),wrist=P(640,1920)))
# ---- the sleeves
X0,Y0,X1,Y1=1225,1490,1655,1830; c=crop('knave_tethers',X0,Y0,X1,Y1); H,W=c.shape[:2]
CUFF=[(1244,1556),(1250,1580),(1251,1612),(1248,1638),(1241,1656),(1243,1672),(1257,1686),(1268,1680),(1281,1656),(1287,1630),(1289,1600),(1287,1572),(1280,1556),(1262,1550)]
T=[(1264,1553),(1282,1541),(1306,1524),(1340,1512),(1385,1506),(1440,1507),(1500,1511),(1560,1514),(1600,1514),(1622,1520),(1630,1560)]; U=[(1630,1740),(1622,1780),(1600,1789),(1540,1786),(1480,1780),(1430,1770),(1385,1757),(1345,1738),(1312,1715),(1288,1697),(1262,1684)]
mc=mask(c.shape,CUFF,X0,Y0); ms=mask(c.shape,smooth_poly(T+U,8),X0,Y0,smooth=False); d=cv2.distanceTransform((np.maximum(ms,mc)>.5).astype(np.uint8),cv2.DIST_L2,5); w=7*(.7+.6*noise(H,W,50,2)); k=ss(w+2,w-2,d)*ms*(1-mc)*.85
far=ss(1300,1600,np.mgrid[0:H,0:W][1]/K+X0); l=lum(c); chips=ss(.42,.62,l)*(1-mc)
for n,cols in (('sleeveL',None),('sleeveR',((.30,.16,.06),(.72,.46,.19),(.98,.72,.36),(1.,.88,.58)))):
    if cols is None: r=c*np.array([1.0,1.06,1.06]); INK=np.array([.06,.10,.14])
    else: v=np.interp(l,[.12,.24,.36,.60],[0,1,2,3]); r=np.dstack([np.interp(v,[0,1,2,3],[q[i] for q in cols]) for i in range(3)]); INK=np.array([.25,.15,.09])
    r=r*(1-k[...,None])+INK*k[...,None]; r=r*(1-mc[...,None])+(c*(1-.75*(c[...,2]>c[...,0]).astype(np.float32)[...,None])+np.array([.52,.36,.12])*.75*(c[...,2]>c[...,0]).astype(np.float32)[...,None])*np.array([1.28,1.10,.78])*mc[...,None]; e=ss(5,2,cv2.distanceTransform((mc>.5).astype(np.uint8),cv2.DIST_L2,5))*mc*.7; r=r*(1-e[...,None])+np.array([.18,.10,.06])*e[...,None]; out(n,r.astype(np.float32),np.maximum(ms,mc),dict(cuff=((1264-X0)*K,(1619-Y0)*K),end=((1640-X0)*K,(1650-Y0)*K)))
# ---- the open hand, tuned to the same skin
o=cv2.imread('assets/cut/s13/fool13/hand_open.png',-1).astype(np.float32)/255; o=cv2.resize(o,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC).clip(0,1); a=o[...,3]; r=o[...,2::-1].copy(); inner=ss(5,9,cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5)); r=tune(r,a*inner,.85); cv2.imwrite(O+'open.png',(np.dstack([r[...,::-1],a])*255+.5).astype(np.uint8)); J['open']=dict(size=[a.shape[1],a.shape[0]],wrist=[118.,444.],tip=[600.,76.],mid=[330.,250.])
# ---- the Compass: one smooth arc, no shards at the hinge
A=cv2.imread('assets/cut/fool/compass/legA.png',-1).astype(np.float32)/255; h,w=A.shape[:2]; cx,cy=871.,52.; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); rr=np.hypot(xx-cx,yy-cy); th=np.degrees(np.arctan2(xx-cx,yy-cy))      # 0 = straight down, + to the right
leg=th<-15.2+0*rr; on_arc=(~leg)&(rr>900)&(rr<1400); al=A[...,3]*(on_arc&(A[...,3]>.6)); print('arc r by angle',[(q,round(float(np.average(rr[(np.abs(th-q)<1)&on_arc],weights=al[(np.abs(th-q)<1)&on_arc]+1e-6)),1)) for q in(-12,0,15,30,45,60,75)])
A[...,3]*=(1-on_arc.astype(np.float32)); sh=(xx>w*.40)&(yy<450)&(xx>cx+10); A[...,3]*=(1-sh.astype(np.float32)); hz=(rr<330)&(xx>cx-10); A[...,3]*=(1-hz.astype(np.float32))
RA,wd,t0,t1=1140.,62.,-17.,20.; g=bar(int(wd),6000); u=(rr-RA)/(wd/2); gx=((u+1)*wd/2).clip(0,wd-1).astype(np.float32); gy=((th+30)*20.).clip(0,5999).astype(np.float32); G=cv2.remap(g,gx,gy,cv2.INTER_LINEAR)*(.72+.45*np.exp(-((u+.2)/.6)**2))[...,None]; e=ss(.78,.95,np.abs(u)); G=G*(1-.7*e[...,None])+np.array([.20,.11,.04])*.7*e[...,None]
am=ss(1.04,.96,np.abs(u))*ss(t0-.1,t0+.1,th)*ss(t1+.1,t1-.1,th); ea=(cx+RA*math.sin(math.radians(t1)),cy+RA*math.cos(math.radians(t1))); rb=np.hypot(xx-ea[0],yy-ea[1]); bm=ss(62,58,rb); bc=np.array([.93,.68,.26])*(.42+.75*np.exp(-(((xx-ea[0]+18)/34)**2+((yy-ea[1]+18)/34)**2)))[...,None]*(1-.6*ss(44,58,rb))[...,None]
la=A[...,3]; und=(1-la)*am; r=A[...,2::-1]*la[...,None]+G*und[...,None]; a=la+und; r=r*(1-bm[...,None])+bc*bm[...,None]; a=np.maximum(a,bm); r=np.where(a[...,None]>1e-3,r/np.maximum(np.where(bm[...,None]>.5,1,a[...,None]),1e-3),0); q=.5; cv2.imwrite(O+'legA.png',cv2.resize((np.dstack([r[...,::-1],a]).clip(0,1)*255+.5).astype(np.uint8),None,fx=q,fy=q,interpolation=cv2.INTER_AREA)); cv2.imwrite(O+'legB.png',cv2.resize(B,None,fx=q,fy=q,interpolation=cv2.INTER_AREA)); J['legA']=dict(pivot=[cx*q,cy*q],len=2664*q,ang=18.7); J['legB']=dict(pivot=[78*q,-52*q],len=2653*q,ang=-19.1)
json.dump(J,open(O+'hold.json','w'),indent=1); print(J)
# ---- his golden eyes look down at the Compass: both rings move, the lids stay (from the shared eyes_goldwide)
e=cv2.imread('assets/cut/fool/motley/eyes_goldwide.png',-1).astype(np.float32); h,w=e.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); o=e.copy()
for cx,cy,r in((148,161,66),(460,168,73)):
    box=np.hypot((xx-cx)/1.0,yy-cy)<130; inn=((e[...,2]>150)|(np.hypot(xx-cx,yy-cy)<r-3))&box&(e[...,3]>200); inn=cv2.morphologyEx(inn.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); im=bl(inn.astype(np.float32),1.)[...,None]; dx,dy=-r*.24,r*.42
    base=np.dstack([np.full((h,w),v,np.float32) for v in(92,205,236)])*(.93+.12*noise(h,w,7,3))[...,None]*(1-.12*ss(cy-10,cy-r,yy))[...,None]; mv=cv2.warpAffine(e[...,:3],np.float32([[1,0,dx],[0,1,dy]]),(w,h),borderMode=cv2.BORDER_REPLICATE); disk=ss(r+1,r-1,np.hypot(xx-cx-dx,yy-cy-dy))[...,None]
    o[...,:3]=o[...,:3]*(1-im)+(base*(1-disk)+mv*disk)*im
cv2.imwrite(O+'eyes_golddn.png',o.clip(0,255).astype(np.uint8))
# ---- eyes, brows and mouth by the same hand as the skin: the grain of his own cheek, a line that swells, thins and wavers
os.makedirs(O+'face',exist_ok=True); hr=hd[...,2::-1]; l=lum(hr); y0,x0=[int(v) for v in(h_*.60,w_*.30)]; best=None
for yy_ in range(int(h_*.45),int(h_*.80),30):
    for xx_ in range(int(w_*.2),int(w_*.8),30):
        q=hd[yy_:yy_+150,xx_:xx_+150]
        if q.shape[:2]==(150,150) and q[...,3].min()>.99: v=bl(lum(q[...,2::-1]),12).std(); best=(v,yy_,xx_) if best is None or v<best[0] else best
_,yy_,xx_=best; q=l[yy_:yy_+150,xx_:xx_+150]; gr=(q/bl(q,14)); gr=np.vstack([np.hstack([gr,gr[:,::-1]]),np.hstack([gr[::-1],gr[::-1,::-1]])]); print('grain from',best,'std',gr.std())
P_=json.load(open('assets/cut/fool/motley/rig.json'))['parts']; FACE={}
for part in('eyes','brows','mouth'):
    for k_,f in P_[part]['faces'].items():
        if k_=='orig' or 'gold' in f: continue      # the golden rings are perfect in every scene
        a=cv2.imread('assets/cut/fool/motley/'+f,-1).astype(np.float32)/255; h,w=a.shape[:2]; sd=len(k_)*7+len(part); pm=a.copy(); pm[...,:3]*=pm[...,3:]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); D=lambda s_:(noise(h,w,46,sd+s_)-.5)*11+(noise(h,w,15,sd+s_+1)-.5)*6
        pm=cv2.remap(pm,xx+D(1),yy+D(3),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); al=pm[...,3]; c=pm[...,2::-1]/np.maximum(al,1e-3)[...,None]; G=np.tile(gr,(h//300+1,w//300+1))[:h,:w]; lu=lum(c); line=ss(.50,.30,lu); gold=ss(.25,.45,c[...,0]-c[...,2])*(1-line)
        c=c*(np.clip(G,.5,1.5)**1.25)[...,None]; c=c*(1-.55*line[...,None])+np.array([.31,.20,.14])*(.75+.5*noise(h,w,9,sd))[...,None]*.55*line[...,None]; c=c*(1-(.10*(1-gold)*(1-line))[...,None]*np.array([.2,.7,1.4])); thin=1-line*(.38*ss(.52,.80,noise(h,w,26,sd+5))+.28*ss(.55,.9,noise(h,w,8,sd+6))); al=al*thin
        cv2.imwrite(O+'face/'+f,(np.dstack([c[...,::-1],al]).clip(0,1)*255+.5).astype(np.uint8)); FACE.setdefault(part,{})[k_]='../../s08/hold/face/'+f
json.dump(FACE,open(O+'face.json','w'))
# ---- the same sleeve and open hand as one hanging forearm for his rig (window, hall, mirror from afar): 2x the pixels of foreL_open.png, same elbow (200,70), same cuff height
def rgba(p): a=cv2.imread(p,-1).astype(np.float32)/255; a[...,:3]*=a[...,3:]; return a
def put_(dst,src,M,m=None):
    s=cv2.warpAffine(src,np.float32(M),(dst.shape[1],dst.shape[0]),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_CONSTANT); s=s if m is None else s*m[...,None]; return s+dst*(1-s[...,3:])
def aff(tx,ty,rot,sx,sy,px,py): r=math.radians(rot); c_,s_=math.cos(r),math.sin(r); return [[c_*sx,-s_*sy,tx-(c_*sx*px-s_*sy*py)],[s_*sx,c_*sy,ty-(s_*sx*px+c_*sy*py)]]
H,W=1440,840; D_=np.zeros((H,W,4),np.float32); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); o_=J['open']; ang=math.degrees(math.atan2(o_['tip'][1]-o_['wrist'][1],o_['tip'][0]-o_['wrist'][0]))
D_=put_(D_,rgba(O+'open.png'),aff(400,742,90-ang,.70,.70,*o_['wrist']))
ex_,ey_,R0=400.,140.,96.; half=np.interp(yy,[140,560,752],[96,104,70]); cap_=np.where(yy<ey_,R0-np.hypot(xx-ex_,yy-ey_),half-np.abs(xx-ex_)); cm=np.where(yy>650,1.,ss(0,2,cap_)); ed=np.where(yy>650,0,ss(9,5,cap_)*ss(0,2,cap_)); sl=rgba(O+'sleeveL.png'); sl=put_(np.zeros_like(D_),sl,aff(400,752,-90,.95,.66,92,272),cm); sl[...,:3]=sl[...,:3]*(1-.8*ed[...,None])+np.array([.14,.10,.06])*.8*ed[...,None]*sl[...,3:]
D_=sl+D_*(1-sl[...,3:]); D_[...,:3]/=np.maximum(D_[...,3:],1e-3); cv2.imwrite(O+'foreLo.png',(D_.clip(0,1)*255+.5).astype(np.uint8))
