"""Step 5: the layers (back, mid, dove) and the jointed figures. All pieces keep canvas coordinates: parts.json {name:[x0,y0,w,h]}"""
import cv2,numpy as np,sys,json,skia
sys.path.insert(0,'scenes/s23'); from bake1 import *
CUT='assets/cut/s23/'; PL='assets/plates/s23/'; J={}
E=cv2.imread(W+'empty4.png'); RAWC=cv2.imread(W+'canvas.png')
def full(n):
    a=cv2.imread(RAW+n+'.png',-1)[...,3].astype(np.float32)/255; ox,oy=json.load(open(RAW+n+'.json'))['origin']; m=np.zeros((H+400,Wd+400),np.float32); m[oy+200:oy+200+a.shape[0],ox+200:ox+200+a.shape[1]]=a; return m[200:200+H,200:200+Wd]
def P(p,soft=1.):
    z=np.zeros((H,Wd),np.uint8); cv2.fillPoly(z,[np.round(np.array(p,np.float32)*16).astype(np.int32)],255,lineType=cv2.LINE_AA,shift=4); z=z.astype(np.float32)/255; return cv2.GaussianBlur(z,(0,0),soft) if soft else z
def save(n,rgb,a,d=CUT,one=False):
    ys,xs=np.where(a>.01); x0,x1,y0,y1=max(0,xs.min()-3),min(Wd,xs.max()+4),max(0,ys.min()-3),min(H,ys.max()+4); m=a[y0:y1,x0:x1]; c=rgb[y0:y1,x0:x1].astype(np.float32)
    s=(m>.93).astype(np.float32); k=cv2.GaussianBlur(s,(0,0),2.2); q=cv2.GaussianBlur(c*s[...,None],(0,0),2.2)/np.maximum(k,1e-3)[...,None]; c=np.where((m[...,None]>.93)|(k[...,None]<.02),c,q)   # the colour of the rim comes from inside: no halo
    if one: b=(m>.3).astype(np.uint8); q_,l,st,_=cv2.connectedComponentsWithStats(b); m=m*cv2.GaussianBlur(cv2.dilate(np.isin(l,1+np.argsort(-st[1:,4])[:int(one)]).astype(np.uint8),np.ones((5,5),np.uint8)).astype(np.float32),(0,0),.6)
    cv2.imwrite(d+n+'.png',np.dstack([np.clip(c,0,255),np.clip(m,0,1)*255]).astype(np.uint8)); J[n]=[int(x0),int(y0),int(x1-x0),int(y1-y0)]
def fig_fill(rgb,a,hole,base,tag):
    """paint the figure shut where an arm or head lay over it"""
    bg=np.where((a>.6)[...,None],rgb,np.array(base,np.float32)).astype(np.uint8); return fill(bg,hole,2,tag).astype(np.float32)
