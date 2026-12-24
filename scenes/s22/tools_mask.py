"""s22: the thin things (two scythes, fork, rake) as strokes and polygons in P pixels; makes masks, cuts and the picture without them."""
import cv2,numpy as np,os,sys,json
from PIL import Image
sys.path.insert(0,'tools'); from cut import call
D='assets/cut/s22/'; PL='assets/plates/s22/'
P=cv2.imread(PL+'P.png'); H,W=P.shape[:2]
def curve(pts,n=12):
    from scipy.interpolate import splprep,splev
    q=np.array(pts,float); k=min(3,len(q)-1); t,_=splprep(q.T,s=len(q)*.6,k=k); return np.array(splev(np.linspace(0,1,n*len(q)),t)).T
def curve(pts,n=12):
    from scipy.interpolate import splprep,splev
    q=np.array(pts,float); k=min(3,len(q)-1); t,_=splprep(q.T,s=len(q)*.6,k=k); return np.array(splev(np.linspace(0,1,n*len(q)),t)).T
def curve(pts,n=12):
    from scipy.interpolate import splprep,splev
    q=np.array(pts,float); k=min(3,len(q)-1); t,_=splprep(q.T,s=len(q)*.6,k=k); return np.array(splev(np.linspace(0,1,n*len(q)),t)).T
def line(pts,w,z=None,k=8):
    if len(pts)>5: pts=curve(pts)
    if len(pts)>5: pts=curve(pts)
    if len(pts)>5: pts=curve(pts)
    z=np.zeros((H,W),np.uint8) if z is None else z
    cv2.polylines(z,[(np.array(pts,float)*k).astype(np.int32)],False,255,int(round(w)),cv2.LINE_AA,3); return z
def poly(pts,z=None):
    z=np.zeros((H,W),np.uint8) if z is None else z; cv2.fillPoly(z,[(np.array(pts,float)*8).astype(np.int32)],255,cv2.LINE_AA,3); return z
R_main=[(1092,1380),(1150,1307),(1200,1250),(1250,1190),(1310,1128),(1350,1083),(1400,1024),(1450,966),(1500,915),(1550,860),(1600,805),(1650,745),(1700,686),(1750,625),(1800,562),(1860,492)]
R_rod=[(1812,530),(1752,585),(1700,640),(1650,685),(1636,700)]; R_v=[(1674,668),(1684,692)]
R_lrod=[(1553,862),(1540,895),(1518,960),(1500,1012)]; R_lh=[(1435,1000),(1470,1020),(1500,1042)]; R_rh=[(1312,1130),(1285,1100),(1258,1070)]
R_bow=[(1212,1232),(1195,1212),(1170,1207),(1140,1215),(1110,1238),(1092,1270),(1090,1305),(1103,1332),(1122,1350)]
R_blade=[(1086,1380),(1095,1374),(1112,1378),(1148,1373),(1165,1393),(1200,1423),(1250,1449),(1300,1469),(1350,1481),(1392,1485),(1414,1477),(1416,1484),(1395,1498),(1350,1502),(1300,1494),(1250,1477),(1200,1457),(1150,1428),(1115,1405),(1090,1390)]
B_main=[(2488,372),(2497,440),(2510,550),(2520,650),(2531,690),(2542,730),(2550,785),(2562,860),(2573,940),(2590,1040),(2601,1115),(2614,1200),(2624,1270),(2633,1350),(2640,1430),(2643,1452)]
B_rod=[(2490,400),(2500,430),(2514,442),(2525,490),(2537,560),(2546,630),(2554,700),(2559,790),(2580,850),(2607,912)]
B_bow=[(2624,1236),(2650,1240),(2675,1258),(2688,1285),(2693,1315),(2685,1350),(2670,1372),(2638,1388)]
B_blade=[(2636,1456),(2650,1450),(2668,1430),(2680,1417),(2720,1411),(2800,1401),(2850,1390),(2900,1376),(2940,1357),(2958,1349),(2958,1363),(2930,1382),(2880,1407),(2830,1427),(2770,1440),(2700,1452),(2650,1459)]
F_sh=[(552,496),(580,560),(612,630),(636,680),(655,708),(700,790),(727,838)]
K_sh=[(2728,668),(2700,690),(2640,736),(2563,793)]
def snap(pts,w,rng=9):
    # slide every point across the stroke onto the middle of the wood (brown or gold, not green, not tunic red)
    L=cv2.GaussianBlur(P,(0,0),1.2).astype(np.float32); b,g,r=L[...,0],L[...,1],L[...,2]
    cost=np.abs(r-g*1.08)+.6*np.maximum(0,g-r)*2+.25*np.maximum(0,r-190)       # wood: red a little above green, not strongly red, never greener than red
    q=np.array(pts,float); d=[]
    for i,p in enumerate(q):
        a=q[max(0,i-1)]; c=q[min(len(q)-1,i+1)]; t=(c-a)/np.linalg.norm(c-a); n=np.array([-t[1],t[0]]); best=[]
        for o in range(-rng,rng+1):
            v=0
            for u in np.linspace(-25,25,11):
                for e in np.linspace(-w*.35,w*.35,5): x,y=p+t*u+n*(o+e); v+=cost[int(np.clip(y,0,H-1)),int(np.clip(x,0,W-1))]
            best.append(v+abs(o)*8)
        d.append(np.argmin(best)-rng)
    d=np.array(d,float); u=np.linspace(-1,1,len(d)); k=np.polyval(np.polyfit(u,d,3),u); print('snap',k)
    out=[]
    for i,p in enumerate(q):
        a=q[max(0,i-1)]; c=q[min(len(q)-1,i+1)]; t=(c-a)/np.linalg.norm(c-a); n=np.array([-t[1],t[0]]); out.append(tuple(p+n*k[i]))
    return out
