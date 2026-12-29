"""python scenes/s40/roomgeo.py : film pictures 80..143 of the red room (out/frames3d/s40/g/) -> assets/plates/s40/fall/room_NNN.png (RGBA, 1280 x 720): the room alone, cut along its own exact outline, its far door an open hole.
fall.npz: for every picture DR the size of the far door, FR the size of the front frame (mean distance from the middle, in half heights), TW the turn of the picture. fall.py nests them."""
import sys,os; sys.path[:0]=['scenes/s40']; import numpy as np,cv2; import tl
from four import *
O='assets/plates/s40/fall/'; os.makedirs(O,exist_ok=True); A0,A1=80,144
FC0=np.array([V0[f].mean(0) for f in F]); FC0/=np.linalg.norm(FC0,axis=1,keepdims=True); inr=np.array([red in c for c in fc]); door=[i for i in range(720) if inr[i] and np.hypot(FC0[i,0],FC0[i,2])<1e-3]; assert len(door)==2
def loop(i,n=24):
    P=V0[F[i]]; out=[]
    for a,b in zip(P,np.roll(P,-1,0)): u=np.linspace(0,1,n,endpoint=False)[:,None]; q=a*(1-u)+b*u; out.append(q/np.linalg.norm(q,axis=1,keepdims=True))
    return np.concatenate(out)
faces=[loop(i) for i in range(720) if inr[i]]; DR=[];FR=[];TW=[];VA=[];R1=[];R2=[]
nb=[i for i in range(720) if inr[i] and i not in door]; VS=V0[np.unique(F[[i for i in range(720) if inr[i]]])]
if __name__=='__main__':
    for f in range(A0,A1):
        q=tl.state(tl.clock(f/24)); M=turn(np.radians(q['tha']),np.radians(q['tw'])); c=np.array(q['cam'],float); assert abs(c[0])<1e-3
        def proj(Q): X=Q@M; P=st(X); kw=1/(1-X[:,3]); y=P[:,1]-c[1]; z=np.maximum(y,.05); k=1280*tl.LENS/36/z; return np.stack([640+k*P[:,0],360-k*P[:,2]],1),y,np.minimum(.017*kw,.022*np.linalg.norm(P-c,axis=1))*k,P
        D=[proj(loop(i)) for i in door]; fi=max((0,1),key=lambda i:D[i][1].mean()) if f==A0 else fi; far,near=D[fi],D[1-fi]; a=np.full((1440,2560),255,np.uint8)
        im=cv2.imread(f'out/frames3d/s40/g/{f:05d}.png'); assert im.shape[1]==1280,im.shape
        allp=[proj(x) for x in faces]
        if f<108 and min(p[1].min() for p in allp)>.35:
            pts=np.concatenate([p[0]+(p[0]-360*np.array([16/9,1]))/np.linalg.norm(p[0]-[640,360],axis=1,keepdims=True)*p[2][:,None]*1.0 for p in allp]); h=cv2.convexHull(pts.astype(np.float32)); a[:]=0; cv2.fillPoly(a,[(h*2*16).astype(np.int32)],255,cv2.LINE_AA,4); FR.append(np.linalg.norm(near[0]-[640,360],axis=1).mean()/360)
        else: FR.append(99.)
        d=far[0]-[640,360]; r=np.linalg.norm(d,axis=1,keepdims=True); h=far[0]-d/r*far[2][:,None]*.75; cv2.fillPoly(a,[(h*2*16).astype(np.int32)],0,cv2.LINE_AA,4); DR.append(r.mean()/360); TW.append(q['tw'])
        e=proj(V0[F[door[fi]]])[0]-[640,360]; va=np.arctan2(-e[0,1],e[0,0]); VA.append(va)      # one corner of the far door; the spokes of the room go out from its corners
        g,y,_,_=proj(VS); g=g-[640,360]; w=np.degrees(np.arctan2(-g[:,1],g[:,0])-va)%72; r_=np.where(y>.1,np.linalg.norm(g,axis=1)/360,99.); sp=(np.minimum(w,72-w)<8)&(r_>r.mean()/360*1.25); R1.append(np.sort(r_[sp])[:5].mean()); R2.append(np.sort(r_[np.abs(w-36)<8])[:5].mean())
        a=cv2.resize(a,(1280,720),interpolation=cv2.INTER_AREA); cv2.imwrite(f'{O}room_{f:03d}.png',np.dstack([im,a]))
    np.savez(O+'fall.npz',DR=DR,FR=FR,TW=TW,VA=VA,R1=R1,R2=R2); print(np.round(np.array(R1)/DR,2)); print(np.round(np.array(R2)/DR,2)); print(np.round(DR,3)); print(np.round(FR,2))