def edge(rgb,m,col,wd=2.6,k=.8):
    """the painter's dark contour along a new edge"""
    b=(m>.5).astype(np.uint8); d=cv2.distanceTransform(b,cv2.DIST_L2,5); g=np.clip(1-(d-1.5)/wd,0,1)*(b>0)*k; r=np.random.RandomState(2); g=g*(.75+.25*cv2.resize(r.normal(0,1,(H//14,Wd//14)).astype(np.float32),(Wd,H),interpolation=cv2.INTER_CUBIC)).clip(0,1.2); g=np.clip(cv2.GaussianBlur(g.astype(np.float32),(0,0),.8),0,1)[...,None]; return rgb*(1-g)+np.array(col,np.float32)*g
def rnd_(m,r=17): e=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)); return cv2.GaussianBlur(cv2.morphologyEx((m>.5).astype(np.uint8),cv2.MORPH_OPEN,e).astype(np.float32),(0,0),1.)      # sleeves end round, not in corners
def thin(a,k=5): return cv2.GaussianBlur(cv2.erode((a>.5).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))).astype(np.float32),(0,0),1.)
def eyes(n,E_):
    """the same painted head with the lids open: they look up to the right. The only thing added to a face."""
    a=cv2.imread(CUT+n+'.png',-1); x0,y0,w,h=J[n]; S=4; b=np.zeros((h*S,w*S,4),np.uint8); su=skia.Surface(b); c=su.getCanvas(); c.scale(S,S); c.translate(-x0,-y0); C4=lambda r,g,b_,al=1.:skia.Color4f(r/255,g/255,b_/255,al)
    for (lx,ly),(rx,ry),ht,(ix,iy) in E_:
        mx,my=(lx+rx)/2,(ly+ry)/2; p=skia.Path(); p.moveTo(lx,ly); p.quadTo(mx,my-ht*1.15,rx,ry); p.quadTo(mx,my+ht*.85,lx,ly); p.close(); c.drawPath(p,skia.Paint(AntiAlias=True,Color4f=C4(204,190,170))); c.save(); c.clipPath(p,doAntiAlias=True); c.drawCircle(ix,iy,3.7,skia.Paint(AntiAlias=True,Color4f=C4(74,54,42))); c.drawCircle(ix+.3,iy-.4,1.9,skia.Paint(AntiAlias=True,Color4f=C4(24,18,16))); c.restore()
        u=skia.Path(); u.moveTo(lx-1.5,ly+.6); u.quadTo(mx,my-ht*1.25,rx+1.5,ry); c.drawPath(u,skia.Paint(AntiAlias=True,Color4f=C4(66,46,34,.95),Style=skia.Paint.kStroke_Style,StrokeWidth=2.3,StrokeCap=skia.Paint.kRound_Cap)); d=skia.Path(); d.moveTo(lx,ly); d.quadTo(mx,my+ht*.95,rx,ry); c.drawPath(d,skia.Paint(AntiAlias=True,Color4f=C4(120,86,62,.8),Style=skia.Paint.kStroke_Style,StrokeWidth=1.2))
    su.flushAndSubmit() if hasattr(su,'flushAndSubmit') else None; q=b.astype(np.float32).reshape(h,S,w,S,4).mean((1,3)); q=q if skia.kN32_ColorType==skia.kBGRA_8888_ColorType else q[...,[2,1,0,3]]; a=a.astype(np.float32); al=q[...,3:]/255; a[...,:3]=a[...,:3]*(1-al)+q[...,:3]; cv2.imwrite(CUT+n+'_look.png',np.clip(a,0,255).astype(np.uint8)); J[n+'_look']=J[n]
