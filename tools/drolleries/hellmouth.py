"""THE HELLMOUTH on chicken legs. Mouth, flames and passengers: Barlaam und Josaphat, workshop of Diebold Lauber, 1469 (Getty Ms. Ludwig XV 9). Legs: Chanticleer from Walters W.102."""
from lib import *
from w102 import eyeD,main
X0,Y0,X1,Y1=2190,3170,4275,6200; s=.62; SRC='research/raw/heavenhell/getty_barlaam_hellmouth.jpg'
im=Image.open(SRC).convert('RGB').crop((X0,Y0,X1,Y1)); w,h=round((X1-X0)*s),round((Y1-Y0)*s); c=np.asarray(im.resize((w,h),Image.LANCZOS)).astype(np.float32); sh=(h,w)
med=np.median(c[20:200,200:600].reshape(-1,3),0); g=PAGE/med; c=np.clip(c*(g.mean()*(g/g.mean())**.5),0,255); PC=np.median(c[20:200,200:600].reshape(-1,3),0)
P=lambda p:[((x-X0)*s,(y-Y0)*s) for x,y in p]; Q=lambda x,y:((x-X0)*s,(y-Y0)*s); pm=lambda p:polym(sh,P(p)); sp_=lambda p,n=10:polym(sh,smoothpoly(P(p),n))
r=np.random.RandomState(4); n1=cv2.GaussianBlur(r.normal(0,1,sh).astype(np.float32),(0,0),1.1); n1/=n1.std(); n2=cv2.GaussianBlur(r.normal(0,1,sh).astype(np.float32),(0,0),9); n2/=n2.std(); page=PC+(n1*3+n2*3)[...,None]
def fin(rgb,m,e=7): M=dil(m,e); k=m[...,None]; return rgb*k+page*(1-k),M
INK=(58,42,32); LINE=lambda pts,wd,seed=1,al=235:vector(w,h,lambda q:stroke(q,[Q(*p) for p in pts],wd,INK,al,.7),1,seed,.4)
lab=cv2.cvtColor(np.clip(c,0,255).astype(np.uint8),cv2.COLOR_RGB2LAB).astype(np.float32)
rig=Rig('hellmouth')
gr=cv2.GaussianBlur(cv2.dilate((((lab[...,1]<122)|((c[...,1]>c[...,0]*1.0)&(lab[...,1]<126)))).astype(np.uint8),np.ones((9,9),np.uint8)).astype(np.float32),(0,0),2)*(np.mgrid[0:h,0:w][0]>(4300-Y0)*s); c=c*(1-gr[...,None])+(np.array([222,176,104],np.float32)+(n1*5+n2*5)[...,None])*gr[...,None]
# ---------- the bowl of the lower jaw, its front lip raised so the passengers sit decently inside
RIM=[(2612,4245),(2640,4420),(2710,4545),(2850,4630),(3030,4660),(3220,4640),(3390,4570),(3500,4470),(3545,4400)]
OUT=[(2612,4240),(2540,4262),(2440,4335),(2362,4440),(2335,4600),(2352,4850),(2420,5130),(2560,5290),(2720,5388),(2900,5462),(3100,5500),(3400,5470),(3690,5345),(3890,5160),(3985,5085),(3880,5055),(3730,4965),(3625,4830),(3575,4650),(3550,4400)]
jaw=np.minimum(polym(sh,P(OUT[:-1]+RIM[::-1])),1)
old=pm([(2612,4240),(2618,4600),(2660,4790),(2760,4950),(2900,5045),(3080,5085),(3270,5060),(3400,5000),(3500,4880),(3560,4700),(3570,4380),(3300,4200),(2700,4100)])
old=cv2.dilate(old,np.ones((31,31))); redj=((lab[...,1]>143)&(lab[...,0]<205)).astype(np.uint8); redj=cv2.dilate(redj,np.ones((27,27),np.uint8)).astype(np.float32)*pm(OUT)*(1-old); c0=c.copy(); c=lama(np.clip(c,0,255).astype(np.uint8),redj,'hmr').astype(np.float32)
hf=c0-cv2.GaussianBlur(c0,(0,0),14); hf=np.roll(hf,(-int(560*s),int(60*s)),(0,1)); yy=np.mgrid[0:h,0:w][0]; tf=np.array([236,216,158],np.float32)-np.clip((n2*7),-6,14)[...,None]*np.array([.4,.9,1.5],np.float32)+np.clip(hf,-14,14)*.6+(n1*3)[...,None]
k=cv2.GaussianBlur(old,(0,0),14)[...,None]; J=c*(1-k)+tf*k; shade=np.clip(1-cv2.distanceTransform((polym(sh,P(OUT[:-1]+RIM[::-1]))>.5).astype(np.uint8),cv2.DIST_L2,5)/60,0,1)[...,None]; J=J*(1-.10*shade)
for pts,wd,sd in((RIM,10,1),([(x+4,y+62) for x,y in RIM[1:-1]],7,2),(OUT[:15],9,3),([(3985,5085),(3880,5055),(3730,4965),(3625,4830),(3578,4660),(3552,4420)],8,4)): J=over(J,*LINE(pts,wd,sd))
# a row of small teeth on the lip
def teeth(q):
    R=spl(P(RIM),12); n=len(R)
    for i in range(16,n-18,13):
        a,b=R[i],R[min(n-1,i+10)]; t=(a+b)/2+np.array([0,-30 if i%2 else -40]); fill(q,[tuple(a),tuple(a*.35+t*.65+[-1,0]),tuple(t),tuple(b*.35+t*.65),tuple(b)],(240,230,205)); stroke(q,[tuple(a+[0,3]),tuple(a*.3+t*.7),tuple(t),tuple(b*.3+t*.7),tuple(b+[0,3])],5.5,INK,235,.8)
