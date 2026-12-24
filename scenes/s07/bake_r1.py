"""Round 1 of the blind critic: the emperor as ONE drawing in one pen.
The lap with its two knees is King Avenir's own (throne_getty_josaphat_avenir, Getty Ms. Ludwig XV 9, CC0): pen and red wash. Torso, sleeves, cuffs, fist and the long train
are painted in his two pigments, with his grain and the same pen. Own rig in assets/cut/s07/king2/."""
import sys,json; sys.path.insert(0,'scenes/s07'); from lib import *
K2='assets/cut/s07/king2/'; os.makedirs(K2,exist_ok=True)
AV='architecture/throne_getty_josaphat_avenir.jpg'; OX,OY=int(60*6359/800),int(330*6359/800)       # origin of the crop the coordinates below refer to (half pixels: hx,hy)
def av(hx0,hy0,hx1,hy1): return crop(AV,OX+2*hx0,OY+2*hy0,OX+2*hx1,OY+2*hy1)
SAL=np.array([.795,.55,.345],np.float32); MID=np.array([.575,.185,.085],np.float32); DEEP=np.array([.455,.04,.012],np.float32); PEN=np.array([.13,.065,.05],np.float32); VEL=np.array([.93,.87,.74],np.float32)
def grade(c):
    """from brick and salmon to the vermilion and blood red of the film, the same for every piece of him"""
    g=c*np.array([1.13,.74,.70],np.float32); l=g.mean(-1,keepdims=True); return np.clip(l+(g-l)*1.10,0,1)
def curve(pts,n=18,closed=True):
    P=np.array(pts,np.float32); m=len(P); out=[]
    for i in range(m if closed else m-1):
        a,b,c,d=(P[(i-1)%m],P[i],P[(i+1)%m],P[(i+2)%m]) if closed else (P[max(i-1,0)],P[i],P[i+1],P[min(i+2,m-1)])
        for u in np.linspace(0,1,n,endpoint=False): out.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    if not closed: out.append(P[-1])
    return np.array(out)
def fill(h,w,pts,smooth=True):
    z=np.zeros((h,w),np.uint8); cv2.fillPoly(z,[np.round((curve(pts) if smooth else np.array(pts))*8).astype(np.int32)],255,cv2.LINE_AA,3); return z.astype(np.float32)/255
_g={}
def grain(h,w,k=1.,seed=1):
    """the grain of his own paper and pigment, as a factor"""
    p=[]
    for b in ((400,600,480,670),(385,610,465,680),(560,600,630,670)): a=av(*b); a=a/np.maximum(blur(a,14),.05); p.append(np.clip(cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC),.6,1.5)[:int(130*k),:int(130*k)])
    q=quilt(h,w,p,seed); q=q.mean(-1,keepdims=True)*.6+q*.4; q=q/np.maximum(blur(q,16*k),.2); return 1+(q-1)*1.7
def tongue(m,pts,w0,w1,wm=None):
    """one stroke of a full brush: pointed or broad at either end"""
    c=curve(pts,closed=False); n=len(c); t=np.linspace(0,1,n); w0,w1=w0*.35,w1*.5; wd=np.interp(t,[0,.45,1],[w0,wm if wm is not None else (w0+w1)/2*1.15,w1]); d=np.gradient(c,axis=0); nn=np.stack([-d[:,1],d[:,0]],1); nn/=np.maximum(np.hypot(*nn.T),1e-3)[:,None]; q=np.concatenate([c+nn*wd[:,None]/2,(c-nn*wd[:,None]/2)[::-1]]); z=np.zeros(m.shape,np.uint8); cv2.fillPoly(z,[np.round(q*8).astype(np.int32)],255,cv2.LINE_AA,3); np.maximum(m,z.astype(np.float32)/255,out=m)
def cloth(h,w,wash,k=1.,seed=1,light=None):
    """salmon ground, red wash with a dry edge, darkest in its core. k: pixels here for one pixel of the scan"""
    e=blur(wash,4.5*k)+(fbm(h,w,9*k,seed,3,2.6)-.5)*.95+(fbm(h,w,46*k,seed+5)-.5)*.45; m=ss(.34,.66,e)*ss(.02,.12,blur(wash,4*k)); m=np.maximum(m,ss(.15,.45,blur(wash,16*k)+(fbm(h,w,14*k,seed+31,3,3.)-.5)*.5)*.42); core=np.clip(blur(wash,12*k)*1.5-.62+(fbm(h,w,60*k,seed+9,3,2.)-.5)*1.3,0,1)
    b=SAL*(1+(fbm(h,w,120*k,seed+2)[...,None]-.5)*.16); 
    if light is not None: b=b*(1-light[...,None])+np.array([.87,.645,.44],np.float32)*light[...,None]
    r=MID*(1-core[...,None])+DEEP*core[...,None]; c=b*(1-m[...,None])+r*m[...,None]; return c*grain(h,w,k,seed)
