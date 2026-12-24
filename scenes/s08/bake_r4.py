"""round 4: the daisy with a whole stem, the tuft and the crack it grows from, the gilded rays. Run after bake_r3.py"""
import math,cv2,numpy as np,skia; from PIL import Image
cv2.setNumThreads(4); C='assets/cut/s08/'; ld=lambda p:np.asarray(Image.open(p).convert('RGBA')).copy(); r=np.random.default_rng(11)
def surf(h,w): b=np.zeros((h,w,4),np.uint8); return b,skia.Surface(b,colorType=skia.kRGBA_8888_ColorType)
P=lambda col,wd=None,a=1.:skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*col,a),**({} if wd is None else dict(Style=skia.Paint.kStroke_Style,StrokeWidth=wd,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)))
def lay(a,b): B=b.astype(np.float32)/255; A=B[...,3:]; o=a.astype(np.float32)/255; al=o[...,3:]; na=A+al*(1-A); c=(B[...,:3]+o[...,:3]*al*(1-A))/np.maximum(na,1e-4); return (np.dstack([np.clip(c,0,1),na])*255).round().astype(np.uint8)
def stroke(c,pts,w0,w1,col,ink=(.09,.13,.07),iw=3.):
    """a leaf-like stroke: width w0 at the root to w1 at the tip, with a pen line"""
    p=np.array(pts,float); t=np.linspace(0,1,40); b=((1-t)**2)[:,None]*p[0]+(2*t*(1-t))[:,None]*p[1]+(t*t)[:,None]*p[2]; d=np.gradient(b,axis=0); n=np.stack([-d[:,1],d[:,0]],1); n/=np.linalg.norm(n,axis=1)[:,None]; w=(w0+(w1-w0)*t)[:,None]/2; q=skia.Path(); q.addPoly([skia.Point(*v) for v in np.concatenate([b+n*w,(b-n*w)[::-1]])],True); c.drawPath(q,P(ink,iw)); c.drawPath(q,P(col)); return b
# the stem: the scan was full of nicks; painted over in the same two greens with a fine pen line
f=ld(C+'flower.png'); H,W=f.shape[:2]; S=np.array([(316,388),(329,452),(342,520),(350,592),(356,662),(361,730),(363,800),(359,862),(350,936)],float); u=np.linspace(0,8,200); cx,cy=[np.interp(u,range(9),cv2.GaussianBlur(np.interp(u,range(9),S[:,i]).astype(np.float32)[None],(0,0),1).ravel()*0+S[:,i][np.arange(9)]) if False else np.interp(u,np.arange(9),S[:,i]) for i in(0,1)]; k=np.ones(21)/21; cx=np.convolve(np.pad(cx,10,'edge'),k,'valid'); cy=np.convolve(np.pad(cy,10,'edge'),k,'valid')
Y,X=np.mgrid[0:H,0:W]; near=np.abs(X-np.interp(Y,cy,cx))<30; f[...,3]=np.where(near&(Y>408)&(Y<575),0,f[...,3]); f[...,3]=np.where((np.abs(X-np.interp(Y,cy,cx))<24)&(Y>830),0,f[...,3])
b,s=surf(H,W); c=s.getCanvas(); p=skia.Path(); [(p.moveTo if i==0 else p.lineTo)(float(x),float(y)) for i,(x,y) in enumerate(zip(cx,cy))]; c.drawPath(p,P((.10,.17,.10),17.)); c.drawPath(p,P((.27,.47,.31),12.5)); c.save(); c.translate(-2.4,0); c.drawPath(p,P((.47,.70,.50),4.6)); c.restore()
for y in np.arange(405,925,6.5): x=float(np.interp(y,cy,cx)); c.drawLine(x+1.5+r.random(),float(y),x+5.5,float(y)+4.5,P((.10,.19,.11),1.3,.7))
s.flushAndSubmit(); g=lay(f,b); m=(np.abs(X-np.interp(Y,cy,cx))<14)&(Y<404); g[m]=f[m]          # the green cup stays on top
t=np.zeros((H,W),np.uint8); cv2.ellipse(t,(98,167),(36,13),0,0,360,255,-1); L=g[...,:3].max(-1); t=np.where((t>0)&(L<150),255,0).astype(np.uint8); t=cv2.dilate(t,np.ones((7,7),np.uint8)); g[...,:3]=cv2.inpaint(g[...,:3].copy(),t,5,cv2.INPAINT_TELEA); g[...,3]=np.where((X<84)&(np.abs(Y-167)<16)&(t>0),0,g[...,3]); Image.fromarray(g).save(C+'flower2.png')
# the crack in the boards, with earth in it, and grass: behind the stem and in front of it
h,w=300,760; b,s=surf(h,w); c=s.getCanvas(); xs=np.linspace(60,700,40); q=skia.Path(); up=[(x,238+9*math.sin(x*.031)-15*math.sin(math.pi*(x-60)/640)**.7+r.normal(0,2.6)) for x in xs]; dn=[(x,241+9*math.sin(x*.031)+17*math.sin(math.pi*(x-60)/640)**.7+r.normal(0,3.)) for x in xs[::-1]]; q.addPoly([skia.Point(*v) for v in up+dn],True); c.drawPath(q,P((.045,.018,.014))); q2=skia.Path(); q2.addPoly([skia.Point(*v) for v in dn],False); c.drawPath(q2,P((.62,.36,.20),2.4,.6))
for i in range(150): x=80+600*r.random(); y=240+9*math.sin(x*.031)+r.normal(0,8)*math.sin(math.pi*(x-60)/640); c.drawCircle(x,y,1.5+3.5*r.random(),P([(.20,.10,.06),(.30,.16,.09),(.11,.05,.035)][i%3],None,.9))
G=[(.25,.42,.27),(.33,.52,.31),(.20,.35,.25),(.43,.55,.30)]
def blades(c,n,x0,x1,hh,seed):
    q=np.random.default_rng(seed)
    for i in range(n): x=x0+(x1-x0)*(i+q.random())/n; l=hh*(.5+.6*q.random())*(1-.55*abs((x-380)/300)); a=(x-380)/300*.7+q.normal(0,.22); y=244+9*math.sin(x*.031); stroke(c,[(x,y),(x+l*.15*math.sin(a),y-l*.6),(x+l*math.sin(a)*1.1,y-l)],8.5+3*q.random(),.6,G[int(q.random()*4)],iw=3.2)
