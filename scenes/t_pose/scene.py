"""Director's test: the Fool's floating pose for the end of s04 and the start of s05."""
import math
from kit.engine import *
from kit.puppet import Puppet
from kit.motion import *
DUR=1.
OLD=dict(torso=-2,head=-3,armL=76,foreL=6,armR=-72,foreR=-8,legL=-9,shinL=8,legR=9,shinR=-6,h_compass=62,crest=-10)
A=dict(torso=-5,head=8,armL=128,foreL=16,armR=-58,foreR=-52,legL=22,shinL=-10,legR=-16,shinR=44,h_compass=70,crest=-14)
B=dict(torso=6,head=-10,armL=54,foreL=62,armR=-118,foreR=-14,legL=26,shinL=-52,legR=-14,shinR=4,h_compass=40,crest=12)
C=dict(torso=-7,head=10,armL=138,foreL=-22,armR=-104,foreR=-20,legL=34,shinL=-18,legR=-26,shinR=20,h_compass=50,crest=-16)
def setup(S): S.fool=Puppet(S,'assets/cut/fool/motley')
def draw(S,t):
    S.clear((.10,.06,.03)) if hasattr(S,'clear') else None
    for i,p in enumerate((OLD,A,B,C)):
        x=-720+480*i; S.draw2d(lambda c:c.drawCircle(0,0,215,skia.Paint(Color=0xffffc860,Style=skia.Paint.kStroke_Style,StrokeWidth=5,AntiAlias=True)),key='ring',x=x,y=0,w=600,h=600)
        S.fool.draw(x,205,420,t=0,pose=p,face='power',show=('compass',),rim=.3,seed=4)
