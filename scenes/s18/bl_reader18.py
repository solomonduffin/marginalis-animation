"""python tools/blend.py "s18 leaves" scenes/s18/bl_reader18.py rd18 list OUT 0,3,6 1920 64     the renderer of scene 33 (bl_reader.py) with the leaves of rd18.py; what is far sinks into the violet dark instead of the blue air"""
import sys; sys.path.insert(0,'scenes/s18'); q=open('scenes/s33/bl_reader.py',encoding='utf-8').read(); a='((1,36.),(2,96.),(3,0.),(4,.62))'; b='(.16,.33,.52,1)'; assert a in q and b in q
exec(compile(q.replace(a,'((1,60.),(2,420.),(3,0.),(4,.80))').replace(b,'(.045,.018,.13,1)'),'bl_reader.py','exec'))
