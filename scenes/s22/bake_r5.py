"""s22, second repair of version 3: red's sleeve as one garment (no pale slit, no contour across the shoulder, the puffed upper sleeve ends over the forearm as the painter has it), his front leg as a layer of
its own (the hare runs between his legs), a pale stoneware jug instead of the brown leather bag, the hare with its own fine fur again. After bake_v3, bake_hare, bake_r4; processor only, about 10 s.
-> assets/cut/s22/{red/torso5, red/armR5, red/foreR5, red/legF, woman/jug5, hay/n5_0..3, hare5/*}, corners in parts5.json"""
import cv2,numpy as np,json,os,sys,skia,math
sys.path.insert(0,'scenes/s22'); import bake_hare as B
cv2.setNumThreads(4); f32=np.float32; D='assets/cut/s22/'; O={}; os.makedirs(D+'hare5',exist_ok=True)
G=lambda a,s: cv2.GaussianBlur(np.asarray(a,f32),(0,0),s)
o={k:v for f in('parts','parts3v','parts4') for k,v in json.load(open(D+f+'.json')).items()}
rd=lambda n: cv2.imread(D+n+'.png',-1).astype(f32)
def save(n,a,c): cv2.imwrite(D+n+'.png',np.clip(a,0,255).astype(np.uint8)); O[n]=[int(c[0]),int(c[1])]
def poly(p,sh,c,s=0): m=np.zeros(sh,np.uint8); cv2.fillPoly(m,[(np.array(p)-c).round().astype(np.int32)],255,cv2.LINE_AA); m=m/255.; return G(m,s) if s else m.astype(f32)
def strokes(sh,c,L,seed=1):
    """touches of a small brush: (points, colour BGR, width, opacity), over a transparent picture; returns premultiplied colour and alpha"""
    k=3; a=np.zeros((sh[0]*k,sh[1]*k,4),np.uint8); s=skia.Surface(a); cv=s.getCanvas(); cv.scale(k,k); cv.translate(-c[0],-c[1]); pt=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap)
    for p,col,w,al in L: q=skia.Path(); q.moveTo(*p[0]); (q.quadTo(*p[1],*p[2]) if len(p)==3 else q.lineTo(*p[1])); pt.setColor(skia.Color(int(col[2]),int(col[1]),int(col[0]),int(al*255))); pt.setStrokeWidth(w); cv.drawPath(q,pt)
    s.flushAndSubmit(); u=a.astype(f32); u[...,:3]*=(u[...,3:]/255 if UNPRE else 1); r=cv2.resize(u,(sh[1],sh[0]),interpolation=cv2.INTER_AREA); r=r[...,[2,1,0,3]] if skia.kN32_ColorType!=skia.kBGRA_8888_ColorType else r; n=1+.10*np.random.RandomState(seed).normal(0,1,sh)[...,None]; return r[...,:3]*n,r[...,3:]/255
