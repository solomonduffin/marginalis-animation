"""frames 186 to 235 through fewer1.py, 236 to 431 through fewer.py: python -m kit.gpuq cpu "s15 few" -- python scenes/s15/fewerall.py [first]"""
import subprocess,sys
K=10; a=int(sys.argv[1]) if len(sys.argv)>1 else 186; r=0
for f,x,y in (('fewer1.py',186,236),('fewer.py',236,432)):
    if x<a: continue
    P=[subprocess.Popen([sys.executable,'scenes/s15/'+f,str(x),str(y),str(K),str(k)]) for k in range(K)]; r|=max(p.wait() for p in P)
sys.exit(r)
