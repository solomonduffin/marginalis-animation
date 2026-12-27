"""s19 THE BOOK CLOSES, version 3, round 2. Two clocks: t is the film; OT(t) is the OLD clock (version 2), in which all events, the kept 3D pictures and the notes in the code are counted.
0 to TN (old clock): the live page, lit through one big 3D still (the 'plate'). Then 3D frames made for the one movement back (pull19.py, out/frames3d/s19_p) with the live page laid in; from TJ on the pictures of version 1 in the time NV, with the snail of round 2 laid over them (a box of whole picture, out/frames3d/s19_sl/1*.npz).
The snail: paper up to the edge of the leaf (margin.py), living from there on (3D, book3d19.py mode s19snail, out/frames3d/s19_sn); both lie on the same line (walk19.py). From TJ on it is in the 3D pictures themselves."""
import os,sys,math; H_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H_,os.path.join(os.path.dirname(H_),'s01')]
from kit import *
import numpy as np
import path as PT, pull19 as QP, jokes19 as JO, walk19 as WK, margin as MG, snailgeo as SG
from pull19 import NV,v1,BACK,TN,TJ
from book19 import Book
from margin import Margin,LIP,CRAWL
DUR=16.0
SN='out/frames3d/s19_sl'; FQ='out/frames3d/s19_q'          # the living snail of version 3, round 2; the new pictures of the movement back, one for each film frame
_OT=QP.OTF          # pull19.py: film frame -> frame of the old clock
def OT(t): k=t*24; n=int(math.floor(k+1e-6)); return (_OT[max(n,0)]+(k-n))/24 if n>=0 else t
BK_=QP.BACK-6/24          # film time at which the movement back begins
import clock19 as CK
from clock19 import clock
F3='out/frames3d/s19_f'; FP='out/frames3d/s19_p'          # version 1 (1000 + number of ITS film frame); round 2 (1000 + number of the film frame)
OUT=PT.film(PT.OUTAT)+CK.WAIT          # the candle is out, in the time of version 1: 14.17
def FILM(n): return next(7.+k/24 for k,v in enumerate(NV) if v>=n-1e-6)          # when frame n of version 1 is first seen
OUTF=FILM(OUT*24); BLOW=FILM(337.)          # the candle is out; the snail blows
FOOT=(-92.,893.,1.42); NEAR=(208.,896.,1.66); EDGE=QP.E_; IN0,IN1=.25,1.40; PU0,PU1=.95,2.75; DN0,DN1=3.85,5.35          # film time. Fool, snail and the last hole; on and closer, slowly: the snail and the hole alone; then down with the snail: the foot of the page, the Fool, the table
def view(t):
    """middle and scale of the picture (page units), t: film time: the whole page of scene 18; in to its foot and, slower, on to the last hole; down with the snail; then the one movement back (pull19.py), which goes on without a stop in the 3D frames"""
    if t>=BK_: return QP.flat(OT(t))
    a,b,n,e=(0.,80.,.4655),FOOT,NEAR,EDGE; l0,l1,l2,l3=[math.log(v[2]) for v in(a,b,n,e)]; q=PT.pr(t,IN0,IN1); u=PT.smr(q)*.35+PT.sm(q)*.65; w=PT.smr(PT.pr(t,PU0,PU1))*.5+PT.sm(PT.pr(t,PU0,PU1))*.5; d=PT.smr(PT.pr(t,DN0,DN1)); z0=math.exp(PT.mix(l0,l1,u)); k=(1/z0-1/a[2])/(1/b[2]-1/a[2]); z=math.exp(PT.mix(math.log(z0)+(l2-l1)*w,l3,d))
    return PT.mix(PT.mix(a[0],b[0],k)+(n[0]-b[0])*w,e[0],d),PT.mix(PT.mix(a[1],b[1],k)+(n[1]-b[1])*w,e[1],d),z
def flat19(t):
    x,y,z=view(t); P=PT.s19(PT.T3); P.update(el=math.pi/2,az=0.,dist=PT.zd(z),target=(*PT.pg(x,y),PT.H)); return P
