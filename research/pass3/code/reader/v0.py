import sys; sys.path.insert(0,'scenes/s02')
from kit import *; import valley
DUR=20.
def setup(S): S.V=valley.load(S)
def draw(S,t):
    S.camera(x=[430,900,1300,1700,2300][int(t)]); valley.draw_valley(S,0.,S.V,acts={},skip=('near_branch','near_tree','flowers','reeds')); S.post.update(paper=.2,vig=.0)
