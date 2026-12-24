from kit import *
from kit.hands import fists
DUR=2.
def setup(S):
    C='assets/cut/'; S.P=[fists(S,Puppet(S,C+p),l) for p,l in(('fool/motley','motley'),('s05/fool_big','motley'),('s13/fool13v3','motley'),('s17/emb_col','motley'),('fool/outline','outline'))]; S.bg=S.tex('research/raw/book/vellum_ljs225_endleaf.jpg')
def draw(S,t):
    S.sprite(S.bg,0,0,w=2600)
    for i,P in enumerate(S.P): P.draw(-760+380*i,500,900,t=t,face=None if i==3 else 'calm',seed=i,shadow=.4,rim=.4)
