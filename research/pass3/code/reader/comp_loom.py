import os
from kit import *
DUR=4.; W='out/check/reader/w/'; SEQ=os.environ.get('LOOM_SEQ',''); PNG=os.environ.get('LOOM_PNG','')
def setup(S): pass
def draw(S,t):
    S.camera(x=0); S.sprite(W+'loom_bg.jpg',0,0,w=1920); S.sprite(W+'loom_hole.png',480-960,850-540,scale=.5); S.sprite(PNG or f'{SEQ}/{int(round(t*24)):05d}.png',0,0,w=1920,shadow=.36,shadow_off=(-60,110),shadow_blur=40)
    S.post.update(paper=.42,vig=.34,sat=1.02,contrast=1.05,gain=(1.02,1.,.97),bloom=.22)