def pen(m,pts,w,seed=0,closed=False): stroke(m,curve(pts,closed=closed),w,seed,max(.5,w*.10))
def ermine(h,w,seed,k): return VEL*(.94+.10*fbm(h,w,40*k,seed)[...,None])*(1-.13*ss(.55,.85,fbm(h,w,5*k,seed+3,2,5.))[...,None])*(1+(grain(h,w,k,seed)-1)*.6)
def tail(m,x,y,s,a):
    q=[(0,-1.5),(.42,-.5),(.55,.35),(.22,.9),(.10,1.9),(-.12,1.9),(-.25,.85),(-.55,.3),(-.38,-.55)]; r=math.radians(a); p=[(x+(u*math.cos(r)-v*math.sin(r))*s,y+(u*math.sin(r)+v*math.cos(r))*s) for u,v in q]; z=np.zeros(m.shape,np.uint8); cv2.fillPoly(z,[np.round(curve(p,6)*8).astype(np.int32)],255,cv2.LINE_AA,3); np.maximum(m,z.astype(np.float32)/255,out=m)
def rimmed(c,a,rim):
    d=cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5); over(c,np.array([.84,.75,.58],np.float32),1-ss(rim*.7,rim*1.3,d)); return c
# ---------------------------------------------------------------- sleeves, 2 px for one of the rig
def sleeve():
    F=2; kk=.44/.3994*0+1.25                                                   # one scan pixel is .44 units, one of ours .2
    w,h=260*F,640*F; q=lambda L:[(x*F,y*F) for x,y in L]
    sil=q([(130,8),(208,28),(254,110),(252,230),(246,380),(240,520),(206,606),(130,632),(60,606),(24,520),(12,400),(6,230),(8,110),(54,28)]); a=fill(h,w,sil); ws=np.zeros((h,w),np.float32); T=lambda L,*s:tongue(ws,q(L),*[v*F for v in s])
    T([(232,70),(236,250),(228,420),(214,600)],30,46,58); T([(150,30),(168,150),(160,300)],10,2,34); T([(205,330),(178,470),(150,610)],3,60,26); T([(64,60),(50,170),(58,300)],26,2,24); T([(120,380),(100,490),(92,610)],2,46,20); T([(30,420),(36,520),(60,600)],6,30,20)
    c=cloth(h,w,ws,kk,3,light=ss(.2,1,blur(fill(h,w,q([(90,120),(130,130),(140,300),(110,360),(80,300)])),30))); p=np.zeros((h,w),np.float32); P=lambda L,s,b=6.4:pen(p,q(L),b*F*.92,s)
    P([(150,28),(170,150),(163,310)],1); P([(208,326),(180,470),(158,600)],2); P([(122,376),(104,480),(104,600)],3); P([(62,60),(49,170),(57,306)],4,5.4); P([(32,416),(40,500),(66,590)],5,5.4); P([(226,150),(214,250),(222,330)],6,5.); 
    d=cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5); yy=np.mgrid[:h,:w][0]/F; k=ss(60,150,yy)*(1-ss(500,575,yy)); ink=ss(6*F*.5,8*F*.5,d)*(1-ss(11*F*.62,13.5*F*.62,d)); c=rimmed(c,a,5.4) if False else c; rr=(1-ss(3.4*F*.5,6*F*.5,d))*k; over(c,PEN,np.maximum(blur(p,.8),ink*k)); over(c,np.array([.84,.75,.58],np.float32),rr); c=grade(c)
    xx=np.mgrid[:h,:w][1]/F; inner=(1-ss(85,130,xx))*(1-ss(150,250,yy)); al=blur(a,.8)*(1-inner*(1-ss(.0,1.,(fbm(h,w,20,4)-.5)*.9+d/(46*F)))); wr(K2+'up.png',c,al); up=np.dstack([c,al]); wr(K2+'upL.png',c[:,::-1],al[:,::-1])
    w,h=300*F,560*F; sil=q([(150,8),(215,25),(254,95),(256,200),(268,330),(288,430),(296,520),(230,546),(150,553),(70,546),(4,520),(12,430),(32,330),(44,200),(46,95),(85,25)]); a=fill(h,w,sil); ws=np.zeros((h,w),np.float32)
    T([(238,60),(236,200),(246,320),(262,420)],20,44,44); T([(110,40),(140,190),(128,330)],38,2,30); T([(190,60),(186,220),(206,400)],14,16,26); T([(66,90),(72,220),(56,400)],10,34,20); T([(112,240),(122,340),(110,425)],2,34,16)
    c=cloth(h,w,ws,kk,8,light=ss(.2,1,blur(fill(h,w,q([(90,150),(112,160),(100,330),(84,390),(78,300)])),24))); p=np.zeros((h,w),np.float32)
    P([(96,44),(138,180),(134,330)],1); P([(196,60),(190,220),(212,418)],2); P([(68,100),(78,220),(64,414)],3,5.4); P([(116,236),(128,340),(120,420)],4,5.4); P([(236,130),(230,260),(250,418)],5,5.4)
    yy,xx=np.mgrid[:h,:w].astype(np.float32); yy/=F; xx/=F; top=426+7*np.sin(xx*.045+1)-10*np.sin(xx/300*np.pi); e=ss(-1,1,yy-top); er=ermine(h,w,5,kk); tl=np.zeros((h,w),np.float32); r=np.random.RandomState(4)
    for j,(yr,n,of) in enumerate(((455,6,0),(486,6,.5),(517,6,0))):
        for i in range(n): tail(tl,((i+.5+of)/n*(250)+22+r.randn()*3)*F,(yr+r.randn()*3)*F,8.2*F*.62,r.randn()*10)
    hh=np.zeros((h,w),np.float32)
    for i in range(34): x=14+i*8.3+r.randn()*2; y=r.choice([432,470,508]); pen(hh,q([(x,y),(x+r.randn()*2,y+r.uniform(12,24))]),2.6*F*.5,i)
    over(er,PEN,hh*.42); over(er,np.array([.52,.44,.36],np.float32),ss(200,300,xx)*.40); over(er,PEN,blur(tl,.8)); c=c*(1-e[...,None])+er*e[...,None]; p*=1-e; pen(p,[(x*F,(426+7*math.sin(x*.045+1)-10*math.sin(x/300*math.pi))*F) for x in range(6,297,29)],6.4*F*.92,9)
    d=cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5); k=ss(60,150,yy); ink=ss(3*F,4*F,d)*(1-ss(7*F,8.4*F,d)); over(c,PEN,np.maximum(blur(p,.8),ink*k)); over(c,np.array([.84,.75,.58],np.float32),(1-ss(1.7*F,3.*F,d))*k); g=grade(c); m=e[...,None]*np.ones(3,np.float32); c=g*(1-m)+c*m; wr(K2+'fore.png',c,blur(a,.8)); wr(K2+'foreL.png',c[:,::-1],blur(a,.8)[:,::-1])