tr,ta=vector(w,h,teeth,1,7,.3); J=over(J,tr,ta); jm=np.maximum(jaw,ta*(ta>.4)); JR,JM=fin(J,jm)
# ---------- upper jaw with snout, eye and ear
HEAD=[(3368,3900),(3405,3780),(3470,3640),(3525,3570),(3512,3520),(3580,3445),(3690,3412),(3800,3440),(3872,3530),(3890,3615),(3965,3650),(4018,3745),(4062,3768),(4140,3815),(4196,3910),(4190,4040),(4255,4100),(4266,4300),(4266,4900),(4262,5160),(4200,5262),(4080,5250),(4010,5190),(3960,5180),(3800,5250),(3600,5200),(3500,5000),(3500,4500),(3505,4120),(3440,4110),(3420,3960)]
flR=pm([(3330,3740),(3420,3640),(3500,3760),(3512,4150),(3425,4130),(3400,3900)]); lick=np.maximum(pm([(3500,4560),(3500,4420),(3660,4330),(3700,4190),(3760,4220),(3740,4400),(3600,4560)]),pm([(3340,4800),(3560,4800),(3700,4850),(3880,4850),(3880,4920),(3700,4960),(3340,4950)])); H=lama(np.clip(c,0,255).astype(np.uint8),np.maximum(flR,lick),'hmh').astype(np.float32)
hs=polym(sh,smoothpoly(P(HEAD),6)); H=over(H,*LINE([(3372,3900),(3408,3780),(3470,3645),(3525,3572)],8,5)); H=over(H,*LINE([(3505,4110),(3498,4400),(3510,4700)],8,6)); H=over(H,*LINE([(4258,4100),(4264,4400),(4264,4900),(4258,5160),(4195,5258),(4080,5246)],8,8,200))
# upper teeth along the inner edge of the snout
def teeth2(q):
    R=spl(P([(3395,3960),(3440,4110),(3500,4200),(3498,4400),(3506,4600)]),14); n=len(R)
    for i in range(8,n-8,11):
        a,b=R[i],R[min(n-1,i+8)]; t=(a+b)/2+np.array([-34 if i%2 else -26,3]); fill(q,[tuple(a),tuple(t),tuple(b)],(240,230,205)); stroke(q,[tuple(a),tuple(a*.3+t*.7),tuple(t),tuple(b*.3+t*.7),tuple(b)],5,INK,235,.8)
