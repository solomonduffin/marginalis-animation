"""One arm, one hand, for the close shots (motley2). Run last, after bake_touch, bake_clutch, bake_eyes. Replaces bake_fist.py.
The fist is the card painter's own (Cloisters cards, CC0, the fist that holds the stick on the Fool's card): stains and background out, his brush lines kept, a wrist grown to the cuff.
The forearm is the one with a gathered cuff that the other arm has too (cut for s13), in the ochre of this sleeve. Group 'grip': foreRh, handRh; stick and compass hang in the fist."""
from bakelib import *
import json
D=C+'motley2/'; K=2; X0,Y0=14,14; W_,H_=268,232      # X0,Y0: margin round the scan; canvas in scan px
def rda(p): a=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32)/255; return a[...,2::-1].copy(),a[...,3].copy()
r,a=rda('assets/cut/fool/motley/handR.png'); h,w=a.shape; up=lambda q:cv2.resize(q,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC)
SK=np.array([.86,.70,.56],np.float32); l=lum(r); red=ss(.16,.30,r[...,0]-r[...,1])*ss(.30,.42,r[...,0]); smooth_l=blur(l,.8)
ink=ss(.665,.50,smooth_l)*(1-red*ss(.16,.30,r[...,0]-r[...,1])); ink*=ss(.3,.9,a)
def brush(canvas,pts,wd,seed,dens=1.):
    """a loaded brush: width swells and thins, edges wobble, pigment pools at the end"""
    p=np.array(pts,float); n=160; t=np.linspace(0,len(p)-1,n); q=np.stack([np.interp(t,range(len(p)),p[:,i]) for i in(0,1)],1)
    for _ in range(12): q[1:-1]=(q[:-2]+2*q[1:-1]+q[2:])/4
    R_=np.random.RandomState(seed); f=np.interp(np.linspace(0,9,n),range(10),R_.uniform(.66,1.18,10)); m=np.zeros_like(canvas)
    for i in range(n-1): cv2.line(m,tuple(int(v*16*K) for v in q[i]),tuple(int(v*16*K) for v in q[i+1]),dens,max(1,int(round(wd*K*f[i]*min(1,.45+4*min(i,n-1-i)/n)))),cv2.LINE_AA,4)
    np.maximum(canvas,m,out=canvas)