# ---------------------------------------------------------------- the chest: his wash; the gold cord and the horn are the card's own, sharp
def torso():
    old=rgba('assets/cut/s07/king/robe.png')[:640]; W=old.shape[1]; H=640; w=W; h=H; kk=.44/.4113
    sil=[(430,14),(520,34),(640,30),(752,18),(836,58),(906,132),(930,232),(900,330),(872,430),(846,500),(840,560),(700,592),(560,598),(420,588),(322,556),(318,490),(286,410),(236,350),(196,300),(206,232),(262,146),(352,66)]
    a=fill(h,w,sil); ws=np.zeros((h,w),np.float32); T=lambda L,*s:tongue(ws,L,*s)
    T([(790,60),(800,220),(752,380),(700,540)],20,70,70); T([(690,130),(700,300),(650,540)],8,60,40); T([(905,150),(880,330),(830,540)],30,40,60); T([(300,130),(300,300),(390,540)],20,60,50); T([(560,400),(556,470),(560,560)],2,54,24); T([(440,390),(452,470),(486,560)],2,50,20); T([(600,150),(560,190),(520,230)],3,3,30); T([(230,240),(260,330),(330,440)],20,20,36); T([(620,230),(640,330),(606,460)],2,2,26)
    lg=ss(.2,1,blur(fill(h,w,[(720,140),(748,160),(740,330),(690,420),(706,300)]),22)); c=cloth(h,w,ws,kk,13,light=lg); p=np.zeros((h,w),np.float32); P=lambda L,s,b=6.4:pen(p,L,b,s)
    P([(782,70),(800,220),(760,380),(716,540)],1); P([(694,128),(708,300),(666,540)],2); P([(886,200),(872,340),(806,540)],3); P([(292,130),(296,300),(372,540)],4); P([(566,396),(562,470),(572,560)],5); P([(446,384),(460,470),(500,560)],6); P([(640,226),(656,330),(622,466)],7,5.); P([(236,246),(268,340),(330,430)],8,5.)
    # the cord and the horn: gold is yellow, cloth is red. what lies within a pen's width of gold comes with it
    R_,G_,B_=[blur(old[...,i],1.2) for i in range(3)]; gold=((G_>.27)&(G_/np.maximum(R_,.05)>.50)&(R_>.40)).astype(np.uint8); reg=fill(h,w,[(370,30),(440,0),(780,0),(780,50),(660,170),(560,210),(640,280),(640,350),(520,400),(420,400),(320,340),(250,250),(250,180),(330,180),(400,230),(420,180),(370,100)],False)>.5; gold[~reg]=0; gold=cv2.morphologyEx(gold,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(gold); gold=np.isin(l,[i for i in range(1,n) if st[i,4]>400]).astype(np.uint8); g1=blur(gold.astype(np.float32),1.); near_=blur(cv2.dilate(gold,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13))).astype(np.float32),1.); c0=c.copy()
    sh=np.roll(np.roll(near_,9,0),6,1); over(c,DEEP*.8,sh*.85); over(c,PEN,blur(p,.7)*(1-near_)); over(c,PEN,near_); 
    # the belt: a gold cord twice round, and the skirt of the coat under it
    b0,b1=lambda x:528+34*np.sin((x-318)/530*np.pi),lambda x:556+38*np.sin((x-318)/530*np.pi); X=np.arange(w); d=cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5); g=grade(c); lum=old[...,:3]*np.array([1.05,1.,.9],np.float32); lum=np.clip((lum-.42)*1.25+.45,0,1); g=g*(1-g1[...,None])+lum*g1[...,None]
    yy,xx=np.mgrid[:h,:w].astype(np.float32); t0=b0(xx); t1=b1(xx); belt=ss(-1,1,yy-t0+4)*ss(-1,1,t1+4-yy); v=(yy-t0)/(t1-t0); au=np.array([.80,.58,.22],np.float32)*(.80+.34*np.sin(np.clip(v,0,1)*np.pi)[...,None])*(1+(grain(h,w,kk,6)-1)*1.5); g=g*(1-belt[...,None])+au*belt[...,None]; tw=np.zeros((h,w),np.float32)
    for x in range(322,848,17): pen(tw,[(x,b0(x)),(x+13,b1(x))],3.4,x)
    for f in (b0,b1): pen(tw,[(x,f(x)) for x in range(316,850,24)],6.,3)
    over(g,PEN,blur(tw,.6)*belt); under=ss(-1,1,yy-t1-3); hem=a*(1-ss(-1,1,yy-t1-1)); ink=ss(4,5.5,d)*(1-ss(10,12,d))*ss(20,60,yy)*(yy<540); over(g,PEN,ink); over(g,np.array([.84,.75,.58],np.float32),(1-ss(2.5,5,d))*(yy<540)); al=blur(hem,.7); neck=old[...,3]*(yy<60)*0
    wr(K2+'robe.png',g,al)
