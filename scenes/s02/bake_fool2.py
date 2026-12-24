"""The Fool's purpose-made drawings for the fall, the seat and the rise. Same scan as assets/cut/fool/motley, nothing redesigned:
the painted thigh and shin are straightened, joined and bent along a real knee; the sleeve is a cloth of its own that always hangs down;
the open hand comes from the Waver of the shared cast. Writes assets/cut/s02/fool2 (a rig that adds groups sit, kneel, crouch, salute)."""
import os,sys,json,copy,numpy as np,cv2
from PIL import Image
from scipy.spatial import cKDTree
cv2.setNumThreads(4); R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R)
D='assets/cut/fool/motley/'; O='assets/cut/s02/fool2/'; INK=np.array([62,42,28],np.float32); RIM=np.array([222,204,168],np.float32)
def rd(p): return np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)
def smp(a,x,y): return cv2.remap(a,x.astype(np.float32),y.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
rng=np.random.RandomState(3)
def wob(n,amp,sm): q=cv2.GaussianBlur(rng.randn(1,n+200).astype(np.float32),(0,0),sm)[0,100:100+n]; return amp*q/max(1e-6,q.std())
def strip(side,L1,L2):
    """the painted leg, straightened: rows = arc length, columns = -1..1 across. L1 thigh, L2 shin"""
    th,sh=rd(D+f'leg{side}.png'),rd(D+f'shin{side}.png'); n=int(L1+L2); s=np.arange(n)[:,None]; v=np.linspace(-1,1,161)[None]
    def tk(a,p,q,hw0,hw1,u): p,q=np.array(p,float),np.array(q,float); d=(q-p); e=d/np.hypot(*d); nx,ny=-e[1],e[0]; X=p[0]+d[0]*u-v*nx*(hw0+(hw1-hw0)*u); Y=p[1]+d[1]*u-v*ny*(hw0+(hw1-hw0)*u); return smp(a,X*np.ones_like(v),Y*np.ones_like(v))
    A=tk(th,(152,120),(112,640),70,56,np.clip(s/L1,0,1)); B=tk(sh,(192,60),(146,815),64,36,np.clip((s-L1)/L2,0,1)); k=np.clip((s-L1+40)/80.,0,1)[...,None]; return (A*(1-k)+B*k)[...,:3]
W0,H0=2300,2300; OX,OY=1100,800            # canvas: hips pixel (0,0) sits at (OX,OY)
def centre(P,cut):
    P=np.array(P,float); a,b,c=P[0],P[1],P[2]; u=(a-b)/np.hypot(*(a-b)); w=(c-b)/np.hypot(*(c-b)); p,q=b+u*cut,b+w*cut; t=np.linspace(0,1,60)[:,None]; m=(1-t)**2*p+2*t*(1-t)*b+t*t*q; return np.concatenate([a+(p-a)*np.linspace(0,1,120)[:-1,None],m,q+(c-q)*np.linspace(0,1,120)[1:,None]])
def leg(side,P,toe,cut=110,w=(98,80,74,46),mir=False,lit=(-.5,-.85)):
    """P hip, knee, ankle in hips pixels; toe: direction the shoe points, degrees, y down. Returns an RGBA canvas"""
    C=centre(P,cut)+[OX,OY]; ds=np.hypot(*np.diff(C,axis=0).T); S=np.concatenate([[0],np.cumsum(ds)]); L=S[-1]; q=np.linspace(0,L,900); C=np.stack([np.interp(q,S,C[:,i]) for i in(0,1)],1); T=np.gradient(C,axis=0); T/=np.hypot(*T.T)[:,None]; N=np.stack([-T[:,1],T[:,0]],1)
    L1=np.hypot(*(np.array(P[1])-P[0])); r=np.interp(q,[0,L1*.75,L1*1.1,L1*1.5,L],[w[0],w[1],w[2],w[2]*.86,w[3]])+wob(900,1.6,18)
    Y,X=np.mgrid[0:H0,0:W0]; lo=C.min(0)-130; hi=C.max(0)+130; y0,y1,x0,x1=int(max(0,lo[1])),int(min(H0,hi[1])),int(max(0,lo[0])),int(min(W0,hi[0])); X=X[y0:y1,x0:x1].astype(np.float32); Yy=Y[y0:y1,x0:x1].astype(np.float32); pts=np.stack([X.ravel(),Yy.ravel()],1)
    tree=cKDTree(C/r[:,None].mean()); dd,i=cKDTree(C).query(pts,workers=4); i=i.reshape(X.shape); d=((pts-C[i.ravel()])*N[i.ravel()]).sum(1).reshape(X.shape); dd=dd.reshape(X.shape); v=np.sign(d)*dd/r[i]; m=np.clip((1-np.abs(v))*r[i]+.5,0,1)
    st=strip(side,L1,L-L1); u=q[i]; u=np.where(i==0,((pts-C[0])*T[0]).sum(1).reshape(X.shape),u); col=smp(st,np.clip((v+1)*80,0,160),np.clip(np.abs(u),0,st.shape[0]-1))
    f=(N[i]*np.array(lit)).sum(-1)*v; g=np.clip(1+.16*f-.30*np.clip(-f,0,1)**2*np.abs(v),.5,1.25); col=col*g[...,None]                       # light from the upper left, a turn towards the shade
    h=((u*1.0+v*26)%19<5.5)&(f<-.42)&(np.abs(v)<.97); hh=cv2.GaussianBlur(h.astype(np.float32),(0,0),1.3)*.55; col=col*(1-hh[...,None])+INK*hh[...,None]   # hatching on the shaded side, as on the card
    cr=np.zeros(X.shape,np.float32); cr[:,1:]=np.maximum(cr[:,1:],(np.abs(np.diff(u,axis=1))>60)); cr[1:]=np.maximum(cr[1:],(np.abs(np.diff(u,axis=0))>60)); cr=np.clip(cv2.GaussianBlur(cr*(m>.5),(0,0),2.2)*4.2,0,.9)            # the crease of the folded knee
    ed=np.clip((np.abs(v)*r[i]-(r[i]-8.5))/2.+.5,0,1)*.88; k=np.maximum(ed,cr)[...,None]; col=col*(1-k)+INK*k
    F=np.zeros((H0,W0,4),np.float32); F[y0:y1,x0:x1,:3]=col; F[y0:y1,x0:x1,3]=m*255
    sh=rd(D+f'shin{side}.png'); sh[:795,:,3]=0; B0=np.array([146.,842.]); a0=102.8
    if mir: sh=sh[:,::-1].copy(); B0[0]=sh.shape[1]-1-B0[0]; a0=77.2
    an=np.radians(toe-a0); c,s_=np.cos(an),np.sin(an); k=.94; A=C[-1]; M=np.array([[c*k,-s_*k,A[0]-k*(c*B0[0]-s_*B0[1])],[s_*k,c*k,A[1]-k*(s_*B0[0]+c*B0[1])]]); pm=sh.copy(); pm[...,:3]*=pm[...,3:]/255; W=cv2.warpAffine(pm,M,(W0,H0),flags=cv2.INTER_AREA if k<.7 else cv2.INTER_CUBIC); al=np.clip(W[...,3:]/255,0,1); F[...,:3]=np.clip(W[...,:3],0,255)+F[...,:3]*(1-al); F[...,3:]=np.maximum(F[...,3:],al*255); return F
def over(A,B): a=B[...,3:]/255; o=A.copy(); al=a+A[...,3:]/255*(1-a); o[...,:3]=(B[...,:3]*a+A[...,:3]*(A[...,3:]/255)*(1-a))/np.maximum(al,1e-4); o[...,3:]=al*255; return o
def rim(F,w=9):
    m=F[...,3]/255; g=np.clip((cv2.GaussianBlur(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*w+1,2*w+1))),(0,0),1.2)-.25)*2,0,1); B=np.dstack([np.broadcast_to(RIM,F.shape[:2]+(3,)),g*255]).astype(np.float32); return over(B,F)
