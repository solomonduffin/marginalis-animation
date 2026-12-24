"""Sky of three grounds, cloud ribbons, throne, halo, the robe that pours, the stretcher."""
from lib import *
from bake_wood import plank,Cv
import sys
def stretcher():
    from PIL import Image
    off=dict(st_blue=[2606,805],st_black=[3520,867],st_cloth=None,st_mid=[2595,1259],st_green=[2296,1231],st_yellow=None); import json
    X0,Y0=2280,800; S=Image.new('RGBA',(1950,1760),(0,0,0,0)); D=lambda x,y:(2380+(x-1622)*3.896,780+y*3.896)
    for n,o in off.items():
        im=Image.open(C+n+'.png').convert('RGBA')
        if n=='st_cloth': o=[round(v) for v in D(1682,176)]
        if n=='st_yellow': o=YO
        S.alpha_composite(im,(max(0,int(o[0]-X0)),max(0,int(o[1]-Y0))))
    b=S.getbbox(); S=S.crop(b); S=S.resize((int(S.width*.62),int(S.height*.62)),Image.LANCZOS); S.save(C+'stretcher.png'); print('stretcher',S.size)
RA='heavenhell/getty_ms101_rebel_angels_gold.jpg'
def ribbon():
    """the nebuly cloud band of the rebel angels, pulled straight"""
    q=np.array([(52,60),(80,150),(140,214),(230,270),(330,312),(420,337),(520,348),(640,350),(760,346),(880,336),(1000,308),(1100,262),(1190,214),(1246,165)],float)*2.0+np.array([380,2380]); d=np.concatenate([[0],np.cumsum(np.hypot(*(q[1:]-q[:-1]).T))]); L=int(d[-1]); u=np.arange(L); from numpy import interp as I
    x,y=blur(I(u,d,q[:,0])[None].astype(np.float32),50)[0],blur(I(u,d,q[:,1])[None].astype(np.float32),50)[0]; tx,ty=np.gradient(x),np.gradient(y); n=np.hypot(tx,ty); nx,ny=-ty/n,tx/n; v=np.arange(-130,112)[:,None]; im=cv2.remap(src(RA),(x+v*nx).astype(np.float32),(y+v*ny).astype(np.float32),cv2.INTER_CUBIC).copy()
    k=im.shape[1]/1900.; X=np.arange(im.shape[1])/k; top=np.interp(X,[0,428,432,512,516,936,940,1080,1280,1440,1600,1770,1900],[0,0,17,17,0,0,17,21,23,29,35,40,40])*k     # feet of angels and an ink line lie across the top: paint them blue
    m=blur((np.arange(im.shape[0])[:,None]<top[None]).astype(np.float32),1.5)[...,None]; b=np.median(im[int(.30*im.shape[0]):int(.40*im.shape[0]),int(700*k):int(716*k)],(0,1)); im=im*(1-m)+b*(.92+.16*noise(im.shape[0],im.shape[1],9,9,5)[...,None])*m
    return im[:,int(258*k):int(1774*k)].astype(np.float32)
