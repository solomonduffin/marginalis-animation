"""find the exact centre of each Apian wheel by maximising the sharpness of its radial profile"""
import sys,cv2,numpy as np,json
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
rough=dict(black_rays=(2330,4000),concentric=(2390,3870),dragon_disc=(2310,3830),eclipse_pink=(2280,4000),epicycle_grey=(2320,3930),epicycle_red=(2260,3750),planet_hours=(2350,3960),spiral=(2310,3780),star_map=(2280,3980),star_wheel=(2270,4000),sun_dragon=(2350,3870),title=(2130,4210),triangles=(2290,3950),venus_swirl=(2250,3920),wheel_red=(2280,3980))
out={}
for n,(cx,cy) in rough.items():
    im=cv2.imread(f'research/raw/cosmos/apian_{n}.jpg'); g=cv2.resize(im,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA).astype(np.float32).mean(2); c=np.array([cx,cy])/4.; a=np.linspace(0,2*np.pi,360,endpoint=False); r=np.arange(40,520.)
    def score(c):
        P=cv2.remap(g,(c[0]+np.cos(a)[:,None]*r).astype('f4'),(c[1]+np.sin(a)[:,None]*r).astype('f4'),cv2.INTER_LINEAR); m=P.mean(0); return (np.diff(m[200:])**2).sum()
    st=16.
    while st>.12:
        best=max(((score(c+np.array([i,j])*st),i,j) for i in(-1,0,1) for j in(-1,0,1))); 
        if best[1]==best[2]==0: st/=2
        else: c=c+np.array(best[1:])*st
    c=c*4+1.5; r=np.arange(0,2400.); P=cv2.remap(im,(c[0]+np.cos(a)[:,None]*r).astype('f4'),(c[1]+np.sin(a)[:,None]*r).astype('f4'),cv2.INTER_LINEAR); out[n]=[float(c[0]),float(c[1])]; cv2.imwrite(sys.argv[1]+f'/pol_{n}.jpg',cv2.resize(P,(1200,150),interpolation=cv2.INTER_AREA)); print(n,c.round(1))
json.dump(out,open('scenes/s09/centres.json','w'))
import glob
L=[]
for n in rough:
    p=cv2.imread(sys.argv[1]+f'/pol_{n}.jpg'); cv2.putText(p,n,(4,20),0,.6,(0,0,255),2); L.append(p)
    ru=np.full((14,1200,3),255,np.uint8)
    for k in range(0,2400,100): cv2.line(ru,(k//2,0),(k//2,14 if k%500==0 else 6),(0,0,0),1)
    L.append(ru)
cv2.imwrite(sys.argv[1]+'/pol.jpg',np.vstack(L))