def lower(t):
    """the table lies lower than the page: while the camera goes away the two shrink differently. 1 until BACK, right at TN, so that nothing jumps at the first 3D frame"""
    d,D=PT.zd(QP.flat(TN-1e-4)[2]),PT.zd(PT.ZP); return 1+((D/(D+PT.H))/(d/(d+PT.H))-1)*PT.sm(PT.pr(OT(t),BACK,TN))
def hare(p):
    """the hare beside him stands and looks out of the page"""
    return dict(armR=-4,head=1.5*math.sin(p*math.pi/2),earL=3*math.sin(p*math.pi/2+.4),earR=-3*math.sin(p*math.pi/2+1.4)),'front',dict(hide=('horn',))
def child(S,t):
    """the child of scene 4 stands behind him with its hand on his sleeve: it smiles, and blinks now and then. (scenes/s18/child18.py home() has more faces than one can read here)"""
    JO.front(S,S.X,t); c=S.X.CH; p=step(t+1e-4); y=float(c.LY.by(c.XH))+5; ln=1+.8*math.sin(p*1.3+.6); r=math.radians(ln); n=955*c.H/1000.; S.sprite('assets/cut/s08/flower.png',c.XH+math.sin(r)*n+16,y-math.cos(r)*n-38,h=112.,anchor=(372/560,640/960),rot=ln*.5+2*math.sin(p*1.6)+16,shadow=.35,shadow_off=(4,6),shadow_blur=6,rim=.25)          # the poet's daisy in its cap, as in child18.home()
    c.put(S,c.XH,y,'reach','wink' if p in(1.375,4.75) else 'smile',1+.8*math.sin(p*1.3+.6),2*math.sin(p*1.6),0,0)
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
        try: import pagecast; X=pagecast._load('s18_page',D18+'/scene.py'); X.fullpage; X.setup(S); S.X=X; JO.ring(X,X.OLD); cream(X.VA.s02); old=S.cast.p_rabbitB; S.cast.p_rabbitB=lambda p,mv: old(p,mv) if S.t19<.875 else hare(step(S.t19))
        except Exception as e: raise SystemExit(f'the kept page of scene 18 ({D18}) cannot be loaded: {e!r}. Run scenes/s19/keep18.py again (S19BAKED=1: the old baked page)')
    S.mg=Margin(S); S.book=Book(S,os.environ.get('S19DIR',F3+',out/frames3d/s19_r2,out/frames3d/s19,out/frames3d/s19_rough').split(','),PAGE); S.book.film=F3; S.moved=Moved(S); S.book.old=lambda n:int(round(clock(n/24)*24)); S.pt=S.tex(PAGE); S.wood=S.tex('assets/plates/s18/wood.jpg' if os.path.exists('assets/plates/s18/wood.jpg') else 'assets/plates/s01/wood.jpg'); S.plate=S.book.load(PLATE) if os.path.exists(PLATE) else None; S.woodc=_wood(S)
def _wood(S):
    """the wood at the foot of the page, four times finer than the big light picture, brought to its light"""
    p='assets/plates/s19/wood_close.npz'
    if not os.path.exists(p): return None
    import cv2; z=np.load(p); W=z['rgb'].astype(np.float32); b=[float(v) for v in z['box']]; L=np.load(PLATE)['rgb'].astype(np.float32); h,w=L.shape[:2]; C=cv2.warpAffine(L,np.float64([[w*(b[1]-b[0])/480,0,b[0]*w],[0,h*(b[3]-b[2])/120,b[2]*h]]),(480,120),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE); g=lambda i:cv2.GaussianBlur(i,(0,0),9); k=np.clip(g(C)/(g(cv2.resize(W,(C.shape[1],C.shape[0]),interpolation=cv2.INTER_AREA))+1e-4),.4,2.5); W=(W*cv2.resize(k,(W.shape[1],W.shape[0]),interpolation=cv2.INTER_LINEAR)).astype(np.float16)
    t=S._gl.texture((W.shape[1],W.shape[0]),3,np.ascontiguousarray(W).tobytes(),dtype='f2',alignment=2); t.repeat_x=t.repeat_y=False; t.build_mipmaps(); t.filter=(9987,9729); return t,(b[0],b[2],b[1],b[3])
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
    S.camera(C[0],C[1],0,C[2]); S.mg.desk(); JO.star(S)
    if S.X: S.sprite(S.vel,0,80,w=3300*g,shadow=.55 if t<3 else 0,shadow_off=(10,18),shadow_blur=30); S.X.fullpage(S,S.X.DUR+t,margin=False,c=(C[0]/g,80+(C[1]-80)/g,C[2]*g)); S.camera(C[0],C[1],0,C[2])
    else:
        S.sprite(S.pt,0,80,w=3300*g,shadow=.55 if t<3 else 0,shadow_off=(10,18),shadow_blur=30)
        if S.cast: S.cast.draw(S,30.+t,p=step(30.+t))
    S.mg.draw(t,veil=0. if REAL or S.X else 1.)
    if S.X and hasattr(S.X,'CH'): child(S,t)
