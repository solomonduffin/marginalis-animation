"""Step 10, after bake9 (version 3): everybody else gets his work back. Flax woman, thresher in the barn, woman with the basket, the hogs and the pigs, each as a few whole poses out of the painter's own paint. What a limb uncovers is filled with the paint next to it, mirrored over its edge, so the grain stays his.
-> assets/cut/s23/live/*.png + live.json {name:[x0,y0,w,h]} in canvas pixels. Changes nothing that the other bakes made.   python scenes/s23/bake10.py [flax] [barn] [right] [pigs]"""
import cv2,numpy as np,json,os,sys,math
what=[a for a in sys.argv[1:]] or ['flax','barn','right','pigs']; sys.argv=sys.argv[:1]; sys.path.insert(0,'scenes/s23'); cv2.setNumThreads(4)
from men import P,H,Wd,PD,RAW,part,raw,over,bleed,tight,Field,M,ap,C,J
from scipy.interpolate import RBFInterpolator
PL='assets/plates/s23/'; OUT=C+'live/'; os.makedirs(OUT,exist_ok=True); D=json.load(open(OUT+'live.json')) if os.path.exists(OUT+'live.json') else {}
G=lambda a,s:cv2.GaussianBlur(a,(0,0),s); MID=cv2.imread(PL+'mid.png',-1).astype(np.float32); Y,X=np.mgrid[0:H,0:Wd].astype(np.float32)
def save(n,im,box=None):
    """im: canvas rgba, 0..255 and 0..1"""
    a=im[...,3]
    if box is None: ys,xs=np.where(a>.01); box=(max(0,xs.min()-3),max(0,ys.min()-3),min(Wd,xs.max()+4),min(H,ys.max()+4))
    x0,y0,x1,y1=[int(v) for v in box]; cv2.imwrite(OUT+n+'.png',np.dstack([im[...,:3],a*255])[y0:y1,x0:x1].clip(0,255).astype(np.uint8)); D[n]=[x0,y0,x1-x0,y1-y0]
def clear(im,m,box,grow=7,soft=2.,avoid=None):
    """the paint next to the mask, mirrored over its edge, closes it; nothing is taken from avoid"""
    x0,y0,x1,y1=box; q=im[y0:y1,x0:x1].astype(np.float32); z=cv2.dilate((m[y0:y1,x0:x1]>.1).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(grow,grow))); z0=z; z=z if avoid is None else np.maximum(z,(avoid[y0:y1,x0:x1]>.05).astype(np.uint8)); _,lab=cv2.distanceTransformWithLabels(z,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); yy,xx=np.mgrid[0:z.shape[0],0:z.shape[1]]; oy,ox=np.where(z==0); lut=np.zeros((lab.max()+1,2),np.float32); lut[lab[oy,ox]]=np.stack([ox,oy],-1); n=lut[lab]; mx,my=2*n[...,0]-xx,2*n[...,1]-yy; mx=np.abs(mx); my=np.abs(my); mx=np.minimum(mx,2*(z.shape[1]-1)-mx); my=np.minimum(my,2*(z.shape[0]-1)-my)
    bad=cv2.remap(z.astype(np.float32),mx.astype(np.float32),my.astype(np.float32),cv2.INTER_NEAREST)>0; f=cv2.remap(q,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR); f2=q[n[...,1].astype(int).clip(0,z.shape[0]-1),n[...,0].astype(int).clip(0,z.shape[1]-1)]; f=np.where(bad[...,None],G(f2,2.),f)
    for s in(3.,): e=G(f,s); k=cv2.GaussianBlur((np.abs(cv2.Laplacian(lab.astype(np.float32),cv2.CV_32F))>0).astype(np.float32),(0,0),1.5)[...,None].clip(0,1)*.6*(z[...,None]); f=f*(1-k)+e*k
    k=G(z0.astype(np.float32),soft*.5).clip(0,1)[...,None]; o=im.copy(); o[y0:y1,x0:x1]=q*(1-k)+f*k; return o
