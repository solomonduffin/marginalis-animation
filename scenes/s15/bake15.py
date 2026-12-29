"""pictures made once for round 2 (no graphics card):  python scenes/s15/bake15.py
  assets/plates/s15/glow_a.png, glow_b.png   the light of the hole as it shines through the skin: a soft (the skin stands before it), b sharp (it lies on it). x: 3.2 units round the middle of the hole, y: the turned strip, below its edge, above the bend (geo3.BGL)
  assets/plates/s15/back.png                 the side of the page he turns over: ruled lines and the field showing through (geo3.BCK)
  assets/cut/s15/r_*.png                     trees, house, sheep, castle without their pale cut rim (used by world3.py)
  assets/cut/s15/grip_L.png, grip_R.png      four fingers over an edge, from the painted fist
  assets/cut/s15/mar_drawn.png, head_soft.png    the Marotte as a drawing; his head with a softer nose for the close view. Only some: bake15.py drawn nose"""
import sys,glob,os; sys.path[:0]=['scenes/s15','.']
import numpy as np,cv2
cv2.setNumThreads(4); W,H=1600,600; HX=np.linspace(-1.22,1.22,9); HY=np.array([.16,.05,-.08,-.02,.09,.04,-.07,-.12,-.02]); R=np.random.default_rng(7)
def noise(shape,s,seed): n=cv2.GaussianBlur(np.random.default_rng(seed).normal(0,1,shape).astype(np.float32),(0,0),s); return n/n.std()
def glow():
    X,Y=np.meshgrid((np.arange(W)+.5)/W*3.2-1.6,(np.arange(H)+.5)/H*1.2)      # Y: the way from the bend
    x=np.linspace(-1.24,1.24,400); mid=.62+np.interp(x,HX,HY); w=.36*np.interp(x,HX,[.03,.72,1.,1.08,1.05,.95,1.,.66,.02]); j=lambda s:sum(a*np.interp(x,np.linspace(-1.24,1.24,m),R.normal(size=m)) for m,a in((14,.040),(37,.026),(90,.015),(200,.006)))
    P=np.concatenate([np.stack([x,mid-w+j(0)],1),np.stack([x,mid+w+j(1)],1)[::-1]]); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.round((P-[-1.6,0])*[W/3.2,H/1.2]*16).astype(np.int32)],255,shift=4); m=m.astype(np.float32)/255
    e=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5)/(W/3.2)
    a=np.arctan2(Y-.62,(X+.35)*.8); r=np.hypot(Y-.62,(X+.35)*.8); u=((a/(2*np.pi)+.5)*1400).astype(np.float32); v=(r*330).astype(np.float32); st=cv2.remap(cv2.GaussianBlur(np.random.default_rng(4).normal(0,1,(700,1400)).astype(np.float32),(0,0),sigmaX=5,sigmaY=60),u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); st/=st.std()      # the engraved tongues, seen dimly
    q=np.clip((X+1.2)/2.4+.05*st,0,1)[...,None]; K=np.array([[.10,.46,1.],[.17,.33,1.],[.27,.24,1.],[.24,.16,.85]]); c=np.stack([np.interp(q[...,0],[0,.3,.62,1.],K[:,i]) for i in range(3)],-1)
    core=np.exp(-((r)/.55)**2)[...,None]; c=c*(1-.30*core)+np.array([.80,.88,1.])*.30*core
    vein=1+.10*noise((H,W),3,8)+.12*noise((H,W),14,9); d=(.62+.20*np.clip(st,-1.5,1.5)+.55*core[...,0])*vein
    edge=np.exp(-(e/.022)**2)*(m>.5)      # the torn lip lies thicker on the skin: a darker line inside the sharp edge
    halo=cv2.GaussianBlur(m,(0,0),34)*.24+cv2.GaussianBlur(m,(0,0),90)*.14
    B=(d*m*(1-.55*edge))[...,None]*c+halo[...,None]*np.array([.34,.36,.95]); s=cv2.GaussianBlur(m*d,(0,0),26); A=(s*.75+cv2.GaussianBlur(m,(0,0),70)*.25)[...,None]*c
    for n,a in(('a',A),('b',B)): cv2.imwrite(f'assets/plates/s15/glow_{n}.png',(np.clip(a[::-1],0,1)**(1/2.2)*255)[...,::-1].astype(np.uint8))      # v runs from the edge (0) to the bend (1): the row at the top of the picture is the bend
