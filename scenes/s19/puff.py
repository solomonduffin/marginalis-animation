"""python scenes/s19/puff.py   the smoke of the last light under the snail: eleven drawings (8 a second) of a wisp in three inked strands that wind round each other, lean to the right of the stitches and dissolve from below -> assets/cut/s19/puff0-10.png (1.6 px = 1 page unit; the foot of the smoke is at x .25, y .98)"""
import numpy as np, cv2, math
W,H,Z,N=560,860,3,11; X0,Y0=.25*W,.98*H
def way(q,k):
    """one strand (k = -1, 0, 1) at the age q: height grows fast, then slowly; the end rolls in"""
    n=320; s=np.linspace(0,1,n); top=(470+150*q)*{0:1.,-1:.86,1:.74}[k]; h=s*top/620.
    x=150*h**.85+(16+30*h)*np.sin(2*math.pi*(1.5*h-.42*q)+.5)+k*(6+58*h)*np.sin(2*math.pi*(1.05*h-.25*q)+.7); y=-620*h
    e=s>.80; m=np.argmax(e); u=(s[e]-.80)/.20; d=np.array([x[m]-x[m-3],y[m]-y[m-3]]); a0=math.atan2(d[1],d[0]); sg=(1,-1,1)[k+1]; R=(58,70,50)[k+1]; th=a0+sg*u**1.25*(5.2 if k else 5.8); st=R*2.9/len(u)*(1-.62*u); x=x.copy(); y=y.copy(); x[e]=x[m-1]+np.cumsum(np.cos(th)*st); y[e]=y[m-1]+np.cumsum(np.sin(th)*st)
    return s,np.stack([X0+x,Y0+y],1)
def shape(P,w):
    m=np.zeros((H*Z,W*Z),np.uint8)
    for i in range(len(P)-1):
        r=(w[i]+w[i+1])/2
        if r>.35: cv2.line(m,tuple(int(v*Z*16) for v in P[i]),tuple(int(v*Z*16) for v in P[i+1]),255,max(1,int(round(2*r*Z))),cv2.LINE_AA,4)
    return cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
r=np.random.default_rng(4); tex=cv2.resize(cv2.GaussianBlur(r.normal(0,1,(H//2,W//2)).astype(np.float32),(0,0),2.2),(W,H)); tex/=tex.std()
for i in range(N):
    q=i/(N-1.); C=np.zeros((H,W,3),np.float32); A=np.zeros((H,W),np.float32); fade=1. if i<6 else 1-.17*(i-5)
    def over(c,a):
        global C,A
        o=a+A*(1-a); C=(np.asarray(c,np.float32)*a[...,None]+C*(A*(1-a))[...,None])/np.maximum(o,1e-4)[...,None]; A=o
    S={k:way(q,k) for k in(-1,0,1)}; b=min(1.,.63+.13*i); a=max(0.,(q-.34)/.66)*.86          # how far the smoke has come; where it has already gone
    on={k:np.clip((S[k][0]-a)/.10,0,1)*np.clip((b-S[k][0])/.05,0,1) for k in S}
    v=np.zeros((H,W),np.float32); L,Rr=S[-1][1][:256],S[1][1][:256]          # the veil between the strands
    for j in range(255):
        g=float(on[0][j]); cv2.fillConvexPoly(v,np.round(np.array([L[j],L[j+1],Rr[j+1],Rr[j]])).astype(np.int32),max(.0,.55*g))
    v=cv2.GaussianBlur(v,(0,0),5.); over((186,184,186),np.clip(v*(1+.18*tex),0,.6))
    for k in(-1,1,0):
        s,P=S[k]; w=(3.0+5.2*np.sin(math.pi*np.clip(s,0,1)**.75))*(1. if k==0 else .72)*on[k]*(1-.25*q)*(1-.45*np.clip((s-.8)/.2,0,1)); o,f=shape(P,w+1.7*(on[k]>.05)),shape(P,w); l=shape(P+np.array([-1.8,-1.2]),w*.50)*f
        over((74,64,62),o*.92); over(np.array([164,163,170],np.float32)*(1+.05*tex)[...,None],f); over((224,220,214),l*.8)
    cv2.imwrite(f'assets/cut/s19/puff{i}.png',np.dstack([np.clip(C,0,255)[...,::-1],np.clip(A*fade,0,1)*255]).astype(np.uint8))
