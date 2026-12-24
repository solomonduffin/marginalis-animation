from kit import *
from kit.outsider import outsider
DUR=4.
def setup(S): pass
def draw(S,t):
    S.sprite('research/raw/book/vellum_ljs225_endleaf.jpg',0,0,w=2600)
    for i in range(6): outsider(S,t+i*1.13,-700+i*280,-150+(i%2)*330,110)