part=sys.argv[1:] or ['layers','red','blue','rest']
if os.path.exists(CUT+'parts.json'): J=json.load(open(CUT+'parts.json'))
if 'layers' in part:
    hs,bn,dv,rb=[full(n) for n in('L_house','L_barn','L_dove','L_rbarn')]; hs[1655:]=0
    gyE=cv2.cvtColor(E,cv2.COLOR_BGR2GRAY).astype(np.float32); blue=E[...,0].astype(np.float32)-E[...,2]
    def rim(m,r=26): nr=cv2.dilate((m>.5).astype(np.uint8),np.ones((r,r),np.uint8))>0; q=np.clip((150-gyE)/16,0,1)*np.clip((12-blue)/10,0,1)*nr; q=cv2.morphologyEx((q>.5).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); u=np.maximum((m>.5).astype(np.uint8),q); u=cv2.morphologyEx(u,cv2.MORPH_OPEN,np.ones((4,4),np.uint8)); n_,l,st,_=cv2.connectedComponentsWithStats(u); u=(l==1+int(np.argmax(st[1:,4]))); return np.maximum(m,cv2.GaussianBlur(u.astype(np.float32),(0,0),.9))
    gate=P([(1004,560),(1200,560),(1330,700),(1326,870),(1004,870)],0)
    hs=np.where((gate>.5),hs,rim(hs)); bn=np.where((gate>.5),bn,rim(bn)); dv0=rim(dv); xs_=np.arange(Wd)[None]; ys_=np.arange(H)[:,None]; dv=np.where((ys_<760)&(xs_>2380)|(ys_<600)&(xs_<2380)&(xs_>2290),dv0,dv); rb=np.where(xs_>2660,np.where(ys_<480,rim(rb),rb),0)
    dark=lambda p,t:P(p,0)*np.clip((t-cv2.cvtColor(E,cv2.COLOR_BGR2GRAY).astype(np.float32))/22,0,1)
    gx=dark([(2112,276),(2146,276),(2146,362),(2112,362)],150); fin=np.maximum(gx,np.maximum(dark([(1726,378),(1742,378),(1742,404),(1726,404)],150),dark([(1430,470),(1448,470),(1448,492),(1430,492)],150)))
    line=[(0,1240),(330,1240),(640,1200),(1000,1040),(1016,864),(1200,861),(1326,856),(1592,856),(1600,905),(3160,905),(3160,1880),(0,1880)]; gr=P(line,.8); xs=np.arange(Wd)[None]; ys=np.arange(H)[:,None]
    rb2=np.where((xs>3140),(P([(2860,40),(3160,40),(3160,1300),(2860,1300)],0)),rb); bn=np.where(cv2.morphologyEx((bn>.5).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((121,121),np.uint8))>0,np.maximum(bn,(P([(1960,700),(2230,700),(2230,1040),(1960,1040)],0))),bn)
    mid=np.maximum.reduce([hs,bn,rb2,fin,gr]); mid[:, :60]=np.maximum(mid[:, :60],(ys>680)*1.)
    und=((np.maximum(mid,dv)>.02)&(ys<905)).astype(np.float32); und[:42]=1; und[900:]=1
    b=E.copy(); hole=cv2.dilate(und,np.ones((9,9),np.uint8)); hole=np.where(ys<560,cv2.dilate(und,np.ones((21,21),np.uint8)),hole); hole[:42]=0; hole[905:]=0; bb=b[42:905]; o=np.zeros_like(E); src=b.copy(); src[905:]=src[904:905]; cv2.imwrite(W+'t.png',src[42:905]); cv2.imwrite(W+'t_m.png',(hole[42:905]*255).astype(np.uint8)); r=call('patch',dict(src=W+'t.png',mask=W+'t_m.png',out=W+'t_o.png',maxs=1600)); o=E.copy(); q=cv2.imread(W+'t_o.png'); o[42:905]=q
    sy=cv2.imread(W+'skysyn.png').astype(np.float32); kn=((hole==0)&(ys>44)&(ys<600)).astype(np.float32); kk=cv2.GaussianBlur(kn,(0,0),40); dl=cv2.GaussianBlur((E.astype(np.float32)-cv2.GaussianBlur(sy,(0,0),6))*kn[...,None],(0,0),40)/np.maximum(kk,1e-4)[...,None]*np.clip(kk*20,0,1)[...,None]; sy=np.clip(sy+dl,0,255)
    a=np.clip((620-ys)/80.,0,1)*np.clip(cv2.GaussianBlur((hole>0).astype(np.float32),(0,0),2.),0,1); a=np.where(hole>0,np.clip((620-ys)/80.,0,1),0); a=cv2.GaussianBlur(a.astype(np.float32),(0,0),2)[...,None]; o=np.clip(o*(1-a)+sy*a,0,255).astype(np.uint8); cv2.imwrite(PL+'back.png',o[:905]); print(r.get('error'))
    m2=fill(E,dv*(1.),6,'dove'); r=call('cut',dict(src=W+'canvas.png',out=RAW+'man.png',border=0,keep=2,box=[2050,758,2216,1022],add=[[[2068,802],[2110,770],[2160,756],[2176,768],[2150,772],[2112,786],[2076,812]]])); mn=full('man'); m2=fill(m2,mn*P([(2030,740),(2236,740),(2236,1026),(2030,1026)],0),5,'man'); up_=P([(2030,740),(2236,740),(2236,905),(2200,915),(2120,925),(2030,925)],.7); lo_=1-P([(2030,740),(2236,740),(2236,890),(2200,898),(2120,905),(2030,905)],.7); save('man_up',RAWC.astype(np.float32),mn*up_); save('man_low',RAWC.astype(np.float32),mn*lo_); mm=np.maximum(mid,0)
    # behind the dovecote only what belongs to the barns: the roof line runs on behind it
    beh=(dv>.02); roofb=P([(2380,418),(2440,440),(2560,470),(2700,470),(2700,1000),(2300,1000),(2300,420)],0); mm=np.where(beh&(ys<900),np.maximum(np.where(ys<480,roofb,1.),0),mm)
    mm=np.maximum(mm,P([(2672,440),(2684,392),(2712,380),(2740,420),(2740,640),(2672,640)],0)); mm=np.where((ys>880)&(ys<930)&(xs>2300)&(xs<2800),1,mm); mm=np.maximum(mm,P([(2270,580),(2385,432),(2430,442),(2430,1000),(2270,1000)],0)); m2=m2.astype(np.float32); bl=np.clip(1-np.abs(ys-1192)/3.,0,1)*(xs>2790)*.45; m2=m2*(1-bl[...,None])+np.array([62,60,70])*bl[...,None]
    cv2.imwrite(PL+'mid.png',np.dstack([m2,np.clip(mm,0,1)*255]).astype(np.uint8)); 
    e=E.astype(np.float32); g=np.clip((np.minimum(e[...,2],e[...,1]*1.06)-e[...,0]-44)/50,0,1)*np.clip((e[...,2]-118)/50,0,1); rg_=np.zeros((H,Wd),np.uint8); cv2.ellipse(rg_,(1331,1543),(585,243),0,0,360,1,-1); st=np.maximum.reduce([rg_.astype(np.float32),P([(1620,1210),(1780,1000),(2050,1130),(1890,1340),(1640,1290)],4),P([(470,1240),(740,1240),(780,1760),(420,1760)],4)]); g=cv2.GaussianBlur(g*st,(0,0),.7); cv2.imwrite(PL+'gold.png',np.dstack([np.full((H,Wd,3),(96,196,255),np.uint8),(g*255).astype(np.uint8)]).astype(np.uint8))
    # the dovecote: sty heads out
    heads=np.zeros((H,Wd),np.float32); ED=E.copy()
    for n,bx in(('hog1',[2408,1324,2512,1498]),('hog2',[2560,1326,2668,1490]),('man',[2050,758,2216,1022])):
        r=call('cut',dict(src=W+'canvas.png',out=RAW+n+'.png',border=0,keep=2,box=bx)); print(n,r.get('error',r.get('w')))
    for n in('hog1','hog2'): heads=np.maximum(heads,full(n)); save(n,RAWC.astype(np.float32),full(n)*P([(2300,1200),(2650,1200),(2668,1330),(2668,1392),(2600,1500),(2300,1520)],0))
    win=P([(2404,1318),(2516,1318),(2516,1500),(2404,1500)],0)+P([(2546,1318),(2672,1318),(2672,1500),(2546,1500)],0); hh=cv2.dilate(heads,np.ones((13,13)))*win; ED=fill(E,hh,3,'hogs')
    # keep the window dark: the painter's black, not a grey blur
    ED=np.where(hh[...,None]>.5,np.clip(ED*.55+np.array([52,48,50])*.45,0,255),ED); save('dove',ED.astype(np.float32),dv,PL)
