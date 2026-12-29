"""cheap still test on the processor (no GPU): are the two pictures that exist enough for an EXACTLY self-similar picture, window > red room > window ..., and for the Print Gallery turn (Escher) without a seam?
Run from the project folder: .venv/Scripts/python.exe research/pass4/droste_test.py PHASE WARP OUT.jpg   Needs win_a.png, room_092.png and fall.npz in assets/plates/s40/fall/ (only on this laptop).
PHASE 0..1 one whole level of zoom, WARP 0 plain nesting, 1 Print Gallery"""
import sys,numpy as np,cv2
from scipy.ndimage import map_coordinates
ph,warp,out=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3]; P='assets/plates/s40/fall/'
win=cv2.imread(P+'win_a.png')[...,:3].astype(np.float32); K=92; room=cv2.imread(f'{P}room_{K:03d}.png',-1).astype(np.float32); z=np.load(P+'fall.npz'); DR,FR=float(z['DR'][K-80]),float(z['FR'][K-80])
RIM=371/360.                       # outer radius of the gold rim in win_a, in half heights
A=.50/FR; GAP=1.10; S=1/(A*DR/(RIM*GAP)); L=np.log(S); print('door',DR,'front',FR,'ratio of one level',round(S,2))
def look(im,x,y,sc):              # picture im enlarged sc times about the middle, read at x,y (half heights, y up)
    h,w=im.shape[:2]; u=(x/sc*360+w/2).astype(np.float32); v=(-y/sc*360+h/2).astype(np.float32); return cv2.remap(im,u-.5,v-.5,cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
def mip(im,n=6): r=[im]; [r.append(cv2.pyrDown(r[-1])) for _ in range(n)]; return r
Wm,Rm=mip(win),mip(room)
def lk(M,x,y,sc,px): k=int(np.clip(np.floor(np.log2(max(1.,px/sc*360))),0,6)); return look2(M[k],x,y,sc,2.**k)
def look2(im,x,y,sc,q): h,w=im.shape[:2]; return cv2.remap(im,(x/sc*360/q+w/2-.5).astype(np.float32),(-y/sc*360/q+h/2-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
W,H=1920,1080; X,Y=np.meshgrid((np.arange(W)-W/2+.5)/(H/2),-(np.arange(H)-H/2+.5)/(H/2)); p=X+1j*Y
w=np.log(p+1e-9)-ph*L*1.; b=1-1j*L/(2*np.pi)*warp; w=(np.log(p+1e-9)*b)-ph*L
r=w.real; n=np.floor((r-np.log(RIM))/L)+1; r0=r-n*L        # every point is brought into the one ring between rim/S and rim
q=np.exp(r0+1j*w.imag); x,y=q.real,q.imag; pxl=abs(b)*np.abs(q)/np.maximum(np.abs(p),1e-3)*(2/H)
o=np.zeros((H,W,3),np.float32); lev=np.clip(np.floor(np.log2(np.maximum(1,pxl*360))),0,6)
def pick(M,sc):
    out=None
    for k in range(7):
        m=np.clip(np.floor(np.log2(np.maximum(1,pxl/sc*360))),0,6)==k
        if not m.any(): continue
        a=look2(M[k],x,y,sc,2.**k)
        if out is None: out=np.zeros_like(a)
        out[m]=a[m]
    return out
c=pick(Wm,1.); rm=pick(Rm,A); a=rm[...,3:]/255; a=a*(np.hypot(x,y)<A*FR*1.4)[...,None]; inside=(np.hypot(x,y)<A*DR*1.05)[...,None]; night=np.array([92,24,4],np.float32)*.9     # what is seen between the door and the next rim: the blue night
c=rm[...,:3]*a+(1-a)*np.where(inside,night,c); cv2.imwrite(out,cv2.resize(c,(960,540),interpolation=cv2.INTER_AREA).clip(0,255).astype(np.uint8),[1,92])