# ---------------------------------------------------------------- the fist: four fingers and a thumb round a shaft
def fist():
    F=2; w,h=589*F,521*F; SK=np.array([.885,.725,.565],np.float32); c=SK*np.ones((h,w,3),np.float32); al=np.zeros((h,w),np.float32); q=lambda L:[(x*F,y*F) for x,y in L]; gr=grain(h,w,2.2,2); th=15.
    def shape(L,sm=True): return fill(h,w,q(L),sm)
    def lay(L,seed,pink=None,shade=None):
        nonlocal c,al
        m=shape(L); d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); f=SK*np.ones((h,w,3),np.float32); 
        if shade is not None: over(f,np.array([.70,.47,.35],np.float32),blur(shape(shade),7*F)*.62)
        if pink is not None: over(f,np.array([.90,.50,.40],np.float32),blur(shape(pink),8*F)*.55)
        sh=np.roll(np.roll(m,5*F,0),-3*F,1)*(1-m)*al; over(c,np.array([.50,.30,.22],np.float32),blur(sh,1.5)*.55); c=c*(1-m[...,None])+f*m[...,None]; al=np.maximum(al,m); z=np.zeros((h,w),np.float32); pen(z,q(L),th,seed,True); z*=ss(0,2,blur(al,1)); over(c,PEN,blur(z,.8)); return m
    # wrist and the back of the hand
    lay([(14,300),(40,262),(110,214),(170,150),(236,116),(330,110),(420,122),(480,170),(500,240),(492,320),(452,384),(380,412),(290,416),(210,424),(130,470),(70,486),(26,440),(8,370)],1,shade=[(120,380),(200,350),(300,400),(200,440),(90,480)])
    for i,(x0,y0,x1,y1,r) in enumerate(((232,384,452,392,30),(212,326,494,330,34),(204,262,514,258,36),(212,196,508,184,36))):        # little finger first, so each lies on the one below
        L=[(x0,y0-r*.72),(x0+60,y0-r*.98),((x0+x1)/2+20,(y0+y1)/2-r*1.02),(x1-34,y1-r*1.04),(x1-4,y1-r*.62),(x1+6,y1+r*.1),(x1-10,y1+r*.75),(x1-50,y1+r),((x0+x1)/2,(y0+y1)/2+r*.94),(x0+44,y0+r*.92),(x0+4,y0+r*.66),(x0-12,y0)]; lay(L,i+3,pink=[(x1-60,y1-r*.6),(x1-14,y1-r*.4),(x1-14,y1+r*.4),(x1-60,y1+r*.5)],shade=[(x0+20,y0+r*.4),(x1-60,y1+r*.4),(x1-60,y1+r),(x0+20,y0+r)])
        z=np.zeros((h,w),np.float32); pen(z,q([(x0+14,y0-r*.44),(x0+44,y0-r*.40),(x0+50,y0+r*.06),(x0+18,y0+r*.16)]),7,i+20); jx=(x0+x1)/2+16; pen(z,q([(jx,y0-r*.62),(jx+8,y0-r*.2),(jx+3,y0+r*.2)]),7,i+30); pen(z,q([(x1-46,y1-r*.55),(x1-36,y1-r*.1),(x1-44,y1+r*.35)]),7,i+40); over(c,PEN,blur(z,.7)*.8)
    lay([(120,252),(150,190),(214,140),(290,112),(380,104),(420,122),(424,152),(392,170),(312,176),(258,204),(222,262),(196,318),(150,330)],12,pink=[(250,130),(300,120),(300,165),(250,180)],shade=[(150,300),(220,240),(200,310),(160,325)]); z=np.zeros((h,w),np.float32); pen(z,q([(414,122),(384,122),(380,148),(410,152)]),7,50); pen(z,q([(286,122),(296,144),(288,168)]),7,51); pen(z,q([(128,262),(150,322),(196,352)]),9,52); over(c,PEN,blur(z,.7)*.8)
    # the wrist runs on into the cuff
    d=cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5); over(c,np.array([.84,.75,.58],np.float32),(1-ss(2,5,d))); c=np.clip(c*(1+(gr-1)*.8),0,1); wr(K2+'fist.png',c,blur(al,.9))
