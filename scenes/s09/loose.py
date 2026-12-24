"""the border comes unstitched: leaves lift, tremble, let go and spiral into the light; stems are drawn in after them like threads"""
import numpy as np, math, copy
from kit.motion import *
from kit import page as pg
A=pg.A
class Loose:
    def __init__(s,V,C,R,t0,seed=5):
        """V: the Vine; C: where everything goes; t0: when the first leaf lets go"""
        s.V=V; s.C=np.array(C,float); g=np.random.default_rng(seed); s.n=len(V.arr); s.h=g.random((s.n,6)); s.R=R; s.ip=V.ip
        s.T=s.when(V.ip)+.95*s.h[:,0]**1.6+np.where(V.il==1,.0,.12); s.dur=1.25+.55*s.h[:,1]; s.t0=t0; s.vis=V.arr.copy(); s.kill=None
    def when(s,p):
        d=p-s.C; r=np.hypot(d[...,0],d[...,1]); f=np.arctan2(-d[...,0],d[...,1])%(2*np.pi); up=np.abs(f-np.pi)/np.pi; w=(d[...,1]>0)&(np.abs(d[...,0])<216+.20*r); return np.clip((r-s.R)/620,-.3,1.4)*1.0+1.15*up+99.*w          # the strip that carries the tower keeps its ivy
    def split(s,t):
        """(what still lies on the page, what is in the air)"""
        V=s.V; u=(t-s.t0-s.T)/s.dur; L=copy.copy(V); L.arr=V.arr[u<=0]; L.ig=V.ig[u<=0]; L.ip=V.ip[u<=0]; L.il=V.il[u<=0]; rs=[]; fl=[]
        for r in V.rib:
            q=(t-s.t0-s.when(r['p'])-.55)/1.7
            if q.max()<=0: rs.append(r); continue
            k=np.where(q<=0)[0]
            if len(k)>2 and not (len(q)<16 and q.max()>.10): rs.append(dict(r,p=r['p'][k],g=r['g'][k],w=r['w'][k]))
            if len(q)<16 and q.max()>.10: continue
            m=np.where(q>-.02)[0]
            for m in np.split(m,np.where(np.diff(m)>1)[0]+1):
                if len(m)>1 and q[m].min()<1: fl.append((r,m,q[m]))
        L.rib=rs; return L,fl,u
    def fly(s,S,t,fl,u,dark=0.,glint=.5,clear=None,rib=1.):
        """clear: (x,y,rx,ry), the place round the king that stays free"""
        V=s.V; C=s.C; byt={}; free=lambda P: 1. if clear is None else (lambda v: v*v*(3-2*v))(np.clip((np.hypot((P[:,0]-clear[0])/clear[2],(P[:,1]-clear[1])/clear[3])-.62)/.45,0,1))
        for r,m,q in fl:
            q=np.clip(q,0,1); p=r['p'][m]; d=p-C; R0=np.hypot(*d.T); f=np.arctan2(d[:,1],d[:,0]); e=q**2.1; R1=R0*(1-e)*(1+.05*np.sin(q*3.14)); f=f+.85*e+.10*np.sin(q*6.3+r['v']*9)*q; P=C+np.stack([np.cos(f),np.sin(f)],1)*R1[:,None]; thr=.985*rib; k=q<max(thr,1e-3); fr=free(P)*np.ones(len(P))*np.sqrt(np.clip((thr-q)/.14,0,1))          # the light eats a stem from its inner end; it runs out in a point
            ix=np.where(k&(fr>.03))[0]
            for run in np.split(ix,np.where(np.diff(ix)>1)[0]+1):          # one ribbon for each piece: never a line across a gap
                if len(run)>1: byt.setdefault(r['tex'],[]).append((P[run],r['w'][m][run]*1.45*(1-.55*e[run])*fr[run],r['v']))
        ti=tuple(1-dark*v for v in(.72,.80,.45))
        for tx,L in byt.items(): pg._ribbons(S,S.pagekit['soft'],[(p,w*1.7,0.) for p,w,v in L],1.,0,.30,(.12,.05,.07),off=(5,10)); pg._ribbons(S,A+f'stem_{tx}.png',L,1.,0,1.,ti)
        m=(u>0)&(u<1)
        if not m.any(): return
        a=V.arr[m].copy(); q=u[m]; h=s.h[m]; ip=V.ip[m]; lift=np.clip(q/.16,0,1); e=np.clip((q-.13)/.87,0,1)**2.0; d=ip-C; R0=np.hypot(*d.T); f=np.arctan2(d[:,1],d[:,0])+(.75+.5*(h[:,2]-.4))*e; R1=R0*(1-e)*(1+.20*(h[:,3]-.2)*np.sin(q*3.14)); P=C+np.stack([np.cos(f),np.sin(f)],1)*R1[:,None]
        P[:,1]-=26*np.sin(np.clip(q/.3,0,1)*1.57)*(1-e); sp=(h[:,4]-.5)*15*e+.35*np.sin(q*30+h[:,5]*9)*lift*(1-e); fl_=np.where(e>0,np.cos(e*(9+14*h[:,5])),1.); fl_=np.where(np.abs(fl_)<.50,.50*np.sign(fl_+1e-6),fl_); sc=(1+.28*np.sin(np.clip(e*1.3,0,1)*3.14))*(1-.72*e**1.3)*(1+.12*lift); c,n=np.cos(sp),np.sin(sp)
        rel=a[:,0:2]-ip; ux,uy,vx,vy=a[:,2]*fl_,a[:,3]*fl_,a[:,4],a[:,5]; rx=rel[:,0]; ry=rel[:,1]; a[:,0]=P[:,0]+(c*rx-n*ry)*sc; a[:,1]=P[:,1]+(n*rx+c*ry)*sc; a[:,2]=(c*ux-n*uy)*sc; a[:,3]=(n*ux+c*uy)*sc; a[:,4]=(c*vx-n*vy)*sc; a[:,5]=(n*vx+c*vy)*sc
        over=np.clip((s.R*.97-R1)/220,0,1); a[:,11]*=(1-.30*(1-np.abs(fl_)))*(1-dark*.10-over*.08); a[:,10]*=np.clip((1-q)/.05,0,1); fr=free(P)*np.ones(len(P))*np.where(h[:,5]<.45,np.clip(1-e*9,0,1),1.); a[:,2:6]*=fr[:,None]          # nearly half of them never get far: the light stays clean; a[:,13]=1+lift*3+e*5; o=np.argsort(-R1); a=a[o[fr[o]>.12]]
        pg._inst(S,a,0,.34,(3.2,6.),9.,glint,(1.,1-.10*dark,1.),1.)
