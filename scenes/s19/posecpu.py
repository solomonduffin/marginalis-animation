"""look at the poses of the snail without the graphics card: python scenes/s19/posecpu.py out.jpg 2.75 3 3.25"""
import sys,os; sys.path[:0]=['.','scenes/s19','scenes/s01','scenes/t_drolleries']
import numpy as np, cv2, math
from kit.puppet import Puppet,mat
import margin as MG
class Cap:
    ss=1; cam=[0,0,0,1,0]
    def __init__(s): s.L=[]
    def tex(s,*a,**k): return a[0] if a and isinstance(a[0],str) else None
    def sprite_m(s,img,M,**k): s.L.append((img,M))
    def sprite(s,*a,**k): pass
    def points(s,*a,**k): pass
    def draw2d(s,*a,**k): pass
IM={}
def im(p):
    if p not in IM: a=cv2.imread(p,-1).astype(np.float32); a[...,:3]*=a[...,3:]/255; IM[p]=a
    return IM[p]
S=Cap(); m=MG.Margin(S); Z=1.0; X0,Y0,W,H=-450,700,1200,900
def shot(t):
    o=np.full((H,W,3),(150,190,215),np.float32); S.L=[]
    if t<MG.DARK:
        P=MG.PRESS; m.lk=lk=MG.pick(t,[(0,1.),(P+.125,.84),(P+.25,.66),(P+.375,.48),(P+.5,.30),(P+.625,.14),(MG.DARK,0.)]); hx,hy,_,_=m.hole(t); a=im(m._pin(t)); r=MG.PR/MG.PINR*(.1+.9*lk); T=np.array([[r,0,hx-X0-a.shape[1]/2*r],[0,r,hy-Y0-a.shape[0]/2*r]]); b=cv2.warpAffine(a,T,(W,H),flags=cv2.INTER_AREA); o=o*(1-b[...,3:]/255)+b[...,:3]
    cv2.line(o,(0,int(MG.LIP-Y0)),(W,int(MG.LIP-Y0)),(40,40,60),3)
    for x in range(X0,X0+W,8): cv2.circle(o,(x-X0,int(MG.by(x))-Y0),6,(40,40,200),-1)
    m._snail(MG.step(t),t); L=S.L; S.L=[]
    for p,M in L:
        if not isinstance(p,str) : continue
        a=im(p); T=(np.array([[1,0,-X0],[0,1,-Y0],[0,0,1.]])@M)[:2]; b=cv2.warpAffine(a,T,(W,H),flags=cv2.INTER_AREA); al=b[...,3:]/255; o=o*(1-al)+b[...,:3]
    o=o.clip(0,255).astype(np.uint8).copy(); cv2.putText(o,f'{t:.3f}',(10,40),0,1.2,(0,0,0),2); return o
ts=[float(v) for v in sys.argv[2:]]; I=[cv2.resize(shot(t),(W//2,H//2),interpolation=cv2.INTER_AREA) for t in ts]; n=4
while len(I)%n: I.append(I[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
