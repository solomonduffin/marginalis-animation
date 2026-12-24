"""s19 THE BOOK CLOSES. 0 to T3: the live page, lit through one big 3D still (the 'plate'). T3 to the end: 3D frames from scenes/s01/book3d.py with the live page laid in."""
import os,sys,glob; H_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H_,os.path.join(os.path.dirname(H_),'s01')]
from kit import *
import numpy as np
import path as PT
from book2d import Book
from margin import Margin
DUR=21.0
PAGE=next(p for p in('assets/plates/s19/page_s18.png','assets/plates/s19/page_standin.png','assets/plates/s01/page_ivy.png') if os.path.exists(p)); REAL='s18' in PAGE     # page_s18.png is made by pagebake.py from scene 18 itself
PLATE='assets/plates/s19/plate.npz'
def setup(S):
    """The page is scene 18's own, alive (its fullpage()). If that scene cannot be loaded: the baked page with the people drawn over it."""
    S.X=S.cast=None
    if os.path.exists('scenes/s18/scene.py') and not os.environ.get('S19BAKED'):
        sys.path.insert(0,'scenes/s18')
        try: import pagecast; X=pagecast._load('s18_page','scenes/s18/scene.py'); X.fullpage; X.setup(S); S.X=X
        except Exception as e: print('scene 18 not usable, baked page instead:',repr(e)); S.X=None; S.cast=pagecast.Cast(S) if REAL else None
    S.mg=Margin(S); S.book=Book(S,os.environ.get('S19DIR','out/frames3d/s19,out/frames3d/s19_rough').split(','),PAGE); S.pt=S.tex(PAGE); S.wood=S.tex('assets/plates/s18/wood.jpg' if os.path.exists('assets/plates/s18/wood.jpg') else 'assets/plates/s01/wood.jpg'); S.plate=S.book.load(PLATE) if os.path.exists(PLATE) else None
def cam2(S,P):
    C=((P['target'][0]-PT.FC[0])*2320,-(P['target'][1]-PT.FC[1])*2320,50/36*1920/P['dist']/2320); S.camera(C[0],C[1],0,C[2]); return C
def live(S,t,C):
    """C: page point in the middle of the picture, and the scale"""
    g=1+.0085*PT.sm(PT.pr(t,.5,2.6))          # a hair larger, so that the torn edge of the painting falls on the real edge of the leaf
    S.camera(C[0],C[1],0,C[2]); S.sprite(S.wood,0,80,w=5200)
    if S.X: S.sprite(S.vel,0,80,w=3300*g,shadow=.55 if t<3 else 0,shadow_off=(10,18),shadow_blur=30); S.X.fullpage(S,28.+t,margin=False,c=(C[0]/g,80+(C[1]-80)/g,C[2]*g)); S.camera(C[0],C[1],0,C[2])
    else:
        S.sprite(S.pt,0,80,w=3300*g,shadow=.55 if t<3 else 0,shadow_off=(10,18),shadow_blur=30)
        if S.cast: S.cast.draw(S,28.+t,p=step(28.+t))
    S.mg.draw(t,veil=0. if REAL or S.X else 1.)
def draw(S,t):
    P=PT.s19(t); 
    if t<PT.T3:
        C=cam2(S,P)
        with S.group(keep=True) as g: live(S,t,C)
        if S.plate is None: S.layer(g); S.mg.glow(t); return
        P3=PT.s19(PT.T3); k=P['dist']/P3['dist']; f=2666.667/P3['dist']; win=(.5+(P['target'][0]-P3['target'][0])*f/1920,.5-(P['target'][1]-P3['target'][1])*f/1080,k)
        flat=1-PT.sm(PT.pr(t,.15,2.6)); S.book.draw(t,P,f=S.plate,page=g['tex'],mini=False,ex=EX*P['flame']/P3['flame']*(1+.30*PT.sm(PT.pr(t,1.,3.))*(1-PT.sm(PT.pr(t,9.2,11.)))),flat=flat+(1-flat)*(.10+.06*PT.sm(PT.pr(t,1.,3.))*(1-PT.sm(PT.pr(t,9.2,11.)))),ana=1.,win=win,scr=1.,gold=.7*(1-flat),dust=.8*(1-flat)); cam2(S,P); S.mg.glow(t)
        a=flat; mx=lambda u,v:u+(v-u)*a; S.post.update(paper=mx(0.,.18),bloom=mx(.45,.55),vig=mx(.25,.35),grain=mx(.020,.022),sharpen=mx(.10,.12),vcol=(mx(.30,.42),mx(.24,.30),mx(.20,.22))); return
    t3=min(t,PT.TEND); f=int(round(t3*24)); pg=None
    if t<13.3:
        with S.group(keep=True) as g: live(S,t,(0,80,.4655)); S.mg.glow(t,.8)
        pg=g['tex']; pg.build_mipmaps(); pg.filter=(9987,9729)
    after=1-PT.sm(PT.pr(t,19.45,20.5)); S.camera(); S.book.draw(t,P if t<PT.TEND else PT.s19(PT.TEND),f=f,page=pg,mini=False,ex=EX+(1.35-EX)*PT.sm(PT.pr(t,PT.T3,14.)),flat=.10*(1-PT.sm(PT.pr(t,11,12.5))),night=after,gold=.7,thud=PT.THUD19+.02 if t>16 else None,grp=1.,dust=1.,side=1.)
    if t>PT.OUTAT+.1: S.book.smoke(t,PT.s19(PT.TEND),PT.OUTAT+.15,1-PT.sm(PT.pr(t,20.0,20.85)))
    S.post.update(fade=PT.sm(PT.pr(t,20.45,20.85)))
EX=2.05
