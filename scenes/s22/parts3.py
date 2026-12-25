"""s22, round c1r2: the third set of cuts (after parts.py and parts2.py). The painter's own heads, flask and arm; his eyes under the lifted hat; the back of the second mower's head; clean collars; bread; the legs of the man who sits.
python scenes/s22/parts3.py [names]"""
import cv2,numpy as np,json,sys,math,skia
sys.path.insert(0,'scenes/s22'); sys.path.insert(0,'tools'); cv2.setNumThreads(4)
from parts2 import *
import parts as Q
from parts import NS,H,W,D,PL,META,XX,YY,out,un,mask,smooth
f32=np.float32
class Brush(Brush):
    def done(s,grain=.10,seed=1):
        """like the brush of parts2, but thin strokes keep their colour (the canvas is not premultiplied)"""
        s.f.flushAndSubmit(); a=s.a.astype(f32)
        if skia.kN32_ColorType!=skia.kBGRA_8888_ColorType: a=a[...,[2,1,0,3]]
        if UNPRE: a[...,:3]*=a[...,3:]/255
        a=cv2.resize(a,(s.w,s.h),interpolation=cv2.INTER_AREA); al=a[...,3]; n=G(np.random.RandomState(seed).normal(0,1,(s.h,s.w)),.7); n/=n.std(); c=a[...,:3]/np.maximum(al,1)[...,None]*255*(1+grain*n)[...,None]; rgb=np.zeros((H,W,3),f32); av=np.zeros((H,W),f32); x,y=s.o; rgb[y:y+s.h,x:x+s.w]=np.clip(c,0,255); av[y:y+s.h,x:x+s.w]=al; return rgb,av
def _t(): a=np.zeros((4,4,4),np.uint8); f=skia.Surface(a); f.getCanvas().drawColor(skia.Color(200,200,200,100)); f.flushAndSubmit(); return a[1,1,0]>150
UNPRE=_t()
def lay(n):
    a=cv2.imread(D+n+'.png',-1).astype(f32); x,y=META[n]; h,w=a.shape[:2]; c=NS.copy(); al=np.zeros((H,W),f32); c[y:y+h,x:x+w]=a[...,:3]; al[y:y+h,x:x+w]=a[...,3]; return c,al
def over(c,a,rgb,al):
    k=(al/255)[...,None]; return c*(1-k)+rgb*k, np.maximum(a,al)
