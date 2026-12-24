"""Three stones out of the wall of the tower itself -> assets/cut/s14/stone0..2.png"""
import cv2,numpy as np
t=cv2.imread('assets/cut/s14/tower_dial.png',-1); r=np.random.default_rng(5)
for i,(x,y,w,h) in enumerate([(540,1000,150,118),(455,430,140,120),(560,860,150,100)]):
    q=t[y:y+h,x:x+w].copy().astype('f4'); S=4; a=np.sort((np.arange(8)+r.uniform(-.3,.3,8))/8*2*np.pi); R=r.uniform(.82,1.,8); P=np.c_[w/2+(w/2-4)*R*np.cos(a),h/2+(h/2-4)*R*np.sin(a)]; m=np.zeros((h*S,w*S),'u1'); cv2.fillPoly(m,[(P*S).astype(int)],255); A=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype('f4')/255
    n=np.zeros((h*S,w*S),'u1'); cv2.polylines(n,[(P*S).astype(int)],True,255,9*S); e=cv2.resize(n,(w,h),interpolation=cv2.INTER_AREA).astype('f4')[...,None]/255; yy,xx=np.mgrid[:h,:w]; sh=(1.22-.62*np.clip((xx/w+yy/h)-.55,0,1))[...,None]          # lit from the upper left, an ink line round it
    c=q[...,:3]*sh; c=c*(1-e)+np.array((22,30,44.))*e; cv2.imwrite(f'assets/cut/s14/stone{i}.png',np.dstack([c.clip(0,255),A*255]).astype('u1'))
