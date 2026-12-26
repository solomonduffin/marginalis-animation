"""python scenes/s19/desk.py   the big 3D light picture (plate.npz), graded like the film and turned down to the dark of scene 18's last frame -> assets/plates/s19/desk.png and out/handover/s19_desk.png"""
import numpy as np,cv2,shutil
z=np.load('assets/plates/s19/plate.npz'); L=z['rgb'].astype(np.float32); h=z['page'][...,2].astype(np.float32)/65535; L=L*1.8*np.array([.93,1.01,1.10],np.float32); c=(1-np.exp(-L*1.55))**(1/2.2); g=(c@np.array([.3,.6,.1],np.float32))[...,None]; c=g+(c-g)*.97; c=c+(c*c*(3-2*c)-c)*.42
c=c*np.array([1.,.93,.86],np.float32); l=(c@np.array([.3,.6,.1],np.float32))[...,None]; k=.66/(1+4.2*l); c=c*k          # dark, and the bright page darker than the wood would ask for
o=(c[...,::-1].clip(0,1)*255); o=o+np.random.default_rng(1).uniform(-.5,.5,o.shape); cv2.imwrite('assets/plates/s19/desk.png',o.clip(0,255).round().astype(np.uint8)); shutil.copy('assets/plates/s19/desk.png','out/handover/s19_desk.png')
w=cv2.imread('assets/cut/_inputs/s19/s18_last.png')[:,:170]; H,W=o.shape[:2]; s=.35/.4655; x0=int(W*(.5-.5*s)); print(o.shape,'wood in s18',w.mean((0,1)),'desk left strip',o[:,x0:x0+int(170*W*s/1920)].mean((0,1)))
