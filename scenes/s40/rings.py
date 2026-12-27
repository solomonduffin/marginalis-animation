"""the 1200 white rings, drawn as exact density (no mesh): pic(t) -> float picture H x W, 0 dark, 1 = one line of full strength.
python scenes/s40/rings.py A B   -> out/frames3d/s40/rings/00000.png ...  (processor only)"""
import sys,os; sys.path[:0]=['scenes/s40']; import numpy as np,cv2; import tl; from four import rings,turn,st,ss
O='out/frames3d/s40/rings/'
def view(q,P,W=1920):
    c,to=np.array(q['cam'],float),np.array(q['to'],float); f=to-c; f/=np.linalg.norm(f); r=np.cross(f,[0,0,1.]); r/=np.linalg.norm(r); u=np.cross(r,f); d=P-c; z=d@f; F=W*tl.LENS/36; zz=np.maximum(z,.05); return W/2+F*(d@r)/zz,W*9/32-F*(d@u)/zz,z
def pic(t,W=1920,n=161,sub=1,shut=.5):
    H=W*9//16; out=np.zeros((H+3)*(W+3))
    for s in range(sub):
        q=tl.state(t+shut/24*(s/sub)); X=rings(q['grow'],q['hopf'],n)@turn(np.radians(q['th']),np.radians(q['tw'])); w4=X[...,3]; x,y,z=view(q,st(X),W); lim=.535+(.985-.535)*ss(.0,.6,q['grow']); a=ss(lim,lim-.35,w4)*np.clip(6.6/np.maximum(z,.4),.25,1.7)**2.0*(z>.5)
        dx,dy=np.diff(x,axis=1),np.diff(y,axis=1); L=np.hypot(dx,dy); A=(a[:,1:]+a[:,:-1])/2; on=(A>.004)&(L<900)&(np.maximum(x[:,1:],x[:,:-1])>-2)&(np.minimum(x[:,1:],x[:,:-1])<W+2)&(np.maximum(y[:,1:],y[:,:-1])>-2)&(np.minimum(y[:,1:],y[:,:-1])<H+2)
        x0,y0,dx,dy,L,A=x[:,:-1][on],y[:,:-1][on],dx[on],dy[on],L[on],A[on]; k=np.maximum(1,np.ceil(L/.7)).astype(int); i=np.repeat(np.arange(len(k)),k); f=(np.arange(len(i))-np.repeat(np.cumsum(k)-k,k)+.5)/k[i]; px,py=x0[i]+dx[i]*f+.5,y0[i]+dy[i]*f+.5; g=(A*L/k)[i]; ok=(px>0)&(px<W+1)&(py>0)&(py<H+1); px,py,g=px[ok],py[ok],g[ok]; ix,iy=px.astype(int),py.astype(int); fx,fy=px-ix,py-iy
        for ox,oy,m in((0,0,(1-fx)*(1-fy)),(1,0,fx*(1-fy)),(0,1,(1-fx)*fy),(1,1,fx*fy)): out+=np.bincount((iy+oy)*(W+3)+ix+ox,g*m,(H+3)*(W+3))/sub
    return out.reshape(H+3,W+3)[1:H+1,1:W+1].astype(np.float32)
def tone(a,gain=.36): return 1-np.exp(-a*gain/(1+.055*a))       # single lines stay thin and clear, crowds do not burn out
if __name__=='__main__':
    os.makedirs(O,exist_ok=True)
    for f in range(int(sys.argv[1]),int(sys.argv[2])): cv2.imwrite(f'{O}{f:05d}.png',(255*tone(pic(f/24.,sub=2))).round().astype(np.uint8))