# ---------------------------------------------------------------- lap and train, 2 px for one unit; canvas 860 x 1720 units, its top at YC+100, its middle at x=0
SX=lambda hx:13+(hx-545)*.88; SY=lambda hy:130+(hy-548)*.88                    # from the scan (half pixels) to world units
def train():
    k=2; W,H,Y0=860,1720,100; w,h=W*k,H*k; X=(np.arange(w)/k-W/2)[None].astype(np.float32); Y=(np.arange(h)/k+Y0)[:,None].astype(np.float32); kk=2*.44; r=np.random.RandomState(5); YB=500.
    # his lap
    mx=((X-13)/.88+545)*2; my=((Y-130)/.88+548)*2; A=av(0,440,1073,1500); sc=cv2.remap(A,(mx+0*Y).astype(np.float32),(my-880+0*X).astype(np.float32),cv2.INTER_AREA if False else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); sc=np.clip(sc,0,1)
    out_=[(345,530),(430,520),(540,510),(640,520),(700,536),(770,546),(822,572),(866,634),(902,716),(914,800),(908,880),(893,950),(870,1000),(850,1080),(850,1300),(240,1300),(232,1080),(212,1010),(198,980),(196,930),(206,870),(200,820),(186,770),(182,742),(222,690),(284,620),(318,560)]
    lapm=polym(h,w,[((SX(a)+W/2)*k,(SY(b)-Y0)*k) for a,b in out_],.9)
    # the row where the picture of the lap hands over to the brush: where are his dark bands?
    row=sc[int((YB-34-Y0)*k):int((YB-14-Y0)*k)].mean(0); g=blur(row[None,:,1].astype(np.float32),2.)[0]; dk=(g<.36); xs=np.arange(w)/k-W/2; L0,R0=SX(214),SX(884); bands=[]; i=0
    while i<w:
        if dk[i] and L0<xs[i]<R0:
            j=i
            while j<w and dk[j]: j+=1
            if (j-i)/k>5: bands.append(((xs[i]+xs[j-1])/2,(j-i)/k))
            i=j
        i+=1
    print('bands',[(round(a),round(b)) for a,b in bands])
    hw=lambda y:np.interp(y,[YB,560,700,1000,1400,1600,1820],[(R0-L0)/2,300,292,306,330,346,366]); cx=lambda y:np.interp(y,[YB,620,900],[(L0+R0)/2,6,0]); wob=lambda y:.075*np.sin((y-YB)/250.)+.03*np.sin((y-YB)/83.); fx=lambda u,y:cx(y)+hw(y)*(u+wob(y)*(1-u*u)*np.clip((y-YB)/120,0,1))
    ws=np.zeros((h,w),np.float32); p=np.zeros((h,w),np.float32); P=lambda x,y:((x+W/2)*k,(y-Y0)*k)
    def fold(u,y0,y1,b0,b1,bm,s,side=1,line=True):
        ys=np.linspace(y0,y1,max(4,int((y1-y0)/110))); du=np.cumsum(r.randn(len(ys))*.008); du-=du[0]; pts=[P(float(fx(u+d,y)),float(y)) for d,y in zip(du,ys)]; tongue(ws,pts,b0*k,b1*k,bm*k)
        if line: t=np.linspace(0,1,len(ys)); wd=np.interp(t,[0,.45,1],[b0,bm,b1]); pen(p,[(a+side*v*k*.42,b) for (a,b),v in zip(pts,wd)],5.6,s)
    n=0
    for x,b in bands:
        u=(x-float(cx(YB)))/float(hw(YB)); y1=r.uniform(900,1500); fold(u,YB-40,y1,b*.98,3,b*r.uniform(.8,1.25),n,1 if n%2 else -1); n+=1
    for j in range(26):
        u=-.92+1.84*((j*.618)%1); y0=r.uniform(600,1450); y1=min(1800,y0+r.uniform(380,800)); fold(u,y0,y1,2,r.uniform(12,34) if y1>1750 else 3,r.uniform(20,46),100+j,1 if j%2 else -1,j%5!=4)
    for j in range(12): u=-.9+1.8*(j+.5)/12+r.uniform(-.04,.04); fold(u,1430+r.uniform(-60,60),1810,2,40,22,200+j,1 if j%2 else -1)
    lt=ss(.25,.7,fbm(h,w,150,3,2,4.))*.5; c=cloth(h,w,ws,kk,21,light=lt); over(c,PEN,blur(p,.7)); 
    # a brown wash for the knees: the valley between them, and their two round tops
    v=np.zeros((h,w),np.float32); tongue(v,[P(SX(505),SY(596)),P(SX(520),SY(690)),P(SX(518),SY(800))],8*k,20*k,46*k); vv=ss(.38,.6,blur(v,4)+(fbm(h,w,9,77,3,2.2)-.5)*.7); core=np.clip(blur(v,14)*1.2-.2,0,1)[...,None]; sc2=sc.copy(); over(sc2,(MID*(1-core)+DEEP*core)*grain(h,w,kk,9),vv*.95)
    hd=ss(.35,.65,blur(fill(h,w,[P(SX(a),SY(b)) for a,b in((318,500),(450,500),(452,556),(410,590),(350,612),(322,590))]),6)+(fbm(h,w,9,55,3,2.2)-.5)*.5); over(sc2,(MID*.6+DEEP*.4)*grain(h,w,kk,12),hd); z=np.zeros((h,w),np.float32); Q=lambda L:[P(SX(a),SY(b)) for a,b in L]; pen(z,Q([(505,590),(516,650),(512,730),(524,800)]),5.8,1); [pen(z,Q([(a,505),(a-10,550),(a-34,606)]),4.6,int(a)) for a in(372,404,436)]; pen(z,Q([(345,650),(400,606),(456,592),(498,606),(511,640)]),5.8,2); pen(z,Q([(514,640),(534,602),(580,590),(622,612),(650,650)]),5.8,3); over(sc2,PEN,blur(z,.7))
    for q_ in ([(385,640),(430,612),(480,620),(488,690),(440,730),(392,690)],[(540,640),(575,606),(620,630),(640,700),(600,730),(552,700)]): over(sc2,np.array([.87,.645,.44],np.float32),blur(fill(h,w,Q(q_)),16)*.55)
    t=ss(YB-26,YB+4,Y+14*np.sin(X/37.)+10*(fbm(h,w,60,31)-.5)); c=sc2*(1-t[...,None])+c*t[...,None]; c=grade(c)
    # outline of the stream, its ermine and its hem
    lx,rx=fx(-1.,Y),fx(1.,Y); hem=1770+22*np.sin(X/41.)+10*np.sin(X/17.); er=ermine(h,w,6,kk); eb=36.; inn=np.where(Y<YB,lapm,ss(-.6,.6,X-lx)*ss(-.6,.6,rx-X)); hb=hem-84+6*np.sin(X/29.); inn=inn*ss(-.6,.6,hb-Y)
    # the mantle's edge of ermine starts at his elbows, runs down beside the lap and all the way with the train
    ol=np.interp(Y,[100,180,300,YB,620,900,1820],[-196,-262,-318,-332,-338,-338,-410]); or_=np.interp(Y,[100,180,300,YB,620,900,1820],[196,272,342,352,340,338,410]); ol=blur(ol.astype(np.float32),28*k)+4*np.sin(Y/31.); or_=blur(or_.astype(np.float32),28*k)+4*np.sin(Y/37.+1); out=ss(-.6,.6,X-ol)*ss(-.6,.6,or_-X)*ss(-.6,.6,hem-Y)
    tl=np.zeros((h,w),np.float32); hs=np.zeros((h,w),np.float32)
    for s in (-1,1):
        y=130.
        while y<1690: b=(np.interp(y,Y[:,0],(ol if s<0 else or_)[:,0])); a_=np.interp(y,Y[:,0],(lx if s<0 else rx)[:,0]) if y>YB else (SX(200) if s<0 else SX(905)); e=b-s*np.clip(abs(b-a_)*.42,9,26)+r.randn()*4; tail(tl,*P(e,y),7.6*k*.62,r.randn()*12+s*4); pen(hs,[P(e+s*r.uniform(4,9),y+22),P(e+s*r.uniform(4,9),y+34)],2.4,int(y)); y+=r.uniform(34,46)
    for x in np.arange(-370,371,27): tail(tl,*P(x+r.randn()*4,1770+22*math.sin(x/41.)-(26 if int(x/27+20)%2 else 56)),7.6*k*.62,r.randn()*12)
    over(er,PEN,hs*.5); over(er,PEN,blur(tl,.7)); sd=blur(inn,7*k)*(1-inn); over(er,np.array([.42,.33,.27],np.float32),np.clip(sd*1.1,0,1)*.6); m=inn[...,None]; c=er*(1-m)+c*m
    def edge(a): b=(a>.5).astype(np.uint8); return cv2.distanceTransform(b,cv2.DIST_L2,5)+cv2.distanceTransform(1-b,cv2.DIST_L2,5)
    nz=fbm(h,w,30,51)*2.2; over(c,PEN,(1-ss(1.8+nz,3.2+nz,edge(inn)))*(out>.3)*ss(YB-60,YB,Y+0*X)); over(c,PEN,(1-ss(1.8+nz,3.2+nz,edge(inn)))*(1-ss(YB-60,YB,Y+0*X))*.8)
    al=np.maximum(out,inn)*ss(100,112,Y); d=cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5); over(c,PEN,ss(3,4.5,d)*(1-ss(8,10,d))*ss(0,2,al*2)); over(c,np.array([.84,.75,.58],np.float32),1-ss(2,4,d)); wr(C+'train.png',c,al)
