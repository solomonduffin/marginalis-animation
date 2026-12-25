"""Step 8, after bake7 and men.py: what the painter had is put back. The flax woman with her stool, board and wall and the man in the barn are the scan itself again; his pigeons are cut one by one (they sit where he set them); the right edge is closed with the paint next to it; two bare November trees by Bening (bening_gathering_twigs) behind the gate.
Reads work/mid7.png, work/back7.png (copies of what bake7 made).   python scenes/s23/bake8.py [sheet.jpg]"""
import cv2,numpy as np,json,os,sys,shutil
sys.argv=[sys.argv[0]]+sys.argv[1:]; sys.path.insert(0,'scenes/s23'); from men import P,H,Wd,tight,bleed,smooth,Chain,Field,M,ap,OUT,C
PL='assets/plates/s23/'; W=PL+'work/'
for n in('mid','back'):
    if not os.path.exists(W+n+'7.png') or 'fresh' in sys.argv: shutil.copy(PL+n+'.png',W+n+'7.png')
G=lambda a,s:cv2.GaussianBlur(a,(0,0),s); RAW=cv2.imread(W+'canvas.png').astype(np.float32); Mi=cv2.imread(W+'mid7.png',-1).astype(np.float32); Ba=cv2.imread(W+'back7.png').astype(np.float32); Dv=cv2.imread(PL+'dove.png',-1).astype(np.float32); J=json.load(open(C+'parts.json')); R=np.random.RandomState(9)
Y,X=np.mgrid[0:H,0:Wd].astype(np.float32); c=Mi[...,:3]
def lay(src,m): global c; m=m[...,None]; c[:]=c*(1-m)+src*m
# ---- the painter's left corner whole again
left=P([(214,900),(560,900),(640,1220),(640,1330),(620,1345),(560,1345),(566,1560),(470,1620),(470,1700),(560,1764),(214,1764)],1.5); left*=np.clip((X-213)/2.,0,1)*np.clip((1763-Y)/3,0,1)*np.clip((Y-960)/40.,0,1); hs=P([(200,900),(262,900),(214,985)],3); lay(RAW,left*(1-hs))
# her back and her stool run on a little to the left of the old frame
mir=cv2.remap(RAW,np.where(X<214,428-X,X),Y,cv2.INTER_LINEAR); back=np.maximum(P([(218,1186),(208,1212),(203,1262),(209,1300),(218,1322)],.8),P([(218,1338),(205,1386),(195,1448),(193,1500),(200,1528),(218,1540)],.8))*(X<215)
u=np.abs(np.mod(X-216,34)-17); pan=cv2.remap(RAW,(217+u).astype(np.float32),Y,cv2.INTER_LINEAR); pan=np.where((pan[...,1]-pan[...,2])[...,None]>14,G(pan,12),pan); lay(pan,P([(184,1541),(217,1541),(217,1682),(186,1682)],.8)); lay(np.full_like(c,52),(np.clip(1-np.abs(X-185)/1.8,0,1)*((Y>1541)&(Y<1682))*.6).astype(np.float32)); lay(np.full_like(c,58),(np.clip(1-np.abs(Y-1553)/1.8,0,1)*((X>185)&(X<216))*.55).astype(np.float32))
e=back>.5; dd=cv2.distanceTransform((cv2.copyMakeBorder((back>.5).astype(np.uint8),0,0,0,0,cv2.BORDER_CONSTANT)|((X>=214)&(X<240)&(back.max(1)[:,None]>.5)).astype(np.uint8)).astype(np.uint8),cv2.DIST_L2,3); mg=mir*(1-(np.clip(1-(dd-1)/4.,0,1)*(X<214)*.55)[...,None]); lay(mg,back.astype(np.float32))
# straw and floor left of the frame joined softly
sm=np.clip(1-np.abs(X-213)/10.,0,1)*(Y>1690)*(Y<1764); lay(G(c,3.),sm.astype(np.float32)*.6)
# ---- the man in the barn
lay(RAW,P([(2016,730),(2196,730),(2196,1006),(2016,1006)],1.2)); 
# ---- the right edge
ex=X>=2937; sh_=np.roll(c,-52,1).copy(); lay(sh_,P([(2958,1108),(3004,1100),(3006,1196),(2956,1196)],2.)); sh_=np.roll(c,-62,1).copy(); lay(sh_,P([(2939,1040),(2964,1040),(2966,1196),(2939,1196)],1.5)*(X>2938)); sh_=np.roll(c,70,1).copy(); lay(sh_,P([(3056,1040),(3130,1040),(3130,1196),(3056,1196)],2.))
row=np.zeros((H,3),np.float32)
up_=np.median(RAW[1236:1290,2906:2937].reshape(-1,3),0); lo_=np.median(RAW[1690:1752,2560:2640].reshape(-1,3),0); row[1180:]=up_+(lo_-up_)*np.clip((np.arange(1180,H)-1300)/330.,0,1)[:,None]
row=G(row[1180:1760].reshape(-1,1,3),16).reshape(-1,3); base=np.zeros_like(c); base[1180:1760]=row[:,None]
hp=RAW-G(RAW,(9)); pz=[hp[1180:1390,2070:2180],hp[1290:1400,720:890],hp[1300:1400,2060:2176]]; ac=np.zeros_like(c); aw=np.zeros((H,Wd),np.float32)
for y in range(1160,1720,34):
    for x in range(2900,3120,40):
        q=pz[R.randint(3)]; h_,w_=70,90; a_,b_=R.randint(0,q.shape[0]-h_),R.randint(0,q.shape[1]-w_); q=q[a_:a_+h_,b_:b_+w_]; q=q[:,::-1] if R.rand()<.5 else q; w=np.outer(np.sin(np.pi*(np.arange(h_)+.5)/h_),np.sin(np.pi*(np.arange(w_)+.5)/w_)); h2,w2=min(h_,H-y),min(w_,Wd-x); ac[y:y+h2,x:x+w2]+=(q*w[...,None])[:h2,:w2]; aw[y:y+h2,x:x+w2]+=w[:h2,:w2]**2
