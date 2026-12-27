"""pictures made once for round 2 (no graphics card):  python scenes/s15/bake15.py
  assets/plates/s15/glow_a.png, glow_b.png   the light of the hole as it shines through the skin: a soft (the skin stands before it), b sharp (it lies on it). x: 3.2 units round the middle of the hole, y: the turned strip, below its edge, above the bend (geo3.BGL)
  assets/cut/s15/r_*.png                     trees, house, sheep, castle without their pale cut rim (used by world3.py)
  assets/cut/s15/grip_L.png, grip_R.png      four fingers over an edge, from the painted fist"""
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
    q=np.clip((X+1.2)/2.4+.05*st,0,1)[...,None]; K=np.array([[.16,.62,1.],[.46,.42,1.],[.80,.26,1.],[.62,.12,.85]]); c=np.stack([np.interp(q[...,0],[0,.3,.62,1.],K[:,i]) for i in range(3)],-1)
    core=np.exp(-((r)/.55)**2)[...,None]; c=c*(1-.30*core)+np.array([1.,.88,1.])*.30*core
    vein=1+.10*noise((H,W),3,8)+.12*noise((H,W),14,9); d=(.62+.20*np.clip(st,-1.5,1.5)+.55*core[...,0])*vein
    edge=np.exp(-(e/.022)**2)*(m>.5)      # the torn lip lies thicker on the skin: a darker line inside the sharp edge
    halo=cv2.GaussianBlur(m,(0,0),34)*.24+cv2.GaussianBlur(m,(0,0),90)*.14
    B=(d*m*(1-.55*edge))[...,None]*c+halo[...,None]*np.array([.72,.42,.95]); s=cv2.GaussianBlur(m*d,(0,0),26); A=(s*.75+cv2.GaussianBlur(m,(0,0),70)*.25)[...,None]*c
    for n,a in(('a',A),('b',B)): cv2.imwrite(f'assets/plates/s15/glow_{n}.png',(np.clip(a[::-1],0,1)**(1/2.2)*255)[...,::-1].astype(np.uint8))      # v runs from the edge (0) to the bend (1): the row at the top of the picture is the bend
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
if __name__=='__main__': glow(); rims(); grips()
