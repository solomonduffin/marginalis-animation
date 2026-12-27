"""The softer nose of the possessed king (version 3): shorter, straighter, rounder, made from the painter's own nose. Writes assets/cut/s08/nose_soft.png (a patch in the pixels of the head, 3x) and nose_none.png.
The nose is bent into its new shape (thin plate spline, so line and paint stay the painter's), then drawn once more with the pen: one straight bridge line, a nostril, the wing, a shadow with short strokes under the tip, light on the ridge. All this is laid over skin that is closed underneath it (colour from round about, grain from his forehead). Use: nose.py. Run from the project folder: python scenes/s08/bake_nose.py [folder for tests]"""
import cv2,sys,numpy as np
from scipy.interpolate import RBFInterpolator
OUT=sys.argv[1]+'/' if len(sys.argv)>1 else 'assets/cut/s08/'
BOX=(60,440,480,880)                                                    # x0,y0,x1,y1 in assets/cut/fool/motley/head.png
A=cv2.imread('assets/cut/fool/motley/head.png',-1); I=A[...,:3].astype(np.float32); H,W=I.shape[:2]
# where a point of the old nose goes. The bridge above y=560, the far cheek and the skin round about stay
MOVE=[((222,566),(229,569)),((186,598),(208,599)),((160,630),(191,629)),((144,680),(170,664)),((138,735),(163,690)),((149,785),(175,717)),((168,802),(194,732)),((197,808),(217,738)),((238,790),(250,734)),((275,750),(284,724)),((325,712),(328,706)),((362,665),(357,667)),((335,622),(333,627)),((283,655),(284,652)),((228,665),(238,650)),((205,745),(214,700))]
KEEP=[(400,440),(300,490),(200,480),(130,540),(95,580),(60,670),(95,750),(105,830),(180,880),(300,880),(420,840),(480,700),(470,560),(330,560),(265,600)]
s=np.array([a for a,_ in MOVE]+KEEP,float); d=np.array([b for _,b in MOVE]+KEEP,float)
yy,xx=np.mgrid[BOX[1]:BOX[3],BOX[0]:BOX[2]].astype(np.float32); q=np.stack([xx,yy],-1).reshape(-1,2); m=(RBFInterpolator(d,s,kernel='thin_plate_spline')(q)).reshape(*xx.shape,2).astype(np.float32); bent=cv2.remap(cv2.GaussianBlur(I,(0,0),1.6),m[...,0],m[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def poly(p,grow,soft):
    a=np.zeros(xx.shape,np.uint8); cv2.fillPoly(a,[np.round((np.array(p,float)-BOX[:2])*16).astype(np.int32)],255,cv2.LINE_AA,4); a=cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*grow+1,)*2)); return cv2.GaussianBlur(a.astype(np.float32)/255,(0,0),soft)
# the outer edge of the ink line, old; the new one is the same line bent
OLD=np.array([(300,545),(262,560),(205,572),(168,602),(146,640),(136,680),(131,740),(138,785),(165,808),(205,812),(243,800),(280,768),(315,738),(350,716),(370,680),(368,640),(345,618),(320,618),(300,600)],float)
NEW=RBFInterpolator(s,d,kernel='thin_plate_spline')(OLD)
hole=poly(OLD,9,.1)>.02; R=I[BOX[1]:BOX[3],BOX[0]:BOX[2]].copy(); low=cv2.GaussianBlur(R,(0,0),7); w=(~hole).astype(np.float32); al=(A[BOX[1]:BOX[3],BOX[0]:BOX[2],3]>250); red=(R[...,2]-R[...,0]); w*=al&(xx>118-0*yy)&(xx+0*yy<470)&(R.mean(-1)>120)      # no paper rim, no ink in the colour round about
num=np.zeros_like(R); den=np.zeros(xx.shape,np.float32)
for sg in(12,24,48,90): g=cv2.GaussianBlur(w,(0,0),sg); c=cv2.GaussianBlur(R*w[...,None],(0,0),sg); k=1/sg**2.5; num+=c*k; den+=g*k
skin=num/np.maximum(den,1e-6)[...,None]
F=I[322:462,150:430]; gr=F-cv2.GaussianBlur(F,(0,0),9); gr=np.vstack([gr,gr[::-1],gr,gr[::-1]]); gr=np.hstack([gr,gr[:,::-1]])[:xx.shape[0],:xx.shape[1]]; skin=skin+gr*1.0
cover=poly(OLD,8,3.0); cover*=np.clip((yy-585)/50,0,1)                                # the bridge above is not touched
nose=poly(NEW,3,2.0)            # the paint is bent without its grain (squeezed grain looks like hatching); fresh grain goes on top
fine=gr-cv2.GaussianBlur(gr,(0,0),2.4); bs=bent+(bent-cv2.GaussianBlur(bent,(0,0),7))*.45+fine*1.15; hot=np.clip((bs[...,2:]-bs[...,:1]-95)/60,0,1); bs=bs+(skin*.55+bs*.45-bs)*hot*.45                      # the tip a little less red
X=R*(1-cover[...,None])+skin*cover[...,None]; n=nose[...,None]; X=X*(1-n)+bs*n
# the pen and the brush on top, in points of the head. The light comes from the mirror, on the side the tip points to; the shadow lies under it and on the side of the wing
rn=np.random.default_rng(8).normal(size=xx.shape).astype(np.float32); un=lambda sg:(lambda v:v/v.std())(cv2.GaussianBlur(rn,(0,0),sg)); rough=np.clip(1+.16*un(1.3)+.15*un(4.5),.35,1.25)                    # ink on parchment is never even
def stroke(p,wd,soft=1.1):
    """a pen line through the points p, its width at each of them wd; coverage 0..1"""
    p=np.array(p,float); n=len(p); u=np.linspace(0,1,n); v=np.linspace(0,1,160); k=np.stack([np.interp(v,u,p[:,i]) for i in(0,1)],1)
    if n>2:
        from scipy.interpolate import CubicSpline
        k=CubicSpline(np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))],p)(v*np.hypot(*np.diff(p,axis=0).T).sum())
    w_=np.interp(v,u,wd); a=np.zeros(xx.shape,np.float32)
    wob=un(5)*.9; w_=w_*(1+.10*np.interp(np.arange(160),np.arange(0,161,8),np.random.default_rng(n).normal(size=21)))
    for (x,y),r in zip(k,w_): a=np.maximum(a,np.clip(r/2-np.hypot(xx-x+wob,yy-y)+.5,0,1))
    return cv2.GaussianBlur(a,(0,0),soft)
