"""Step 7: the two threshers as whole drawings, one picture for every pose. Everything is the painter's own paint out of the scan: body and head are one piece that bends softly at the hip and the neck, every arm is one whole sleeve with its fist, the tools are his, cut out and closed only where a hand lay over them.
-> assets/cut/s23/men/<who>_<pose>.png + men.json {name:[x0,y0,w,h]} in canvas pixels (blue is baked looking right, the scene mirrors him).   python scenes/s23/men.py [sheet.jpg]"""
import cv2,numpy as np,json,math,os,sys,skia
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import sleeves as SL
C='assets/cut/s23/'; OUT=C+'men/'; os.makedirs(OUT,exist_ok=True); Wd,H=3160,1880; PD=400          # the working field has a margin
J=json.load(open(C+'parts.json')); RAW=cv2.imread('assets/plates/s23/work/canvas.png').astype(np.float32); rad=math.radians
def full(path,x,y):
    a=cv2.imread(path,-1).astype(np.float32); o=np.zeros((H,Wd,4),np.float32); h,w=a.shape[:2]; X0,Y0=max(0,x),max(0,y); X1,Y1=min(Wd,x+w),min(H,y+h); o[Y0:Y1,X0:X1]=a[Y0-y:Y1-y,X0-x:X1-x]; o[...,3]/=255; return o
part=lambda n:full(C+n+'.png',*J[n][:2]); raw=lambda n:full(C+'raw/'+n+'.png',*json.load(open(C+'raw/'+n+'.json'))['origin'])
def P(p,soft=1.):
    z=np.zeros((H,Wd),np.uint8); cv2.fillPoly(z,[np.round(np.array(p,np.float32)*16).astype(np.int32)],255,lineType=cv2.LINE_AA,shift=4); z=z.astype(np.float32)/255; return cv2.GaussianBlur(z,(0,0),soft) if soft else z
def over(a,b):
    """b over a, straight alpha"""
    ab,aa=b[...,3:],a[...,3:]; o=ab+aa*(1-ab); return np.dstack([(b[...,:3]*ab+a[...,:3]*aa*(1-ab))/np.maximum(o,1e-4),o])
def bleed(rgb,a):
    """the colour of the rim comes from inside: no halo of old ground"""
    s=(a>.95).astype(np.float32); s=cv2.erode(s,np.ones((3,3))); k=cv2.GaussianBlur(s,(0,0),2.); q=cv2.GaussianBlur(rgb*s[...,None],(0,0),2.)/np.maximum(k,1e-3)[...,None]; return np.where((s[...,None]>.5)|(k[...,None]<.02),rgb,q)
def tight(a,k=3): return cv2.GaussianBlur(cv2.erode((a>.55).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))).astype(np.float32),(0,0),.8)
G_=lambda a:cv2.GaussianBlur(a,(0,0),2.)
smooth=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1))
# ---------- matrices ----------
def M(rot=0,px=0,py=0,dx=0,dy=0,sx=1,sy=1): c,s=math.cos(rad(rot)),math.sin(rad(rot)); return np.array([[c*sx,-s*sy,px+dx-(c*sx*px-s*sy*py)],[s*sx,c*sy,py+dy-(s*sx*px+c*sy*py)],[0,0,1.]])
def ap(m,V): V=np.asarray(V,float); return V@m[:2,:2].T+m[:2,2]
def limb(a0,b0,a1,b1):
    u=np.subtract(b0,a0); v=np.subtract(b1,a1); l0,l1=np.hypot(*u),np.hypot(*v); s=l1/l0; t0=math.atan2(u[1],u[0]); t1=math.atan2(v[1],v[0]); R=lambda q:np.array([[math.cos(q),-math.sin(q),0],[math.sin(q),math.cos(q),0],[0,0,1.]]); T=lambda p,k=1:np.array([[1,0,k*p[0]],[0,1,k*p[1]],[0,0,1.]]); return T(a1)@R(t1)@np.diag([s,1,1])@R(-t0)@T(a0,-1)
def elbow(S,Hd,l1,l2,side):
    """side: vector to which the elbow goes"""
    S,Hd=np.array(S,float),np.array(Hd,float); d=max(1e-3,np.hypot(*(Hd-S))); u=(Hd-S)/d; dd=max(abs(l1-l2)+2,min(l1+l2-1,d)); a=(l1*l1-l2*l2+dd*dd)/(2*dd); h=math.sqrt(max(0,l1*l1-a*a)); n=np.array([-u[1],u[0]]); n=n if n@np.array(side,float)>0 else -n; return S+u*a*min(1.3,d/dd)+n*h
