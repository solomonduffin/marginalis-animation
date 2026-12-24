"""the new frames of the crack (2400 to 2423) through ink.py, four at a time: python -m kit.gpuq cpu "s15 ink" -- python scenes/s15/inkn.py"""
import subprocess,sys
K=4; P=[subprocess.Popen([sys.executable,'scenes/s15/ink.py','out/frames3d/s15_nk','2400','2424',str(K),str(k)]) for k in range(K)]; sys.exit(max(p.wait() for p in P))
