"""Plates of s35 (processor only): python -m kit.gpuq cpu "s35 bake" -- .venv/Scripts/python.exe scenes/s35/bake.py [land far sky round things cards]   -> assets/plates/s35"""
import sys,os; os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); sys.path[:0]=['.','scenes/s35']
import numpy as np,cv2; from PIL import Image; Image.MAX_IMAGE_PIXELS=None; cv2.setNumThreads(4)
P='assets/plates/s35/'; W=sys.argv[1:] or ['land','far','sky','round','things','cards']; rd=lambda f,m='RGB':np.asarray(Image.open(f).convert(m)).astype('f4')/255
def save(a,n,q=94): a=(np.clip(a,0,1)*255+.5).astype('u1'); im=Image.fromarray(a); im.save(P+n,**({'quality':q} if n.endswith('jpg') else {})); print(n,a.shape,flush=True)
def fr(shape,cell,seed,oct=4):
    r=np.random.default_rng(seed); h,w=shape; o=np.zeros((h,w),'f4'); k=1.
    for i in range(oct): c=max(2,cell/2**i); q=r.normal(size=(int(h/c)+4,int(w/c)+4)).astype('f4'); o+=k*cv2.resize(q,(w,h),interpolation=cv2.INTER_CUBIC); k*=.55
    return o/o.std()
