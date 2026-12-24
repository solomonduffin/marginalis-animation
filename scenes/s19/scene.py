"""s19 THE BOOK CLOSES, version 2, round 1. 0 to TN (7.0 s): the live page, lit through one big 3D still (the 'plate'). Then the 3D frames of version 1 with the live page laid in, seen in a new time (NV)."""
import os,sys,math; H_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H_,os.path.join(os.path.dirname(H_),'s01')]
from kit import *
import numpy as np
import path as PT
from book19 import Book
from margin import Margin,WAY,CRAWL,ON,LIP
DUR=16.0; TN=7.0; BACK=5.875          # TN: the first 3D frame; BACK: the one movement back begins: the snail stands whole on the table
import clock19 as CK
from clock19 import clock,EYES          # the clock of the 3D set. The 3D frames are numbered by the film of version 1 (1000 + number, made by book3d19.py); NV says which one is seen when
F3='out/frames3d/s19_f'
OUT=PT.film(PT.OUTAT)+CK.WAIT          # the candle is out, in the time of version 1: 14.17
def _nv():
    """film frame (from TN on) -> frame of version 1. Slow where a page lies open and where the snail does something, quick while leaves fly. Broken numbers: the frame before, moved on with the camera (Moved)"""
    V=[149.]
    def to(v,n,w=None): w=np.ones(n) if w is None else np.interp(np.linspace(0,1,n),*zip(*w)); V.extend(V[-1]+(v-V[-1])*np.cumsum(w)/w.sum())
    to(161,12); to(180,17); to(184,16,[(0,2.2),(.25,.5),(.75,.5),(1,3.)]); to(214,16); to(221,12,[(0,1.4),(1,1.)]); to(239,11); to(264,24); to(300,29); to(312,8); to(318,7); V.extend([318.]*6); to(321,3); to(330,7); to(336,7); V.extend([336.]*5); to(339,4); V.extend([339.]*5); to(351,13); V+= [351.]*60; return V
NV=_nv()
def v1(t):
    """film time -> time of version 1"""
    k=int(round((t-TN)*24)); return NV[max(0,min(len(NV)-1,k))]/24
def FILM(n): return next(TN+k/24 for k,v in enumerate(NV) if v>=n-1e-6)          # when frame n of version 1 is first seen
OUTF=FILM(OUT*24); BLOW=FILM(337.)          # the candle is out; the snail blows
FOOT=(-30.,885.,1.36); IN0,IN1=.08,1.15; EDGE=(-32.,1143.,1.25); DN0,DN1=4.0,5.125          # Fool, snail and the last hole; then a little down with the snail: the foot of the page and the table
def view(t):
    """middle and scale of the picture (page units): the whole page of scene 18; in to its foot; it stands; one slow movement back, which goes on without a stop in the 3D frames (V1: their speed at the first of them)"""
    a,b,e=(0.,80.,.4655),FOOT,EDGE; l0,l1,l2=[math.log(v) for v in(a[2],b[2],.405)]; le=math.log(e[2]); V1=.52
    if t<BACK:
        q=PT.pr(t,IN0,IN1); u=PT.smr(q)*.35+PT.sm(q)*.65; z=math.exp(PT.mix(l0,l1,u)); k=(1/z-1/a[2])/(1/b[2]-1/a[2]); d=PT.sm(PT.pr(t,DN0,DN1)); return PT.mix(PT.mix(a[0],b[0],k),e[0],d),PT.mix(PT.mix(a[1],b[1],k),e[1],d),math.exp(PT.mix(math.log(z),le,d))
    T=TN-BACK; u=PT.pr(t,BACK,TN); z=math.exp(le+(l2-le)*(3*u*u-2*u**3)+(-V1*T)*(u**3-u*u)); k=(1/z-1/e[2])/(1/.405-1/e[2]); return PT.mix(e[0],0.,k),PT.mix(e[1],80.,k),z
def flat19(t):
    x,y,z=view(t); P=PT.s19(PT.T3); P.update(el=math.pi/2,az=0.,dist=PT.zd(z),target=(*PT.pg(x,y),PT.H)); return P
def hare(p):
    """the hare beside him stands and looks out of the page"""
    return dict(armR=-4,head=1.5*math.sin(p*1.7),earL=3*math.sin(p*1.9),earR=-3*math.sin(p*1.9+1)),'front',dict(hide=('horn',))
