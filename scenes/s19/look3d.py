"""python scenes/s19/look3d.py frame.npz out.png [x0 x1 y0 y1]   the 3D light with the grade of book2d, on the CPU (no page)"""
import sys,numpy as np,cv2
z=np.load(sys.argv[1]); L=z['rgb'].astype(np.float32)*1.35*np.array([.93,1.01,1.10],np.float32); c=(1-np.exp(-L*1.55))**(1/2.2); g=(c@np.array([.3,.6,.1],np.float32))[...,None]; c=g+(c-g)*.97; c=c+(c*c*(3-2*c)-c)*.42
if len(sys.argv)>3: a,b,d,e=[int(v) for v in sys.argv[3:7]]; c=c[d:e,a:b]; c=cv2.resize(c,None,fx=2.2,fy=2.2,interpolation=cv2.INTER_CUBIC)
cv2.imwrite(sys.argv[2],(c[...,::-1].clip(0,1)*255).astype(np.uint8))
