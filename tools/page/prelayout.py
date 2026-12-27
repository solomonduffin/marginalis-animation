import sys,time,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from kit.page import *
for st in('ivy','full'):
    t=time.time(); V=page_plan(None,st); print(st,time.time()-t,len(V.arr),len(V.rib),len(V.perches),V.G)
t=time.time(); V=plan(None,[(-900,330),(-560,120),(-160,300),(260,120),(620,300),(900,160)],seed=6,width=380.,rooms=3); print(time.time()-t)
