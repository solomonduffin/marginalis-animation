"""round 8: ONE body for the close-up, drawn with one pen (the shared rig is only read).
body : p_torso8 (a doublet with a waist, a hem and a gold braid), p_armN8, p_foreN8 (folds at the elbow), p_armF8, p_foreF8, p_palm8 (an open palm in the hand of the new fists), p_leg8, p_head8, p_hips8
masks: k_*.png, where the light from the front falls on each part (brow, nose, cheek, palm, the front of chest and sleeves), its edge hatched
turf : g_slope8, g_blades8 (+_g): drawn turf that follows the slope, leaning blades on the ridge, small flowers
python scenes/s03/bake_r8.py [body masks turf]"""
import sys,json,os,math; sys.path.insert(0,'scenes/s03')
import numpy as np,cv2; cv2.setNumThreads(4)
import bake_r6 as B
from bake_r6 import rd,spl,fill,stroke,line,taper,INK,RIM,D,O
wr=B.wr; q=np.random.default_rng(8); G=lambda a,s:cv2.GaussianBlur(a,(0,0),s); ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def ro(n): a=cv2.imread(O+n+'.png',-1).astype(np.float32)/255; return a[...,:3].copy(),a[...,3].copy()
def cloth(h,w,seed=3):
    """his ochre cloth laid from many small pieces, none of them mirrored, so that no pattern comes back"""
    r=np.random.default_rng(seed); a=rd('hips')[92:206,236:352,:3]; b=rd('hips')[205:262,300:380,:3]; m=np.median(a.reshape(-1,3),0); n=74; num=np.zeros((h+2*n,w+2*n,3),np.float32); den=np.full((h+2*n,w+2*n,1),1e-6,np.float32); yy,xx=np.mgrid[0:n,0:n]; k0=np.exp(-((yy-n/2)**2+(xx-n/2)**2)/(2*(n*.17)**2)).astype(np.float32)[...,None]
    for y in range(0,h+n,30):
        for x in range(0,w+n,30): i,j=int(r.integers(0,a.shape[0]-n)),int(r.integers(0,a.shape[1]-n)); t=np.rot90(a[i:i+n,j:j+n],int(r.integers(0,4))); t=t-G(t,16)+m; k=k0*(1+2*r.uniform())**6; num[y:y+n,x:x+n]+=t*k; den[y:y+n,x:x+n]+=k
    o=(num/den)[n//2:n//2+h,n//2:n//2+w]; v=G(r.normal(size=(h,w)).astype(np.float32),26); return o*(1+.05*v/v.std())[...,None]
def reline(c,al,er=5,w=5.,k=.93,cap=None):
    """the pale paper outside the drawing goes, and one pen line of the same weight runs round every part"""
    if er: al=G(cv2.erode(al,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*er+1,)*2)),.8)
    d=cv2.distanceTransform((np.pad(al,2)>.5).astype(np.uint8),cv2.DIST_L2,5)[2:-2,2:-2]; n=G(q.normal(size=al.shape).astype(np.float32),14); n/=n.std(); ww=w*(1+.16*n); m=np.clip((ww-d)/1.4+.5,0,1)*k; m=m if cap is None else m*ss(cap[0],cap[1],np.arange(al.shape[0],dtype=np.float32))[:,None]; return c*(1-m[...,None])+INK*m[...,None],al
def curve(L,n=300):
    from scipy.interpolate import splprep,splev
    P=np.array(L,float); t,_=splprep(P.T,s=0,k=min(3,len(P)-1)); return np.array(splev(np.linspace(0,1,n),t)).T