def lay(rgb,L,c,seed=1): q,a=strokes(rgb.shape[:2],c,L,seed); return rgb*(1-a)+q
def _t(): a=np.zeros((4,4,4),np.uint8); f=skia.Surface(a); f.getCanvas().drawColor(skia.Color(200,200,200,100)); f.flushAndSubmit(); return a[1,1,0]>150
UNPRE=_t()      # this canvas does not multiply its colours by the opacity
R=np.random.RandomState(22); GOLD=(120,176,214); DK=(34,24,122); MD=(58,56,176); LT=(92,96,208)
# ------------------------------------------------------------------ the body: red cloth where the white slit was, folds that run from the breast to the shoulder
t=rd('red/torso2'); c=o['red/torso2']; sh=t.shape[:2]; Y,X=np.mgrid[0:sh[0],0:sh[1]].astype(f32); X+=c[0]; Y+=c[1]
m=poly([(1376,748),(1398,738),(1416,752),(1426,790),(1424,826),(1408,850),(1392,846),(1376,800)],sh,c,3.5)[...,None]; src=cv2.remap(t,X-c[0]+62,Y-c[1]+38,1); t[...,:3]=t[...,:3]*(1-m)+src[...,:3]*m
L=[]
for i in range(9): y=770+i*15+R.uniform(-3,3); x=1352+R.uniform(-4,8); l=R.uniform(48,92); L.append((((x,y),(x+l*.5,y+7-i*1.6),(x+l,y+16-i*4)),DK,R.uniform(1.8,3),.42)); L.append((((x+6,y+5),(x+l*.5,y+11-i*1.6),(x+l*.8,y+17-i*4)),LT,R.uniform(1.5,2.4),.30))
for i in range(60): x=R.uniform(1366,1440); y=R.uniform(752,860); L.append((((x,y),(x+3,y-7)),GOLD,1.6,.55*R.rand()))
inside=np.clip(t[...,3:]/255,0,1); t[...,:3]=lay(t[...,:3],L,c)*1.; save('red/torso5',t,c)
# ------------------------------------------------------------------ the upper sleeve: no contour at the shoulder, it melts into the body there
a=rd('red/armR'); c=o['red/armR']; sh=a.shape[:2]; Y,X=np.mgrid[0:sh[0],0:sh[1]].astype(f32); X+=c[0]; Y+=c[1]
line=poly([(1366,756),(1392,752),(1396,800),(1412,870),(1384,884),(1390,850),(1376,800)],sh,c,2.); s2=cv2.remap(a,X-c[0]-34,Y-c[1]+16,1); q=line[...,None]*(s2[...,3:]>200); a[...,:3]=a[...,:3]*(1-q)+s2[...,:3]*q
d=((X-1378)*(1318-1378)+(Y-800)*(900-800))/math.hypot(60,100); n=G(np.random.RandomState(3).normal(0,1,sh),2.); n/=n.std(); a[...,3]*=np.clip((d+20+n*5)/26,0,1); save('red/armR5',a,c)
a=rd('red/armRw'); c=o['red/armRw']; sh=a.shape[:2]; Y,X=np.mgrid[0:sh[0],0:sh[1]].astype(f32); X+=c[0]; Y+=c[1]; line=poly([(1372,750),(1420,744),(1424,890),(1384,890),(1388,850),(1376,800)],sh,c,2.); s2=cv2.remap(a,X-c[0]-34,Y-c[1]+16,1); q=line[...,None]*(s2[...,3:]>200); a[...,:3]=a[...,:3]*(1-q)+s2[...,:3]*q
n=G(np.random.RandomState(5).normal(0,1,sh),2.); n/=n.std(); a[...,3]*=np.clip((1402-X+n*5)/20,0,1)*np.where(Y<846,1,1); save('red/armRw5',a,c)      # the whole arm for the work at the scythe: its seam melts into the body
# ------------------------------------------------------------------ the forearm: its upper end is dark, it comes out of the puffed sleeve
a=rd('red/foreR'); c=o['red/foreR']; sh=a.shape[:2]; Y,X=np.mgrid[0:sh[0],0:sh[1]].astype(f32); X+=c[0]; Y+=c[1]
d=((X-1318)*(1262-1318)+(Y-900)*(1052-900))/math.hypot(56,152); k=np.exp(-((d-16)/16)**2)[...,None]*.45; a[...,:3]=a[...,:3]*(1-k)+np.array(DK,f32)*k; e=((X-1318)*(1052-900)-(Y-900)*(1262-1318))/162      # the bare cap becomes an elbow: rounder, smaller, with his folds and touches of gold
L=[]
for i in range(16): u=R.uniform(-30,30); v=R.uniform(-26,10); f=lambda u,v:(1318-.346*v+.938*u,900+.938*v+.346*u); L.append(((f(u,v-9),f(u*.8,v),f(u*.9,v+9)),R.choice(2) and DK or LT,R.uniform(1.6,2.8),.45))
for i in range(26): u=R.uniform(-34,30); v=R.uniform(-28,14); L.append(((f(u,v),f(u+2,v+6)),GOLD,1.7,R.uniform(.3,.8)))
a[...,:3]=lay(a[...,:3],L,c,4); r=np.hypot(d*1.25,e); a[...,3]*=np.where(d<0,np.clip((37-r)/2.5,0,1),1); ed=np.where(d<0,np.clip((r-31)/5,0,1),0)[...,None]*.55; a[...,:3]=a[...,:3]*(1-ed)+np.array(DK,f32)*.7*ed; save('red/foreR5',a,c)
# ------------------------------------------------------------------ the woman comes nearer now: his own smudges of a face, set a little firmer (eyes, nose, a friendly mouth), and no pale rim round her
SK=(132,168,206); BR=(44,62,92)
def rim(a,w=2.6,k=.42): d=cv2.distanceTransform((a[...,3]>120).astype(np.uint8),2,5); e=np.clip(1-(d-1)/w,0,1)[...,None]*k; a[...,:3]=a[...,:3]*(1-e)+a[...,:3]*np.array([.42,.42,.46],f32)*e; a[...,3]*=np.clip((G(a[...,3],.8)-96)/110,0,1); return a
a=rd('woman/body'); c=o['woman/body']; L=[(((1153,374),(1160,384),(1168,380)),SK,7,.8),(((1146,366),(1147,370),(1149,374)),(118,136,206),7,.30),(((1169,366),(1168,370),(1166,374)),(118,136,206),7,.34),(((1146,347),(1158,343),(1172,347)),(156,190,220),5,.45),
 (((1143,350.5),(1148,348.6),(1153,351)),BR,1.7,.7),(((1163,350.8),(1168,348.6),(1173,350.6)),BR,1.7,.7),(((1144,355),(1148.4,352.6),(1153,355.6)),(28,40,58),2.3,.9),(((1163.4,355.6),(1168,352.6),(1172.4,355)),(28,40,58),2.3,.9),(((1148.6,356),(1148.8,357)),(24,34,48),3.3,.9),(((1167.8,356),(1168,357)),(24,34,48),3.3,.9),
 (((1160.5,356),(1163,362),(1163.6,367)),(84,116,156),1.6,.6),(((1155,369),(1159,371.4),(1163.4,369)),(60,84,124),2.,.75),(((1150.6,376.6),(1159,383),(1168,375.8)),(48,52,130),2.2,.85),(((1154,381.6),(1159,384.4),(1164,381.4)),(96,104,190),2.2,.6),(((1153,390),(1160,393),(1168,389)),(84,112,150),2,.5),
 (((1141,345),(1138,362),(1144,384)),(38,58,88),2.6,.6),(((1177,346),(1180,364),(1174,384)),(38,58,88),2.6,.5)]; a[...,:3]=lay(a[...,:3],[(p,q,w*.95,al*.84) for p,q,w,al in L],c,6); save('woman/body5',rim(a),c)
