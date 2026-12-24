"""solve the touch: right toe on the knuckle, open hand on the compass tip. no GPU"""
import sys,types,math,importlib.util as U; sys.path.insert(0,'.'); sys.path.insert(0,'scenes/s04')
sp=U.spec_from_file_location('sc','scenes/s04/scene.py'); m=U.module_from_spec(sp); sp.loader.exec_module(m)
from kit.puppet import Puppet
S=types.SimpleNamespace(tex=lambda *a:None); S.fool=Puppet(S,m.C+'motley'); m.paths(S)
print({k:[round(v) for v in w] for k,w in S.paths.items()})
best=None
for a in range(136,176,3):
  for f in range(-12,16,3):
    for to in (4,8,12):
      T=dict(m.TOUCH,armL=a,foreL=f,torso=to); M=S.fool.solve(0,0,m.FH,T,True,squash=m.TSQ,seed=4,t=8.); h=S.fool.point(M,'foreL',384,472); toe=S.fool.point(M,'shinL',60,1200)
      dx,dy=m.TX-h[0]+1,m.TY-h[1]+2; e=abs(toe[1]+dy-141)+.25*abs(toe[0]+dx+92)
      if best is None or e<best[0]: best=(e,a,f,to,round(dx,1),round(dy,1),toe[0]+dx,toe[1]+dy)
print(best)