# ---------------------------------------------------------------- clouds in the same pen: every one a different shape, large and small, one before the other
def cloudbank(name,W,H,rows,cream,wash,deep,seed,solid=True,f=1.):
    """a cloud is a heap of billows, the lower ones before the upper ones; each has its own round line, some a curl"""
    r=np.random.RandomState(seed); im=np.zeros((H,W,3),np.float32); al=np.zeros((H,W),np.float32); GR=1+(grain(H,W,1.5 if f>.8 else .8,seed)-1)*(.8 if f>.8 else .55); n1=fbm(H,W,13,seed+1,3,2.); n2=fbm(H,W,90,seed+2); lw=4.4*f
    if solid: Y=np.mgrid[:H,:W][0].astype(np.float32); im[:]=deep; al[:]=ss(rows[0][0]*H+30*f,rows[0][0]*H+120*f,Y)*(1-ss(H*.62,H*.97,Y+60*f*(n2-.5)*2))
    for k,(yr,wm) in enumerate(rows):
        cl=[]; x=-wm*.6
        while x<W+wm*.4: cw=wm*r.choice([.62,.8,1.,1.2,1.45])*r.uniform(.9,1.1); cl.append((x+cw/2,cw)); x+=cw*r.uniform(.62,.86)
        r.shuffle(cl)
        for cxx,cw in cl:
            ch=cw*r.uniform(.44,.60)*(1. if cw<wm*1.3 else .82); cy=yr*H+r.randn()*ch*.14; L=[]; pk=r.uniform(-.35,.35)
            for v,n,g in((0.,5,.155),(.33,7,.135),(.66,8,.108)):
                for i in range(n):
                    u=-1+2*(i+.5)/n+r.uniform(-.10,.10); wd=(.58,.82,1.)[int(v*3)]; top=(1-abs(u-pk*(1-v))**1.7)*.55; L.append((cxx+u*wd*cw*.44+pk*cw*.10*(1-v),cy-ch*(.42-v)-ch*top*(1-v)*.62,cw*g*r.uniform(.72,1.28)))
            L.sort(key=lambda q:q[1]); shd=[int(v) for v in(max(0,cxx-cw*.8),min(W,cxx+cw*.8),max(0,cy-ch*1.3),min(H,cy+ch*1.1))]; x0,x1,y0,y1=shd
            if x1-x0<8 or y1-y0<8: continue
            z=np.zeros((y1-y0,x1-x0),np.uint8); [cv2.circle(z,(int(a-x0),int(b-y0)),int(rd+7*f),255,-1) for a,b,rd in L]; S_=(slice(y0,y1),slice(x0,x1)); im[S_]*=(1-blur(z.astype(np.float32)/255,9*f)*.45)[...,None]
            for i,(a,b,rd) in enumerate(L):
                q0,q1,p0,p1=[int(v) for v in(max(0,a-rd-6),min(W,a+rd+6),max(0,b-rd-6),min(H,b+rd+6))]
                if q1-q0<6 or p1-p0<6: continue
                Q=(slice(p0,p1),slice(q0,q1)); yy,xx=np.mgrid[p0:p1,q0:q1].astype(np.float32); dd=np.hypot((xx-a)*1.02,yy-b)*(1+.022*np.sin(np.arctan2(yy-b,xx-a)*3+i)); m=ss(rd+.8,rd-.8,dd); v=(yy-cy)/ch+.45; lo=((xx-a)*.45+(yy-b))/rd
                sh=ss(.24,.80,v*.60+lo*.36+(n1[Q]-.5)*.6+(n2[Q]-.5)*.35)[...,None]; ds=ss(.66,1.05,v*.74+lo*.34+(n1[Q]-.5)*.4)[...,None]; c=cream*(1.03-.10*n2[Q][...,None]); c=c*(1-sh*.85)+wash*sh*.85; c=c*(1-ds*.8)+deep*ds*.8; p=np.zeros(m.shape,np.float32)
                if rd>cw*.115 and r.rand()<.5: t=np.linspace(0,1,12); dr=1 if a>cxx else -1; g0=r.uniform(-2.2,-1.5); stroke(p,[(a+dr*rd*(.66-.44*q_)*math.cos(g0+q_*4.7)-q0,b+rd*(.66-.44*q_)*math.sin(g0+q_*4.7)-p0) for q_ in t],lw*.62,seed+i,.5)
                for j in range(int(rd/11)): e=r.uniform(-.5,.3)*rd; g_=b+r.uniform(.35,.8)*rd; stroke(p,[(a+e-q0,g_-p0),(a+e+r.uniform(.18,.4)*rd-q0,g_-p0-r.uniform(0,3))],lw*.45,j,.4)
                line=np.maximum(blur(p,.6)*ss(rd-2,rd-6,dd),ss(rd-lw*1.1,rd-lw*.75,dd)*(1-.75*ss(.25,.7,(yy-b)/rd)*(v<.72)))*m; c=c*(1-line[...,None]*.95)+PEN*line[...,None]*.95; im[Q]=im[Q]*(1-m[...,None])+c*m[...,None]; al[Q]=np.maximum(al[Q],m)
    wr(PL+name,np.clip(im*GR,0,1),al)