def face():
    """the first mower's own head, as it looks when the hat is pushed back: his moustache, mouth, cheeks, jaw and hair are the painter's; above them brow and eyes by the same hand (the August reaper), brought to his size, his skin and his softness"""
    own=smooth(mask('red'))*un([(1440,690),(1441,726),(1450,744),(1470,747),(1480,752),(1500,763),(1530,765),(1556,756),(1574,737),(1586,722),(1604,724),(1616,712),(1616,690)])/255
    br=np.interp(np.arange(W),[1383,1408,1420,1460,1510,1562,1612],[684,692,698,702,701,693,678]); k=np.clip((YY-br[None]-1)/5,0,1); own=own*k
    red=np.clip((NS[...,2]-NS[...,1]-60)/14,0,1); own=own*np.where((XX>1575)&(YY>712),1-G(red,.8),1)
    # his skin: the wide tone of his cheeks, continued upwards
    sk=((XX>1476)&(XX<1566)&(YY>708)&(YY<750)&(own>240)).astype(f32); tone=NS[sk>0].mean(0); c=np.zeros((H,W,3),f32)+tone
    g=np.random.RandomState(5).normal(0,1,(H,W)).astype(f32); g=G(g,1.0); g/=g.std(); c=c*(1+.035*g)[...,None]
    X=(XX-1518)/60; c=c*(1.02-.22*np.clip(X,0,1.2)**2-.14*np.clip(-X-.35,0,1))[...,None]
    fa=un([(1466,712),(1467,690),(1472,668),(1484,650),(1504,640),(1532,638),(1556,645),(1570,662),(1577,685),(1578,712)])
    L=cv2.imread(D+'red/look.png',-1).astype(f32); lx,ly=META['red/look']; th=math.radians(EY['rot']); s=EY['s']; co,si=math.cos(th)*s,math.sin(th)*s; M=np.float32([[co,-si,0],[si,co,0]]); q=M[:,:2]@np.float32([1449-lx,735-ly]); M[0,2]=EY['x']-q[0]; M[1,2]=EY['y']-q[1]
    d=cv2.warpAffine(L[...,:3],M,(W,H),flags=cv2.INTER_CUBIC); 
    dm=cv2.warpAffine(G(poly_(L.shape[0],L.shape[1],EYEBAND,lx,ly),2.2),M,(W,H)); lo=G(d*dm[...,None],7)/np.maximum(G(dm,7),1)[...,None]; det=d-lo      # only what is drawn, not the other man's skin
    c=c+det*(1.1-.75*np.clip((YY-679)/6,0,1)*np.clip((np.abs(XX-1508)-9)/5,0,1))[...,None]*(dm/255)[...,None]      # no bags under his eyes
    hi=np.clip(1-((XX-EY['x']+1)/7)**2,0,1)*np.clip((YY-664)/10,0,1)*np.clip((712-YY)/10,0,1); c=c*(1+.07*hi)[...,None]      # light on the bridge of the nose
    sh=np.clip((666-YY)/12,0,1)*.30; c=c*(1-sh)[...,None]      # shade of the brim on his brow
    ka=G(own,.6); a=np.maximum(ka,G(fa,1.3)); m=(np.clip((YY-br[None]-2)/9,0,1)*(ka/255))[...,None]; c=c*(1-m)+NS*m
    e=Brush(1460,640,110,60,8); D_=(58,44,34); M_=(112,80,58)      # the eyes, awake: lid, pupil, a little white; he looks to the left and up
    for q,w,o_ in(([(1473,665),(1484,659),(1497,663)],2.8,.5),([(1512,661),(1527,653),(1546,660)],3.0,.55)): e.ink(e.path(q,False),M_,w,o_)
    for x,y,s_ in((1486,675,.86),(1527,672,1.)):
        e.fill(e.path([(x-10*s_,y+1),(x-2*s_,y-4*s_),(x+10*s_,y+1),(x+1*s_,y+4.5*s_)]),(190,170,146),.72); e.fill(e.path([(x-6*s_,y-3.4*s_),(x-1*s_,y-4*s_),(x+1*s_,y),(x-2*s_,y+3.4*s_),(x-6*s_,y+1.5*s_)]),(56,44,38),.92)
        e.ink(e.path([(x-11*s_,y+1.5),(x-2*s_,y-5*s_),(x+11.5*s_,y+1)],False),D_,1.9,.8); e.ink(e.path([(x-7*s_,y+4),(x+1*s_,y+6.*s_),(x+9*s_,y+3)],False),M_,1.2,.55)
    er,ea=e.done(.05,6); c,_=over(c,a,er,G(ea,.6))
    # hair at both sides, stroke by stroke, running into the painted hair
    B=Brush(1430,625,200,120); R=np.random.RandomState(8)
    for side,x0,x1,n in((-1,1452,1474,60),(1,1568,1606,95)):
        for i in range(n):
            u=R.rand(); x=x0+(x1-x0)*u; y=R.uniform(634,662) if side<0 else R.uniform(632,664); L_=R.uniform(40,72); dx=(-6 if side<0 else 9)*(1-u if side<0 else u)*1.3; col=[(98,80,56),(110,90,62),(126,106,76),(80,66,48)][R.choice(4,p=(.3,.35,.15,.2))]
            yb=min(y+L_,748-10*R.rand() if side<0 else 734-10*R.rand()); B.ink(B.path([(x-dx*.4,y),(x+dx*.5+R.uniform(-2,2),(y+yb)/2),(x+dx,yb)],False),col,R.uniform(1.6,3.2),.8)
    hr,ha=B.done(.09,4); ha=G(ha,.5); c,a=over(c,a,hr,ha)
    kk=(ka/255*np.clip((YY-br[None]-2)/6,0,1)*(((XX<1470)|(XX>1572))))[...,None]; c=c*(1-kk)+NS*kk
    out('red','face',c,a)
    # and the same mouth when he sees her: its corners go up, the cheeks with them
    up=np.zeros((H,W),f32); side=np.zeros((H,W),f32)
    for x,y,w,v,h_ in((1492,735,9,8,6.),(1545,731,9,8,6.),(1486,718,12,9,3.),(1552,714,12,9,3.)): up+=h_*np.exp(-((XX-x)/w)**2-((YY-y)/v)**2)
    up*=np.clip((760-YY)/12,0,1); c2=cv2.remap(c.astype(f32),XX,YY+up,cv2.INTER_CUBIC); e=Brush(1470,700,95,60,8)
    for q in([(1487,722),(1485,728),(1488,734)],[(1551,717),(1554,723),(1551,730)]): e.ink(e.path(q,False),(120,82,58),1.7,.55)
    er,ea=e.done(.05,6); c2,_=over(c2,a,er,G(ea,.6)); out('red','faceS',c2,a)
