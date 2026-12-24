from kit import *
import sys; sys.path.insert(0,'scenes/s13'); from sky import Sky
DUR=21.
def setup(S): S.sky=Sky(S)
def draw(S,t):
    if t<1: S.sky.draw(0,0,t=t)
    elif t<10: S.sky.draw(t,1,t=t)
    else: S.sky.draw(t,1,cam=(0,300),zoom=1.15,calm=(-60,60,520,.95),t=t)
    S.post.update(bloom=.5,paper=.4)
