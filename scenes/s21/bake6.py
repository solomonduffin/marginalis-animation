"""layers of the land: land.png barn castle crownL crownR clumps bridge meadow reeds"""
from lib21 import *
from bake2 import ss
from bake4 import A,E,K,mm,B,strokes,lay
from bake5 import BR
import bake5
r=np.random.RandomState(5)
G=B(E,.9); lum=G@np.array([.3,.59,.11],np.float32); grn=(G[...,1]-.5*(G[...,0]+G[...,2]))/np.maximum(lum,30)
def main():
    A1=lama(A,poly([(2035,700),(2105,700),(2110,792),(2025,792)])); A1=over(A,A1,poly([(2035,700),(2105,700),(2110,792),(2025,792)],2)); Image.fromarray(A1.astype(np.uint8)).save(F+'K8.png')
    ra=sam('barn2',[1005,215,1690,575],src=F+'K8.png',again=True); ca=sam('castle2',[1900,60,2470,640],src=F+'K8.png',again=True); tr=sam('crownR',[2310,110,2790,725],src=F+'K8.png',again=True); wo=sam('crownL',[0,0,792,470],src=F+'K8.png',again=True)
    tr=np.maximum(tr,poly([(2660,0),(2840,0),(2840,690),(2600,640)],2)*ss(grn,.10,.18)); ca=ca*(1-tr)
    # behind the houses: only a narrow strip is ever seen
    A0=A1.copy(); rd=poly([(968,556),(1100,560),(1100,640),(985,640)],3); col=np.median(E[600:640,1150:1290].reshape(-1,3),0); A1=over(A1,np.broadcast_to(col,A1.shape)+strokes(E,(1255,622,1682,692),rd,(130,56),10,seed=44),rd*(1-ra)); hole=np.maximum(grow(ra,6),grow(ca,6)); hole=hole*(1-grow(tr,-14)); lan=lama(A1,hole,1400)
    # alpha of the land: far bank, inlet, island
    z=poly([(0,1490),(0,790),(1372,789),(2230,790),(2340,790),(2430,801),(2445,820),(2310,886),(2320,900),(2440,909),(2840,916),(2840,1490)],.7); al=1-z; key=np.maximum(ss(grn,.14,.24),ss(120-lum,0,20)); zone=poly([(2235,786),(2440,790),(2470,830),(2460,890),(2300,892),(2270,850)],2); al=al*(1-zone)+np.maximum(al*0+key,0)*zone*(1-poly([(2290,905),(2330,893),(2330,960),(2290,960)]))
    al[:775]=1; put('land',lan,al,d=L); put('barn',A1,ra); put('castle',A1,ca); put('crownR',A1,tr); put('crownL',A1,wo)
    # clumps: ragged handfuls of leaves out of the crowns, lying exactly over themselves at rest
    CL=[]
    for side,cr,pts in(('R',tr,[(2470,210,95),(2620,200,100),(2400,330,90),(2540,330,105),(2690,340,95),(2380,470,85),(2500,480,95),(2640,490,105),(2420,610,80),(2560,600,85),(2700,610,85)]),('L',wo,[(130,130,100),(290,130,100),(450,150,100),(610,160,95),(720,250,85),(120,290,95),(280,300,100),(440,310,95),(600,320,90),(140,410,70),(730,390,65)])):
        for i,(x,y,R0) in enumerate(pts):
            yy,xx=np.mgrid[0:PH,0:PW][0][max(0,y-R0*2):y+R0*2,max(0,x-R0*2):x+R0*2],np.mgrid[0:PH,0:PW][1][max(0,y-R0*2):y+R0*2,max(0,x-R0*2):x+R0*2]; m=np.zeros((PH,PW),np.float32); an=np.arctan2(yy-y,xx-x); q=sum(np.sin(an*k+r.uniform(0,6))*a for k,a in((2,.14),(3,.12),(5,.07))); m[yy,xx]=(np.hypot(xx-x,(yy-y)*1.15)<R0*(1+q)).astype(np.float32)
            for _ in range(70): a=r.uniform(0,6.283); d=R0*(1+sum(0 for _ in())+r.uniform(-.12,.16)); cv2.circle(m,(int(x+d*np.cos(a)),int(y+d*np.sin(a)/1.15)),int(r.uniform(5,11)),float(r.rand()<.6),-1,cv2.LINE_AA)
            m=B(m,.8)*cr; put(f'clump{side}{i}',A1,m); CL.append((side,i))
    # bridge: masonry strokes over the patched piers
    bm=poly(BR,.9); hb=grow(mm('boatall'),11); A1=A0; st=np.minimum(bm,np.maximum(hb,poly([(705,1020),(1215,985),(1215,1070),(705,1070)],8))); bs=A1.copy(); lf=B(A1,10); dk=np.clip((np.arange(PH)[:,None,None]-880)/160.,0,1); bs=over(bs,lf*(1-dk*.10)+strokes(E,(140,690,500,770),st,(120,60),9,seed=21,gain=.7),st); put('bridge',bs,bm)
    # near meadow
    top=[(1480,1478),(1560,1462),(1660,1444),(1786,1420),(1870,1401),(1950,1389),(2100,1369),(2250,1351),(2312,1338),(2347,1318),(2336,1301),(2360,1289),(2430,1280),(2600,1273),(2840,1263)]
    xs=np.arange(1480,2840,4); ys=np.interp(xs,[p[0] for p in top],[p[1] for p in top]); me=poly(list(zip(xs,ys-r.uniform(0,4,len(xs))))+[(2840,1490),(1450,1490)],.7)
    for x,y in zip(xs,ys):
        for _ in range(1): q=np.array([(x+r.uniform(-2,2),y+4),(x+r.uniform(-4,4),y-r.uniform(3,10))]); cv2.line(me,tuple(int(v*8) for v in q[0]),tuple(int(v*8) for v in q[1]),.9,1,cv2.LINE_AA,3)
    src=E.copy(); tongue=np.maximum(poly([(2300,1290),(2350,1284),(2360,1300),(2480,1318),(2480,1345),(2300,1352)]),poly([(1740,1200),(2420,1200),(2420,1262),(2330,1300),(2300,1345),(2100,1366),(1790,1417),(1740,1417)])*0); clean=lama(E,np.maximum(tongue,(np.arange(PH)[:,None]>1404).astype(np.float32)*np.ones((1,PW),np.float32)*poly([(1700,1400),(2840,1400),(2840,1490),(1700,1490)])))
    gcol=np.median(E[1360:1400,2150:2600].reshape(-1,3),0); low=np.maximum(np.clip((np.arange(PH)[:,None]-1398)/14.,0,1)*np.ones((1,PW)),0).astype(np.float32); bad=np.maximum.reduce([low,B(tongue,2),poly([(1440,1490),(1440,1400),(1700,1380),(1960,1380),(1960,1400),(1840,1412),(1800,1490)],3)]); lfm=np.broadcast_to(gcol*np.array([1.,.98,.98]),E.shape)*(1-.10*np.clip((np.arange(PH)[:,None,None]-1400)/80.,0,1)); m2=over(clean,lfm+strokes(E,(2120,1352,2700,1402),bad,(130,44),14,seed=31),bad); edge=np.clip(1-(np.arange(PH)[:,None]-np.interp(np.arange(PW),xs,ys)[None])/9.,0,1)*.30; m2=m2*(1-edge[...,None].astype(np.float32)); put('meadow',m2,me)
    # reeds: drawn matte from the light water
    for n,(x0,y0,x1,y1) in dict(reedA=(2636,1150,2768,1276),reedB=(2362,1222,2500,1290)).items():
        c=E[y0:y1,x0:x1]; l=lum[y0:y1,x0:x1]; bg=np.percentile(l,82); a=np.clip((bg-10-l)/42.,0,1); fl=ss(c[...,0]-c[...,2],34,52)*ss(l,128,150); rgb=np.where((fl>.3)[...,None],c,np.minimum(c,np.array([92,96,54.]))); a=np.maximum(a,fl); a[-4:]*=np.array([.8,.6,.4,.2])[:,None]
        if n=='reedA': a[:,:10]*=0; a[:34,:24]*=0
        a[:6]*=0; a[:36,78:]*=(1 if n=='reedA' else 0); f=np.zeros((PH,PW,3),np.float32); g=np.zeros((PH,PW),np.float32); f[y0:y1,x0:x1]=rgb; g[y0:y1,x0:x1]=a; put(n,f,B(g,.4))
if __name__=='__main__':
    main(); mag=lambda p: (lambda a: over(np.full(a.shape[:2]+(3,),(255,0,255),np.float32),a[...,:3],a[...,3]/255))(np.asarray(Image.open(p).convert('RGBA')).astype(np.float32))
    show('L_land.png',mag(L+'land.png'),s=.6); show('L_meadow.png',mag(C+'meadow.png'),s=1.5); show('L_bridge.png',mag(C+'bridge.png'),s=1.2)
    t=[mag(C+n+'.png') for n in('barn','castle','crownR','clumpR3','clumpL2','reedA','reedB')]; H=420; t=[cv2.resize(a,None,fx=min(H/a.shape[0],2.5),fy=min(H/a.shape[0],2.5)) for a in t]; t=[np.pad(a,((0,H-a.shape[0]),(0,8),(0,0))) for a in t]; show('L_parts.png',np.concatenate(t,1)[:,:3200],s=.65)
