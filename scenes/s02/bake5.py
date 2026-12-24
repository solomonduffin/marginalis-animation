"""second pass on the valley: every plane ends in a painted outline. Run after bake1..4 and patch4.json"""
from bakelib import *
P='assets/plates/s02/'; K='assets/cut/s02/'; SP=sys.argv[1]; rs=np.random.RandomState(8); W=set(sys.argv[2:])
on=lambda n: not W or n in W
def curve(w,pts,rough=0,per=60,seed=1):
    r=np.random.RandomState(seed); x,y=zip(*pts); f=np.interp(np.arange(w),x,y); f=cv2.GaussianBlur(f[None].astype(np.float32),(0,0),40)[0] if w>400 else f; n=cv2.resize(r.normal(0,1,(1,max(3,w//per))).astype(np.float32),(w,1),interpolation=cv2.INTER_CUBIC)[0]; return f+n*rough
def tufts(w,h,top,amp=9,seed=2):
    """alpha of a grassy edge: ragged little blades along the line 'top'"""
    r=np.random.RandomState(seed); e=cv2.GaussianBlur(r.rand(1,w).astype(np.float32),(0,0),1.1)[0]; e=(e-e.min())/np.ptp(e); e2=cv2.resize(r.rand(1,w//9).astype(np.float32),(w,1),interpolation=cv2.INTER_LINEAR)[0]; t=top-amp*(e**2*1.2+e2*.9); return np.clip((np.arange(h)[:,None]-t[None])/1.6+.5,0,1)
def shift(a,d):
    """move every column down by d(x) pixels"""
    h,w=a.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); return cv2.remap(a,X,Y-d[None].astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
if on('sky'):
    a=src(P+'sky.png')[...,:3]; h,w=a.shape[:2]; l1=cv2.GaussianBlur(a,(0,0),9); l2=cv2.GaussianBlur(a,(0,0),150); rowm=cv2.GaussianBlur(a.mean(1,keepdims=True),(1,0),sigmaX=1,sigmaY=30); o=rowm+(l2-rowm)*.55+(l1-l2)*.42+(a-l1)*.8
    y=np.arange(h)[:,None,None]/h; o=grade(np.dstack([o,np.full((h,w),255)]),(1,1,1),.94)[...,:3]; k=np.clip((y-.28)/.60,0,1)**1.35*.93; n=cv2.resize(rs.normal(0,1,(9,30)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)[...,None]; k=np.clip(k+n*.05*np.sin(np.pi*np.clip(y,0,1)),0,.95); o=o*(1-k)+(np.array([250,247,236])+(o-cv2.GaussianBlur(o,(0,0),25))*.6)*k; save(P+'sky2.png',np.clip(o,0,255))
if on('hedge'):
    a=src(P+'hedge_c.png'); h,w=a.shape[:2]; m=a[...,3]/255; m*=1-poly(a.shape,[[2330,-10],[2760,-10],[2760,352],[2560,300],[2420,262],[2350,235]],5); a[:,:14,:3]=a[:,14:28,:3]; save(P+'hedge2.png',grade(a,(1.03,1.03,.95),1.12,1.08,4),m)
if on('field'):
    f=src(P+'field.png',(0,0,1650,512)); hb=src(P+'hedge_c.png'); H=560; w=2100; f=cv2.resize(f,(w,H),interpolation=cv2.INTER_CUBIC); f=f[...,:3]; ref=hb[600:800,700:1900,:3].reshape(-1,3); f=f-f.reshape(-1,3).mean(0)+ref.mean(0)*np.array([1.00,.99,1.02]); yy=np.arange(H)[:,None]
    X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(H,dtype=np.float32)); per=9+Y*.085; ph=(Y+cv2.resize(rs.normal(0,1,(4,14)).astype(np.float32),(w,H),interpolation=cv2.INTER_CUBIC)*7)/per; ph=np.cumsum(1/per,0)+cv2.resize(rs.normal(0,1,(2,7)).astype(np.float32),(w,H),interpolation=cv2.INTER_CUBIC)*.30+np.linspace(-1,1,w)[None]**2*1.6; fr=np.sin(ph*2*np.pi); fr=np.sign(fr)*np.abs(fr)**.6; brk=cv2.resize(rs.rand(H//5,w//46).astype(np.float32),(w,H),interpolation=cv2.INTER_CUBIC); f=f*(1+(fr*.085*(.25+1.3*brk))[...,None])+np.maximum(fr,0)[...,None]*brk[...,None]*np.array([10,6,2])
    top=curve(w,[(0,26),(700,18),(1500,22),(1850,40),(w,120)],2.5,40,3); m=np.clip((yy-top[None])/16,0,1); save(P+'field2.png',np.clip(f,0,255),m)
if on('meadow'):
    a=src(P+'meadow.png')[...,:3]; h,w=a.shape[:2]; top0=0; pad=200; a=cv2.copyMakeBorder(a[90:],pad,0,0,0,cv2.BORDER_REFLECT_101); h=a.shape[0]
    top=curve(w,[(0,560),(150,450),(420,270),(760,170),(1150,130),(1700,165),(2300,120),(2900,150),(3400,110),(4200,140),(w,120)],7,90,5); a=shift(a,(top-top.mean())*.6); yy=np.arange(h)[:,None]; lit=np.exp(-np.clip(yy-top[None],0,999)/34)[...,None]; a=grade(np.dstack([a,np.full(a.shape[:2],255)]),(1.10,1.0,.86),1.,1.05,3)[...,:3]; a=a*(1+lit*.16)+lit*np.array([22,20,-4]); n=cv2.resize(rs.normal(0,1,(6,48)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)[...,None]; a=a*(1+n*.06)+n*np.array([7,4,-5]); a*=np.clip(1.06-.30*np.clip((yy-420)/330,0,1),0,1.1)[...,None]
    save(P+'meadow2.png',np.clip(a,0,255),tufts(w,h,top,10))
if on('bank'):
    a=src(P+'meadow.png',(600,100,3000,396))[...,:3]; h,w=250,2400; a=a[:h]; top=curve(w,[(0,190),(160,120),(420,70),(900,48),(1500,60),(2050,95),(2280,150),(w,195)],5,70,9); bot=curve(w,[(0,196),(250,176),(900,150),(1500,160),(2100,178),(w,200)],5,46,11); a=shift(a,top*.7); yy=np.arange(h)[:,None]; e=np.clip((yy-(bot-24)[None])/10,0,1)[...,None]; earth=src(P+'patmos_p.jpg' if 0 else 'assets/plates/s02/patmos_p.jpg',(860,3700,1500,3860)); earth=cv2.resize(earth[...,:3],(w,h),interpolation=cv2.INTER_CUBIC); earth=earth*.55; a=grade(np.dstack([a,a[...,:1]*0+255]),(1.05,1.0,.92),.95)[...,:3]*(1-e)+earth*e
    lit=np.exp(-np.clip(yy-top[None],0,999)/16)[...,None]*(1-e); a=a*(1+lit*.18); m=tufts(w,h,top,6,4)*np.clip(((bot-yy)/2.5)+.5,0,1)
    X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); ry=2*bot[None].astype(np.float32)-Y; wob=np.sin(Y*.9)*2.5+np.sin(Y*.33+X*.02)*3; rm=cv2.remap(m.astype(np.float32),X+wob.astype(np.float32),ry,cv2.INTER_LINEAR)*(Y>=bot[None])*np.clip(1-(Y-bot[None])/44,0,1)*.55; rc=cv2.remap(np.clip(a,0,255).astype(np.float32),X+wob.astype(np.float32),ry,cv2.INTER_LINEAR)*np.array([.55,.68,.72]); al=np.maximum(m,rm); a=np.where((Y>=bot[None])[...,None],rc,a); save(P+'bank.png',np.clip(a,0,255),al)
if on('water'):
    a=src(P+'water.png')[...,:3]; h,w=a.shape[:2]; a=cv2.resize(a,(w,300),interpolation=cv2.INTER_CUBIC); lo=cv2.GaussianBlur(a,(0,0),20); a=lo.mean((0,1))+(lo-lo.mean((0,1)))*.5+(a-lo)*.72; y=np.arange(300)[:,None,None]/300; a=grade(np.dstack([a,a[...,:1]*0+255]),(1.05,1.06,1.10),.86,1.,10)[...,:3]; k=(1-np.clip(y/.55,0,1))*.55; a=a*(1-k)+np.array([150,180,205])*k+(a-cv2.GaussianBlur(a,(0,0),6))*.3; m=np.clip(y[...,0]/.16,0,1)*np.ones((1,w)); save(P+'water2.png',np.clip(a,0,255),m)
if on('patmos'):
    X0,Y0=705,900; a=src(P+'patmos_p.jpg',(X0,Y0,3150,2760)); q=[[700,1850],[760,1828],[840,1822],[1055,1832],[1115,1930],[1185,2000],[1195,2060],[1250,2040],[1300,2060],[1407,2012],[1480,1990],[1566,1952],[1640,1925],[1725,1864],[1770,1730],[1810,1640],[1862,1550],[1905,1500],[1870,1440],[1854,1348],[1858,1257],[1900,1205],[1951,1182],[2064,1190],[2110,1168],[2178,1163],[2240,1168],[2295,1190],[2335,1240],[2352,1303],[2362,1500],[2427,1480],[2540,1512],[2600,1545],[2634,1597],[2660,1660],[2700,1600],[2716,1450],[2690,1300],[2660,1200],[2684,1121],[2696,1030],[2767,970],[2950,936],[3080,950],[3160,1008],[3160,2770],[700,2770]]
    m=poly(a.shape,q,1.0,(X0,Y0)); m=specks(m,500); a=grade(defringe(a,m,2),(1.03,1.02,.98),1.10,1.05,5); save(P+'patmos.png',a,m,.62)
def dark(n,out,col=(.20,.25,.20),blur=5,er=3,scale=1.,box=None,flip=False,mask=None):
    a=src(n,box,1.,flip); m=a[...,3]/255; m=m*mask(a) if mask else m; m=cv2.erode(m,np.ones((er,er))); a=grade(a,col,.8); m=cv2.copyMakeBorder(m,30,30,30,30,cv2.BORDER_CONSTANT) ; a=cv2.copyMakeBorder(a[...,:3],30,30,30,30,cv2.BORDER_REPLICATE); a=defringe(np.dstack([a,a[...,:1]]),m,6); save(P+out,cv2.GaussianBlur(a[...,:3],(0,0),blur),cv2.GaussianBlur(specks(m,900),(0,0),blur),scale)
if on('front'):
    dark(P+'frametree.png','fg_tree.png',(.30,.34,.26),3.2,7,1.,None); dark(K+'reeds.png','fg_reeds.png',(.30,.36,.24),2.2,1); dark(P+'hedge.png','fg_hedge.png',(.27,.33,.22),3,3,1.,(0,60,800,560)); dark(K+'tree_bap_l.png','fg_leaves.png',(.32,.36,.28),3.,3)
S=[P+n+'.png' for n in('sky2','far2','hedge2','field2','meadow2','bank','water2','patmos','fg_tree','fg_reeds','fg_hedge','fg_leaves','boat','fl_r2','fl_w4','fl_b2','fl_m1')]; look(SP+'/k8.jpg',*[s for s in S if os.path.exists(s)],H=420)
