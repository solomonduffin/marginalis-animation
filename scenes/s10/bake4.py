"""The light, painted: discs of cloud scales (graded colour, white lip, ink line, brush hatching) with burnished gold flames between them, and long gold rays on top.
Same idea as the cloud band round heaven in Getty Ms. 101. Gold leaf: gold_worn_luke (Met). Paint grain: our own lapis plate. python bake4.py -> assets/plates/s10/glo_*.png"""
import sys,os,math
import numpy as np,cv2,skia
from PIL import Image
Image.MAX_IMAGE_PIXELS=None; cv2.setNumThreads(4)
O='assets/plates/s10/'; K=1.62                                   # pixels per stage unit
R=np.random.default_rng(77)
def tile(a,h,w):
    a=np.concatenate([a,a[:,::-1]],1); a=np.concatenate([a,a[::-1]],0); return np.tile(a,(h//a.shape[0]+1,w//a.shape[1]+1)+(1,)*(a.ndim-2))[:h,:w]
def noise(h,w,s,seed):
    r=np.random.default_rng(seed); g=r.random((int(h/s)+3,int(w/s)+3)).astype(np.float32); return cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC)-.5
sk=np.asarray(Image.open(O+'sky.jpg').convert('RGB')).astype(np.float32)[700:1500,300:1500]
blue=(sk[...,2]>sk[...,0]+30); l=sk.mean(-1); m=cv2.GaussianBlur(np.where(blue,l,0),(0,0),14)/np.maximum(cv2.GaussianBlur(blue.astype(np.float32),(0,0),14),.05); GR=np.where(blue,l-m,0)      # grain of the real paint, stars left out
GR=np.clip(GR/28.,-1,1)
gd=np.asarray(Image.open('research/raw/book/gold_worn_luke.jpg').convert('RGB'))[300:860,1240:1960].astype(np.float32); gl=cv2.GaussianBlur(gd,(0,0),70); GOLD=np.clip(gd/np.maximum(gl,1)*np.array([243,197,98.]),0,255); GOLD=np.clip((GOLD-165)*1.3+165,0,255)
#        radius, lobe, base dark, mid, light, lip, rows
C=[(205,34,(.86,.42,.22),(.97,.74,.42),(1.,.93,.74),(1.,.98,.91),2),
   (318,41,(.74,.16,.24),(.93,.45,.46),(.99,.80,.74),(1.,.95,.90),2),
   (440,47,(.55,.03,.38),(.88,.17,.56),(.97,.62,.80),(1.,.91,.92),2),
   (572,55,(.20,.09,.50),(.42,.25,.78),(.74,.63,.95),(.95,.90,.98),2),
   (716,62,(.01,.30,.52),(.05,.60,.76),(.55,.87,.91),(.92,.98,.95),2),
   (880,70,(.04,.13,.42),(.13,.33,.70),(.50,.67,.90),(.86,.91,.95),2),
   (1062,80,(.34,.04,.36),(.62,.13,.55),(.86,.50,.77),(.95,.82,.88),2),
   (1270,92,(.09,.06,.30),(.22,.18,.55),(.48,.44,.78),(.76,.74,.88),2)]
INK=np.array([.13,.07,.11],np.float32)
def lobe(A,cx,cy,rho,th,pal,rng):
    """one painted scale, seen from its tip: ink line, white lip, three tones that are worked into one another with brush strokes"""
    H=A.shape[0]; q=int(rho*1.16)+4; x0,x1=max(0,int(cx)-q),min(H,int(cx)+q); y0,y1=max(0,int(cy)-q),min(H,int(cy)+q)
    if x1<=x0 or y1<=y0: return
    Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32); X-=cx; Y-=cy; n1=noise(y1-y0,x1-x0,34,int(rng.integers(1e9))); n2=noise(y1-y0,x1-x0,34,int(rng.integers(1e9))); X+=n1*9; Y+=n2*9
    a=np.arctan2(Y,X)-th; a=(a+np.pi)%(2*np.pi)-np.pi; d=np.hypot(X,Y); e=rho*(1+.045*np.sin(a*3+rng.random()*6)); s=(e-d)      # s: px inside the edge
    # strokes: run inwards from the lip, uneven in length and weight
    k=int(rng.integers(46,60)); j=(a+np.pi)/(2*np.pi)*k; ji=np.floor(j).astype(int)%k; L=rng.random(k+1).astype(np.float32); W=(.22+.42*rng.random(k+1)).astype(np.float32); f=np.abs((j%1)-.5)*2; st=np.where(f<W[ji],L[ji],0.); st2=np.where(np.abs(((j*1.7+.3)%1)-.5)*2<.5,L[(ji*7+3)%k],0.)
    u=s/rho; ink=2.0+1.3*n1+.9*np.sin(a*2+1); lipw=.085+.05*np.cos(a)+.02*n2
    o=np.empty(X.shape+(3,),np.float32); D,M,Lt,Lp=[np.array(v,np.float32) for v in pal]; v=float(rng.uniform(.93,1.06)); D,M=D*v,M*v
    aa=lambda x,w=1.1: np.clip(x/w+.5,0,1)[...,None]
    o[:]=Lp; o+= (Lt-o)*aa((u-lipw-.05*st)*rho); o+=(M-o)*aa((u-.23-.20*st)*rho); o+=(D-o)*aa((u-.50-.30*st2)*rho)
    # a second set of fine dark strokes in the mid tone and a few light ones in the dark: hatching
    h1=np.where((f<.16)&(u>.16)&(u<.16+.42*L[(ji*3+1)%k]),1.,0.)[...,None]; o+=(D*.72-o)*h1*.55; h2=np.where((np.abs(f-.72)<.10)&(u>.52)&(u<.52+.26*L[(ji*5+2)%k]),1.,0.)[...,None]; o+=(M-o)*h2*.6
    o+=(INK-o)*(1-aa(s-ink))*1.; o+=(INK-o)*np.where(np.abs(s-ink-lipw*rho*1.02)<.75,.42,0.)[...,None]
    al=aa(s); B=A[y0:y1,x0:x1]; o=np.concatenate([o*al,al],-1); A[y0:y1,x0:x1]=o+B*(1-al)
