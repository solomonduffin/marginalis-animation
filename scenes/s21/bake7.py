"""boat, people, riders as separate pieces; every piece keeps its place in P pixels (name.json)"""
from lib21 import *
from bake2 import ss,line
E=np.asarray(Image.open(F+'E.png').convert('RGB')).astype(np.float32); B=lambda a,s: cv2.GaussianBlur(a,(0,0),s)
mm=lambda n: np.asarray(Image.open(F+'m_'+n+'.png')).astype(np.float32)/255
G=B(E,.9); lum=G@np.array([.3,.59,.11],np.float32)
X=lambda *a: np.maximum.reduce(a)
_sam=sam
def sam(n,*a,**k):
    m=_sam(n,*a,**k); return m if n in('pole','swanpole','birds','falcon') else np.clip((B(m,1.7)-.5)*2.6+.5,0,1)      # one calm outline, no saw teeth
def under(st,mv,r=13):
    """alpha of the still part: loses the thin rim of the moving part, reaches r px under it where it is solid"""
    s=st*(1-B(grow(mv,3),.8)); solid=grow(grow((s>.5).astype(np.float32),-4),4); return X(s,np.minimum(B(grow(mv,4),.8),B(grow(solid,r),1.)))
def boat():
    fl=line([(1566,939),(1676,1020)],10)*ss(150-lum,0,25); flut=X(sam('flut'),fl)
    jug=X(sam('jug'),np.minimum(sam('blue'),poly([(1268,925),(1292,930),(1319,962),(1313,1000),(1302,1012),(1280,1016),(1262,1000)],.6))); sleeve=np.minimum(sam('blue'),poly([(1216,1003),(1270,1003),(1300,1003),(1322,993),(1322,1012),(1300,1042),(1270,1055),(1240,1066),(1222,1046)],.6))*(1-jug)
    bh=np.minimum(sam('blue'),poly([(1020,840),(1225,840),(1225,908),(1203,914),(1186,926),(1177,942),(1180,962),(1178,986),(1150,990),(1120,979),(1060,987),(1030,965)],.7))*(1-jug)
    lh=np.minimum(sam('lady'),poly([(1750,872),(1772,790),(1930,790),(1955,862),(1906,872),(1917,910),(1937,958),(1938,984),(1902,958),(1884,936),(1873,980),(1845,978),(1820,976),(1788,979),(1797,929),(1778,944),(1766,932),(1796,872)],.7))
    ha=np.minimum(sam('lady'),poly([(1757,1066),(1768,1066),(1800,1054),(1822,1066),(1833,1076),(1829,1086),(1806,1091),(1782,1101),(1760,1102)],.8))
    old=poly([(2075,780),(2112,780),(2114,900),(2105,919),(2088,912),(2080,880)],.6); old=np.maximum(old,poly([(2080,775),(2230,775),(2230,850),(2196,868),(2180,892),(2150,897),(2118,889),(2098,872),(2080,850)],.6)); bm=X(sam('boatman')*(1-old),sam('pole'),line([(2056,925),(2043,1003)],9))
    bot=sam('bottle'); oar=sam('swanpole'); st=mm('stern'); bw=mm('bow')
    mov=X(flut,jug,sleeve,bh,lh,ha,sam('boatman'),bm,bot,oar); hull=mm('hull'); stat=X(sam('lady'),sam('orange'),sam('blue'),mm('b2'),mm('b3'),mm('b4'),mm('b5'),mm('b6'),mm('hoops'))*(1-mov)
    fix=X(grow(mov,6),poly([(1790,1250),(1900,1262),(1900,1345),(1785,1348)]),poly([(1990,1235),(2090,1232),(2090,1300),(1990,1318)]),poly([(1655,1200),(1795,1200),(1795,1345),(1650,1345)]))
    base=lama(E,fix*(np.arange(PW)[None]>0),1500); base=over(E,base,B(grow(fix,1),1.))
    body=X(sam('lady')*poly([(1690,985),(1786,940),(1880,940),(1960,985),(2020,1230),(1690,1230)],.8),sam('blue')*poly([(1020,975),(1180,975),(1212,1000),(1236,1040),(1330,1090),(1330,1230),(1020,1230)],.8),sam('orange'))
    leafm=(lambda g: ss((g[...,1]-.5*(g[...,0]+g[...,2]))/np.maximum(g.mean(-1),30),.12,.22)*ss(150-g.mean(-1),0,20))(B(base,.8)); green=X(*[mm(n) for n in('b2','b3','b4','b5','b6')]); al=X(hull,mm('hoops')*(1-B(grow(mov,1),.6)),body,green*(1-B(grow(mov,2),.8)),np.minimum(leafm,np.minimum(B(grow(mov,3),.8),B(grow(green,12),1.)))*(1-poly([(1395,820),(1560,820),(1560,1080),(1395,1080)])),np.minimum(np.minimum(sam('flut'),grow(sam('orange'),12)),1))
    pass
    keep=X(al*(1-st*0),0*al); put('boat',base,keep*(1-np.minimum(1,X(st,bw)*(1-hull))))
    tw=lambda L: B(X(*[line(p,w) for p,w in L]),.5)
    TS=tw([([(702,1033),(676,1018),(645,1003),(618,985),(592,974)],4),([(645,1003),(600,1010),(560,1014)],3),([(700,1036),(664,1062),(612,1106)],3),([(712,1056),(726,1086),(742,1112)],3),([(716,1016),(752,1000),(792,985)],3)])*(1-hull); TB=tw([([(2490,1050),(2524,1096),(2550,1170)],4),([(2500,1045),(2556,1062),(2610,1106)],3),([(2528,1100),(2480,1152),(2456,1206)],3),([(2520,1040),(2566,1012),(2596,1002)],3)])*(1-hull)*.85
    dk=np.broadcast_to(np.array([74,66,52.],np.float32),E.shape); put('stern',over(dk,E,st),X(st,TS)); put('bow',over(dk,E,bw),X(bw,TB)); put('flut',E,flut); put('blue_head',E,bh); put('jug',E,jug); put('sleeve',E,sleeve); put('lady_hand',E,ha); put('boatman',E,bm); put('bottle',E,bot); put('oar',E,oar)
    # her eyes: painted, down to the lute, up to the bridge
    put('lady_head',E,lh)
    for n,dx,dy in(('lady_up',-3.2,-3.6),('lady_dn',-1.,3.4)):
        a=E.copy(); s=8; sk1=(186,166,142); sk2=(170,141,114)
        for (cx,cy) in((1808,853),(1854,852)):
            x0,y0=cx-20,cy-16; c=cv2.resize(a[y0:y0+32,x0:x0+40],None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC); ey=lambda x,y:(int((x-x0)*s),int((y-y0)*s))
            cv2.ellipse(c,ey(cx+(1 if cx<1830 else 1),cy),(int(8*s),int(5.4*s)),0,0,360,sk1,-1,cv2.LINE_AA); c=B(c,3)
            cv2.circle(c,ey(cx+dx+1,cy+dy*.75),int(3.7*s),(62,48,40),-1,cv2.LINE_AA); cv2.circle(c,ey(cx+dx+2.2,cy+dy*.75-1.3),int(1.1*s),(206,192,168),-1,cv2.LINE_AA)
            if n=='lady_dn': cv2.ellipse(c,ey(cx+1,cy-3.6),(int(9*s),int(4.*s)),0,180,360,sk2,-1,cv2.LINE_AA); cv2.rectangle(c,ey(cx-8,cy-3.6),ey(cx+10,cy-1.2),sk2,-1); cv2.line(c,ey(cx-8,cy-1.),ey(cx+10,cy-1.),(104,78,60),int(1.4*s),cv2.LINE_AA)
            else: cv2.ellipse(c,ey(cx+1,cy+.2),(int(9*s),int(6.8*s)),0,188,352,(104,78,60),int(1.3*s),cv2.LINE_AA)
            d=cv2.resize(B(c,2.),(40,32),interpolation=cv2.INTER_AREA); yy,xx=np.mgrid[0:32,0:40]; k=np.clip((1-((xx-21)/12.5)**2-((yy-16)/9.5)**2)*4,0,1)[...,None]; a[y0:y0+32,x0:x0+40]=a[y0:y0+32,x0:x0+40]*(1-k)+d*k
        put(n,a,lh)
    # the ferryman's new head: another man of the same book (February)
    sc=np.asarray(Image.open('research/raw/landscapes/spinola_feb_vineyard.jpg').convert('RGB'))[4180:4520,2380:2720]; Image.fromarray(sc).save(F+'feb.png'); m=sam('febhead',[85,95,262,300],src=F+'feb.png',shape=(340,340),again=True); g=B(sc.astype(np.float32),1.); pk=ss(g[...,0]-g[...,1],22,36)*poly([(172,190),(186,205),(236,236),(249,255),(252,300),(243,322),(236,300),(226,276),(195,268),(150,270),(126,276),(150,243),(161,214)],.8,(340,340)); m=np.maximum(m,pk); show('feb_chk.png',np.concatenate([sc.astype(np.float32),over(np.full_like(sc,(255,0,255)).astype(np.float32),sc.astype(np.float32),m)],1),s=2); 
    ys,xs=np.where(m>.05); put('new_head',sc.astype(np.float32),m)
