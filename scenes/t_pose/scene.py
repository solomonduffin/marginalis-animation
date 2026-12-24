"""Director's test: the open hand."""
from kit import *
DUR=2.
def setup(S): S.b=Puppet(S,'assets/cut/fool/motley'); S.o=Puppet(S,'assets/cut/fool/outline')
def draw(S,t):
    S.shader('vec4 image(vec2 p){return vec4(.30,.36,.30,1.);}')
    Q=[(S.b,dict(torso=8,head=-8,armL=60,foreLo=38,armR=-10,foreR=-20,legL=10,legR=-10,h_compass=60),('compass','crown','openL'),'wonder'),(S.b,dict(torso=-6,head=8,armR=-55,foreRo=-32,armL=10,foreL=10,legL=8,legR=-12),('crown','openR'),'happy'),(S.o,dict(torso=-4,head=10,armR=-62,foreRo=-40,armL=8,foreL=12),('crown','openR'),'sad'),(S.b,dict(torso=3,armL=50,foreLo=60,armR=-20,foreR=-10),('robe','crown','openL'),'smug')]
    if t<1.:
        for i,(P,p,s,f) in enumerate(Q): P.draw(-690+460*i,430,760,t=0,pose=p,face=f,show=s,shadow=.4,seed=i)
    else:
        for P,p,s,f,x in((*Q[0],-300),(*Q[2],330)): P.draw(x,1500,2000,t=0,pose=p,face=f,show=s,shadow=.4,seed=1)