def save(n,F,ref=(0,0)):
    """crop, write, and return the rig entry fields (pivot such that part pixel = hips pixel)"""
    ys,xs=np.where(F[...,3]>6); x0,x1,y0,y1=max(0,xs.min()-3),xs.max()+4,max(0,ys.min()-3),ys.max()+4; G=F[y0:y1,x0:x1]; Image.fromarray(np.clip(G,0,255).astype(np.uint8)).save(O+n+'.png'); print(n,G.shape); return float(x0),float(y0)
def hipspart(n,F,z,grp): x0,y0=save(n,F); return dict(img=n+'.png',pivot=[358.+OX-x0,168.+OY-y0],z=z,parent='hips',at=[358.,168.],scale=1.,grp=grp)
def place(a,M): p=a.copy(); p[...,:3]*=p[...,3:]/255; W=cv2.warpAffine(p,np.array(M,np.float32),(W0,H0),flags=cv2.INTER_AREA); W[...,:3]=W[...,:3]*255/np.maximum(W[...,3:],1); return np.clip(W,0,255)
def seat(G=372):
    """the tunic pressed on the ground: a rounded weight of tan cloth, with the painted belt and skirts squashed over it"""
    hp=rd(D+'hips.png'); t=cv2.GaussianBlur(np.zeros((1,1),np.float32),(0,0),1); th=np.linspace(0,2*np.pi,200); cx,cy=OX+395,OY+215; sx=np.where(np.cos(th)<0,300,330); P=np.stack([cx+sx*np.sign(np.cos(th))*np.abs(np.cos(th))**.62,cy+(G-215)*np.sign(np.sin(th))*np.abs(np.sin(th))**.55],1); m=np.zeros((H0,W0),np.uint8); cv2.fillPoly(m,[np.int32(P)],255); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5)
    Y,X=np.mgrid[0:H0,0:W0].astype(np.float32); tx=smp(hp[60:200,230:400,:3].copy(),np.abs(((X*1.0)%340)-170),np.abs(((Y*1.0)%280)-140)); sh=np.clip((Y-(OY+90))/(G-90),0,1); tx=tx*(1.02-.42*sh[...,None]**1.6)
    for i in range(26):                                                                       # folds that run out from the belt and break on the ground
        x=OX+110+i*23+rng.uniform(-6,6); y=OY+G-rng.uniform(20,130); q=np.int32([[x,OY+G-6],[x+(x-cx)*-.03,y+30],[x+(x-cx)*-.10,y]]); cv2.polylines(tx,[q.reshape(-1,1,2)],False,tuple(float(c) for c in INK),4,cv2.LINE_AA)
    e=cv2.GaussianBlur(cv2.morphologyEx((m>128).astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((13,13),np.uint8)).astype(np.float32),(0,0),1.6)[...,None]*.85; tx=tx*(1-e)+INK*e; F=np.dstack([tx,m])
    return over(F,place(hp,[[1.05,0,OX+358-1.05*358],[0,.55,OY+168-.75*168]]))