def back():
    """back.png: the side of the page he turns over, x -5..5 round the middle of the hole, 2.8 from the edge: cool vellum, ruled by a scribe, two margin lines, and the drawn field (furrows, bank, water, meadow) showing through"""
    import geo3
    k=320; X=np.linspace(-geo3.BCK[0],geo3.BCK[0],int(2*geo3.BCK[0]*k)); Z=np.linspace(0,geo3.BCK[1],int(geo3.BCK[1]*k)); J,I=np.meshgrid(np.interp(X+geo3.HOLEB[0],geo3.BX,np.arange(len(geo3.BX))),np.interp(Z,geo3.BP[:,0,1]-geo3.YE,np.arange(len(geo3.BP)))); J,I=J.astype(np.float32),I.astype(np.float32); u,v=[cv2.remap(geo3.BUV[...,c].astype(np.float32),J,I,1) for c in(0,1)]
    a=cv2.imread('assets/plates/s15/land2.jpg'); a=cv2.remap(a,u*a.shape[1],(1-v)*a.shape[0],cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); m=cv2.GaussianBlur(a,(0,0),14); g=(a-m).mean(-1,keepdims=True)
    c=np.array([206,221,227],np.float32)*(1+.02*noise(a.shape[:2],10,3))[...,None]; ms=m.mean(-1,keepdims=True); c=(c*.58+(ms+(m-ms)*1.35+22).clip(0,255)*.42+g*.8)*np.array([1.,1.05,.95],np.float32)      # the lines of the furrows come through more clearly than their colour
    x,z=np.meshgrid(X,Z); hsv=m[...,2]-m[...,1]; fld=np.clip((hsv-14)/14,0,1)*np.clip((m[...,2]-m[...,0]-18)/14,0,1); e=x-.80*z+.012*noise(x.shape,40,11); q=np.abs((e/.082)%1.-.5)*.082; pen=np.clip((.0052+.0015*noise(x.shape,24,12)-q)/.005,0,1)*fld*(.50+.30*noise(x.shape,22,13)).clip(.0,.85)*.62; c=c*(1-pen[...,None])+np.array([44,74,78],np.float32)*pen[...,None]      # the furrows, drawn with the pen
    L=np.zeros(x.shape,np.float32); hw=.0065
    for q in np.arange(.12,2.8,.235): L=np.maximum(L,np.clip((hw+.004-np.abs(z-q))/.004,0,1))
    for q in (-1.32,-1.22,2.05,2.15): L=np.maximum(L,np.clip((hw+.004-np.abs(x-q))/.004,0,1))
    L=(L*.62*(1+.10*noise(L.shape,9,5)).clip(.6,1.2))[...,None]; c=c*(1-L)+np.array([52,48,92],np.float32)*L; A=np.clip((2.7-z)/.5,0,1)*np.clip((4.95-np.abs(x))/.9,0,1); cv2.imwrite('assets/plates/s15/back.png',np.dstack([c,A*255]).clip(0,255).astype(np.uint8)[::-1])
def rims():
    for p in glob.glob('assets/cut/s15/p_*.png'):
        a=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32); k=max(a.shape[1]/520.,.6)*(1.9 if 'castle' not in p else 1.); al=a[...,3]; d=cv2.distanceTransform((np.pad(np.pad(al,((0,1),(0,0)),mode='edge'),((1,0),(1,1)))>128).astype(np.uint8),cv2.DIST_L2,5)[1:-1,1:-1]; rim=np.clip((3.6*k-d)/(1.4*k),0,1)*(al>0); L=a[...,:3].mean(-1)
        inn=(d>4.*k).astype(np.float32); s=5*k; b=cv2.GaussianBlur(a[...,:3]*inn[...,None],(0,0),s)/np.maximum(cv2.GaussianBlur(inn,(0,0),s),1e-3)[...,None]; b=np.minimum(b,a[...,:3]+0)*.62; a[...,:3]=a[...,:3]*(1-rim[...,None])+b*rim[...,None]; cv2.imwrite(p.replace('p_','r_'),a.clip(0,255).astype(np.uint8))
def grips():
    a=cv2.imread('assets/cut/fool/motley/handL_v4.png',cv2.IMREAD_UNCHANGED); L=[a[449:596,120:790],a[449:596,120:790],a[594:728,120:790],a[726:845,120:790]]; x0=[-26,0,8,-34]; W_=780; o=np.zeros((560,W_,4),np.float32); y=0
    for i,(f,dx) in enumerate(zip(L,x0)):
        f=f.astype(np.float32); h,w=f.shape[:2]; m=np.zeros((h,w),np.uint8); cv2.rectangle(m,(44,6),(w-40-(i==3)*0,h-7),0,-1); r=h//2-3; right=[790-120-30,790-120-30,770-120,735-120][i]; right=min(right,w-4); cv2.rectangle(m,(8+r,3),(right-r,h-4),255,-1); cv2.circle(m,(8+r,h//2),r,255,-1); cv2.circle(m,(right-r,h//2),r,255,-1); m=cv2.GaussianBlur(m,(0,0),1.4).astype(np.float32)/255*(f[...,3]/255); ed=cv2.morphologyEx((m>.5).astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((7,7),np.uint8)).astype(np.float32); ed=cv2.GaussianBlur(ed,(0,0),1.)[...,None]; f[...,:3]=f[...,:3]*(1-ed*.8)+np.array([40,52,84],np.float32)*ed*.8
        X=30+dx+26; s=o[y:y+h,X:X+w]; k=m[:s.shape[0],:s.shape[1],None]; f=f[:s.shape[0],:s.shape[1]]; s[...,:3]=s[...,:3]*(1-k)+f[...,:3]*k; s[...,3:]=np.maximum(s[...,3:],k*255); y+=h-14
    o=o[:y+14]; o=cv2.rotate(o.clip(0,255).astype(np.uint8),cv2.ROTATE_90_CLOCKWISE); cv2.imwrite('assets/cut/s15/grip_L.png',o); cv2.imwrite('assets/cut/s15/grip_R.png',o[:,::-1]); print('grip',o.shape)