R_main=snap(R_main,11); B_main=snap(B_main,10)
def wood(a):
    # paint that is not wood or steel inside a stroke becomes wood of the same lightness
    c=a[...,:3].astype(np.float32); L=c.mean(-1); b,g,r=c[...,0],c[...,1],c[...,2]; bad=np.clip((np.maximum(g-r*1.02,0)+np.maximum(r-g*1.35-8,0)+np.maximum(b-r,0))/14,0,1); bad=cv2.GaussianBlur(bad,(0,0),1)[...,None]
    w=np.stack([L*.62,L*.90,L*1.16],-1)*.84; a=a.copy(); a[...,:3]=np.clip(c*(1-bad)+w*bad,0,255); return a
def red(g=0):
    z=line(R_main,(12 if not g else 16)+g); line(R_rod,11+g,z); line(R_v,7+g,z); line(R_lrod,10+g,z); line(R_lh,11+g,z); line(R_rh,11+g,z); line(R_bow,8+g,z); return z
def redblade(g=0): return cv2.dilate(poly(R_blade),np.ones((g+1,g+1),np.uint8)) if g else poly(R_blade)
def blu(g=0): z=line(B_main,(11 if not g else 16)+g); line(B_rod,13+g,z); line(B_bow,8+g,z); return z
def blublade(g=0): return cv2.dilate(poly(B_blade),np.ones((g+1,g+1),np.uint8)) if g else poly(B_blade)
def save(m,out,src=P):
    ys,xs=np.where(m>4); x0,y0,x1,y1=max(0,xs.min()-4),max(0,ys.min()-4),xs.max()+5,ys.max()+5
    a=np.dstack([src[y0:y1,x0:x1],m[y0:y1,x0:x1]]); a=a if 'blade' in out else wood(a); cv2.imwrite(out,a); json.dump(dict(origin=[int(x0),int(y0)]),open(out[:-4]+'.json','w')); print(out,a.shape,(x0,y0))