def child(S,t):
    """the child of scene 4 stands behind him with its hand on his sleeve: it smiles, and blinks now and then. (scenes/s18/child18.py home() has more faces than one can read here)"""
    c=S.X.CH; p=step(t+1e-4); c.put(S,c.XH,float(c.LY.by(c.XH))+5,'reach','wink' if p in(1.375,4.75) else 'smile',1+.8*math.sin(p*1.3+.6),2*math.sin(p*1.6),0,0)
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
        try: import pagecast; X=pagecast._load('s18_page',D18+'/scene.py'); X.fullpage; X.setup(S); S.X=X; cream(X.VA.s02); old=S.cast.p_rabbitB; S.cast.p_rabbitB=lambda p,mv: old(p,mv) if S.t19<.875 else hare(step(S.t19))
        except Exception as e: raise SystemExit(f'the kept page of scene 18 ({D18}) cannot be loaded: {e!r}. Run scenes/s19/keep18.py again (S19BAKED=1: the old baked page)')
    S.mg=Margin(S); S.book=Book(S,os.environ.get('S19DIR',F3+',out/frames3d/s19_r2,out/frames3d/s19,out/frames3d/s19_rough').split(','),PAGE); S.book.film=F3; S.moved=Moved(S); S.book.old=lambda n:int(round(clock(n/24)*24)); S.pt=S.tex(PAGE); _way(S); S.wood=S.tex('assets/plates/s18/wood.jpg' if os.path.exists('assets/plates/s18/wood.jpg') else 'assets/plates/s01/wood.jpg'); S.plate=S.book.load(PLATE) if os.path.exists(PLATE) else None
def _way(S):
    """the way of the snail goes on over the table as the wet way of the 3D set. Two books of places: page units of the big light picture (W2) and the place in the 3D set (W3)"""
    from margin import path; import slime; L=PT.plate(); to2=lambda q:(lambda v:(v[0]/PT.ZP,40+v[1]/PT.ZP))(PT.project(L,tuple(float(c) for c in q))); R=slime.RB[:,4]; Q=np.array([to2(q) for q in R]); i=int(np.argmax(Q[:,0]<-300)); S.mg.way=path(Q[i::16])
def from2(L,q):
    """place on the big light picture -> place on the table (z 0)"""
    c,r,u,b=PT.eye(L); f=L['lens']/36*1920; k=c[2]/f; return c[0]+q[0]*PT.ZP*k,c[1]-(q[1]-40)*PT.ZP*k,0.
class Moved:
    """3D frame for the version 1 time v (frames): the frame before it, moved on with the camera as the plane of the open page moves"""
    def __init__(s,S): s.S=S; s.t=(); s.k=None
    def __call__(s,v):
        if s.k==round(v,4): return s.t
        import cv2; B=s.S.book; n=int(math.floor(v+1e-6)); n=min(n,LASTF); n-=304<n<337 and n%2; o=min(clock(v/24),PT.TEND)
        if os.path.exists(f'{F3}/{1000+n:05d}.npz'): f,oo=1000+n,min(clock(n/24),PT.TEND)
        else:
            f=int(math.floor(o*24+1e-6))
            while f>264 and not any(os.path.exists(f'{d}/{f:05d}.npz') for d in B.dirs): f-=1          # never the mean of two neighbours: it shows every drawing twice
            oo=f/24
        a,g=B.raw(f); h,w=a.shape[:2]
        if abs(o-oo)>1e-4 and n<304:
            pts=[(.05,-.45,PT.H*.8),(1.38,-.45,PT.H*.8),(1.38,.45,PT.H*.8),(.05,.45,PT.H*.8)]; J=[np.float32([[q[0]*w/1920+w/2,q[1]*w/1920+h/2] for q in (PT.project(PT.s19(c),p) for p in pts)]) for c in(oo,o)]; M=cv2.getPerspectiveTransform(*J)
            wp=lambda i,b:cv2.warpPerspective(i,M,(w,h),flags=cv2.INTER_LINEAR,borderMode=b); a=wp(a.astype(np.float32),cv2.BORDER_REFLECT_101).astype(np.float16); g=np.clip(wp(g.astype(np.float32),cv2.BORDER_REFLECT_101),0,65535).round().astype(np.uint16)
        for q in s.t: q.release()
        c=s.S._gl; s.t=(c.texture((w,h),3,np.ascontiguousarray(a).tobytes(),dtype='f2',alignment=2),c.texture((g.shape[1],g.shape[0]),3,np.ascontiguousarray(g).tobytes(),dtype='nu2',alignment=2)); s.k=round(v,4)
        for q in s.t: q.repeat_x=q.repeat_y=False
        return s.t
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
def table(S,t):
    """2D part: the wet way of the snail on the wood"""
    p=step(t)
    if p<CRAWL: return
    w=float(np.interp(p,*zip(*WAY)))-60.
    if w>0: l,P=S.mg.way; S.mg.wet(P,l,w,lambda q:(q,1.),LIP,9e9,1.)
