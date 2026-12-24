"""python scenes/s19/frames3d.py A-B [A-B ...]   the 3D frames of the film (frame numbers of the film), two minutes a turn in the GPU line"""
import subprocess,sys,time
B='tools/bin/blender-4.5.18-windows-x64/blender.exe'
for r in sys.argv[1:]:
    a,b=r.split('-'); c=3
    while c==3:
        t=time.time(); p=subprocess.run([sys.executable,'-m','kit.gpuq','run','s19 blender','--',B,'-b','--factory-startup','--python-exit-code','1','-P','scenes/s19/book3d19.py','--','s19f','--a',a,'--b',b,'--w','1920','--samples','16','--chunk','112','--out','out/frames3d/s19_f'],capture_output=True,text=True,errors='replace'); c=p.returncode
        L=[l for l in p.stdout.splitlines() if l.startswith('FRAME')]; print(time.strftime('%H:%M:%S'),r,'code',c,len(L),'frames',L[-1:] ,round(time.time()-t),'s',flush=True)
    if c: print(p.stdout[-1500:],p.stderr[-800:]); sys.exit(c)