def riders():
    from bake3 import GAP,FEATH
    r1=sam('r1'); fal=sam('falcon'); fk=X(fal,np.minimum(poly([(280,322),(330,322),(330,345),(284,340)],1)+poly([(350,346),(352,336),(384,326),(386,334)],1),1)*ss(lum,84,112)); arm=np.minimum(r1,poly([(286,372),(330,376),(374,386),(381,396),(381,424),(374,436),(318,414),(286,402)],.7)); head=np.minimum(r1,poly([(376,288),(494,288),(494,346),(479,346),(475,384),(458,381),(440,389),(412,389),(402,374),(397,345),(378,342)],.7))
    h1h=np.minimum(sam('h1'),poly([(220,400),(262,400),(280,430),(290,470),(299,505),(297,545),(284,562),(300,590),(220,600)],.7))
    P1=mm('P1'); hm=X(sam('h1')*(1-h1h),sam('body1'),GAP,poly([(330,555),(415,540),(560,560),(575,655),(330,655)],1)*X(sam('h1'),sam('body1'),GAP))
    hb=lama(E,X(grow(h1h,3),grow(r1,4)*0)); hal=under(hm,h1h); put('horse1',over(E,hb,B(grow(h1h,2),1)),hal); put('horse1_head',E,h1h)
    rb=lama(E,X(grow(head,4),grow(arm,3)*poly([(250,300),(376,300),(376,460),(250,460)]))); put('rider1',over(E,rb,B(grow(X(head,arm),2),1)),under(r1*(1-head)*(1-arm),X(head,arm),12)); put('r1_head',E,head); put('r1_arm',E,arm); put('falcon',E,fk)
    P2=mm('P2'); h2h=np.minimum(sam('h2'),poly([(500,390),(545,388),(572,402),(578,440),(574,475),(562,500),(552,535),(500,535)],.7)); hb=lama(E,grow(h2h,3)); m2=P2*(1-h2h); put('rider2',over(E,hb,B(grow(h2h,2),1)),under(m2,h2h,12)); put('horse2_head',E,h2h); put('footman',E,mm('FO'))
    # an open hand at the end of a painted sleeve: the greeting arm (points right from the shoulder)
    y0,y1,x0,x1=366,442,284,386; a=E[y0:y1,x0:x1][:,::-1].copy(); m=arm[y0:y1,x0:x1][:,::-1].copy(); a=np.pad(a,((30,30),(10,50),(0,0)),mode='edge'); m=np.pad(m,((30,30),(10,50))); s=6; h,w=m.shape; hc=np.zeros((h*s,w*s,3),np.float32); hm=np.zeros((h*s,w*s),np.uint8); hc[:]=(214,176,146); wx,wy=78+4,52
    m[:, 84:]=0; P=lambda x,y:(int((wx+x)*s),int((wy+y)*s)); cv2.ellipse(hm,P(9,0),(int(10*s),int(8.6*s)),0,0,360,255,-1,cv2.LINE_AA); F_=[((15,-6),(31,-13)),((18,-2),(35,-5)),((18,2),(34,4)),((15,6),(29,12)),((5,-7),(12,-20))]
    for p,q in F_: cv2.line(hm,P(*p),P(*q),255,int(4.6*s),cv2.LINE_AA)
    cv2.line(hm,P(-6,0),P(4,0),255,int(9*s),cv2.LINE_AA)
    er=cv2.erode(hm,np.ones((2*s-3,)*2,np.uint8)); hc=np.where((er>128)[...,None],hc,np.array([108,70,52.],np.float32)); 
    for p,q in(((16,-5),(18,-4.5)),((17,0),(20,.4)),((16,4),(19,5))): cv2.line(hc,P(*p),P(*q),(150,104,80),s,cv2.LINE_AA)
    hc=hc*(1.03-.16*np.clip((np.arange(hc.shape[0])[:,None,None]/s-46)/16,0,1)); hc=cv2.resize(B(hc,s*.55),(w,h),interpolation=cv2.INTER_AREA); hm=cv2.resize(hm,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255; hf=E[345:385,403:438]-B(E[345:385,403:438],5); hf=np.tile(hf,(h//40+1,w//35+1,1))[:h,:w]; hc=np.clip(hc*.93+hf*1.2,0,255); a=a*(1-hm[...,None])+hc*hm[...,None]; m=np.maximum(m,hm); f=np.zeros((PH,PW,3),np.float32); g=np.zeros((PH,PW),np.float32); f[:h,:w]=a; g[:h,:w]=m; put('wave_arm',f,g)
def refl():
    a=np.asarray(Image.open(C+'boat.png').convert('RGBA')).astype(np.float32); j=json.load(open(C+'boat.json')); f=np.asarray(Image.open(C+'flut.png').convert('RGBA')).astype(np.float32); q=json.load(open(C+'flut.json')); ox,oy=q['x']-j['x'],q['y']-j['y']; k=f[...,3:]/255; a[oy:oy+f.shape[0],ox:ox+f.shape[1]]=a[oy:oy+f.shape[0],ox:ox+f.shape[1]]*(1-k)+np.dstack([f[...,:3],f[...,3]*0+255])*k
    y=1346-j['y']; a=a[y-200:y][::-1]; al=a[...,3]/255; al=al*np.linspace(1,0,200)[:,None]**.8; rgb=B(a[...,:3],2.2)*.62+np.array([44,44,42.]); r=np.random.RandomState(3); n=cv2.resize(r.normal(0,1,(50,60)).astype(np.float32),(a.shape[1],200),interpolation=cv2.INTER_CUBIC); al=np.clip(al*(1+.35*n),0,1); al=cv2.GaussianBlur(al.astype(np.float32),(0,0),14,sigmaY=3); Image.fromarray(np.dstack([np.clip(rgb,0,255),al*255]).astype(np.uint8)).save(C+'refl.png'); json.dump(dict(x=j['x'],y=1346,w=a.shape[1],h=200),open(C+'refl.json','w'))
if __name__=='__main__':
    boat(); riders(); refl(); mag=lambda n: (lambda a: over(np.full(a.shape[:2]+(3,),(255,0,255),np.float32),a[...,:3],a[...,3]/255))(np.asarray(Image.open(C+n+'.png').convert('RGBA')).astype(np.float32))
    show('P_boat.png',mag('boat'),s=.95); t=[mag(n) for n in('flut','blue_head','jug','sleeve','lady_head','lady_up','lady_dn','lady_hand','boatman','new_head','bottle','oar','stern','bow','horse1','horse1_head','rider1','r1_head','r1_arm','falcon','wave_arm','rider2','horse2_head','footman')]; H=330; rows=[]; cur=[]; wd=0
    for a in t:
        k=min(H/a.shape[0],3.,480/a.shape[1]); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); a=np.pad(a,((0,H-a.shape[0]),(0,8),(0,0))); 
        if wd+a.shape[1]>1950: rows.append(np.concatenate(cur,1)); cur=[]; wd=0
        cur.append(a); wd+=a.shape[1]
    rows.append(np.concatenate(cur,1)); show('P_parts.png',np.concatenate([np.pad(q,((0,8),(0,1950-q.shape[1]),(0,0))) for q in rows],0))