r=json.load(open(D+'rig.json')); P=r['parts']; UP='../../fool/motley/'
for v in P.values():
    v['img']=UP+v['img']
    if v.get('faces'): v['faces']={k:UP+f for k,f in v['faces'].items()}
# ---- right arm: a short forearm, and a sleeve that hangs from the wrist by itself
fr=rd(D+'foreR.png'); h,w=fr.shape[:2]; Y,X=np.mgrid[0:h,0:w].astype(np.float32); E=np.array([65.,81.]); Wr=np.array([172.,184.])
def caps(a,b,ra,rb): e=b-a; L=np.hypot(*e); e=e/L; t=np.clip(((X-a[0])*e[0]+(Y-a[1])*e[1])/L,0,1); return np.clip(ra+(rb-ra)*t-np.hypot(X-a[0]-e[0]*L*t,Y-a[1]-e[1]*L*t)+.5,-99,99)
g=caps(E,Wr+np.array([10,12]),70,66); a=fr.copy(); 
fill=cv2.inpaint(np.clip(fr[...,:3],0,255).astype(np.uint8),(fr[...,3]<200).astype(np.uint8),5,cv2.INPAINT_TELEA).astype(np.float32); a[...,:3]=fill; a[...,3]=np.clip(g,0,1)*255; e=(np.clip(1-np.abs(g-4)/4.5,0,1)*.85)[...,None]; a[...,:3]=a[...,:3]*(1-e)+INK*e; pad=lambda q:np.pad(q,((24,24),(24,24),(0,0))); a=rim(pad(a),8); Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(O+'foreR.png'); P['foreR']['img']='foreR.png'; P['foreR']['pivot']=[65.+24,81.+24]
for k in('handR','m_stick','h_compass'): P[k]['at']=[P[k]['at'][0]+24,P[k]['at'][1]+24]
di=np.array([138.,385.]); di/=np.hypot(*di); t=(X-Wr[0])*di[0]+(Y-Wr[1])*di[1]; o=(X-Wr[0])*-di[1]+(Y-Wr[1])*di[0]; top=t+58-(o/95.)**2*22; a=fr.copy(); a[...,3]*=np.clip(top,0,1); e=(np.clip(1-np.abs(top-4)/4.5,0,1)*.8*(fr[...,3]>200))[...,None]; a[...,:3]=a[...,:3]*(1-e)+INK*e; Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(O+'sleeveR.png')
P['sleeveR']=dict(img='sleeveR.png',pivot=[172.,184.],z=6.5,parent='foreR',at=[172.+24,184.+24],scale=1.); P['tasB']['parent']='sleeveR'
q=rd(D+'armR.png'); red=cv2.dilate(((q[...,0]-q[...,1]>78)&(q[...,2]<120)&(q[...,3]>40)).astype(np.uint8),np.ones((9,9),np.uint8)); q[...,:3]=cv2.inpaint(q[...,:3].astype(np.uint8),red,7,cv2.INPAINT_TELEA); Image.fromarray(np.clip(q,0,255).astype(np.uint8)).save(O+'armR.png'); P['armR']['img']='armR.png'      # the scan's own stick had left a red wedge behind this arm
q=rd(D+'armL.png'); Y,X=np.mgrid[0:q.shape[0],0:q.shape[1]].astype(np.float32); ro=np.hypot(X-265,Y-82); b_=rd(D+'torso.png')[300:420,260:380,:3]; tx=smp(b_.copy(),np.abs((X%238)-119),np.abs((Y%238)-119)); k=(np.clip((ro-44)/6,0,1)*np.clip((82-ro)/6,0,1)*(X>225))[...,None]; q[...,:3]=q[...,:3]*(1-k)+tx*k; q[...,3]*=np.where(X>225,np.clip(58-ro+.5,0,1),1)
def cap2(a,b,ra,rb): e=np.array(b,float)-a; L=np.hypot(*e); e/=L; t=np.clip(((X-a[0])*e[0]+(Y-a[1])*e[1])/L,0,1); return ra+(rb-ra)*t-np.hypot(X-a[0]-e[0]*L*t,Y-a[1]-e[1]*L*t)
g=cap2((262,86),(128,400),66,92); un=np.dstack([tx*(1-.30*np.clip((X-150+(Y-82)*.42)/170,0,1))[...,None],np.clip(g,0,1)*255]); e=(np.clip(1-np.abs(g-4)/4.5,0,1)*.85)[...,None]; un[...,:3]=un[...,:3]*(1-e)+INK*e; q=over(un.astype(np.float32),q)      # a real upper arm under the thin painted one
Image.fromarray(np.clip(q,0,255).astype(np.uint8)).save(O+'armL.png'); P['armL']['img']='armL.png'      # no ring round the shoulder
# ---- left arm for the greeting: narrow blue forearm, the Waver's open hand, and the wide sleeve falling from it
F=np.zeros((720,420,4),np.float32); bl=rd(D+'foreL.png')[40:300,70:240,:3]; Y,X=np.mgrid[0:720,0:420].astype(np.float32); tx=smp(bl.copy(),np.abs(((X+30)%336)-168),np.abs((Y%516)-258)); hw=np.interp(Y,[60,390],[78,46]); q=hw-np.abs(X-200); g=np.minimum(q,390-Y); g=np.where(Y<70,78-np.hypot(X-200,Y-70),g); sh=np.clip(1-.35*np.clip((X-200)/80,0,1),.6,1); F[...,:3]=tx*sh[...,None]; F[...,3]=np.clip(g+.5,0,1)*255; e=(np.clip(1-np.abs(g-4)/4.5,0,1)*.88)[...,None]; F[...,:3]=F[...,:3]*(1-e)+INK*e
b=((Y>362)&(Y<388)&(q>5))[...,None]; F[...,:3]=np.where(b,np.array([196,150,66])*(.8+.4*((X*7+Y*13)%17/17.))[...,None],F[...,:3])
hd=rd('assets/cut/cast/waver/foreR.png'); wr=np.array([238.,232.]); ti=np.array([392.,44.]); dv=ti-wr; Lh=np.hypot(*dv); dv/=Lh; yy,xx=np.mgrid[0:hd.shape[0],0:hd.shape[1]]; keep=((xx-wr[0])*dv[0]+(yy-wr[1])*dv[1]>-14); org=(hd[...,0]-hd[...,2]>95); hd[...,3]*=keep&~org; hd[...,:3]*=np.array([1.0,.865,.79]); an=np.arctan2(1,0)-np.arctan2(dv[1],dv[0]); k=235./Lh; c,s=np.cos(an)*k,np.sin(an)*k; p=hd.copy(); p[...,:3]*=p[...,3:]/255; H=cv2.warpAffine(p,np.array([[c,-s,200-(c*wr[0]-s*wr[1])],[s,c,392-(s*wr[0]+c*wr[1])]]),(420,720),flags=cv2.INTER_AREA); H[...,:3]=H[...,:3]*255/np.maximum(H[...,3:],1)
F=rim(over(np.clip(H,0,255),F),7); Image.fromarray(np.clip(F,0,255).astype(np.uint8)).save(O+'foreLs.png'); P['foreLs']=dict(img='foreLs.png',pivot=[200.,70.],z=17.2,parent='armL',at=P['foreL']['at'],scale=1.,grp='salute')
fl=rd(D+'foreL.png'); Y,X=np.mgrid[0:fl.shape[0],0:fl.shape[1]].astype(np.float32); ra=np.hypot(X-150,Y-120); cut=np.minimum(np.where(Y<120,112-ra,99),(262-X)+np.minimum(0,0*Y)); fl[...,3]*=np.clip(cut,0,1)*(Y<470); e=(np.clip(1-np.abs(cut-4)/4.5,0,1)*.88*(fl[...,3]>200))[...,None]; fl[...,:3]=fl[...,:3]*(1-e)+INK*e; Image.fromarray(np.clip(fl,0,255).astype(np.uint8)).save(O+'drapeL.png'); P['drapeL']=dict(img='drapeL.png',pivot=[150.,95.],z=8.1,parent='foreLs',at=[200.,300.],scale=.86,grp='salute')
ts=copy.deepcopy(P['tasA']); ts.update(parent='drapeL',z=8.05,grp='salute'); P['tasAs']=ts
# ---- legs
def hem():
    """the right skirt of the tunic again, falling over the hip and hiding where the leg goes in"""
    hp=rd(D+'hips.png'); Y,X=np.mgrid[0:hp.shape[0],0:hp.shape[1]].astype(np.float32); lim=np.interp(X,[150,300,480,560,700],[360,330,150,60,40]); hp[...,3]*=np.clip((Y-lim)/8,0,1)*np.clip((X-215)/10,0,1); return place(hp,[[1.05,0,OX+358-1.05*358],[0,.55,OY+168-.75*168]])
