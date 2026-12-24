import json,math
import numpy as np
FRONTHEAD=('head','eyes','brows','mouth','earL','tasL','earR','tasR'); BACKHEAD=('hood','earBL','tasBL','earBR','tasBR'); NOBR=('earBR','tasBR'); NOSL=('tasA','tasB'); ARMS={'armL','foreL','handL','foreLh','handLh','foreLo','armR','foreR','handR','foreRo','foreRh','handRh','flank','hugR','hugT','hugL','hugF','armF','armN','armG','armH'}          # drawn arms of the two special views; one set at a time
TS=.78
BACK0=dict(neck=(0,0,14),torso=0,earBL=-25,earBR=20,tasBL=22,tasBR=-20,tasS1=(66,0,0,TS,TS),tasS2=(-70,0,0,TS,TS),tasS3=(-72,0,0,TS,TS))
SIT0=dict(torso=-3,neck=(-8,0,10),armL=-14,foreL=-42,armR=14,foreR=62,tasA=(40,0,0,TS,TS),tasB=(-60,0,0,TS,TS),tasC=(70,0,0,TS,TS),tasD=(-66,0,0,TS,TS),earL=-10,earR=14)
# ------- the crest as a bent strip. All in card pixels.
def _spl(p,n):
    p=[np.array(q,float) for q in p]; q=[2*p[0]-p[1]]+p+[2*p[-1]-p[-2]]; o=[]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]; t=np.linspace(0,1,24,endpoint=False)[:,None]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o=np.vstack(o+[p[-1][None]]); L=np.r_[0,np.cumsum(np.hypot(*np.diff(o,axis=0).T))]; u=np.linspace(0,L[-1],n); return np.stack([np.interp(u,L,o[:,i]) for i in(0,1)],1),L[-1]
N=40
UP,LEN=_spl([(1160,668),(1165,604),(1196,540),(1254,490),(1326,476),(1378,496),(1394,546),(1394,612)],N)
def _ang(P): d=np.diff(P,axis=0); return np.unwrap(np.arctan2(d[:,1],d[:,0]))
AU=_ang(UP); _s=np.linspace(0,1,N-1); KH=.60        # beyond KH it is the cock's head: it stays stiff
_R=math.radians
AL=np.interp(_s,[0,.10,.20,.34,.48,KH],[AU[0],_R(-24),_R(14),_R(44),_R(66),_R(80)]); _k=int(np.searchsorted(_s,KH)); AL[_k:]=AL[_k-1]+(AU[_k:]-AU[_k-1])*.62
HW=np.interp(np.linspace(0,1,N),[0,.15,.32,.46,.55,.655,.70,1.],[128,116,86,56,40,42,86,88])
def crest_grid(c,lag=0.,curl=0.,slide=1.):
    """c: 0 limp .. 1 as painted (may overshoot). lag: the tip follows late (-1..1). returns (dst grid, source grid), card px"""
    k=c-lag*_s*_s; a=AL+(AU-AL)*k+curl*_s*_s; st=LEN/(N-1); P=np.vstack([UP[:1],UP[:1]+np.cumsum(np.stack([np.cos(a),np.sin(a)],1)*st,0)])
    P=P+slide*np.array([104.,10.])*max(0.,min(1.,1-c))          # limp, it has slid over to one side of the cap
    def fr(Q): T=np.gradient(Q,axis=0); T/=np.hypot(*T.T)[:,None]; return np.stack([-T[:,1],T[:,0]],1)
    n0,n1=fr(UP),fr(P); v=np.linspace(-1,1,9); kap=np.convolve(np.pad(np.gradient(np.r_[a,a[-1]])/st,3,'edge'),np.ones(7)/7,'valid')      # inner side of the bend is squeezed, not folded
    k0=np.convolve(np.pad(np.gradient(np.r_[AU,AU[-1]])/st,3,'edge'),np.ones(7)/7,'valid'); w=HW[:,None]*v[None]; inn=np.maximum(0,np.sign(w)*(kap-k0)[:,None])*np.abs(w); f=1/(1+1.1*inn); return P[:,None]+n1[:,None]*(w*f)[...,None],UP[:,None]+n0[:,None]*w[...,None]
