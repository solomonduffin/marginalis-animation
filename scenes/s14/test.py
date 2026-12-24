from kit import *
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, atlas as A
from ink3d import *; from gods import *
DUR=10.
def P(*h): return [tuple((int(x[i:i+2],16)/255)**1. for i in(0,2,4)) for x in h]
PAL=[P('1a1420','5a2a22','b8562a','eca04a','ffe2a0'),P('0d1a22','173f47','2f7a78','e0a24e','ffe6ab'),P('220f14','6a1f18','b23a1c','ee7f30','ffd27c'),P('2a1512','7a3d1a','cf8a2c','f7c654','fff0bc'),P('0c0d14','1c2028','3a3436','8a5a38','d89a54')]+[P('000000','000000','000000','000000','000000')]*4+[P('fff0c0','fff0c0','fff4d0','fff0c0','fff0c0')]
def setup(S):
    at=A.atlas(); S.I=Ink(S,at); S.gg=[S.I.upload(god(at,s,i+1,mat=[TEAL,STONE,RUST,TEAL][i],mat2=[RUST,TEAL,TEAL,STONE][i],arms=2)) for i,s in enumerate(['fan','tower','horns','wheel'])]; S.bb=S.I.upload(block(at)); S.hh=S.I.upload(hang(at,3,20,4)); S.ba=S.I.upload(ball(at)); print([g[2]//3 for g in S.gg],S.bb[2]//3,S.ba[2]//3)
def draw(S,t):
    S.shader('vec4 image(vec2 p){return vec4(mix(vec3(.98,.62,.22),vec3(.82,.28,.09),smoothstep(-.6,.9,p.y)),1.);}')
    if t<1:
        c=Cam((0,3,0),pitch=0,foc=1500); it=[(S.gg[0],pose(T(0,2,24)@Ry(0),headM=T(0,0,0),arms=[dict(to=(-4.5,6.5,-3),pole=(-1,-.4,.2),hand=(0,1,-.2),palm=(0,.2,-1)),dict(to=(4.2,1.5,-4.),pole=(1,-.6,.2),hand=(.1,-.5,-1),palm=(0,-1,0))]))]
        S.I.draw(c,it,PAL,sun=(0,0,3000),bounds=((0,6,24),14.))
    elif t<2:
        c=Cam((0,3,0),foc=1500); it=[(g,pose(T(-15+10*i,0,40)@Ry(20-13*i),arms=[dict(to=(-4.5,6.5,-3),pole=(-1,-.4,.2),hand=(0,1,-.2)),dict(to=(4.2,1.5,-4.),pole=(1,-.6,.2),hand=(.1,-.5,-1),palm=(0,-1,0))])) for i,g in enumerate(S.gg)]; S.I.draw(c,it,PAL,bounds=((0,6,40),24.))
    elif t<3:
        c=Cam((0,3,0),foc=1500); it=[(S.bb,np.array([T(-9,6,30)@Ry(25)])),(S.hh,np.array([T(0,-3,35)])),(S.ba,np.array([T(9,4,30)]))]; S.I.draw(c,it,PAL,bounds=((0,6,30),22.))
