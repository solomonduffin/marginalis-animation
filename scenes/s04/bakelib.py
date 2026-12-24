"""Shared helpers for the s04 bakes: noise, engraving, grading. numpy + cv2, CPU only."""
import os,sys,math,numpy as np,cv2
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R)
P='assets/plates/s04/'; C='assets/cut/s04/'
def rd(p): return cv2.cvtColor(cv2.imread(p),cv2.COLOR_BGR2RGB).astype(np.float32)/255
def wr(p,rgb,a=None):
    rgb=np.clip(rgb,0,1); rgb=np.repeat(rgb[...,None],3,-1) if rgb.ndim==2 else rgb
    o=rgb[...,::-1] if a is None else np.dstack([rgb[...,::-1],np.clip(a,0,1)]); cv2.imwrite(p,(o*255+.5).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,2]); print(p,o.shape)
def noise(h,w,cell,seed=0,oct=1):
    o=np.zeros((h,w),np.float32); a=1.; t=0
    for i in range(oct):
        c=max(1.5,cell/2**i); r=np.random.RandomState(seed+i*17); n=r.rand(int(h/c)+3,int(w/c)+3).astype(np.float32); o+=a*cv2.resize(n,(int((int(w/c)+3)*c),int((int(h/c)+3)*c)),interpolation=cv2.INTER_CUBIC)[:h,:w]; t+=a; a*=.5
    return o/t
def ss(a,b,x): u=np.clip((x-a)/(b-a),0,1); return u*u*(3-2*u)
def lum(a): return a@np.array([.299,.587,.114],np.float32)
def blur(a,s): return cv2.GaussianBlur(a,(0,0),s)
def lines(phase,cov,soft=.16):
    """engraved lines: phase in line units, cov 0..1 ink coverage. returns ink 0..1"""
    f=np.abs((phase%1.)-.5)*2; return ss(-soft,soft,cov-f)
def ramp(x,stops):
    """colour ramp: stops [(v,(r,g,b)),..] in 0..1"""
    v=[s[0] for s in stops]; return np.dstack([np.interp(x,v,[s[1][k] for s in stops]) for k in range(3)]).astype(np.float32)
COLD=[(0,(.010,.022,.030)),(.18,(.028,.062,.072)),(.42,(.085,.170,.170)),(.68,(.235,.375,.345)),(.88,(.50,.64,.57)),(1,(.74,.83,.73))]
def polymask(h,w,pts,soft=1.2):
    z=np.zeros((h,w),np.uint8); cv2.fillPoly(z,[np.round(np.array(pts)).astype(np.int32)],255,lineType=cv2.LINE_AA); return blur(z.astype(np.float32)/255,soft)
