import sys; sys.path.insert(0,'scenes/s02')
from kit import *; import valley
DUR=20.
def setup(S):
    S.V=valley.load(S); S.fool=Puppet(S,'assets/cut/fool/motley')
def draw(S,t):
    k=int(t)
    if k<4:
        S.camera(x=[0,250,1500,2600][k]); valley.draw_valley(S,0.,S.V,acts={},skip=('near_branch','near_tree','flowers')); S.post.update(paper=.0,vig=.0)
    elif k<10:
        S.camera(x=0); c=(1.,1.,1.,1.) if k%2 else (0,0,0,1.)
        S.shader('vec4 image(vec2 p){ return vec4(vec3(%s),1.);}'%('1.' if k%2 else '0.'),{})
        f=[('worry',(-8,)),('shock',(0,)),('wonder',(-6,))][(k-4)//2][0]
        S.fool.draw(0,470,1500 if k<8 else 900,t=0,pose=dict(head=-6,torso=4,armL=30,armR=-30,foreR=-40,h_compass=0),face=f,show=('compass','crown'),flip=True); S.post.update(paper=0,vig=0,bloom=0)