def vell(h,w):
    v=rd('assets/plates/s15/land_back.jpg'); v=np.tile(v,(1+h//v.shape[0],1+w//v.shape[1],1))[:h,:w]; v=cv2.GaussianBlur(v,(0,0),.8); return v/v.mean((0,1))*np.array([.90,.845,.725],'f4')
def ink(c,s=1.):
    "the first pen drawing under the paint"
    l=c@np.array([.3,.59,.11],'f4'); f=lambda k:cv2.GaussianBlur(l,(0,0),k*s); q=np.clip((f(3.2)-f(.8))*11.-.12,0,1)*.75+np.clip((f(9)-f(1.6))*3.2-.10,0,1)*.32; return np.clip(q+np.clip((np.abs(c-cv2.GaussianBlur(c,(0,0),2.5*s)).sum(2)-.18)*1.8,0,1)*.2,0,.8)
def bare(c,s=1.,dark=0.): q=ink(c,s)[...,None]; return vell(*c.shape[:2])*(1-dark)*(1-q)+np.array([.34,.19,.11],'f4')*q
if 'land' in W:          # the fields seen from above: x -120..120, y 20..181 (34.1 px a unit in the scan, here 25.6)
    L=rd('assets/plates/s15/land2.jpg')[2700:8192]; L=cv2.resize(L,(6144,4119),interpolation=cv2.INTER_AREA); m=L.mean(2,keepdims=True)
    L=np.clip(m+(L-m)*1.05,0,1); n=fr(L.shape[:2],900,2)[...,None]; L=L*(1+.10*n)          # large soft patches of light: clouds over the fields
    # the painting from s15 has trees seen from the side; near us they would lie flat in the grass: cover them with a piece of the field beside them
    B0,B1=int(50*25.6),int((1-65/161)*4119)
    for x0,y0,x1,y1,dx,dy in ((1000,465,1115,565,130,0),(1030,555,1125,640,0,-95),(1125,600,1240,745,0,-112),(1080,195,1230,312,0,-130),(1035,280,1115,370,0,-140),(1235,200,1425,335,0,112),(1405,255,1605,385,-172,102),(1445,345,1585,475,-195,0),(400,210,550,312,0,-120),(285,280,400,390,112,40)):
        x0,x1=[B0+2*v for v in(x0,x1)]; y0,y1=[B1+2*v for v in(y0,y1)]; h,w=y1-y0,x1-x0; Y,X=np.mgrid[0:h,0:w]; m=np.clip(np.minimum(np.minimum(X,w-1-X),np.minimum(Y,h-1-Y))/22.+.35*fr((h,w),30,x0),0,1)[...,None]*(np.minimum(np.minimum(X,w-1-X),np.minimum(Y,h-1-Y))>1)[...,None]
        L[y0:y1,x0:x1]=L[y0:y1,x0:x1]*(1-m)+L[y0+2*dy:y1+2*dy,x0+2*dx:x1+2*dx].copy()*m
    # the soft band along the river becomes short strokes of the brush
    rv=((cv2.GaussianBlur(L[...,2]-L[...,0],(0,0),14)>.02)*255).astype('u1'); d=np.minimum(cv2.distanceTransform(rv,cv2.DIST_L2,5),1e4)+cv2.distanceTransform(255-rv,cv2.DIST_L2,5); wt=np.clip((62-d)/22,0,1).astype('f4'); h,w=L.shape[:2]; g=np.random.default_rng(6); j=lambda k:cv2.warpAffine(cv2.resize(g.normal(size=(h//8+1,w//26+1)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC),np.float32([[1,.0,0],[.12*k,1,0]]),(w,h),borderMode=cv2.BORDER_REFLECT)
    yy,xx=np.mgrid[0:h,0:w].astype('f4'); L=cv2.remap(L,xx+wt*np.clip(j(1),-1.6,1.6)*13,yy+wt*np.clip(j(-1),-1.6,1.6)*11,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)*(1+.16*wt*np.clip(j(1),-1.4,1.4))[...,None]
    save(L,'land.jpg'); save(bare(L,1.5),'land_bare.jpg')
if 'far' in W:          # the distance: city, harbour, mountains
    a=rd('research/raw/landscapes/bles_john_baptist_cleveland.jpg'); s=a[1000:2900,2060:9000]; s=cv2.resize(s,(4600,1259),interpolation=cv2.INTER_AREA); H,WW=s.shape[:2]
    m=s.mean(2,keepdims=True); s=np.clip((m+(s-m)*1.0)*np.array([1.12,1.12,1.28],'f4')+.02,0,1); y=np.arange(H)[:,None]/H; al=np.clip((y-.02)/.17,0,1); al=al*al*(3-2*al)*np.ones((1,WW)); al*=np.clip((1-y)/.10+.04*fr((H,WW),160,4),0,1)
    save(np.dstack([s,al]),'far.png'); q=ink(cv2.GaussianBlur(s,(0,0),2.2),2.6)[...,None]*.85; b=vell(H,WW)*(1-q)+np.array([.34,.19,.11],'f4')*q; lum=cv2.GaussianBlur(s.mean(2),(0,0),14); al2=al*np.clip((y-.10)/.02,0,1); save(np.dstack([b,al]),'far_bare.png')
    sk=a[0:1330,1700:9000]; sk=cv2.resize(sk,(4096,746),interpolation=cv2.INTER_AREA); m=sk.mean(2,keepdims=True); sk=np.clip(m+(sk-m)*1.15,0,1)*np.array([1.02,1.02,1.20],'f4'); save(sk,'day.jpg')
if 'sky' in W:          # the sky that the loom makes: brush strokes that all point to the middle, in rings of light and dark blue (thinking of Hablik)
    sys.path.insert(0,'scenes/s13'); from sky import brush,lapis
    N=2800; r=np.random.default_rng(8); q=N//2; yy,xx=np.mgrid[0:N,0:N].astype('f4'); d=np.hypot(xx-q,yy-q); RB=[(0,.10),(150,.16),(285,.30),(330,.62),(420,.74),(500,.60),(570,.32),(690,.24),(760,.36),(850,.55),(940,.42),(1040,.20),(1250,.10),(1500,.03)]
    band=lambda x:np.interp(x,[b[0] for b in RB],[b[1] for b in RB]); an=np.arctan2(yy-q,xx-q); wob=22*np.sin(an*5+1)+14*np.sin(an*9+2)
    im=(lapis(band(d+wob)*.9)).astype('f4'); BR=[brush(20+i,w=260,h=40) for i in range(10)]
    def put(x,y,a,L,w,col,op):
        global im
        b=BR[r.integers(10)]; h0,w0=b.shape[:2]; sx,sy=L/w0,w/40.; c,s_=np.cos(a),np.sin(a); R_=int(L*.55+w); x0,y0=int(x)-R_,int(y)-R_
        if x0<0 or y0<0 or x0+2*R_>=N or y0+2*R_>=N: return
        M=np.array([[c*sx,-s_*sy,0],[s_*sx,c*sy,0]]); M[:,2]=np.array([x-x0,y-y0])-M[:,:2]@np.array([w0/2,h0/2]); k=cv2.warpAffine(b,M,(2*R_,2*R_),flags=cv2.INTER_AREA).astype('f4')/255; al=k[...,3:]*op; im[y0:y0+2*R_,x0:x0+2*R_]=im[y0:y0+2*R_,x0:x0+2*R_]*(1-al)+np.clip(col*(k[...,:1]*1.22),0,1)*al
    for n,L0,w0,op in ((7000,170,26,.85),(12000,110,13,.85),(9000,70,6,.9)):
        dd=np.sqrt(r.random(n))*1340; aa=r.random(n)*2*np.pi
        for e,a in zip(dd,aa):
            wb=22*np.sin(a*5+1)+14*np.sin(a*9+2); v=band(e+wb+r.normal(0,34)); col=lapis(np.clip(v+r.normal(0,.045),0,1)); L=L0*(.55+.8*r.random())*min(1.,.35+e/500); put(q+e*np.cos(a),q+e*np.sin(a),a+r.normal(0,.05)+(np.pi if r.random()<.5 else 0),L,w0*(.6+.8*r.random()),col,op)
    # stars and small worlds: dots of thick paint, never on the leaves' ring too densely
    PC=np.array([[1.,.93,.70],[.98,.78,.30],[.95,.52,.16],[.93,.95,.98],[.80,.24,.12],[.30,.50,.36]],'f4')
    for i in range(1500):
        e=np.sqrt(r.random())*1360; a=r.random()*6.283
        if e<300 or (e<520 and r.random()<.6): continue
        x,y=q+e*np.cos(a),q+e*np.sin(a); k=r.choice(6,p=[.34,.24,.13,.21,.04,.04]); R_=1.1+4.2*r.random()**4; c=PC[k]; cv2.circle(im,(int(x*16),int(y*16)),int(R_*16),c.tolist(),-1,cv2.LINE_AA,4); 
        if R_>2.4: cv2.circle(im,(int((x-R_*.25)*16),int((y-R_*.3)*16)),int(R_*.45*16),np.clip(c*1.15+.12,0,1).tolist(),-1,cv2.LINE_AA,4)
    for i in range(34):          # worlds
        e=560+780*r.random()**.8; a=r.random()*6.283; x,y=q+e*np.cos(a),q+e*np.sin(a); R_=8+17*r.random()**2; c=PC[r.choice(6,p=[.3,.22,.2,.12,.08,.08])]; x0,y0=int(x-R_*2.4),int(y-R_*2.4); S=int(R_*4.8)
        if min(x0,y0)<0 or max(x0,y0)+S>=N: continue
        Y,X=np.mgrid[0:S,0:S].astype('f4'); X=X+x0-x; Y=Y+y0-y; dd=np.hypot(X,Y); t_=r.random()*3; st=fr((S,S),7,i,2); lon=(X*np.cos(t_)+Y*np.sin(t_)); sh=np.clip(.62+.45*(-X*.6-Y*.8)/R_+.10*np.sin(lon*2.2/R_*3+st*.6)+.05*st,.12,1.2); al=np.clip(R_-dd,0,1)[...,None]; hal=np.exp(-((dd-R_*1.45)/(R_*.22))**2)[...,None]*.5
        s_=im[y0:y0+S,x0:x0+S]; s_=s_*(1-hal)+np.array([.62,.72,.95],'f4')*hal; im[y0:y0+S,x0:x0+S]=s_*(1-al)+np.clip(c*sh[...,None],0,1)*al
        if i%4==0:
            ov=im[y0:y0+S,x0:x0+S].copy(); cv2.ellipse(ov,(int(S/2),int(S/2)),(int(R_*2.0),int(R_*.55)),np.degrees(t_),0,360,(.93,.86,.66),max(1,int(R_*.16)),cv2.LINE_AA); im[y0:y0+S,x0:x0+S]=ov
    save(im,'night.jpg')
if 'round' in W:          # the land as a small round world. Its middle is a river that comes to rest; things stand with their feet to the middle
    L=rd('assets/plates/s15/land2.jpg'); N=4096; yy,xx=np.mgrid[0:N,0:N].astype('f4'); x=(xx+.5)/N*2-1; y=(yy+.5)/N*2-1; r=np.hypot(x,y); a=np.arctan2(y,x); G=.60; ph=np.random.default_rng(3).random(6)*6.28
    q=a+np.radians(165)*np.clip(1-r/G,0,1); rr=r/G; im=cv2.remap(L,(3550+1750*rr*np.cos(q)).astype('f4'),(4750+1750*rr*np.sin(q)).astype('f4'),cv2.INTER_LINEAR); m=im.mean(2,keepdims=True); im=np.clip(m+(im-m)*1.12,0,1)
    im=im*(1.06-.22*np.clip((r-.42)/.18,0,1))[...,None]
    # the sky round it: the pale edge of the day, painted clouds, then ultramarine, then the first stars
    D=rd(P+'day.jpg'); SK=np.concatenate([D[:,200:3900],D[:,200:3900][:,::-1]],1); v=(r-G)/(1-G); sk=cv2.remap(SK,((a/(2*np.pi)+.4)%1.*(SK.shape[1]-1)).astype('f4'),((1-np.clip(v*1.05,0,1))*(SK.shape[0]*.96)).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    base=np.stack([np.interp(v,[0,.10,.34,.66,1.],c) for c in((.95,.74,.38,.14,.045),(.91,.86,.60,.29,.085),(.78,.92,.88,.62,.30))],-1).astype('f4'); g=sk.mean(2,keepdims=True); g=(g-cv2.GaussianBlur(g[...,0],(0,0),60)[...,None]); sky=np.clip(base*(1+.9*g)+.20*np.clip(g,0,1),0,1)
    rg=np.random.default_rng(11)
    for i in range(420):
        e=.86+.135*rg.random()**.7; b=rg.random()*6.283; cv2.circle(sky,(int((e*np.cos(b)+1)*N/2*16),int((e*np.sin(b)+1)*N/2*16)),int((2+6*rg.random()**3)*16),(1.,.88,.55) if i%3 else (1.,1.,.95),-1,cv2.LINE_AA,4)
    edge=G+.008*sum(np.sin((3+2*i)*a+ph[i])/(1+.4*i) for i in range(6)); m=np.clip((r-edge)/.004,0,1)[...,None]; im=im*(1-m)+sky*m; MA=1-m[...,0]; im*=(1-.32*np.exp(-((r-edge)/.018)**2)*(r<edge))[...,None]
    def put(f,ang,rad,h,flip=0,tint=1.,sat=1.):          # ang in degrees: 0 = top of the round, clockwise
        global im,MA
        p=rd(f,'RGBA')*np.array([1,1,1,1],'f4'); g=p[...,:3].mean(2,keepdims=True); p[...,:3]=np.clip((g+(p[...,:3]-g)*sat)*tint,0,1); p[...,:3]=np.clip(p[...,:3]+(p[...,:3]-cv2.GaussianBlur(p[...,:3],(0,0),p.shape[0]*.012))*1.1,0,1) if h>.1 else p[...,:3]; H_,Wd=p.shape[:2]; s=h*N/2/H_; b=np.radians(ang-90); c,s_=np.cos(b),np.sin(b); e=-1 if flip else 1
        if s<.6: p=cv2.resize(p,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); H_,Wd=p.shape[:2]; s=1.
        p[...,:3]*=p[...,3:]; cx,cy=N/2+c*rad*N/2,N/2+s_*rad*N/2; M=np.array([[-s_*s*e,-c*s],[c*s*e,-s_*s]]); o=np.array([cx,cy])-M@np.array([Wd/2,H_*.975]); w=cv2.warpAffine(p,np.c_[M,o],(N,N),flags=cv2.INTER_LINEAR); al=w[...,3:]; sh=cv2.GaussianBlur(np.roll(al[...,0],(12,12),(0,1)),(0,0),11)[...,None]*.38; im=im*(1-sh*(1-al)); im=im*(1-al)+w[...,:3]; MA=MA*(1-al[...,0])+al[...,0]
    K='assets/cut/s02/'; Q='assets/plates/s02/'; V='assets/plates/s33/'
    T=[(Q+'clump.png',-46,.585,.155),(Q+'clump_c.png',38.5,.585,.13),('assets/cut/s15/p_castle.png',18,.572,.288,0,np.array([1.02,.90,.76],'f4'),1.35),(Q+'house_done.png',-33,.588,.105,0,1.06),(K+'tree_round.png',-26.8,.572,.045),(K+'tree_round.png',-38.6,.570,.055),('assets/cut/s06/maytree.png',0.5,.588,.15),(K+'tree_round.png',33.5,.578,.05),
       (K+'tree_flora3.png',49,.59,.17),(Q+'clump_a.png',62,.588,.14),(V+'chapel.png',80,.588,.19),(Q+'clump_c.png',97,.588,.12,1),(K+'moathouse.png',117,.588,.18,0,1.1),(K+'tree_flora3.png',135,.59,.15,1),(Q+'clump_a.png',152,.588,.15,1),
       ('assets/cut/s02/barn_may.png',178,.590,.125,0,1.12),(Q+'clump_a.png',201,.588,.12,1),(K+'tree_flora3.png',217,.59,.16),(K+'house.png',235,.588,.12,1,1.15),('assets/cut/s06/maytree.png',253,.588,.16),(Q+'clump_c.png',266,.588,.12),(Q+'clump.png',281,.588,.15,1),(K+'tree_flora3.png',298,.59,.17,1),
       (K+'tree_round.png',4.5,.566,.036),(K+'tree_round.png',8.5,.557,.030),(K+'tree_round.png',12,.553,.034),(Q+'clump.png',16,.550,.034),(K+'tree_round.png',20,.551,.030),(Q+'clump_a.png',24,.554,.036),(K+'tree_round.png',28,.560,.034),(K+'tree_round.png',31.5,.566,.040),(K+'sheep1.png',12,.525,.036),(K+'sheep3.png',17,.505,.040),(K+'sheep2.png',7,.51,.040),(K+'horses.png',93,.50,.075),(K+'sower.png',160,.49,.085),(K+'shepherd.png',215,.49,.08),(K+'sheep1.png',222,.47,.035),(K+'sheep3.png',208,.45,.035),(K+'whitehorse.png',262,.50,.08),
       (K+'tree_round.png',128,.40,.07),(K+'tree_round.png',40,.44,.075),(K+'house.png',300,.41,.085),(K+'tree_round.png',309,.42,.07),(K+'tree_round.png',240,.36,.065),(K+'tree_round.png',188,.40,.07)]
    for z in sorted(T,key=lambda z:(z[2]<.55,z[2]*0)): put(*z)
    save(np.dstack([im]),'round.jpg',95); Image.fromarray((np.clip(MA,0,1)*255+.5).astype('u1')).resize((2048,2048),Image.BOX).save(P+'round_a.png'); Image.fromarray((np.clip(cv2.resize(im,(1100,1100),interpolation=cv2.INTER_AREA),0,1)*255).astype('u1')).save('out/check/s35/round.jpg')
if 'things' in W:          # what stands on the land: painted, and as bare vellum with the first drawing
    os.makedirs(P+'t',exist_ok=True)
    for f in ['assets/plates/s02/clump.png','assets/plates/s02/clump_a.png','assets/plates/s02/clump_b.png','assets/plates/s02/clump_c.png','assets/cut/s06/maytree.png','assets/cut/s02/tree_flora3.png','assets/plates/s33/castle.png','assets/plates/s02/house_done.png','assets/plates/s33/chapel.png','assets/cut/s02/moathouse.png','assets/cut/s02/sheep1.png','assets/cut/s02/sheep3.png','assets/cut/s02/horses.png','assets/cut/s02/tree_round.png','assets/cut/s02/skiff.png']:
        a=rd(f,'RGBA'); k=min(1.,420/a.shape[0]); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); n=os.path.basename(f)[:-4]; al=a[...,3]; b=bare(a[...,:3]*al[...,None]+.7*(1-al[...,None]),.8); ed=np.clip(al-cv2.erode(al,np.ones((3,3)),iterations=2),0,1); b=b*(1-.55*ed[...,None]); save(a,f't/{n}.png'); save(np.dstack([b,al]),f't/{n}_bare.png')

if 'cards' in W:          # the leaves, 512 x 1280: 0..2 with writing, 3..18 each with the painted thing it has taken, on a ground of gold leaf or lapis. Line work of s33. Knot at the top; the picture stands with its feet to the knot
    G=[cv2.resize(rd(f'assets/plates/s33/w/gold{k}.png','L'),(512,1280),interpolation=cv2.INTER_AREA) for k in(1,2,5)]; SH=cv2.resize(rd('assets/plates/s33/w/shape.png','L'),(512,1280),interpolation=cv2.INTER_AREA); AT=rd('assets/plates/s33/w/atlas.png','L'); GO=np.array([.93,.70,.32],'f4'); yy,xx=np.mgrid[0:1280,0:512].astype('f4'); out=[]
    base=np.array([.060,.054,.078],'f4')*(1+.10*fr((1280,512),60,5))[...,None]; X0,X1,Y0,Y1=54,458,592,1226
    def fin(c,k): g=np.clip(G[k]*1.15,0,1)[...,None]; c=c*(1-g)+GO*(.88+.12*np.sin(xx*.02+yy*.013))[...,None]*g; return np.dstack([c,SH])
    for k in range(3):
        c=base.copy(); a=AT[:,k*15:k*15+15]
        for j in range(20):
            for i in range(15):
                x,y=X0+(i+.5)*(X1-X0)/15,Y0+(j+.5)*(Y1-Y0)/20
                if a[j,i]>.1: cv2.circle(c,(int(x*16),int(y*16)),int(11.5*16),GO.tolist(),-1,cv2.LINE_AA,4); cv2.circle(c,(int(x*16),int(y*16)),int(8.6*16),(1.,.93,.74),-1,cv2.LINE_AA,4)
                else: cv2.circle(c,(int(x*16),int(y*16)),int(2.4*16),(GO*.6).tolist(),-1,cv2.LINE_AA,4)
        out.append(fin(c,k))
    A2='assets/cut/s02/'; T2=P+'t/'; PI=[(T2+'castle.png',0),(T2+'maytree.png',0),(A2+'sheep1.png',1),(T2+'house_done.png',1),(T2+'tree_flora3.png',0),(A2+'whitehorse.png',1),(T2+'chapel.png',1),(T2+'clump.png',0),(T2+'skiff.png',1),(A2+'moathouse.png',1),(A2+'pig1.png',1),(T2+'clump_a.png',0),(A2+'sheep3.png',1),(A2+'barn_may.png',1),(T2+'tree_flora3.png',0),(A2+'sheep2.png',1)]
    for n,(f,lap) in enumerate(PI):
        k=n%3; c=base.copy(); w,h=X1-X0,Y1-Y0; gr=(np.array([.07,.16,.46],'f4') if lap else np.array([.86,.62,.24],'f4'))*(1+.07*fr((h,w),50,n))[...,None]
        for j in range(20):
            for i in range(15): cv2.circle(gr,(int((i+.5)*w/15*16),int((j+.5)*h/20*16)),int(3.*16),((.80,.62,.30) if lap else (.60,.38,.12)),-1,cv2.LINE_AA,4)
        p=rd(f,'RGBA'); a=p[...,3]; ys,xs=np.where(a>.3); p=p[ys.min():ys.max()+1,xs.min():xs.max()+1]; p[...,:3]*=p[...,3:]; s=min((w-22)/p.shape[1],(h*.80)/p.shape[0]); p=cv2.resize(p,(int(p.shape[1]*s),int(p.shape[0]*s)),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); H_,W_=p.shape[:2]; y=h-H_-(70 if 'skiff' not in f else 250); x=(w-W_)//2
        hill=np.clip((yy[:h,:w]-(h-(92 if 'skiff' not in f else 285)-18*np.sin(xx[:h,:w]/w*3.14)))/2,0,1)[...,None]; gr=gr*(1-hill)+np.array([.36,.50,.17] if 'skiff' not in f else [.22,.52,.56],'f4')*(1+.12*fr((h,w),14,n+40))[...,None]*hill          # a strip of meadow to stand on
        o=np.zeros((h,w,4),'f4'); o[y:y+H_,x:x+W_]=np.clip(p,0,1); g=o[...,:3]; m=g.mean(2,keepdims=True); g=np.clip((m+(g-m)*1.25)*1.18,0,1) if 'skiff' not in f else np.clip(g*3.2*np.array([1.25,.95,.62],'f4')+.10*o[...,3:],0,1)*o[...,3:]; gr=gr*(1-.45*cv2.GaussianBlur(o[...,3],(0,0),9)[...,None]*(1-o[...,3:])); gr=gr*(1-o[...,3:])+g; c[Y0:Y1,X0:X1]=gr[::-1,::-1]; out.append(fin(c,k))
    a=np.clip(np.stack(out),0,1); a[...,:3]*=a[...,3:]; np.save(P+'cards.npy',(a*255+.5).astype('u1')); print('cards',a.shape); sh=np.concatenate([np.concatenate(list(a[i:i+10,...,:3])+[np.zeros((1280,512,3),'f4')]*(10-len(a[i:i+10])),1) for i in(0,10)],0); save(cv2.resize(sh,(1800,900),interpolation=cv2.INTER_AREA),'../../../out/check/s35/r1/cards.jpg')
