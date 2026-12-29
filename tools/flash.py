"""python tools/flash.py FILE [FILE ...]     could the picture be dangerous for people with photosensitive epilepsy?
The rule of WCAG 2 (2.3.1), measured on a grid of 64 x 36 cells: a flash is a pair of opposite changes of relative luminance of at least 0.10 where the darker
side is below 0.80 (or of saturated red). Not allowed: more than 3 flashes in one second, at once, over more than a quarter of any field one third of the picture wide and high.
Measured on the mean light of every block that is a quarter of such a field, so small things that flicker each for itself do not count; an area made of scattered pieces flashing together would be missed.
Prints the worst second of every file. A help, not a certificate (that is a PEAT or Harding test)."""
import sys,subprocess as sp,numpy as np
W,H=64,36; FPS=24; FW,FH=W//3,H//3
def read(f):
    b=sp.run(['ffmpeg','-v','error','-i',f,'-vf',f'fps={FPS},scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).reshape(-1,H,W,3)/255.
def turns(v,step,ok):
    """v: n x cells. +1 / -1 at the frame where a cell has completed a change up / down of at least `step`, opposite to its last one"""
    n,c=v.shape; hi=v[0].copy(); lo=v[0].copy(); way=np.zeros(c,int); out=np.zeros((n,c),np.int8)
    for i in range(1,n):
        x=v[i]; hi=np.maximum(hi,x); lo=np.minimum(lo,x)
        up=(x-lo>=step)&(way!=1)&ok(lo); dn=(hi-x>=step)&(way!=-1)&ok(x)&~up; t=up|dn
        out[i]=up.astype(np.int8)-dn; way=np.where(up,1,np.where(dn,-1,way)); hi=np.where(t,x,hi); lo=np.where(t,x,lo)
    return out
def blocks(v):
    """n x cells -> the mean of every block as large as a quarter of a field (1/6 of the picture wide and high), sliding"""
    bw,bh=FW//2,FH//2; g=v.reshape(-1,H,W); c=np.pad(g.cumsum(1).cumsum(2),((0,0),(1,0),(1,0)))
    return np.stack([(c[:,y+bh,x+bw]-c[:,y,x+bw]-c[:,y+bh,x]+c[:,y,x])/(bw*bh) for y in range(0,H-bh+1,3) for x in range(0,W-bw+1,3)],1)
def worst(v,step,ok):
    """the most flashes (two opposite turns) in one second of any such block"""
    t=np.abs(turns(blocks(v),step,ok)).astype(int); n=len(t); c=np.vstack([np.zeros((1,t.shape[1]),int),t.cumsum(0)]); k=np.stack([(c[min(n,i+FPS)]-c[i]).max() for i in range(n)])/2
    return float(k.max()),float(k.argmax())/FPS
if __name__=='__main__':
    bad=0
    for f in sys.argv[1:]:
        a=read(f); l=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4); Y=(l@[.2126,.7152,.0722]).reshape(len(a),-1)
        R=l[...,0]; s=l.sum(-1)+1e-6; red=(np.where(R/s>=.8,np.maximum(R-l[...,1]-l[...,2],0)*320,0)).reshape(len(a),-1)
        g=worst(Y,.1,lambda d:d<.8); r=worst(red,20,lambda d:d>-1); no=g[0]>3 or r[0]>3; bad+=no
        print(f"{'LOOK' if no else 'ok  '} {f}  light: {g[0]:.1f} flashes a second at {g[1]:.1f} s | red: {r[0]:.1f} at {r[1]:.1f} s",flush=True)
    print(bad,'over the limit of 3')
