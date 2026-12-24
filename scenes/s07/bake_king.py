"""The Fool as emperor: the red robe without its empty sleeves, and two real red sleeves with ermine cuffs that bend. Own rig in assets/cut/s07/king/ (shared pictures are only pointed to)."""
import sys,os,json; sys.path.insert(0,'scenes/s07'); from lib import *
from PIL import Image
K_='assets/cut/s07/king/'; os.makedirs(K_,exist_ok=True); D='assets/cut/fool/motley/'
robe=rgba(D+'robe.png'); H,W=robe.shape[:2]
CREAM=np.array([.90,.82,.68],np.float32); INK=np.array([.20,.10,.10],np.float32)
def curve(pts,n=24,closed=True):
    """smooth line through the points"""
    P=np.array(pts,np.float32); m=len(P); out=[]
    for i in range(m if closed else m-1):
        a,b,c,d=(P[(i-1)%m],P[i],P[(i+1)%m],P[(i+2)%m]) if closed else (P[max(i-1,0)],P[i],P[i+1],P[min(i+2,m-1)])
        for u in np.linspace(0,1,n,endpoint=False): out.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    return np.array(out)
# ---- the body of the robe: the sleeves go, the shoulders stay round
def body():
    a=robe[...,3].copy(); rgb=robe[...,:3].copy(); keep=np.zeros((H,W),np.uint8)
    L=[(170,330),(172,400),(166,500),(158,640),(150,800),(146,1000),(150,1250),(190,1560),(200,1760)]; R=[(925,235),(900,300),(858,372),(832,450),(815,560),(800,660),(790,740),(815,860),(850,1000),(868,1100),(862,1300),(868,1500),(900,1600),(960,1760)]
    pl=np.concatenate([curve(L,closed=False),[(0,1800),(0,H),(W,H),(W,1800)],curve(R,closed=False)[::-1],[(960,200),(960,0),(0,0),(0,330)]]); cv2.fillPoly(keep,[np.round(pl).astype(np.int32)],255); k=blur(keep.astype(np.float32)/255,1.)
    # new cut edges get the same ink line and cream rim as the rest
    d=cv2.distanceTransform((keep>127).astype(np.uint8),cv2.DIST_L2,5); near_=np.zeros((H,W),np.float32); stroke(near_,curve(L,closed=False),30); stroke(near_,curve(R,closed=False),30); near_=blur(near_,3)
    rim=near_*(1-ss(7,9,d)); ink=near_*ss(6,9,d)*(1-ss(13,17,d)); sh=near_*(1-ss(10,60,d))*.35; rgb*=(1-sh)[...,None]; over(rgb,INK,ink*.85); over(rgb,CREAM,rim); return rgb,a*k
# ---- cloth: straight folds of the lower robe, laid along a sleeve
CL=robe[560:1240,300:640,:3]
def sleeve(name,w,h,sil,cuff=None,light=1.,open_top=True,seed=1):
    """sil: outline as points; the cloth runs down the arm. cuff=(y0,y1): ermine"""
    c=cv2.resize(CL,(w,int(CL.shape[0]*w/CL.shape[1]*1.0)),interpolation=cv2.INTER_CUBIC); 
    while c.shape[0]<h: c=np.concatenate([c,c[::-1]],0)
    c=c[:h].copy()*light; m=np.zeros((h,w),np.uint8); q=curve(sil); cv2.fillPoly(m,[np.round(q*8).astype(np.int32)],255,cv2.LINE_AA,3); d=cv2.distanceTransform((m>127).astype(np.uint8),cv2.DIST_L2,5)
    yy,xx=np.mgrid[:h,:w].astype(np.float32); u=(xx-w*.5)/(w*.5); c*=(1.06-.42*ss(.25,1.,u)-.16*ss(-.45,-1.,u))[...,None]
    r=np.random.RandomState(seed); f=np.zeros((h,w),np.float32)
    for x0,y0,x1,y1 in ((.30,.18,.42,.55),(.62,.30,.55,.72),(.72,.12,.70,.40),(.26,.55,.33,.80)): stroke(f,[(x0*w,y0*h),((x0+x1)/2*w+r.randn()*7,(y0+y1)/2*h),(x1*w,y1*h)],7,seed+int(x0*100),1.5)
    over(c,INK,blur(f,1.2)*.55)
    ink=ss(6,9,d)*(1-ss(13,17,d)); rim=1-ss(6,8.5,d)
    if cuff:
        y0,y1=cuff; g=np.array([.93,.88,.78],np.float32)*(.93+.10*fbm(h,w,26,seed+3)[...,None]); e=ss(y0-2,y0+2,yy+7*np.sin(xx*.05+seed)); c=c*(1-e[...,None])+g*e[...,None]*(1.02-.25*ss(.3,1.,u))[...,None]; t=np.zeros((h,w),np.float32)
        for i in range(9): x=w*(.16+.085*i)+r.randn()*4; y=y0+(y1-y0)*(.32 if i%2 else .62)+r.randn()*4; cv2.ellipse(t,(int(x),int(y)),(6,12),int(r.randn()*14),0,360,1.,-1,cv2.LINE_AA); cv2.line(t,(int(x),int(y)),(int(x+r.randn()*3),int(y+19)),1.,3,cv2.LINE_AA)
        over(c,INK*.7,blur(t,.9)*.92); z=np.zeros((h,w),np.float32); xs=np.linspace(0,w,20); stroke(z,[(x,y0-7*math.sin(x*.05+seed)) for x in xs],8,seed,1.); over(c,INK,blur(z,.8)*.85)
    # the round end at a joint has no line, so that the cloth runs on
    top=ss(h*.10,h*.26,yy) if open_top else np.ones((h,w),np.float32); bot=np.ones((h,w),np.float32) if cuff else 1-ss(h*.72,h*.86,yy)
    k=top*bot; over(c,INK,ink*k*.9); over(c,CREAM,rim*k); a=m.astype(np.float32)/255; a=np.where((rim>.5)&(k<.5),a*0,a) if False else a
    if name=='up': inner=(1-ss(-.35,.0,u))*(1-ss(190,300,yy)); a=a*(1-inner*(1-ss(4,62,d)))     # on the side of the body the shoulder melts into the robe
    wr(K_+name+'.png',c,blur(a,.6))
