"""look at the nine jobs of the islands: render.py t_flow --scene scenes/t_flow/jobs.py --at 1 --tag jobs"""
from kit import *
from kit.flow import *
DUR=12.
def setup(S): S.c=cast(S,kind='march',n=40,seed=11)
def draw(S,t):
    S.shader('vec4 image(vec2 p){ return vec4(vec3(.36,.22,.13)*(.7+.5*fbm(p*3.)),1.); }'); T=[]
    for k,j in enumerate(JOBS): T.append(dict(id=j,job=j,x=-620+620*(k%3)+(120 if j in('queue','feed') else -120 if j=='haul' else 0),y=-215+345*(k//3),h=118 if j!='stack' else 88,n=7,w=dict(chase=520,carry=330).get(j),go=dict(flyaway=0,carry=0).get(j,.05),up=0))
    for r in T: 
        if r['w'] is None: r.pop('w')
    islands(S,t,T,S.c,night())
