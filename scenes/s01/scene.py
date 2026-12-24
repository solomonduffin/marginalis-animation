"""s01 THE BOOK OPENS. 3D frames: scenes/s01/book3d.py. Motion: scenes/s01/path.py. Page and grade: scenes/s01/book2d.py."""
import os,sys,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import path as PT
from book2d import Book
DUR=8.5
_c,_s=math.cos(math.radians(31)),math.sin(math.radians(31)); SHELL=(.55-.875*_c+.75*_s,-.875*_s-.75*_c,.06)          # where the shell lies on the table (tb in book3d.py)
HAND='out/handover/s21_first.png' if os.path.exists('out/handover/s21_first.png') else 'out/handover/s02_first.png'          # the picture on the page = the first frame of the next scene (since 24 December, 14:35: May, the river; before: s02_first.png)
DIRS=[d for d in os.environ.get('S01DIR','out/frames3d/s01,out/frames3d/s01_rough').split(',')]
def setup(S): S.book=Book(S,DIRS,'assets/plates/s01/page_ivy.png',HAND)
def draw(S,t):
    P=PT.s01(t); f=min(203,int(round(t*24))); k=PT.smr(PT.pr(t,6.35,8.15)); night=PT.sm(PT.pr(t,.40,1.38))**1.4
    # the light comes to the empty shell first and stays there alone for half a second: at the end of the film somebody lives in it
    q=PT.project(P,SHELL); on=PT.sm(PT.pr(t,.04,.30))*(1-PT.sm(PT.pr(t,.85,1.25))); spot=(q[0]/1920+.5,q[1]/1080+.5,.098,on)
    S.book.draw(t,P,f=f,ex=1.25+.5*PT.sm(PT.pr(t,4.6,6.2)),flat=k,ana=PT.sm(PT.pr(t,7.2,8.2)),night=night,dust=1-PT.sm(PT.pr(t,6.4,7.6)),thud=PT.THUD,glow=1.,spot=spot)
    q=1-PT.sm(PT.pr(t,7.2,8.3)); S.post.update(vig=.25*q,bloom=.45*q,grain=.022*q,sharpen=.10*q)