c=(1130,340); L=[(((1151,378),(1160,382),(1168,378)),SK,8,1),(((1158.6,379),(1159.4,383)),(40,44,96),6.5,.95),(((1143,350.5),(1148,348.6),(1153,351)),SK,3.4,.9),(((1163,350.8),(1168,348.6),(1173,350.6)),SK,3.4,.9),(((1143,348.6),(1148,345.4),(1153,348.4)),BR,1.7,.7),(((1163,348.4),(1168,345.4),(1173,348.6)),BR,1.7,.7)]; q,al=strokes((56,60),c,L,3); save('woman/oh5',np.dstack([q/np.maximum(al,.02),al*255]),c)      # her face when the hare jumps
save('woman/armup5',rim(rd('woman/armup')),o['woman/armup'])
# ------------------------------------------------------------------ the second man's far fist closes round the handle: its end comes out below, his thumb lies over it
c=(2570,880); sh=(120,100); L=[(((2627,948),(2637,966),(2645,982)),(26,36,48),9.5,1),(((2627,948),(2637,966),(2645,982)),(62,84,104),6.,1),(((2626,950),(2635,966),(2643,981)),(110,150,176),1.4,.7)]; q,al=strokes(sh,c,L,1); b=np.dstack([q/np.maximum(al,.02),al*255]); save('right/stub5',b,c)
L=[(((2594,922),(2607,904),(2627,916)),(46,64,92),9.4,.9),(((2595,922),(2607,905),(2626,916)),(104,136,168),7.4,1),(((2598,916),(2608,905),(2622,912)),(146,178,200),2.2,.6)]+[(((2616+i*8,925+i*2),(2623+i*8,934+i*3),(2621+i*7,950-i*2)),(40,56,82),2.2,.8) for i in range(3)]; q,al=strokes(sh,c,L,2); save('right/thumb5',np.dstack([q/np.maximum(al,.02),al*255]),c)
# ------------------------------------------------------------------ the front leg alone
a=rd('red/legs4'); c=o['red/legs4']; X=np.arange(a.shape[1])+c[0]; a[...,3]*=(X<1440)[None]; save('red/legF',a[:,:max(8,1440-c[0])],c)
# ------------------------------------------------------------------ the jug: pale stoneware with a blue band. 3 px of the drawing = 1 P; the grip of the handle is at (0,0)
def jug():
    k=6; w,h=150,150; a=np.zeros((h*k,w*k,4),np.uint8); s=skia.Surface(a); cv=s.getCanvas(); cv.scale(k,k); cv.translate(30,30); RR=np.random.RandomState(8)
    def P(p,cl=True):
        n=len(p); g=lambda i: p[i%n] if cl else p[max(0,min(n-1,i))]; q=skia.Path(); q.moveTo(*p[0])
        for i in range(n if cl else n-1): A,B_,C,E=g(i-1),g(i),g(i+1),g(i+2); q.cubicTo(B_[0]+(C[0]-A[0])/6,B_[1]+(C[1]-A[1])/6,C[0]-(E[0]-B_[0])/6,C[1]-(E[1]-B_[1])/6,*C)
        return q
    F=lambda p,col,al=1.: cv.drawPath(p,skia.Paint(AntiAlias=True,Color=skia.Color(*col,int(al*255))))
    I=lambda p,col,wd,al=1.: cv.drawPath(p,skia.Paint(AntiAlias=True,Color=skia.Color(*col,int(al*255)),Style=skia.Paint.kStroke_Style,StrokeWidth=wd,StrokeCap=skia.Paint.kRound_Cap))
    hd=P([(32,0),(12,-8),(-1,0),(-2,20),(10,40),(27,48)],False); I(hd,(92,76,60),10); I(hd,(176,164,138),7); I(P([(28,-3),(12,-9),(0,0),(-1,16)],False),(232,222,196),2.,.8)
    b=P([(30,-14),(62,-15),(64,-4),(61,8),(66,18),(80,32),(87,52),(83,74),(70,90),(58,94),(34,94),(22,90),(9,74),(5,52),(12,32),(26,18),(31,8),(28,-4)]); F(b,(202,190,160)); cv.save(); cv.clipPath(b,True)
    F(P([(60,-20),(100,-20),(100,110),(50,110),(70,88),(76,56),(64,24),(56,4)]),(138,122,98),.75); F(P([(74,20),(100,30),(100,110),(66,104),(80,80),(84,52)]),(98,84,70),.6); F(P([(14,34),(28,24),(34,40),(26,66),(14,66)]),(232,224,200),.6)
    for y,wd in((30,3.4),(37,1.6),(74,2.6)): I(P([(0,y-3),(24,y+5),(46,y+8),(68,y+5),(96,y-4)],False),(66,88,134),wd,.7)
    for i in range(26): x=RR.uniform(14,40); y=RR.uniform(24,84); I(P([(x+2,y-4),(x,y),(x+1,y+4)],False),(238,206,140),1.4,.7)
    for i in range(260):
        u=RR.uniform(-.95,.95); y=RR.uniform(-10,92); r=40*math.sqrt(max(0,1-((y-54)/44)**2)) if y>18 else 15; x=46+u*r; l=RR.uniform(5,11); q=u*4; I(P([(x-q*.3,y-l/2),(x+q*.6,y),(x-q*.2,y+l/2)],False),(110,96,78) if u>.2 else (236,228,206),RR.uniform(1.,2.),.6)
    cv.restore(); F(P([(29,-14),(46,-19),(63,-15),(62,-9),(46,-6),(30,-9)]),(64,52,42)); I(P([(29,-14),(46,-19),(63,-15)],False),(236,228,206),2.); I(b,(86,70,56),1.7,.7)
    s.flushAndSubmit(); a=a.astype(f32); al=a[...,3:].copy(); a[...,:3]*=(al/255 if UNPRE else 1); u=G(a[...,:3],k*.30); r=cv2.resize(np.dstack([u,G(al[...,0],k*.30)]),(w*2,h*2),interpolation=cv2.INTER_AREA); r[...,:3]=r[...,:3]/np.maximum(r[...,3:],1)*255
    if skia.kN32_ColorType!=skia.kBGRA_8888_ColorType: r[...,:3]=r[...,2::-1]
    n=RR.normal(0,1,r.shape[:2]).astype(f32); n=G(n,.8); n/=n.std(); r[...,:3]*=(1+.075*n)[...,None]; r[...,:3]*=np.array([.80,.90,.95],f32); return r
