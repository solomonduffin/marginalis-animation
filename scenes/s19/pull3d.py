"""python scenes/s19/pull3d.py [frames]   the 3D frames of the one movement back (pull19.py), two minutes a turn in the GPU line; what is there already is not made again"""
import subprocess,sys,time; sys.path.append('kit'); from quality import cap,full; W,_,N=cap(1920,1080,14 if full() else 24)
B='tools/bin/blender-4.5.18-windows-x64/blender.exe'; c=3; x=['--t',sys.argv[1]] if len(sys.argv)>1 else []
while c==3:
    t=time.time(); p=subprocess.run([sys.executable,'-m','kit.gpuq','run','s19 pull'+(' frames' if x else ''),'--',B,'-b','--factory-startup','--python-exit-code','1','-P','scenes/s19/book3d19.py','--','s19pull','--w',str(W),'--samples',str(N),'--chunk','112','--out','out/frames3d/s19_p4',*x],capture_output=True,text=True,errors='replace'); c=p.returncode
    L=[l for l in p.stdout.splitlines() if l.startswith('FRAME')]; print(time.strftime('%H:%M:%S'),'code',c,len(L),'frames',L[:1],L[-1:],round(time.time()-t),'s',flush=True)
if c: print(p.stdout[-2500:],p.stderr[-1500:])
sys.exit(c)
