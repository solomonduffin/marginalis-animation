"""second half of bake8: riders, hedge, water, reeds, bridge, swan (run through bake8.py)"""
from bake8 import *
import bake8 as _b
FLESH=np.array([201,166,138.],np.float32)
# ---------------------------------------------------------------- riders
def riders():
    # 1 the falconer has two arms: the rein arm is its own piece, the cloak is painted shut where it lay
    r,m=load('rider1'); arm=poly([(385,476),(400,480),(414,477),(440,469),(462,461),(478,458),(484,470),(482,494),(470,501),(436,503),(414,500),(398,502),(388,494)],.7); arm=np.minimum(arm,soft(sam('r1'))); arm=np.maximum(arm,poly([(390,482),(404,479),(416,482),(416,498),(400,500),(391,494)],.7)); put('r1_rein',E,arm)
    hole=B(grow(arm,4),1.); u=np.clip((yy-462)/42.,0,1)[...,None]; sk=np.median(E[510:560,430:470].reshape(-1,3),0); cl0=poly([(400,440),(495,440),(495,512),(400,512)]); fill=np.broadcast_to(np.array([134,34,56.])*(1-u)+sk*.92*u,E.shape)+strokes(E,(428,512,470,572),cl0,(30,36),9,seed=6); cl=poly([(406,452),(470,440),(486,455),(490,505),(424,508),(410,480)],1.); fill=fill*(1-np.clip((416-xx)/10.,0,1)[...,None]*.45)
    for p in([(424,464),(432,484),(436,506)],[(446,458),(450,480),(452,506)],[(468,452),(472,480),(474,506)]): k=B(line(curve(p),3),1.)*.55; fill=over(fill,np.broadcast_to(np.array([112,22,42.]),E.shape),k)
    q=over(r,fill,np.minimum(hole,cl)); m2=np.where((hole>.4)&(cl<.5)&(xx<414),0,m); put('rider1b',q,cv2.GaussianBlur(m2.astype(np.float32),(0,0),.5))
    # 2 the greeting arm: his own sleeve, longer, with a hand of the painter's size; grows out from behind the cloak
    y0,y1,x0,x1=368,440,312,384; c=E[y0:y1,x0:x1][:,::-1].copy(); a=np.minimum(soft(sam('r1')),poly([(314,366),(330,374),(374,386),(383,392),(383,430),(374,436),(318,414),(313,402)],.7))[y0:y1,x0:x1][:,::-1].copy(); h_,ha,(wx,wy)=hand(33,5,1.25); A=(np.broadcast_to(np.array([124,82,62.],np.float32),E.shape).copy(),np.zeros((PH,PW),np.float32))
    A=paste(h_,ha,A,aff(wx,wy,600,600,0)); s=1.22; Z=(np.broadcast_to(np.array([110,40,34.],np.float32),E.shape).copy(),np.zeros((PH,PW),np.float32)); Z=paste(c,a,Z,aff(70,22,600,602,-90+18,s)); al=X(A[1],Z[1]); put('greet',over(A[0],Z[0],Z[1]),al)      # wrist at 600,600, hand up
    # 3 his head turns: away, half, facing us, half the other way, to the boat
    y0,y1,x0,x1=280,398,368,504; h=E[y0:y1,x0:x1]; hm=load('r1_head')[1][y0:y1,x0:x1]; H,W=hm.shape; v,u=np.mgrid[0:H,0:W].astype(np.float32); cx,cy=426-x0,360-y0
    def bend(a,d,cx): k=np.clip(1-((u-cx)/40.)**2,0,1)**.7; return cv2.remap(a,(u-d*k).astype(np.float32),v,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    fl=lambda a: np.roll(a[:,::-1],int(round(2*(436-x0)-(W-1))),1); hf,mf=fl(h),fl(hm); cf=2*(436-x0)-cx
    t1,t3=bend(h,7,cx),bend(hf,-7,cf); k=np.clip((u-(436-x0))/5.+.5,0,1)[...,None]; both=np.maximum(hm,mf); full=lambda a,ma,b: a*ma[...,None]+b*(1-ma[...,None]); a0,b0=full(h,hm,hf),full(hf,mf,h); fa,fb=bend(a0,11,cx),bend(b0,-11,cf); mid=fb*(1-k)+fa*k      # hair of both sides, face in the middle
    face=bend(a0,10,cx); kf=np.clip((1-((u-(436-x0))/21.)**2-((v-(356-y0))/30.)**2)*4,0,1)[...,None]; mid=mid*(1-kf)+face*kf
    F3=np.zeros_like(E); M3=np.zeros((PH,PW),np.float32)
    m1=np.minimum(hm,bend(hm,7,cx)); m3=np.minimum(mf,bend(mf,-7,cf))
    for n,a,ma in(('r1_h1',t1,m1),('r1_h2',mid,both),('r1_h3',t3,m3),('r1_h4',hf,mf)): F3[y0:y1,x0:x1]=a; M3[y0:y1,x0:x1]=ma; put(n,F3,M3)
    # 4 the white horse gets the back half that the brown one hid
    r,m=load('horse1'); hoof=poly([(322,646),(328,630),(334,618),(342,614),(350,616),(352,624),(344,638),(332,650)],.8)*ss(lum,118,146); put('hoof1',E,hoof); hf=B(grow(hoof,3),1); r=over(r,np.broadcast_to(np.array([112,108,112.]),E.shape),hf*0); m=m*(1-hf)
    out=[(486,428),(518,428),(550,431),(582,441),(608,459),(628,486),(640,520),(644,560),(641,600),(634,660),(486,660)]; bk=poly(out,.8); fur=np.clip((strokes(E,(342,516,406,588),bk,(44,54),9,seed=8,gain=.85)@W3)[...,None],-17,20)*np.array([1.,.98,.94]); tone=np.median(E[560:600,350:400].reshape(-1,3),0).astype(np.float32)*.97; sh=1.02-.30*np.clip((xx-575)/70.,0,1)**1.5-.22*np.clip((yy-560)/80.,0,1); rump=np.broadcast_to(tone,E.shape)*sh[...,None]+fur*.9
    for i,(x,y) in enumerate(np.random.RandomState(3).uniform((506,434),(600,500),(34,2))): k=line([(x,y),(x+3,y+7)],2)*.4*poly(out,.8); rump=over(rump,np.broadcast_to(np.array([128,122,116.]),E.shape),k)
    strap=B(X(line(curve([(488,549),(580,548),(644,532)]),6),line([(530,550),(529,582)],5),line([(590,546),(592,574)],5),line([(618,540),(622,566)],4),line(curve([(560,430),(566,490),(560,548)]),5)),.7)*bk; rump=over(rump,strokes(E,(238,428,262,500),strap,(16,40),6,seed=2)*.4+np.array([156,92,50.]),strap); e=B(bk,.5)*(1-B(grow(bk,-3),1.3)); rump=over(rump,np.broadcast_to(np.array([104,92,82.]),E.shape),e*.55)
    keep=B(((m>.5)&(xx<560)&((yy>424)|(xx<520))).astype(np.float32),1.5)*np.clip((566-xx)/14.,0,1)*(yy<618); keep=np.maximum(keep,m*(xx<506)); q=over(rump,r,keep); q=over(q,r,(m*(xx<498)).astype(np.float32)); al=np.maximum(m*(xx<560),bk*(xx>494)); hd=poly([(386,481),(402,477),(421,479),(422,506),(398,505),(387,497)],1.); sd=poly([(400,470),(430,470),(430,510),(404,510)],1.2)[...,None]; q=over(q,np.broadcast_to(tone*.93,E.shape)*(1-sd)+np.array([60,52,50.])*sd,hd)
    # its tail: the brown horse's, in white
    T_=E[520:618,826:880]; tl=ss(T_[...,0]-T_[...,2],44,70)*poly([(8,14),(30,8),(48,60),(50,92),(36,96),(22,40),(10,30)],1,(98,54)); wt=(T_@W3)[...,None]*np.array([1.62,1.56,1.46]); A=paste(np.clip(wt,60,226).astype(np.float32),tl.astype(np.float32),(q,al.astype(np.float32)),aff(14,16,628,500,4,1.2)); put('horse1b',*A)
    r,m=load('rider2'); hoof=poly([(566,640),(572,624),(584,612),(600,612),(598,630),(586,644)],1.)*m; put('hoof2',E,hoof); junk=poly([(470,516),(556,520),(562,545),(557,575),(561,604),(470,604)],.7); put('rider2b',r,m*(1-B(grow(hoof,1),.8)*(yy>606))*(1-junk))
    # 5 the man on foot: the coat goes on below the parapet, folds and all
    r,m=load('footman'); ys=np.where(yy>598,598-8+np.abs(((yy-598)*.32+8)%32-16),yy); q=cv2.remap(r,xx,np.where(yy>600,600-np.minimum((yy-600)*.0,1),yy).astype(np.float32),cv2.INTER_LINEAR); body=poly([(956,585),(1068,585),(1080,640),(1086,715),(948,715),(950,640)],.8); base=np.median(E[560:590,985:1050].reshape(-1,3),0); low=np.broadcast_to(base,E.shape)*(1-.25*np.clip((yy-600)/110,0,1))[...,None]+strokes(E,(980,500,1050,596),body,(50,70),12,seed=6)
    for p in([(966,590),(964,650),(958,714)],[(990,592),(992,650),(990,714)],[(1016,590),(1020,650),(1024,714)],[(1044,588),(1050,650),(1058,714)]): k=B(line(curve(p),4),1.4)*.6; low=over(low,np.broadcast_to(np.array([120,30,46.]),E.shape),k)
    e=B(body,.6)*(1-B(grow(body,-3),1.2)); low=over(low,np.broadcast_to(np.array([96,28,40.]),E.shape),e*.6); up=m*np.clip((606-yy)/14.,0,1); put('footman8',over(low,r,up),X(m,body*(yy>588)))
# ---------------------------------------------------------------- the bower behind the musicians, thick again
def hedge():
    src=[]                                                             # whole handfuls of the painter's leaves
    for n,x0,y0,x1,y1 in(('b4',1690,798,1790,880),('b4',1700,860,1790,952),('b4',1700,930,1790,1040),('b5',1920,870,1986,980),('b5',1975,790,2045,900),('b5',2000,900,2045,1000),('b6',2190,880,2300,1010),('b3',1250,840,1340,960),('b3',1270,1000,1360,1100),('b2',870,910,960,1010),('b2',950,935,1040,1050),('b4',1580,860,1680,960)):
        mk=np.clip((G[...,1]-.5*(G[...,0]+G[...,2])-9)/7.,0,1)[y0:y1,x0:x1]; h,w=mk.shape; v,u=np.mgrid[-1:1:h*1j,-1:1:w*1j]; mk=mk*np.clip((1.05-(np.abs(u)**3+np.abs(v)**3))*5,0,1); mk=cv2.morphologyEx(mk.astype(np.float32),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)); src.append((E[y0:y1,x0:x1].copy(),B(mk,.6)))
    A=(np.broadcast_to(np.array([62,86,58.],np.float32),E.shape).copy(),np.zeros((PH,PW),np.float32)); r=np.random.RandomState(12)
    for i in range(26):                                                # stems first
        x=1420+i*25+r.uniform(-8,8); y1=1092-(x-1400)*.03; p=curve([(x,y1),(x+r.uniform(-14,14),1000),(x+r.uniform(-30,30),r.uniform(850,900))]); A=(over(A[0],np.broadcast_to(np.array([84,76,68.]),E.shape),line(p,r.choice([4,5,6]))),X(A[1],line(p,5)*.9))
    pts=[]
    for row,(y,st) in enumerate(((1040,66),(985,62),(930,60),(876,62),(826,68))):
        for x in np.arange(1405,2040,st): pts.append((x+r.uniform(-16,16)+(row%2)*30,y+r.uniform(-14,14),row))
    for x,y,row in pts:
        if row==4 and (x<1560 or r.rand()<.25): continue
        if row==3 and x<1500 and r.rand()<.5: continue
        if r.rand()<.14: continue
        c,m=src[r.randint(len(src))]; h,w=m.shape; dk=(.86,.92,.98,1.04,1.08)[row]*r.uniform(.94,1.06); A=paste(np.clip(c*dk,0,255),m,A,aff(w/2,h/2,x,y,r.uniform(-28,28),r.uniform(.78,1.02),r.choice([-1,1])))
    lim=poly([(1380,770),(2050,770),(2052,1075),(1990,1090),(1400,1110)],2.); put('hedge',A[0],A[1]*lim)
    # the back hoops go on behind the heads
    k=X(line(curve([(1813,800),(1806,850),(1806,940)]),14),line(curve([(1484,830),(1478,880),(1478,960)]),13),line([(1690,867),(2010,872)],8),line([(1790,824),(1975,826)],10)); col=np.array([98,88,80.],np.float32); put('hoops8',np.broadcast_to(col,E.shape),B(k,.6))