def bank(rib,w,rows,seed,pal,f,sc=.62,fill=260):
    """a bank of cloud: rows of nebuly ribbon, each lower one nearer. Everything above the white line of the top row is cut away along that line."""
    r=np.random.RandomState(seed); rh=int(rib.shape[0]*sc); st=int(rh*.50); H=rh+st*(rows-1)+fill; c=np.zeros((H,w,3),np.float32); a=np.zeros((H,w),np.float32); R0=cv2.resize(rib,(int(rib.shape[1]*sc),rh),interpolation=cv2.INTER_AREA)
    for k in range(rows):
        t=[];tw=0
        while tw<w+R0.shape[1]: z=R0[:,::-1] if r.rand()<.5 else R0; o=0 if t else r.randint(0,z.shape[1]//2); t.append(z[:,o:]); tw+=t[-1].shape[1]
        S=t[0]
        for z in t[1:]: n=50; ww=np.linspace(0,1,n)[None,:,None]; S=np.concatenate([S[:,:-n],S[:,-n:]*(1-ww)+z[:,:n]*ww,z[:,n:]],1)
        S=S[:,:w]; l=S@np.array([.3,.59,.11],np.float32); wall=(l>.60).astype(np.uint8); wall=cv2.morphologyEx(wall,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); wall[:int(rh*.06)]=0; wall[int(rh*.62):]=1; fm=np.zeros((rh+2,w+2),np.uint8); fm[1:-1,1:-1]=wall; z=wall.copy()
        for x in range(0,w,8):
            if fm[1,x+1]==0: cv2.floodFill(z,fm,(x,0),2)
        op=(z==2).astype(np.uint8); op=cv2.morphologyEx(op,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n_,lb,st_,_c=cv2.connectedComponentsWithStats(1-op); op=np.where(np.isin(lb,[q_ for q_ in range(1,n_) if st_[q_,4]<2500]),1,op).astype(np.uint8); m=ss(.35,.65,1-blur(op.astype(np.float32),1.3)); body=pal(S,1.); wash=pal(np.repeat(np.repeat(np.array([[[.26,.42,.56]]],np.float32),H,0),w,1)*(.75+.55*fbm(H,w,90,seed+k,4)[...,None]),1.)
        y0=k*st; q=np.clip((np.arange(rh)[:,None]-rh*(.34+.36*fbm(rh,w,120,seed+60+k,3)))/(rh*.22),0,1)[...,None]; body=body*(1-q)+wash[y0:y0+rh]*q; sh=np.roll(m,-10,0)*(1-m); c[y0:y0+rh]*=(1-.35*blur(np.clip(m,0,1),8)*(1-m))[...,None]
        c[y0:y0+rh]=c[y0:y0+rh]*(1-m[...,None])+body*m[...,None]; a[y0:y0+rh]=np.maximum(a[y0:y0+rh],m); c[y0+rh:]=wash[y0+rh:]; a[y0+rh:]=1; e=np.abs(cv2.Sobel(m,cv2.CV_32F,1,0))+np.abs(cv2.Sobel(m,cv2.CV_32F,0,1)); c[y0:y0+rh]*=(1-.55*np.clip(blur(e,.8),0,1))[...,None]
    v=np.arange(H)[:,None]/H; a=a*ss(1.,.55,v+.10*(fbm(H,w,160,seed+40,3)-.5)); wr(f,c,a)
def blue(S,k): return np.clip(S*np.array((1.02,1.03,1.03))+.05*k,0,1)
def red(S,k): b=S[...,2:3]-S[...,0:1]; l=S.mean(-1,keepdims=True); u=ss(.02,.30,b); w=np.array((1.,.80,.60))*np.clip(l*1.28,0,1); d=np.array((.56,.10,.07))*np.clip(.35+l*1.7,0,1.35); return np.clip(d*u+w*(1-u),0,1)
def gold(S,k): b=S[...,2:3]-S[...,0:1]; l=S.mean(-1,keepdims=True); u=ss(.02,.30,b); w=np.array((1.,.86,.56))*np.clip(l*1.30,0,1); d=np.array((.70,.24,.08))*np.clip(.35+l*1.7,0,1.35); return np.clip(d*u+w*(1-u),0,1)
def goldtex(h,w,seed):
    ps=[crop('book/gold_worn_luke.jpg',*b) for b in ((100,1250,560,1950),(1150,250,1650,560),(110,1600,560,1940))]; ps=[cv2.resize(p[:310,:400],(400,310)) for p in ps]; t=quilt(h,w,ps,seed); lo=blur(t,90); return np.clip(t/lo*np.array((.86,.635,.235)),0,1)
def sky():
    W,H=2100,2760; Y=np.arange(H)[:,None]*1.; yy=lambda s:H-540-s*-1.  # world y=540 is the bottom row
    row=lambda y:int(y+540+0*H) # helper below
    top=-(H-540); Yw=(np.arange(H)+top)[:,None].astype(np.float32)          # world sky-y of every row
    sk=cv2.cvtColor(cv2.imread('assets/plates/s02/sky2.png'),cv2.COLOR_BGR2RGB).astype(np.float32)/255; sk=cv2.resize(sk,(2760,440),interpolation=cv2.INTER_AREA)[:,330:330+W]
    pb=[cv2.resize(crop('architecture/babel_getty_ms33.jpg',*b),(170,170)) for b in ((2940,790,3090,940),(2940,960,3090,1110),(2930,1130,3080,1280),(965,730,1115,880),(2920,1460,3010,1550),(2900,1700,2990,1790))]; ub=quilt(H,W,pb,5); lo=blur(ub,60); ub=np.clip(ub/lo*np.array((.115,.275,.545)),0,1)*(.86+.28*fbm(H,W,500,3,4)[...,None])
    o=ub.copy(); y0=-350-top; m=ss(20,230,np.arange(440)[:,None]+90*(fbm(440,W,240,9,4)-.5))[...,None]; sk2=sk; o[y0:y0+440]=o[y0:y0+440]*(1-m)+sk2*m; o[y0+440:]=np.array((.80,.87,.90))*(.94+.10*fbm(H-y0-440,W,300,12,3,.2)[...,None])
    # crimson ground with gold rinceaux, as in the Wenceslas Bible
    g=goldtex(H,W,3); rd=np.array((.475,.062,.055))*(.80+.42*fbm(H,W,420,21,4)[...,None])*(1+.10*(fbm(H,W,9,23,2)[...,None]-.5)); 
    A=np.zeros((H,W),np.float32); t=np.linspace(0,1,60); r=np.random.RandomState(8); P2=205; RW_=176
    def leaf(m,x,y,a,s,w=3.):
        for d in(-1.05,-.35,.35,1.05): stroke(m,[(x,y),(x+s*.6*math.cos(a+d*.8),y+s*.6*math.sin(a+d*.8)),(x+s*math.cos(a+d*1.2),y+s*math.sin(a+d*1.2))],w,int(x*7+y+d*10)%9999,.5)
    for j in range(-1,int(H/RW_)+1):
        cy=j*RW_+80; 
        if not(-2300<top+cy<-650): continue
        ph=(j%2)*P2; xs=np.arange(-P2,W+2*P2,16.); stroke(A,[(x,cy-56*math.sin(math.pi*(x-ph)/P2)) for x in xs],4.2,j*13+7,.8)
        for i in range(-2,int(W/P2)+3):
            up=(i%2==0); xc=ph+(i+.5)*P2; yc=cy+(26 if up else -26); dr=-1 if up else 1; R0=84+r.uniform(-4,4); an=[math.pi+dr*q*8.4 for q in t]; rr=[R0*(1-q*.88) for q in t]; p=[(xc+u*math.cos(v),yc+u*math.sin(v)) for u,v in zip(rr,an)]; stroke(A,p,3.6,i*77+j,.7)
            for q in (5,11,17,23,30,38,46): x,y=p[q]; oa=math.atan2(y-yc,x-xc); leaf(A,x,y,oa+dr*.9,17-q*.14)
            leaf(A,p[59][0],p[59][1],an[59]+dr*1.5,20,4.); x=xc; y=cy-56*(1 if up else -1); leaf(A,x+30,y,(-1.1 if up else 1.1),24)
    vine=np.clip(A*(.55+.75*fbm(H,W,60,44,3)),0,1)*.80; red_=rd*(1-vine[...,None])+g*1.05*vine[...,None]; ed=ss(.55,1.3,blur(A,3.))*0
    mb=ss(26,-26,Yw+930+60*(fbm(H,W,260,31,3)-.5)); o=o*(1-mb[...,None])+red_*mb[...,None]
    # gold, entered through a ragged flaming edge as in the Virgin in glory
    X=np.arange(W)[None]; fl=1510+95*np.abs(((X/118.+.25*np.sin(X/210.))%1)-.5)*2*(.6+.8*noise(1,W,118,118,4)[:1])+34*np.abs(((X/37.)%1)-.5)*2+60*np.sin(X/330.); 
    mg=ss(1.2,-1.2,Yw+fl); gl=g*(.90+.24*fbm(H,W,600,61,3)[...,None])
    # punched dots and rays in the leaf
    rr=np.zeros((H,W),np.float32); cx0,cy0=W/2,-1790-top
    for q in range(64): a=2*math.pi*q/64; stroke(rr,[(cx0+430*math.cos(a),cy0+430*math.sin(a)),(cx0+1500*math.cos(a),cy0+1500*math.sin(a))],2.4,q,.8)
    for R0 in (420,): 
        for q in range(150): a=2*math.pi*q/150; cv2.circle(rr,(int(cx0+R0*math.cos(a)),int(cy0+R0*math.sin(a))),4,1.,-1,cv2.LINE_AA)
    gl=gl*(1-.30*rr[...,None])+.20*np.roll(np.roll(rr,2,0),2,1)[...,None]*np.array((1,.85,.5)); halo=np.exp(-((Yw+fl)/26.)**2)*(1-mg); o=o*(1-.45*halo[...,None]); o=o*(1-mg[...,None])+gl*mg[...,None]; ln=np.exp(-((Yw+fl)/2.4)**2); o=o*(1-.8*ln[...,None])+np.array((.25,.05,.03))*.8*ln[...,None]
    wr(PL+'sky.jpg',o)
TH='fool/throne_frondenberg_coronation.jpg'
def throne():
    im=src(TH); q=lambda pts:[(400+(x-1288)*1.638,y*1.647) for x,y in pts]; cx=1234; y1=1640; H,W=y1,2*1290
    def side(pts,mirror):
        m=polym(im.shape[0],im.shape[1],q(pts),.9)[:y1]; I=im[:y1]*m[...,None]; o=np.zeros((H,W//2,3),np.float32); a=np.zeros((H,W//2),np.float32)
        if mirror: x0=max(0,cx-W//2); o[:,W//2-(cx-x0):]=I[:,x0:cx]; a[:,W//2-(cx-x0):]=m[:,x0:cx]; return o,a     # left half as it is
        n=min(im.shape[1]-cx,W//2); o[:,:n]=I[:,cx:cx+n]; a[:,:n]=m[:,cx:cx+n]; return o[:,::-1],a[:,::-1]            # right half turned over
    cL=side([(1420,456),(1395,330),(1345,290),(1340,120),(1400,98),(1490,55),(1500,42),(1560,40),(1580,48),(1800,48),(1800,456)],True); wR=side([(2150,470),(2195,300),(2310,225),(2440,226),(2532,232),(2536,300),(2532,480),(2510,532),(2488,480),(2440,440),(2370,450),(2335,520),(2322,700),(2318,960),(2214,960),(2205,700)],False)
    cu=np.tile(crop(TH,950,760,1220,1000),(1,1,1)); cu=np.concatenate([cu,cu[:,::-1]],1); cu=np.concatenate([cu,cu[::-1]],0); cur=np.tile(cu,(4,4,1))[:H,:W//2]*np.array((1.15,.42,.34)); yy=np.arange(H)[:,None]; xx=np.arange(W//2)[None]; mc=(ss(690,700,yy)*ss(620,626,xx)*ss(1600,1500,yy)).astype(np.float32); L=cur*mc[...,None]; A=mc.copy()
    for o,a in (wR,cL): L=L*(1-a[...,None])+o; A=np.maximum(A,a)
    L=np.concatenate([L,L[:,::-1]],1); A=np.concatenate([A,A[:,::-1]],1); L=L/np.maximum(A,1e-3)[...,None]; l=L.mean(-1,keepdims=True); L=np.clip((L-.03)*np.array((1.32,1.22,1.12)),0,1); L[:,W//2+0:]*=.86; s=.62; L=cv2.resize(L,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); A=cv2.resize(A,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); wr(C+'throne.png',L,A)
def halo():
    n=1200; c=n/2; y,x=np.mgrid[0:n,0:n].astype(np.float32); x-=c; y-=c; R=np.hypot(x,y); T=np.arctan2(y,x); N=26; ph=(T/(2*np.pi)*N)%1.; Rt=470+104*(ph**1.15); g=goldtex(n,n,12); m=ss(1.4,-1.4,R-Rt*1.)
    ang=T*1.; brush=.90+.16*np.cos(T*2-1.1)+.10*np.cos(T*5+.4); L=g*brush[...,None]*1.06
    def ring(r,w): return np.exp(-((R-r)/w)**2)
    red=np.array((.50,.055,.045)); rd=ss(4,-4,np.abs(R-392)-24); L=L*(1-rd[...,None])+red*(.8+.4*fbm(n,n,60,5,3)[...,None])*rd[...,None]
    dots=np.zeros((n,n),np.float32)
    for r0,k,s in ((392,60,8),(330,72,5),(446,96,5)):
        for i in range(k): a=2*math.pi*i/k; cv2.circle(dots,(int(c+r0*math.cos(a)),int(c+r0*math.sin(a))),s,1.,-1,cv2.LINE_AA)
    db=blur(dots,1.); L=L*(1-.55*np.roll(db,-2,0)[...,None])+db[...,None]*np.array((1.,.80,.36))*.62
    for r0 in (366,418,300,470-6): L*=(1-.75*ring(r0,2.2))[...,None]
    for i in range(N*2): a=2*math.pi*(i+.5)/(N*2); z=np.zeros((n,n),np.float32); 
    ray=(np.abs(((T/(2*np.pi)*N*2)%1)-.5)<.03)*(R<296)*(R>120); L*=(1-.35*blur(ray.astype(np.float32),.8))[...,None]
    ed=np.exp(-((R-Rt)/5.)**2)+np.exp(-((np.minimum(ph,1-ph)*2*np.pi/N*R)/4.5)**2)*(R>470)*(R<578); L=L*(1-np.clip(ed,0,1)*.88)[...,None]+np.array((.10,.03,.02))*(np.clip(ed,0,1)*.88)[...,None]; wr(C+'halo.png',L,m)
RB='assets/cut/fool/motley/robe.png'
def robe():
    k=1.4; W,H=980,1620; w,h=int(W*k),int(H*k); im=rgba(RB)[...,:3]; body=im[470:1400,225:830].copy(); bh,bw=body.shape[:2]; X=(np.arange(w)/k-W/2)[None]; Y=(np.arange(h)/k)[:,None]
    # width of the stream: lap, waist over the edge of the dais, spreading as it falls
    hw=np.interp(Y[:,0],[0,60,150,260,600,1100,1500,1620],[250,318,322,300,292,320,372,392]); hw=blur(hw[None].astype(np.float32),50)[0][:,None]; u=X/hw            # -1..1
    r=np.random.RandomState(3); mid=.10*np.sin(Y/260.+.6)+.05*np.sin(Y/97.); U=(u+mid*(1-u*u))
    fx=(U*.5+.5)*1.72*bw; sx=np.abs((fx+bw*.15)%(2*bw)-bw); sx=np.clip(sx,1,bw-2)
    def smp(phase): vy=(Y/k*1.02*1.0*k/1.25+phase); vy=np.abs(vy%(2*bh)-bh); return cv2.remap(body,(sx+0*Y).astype(np.float32),np.clip(vy+0*X,1,bh-2).astype(np.float32),cv2.INTER_LINEAR)
    a_,b_=smp(200),smp(200+bh); ww=.5-.5*np.cos(np.pi*((Y/1.25+200)%(bh))/bh*2); im1=a_*ww[...,None]+b_*(1-ww[...,None]) ; im1=im1.astype(np.float32)
    fold=np.zeros((h,w),np.float32); lit=np.zeros((h,w),np.float32)
    for i in range(15):
        c0=-.93+1.86*(i+.5)/15+r.uniform(-.03,.03); y0=r.choice([0,0,120,300,520]); y1=r.uniform(900,1620) if y0<200 else 1620; ys=np.arange(y0,y1,24.); hh=np.interp(ys,Y[:,0],hw[:,0]); md=.10*np.sin(ys/260.+.6)+.05*np.sin(ys/97.); x=(c0-md*(1-c0*c0))*hh; p=[((xx+W/2)*k,yy*k) for xx,yy in zip(x,ys)]; stroke(fold,p,r.uniform(6,13),i,3); stroke(lit,[(a+15,b) for a,b in p],r.uniform(9,16),i+99,4)
    im1=im1*(1-.40*blur(fold,2.2))[...,None]+blur(lit,6)[...,None]*np.array((.20,.05,.03)); im1*=(1-.42*np.abs(u)**5)[...,None]; im1*=(.80+.34*fbm(h,w,420,8,3)[...,None])
    # breaks where it goes over the edge of the dais
    im1*=(1-.50*np.exp(-((Y-268-30*np.cos(u*2.))/26.)**2)+.16*np.exp(-((Y-215-30*np.cos(u*2.))/30.)**2))[...,None]; im1*=(1-.42*np.exp(-(Y/30.)**2))[...,None]
    # ermine down both sides and along the hem
    er=np.array((.88,.81,.68))*(.86+.24*fbm(h,w,40,6,3)[...,None]); tr=np.zeros((h,w),np.float32); hairs=fbm(h,w,5,14,2,5.); er*=(1-.22*ss(.55,.8,hairs))[...,None]
    hem=1500+34*np.sin(u*9.)+16*np.sin(u*21+1); hb=hem-120+10*np.sin(u*13); side=ss(-1.5,1.5,np.abs(X)-(hw-44-4*np.sin(Y/33.)))*ss(50,66,Y); bot=ss(-1.5,1.5,Y-hb); m=np.maximum(side,bot)
    sp=np.zeros((h,w),np.float32)
    for q in range(240):
        if q<150: yy=r.uniform(70,1390); s=r.choice([-1,1]); xx=s*(float(np.interp(yy,Y[:,0],hw[:,0]))-r.uniform(10,34))
        else: xx=r.uniform(-360,360); yy=1500+34*np.sin(xx/372*9.)+16*np.sin(xx/372*21+1)-r.uniform(24,100)
        x0,y0=(xx+W/2)*k,yy*k; cv2.ellipse(sp,(int(x0),int(y0)),(5,9),r.uniform(-20,20),0,360,1.,-1,cv2.LINE_AA); cv2.ellipse(sp,(int(x0),int(y0-7)),(2,8),0,0,360,.8,-1,cv2.LINE_AA)
    er=er*(1-.88*sp[...,None])+np.array((.10,.07,.05))*.88*sp[...,None]; er*=(1-.35*np.exp(-((np.abs(X)-hw)/9.)**2))[...,None]
    im1=im1*(1-m[...,None])+er*m[...,None]; bd=np.exp(-((np.abs(X)-(hw-44-4*np.sin(Y/33.)))/2.6)**2)*(Y>58)*(Y<hb)+np.exp(-((Y-hb)/2.8)**2)*(np.abs(X)<hw); im1*=(1-.72*np.clip(bd,0,1))[...,None]
    lap=0+46*(1-np.exp(-((np.abs(u)-.52)/.30)**2)); A=ss(1.2,-1.2,np.abs(X)-hw)*ss(-1.2,1.2,Y-lap)*ss(1.4,-1.4,Y-hem); ed=np.exp(-((np.abs(X)-hw)/2.6)**2)+np.exp(-((Y-hem)/2.8)**2)+np.exp(-((Y-lap)/3.)**2); im1*=(1-.8*np.clip(ed,0,1))[...,None]; wr(C+'robe.png',im1,A)
if __name__=='__main__':
    YO=[3254,1101]; todo=sys.argv[1:] or ['stretcher','sky','bank','throne','halo','robe']
    if 'stretcher' in todo: stretcher()
    if 'bank' in todo: R=ribbon(); wr(PL+'_rib.jpg',R); bank(R,2300,3,1,blue,PL+'bank_blue.png'); bank(R,2300,3,5,red,PL+'bank_red.png'); bank(R,2300,3,9,gold,PL+'bank_gold.png')
    if 'throne' in todo: throne()
    if 'halo' in todo: halo()
    if 'robe' in todo: robe()
    if 'sky' in todo: sky()