blades(c,17,180,600,120,3); s.flushAndSubmit(); Image.fromarray(lay(np.zeros((h,w,4),np.uint8),b)).save(C+'tuft_b.png')
b,s=surf(h,w); c=s.getCanvas(); blades(c,9,250,520,62,8); s.flushAndSubmit(); Image.fromarray(lay(np.zeros((h,w,4),np.uint8),b)).save(C+'tuft_f.png')
# one gilded ray: leaf laid on red bole, worn through, with a pen line at the edges. u: along, 0 at the eye
L=ld(C+'leafwall.png')[...,:3].astype(np.float32)/255; L=L[200:264,100:1124] if L.shape[1]>1130 else cv2.resize(L,(1024,64)); l=L@np.array([.3,.59,.11],np.float32); l=np.clip(.72+1.5*(l-l.mean()),.3,1.25); n=cv2.resize(r.normal(0,1,(9,150)).astype(np.float32),(1024,64),interpolation=cv2.INTER_CUBIC); w_=cv2.resize(r.normal(0,1,(17,420)).astype(np.float32),(1024,64),interpolation=cv2.INTER_CUBIC); worn=np.clip((n+.6*w_-.75)*1.7,0,1)[...,None]
col=np.stack([l*1.,l*.74,l*.28],-1); col=col*(1-worn)+np.array([.46,.12,.05])*worn; y=np.linspace(-1,1,64)[:,None]+.05*w_; e=np.clip((1-np.abs(y))*9,0,1); pen=np.clip((np.abs(y)-.74)*8,0,1)[...,None]*.8; col=col*(1-pen)+np.array([.30,.10,.03])*pen; a=e*(1-.55*worn[...,0]); Image.fromarray((np.dstack([np.clip(col,0,1),a])*255).astype(np.uint8)).save(C+'ray.png'); print('ok')
# the hole where his face should be: a cut with a pen-black, slightly wandering lip, inside the outline of the head
h=512; Y,X=np.mgrid[0:h,0:h].astype(np.float32); a=np.arctan2(Y-256,X-256); rr=np.hypot(X-256,Y-256); R_=232+4*np.sin(a*3+1)+3*np.sin(a*7)+2.*np.sin(a*13+2); d=R_-rr; al=np.clip(d/1.6,0,1); lip=np.clip(1-np.abs(d-9)/7,0,1)[...,None]; c=np.array([.010,.005,.008])+lip*np.array([.10,.035,.02]); Image.fromarray((np.dstack([np.broadcast_to(c,(h,h,3)),al])*255).astype(np.uint8)).save(C+'hole.png')