base+=ac/np.sqrt(np.maximum(aw,1e-3))[...,None]*.95; wob=G(R.randn(1,Wd).astype(np.float32),9)[0]; wob=wob/np.abs(wob).max()*12
m=np.clip((Y-(1196+.3*wob[None]))/3.,0,1)*np.clip((1706-Y)/20.,0,1)*np.clip((X-2790)/6.,0,1); lay(base,m.astype(np.float32))
# hatching in the shadow at her back, as he does at every foot
im=np.zeros((H,Wd),np.float32)
for i in range(64):
    y=R.uniform(1660,1722); x=R.uniform(2890,3030)-(y-1660)*.2; l=R.uniform(26,70); cv2.line(im,(int(x*16),int(y*16)),(int((x+l)*16),int((y-l*.16)*16)),float(R.uniform(.25,.6)),2,cv2.LINE_AA,4)
lay(np.full_like(c,1)*np.array([66,72,80],np.float32),G(im,.7)*.8); im[:]=0
for i in range(46):
    x=R.uniform(2930,3080); y=1195+abs(R.randn())*13; l=R.uniform(16,52); cv2.line(im,(int(x*16),int(y*16)),(int((x+l)*16),int((y+R.uniform(-1,5))*16)),float(R.uniform(.15,.5)),2,cv2.LINE_AA,4)
lay(np.full_like(c,1)*np.array([58,64,70],np.float32),G(im,.7)*.85*ex); Mi[...,3]=np.where(ex&(Y>1000),255,Mi[...,3])
# ---- the right corner (hogs, basket, woman, her shadow): one piece of the scan, its border runs where the plates are the painting too
co=P([(2394,1296),(2560,1288),(2628,1190),(2600,1120),(2640,1030),(2880,1030),(2938,1150),(2938,1764),(2560,1764),(2560,1700),(2442,1690),(2442,1516),(2394,1506)],2.5)*np.clip((2938-X)/2.,0,1)*np.clip((1763-Y)/3.,0,1); x0,y0,x1,y1=2380,1010,2942,1768; cv2.imwrite(C+'corner.png',np.dstack([RAW,co*255])[y0:y1,x0:x1].clip(0,255).astype(np.uint8)); J['corner']=[x0,y0,x1-x0,y1-y0]; json.dump(J,open(C+'parts.json','w'))
x,y,w,h=J['wR']; a=cv2.imread(C+'wR.png',-1).astype(np.float32); al=tight(a[...,3]/255,5); xx=np.arange(x,x+w)[None]; dk=1-.45*np.clip((xx-2944)/8.,0,1); a[...,:3]=bleed(a[...,:3],al)*dk[...,None]; a[...,3]=al*255; cv2.imwrite(C+'wR_edge.png',a.clip(0,255).astype(np.uint8)); J['wR_edge']=J['wR']; json.dump(J,open(C+'parts.json','w'))
# ---- the pigeons, his own
PB=[(1558,452,1584,492),(1630,453,1664,492),(1813,378,1850,407),(1853,364,1897,402),(1933,361,1982,402),(2020,361,2070,402),(1966,416,2010,460),(1766,468,1807,509),(1890,453,1942,517),(1583,506,1627,552),(2203,350,2245,387),(2198,393,2224,430),(2290,366,2337,417),(2253,448,2314,493),(2363,400,2397,432),(2430,310,2467,364),(2486,276,2534,315),(2578,278,2614,317),(2566,338,2594,377),(2486,383,2520,414),(2576,418,2620,449),(2476,478,2507,510),(2663,478,2702,510)]
def comp():
    o=np.zeros((H,Wd,3),np.float32); o[:905]=Ba[:905]; a=Mi[...,3:]/255; o=o*(1-a)+Mi[...,:3]*a; x,y,w,h=J['dove']; a=Dv[...,3:]/255; o[y:y+h,x:x+w]=o[y:y+h,x:x+w]*(1-a)+Dv[...,:3]*a; return o
