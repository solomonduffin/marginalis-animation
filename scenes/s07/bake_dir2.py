"""Round of 23:38: two gripping hands with thumb and wrist, a lap that belongs to the body, a hedge end of leaves.
The hand: cloisters_king_tethers (CC0), the king's own hand round his sceptre, by the painter of the Fool."""
import sys; sys.path.insert(0,'scenes/s07'); from lib import *
from PIL import Image
K_='assets/cut/s07/king/'
def curve(pts,n=20):
    P=np.array(pts,np.float32); m=len(P); out=[]
    for i in range(m):
        a,b,c,d=P[(i-1)%m],P[i],P[(i+1)%m],P[(i+2)%m]
        for u in np.linspace(0,1,n,endpoint=False): out.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    return np.array(out)
def hand():
    x0,y0,F=390,1720,3; W0,H0=330,270; a=crop('fool/cloisters_king_tethers.jpg',x0,y0,x0+W0,y0+H0); a=cv2.resize(a,(W0*F,H0*F),interpolation=cv2.INTER_CUBIC); h,w=a.shape[:2]; g=lambda q:[(x/1.35*F,y/1.35*F) for x,y in q]
    top=curve(g([(183,129),(150,136),(127,152),(115,172),(114,192),(120,206),(115,226),(116,246),(124,262),(127,284),(138,306),(148,324),(172,340),(203,343),(232,334),(262,345),(300,354),(330,357),(352,346),(368,322),(372,290),(368,250),(352,218),(322,188),(286,157),(255,141),(240,137)]))
    m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.round(top*8).astype(np.int32)],255,cv2.LINE_AA,3); no=np.zeros((h,w),np.uint8); cv2.fillPoly(no,[np.round(np.array(g([(186,100),(240,100),(238,176),(188,176)]))*8).astype(np.int32)],255,cv2.LINE_AA,3); cv2.fillPoly(no,[np.round(np.array(g([(172,360),(240,360),(238,268),(229,262),(221,282),(203,306),(186,322),(178,334)]))*8).astype(np.int32)],255,cv2.LINE_AA,3)
    # below the hand the shaft of the sceptre goes on: take only what is skin or line
    f=m.astype(np.float32)/255*(1-no.astype(np.float32)/255)
    # gold of the cuff at the wrist becomes skin, and the skin goes on into the sleeve
    skin=np.median(a[int(270/1.35*F):int(300/1.35*F),int(300/1.35*F):int(335/1.35*F)].reshape(-1,3),0); xx=np.arange(w)/F*1.35; yy=np.arange(h)[:,None]/F*1.35; e=ss(330,341,xx[None]-6*(yy-290)/60*(yy>290)+13*(yy<235))*np.ones((h,1)); pat=a[:,int(300/1.35*F)-60:int(300/1.35*F)]; fill=np.ones_like(a)*skin*(.96+.08*fbm(h,w,14,4)[...,None]); a=a*(1-e[...,None])+fill*e[...,None]
    a0,f0=a.copy(),m.astype(np.float32)/255
    finish(a,f,'grip.png',xx,F); no2=blur(cv2.dilate(no,np.ones((9,9),np.uint8)).astype(np.float32)/255,2); a0=a0*(1-no2[...,None])+(np.ones_like(a0)*skin*(.90+.16*fbm(h,w,16,7)[...,None]))*no2[...,None]; ln=np.zeros((h,w),np.float32); q=lambda x,y:(x/1.35*F,y/1.35*F); stroke(ln,[q(183,131),q(212,127),q(243,139)],13,3,1.); stroke(ln,[q(176,342),q(205,346),q(236,337)],13,4,1.); stroke(ln,[q(236,176),q(214,181),q(186,178)],9,6,1.); stroke(ln,[q(228,262),q(232,300),q(222,334)],11,8,1.5); over(a0,[.42,.31,.25],blur(ln,1.5)*.8); finish(a0,f0,'gripL.png',xx,F)
