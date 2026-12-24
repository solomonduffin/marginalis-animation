"""Planks, poles, wheel, ladder, ropes: wood and rope pigment from the crane post of the Getty Babel."""
from lib import *
G='architecture/babel_getty_ms33.jpg'
post=crop(G,1786,470,1866,950).transpose(1,0,2)[::-1]        # horizontal grain, 80 high x 480 long
rope=None
INK=(.10,.055,.03)
def plank(L,W,seed,tone=(1,1,1),knots=1,dark=0.):
    """L x W px piece of painted wood, grain along L"""
    r=np.random.RandomState(seed); ph=post.shape[0]; s=max(.75,W/ph*.9); im=[]; tot=0
    while tot<L+20:
        a=r.randint(0,180); b=r.randint(a+180,480); p=post[:,a:b]; p=p[:,::-1] if r.rand()<.5 else p; p=cv2.resize(p,(int((b-a)*max(1.1,s)),W),interpolation=cv2.INTER_LINEAR)
        if im: n=40; w=np.linspace(0,1,n)[None,:,None]; im[-1][:,-n:]=im[-1][:,-n:]*(1-w)+p[:,:n]*w; p=p[:,n:]
        im.append(p); tot+=p.shape[1]
    o=np.concatenate(im,1)[:,:L].copy(); 
    if r.rand()<.5: o=o[::-1].copy()
    L0=o.mean(-1,keepdims=True); det=np.clip((L0-blur(L0[...,0],max(6,W*.35))[...,None])*1.5,-.30,.15); big=fbm(W,L,L/3,seed+77,3,.2)[...,None]; o=np.array((.80,.545,.245))*(.86+.30*big)*(1+det); m=np.zeros((W,L),np.float32)
    for k in range(max(2,int(W/12))):
        y=r.uniform(.12,.88)*W; x=r.uniform(0,L*.7); n=r.uniform(.15,.5)*L; stroke(m,[(x,y),(x+n*.5,y+r.uniform(-3,3)),(x+n,y+r.uniform(-4,4))],2.4,r.randint(1<<30),1.4)
    if knots and L>300:
        for k in range(1+(L>800)):
            x,y=r.uniform(.15,.85)*L,r.uniform(.35,.65)*W; z=np.zeros((W,L),np.uint8); cv2.ellipse(z,(int(x),int(y)),(9,5),0,0,360,255,-1,cv2.LINE_AA); cv2.ellipse(z,(int(x),int(y)),(20,10),0,0,360,255,2,cv2.LINE_AA); m=np.maximum(m,z.astype(np.float32)/255)
    over(o,(.36,.17,.05),m*.62); o*=np.array(tone)*(1-dark); hl=np.zeros((W,L),np.float32); stroke(hl,[(6,W*.16),(L*.5,W*.14),(L-6,W*.17)],3.2,seed+5,1.2); over(o,(.97,.86,.62),hl*.42*np.clip(fbm(W,L,30,seed+3,2)*2-.6,0,1)); return np.clip(o,0,1)
class Cv:
    def __init__(s,w,h,x0,y0): s.w,s.h=int(w*K),int(h*K); s.x0,s.y0=x0,y0; s.c=np.zeros((s.h,s.w,3),np.float32); s.a=np.zeros((s.h,s.w),np.float32)
    def P(s,pts): return [((x-s.x0)*K,(y-s.y0)*K) for x,y in pts]
    def quad(s,q,img,ink=3.2,seed=0,shade=None):
        p=s.P(q); I=warpq(img,p,s.h,s.w); m=polym(s.h,s.w,p,.7); I=I if shade is None else I*shade
        s.c=s.c*(1-m[...,None])+I*m[...,None]; s.a=np.maximum(s.a,m)
        if ink:
            l=np.zeros((s.h,s.w),np.float32); [stroke(l,[p[i],p[(i+1)%4]],ink,seed+i,.7) for i in range(4)]; s.c=s.c*(1-l[...,None]*.92)+np.array(INK)*l[...,None]*.92; s.a=np.maximum(s.a,l)
    def board(s,x0,y0,x1,y1,wd,seed,**k):
        """straight board from point to point, wd wide"""
        d=np.array([x1-x0,y1-y0],float); L=np.hypot(*d); n=np.array([-d[1],d[0]])/L*wd/2; a,b=np.array([x0,y0]),np.array([x1,y1]); s.quad([a-n,b-n,b+n,a+n],plank(int(L*K),max(8,int(wd*K)),seed,k.pop('tone',(1,1,1)),k.pop('knots',1)),seed=seed,**k)
    def save(s,f): wr(f,s.c,s.a)
