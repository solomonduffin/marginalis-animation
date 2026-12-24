"""critique 1: what the first cut-out lost or broke. python scenes/s21/bake8.py [part ...]   parts: ferry lady blue riders hedge water reeds bridge swan
Reads E.png (the painting) and the pieces of bake1-7; writes new pieces beside them, the old ones stay."""
import sys; sys.path.insert(0,'scenes/s21')
from lib21 import *
E=np.asarray(Image.open(F+'E.png').convert('RGB')).astype(np.float32); B=lambda a,s,t=None: cv2.GaussianBlur(a,(0,0),s,sigmaY=t or s)
ss=lambda x,a,c: np.clip((x-a)/(c-a),0,1); X=lambda *a: np.maximum.reduce(a); W3=np.array([.3,.59,.11],np.float32); G=B(E,.9); lum=G@W3
yy,xx=np.mgrid[0:PH,0:PW].astype(np.float32); LINE_=lambda a: np.array(a,np.float32)
def soft(m): return np.clip((B(m,1.7)-.5)*2.6+.5,0,1)
def load(n,d=C):
    a=np.asarray(Image.open(d+n+'.png').convert('RGBA')).astype(np.float32); j=json.load(open(d+n+'.json')); rgb=np.zeros((PH,PW,3),np.float32); m=np.zeros((PH,PW),np.float32); x,y=j['x'],j['y']; h,w=a.shape[:2]; y0,x0=max(0,y),max(0,x); q=a[y0-y:PH-y,x0-x:PW-x]; rgb[y0:y0+q.shape[0],x0:x0+q.shape[1]]=q[...,:3]; m[y0:y0+q.shape[0],x0:x0+q.shape[1]]=q[...,3]/255; return rgb,m
def line(pts,w):
    z=np.zeros((PH,PW),np.uint8); cv2.polylines(z,[np.array(np.array(pts,float)*8,np.int32)],False,255,int(w),cv2.LINE_AA,3); return z.astype(np.float32)/255
def curve(p,n=24):
    """quadratic through three points"""
    a,b,c=[np.array(v,float) for v in p]; b=2*b-(a+c)/2; u=np.linspace(0,1,n)[:,None]; return a*(1-u)**2+2*b*u*(1-u)+c*u*u
def blade(p,w0,w1,s=4,box=None):
    """a tapering brush stroke as polygon points"""
    q=curve(p); d=np.gradient(q,axis=0); d/=np.maximum(np.linalg.norm(d,axis=1),1e-6)[:,None]; nrm=np.stack([-d[:,1],d[:,0]],-1); w=np.linspace(w0,w1,len(q))[:,None]/2; return np.concatenate([q+nrm*w,(q-nrm*w)[::-1]])
