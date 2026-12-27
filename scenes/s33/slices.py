"""Cuts the hand (hand.py) into leaves. slices.py OUT a b : one npz a frame (24 a second), or slices.py OUT still T.
Wrong hand, six, five: the change runs through the leaves as a wave from the wrist to the finger tips."""
import sys,os,math,numpy as np; sys.path.insert(0,'scenes/s33'); from hand import *; from hclock import *; from skimage.measure import find_contours,approximate_polygon
n=np.array([-math.sin(math.radians(33)),math.cos(math.radians(33)),.12]); n/=np.linalg.norm(n); e1=np.cross(n,[0,0,1.]); e1/=np.linalg.norm(e1); e2=np.cross(e1,n)     # e1 ~ across, e2 ~ up out of the palm
D=[]; q=99.
while q>-190: D.append(q); q-=1.42 if q>-8 else 1.42+.030*(-8-q)**1.12
D=np.array(D); K=len(D); U=(D[0]-D)/(D[0]-D[-1])
def ease(u): u=min(1.,max(0.,u)); return u*u*(3-2*u)
def stage(t,u):
    """u 0 finger tip, 1 far end of the arm: the wave starts at the wrist (u .45) and ends at the tips"""
    d=max(0.,(.50-u))/.50; return ease((t-T1-.30*d)/.42)+ease((t-T2-.30*d)/.42)
def closed(t): return round((.06*(1-ease((t-T2-.15)/.75)) if t<F0 else ease((t-F0)/(F1-F0)))*200)/200.          # it opens as it gets it right; from F0 on the fist
AX=np.array([1.5,0,8.])          # the line it rolls about: through the hollow
def cut(t):
    res=.55; a=np.arange(-52,70,res); b=np.arange(-34,62,res); A,B=np.meshgrid(a,b); out=[]; cache={}
    ro=math.radians(roll(t)); cr,sr=math.cos(ro),math.sin(ro)
    for k,d in enumerate(D):
        st=round(stage(t,U[k])*40)/40.; c=closed(t)
        if (st,c) not in cache: cache[st,c]=pose(st,c,grip=1.)[0]
        P=cache[st,c].copy()
        if d<-45:                                    # behind the wrist the arm slowly stops being an arm
            pass
        o=np.array([0,d/n[1],0]) ; X=o+A.reshape(-1,1)*e1+B.reshape(-1,1)*e2; far=X[:,1].min()>-200
        Y=X.copy(); Y[:,1]=np.maximum(Y[:,1],-58.)
        if ro: q=Y-AX; Y=np.stack([q[:,0]*cr+q[:,2]*sr,q[:,1],-q[:,0]*sr+q[:,2]*cr],1)+AX          # the form rolls, the cuts stay: from every side one sees black leaves with gold rims
        #      # the forearm goes on for ever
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
            h=f/24.; q=T1 if T1<0 else h
            if not os.path.exists(p) and not any(a<h<b for a,b in((.0,T1-.05),(3.55,F0),(max(F1,R1)+.02,99))): save(p,h)
    print('leaves',K)
