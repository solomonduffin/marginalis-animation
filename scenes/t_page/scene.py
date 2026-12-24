from kit import *
from kit.page import *
DUR=20.
def setup(S): S.bg=S.tex('research/raw/book/table_wood_worn.jpg')
def draw(S,t):
    S.sprite(S.bg,0,0,w=2400,bright=.5)
    if t<1: page(S,'ivy',0,-PAGE_DY*.4655,.4655,shadow=.5)
    elif t<2: page(S,'full',0,-PAGE_DY*.4655,.4655,shadow=.5)
    elif t<3: page(S,'full',900,-560,1.,shadow=.5)
    elif t<4: page(S,'ivy',900,560,1.,shadow=.5)
