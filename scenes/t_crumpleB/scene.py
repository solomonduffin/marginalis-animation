import sys,os; sys.path[:0]=['scenes/s27/wayB','scenes/s02']
from kit import *; import crumple
DUR=4.5
HOOKS=os.environ.get('CRB_HOOKS')          # CRB_HOOKS=1 tries the three hooks: a copy of the sower stuck to the field, no horse, a dot that rides on the meadow
def setup(S):
    S.cr=crumple.Crumple(S)
    if HOOKS: C=S.cr; w=C.th['sower']; S.ex=crumple.Thing('extra',w.tex,150,300,200,C.c['field'],7,fly=.6)
def draw(S,t):
    if not HOOKS: return S.cr.draw(t)
    S.cr.draw(t,acts={'field':lambda R,t,L:S.ex.draw(R,t,L)},hide=('horse',))
    x,y,z=S.cr.at('meadow',700,330,t); print('at',round(t,2),round(x),round(y),round(z)); S.points([[x,y]],14,(1,0,1,1),z=z)