# --- everything on a larger sheet, in scan px + margin
HH,WW=H_*K,W_*K; O=lambda P:[(x+X0,y+Y0) for x,y in P]
INKM=np.zeros((HH,WW),np.float32); ik=up(ink).clip(0,1); INKM[Y0*K:Y0*K+ik.shape[0],X0*K:X0*K+ik.shape[1]]=ik
fist=O([(40,44),(44,30),(56,15),(76,5),(97,3),(110,12),(116,30),(126,43),(134,57),(141,72),(150,88),(154,104),(157,122),(157,142),(150,160),(138,172),(132,187),(117,197),(92,199),(66,198),(46,195),(33,184),(23,168),(17,148),(14,120),(14,92),(17,68),(27,53)])
wrist=O([(118,44),(150,56),(186,64),(236,62),(236,160),(190,158),(158,166),(120,186)])
sc=lambda P:[(x*K,y*K) for x,y in P]; mf=polymask(HH,WW,sc(fist),2.6); mf=ss(.42,.58,mf); mw=ss(.42,.58,polymask(HH,WW,sc(wrist),4))
hand,ha=rda('assets/cut/s13/fool13/hand_open.png'); s0=hand[108:158,68:128]; s0=s0/np.maximum(blur(s0,18),1e-3); t=np.vstack([np.hstack([s0,s0[:,::-1]]),np.hstack([s0[::-1],s0[::-1,::-1]])]); t=np.tile(t,(6,6,1)); t=np.clip(up(t)[:HH,:WW],.90,1.10)      # the grain of the other hand
yy,xx=np.mgrid[0:HH,0:WW].astype(np.float32); d=cv2.distanceTransform((np.maximum(mf,mw)>.5).astype(np.uint8),cv2.DIST_L2,5)
wash=1-.16*ss(26,4,d)-.10*(noise(HH,WW,80,3,3)-.35); skin=SK*t*wash[...,None]; blush=(noise(HH,WW,60,8,2)*ss(118*K,150*K,xx)*mf)[...,None]; skin=skin*(1-.35*blush)+skin*np.array([1.12,.80,.72])*.35*blush
INKM*=mf*ss(3,9,d); INKM[(162+Y0)*K:(188+Y0)*K,(78+X0)*K:(104+X0)*K]=0; IN=np.zeros((HH,WW),np.float32); brush(IN,O([(45,48),(47,32),(57,19),(77,9),(97,7),(107,16),(111,30),(125,44),(135,59),(141,74),(151,91),(154,107),(155,123)]),5.2,3); brush(IN,O([(156,120),(154,142),(147,160),(136,171),(130,186),(115,194)]),5.6,6); brush(IN,O([(48,193),(66,196),(92,196),(116,194)]),5.,7); brush(IN,O([(46,42),(26,56),(18,76),(17,104),(19,134),(25,164),(35,184),(50,194)]),5.6,12)
# his own lines, traced once more where the scan is stained
for i,(P_,w_) in enumerate([([(47,78),(42,68),(46,54),(60,46),(75,38),(88,34),(102,36),(115,42),(124,52),(127,62)],5.6),([(47,78),(60,78),(72,72),(84,62),(98,58),(110,64),(124,70),(134,78),(140,88)],6),([(60,80),(46,88),(44,98),(52,104),(62,103),(68,98),(82,98),(100,100),(110,106),(122,112),(140,114),(150,119)],6),([(58,114),(50,124),(48,133),(56,139),(75,138),(95,141),(112,145),(132,147)],6),([(48,178),(44,169),(50,160),(60,152),(85,148),(108,150),(115,162),(121,174),(122,186)],5.6),([(40,130),(30,132),(22,126)],4.)]): brush(IN,O(P_),w_,20+i)
fi=np.maximum(INKM,IN*mf); WI=np.zeros((HH,WW),np.float32); brush(WI,O([(128,50),(152,59),(186,67),(236,66)]),5.2,8); brush(WI,O([(136,176),(160,163),(190,155),(236,157)]),5.6,9); brush(WI,O([(162,92),(174,112),(170,134)]),3.4,10,.7); WI*=mw
pig=np.array([.40,.265,.20],np.float32)*(.80+.42*noise(HH,WW,7,31,2)+.16*(noise(HH,WW,40,33,2)-.5))[...,None]; pig=np.clip(pig*t,0,1)
def lay(k): k=np.clip(k*(.80+.34*noise(HH,WW,5,17,2)),0,.94)[...,None]; return skin*(1-k)+pig*k
cw,cf=lay(WI),lay(fi); sh=blur(mf,7)*(1-mf)*.42; cw=cw*(1-sh[...,None]); rgb=cw*(1-mf[...,None])+cf*mf[...,None]; al=np.maximum(mw,mf)
e=cv2.distanceTransform((al<.5).astype(np.uint8),cv2.DIST_L2,5); rim=ss(4.2*K,2.6*K,e+(noise(HH,WW,30,40,2)-.5)*4); rim[:,231*K+X0*0:]*=0; V=np.array([.80,.72,.55],np.float32)*(.9+.2*noise(HH,WW,12,41,2))[...,None]; rgb=rgb*al[...,None]+V*(1-al[...,None]); al=np.maximum(al,rim)
# turn: the wrist points up the arm. scan x to the elbow
rgb=cv2.rotate(rgb,cv2.ROTATE_90_COUNTERCLOCKWISE); al=cv2.rotate(al,cv2.ROTATE_90_COUNTERCLOCKWISE); T=lambda x,y:[float((y+Y0)*K),float((W_-1-(x+X0))*K)]; wr(D+'handRh.png',rgb,al); GRIP,WR=T(86,104),T(216,112); print('grip',GRIP,'wrist',WR)
# --- the forearm in the ochre of the sleeve, a band of rope at the wrist instead of the smudge
r,a=rda('assets/cut/s13/fool13/foreR.png'); ar,aa=rda(D+'armR.png'); m0=ar[aa>.98].reshape(-1,3); m0=np.median(m0,0); m1=np.median(r[a>.98].reshape(-1,3),0); r=np.clip(r*(m0/m1)**.85,0,1); print('ochre',m0,m1); wr(D+'foreRh.png',r,a)
# a second one, foreshortened: the lower 62 percent with a new round elbow
h,w=a.shape; cut=190; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); cap=ss(92,84,np.hypot((xx-98),np.minimum(0,yy-cut-60)*1.35)); rs,as_=r[cut-20:],(a*np.where(yy<cut+60,cap,1))[cut-20:]; wr(D+'foreRs.png',rs,as_)
# the upper sleeve ends in a round elbow, not in a torn corner
for f in('armR','armR_pull'):
    src=D+f+'_long.png'
    if not os.path.exists(src): cv2.imwrite(src,cv2.imread(D+f+'.png',cv2.IMREAD_UNCHANGED))
    c,q=rda(src); hh,ww=q.shape; Y,X=np.mgrid[0:hh,0:ww].astype(np.float32); ax=np.array([319-212,503-201.]); ax/=np.hypot(*ax); u=(X-319)*ax[0]+(Y-503)*ax[1]; dd=np.hypot(X-319,Y-503)+(noise(hh,ww,40,6,2)-.5)*5; v=np.abs(-(X-319)*ax[1]+(Y-503)*ax[0]); lim=78+42*ss(0,-190,u)+(noise(hh,ww,60,9,2)-.5)*8; k=np.where(u>0,ss(80,77,dd),np.where(u>-190,ss(lim+2,lim-2,v),1.)); ln=ss(5.,2.,np.abs(dd-73))*(u>0)*.75; c=c*(1-ln[...,None])+np.array([.36,.24,.16])*ln[...,None]; wr(D+f+'.png',c,q*k)
