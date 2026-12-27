import os
from kit import *
DUR=4.; W='out/check/reader/w/'; SEQ=os.environ.get('LOOM_SEQ',''); PNG=os.environ.get('LOOM_PNG','')
def setup(S): pass
def draw(S,t):
    S.camera(x=0); S.sprite(W+'loom2_bg.jpg',0,0,w=1920); S.sprite(PNG or f'{SEQ}/{int(round(t*24)):05d}.png',0,0,w=1920,shadow=.30,shadow_off=(-10,18),shadow_blur=18)
    S.post.update(paper=.42,vig=.34,sat=1.02,contrast=1.05,gain=(1.02,1.,.97),bloom=.22)