INK=np.array([44.,68.,108.],np.float32)
def lay(X,a,col,k): return X*(1-(a*k)[...,None])+col*(a*k)[...,None]
clean=stroke([(214,574),(192,606),(170,640),(158,672)],[26,34,32,20],7); X=lay(X,clean*(1-nose*.0),skin,.62)               # the grey wash beside the old bent bridge goes
X=X*(1-(stroke([(168,742),(215,762),(262,752),(312,734)],[8,28,26,8],6.5)*.36)[...,None]*np.array([1.25,1.0,.62],np.float32))        # the shadow under the tip
X=X*(1-(stroke([(300,690),(262,712),(226,724)],[14,20,10],6)*.16)[...,None]*np.array([1.2,1.,.7],np.float32))           # the underside turns away from the light
for x0,y0,x1,y1 in((206,746,216,765),(222,747,234,770),(240,744,253,768),(258,739,271,761),(276,733,288,751)): X=lay(X,np.clip(stroke([(x0,y0),(x1,y1)],[6,3.5],.9)*rough,0,1),INK*1.15,.62)
X=lay(X,stroke([(236,588),(212,626),(194,662),(188,690)],[4,12,15,10],5),np.array([176.,214.,246.],np.float32),.42)                      # light along the ridge
INKED=[([(262,556),(236,572),(212,600),(190,632),(171,664),(165,689),(174,715),(193,732),(218,739),(246,735)],[3,7,10,11,11,12,13,13,12,8],.80),   # bridge, tip and underside in one line
       ([(246,735),(284,724),(326,708),(352,688),(356,664),(340,634),(312,626),(286,650)],[7,8,10,11,10,9,8,4],.55),                 # the wing
       ([(226,722),(236,711),(252,707),(266,711)],[5,12,12,4],.92)]                                      # the nostril
for p_,w_,k_ in INKED: X=lay(X,np.clip(stroke(p_,w_)*rough,0,1),INK*(.72 if k_>.9 else 1),k_)
drawn=np.clip(sum(stroke(q_,w_,5) for q_,w_ in(([(214,574),(192,606),(170,640),(158,672)],[34]*4),([(168,745),(215,762),(262,755),(312,738)],[34,46,46,34]),([(262,556),(236,572),(212,600)],[8,16,24]))),0,1)
a=np.clip(np.maximum(np.maximum(cover,drawn),nose*np.clip((yy-565)/40,0,1))*1.6,0,1)
# solid where the new picture differs, soft towards the old skin
o=np.dstack([X.clip(0,255),a*255]).round().astype(np.uint8); cv2.imwrite(OUT+'nose_soft.png',o); cv2.imwrite(OUT+'nose_none.png',np.zeros((8,8,4),np.uint8)); print(OUT+'nose_soft.png',o.shape,'at',BOX[:2])
