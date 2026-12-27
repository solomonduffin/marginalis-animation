"""python -m kit.gpuq run "flow speed" -- .venv/Scripts/python.exe scenes/t_flow/speed.py"""
import sys,os,time; sys.path[:0]=['.','scenes/t_flow']; import numpy as np
from kit.engine import Stage
import scene as m
for ss in(1,2):
    S=Stage(ss=ss); t0=time.time(); m.setup(S); print('ss',ss,'setup %.1f'%(time.time()-t0))
    for a,n in((0,'burst'),(3,'part'),(6,'wide'),(9,'day')):
        for w in range(2):
            T=[]
            for t in np.arange(a+.5,a+2.9,.2): q=time.perf_counter(); S.begin(t); m.draw(S,t); S.finish(); T.append(time.perf_counter()-q)
        print(n,'%.0f ms, worst %.0f'%(np.median(T)*1000,max(T)*1000),flush=True)