def hat():
    """his hat again, along its painted edge"""
    k=[(1392,673),(1399,665),(1421,653),(1441,645),(1452,633),(1470,620),(1494,612),(1525,609.5),(1554,611),(1576,616),(1588,624),(1603,630),(1625,633),(1641,639),(1648,648),(1645,657),(1630,668),(1603,678),(1570,686),(1525,692.5),(1485,697),(1454,698),(1425,693),(1403,684)]
    a=curve(k); out('red','hat2',NS,a)
def head2():
    """his painted head as it is, with the painted hair whole on both sides; the hat lies over it and never leaves it"""
    A=smooth(mask('red')); own=A*un([(1440,680),(1441,717),(1449,729),(1463,741),(1482,755),(1500,764),(1530,766),(1556,757),(1574,738),(1586,722),(1604,726),(1620,722),(1622,680)])/255
    red=np.clip((NS[...,2]-NS[...,1]-70)/14,0,1); own=own*np.where(((XX>1580)|(XX<1474))&(YY>712),1-G(np.clip((NS[...,2]-NS[...,1]-44)/12,0,1),.8),1); br=np.interp(np.arange(W),[1383,1408,1420,1460,1510,1562,1612],[684,692,698,702,701,693,678])[None]
    c,_=lay('red/face'); k=np.clip((YY-br-1)/2,0,1)[...,None]; c=c*(1-k)+NS*k; f=un([(1452,690),(1600,680),(1606,700),(1452,712)])*(YY<br+6); out('red','head2',c,np.maximum(own,f))
def curve(k,s=.6):
    from scipy.interpolate import splprep,splev
    q=np.array(k+k[:1],float); t,_=splprep(q.T,s=len(k)*.3,per=True); x,y=splev(np.linspace(0,1,600),t); z=np.zeros((H,W),np.uint8); cv2.fillPoly(z,[(np.stack([x,y],1)*16).round().astype(np.int32)],255,cv2.LINE_AA,4); return G(z,s)
def sec():
    """the second mower's head without the far side of the painting in it; its back; and the same head awake"""
    c,a=lay('right/head'); hy=np.interp(np.arange(W),[2281,2330,2360,2400,2440,2470,2489,2495,2530,2550],[722,712,700,690,688,692,700,728,728,728]); hat=np.clip((hy[None]-YY)/4+.5,0,1)*(a/255)
    ub=un([(2436,684),(2499,690),(2499,727),(2472,723),(2452,708)]); xs=(2496+(XX-2436)%24).astype(int); und=c[YY.astype(int),np.clip(xs,0,W-1)]*.94
    # hair wherever the face was: his own locks turned over, and strokes
    hx=c.copy(); src=c[694:790,2345:2435][:,::-1]; hx[694:790,2425:2515]=src; hx[676:694,2425:2515]=src[:18][::-1]; lim=un([(2336,700),(2400,680),(2486,680),(2490,730),(2482,764),(2468,782),(2440,786),(2400,788),(2362,780),(2334,766),(2326,740)]); ha=np.maximum(np.where(XX<2436,a,0),np.where(XX>=2425,lim,0)); hx=np.where((XX>2425)[...,None],hx,c)
    B=Brush(2320,680,190,125); R=np.random.RandomState(12)
    for i in range(80):
        x=R.uniform(2415,2482); y=R.uniform(688,750); L_=R.uniform(18,36); w=(x-2448)/34; B.ink(B.path([(x,y),(x+w*5+R.uniform(-4,4),y+L_*.5),(x+w*7,min(786,y+L_))],False),[(92,70,42),(112,88,54),(130,104,66),(74,56,34)][R.randint(4)],R.uniform(1.4,2.6),.45)
    hr,hh=B.done(.12,5); hh=np.minimum(hh,G(lim,1.)); hx,ha=over(hx,ha,hr,G(hh,.6)); kh=hat[...,None]; hx=hx*(1-kh)+c*kh; ha=np.maximum(ha,hat*255); uo=np.where(ha>ub,0,1)[...,None]; hx=hx*(ha/255)[...,None]+und*(1-ha/255)[...,None]; ha=np.maximum(ha,G(ub,.7)); out('right','back',hx,ha)
    # the face turned half away: narrower, the hat stays as wide as it is
    for n,k in(('q',.52),):
        mx=np.where(XX>2432,2432+(XX-2432)/np.interp(YY,[690,700],[1,k]),XX).astype(f32); cc=cv2.remap(c,mx,YY.astype(f32),1); aa=cv2.remap(np.where(YY>688,a,0),mx,YY.astype(f32),1); cc=cc*(1-kh)+c*kh; aa=np.maximum(aa,hat*255); aa=np.where((XX>2458)&(YY<727)&(hat<.5),0,aa); cc=cc*(aa/255)[...,None]+und*(1-aa/255)[...,None]; aa=np.maximum(aa,G(ub,.7)); out('right','headq',cc,aa)
    e=Brush(2440,690,60,40,8); e.fill(e.path([(2466,708),(2474,703),(2482,707),(2475,712)]),(180,160,136),.75); e.fill(e.path([(2476,704),(2481,705),(2481,709),(2477,710)]),(52,42,36),.85); e.ink(e.path([(2463,709),(2473,701.5),(2484,706)],False),(56,42,32),1.9,.9); er,ea=e.done(.05,2); cc,_=over(c,a,er,G(ea,.45)); out('right','head3',cc,a)