def drawn():
    """mar_drawn.png: the Marotte as he draws her for himself: one flat piece, no joints, pale paint in the ink line of the valley, a painted smile"""
    from kit.puppet import Puppet
    class D:
        def tex(s,*a,**k): pass
    P=Puppet(D(),'assets/cut/fool/marotte'); k=1.25; h_=int(P.h*k)+440; w_=1300; M=P.solve(w_/2,h_-40,P.h*k,pose=dict(head=(0,0,0,1.4,1.4),crest=4),jitter=0); o=np.zeros((h_,w_,4),np.float32); F=dict(eyes='fwd',brows='up',mouth='smile')
    for n in sorted(P.parts,key=lambda n:P.parts[n]['z']):
        if n=='thread': continue
        q=P.parts[n]; f=q.get('faces',{}).get(F.get(n),q['img']); a=cv2.imread('assets/cut/fool/marotte/'+f,cv2.IMREAD_UNCHANGED).astype(np.float32)/255; a[...,:3]*=a[...,3:]; m=M[n]; sc=float(np.hypot(m[0,0],m[1,0]))
        if sc<.9: a=cv2.GaussianBlur(a,(0,0),.42/sc)
        b=cv2.warpAffine(a,m[:2],(w_,h_),flags=cv2.INTER_CUBIC).clip(0,1); o=o*(1-b[...,3:])+b
    A=o[...,3:]; c=o[...,:3]/np.maximum(A,1e-3); L=c@np.array([.11,.59,.30],np.float32); B=cv2.GaussianBlur(L*A[...,0],(0,0),16)/np.maximum(cv2.GaussianBlur(A[...,0],(0,0),16),1e-3); ink=np.clip((B-L-.05)/.22,0,1)*(A[...,0]>.5)
    soft=cv2.bilateralFilter(c,9,.12,7); vel=np.array([.72,.85,.92],np.float32); c=soft*.46+vel*.54*(.55+.45*np.clip(B/.6,0,1))[...,None]+0.; m=(A[...,0]>.5).astype(np.uint8); d=cv2.distanceTransform(m,cv2.DIST_L2,5); rim=np.clip((6.5-d)/1.5,0,1)*np.clip((d-1.),0,1); ln=np.clip(ink*.85+rim*.9,0,1)[...,None]
    c=c*(1-ln)+np.array([.10,.15,.24],np.float32)*ln; cv2.imwrite('assets/cut/s15/mar_drawn.png',(np.dstack([c,A]).clip(0,1)*255).astype(np.uint8)); print('foot',w_/2,h_-40,'height',P.h*k,'head',P.point(M,'head',299,560),'coil',P.point(M,'coil',122,121))
def nose():
    """head_soft.png: his head for the close view, the nose smaller, its line thinner, its red like his cheek"""
    p='assets/cut/fool/motley/head.png'; a=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32); h,w=a.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); cx,cy=250.,700.; r=np.hypot((X-cx)/190,(Y-cy)/185); g=np.clip(1-r,0,1); g=g*g*(3-2*g); z=1+.42*g; b=cv2.remap(a,cx+(X-cx)*z,cy-60+(Y-cy+60)*z,cv2.INTER_CUBIC)      # drawn together, towards its root
    m=np.clip((1.02-np.hypot((X-cx)/150,(Y-690)/140))/.28,0,1)*(X>112); m=cv2.GaussianBlur(m,(0,0),8)[...,None]; c=b[...,:3]; L=c.mean(-1); S=cv2.GaussianBlur(c,(0,0),26); skin=np.array([112,158,226],np.float32); ln=np.clip((S.mean(-1)-L-14)/34,0,1)[...,None]
    base=c*.42+skin*.58; line=base*(1-.42*ln)+np.array([70,96,140],np.float32)*.42*ln; b[...,:3]=c*(1-m)+line*m; cv2.imwrite('assets/cut/s15/head_soft.png',b.clip(0,255).astype(np.uint8))
if __name__=='__main__':
    for f in (sys.argv[1:] or ['glow','back','rims','grips','drawn','nose']): globals()[f]()
