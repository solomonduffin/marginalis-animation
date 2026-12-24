"""python scenes/s19/puff.py   the smoke of the last light under the snail: nine drawings (8 a second) of one inked curl -> assets/cut/s19/puff0-8.png (1.6 px = 1 page unit; the foot of the smoke is at x .5, y .97)"""
import numpy as np, cv2, math
W,H,Z=420,620,3
def way(q):
    n=260; s=np.linspace(0,1,n); th=-math.pi/2+(.62+.30*s)*np.sin(2*math.pi*(1.45*s-.55*q)+.4)+np.where(s>.60,np.clip((s-.60)/.40,0,1)**1.7*6.2,0)*(-1); st=(230+400*min(1.,.35+q))/n*np.where(s>.60,1-.62*(s-.60)/.40,1.)
    return s,np.stack([W*.5+np.cumsum(np.cos(th)*st),H*.97+np.cumsum(np.sin(th)*st)],1)
def shape(P,w):
    m=np.zeros((H*Z,W*Z),np.uint8)
    for (x,y),r in zip(P,w):
        if r>.4: cv2.circle(m,(int(x*Z*16),int(y*Z*16)),int(r*Z*16),255,-1,cv2.LINE_8,4)
    return m
r=np.random.default_rng(4); tex=cv2.resize(cv2.GaussianBlur(r.normal(0,1,(H//2,W//2)).astype(np.float32),(0,0),2.2),(W,H)); tex/=tex.std()
for i in range(9):
    q=(i+1)/9; s,P=way(q); a,b=max(0.,(q-.42)/.58)*.80,min(1.,q*2.1); u=np.clip((s-a)/max(b-a,.01),0,1); on=(s>=a)&(s<=b); w=(4+12*np.sin(math.pi*u**.8)*(1-.35*q))*on*np.clip(np.minimum(u,1-u)/.06,.45,1)
    o=shape(P,w+2.3*on); f=shape(P,w); l=shape(P+np.array([-3.4,-2.2]),w*.52); D=lambda m:cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    o,f,l=D(o),D(f),D(l)*D(f); c=np.array([58,46,42],np.float32)*(1-f[...,None])+np.array([128,124,130],np.float32)*f[...,None]; c=c*(1-.75*l[...,None])+np.array([206,200,194],np.float32)*.75*l[...,None]; c*=(1+.06*tex)[...,None]
    al=o*(1. if i<5 else 1-.17*(i-4)); cv2.imwrite(f'assets/cut/s19/puff{i}.png',np.dstack([np.clip(c,0,255)[...,::-1],al*255]).astype(np.uint8))
bg=np.full((H,W*9,3),(150,185,212),np.float32)
for i in range(9): im=cv2.imread(f'assets/cut/s19/puff{i}.png',-1).astype(np.float32); a=im[...,3:]/255; bg[:,i*W:(i+1)*W]=bg[:,i*W:(i+1)*W]*(1-a)+im[...,:3]*a
cv2.imwrite('out/tmp/s19/puff.jpg',cv2.resize(bg,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
