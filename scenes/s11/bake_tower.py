"""python scenes/s11/bake_tower.py    the Fool's round tower (s09 / s10, broken top) with a long shaft, for the wide shot. Reads assets/cut/s10/tower_front.png and assets/cut/s09/shaft.png -> assets/cut/s11/ftower_front.png, ftower_back.png (half size)"""
import os,sys,cv2,numpy as np; from PIL import Image; cv2.setNumThreads(4)
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); sys.path[:0]=['scenes/s10','.']
import bake3 as b
Q=b.Q; b.Y1=1480; x,y=b.grid(); sh=b.pm('assets/cut/s09/shaft.png'); br=np.ascontiguousarray(sh[1570:2420,6:1016]); tall=np.vstack([br,br[:,::-1],br]); body,_,_=b.cyl(tall,252,76,1400,1260,0.,1.,True,.40); warm=np.array([1.0,.90,.74],np.float32); body[...,:3]*=warm
for yb in(560,980):                                    # a course of stone where one drum stands on the next
    c=yb+76*np.sqrt(np.clip(1-(x/252*.97)**2,0,1)); d=y-c; k=np.exp(-(d/5.)**2)+.55*np.exp(-((d-22)/5.)**2); body[...,:3]*=(1-.62*np.clip(k,0,1))[...,None]
f=np.asarray(Image.open('assets/cut/s10/tower_front.png').convert('RGBA')).astype(np.float32)/255; f=f.copy(); h=f.shape[0]; g=np.clip((y[:h]-300)/300,0,1)[...,None]; f[...,:3]=np.clip(f[...,:3]/(1-.45*g),0,1)*f[...,3:]
a=body.copy(); fd=np.clip((520-y[:h])/60,0,1)[...,None]; a[:h]=b.over(body[:h],f*fd)
def save(m,n):
    al=np.maximum(m[...,3:],1e-4); im=Image.fromarray((np.clip(np.dstack([m[...,:3]/al,m[...,3]]),0,1)*255).astype(np.uint8)); im=im.resize((im.width//2,im.height//2),Image.LANCZOS); im.save('assets/cut/s11/'+n,compress_level=3); print(n,im.size)
save(a,'ftower_front.png'); bk=b.pm('assets/cut/s10/tower_back.png'); save(bk,'ftower_back.png')
t=Image.new('RGBA',(a.shape[1]//2,a.shape[0]//2),'#7090b0'); [t.alpha_composite(Image.open('assets/cut/s11/'+n)) for n in('ftower_back.png','ftower_front.png')]; t.convert('RGB').save(sys.argv[1]) if len(sys.argv)>1 else None