if 'red' in part:
    c=RAWC.astype(np.float32); pouch=P([(958,1222),(945,1226),(922,1248),(910,1285),(912,1304),(926,1313),(940,1306),(952,1280),(966,1240)],1.); al=np.maximum(np.maximum(full('red'),pouch),P([(1140,1296),(1152,1298),(1200,1345),(1190,1365),(1135,1318)],1.)); gap=P([(1179,1221),(1187,1232),(1193,1262),(1195,1298),(1188,1300),(1178,1272),(1168,1248)],.8); al=al*(1-gap); al=al*(1-P([(1186,1300),(1194,1300),(1196,1336),(1190,1336)],.8)); yy=np.arange(H)[:,None]; isred=np.clip((cv2.GaussianBlur(c[...,2]-c[...,1],(0,0),1.5)-62)/16,0,1)
    head=P([(1052,1002),(1080,975),(1086,925),(1120,900),(1185,896),(1235,912),(1260,955),(1252,1008),(1238,1036),(1228,1052),(1205,1062),(1182,1077),(1142,1077),(1114,1056),(1098,1022),(1078,1010)])
    hL=P([(1086,1292),(1098,1268),(1130,1260),(1150,1280),(1154,1302),(1146,1318),(1150,1345),(1126,1346),(1100,1326)]); hR=P([(1176,1356),(1194,1340),(1226,1346),(1236,1374),(1224,1404),(1195,1402),(1176,1388)])
    uL=P([(1000,1078),(1030,1052),(1060,1062),(1078,1100),(1080,1180),(1092,1236),(1060,1266),(985,1266),(958,1215),(958,1130),(975,1098)]); fL=P([(966,1205),(1000,1196),(1070,1200),(1112,1240),(1126,1258),(1098,1270),(1086,1300),(1078,1306),(1030,1292),(985,1266)])
    uR=P([(1198,1058),(1226,1056),(1252,1112),(1268,1180),(1276,1240),(1250,1264),(1200,1262),(1186,1216),(1198,1150),(1196,1100)]); fR=P([(1186,1214),(1278,1210),(1276,1255),(1254,1320),(1238,1374),(1226,1346),(1196,1342),(1192,1300),(1188,1260)])
    legs=P([(900,1400),(1240,1385),(1290,1700),(900,1700)],.8); leg0=P([(930,1330),(1236,1330),(1290,1700),(900,1700)],.8)
    tor=P([(1040,1040),(1090,1010),(1150,1030),(1205,1040),(1232,1062),(1240,1100),(1232,1150),(1207,1195),(1182,1222),(1167,1248),(1177,1275),(1190,1312),(1196,1380),(1192,1396),(1120,1424),(1060,1436),(990,1428),(924,1412),(936,1330),(956,1262),(972,1240),(984,1200),(988,1130),(1000,1080)],1.)
    lm=al*legs; arms=np.maximum.reduce([hL,hR,uL,fL,uR,fR]); stick=P([(1140,1296),(1152,1298),(1204,1350),(1196,1368),(1130,1316)],1.)
    fg=fig_fill(c,al*(cv2.dilate(np.clip(arms+stick+P([(1070,1290),(1100,1345),(1150,1366),(1172,1352),(1176,1392),(1250,1420),(1250,1285)]),0,1),np.ones((9,9)))<.05),cv2.dilate(((arms+stick+head+P([(1070,1290),(1100,1345),(1150,1366),(1172,1352),(1176,1392),(1212,1410),(1212,1285)]))>.05).astype(np.float32),np.ones((9,9)))*tor,(64,62,176),'red torso'); 
    # LaMa keeps the coat smooth; lay the coat's own hairs and gold over it
    src=c-cv2.GaussianBlur(c,(0,0),10); rr=np.random.RandomState(4); ac=np.zeros_like(c); aw=np.zeros((H,Wd),np.float32); ps=[src[1270:1390,950:1040],src[1075:1165,1085:1150],src[1290:1400,1010:1085]]
    for y in range(1020,1430,30):
        for x in range(930,1250,26): p=ps[rr.randint(3)]; h_,w_=p.shape[:2]; a=np.outer(np.sin(np.pi*(np.arange(h_)+.5)/h_),np.sin(np.pi*(np.arange(w_)+.5)/w_)); ac[y:y+h_,x:x+w_]+=p*a[...,None]; aw[y:y+h_,x:x+w_]+=a**2
    lo=cv2.GaussianBlur(fg,(0,0),16); md=np.median(c[1080:1230,1085:1150].reshape(-1,3),0); fg=fg-lo+lo*.5+(md*np.array([.98,.95,.93]))*.5; fg=fg+ac/np.sqrt(np.maximum(aw,1e-3))[...,None]*.62; hole=cv2.GaussianBlur(((cv2.dilate((arms+stick+head+P([(1070,1290),(1100,1345),(1150,1366),(1172,1352),(1176,1392),(1212,1410),(1212,1285)])).astype(np.float32),np.ones((9,9)))>.05)*1.).astype(np.float32),(0,0),1.5)[...,None]; t=c*(1-hole)+fg*hole; t=edge(t,tor*np.maximum(al,1),(38,32,92),3,.75*1); t=np.where(hole>.5,t,c*(1-hole)+t*hole)
    yy=np.arange(H)[:,None]; xx=np.arange(Wd)[None]; red_ok=np.where((yy>1384)|(yy>1200)&(xx>1140),tor,1.); keep=np.maximum(tor*(1-legs*(al>0)*(yy>1436)),al*(1-np.minimum(1,arms))*(yy>1200)*(yy<1436)*(1-head)*(1-legs*(np.abs(c-np.array([60,60,190])).sum(-1)>190)))
    sk=P([(1104,1010),(1206,1010),(1206,1050),(1192,1068),(1165,1084),(1130,1072),(1108,1050)],1.5)[...,None]; t=t*(1-sk)+(np.array([74,94,126],np.float32))*sk      # the neck under the chin
    save('red_torso',t,np.clip(keep*red_ok*np.maximum(al,P([(1100,1000),(1210,1000),(1210,1090),(1100,1090)],0)),0,1),one=True); th=np.maximum(P([(960,1330),(1044,1330),(1050,1450),(958,1450)],1.),P([(1120,1340),(1182,1340),(1192,1384),(1206,1390),(1216,1404),(1220,1450),(1118,1450)],1.)); lk=np.where(yy<1440,th*np.where(yy>1424,np.maximum(al,.0),1),al); hem=(isred>.5)&(yy<1445)|(yy<1432)|(hR>.02)|(yy<1446)&(np.arange(Wd)[None]>1176)&(np.abs(c-np.array([60,70,110])).sum(-1)>120); lg=fig_fill(c,np.maximum(al,th),hem*np.maximum(th,al)*1.,(38,50,92),'red legs')
    save('red_legs',np.where((yy<1446)[...,None],lg,c),np.clip(lk,0,1)); save('red_head',c,al*head); eyes('red_head',[((1151,1000),(1171,998),6.,(1165,996.5)),((1197,1007),(1213,1011),5.2,(1208.5,1006.5))]); al=np.minimum(al,thin(al)*1.); uL,fL,uR,fR=[rnd_(q) for q in(uL,fL,uR,fR)]; save('red_uL',edge(c,uL,(40,34,96),2.2,.45),uL*al); save('red_fL',c,al*np.maximum(fL,hL)); save('red_uR',c,al*uR); save('red_fR',c,al*np.maximum(fR,hR))
    save('red_beater',c,full('rflail')*P([(1235,1600),(1298,1600),(1345,1598),(1405,1690),(1395,1740),(1310,1730),(1240,1665)],.8))
