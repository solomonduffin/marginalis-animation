"""s01 THE BOOK OPENS. 3D frames: scenes/s01/book3d.py. Motion: scenes/s01/path.py. Page and grade: scenes/s01/book2d.py."""
import os,sys,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import path as PT
from book2d import Book
DUR=7.75
def _frames():
    """version 4, a little shorter: which 3D frame (8.5 s of them, 204) is seen on which picture. Only the closed book and the dive go quicker; clasps, board, leaves and the whole page keep their speed and are whole frames (a mix would show a moving leaf twice)"""
    F=[0.]; add=lambda *v:[F.append(F[-1]+x) for x in v]; add(*[1]*14); add(1.5,1.75,2,2,2,1.75,1.5,1.5); add(*[1]*23); add(1.5,2,2,2,1.5); add(*[1]*96)          # shell alone | the room comes up | the clasps | closed book | board, leaves, whole page
    w=[min(1.,(i+.5)/8,(38.5-i)/8) for i in range(39)]; add(*[1+8*x/sum(w) for x in w]); F[-1]=203.; return F          # the dive
FR=_frames()
def clock(t):
    """film time -> the clock of path.py and of the 3D frames"""
    n=min(len(FR)-1.,max(0.,t*24)); k=min(len(FR)-2,int(n+1e-6)); return (FR[k]+(FR[k+1]-FR[k])*(n-k))/24
def film(o): return next(n/24+(o*24-FR[n])/(FR[n+1]-FR[n])/24 for n in range(len(FR)-1) if FR[n+1]>=o*24-1e-6)          # the other way round, for the sound
_c,_s=math.cos(math.radians(31)),math.sin(math.radians(31)); SHELL=(.55-.875*_c+.75*_s,-.875*_s-.75*_c,.06)          # where the shell lies on the table (tb in book3d.py)
HAND='out/handover/s21_first.png' if os.path.exists('out/handover/s21_first.png') else 'out/handover/s02_first.png'          # the picture on the page = the first frame of the next scene (since 24 December, 14:35: May, the river; before: s02_first.png)
DIRS=[d for d in os.environ.get('S01DIR','out/frames3d/s01,out/frames3d/s01_rough').split(',')]
def setup(S): S.book=Book(S,DIRS,'assets/plates/s01/page_ivy.png',HAND)
def draw(S,t):
    t=clock(t); P=PT.s01(t); f=min(203.,round(t*24,3)); zf=1.; k=PT.smr(PT.pr(t,6.35,8.15)); night=PT.sm(PT.pr(t,.40,1.38))**1.4
    if f>156 and f%1: zf=P['dist']/PT.s01(int(f)/24)['dist']; f=int(f)      # the camera looks straight down now: one 3D frame, enlarged by what the camera has fallen since
    # the light comes to the empty shell first and stays there alone for half a second: at the end of the film somebody lives in it
    q=PT.project(P,SHELL); on=PT.sm(PT.pr(t,.04,.30))*(1-PT.sm(PT.pr(t,.85,1.25))); spot=(q[0]/1920+.5,q[1]/1080+.5,.098,on)
    S.book.draw(t,P,f=f,zf=zf,ex=1.25+.5*PT.sm(PT.pr(t,4.6,6.2)),flat=k,ana=PT.sm(PT.pr(t,7.2,8.2)),night=night,dust=1-PT.sm(PT.pr(t,6.4,7.6)),thud=PT.THUD,glow=1.,spot=spot)
    q=1-PT.sm(PT.pr(t,7.2,8.3)); S.post.update(vig=.25*q,bloom=.45*q,grain=.022*q,sharpen=.10*q)