def touch(m,k=1.):
    """the dark line where a body lies on the wood, and a soft one below it: m is what the body covers"""
    import cv2; h,w=m.shape; dn=lambda n:np.vstack([np.zeros((n,w),np.float32),m[:h-n]]); a=cv2.GaussianBlur(dn(7),(0,0),5)*1.5; b=cv2.GaussianBlur(dn(24),(0,0),17); return 1-(1-m)*k*np.clip(.66*np.clip(a,0,1)+.34*b,0,.85)
def flesh(S,tp):
    """the living snail at old time tp: texture (its light, and how much of the ground stays) and where it lies; from the two pictures Blender made (with it, without it)"""
    if tp<WK.TIMES[0]-1e-6 or tp>=TJ-1e-6: return None
    k=min((WK.key(v) for v in WK.TIMES),key=lambda n:(abs(n-WK.key(tp)),n)); p=f'{SN}/{k:05d}.npz'
    if not os.path.exists(p):
        q=[int(f[:-4]) for f in os.listdir(SN) if len(f)==9]; print('snail picture missing',k,flush=True)
        if not q: return None
        k=min(q,key=lambda n:abs(n-k)); p=f'{SN}/{k:05d}.npz'
    if getattr(S,'_sk',None)!=k:
        import cv2; z=np.load(p); A,B=z['A'].astype(np.float32),z['B'].astype(np.float32); m=z['m'].astype(np.float32)/255; l=lambda a:a@np.array([.3,.6,.1],np.float32); g=lambda a,v:cv2.GaussianBlur(a,(0,0),v); w=(cv2.dilate(m,np.ones((3,3),np.uint8))<.01).astype(np.float32); r=np.clip(g(l(A)*w,1.6)/(g(l(B)*w,1.6)+1e-5),0,1.02); r1=g(r*g(w,1.6),5)/(g(g(w,1.6),5)+1e-4); r=np.where(w>.5,r,r1); r=np.minimum(1,(g(r,5) if z['top'] else r)/.97); h,wd=m.shape; fe=lambda n:np.minimum(1,np.arange(n)/70.)*np.minimum(1,np.arange(n)[::-1]/70.); e_=(fe(h)[:,None]*fe(wd)[None]).astype(np.float32); e_=e_*e_*(3-2*e_) if z['top'] else 1.; K=(1-m)*(1-(1-r)*e_)*touch(m)
        e=np.minimum(np.minimum(np.arange(wd),np.arange(wd)[::-1])[None]/14.,np.minimum(np.arange(h),np.arange(h)[::-1])[:,None]/14.).clip(0,1); T=np.dstack([np.maximum(A-(B*K[...,None]),0)*np.clip(g(m,1.)*6,0,1)[...,None]*(cv2.dilate(m,np.ones((3,3),np.uint8))>.003)[...,None],1-K]); T*=e[...,None] if z['top'] else 1.
        if getattr(S,'_st',None): S._st.release()
        S._st=t=S._gl.texture((wd,h),4,np.ascontiguousarray(T.astype(np.float16)).tobytes(),dtype='f2',alignment=2); t.repeat_x=t.repeat_y=False; t.build_mipmaps(); t.filter=(9987,9729); S._sb=[float(v) for v in z['box']]; S._stop=bool(z['top']); S._sk=k
    return S._st
