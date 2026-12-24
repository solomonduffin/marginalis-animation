import sys,time,types,os
R=os.getcwd(); pk=types.ModuleType('kit'); pk.__path__=[R+'/kit']; sys.modules['kit']=pk; sys.path.insert(0,'scenes/t_villagers')
from crowd import *
class S: ss=2; tex=staticmethod(lambda a,key=None:a)
c=Crowd(S)
for who in CITIZENS:
    t=time.time(); c.rig(who); c.bake(who,'walk',0,None,False,340); a=time.time(); [c.bake(who,'walk',i,None,False,340) for i in range(1,8)]; b=time.time(); c.bake(who,'cheer',0,'happy',False,340); print(who,'first %.0f ms, next %.1f ms, face %.0f ms'%((a-t)*1000,(b-a)/7*1000,(time.time()-b)*1000),flush=True)
