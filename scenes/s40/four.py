"""the exact 120-cell and its turn in four dimensions; numpy only, shared by r40.py (Blender) and scene.py (the white rings).
Axes: x right, y away from us, z up, w the fourth. Picture = stereographic: st(X) = xyz/(1-w). The red room starts in the middle (w=-1).
th turns the red room along the ring of ten rooms (y,w), tw is the slow turn of the rose in (x,z)."""
import numpy as np
Z=np.load('out/check/dim/c120.npz'); V,E,C,F,fc,own=[Z[k] for k in('V','E','C','F','fc','own')]
red=int(np.argmax(C[:,0])); f0=next(i for i,cc in enumerate(fc) if red in cc); m=V[F[f0]].mean(0); m[0]=0; n3=m[1:]/np.linalg.norm(m[1:])
def turnto(a,b): v=np.cross(a,b); c=a@b; K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K+K@K/(1+c)
R3=turnto(n3,np.array([0,-1.,0]))
def R4(a,b,t): M=np.eye(4); c,q=np.cos(t),np.sin(t); M[a,a]=c; M[b,b]=c; M[a,b]=-q; M[b,a]=q; return M
base=lambda X:np.concatenate([X[...,1:]@R3.T,-X[...,:1]],-1)
V0=base(V); C0=base(C); REDV=own[red]
def turn(th,tw): return R4(1,3,-th).T@R4(0,2,tw).T
def st(X): return X[...,:3]/(1-X[...,3:]+1e-7)
def ss(a,b,x): u=np.clip((x-a)/(b-a),0,1); return u*u*(3-2*u)
# ---- the white rings: every beam grows along its own bend until it is a whole circle, and turns a little until it is one ring of a Hopf fibration: every ring goes once through every other
SHELL=[(20,200,10,.42),(38,300,10,.50),(56,300,10,.50),(74,400,10,.60)]      # (degrees from the axis, rings in this shell, petals, width of a petal against its place): 1200 = one ring for every beam
def _rings():
    a,b=V0[E[:,0]],V0[E[:,1]]; m=a+b; m/=np.linalg.norm(m,axis=1,keepdims=True); d=b-a; d-=(d*m).sum(1,keepdims=True)*m; d/=np.linalg.norm(d,axis=1,keepdims=True); half=np.arccos(np.clip((a*b).sum(1),-1,1)).mean()/2
    eta=np.arctan2(np.hypot(m[:,0],m[:,2]),np.hypot(m[:,1],m[:,3])); a1=np.arctan2(m[:,2],m[:,0]); a2=np.arctan2(m[:,3],m[:,1]); be=np.mod(a1-a2,2*np.pi)
    # five beams that are one beam turned by 72 degrees stay five: so the change is a kaleidoscope and not a tangle
    T=2*np.pi/5; orb=[]; free=np.ones(len(m),bool)
    for k in np.argsort(np.round(np.mod(be+1e-5,T),4)+10*np.round(eta,4)):
        if free[k]: js=[int(np.argmax(m@R4(0,2,n*T)@m[k])) for n in range(5)]; free[js]=False; orb.append(js)
    orb=np.array(orb); assert orb.shape==(240,5) and free.sum()==0
    E2=np.zeros(len(m)); B2=np.zeros(len(m)); SH=np.zeros(len(m),int); PO=np.zeros(len(m)); i=0
    for k,(g,n,pe,wi) in enumerate(SHELL):
        n5,p5=n//5,pe//5; q=n5//p5; G=orb[i:i+n5]; G=G[np.argsort(np.mod(be[G[:,0]],T))]; c=((np.arange(n5)//q)+.5*(k%2)+wi*((np.arange(n5)%q+.5)/q-.5))*T/p5
        base_=c+(be[G[:,0]]-np.mod(be[G[:,0]],T))
        for r_ in range(5): sg=np.round((be[G[:,r_]]-be[G[:,0]])/T); B2[G[:,r_]]=base_+sg*T
        E2[G]=np.radians(g); SH[G]=k; PO[G]=(np.abs(np.arange(n5)%q-q//2)/(q/2.))[:,None]; i+=n5
    m2=np.stack([np.sin(E2)*np.cos(B2+a2),np.cos(E2)*np.cos(a2),np.sin(E2)*np.sin(B2+a2),np.cos(E2)*np.sin(a2)],1); d2=np.stack([-m2[:,2],-m2[:,3],m2[:,0],m2[:,1]],1); d=np.where(((d*d2).sum(1)<0)[:,None],-d,d); return m,d,m2,d2,half,SH,PO
# the order of beams that lie equally far depends on the version of numpy: Blender's chose other rings than ours, and the forty gold rings jumped into forty others. So the table is made once, by our python, and read by both
_T='assets/plates/s40/rings_table.npz'; import os as _os
if not _os.path.exists(_T): np.savez(_T,**dict(zip(('RM','RD','RM2','RD2','HALF','RSH','RPOS'),_rings())))
_z=np.load(_T); RM,RD,RM2,RD2,RSH,RPOS=[_z[k] for k in('RM','RD','RM2','RD2','RSH','RPOS')]; HALF=float(_z['HALF'])      # RPOS: 0 the middle ring of its petal, 1 the edge
def rings(grow,hopf,n):
    """1200 arcs, n points each, before the turn. grow 0: the beams as they are, 1: whole circles. hopf 0: where the beams were, 1: linked rings in shells (one number, or one for each of the four shells). grow: one number or one for each ring"""
    hopf=np.broadcast_to(np.atleast_1d(np.asarray(hopf,float)),(4,)) if np.size(hopf)==1 else np.asarray(hopf,float); hopf=hopf[RSH][:,None]
    m=RM*(1-hopf)+RM2*hopf; m/=np.linalg.norm(m,axis=1,keepdims=True); d=RD*(1-hopf)+RD2*hopf; d-=(d*m).sum(1,keepdims=True)*m; d/=np.linalg.norm(d,axis=1,keepdims=True); f=(HALF+(np.pi-HALF)*np.broadcast_to(np.asarray(grow,float),(1200,)))[:,None]*np.linspace(-1,1,n); return np.cos(f)[:,:,None]*m[:,None]+np.sin(f)[:,:,None]*d[:,None]
if __name__=='__main__':
    # which of the two families of linked rings runs along the beams?  J: x1->x3, x0->+-x2
    a,b=V0[E[:,0]],V0[E[:,1]]; mi=a+b; mi/=np.linalg.norm(mi,axis=1,keepdims=True); d=b-a; d/=np.linalg.norm(d,axis=1,keepdims=True)
    for sg in(1,-1):
        J=np.zeros((4,4)); J[1,3]=1; J[3,1]=-1; J[0,2]=sg; J[2,0]=-sg; dt=np.abs((d*(mi@J)).sum(1)); c=C0@J.T*np.sin(np.radians(36))+C0*np.cos(np.radians(36)); print(sg,'beam against ring: mean',dt.mean().round(3),np.histogram(dt,8,(0,1))[0],'rooms go to rooms',(np.max(c@C0.T,1)>.9999).sum())
    lay=np.full(120,99); lay[red]=0; q=[red]; NB={k:set() for k in range(120)}
    for x,y in fc: NB[x].add(y); NB[y].add(x)
    while q:
        k=q.pop(0)
        for j in NB[k]:
            if lay[j]==99: lay[j]=lay[k]+1; q.append(j)
    print(np.bincount(lay),np.bincount(lay[fc].min(1)))