if 'blue' in part:
    c=RAWC.astype(np.float32); al=full('blue'); fl=full('bflail')
    head=P([(1430,1022),(1440,985),(1478,958),(1540,938),(1612,942),(1672,990),(1670,1022),(1648,1026),(1640,1048),(1618,1062),(1592,1074),(1564,1081),(1540,1072),(1520,1052),(1490,1042),(1455,1041)])
    hF=P([(1672,1012),(1700,1006),(1722,1020),(1726,1050),(1712,1062),(1700,1066),(1682,1046)]); hN=P([(1694,1072),(1712,1062),(1738,1078),(1740,1104),(1724,1124),(1706,1122),(1694,1100)])
    aF=P([(1558,1092),(1604,1074),(1640,1056),(1668,1034),(1702,1072),(1640,1100),(1575,1108)]); aN=P([(1436,1080),(1472,1050),(1520,1078),(1570,1096),(1640,1090),(1698,1068),(1724,1130),(1704,1154),(1640,1176),(1570,1184),(1500,1176),(1448,1156)])
    upl=[(1300,1180),(1362,1236),(1400,1243),(1450,1248),(1500,1272),(1546,1276),(1640,1240),(1760,1100),(1700,900),(1380,900)]; up=P(upl,.8); low=1-P([(1300,1180),(1362,1215),(1400,1222),(1450,1228),(1500,1250),(1560,1254),(1640,1240),(1760,1100),(1700,900),(1380,900)],.8)
    hands=np.maximum(hF,hN); body=al*(1-hands); tor=P([(1452,1050),(1500,1040),(1560,1060),(1596,1066),(1606,1110),(1600,1160),(1590,1190),(1566,1240),(1546,1280),(1500,1276),(1450,1252),(1400,1248),(1362,1240),(1372,1200),(1402,1150),(1420,1095)],1.); arms=np.maximum(aF,aN)
    fg=fig_fill(c,body,((np.maximum(arms,head))>.05)*tor,(168,84,24),'blue torso'); src=c-cv2.GaussianBlur(c,(0,0),10); rr=np.random.RandomState(4); ac=np.zeros_like(c); aw=np.zeros((H,Wd),np.float32); ps=[src[1180:1245,1440:1520],src[1290:1350,1430:1530],src[1090:1150,1470:1560]]
    for y in range(1030,1240,24):
        for x in range(1390,1580,26): p=ps[rr.randint(3)]; h_,w_=p.shape[:2]; a=np.outer(np.sin(np.pi*(np.arange(h_)+.5)/h_),np.sin(np.pi*(np.arange(w_)+.5)/w_)); ac[y:y+h_,x:x+w_]+=p*a[...,None]; aw[y:y+h_,x:x+w_]+=a**2
    fg=fg+ac/np.sqrt(np.maximum(aw,1e-3))[...,None]*.8; hole=cv2.GaussianBlur((np.maximum(arms,head)>.05).astype(np.float32),(0,0),1.5)[...,None]; t=c*(1-hole)+fg*hole; t2=edge(t,tor,(74,30,10),3,.8); t=np.where(hole>.3,t2,t)
    sk=P([(1500,1010),(1625,1010),(1612,1050),(1592,1070),(1560,1078),(1530,1062)],1.5)[...,None]; t=t*(1-sk)+np.array([52,60,82],np.float32)*sk
    save('blue_torso',t,np.clip(np.maximum(tor*np.maximum(al,P([(1500,1000),(1600,1000),(1600,1085),(1500,1085)],0)),body*up*(1-np.minimum(1,arms+head))*(cv2.dilate(tor,np.ones((9,9)))>.3)),0,1),one=True); save('blue_low',c,body*low,one=True); save('blue_head',c,body*head); eyes('blue_head',[((1571,1016),(1591,1014),6.,(1585,1012.5))]); al=thin(al); aN=rnd_(aN,14); aF=np.minimum(aF,1)
    save('blue_aF',c,np.maximum(al*aF,np.maximum(al,fl)*hF)); save('blue_aN',edge(c,aN,(74,30,10),2.2,.4),np.maximum(al*aN,np.maximum(al,fl)*hN)); save('blue_hN',c,np.maximum(al,fl)*hN); save('blue_beater',c,fl*P([(1606,798),(1718,796),(1770,910),(1696,944),(1676,922),(1650,888)],.8))