# ---------------------------------------------------------------- water: cool silver green, the painter's ripples as pieces, the boat stands on its head in it
def water():
    f=L+'water.png'; w=np.asarray(Image.open(f).convert('RGB')).astype(np.float32); near=np.clip((yy-1150)/330.,0,1)[...,None]; q=w*np.array([.925,.955,.965])*(1-near*.05); sl_=X(poly([(650,838),(716,838),(716,1200),(650,1200)],6),poly([(992,850),(1030,850),(1030,1060),(992,1060)],5))*np.interp(yy,[838,1000,1200],[.26,.18,.0]); q=q*(1-sl_[...,None]); 
    # soft upright strokes of light and shade over the open water
    r=np.random.RandomState(21); n=cv2.resize(r.normal(0,1,(12,PW//10)).astype(np.float32),(PW,PH),interpolation=cv2.INTER_CUBIC); n=B(n,1.5,30); q=q*(1+.028*n*np.clip((yy-800)/80,0,1))[...,None]; Image.fromarray(np.clip(q,0,255).astype(np.uint8)).save(L+'water8.png')
    # ripples: what is lighter than its surroundings, as a matte in silver grey
    def ripple(name,x0,y0,x1,y1,g=1.,edge=26,sg=7,src=E):
        c=src[y0:y1,x0:x1]; l=c@W3; hi=np.clip(np.clip((B(l,.5)-B(l,sg)-5)/24.,0,1)*g,0,1); h,w_=hi.shape; v,u=np.mgrid[0:h,0:w_]; fe=np.clip(np.minimum(np.minimum(u,w_-1-u)/edge,np.minimum(v,h-1-v)/(edge*.5)),0,1); a=np.zeros((h,w_,4),np.float32); a[...,:3]=np.array([222,227,214]); a[...,3]=hi*fe*255; Image.fromarray(a.astype(np.uint8)).save(C+name+'.png'); json.dump(dict(x=x0,y=y0,w=w_,h=h),open(C+name+'.json','w'))
    m8=np.asarray(Image.open(F+'m_boatall.png')).astype(np.float32)/255; ec=E.copy()
    ripple('ripA',300,1330,960,1452); ripple('ripC',650,1290,960,1440); ripple('bowwave',2150,1218,2360,1316,1.2,12,9); bw=np.asarray(Image.open(C+'bowwave.png')).copy(); lim=poly([(2168,1302),(2186,1274),(2250,1247),(2345,1230),(2362,1290),(2330,1313),(2170,1316)],3)[1218:1316,2150:2360]; bw[...,3]=(bw[...,3]*lim).astype(np.uint8); Image.fromarray(bw).save(C+'bowwave.png'); ripple('ripD',2230,790,2420,850,.8)
    # the reflection
    b,m=load('boat'); 
    for n in('flut','blue_head','jug','sleeve','lady_head','lady_hand','boatman8','bm_head','hedge'):
        try: a_,k=load(n); (b,m)=(over(b,a_,k),X(m,k)) if n!='hedge' else (over(a_,b,m),X(m,k))
        except FileNotFoundError: pass
    bot=np.interp(np.arange(PW),[684,794,941,1088,1323,1765,2059,2294,2480,2606],[1036,1166,1286,1339,1354,1346,1299,1198,1074,918]).astype(np.float32)
    line_=1346+(1346-bot)*.52; H_=230; d=np.arange(H_)[:,None].astype(np.float32); sy=(bot[None]-d*1.75-2); sx=np.broadcast_to(np.arange(PW)[None].astype(np.float32),sy.shape); rc=cv2.remap(b,sx.astype(np.float32),sy.astype(np.float32),cv2.INTER_AREA); ra=cv2.remap(m,sx.astype(np.float32),sy.astype(np.float32),cv2.INTER_AREA)
    rc=B(rc*ra[...,None],2.2,16)/np.maximum(B(ra,2.2,16),.02)[...,None]; ra=B(ra,2.2,16); col=cv2.resize(r.uniform(0,1,(1,PW//7)).astype(np.float32),(PW,1),interpolation=cv2.INTER_CUBIC); lng=.45+.75*col; fade=np.clip(1.15-d/(H_*np.clip(lng,.3,1.15)),0,1)**.8; hz=cv2.resize(r.normal(0,1,(H_//5,PW//60)).astype(np.float32),(PW,H_),interpolation=cv2.INTER_CUBIC); al=np.clip(ra*fade*(1+.22*hz),0,1)*.84*np.clip((d+1)/np.clip(3+(line_[None]-1346)*.42,3,64),0,1)*np.clip(1.15-(line_[None]-1346)/150.,.25,1); g_=rc@W3; rc=(rc*.62+g_[...,None]*.38)*.78+np.array([40,46,42.])*.62
    f3=np.zeros((PH+300,PW,3),np.float32); a3=np.zeros((PH+300,PW),np.float32); v,u=np.mgrid[0:PH+300,0:PW].astype(np.float32); off=v-line_[None]; f3=cv2.remap(rc,u,off,cv2.INTER_LINEAR); a3=cv2.remap(al.astype(np.float32),u,off,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); a3[off<0]=0; put('refl8',f3,a3)
# ---------------------------------------------------------------- the bank: flags and rushes in front of the hull, a loose edge
def reeds():
    olive=[(96,96,56),(112,106,66),(82,86,50),(122,118,78)]; s=4
    fl=[(1800,1312,1822,1352),(1836,1276,1862,1318),(1880,1294,1894,1314),(1994,1276,2018,1326),(2024,1250,2050,1290),(2062,1256,2078,1276)]; fls=[]
    for x0,y0,x1,y1 in fl: c=E[y0-2:y1+2,x0-2:x1+2]; g=B(c,.6); k=ss(g[...,0]-g[...,2],16,34)*ss(g@W3,118,146); rg=np.where((k>.3)[...,None],c,np.array([188,178,118.])); fls.append((np.clip(rg*np.array([1.06,1.04,.86]),0,255).astype(np.float32),k.astype(np.float32)))
    def tuft(name,w,h,n,seed,flowers=(),lean=0.):
        r=np.random.RandomState(seed); C_=np.zeros((h*s,w*s,3),np.float32); C_[:]=(96,96,56); m=np.zeros((h*s,w*s),np.float32)
        for i in range(n):
            u=r.beta(2,2); x0=w*(.28+.44*u); tall=h*r.uniform(.42,.93)*(1-.7*abs(u-.5)); x2=x0+(u-.5)*w*.85+r.uniform(-6,6)+lean*tall; p=blade([(x0,h+2),((x0*.6+x2*.4),h-tall*.55),(x2,h-tall)],r.uniform(3.4,6.4),.9); z=np.zeros(m.shape,np.uint8); cv2.fillPoly(z,[(p*s).astype(np.int32)],255,cv2.LINE_AA); k=z.astype(np.float32)/255*r.uniform(.72,.95); col=np.array(olive[r.randint(4)],np.float32)*r.uniform(.85,1.08); C_=over(C_,np.broadcast_to(col,C_.shape),k); m=1-(1-m)*(1-k)
        C_=cv2.resize(C_,(w,h),interpolation=cv2.INTER_AREA); m=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA); nz=cv2.resize(r.normal(0,1,(h//3,w//2)).astype(np.float32),(w,h),interpolation=cv2.INTER_LINEAR); C_=C_*(1+.07*nz[...,None]); f=np.zeros_like(E); g=np.zeros((PH,PW),np.float32); f[:h,:w]=C_; g[:h,:w]=m*np.clip(1.08-.10*nz,0,1)
        for j,x,y in flowers:
            st=line(curve([(x,y+8),(x*.7+w*.15,(y+h)/2),(w*.5,h)]),2)*.9; f=over(f,np.broadcast_to(np.array([98,100,58.],np.float32),E.shape),st); g=X(g,st); 
            for ex,ey,rx_,ry_,an_,cl_ in((r.uniform(-1.5,1.5),-5,r.uniform(3.4,4.6),r.uniform(5.5,7),r.uniform(-20,25),(196,190,140)),(-5.5,3.5,2.6,r.uniform(4.5,6.5),r.uniform(15,45),(180,174,120)),(4.6,4.,2.4,r.uniform(4,6),r.uniform(-50,-15),(186,178,122)),(.6,1.5,1.7,2.4,0,(170,148,84))):
                z=np.zeros((PH,PW),np.uint8); cv2.ellipse(z,(int((x+ex)*8),int((y+ey)*8)),(int(rx_*8),int(ry_*8)),an_,0,360,255,-1,cv2.LINE_AA,3); z=B(z.astype(np.float32)/255,.7)*.94; f=over(f,np.broadcast_to(np.array(cl_,np.float32)*r.uniform(.94,1.04),E.shape),z); g=X(g,z)
        f=f[:h,:w]; g=g[:h,:w]; Image.fromarray(np.dstack([np.clip(f,0,255),np.clip(g,0,1)*255]).astype(np.uint8)).save(C+name+'.png'); json.dump(dict(x=0,y=0,w=w,h=h),open(C+name+'.json','w'))
    tuft('flagA',150,170,26,1,((0,34,60),(1,74,24),(2,112,48))); tuft('flagB',140,150,24,2,((3,50,34),(4,86,18),(5,118,40))); tuft('rushA',130,120,22,3); tuft('rushB',110,78,20,4,lean=.12); tuft('rushC',90,54,18,5,lean=-.1)
    # the edge itself: ragged, a little darker, short grass of many lengths
    r=np.random.RandomState(9); top=[(1480,1478),(1560,1462),(1660,1444),(1786,1420),(1870,1401),(1950,1389),(2100,1369),(2250,1351),(2312,1338),(2347,1318),(2336,1301),(2360,1289),(2430,1280),(2600,1273),(2840,1263)]; q=np.array(top,float); f=np.broadcast_to(np.array([70,112,72.],np.float32),E.shape).copy(); g=np.zeros((PH,PW),np.float32)
    for i in range(520):
        u=r.uniform(0,len(q)-1); j=int(u); p=q[j]*(1-u+j)+q[j+1]*(u-j); cl=.35+1.0*max(0,np.sin(p[0]*.021+1)+.35*np.sin(p[0]*.057))**1.2; l=r.uniform(5,17)*cl; k=line(curve([(p[0],p[1]+7),(p[0]+r.uniform(-2,2),p[1]-l*.4),(p[0]+r.uniform(-7,7),p[1]-l)],8),r.choice([1,2,2,3])); k=B(k[int(p[1])-40:int(p[1])+14,max(0,int(p[0])-20):int(p[0])+20],.5)*.8; y0,x0=int(p[1])-40,max(0,int(p[0])-20); k=k[:PH-y0]; hh,ww=k.shape
        col=np.array([(74,118,76),(96,104,60),(56,98,62),(118,122,74)][r.randint(4)],np.float32); f[y0:y0+hh,x0:x0+ww]=over(f[y0:y0+hh,x0:x0+ww],np.broadcast_to(col,(hh,ww,3)),k); g[y0:y0+hh,x0:x0+ww]=1-(1-g[y0:y0+hh,x0:x0+ww])*(1-k)
    put('bank',f,g)
# ---------------------------------------------------------------- bridge: the light between the piers is a sliver, not a post
def bridge():
    r,m=load('bridge'); add=poly([(640,838),(690,838),(676,870),(672,1000),(664,1165),(640,1165)],1.6); add2=poly([(1000,860),(1010,862),(1009,1040),(996,1040)],1.4); add3=poly([(712,835),(730,835),(730,1052),(708,1052),(703,960)],1.6); k=X(add,add2,add3); base=B(r*m[...,None],14)/np.maximum(B(m,14),.03)[...,None]; q=np.clip((yy-840)/320.,0,1)[...,None]; f=base*(.96-.06*q)+strokes(E,(560,880,640,1100),k,(36,90),9,seed=3); n=np.maximum(m,k); put('bridge8',over(f,r,m),n)
# ---------------------------------------------------------------- the swan: no cut rim, no black foot; three bends of the neck
def swan():
    a=np.asarray(Image.open('assets/cut/s02/v2/swan1.png').convert('RGBA')).astype(np.float32); rgb,al=a[...,:3],a[...,3]/255; l=rgb@W3; core=B(cv2.erode((al>.6).astype(np.float32),np.ones((5,5),np.uint8)),.8); h,w=al.shape; v,u=np.mgrid[0:h,0:w].astype(np.float32); core*=np.clip((149+2.*np.sin(u*.21)-v)/2.5,0,1); sh=np.clip((v-112)/40.,0,1)*np.clip((u-20)/60,0,1); c=np.clip(l[...,None]*np.array([1.0,1.0,.965])*(1.0-.16*sh[...,None])+8,0,250); c=c*.8+rgb*.2
    bill=((u<30)&(v>26)&(v<46)); c=np.where(bill[...,None]&(l[...,None]<250),c*.5+np.array([176,92,52.])*.5,c)
    for n,b in(('swanA',0.),('swanB',9.),('swanC',18.)):
        k=np.clip((104-v)/86.,0,1); dx=-b*k**1.5; dy=b*.55*k**2; mp=(u-dx).astype(np.float32),(v-dy).astype(np.float32); f=cv2.remap(c.astype(np.float32),*mp,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); g=cv2.remap(core.astype(np.float32),*mp,cv2.INTER_LINEAR); Image.fromarray(np.dstack([np.clip(f,0,255),np.clip(g,0,1)*255]).astype(np.uint8)).save(C+n+'.png'); json.dump(dict(x=0,y=0,w=w,h=h),open(C+n+'.json','w'))

def crown():
    """a smooth spot in the big tree, where a rider's glove was painted away: leaves over it"""
    lo=B(grow(poly([(536,372),(566,362),(604,366),(618,382),(612,400),(592,408),(588,424),(556,430),(540,410)],1),5),3.5); c=np.concatenate([E[340:372,520:600].reshape(-1,3),E[405:425,470:520].reshape(-1,3)]).mean(0); q=np.broadcast_to(c,E.shape)+strokes(E,(420,120,700,300),lo,(54,46),12,seed=14,gain=1.05); put('crownfix',q,lo)
    # where the paint has flaked at the edge of the crown: leaves with a ragged outline
    r=np.random.RandomState(17); z=np.zeros((PH,PW),np.float32); q_=np.array([(592,88),(630,76),(668,74),(702,82),(728,104),(748,132),(757,156)],float)
    for i in range(150): u=r.uniform(0,len(q_)-1.001); j=int(u); x,y=q_[j]*(1-u+j)+q_[j+1]*(u-j); d=r.uniform(-3,34); cv2.circle(z,(int(x-d*.55+r.uniform(-5,5)),int(y+d*.85)),int(r.uniform(4,9)),1.,-1,cv2.LINE_AA)
    z=B(z,.8); c=E[120:200,560:680].reshape(-1,3).mean(0); put('crownfix2',np.broadcast_to(c,E.shape)*(1.02+.02*np.clip((110-yy)/40,-1,1))[...,None]+strokes(E,(430,110,690,260),z,(48,42),12,seed=15,gain=1.1),z*.96)
