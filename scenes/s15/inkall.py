"""all frames through ink.py, five at a time: python -m kit.gpuq cpu "s15 ink" -- python scenes/s15/inkall.py"""
import subprocess,sys
K=5; P=[subprocess.Popen([sys.executable,'scenes/s15/ink.py','out/frames3d/s15_ink',*(sys.argv[1:3] or ('0','432')),str(K),str(k)]) for k in range(K)]; sys.exit(max(p.wait() for p in P))
