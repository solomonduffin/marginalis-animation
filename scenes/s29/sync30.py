"""python scenes/s29/sync30.py : takes the flight of s30 as it is now into scenes/s29/flight0 and puts the one change of s29 back in (the camera before second 0)"""
import shutil
a,b='scenes/s30/flight/','scenes/s29/flight0/'
for f in('w3d.py','places.py','jokes.py'): shutil.copy(a+f,b+f)
s=open(a+'flight.py',encoding='utf8').read(); o='def cam(t):\n    s,u,y=CS(t),'; assert s.count(o)==1
s=s.replace(o,"def cam(t):      # s29: before 0 the blast throws us back from close by\n    s,u,y=CS(t)-(.44*(min(-t,.9)/.83)**1.5 if t<0 else 0.),"); open(b+'flight.py','w',encoding='utf8').write(s); print('ok')
