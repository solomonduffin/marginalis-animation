"""frames 360 to 412 (the cap is off) through ink.py and lid.py into out/frames3d/s15_ink2, five at a time"""
import subprocess,sys
K=5; P=[subprocess.Popen([sys.executable,'scenes/s15/ink.py','out/frames3d/s15_ink2','360','413',str(K),str(k)]) for k in range(K)]; sys.exit(max(p.wait() for p in P))
