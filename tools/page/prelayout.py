import sys,time; sys.path.insert(0,'C:/Users/Solomon/Documents/Projects/marginalis-animation')
from kit.page import *
for st in('ivy','full'):
    t=time.time(); V=page_plan(None,st); print(st,time.time()-t,len(V.arr),len(V.rib),len(V.perches),V.G)
t=time.time(); V=plan(None,[(-900,330),(-560,120),(-160,300),(260,120),(620,300),(900,160)],seed=6,width=380.,rooms=3); print(time.time()-t)