ur,ua=vector(w,h,teeth2,1,9,.3); H=over(H,ur,ua); hm=np.maximum(hs,ua*(ua>.4)); HR,HM=fin(H,hm)
# ---------- flames
red=((lab[...,1]>146)&(lab[...,0]<215)).astype(np.uint8); red=cv2.morphologyEx(red,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))); reg=pm([(2190,3170),(3540,3170),(3540,4900),(2790,4900),(2790,4560),(2500,4300),(2190,4000)])
fl=main(cv2.GaussianBlur((cv2.dilate(red,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)))*reg).astype(np.float32),(0,0),1.5),4,None,1); fl=(fl>.5).astype(np.float32); fl=cv2.GaussianBlur(fl,(0,0),1); hole=pm([(2590,4240),(2700,4230),(2800,4260),(2840,4200),(2860,4040),(2960,4030),(2990,4280),(3090,4300),(3140,4210),(3250,4170),(3380,4230),(3390,4400),(3450,4550),(3450,4900),(2590,4900)]); fbig=np.maximum(fl,hole); FF=lama(np.clip(np.where(hole[...,None]>.5,np.array([134,34,22],np.float32)+(n1*5)[...,None]+np.clip(n2,-2,2)[...,None]*np.array([22,9,6],np.float32),c),0,255).astype(np.uint8),hole*0+cv2.morphologyEx((hole>.5).astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((25,25),np.uint8)).astype(np.float32),'hmf').astype(np.float32); deep=c[int((3700-Y0)*s):int((3960-Y0)*s),int((3230-X0)*s):int((3380-X0)*s)]
FR,FM=fin(FF,fbig)
# ---------- passengers
def sam(box,pos,neg,nm):
    q=call('cut',dict(src=SRC,box=box,pos=pos,neg=neg,out=T+nm+'.png',border=0,keep=1)); a=np.asarray(Image.open(T+nm+'.png'))[...,3]; ox,oy=q['origin']; F=np.zeros((Y1-Y0,X1-X0),np.uint8); y,x=oy-Y0,ox-X0; yy,xx=max(0,y),max(0,x); a=a[yy-y:,xx-x:]; a=a[:F.shape[0]-yy,:F.shape[1]-xx]; F[yy:yy+a.shape[0],xx:xx+a.shape[1]]=a; return cv2.resize(F,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
top=pm([(2000,3000),(4300,3000),(4300,4790),(2000,4790)])
WO=np.maximum(sam([2590,4255,2815,4800],[[2690,4400],[2790,4400],[2690,4560]],[[2860,4400],[2600,4700]],'hw'),pm([(2608,4330),(2640,4275),(2720,4262),(2790,4320),(2806,4420),(2770,4500),(2715,4540),(2730,4790),(2620,4790),(2640,4560),(2606,4450)]))*top
DE=np.maximum(sam([2660,4030,3140,5000],[[2900,4400],[2900,4700],[2960,4120]],[[3200,4400],[2700,4400]],'hd'),0)*top
MA=np.maximum(sam([3130,4180,3470,5000],[[3240,4350],[3300,4600],[3380,4300]],[[3000,4500],[3480,4400]],'hm'),0)*top
rig.add('body',JR,JM,Q(3100,5480),z=5); rig.add('head',HR,HM,Q(3760,4930),'body',z=4); rig.add('flames',FR,FM,Q(3080,4800),'body',z=1)
for nm,m,pv,z in(('manR',MA,(3300,4800),2.2),('woman',WO,(2690,4800),2.3),('demon',DE,(2900,4860),2.6)): R_,M_=fin(c,main(m,3)); rig.add(nm,R_,M_,Q(*pv),'body',z=z); dx,dy=dict(woman=(46,-62),demon=(0,-20),manR=(0,-14))[nm]; x_,y_=Q(*pv); rig.p[nm]['_p']=(x_+dx*s,y_+dy*s)
e=Q(3893,4118); rad=62*s; hole=np.zeros(sh,np.float32); cv2.ellipse(hole,(e,(rad*4.1,rad*3.3),12),1.,-1); ln=lama(np.clip(H,0,255).astype(np.uint8),hole,'hme').astype(np.float32); soft=cv2.GaussianBlur(hole,(0,0),4); fs={}
for i,k_ in enumerate(('shock','blink','happy','angry','smug','sad','us')): rg,al=vector(w,h,lambda q:eyeD(q,*e,rad*1.25,rad*.95,k_,10,-1,(44,32,26),(226,186,120)),1,i+3,.2); fs[k_]=(ln*(1-al[...,None])+rg*al[...,None],np.maximum(soft,al))
rig.add('eye',H,(hole>.5)*.02,e,'head',z=4.2,faces=fs,fx=dict(shadow=0,rim=0))
# ---------- chicken legs
from w102 import load,SPEC,pagefill
import w102
cc,ca=load('cock'); q=.98
def leg(poly,piv,at,name,z,dark=1.,rot=0,flip=True):
    m=polym(ca.shape,poly)*ca; m=main(m); pg=cc*np.array([1.,.86,.62],np.float32)*dark; k_=m[...,None]; A=np.dstack([pg*k_+(w102.PC*.98)*(1-k_),dil(m,6)*255]); sx=-q if flip else q; ax,ay=Q(*at); Mx=np.array([[sx,0,ax-sx*piv[0]],[0,q*1.12,ay-q*1.12*piv[1]]],np.float32); pre=A.copy(); pre[...,:3]*=pre[...,3:]/255; W=cv2.warpAffine(pre,Mx,(w,h),flags=cv2.INTER_AREA if q<1 else cv2.INTER_CUBIC); al=W[...,3]/255; rgb=W[...,:3]/np.maximum(al,1e-3)[...,None]; rig.add(name,rgb,np.clip(al,0,1),Q(*at),'body',z=z)
L1=dict(poly=SPEC['cock']['parts']['legL']['poly'],piv=(640,655)); L2=dict(poly=SPEC['cock']['parts']['legR']['poly'],piv=(762,632))
leg(**L1,at=(2790,5385),name='legL',z=3.4); leg(**L1,at=(3450,5400),name='legR',z=3.3); leg(**L2,at=(3000,5400),name='legL2',z=.5,dark=.80); leg(**L2,at=(3640,5300),name='legR2',z=.4,dark=.80)
rig.save((Q(3150,0)[0],Q(0,5385)[1]+(1045-655)*q*1.12),(5385-3200)*s+(1045-655)*q*1.12)
