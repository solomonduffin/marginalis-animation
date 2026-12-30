"""quick look at the net of void.py on the processor (no Blender).  scan: the knot from many sides, seen from three times as far; the frame of the film is the box.  python scenes/s16/void_sketch.py scan x y size -> out/frames/v4/s16w/scan.jpg"""
import sys,os; sys.path.insert(0,'scenes/s16'); import numpy as np,cv2,tl,void as V
L=-np.array([.72,.45,-.53]); L/=np.linalg.norm(L)
def pic(P,C,r,u,f,F,W=560,H=420,z=.3,st=3):
    q=P-C; d=q@f; X=np.stack([W/2+F*z*(q@r)/d,H/2-F*z*(q@u)/d],-1); N=np.cross(P[:-1,1:]-P[:-1,:-1],P[1:,:-1]-P[:-1,:-1]); N/=np.maximum(np.linalg.norm(N,axis=-1,keepdims=True),1e-9); w=P[:-1,:-1]-C; N=N*np.where((N*w).sum(-1,keepdims=True)>0,-1,1); lm=np.clip(N@L,0,1)*.9+.08; lm=lm*np.where((np.arange(P.shape[1]-1)//2)%3==0,.25,1.)[None]; dd=(d[:-1,:-1]+d[1:,1:])/2; dd=np.where(np.minimum(d[:-1,:-1],d[1:,1:])<.4,-1,dd); im=np.zeros((H,W),np.float32); qp=np.round(np.stack([X[:-1,:-1],X[:-1,1:],X[1:,1:],X[1:,:-1]],2)*16)
    for i in np.argsort(-dd.ravel()):
        a,b=divmod(i,dd.shape[1])
        if dd[a,b]>0 and np.abs(qp[a,b]).max()<3e5: cv2.fillConvexPoly(im,qp[a,b].astype(np.int32),float(lm[a,b]),cv2.LINE_8,4)
    h=540*z; w_=960*z; cv2.rectangle(im,(int(W/2-w_),int(H/2-h)),(int(W/2+w_),int(H/2+h)),.55,1); return im
if __name__=='__main__':
    from multiprocessing import Pool
    x,y,S=[float(q) for q in sys.argv[2:5]]; n=float(sys.argv[5]) if len(sys.argv)>5 else 15
    P=V.unit(sys.argv[6],145)[:,::2]*S if len(sys.argv)>6 else V.at_v(V.unit('boy',145),V.vboy())*S; o=[]
    for i in range(8):
        q=P@(tl.ry(y*tl.D2R)@tl.rx(x*tl.D2R)@tl.rz(i*n*tl.D2R)).T; a=(pic(q,V.CAM0,*V.basis(np.array([0,1.,0])),V.F0)*255).clip(0,255).astype(np.uint8); cv2.putText(a,f'z={i*n:.0f}',(8,20),0,.6,255,1); o.append(a)
    cv2.imwrite('out/frames/v4/s16w/scan_%s.jpg'%'_'.join(sys.argv[2:4]),np.vstack([np.hstack(o[:4]),np.hstack(o[4:])]))
