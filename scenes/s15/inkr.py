"""round 1: every frame of out/frames3d/s15_r1 that is not yet inked goes through ink.py, four at a time: python -m kit.gpuq cpu "s15 ink" -- python scenes/s15/inkr.py [seconds]"""
import subprocess,sys,os,glob,time
if len(sys.argv)>2:
    sys.path[:0]=['scenes/s15','.']; import ink,cv2,numpy as np; t0=time.time()
    for n in sys.argv[3].split(','):
        if time.time()-t0>float(sys.argv[2]): break
        o=f'out/frames3d/s15_rk/{int(n):05d}.jpg'; x=(ink.frame(int(n))*255+.5).clip(0,255).astype(np.uint8); cv2.imwrite(o+'.tmp.jpg',x[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,97,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444]); os.replace(o+'.tmp.jpg',o)
else:
    os.makedirs('out/frames3d/s15_rk',exist_ok=True); T=sys.argv[1] if len(sys.argv)>1 else '80'
    L=[os.path.basename(p)[:5] for p in sorted(glob.glob('out/frames3d/s15_r1/?????.png'))]; L=[n for n in L if not os.path.exists(f'out/frames3d/s15_rk/{n}.jpg')]; L.sort(key=lambda n:(int(n)<2400,int(n)<223,int(n))); K=4
    P=[subprocess.Popen([sys.executable,'scenes/s15/inkr.py','go',T,','.join(L[k::K])]) for k in range(K) if L[k::K]]; r=max([p.wait() for p in P] or [0]); print(len(L),'were open'); sys.exit(r)
