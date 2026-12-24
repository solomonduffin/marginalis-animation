"""s19 THE BOOK CLOSES, version 2. 0 to TN (6.6 s): the live page, lit through one big 3D still (the 'plate'). Then the 3D frames with the live page laid in; from there on everything is version 1, SH seconds later, frame for frame."""
import os,sys,math; H_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H_,os.path.join(os.path.dirname(H_),'s01')]
from kit import *
import numpy as np
import path as PT
from book19 import Book
from margin import Margin
SH=10/24; DUR=16.0          # SH: so much later than in version 1 is everything from the first 3D frame on (the ten frames come from the black at the end)
TN=PT.T3N+SH; BACK=5.125          # the first 3D frame; the one movement back begins: the snail is over the edge
import clock19 as CK
from clock19 import clock,hold as holdk,WAIT,EYES          # the clock of the 3D set; from 6.2 s on there is one 3D frame for every frame of the film (out/frames3d/s19_f, 1000 + number of the frame; made by book3d19.py)
F3='out/frames3d/s19_f'
OUT=PT.film(PT.OUTAT)+WAIT          # the candle is out: 14.17
FOOT=(-140.,928.,1.09); IN0,IN1=.08,1.71          # the foot of the page with hare, Fool and snail, and a strip of the table: one picture, the camera stands still from IN1 to BACK
def view(t):
    """middle and scale of the picture (page units): the whole page of scene 18; in to its foot; it stands; one slow movement back, which goes on without a stop in the 3D frames (V1: their speed at the first of them)"""
    a,b=(0.,80.,.4655),FOOT; l0,l1,l2=[math.log(v) for v in(a[2],b[2],.405)]; V1=.52
    if t<BACK:
        q=PT.pr(t,IN0,IN1); u=PT.smr(q)*.35+PT.sm(q)*.65; z=math.exp(PT.mix(l0,l1,u)); k=(1/z-1/a[2])/(1/b[2]-1/a[2]); return PT.mix(a[0],b[0],k),PT.mix(a[1],b[1],k),z
    T=TN-BACK; u=PT.pr(t,BACK,TN); z=math.exp(l1+(l2-l1)*(3*u*u-2*u**3)+(-V1*T)*(u**3-u*u)); k=PT.sm(u); return PT.mix(b[0],0.,k),PT.mix(b[1],80.,k),z
def flat19(t):
    x,y,z=view(t); P=PT.s19(PT.T3); P.update(el=math.pi/2,az=0.,dist=PT.zd(z),target=(*PT.pg(x,y),PT.H)); return P
def hare(p):
    """the hare beside him stands and looks out of the page"""
    return dict(armR=-4,head=1.5*math.sin(p*1.7),earL=3*math.sin(p*1.9),earR=-3*math.sin(p*1.9+1)),'front',dict(hide=('horn',))
def child(S,t):
    """the child of scene 4 stands behind him with its hand on his sleeve: it smiles, and blinks now and then. (scenes/s18/child18.py home() has more faces than one can read here)"""
    c=S.X.CH; p=step(t+1e-4); c.put(S,c.XH,float(c.LY.by(c.XH))+5,'reach','wink' if p in(1.375,4.) else 'smile',1+.8*math.sin(p*1.3+.6),2*math.sin(p*1.6),0,0)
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
PIN='out/versions/s19_s18page4'          # the code of scene 18 (version 2) and of what it borrows from scenes 17, 2, 12, 13, kept by keep18.py: its last frame is the first frame of this scene. See NOTES.md: how to keep it again
def s18dir():
    """the page is the last frame of s18's newest final, from the kept code of that final, so that nobody's later work on scene 18 can move the join. S18LIVE=1: the page of scenes/s18 as it is now"""
    d='scenes/s18' if os.environ.get('S18LIVE') or not os.path.isdir(PIN) else PIN; print('page of scene 18 from',d,flush=True); return d
