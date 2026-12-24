"""Paint big page textures once: python scenes/s01/pages.py ivy assets/plates/s01/page_ivy.png   (4400 px wide, in four tiles)"""
import sys,os; sys.path.insert(0,os.getcwd())
import numpy as np
from PIL import Image
from kit.gpuq import gpu_slot
def render(draw,W=4400,ss=2):
    """draw(S,x,y,scale) paints a page with the frame centre at (x,y)"""
    from kit.engine import Stage
    S=Stage(ss=ss); s=W/3300.; HH=int(round(2320*s)); out=np.zeros((HH,W,4),np.float32); tw,th=S.RW,S.RH; k=s/ss
    for y0 in range(0,HH,th):
        for x0 in range(0,W,tw):
            S.begin(0); cx,cy=x0+tw/2-W/2,y0+th/2-HH/2                  # tile centre, page pixels from the page centre
            with S.group(keep=True) as g: draw(S,-cx/ss,-cy/ss-80*k,k)
            a=np.frombuffer(g['fbo'].read(components=4,dtype='f2',alignment=1),np.float16).reshape(th,tw,4)[::-1]; S._pool+=S._stack; S._stack=[]; h,w=min(th,HH-y0),min(tw,W-x0); out[y0:y0+h,x0:x0+w]=a[:h,:w]
    return out
if __name__=='__main__':
    from kit.page import page
    with gpu_slot('s01 page texture'): a=render(lambda S,x,y,s:page(S,sys.argv[1],x,y,s,glint=.15))
    al=a[...,3:4]; bg=np.array([.80,.74,.62]); rgb=a[...,:3]+bg*(1-np.clip(al,0,1)); Image.fromarray((np.clip(rgb,0,1)*255).astype(np.uint8)).save(sys.argv[2]); print(sys.argv[2],rgb.shape,al.min())