XC=[-500,-353,0,353,500]; YI=[-80,-23,0,-23,-80]; XO=[-668,-476,0,476,668]; YO=[-64,44,98,44,-64]
def platform(n,seed,over_=(26,34,20,38)):
    r=np.random.RandomState(seed); c=Cv(1500,330,-750,-110)
    # soft shadow the platform throws on the wall below
    sh=np.zeros((c.h,c.w),np.float32); p=c.P([(x,y+4) for x,y in zip(XC,[yy+40 for yy in YI])]+[(x,y+118+(30 if abs(x)<400 else 0)) for x,y in zip(XC[::-1],YI[::-1])]); sh=polym(c.h,c.w,p,22)*.50; yy=np.arange(c.h)[:,None]
    # putlog beams under it
    for x,l in ((-560,0),(-300,1),(-120,2),(150,3),(330,4),(560,5)):
        yb=float(np.interp(x,XO,YO)); dx=(8 if x>0 else -8); q=[(x-17,yb+4),(x+17,yb+4),(x+17+dx,yb+52),(x-17+dx,yb+52)]; c.quad([(x-15,yb-30),(x+15,yb-30),(x+15+dx,yb+46),(x-15+dx,yb+46)],plank(110,44,seed*50+l,knots=0).transpose(1,0,2)[:,:],seed=l,shade=.55); c.quad([(x-17+dx,yb+26),(x+17+dx,yb+26),(x+17+dx,yb+54),(x-17+dx,yb+54)],plank(80,44,seed*50+l+9,knots=0),seed=l+3,shade=.95)
    for k in (0,3,1,2):
        a,b=np.array([XC[k],YI[k]]),np.array([XC[k+1],YI[k+1]]); A,B=np.array([XO[k],YO[k]]),np.array([XO[k+1],YO[k+1]]); d=(B-A)/np.hypot(*(B-A)); e0,e1=over_[k]*(1. if k in(0,1) else .3),over_[k]*(.3 if k in(0,1) else 1.); A2,B2=A-d*e0,B+d*e1; di=(b-a)/np.hypot(*(b-a)); a2,b2=a-di*e0*.7,b+di*e1*.7
        L=int(np.hypot(*(B2-A2))*K); tn=[(.80,.78,.74),(1.07,1.04,1.),(.96,.94,.92),(.74,.72,.70)][k]; m=.46+.06*r.uniform(-1,1); M0,M1=a2+(A2-a2)*m,b2+(B2-b2)*(m+.05)
        c.quad([a2,b2,M1,M0],plank(L,64,seed*9+k),seed=seed+k,shade=np.array(tn)*.90); c.quad([M0,M1,B2,A2],plank(L,70,seed*9+k+20),seed=seed+k+7,shade=np.array(tn))
        t=np.array([0,25.]); c.quad([A2,B2,B2+t,A2+t],plank(L,38,seed*9+k+40,knots=0),seed=seed+k+11,shade=np.array(tn)*.70)
    a=np.maximum(c.a,sh); c.c=np.where((c.a>.001)[...,None],c.c*c.a[...,None],0)+np.array((.05,.04,.04))*(sh*(1-c.a))[...,None]; tot=c.a+sh*(1-c.a); c.c=c.c/np.maximum(tot,1e-4)[...,None]; c.a=tot; c.save(f'{PL}plat{n}.png')
def pole(f,L,W,seed,dark=1.):
    c=Cv(W+16,L,-(W+16)/2,0); c.board(0,2,0,L-2,W,seed); c.c*=dark; c.save(f)
