# where does the melting point of the spiral fall in the picture? cost of a path: how flat and big the stretched patch is
import sys; sys.path[:0]=['scenes/s40','.']
import numpy as np,cv2,json,tl
q=json.load(open('assets/plates/s40/loop/level.json')); L,lr,N=q['L'],q['lr'],q['N']; a=L/2/np.pi
im=cv2.imread('assets/plates/s40/loop/level.png').astype(np.float32); im=cv2.resize(im,(N//4,im.shape[0]//4),interpolation=cv2.INTER_AREA); H,W=im.shape[:2]
r=24; wrap=cv2.copyMakeBorder(im,r*2,r*2,r*2,r*2,cv2.BORDER_WRAP); g=lambda x,s:cv2.GaussianBlur(x,(0,0),s)
sd=np.sqrt(np.maximum(0,g(wrap*wrap,9)-g(wrap,9)**2)).sum(2)[r*2:-r*2,r*2:-r*2]; m=g(wrap,5)[r*2:-r*2,r*2:-r*2]
blue=(m[...,0]>70)&(m[...,2]<60)&(m[...,1]<70)
cost=np.exp(-sd/60); cost=np.where(blue,.25*cost,cost); print('flat red cost',np.percentile(cost,[5,50,95]).round(2))
cv2.imwrite('out/tmp/pinch_cost.jpg',cv2.resize(np.vstack([im,np.repeat((cost*255)[...,None],3,2)]),(1200,900)))
k=-np.log(1-1j*a)-1j*a*np.log(-1j*a/(1-1j*a))
V=.72
def path(th0,row,dur):       # c goes in from ln 1.0 to ln -1.5 in dur seconds; row: phase of Z at the middle
    t=np.linspace(0,1,60); s=t*t*(3-2*t)*.5+t*.5; lc=1.0-2.5*s; w=lc+1j*(th0-.16*dur*t)+k-(row+V*dur*(t-.5))
    v=((w.real-lr)/L)%1; u=(w.imag/2/np.pi)%1; c=cost[(v*H).astype(int)%H,(u*W).astype(int)%W]; area=np.exp(2*lc)*np.clip((.75-lc)/.4,0,1); area=np.minimum(area,1.2); return (c*area).mean()*dur
for dur in (.8,1.1,1.4):
    R=[(path(th,row,dur),th,row) for th in np.linspace(-np.pi,np.pi,72,endpoint=False) for row in np.linspace(0,L,48,endpoint=False)]; R.sort(); print(dur,'best',[tuple(np.round(x,3)) for x in R[:6]],'median',round(R[len(R)//2][0],3),'worst',round(R[-1][0],3))
