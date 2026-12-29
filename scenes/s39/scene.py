"""s39 ALL HIS DAYS, 11 s. The dragon of every step he ever took, wound round a page that is a globe. Pictures from Blender (r39.py -> out/frames3d/s39/NNNNN.png, number = film frame), played here and graded like s37 and s40. Clock: act39.py. See NOTES.md"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import cv2
from kit import *
import numpy as np, act39 as A
DUR=A.DUR; F3=os.environ.get('S39F','out/frames3d/s39')+'/'
def setup(S): S._now=None; S.p=Puppet(S,'assets/cut/fool/motley')
def pic(S,f):
    g=next((x for k in range(400) for x in(f-k,f+k) if x>=0 and os.path.exists(f'{F3}{x:05d}.png')),None)
    if S._now and S._now[0]==g: return S._now[1]
    a=cv2.imread(f'{F3}{g:05d}.png')
    if a.shape[1]<1920: a=cv2.resize(a,(1920,1080),interpolation=cv2.INTER_LANCZOS4); b=cv2.GaussianBlur(a,(0,0),1.6); a=cv2.addWeighted(a,1.42,b,-.42,0)          # draft pictures are 1280 wide
    a=cv2.cvtColor(a,cv2.COLOR_BGR2RGB)
    if S._now: S._now[1].release(); S._texs.pop('f39',None)
    t=S.tex(np.ascontiguousarray(np.dstack([a,np.full(a.shape[:2],255,np.uint8)])),key='f39'); S._now=(g,t); return t
def draw(S,t):
    f=min(A.N-1,int(round(t*24))); S.camera(0,0,0,1,0); n=f//3
    P,face=A.himself(n)[:2]
    if not 3.75<t<A.T_SEE: S.p.draw(0,500,900,t=t,face=face,pose={k:sum(A._v(P,k)) for k in P if k in S.p.parts and not k.startswith('tas')},opacity=0.)          # not seen: only so that tools/acting.py can measure the wooden Fool
    S.sprite(pic(S,f),0,0,w=1920,screen=True)
    S.post.update(bloom=.20,vig=.24,paper=.20,sat=1.03,contrast=1.04)
