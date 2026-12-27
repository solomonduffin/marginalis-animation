"""python scenes/s19/pinbake.py     the last pinhole: the tear of kit/tear.py (same outline, same torn skin, same engraved violet and blue flames), small, 36 drawings, 8 a second -> assets/cut/s19/pin00..35.png, transparent (its middle is the middle of the picture, 1 r = PR px). margin.pin() draws them; nothing of the kit is needed there, so the page can be drawn on a stage of any size"""
import sys,os; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); sys.path[:0]=[R]
import numpy as np,cv2
N=36; HALF=520; PR=120.; RR=300.          # RR: radius in the bake (stage units); the picture shows +-HALF of it
OFF=dict(bloom=0.,vig=0.,grain=0.,paper=0.,sharpen=0.,expo=1.,sat=1.,contrast=1.)
def bake(S,glow=.80,n=N,out='assets/cut/s19/pin',**kw):
    from kit import tear as TR; size=int(round(2*HALF*PR/RR)); q=[]
    for i in range(n):
        t=i/8.; two=[]
        for bg in((0,0,0),(1,1,1)):
            S.begin(t,bg); S.camera(); TR.tear(S,0,0,RR,t,**{**dict(glow=glow,N=12,ring=0.,cracks=.55,reach=1.35,flaps=1.,band=1.15,thick=1.5,spill=0.,shadow=0.),**kw}); S.post.update(**OFF); two.append(S.finish().astype(np.float32)[540-HALF:540+HALF,960-HALF:960+HALF])
        b,w=two; a=np.clip(1-(w-b).mean(2)/(w-b)[:6].mean(),0,1); c=np.clip(b/np.maximum(a,.02)[...,None],0,255); p=np.dstack([c*a[...,None],a*255]); p=cv2.resize(p,(size,size),interpolation=cv2.INTER_AREA); a=p[...,3:]/255.; q.append(np.dstack([np.clip(p[...,:3]/np.maximum(a,.02),0,255)[...,::-1],p[...,3]]).astype(np.uint8))
    for i,p in enumerate(q): cv2.imwrite(f'{out}{i:02d}.png',p)
    only_light(q,out); return q
def only_light(q,out='assets/cut/s19/pin'):
    """the flames without the torn skin -> pinf00..35.png: what shines after the candlelight has been laid over the page"""
    from kit import tear as TR; n=q[0].shape[0]; m=np.zeros((n*4,n*4),np.uint8); cv2.fillPoly(m,[np.round((TR.contour()*.93*PR+n/2)*4).astype(np.int32)],255); m=cv2.GaussianBlur(cv2.resize(m,(n,n),interpolation=cv2.INTER_AREA),(0,0),4.)/255.
    for i,p in enumerate(q): cv2.imwrite(f'{out}f{i:02d}.png',np.dstack([p[...,:3],(p[...,3]*m).astype(np.uint8)]))
if __name__=='__main__':
    from kit.gpuq import gpu_slot; from kit.engine import Stage
    if 'hole' in sys.argv:          # for the close view: the same tear burning low, its heart black, its torn skin thick: one sees a hole, not a spark -> hole00..35.png, holef..
        with gpu_slot('s19 hole frames'): bake(Stage(ss=1),glow=.42,out='assets/cut/s19/hole',cracks=1.,reach=1.6,band=1.7,thick=2.2)
    else:
        with gpu_slot('s19 pinhole frames'): bake(Stage(ss=1))