rgb,a=body(); wr(K_+'robe.png',rgb,a)
# upper arm: shoulder ball at (130,130), elbow at (130,520). forearm: elbow (125,115), wrist (125,470), cuff wide
sleeve('up',260,640,[(130,8),(205,30),(250,110),(246,230),(236,400),(232,520),(200,605),(130,630),(62,605),(30,520),(24,400),(14,230),(10,110),(55,30)],seed=3)
sleeve('fore',300,560,[(150,8),(215,25),(252,95),(254,200),(264,330),(286,440),(294,520),(230,545),(150,552),(70,545),(6,520),(14,440),(36,330),(46,200),(48,95),(85,25)],cuff=(430,552),seed=8)
for n in('up','fore'):
    b=cv2.imread(K_+n+'.png',-1); cv2.imwrite(K_+n+'L.png',b[:,::-1],[cv2.IMWRITE_PNG_COMPRESSION,3])
# fist: the hand of the rig, its corners made round
hd=cv2.imread(D+'handR.png',-1); h,w=hd.shape[:2]; hd=cv2.resize(hd,(w*2,h*2),interpolation=cv2.INTER_CUBIC); m=np.zeros((h*2,w*2),np.uint8); cv2.fillPoly(m,[np.round(curve([(150,14),(236,40),(290,130),(300,250),(278,340),(222,396),(120,398),(52,350),(26,260),(32,130),(74,40)])).astype(np.int32)],255); f=blur(m.astype(np.float32)/255,1.5); d=cv2.distanceTransform((m>127).astype(np.uint8),cv2.DIST_L2,5); hh=hd.astype(np.float32)/255; rr=(1-ss(5,8,d))[...,None]; hh[...,:3]=hh[...,:3]*(1-rr)+CREAM[::-1]*rr; hh[...,3]=f
cv2.imwrite(K_+'fist.png',np.clip(hh*255+.5,0,255).astype(np.uint8)); cv2.imwrite(K_+'fistL.png',np.clip(hh[:,::-1]*255+.5,0,255).astype(np.uint8))
# ---- the rig
r=json.load(open(D+'rig.json',encoding='utf-8')); r['hides']=dict(robe=['hips']); P=r['parts']; pre='../../fool/motley/'
for k in list(P):
    if k in('foreLo','foreRo','tasA','tasB','legL','legR','shinL','shinR','tasC','tasD') or P[k].get('grp') in('marotte','compass'): del P[k]; continue
    P[k]['img']=pre+P[k]['img']; 
    if 'faces' in P[k]: P[k]['faces']={a_:pre+b_ for a_,b_ in P[k]['faces'].items()}
P['robe']['img']='robe.png'
P['armR']=dict(img='up.png',pivot=[130,130],z=7.6,parent='torso',at=[598,262],scale=1.); P['foreR']=dict(img='fore.png',pivot=[150,95],z=7.8,parent='armR',at=[130,530],scale=1.); P['handR']=dict(img='fist.png',pivot=[160,120],z=12,parent='foreR',at=[150,560],scale=.62)
P['armL']=dict(img='upL.png',pivot=[130,130],z=7.6,parent='torso',at=[-6,318],scale=1.); P['foreL']=dict(img='foreL.png',pivot=[150,95],z=7.8,parent='armL',at=[130,530],scale=1.); P['handL']=dict(img='fistL.png',pivot=[160,120],z=12,parent='foreL',at=[150,560],scale=.62)
json.dump(r,open(K_+'rig.json','w',encoding='utf-8')); print(list(P))
# ---- the open hand: by the same card painter (cloisters_king_nooses, CC0), cut for scene 13
import shutil; shutil.copy('assets/cut/s13/fool13/hand_open.png',K_+'open.png'); P['openR']=dict(img='open.png',pivot=[48,238],z=7.7,parent='foreR',at=[150,520],scale=.86,rest=125,grp='open')
P['armL']['at']=[-22,262]; json.dump(r,open(K_+'rig.json','w',encoding='utf-8'))