if __name__=='__main__':
    save(red(),D+'raw/red_scythe.png'); save(redblade(),D+'raw/red_blade.png'); save(blu(),D+'raw/blu_scythe.png'); save(blublade(),D+'raw/blu_blade.png'); save(line(F_sh,11),D+'raw/fork.png'); save(line(K_sh,9),D+'raw/rake.png')
    # picture without the thin things; hands keep their own pixels
    m=np.maximum.reduce([red(9),redblade(14),blu(9),blublade(14),line(F_sh,20),line(K_sh,17)])
    hands=[[(1478,1012),(1500,1010),(1530,1002),(1560,1015),(1562,1045),(1530,1065),(1488,1064),(1482,1048),(1500,1035)],[(1210,1070),(1235,1030),(1290,1026),(1296,1050),(1270,1062),(1245,1085),(1215,1092)],[(2600,905),(2645,905),(2648,962),(2605,962),(2592,935)],[(1385,1478),(1386,1479),(1387,1480)]]
    for h in hands: m[poly(h)>0]=0
    cv2.imwrite(PL+'m_thin.png',m); print(call('patch',dict(src=PL+'P.png',mask=PL+'m_thin.png',out=PL+'P_ns.png',maxs=3200)))
    # second pass: the last traces of the rod on the tunic, the shadows of the two blades
    m=np.maximum.reduce([line([(1622,752),(1553,862),(1540,895),(1518,960),(1504,1003)],20),line([(1428,992),(1470,1018)],18),poly([(1085,1392),(1150,1428),(1250,1478),(1330,1500),(1330,1516),(1230,1500),(1130,1455),(1080,1415)]),poly([(2600,1452),(2700,1440),(2800,1425),(2900,1385),(2956,1345),(2956,1420),(2860,1450),(2740,1475),(2610,1480)])])
    for h in hands: m[poly(h)>0]=0
    cv2.imwrite(PL+'m_thin2.png',m); print(call('patch',dict(src=PL+'P_ns.png',mask=PL+'m_thin2.png',out=PL+'P_ns.png',maxs=3200)))
    # second pass: the last traces of the rod on the tunic, the shadows of the two blades
    m=np.maximum.reduce([line([(1622,752),(1553,862),(1540,895),(1518,960),(1504,1003)],20),line([(1428,992),(1470,1018)],18),poly([(1085,1392),(1150,1428),(1250,1478),(1330,1500),(1330,1516),(1230,1500),(1130,1455),(1080,1415)]),poly([(2600,1452),(2700,1440),(2800,1425),(2900,1385),(2956,1345),(2956,1420),(2860,1450),(2740,1475),(2610,1480)])])
    for h in hands: m[poly(h)>0]=0
    cv2.imwrite(PL+'m_thin2.png',m); print(call('patch',dict(src=PL+'P_ns.png',mask=PL+'m_thin2.png',out=PL+'P_ns.png',maxs=3200)))
    # second pass: the last traces of the rod on the tunic, the shadows of the two blades
    m=np.maximum.reduce([line([(1622,752),(1553,862),(1540,895),(1518,960),(1504,1003)],20),line([(1428,992),(1470,1018)],18),poly([(1085,1392),(1150,1428),(1250,1478),(1330,1500),(1330,1516),(1230,1500),(1130,1455),(1080,1415)]),poly([(2600,1452),(2700,1440),(2800,1425),(2900,1385),(2956,1345),(2956,1420),(2860,1450),(2740,1475),(2610,1480)])])
    for h in hands: m[poly(h)>0]=0
    cv2.imwrite(PL+'m_thin2.png',m); print(call('patch',dict(src=PL+'P_ns.png',mask=PL+'m_thin2.png',out=PL+'P_ns.png',maxs=3200)))
    # second pass: the last traces of the rod on the tunic, the shadows of the two blades
    m=np.maximum.reduce([line([(1622,752),(1553,862),(1540,895),(1518,960),(1504,1003)],20),line([(1428,992),(1470,1018)],18),poly([(1085,1392),(1150,1428),(1250,1478),(1330,1500),(1330,1516),(1230,1500),(1130,1455),(1080,1415)]),poly([(2600,1452),(2700,1440),(2800,1425),(2900,1385),(2956,1345),(2956,1420),(2860,1450),(2740,1475),(2610,1480)])])
    for h in hands: m[poly(h)>0]=0
    cv2.imwrite(PL+'m_thin2.png',m); print(call('patch',dict(src=PL+'P_ns.png',mask=PL+'m_thin2.png',out=PL+'P_ns.png',maxs=3200)))
    # second pass: the last traces of the rod on the tunic, the shadows of the two blades
    m=np.maximum.reduce([line([(1622,752),(1553,862),(1540,895),(1518,960),(1504,1003)],20),line([(1428,992),(1470,1018)],18),poly([(1085,1392),(1150,1428),(1250,1478),(1330,1500),(1330,1516),(1230,1500),(1130,1455),(1080,1415)]),poly([(2600,1452),(2700,1440),(2800,1425),(2900,1385),(2956,1345),(2956,1420),(2860,1450),(2740,1475),(2610,1480)])])
    for h in hands: m[poly(h)>0]=0
    cv2.imwrite(PL+'m_thin2.png',m); print(call('patch',dict(src=PL+'P_ns.png',mask=PL+'m_thin2.png',out=PL+'P_ns.png',maxs=3200)))
    # second pass: the last traces of the rod on the tunic, the shadows of the two blades
    m=np.maximum.reduce([line([(1622,752),(1553,862),(1540,895),(1518,960),(1504,1003)],20),line([(1428,992),(1470,1018)],18),poly([(1085,1392),(1150,1428),(1250,1478),(1330,1500),(1330,1516),(1230,1500),(1130,1455),(1080,1415)]),poly([(2600,1452),(2700,1440),(2800,1425),(2900,1385),(2956,1345),(2956,1420),(2860,1450),(2740,1475),(2610,1480)])])
    for h in hands: m[poly(h)>0]=0
    cv2.imwrite(PL+'m_thin2.png',m); print(call('patch',dict(src=PL+'P_ns.png',mask=PL+'m_thin2.png',out=PL+'P_ns.png',maxs=3200)))
    # second pass: the last traces of the rod on the tunic, the shadows of the two blades
    m=np.maximum.reduce([line([(1622,752),(1553,862),(1540,895),(1518,960),(1504,1003)],20),line([(1428,992),(1470,1018)],18),poly([(1085,1392),(1150,1428),(1250,1478),(1330,1500),(1330,1516),(1230,1500),(1130,1455),(1080,1415)]),poly([(2600,1452),(2700,1440),(2800,1425),(2900,1385),(2956,1345),(2956,1420),(2860,1450),(2740,1475),(2610,1480)])])
    for h in hands: m[poly(h)>0]=0
    cv2.imwrite(PL+'m_thin2.png',m); print(call('patch',dict(src=PL+'P_ns.png',mask=PL+'m_thin2.png',out=PL+'P_ns.png',maxs=3200)))
