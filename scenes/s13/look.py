from kit import *
DUR=21.
G=open('scenes/s13/heaven.glsl').read()
def setup(S): S.fool=Puppet(S,'assets/cut/fool/motley')
def draw(S,t):
    S.shader(G,dict(ring=.5556,warm=ramp(t,12,20,0,1),drift=t*.03,calm=ramp(t,3,8,0,1))); p=step(t)
    S.fool.draw(-20,250,430,t=t,pose=dict(armL=60,armR=-55,legL=14,legR=-12,head=-10,torso=-4),face='wonder',show=('compass',),rot=-14,shadow=.3); S.post.update(bloom=.5,paper=.35)
