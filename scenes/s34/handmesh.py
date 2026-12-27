"""the hand: one mesh, bent by bones; its true sections with the page. python scenes/s34/handmesh.py  -> assets/plates/s34/hand.npz"""
import sys,os; sys.path[:0]=['scenes/s34']
import numpy as np, hand as HD; from geo import *; import clock as K
HD.POSE['suns']=K.POSE; R=HD.rotx(K.TILT); F='assets/plates/s34/hand.npz'
def rot(axis,a):
    x,y,z=axis; c,s=np.cos(a),np.sin(a); C=1-c; return np.array([[c+x*x*C,x*y*C-z*s,x*z*C+y*s],[y*x*C+z*s,c+y*y*C,y*z*C-x*s],[z*x*C-y*s,z*y*C+x*s,c+z*z*C]])
class Hand:
    def __init__(s):
        z=np.load(F); s.V=z['V'].astype(np.float64); s.T=z['T']; s.W=z['W'].astype(np.float64); s.B=HD.bones('suns'); s.N=z['N']
        E=np.sort(np.concatenate([s.T[:,[0,1]],s.T[:,[1,2]],s.T[:,[2,0]]]),1); key=E[:,0].astype(np.int64)*len(s.V)+E[:,1]; u,inv=np.unique(key,return_inverse=True); s.eu=np.stack([u//len(s.V),u%len(s.V)],1); s.te=inv.reshape(3,-1).T
    def local(s,t,pin=True):
        """bent, in the hand's own measure"""
        V=s.V; out=V*s.W[:,:1]; cu=K.curl(t,pin); sd=K.side(t,pin)
        for i,(n,J,r,Rs) in enumerate(s.B):
            a,b=cu[i]; ax=Rs[0][:,0]; M1=rot(ax,np.radians(a)); M1=rot((0,1,0),np.radians(sd[i]))@M1; ax2=M1@Rs[1][:,0]; M2=rot(ax2,np.radians(b)); p1=J[0]; j1=p1+M1@(J[1]-p1); M3=rot(ax2,np.radians(b*.55)); 
            Q1=(V-p1)@M1.T+p1; Q2=(Q1-j1)@M2.T+j1; j2=(p1+M1@(J[2]-p1)-j1)@M2.T+j1; Q3=(Q2-j2)@M3.T+j2
            out+=s.W[:,1+3*i:2+3*i]*Q1+s.W[:,2+3*i:3+3*i]*Q2+s.W[:,3+3*i:4+3*i]*Q3
        return out
    def rings(s,t):
        """the holes in the sheet as the fingers would stand without the pinch: [(x,y,half width,half height)], thumb first"""
        L=[c for c in s.section(s.world(t,False),0.) if len(c)>12]; R=[((c[:,0].min()+c[:,0].max())/2,(c[:,1].min()+c[:,1].max())/2,(c[:,0].max()-c[:,0].min())/2,(c[:,1].max()-c[:,1].min())/2) for c in L]; return sorted(r for r in R if r[2]>.05)
    def world(s,t,pin=True):
        P=s.local(t,pin); lv=K.level(t); a,b=K.sway(t); c=np.array([0,0,.2]); P=(P-c)@(HD.roty(np.radians(a))@HD.rotx(np.radians(b))).T+c
        return P*K.MIR*K.SC@R.T+K.OFF-np.array([0,0,lv*K.SC])
    def section(s,P,z):
        """closed lines of the mesh with the plane z: list of (n,2)"""
        d=P[:,2]-z; d=np.where(abs(d)<1e-7,1e-7,d); a,b=s.eu[:,0],s.eu[:,1]; cr=(d[a]>0)!=(d[b]>0); ce=np.where(cr)[0]
        if len(ce)<6: return []
        k=d[a[ce]]/(d[a[ce]]-d[b[ce]]); X=P[a[ce]]+(P[b[ce]]-P[a[ce]])*k[:,None]; pos=np.full(len(s.eu),-1); pos[ce]=np.arange(len(ce)); q=pos[s.te]; q=q[(q>=0).sum(1)==2]; nb=[[] for _ in ce]
        for r in q: p=r[r>=0]; nb[p[0]].append(p[1]); nb[p[1]].append(p[0])
        seen=np.zeros(len(ce),bool); L=[]
        for i in range(len(ce)):
            if seen[i]: continue
            c=[i]; seen[i]=True; j=i
            while True:
                n=[m for m in nb[j] if not seen[m]]
                if not n: break
                j=n[0]; seen[j]=True; c.append(j)
            if len(c)>5: L.append(X[c][:,:2])
        return L
def build(h=.0115):
    g=grid((-1.62,-1.05,-2.9),(1.3,.66,2.62),h); D=HD.sdf(pts(g),'suns',wrist=3.2,detail=.5); V,T=march(D,g); N=vnormals(V,T); P=(V[:,0],V[:,1],V[:,2]); B=HD.bones('suns')
    d=[]; pal=None
    for a,b,r1,r2 in(((-.24,.02,.30),(-.35,.03,.98),.17,.150),((-.08,.03,.25),(-.115,.02,1.05),.185,.158),((.09,.03,.25),(.12,.03,1.0),.18,.150),((.22,.03,.28),(.33,.05,.90),.165,.128),((.02,.04,.3),(.02,.06,-3.2),.215,.215)): c=cap(P,a,b,r1,r2); pal=c if pal is None else np.minimum(pal,c)
    d=[pal]
    for n,J,r,Rs in B:
        for k in range(3): d.append(cap(P,J[k],J[k+1],r[k],r[k+1]))
    d=np.stack(d,1); d-=d.min(1,keepdims=True); W=np.exp(-d/.028); W/=W.sum(1,keepdims=True)
    np.savez(F,V=V,T=T[:,::-1],W=W.astype(np.float32),N=N.astype(np.float32)); print('hand',V.shape,T.shape,V.min(0),V.max(0))
if __name__=='__main__':
    if not os.path.exists(F) or 'go' in sys.argv: build()
    import time; H=Hand(); a=time.time()
    for t in(3,4.2,5.2,6,7,9.6,11.6,12.4): P=H.world(t); S=H.section(P,0.); print(t,round(K.level(t),2),[(round(float(c[:,0].min()),2),round(float(c[:,0].max()),2),round(float(c[:,1].min()),2),round(float(c[:,1].max()),2)) for c in S],'top',round(float(P[:,2].max()),2))
    print('s each',(time.time()-a)/8)
    V=H.V; B=H.B
    for i,(n,J,r,Rs) in enumerate(B): m=H.W[:,1+3*i:4+3*i].sum(1)>.6; Q=(V*K.MIR@R.T)[m]; print(n,'tip',Q[:,2].max().round(3))
