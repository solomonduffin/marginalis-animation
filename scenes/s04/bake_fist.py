"""A right fist for the close shots (motley2): four fingers and a thumb round the stick, in the skin and the brown line of the open hand (cloisters_knave_tethers, CC0). Run after bake_clutch.py."""
from bakelib import *
import json,skia
D=C+'motley2/'; J=json.load(open(D+'rig.json')); PT=J['parts']; assert not [k for k,v in PT.items() if v.get('parent')=='handR']
W_,H_=430,480; K=2.
im=cv2.imread('assets/cut/s13/fool13/hand_open.png',cv2.IMREAD_UNCHANGED).astype(np.float32)/255; sk=im[108:158,68:128,2::-1]; sk=np.vstack([np.hstack([sk,sk[:,::-1]]),np.hstack([sk[::-1],sk[::-1,::-1]])]); sk=np.tile(sk,(5,5,1))[:H_//2+1,:W_//2+1]; skin=cv2.resize(sk,(W_,H_),interpolation=cv2.INTER_CUBIC)
R_=np.random.RandomState(5)
def cap(x0,y0,x1,y1,r0,r1,n=40):
    """a finger: capsule between two points, a little fuller at the joint"""
    a=math.atan2(y1-y0,x1-x0); L=math.hypot(x1-x0,y1-y0); P=[]
    for u in np.linspace(0,1,n): r=r0+(r1-r0)*u+3.5*math.sin(u*pi_*2.2+.6); P.append((x0+(x1-x0)*u-math.sin(a)*r,y0+(y1-y0)*u+math.cos(a)*r))
    for b in np.linspace(90,-90,16)[1:-1]: b=math.radians(b); P.append((x1+math.cos(a+b)*r1*1.02,y1+math.sin(a+b)*r1*1.02))
    for u in np.linspace(1,0,n): r=r0+(r1-r0)*u+2.*math.sin(u*pi_*2+1.); P.append((x0+(x1-x0)*u+math.sin(a)*r,y0+(y1-y0)*u-math.cos(a)*r))
    for b in np.linspace(-90,-270,16)[1:-1]: b=math.radians(b); P.append((x0+math.cos(a+b)*r0,y0+math.sin(a+b)*r0))
    return np.array(P)
pi_=math.pi; rgb=np.zeros((H_,W_,3),np.float32); al=np.zeros((H_,W_),np.float32); INK=np.array([.29,.17,.13]); yy,xx=np.mgrid[0:H_,0:W_].astype(np.float32)
def put(P,tone=1.,lines_=(),line=8.):
    global rgb,al
    P=P+R_.normal(0,.5,P.shape); m=polymask(H_,W_,P,.8); d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); wob=line*(.75+.5*noise(H_,W_,46,int(R_.randint(99)),2)); ink=ss(wob+1.6,wob-1.6,d)*m; body=(.86+.26*ss(2,34,d))*tone
    c=skin*body[...,None]*np.array([1.,.97,.94]); hat=np.zeros((H_,W_),np.uint8)
    for q,w in lines_: cv2.polylines(hat,[np.round(np.array(q)*16).astype(np.int32)],False,255,w,cv2.LINE_AA,4)
    k=np.maximum(ink,blur(hat.astype(np.float32)/255,.9)*m)[...,None]; c=c*(1-.9*k)+INK*.9*k; sh=blur(m,9)*(1-m)*.45*al; rgb=rgb*(1-sh[...,None]); rgb=rgb*(1-m[...,None])+c*m[...,None]; al=np.maximum(al,m)
# back of the hand, on the side of the wrist
put(np.array([(262+150*math.cos(a)*(1. if math.cos(a)>0 else .2),244+196*math.sin(a)) for a in np.linspace(0,2*math.pi,60)[:-1]],float),.92,[(((330,150),(352,200),(350,262)),4)])
F=[(312,128,84,132,47),(326,214,62,214,48),(318,298,72,296,45),(292,376,104,370,39)]
for x0,y0,x1,y1,r in F[::-1]:
    n=[(x1-r*.30,y1-r*.42),(x1-r*.58,y1-r*.02),(x1-r*.28,y1+r*.42)]; put(cap(x0,y0,x1,y1,r*.95,r*.88),1.0,[(n,5),(((x0-88,y0-r*.55),(x0-96,y0),(x0-86,y0+r*.45)),4),(((x0-74,y0-r*.4),(x0-80,y0-r*.05)),3)])
put(cap(330,112,168,50,44,36),1.03,[(((160,22),(140,44),(152,70)),5),(((250,58),(240,84),(246,104)),4)])
wr(D+'handR.png',rgb,al)
v=PT['handR']; v.update(img='handR.png',pivot=[214.,246.],scale=.5); json.dump(J,open(D+'rig.json','w'),indent=1)
if len(sys.argv)>1:
    b=np.zeros((H_,W_+20+330,3),np.float32)+.25; b[:,:W_]=b[:,:W_]*(1-al[...,None])+rgb*al[...,None]; h2=cv2.resize(im,None,fx=1.05,fy=1.05)[:480,:330]; q=b[:h2.shape[0],W_+20:W_+20+h2.shape[1]]; q[:]=q*(1-h2[...,3:])+h2[...,2::-1]*h2[...,3:]; cv2.imwrite(sys.argv[1],(b[...,::-1]*255).clip(0,255).astype(np.uint8))