def finish(a,f,name,xx,F):
    h,w=f.shape
    d=cv2.distanceTransform((f>.5).astype(np.uint8),cv2.DIST_L2,5); ln=(1-ss(5,11,d))*ss(330,345,xx)[None]; over(a,[.36,.25,.20],ln*.85)
    sh=ss(250,372,xx)[None]*.16; a=a*(1-sh[...,None]); a=np.clip((a-.5)*1.10+.5,0,1)*np.array([1.16,1.03,.97],np.float32)
    ys,xs=np.where(f>.02); Y0,Y1,X0,X1=ys.min()-6,ys.max()+6,xs.min()-6,xs.max()+6; Y0,Y1,X0,X1=360//4*0+max(Y0,0),Y1,max(X0,0),X1; a,f=a[Y0:Y1,X0:X1],blur(f,1.1)[Y0:Y1,X0:X1]
    px=lambda x,y:(x/1.35*F-X0,y/1.35*F-Y0); W=a.shape[1]; grip=px(213,238); wr_=px(350,287); a,f=a[:,::-1],f[:,::-1]; grip=(W-1-grip[0],grip[1]); wr_=(W-1-wr_[0],wr_[1]); wr(K_+name,a.copy(),f.copy()); print('grip point',grip,'wrist',wr_,'size',a.shape,'factor',F)
def lap():
    rb=rgba(C+'robe.png'); H,W=rb.shape[:2]; UP=176; LO=404; h=UP+LO; Y,X=np.mgrid[:h,:W].astype(np.float32); Y-=UP; cx=W/2
    al=rb[...,3]>.5; hw=lambda y:(np.where(al[int(y)])[0].max()-np.where(al[int(y)])[0].min())/2; HW=hw(300); hs=np.array([hw(max(y,150)) for y in range(H-200)],np.float32); hs=np.concatenate([hs,np.full(400,hs[-1],np.float32)])
    s=np.clip((Y+UP)/330,0,1); q=np.sqrt(np.clip(1-(1-s)**2.3,0,1)); low=np.interp(Y,np.arange(len(hs)),hs); full=(HW+2)*(1-ss(90,250,Y))+low*ss(90,250,Y); half=212+(full-212)*q; mid=cx-46*(1-ss(0,1,s)); u=(X-mid)/half
    ys=np.clip(640+Y,0,H-1); sh_=np.interp(ys,np.arange(len(hs)),hs); mapx=(cx+u*sh_*.995).astype(np.float32); im=cv2.remap(rb,mapx,ys.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); rgb=np.clip(im[...,:3],0,1); d=(1-np.abs(u))*half
    a=ss(-.8,.8,d)*(1-ss(LO-46,LO-8,Y)); a*=ss(-UP,-UP+44,Y+13*np.sin(X*.035)+7*np.sin(X*.081+1))
    # shade: deep under the belt, round over the knees, a valley between them
    k=1-.62*(1-ss(-UP+10,-UP+112,Y)); kn=np.exp(-((np.abs(u)-.50)/.30)**2)*np.exp(-((Y-60)/120)**2); k*=1+.24*kn; k*=1-.42*np.exp(-(u/.16)**2)*ss(-150,-40,Y)*(1-ss(180,380,Y)); k*=1-.34*ss(.80,1.,np.abs(u))*(1-ss(150,330,Y)); k*=1-.55*np.exp(-((Y-LO+34)/34)**2)
    f=np.zeros((h,W),np.float32)
    for i,(x0,x1,y1) in enumerate(((-.62,-.86,40),(-.40,-.66,120),(-.20,-.40,190),(.02,-.05,230),(.22,.36,180),(.44,.66,110),(.64,.88,36))): stroke(f,[(cx-46+x0*212,8),(cx-24+(x0*.4+x1*.6)*330,UP*.55),(cx+x1*430,UP+y1)],6,i+3,1.6)
    rgb*=k[...,None]; over(rgb,[.20,.03,.05],blur(f,1.6)*.62*(1-ss(.76,.80,np.abs(u)))); ink=(1-ss(3,7,d))*ss(-UP+20,-UP+60,Y); over(rgb,[.13,.07,.06],ink*.8); wr(C+'lap.png',rgb,a); print('lap',UP,LO,W)
def hedge():
    """the hedge piece of the first second: its left end is leaves, not a straight cut"""
    a=rgba('assets/plates/s02/hedge2.png'); h,w=a.shape[:2]; h=min(h,900); a=a[:h,:min(w,1500)]; xx=np.arange(a.shape[1],dtype=np.float32)[None]; n=fbm(h,a.shape[1],26,5)+.5*fbm(h,a.shape[1],120,9); e=xx/150-(n-n.mean())*2.6; m=blur((e>.42).astype(np.float32),1.2); r=ss(a.shape[1]-1,a.shape[1]-120,xx); wr(C+'hedge_soft.png',a[...,:3],a[...,3]*m*r)
for n in (sys.argv[1:] or ['hand','lap','hedge']): globals()[n]()
