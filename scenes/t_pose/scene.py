"""Director's test: the Fool's shoulders with pins, in colour, as a drawing, and under the robe."""
from kit import *
P2=Puppet
DUR=2.
def setup(S): S.b=P2(S,'assets/cut/fool/motley'); S.o=P2(S,'assets/cut/fool/outline')
def draw(S,t):
    S.shader('vec4 image(vec2 p){return vec4(.30,.36,.30,1.);}')
    if t<1.:
        for P,x in((S.b,-480),(S.o,480)): P.draw(x,1330,1900,t=0,pose=dict(FLOAT),face='power',show=('compass','crown'),seed=4)
    else:
        for i in range(4): (S.b if i<3 else S.o).draw(-690+460*i,420,760,t=0,pose=(dict(FLOAT),dict(armL=60,foreL=30,armR=-20,foreR=-20),dict(armL=120,armR=-90,foreR=-30),dict(armL=40,foreL=60,armR=10,foreR=-90))[i],face=('happy','calm','worry','smug')[i],show=(('robe','crown','compass'),('robe','crown'),('robe','crown'),('crown',))[i],shadow=.4,seed=i)
