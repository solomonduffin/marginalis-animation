"""s19 THE BOOK CLOSES. 0 to 6.4 s: the live page, lit through one big 3D still (the 'plate'). Then 3D frames from scenes/s01/book3d.py with the live page laid in."""
import os,sys,math; H_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H_,os.path.join(os.path.dirname(H_),'s01')]
from kit import *
import numpy as np
import path as PT
from book2d import Book
from margin import Margin
DUR=16.0
PAGE=next(p for p in('assets/plates/s19/page_s18.png','assets/plates/s19/page_standin.png','assets/plates/s01/page_ivy.png') if os.path.exists(p)); REAL='s18' in PAGE     # page_s18.png is made by pagebake.py from scene 18 itself
PLATE='assets/plates/s19/plate.npz'
def cream(m):
    """scene 02 now draws a cloud over its flock (a ramp from .1 to 2.6 s); on this page, as in the film of scene 18, the sheep stay cream"""
    if getattr(m,'_cream',0): return
    f,r=m.flock,m.ramp
    def flock(S,t):
        m.ramp=lambda u,a,b,*k: 0. if (a,b)==(.1,2.6) else r(u,a,b,*k)
        try: f(S,t)
        finally: m.ramp=r
    m.flock=flock; m._cream=1
def setup(S):
    """The page is scene 18's own, alive (its fullpage()). If that scene cannot be loaded: the baked page with the people drawn over it."""
    S._blm.repeat_x=S._blm.repeat_y=False          # or the glow of the bright page on the left comes in again at the right edge
    S.X=S.cast=None
    if os.path.exists('scenes/s18/scene.py') and not os.environ.get('S19BAKED'):
        sys.path.insert(0,'scenes/s18')
        try: import pagecast; X=pagecast._load('s18_page','scenes/s18/scene.py'); X.fullpage; X.setup(S); S.X=X; cream(X.VA.s02)
        except Exception as e: print('scene 18 not usable, baked page instead:',repr(e)); S.X=None; S.cast=pagecast.Cast(S) if REAL else None
    S.mg=Margin(S); S.book=Book(S,os.environ.get('S19DIR','out/frames3d/s19_r2,out/frames3d/s19,out/frames3d/s19_rough').split(','),PAGE); S.pt=S.tex(PAGE); S.wood=S.tex('assets/plates/s18/wood.jpg' if os.path.exists('assets/plates/s18/wood.jpg') else 'assets/plates/s01/wood.jpg'); S.plate=S.book.load(PLATE) if os.path.exists(PLATE) else None
def cam2(S,P):
    C=((P['target'][0]-PT.FC[0])*2320,-(P['target'][1]-PT.FC[1])*2320,50/36*1920/P['dist']/2320); S.camera(C[0],C[1],0,C[2]); return C
def live(S,t,C):
    """C: page point in the middle of the picture, and the scale"""
    g=1+.0085*PT.sm(PT.pr(t,.5,2.6))          # a hair larger, so that the torn edge of the painting falls on the real edge of the leaf
    S.camera(C[0],C[1],0,C[2]); S.mg.desk()
    if S.X: S.sprite(S.vel,0,80,w=3300*g,shadow=.55 if t<3 else 0,shadow_off=(10,18),shadow_blur=30); S.X.fullpage(S,S.X.DUR+t,margin=False,c=(C[0]/g,80+(C[1]-80)/g,C[2]*g)); S.camera(C[0],C[1],0,C[2])
    else:
        S.sprite(S.pt,0,80,w=3300*g,shadow=.55 if t<3 else 0,shadow_off=(10,18),shadow_blur=30)
        if S.cast: S.cast.draw(S,30.+t,p=step(30.+t))
    S.mg.draw(t,veil=0. if REAL or S.X else 1.)
def draw(S,t):
    sm,pr=PT.sm,PT.pr
    S.T=(S.X.DUR if S.X else 30.)+t          # the shaders (rays of the pinhole, glints of the gold) go on from the end of scene 18 without a jump
    if t<PT.T3N:
        P=PT.flat19(t); C=cam2(S,P)
        with S.group(keep=True) as g: live(S,t,C)
        if S.plate is None: S.layer(g); S.mg.glow(t); return
        L=PT.plate(); k=P['dist']/L['dist']; f=2666.667/L['dist']; win=(.5+(P['target'][0]-L['target'][0])*f/1920,.5-(P['target'][1]-L['target'][1])*f/1080,k)
        flat=1-sm(pr(t,.08,1.05)); near=sm(pr(t,1.4,2.5))*(1-sm(pr(t,5.16,PT.T3N))); fl=1+(.06*math.sin(t*5.1)*math.sin(t*1.9)+.025*math.sin(t*13.))*(1-sm(pr(t,5.2,PT.T3N)))
        S.book.draw(t,P,f=S.plate,page=g['tex'],mini=False,ex=EX*fl*(1+.48*near),flat=flat+(1-flat)*(.10+.06*near),ana=1.,win=win,scr=1.,gold=.7*(1-flat),dust=.8*(1-flat)); cam2(S,P); S.mg.glow(t)
        mx=lambda u,v:u+(v-u)*flat; S.post.update(paper=mx(0.,.18),bloom=mx(.45,.55),vig=mx(.25,.35),grain=mx(.020,.022),sharpen=mx(.10,.12),vcol=(mx(.30,.42),mx(.24,.30),mx(.20,.22))); return
    o=PT.clock(t); P=PT.s19(min(o,PT.TEND)); f=round(min(o,PT.TEND)*24,3); pg=None          # o: the clock of the 3D frames
    if o<13.3:
        with S.group(keep=True) as g: live(S,t,(0,80,.4655)); S.mg.glow(t,.8)
        pg=g['tex']; pg.build_mipmaps(); pg.filter=(9987,9729)
    after=1-.45*sm(pr(o,19.45,20.2))-.55*sm(pr(o,20.2,21.15)); S.camera(); S.book.draw(o,P,f=f,page=pg,mini=False,ex=EX+(1.35-EX)*sm(pr(o,PT.T3,14.)),flat=.10*(1-sm(pr(o,11,12.5))),night=after,gold=.7,thud=PT.THUD19+.02 if o>16 else None,grp=1.,dust=1.,side=1.)
    if 18.98<o<19.45: S.book.breath(o,P,(PT.SNOUT[0],PT.SNOUT[1],PT.SNOUT[2]),18.99)
    if o>PT.OUTAT+.1: S.book.smoke(o,PT.s19(PT.TEND),PT.OUTAT+.15,1-sm(pr(t,14.9,15.35)),life=1.6,em=.70)
    S.post.update(fade=sm(pr(t,15.0,15.35)))
EX=1.80
