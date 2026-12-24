"""frames 186 to 431 through fewer.py, eight at a time: python -m kit.gpuq cpu "s15 few" -- python scenes/s15/fewerall.py"""
import subprocess,sys
K=8; P=[subprocess.Popen([sys.executable,'scenes/s15/fewer.py','186','432',str(K),str(k)]) for k in range(K)]; sys.exit(max(p.wait() for p in P))
