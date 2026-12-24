"""solve the hop so the hand meets the compass tip, no GPU: reach.py armL foreL [torso]"""
import sys,types,importlib.util as U; sys.path.insert(0,'.')
sp=U.spec_from_file_location('sc','scenes/s04/scene.py'); m=U.module_from_spec(sp); sp.loader.exec_module(m)
from kit.puppet import Puppet
S=types.SimpleNamespace(tex=lambda *a:None); S.fool=Puppet(S,m.FO+'motley')
for a in sys.argv[1:]:
    q=[float(v) for v in a.split(',')]; m.TOUCH.update(armL=q[0],foreL=q[1],**({'torso':q[2]} if len(q)>2 else {})); print(a,[round(v,1) for v in m.touch_xy(S)])
