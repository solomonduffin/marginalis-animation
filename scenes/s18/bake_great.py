"""the still pictures of the great ones for the way home: pyramids of scene 15, the Geometer of scene 16 (out of the finished films), the hand of scene 14 (bake_hand.py). Run once, no GPU."""
import numpy as np, cv2, os
from PIL import Image
cv2.setNumThreads(4); O='assets/cut/s18/'; V=next(d for d in ('out/versions/critique1_before/finals/','out/versions/critique1_before/scenes/','out/scenes/') if os.path.exists(d+'s15.mp4'))
def frame(v,t):
    import subprocess as sp; r=sp.run(['ffmpeg','-loglevel','error','-ss',f'{t:.4f}','-i',v,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout; return np.frombuffer(r,np.uint8).reshape(1080,1920,3)
a=frame(V+'s15.mp4',2.2); P=dict(c=[(1160,180),(1260,135),(1478,147),(1291,633)],a=[(83,180),(218,158),(310,185),(201,533)],f=[(1730,422),(1797,411),(1909,409),(1803,663)],d=[(382,382),(478,377),(517,386),(454,598)])
for k,q in P.items():
    q=np.array(q,float)/2+[860,0]; c=q.mean(0); q=c+(q-c)*1.012; x0,y0=np.floor(q.min(0)).astype(int)-4; x1,y1=np.ceil(q.max(0)).astype(int)+4; s=2; im=cv2.resize(a[y0:y1,x0:x1],None,fx=s,fy=s,interpolation=cv2.INTER_LANCZOS4); m=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(m,[np.round((q-[x0,y0])*s*16).astype(np.int32)],255,cv2.LINE_AA,4); im=np.clip((im.astype(float)-40)*1.18+48,0,255); Image.fromarray(np.dstack([im.astype(np.uint8),m])).save(f'{O}pyr_{k}.png')
f=frame(V+'s16.mp4',27.5).astype(np.float32); al=np.asarray(Image.open('out/frames3d/s16/hi/03055.png'))[...,3].astype(np.float32)/255
g=f.max(2); gold=np.clip((f[...,0]-f[...,2]-30)/70,0,1)*(np.mgrid[0:1080,0:1920][0]<310); al=np.maximum(al,np.clip(gold*1.4,0,1))
y,x=np.mgrid[0:1080,0:1920]; al[(x>625)&(x<738)&(y>895)&(y<1060)]=0                  # the Fool is not in this picture
al[y<20]=0; rgb=np.clip(f*1.12+26,0,255)          # its shadows are not black on this page
Image.fromarray(np.dstack([rgb,al*255]).astype(np.uint8)[60:1040,130:1790]).save(O+'geometer.png')
if os.path.exists('out/tmp18/hand0.png'):
    for i in range(3):
        h=np.asarray(Image.open(f'out/tmp18/hand{i}.png')).copy(); m=h[...,3]>20; ys,xs=np.where(m); h=h[ys.min():ys.max()+1,xs.min():xs.max()+1]; print(i,h.shape); Image.fromarray(h).save(f'{O}giant_hand{i}.png')
