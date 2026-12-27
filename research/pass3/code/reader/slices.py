"""Cuts the hand (hand.py) into leaves. slices.py OUT a b : one npz a frame (24 a second), or slices.py OUT still T.
Wrong hand, six, five: the change runs through the leaves as a wave from the wrist to the finger tips."""
import sys,os,math,numpy as np; sys.path.insert(0,'out/check/reader'); from hand import *; from skimage.measure import find_contours,approximate_polygon
n=np.array([-math.sin(math.radians(33)),math.cos(math.radians(33)),.12]); n/=np.linalg.norm(n); e1=np.cross(n,[0,0,1.]); e1/=np.linalg.norm(e1); e2=np.cross(e1,n)     # e1 ~ across, e2 ~ up out of the palm
D=[]; q=99.
while q>-190: D.append(q); q-=1.42 if q>-8 else 1.42+.030*(-8-q)**1.12
D=np.array(D); K=len(D); U=(D[0]-D)/(D[0]-D[-1])
T0,T1,T2=0.,1.75,3.15
def ease(u): u=min(1.,max(0.,u)); return u*u*(3-2*u)
def stage(t,u):
    """u 0 finger tip, 1 far end of the arm: the wave starts at the wrist (u .45) and ends at the tips"""
    d=max(0.,(.50-u))/.50; return ease((t-T1-.30*d)/.42)+ease((t-T2-.30*d)/.42)
def closed(t): return .10*(1-ease((t-3.3)/.75)) if t<7 else ease((t-7)/1.2)          # it opens as it gets it right; t>7 = the fist
def cut(t):
    res=.55; a=np.arange(-52,70,res); b=np.arange(-34,62,res); A,B=np.meshgrid(a,b); out=[]; cache={}
    for k,d in enumerate(D):
        st=round(stage(t,U[k])*40)/40.; c=closed(t)
        if (st,c) not in cache: cache[st,c]=pose(st,c)[0]
        P=cache[st,c].copy()
        if d<-45:                                    # behind the wrist the arm slowly stops being an arm
            pass
        o=np.array([0,d/n[1],0]) ; X=o+A.reshape(-1,1)*e1+B.reshape(-1,1)*e2; far=X[:,1].min()>-200
        Y=X.copy(); Y[:,1]=np.maximum(Y[:,1],-58.)      # the forearm goes on for ever
        f=field(Y,P).reshape(A.shape); L=[]
        for q in find_contours(np.pad(f,1,constant_values=9.),0.):
            q=approximate_polygon(q-1,.10)
            if len(q)<6: continue
            p=np.c_[a[0]+q[:-1,1]*res,b[0]+q[:-1,0]*res]; ar=.5*np.sum(p[:,0]*np.roll(p[:,1],-1)-p[:,1]*np.roll(p[:,0],-1))
            if abs(ar)<1.2: continue
            if ar<0: p=p[::-1]
            L.append(p)
        out.append((o,L))
    return out
def save(f,t):
    S=cut(t); pts=[];idx=[]
    for k,(o,L) in enumerate(S):
        for p in L: idx.append((k,len(p))); pts.append(p)
    np.savez(f,pts=np.concatenate(pts).astype('f4'),idx=np.array(idx),o=np.array([o for o,_ in S]),e1=e1,e2=e2,n=n,D=D,U=U,t=t)
if __name__=='__main__':
    os.makedirs(sys.argv[1],exist_ok=True)
    if sys.argv[2]=='still':
        for t in sys.argv[3:]: save(f'{sys.argv[1]}/t{float(t):.2f}.npz',float(t))
    else:
        for f in range(int(sys.argv[2]),int(sys.argv[3])):
            p=f'{sys.argv[1]}/{f:05d}.npz'
            if not os.path.exists(p): save(p,f/24.)
    print('leaves',K)