cv2.imwrite(D+'woman/jug5.png',np.clip(jug(),0,255).astype(np.uint8))      # 2 px = 1 P, grip at (60,60), mouth at (152,36)
# ------------------------------------------------------------------ the hare: the painter's fur, new drawings of the run; soft dark eye. Drawn as before (bake_hare.tidy), a little clearer and warmer
POSES=dict(
 look =(-6,  30, 10,  50, 10,  30, 20,  20, 20,   0,  0,-24,True),
 leap =(-10, 34, 10,  52, 10,  34, 60,  14, 62,   2,-44,-18),
 reach=(4,   38, 12,  62, 10,  -8,  0, -14, -4,   4,-50, -4),
 land =(-2,  48, 20,  70, 25,  52,-14,  30,-10,   0,-42, 11),
 gath =(-40,-48,-14, -36,-20,  96, 24,  74, 26,  -4,-54,  5),
 push =(-12, 20,  2,  30,  0,  52, 56,  30, 66,   4,-56,-10))
T=[]
for n,p in POSES.items():
    im=B.tidy(B.pose(*p)).astype(f32); al=im[...,3]; e=cv2.getStructuringElement(2,(9,9)); m=cv2.morphologyEx((al>90).astype(np.uint8),cv2.MORPH_CLOSE,e); q,lb,st,_=cv2.connectedComponentsWithStats(m); m=(lb==1+np.argmax(st[1:,4])).astype(f32); g=np.clip((G(m,1.3)-.36)/.3,0,1)
    w=(al>150).astype(f32); near=np.stack([G(im[...,i]*w,3)/np.maximum(G(w,3),1e-3) for i in range(3)],-1); k=np.clip(al/200,0,1)[...,None]; rgb=im[...,:3]*k+near*(1-k); rgb=rgb*np.array([.86,.98,1.10],f32)+np.array([2,6,10],f32)
    dt=cv2.distanceTransform((g>.5).astype(np.uint8),2,5); ln=np.clip(1-dt/2.4,0,1)[...,None]*.45; rgb=rgb*(1-ln)+np.array([26,36,52],f32)*ln
    ys,xs=np.where(g>.5); im=np.dstack([rgb,g*255])
    if n=='look': im[...,3]*=np.clip((415-np.arange(im.shape[0]))/30.,0,1)[:,None]
    im=np.clip(im,0,255).astype(np.uint8); cv2.imwrite(D+f'hare5/{n}.png',im); print(n,xs.min(),xs.max(),ys.min(),ys.max()); q=im.astype(f32); q=(q[...,:3]*q[...,3:]/255+np.array([84,140,62])*(1-q[...,3:]/255)).astype(np.uint8)[90:590,60:720].copy(); cv2.putText(q,n,(8,30),0,1,(255,255,255),2); T.append(q)