def secbody():
    """his back with a whole collar and a neck: nothing of the painted-over head is left standing beside it"""
    A=smooth(mask('right')); inn=lambda *q: 255-np.maximum.reduce(q); hd=un([(2262,595),(2570,595),(2570,742),(2502,747),(2489,790),(2466,797),(2445,788),(2405,788),(2370,779),(2335,774),(2312,747),(2326,712),(2280,728),(2262,718)]); c,a=lay('right/torso'); a=a*(1-G(un([(2300,700),(2520,700),(2520,792),(2478,792),(2466,797),(2445,790),(2405,789),(2370,780),(2335,775),(2312,747)]),.7)/255)
    a=np.where((YY<826)&(XX>2478),np.minimum(a,A*(1-hd/255)),a)
    B=Brush(2290,700,220,130); R=np.random.RandomState(3)
    B.fill(B.path([(2362,724),(2432,724),(2440,752),(2446,782),(2400,796),(2362,790),(2352,770)]),(120,92,70))      # the neck in the shade of hat and hair
    st=B.path([(2404,783),(2424,777),(2446,779),(2463,788),(2472,799),(2460,806),(2440,803),(2410,800)]); B.fill(st,(146,56,38)); B.c.save(); B.c.clipPath(st,True)
    for i in range(60): x=R.uniform(2404,2488); y=R.uniform(776,818); B.ink(B.path([(x,y),(x+R.uniform(3,8),y+R.uniform(1,4))],False),[(190,96,44),(132,44,34),(206,160,76)][R.randint(3)],1.5,.7)
    B.c.restore(); B.ink(B.path([(2321,757),(2328,764),(2337,771)],False),(150,128,98),5); cl=[(2334,768),(2348,779),(2374,786),(2404,785),(2428,775),(2442,766)]; B.ink(B.path(cl,False),(120,116,118),13); B.ink(B.path(cl,False),(196,194,190),10); 
    for i in range(26): u=R.uniform(0,.98)*(len(cl)-1); j=int(u); p=np.array(cl[j])+(np.array(cl[j+1])-cl[j])*(u-j)+[0,R.uniform(-4,4)]; d=(np.array(cl[j+1])-cl[j]); d=d/np.linalg.norm(d)*6; B.ink(B.path([tuple(p-d),tuple(p+d)],False),(226,226,222) if R.rand()<.6 else (150,146,146),1.6,.7)
    br,ba=B.done(.05,7); k=(a/255)[...,None]; ba=G(ba,.5); n=br*(1-k)+c*k; out('right','torso2',np.where((a+ba>0)[...,None],n,c),np.maximum(a,ba))
