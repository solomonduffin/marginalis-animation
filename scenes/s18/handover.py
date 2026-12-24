"""the finished page for scene 19 (straight on, no camera, no grade).   python scenes/s18/handover.py still | alive      (takes the GPU queue by itself)
 out/handover/page_full.png        4000 px wide, everything, Fool, Marotte, snail, pinhole
 out/handover/page_full_clean.png  the same without what scenes/s19/margin.py draws by itself (branch, Fool, Marotte, snail, pinhole, initial). Draw Margin over it with veil=0
 out/handover/page_alive/NN.png    32 states of the clean page, 8 a second, a 4 second loop, 2640 px wide"""
import sys,os; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); sys.path[:0]=[R,os.path.join(R,'scenes','s18')]
import numpy as np,time; from PIL import Image
from concurrent.futures import ThreadPoolExecutor
from kit.gpuq import gpu_slot; from kit.engine import Stage; import pagecast
X=pagecast._load('s18scene','scenes/s18/scene.py'); W,H=3300,2320; OFF=dict(bloom=0.,vig=0.,grain=0.,paper=0.,sharpen=0.,expo=1.,sat=1.,contrast=1.)
def grab(S):
    """the frame at render size instead of stage size"""
    o=(S._out,S.w,S.h); S._out=S._gl.framebuffer([S._gl.texture((S.RW,S.RH),3)]); S.w,S.h=S.RW,S.RH
    try: return S.finish().copy()
    finally: S._out.release(); S._out,S.w,S.h=o
class Tall:
    """kit/outsider.py counts in halves of a 1080 high stage; this stage is 2320 high, so the gem in the initial was drawn off the page"""
    def __init__(s,S): s.S=S
    def project(s,*a): x,y=s.S.project(*a)[:2]; return x*1080/H,y*1080/H
    def __getattr__(s,k): return getattr(s.S,k)
def tall(m):
    o=m.outsider; m.outsider=lambda S,*a,**k:o(Tall(S),*a,**k)
def valleys(ss,ts):
    S=Stage(ss=ss,w=1920,h=1080); S.v2=X.VA.setup(S); X.HE.setup(S); o=[]
    for t in ts: S.begin(t); X.cleanpool(S); X.HE.picture(S,999.,t); S.post.update(**OFF); o.append(grab(S))
    return o
def render(mode):
    D='out/handover/'; jobs=[]; ex=ThreadPoolExecutor(4); os.makedirs(D+'page_alive',exist_ok=True)
    if mode=='still': ts=[X.DUR]*2; k=4000/W; V=valleys(1.5,[X.OLD])*2
    else: ts=[X.DUR+i/8. for i in range(32)]; k=.8; V=valleys(1,[t-X.DUR+X.OLD for t in ts])
    S=Stage(ss=k,w=W,h=H); X.setup(S); S.v2=None; [tall(m) for m in {id(m):m for m in (X.V1,X.MG,X.HE,X.PC)}.values()]; old=X.valley
    for i,(t,v) in enumerate(zip(ts,V)):
        S.begin(t,(.83,.77,.65)); vt=S._gl.texture((v.shape[1],v.shape[0]),3,np.ascontiguousarray(v[::-1]).tobytes(),alignment=1); X.valley=lambda S,t,p,c,pv,poet=None:(X.pagecam(S),S.layer_sprite(vt,0,0,w=1920))
        X.fullpage(S,t,margin=(mode=='still' and i==0)); S.post.update(**OFF); f=grab(S); vt.release(); p=D+(('page_full.png','page_full_clean.png')[i] if mode=='still' else f'page_alive/{i:02d}.png'); jobs.append(ex.submit(lambda f=f,p=p:Image.fromarray(f).save(p,compress_level=3)))
    X.valley=old; return jobs
def main(mode):
    with gpu_slot('s18 page '+mode): jobs=render(mode)
    for j in jobs: j.result()
    print(mode,'ok',time.strftime('%H:%M:%S'))
if __name__=='__main__': main(sys.argv[1])