def wheel(f,D=560,rim=62,n=8):
    c=Cv(D+20,D+20,-(D/2+10),-(D/2+10)); R0=D/2
    for i in range(n//2): a=math.pi*i/(n//2)+.2; c.board(-math.cos(a)*(R0-20),-math.sin(a)*(R0-20),math.cos(a)*(R0-20),math.sin(a)*(R0-20),25,300+i)
    seg=16
    for i in range(seg):
        a0,a1=2*math.pi*i/seg,2*math.pi*(i+1)/seg; mid=[]
        for rr0,rr1,sd,sh in ((R0-rim,R0-rim*.42,0,.86),(R0-rim*.42,R0,40,1.05)):
            o=0; q=[(rr1*math.cos(a0+o),rr1*math.sin(a0+o)),(rr1*math.cos(a1+o),rr1*math.sin(a1+o)),(rr0*math.cos(a1+o),rr0*math.sin(a1+o)),(rr0*math.cos(a0+o),rr0*math.sin(a0+o))]; c.quad(q,plank(int(rr1*(a1-a0)*K)+4,int((rr1-rr0)*K),400+i+sd,knots=0),ink=2.8,seed=i+sd,shade=sh*(1+.07*math.sin(i*5.1)))
    z=np.zeros((c.h,c.w),np.uint8); ct=(c.w//2,c.h//2); cv2.circle(z,ct,int(34*K),255,-1,cv2.LINE_AA); m=blur(z.astype(np.float32)/255,.7); hub=cv2.resize(crop(G,1420,3000,1420+520,3000+330),(c.w,c.h))*0+np.array((.62,.38,.14)); c.c=c.c*(1-m[...,None])+(hub*(1+.25*(fbm(c.h,c.w,14,3,3)[...,None]-.5)))*m[...,None]; c.a=np.maximum(c.a,m)
    for rr,wd in ((34,3),(16,3),(24,2)):
        l=np.zeros((c.h,c.w),np.uint8); cv2.circle(l,ct,int(rr*K),255,wd,cv2.LINE_AA); l=l.astype(np.float32)/255; over(c.c,INK,l*.9)
    # lead-white nail heads, as on the painted wheel
    for i in range(seg*2):
        a=math.pi*i/seg+.05; x,y=ct[0]+(R0-rim*.42)*K*math.cos(a),ct[1]+(R0-rim*.42)*K*math.sin(a); l=np.zeros((c.h,c.w),np.uint8); cv2.circle(l,(int(x),int(y)),4,255,-1,cv2.LINE_AA); over(c.c,(.95,.90,.80),l.astype(np.float32)/255*.9)
    c.save(f)
def ladder(f,L=900,W=110,n=11):
    c=Cv(W+30,L,-(W+30)/2,0)
    for i in range(n): y=40+(L-80)*i/(n-1); c.board(-W/2,y+4*math.sin(i*3),W/2,y+4*math.cos(i*5),15,500+i,knots=0)
    c.board(-W/2,2,-W/2-3,L-2,19,520); c.board(W/2,2,W/2+2,L-2,19,521); c.save(f)
if __name__=='__main__':
    for n in range(5): platform(n,11+n*3,[(26,34,20,38),(40,18,36,22),(20,40,16,30),(34,24,30,40),(30,30,30,30)][n])
    pole(C+'pole.png',1300,44,71); pole(C+'beam.png',760,40,72); wheel(C+'wheel.png'); ladder(C+'ladder.png')
    # rope: straighten the clean part of the long hoist rope, following its own middle
    y0,y1=410+int(560*1.8265),410+int(835*1.8265); ys=np.arange(y0,y1); xs0=np.interp(ys,[410+420*1.8265,410+610*1.8265,410+800*1.8265,410+990*1.8265],[850+v*1.8265 for v in (1112,1097,1081,1068)]); S=src(G); cen=[]
    for y,x in zip(ys,xs0):
        r=S[y,int(x)-46:int(x)+46]; m=np.clip(.10-(r[:,2]-r[:,0]),0,.2); m[np.abs(np.arange(92)-46)>40]=0; cen.append(int(x)-46+(m*np.arange(92)).sum()/max(1e-4,m.sum()))
    n=np.arange(len(ys)); xs=np.polyval(np.polyfit(n,cen,3),n); mx=(xs[:,None]+np.arange(-30,30)[None]).astype(np.float32); my=np.repeat(ys[:,None],60,1).astype(np.float32); I=cv2.remap(S,mx,my,cv2.INTER_CUBIC); b=I[...,2]-I[...,0]; a=blur(ss(.09,.0,b),1.1)*ss(26,21,np.abs(np.arange(60)-29.5))[None]
    J=[];n=60
    for k in range(5):
        A=np.dstack([I,a]); A=A if k%2==0 else A[::-1]
        if J: w=np.linspace(0,1,n)[:,None,None]; J[-1][-n:]=J[-1][-n:]*(1-w)+A[:n]*w; A=A[n:]
        J.append(A.copy())
    J=np.concatenate(J); wr(C+'rope.png',J[...,:3],J[...,3])
