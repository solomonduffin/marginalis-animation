"""s38 TWO DOORS, 9 s. Two doors, waves of gold, seven of him where they strengthen each other. Pictures from Blender (r38.py -> out/frames3d/s38/NNNNN.png, number = film frame), played here and graded like s37, s39 and s40. Clock: act38.py. See NOTES.md"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import cv2
from kit import *
import numpy as np, act38 as A
DUR=A.DUR; F3=os.environ.get('S38F','out/frames3d/s38')+'/'
def setup(S): S._now=None; S.p=Puppet(S,'assets/cut/fool/motley')
def pic(S,f):
    g=next((x for k in range(216) for x in(f-k,f+k) if x>=0 and os.path.exists(f'{F3}{x:05d}.png')),None)
    if S._now and S._now[0]==g: return S._now[1]
    a=cv2.imread(f'{F3}{g:05d}.png')
    if a.shape[1]<1920: a=cv2.resize(a,(1920,1080),interpolation=cv2.INTER_LANCZOS4); b=cv2.GaussianBlur(a,(0,0),1.6); a=cv2.addWeighted(a,1.42,b,-.42,0)          # draft pictures are 1280 wide
    a=cv2.cvtColor(a,cv2.COLOR_BGR2RGB)
    if S._now: S._now[1].release(); S._texs.pop('f38',None)
    t=S.tex(np.ascontiguousarray(np.dstack([a,np.full(a.shape[:2],255,np.uint8)])),key='f38'); S._now=(g,t); return t
def draw(S,t):
    f=min(215,int(round(t*24))); S.camera(0,0,0,1,0); q=A.act(f//3)[0].get(3)
    if q: S.p.draw(0,500,900,t=t,face=q['face'],pose={k:(sum(v) if isinstance(v,tuple) else v) for k,v in q['pose'].items() if k in S.p.parts and not k.startswith('tas')},opacity=0.)          # not seen: only so that tools/acting.py can measure the wooden Fool
    S.sprite(pic(S,f),0,0,w=1920,screen=True)
    S.post.update(bloom=.20,vig=.24,paper=.20,sat=1.03,contrast=1.04,expo=.8,gain=(1.25,1.235,1.22))          # .8 and back: else the grade squeezes everything above .8 and the light of the doors turns olive