def over(S,tp,C=None):
    """what Book.draw needs to lay the snail in. C: middle and scale of the flat picture; p: x -16/9 to 16/9, y -1 to 1 up"""
    T=flesh(S,tp); 
    if T is None: return None
    if S._stop:
        x0,x1,y0,y1=S._sb; a,b=WK.tab((x0,y1)),WK.tab((x1,y0)); k=540/C[2]; return T,((C[0]-a[0])/(b[0]-a[0]),(C[1]-a[1])/(b[1]-a[1]),k/(b[0]-a[0]),-k/(b[1]-a[1])),(C[0],C[1],k,-k),WK.front(tp),WK.ground(tp)
    x0,x1,y0,y1=S._sb; return T,((960-x0)/(x1-x0),(540-y0)/(y1-y0),540/(x1-x0),-540/(y1-y0)),(0.,0.,0.,0.),None,0.
LF=WK.lateframes()
def pic(S,t):
    """the 3D picture for the old time t: before the join the new ones, one for each film frame; after it the kept ones, and over them the box with the snail of round 2"""
    n=int(math.floor(S.tf*24+1e-6)); c=S._gl
    if t<TJ-1e-6:
        k=('q',n); p=f'{FQ}/{n:05d}.npz'
        if not os.path.exists(p):
            q=[int(f[:-4]) for f in os.listdir(FQ) if f.endswith('.npz')]; print('3D picture missing',n,flush=True)
            p=f'{FQ}/{min(q,key=lambda v:abs(v-n)):05d}.npz' if q else f'{FP}/{1000+int(round(t*24)):05d}.npz'
    else:
        l=LF[min(n,383)]; f=QP.frame(round(t*24)/24); k=(f,l[0]); p=f'{FP}/{1000+f:05d}.npz'
    if getattr(S,'_pk',None)!=k:
        z=np.load(p); I=[z['rgb'],z['page']]
        if k[0]!='q':
            p=f'{SN}/1{l[0]:05d}.npz'
            if os.path.exists(p): I=late(I,np.load(p))
            else: print('late snail missing',l[0],flush=True)
        for q in getattr(S,'_pt',()): q.release()
        S._pt=tuple(c.texture((i.shape[1],i.shape[0]),3,np.ascontiguousarray(i).tobytes(),dtype=d,alignment=2) for i,d in zip(I,('f2','nu2'))); S._pk=k
        for q in S._pt: q.repeat_x=q.repeat_y=False
    return S._pt
def late(I,z):
    """the kept picture with the box of round 2 in it, its edges soft"""
    a,g=I[0].astype(np.float32),I[1].copy(); x0,x1,y0,y1=[int(v) for v in z['box']]; A=z['A'].astype(np.float32); m=z['m'].astype(np.float32)/255; h,w=m.shape; A=A*np.maximum(touch(m,.85),0)[...,None]; n=36; ex=np.minimum(np.arange(w)+(1e3 if x0<=0 else 0),w-1-np.arange(w)+(1e3 if x1>=1920 else 0)); ey=np.minimum(np.arange(h)+(1e3 if y0<=0 else 0),h-1-np.arange(h)+(1e3 if y1>=1080 else 0)); e=np.clip(np.minimum(ex[None],ey[:,None])/n,0,1).astype(np.float32); e=(e*e*(3-2*e))[...,None]
    a[y0:y1,x0:x1]=a[y0:y1,x0:x1]*(1-e)+A*e; k=e[...,0]>.5; q=g[y0:y1,x0:x1]; q[k]=z['page'][k]; return a.astype(np.float16),g