def flask():
    """the painter's own leather flask; only the side that touched the skirt and the loop have been closed"""
    al=curve([(1212,503),(1221,499),(1229,506),(1232,522),(1236,536),(1246,548),(1255,562),(1259,578),(1257,594),(1250,607),(1238,615),(1222,616),(1212,610),(1208,596),(1207,574),(1207,552),(1209,534),(1210,518)],.7); c=NS.copy(); k=np.clip((1213-XX)/4,0,1)[...,None]; mv=cv2.remap(NS,(XX+7).astype(f32),YY.astype(f32),1); c=c*(1-k)+mv*.86*k
    d=cv2.distanceTransform((al>120).astype(np.uint8),cv2.DIST_L2,5); e=np.clip((3-d)/3,0,1)[...,None]*np.clip((YY-512)/8,0,1)[...,None]*.5; c=c*(1-e)+np.array([44,52,96],f32)*e
    B=Brush(1195,480,50,50); B.ink(B.path([(1213,512),(1211,502),(1217,496),(1225,498),(1227,508)],False),(104,62,48),3.4); B.ink(B.path([(1213,512),(1211,502),(1217,496),(1225,498),(1227,508)],False),(172,122,92),1.3,.8); br,ba=B.done(.08,3); c,al=over(c,al,br,ba); lum=c.mean(-1,keepdims=True); c=lum+(c-lum)*.84; c=c*.74+np.array([116,146,176],f32)*.26; c=G(c,.5); mx=np.float32([[1.16,0,-.16*1218],[0,1,0]]); out('woman','flask',cv2.warpAffine(c,mx,(W,H),flags=cv2.INTER_CUBIC),cv2.warpAffine(al,mx,(W,H)))
def armup():
    """her other arm, the one she holds the basket with, seen in the mirror: the painter's sleeve, linen and hand"""
    al=curve([(1087,302),(1096,297),(1107,301),(1111,318),(1111,345),(1112,362),(1124,377),(1138,384),(1136,404),(1122,414),(1106,412),(1094,404),(1084,394),(1079,378),(1077,352),(1079,334),(1086,326)],.6); c=NS.copy(); li=NS[446:478,1207:1217].reshape(-1,3).mean(0); z=G(un([(1080,330),(1108,330),(1110,366),(1098,378),(1084,384),(1080,360)]),1.5)[...,None]/255; hi=NS-G(NS,5); c=c*(1-z*.75)+(li*1.02+hi*1.1)*z*.75
    c=c[:,::-1]; al=al[:,::-1]; mv=np.float32([[1,0,2320-(W-1)],[0,1,0]]); out('woman','armup',cv2.warpAffine(c,mv,(W,H),flags=cv2.INTER_CUBIC),cv2.warpAffine(al,mv,(W,H)))
def bread():
    """a long loaf with three cuts and a round one with a cross: larger than before, so that they can be read as bread"""
    B=Brush(1080,220,170,110); R=np.random.RandomState(7)
    def loaf(x,y,l,w,r,cuts):
        t=math.radians(r); f=lambda u,v:(x+u*math.cos(t)-v*math.sin(t),y+u*math.sin(t)+v*math.cos(t)); p=B.path([f(-l,0),f(-l*.8,-w*.75),f(-l*.3,-w),f(l*.35,-w),f(l*.82,-w*.72),f(l,0),f(l*.8,w*.8),f(0,w),f(-l*.8,w*.8)]); B.fill(p,(160,124,82)); B.c.save(); B.c.clipPath(p,True); B.fill(B.path([f(-l,w*.15),f(0,w*.35),f(l,w*.1),f(l,w*1.3),f(-l,w*1.3)]),(126,88,58),.65); B.fill(B.path([f(-l*.7,-w*.5),f(0,-w*.8),f(l*.7,-w*.5),f(0,-w*.25)]),(196,154,98),.8)
        for a,b,c_,d in cuts: B.ink(B.path([f(a*l,b*w),f(c_*l,d*w)],False),(116,78,52),2.8,.6); B.ink(B.path([f(a*l+1,b*w),f(c_*l+1,d*w)],False),(212,188,144),1.7,.75)
        B.c.restore(); B.ink(p,(112,80,56),1.2,.5)
    loaf(1189,279,30,10.5,-22,[(-.45,-.75,-.25,.25),(0,-.8,.2,.25),(.42,-.75,.62,.2)]); loaf(1137,281,19,15,0,[(-.55,-.35,.55,-.2),(0,-.95,.02,.3)])
    r_,a_=B.done(.10,5); out('woman','bread',G(r_,.5)*(a_>0)[...,None] if False else r_,G(a_,.5))