def grain(im,m,sm,seed=5):
    """dark ground made of small pieces of his own dark ground sm"""
    ys,xs=np.where(m>.01); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; sh,sw=sm.shape[:2]; a,b=min(34,sh),min(33,sw); R=np.random.RandomState(seed); t=np.zeros((y1-y0,x1-x0,3),np.float32); w=np.zeros(t.shape[:2]+(1,),np.float32); kk=np.outer(np.sin(np.pi*(np.arange(a)+.5)/a),np.sin(np.pi*(np.arange(b)+.5)/b))[...,None]; me=sm.mean((0,1))
    for y in range(-a//2,y1-y0,a//3):
        for x in range(-b//2,x1-x0,b//3):
            i,j=R.randint(0,sh-a+1),R.randint(0,sw-b+1); q=sm[i:i+a,j:j+b]-me; q=q[:,::-1] if R.rand()<.5 else q; ya,xa=max(0,y),max(0,x); yb,xb=min(y1-y0,y+a),min(x1-x0,x+b); t[ya:yb,xa:xb]+=(q*kk)[ya-y:yb-y,xa-x:xb-x]; w[ya:yb,xa:xb]+=kk[ya-y:yb-y,xa-x:xb-x]**2
    z=im.copy(); z[y0:y1,x0:x1]=me+t/np.sqrt(np.maximum(w,1e-3)); k=m[...,None]; return im*(1-k)+z*k
def cut(m,src=RAW): a=m.copy(); return np.dstack([bleed(src[...,:3],a),a])
def paint(L):
    """L: (piece, matrix or function or None, brightness), back to front -> canvas rgba"""
    F=Field(); ba=None
    for im,f,*b in L:
        if f is None: ba=im if ba is None else over(ba,im); continue          # what stays lies under all that moves
        F.put(im,(lambda V,f=f:ap(f,V)) if isinstance(f,np.ndarray) else f,6,b[0] if b else 1.)
    F.su.flushAndSubmit() if hasattr(F.su,'flushAndSubmit') else None; a=F.a[PD:PD+H,PD:PD+Wd].astype(np.float32); al=a[...,3:]/255; o=np.dstack([a[...,:3]/np.maximum(al,1e-3),al[...,0]]); return o if ba is None else over(ba,o)
def lines(im,L,seed=0):
    """his thin pale strokes: L = [(points, colour bgr, width, alpha)]"""
    im=im.copy()
    for q,col,w,al in L:
        z=np.zeros((H,Wd),np.uint8); cv2.polylines(z,[np.round(np.array(q)*16).astype(np.int32)],False,255,max(1,int(round(w))),cv2.LINE_AA,4); z=G(z.astype(np.float32)/255,.7)*al; R=np.random.RandomState(seed); z*=.82+.18*G(R.rand(H//4+1,Wd//4+1).astype(np.float32),1.).repeat(4,0).repeat(4,1)[:H,:Wd]*2; z=z.clip(0,1)[...,None]; a=im[...,3:]; o=z+a*(1-z); im=np.dstack([(np.array(col,np.float32)*z+im[...,:3]*a*(1-z))/np.maximum(o,1e-4),o])
    return im
# ---------------------------------------------------------------- the flax woman: forearm, fist and blade; the rest of her is the plate
if 'flax' in what:
    blade=P([(379,973),(392,970),(405,975),(414,984),(421,1000),(425,1016),(424,1040),(424,1080),(426,1108),(432,1123),(441,1160),(447,1206),(440,1209),(435,1180),(428,1140),(415,1136),(405,1118),(394,1082),(380,1050),(370,1025),(366,1003),(369,985)],.7); fist=P([(391,1183),(394,1165),(399,1150),(412,1138),(425,1136),(436,1128),(441,1142),(441,1156),(436,1168),(420,1180),(416,1192),(402,1190)],.7); fore=P([(352,1226),(362,1211),(378,1196),(388,1186),(404,1184),(418,1194),(416,1212),(408,1234),(398,1250),(384,1266),(368,1274),(350,1270)],.7)
    box=(290,940,560,1330); hand=cut(np.maximum(blade,fist)); fo=cut(fore); b=np.dstack([MID[...,:3],np.ones((H,Wd),np.float32)]); 
    wo_=hand.copy(); hz=G((blade>.5).astype(np.float32),2.2); ed=np.clip((.86-hz)/.3,0,1)*(blade>.3); body_=np.clip(blade-fist,0,1)[...,None]; tone=hand[...,:3]*np.array([.52,.66,.78],np.float32)+np.array([4,14,24]); tone=tone*(1-.72*ed[...,None])+np.array([22,30,44])*.72*ed[...,None]; hand[...,:3]=hand[...,:3]*(1-body_)+tone*body_          # pale and thin as painted, it vanished against wall and board
    arm=np.maximum(np.maximum(blade,fist),P([(366,1208),(378,1196),(388,1186),(404,1184),(418,1194),(416,1212),(408,1232),(398,1246),(386,1240),(372,1226)],.7)); cl=clear(MID[...,:3],arm,box,9,avoid=np.maximum(part('wL_body')[...,3],P([(395,1240),(450,1280),(420,1310),(370,1275)],0)))
    E_=(372,1250); W_=(406,1182)
    POSE=dict(back=(-5,-3),up=(0,0),mid=(34,26),hit=(62,45),low=(56,42))
    for n,(e,w) in POSE.items():
        A=M(e,*E_); o=paint([(np.dstack([cl,np.ones((H,Wd),np.float32)]),None),(hand,A@M(w,*W_)),(fo,A)])
        x0,y0,x1,y1=(300,930,720,1340); k=np.clip(np.minimum(np.minimum(X-x0,x1-X),np.minimum(Y-y0,y1-Y))/12.,0,1); o[...,3]=k; save('flax_'+n,o,(x0,y0,x1,y1))
# ---------------------------------------------------------------- the man in the barn
if 'barn' in what:
    up=P([(2049,832),(2058,818),(2074,820),(2077,812),(2090,803),(2104,800),(2117,802),(2126,812),(2131,824),(2144,833),(2154,846),(2166,866),(2174,882),(2172,890),(2160,897),(2142,908),(2128,914),(2121,910),(2110,900),(2100,888),(2078,889),(2068,880),(2064,872),(2052,862)],.7); piece=cut(up); st_=np.zeros((H,Wd),np.uint8)
    for q in([(2036,852),(2050,838),(2080,803),(2121,766)],[(2122,772),(2136,781),(2160,789)]): cv2.polylines(st_,[np.array(q,np.int32)],False,1,9)
    dk=grain(MID[...,:3],G(cv2.dilate(np.maximum(up,st_.astype(np.float32)),np.ones((9,9))),2.).clip(0,1)*(Y<918)*(X>2015)*(X<2196),MID[752:798,2030:2110,:3]); full=lambda q:np.dstack([q,np.ones((H,Wd),np.float32)]); legs=cut(P([(2168,884),(2180,890),(2188,912),(2184,936),(2176,956),(2168,972),(2170,1004),(2098,1004),(2098,970),(2108,945),(2118,920),(2126,913),(2142,907)],.7)); GR,HI=(150,146,146),(186,186,184)
    def flail(a,b,c,d): c,d=np.array(c,float),np.array(d,float); e=(d-c)/np.hypot(*(d-c)); return [((a,b),(34,38,46),4,.6),((a,b),GL,2,.95),((a,b),(140,172,200),1,.5),((tuple(b),tuple(c+e*5)),(60,76,100),2,.9),((tuple(c+e*6),tuple(d)),(34,38,46),7,.6),((tuple(c+e*6),tuple(d)),GB,4,1.),((tuple(c+e*6-[0,1]),tuple(d-[0,1])),(130,164,194),1,.6)]
    def on(m,p): return tuple(ap(m,[p])[0])
    trunk=cut(up*(1-P([(2030,790),(2064,790),(2070,812),(2068,836),(2076,868),(2082,892),(2060,900),(2030,900)],1.))); SL,SH,SK,DK=(140,144,150),(186,188,190),(104,122,156),(62,60,62); GL=(84,120,158); GB=(70,104,140)          # wood: a thin staff, a short thick beater, a leather link between them
    def arm(o,S,E,Hn,w=13):          # sleeve in two strokes with folds, a hand at its end
        o=lines(o,[((S,E,Hn),DK,w+4,.7),((S,E),SL,w,1.),((E,Hn),SL,w-4,1.)],2); z=(P([S,E,Hn],0)*0)+0.; cv2.polylines(z,[np.round(np.array([S,E,Hn])).astype(np.int32)],False,1.,w); R=np.random.RandomState(4); g=G(R.randn(H//2,Wd//2).astype(np.float32),1.1); g=cv2.resize(g/g.std(),(Wd,H)); o[...,:3]=o[...,:3]+(g*z)[...,None]*13
        d=np.subtract(E,S)/np.hypot(*np.subtract(E,S)); n=np.array([-d[1],d[0]])
        for q,a in((-5,.7),(0,.45),(5,.6)): o=lines(o,[((tuple(np.array(S)+n*q+d*4),tuple(np.array(E)+n*q*.8-d*3)),SH,2,a)],q+9)
        return lines(o,[((Hn,(Hn[0]-3,Hn[1]+6)),DK,13,.8),((Hn,(Hn[0]-3,Hn[1]+6)),SK,9,1.)])
    for n,(r,dx,dy,E,Hn,tip,s2) in dict(back=(5,2,-1,None,None,(2132,770),(2150,808)),mid=(-8,0,0,(2052,842),(2040,808),(2032,762),(2086,768)),hit=(-20,1,3,(2066,908),(2046,926),(2024,962),(2098,984)),low=(-16,1,2,(2066,902),(2046,918),(2024,956),(2096,980))).items():
        A=M(r,2160,900,dx,dy); o=paint([(full(dk),None),(legs,None)]); tip=np.array(tip,float)
        if E is None: h0=np.array(on(A,(2054,836))); u=(tip-h0)/np.hypot(*(tip-h0)); o=lines(o,flail(h0-u*24,tip,(2134,774),s2)); o=over(o,paint([(piece,A)])); fi=on(A,(2060,828)); o=lines(o,[(((fi[0]-3,fi[1]-9),(fi[0]-4,fi[1]+9)),(128,140,158),6,.7)])
        else:
            h0=np.array(Hn,float); u=(tip-h0)/np.hypot(*(tip-h0)); S=on(A,(2090,872)); S2=on(A,(2098,862)); o=arm(o,S2,(E[0]+9,E[1]-3),(Hn[0]+4,Hn[1]-6),11); o=over(o,paint([(trunk,A)])); o=arm(o,S,E,Hn)
            o=lines(o,flail(tuple(h0-u*22),tuple(tip),tuple(tip+u*2),s2)); o=lines(o,[(((h0[0]-4,h0[1]-1),(h0[0]+4,h0[1]+3)),SK,8,1.)])
        if n=='hit':
            R=np.random.RandomState(3); o=lines(o,[(((x,y),(x+R.uniform(-14,14),y-R.uniform(10,26))),(100,158,178),1.5,.9) for x,y in zip(R.uniform(2026,2104,22),R.uniform(925,975,22))])
        x0,y0,x1,y1=(2014,750,2200,1007); o[...,3]=np.clip(np.minimum(np.minimum(X-x0,x1-X),np.minimum(Y-y0,y1-Y))/5.,0,1); save('barn_'+n,o,(x0,y0,x1,y1))
# ---------------------------------------------------------------- right corner: hogs, woman, basket
if 'right' in what:
    from men import full as full_
    co=full_(C+'corner.png',*J['corner'][:2]); wo=np.maximum(part('wR')[...,3],part('basket')[...,3]); wo=np.maximum(wo,P([(2598,1494),(2604,1462),(2624,1434),(2650,1410),(2676,1396),(2688,1364),(2704,1356),(2724,1362),(2770,1448),(2768,1482),(2752,1504),(2724,1530),(2700,1545),(2670,1538),(2630,1520)],.7)); cn,_=cv2.findContours(((wo>.5)&(Y>1660)).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); z=np.zeros((H,Wd),np.uint8); cv2.drawContours(z,cn,-1,1,-1); wo=np.maximum(wo,z.astype(np.float32)); hg=np.maximum(part('hog1')[...,3],part('hog2')[...,3]); hg=np.maximum(hg,P([(2411,1342),(2478,1354),(2512,1478),(2492,1502),(2412,1440)],.7)); hg=np.maximum(hg,P([(2566,1450),(2600,1356),(2614,1334),(2664,1334),(2664,1420),(2600,1500),(2562,1488)],.7))
    base=RAW.copy(); bx=(2384,1014,2990,1766); bg=MID[...,:3].copy(); k=co[...,3:]; comp=bg*(1-k)+RAW*k; b1=clear(comp,np.maximum(np.maximum(wo,hg*(X<2700)),cv2.dilate(wo,np.ones((13,13)))*(X>2850)),bx,9)
    # the windows behind the hogs: his own dark, no mirror of the snouts
    for x0,x1 in((2407,2521),(2543,2663)):
        m=P([(x0,1328),(x1,1328),(x1,1486),(x0,1486)],1.5); b1=grain(b1,m*np.clip(G(cv2.dilate(hg,np.ones((9,9))),1.),0,1),RAW[1345:1440,2486:2519])
    sill=P([(2404,1487),(2612,1487),(2612,1500),(2404,1500)],.8)*np.clip(G(cv2.dilate(hg,np.ones((7,7))),1.),0,1); src=np.roll(RAW,0,1); piece=RAW[1487:1500,2505:2560].mean(1,keepdims=True)+(RAW[1487:1500,2505:2560]-G(RAW,3.)[1487:1500,2505:2560])[:,np.abs(np.mod(np.arange(208),108)-54)]; z=b1.copy(); z[1487:1500,2404:2612]=piece; b1=b1*(1-sill[...,None])+z*sill[...,None]
    save('corner_bg',np.dstack([b1,co[...,3]]),(2380,1010,2942,1768))
    for n in('hog1','hog2'): m=tight(part(n)[...,3],3); save(n,np.dstack([bleed(RAW,m),m]))
    # she: one layer, bent in one piece from the hip; the basket and both hands turn together
    we=full_(C+'wR_edge.png',*J['wR_edge'][:2]); a=tight(wo,3); a=a*np.clip((2938-X)/2.,0,1); w=over(we,np.dstack([bleed(RAW,a),a])); bk=np.array([(2602,1496),(2612,1455),(2640,1425),(2676,1400),(2690,1372),(2712,1372),(2710,1408),(2640,1514),(2690,1540),(2728,1520),(2750,1492),(2744,1470),(2700,1470),(2660,1460)],float); up=np.array([(2642,1105),(2700,1062),(2770,1052),(2830,1060),(2880,1090),(2856,1140),(2880,1190),(2900,1280),(2700,1160),(2740,1180),(2860,1240),(2800,1240),(2790,1330)],float); fix=np.array([(2745,1690),(2700,1735),(2800,1735),(2900,1700),(2960,1700),(2780,1600),(2850,1600),(2930,1600),(2965,1500),(2900,1500)],float)
    for n,(be,ba) in dict(p0=(0,0),p1=(-2,-8),p2=(-4.2,-17),p3=(-3.6,-12)).items():
        if n=='p0': save('fed_'+n,w); continue
        B=M(be,2850,1520); Q=M(ba,2715,1450); c1=ap(B,ap(Q,bk)); c2=ap(B,up); s=np.vstack([bk,up,fix]); d=np.vstack([c1,c2,fix])-s; f=RBFInterpolator(s,d,kernel='thin_plate_spline',smoothing=4.); save('fed_'+n,paint([(w,lambda V:V+f(V))]))
# ---------------------------------------------------------------- the pigs
if 'pigs' in what:
    c=part('pigC'); LG=dict(rn=([(1890,1470),(1902,1452),(1920,1436),(1950,1436),(1930,1462),(1918,1484),(1930,1524),(1896,1526),(1886,1490)],(1932,1444)),rf=([(1944,1450),(1964,1450),(1962,1482),(1980,1510),(1976,1526),(1950,1524),(1934,1492),(1936,1468)],(1952,1452)),fn=([(2072,1462),(2106,1462),(2086,1498),(2078,1520),(2076,1542),(2086,1562),(2070,1570),(2048,1544),(2054,1512),(2064,1484)],(2088,1466)),ff=([(2098,1468),(2120,1470),(2114,1520),(2128,1546),(2108,1556),(2094,1530),(2088,1502)],(2106,1470)))
    m={k:P(q,.7) for k,(q,_) in LG.items()}; L={k:np.dstack([c[...,:3],c[...,3]*v]) for k,v in m.items()}; bl=[(1893,1436),(1935,1456),(1990,1462),(2040,1474),(2072,1482),(2112,1482),(2130,1482)]; under=(Y>np.interp(X,*zip(*bl))+1); al=np.max([v for v in m.values()],0)*under; bo=np.dstack([c[...,:3],c[...,3]*(1-al)]); NK=(2128,1420)
    def head(r):
        A=M(r,*NK); return lambda V:V+(ap(A,V)-V)*np.clip((V[:,:1]-2105)/60.,0,1)**1.5
    TROT=[(22,-20,-22,20,-3),(6,-4,-6,4,-9),(-20,22,20,-22,-3),(-4,6,4,-6,-9)]          # near and far leg of the back, of the front, body
    for i,(a,b,d,e,y) in enumerate(TROT): save(f'pigC_t{i}',paint([(L['rf'],M(b,*LG['rf'][1],0,y),.86),(L['ff'],M(e,*LG['ff'][1],0,y),.86),(L['rn'],M(a,*LG['rn'][1],0,y)),(L['fn'],M(d,*LG['fn'][1],0,y)),(bo,(lambda V,y=y:V+[0,y]))]))
    for n,r in(('h0',0),('h1',7),('h2',13),('hu',-8)): save('pigC_'+n,paint([(c,head(r))]))
    d=part('pigD'); 
    # in the painting his front legs hang in the air (a trough stood there); here the painted leg is turned down and he stands on all four, roots, and paws the ground once
    fl_=P([(2280,1650),(2292,1640),(2316,1637),(2330,1636),(2360,1636),(2380,1642),(2380,1672),(2346,1672),(2316,1667),(2296,1664)],1.2); leg=np.dstack([d[...,:3],d[...,3]*fl_]); ou=P([(2322,1634),(2390,1630),(2390,1680),(2280,1680),(2284,1655),(2300,1658),(2316,1654)],1.6); bd=np.dstack([d[...,:3],d[...,3]*(1-ou)]); FP=(2298,1650); near_=leg.copy(); near_[...,3]*=np.clip((X-2284)/26.,0,1)          # the near leg grows out of the shoulder
    def leg_(r,k,x): B_=M(r,*FP,x,0); st=np.array([[k,0,FP[0]*(1-k)],[0,1.12,FP[1]*(1-1.12)],[0,0,1.]]); return B_@st
    for n,r,a,b_ in(('h0',2,84,66),('h1',10,84,66),('h2',17,84,66),('h3',10,48,70)):
        A=M(r,2292,1600); save('pigD_'+n,paint([(leg,leg_(b_,1.27,18),.72),(bd,lambda V,A=A:V+(ap(A,V)-V)*np.clip((V[:,:1]-2262)/84.,0,1)**1.2),(near_,leg_(a,1.24,-8))]))
    b=part('pigB'); mf=P([(1338,1052),(1352,1048),(1392,1068),(1392,1092),(1372,1090),(1336,1068)],.8)*(b[...,3]>0); mb=P([(1254,1060),(1290,1056),(1292,1100),(1256,1106)],.8); lg=lambda m:np.dstack([b[...,:3],b[...,3]*m]); bo=np.dstack([b[...,:3],b[...,3]*(1-np.clip(mf+mb,0,1))])
    for n,ro,f1,f2,b1,b2,he,sn in(('g0',0,0,14,0,-20,0,0),('g1',5,62,40,-34,-14,0,0),('g2',-4,28,8,22,40,0,0),('h0',0,74,58,0,12,0,0),('h1',0,74,58,0,12,16,0),('h2',0,74,58,0,12,25,-6)):
        T=M(ro,1330,1060); A=M(he,1356,1040); hv=lambda V,A=A,T=T:ap(T,V+(ap(A,V)-V)*(np.clip((V[:,:1]-1346)/34.,0,1)*np.clip((1062-V[:,1:])/8.,0,1))); FP,BP_=(1346,1062),(1272,1056)
        save('pigB_'+n,paint([(lg(mb),T@M(b2,*BP_,7,-1),.8),(lg(mf),T@M(f2,*FP,-9,-1),.8),(lg(mb),T@M(b1,*BP_)),(lg(mf),T@M(f1,*FP)),(bo,hv)]))
    a=part('pigA'); la=lambda q:np.dstack([a[...,:3],a[...,3]*P(q,.7)]); L1=la([(1322,972),(1346,970),(1346,992),(1322,992)]); L2=la([(1384,974),(1404,970),(1404,992),(1382,992)]); ab=np.dstack([a[...,:3],a[...,3]*(1-(Y>977)*(P([(1322,972),(1346,970),(1346,992),(1322,992)],.7)+P([(1384,974),(1404,970),(1404,992),(1382,992)],.7)))])
    for n,ro,l1,l2,he in(('g0',4,28,-26,0),('g1',-4,-26,28,0),('g2',0,0,0,0),('h0',0,0,0,0),('h1',0,0,0,10),('h2',0,0,0,18)):
        T=M(ro,1375,968); A=M(he,1392,962); save('pigA_'+n,paint([(L1,T@M(-l1,1336,974,5,-1),.8),(L2,T@M(-l2,1394,976,-5,-1),.8),(L1,T@M(l1,1336,974)),(L2,T@M(l2,1394,976)),(ab,lambda V,A=A,T=T:ap(T,V+(ap(A,V)-V)*np.clip((V[:,:1]-1385)/18.,0,1)))]))
json.dump(D,open(OUT+'live.json','w')); print(D)