def table3(S,t,P,v):
    """3D frames: the same way, seen by the 3D camera; from frame 203 on the set has it itself (slime.py)"""
    k=1-PT.sm(PT.pr(v,304,312)); far=1-PT.sm(PT.pr(v,212,224))
    if k<=0: return
    L=PT.plate(); l,Q=S.mg.way; w=float(np.interp(step(t),*zip(*WAY)))-60.; f=P['lens']/36*1920
    def proj(q):
        z=[PT.project(P,from2(L,c)) for c in q]; return np.array([(a[0],a[1]) for a in z]),np.array([f/a[2] for a in z])*L['dist']/(L['lens']/36*1920)*PT.ZP*1.09
    S.mg.wet(Q,l,w,proj,LIP,9e9,k*.9,u1=620.+900.*far)
def cross3(S,t,P):
    """the painted snail on the table while the 3D camera already goes back: it creeps out of the picture to the left"""
    p=step(t); l,Q=S.mg.way; w=float(np.interp(p,*zip(*WAY))); a=[float(np.interp(w,l,Q[:,i])) for i in(0,1)]; q=PT.project(P,from2(PT.plate(),a)); z=.405*2.98/q[2]*1.02
    if q[1]>760 or w>l[-1]-20 or P['el']<.86: return
    C=(a[0]-q[0]/z,a[1]-q[1]/z,z); S.camera(C[0],C[1],0,C[2]); S.mg.cross(t,C,1.25); S.camera()
def breath(S,d,P):
    """what the snail blows: thin pale threads from its mouth to the flame. The flame bends, then it is out"""
    a=PT.project(P,SNOUT); b=PT.project(P,PT.flame_pos(P)); A,B_=np.array(a[:2])+BR,np.array(b[:2])+np.array([0,-6.]); D=B_-A; N=np.array([-D[1],D[0]])/np.hypot(*D); r=np.random.default_rng(3); E=PT.sm(PT.pr(d,0,.30)); k=min(1.,d*14)*(1-PT.sm(PT.pr(d,.40,.72)))
    n=420; u=np.linspace(0,1,n); head=E*1.06; tail=1.05*PT.sm(PT.pr(d,.28,.70)); env=np.clip((head-u)/.12,0,1)*np.clip((u-tail)/.16,0,1); bow=N*(-46*np.sin(math.pi*u))[:,None]          # it rises in a bow, clear of the book
    for j in range(5):
        c=(j-2)/2.; q=A+D*u[:,None]+bow+N*(c*(5+30*u)+(4+9*u)*np.sin(u*7+j*1.7-d*13))[:,None]; on=env*(.55+.45*np.sin(u*9+j*2.1-d*17)); S.points(q,3.4+5.*u,np.stack([np.full(n,1.),np.full(n,.88),np.full(n,.70),.12*k*on],1),blend='add')
    S.points(A+D*u[:,None]+bow,26.+64.*u,np.stack([np.full(n,.95),np.full(n,.78),np.full(n,.56),.020*k*env],1),blend='add')
