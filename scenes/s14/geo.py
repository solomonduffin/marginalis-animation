"""python scenes/s14/geo.py t,t,.. : where his fist, the Compass points, his open hand and the giant fingertip are in the close shot (no drawing)"""
import os,sys; os.environ['NOINK']='1'
import cpu, scene as SC, close, numpy as np
from kit import *
SC.Ink=cpu.FakeInk; S=cpu.Fake(); SC.setup(S); S.d['I'].S=S; F=S.pp['fool']; old=F.draw
def dr(x,y,H,t=0,pose=None,flip=False,seed=0,jitter=1.,**k): S.M=F.solve(x,y,H,pose,flip,0,1.,jitter,seed,t); S.fl=flip
F.draw=dr; R=lambda p:(round(float(p[0])),round(float(p[1])))
for t in [float(v) for v in sys.argv[1].split(',')]:
    S.reset(); S.T=t; SC.draw(S,t); M=S.M; cam=close.Cam((0,0,0),foc=1500.); B=S.d['h']; pt=lambda n,x,y:R(F.point(M,n,x,y)); pr=lambda p:R(cam.proj(p[:3])); pad=[pr(x) for x in S.d['pad']]
    print(t,'fist',pt('foreR',172,184),'points',pt('h_compass',*close.CA),pt('h_compass',*close.CB),'open hand',pt('foreLo',*close.OH) if S.fl else '-','| index tip',pr(B[close.K0+3]@np.array([0,-.35,0,1.])),'pad',(min(p[0] for p in pad),max(p[0] for p in pad),min(p[1] for p in pad),max(p[1] for p in pad)),'middle tip',pr(B[close.K0+6]@np.array([0,-.35,0,1.])),'head',pt('head',340,540))
