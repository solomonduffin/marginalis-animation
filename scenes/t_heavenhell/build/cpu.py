"""the test scene on the CPU, no GPU queue: python cpu.py 7.5 8.5 -> scratch jpgs. Same maths as the kit, no lighting."""
import sys,os; sys.path.insert(0,'.')
import numpy as np,cv2
from PIL import Image
from kit.puppet import Puppet
import scenes.t_heavenhell.scene as sc
SP='C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/'
class St:
    def __init__(s): s.c={}
    def tex(s,p,key=None):
        if p not in s.c: a=np.asarray(Image.open(p).convert('RGBA')).astype(np.float32); a[...,:3]*=a[...,3:]/255; s.c[p]=a
        return p
    def sprite_m(s,img,M,z=0,tint=(1,1,1),gild=0,**k):
        a=s.c[s.tex(img)]; A=np.array([[1,0,960],[0,1,540],[0,0,1.]])@M; sc_=np.hypot(A[0,0],A[1,0]); 
        if sc_<.5: q=max(.5/1,sc_*1.0)/1; f=min(1,sc_*1.3); ky=(img,round(f,2)); f=max(.02,round(f,2)); b=s.c[ky] if ky in s.c else s.c.setdefault(ky,cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_AREA)); A=A@np.diag([a.shape[1]/b.shape[1],a.shape[0]/b.shape[0],1]); a=b
        P=A[:2]@np.array([[0,a.shape[1],0,a.shape[1]],[0,0,a.shape[0],a.shape[0]],[1,1,1,1.]]); x0,y0=np.maximum(np.floor(P.min(1)).astype(int),0); x1,y1=np.minimum(np.ceil(P.max(1)).astype(int)+1,(1920,1080))
        if x1<=x0 or y1<=y0: return
        A=np.array([[1,0,-x0],[0,1,-y0],[0,0,1.]])@A; w=cv2.warpAffine(a,A[:2],(int(x1-x0),int(y1-y0)),flags=cv2.INTER_LINEAR,borderValue=0); al=w[...,3:]/255; c=w[...,:3]*np.array(tint,np.float32)
        if gild: g=w[...,:3].mean(2,keepdims=True)/255; c=c*(1-gild)+gild*g**1.3*np.array([255,205,95])*1.05*1
        s.f[y0:y1,x0:x1]=s.f[y0:y1,x0:x1]*(1-al)+c
    def sprite(s,img,x=0,y=0,w=None,anchor=(.5,.5),tint=(1,1,1),**k):
        a=s.c[s.tex(img)]; h_,w_=a.shape[:2]; q=w/w_; s.sprite_m(img,np.array([[q,0,x-q*w_*anchor[0]],[0,q,y-q*h_*anchor[1]],[0,0,1.]]),tint=tint)
if __name__=='__main__':
    S=St(); sc.setup(S)
    for v in sys.argv[1:]: S.f=np.zeros((1080,1920,3),np.float32); sc.draw(S,float(v)); Image.fromarray(np.clip(S.f,0,255).astype(np.uint8)).save(SP+f'cpu_{v}.jpg',quality=92)