O=comp(); B={}
for i,(x0,y0,x1,y1) in enumerate(PB):
    p=7; xx,yy=np.arange(x0-p,x1+p),np.arange(y0-p,y1+p); r=RAW[yy[0]:yy[-1]+1,xx[0]:xx[-1]+1]; b=O[yy[0]:yy[-1]+1,xx[0]:xx[-1]+1]; cx,cy=(x0+x1)/2,(y0+y1)/2; e=((xx-cx)/((x1-x0)/2+3))**2; f=((yy-cy)/((y1-y0)/2+3))**2; el=np.clip((1.12-(e[None]+f[:,None]))/.2,0,1)
    d=np.abs(G(r,1.)-G(b,1.4)).max(-1); t=(d>23)*(el>.4); t=cv2.morphologyEx(t.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); t=cv2.morphologyEx(t,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(t)
    if n>1: ko=1+int(np.argmax(s[1:,4])); t=(l==ko).astype(np.uint8)
    q=np.clip(G(cv2.dilate(t,np.ones((2,2),np.uint8)).astype(np.float32),.8)*1.15,0,1); cv2.imwrite(C+f'pig8/p{i}.png',np.dstack([bleed(r,q),q*255]).clip(0,255).astype(np.uint8)); B[f'p{i}']=[int(xx[0]),int(yy[0]),len(xx),len(yy)]; rgb=(r*q[...,None]).sum((0,1))/max(1,q.sum()); B[f'p{i}']+=[int(v) for v in rgb[::-1]]
json.dump(B,open(C+'pig8/pig8.json','w')); print({k:v[4:] for k,v in B.items()})
# ---- November: two bare trees
tw=cv2.imread('research/raw/landscapes/bening_gathering_twigs.jpg').astype(np.float32)
def tree(box,sc,foot,flip,al,tint):
    """twigs = what is darker than the sky round them"""
    x0,y0,x1,y1=box; q=tw[y0:y1,x0:x1]; g=q.min(-1); bg=G(cv2.morphologyEx(g,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41))),8); a=np.clip((bg-g-13)/np.maximum(60,(bg-52)*.62),0,1); h,w=a.shape; leaf=G(np.clip((q[...,2]-q[...,0]-58)/20,0,1),2.); a*=1-np.clip(leaf*2,0,1); yy,xx=np.mgrid[0:h,0:w]; ex_=((xx-425)/(370.+30*np.sin(yy/37.)))**2+((yy-400)/(410.+26*np.sin(xx/31.)))**2; tr=np.clip((26-np.abs(xx-425-(yy-700)*.02))/8,0,1)*(yy>560); a*=np.maximum(np.clip((1.02-ex_)/.30,0,1)*np.clip((760-yy)/160.,0,1),tr); a=a[:,::-1] if flip else a; a=cv2.resize(a,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA); h,w=a.shape; X0,Y0=int(foot[0]-w/2),int(foot[1]-h); a_=np.zeros((905,Wd),np.float32); ys=max(0,Y0); a_[ys:min(905,Y0+h),X0:X0+w]=a[ys-Y0:min(905,Y0+h)-Y0]; k=(a_*al)[...,None]; Ba[:905]=Ba[:905]*(1-k)+np.array(tint,np.float32)*k
tree((3190,470,4010,1345),.60,(1258,712),True,.80,(104,94,90))
cv2.imwrite(PL+'mid.png',np.clip(Mi,0,255).astype(np.uint8)); cv2.imwrite(PL+'back.png',np.clip(Ba,0,255).astype(np.uint8))
f=[a for a in sys.argv if a.endswith('.jpg')]
if f:
    O=comp()
    for f_ in('wR_edge','corner'): x,y,w,h=J[f_]; a=cv2.imread(C+f_+'.png',-1).astype(np.float32); k=a[...,3:]/255; O[y:y+h,x:x+w]=O[y:y+h,x:x+w]*(1-k)+a[...,:3]*k
    for n,(x,y,w,h,*_) in B.items(): a=cv2.imread(C+f'pig8/{n}.png',-1).astype(np.float32); k=a[...,3:]/255; O[y:y+h,x:x+w]=O[y:y+h,x:x+w]*(1-k)+a[...,:3]*k
    cv2.imwrite(f[0],O.clip(0,255).astype(np.uint8))
