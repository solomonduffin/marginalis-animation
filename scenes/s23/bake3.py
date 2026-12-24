"""Step 3: the canvas made wider and higher with its own paint; pigeons, the pouch and the ruling lines out. work/empty2.png -> work/empty3.png"""
import cv2,numpy as np,sys,time
sys.path.insert(0,'scenes/s23'); from bake1 import *; import pm
t0=time.time(); g=cv2.imread(W+'empty2.png'); I=lambda p:poly(p)>0
# ---- shapes
roofL=I([(0,690),(196,440),(268,348),(398,188),(424,170),(560,163),(772,160),(812,172),(846,210),(915,348),(1030,590),(700,900),(520,702),(0,728)])
hip=I([(778,160),(812,172),(846,210),(915,348),(1030,590),(990,592),(640,508),(705,348)])
shed=I([(0,727),(200,715),(505,701),(520,705),(360,880),(195,1062),(0,1272)])
under=I([(0,1272),(195,1062),(330,915),(330,1560),(0,1600)])
rroof=I([(2660,430),(2681,377),(2763,227),(2860,55),(2985,55),(2844,227),(2715,420)])
rwall=I([(2715,420),(2844,227),(2985,40),(3160,40),(3160,1330),(2700,1330)])
floor=np.zeros((H,Wd),bool); floor[1690:]=1
X=np.arange(Wd)[None]; Y=np.arange(H)[:,None]
inn=np.zeros((H,Wd),bool); inn[352:1764,214:2942]=1; inn[234:352,1602:2942]=1
lab=np.zeros((H,Wd),np.int32); lab[(Y<700)&(X<1400)]=30; lab[(Y<430)&(X>=1000)]=30; lab[roofL]=10; lab[hip]=11; lab[shed]=12; lab[under]=13; lab[rroof]=20; lab[rwall]=21; lab[floor]=1
top=np.zeros((H,Wd),bool); top[40:]=1
# ---- rough: sky as a gradient taken from the painted sky, sides mirrored, bottom mirrored
rough=g.copy().astype(np.float32); sky=I([(1040,372),(1560,362),(1610,240),(2240,240),(2160,330),(1800,370),(1620,470),(1450,560),(1330,560),(1230,560),(1150,560)])
rows=np.array([np.median(g[y][sky[y]],0) if sky[y].sum()>60 else [np.nan]*3 for y in range(H)]); ok=~np.isnan(rows[:,0]); yy=np.where(ok)[0]; fit=[np.polyfit(yy,rows[ok,k],1) for k in range(3)]
grad=np.stack([np.polyval(f,np.maximum(np.arange(H),90)) for f in fit],-1)
outm=~inn&top
rough[outm&(lab==30)]=np.repeat(grad[:,None],Wd,1)[outm&(lab==30)]
for L,p in((10,I([(300,370),(650,370),(560,600),(260,650)])),(11,I([(735,365),(900,365),(960,520),(690,480)])),(12,I([(230,740),(430,740),(300,900),(230,960)])),(13,I([(214,1100),(300,1000),(320,1300),(214,1400)])),(20,I([(2700,400),(2780,240),(2820,240),(2720,400)]))): m=outm&(lab==L); rough[m]=np.median(g[p],0)
mx=2*2940-np.arange(Wd); r=np.arange(Wd)>=2942; R=rough.copy(); R[:,r]=rough[:,np.clip(mx[r],0,Wd-1)]; my=2*1762-np.arange(H)
m=outm&(X>=2942)&(lab!=20)&(lab!=30)&(Y>=234); rough[m]=R[m]; m=outm&(lab==21)&(Y<234); rough[m]=np.median(g[250:275,2870:2940].reshape(-1,3),0)
ml=2*216-np.arange(Wd); l=np.arange(Wd)<214; Rl=rough.copy(); Rl[:,l]=rough[:,np.clip(ml[l],0,Wd-1)]; m=outm&(X<214)&(Y>1272); rough[m]=Rl[m]
Rb=rough.copy(); b=np.arange(H)>=1764; Rb[b]=rough[np.clip(my[b],0,H-1)]; m=outm&(Y>=1764); rough[m]=Rb[m]
rough=np.clip(rough,0,255).astype(np.uint8); cv2.imwrite('out/tmp_s23/rough3.jpg',cv2.resize(rough,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
# ---- birds, pouch, rulings
S=1/1.1; B=[(280,272,312,306),(364,272,398,307),(186,328,220,362),(318,328,352,368),(568,188,604,212),(608,170,662,210),(698,166,748,210),(792,165,846,210),(734,224,782,276),(516,286,556,332),(650,272,710,336),(998,156,1040,190),(980,204,1018,242),(1088,172,1144,228),(1170,210,1206,242),(1048,262,1116,312),(1120,82,1222,136),(1306,74,1360,118),(1404,78,1450,120),(1226,112,1290,206),(1386,142,1428,186),(1306,194,1346,224),(1404,230,1454,262),(1292,296,1330,332),(1500,296,1546,334),(1490,168,1524,196),(716,14,752,60),(1330,104,1362,136)]
bm=np.zeros((H,Wd),np.float32)
for x0,y0,x1,y1 in B: cv2.ellipse(bm,(int(1299+(x0+x1)/2*S),int(209+(y0+y1)/2*S)),(int((x1-x0)/2*S)+2,int((y1-y0)/2*S)+2),0,0,360,1.,-1)
bm[1214:1322,900:972]=1; bm[(rows.shape[0]*0+225):600,1384:1400]*=1
bx=g.copy(); bx=np.where(outm[...,None],rough,bx); lm=fill(bx,bm*(X>1300),1,'birds'); lm=fill(lm,bm*(X<1000),1,'pouch')
hole=(outm|(bm>0)).astype(np.uint8); hole[:40]=0
src=inn.astype(np.uint8); src[bm>0]=0
part=sys.argv[1] if len(sys.argv)>1 else 'all'
P=dict(left=(X<930)&~((lab==30)),sky=(lab==30)&(bm==0),right=(X>=930)&(lab!=30)|(bm>0)); fr=dict(left=((0,100),(0,0)),)
cur=lm.copy()
for n in('left','sky','right'):
    f=W+f'e3_{n}.png'
    if part in('all',n):
        sr=src.copy()
        if n=='sky': sr&=(sky|(I([(1040,372),(1590,362),(1590,470),(1400,520),(1250,440),(1100,440)]))).astype(np.uint8)
        if n=='left': sr[:,1040:]=0
        o=pm.fill(cur,hole*P[n],init=lm,src=sr,lab=lab,iters=(6,4,3,2),levels=4 if n!='right' else 3,pad=20,seed=3); cv2.imwrite(f,o); print(n,round(time.time()-t0,1),flush=True)
if part in('all','join'):
    o=lm.copy()
    for n in P: k=(hole*P[n])>0; o[k]=cv2.imread(W+f'e3_{n}.png')[k]
    cv2.imwrite(W+'empty3.png',o); cv2.imwrite('out/tmp_s23/empty3.jpg',cv2.resize(o,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