def setup(S):
    """The page is scene 18's own, alive (its fullpage()). If that scene cannot be loaded: the baked page with the people drawn over it."""
    S._blm.repeat_x=S._blm.repeat_y=False          # or the glow of the bright page on the left comes in again at the right edge
    S.X=S.cast=None
    if os.path.exists('scenes/s18/scene.py') and not os.environ.get('S19BAKED'):
        D18=s18dir(); sys.path.insert(0,D18)
        try: import pagecast; X=pagecast._load('s18_page',D18+'/scene.py'); X.fullpage; X.setup(S); S.X=X; cream(X.VA.s02); old=S.cast.p_rabbitB; S.cast.p_rabbitB=lambda p,mv: old(p,mv) if S.t19<.375 else hare(step(S.t19))
        except Exception as e: raise SystemExit(f'the kept page of scene 18 ({D18}) cannot be loaded: {e!r}. Run scenes/s19/keep18.py again (S19BAKED=1: the old baked page)')
    S.mg=Margin(S); S.book=Book(S,os.environ.get('S19DIR',F3+',out/frames3d/s19_r2,out/frames3d/s19,out/frames3d/s19_rough').split(','),PAGE); S.book.film=F3; S.book.old=lambda n:int(round(clock(n/24)*24)); S.pt=S.tex(PAGE); S.wood=S.tex('assets/plates/s18/wood.jpg' if os.path.exists('assets/plates/s18/wood.jpg') else 'assets/plates/s01/wood.jpg'); S.plate=S.book.load(PLATE) if os.path.exists(PLATE) else None
def cam2(S,P):
    C=((P['target'][0]-PT.FC[0])*2320,-(P['target'][1]-PT.FC[1])*2320,50/36*1920/P['dist']/2320); S.camera(C[0],C[1],0,C[2]); return C
def live(S,t,C):
    """C: page point in the middle of the picture, and the scale"""
    g=1+.0085*PT.sm(PT.pr(t,.1,1.65))          # a hair larger, so that the torn edge of the painting falls on the real edge of the leaf
    S.camera(C[0],C[1],0,C[2]); S.mg.desk()
    if S.X: S.sprite(S.vel,0,80,w=3300*g,shadow=.55 if t<3 else 0,shadow_off=(10,18),shadow_blur=30); S.X.fullpage(S,S.X.DUR+t,margin=False,c=(C[0]/g,80+(C[1]-80)/g,C[2]*g)); S.camera(C[0],C[1],0,C[2])
    else:
        S.sprite(S.pt,0,80,w=3300*g,shadow=.55 if t<3 else 0,shadow_off=(10,18),shadow_blur=30)
        if S.cast: S.cast.draw(S,30.+t,p=step(30.+t))
    S.mg.draw(t,veil=0. if REAL or S.X else 1.)
    if S.X and hasattr(S.X,'CH'): child(S,t)