def flame(cv,c,r0,r1,th,w,wavy,ph,sh_gold,line=3.2,red=(196,48,30)):
    """one tongue of gold: a tapering, bending shape, half of it in shade, with an ink line drawn round it by hand"""
    n=70; u=np.linspace(0,1,n); r=r0+(r1-r0)*u; bend=(np.sin(u**.85*wavy*np.pi*2+ph)*(.25+.75*u)*(1-u*.35)*w*.34) if wavy else 3*np.sin(u*3+ph); hw=w*.5*np.clip(1-u,0,1)**(.72 if wavy else .95)*(1+.05*np.sin(u*17+ph)); hw[0]*=.9; d=np.array([math.cos(th),math.sin(th)]); q=np.array([-d[1],d[0]]); P=c+r[:,None]*d+bend[:,None]*q
    def path(a,b):
        p=skia.Path(); V=np.vstack([P+q*(hw*a)[:,None],(P+q*(hw*b)[:,None])[::-1]]); p.moveTo(*map(float,V[0])); [p.lineTo(*map(float,v)) for v in V[1:]]; p.close(); return p
    full=path(-1,1); cv.drawPath(full,skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(255,34,20,24),Style=skia.Paint.kStroke_Style,StrokeWidth=line*2,StrokeJoin=skia.Paint.kRound_Join)); cv.drawPath(full,skia.Paint(AntiAlias=True,Shader=sh_gold))
    cv.drawPath(path(.12,1),skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(120,170,84,14)))                      # the side in shade
    for i in range(5):                                                                                          # brush lines along it
        a=-.75+.42*i+.1*math.sin(ph+i*3); p=skia.Path(); k0,k1=2+i%3*3,int(n*(.55+.3*abs(math.sin(ph*3+i)))); V=P+q*(hw*a)[:,None]; p.moveTo(*map(float,V[k0])); [p.lineTo(*map(float,v)) for v in V[k0+1:k1]]
        cv.drawPath(p,skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(*( (170,255,240,184) if i<2 else (135,96,40,10))),Style=skia.Paint.kStroke_Style,StrokeWidth=1.5+.5*(i%2)))