class Chain:
    """one sleeve bent along a soft line: the rest line and the new line are sampled alike, every point keeps its place beside the line"""
    def __init__(s,Q,sg=20):
        s.sg=sg; Q=np.array(Q,float); s.L=[np.hypot(*(Q[i+1]-Q[i])) for i in range(len(Q)-1)]; s.n=[max(2,int(round(l/3))) for l in s.L]; s.c,s.N=s.line(Q)
    def line(s,Q):
        Q=np.array(Q,float); p=[Q[0]+(Q[1]-Q[0])*(k/s.n[0]) for k in range(-30,0)]
        for i in range(len(Q)-1): p+=[Q[i]+(Q[i+1]-Q[i])*(k/s.n[i]) for k in range(s.n[i])]
        p+=[Q[-1]+(Q[-1]-Q[-2])*(k/s.n[-1]) for k in range(0,31)]; p=np.array(p); g=cv2.getGaussianKernel(61,s.sg/3.)[:,0]; q=np.stack([np.convolve(np.pad(p[:,k],30,mode='reflect',reflect_type='odd'),g,'valid') for k in(0,1)],-1); t=np.gradient(q,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; return q,np.stack([-t[:,1],t[:,0]],-1)
    def bind(s,V): d=((V[:,None]-s.c[None])**2).sum(-1); i=d.argmin(1); return i,np.einsum('ij,ij->i',V-s.c[i],s.N[i]),np.einsum('ij,ij->i',V-s.c[i],np.stack([s.N[i][:,1],-s.N[i][:,0]],-1))
    def __call__(s,V,Q,wd=1.):
        i,n,t=s.bind(V); n=n*wd; c,N=s.line(Q); return c[i]+N[i]*n[:,None]+np.stack([N[i][:,1],-N[i][:,0]],-1)*t[:,None]
# ---------- painting a warped piece ----------
class Field:
    def __init__(s): s.a=np.zeros((H+2*PD,Wd+2*PD,4),np.uint8); s.su=skia.Surface(s.a,colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType); s.c=s.su.getCanvas(); s.c.translate(PD,PD)
    def put(s,im,f=None,step=9,sh=1.):
        """im: canvas RGBA straight (0..255, 0..1). f: canvas points -> new points"""
        ys,xs=np.where(im[...,3]>.01); x0,x1,y0,y1=max(0,xs.min()-2),min(Wd,xs.max()+3),max(0,ys.min()-2),min(H,ys.max()+3); q=im[y0:y1,x0:x1]; b=np.dstack([np.clip(q[...,:3]*sh,0,255)*q[...,3:],q[...,3:]*255]).round().astype(np.uint8).copy(); I=skia.Image.fromarray(b,colorType=skia.kBGRA_8888_ColorType) if False else skia.Image.frombytes(b.tobytes(),(x1-x0,y1-y0),skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType)
        nx,ny=max(2,(x1-x0)//step+1),max(2,(y1-y0)//step+1); X,Y=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny)); V=np.stack([X.ravel(),Y.ravel()],-1); W=f(V) if f else V; T=V-[x0,y0]; ix=[]
        for j in range(ny-1):
            for i in range(nx-1): k=j*nx+i; ix+=[k,k+1,k+nx,k+1,k+nx+1,k+nx]
        v=skia.Vertices(skia.Vertices.kTriangles_VertexMode,[skia.Point(*map(float,p)) for p in W],[skia.Point(*map(float,p)) for p in T],None,ix); s.c.drawVertices(v,skia.Paint(Shader=I.makeShader(skia.TileMode.kDecal,skia.TileMode.kDecal,skia.SamplingOptions(skia.CubicResampler.Mitchell())),AntiAlias=True))
    def out(s,n,D):
        s.su.flushAndSubmit() if hasattr(s.su,'flushAndSubmit') else None; a=s.a.astype(np.float32); al=a[...,3:]/255; ys,xs=np.where(al[...,0]>.01); x0,x1,y0,y1=xs.min()-3,xs.max()+4,ys.min()-3,ys.max()+4; r=a[...,:3]/np.maximum(al,1e-3); cv2.imwrite(OUT+n+'.png',np.dstack([np.clip(r,0,255),a[...,3]])[y0:y1,x0:x1].astype(np.uint8)); D[n]=[int(x0-PD),int(y0-PD),int(x1-x0),int(y1-y0)]
# ---------- the tools ----------
def spl(P,n=14):
    P=np.array(P,float); o=[]
    for i in range(len(P)-1):
        a,b,c,d=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for k in range(n): u=k/n; o.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    return np.array(o+[P[-1]])
def handle(line,seen,hw,seed):
    """the painted stick as a whole stick: straightened out of the scan, the pieces under the hands taken from the seen pieces, laid back on its own line"""
    L=spl(line); s=np.r_[0,np.cumsum(np.hypot(*np.diff(L,axis=0).T))]; n=int(s[-1]); u=np.arange(n)+.5; c=np.stack([np.interp(u,s,L[:,k]) for k in(0,1)],-1); t=np.gradient(c,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; N=np.stack([-t[:,1],t[:,0]],-1); r=np.arange(-14,14.1,.5); G=c[:,None]+N[:,None]*r[None,:,None]; st=cv2.remap(RAW,G[...,0].astype(np.float32),G[...,1].astype(np.float32),cv2.INTER_CUBIC)
    ok=np.zeros(n,bool)
    for a,b in seen: ok[int(a*n):int(b*n)]=1
    src=np.where(ok)[0]; runs=[r_ for r_ in np.split(src,np.where(np.diff(src)>1)[0]+1) if len(r_)>20]; big=max(runs,key=len); i=0; R=np.random.RandomState(seed)
    while i<n:
        if ok[i]: i+=1; continue
        j=i
        while j<n and not ok[j]: j+=1
        l=j-i; k=big[0]+R.randint(0,max(1,len(big)-l-1)); q=st[[big[0]+abs(((k-big[0]+z)%(2*len(big)-2))-0) if (k-big[0]+z)%(2*len(big)-2)<len(big) else big[0]+2*len(big)-2-(k-big[0]+z)%(2*len(big)-2) for z in range(l)]]; st[i:j]=q; i=j
    st=cv2.GaussianBlur(st,(0,0),.5); w=hw+cv2.GaussianBlur(R.randn(1,n).astype(np.float32),(0,0),7)[0]*2.2
    x0,y0=np.floor(c.min(0)-20).astype(int); x1,y1=np.ceil(c.max(0)+20).astype(int); Y,X=np.mgrid[y0:y1,x0:x1]; Q=np.stack([X.ravel()+.0,Y.ravel()+.0],-1); d=((Q[:,None]-c[None])**2).sum(-1); i=d.argmin(1); of=np.einsum('ij,ij->i',Q-c[i],N[i]); ds=np.sqrt(d[np.arange(len(Q)),i]); col=cv2.remap(st,((of+14)*2).astype(np.float32).reshape(X.shape),i.astype(np.float32).reshape(X.shape),cv2.INTER_LINEAR)
    al=np.clip(w[i]-ds+.5,0,1).reshape(X.shape); rim=np.clip((ds-(w[i]-2.6))/2.2,0,1).reshape(X.shape)[...,None]*.55; col=col*(1-rim)+np.array([50,56,62])*rim; o=np.zeros((H,Wd,4),np.float32); o[y0:y1,x0:x1]=np.dstack([col,al]); return o
RL=[(1112,1284),(1128,1298),(1146,1316),(1166,1335),(1186,1353),(1205,1372),(1223,1398),(1241,1428),(1259,1462),(1276,1503),(1290,1545),(1302,1588),(1311,1625),(1317,1646)]
BL=[(1650,892),(1655,918),(1662,950),(1670,985),(1680,1015),(1695,1048),(1712,1084),(1728,1114),(1746,1140),(1766,1164),(1790,1188),(1809,1204)]
def red_tool():
    h=raw('rflail'); h[...,3]=tight(h[...,3]*P([(1235,1606),(1298,1606),(1345,1598),(1405,1690),(1395,1740),(1310,1730),(1240,1665)],.8)); h[...,:3]=bleed(h[...,:3],h[...,3]); st=handle(RL,[(.085,.18),(.31,.93)],7.3,3); fade=np.clip((1642-np.arange(H))/14.,0,1)[:,None]; st[...,3]*=fade; return over(h,st)
_L=spl(BL); _s=np.r_[0,np.cumsum(np.hypot(*np.diff(_L,axis=0).T))]; _a,_b=[np.interp(y,_L[:,1],_s) for y in(1038,1092)]; _at=lambda q:np.stack([np.interp(q,_s,_L[:,k]) for k in(0,1)],-1); _u=_at(_b)-_at(_a); _u=_u/np.hypot(*_u)
_q=np.interp(np.arange(len(BL)),np.arange(len(_L))/14.,_s); BS=(_at((_a+_b)/2)+(_q-(_a+_b)/2)[:,None]*_u)*.88+np.array(BL,float)*.12          # his pole is bent like a snake in the painting; here it runs almost straight through both fists
def straight(tl): F=Field(); K_=Chain(BL,16); F.put(tl,lambda V:K_(V,BS),5); a=F.a[PD:PD+H,PD:PD+Wd].astype(np.float32); F.su.flushAndSubmit() if hasattr(F.su,'flushAndSubmit') else None; a=F.a[PD:PD+H,PD:PD+Wd].astype(np.float32); al=a[...,3:]/255; return np.dstack([a[...,:3]/np.maximum(al,1e-3),al])
def gaze(im,eyes,lift=None):
    """the same painted head, but it looks up: brow, eyes and nose slide up a little (lift=(y0,y1,y2,y3,px)), the lids open, the dark of the eye stands high. eyes=(x,y,half width,half height,tilt,side)"""
    if lift:
        y0,y1,y2,y3,px,xa,xb=lift; Y,X=np.mgrid[0:H,0:Wd].astype(np.float32); k=np.interp(Y,(y0,y1,y2,y3),(0,1,1,0))*np.interp(X,(xa-26,xa,xb,xb+26),(0,1,1,0)); im=cv2.remap(np.dstack([im[...,:3]*im[...,3:],im[...,3]]).astype(np.float32),X,(Y+px*k).astype(np.float32),cv2.INTER_CUBIC); im=np.dstack([im[...,:3]/np.maximum(im[...,3:],1e-3),im[...,3].clip(0,1)])
    for x,y,a,b,ti,sd in eyes:
        x0,y0=int(x-30),int(y-26); k=8; c=np.zeros((52*k,60*k,4),np.uint8); su=skia.Surface(c,colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType); g=su.getCanvas(); g.scale(k,k); g.translate(x-x0,y-y0); g.rotate(ti); p=skia.Path(); p.moveTo(-a,b*.25); p.cubicTo(-a*.5,-b*1.35,a*.5,-b*1.35,a,b*.1); p.cubicTo(a*.45,b*1.1,-a*.5,b*1.15,-a,b*.25); p.close(); Q=lambda rgb,al,w=0:skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*[v/255 for v in rgb],al),Style=skia.Paint.kStroke_Style if w else skia.Paint.kFill_Style,StrokeWidth=w or 1,StrokeCap=skia.Paint.kRound_Cap)
        g.drawPath(p,Q((198,182,162),1)); g.save(); g.clipPath(p,doAntiAlias=True); g.drawCircle(sd*a*.34,-b*.38,b*.80,Q((66,46,36),1)); g.drawCircle(sd*a*.34,-b*.38,b*.42,Q((22,16,16),1)); g.drawCircle(sd*a*.34+b*.3,-b*.62,b*.2,Q((214,204,188),.8)); g.restore()
        u=skia.Path(); u.moveTo(-a*1.12,b*.35); u.cubicTo(-a*.5,-b*1.5,a*.5,-b*1.5,a*1.1,b*.1); g.drawPath(u,Q((58,36,28),.95,2.1)); l=skia.Path(); l.moveTo(-a*.8,b*.75); l.cubicTo(-a*.3,b*1.25,a*.3,b*1.2,a*.85,b*.6); g.drawPath(l,Q((104,70,54),.7,1.1)); w=skia.Path(); w.moveTo(-a*1.15,-b*1.5); w.cubicTo(-a*.4,-b*2.7,a*.5,-b*2.6,a*1.2,-b*1.5); g.drawPath(w,Q((92,64,50),.75,2.2))
        su.flushAndSubmit() if hasattr(su,'flushAndSubmit') else None; q=c.astype(np.float32).reshape(52,k,60,k,4).mean((1,3)); al=q[...,3:]/255; z=im[y0:y0+52,x0:x0+60]; z[...,:3]=z[...,:3]*(1-al)+q[...,:3]
    return im
def cloth(im,x0,x1,y0,y1): q=im[y0:y1,x0:x1,:3].copy(); return (q-cv2.GaussianBlur(q,(0,0),9))*.9
def mouth(im,x,y,a,b,ti):
    """the lips open a little: a small dark, the lower lip light under it"""
    z=np.zeros((H,Wd),np.float32); cv2.ellipse(z,((x,y),(2*a,2*b),ti),1.,-1,cv2.LINE_AA); z=(cv2.GaussianBlur(z,(0,0),.7)*.9)[...,None]; im[...,:3]=im[...,:3]*(1-z)+np.array((40,40,66),np.float32)*z; z=np.zeros((H,Wd),np.float32); cv2.ellipse(z,((x+.5,y+b+1.6),(1.7*a,2.6),ti),1.,-1,cv2.LINE_AA); z=(cv2.GaussianBlur(z,(0,0),.7)*.75)[...,None]; im[...,:3]=im[...,:3]*(1-z)+np.array((108,112,176),np.float32)*z; return im
def blue_tool():
    h=raw('bflail'); h[...,3]=tight(h[...,3]*P([(1606,798),(1718,796),(1770,910),(1696,944),(1676,926),(1652,916),(1640,890)],.8)); h[...,:3]=bleed(h[...,:3],h[...,3]); st=handle(BL,[(.08,.32),(.68,.97)],7.4,5); fade=np.clip((np.arange(H)-900)/12.,0,1)[:,None]; st[...,3]*=fade; return over(h,st)
def cut(im,mask): o=im.copy(); o[...,3]=im[...,3]*mask; o[...,:3]=bleed(o[...,:3],o[...,3]); return o
def line2(im,Q,col,wd,a):
    """a fold drawn on a piece with the painter's dark, kept inside it"""
    z=np.zeros((H,Wd),np.float32); L=spl(Q,10)
    for i in range(len(L)-1): k=i/(len(L)-1); cv2.line(z,tuple(np.round(L[i]*16).astype(int)),tuple(np.round(L[i+1]*16).astype(int)),1.,max(1,int(round(wd*math.sin(math.pi*min(.97,max(.08,k)))))),cv2.LINE_AA,4)
    z=cv2.GaussianBlur(z,(0,0),.8)[...,None]*a; im[...,:3]=im[...,:3]*(1-z)+np.array(col,np.float32)*z
hR_=[(1176,1356),(1194,1340),(1226,1346),(1236,1374),(1224,1404),(1195,1402),(1176,1388)]
RP=dict(uL=[(996,1056),(1030,1034),(1062,1048),(1078,1100),(1080,1180),(1092,1236),(1060,1266),(972,1284),(938,1215),(938,1130),(958,1086)],fL=[(966,1205),(1000,1196),(1070,1200),(1112,1240),(1126,1258),(1098,1270),(1086,1300),(1078,1306),(1030,1292),(985,1266)],hL=[(1086,1292),(1098,1268),(1130,1260),(1150,1280),(1154,1302),(1146,1318),(1150,1345),(1126,1346),(1100,1326)],
 uR=[(1198,1058),(1226,1056),(1252,1112),(1268,1180),(1276,1240),(1250,1264),(1200,1262),(1186,1216),(1198,1150),(1196,1100)],fR=[(1186,1214),(1278,1210),(1276,1255),(1254,1320),(1238,1374),(1226,1346),(1196,1342),(1192,1300),(1188,1260)],hR=hR_)
RHEAD=[(1052,1002),(1080,975),(1086,925),(1120,900),(1185,896),(1235,912),(1260,955),(1252,1008),(1238,1036),(1228,1052),(1205,1062),(1182,1077),(1142,1077),(1114,1056),(1098,1022),(1078,1010)]
un=lambda D,ks:np.clip(sum(P(D[k],0) for k in ks),0,1)
def red_all(D):
    r=raw('red'); fl=raw('rflail'); tool=red_tool(); armL=un(RP,('uL','fL','hL')); armR=un(RP,('uR','fR','hR')); stick=P([(1140,1296),(1152,1298),(1204,1350),(1240,1390),(1236,1420),(1196,1380),(1130,1316)],0)
    hole=cv2.GaussianBlur(cv2.dilate(np.clip(armL+armR+stick,0,1),np.ones((9,9))),(0,0),1.2)
    yy,xx=np.mgrid[0:H,0:Wd]; hole=hole*np.clip((np.where(xx<1130,yy-1058,yy-1092)+6)/12.,0,1)          # the caps of both shoulders stay on the body: no nick, no dip when an arm moves
    b=over(part('red_legs'),part('red_torso')); keep=r.copy(); keep[...,3]*=(1-hole)*(1-np.maximum(P([(1160,1216),(1190,1216),(1206,1262),(1206,1304),(1176,1306),(1158,1262)],1.)*(G_(r[...,2]-r[...,1])<62),0)); b=over(b,keep); b[...,3]*=1-cv2.dilate((P([(1160,1216),(1190,1216),(1210,1262),(1210,1306),(1176,1306),(1158,1262)],0)*(G_(b[...,2]-b[...,1])<62)).astype(np.float32),np.ones((3,3))); X_=slice(1062,1192); Y_=slice(1300,1392); k=P([(1074,1306),(1168,1306),(1186,1330),(1186,1384),(1090,1388),(1070,1340)],5.)[Y_,X_][...,None]; src=b[Y_,slice(X_.start-104,X_.stop-104),:3]; b[Y_,X_,:3]=b[Y_,X_,:3]*(1-k)+src*k; lo=part('red_head_look'); lk=over(b,lo); b[...,:3]=bleed(b[...,:3],b[...,3]); lk[...,:3]=bleed(lk[...,:3],lk[...,3]); lk=gaze(lk,[(1164,996,12.5,6.4,8,1),(1209,1000,11,6.,-4,1)],(925,985,1046,1086,9,1095,1235))
    aL=cut(r,tight(r[...,3])*cv2.GaussianBlur(armL,(0,0),1.)); aR=cut(r,tight(r[...,3])*cv2.GaussianBlur(armR,(0,0),1.)*(1-P([(1186,1296),(1196,1296),(1197,1340),(1186,1340)],.8)))
    line2(aL,[(1078,1096),(1082,1150),(1086,1205),(1100,1236)],(44,38,120),4,.55); line2(aR,[(1199,1100),(1194,1160),(1190,1215),(1192,1290)],(44,38,120),4,.5)
    fist=cut(r,tight(r[...,3])*P([(1174,1352),(1196,1338),(1230,1344),(1242,1376),(1226,1410),(1193,1406),(1172,1390)],.8)); nr_=1-P([(1160,1345),(1190,1345),(1198,1368),(1212,1394),(1238,1388),(1244,1425),(1160,1425)],.8)*np.clip((G_(r[...,2]-r[...,1])-58)/14.,0,1); fist[...,3]*=nr_; aR[...,3]*=nr_          # no scrap of his coat on the fist
    bag=part('red_torso').copy(); bag[...,3]=bag[...,3]*P([(905,1220),(972,1220),(972,1318),(905,1318)],0); rest=over(over(bag,r),fl); rest[...,:3]=bleed(rest[...,:3],rest[...,3]); cL=[(1030,1088),(1012,1222),(1122,1302)]; cR=[(1228,1090),(1240,1232),(1206,1374)]; KR=Chain(cR,17)
    lk=mouth(lk,1163,1038,6.5,3.6,2); CR=cloth(part('red_torso'),1000,1078,1120,1210)
    def pose(n,rot=0,up=0,dx=0,hd=0,hy=0,tool_at=None,look=False,slide=0,side=(1,.6),k=1.,point=None):
        """tool_at=(x,y,th): where his left fist is and the direction of the tool there; None = it stays on the straw"""
        F=Field(); T=M(rot,1085,1440,dx,-up); Hd=M(hd,1160,1062,0,hy); w=lambda V:smooth((1520-V[:,1])/190.)[:,None]
        def body(V): h=smooth((1072-V[:,1])/42.)[:,None]; U=V*(1-h)+ap(Hd,V)*h; return V*(1-w(V))+ap(T,U)*w(V)
        base=np.array([1130.,1304.]); d0=math.degrees(math.atan2(1372-1304,1205-1130)); G=M(0) if tool_at is None else M(tool_at[2]-d0,base[0],base[1],tool_at[0]-base[0],tool_at[1]-base[1])
        gL=ap(G,np.array([1122.,1302.])); gR=ap(G,np.array([1206.,1374.])) if not slide else ap(G,spl(RL)[np.argmin(abs(np.r_[0,np.cumsum(np.hypot(*np.diff(spl(RL),axis=0).T))]-(135+slide)))])
        if point:          # his other hand shows us where: a whole new sleeve from behind his shoulder, one finger out
            S_=ap(T,(1204,1112)); di=np.hypot(*np.subtract(point,S_)); E_=elbow(S_,point,min(124,di*.53),min(118,di*.51),(.4,1)); ps,C_,f=SL.sleeve(S_,E_,point,(43,38,26),SL.RED,cap=0,round0=True,cloth=CR,seed=7,back=21,lines=60); w_=SL.drop(over(SL.wrist(SL.blank(),C_,f,point),SL.pointing(point,f,s=1.12)),ps[0],(2,4),.5); F.put(w_); F.put(SL.shade(ps[0],ap(T,(1222,1112)),46,.5,(30,14,70)))
        F.put(lk if look else b,body); S1=ap(T,cR[0]); E1=elbow(S1,gR,142*k,146*k,side); S0=ap(T,cL[0]); l1,l2=np.hypot(18,134),np.hypot(110,80); E0=elbow(S0,gL,l1,l2,(-1,.8)); e=lambda V:smooth(((V-cL[1])@(np.array([.42,.9]))*-1*0+((V-np.array(cL[1]))@np.array([.80,.60]))+26)/62.)[:,None]
        mu,mf=limb(cL[0],cL[1],S0,E0),limb(cL[1],cL[2],E0,gL)
        if tool_at is None and not rot: E1=np.array(cR[1])+[0,-up*.55]
        sh=lambda V,a,b,lo,hi:smooth(((V-np.array(a,float))@((np.subtract(b,a))/np.hypot(*np.subtract(b,a)))-lo)/(hi-lo))[:,None]
        def fR_(V): q=sh(V,cR[0],cR[1],-14,34); return ap(T,V)*(1-q)+KR(V,[S1,E1,gR])*q
        def fL_(V): q=sh(V,cL[0],cL[1],-6,74); return ap(T,V)*(1-q)+(ap(mu,V)*(1-e(V))+ap(mf,V)*e(V))*q
        if point: F.put(tool,(lambda V:ap(G,V)))
        else: F.put(aR,fR_); F.put(tool,(lambda V:ap(G,V))); F.put(fist,fR_)
        F.put(aL,fL_); F.out('red_'+n,D)          # the stick lies over the sleeve, the fist over the stick
    F=Field(); F.put(rest); F.out('red_rest',D)
    # round 2: he lifts the tool no higher than the painted arms can carry it: both fists stay on the shaft, the arms bend at the painted elbows, the beater comes up to his knee
    pose('hit',rot=6,up=-16,hd=5,hy=3,tool_at=(1132,1326,43))
    pose('lift1',rot=1,up=2,hd=1,tool_at=(1130,1270,40),k=.97)
    pose('lift2',rot=-2,up=9,hd=-1,tool_at=(1134,1216,34),k=.92,slide=8)
    pose('high',rot=-5,up=15,hd=-3,tool_at=(1132,1180,31),k=.86,slide=20)
    pose('high2',rot=-6.5,up=19,hd=-4,tool_at=(1130,1162,28.5),k=.85,slide=24)
    pose('down',rot=0,up=3,hd=2,tool_at=(1133,1250,37),k=.94,slide=6)
    pose('look1',rot=-2,up=6,hd=-3,look=True); pose('look2',rot=-4,up=11,hd=-10,hy=-3,look=True,point=(1362,1052)); pose('look3',rot=-6,up=15,hd=-17,hy=-6,look=True,point=(1366,930))
BP=dict(hF=[(1672,1012),(1700,1006),(1722,1020),(1726,1050),(1712,1062),(1700,1066),(1682,1046)],hN=[(1694,1072),(1712,1062),(1738,1078),(1740,1104),(1724,1124),(1706,1122),(1694,1100)],
 aF=[(1552,1092),(1604,1074),(1640,1056),(1668,1034),(1702,1072),(1640,1100),(1575,1108)],aN=[(1436,1080),(1472,1050),(1520,1078),(1570,1096),(1640,1090),(1698,1068),(1724,1130),(1704,1154),(1640,1176),(1570,1184),(1500,1176),(1448,1156)])
HAT=(1494,962)          # the crown of his hat, at the back
def warp(im,m): return cv2.warpAffine(im,np.float32(m[:2]),(Wd,H),flags=cv2.INTER_LINEAR)
def blue_all(D):
    r=raw('blue'); fl=raw('bflail'); tool=straight(blue_tool()); both=r.copy(); both[...,:3]=RAW; both[...,3]=np.maximum(r[...,3],fl[...,3])*(1-P([(1655,995),(1696,995),(1694,1010),(1684,1014),(1681,1025),(1674,1021),(1669,1012)],.6))*(1-P([(1700,1068),(1716,1066),(1732,1082),(1734,1070),(1712,1056),(1700,1060)],.6))          # no scrap of the old pole on the fists
    aN_,aF_=un(BP,('aN','hN')),un(BP,('aF','hF')); hole=cv2.GaussianBlur(cv2.dilate(np.clip(aN_+aF_,0,1),np.ones((9,9))),(0,0),1.2)
    b=over(part('blue_low'),part('blue_torso')); keep=r.copy(); keep[...,3]*=(1-hole)*(1-P([(1600,1040),(1668,1000),(1720,1000),(1720,1140),(1600,1140)],.6)); b=over(b,keep); b=over(b,part('blue_head')); lk=over(b,part('blue_head_look')); lo=P([(1609,1004),(1642,1000),(1644,1048),(1622,1066),(1600,1066),(1604,1040)],2.5); hc=np.clip((G_(b[...,2])-60)/40,0,1); b[...,:3]=b[...,:3]*(1-(lo*(b[...,3]>.2))[...,None]*(1-np.array([.62,.68,.74],np.float32))); b[...,3]*=1-P([(1632,1012),(1662,1026),(1662,1070),(1618,1070),(1630,1050)],1.)*(1-aF_); b[...,:3]=bleed(b[...,:3],b[...,3]); lk=gaze(b,[(1592,1020,9.5,5.4,-4,1)],(985,1012,1052,1078,4,1560,1640))
    HI=part('blue_head_look').copy(); HI[...,3]*=1-np.clip((G_(HI[...,0]-HI[...,2])-10)/20.,0,1)*(np.mgrid[0:H,0:Wd][0]>1035); HI[...,:3]=bleed(HI[...,:3],HI[...,3]); HI=mouth(gaze(HI,[(1592,1020,9.5,5.4,-4,1)],(985,1012,1052,1078,4,1560,1640)),1590,1057,5.4,3.4,-6)
    ha=cv2.dilate(part('blue_head')[...,3],np.ones((17,17))); k2=keep.copy(); k2[...,3]*=1-ha; nb=over(over(part('blue_low'),part('blue_torso')),k2); nb[...,3]*=1-P([(1596,1056),(1625,1056),(1625,1080),(1601,1080)],1.); nb[...,3]*=1-P([(1440,1010),(1500,1010),(1500,1030),(1474,1034),(1440,1040)],1.); nb[...,:3]=bleed(nb[...,:3],nb[...,3]); CL=cloth(part('blue_torso'),1452,1532,1112,1204)
    aN=cut(both,tight(both[...,3])*cv2.GaussianBlur(aN_,(0,0),1.)); aF=cut(both,tight(both[...,3])*cv2.GaussianBlur(aF_,(0,0),1.))
    aS=cut(aF,np.clip((1684-np.arange(Wd))/3.,0,1)[None]*np.ones((H,1),np.float32))          # the far sleeve without the fist
    line2(aN,[(1450,1158),(1500,1178),(1570,1185),(1640,1177),(1700,1154)],(74,30,10),4,.5); line2(aN,[(1476,1052),(1520,1079),(1570,1097),(1640,1091),(1694,1070)],(74,30,10),3,.4)
    rest=over(r,fl); rest[...,:3]=bleed(rest[...,:3],rest[...,3]); cN=[(1474,1108),(1600,1132),(1716,1100)]; cF=[(1566,1098),(1640,1074),(1697,1038)]; KN,KF=Chain(cN,24),Chain(cF,16); Ls=spl(BS); sl=np.r_[0,np.cumsum(np.hypot(*np.diff(Ls,axis=0).T))]
    def pose(n,lean=0,up=0,dx=0,hd=0,hy=0,tool_at=None,look=False,side=(-.2,1),fs=(1,.1),far_l=(116,112),gap=0,slip=0,hat=None,far=True):
        F=Field(); T=M(lean,1462,1290,dx,-up); Hd=M(hd,1545,1066,0,hy); w=lambda V:smooth((1470-V[:,1])/230.)[:,None]
        def body(V): h=smooth((1078-V[:,1])/40.)[:,None]; U=V*(1-h)+ap(Hd,V)*h; return V*(1-w(V))+ap(T,U)*w(V)
        s0=np.interp(1092,Ls[:,1],sl)+slip; k0=int(np.argmin(abs(sl-s0))); base=Ls[k0] if slip else np.array([1716.,1092.]); k1=int(np.argmin(abs(sl-s0+58))); d0=math.degrees(math.atan2(*(Ls[k1]-base)[::-1])); G=M(0) if tool_at is None else M(tool_at[2]-d0,base[0],base[1],tool_at[0]-base[0],tool_at[1]-base[1])
        gN=ap(G,base); gF=ap(G,Ls[np.argmin(abs(sl-(np.interp(1038,Ls[:,1],sl)-gap+slip)))])
        SN,SF=ap(T,cN[0]),ap(T,cF[0]); EN=elbow(SN,gN,128,121,side)
        if far:          # the far arm new and whole, from behind his breast to the fist
            sd=ap(G,Ls[min(len(Ls)-1,np.argmin(abs(sl-s0))+4)])-ap(G,Ls[max(0,np.argmin(abs(sl-s0))-4)]); SF=ap(T,(1578,1122)); EF=elbow(SF,gF,far_l[0],far_l[1],fs); ps,C_,f=SL.sleeve(SF,EF,gF,(39,36,25),cap=0,round0=True,cloth=CL,seed=11,back=19); pa,fi=SL.grip(gF,sd,f,s=1.05); w_=SL.wrist(SL.blank(),C_,f,gF); w_=SL.drop(over(w_,pa),ps[-1],(2,5),.55); far_=over(w_,ps[-1]); far_=SL.shade(far_,ap(T,(1560,1130)),62); F.put(far_,sh=.94)
        if look:
            Hq=T@Hd; F.put(nb,lambda V:V*(1-w(V))+ap(T,V)*w(V)); nk=SL.paintcap(SL.blank(),[ap(T,(1562,1070)),ap(Hq,(1568,1040))],(23,23),5,-.75,.5,P=dict(SL.SKIN,base=(118,140,168),dark=(58,72,98))); hh=warp(HI,Hq); F.put(SL.drop(nk,hh,(2,9),.6,5.,(22,26,44))); F.put(HI,lambda V:ap(Hq,V))
        else: F.put(b,body)
        if not far: EF=elbow(SF,gF,78,68,side) if np.hypot(*(gF-SF))<146 else (SF+gF)/2; F.put(aF,lambda V:KF(V,[SF,EF,gF]),sh=.9)
        tl=tool
        if slip: dd=((np.stack(np.meshgrid(np.arange(Wd),np.arange(H)),-1)[1080:1240,1690:1850]-base)@((Ls[min(len(Ls)-1,k0+6)]-Ls[max(0,k0-6)])/np.hypot(*(Ls[min(len(Ls)-1,k0+6)]-Ls[max(0,k0-6)])))); tl=tool.copy(); tl[1080:1240,1690:1850,3]*=np.clip((14-dd)/2,0,1)          # the end of the stick does not come out behind his fist
        F.put(tl,(lambda V:ap(G,V))); F.put(fi) if far else F.put(cut(aF,un(BP,('hF',))),lambda V:KF(V,[SF,EF,gF]))
        if hat:          # the near hand holds his hat, the far one keeps the tool
            hq=T@Hd; gN=ap(hq,np.array(hat,float)); EN=elbow(SN,gN,118,112,(-1,-.1)); ps,C_,f=SL.sleeve(SN,EN,gN,(43,39,26),cap=30,cloth=CL,seed=3,sharp=True,back=26); hv=ap(hq,np.array(hat,float)+[10,-2.])-gN; w_=over(SL.wrist(SL.blank(),C_,f,gN),SL.flathand(gN,hv,s=1.1)); F.put(ps[0]); F.put(SL.drop(w_,ps[1],(3,4),.5)); F.put(ps[1])
        else: F.put(aN,lambda V:KN(V,[SN,EN,gN]))
        F.out('blue_'+n,D)
    pose('high',tool_at=(1716,1092,math.degrees(math.atan2(*(Ls[np.argmin(abs(sl-np.interp(1092,Ls[:,1],sl)+58))]-np.array([1716.,1092.]))[::-1]))),far=False)
    pose('high2',lean=-3,up=5,hd=-3,tool_at=(1704,1078,-116),far=False)
    pose('up',lean=-7,up=16,hd=-7,tool_at=(1684,1046,-122),side=(.2,1),far=False)
    pose('down',lean=9,up=-2,hd=5,tool_at=(1722,1190,-28),fs=(.2,1),far_l=(100,96))
    pose('hit',lean=17,up=-12,hd=9,tool_at=(1672,1312,58),slip=1,gap=44); pose('hitH',lean=25,up=-24,hd=13,tool_at=(1680,1346,57),slip=1,gap=44); pose('rest',lean=15,up=-9,hd=8,tool_at=(1670,1302,59),slip=1,gap=44)
    pose('lift1',lean=10,up=-4,hd=5,tool_at=(1690,1244,36),slip=1,gap=36); pose('lift2',lean=4,up=0,hd=2,tool_at=(1712,1150,-56),fs=(.2,1),far_l=(96,92))
    pose('look1',lean=8,up=-3,hd=-4,hy=-8,look=True,tool_at=(1662,1276,58),slip=40,gap=40); pose('look2',lean=0,up=4,hd=-16,hy=-12,look=True,tool_at=(1668,1240,66),slip=70,gap=36,hat=HAT); pose('look3',lean=-6,up=9,hd=-23,hy=-16,look=True,tool_at=(1660,1226,70),slip=84,gap=34,hat=HAT)
def sheet(D,f,sel=None,sc=.42,k=6):
    E=[]
    for n in D:
        if sel and n not in sel: continue
        x,y,w,h=D[n]; a=cv2.imread(OUT+n+'.png',-1).astype(np.float32); X0=860 if n[0]=='r' else 1250; c=np.full((1340,1160,3),(150,165,175),np.float32); ox,oy=x-X0+150,y-740+150; h2,w2=min(h,1340-oy),min(w,1160-ox); al=a[:h2,:w2,3:]/255; c[oy:oy+h2,ox:ox+w2]=c[oy:oy+h2,ox:ox+w2]*(1-al)+a[:h2,:w2,:3]*al; c=c[100:1240,100:1060].astype(np.uint8).copy(); cv2.putText(c,n,(8,34),0,1.1,(0,0,160),2); E.append(cv2.resize(c,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA))
    E+=[np.zeros_like(E[0])]*(-len(E)%k); cv2.imwrite(f,np.vstack([np.hstack(E[i:i+k]) for i in range(0,len(E),k)]))
if __name__=='__main__':          # men.py [red|blue ...] [sheet.jpg [names]]
    A=sys.argv[1:]; D=json.load(open(C+'men.json')) if os.path.exists(C+'men.json') else {}
    if 'red' in A or not A: red_all(D)
    if 'blue' in A or not A: blue_all(D)
    json.dump(D,open(C+'men.json','w')); f=[a for a in A if a.endswith('.jpg')]; q=[a for a in A if '_' in a and not a.endswith('.jpg')]
    if f: sheet(D,f[0],q or None,.42 if not q else .75,6 if not q else 3)
