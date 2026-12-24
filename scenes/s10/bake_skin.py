"""The giant snail's body, drawn again for the close pass: a net of skin (tubercles) in ink, each with its own flat green and a dab of light, the net thick in the shade. Same outline and light as assets/cut/cast/snail (foot, neck, head).
python bake_skin.py -> assets/cut/s10/snail_foot.png, snail_neck.png, snail_head.png"""
import numpy as np,cv2
from PIL import Image
cv2.setNumThreads(4); SRC='assets/cut/cast/snail/'; OUT='assets/cut/s10/'
OFF=dict(foot=(0,0),neck=(314-804,312-505),head=(314-804+206-425,312-505+206-395)); OX,OY=760,420; GW,GH=3700,1500         # all three share one net, laid out in the pose of rest
def noise(s,seed): g=np.random.default_rng(seed).random((int(GH/s)+4,int(GW/s)+4)).astype(np.float32); return cv2.resize(g,(int(g.shape[1]*s),int(g.shape[0]*s)),interpolation=cv2.INTER_CUBIC)[:GH,:GW]-.5
Y,X=np.mgrid[0:GH,0:GW].astype(np.float32)
# seeds on a jittered grid, longer than high, leaning with the body
r=np.random.default_rng(3); cw,ch=46,30; pts=[]
for j in range(int(GH/ch)+2):
    for i in range(int(GW/cw)+2): pts.append(((i+.5*(j%2)+r.uniform(-.32,.32))*cw,(j+r.uniform(-.30,.30))*ch))
pts=np.array(pts); wx=X+22*noise(120,1)+8*noise(30,2); wy=(Y+30*noise(160,3)+7*noise(26,4))
from scipy.spatial import cKDTree
d,ix=cKDTree(pts*[1.,1.45]).query(np.stack([wx.ravel(),wy.ravel()*1.45],1),k=2,workers=4); d1,d2=d[:,0].reshape(GH,GW).astype(np.float32),d[:,1].reshape(GH,GW).astype(np.float32); ID=ix[:,0].reshape(GH,GW); gap=(d2-d1)
cx=wx-pts[ID,0]; cy=wy-pts[ID,1]; rn=r.random((len(pts),3)).astype(np.float32); n1,n2=noise(5,11),noise(60,12)
INK=np.array([22,28,20.]); D=np.array([42,62,44.]); M=np.array([98,120,80.]); L=np.array([152,166,116.]); H=np.array([222,224,176.]); mix=lambda a,b,t:a+(b-a)*np.clip(t,0,1)[...,None]
for n,(ox,oy) in OFF.items():
    a=np.asarray(Image.open(SRC+n+'.png').convert('RGBA')).astype(np.float32); h,w=a.shape[:2]; s=np.s_[OY+oy:OY+oy+h,OX+ox:OX+ox+w]; al=a[...,3]; rgb=a[...,:3]; lum=rgb.mean(-1); in_=(al>200).astype(np.float32)
    cream=((lum>195)&(rgb[...,0]>rgb[...,2]+12)&(rgb[...,0]>rgb[...,1]+3)).astype(np.uint8); cream=cv2.morphologyEx(cream,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); dtc=cv2.distanceTransform((al>200).astype(np.uint8),cv2.DIST_L2,5); cream=cv2.GaussianBlur((cream*(dtc<34)).astype(np.float32),(0,0),1.3)[...,None]
    k=in_*(1-np.clip(cream[...,0],0,1)); bl=cv2.GaussianBlur(lum*k,(0,0),20)/np.maximum(cv2.GaussianBlur(k,(0,0),20),.03); t=np.clip((bl-42)/(150-42),0,1)+.10*n2[s]
    i=ID[s]; u=t+.22*(rn[i,0]-.5); q=lambda x,e:np.clip((x-e)/.05+.5,0,1); o=mix(np.broadcast_to(D,(h,w,3)),M,q(u,.26)); o=mix(o,L,q(u,.60)); o=mix(o,np.array([112,104,58.]),(rn[i,1]>.90)*.55)
    g=gap[s]; wd=3.4+9.*np.clip(1-t,0,1)**1.5; o=mix(o,INK,np.clip((wd-g)/2.+.5,0,1)*.94)                                    # the net
    fan=np.abs(((np.arctan2(cy[s],cx[s])*4.2+rn[i,2]*6)%1)-.5)*2; o=mix(o,INK,np.clip((.62*(1-t)-.10-fan*.6)*6,0,1)*np.clip((d1[s]-7)/5,0,1)*.55*(t<.8))                      # hatching inside a cell, in the shade
    dab=np.hypot((cx[s]+7)/8.5,(cy[s]+4.5)/3.6)+.35*n1[s]*2; o=mix(o,H,np.clip((1-dab)*2.2,0,1)*np.clip((u-.42)*5,0,1)*.90)              # a dab of light, upper left
    o*=(1+.16*n1[s]+.10*n2[s])[...,None]; do=cv2.distanceTransform((k>.5).astype(np.uint8),cv2.DIST_L2,5); dcr=cv2.distanceTransform((cream[...,0]<.5).astype(np.uint8),cv2.DIST_L2,5); orig=np.clip((78-lum)/30,0,1)*np.clip((24-dcr)/6,0,1); o=mix(o,INK,orig)                   # its own ink outline stays
    c=np.clip(cream,0,1); o=o*(1-c)+rgb*c; Image.fromarray(np.clip(np.dstack([o,al]),0,255).astype(np.uint8)).save(OUT+'snail_'+n+'.png',compress_level=3); print(n,a.shape)
