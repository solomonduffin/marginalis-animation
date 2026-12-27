"""hits, a closed ring, a stream that begins, a hinge, states: --scene scenes/t_flow/more.py --strip 0 --n 12 --fps 3"""
from kit import *
from kit.flow import *
DUR=6.
def setup(S): S.c=cast(S,kind='march',n=40,seed=11); S.f=cast(S,kind='fly',n=40,seed=1)
EV=[dict(id='hinge',pic='hood_grin',path=[(0,-760,480,420,0)],hinge=dict(at=(.62,.36),box=(.62,.25,1.,.42),swing=(28,1.2)),face=1),dict(id='states',pic='kasa_oneleg_shut',path=[(0,-380,470,300,0),(2,-300,470,300,0)],states=[(1.,'kasa_oneleg_open'),(2.,'kasa_flying_open',dict(dy=-200,gait='fly'))]),
    dict(id='fn',pic=lambda S,t,x,y,h,rot,k: S.points([(x,y-h/2)],h,(2,.8,.2,1),blend='add'),path=[(0,0,470,120,0)]),dict(id='far',pic='red_shaggy',z=2500,path=[(0,700,480,320,0)],face=-1)]
def draw(S,t):
    S.camera(0,0,0); shake(S,t,[(1.,1.),(3.,1.)],trem=3); S.shader('vec4 image(vec2 p){ return vec4(vec3(.36,.22,.13)*(.7+.5*fbm(p*3.)),1.); }'); L=night()
    stream(S,t,S.f,[(-600,-330,60,70),(-250,-420,60,70),(100,-330,60,70),(-250,-240,60,70)],closed=True,air=True,n=16,light=L)
    stream(S,t,S.f,[(300,-300,60,40),(600,-380,90,80),(1000,-250,160,140)],air=True,start=.5,light=L)
    stream(S,t,S.c,[(-1050,60,200,130),(0,90,200,130),(1050,40,200,130)],dens=.7,light=L,hits=[(1.,'scatter',1.),(3.,'reverse',1.)],part=[(100,80,lambda t:160*smooth(t-4))])
    events(S,t,EV,L)