json.dump(O,open(D+'parts5.json','w'))
SC=os.environ.get('SC')
if SC:
    cv2.imwrite(SC+'/s22r2_hare.jpg',np.vstack([np.hstack(T[:3]),np.hstack(T[3:])])); f=lambda n,s: (lambda a:cv2.resize((a[...,:3]*a[...,3:]/255+np.array([84,140,62])*(1-a[...,3:]/255)).astype(np.uint8),None,fx=s,fy=s))(rd(n)); I=[f('red/torso5',2),f('red/armR5',3),f('red/foreR5',3),f('woman/jug5',2),f('red/legF',1.5)]; h=max(i.shape[0] for i in I); cv2.imwrite(SC+'/s22r2_new.jpg',np.hstack([np.pad(i,((0,h-i.shape[0]),(0,6),(0,0))) for i in I]))
# ------------------------------------------------------------------ the second mower stands 100 px nearer to the middle (SX in scene.py): the uncut grass between the men ends earlier -> grass/q0..3
for i in range(4):
    a=rd(f'grass/n{i}'); c=o[f'grass/n{i}']; hh,w=a.shape[:2]; xx=np.arange(w,dtype=f32)[None]+c[0]; n=G(np.random.RandomState(90+i).normal(0,1,(hh,w)),2.4); n/=n.std(); yy=np.arange(hh,dtype=f32)[:,None]; a[...,3]*=np.clip((2600-i*10-xx+n*12+24*np.sin(yy/21+i)-(1-yy/hh)*60)/16,0,1); save(f'grass/q{i}',a,c)
json.dump(O,open(D+'parts5.json','w'))
