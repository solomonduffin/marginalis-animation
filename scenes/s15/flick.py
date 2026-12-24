"""quick drawing of the solved fold (no GPU): python scenes/s15/flick.py out.png t0,t1,... [cam]"""
import numpy as np,sys,skia
D=np.load(__import__('os').environ.get('FOLD','scenes/s15/fold.npz')); V=D['V']; ts=D['t']; Q=D['quads']; uv=D['uv']
T=[float(x) for x in sys.argv[2].split(',')]; W,H=640,360; cols=4; rows=(len(T)+cols-1)//cols; S=skia.Surface(W*cols,H*rows); c=S.getCanvas()
cam=np.array(eval(sys.argv[3]) if len(sys.argv)>3 else (-9,-30,9.),float); tgt=np.array(eval(sys.argv[4]) if len(sys.argv)>4 else (1,2,4.),float); f=W*32/36
def proj(P):
    z=tgt-cam; z/=np.linalg.norm(z); x=np.cross(z,[0,0,1]); x/=np.linalg.norm(x); y=np.cross(x,z); d=P-cam; return np.stack([d@x,d@y,d@z],-1)
L=np.array([-.93,-.25,.3]); L/=np.linalg.norm(L)
for k,t in enumerate(T):
    X=V[np.argmin(abs(ts-t))].reshape(-1,3); c.save(); c.translate((k%cols)*W,(k//cols)*H); c.clipRect(skia.Rect(0,0,W,H)); c.clear(0xffb0a890); P=proj(X)
    n=np.cross(X[Q[:,2]]-X[Q[:,0]],X[Q[:,3]]-X[Q[:,1]]); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; view=X[Q].mean(1)-cam; back=(n*view).sum(1)>0; lam=np.abs(n@L)*((n@L>0)!=back); o=np.argsort(-P[Q][...,2].mean(1))
    for q in o:
        p=P[Q[q]]
        if p[:,2].min()<.5: continue
        s=np.stack([W/2+p[:,0]/p[:,2]*f,H/2-p[:,1]/p[:,2]*f],-1); u=uv[Q[q]].mean(0); col=np.array([.9,.85,.72]) if back[q] else np.array([.25+.5*(int(u[0]*14)%2),.6-.3*u[1],.3+.6*u[1]]); col=np.clip(col*(.35+.8*lam[q]),0,1)
        pa=skia.Path(); pa.addPoly([skia.Point(*map(float,a)) for a in s],True); c.drawPath(pa,skia.Paint(Color4f=skia.Color4f(*map(float,col),1),AntiAlias=True)); c.drawPath(pa,skia.Paint(Color=0x50000000,Style=skia.Paint.kStroke_Style,AntiAlias=True))
    c.drawString('%.2f'%t,8,20,skia.Font(None,16),skia.Paint(Color=0xff000000)); c.restore()
S.makeImageSnapshot().save(sys.argv[1])
