import sys; sys.path[:0]=['.','scenes/s18']
from kit import *
import val18
DUR=10.
def setup(S): S.N=val18.setup(S)
def draw(S,t):
    cx=[2100,2330,2600,1900][int(t)]
    def stage(N,tt): val18.zonec.house(N,tt)
    val18.draw(S.N,t,dict(stage=stage),cx); S.post.update(paper=.2,vig=0)
