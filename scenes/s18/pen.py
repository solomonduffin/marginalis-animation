"""the under-drawing of the valley: clean brown pen lines round people, house and hills, the leaves almost empty. Bakes assets/cut/s18/pen.png (white = ink).
   python scenes/s18/pen.py shot   (a still of the valley, takes the GPU queue)     python scenes/s18/pen.py line   (the drawing, CPU)"""
import sys,os; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); sys.path[:0]=[R,os.path.join(R,'scenes','s18')]
import numpy as np; from PIL import Image
SHOT='out/frames/s18_pen_shot.png'; OUT='assets/cut/s18/pen.png'
if sys.argv[1]=='shot':
    from kit.gpuq import gpu_slot
    from kit.engine import Stage; import val18 as VA
    with gpu_slot('s18 pen frames'):
        S=Stage(ss=1,w=1920,h=1080); N=VA.setup(S); S.begin(21.5); VA.draw(N,21.5,VA.acts(N,1.,0.)); S.post.update(bloom=0.,vig=0.,grain=0.,paper=0.,sharpen=0.); f=S.finish().copy()
    Image.fromarray(f).save(SHOT); print(SHOT)
else:
    import cv2; cv2.setNumThreads(4); from scipy.ndimage import gaussian_filter1d
    im=cv2.imread(SHOT); g=im.copy()
    for _ in range(5): g=cv2.bilateralFilter(g,9,34,7)
    f=g.astype(np.float32)/255; big=cv2.GaussianBlur(f,(0,0),7); leaf=np.clip((big[...,1]-np.maximum(big[...,2],big[...,0]))/.05,0,1); leaf=cv2.GaussianBlur(leaf,(0,0),5)
    lab=cv2.cvtColor(cv2.GaussianBlur(g,(0,0),1.2),cv2.COLOR_BGR2LAB); E=np.zeros(lab.shape[:2],np.uint8)
    for c,(lo,hi) in zip(range(3),((38,105),(26,64),(26,64))): E|=cv2.Canny(lab[...,c],lo,hi,L2gradient=True)
    E=cv2.morphologyEx(E,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)); E=cv2.ximgproc.thinning(E) if hasattr(cv2,'ximgproc') else E
    n,lb,st,_=cv2.connectedComponentsWithStats(E,connectivity=8); K=4; out=np.zeros((1080*2,1920*2),np.uint8); r=np.random.default_rng(3); k=0
    cs,_=cv2.findContours(E,cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)
    for c in cs:
        c=c[:,0].astype(np.float32); L=len(c); m=leaf[c[:,1].astype(int),c[:,0].astype(int)].mean(); ext=np.ptp(c,axis=0).max()
        if ext<16+75*m or L<34+240*m: continue
        q=np.stack([gaussian_filter1d(c[:,i],2.2,mode='wrap') for i in(0,1)],1)*2+1; w=1.5+.9*np.sin(np.arange(L)/23.+r.uniform(0,6))+r.uniform(-.2,.3); k+=1
        for i in range(0,L-1,3): a=q[i]; b=q[min(i+3,L-1)]; cv2.line(out,tuple(np.int32(a*16)),tuple(np.int32(b*16)),int(215-60*m),max(1,int(round(w[i]))),cv2.LINE_AA,4)
    out=cv2.GaussianBlur(out,(0,0),.8); Image.fromarray(out).save(OUT); print(OUT,k,'strokes'); Image.fromarray((np.stack([np.full_like(out,v) for v in(233,221,192)],2)*(1-out[...,None]/255.)+np.array([77,43,26])*(out[...,None]/255.)).astype(np.uint8)).resize((1920,1080),3).save('out/frames/s18_pen_look.jpg')
