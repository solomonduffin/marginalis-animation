"""the 1200 rings, drawn as exact density (no mesh): pic(t) -> float picture H x W, 0 dark, 1 = one line of full strength (s16 uses pic and tone: keep them).
colour(t) -> the finished picture of s40: first forty rings alone, broad, in the colours of the glass, one for each petal of each shell; then every petal fills from its middle ring outwards and all turns white.
python scenes/s40/rings.py A B   (film pictures) -> out/frames3d/s40/ringse/00000.png ...  (processor only)"""
import sys,os; sys.path[:0]=['scenes/s40']; import numpy as np,cv2; import tl; from four import rings,turn,st,ss,RSH,RPOS
O='out/frames3d/s40/ringse/'; MAIN=RPOS<.02
def view(q,P,W=1920):
    c,to=np.array(q['cam'],float),np.array(q['to'],float); f=to-c; f/=np.linalg.norm(f); r=np.cross(f,[0,0,1.]); r/=np.linalg.norm(r); u=np.cross(r,f); d=P-c; z=d@f; F=W*tl.LENS/36; zz=np.maximum(z,.05); return W/2+F*(d@r)/zz,W*9/32-F*(d@u)/zz,z
def pic(t,W=1920,n=161,sub=1,shut=.5,wt=None):
    H=W*9//16; out=np.zeros((H+3)*(W+3))
    for s in range(sub):
        q=tl.state(t+shut/24*(s/sub)); X=rings(q['grow'],q['hopf'],n)@turn(np.radians(q['th']),np.radians(q['tw'])); w4=X[...,3]; x,y,z=view(q,st(X),W); lim=.535+(.985-.535)*ss(.0,.6,np.broadcast_to(q['grow'],(1200,)))[:,None]; a=ss(lim,lim-.35,w4)*np.clip(6.6/np.maximum(z,.4),.25,1.7)**2.0*(z>.5)
        if wt is not None: k=wt>.004; x,y,z,a=x[k],y[k],z[k],a[k]*wt[k][:,None]
        if not len(x): continue
        dx,dy=np.diff(x,axis=1),np.diff(y,axis=1); L=np.hypot(dx,dy); A=(a[:,1:]+a[:,:-1])/2; on=(A>.004)&(L<900)&(np.maximum(x[:,1:],x[:,:-1])>-2)&(np.minimum(x[:,1:],x[:,:-1])<W+2)&(np.maximum(y[:,1:],y[:,:-1])>-2)&(np.minimum(y[:,1:],y[:,:-1])<H+2)
        x0,y0,dx,dy,L,A=x[:,:-1][on],y[:,:-1][on],dx[on],dy[on],L[on],A[on]; k=np.maximum(1,np.ceil(L/.7)).astype(int); i=np.repeat(np.arange(len(k)),k); f=(np.arange(len(i))-np.repeat(np.cumsum(k)-k,k)+.5)/k[i]; px,py=x0[i]+dx[i]*f+.5,y0[i]+dy[i]*f+.5; g=(A*L/k)[i]; ok=(px>0)&(px<W+1)&(py>0)&(py<H+1); px,py,g=px[ok],py[ok],g[ok]; ix,iy=px.astype(int),py.astype(int); fx,fy=px-ix,py-iy
        for ox,oy,m in((0,0,(1-fx)*(1-fy)),(1,0,fx*(1-fy)),(0,1,(1-fx)*fy),(1,1,fx*fy)): out+=np.bincount((iy+oy)*(W+3)+ix+ox,g*m,(H+3)*(W+3))/sub
    return out.reshape(H+3,W+3)[1:H+1,1:W+1].astype(np.float32)
def tone(a,gain=.36): return 1-np.exp(-a*gain/(1+.055*a))       # single lines stay thin and clear, crowds do not burn out
GLASS=np.array([(1.,.13,.08),(1.,.66,.20),(.16,.40,1.25),(.86,.78,.62)])      # ruby, gold, lapis, white glass: the shells from the middle outwards
def cold(T): x=T/255.; return np.stack([x**1.22,x**1.08,x**.90*.985],-1)
def colour(t,W=1920,sub=2):
    few=tl.state(t)['few']; s0=11.45+.14*(3-RSH)+.40*RPOS; w=np.where(MAIN,1.,1-.97*few*(1-ss(s0,s0+.25,t))); big=few*float(1-ss(11.9,12.5,t)); g=float(ss(10.9,11.6,t)); e=float(ss(11.75,12.4,t))
    if t>12.55: return (255*cold((255*tone(pic(t,W,sub=sub))).round())).clip(0,255).astype(np.uint8)
    tot=np.zeros((W*9//16,W),np.float32); mixd=np.zeros((W*9//16,W,3),np.float32)
    for k in range(4):
        m=RSH==k; d=pic(t,W,sub=sub,wt=np.where(m,w,0))
        if big>0: h=pic(t,W,sub=sub,wt=np.where(m&MAIN,1.,0)); b=big*W/1920; d=d+big*(4*cv2.GaussianBlur(h,(0,0),.7)+30*cv2.GaussianBlur(np.minimum(h,1.2)**1.5,(0,0),.6+2.6*b)+3.*cv2.GaussianBlur(h,(0,0),12*W/1920))
        c=np.array((1.,.72,.34))*(1-g)+GLASS[k]*g; c=c*(1-e)+e; tot+=d; mixd+=d[...,None]*c.astype(np.float32)
    return (255*cold((255*tone(tot)).round())*(mixd/np.maximum(tot,1e-4)[...,None])).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    os.makedirs(O,exist_ok=True); cv2.setNumThreads(4)
    for f in range(int(sys.argv[1]),int(sys.argv[2])): cv2.imwrite(f'{O}{f:05d}.png',colour(tl.clock(f/24.))[...,::-1])