BR=np.array([4.,26.]); FADE=15.5
def draw(S,t):
    sm,pr=PT.sm,PT.pr; S.t19=t
    S.T=(S.X.DUR if S.X else 30.)+t          # the shaders (rays of the pinhole, glints of the gold) go on from the end of scene 18 without a jump
    if t<TN-1e-6:
        P=flat19(t); C=cam2(S,P)
        with S.group(keep=True) as g: live(S,t,C)
        if S.plate is None: S.layer(g); S.mg.glow(t); return
        L=PT.plate(); k=P['dist']/L['dist']; f=2666.667/L['dist']; win=(.5+(P['target'][0]-L['target'][0])*f/1920,.5-(P['target'][1]-L['target'][1])*f/1080,k)
        flat=1-sm(pr(t,.05,1.05)); near=sm(pr(t,.6,1.7))*(1-sm(pr(t,BACK,TN))); fl=1+(.06*math.sin(t*5.1)*math.sin(t*1.9)+.025*math.sin(t*13.))*(1-sm(pr(t,BACK,TN)))
        S.book.draw(t,P,f=S.plate,page=g['tex'],mini=False,ex=EX*fl*(1+.48*near),flat=flat+(1-flat)*(.10+.06*near),ana=1.,win=win,scr=1.,gold=.7*(1-flat),dust=.8*(1-flat)); cam2(S,P); table(S,t); S.mg.cross(t,C,1.25); S.mg.glow(t)
        mx=lambda u,v:u+(v-u)*flat; S.post.update(paper=mx(0.,.18),bloom=mx(.45,.55),vig=mx(.25,.35),grain=mx(.020,.022),sharpen=mx(.10,.12),vcol=(mx(.30,.42),mx(.24,.30),mx(.20,.22))); return
    tp=t; t=v1(tp); v=t*24          # tp: the time of the film and of the live page; from here on t is the time of version 1
    o=clock(t); P=PT.s19(min(o,PT.TEND)); pg=None; hold=1. if 300<v<=336 else 0.; f=S.moved(v)
    if o<13.3:
        with S.group(keep=True) as g: live(S,tp,(0,80,.4655)); S.mg.glow(tp,.8)
        pg=g['tex']; pg.build_mipmaps(); pg.filter=(9987,9729)
    # the last light: the board is shut -> a warm pool on the snail; the candle goes out -> the ember still finds it; it is the last thing we see
    late=sm(pr(o,16.8,18.4)); gone=sm(pr(tp,OUTF-.06,OUTF+.30)); q=PT.project(P,SNP) if late>0 else None; px=2666.7/q[2] if q else 1.; sx,sy=(q[0]/1920+.5,q[1]/1080+.5) if q else (0,0)
    fl=PT.flick(tp) if hold>0 else 1.; P['flame']*=1+(fl-1)*hold; B=S.book
    dim=1-sm(pr(tp,FADE,DUR-2/24)); after=1-.30*sm(pr(tp,OUTF+.10,OUTF+.45)); spot=(sx,sy,.44*px/1000,sm(pr(tp,OUTF-.1,OUTF+.1))); pool=(sx,sy,.62*px/1080,late*(.40+2.6*gone)); poolc=(1.,.72-.10*gone,.42-.14*gone)          # the candle is out: the snail stays in the glow of the ember until it lies, then black
    if v<240: a=PT.project(P,(PT.PW*.52,-.05,PT.H)); k=sm(pr(v,205,214))*(1-sm(pr(v,226,238))); pool=(a[0]/1920+.5,a[1]/1080+.5,.42,1.15*k); poolc=(1.,.80,.52)          # the last opened page, a crowd in the margin: the candle finds it
    S.camera(); B.draw(o,P,f=f,page=pg,mini=False,ex=(EX+(1.35-EX)*sm(pr(o,PT.T3,14.)))*(1+.55*(fl-1)*hold)*(1+1.1*sm(pr(tp,OUTF+.1,OUTF+.5))),flat=.10*(1-sm(pr(o,11,12.5))),night=after,gold=.7,thud=PT.THUD19+.02 if o>16 else None,grp=1.,dust=1.,side=1.,spot=spot,pool=pool,poolc=poolc,emb=1.)
    S.camera(); table3(S,tp,P,v)
    if tp<ON+3.: cross3(S,tp,P)
    if 0<=tp-BLOW<.75: breath(S,tp-BLOW,P)
    for n,c in enumerate(PT.CLICKS):          # the clasps catch the light as they click home
        d=tp-FILM(PT.film(c)*24)
        if 0<=d<.30: a=PT.project(P,CLASP[n]); k=math.exp(-d*11); S.points([a[:2]]*2,[70,17],[(1.,.60,.24,.42*k),(1.5,1.15,.7,.95*k)],blend='add')
    if tp>OUTF+.03: B.smoke(PT.OUTAT+tp-OUTF,PT.s19(PT.TEND),PT.OUTAT+.05,1.,life=.8,em=1.)
    S.post.update(fade=1-dim)
LASTF=351; SNOUT=(.55-.80*math.cos(math.radians(31))+.655*math.sin(math.radians(31)),-.80*math.sin(math.radians(31))-.655*math.cos(math.radians(31)),.19)          # the last 3D frame (then nothing moves any more); the mouth of the snail when it blows
SNP=(.55-.93*math.cos(math.radians(31))+.80*math.sin(math.radians(31)),-.93*math.sin(math.radians(31))-.80*math.cos(math.radians(31)),.08); NOD=(.09,-.11);          # the middle of the snail on the table; from there to its horns
CLASP=[(PT.HX+PT.BW*.93,(.5-.73)*PT.BH,PT.H+PT.BT+.01),(PT.HX+PT.BW*.93,(.5-.27)*PT.BH,PT.H+PT.BT+.01)]
EX=1.80
