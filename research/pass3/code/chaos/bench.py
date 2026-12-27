import sys,os,time; sys.path.insert(0,'.'); os.chdir(os.path.abspath('.'))
import numpy as np
from kit import *
from kit.engine import Stage
from kit.puppet import Puppet
import glob
S=Stage(ss=2)
CA='assets/cut/cast/'; N='laundry sewer worrier sulker whome stocking giant sitter oni div red_one hellmouth vil_green vil_redlady vil_yellow vil_orange vil_redhood vil_pilgrim sol_red neck wolf bull cat'.split()
P=[Puppet(S,CA+n) for n in N]; print('parts per puppet',np.mean([len(p.parts) for p in P]))
sp=[S.tex(f'assets/cut/s25/{d}.png') for d in 'd1 d3 d4 d5 d8 d9 d10'.split()]
def T(name,fn,n=8):
    S.begin(0); fn(0); S.finish(); ts=[]
    for i in range(n): t0=time.perf_counter(); S.begin(i/8); fn(i/8); S.finish(); ts.append(time.perf_counter()-t0)
    print(f'{name:58s} {np.median(ts)*1000:7.1f} ms/frame',flush=True)
r=np.random.RandomState(1); XY=r.rand(4000,2)*[2100,900]+[-1050,-400]
T('empty',lambda t:None)
for n in(20,60,120,250):
    T(f'{n} full puppets, 220 px, shadow',lambda t:[P[i%len(P)].draw(*XY[i],220,t=t,pose={'head':8*np.sin(t*9+i)},seed=i,shadow=.4) for i in range(n)])
T('120 full puppets, 220 px, no shadow',lambda t:[P[i%len(P)].draw(*XY[i],220,t=t,seed=i) for i in range(120)])
for n in(100,300,1000,3000): T(f'{n} one-piece figures, 120 px, no shadow',lambda t:[S.sprite(sp[i%7],*XY[i],h=120,rot=6*np.sin(t*9+i),anchor=(.5,1)) for i in range(n)])
T('300 one-piece figures, 120 px, shadow',lambda t:[S.sprite(sp[i%7],*XY[i],h=120,anchor=(.5,1),shadow=.4) for i in range(300)])
T('4000 instanced figures (points), 60 px',lambda t:[S.points(XY[k::7],30,(1,1,1,1),rot=10,img=sp[k]) for k in range(7)])
def mix(t):
    [S.points(XY[k::7],22,(.5,.3,.3,1),img=sp[k]) for k in range(7)]
    [S.sprite(sp[i%7],*XY[i],h=120,anchor=(.5,1),rot=6*np.sin(t*9+i)) for i in range(150)]
    [P[i%len(P)].draw(*XY[i+300],300,t=t,seed=i,shadow=.4) for i in range(35)]
    [P[i%len(P)].draw(*XY[i+400],900,t=t,seed=i,shadow=.4) for i in range(3)]
T('MIX 4000 far + 150 mid + 35 puppets + 3 giants',mix)
