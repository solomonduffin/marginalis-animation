"""stage ground, river, framing tree"""
from bakelib import *
L='research/raw/landscapes/'; Q='research/raw/people/'; P='assets/plates/s02/'; SP=sys.argv[1]; O=[]
def out(n,a,m=None,s=1.): save(P+n+'.png',a,m,s); O.append(P+n+'.png')
rs=np.random.RandomState(11)
def wob(n,step,amp,seed): r=np.random.RandomState(seed); return cv2.resize(r.normal(0,1,(1,n//step+3)).astype(np.float32),(n,1),interpolation=cv2.INTER_CUBIC)[0]*amp
# meadow, warm spring green
W=6000; g=quilt(L+'spinola_jul_mowing.jpg',[(2965,3425),(2115,2330),(3010,3380),(2975,3330)],4640,5432,W,100,1.,5,mirror=False)
r=cv2.GaussianBlur(g[...,:3].mean(1,keepdims=True),(1,0),sigmaX=1,sigmaY=60); r2=cv2.GaussianBlur(g[...,:3].mean(1,keepdims=True),(1,0),sigmaX=1,sigmaY=6); g[...,:3]=np.clip(g[...,:3]-(r2-r)*.8,0,255)   # soften the horizontal bands
g=grade(g,(1.36,1.07,.80),.86,1.08,10); n=cv2.resize(rs.normal(0,1,(5,40)).astype(np.float32),(W,g.shape[0]),interpolation=cv2.INTER_CUBIC); g[...,:3]*=(1+n*.05)[...,None]
top=46+wob(W,300,14,5)+wob(W,45,3.5,6)+wob(W,14,2.2,7); y=np.arange(g.shape[0])[:,None]; m=np.clip((y-top[None])/2.5,0,1)
lip=np.clip(1-(y-top[None]-2)/9,0,1)*(m>0); g[...,:3]=g[...,:3]*(1-lip[...,None]*.28)+np.array([232,226,120])*lip[...,None]*.28
f=ramp(g.shape[0],380,790)[:,None,None]; g[...,:3]*=1-.34*f; out('meadow',g,m,.9)
# ploughed field: ragged right end, soft top
Fs='assets/plates/s02/field_p.jpg'; h,w=640,2500; F=np.zeros((h,w,4),np.float32); F[...,3]=255; H1=150; k=0; y0=0
rows=[]
while y0<h-30:
    z=quilt(Fs,[(1840,2330),(1860,2200),(1500,1780)],742,742+H1-14,w,110,1.,20+k); z=z[:,::-1] if k%2 else z; z=cv2.resize(z,(w,int(z.shape[0]*(.75+.16*k))),interpolation=cv2.INTER_CUBIC); hh=min(z.shape[0],h-y0); t=np.clip(np.arange(hh)/26,0,1)[:,None,None] if k else np.ones((hh,1,1)); F[y0:y0+hh,:,:3]=F[y0:y0+hh,:,:3]*(1-t)+z[:hh,:,:3]*t; y0+=hh-26; k+=1
m0=cv2.GaussianBlur(F[...,:3],(0,0),60); F[...,:3]=F[...,:3]-m0*.7+m0.mean((0,1))*.7; F=grade(F,(1.17,.99,.82),1.1,1.35,2); cl=cv2.resize(rs.normal(0,1,(7,24)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); F[...,:3]*=(1+cl*.05)[...,None]
yy,xx=np.mgrid[0:h,0:w].astype(np.float32); edge=w-190-.30*(h-yy)+wob(h,60,26,8)[:,None]+wob(h,12,7,9)[:,None]; m=np.clip((edge-xx)/14,0,1)*np.clip((yy-20)/110,0,1); out('field',F,m,.8)
# river
Wt=quilt(L+'lathem_christopher_river.jpg',[(690,1290),(1100,1800),(1500,2290)],3960,4205,4200,130,1.,3); Wt=grade(Wt,(.98,1.03,1.06),1.05,1.10,14); yy=np.arange(Wt.shape[0])[:,None]; out('water',Wt,np.repeat(np.clip(yy/40,0,1)*np.clip((Wt.shape[0]-yy)/30,0,1),Wt.shape[1],1).astype(np.float32))
Wf=grade(Wt,(1.16,1.10,1.06),.85,.75,26); out('water_far',cv2.resize(Wf,None,fx=1,fy=.55,interpolation=cv2.INTER_AREA))
# the leafy tree that frames the lens (Bening)
b=(505,605,2120,4060); a=src(L+'bening_flight_egypt.jpg',b); k=skykey(a,2,16)*np.clip((190-cv2.GaussianBlur(a[...,:3]@np.array([.299,.587,.114],np.float32),(0,0),1.2))/22,0,1); m=k*poly(a.shape,[[505,605],[2120,605],[2120,790],[1980,900],[1700,960],[1500,960],[1300,920],[1120,1100],[1080,1210],[900,1180],[700,1300],[505,1300]],3,b[:2]); t=poly(a.shape,[[600,605],[830,605],[790,1200],[800,1260],[815,2200],[830,3300],[850,3500],[950,3700],[1080,3860],[1120,4060],[505,4060],[505,3850],[640,3700],[700,3500],[715,2600],[712,1260],[690,1100]],2,b[:2]); m=specks(np.maximum(m,t),60); a=defringe(a,m); out('frametree',a,m,.8)
look(SP+'/k4.jpg',*O,H=620)
