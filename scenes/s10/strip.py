"""python scenes/s10/strip.py 3.0 32   poses from 3.0 s through the queue; gives up after 93 s"""
import sys,subprocess as sp
r=sp.run([sys.executable,'render.py','s10','--strip',sys.argv[1],'--n',sys.argv[2]],capture_output=True,text=True,timeout=93); print(r.stdout[-120:],r.stderr[-900:])