def gold(h,w):
    a=rd('hips'); s=a[306:336,178:262,:3]; s=cv2.resize(s,None,fx=1.,fy=h/30.,interpolation=cv2.INTER_CUBIC); s=np.hstack([s,s[:,::-1]]); return np.tile(s,(1,w//s.shape[1]+1,1))[:,:w]
FRONT=[(214,74),(150,82),(98,102),(62,140),(42,196),(38,262),(48,340),(68,420),(92,500),(104,556),(92,606),(62,664)]
BACK=[(566,120),(574,190),(566,262),(546,336),(514,410),(478,482),(456,548),(462,600),(486,650)]
def torso():
    a=cv2.imread(O+'p_torso.png',-1).astype(np.float32)/255; H,W=720,655; Y,X=np.mgrid[0:H,0:W].astype(np.float32); f=np.array(FRONT,float); b=np.array(BACK,float); xl=np.interp(np.arange(H),f[:,1],f[:,0]); xr=np.interp(np.arange(H),b[:,1],b[:,0]); xl[:74]=214; xr[:120]=np.interp(np.arange(120),[14,30,70,120],[440,505,548,566]); xl=G(xl[None].astype(np.float32),5)[0]; xr=G(xr[None].astype(np.float32),5)[0]
    # the painted cloth of the old chest, drawn together at the waist as cloth is
    oy=np.interp(np.arange(H),[0,300,566,567,720],[0,300,530,330,480]); ol=np.interp(oy,[70,130,220,330,430,520,588],[212,72,40,26,34,58,100]); orr=np.interp(oy,[20,62,130,215,300,385,462,540],[500,555,580,586,576,558,522,462]); u=(X-xl[:,None])/(xr-xl)[:,None]; mx=(ol[:,None]+u*(orr-ol)[:,None]).astype(np.float32); my=np.repeat(oy[:,None],W,1).astype(np.float32)
    top=ss(150,60,Y); mx=mx*(1-top)+X*top; c=cv2.remap(a[...,:3],mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    src=cv2.imread(D+'torso.png',-1).astype(np.float32)/255      # clean ochre for the front, without the old pale edge
    u=np.clip(u,0,1); och=(X<np.interp(Y,[60,140,260,400,560,720],[212,222,198,168,176,160])).astype(np.float32); och=G(och,1.2); cl=cloth(H,W); sel=och*(1-.0*u); c=c*(1-sel[...,None]*.9)+cl*1.02*sel[...,None]*.9
    # round form: darker at the back, soft dark under the arm and above the waist
    sh=.30*ss(.62,1.,u)+.10*ss(.12,0,u)+.12*ss(470,560,Y)*(1-ss(565,600,Y)); c=c*(1-sh[...,None])
    hem=[(62,664),(110,684),(180,697),(270,702),(360,697),(430,680),(486,650)]
    C=spl([(214,74),(236,30),(330,14),(430,13),(500,26),(548,66),(568,126)]+BACK[1:]+hem[::-1][1:-1]+FRONT[::-1][:-1]); m=fill((H,W),C)
    c=stroke(c,curve([(216,80),(220,150),(204,230),(186,320),(174,420),(178,520),(182,560),(174,620),(160,696)],240),taper(240,4.4),.85)      # the seam between the two cloths
    # folds: drawn together at the waist, pulled from the arm across the chest
    for x0,y0,x1,y1,bd,w in((132,430,150,556,.06,3.6),(214,440,206,556,-.05,3.4),(262,470,250,558,.05,3.),(318,430,300,556,.06,3.8),(372,452,346,556,-.06,3.2),(430,420,396,552,.07,3.8),(478,430,432,548,.05,3.2),(96,470,120,552,.05,3.),
        (150,566,132,650,-.05,3.4),(214,568,208,672,.04,3.2),(270,568,280,676,-.04,3.4),(330,568,352,672,.05,3.2),(388,564,420,656,-.05,3.4),(430,560,462,640,.04,3.),
        (470,250,360,318,-.10,4.),(478,300,330,392,-.09,4.),(440,372,300,436,.08,3.4),(96,150,150,210,.12,3.2),(66,214,110,300,.10,3.2)): c=stroke(c,line((x0,y0),(x1,y1),bd),taper(40,w),.74)
    for i in range(26):      # hatching on the shaded back, as the rest of him
        y=150+i*15+q.normal()*2; e=np.interp(y,np.array(BACK)[:,1],np.array(BACK)[:,0])-7; L=54+30*np.sin(i*.4)**2+q.normal()*8; c=stroke(c,line((e,y),(e-L,y+L*.22+6),.05),taper(40,2.6),.62)
    for i in range(20):
        x=112+i*17+q.normal()*3; c=stroke(c,line((x,548),(x+3+q.normal()*3,520-q.uniform(0,18)),.04),taper(40,2.3),.6)
    # the belt in the waist and the gold braid on the hem
    for path,wd in(([(96,556),(170,572),(280,580),(380,573),(462,552)],20),(hem,24)):
        n=900; S=curve(path,n).astype(np.float32); T=np.gradient(S,axis=0); T/=np.hypot(*T.T)[:,None]; N=np.stack([-T[:,1],T[:,0]],1); N*=np.sign(N[:,1:2]+1e-6); g=gold(wd,n); K=3
        for i in range(n):
            for j in range(wd*K//2):
                x,y=S[i]-N[i]*(wd+(5 if wd==24 else -wd/2)-j*2/K); x,y=int(round(x)),int(round(y))
                if 0<=x<W and 0<=y<H: c[y,x]=g[min(wd-1,int(j*2/K)),i]*.96
        for o in(0,wd): c=stroke(c,S-N*((wd+5 if wd==24 else wd/2)-o),4.,.9)
    c=stroke(c,C,5.6,.95); wr('p_torso8',c,fill((H,W),C,2))
def folds(c,L,k=.78):
    for x0,y0,x1,y1,bd,w in L: c=stroke(c,line((x0,y0),(x1,y1),bd),taper(40,w),k)
    return c
def arms():
    # near upper sleeve: full at the shoulder, gathered there, drawn in towards the elbow
    H,W=560,300; c=cloth(H,W); Y,X=np.mgrid[0:H,0:W].astype(np.float32); C=spl([(148,8),(206,22),(244,70),(256,140),(246,220),(226,300),(214,380),(214,440),(196,486),(150,500),(104,486),(84,440),(82,380),(68,300),(48,220),(42,140),(56,66),(96,20)])
    xl=np.interp(Y,[8,66,140,220,300,380,486],[148,56,42,48,68,82,104]); xr=np.interp(Y,[8,70,140,220,300,380,486],[148,244,256,246,226,214,196]); u=np.clip((X-xl)/(xr-xl+1),0,1); c=c*(1.06-.34*ss(.55,1.,u)-.12*ss(.2,0,u)-.14*ss(410,500,Y))[...,None]
    c=folds(c,((104,24,82,92,.10,3.6),(132,18,118,84,.08,3.2),(168,18,176,88,-.08,3.4),(204,34,216,104,-.10,3.4),(236,82,150,150,-.10,3.6),(244,190,170,236,.08,3.4),(92,330,200,372,.14,4.),(86,386,206,404,.12,4.),(98,440,204,430,-.12,3.8),(66,180,96,262,.08,3.),(84,300,150,340,.12,3.2)))
    for i in range(23): y=96+i*15.5+q.normal()*2; e=np.interp(y,[66,140,220,300,380,470],[242,254,245,225,213,203])-6; l=32+18*np.sin(i*.5)**2+q.normal()*4; c=stroke(c,line((e,y),(e-l,y+8),.06),taper(40,2.4),.6)
    c=stroke(c,C,5.6,.95); wr('p_armN8',c,fill((H,W),C,2))
    c,al=ro('p_foreN'); c=folds(c,((160,58,262,112,.16,4.),(158,98,270,150,.13,3.8),(170,146,262,186,.10,3.2),(276,70,214,126,-.14,3.6),(184,336,206,290,.08,2.8),(222,340,228,282,-.05,2.8),(258,336,246,288,-.08,2.8))); c,al=reline(c,al,5,5.2,cap=(64,120)); wr('p_foreN8',c,al)
    # far arm: the shared blue sleeve, relined, with folds where it bends
    a=rd('armL'); c,al=a[...,:3].copy(),a[...,3].copy(); Y,X=np.mgrid[0:al.shape[0],0:al.shape[1]].astype(np.float32); pin=np.hypot(X-262,Y-84); k=ss(40,30,pin)[...,None]; src=np.roll(c,(-96,44),(0,1)); c=c*(1-k)+src*k      # its painted pin goes: this shoulder lies behind the chest
    c=folds(c,((40,330,150,392,.14,4.),(30,378,152,430,.12,4.),(34,430,140,452,.10,3.6),(196,300,120,344,-.10,3.4),(210,130,276,176,.10,3.2),(188,196,240,232,.10,3.))); c,al=reline(c,al,6,5.2); wr('p_armF8',c,al)
    c,al=ro('p_foreF'); Y,X=np.mgrid[0:al.shape[0],0:al.shape[1]].astype(np.float32); al=al*np.clip((392-Y)/2,0,1); c=folds(c,((136,72,262,118,.15,4.),(140,120,268,160,.12,3.8),(150,170,250,196,.10,3.2),(170,350,186,296,.08,2.8),(206,352,208,292,-.05,2.8),(236,350,228,300,-.08,2.8))); c,al=reline(c,al,5,5.2,cap=(50,110)); wr('p_foreF8',c,al)
def palm():
    """his open palm, thumb up when he reaches, drawn as the new fists are: same skin, same brown ink"""
    H,W=800,600; SK=np.array([.590,.745,.915],np.float32); IK=np.array([.12,.17,.27],np.float32); c=SK*np.ones((H,W,3),np.float32); al=np.zeros((H,W),np.float32); gr=1+.045*G(q.normal(size=(H,W)).astype(np.float32),1.6)/G(q.normal(size=(H,W)).astype(np.float32),1.6).std()
    def limb(p0,p1,p2,w0,w1,w2):      # a finger: base, middle joint, tip
        P=np.array([p0,p1,p2],float); t=np.linspace(0,1,40)[:,None]; S=(1-t)**2*P[0]+2*t*(1-t)*(2*P[1]-.5*P[0]-.5*P[2])+t*t*P[2]; T=np.gradient(S,axis=0); T/=np.hypot(*T.T)[:,None]; N=np.stack([-T[:,1],T[:,0]],1); w=np.interp(t[:,0],[0,.45,.55,.85,1],[w0,w1,w1*1.03,w2*1.04,w2*.86])/2; an=np.linspace(0,np.pi,16)[1:-1]; cap=[S[-1]+w[-1]*(N[-1]*np.cos(a)+T[-1]*np.sin(a)*1.1) for a in an]; return np.vstack([S+N*w[:,None],cap,(S-N*w[:,None])[::-1]]),S,N,w
    def lay(L,shade=None,pink=None,soft=False):
        nonlocal c,al
        m=fill((H,W),L)
        if soft: Y_=np.mgrid[0:H,0:W][0]; m=m*np.where(Y_>322,G(m,9)*ss(372,322,Y_),1.)      # the palm runs into the fingers without a seam
        sh=np.roll(m,(5,-3),(0,1))*(1-m)*al; c=c*(1-(0 if soft else .45)*G(sh,3)[...,None]); f=SK*np.ones((H,W,3),np.float32)
        if shade is not None: k=G(fill((H,W),np.array(shade,float)),11)[...,None]*.60; f=f*(1-k)+SK*np.array([.60,.66,.79],np.float32)*k
        if pink is not None: k=np.zeros((H,W),np.float32); cv2.circle(k,tuple(int(v) for v in pink[:2]),int(pink[2]),1.,-1); k=G(k,11)[...,None]*.5; f=f*(1-k)+np.array([.42,.53,.92],np.float32)*k
        c=c*(1-m[...,None])+f*m[...,None]; al=np.maximum(al,m)
    fs=[((210,330),(188,440),(170,548),78,64,50),((276,344),(276,470),(278,592),78,66,52),((340,336),(356,452),(374,566),74,62,50),((392,306),(430,392),(466,476),66,56,44)]; FL=[limb(*f) for f in fs]; Lf=[]
    for L,S,N,w in FL: lay(L,shade=np.vstack([S+N*-w[:,None]*1.0,(S-N*-w[:,None]*.05)[::-1]]),pink=(*S[-3],22)); Lf.append(L)
    Pm=spl([(236,36),(230,96),(196,150),(176,214),(174,290),(196,352),(250,378),(312,378),(372,360),(416,316),(414,240),(394,170),(368,104),(362,36),(300,24)])
    Th,St,Nt,wt=limb((222,196),(136,286),(70,398),92,62,42)
    for L in Lf: c=stroke(c,L,10.5,.88,IK,.2)
    lay(Pm,shade=[(330,60),(372,110),(420,240),(410,330),(360,350),(372,220)],soft=True); lay(Th,shade=np.vstack([St-Nt*wt[:,None],(St-Nt*wt[:,None]*.1)[::-1]]),pink=(*St[-3],24))
    # outline of palm and thumb, only where they meet the air or the thumb lies over the palm
    c=stroke(c,curve([(362,30),(368,104),(394,170),(414,240),(418,300),(420,322)]),10.5,.88,IK,.2); c=stroke(c,line((238,30),(200,150),-.10),10.5,.88,IK,.2)
    side=np.vstack([St+Nt*wt[:,None]]); other=(St-Nt*wt[:,None]); a_,b_=(side,other) if side[0][0]<other[0][0] else (other,side); an=np.linspace(0,np.pi,16)[1:-1]; T=St[-1]-St[-2]; T/=np.hypot(*T); cap=np.array([St[-1]+wt[-1]*((a_[-1]-St[-1])/wt[-1]*np.cos(a)+T*np.sin(a)*1.1) for a in an]); c=stroke(c,np.vstack([line((200,150),a_[8],.02,12),a_[8:],cap,b_[:10:-1]]),10.5,.88,IK,.2)
    for x0,y0,x1,y1,bd,w in((206,232,236,344,-.22,9),(196,300,330,262,-.10,8),(222,330,392,290,-.14,8),(250,60,340,58,.06,7),(256,82,336,80,.06,6)): c=stroke(c,line((x0,y0),(x1,y1),bd),taper(40,w),.72,IK,.2)      # the lines of the hand
    for L,S,N,w in FL:
        for i in(14,25): c=stroke(c,line(S[i]+N[i]*w[i]*.62,S[i]-N[i]*w[i]*.62,.10),taper(40,7),.72,IK,.2)
    c=stroke(c,line(St[22]+Nt[22]*wt[22]*.6,St[22]-Nt[22]*wt[22]*.6,.10),taper(40,7),.72,IK,.2)
    a2=G((al>.4).astype(np.float32),1.); a2=np.clip(cv2.dilate(a2,np.ones((9,9))),0,1); a2=G(a2,1.); c=np.where((al>.3)[...,None],c,IK); wr('p_palm8',c*gr[...,None],a2)
def legs():
    a=rd('legL'); c,al=a[...,:3].copy(),a[...,3]; H,W=al.shape; red=(c[...,2]-c[...,1]>.26)&(c[...,2]-c[...,0]>.26); red[620:]=0; m=cv2.dilate(red.astype(np.uint8),np.ones((9,9))); u8=(c*255).astype(np.uint8); f=cv2.inpaint(u8,m,7,cv2.INPAINT_TELEA).astype(np.float32)/255; cl=np.roll(c,300,0); g=c/np.maximum(G(c,6),.02); f=f*np.clip(np.roll(g,-250,0),.7,1.3); k=G(m.astype(np.float32),1.5)[...,None]; c=c*(1-k)+f*k; c=c*np.array([.95,.90,.86],np.float32)
    c=folds(c,((60,250,150,300,.12,3.6),(230,270,150,330,-.10,3.6),(58,420,130,452,.10,3.2),(196,430,110,500,-.10,3.4),(60,600,190,628,.12,3.6),(66,646,190,660,.10,3.4))); c,al=reline(c,al,7,5.2); wr('p_leg8',c,al)
    c,al=ro('p_hips'); c,al=reline(c,al,5,5.2); wr('p_hips8',c,al)
def head():
    a=rd('head'); c,al=a[...,:3].copy(),a[...,3].copy(); H,W=al.shape; Y,X=np.mgrid[0:H,0:W].astype(np.float32)      # the profile is cut along the drawn line, not along a strip of old paper outside it
    xl=np.interp(Y,[0,270,300,380,440,520,560,620,665,720,765,800,870,930,985,1030,1070,1100,1140,1200],[0,60,72,66,60,48,56,44,38,46,78,92,104,140,176,190,206,250,300,0]); k=np.clip((X-xl)/2.5,0,1); al=al*np.where((Y>262)&(Y<1160),k,1.); c,al=reline(c,al,3,10.,.86); wr('p_head8',c,al)
def body(): torso(); arms(); palm(); legs(); head()
# ------------------------------------------------------------------ where the light falls
def hatch(H,W,s,an):
    Y,X=np.mgrid[0:H,0:W].astype(np.float32); r=math.radians(an); v=X*math.sin(r)+Y*math.cos(r)+5*np.sin(X/57+Y/91); return .5+.5*np.sin(v*2*math.pi/s)
def km(n,m,al): cv2.imwrite(O+'k_'+n+'.png',(np.dstack([m,m,m,al]).clip(0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,3])
def engrave(m,s,an,al): h=hatch(*m.shape,s,an); return np.clip(.5*m+.5*ss(0,1,(m-.10)*1.25+(h-.5)*.55*np.exp(-((m-.45)/.24)**2)),0,1)
def masks():
    P=json.load(open(D+'rig.json'))['parts']; L={k:D+v['img'] for k,v in P.items()}; L.update({n:O+n+'.png' for n in('p_torso8','p_armN8','p_foreN8','p_armF8','p_foreF8','p_palm8','p_leg8','p_hips8','p_head8','p_hoseL','p_hoseR','p_shoe')}); L['fist8']='assets/cut/fool/motley/handL_v4.png'
    for k,f in L.items():
        if k in('eyes','brows','mouth','m_eyes','m_brows','m_mouth') or k in('torso','head','hips','legL','armL','armR','foreL','foreR','handR','handL','shinL','shinR','robe','crown') or P.get(k,{}).get('grp') in('robe','crown','compass'): continue
        a=cv2.imread(f,-1).astype(np.float32)/255; al=a[...,3]; H,W=al.shape; X=np.arange(W,dtype=np.float32)[None]; on=al>.5
        if not on.any(): continue
        xl=np.where(on.any(1),on.argmax(1),W/2).astype(np.float32); xr=np.where(on.any(1),W-on[:,::-1].argmax(1),W/2+1).astype(np.float32); xl=G(xl[:,None],9); xr=G(xr[:,None],9); u=(X-xl)/np.maximum(xr-xl,8); big=3 if k.startswith('m_') and P[k].get('scale',1)<.5 else 1; s=9*(3 if k=='p_head8' or big==3 else 3.4 if k in('p_palm8','fist8') else 1)
        if k=='p_head8':
            Y,XX=np.mgrid[0:H,0:W].astype(np.float32); el=lambda x,y,a_,b_,r=0.:(lambda dx,dy,c,z:np.hypot((dx*c+dy*z)/a_,(-dx*z+dy*c)/b_))(XX-x,Y-y,math.cos(math.radians(r)),math.sin(math.radians(r)))
            m=.95*ss(1.15,.35,el(170,420,300,210))+.95*ss(1.2,.5,el(190,690,190,130,-30))+.85*ss(1.15,.4,el(480,680,150,130))+.80*ss(1.2,.4,el(200,900,200,190))+.35*ss(760,150,XX); m*=1-.75*ss(1.1,.4,el(330,790,60,90,30)); m*=1-.55*ss(1.,.3,el(330,560,70,60)); m*=1-.85*ss(1160,1060,Y)*ss(640,700,XX)*0; hood=XX>700+30*np.sin(Y/200); m=np.where(hood,.32*ss(1300,760,XX)*ss(200,900,Y),m)
        elif k=='p_torso8': Y=np.arange(H,dtype=np.float32)[:,None]; m=1.05*ss(.66,.10,u)*(.55+.45*ss(640,200,Y))
        elif k=='p_palm8': m=np.full((H,W),.92,np.float32)*ss(1.5,.55,u)
        elif k=='fist8': m=ss(.85,.15,u)
        elif k=='m_stick': m=ss(.95,.25,u)
        elif k=='m_head': m=.9*ss(.95,.10,np.broadcast_to(u,(H,W)))
        else: m=.95*ss(.62,.06,u)
        m=np.broadcast_to(np.asarray(m,np.float32),(H,W)).clip(0,1.); km(k,engrave(m,s,58,al),al)
    print('masks')
def turf():
    """drawn grass for the meadow: combed by the wind in patches, short on the ridge and long near us, leaning blades of every height against the light, a few flowers"""
    import skia; from bake_r4 import ribbon,surf,noise
    b=cv2.imread(O+'g_slope.png',-1).astype(np.float32)/255; g=cv2.imread(O+'g_slope_g.png',-1).astype(np.float32)/255; h0,w0=b.shape[:2]; K=1.55; W,H=int(w0*K),int(h0*K*.60); r=np.random.default_rng(12); al=b[...,3]; k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61)); a2=G(cv2.morphologyEx(np.pad(al,80,mode='edge'),cv2.MORPH_OPEN,k)[80:-80,80:-80],2.5)      # the row of little teeth on the ridge goes
    lo=np.dstack([G(b[...,i]*al,16)/(G(al,16)+1e-3) for i in range(3)]); L=lo@np.array([.11,.59,.30],np.float32); n1=noise((h0,w0),34,3); n2=noise((h0,w0),90,5); base=lo*(1+.16*n1+.10*n2).clip(.55,1.5)[...,None]*.80+ (b[...,:3]-lo)*.22*al[...,None]
    def put(n,c,a): cv2.imwrite(O+n+'.png',(np.dstack([c,a]).clip(0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,3]); print(n,a.shape)
    put('g_slope8',base,a2); gl=G(g[...,0]*al,14)/(G(al,14)+1e-3); put('g_slope8_g',np.repeat((gl*(1+.2*n1)*.72)[...,None],3,2),a2)
    top=(a2>.5).argmax(0).astype(np.float32); top=G(top[None],2)[0]; wind=noise((h0,w0),70,8); cl=noise((h0,w0),24,9); A,S,c=surf(W,H); A2,S2,c2=surf(W,H); T=[]
    for i in range(30000):
        x=r.uniform(0,w0-1); xi=int(x); v=r.uniform(0,.60)**1.05; y=v*h0
        if y<top[xi]+3: continue
        yi=min(h0-1,int(y)); path=ss(.27,.36,L[yi,xi])
        if r.uniform()<path*.80 or r.uniform()>.35+.65*ss(-1.2,.6,cl[yi,xi]): continue
        T.append((y,x,yi,xi,path))
    for x in np.arange(0,w0,2.1): xi=int(x); T.append((float(top[xi])+r.uniform(-1,5),x,min(h0-1,int(top[xi])+6),xi,-1.)) if r.uniform()<.30+.6*ss(-.8,.8,cl[min(h0-1,int(top[xi])+6),xi]) else None
    T.sort(); print(len(T),'tufts')
    for y,x,yi,xi,path in T:
        v=y/h0; ln=float(np.interp(v,[.02,.12,.25,.40,.60],[13,17,25,36,50]))*(.55+.8*r.uniform()); ridge=path<0
        if ridge: ln=float(10+22*r.uniform()**2.2)
        nb=int(r.integers(2,4) if ridge else r.integers(4,8)); C=lo[yi,xi][::-1]; lt=float(gl[yi,xi]); lean=8+24*float(wind[yi,xi]).__float__()*.8+r.normal()*6; lit=float(ss(-.4,1.5,cl[yi,xi]+.5*r.normal()))
        for j in range(nb):
            u=(j-(nb-1)/2)/max(1,nb/2); bx,by=x*K+u*ln*.42+r.normal()*2,y*K+r.normal()*2; z=r.uniform(); kind=0 if z<.42 else 1 if z<.80 else 2; an=lean+u*20+r.normal()*8; l=ln*(1-.25*abs(u))*(.7+.55*r.uniform()); w=float(np.interp(ln,[8,60],[1.5,3.1])); bd=(.18+.10*r.normal())*l*(1 if lean>0 else -1)
            f=[.34+.12*r.uniform(),.80+.25*r.uniform(),1.25+.75*lit*r.uniform()][kind]; co=C*f*np.array([[.85,1.,1.],[1.,1.05,.92],[1.14,1.10,.80]][kind]); a_=[.80,.62,.72][kind]; e=[.02,.30,.85][kind]*min(1.,lt*1.25+.05)
            if ridge: co=C*(.45+.35*r.uniform()); e=.55*r.uniform(); a_=.92
            ribbon(c,bx,by,l,an,w,bd,(*[float(q_) for q_ in np.clip(co,0,1)],a_)); ribbon(c2,bx,by,l,an,w,bd,(e,e,e,a_))
    cx=[(float(r.uniform(60,w0-60)),float(r.uniform(.10,.56))) for _ in range(26)]
    for x0,v0 in cx:      # flowers, in small families
        col=[(.62,.63,.52),(.62,.63,.52),(.50,.17,.10),(.60,.47,.16),(.30,.42,.56)][int(r.integers(0,5))]
        for _ in range(int(r.integers(2,6))):
            x,y=x0+r.normal()*34,(v0*h0+r.normal()*13); xi,yi=int(np.clip(x,0,w0-1)),int(np.clip(y,0,h0-1))
            if y<top[xi]+16: continue
            R=float(np.interp(y/h0,[.05,.3,.6],[3.0,4.8,8.0])); st=R*3.2; X,Y=x*K,y*K; ribbon(c,X,Y,st,r.normal()*9,1.6,r.normal()*3,(.10,.17,.11,.9)); ex,ey=X+r.normal()*2,Y-st
            for cc,kk in((c,1.),(c2,.7)):
                for m in range(5): t=m*1.2566+.4; cc.drawOval(skia.Rect.MakeXYWH(ex+math.cos(t)*R*.62-R*.46,ey+math.sin(t)*R*.50-R*.38,R*.92,R*.76),skia.Paint(Color4f=skia.Color4f(*[float(q_*kk*(.85+.1*(m%3))) for q_ in col],1.),AntiAlias=True))
                cc.drawCircle(ex,ey,R*.30,skia.Paint(Color4f=skia.Color4f(.42*kk,.30*kk,.09*kk,1.),AntiAlias=True))
    from bake_r4 import out
    del S,S2; out('g_blades8',A); out('g_blades8_g',A2)
def spots():
    """a pale ring in the leaves that looked like an eye, and scratches on the middle trunk that looked like writing: covered with the same leaves and bark. Always starts from before_r8/"""
    for n in('f_crown','f_crown_g'):
        a=cv2.imread(O+'before_r8/'+n+'.png',-1).astype(np.float32)/255; H,W=a.shape[:2]; Y,X=np.mgrid[0:H,0:W].astype(np.float32); m=ss(1.15,.75,np.hypot((X-110)/125,(Y-985)/95))[...,None]; src=np.roll(a,(60,-330),(0,1)); pre=a.copy(); pre[...,:3]*=a[...,3:]; sp=src.copy(); sp[...,:3]*=src[...,3:]; o=pre*(1-m)+sp*m; o[...,:3]/=o[...,3:]+1e-4; cv2.imwrite(O+n+'.png',(o.clip(0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,3])
    for n in('t_left2','t_left2_l','t_left2_r'):
        a=cv2.imread(O+'before_r8/'+n+'.png',-1).astype(np.float32)/255; H,W=a.shape[:2]; v=(np.arange(H)/H)[:,None]; m=(ss(.66,.70,v)*ss(.92,.88,v))[...,None]; c=a[...,:3]; L=c@np.array([.11,.59,.30],np.float32); lo=G(L,16); d=L-lo; g=G(q.normal(size=(H,W)).astype(np.float32),1.0); g=cv2.GaussianBlur(g,(0,0),sigmaX=.6,sigmaY=6); g/=g.std(); L2=lo+np.clip(d,-.030,.022)*.55+lo*.07*g; c2=c*((L2.clip(0)+.003)/(L+.003))[...,None]; a[...,:3]=c*(1-m)+c2*m; cv2.imwrite(O+n+'.png',(a.clip(0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,3])
if __name__=='__main__':
    w=sys.argv[1:] or ['body','masks','turf','spots']
    if 'body' in w: body()
    if 'palm' in w: palm()
    if 'torso' in w: torso()
    if 'arms' in w: arms()
    if 'masks' in w: masks()
    if 'turf' in w: turf()
    if 'spots' in w: spots()
