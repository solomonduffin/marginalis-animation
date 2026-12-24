from kit import *
DUR=4.
def setup(S):
    S.fool=Puppet(S,'assets/cut/fool/motley'); S.line=Puppet(S,'assets/cut/fool/outline'); S.comp=Puppet(S,'assets/cut/fool/compass')
def draw(S,t):
    S.post.update(paper=.3,vig=.2)
    S.fool.draw(-620,460,820,t=t,face='wonder',show=('compass',),rim=.4)
    S.line.draw(-150,460,820,t=t,face='wonder',show=('compass',))
    S.line.draw(330,460,820,t=t,face='curious',pose=dict(armR=-70,foreR=-20,h_compass=70),show=('compass',),flip=True)
    S.comp.draw(760,300,500,t=t)
