"""quick CPU flick book of the 3D motion, no GPU:  python scenes/s16/flick.py out.png t0 t1 n"""
import sys; sys.path.insert(0,'scenes/s16'); import numpy as np, tl
from PIL import Image, ImageDraw
W,H=480,270; L=np.array([-.80,-.30,.45]); L/=np.linalg.norm(L)
def frame(t):
    im=np.full(W*H*3,14.).reshape(-1,3); D=[];X=[];C=[]
    G=[('main',tl.main(t,300,200))] if 9<=t<16.95 else [(s[0],tl.part(s,t)) for s in tl.parts_spec()] if t>=16.95 else []
    for n,P in G:
        if P is None: continue
        a=np.gradient(P,axis=0); b=np.gradient(P,axis=1); N=np.cross(a,b); N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-9; v=P-tl.cam(t)[0]; N*=-np.sign((N*v).sum(-1,keepdims=True)); s=np.clip(N@L,0,1); Q=P.reshape(-1,3); xy,d=tl.project(Q,t); X.append(xy); D.append(d); c=30+200*s.reshape(-1); C.append(c if n!='main' else c)
    if X:
        X=np.concatenate(X); D=np.concatenate(D); C=np.concatenate(C)
        for dx in(0,1):
            for dy in(0,1):
                x=(X[:,0]/4+W/2).astype(int)+dx; y=(X[:,1]/4+H/2).astype(int)+dy; k=(x>=0)&(x<W)&(y>=0)&(y<H)&(D>.2); o=np.argsort(-D[k]); im[(y[k]*W+x[k])[o]]=C[k][o][:,None]
    I=Image.fromarray(im.reshape(H,W,3).clip(0,255).astype('u1')); d=ImageDraw.Draw(I); d.text((4,2),f'{t:.2f}',fill=(255,200,90))
    if t>=18: f,dd=tl.project(tl.FOOL,t); h=tl.FOOLH*tl.cam(t)[4]/dd; d.rectangle([f[0]/4+W/2-h/16,f[1]/4+H/2-h/4,f[0]/4+W/2+h/16,f[1]/4+H/2],outline=(255,80,60))
    if t>17.6: e,_=tl.project(tl.root(t)+tl.ry(tl.tilt(t)*tl.D2R)@(tl.eye_rot(t)@np.array([0,-1.,0])),t); r=6; d.ellipse([e[0]/4+W/2-r,e[1]/4+H/2-r,e[0]/4+W/2+r,e[1]/4+H/2+r],outline=(90,200,255))
    if t>17.6: e,_=tl.project(tl.halo_at(tl.HOME)+tl.root(t),t); r=3; d.ellipse([e[0]/4+W/2-r,e[1]/4+H/2-r,e[0]/4+W/2+r,e[1]/4+H/2+r],outline=(255,220,60))
    return I
t0,t1,n=float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); c=5; r=(n+c-1)//c; o=Image.new('RGB',(c*W,r*H))
for i in range(n): o.paste(frame(t0+(t1-t0)*i/(n-1)),((i%c)*W,(i//c)*H))
o.save(sys.argv[1])