def surf(N): s=skia.Surface(N,N); return s,s.getCanvas()
def goldshader():
    a=np.dstack([GOLD.astype(np.uint8),np.full(GOLD.shape[:2],255,np.uint8)]); return skia.Image.fromarray(np.ascontiguousarray(a),colorType=skia.kRGBA_8888_ColorType).makeShader(skia.TileMode.kMirror,skia.TileMode.kMirror)
def arr(s): return np.asarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).astype(np.float32)/255.     # straight alpha
def save(o,n):
    al=o[...,3:]; c=np.where(al>0,o[...,:3]/np.maximum(al,1e-4),0); Image.fromarray((np.clip(np.concatenate([c,al],-1),0,1)*255+.5).astype(np.uint8)).save(O+n,compress_level=1); print(n,o.shape,flush=True)
def discs(which=range(8)):
    gs=goldshader(); meta=[]
    for i,(r,lb,*pal,rows) in enumerate(C):
        if i not in which: continue
        rng=np.random.default_rng(100+i); rin=C[i-1][0] if i else 0; N=int(2*(r+lb*.55)*K)+16; N+=N%2; c=np.array([N/2,N/2]); A=np.zeros((N,N,4),np.float32); D=np.array(pal[0],np.float32)
        # the flat painted band: three plain tones, dark towards the middle, and gold hair lines drawn over it (chrysography)
        Y,X=np.mgrid[0:N,0:N].astype(np.float32); X-=c[0]; Y-=c[1]; d=np.hypot(X,Y)/K; ro=r-lb*.95; wb=noise(N,N,90,40+i)*13; M_=np.array(pal[1],np.float32); L_=np.array(pal[2],np.float32); v=np.clip((d+wb-rin)/max(ro-rin,1),0,1.2)[...,None]
        k1=np.clip((v-.34)*40,0,1); k2=np.clip((v-.72)*40,0,1); A[...,:3]=D*.86+(D*.45+M_*.55-D*.86)*k1; A[...,:3]+=(M_-A[...,:3])*k2; A[...,3]=1; A*=np.clip((r-lb*.5-d)*K+.5,0,1)[...,None]
        s,cv=surf(N); n=int(2*np.pi*r/(15+1.3*i)); t0=rng.random()*6
        for j in range(n):
            th=t0+(j+rng.uniform(-.3,.3))/n*2*np.pi; q0=max(20,rin-lb*.3); q1=ro-lb*(0. if j%3==0 else rng.uniform(.25,.8)); dv=np.array([math.cos(th),math.sin(th)]); nv=np.array([-dv[1],dv[0]]); hw=(1.9 if j%3==0 else 1.25)*rng.uniform(.8,1.3); b_=c+dv*q0*K; e_=c+dv*q1*K+nv*rng.uniform(-3,3)
            q_=skia.Path(); q_.moveTo(*map(float,b_+nv*hw)); q_.lineTo(*map(float,e_)); q_.lineTo(*map(float,b_-nv*hw)); q_.close(); cv.drawPath(q_,skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(235,250,212,128)))
            if j%3==0 and i>1: cv.drawCircle(*map(float,c+dv*(q1+6)*K),float(rng.uniform(2.6,4.0)),skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(245,252,220,140)))
        f=arr(s); al=f[...,3:]; A=np.concatenate([f[...,:3]*al,al],-1)+A*(1-al)
        rr=[r-lb*.45]
        for k,q in enumerate(rr):
            if q<20: continue
            th=rng.random()*6; T=[]; 
            while True:
                w=lb*rng.uniform(.80,1.26); T.append((th,w)); th+=w*1.42/q
                if th-T[0][0]>2*np.pi-lb*.9/q: break
            o=list(range(len(T))); o=o[::2]+o[1::2]
            for j in o: th,w=T[j]; lobe(A,c[0]+math.cos(th)*q*K,c[1]+math.sin(th)*q*K,w*K,th,pal,rng)
        # gold flames that lick out from under the next disc
        if i:
            s,cv=surf(N); n=[0,11,14,13,17,16,20,19][i]; t0=rng.random()*6
            for j in range(n):
                th=t0+(j+rng.uniform(-.25,.25))/n*2*np.pi; ln=(r-rin)*(rng.uniform(.50,.70) if j%2 else rng.uniform(.80,1.0)); w=lb*(.34 if j%2 else .50)*rng.uniform(.8,1.2); flame(cv,c,(rin-lb*.5)*K,(rin+ln)*K,th,w*K,0 if j%2 else 1.6,rng.random()*6,gs,2.4)
            f=arr(s); al=f[...,3:]; A=np.concatenate([f[...,:3]*al,al],-1)+A*(1-al)
        Y,X=np.mgrid[0:N,0:N].astype(np.float32); d=np.hypot(X-c[0],Y-c[1])/K
        if i: A[...,:3]*=(1-.42*np.exp(-np.maximum(d-(rin+C[i-1][1]*.35),0)/24.)*(d>rin-90))[...,None]                       # shadow of the disc above
        else: w=np.clip(1-(d-70)/70,0,1)[...,None]; w=w*w*(3-2*w); A[...,:3]+=(np.array([.99,.95,.86])-A[...,:3])*w
        g=tile(GR,N,N)[...,None]; A[...,:3]*=1+.20*g+.10*noise(N,N,60,i)[...,None]; save(A,f'glo_{i}.png')