def breath(S,d,P,tp):
    """what the snail blows: soft pale air, out of its mouth, in one piece up to the flame, past the left side of the candlestick. Matt, not a ray of light. The flame bends, then it is out"""
    a=PT.project(P,SG.mouth(BLOW+.10)); b=PT.project(P,PT.flame_pos(P)); A,B_=np.array(a[:2])+np.array([4.,-6.]),np.array(b[:2])+np.array([-6.,12.]); C=(A+B_)/2+np.array([-105.,40.]); r=np.random.default_rng(3); E=1.06*PT.sm(PT.pr(d,0,.24)); T=1.05*PT.sm(PT.pr(d,.24,.66)); k=min(1.,d*20)*(1-PT.sm(PT.pr(d,.46,.72)))
    n=420; u=(np.arange(n)+r.uniform(0,1,n))/n; w=5+34*u**.8; q=(1-u)[:,None]**2*A+2*(u*(1-u))[:,None]*C+u[:,None]**2*B_; t_=2*(1-u)[:,None]*(C-A)+2*u[:,None]*(B_-C); N=np.stack([-t_[:,1],t_[:,0]],1)/np.linalg.norm(t_,axis=1)[:,None]; e=np.clip((E-u)/.10,0,1)*np.clip((u-T)/.22,0,1)*k
    S.points(q+N*(r.normal(0,.36,n)*w+(2+9*u)*np.sin(u*9-d*14))[:,None],16.+w*1.7,np.stack([np.full(n,.93),np.full(n,.86),np.full(n,.74),(.15-.05*u)*e],1))
    for j,c in enumerate((-.62,-.2,.22,.6)):          # and a few thin lines in it, as an engraver draws wind
        m=130; v=np.linspace(.02,.94-.09*(j%2),m); y=lambda f:np.interp(v,u,f); Q=np.stack([y(q[:,0]),y(q[:,1])],1); M=np.stack([y(N[:,0]),y(N[:,1])],1); g=np.clip((E-v)/.10,0,1)*np.clip((v-T-.04*j)/.18,0,1)*k; S.points(Q+M*(c*(5+34*v**.8)+(1+7*v)*np.sin(v*10-d*14+j))[:,None],4.2+2.*v,np.stack([np.full(m,.98),np.full(m,.92),np.full(m,.80),(.50-.22*v)*g],1))