def strokes(src,box,mask,size,sig=9,seed=1,n=None,gain=1.):
    x0,y0,x1,y1=box; s=src[y0:y1,x0:x1]; hf=(s-B(s,sig))*gain; r=np.random.RandomState(seed); w,h=size; ys,xs=np.where(mask>.02); X0,X1,Y0,Y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; out=np.zeros((Y1-Y0,X1-X0,3),np.float32); w=min(w,x1-x0-2); h=min(h,y1-y0-2); n=n or int(5*(Y1-Y0)*(X1-X0)/(w*h))+6
    for i in range(n):
        a,b=r.randint(0,x1-x0-w+1),r.randint(0,y1-y0-h+1); p=hf[b:b+h,a:a+w]; p=p[:,::-1] if r.rand()<.5 else p; nz=cv2.resize(r.normal(0,1,(max(3,h//14),max(3,w//14))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); v,u=np.mgrid[-1:1:h*1j,-1:1:w*1j]; k=np.clip((1-(np.abs(u)**4+np.abs(v)**4)+.22*nz-.18)*7,0,1)[...,None].astype(np.float32)
        cx,cy=r.randint(-w//2,X1-X0-w//2+1),r.randint(-h//2,Y1-Y0-h//2+1); u0,v0=max(0,cx),max(0,cy); u1,v1=min(X1-X0,cx+w),min(Y1-Y0,cy+h)
        if u1<=u0 or v1<=v0: continue
        q=slice(v0-cy,v1-cy),slice(u0-cx,u1-cx); out[v0:v1,u0:u1]=out[v0:v1,u0:u1]*(1-k[q])+p[q]*k[q]
    o=np.zeros_like(src); o[Y0:Y1,X0:X1]=out; return o
def hand(L,seed=1,fan=1.):
    """an open hand in the painter's flesh: palm to us, fingers up, thumb to the left; L = length in P px; returns rgb, alpha, wrist (x,y)"""
    s=10; w=int(L*1.5); h=int(L*1.35); m=np.zeros((h*s,w*s),np.uint8); u=L/60.; cx,cy=w/2,h-L*.16; p=lambda x,y:(int((cx+x*u)*s),int((cy+y*u)*s)); T=lambda v: max(1,int(v*u*s))
    cv2.ellipse(m,p(0,-15),(T(12.5),T(15)),0,0,360,255,-1,cv2.LINE_AA); cv2.line(m,p(0,8),p(0,-8),255,T(17),cv2.LINE_AA); fg=[((-8,-24),(-12*fan-1,-42)),((-3,-27),(-4.5*fan,-49)),((3,-27),(4*fan,-48)),((8,-23),(11.5*fan,-40)),((-9,-12),(-22,-25))]
    for a,b in fg: cv2.line(m,p(*a),p(*b),255,T(6.6),cv2.LINE_AA)
    sk=np.zeros((h*s,w*s,3),np.float32); g=np.clip((np.arange(w*s)[None,:,None]/s-cx)/(18*u),-1,1); sk[:]=np.array([201,166,138],np.float32); sk*=(1-.13*np.maximum(g,0)-.04); er=B(cv2.erode(m,np.ones((T(2.2),)*2,np.uint8)).astype(np.float32)/255,s*.7)[...,None]; sk=sk*er+np.array([124,82,62.])*(1-er)
    for a,b in(((-5.5,-28),(-7.5,-40)),((0,-29),(0,-44)),((5.5,-28),(7.5,-40)),((-7,-8),(-3,-20)),((-6,-21),(7,-19))): c=np.zeros(m.shape,np.uint8); cv2.line(c,p(*a),p(*b),255,T(1.5),cv2.LINE_AA); c=B(c.astype(np.float32)/255,s*.35)[...,None]*.6; sk=sk*(1-c)+np.array([140,96,74.])*c
    r=np.random.RandomState(seed); sk=cv2.resize(sk,(w,h),interpolation=cv2.INTER_AREA); al=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255; q=E[340:384,404:438]; hf=q-B(q,4); hf=np.tile(hf,(h//44+1,w//34+1,1))[:h,:w]; return np.clip(B(sk+hf*.9,.6),0,255),al,(cx,cy)
def paste(rgb,al,A,M):
    """warp a small picture into P with the 2x3 matrix M"""
    a=cv2.warpAffine(rgb,M,(PW,PH),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE); k=cv2.warpAffine(al,M,(PW,PH),flags=cv2.INTER_AREA); return over(A[0],a,k),np.maximum(A[1],k)
def aff(cx,cy,x,y,d,s=1.,fl=1):
    r=np.radians(d); c_,s_=np.cos(r)*s,np.sin(r)*s; R_=np.array([[c_*fl,-s_],[s_*fl,c_]]); return np.hstack([R_,(np.array([x,y])-R_@np.array([cx,cy]))[:,None]]).astype(np.float32)
# ---------------------------------------------------------------- the ferryman: the painter's own face; hood grey and without ears; one whole pole
def ferry():
    pole=X(poly([(2066,727),(2097,727),(2090,762),(2081,796),(2072,835),(2067,870),(2062,916),(2049,916),(2050,870),(2051,835),(2055,796),(2061,760)],.5),poly([(2043,940),(2053,942),(2047,985),(2037,985)],.5),poly([(2036,996),(2048,994),(2043,1014),(2038,1030),(2030,1028),(2032,1012)],.5))
    dome=poly([(2088,806),(2098,798),(2112,789),(2124,785),(2142,783),(2160,784),(2176,790),(2187,803),(2191,820),(2190,840),(2184,858),(2176,874),(2172,890),(2180,902),(2160,908),(2130,905),(2113,898),(2106,890),(2103,874),(2096,860),(2098,850),(2100,838),(2097,826),(2088,814)],.5); sb=soft(sam('boatman')); wk=(1-ss(np.abs(G-np.array([182,192,182.])).sum(-1),34,70))*((yy<826)&(xx<2126)); hd=dome*(1-B(wk.astype(np.float32),.6))
    hood=poly([(2116,786),(2140,797),(2153,806),(2157,830),(2152,852),(2140,874),(2124,890),(2106,897),(2130,908),(2182,908),(2200,850),(2196,800),(2170,780),(2140,778)],1.)*ss(G[...,0]-G[...,2],38,62); L_=B(E,.5)@W3; g=np.clip(np.stack([L_*.80+4,L_*.80+5,L_*.83+10],-1),0,255); f=E*(1-hood[...,None])+g*hood[...,None]; 
    # the straw hat and the cloth he wears in the book's page stay; under them his own face
    h_=np.asarray(Image.open(C+'new_head.png').convert('RGBA')).astype(np.float32); H_=h_.shape[0]; M=np.array([[.8,0,2168-.8*88],[0,.8,892-.8*(H_-52)]],np.float32); hr=cv2.warpAffine(h_[...,:3],M,(PW,PH),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE); ha=cv2.warpAffine(h_[...,3]/255,M,(PW,PH),flags=cv2.INTER_AREA); loc=lambda x,y:(2168+.8*(x/2.79-88),892+.8*(y/2.79-(H_-52)))
    gone=poly([loc(*v) for v in((0,190),(70,188),(88,140),(112,154),(150,176),(186,208),(212,236),(200,292),(182,345),(158,412),(128,446),(88,470),(0,470))],.7); fm=poly([(2088,806),(2098,798),(2140,796),(2153,808),(2157,830),(2152,852),(2140,874),(2124,890),(2113,898),(2106,890),(2103,874),(2096,860),(2098,850),(2100,838),(2097,826),(2088,814)],.5)*(1-B(wk.astype(np.float32),.6)); S_=np.float32([[1,0,8],[0,1,-13]]); fr=cv2.warpAffine(E,S_,(PW,PH)); fa=cv2.warpAffine(fm,S_,(PW,PH)); un=poly([loc(*v) for v in((110,150),(215,232),(205,300),(165,415),(120,440),(110,300))],.8); rgb=over(np.broadcast_to(np.array([132,98,78.],np.float32),E.shape),fr,fa); al=X(fa,un); hat=ha*(1-gone); put('bm_head',over(rgb,hr,hat),X(al,hat))
    neck=poly([(2098,884),(2176,884),(2200,925),(2200,1000),(2060,1000),(2075,915)],1); body=np.maximum(sb*(1-poly([(2000,770),(2240,770),(2240,880),(2176,893),(2150,899),(2125,900),(2100,896),(2076,905),(2070,900),(2070,770)],.8)),pole); col=poly([(2112,884),(2150,888),(2184,878),(2196,900),(2196,930),(2104,930),(2104,900)],.8); c=np.broadcast_to(np.array([150,72,34.]),E.shape)+strokes(E,(2100,900,2180,960),col,(40,30),8,seed=3,gain=.7); b=over(E,c,col*(1-soft(sam('boatman'))*(yy>899))); put('boatman8',b,X(body,col))
# ---------------------------------------------------------------- the lute player: head turned up and aside; hand off the strings
def lady():
    lh_=load('lady_head')[1]; cx,cy,rx,ry=1836.,868.,46.,66.
    def turn(src,dx,dy):
        k=np.clip(1-((xx-cx)/rx)**2-((yy-cy)/ry)**2,0,1)**.55; return cv2.remap(src,(xx-dx*k).astype(np.float32),(yy-dy*k).astype(np.float32),cv2.INTER_CUBIC)
    up=load('lady_up')[0]; up=over(E,up,lh_)
    put('lady_t1',turn(E,-4,-2),lh_); put('lady_t2',turn(up,-9,-8),lh_)
    # raised forearm: her own sleeve turned upright, white lining at the cuff, an open hand
    s=E[1040:1172,1690:1762].copy(); body=[(1690,1118),(1696,1090),(1700,1040),(1704,1006),(1712,998),(1740,996),(1752,1003),(1754,1040),(1756,1090),(1752,1126),(1730,1142),(1706,1138)]; m=poly(body,.8); base=np.median(E[1050:1120,1705:1745].reshape(-1,3),0); hf=strokes(E,(1700,1000,1756,1130),m,(40,80),12,seed=3,gain=1.15); u=(xx-1690)/64.; shade=1.06-.30*np.clip(u-.62,0,1)*2-.22*np.clip(.18-u,0,1)*3; rgb=np.broadcast_to(base,E.shape)*shade[...,None]+hf
    for p in([(1706,1130),(1712,1070),(1716,1008)],[(1722,1136),(1726,1080),(1734,1012)],[(1744,1120),(1744,1070),(1742,1010)]): k=B(line(curve(p),4),1.2)*.55; rgb=rgb*(1-k[...,None])+np.array([132,34,52.])*k[...,None]
    e=B(m,.6)*(1-B(grow(m,-3),1.)); rgb=rgb*(1-e[...,None]*.6)+np.array([110,34,46.])*e[...,None]*.6; cuff=poly([(1701,1008),(1706,994),(1722,988),(1742,990),(1757,1002),(1752,1010),(1730,1004),(1712,1006)],.7); cin=poly([(1709,999),(1724,993),(1740,995),(1749,1002),(1730,1002)],.7); wh=E[1100:1160,1757:1790].reshape(-1,3); wh=np.percentile(wh,75,axis=0); rgb=over(rgb,np.broadcast_to(wh,E.shape)*1.12,cuff); rgb=over(rgb,np.broadcast_to(np.array([112,104,92.]),E.shape),cin*.7)
    hrgb,hal,(wx,wy)=hand(64,2,.9); A=paste(hrgb[:,::-1],hal[:,::-1],(np.broadcast_to(np.array([112,104,92.],np.float32),E.shape).copy(),np.zeros((PH,PW),np.float32)),aff(hrgb.shape[1]-wx,wy,1729,1000,3)); front=poly([(1690,1012),(1712,1006),(1730,1004),(1752,1010),(1770,1012),(1770,1180),(1690,1180)],.6); a_=X(m,cuff); rg=over(over(A[0],rgb,a_),A[0],A[1]*(1-front)); put('lady_arm',rg,X(a_,A[1]*(1-front*(1-a_))))
    sh_=poly([(1868,936),(1893,944),(1920,968),(1937,992),(1941,1002),(1876,1002)],1.); put('lady_sh',np.broadcast_to(np.median(E[990:1040,1890:1935].reshape(-1,3),0)*np.clip(1.02-(xx[...,None]-1880)*.003,.7,1.1),E.shape)+strokes(E,(1890,985,1940,1040),sh_,(30,40),8,seed=7,gain=.6),sh_)
    # what the resting sleeve hid: cuff gone, skirt instead
    b=load('boat')[0]; hole=poly([(1752,1070),(1770,1062),(1800,1094),(1798,1120),(1784,1170),(1762,1178),(1752,1150)],0); q=b.copy(); mm_=poly([(1748,1088),(1800,1092),(1802,1120),(1790,1168),(1760,1178),(1748,1160)],1.2); lute=poly([(1752,1052),(1768,1086),(1800,1104),(1830,1110),(1830,1060)],.8); pk=np.broadcast_to(np.median(E[1128:1172,1802:1845].reshape(-1,3),0),E.shape)*(1.02-.16*np.clip((1790-xx)/40.,0,1))[...,None]+strokes(E,(1790,1130,1920,1180),mm_,(80,36),10,seed=5); q=over(b,pk,mm_*(1-lute)); put('lady_cuff',q,mm_*(1-lute*.999))
def third():
    """the coat of the man in orange goes on behind the flute player"""
    m=poly([(1440,962),(1470,956),(1484,990),(1490,1100),(1498,1195),(1430,1200)],1.); c=np.median(E[1050:1110,1395:1440].reshape(-1,3),0); put('orange_sh',np.broadcast_to(c*.86,E.shape)+strokes(E,(1385,1010,1450,1180),m,(36,60),10,seed=9),m)
# ---------------------------------------------------------------- the man in blue: chest without the jug, mouth shut after the drink
def blue():
    ch=poly([(1172,972),(1204,968),(1236,988),(1262,1012),(1272,1046),(1240,1070),(1200,1066),(1176,1010)],1.); base=np.median(E[1010:1050,1225:1290].reshape(-1,3),0); rgb=np.broadcast_to(base,E.shape)+strokes(E,(1050,1020,1190,1150),ch,(60,60),10,seed=4,gain=.8); e=B(ch,.6)*(1-B(grow(ch,-3),1.2)); rgb=over(rgb,np.broadcast_to(np.array([22,40,72.]),E.shape),e*.7); put('blue_chest',rgb,ch)
    r_,m=load('blue_head'); a=E.copy(); sk=E[928:936,1150:1162].reshape(-1,3).mean(0); s=8; x0,y0=1150,918; c=cv2.resize(E[y0:y0+44,x0:x0+44],None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC); p=lambda x,y:(int((x-x0)*s),int((y-y0)*s)); z=np.zeros(c.shape[:2],np.float32); cv2.ellipse(z,p(1176,943),(int(15*s),int(9*s)),0,0,360,1.,-1); z=B(z,s*2.)[...,None]; low=B(c,s*5)*.35+sk*.65; c=c*(1-z)+low*z
    for pts,w,col in(([(1160,938),(1170,943),(1183,939)],1.6,(112,64,52)),([(1165,944),(1172,946.5),(1180,944)],2.2,(176,110,90)),([(1158,935),(1159,938),(1161,940)],1.2,(140,96,76))): t=np.zeros(c.shape[:2],np.uint8); cv2.polylines(t,[np.array([p(*v) for v in curve(pts)],np.int32)],False,255,int(w*s),cv2.LINE_AA); t=B(t.astype(np.float32)/255,s*.4)[...,None]*.85; c=c*(1-t)+np.array(col,np.float32)*t
    d=cv2.resize(c,(44,44),interpolation=cv2.INTER_AREA); v,u=np.mgrid[0:44,0:44]; k=np.clip((1-((u-25)/19.)**2-((v-25)/14.)**2)*4,0,1)[...,None]; a[y0:y0+44,x0:x0+44]=a[y0:y0+44,x0:x0+44]*(1-k)+(d+(E[y0:y0+44,x0:x0+44]-B(E[y0:y0+44,x0:x0+44],3))*.25)*k; put('blue_smile',a,m)
if __name__=='__main__':
    todo=sys.argv[1:] or ['ferry','lady','blue','third','riders','hedge','water','reeds','bridge','swan']; import bake8b
    for n in todo: (globals().get(n) or getattr(bake8b,n))(); print(n,'ok')