def clouds():
    cr,wa,de=[np.array(v,np.float32) for v in((.93,.80,.55),(.80,.42,.17),(.52,.17,.07))]; cloudbank('veil_r1.png',3000,640,[(.40,260),(.49,380),(.60,420),(.68,400)],cr,wa,de,11,False)
    cloudbank('bank_gold_r1.png',3600,1030,[(.29,330),(.38,430),(.49,540)],cr,wa,de,5,True,1.3)
    redbank()
def redbank():
    """behind him: darker and quieter than the others, with a finer line, because the camera goes close here"""
    cr,wa,de=[np.array(v,np.float32) for v in((.66,.40,.28),(.42,.10,.075),(.20,.028,.038))]; cloudbank('bank_red_r1.png',3600,1030,[(.29,300),(.37,380),(.47,460)],cr,wa,de,7,True,.72)
def throne():
    """no angels and no crosses over a fool: dark empty niches with a turned wooden grille"""
    a=rgba(C+'throne.png'); h,w=a.shape[:2]; Y,X=np.mgrid[:h,:w].astype(np.float32); m=np.zeros((h,w),np.float32); p=np.zeros((h,w),np.float32); r=np.random.RandomState(2)
    for x0,x1 in NICHE:
        q=[(x0,NY1),(x0,NY0+46),(x0+(x1-x0)*.2,NY0+14),((x0+x1)/2,NY0),(x1-(x1-x0)*.2,NY0+14),(x1,NY0+46),(x1,NY1)]; np.maximum(m,polym(h,w,q,1.),out=m); pen(p,q,4.5,int(x0))
        for i in range(1,4): x=x0+(x1-x0)*i/4; stroke(p,[(x,NY0+18),(x,NY1)],5,i,.8); [cv2.circle(p,(int(x),int(y)),6,1.,2,cv2.LINE_AA) for y in range(int(NY0)+50,int(NY1)-8,34)]
    rgb=a[...,:3]; over(rgb,np.array([.17,.095,.07],np.float32)*1.,m); rgb*=(1+(grain(h,w,1.,3)-1)*.5*m[...,None]); over(rgb,np.array([.50,.33,.20],np.float32),blur(p,.6)*ss(0,.5,m)*.8); over(rgb,PEN,blur(np.roll(p,3,1),.6)*(1-blur(p,.6))*m*.9); wr(C+'throne_r1.png',rgb,a[...,3])