J=json.load(open(D+'rig.json')); PT=J['parts']
for k in('foreRh','foreRs','handRh','handRs'): PT.pop(k,None)
for g,cy,f,y1 in(('grip',54.,'foreRh.png',488.),('gripS',74.,'foreRs.png',488.-cut+20)): n='foreR'+('h' if g=='grip' else 's'); PT[n]=dict(img=f,pivot=[98.,cy],z=12.5,parent='armR',at=[319.,503.],scale=1.,grp=g); PT[n.replace('fore','hand')]=dict(img='handRh.png',pivot=WR,z=12,parent=n,at=[98.,y1],scale=.5,grp=g)
for g in('grip','gripS'): J['hides'][g]=['foreR','handR','tasB']
json.dump(J,open(D+'rig.json','w'),indent=1)
# the same rig once more for each kind of forearm, so that stick and compass sit in this fist
import copy
for g,n in(('grip','motley2g'),('gripS','motley2s')):
    Q=copy.deepcopy(J); os.makedirs(C+n,exist_ok=True); hn='handR'+('h' if g=='grip' else 's')
    for k,v in Q['parts'].items():
        fx=lambda p:p if p.startswith('../') else '../motley2/'+p
        v['img']=fx(v['img']); 
        if 'faces' in v: v['faces']={a_:fx(b_) for a_,b_ in v['faces'].items()}
    for k in('m_stick','h_compass'): v=Q['parts'][k]; v['parent']=hn; v['at']=GRIP; v['scale']=v.get('scale',1.)*2; v['rest']=v.get('rest',0)
    json.dump(Q,open(C+n+'/rig.json','w'),indent=1)
if len(sys.argv)>1:
    b=np.full((620,1150,3),.28,np.float32); x=10
    for p,s in((D+'handRh.png',1.),(D+'foreRh.png',1.),(D+'foreRs.png',1.),(D+'hand_open.png',1.)):
        c,q=rda(p); c=cv2.resize(c,None,fx=s,fy=s); q=cv2.resize(q,None,fx=s,fy=s); g=b[40:40+c.shape[0],x:x+c.shape[1]]; q=q[:g.shape[0],:g.shape[1],None]; g[:]=g*(1-q)+c[:g.shape[0],:g.shape[1]]*q; x+=c.shape[1]+14
    cv2.imwrite(sys.argv[1],(b[...,::-1]*255).clip(0,255).astype(np.uint8))
