"""The piece of his tower he falls with: the upper part of tower_b1.png, torn off through the waist. The same canvas, so all positions hold. python scenes/s14/piece.py [check.jpg] -> assets/cut/s14/piece.png"""
import cv2,numpy as np,sys
D='assets/cut/s14/'; t=cv2.imread(D+'tower_b1.png',-1); H,W=t.shape[:2]; r=np.random.default_rng(21)
x=np.linspace(-10,W+10,19); y=1130+np.where(np.arange(19)%2,60,-40)+r.normal(size=19)*34+np.abs(x-W/2)*-.22; q=[]
for i in range(18): q+=[(x[i],y[i]),((x[i]+x[i+1])/2+r.normal()*9,y[i]+r.normal()*8)]
P=np.array(q+[(x[-1],y[-1]),(W+20,H+20),(-20,H+20)]); m=np.zeros((H*2,W*2),'u1'); cv2.fillPoly(m,[(P*2).astype(int)],255); m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255
o=t.astype('f4'); line=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13))); near=cv2.GaussianBlur(cv2.dilate(m,np.ones((40,40),'u1')),(0,0),8); o[...,:3]*=(1-.45*near)[...,None]; o[...,:3]=o[...,:3]*(1-line[...,None])+np.array((22,30,46.))*line[...,None]; o[...,3]*=1-m; o=o.clip(0,255).astype('u1'); cv2.imwrite(D+'piece.png',o)
if len(sys.argv)>1: a=o[...,3:]/255.; cv2.imwrite(sys.argv[1],cv2.resize((o[...,:3]*a+np.array((70,140,210.))*(1-a)).astype('u1')[:1400],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
