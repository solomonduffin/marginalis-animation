import os,sys; os.environ['NOINK']='1'
import cpu, scene as SC, close, numpy as np
SC.Ink=cpu.FakeInk; S=cpu.Fake(); SC.setup(S); S.d['I'].S=S
for t in [float(v) for v in sys.argv[1].split(',')]: S.reset(); S.T=t; SC.draw(S,t); print(t,'ok',S.d.get('tip'))
print({k:tuple(map(lambda v:tuple(map(int,v)),close.legs(k))) for k in close.TRY}); print(close._FIT)