FADE=OT(15.37)
def draw(S,t):
    sm,pr=PT.sm,PT.pr; tf=t; t=OT(tf); S.t19=t; S.tf=tf
    S.T=(S.X.DUR if S.X else 30.)+tf          # the shaders (rays of the pinhole, glints of the gold) go on from the end of scene 18 without a jump
    if t<TN-1e-6:
        P=flat19(tf); C=cam2(S,P)
        with S.group(keep=True) as g: live(S,t,C)
        if S.plate is None: S.layer(g); S.mg.glow(t); return
        L=PT.plate(); k=P['dist']/L['dist']; f=2666.667/L['dist']; win=(.5+(P['target'][0]-L['target'][0])*f/1920,.5-(P['target'][1]-L['target'][1])*f/1080,k)
        bk=1-sm(pr(t,BACK,TN)); flat=1-sm(pr(tf,.05,1.15)); near=sm(pr(tf,.6,1.8))*bk; fl=1+(.06*math.sin(tf*5.1)*math.sin(tf*1.9)+.025*math.sin(tf*13.))*bk; wk=lower(tf); one_=sm(pr(tf,1.2,2.6))*(1-sm(pr(tf,3.9,5.2)))
        S.book.draw(t,P,f=S.plate,page=g['tex'],mini=False,ex=EX*fl*(1+.48*near-.26*one_),flat=flat+(1-flat)*(.10+.26*near),ana=1.,win=win,scr=1.,gold=.7*(1-flat),dust=.8*(1-flat),wk=wk,wood=S.woodc if tf>.6 else None,pool=(.56,.50,.40,.75*one_),poolc=(1.,.93,.80),sn=over(S,t,(C[0],C[1],C[2]/wk)) if t>=WK.TIMES[0]-1e-6 else None,sng=SNG/(1+.48*near-.26*one_)); cam2(S,P)
        S.mg.glow(t)
        mx=lambda u,v:u+(v-u)*flat; S.post.update(paper=mx(0.,.18),bloom=mx(.45,.55),vig=mx(.25,.35),grain=mx(.020,.022),sharpen=mx(.10,.12),vcol=(mx(.30,.42),mx(.24,.30),mx(.20,.22))); return
    tp=t; P=QP.cam(tp); o=P['now']; t=v1(tp); v=t*24          # tp: the time of the film and of the live page; o: the clock of the 3D set; t, v: the time and frame of version 1 (from TJ on)
    pg=None; hold=1. if 300<v<=336 else 0.; f=pic(S,tp)
    if tp<QP.LEAF[1][0]:
        with S.group(keep=True) as g: live(S,tp,(0,80,.4655)); S.mg.glow(tp,.8)
        pg=g['tex']; pg.build_mipmaps(); pg.filter=(9987,9729)
    # the last light: the board is shut -> a warm pool on the snail; the candle goes out -> the ember still finds it; it is the last thing we see
    late_=sm(pr(o,16.8,18.4)); gone=sm(pr(tp,OUTF-.06,OUTF+.30)); SNP=(*SG.G['tb'](*WK.stand(tp)[:2])[:2],.08); q=PT.project(P,SNP) if late_>0 else None; px=2666.7/q[2] if q else 1.; sx,sy=(q[0]/1920+.5,q[1]/1080+.5) if q else (0,0)
    fl=PT.flick(tp) if hold>0 else 1.; P['flame']*=1+(fl-1)*hold; B=S.book
    dim=1-sm(pr(tp,FADE,FADE+.55)); after=1-.30*sm(pr(tp,OUTF+.10,OUTF+.45)); spot=(sx,sy,.44*px/1000,sm(pr(tp,OUTF-.1,OUTF+.1))); pool=(sx,sy,.62*px/1080,late_*(.30+2.4*gone)); poolc=(1.,.72-.10*gone,.42-.14*gone)          # the candle is out: the snail stays in the glow of the ember until it lies, then black
    if tp<11.: a=PT.project(P,(PT.PW*.52,-.05,PT.H)); k=sm(pr(tp,9.35,9.9))*(1-sm(pr(tp,10.1,10.7))); pool=(a[0]/1920+.5,a[1]/1080+.5,.42,1.0*k); poolc=(1.,.80,.52)          # the last opened page, a crowd in the margin: the candle finds it
    S.camera(); B.draw(o,P,f=f,page=pg,mini=False,ex=(EX+(1.35-EX)*sm(pr(tp,TN,TN+1.9)))*(1+.55*(fl-1)*hold)*(1+1.1*sm(pr(tp,OUTF+.1,OUTF+.5))),flat=.10*(1-sm(pr(tp,TN,TN+.9))),night=after,gold=.7,thud=PT.THUD19+.02 if o>16 else None,sn=over(S,tp) if tp<TJ-1e-6 else None,sng=SNG,grp=1.,dust=1.,side=1.,red=sm(pr(tp,OUTF+.02,OUTF+.22)),spot=spot,pool=pool,poolc=poolc,emb=1.)
    S.camera(); JO.star3(S,P,tp)
    if 0<=tp-BLOW<.75: breath(S,tp-BLOW,P,tp)
    for n,c in enumerate(PT.CLICKS):          # the clasps catch the light as they click home
        d=tp-FILM(PT.film(c)*24)
        if 0<=d<.30: a=PT.project(P,CLASP[n]); k=math.exp(-d*11); S.points([a[:2]]*2,[70,17],[(1.,.60,.24,.42*k),(1.5,1.15,.7,.95*k)],blend='add')
    if tp>OUTF+.03: B.smoke(PT.OUTAT+tp-OUTF,PT.s19(PT.TEND),PT.OUTAT+.05,1.,life=.8,em=1.)
    S.post.update(fade=1-dim)
LASTF=351
CLASP=[(PT.HX+PT.BW*.93,(.5-.73)*PT.BH,PT.H+PT.BT+.01),(PT.HX+PT.BW*.93,(.5-.27)*PT.BH,PT.H+PT.BT+.01)]
EX=1.80; SNG=1.