def rays():
    gs=goldshader(); N=3500; s,cv=surf(N); c=np.array([N/2,N/2]); rng=np.random.default_rng(5); n=26
    for j in range(n):
        wavy=j%2==0; th=(j+rng.uniform(-.18,.18))/n*2*np.pi+.12; r1=(rng.uniform(760,1050) if j%4==0 else rng.uniform(520,720)) if wavy else rng.uniform(360,600); w=(50 if wavy else 34)*rng.uniform(.75,1.25); flame(cv,c,110*K,r1*K,th,w*K,rng.uniform(2.6,3.4)*(r1/800)**.6 if wavy else 0,rng.random()*6,gs,2.7)
    # the sun they come from: a ring of short tongues
    for j in range(34): th=(j+rng.uniform(-.3,.3))/34*2*np.pi; flame(cv,c,96*K,rng.uniform(150,205)*K,th,rng.uniform(13,21)*K,.8 if j%2 else 0,rng.random()*6,gs,2.2)
    f=arr(s); al=f[...,3:]; A=np.concatenate([f[...,:3]*al,al],-1); Y,X=np.mgrid[0:N,0:N].astype(np.float32); d=np.hypot(X-c[0],Y-c[1])/K; k=np.clip((d-92)/22,0,1)[...,None]; hot=(.62*np.exp(-np.maximum(d-100,0)/150))[...,None]; lum=A[...,:3].mean(-1,keepdims=True); hot=hot*np.clip(lum*3-.6*A[...,3:],0,1); A[...,:3]+=(np.array([1.,.965,.86])*A[...,3:]-A[...,:3])*hot; A*=k; save(A,'glo_rays.png')
def look(n='glo.jpg'):
    N=4096; o=np.zeros((N,N,3),np.float32)
    for f in [f'glo_{i}.png' for i in range(7,-1,-1)]+['glo_rays.png']:
        a=np.asarray(Image.open(O+f)).astype(np.float32)/255; h=a.shape[0]; b=(N-h)//2; q=slice(max(0,b),max(0,b)+min(h,N)); z=slice(max(0,-b),max(0,-b)+min(h,N)); a=a[z,z]; o[q,q]=a[...,:3]*a[...,3:]+o[q,q]*(1-a[...,3:])
    Image.fromarray((o*255).astype(np.uint8)).save('out/blind/s10_r2w/'+n,quality=92)
if __name__=='__main__':
    a=sys.argv[1:]
    if a: discs([int(x) for x in a if x.isdigit()]); 
    else: discs(); 
    if not a or 'rays' in a: rays()
    look()