NICHE=[(541,664),(697,803),(811,908),(916,1040)]; NY0,NY1=120,334
def rig():
    r=json.load(open('assets/cut/s07/king/rig.json',encoding='utf-8')); P=r['parts']
    for n in('armR','armL','foreR','foreL'): p=P[n]; p['pivot']=[v*2 for v in p['pivot']]; p['scale']=.5
    for n in('foreR','foreL','openR'):                                       # places on the arms are in the doubled pixels now
        if n in P: P[n]['at']=[v*2 for v in P[n]['at']]
    P['foreR']['scale']=P['foreL']['scale']=1.; P['openR']['scale']*=2; P['openR']['img']='../king/open.png'
    for n in('handR','handL'): P[n]['img']='../king/'+P[n]['img']; P[n]['at']=[v*2 for v in P[n]['at']]; P[n]['scale']*=2
    json.dump(r,open(K2+'rig.json','w',encoding='utf-8')); print({n:(P[n]['img'],P[n]['scale'],P[n]['at']) for n in('armR','foreR','openR','robe')})
def sheet():
    from PIL import Image; O=Image.new('RGB',(2600,1240),(110,140,150)); x=6
    for f,k in((C+'train.png',.34),(K2+'robe.png',.8),(K2+'up.png',.5),(K2+'fore.png',.5),(K2+'fist.png',.5)): im=Image.open(f).convert('RGBA'); im=im.resize((int(im.width*k),int(im.height*k)),Image.LANCZOS); O.paste(im,(x,6),im); x+=im.width+10
    O.crop((0,0,x,1240)).save('out/tmp/s07r1/new_parts.png')
if __name__=='__main__':
    for n in (sys.argv[1:] or ['sleeve','torso','fist','train','rig','clouds','throne']): globals()[n]()
    sheet()