def sitlegs():
    """the brown hose of the man on the cart, hanging over the hay when he sits"""
    B=Brush(220,480,140,150); R=np.random.RandomState(9)
    for q,w,sh in(([(252,512),(272,520),(286,534),(287,560),(284,592)],21,[(276,588),(293,587),(306,597),(305,604),(278,604)]),([(276,508),(302,514),(320,528),(322,556),(320,584)],22,[(311,580),(329,579),(343,589),(342,596),(313,596)])):
        B.fill(B.path(sh),(52,42,38)); B.ink(B.path(q,False),(70,44,34),w+1.6); B.ink(B.path(q,False),(100,64,48),w-1)
        for i in range(70): u=R.uniform(0,.97)*(len(q)-1); j=int(u); d=np.array(q[j+1],float)-q[j]; p=np.array(q[j])+d*(u-j); d/=np.linalg.norm(d); m=np.array([-d[1],d[0]]); v=R.uniform(-.8,.8)*w/2; p=p+m*v; B.ink(B.path([tuple(p-d*4),tuple(p+d*4)],False),(140,98,68) if v*m[0]<0 or R.rand()<.25 else (82,42,30),1.5,.7)
    out('man','sitlegs',*B.done(.12,4))
    c,a=lay('man/body'); br=((c[...,2]-c[...,0])>16)&(YY>420); br=cv2.dilate(br.astype(np.uint8),np.ones((5,5),np.uint8)); a=np.where(br>0,0,a); a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); a=Q.biggest(a,.3); out('man','body2',c,G(a,.7))
def armdown():
    """the arm that carries the flask, along its painted edge, its linen as white as the other sleeve"""
    al=curve([(1180,384),(1190,388),(1203,402),(1210,420),(1214,436),(1221,452),(1225,472),(1225,494),(1218,503),(1209,502),(1206,486),(1203,464),(1198,444),(1190,424),(1183,404)],.6); c=NS.copy(); li=NS[446:478,1207:1217].reshape(-1,3).mean(0); hi=NS-G(NS,5); z=(np.clip((YY-438)/4,0,1)*np.clip((490-YY)/4,0,1))[...,None]*.7; c=c*(1-z)+(li*1.02+hi*1.1)*z; ha=np.clip((YY-489)/4,0,1)[...,None]*.6; c=c*(1-ha)+(NS[300:324,1090:1104].reshape(-1,3).mean(0)+hi)*ha
    d=cv2.distanceTransform((al>120).astype(np.uint8),cv2.DIST_L2,5); e=np.clip((2.2-d)/2,0,1)[...,None]*.35; c=c*(1-e)+np.array([92,96,108],f32)*e; out('woman','armdn',c,al)
def redbody():
    """his left shoulder keeps the painter's folds"""
    c,a=lay('red/torso'); z=G(un([(1588,724),(1614,727),(1640,744),(1662,772),(1668,810),(1600,800),(1584,770)]),2)/255*(smooth(mask('red'))>200); k=z[...,None]; c=c*(1-k)+NS*k; a=np.maximum(a,z*255*(XX<1640)); z=np.maximum(un([(1436,708),(1470,720),(1484,738),(1484,758),(1436,752)]),un([(1578,740),(1590,718),(1628,704),(1630,738),(1590,748)]))/255*np.clip((NS[...,2]-NS[...,1]-40)/12,0,1)*(smooth(mask('red'))/255); z=G(z,.8); k=(z*(1-a/255))[...,None]; c=c*(1-k)+NS*k; out('red','torso2',c,np.maximum(a,z*255))
def sky():
    """the added upper sky as light and as warm as the painted one"""
    a=cv2.imread(PL+'land.png').astype(f32); N=300; t=np.linspace(1,0,N)[:,None,None]; old=1-t*np.array([.045,.115,.20],f32); new=1-t*np.array([-.005,.03,.065],f32); a[:N]*=new/old; y=np.arange(a.shape[0])[:,None,None]; k=np.clip((430-y)/160,0,1)*np.clip((y+60)/300,0,1); lum=a.mean(-1,keepdims=True); k=k*np.clip((lum-150)/18,0,1); a*=1+k*np.array([.0,.025,.055],f32); cv2.imwrite(PL+'land2.png',np.clip(a,0,255).astype(np.uint8))
EY=dict(rot=13,s=1.10,x=1511,y=711); EYEBAND=[(1400,700),(1418,690),(1440,682),(1462,680),(1474,686),(1476,706),(1468,716),(1456,722),(1456,734),(1438,738),(1428,728),(1408,728),(1402,716)]
if __name__=='__main__':
    for n in sys.argv[1:] or ['face','hat','head2','sec','secbody','flask','armup','bread','sitlegs','armdown','redbody','sky']: globals()[n]()
    json.dump(META,open(D+'parts.json','w'),indent=0)