P['hem']=hipspart('hem',hem(),7.9,'sit')
P['seat']=hipspart('seat',rim(seat()),4,'sit')
P['sitL']=hipspart('sitL',rim(leg('L',[(330,250),(-30,-235),(-405,268)],174)),7.5,'sit'); P['sitR']=hipspart('sitR',rim(leg('R',[(470,268),(-95,310),(360,372)],8,cut=60,w=(92,78,64,46),mir=True)),7.7,'sit')
P['kneL']=hipspart('kneL',rim(leg('L',[(363,340),(-165,290),(-185,830)],172)),2,'kneel'); P['kneR']=hipspart('kneR',rim(leg('R',[(420,350),(330,850),(790,862)],35,mir=True)),1,'kneel')
P['croL']=hipspart('croL',rim(leg('L',[(433,360),(0,700),(180,1210)],168)),2,'crouch'); P['croR']=hipspart('croR',rim(leg('R',[(363,360),(120,860),(420,1190)],168)),1,'crouch')
r['hides'].update(sit=['hips','legL','shinL','legR','shinR','tasC','tasD'],kneel=['legL','shinL','legR','shinR'],crouch=['legL','shinL','legR','shinR'],salute=['foreL','tasA'])
json.dump(r,open(O+'rig.json','w'),indent=1)
S=sys.argv[1] if len(sys.argv)>1 else None
if S:
    im=Image.new('RGB',(2300,1700),(120,150,110)); x=y=rh=0
    for n in 'seat sitL sitR kneL kneR croL croR foreR sleeveR foreLs drapeL'.split():
        a=Image.open(O+n+'.png'); a=a.resize((int(a.width*.6),int(a.height*.6)))
        if x+a.width>2300: x=0; y+=rh+10; rh=0
        im.paste(a,(x,y),a); x+=a.width+14; rh=max(rh,a.height)
    im.save(S)