if 'rest' in part:
    c=RAWC.astype(np.float32)
    # the flax woman: near forearm and beater come off
    al=np.maximum(full('womL'),0); pad=full('paddle'); fore=P([(338,1240),(372,1216),(396,1186),(412,1180),(446,1194),(440,1222),(420,1252),(394,1282),(366,1288),(342,1278)]); hand=P([(398,1180),(404,1150),(420,1130),(444,1126),(452,1140),(450,1166),(436,1190),(418,1192)]); base=al*(1-np.minimum(1,np.maximum(fore,hand)*(1-P([(360,1262),(400,1236),(450,1262),(478,1310),(440,1345),(400,1310)],0)*0)))
    hol=np.maximum(fore,0)*P([(330,1200),(405,1200),(480,1290),(440,1350),(330,1300)],1.); f=fig_fill(c,al,(hol>.05)*1.,(38,120,214),'womL'); b2=np.maximum(base,hol*P([(394,1238),(440,1240),(446,1296),(408,1300),(392,1268)],1.))
    stk=P([(437,1140),(474,1140),(474,1232),(437,1232)],0); nk=P([(422,1092),(434,1090),(442,1134),(430,1138)],.8); b2=b2*(1-stk*(np.arange(H)[:,None]<1232)); b2=b2*(1-P([(390,1110),(474,1110),(474,1236),(414,1236),(392,1200)],0)); b2=b2*(1-cv2.dilate(np.maximum(pad,stk*(1-0*al)),np.ones((5,5)))*(1-P([(300,1205),(436,1205),(436,1300),(300,1300)],0))); save('wL_body',np.where((hol>.05)[...,None],f,c),b2,one=2); save('wL_fore',c,al*fore); save('wL_hand',c,np.maximum(np.maximum(np.maximum(al,pad)*hand,pad),nk))
    wr=full('womR'); save('wR',c,wr,one=True); save('wR_h1',c,wr*P([(2660,1406),(2678,1368),(2704,1350),(2728,1360),(2726,1394),(2712,1414),(2690,1402)])); save('wR_h2',c,wr*P([(2726,1455),(2770,1450),(2774,1472),(2764,1507),(2738,1500),(2726,1478)]))
    save('basket',c,full('basket'))
    for n in('pigA','pigB'): save(n,c,full(n))
    for n,q in(('pigC',[(1886,1340),(1913,1340),(1921,1370),(1912,1386),(1886,1388)]),('pigD',[(2058,1612),(2084,1612),(2089,1650),(2082,1662),(2058,1664)])): m=full(n); k=P(q,.8); save(n,c,m*(1-k)); save(n+'_t',c,m*k)
json.dump(J,open(CUT+'parts.json','w'))
