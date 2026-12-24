import sys; from lib import *; import importlib,moves
rows=[]
for n in sys.argv[2:]: rows.append((n,[(q,f) for q,f in moves.ACT[n]]+[(moves.KNEEL[n][0],moves.KNEEL[n][1]),(moves.KNEEL[n][0],moves.KNEEL[n][1],True)]))
check(rows,sys.argv[1],H=400,cols=5,size=moves.SIZE)
