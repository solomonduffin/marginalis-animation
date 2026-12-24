"""s01 THE BOOK OPENS. 3D frames: scenes/s01/book3d.py. Motion: scenes/s01/path.py. Page and grade: scenes/s01/book2d.py."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import path as PT
from book2d import Book
DUR=8.5
HAND='out/handover/s02_first.png' if os.path.exists('out/handover/s02_first.png') else 'out/frames/s02_0.00.png'
DIRS=[d for d in os.environ.get('S01DIR','out/frames3d/s01,out/frames3d/s01_rough').split(',')]
def setup(S): S.book=Book(S,DIRS,'assets/plates/s01/page_ivy.png',HAND)
def draw(S,t):
    P=PT.s01(t); f=min(203,int(round(t*24))); k=PT.smr(PT.pr(t,6.35,8.15)); night=PT.sm(PT.pr(t,-.12,1.25))**1.4
    S.book.draw(t,P,f=f,ex=1.25+.5*PT.sm(PT.pr(t,4.6,6.2)),flat=k,ana=PT.sm(PT.pr(t,7.2,8.2)),night=night,dust=1-PT.sm(PT.pr(t,6.4,7.6)),thud=PT.THUD,glow=1.)
    q=1-PT.sm(PT.pr(t,7.2,8.3)); S.post.update(vig=.25*q,bloom=.45*q,grain=.022*q,sharpen=.10*q)
