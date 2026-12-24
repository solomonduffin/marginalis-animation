"""water plate, bridge, and the cut of the land into layers"""
from lib21 import *
from bake2 import ss
from bake4 import A,E,K,mm,B,strokes
BR=[(0,735),(45,722),(100,702),(200,677),(330,652),(430,640),(500,636),(540,643),(600,652),(645,652),(690,628),(720,621),(845,615),(880,619),(920,627),(960,626),(1030,621),(1080,623),(1210,630),(1275,697),(1372,703),(1372,803),(1247,813),(1212,806),(1208,1000),(1022,1020),(1020,868),(1006,868),(1002,1035),(718,1052),(717,842),(700,840),(664,850),(655,1163),(490,1207),(283,1143),(270,960),(262,925),(235,903),(205,903),(190,935),(190,1325),(80,1362),(0,1335)]
WA=[(0,900),(2,800),(700,820),(1240,775),(1365,770),(2420,770),(2480,800),(2430,880),(2400,905),(2840,890),(2840,1490),(0,1490)]
hb=grow(np.maximum(mm('boatall'),0),12); 
if __name__=='__main__':
    W=poly(WA,0); vis=W*(1-hb)*(1-poly([(1000,1280),(1090,1330),(1760,1338),(2060,1290),(2300,1190),(2420,1225),(2520,1250),(2480,1280),(2350,1285),(2330,1330),(2200,1340),(1950,1380),(1740,1425),(1500,1375),(1000,1372)]))*(1-poly(BR,0))*(1-poly([(1700,1490),(1745,1415),(2070,1350),(2330,1330),(2450,1280),(2560,1272),(2560,1130),(2840,1130),(2840,1490)]))
    vis[:792]=0; vis[:850,2400:]=0; vis[850:912,2390:]=0; vis*=1-poly([(1000,845),(2225,845),(2300,1080),(2060,1290),(1000,1290)]); vis[985:1345,2225:]=0; vis[:985,2225:]=0; vis[1290:,800:1760]=0; keep=vis.copy(); keep[820:1190,640:735]=0; keep[840:1070,990:1036]=0; T=np.zeros_like(vis)
    for x0,y0,x1,y1 in((1396,790,1478,819),(1505,790,1600,818),(2232,794,2400,850),(2690,915,2768,1135),(2445,1190,2560,1240),(190,1180,620,1412),(600,1290,1000,1412),(1180,1390,1690,1412)): T[y0:y1,x0:x1]=1
    vis=W*(1-hb)*T
    def an(sx,sy): w=B(vis,sx,sy); return B(E*vis[...,None],sx,sy)/np.maximum(w,1e-5)[...,None],w
    f1,w1=an(70,10); f2,w2=an(330,16); f3,w3=an(700,60); k1=np.clip(w1*6-.3,0,1)[...,None]; k2=np.clip(w2*40-.2,0,1)[...,None]; LF=(f3*(1-k2)+f2*k2)*(1-k1)+f1*k1
    x=np.arange(PW)[None,:,None]; q=np.clip((1150-x)/250.,0,1); LF=B(K,9,14)*q+LF*(1-q); LF=B(LF,3)
    ys=[0,790,850,950,1100,1220,1300,1400,1490]; cs=np.array([(158,163,152),(160,166,154),(161,171,156),(151,161,145),(147,158,142),(147,157,143),(141,146,133),(131,128,118),(126,123,114)],np.float32); GR=np.stack([np.interp(np.arange(PH),ys,cs[:,i]) for i in range(3)],-1)[:,None].astype(np.float32); u=np.arange(PW)[None,:,None]; GR=GR*(1-.10*np.clip((u-2500)/250.,0,1)+.05*np.exp(-((u-1650)/330.)**2)); k=np.clip((u-880)/420.,0,1)*np.clip((np.arange(PH)[:,None,None]-770)/20.,0,1); k=k*k*(3-2*k); LF=LF*(1-k)+GR*k
    # light between the piers, seen as the painter shows it in the first arch
    slit=np.maximum.reduce([poly([(655,838),(720,838),(720,1190),(655,1190)],2),poly([(1000,850),(1026,850),(1026,1060),(1000,1060)],2),poly([(1206,795),(1376,795),(1376,900),(1206,1040)],3)]); sc=np.interp(np.arange(PH),[840,1000,1190],[1.,.96,.93])[:,None,None]*np.array([158,161,147.]); LF=LF*(1-slit[...,None])+sc*slit[...,None]
    E[1348:1378,530:560]=B(E[1348:1378,530:560],6)      # a speck of dirt that would repeat
    # what the water shows: under every pier a dark upright stroke, under every gap a light one
    need=B(W*grow(1-keep,3),1.); rt=np.clip((np.arange(PW)[None]-2250)/200.,0,1)*0
    HFd=strokes(E,(290,1235,645,1408),need,(260,50),16,seed=11,n=1500,gain=.95); HFl=strokes(E,(2650,905,2768,1140),need,(104,120),14,seed=12,n=500,gain=.9); HFt=strokes(E,(2228,794,2332,828),need,(100,28),9,seed=13,n=1400)
    up=np.clip((900-np.arange(PH)[:,None])/70.,0,1); m=rt[...,None]; HFt=HFd; HF=(np.maximum(HFd,-38)*(1-m)*np.clip(1.25-np.arange(PW)[None,:,None]/3600.,.5,1)+HFl*m)*(1-up[...,None])+HFt*up[...,None]
    WT=E*(1-need[...,None])+(LF+HF)*need[...,None]; gx,gy=np.arange(PW)[None,:].astype(np.float32),np.arange(PH)[:,None].astype(np.float32); g=lambda x,y,a,b: np.exp(-((gx-x)/a)**2-((gy-y)/b)**2)
    LI=1.05+.17*g(1750,850,560,95)+.16*g(2560,1070,270,170)+.12*g(725,1300,90,190)+.10*g(235,1250,70,260); WT=WT*np.where(gy>770,LI,1)[...,None]*np.array([1.01,1.0,.985])
    # the island and its tree stand on their heads in the water: a soft green shade in upright strokes, as in the painting
    r=np.random.RandomState(4); st=cv2.resize(r.uniform(.35,1.,(1,PW//9+1)).astype(np.float32),(PW,1),interpolation=cv2.INTER_CUBIC); far=np.clip((gx-2560)/140,0,1); a=np.clip((gx-2335)/70,0,1)*np.clip((gy-898)/6,0,1)*np.exp(-np.maximum(gy-905,0)/(38+120*far*st))*(.55+.45*st)*.8; WT=WT*(1-a[...,None])+WT*np.array([.70,.84,.66])*a[...,None]
    # spots that lost their brushwork: take it from the water beside them
    WT=np.asarray(WT,np.float32).copy(); hf=WT-cv2.GaussianBlur(WT,(0,0),6); e=cv2.blur(np.abs(hf).mean(-1),(13,13)); med=np.median(e[1150:1450,300:1700]); lo=(e<med*.42).astype(np.uint8); lo[:905]=0; lo[1462:]=0; lo[:935,2130:]=0; lo[:, :200]=0; lo[:,2700:]=0
    lo=cv2.dilate(lo,np.ones((15,15),np.uint8)).astype(np.float32); a=cv2.GaussianBlur(lo,(0,0),3)[...,None]; best=np.zeros_like(WT); be=np.full(WT.shape[:2],-1.,np.float32)
    for dx,dy in((58,3),(-58,-3),(96,-5),(-96,5),(140,4),(-140,-4)):
        q=np.roll(hf,(dy,dx),(0,1)); qe=1-np.roll(cv2.blur(lo,(5,5)),(dy,dx),(0,1)); m=qe>be+.2; best[m]=q[m]; be=np.maximum(be,qe)
    WT=WT*(1-a)+(WT-hf+best)*a; print('healed',int(lo.sum()))
    Image.fromarray(np.clip(WT,0,255).astype(np.uint8)).save(L+'water.png'); show('water_s.png',WT,s=.68)
    print(LF[800,1500],LF[1000,1500],LF[1200,1500],LF[1400,1500],LF[1000,2700])