def draw(S,t):
    sm,pr=PT.sm,PT.pr; S.t19=t
    S.T=(S.X.DUR if S.X else 30.)+t          # the shaders (rays of the pinhole, glints of the gold) go on from the end of scene 18 without a jump
    if t<TN-1e-6:
        P=flat19(t); C=cam2(S,P)
        with S.group(keep=True) as g: live(S,t,C)
        if S.plate is None: S.layer(g); S.mg.glow(t); return
        L=PT.plate(); k=P['dist']/L['dist']; f=2666.667/L['dist']; win=(.5+(P['target'][0]-L['target'][0])*f/1920,.5-(P['target'][1]-L['target'][1])*f/1080,k)
        flat=1-sm(pr(t,.05,1.05)); near=sm(pr(t,.6,1.7))*(1-sm(pr(t,BACK,TN))); fl=1+(.06*math.sin(t*5.1)*math.sin(t*1.9)+.025*math.sin(t*13.))*(1-sm(pr(t,BACK,TN)))
        S.book.draw(t,P,f=S.plate,page=g['tex'],mini=False,ex=EX*fl*(1+.48*near),flat=flat+(1-flat)*(.10+.06*near),ana=1.,win=win,scr=1.,gold=.7*(1-flat),dust=.8*(1-flat)); cam2(S,P); S.mg.cross(t,C); S.mg.glow(t)
        mx=lambda u,v:u+(v-u)*flat; S.post.update(paper=mx(0.,.18),bloom=mx(.45,.55),vig=mx(.25,.35),grain=mx(.020,.022),sharpen=mx(.10,.12),vcol=(mx(.30,.42),mx(.24,.30),mx(.20,.22))); return
    tp=t; t=round((t-SH)*24)/24 if abs((t-SH)*24-round((t-SH)*24))<1e-3 else t-SH          # tp: the time of the page; from here on t is the time of version 1
    o=clock(t); P=PT.s19(min(o,PT.TEND)); f=round(min(o,PT.TEND)*24,3); f=float(round(f)) if 288<=f<440 else f; pg=None; hold=holdk(t); n3=1000+min(int(round(t*24)),LASTF); n3-=304<n3-1000<337 and n3%2; new=os.path.exists(f'{F3}/{n3:05d}.npz')          # o: the clock of the 3D frames
    if new: f=float(n3)
    if o<13.3:
        with S.group(keep=True) as g: live(S,tp,(0,80,.4655)); S.mg.glow(tp,.8)
        pg=g['tex']; pg.build_mipmaps(); pg.filter=(9987,9729)
    # the last light: the board is shut -> a warm pool on the snail; the candle goes out -> the ember still finds it; it is the last thing we see
    late=sm(pr(o,16.8,18.4)); gone=sm(pr(t,OUT-.06,OUT+.30)); q=PT.project(P,SNP) if late>0 else None; px=2666.7/q[2] if q else 1.; sx,sy=(q[0]/1920+.5,q[1]/1080+.5) if q else (0,0)
    fl=PT.flick(t*1.0) if hold>0 else 1.; P['flame']*=1+(fl-1)*hold; B=S.book
    after=1-.62*sm(pr(t,OUT+.25,OUT+.75))-.38*sm(pr(t,OUT+.55,OUT+1.15)); last=1-sm(pr(t,15.0,15.62))
    S.camera(); B.draw(o,P,f=f,page=pg,mini=False,ex=(EX+(1.35-EX)*sm(pr(o,PT.T3,14.)))*(1+.55*(fl-1)*hold),flat=.10*(1-sm(pr(o,11,12.5))),night=after,gold=.7,thud=PT.THUD19+.02 if o>16 else None,grp=1.,dust=1.,side=1.,
        spot=(sx,sy,.40*px/1000*1.0,last*sm(pr(t,OUT-.1,OUT+.1))),pool=(sx,sy,.62*px/1080,late*(.40+1.5*gone)),poolc=(1.,.72-.10*gone,.42-.14*gone),
        sway=(0.,0.) if new else (.010*hold*(PT.nz(t*1.6,31)+.5*PT.nz(t*4.3,32)),.006*hold*PT.nz(t*2.2,33)),nod=(0.,0.,.1,0.) if new else (sx+NOD[0]*px/1920,sy+NOD[1]*px/1080,.17*px/1080,.0024*hold*math.sin((t-EYES)*4.2)),emb=1-sm(pr(t,14.70,15.20)))
    if hold>0 and not new:          # the flame stands in its two black eyes
        sw=.0024*1920*.78*hold*math.sin((t-EYES)*4.2); tw=hold*(.80+.20*fl); S.points([(692-960+sw+2.5,758-540-3),(692-960+sw+2.5,789-540-3)],[7.,7.],[(1.7,1.25,.75,.95*tw)]*2,blend='add'); S.points([(692-960+sw,758-540),(692-960+sw,789-540)],[26.,26.],[(1.,.55,.20,.16*tw)]*2,blend='add')
    if clock(t)>18.98 and o<19.45 and t<OUT+.4: B.breath(o,P,SNOUT,18.99)
    for n,c in enumerate(PT.CLICKS):          # the clasps catch the light as they click home
        d=t-PT.film(c)
        if 0<=d<.30: a=PT.project(P,CLASP[n]); k=math.exp(-d*11); S.points([a[:2]]*2,[70,17],[(1.,.60,.24,.42*k),(1.5,1.15,.7,.95*k)],blend='add')
    if t>OUT+.03: B.smoke(PT.OUTAT+t-OUT,PT.s19(PT.TEND),PT.OUTAT+.05,1-sm(pr(t,14.75,15.25)),life=.8,em=1.5)
    S.post.update(fade=sm(pr(t,15.25,15.65)))
LASTF=351; SNOUT=(.55-.80*math.cos(math.radians(31))+.655*math.sin(math.radians(31)),-.80*math.sin(math.radians(31))-.655*math.cos(math.radians(31)),.19)          # the last 3D frame (then nothing moves any more); the mouth of the snail when it blows
SNP=(.55-.93*math.cos(math.radians(31))+.80*math.sin(math.radians(31)),-.93*math.sin(math.radians(31))-.80*math.cos(math.radians(31)),.08); NOD=(.09,-.11);          # the middle of the snail on the table; from there to its horns
CLASP=[(PT.HX+PT.BW*.93,(.5-.73)*PT.BH,PT.H+PT.BT+.01),(PT.HX+PT.BW*.93,(.5-.27)*PT.BH,PT.H+PT.BT+.01)]
EX=1.80
