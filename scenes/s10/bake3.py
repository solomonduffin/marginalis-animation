"""python scenes/s10/bake3.py scroll tower
scroll: the banderole of the quarrel now carries square notes on a red four-line staff (no writing). tower: the round printed tower of s09, its top broken by the tear (assets/cut/s09/crown, shaft, d_floor)."""
import sys; sys.path.insert(0,'scenes/s10')
import numpy as np,cv2; from bake import save,noise,fbm,O,C; from PIL import Image
def scroll():
    w,T=13210,196; ve=np.asarray(Image.open('assets/cut/page/vellum.png').convert('RGB')).astype(np.float32); row=np.concatenate([ve[a:a+T,300:3900][:,::s] for a,s in((500,1),(900,-1),(1500,1),(1900,-1))],1)[:,:w]; lo=cv2.GaussianBlur(row,(0,0),25); row=lo+(row-lo)*2.2; col=row*1.06; r=np.random.default_rng(4)
    q=4; red=np.zeros((T*q,w),np.uint8); wob=noise(1,w,220,5)[0]*3-1.5+noise(1,w,18,6)[0]*.8; ST=[46,79,112,145]; yy=np.arange(T*q)[:,None]/q
    R=sum(np.clip(1.9-np.abs(yy-(s+wob[None])),0,1) for s in ST); R=cv2.resize(R.astype(np.float32),(w,T),interpolation=cv2.INTER_AREA)*(.62+.55*noise(T,w,9,8)); R=np.clip(R,0,1)[...,None]
    col=col*(1-R*.88)+np.array([178,38,26.])*R*.88
    K=np.zeros((T*2,w*2),np.uint8)
    def quad(x,y,a,b,dia=False,sk=0): 
        j=lambda:r.uniform(-1.3,1.3); P=[(x,y-b*.62),(x+a*.55,y),(x,y+b*.62),(x-a*.55,y)] if dia else [(x-a/2,y-b/2+sk),(x+a/2,y-b/2-sk),(x+a/2,y+b/2-sk),(x-a/2,y+b/2+sk)]; cv2.fillPoly(K,[np.round(np.array([(u+j(),v+j()) for u,v in P])*32).astype(np.int32)],255,cv2.LINE_AA,4)
    stem=lambda x,y0,y1,t=3.2: cv2.fillPoly(K,[np.round(np.array([(x-t/2,y0),(x+t/2,y0),(x+t*.35,y1),(x-t*.35,y1)])*32).astype(np.int32)],255,cv2.LINE_AA,4)
    Y=lambda d: 145-d*16.5       # staff position to y
    x=60.; d=3; n=0
    while x<w-120:
        n+=1; k=r.integers(0,7); d=int(np.clip(d+r.integers(-2,3)-(d>4)+(d<2),0,6)); A,B=26,23
        if n%9==0: stem(x,46,145,4.); x+=46; continue                                        # a bar across the staff
        if k<=1: quad(x,Y(d),A,B); x+=40
        elif k==2: quad(x,Y(d),A,B); stem(x+A/2-1.5,Y(d),Y(d)+52); x+=42                        # virga
        elif k==3: e=min(6,d+2); quad(x,Y(d),A,B); quad(x,Y(e),A,B); stem(x+A/2-1.5,Y(d),Y(e)); x+=42   # podatus
        elif k==4: e=max(0,d-2); quad(x,Y(d),A,B); quad(x+A,Y(e),A,B); stem(x-A/2+1.5,Y(d),Y(d)+50); stem(x+A/2,Y(d),Y(e)); x+=66
        elif k==5:
            quad(x,Y(d),A,B); stem(x-A/2+1.5,Y(d),Y(d)+46)
            for i in(1,2): quad(x+8+i*25,Y(max(-1,d-i*1.)),24,24,True)
            x+=82
        else: quad(x+16,Y(d),46,20,sk=-9); quad(x+50,Y(min(6,d+1)),A,B); x+=80                      # oblique
        x+=r.uniform(2,14)
    ink=cv2.resize(cv2.GaussianBlur(K.astype(np.float32)/255,(0,0),.9),(w,T),interpolation=cv2.INTER_AREA); 
    ink=np.clip((ink-.12)*1.35,0,1)*(.80+.28*noise(T,w,5,21))*(.86+.2*noise(T,w,60,22)); ink=np.clip(ink,0,1)[...,None]; col=col*(1-ink)+np.array([38,24,20.])*ink
    y=np.arange(T)[:,None].astype(np.float32); n1=noise(1,w,40,1)[0]*5+noise(1,w,7,2)[0]*2; n2=noise(1,w,40,3)[0]*5+noise(1,w,7,4)[0]*2; dd=np.minimum(y-n1[None]-1,T-2-y-n2[None]); al=np.clip(dd,0,1); col*=(1-.62*np.exp(-((dd-5)/2.0)**2))[...,None]; col=col*(1-.20*np.clip(1-dd/16,0,1)[...,None]); g=np.exp(-((dd-12)/2.2)**2)[...,None]; col=col*(1-g*.55)+np.array([196,150,52.])*g*.55
    save(np.dstack([col,al*255]),C+'scroll.png'); save(col[:,3000:4800],O+'scroll_check.jpg')
# ------------------------------------------------ the tower
Q=2.4; X0,X1,Y0,Y1=-330,330,-150,560
def grid(): w,h=int((X1-X0)*Q),int((Y1-Y0)*Q); y,x=np.mgrid[0:h,0:w].astype(np.float32); return x/Q+X0,y/Q+Y0
def cyl(img,A,B,cy,h,v0,v1,front,shade_l=.56):
    """an upright paper cylinder seen from a little above. img H,W,4 premult float. returns rgba"""
    x,y=grid(); xn=x/A; q=np.linspace(-1,1,600); f=.42*q+.58*np.sin(q*np.pi/2); u=np.interp(xn,f,q,left=9,right=9); yb=B*np.sqrt(np.clip(1-(xn*.97)**2,0,1))*(1 if front else -1); v=(y-(cy+yb-h))/h; ok=(np.abs(u)<=1)&(v>=0)&(v<=1); H,W=img.shape[:2]
    m=cv2.remap(img,((u*.5+.5)*(W-1)).astype(np.float32),((v0+(v1-v0)*v)*(H-1)).astype(np.float32),cv2.INTER_AREA,borderMode=cv2.BORDER_CONSTANT,borderValue=0); sh=shade_l+(1.05-shade_l)*np.sqrt(np.clip(1-(u-.35)**2/2.2,0,1)); m[...,:3]*=sh[...,None]; return m*ok[...,None],u,v
def pm(p): a=np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)/255; a=a.copy(); a[...,:3]*=a[...,3:]; return a
def over(a,b): return b+a*(1-b[...,3:])
def torn(m,d,seed):
    """break a layer where d<0 (stage units): a raw paper edge, a crease behind it"""
    w=6+5*noise(*d.shape,9,seed); k=np.clip(d*Q*.8+.5,0,1); e=np.clip((w-d)/2.,0,1)*(m[...,3]>.5); fib=.84+.2*noise(*d.shape,3,seed+1); m=m.copy(); a=m[...,3:]; m[...,:3]=m[...,:3]*(1-e[...,None])+np.array([.93,.87,.74])*fib[...,None]*e[...,None]*a; cr=np.exp(-((d-w-3)/3.)**2)[...,None]; m[...,:3]*=1-.38*cr; return m*k[...,None]
def whole(m):
    '''no loose crumbs, no pinholes'''
    a=(m[...,3]>.5).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(a); big=(l==1+int(np.argmax(st[1:,4]))).astype(np.uint8); k=cv2.dilate(big,np.ones((5,5),np.uint8)); return m*k[...,None]
def jag(x,pts,seed,amp=1.):
    """a height line through points, with steps like broken masonry"""
    px,py=zip(*pts); base=np.interp(x,px,py); st=np.floor(noise(1,x.shape[1],40*Q/2,seed)[0]*5)*9*amp; return base+st[None]+(noise(1,x.shape[1],22,seed+3)[0]*9)[None]
def tower():
    x,y=grid(); cr=pm('assets/cut/s09/crown.png'); sh=pm('assets/cut/s09/shaft.png'); fl=pm('assets/cut/s09/d_floor.png'); warm=np.array([1.0,.90,.74],np.float32)
    # front: shaft, parapet
    br=sh[1570:2420,6:1016]; br=np.ascontiguousarray(br); body,_,_=cyl(br,252,76,560,420,0.,1.,True,.40); cap,u,v=cyl(cr,284,86,172,212,0.,1.,True,.52)
    k=np.clip((y-(172+86*np.sqrt(np.clip(1-(x/284*.97)**2,0,1))))/70,0,1); body[...,:3]*=(.38+.62*k)[...,None]
    # the parapet has broken away on the right, where the page tore: a stepped edge that dips towards us
    line=jag(x,[(-330,-400),(-60,-400),(-40,26),(20,96),(70,120),(140,152),(200,150),(250,118),(330,90)],5); d1=np.where(x<-52,60,y-line); d1=np.minimum(d1,np.where(y<line+0,(-52-x)*1.,99)) if False else np.where(x<-46,np.minimum(60,np.maximum((-46-x)*1.2+6*(noise(*x.shape,14,3)-.5),y-60)),y-line)
    front=over(body,torn(cap,d1,31))
    # cracks running down from the break
    im=np.zeros(x.shape,np.uint8); r=np.random.default_rng(8)
    for sx,sy,n in((60,150,20),(170,170,24),(-24,70,18)):
        P=[(sx,sy)]
        for i in range(n): P.append((P[-1][0]+r.uniform(-9,9),P[-1][1]+r.uniform(5,13)))
        for i in range(n): cv2.line(im,tuple(int(c) for c in((P[i][0]-X0)*Q,(P[i][1]-Y0)*Q)),tuple(int(c) for c in((P[i+1][0]-X0)*Q,(P[i+1][1]-Y0)*Q)),255,max(1,int(4.6*(1-i/n))),cv2.LINE_AA)
    cz=(im/255.)[...,None]*front[...,3:]; front[...,:3]*=1-.86*cz; front[...,:3]*=warm; g=np.clip((y-300)/300,0,1)[...,None]; front[...,:3]*=1-.45*g
    # back: wall behind, the wheel as a floor
    bw,_,_=cyl(cr,268,78,30,98,0.,.47,False,.40); d2=np.where(x<70,40,40-(x-70)*1.1+26*(noise(*x.shape,30,12)-.5)); d2=np.minimum(d2,y-jag(x,[(-330,-200),(0,-200),(40,-120),(110,-80),(330,-20)],14)); bw=torn(bw,d2,41); bw[...,:3]*=.62
    R=.765; xx,yy=x/252,(y+0)/74; rr=np.hypot(xx,yy); H=fl.shape[0]; f=cv2.remap(fl,((xx*R*.5+.5)*H).astype(np.float32),((yy*R*.5+.5)*H).astype(np.float32),cv2.INTER_AREA); f*=(rr<=1)[...,None]; d3=(205-x)*.9+34*(noise(*x.shape,46,51)-.5)+16*(noise(*x.shape,14,52)-.5); f=whole(torn(f,d3,61)); f[...,:3]*=np.array([.98,.86,.72])
    # the thickness of the tower under the wheel: dark stone, seen where the parapet is gone
    un,_,_=cyl(br,250,74,190,190,0.,.45,True,.45); un=whole(torn(un,d3+14+0*x,63)); un[...,:3]*=(.50-.22*np.clip(y/200,0,1))[...,None]; f[...,:3]*=(1-.5*np.exp(-np.clip(1-rr,0,1)/.035)*(yy>0))[...,None]; back=over(over(bw,un),f); back[...,:3]*=warm
    # fallen stones: pieces of the same wall
    for (cx,cy,s,a,sx,sy) in((118,30,1.,20,360,300),(150,8,.8,-30,250,200),(86,46,.6,50,700,320),(-150,38,.55,12,980,300),(176,40,.7,75,420,330)):
        t=cr[sy:sy+90,sx:sx+110].copy(); h_,w_=t.shape[:2]; m=np.zeros((h_,w_),np.uint8); P=np.array([(8,20),(40,4),(96,12),(106,50),(80,84),(26,82),(4,54)],float)+r.uniform(-15,15,(7,2)); P=P[r.permutation(7)[:6]]; P=P[np.argsort(np.arctan2(P[:,1]-45,P[:,0]-55))]; t[...,:3]=t[...,:3]*.62+.26*t[...,3:]; t[...,:3]*=np.linspace(1.02,.55,h_)[:,None,None]; cv2.fillPoly(m,[P.astype(np.int32)],255,cv2.LINE_AA); t*=(m/255.)[...,None]; ed=cv2.dilate(m,np.ones((3,3)))-cv2.erode(m,np.ones((7,7))); t[...,:3]*=(1-.75*ed/255.)[...,None]; ss=s*Q*.42; M=cv2.getRotationMatrix2D((w_/2,h_/2),a,ss); M[0,2]+=(cx-X0)*Q-w_/2; M[1,2]+=(cy-Y0)*Q-h_/2; o=cv2.warpAffine(t,M,(x.shape[1],x.shape[0]),flags=cv2.INTER_LINEAR); sd=cv2.warpAffine(o[...,3],np.float32([[1,0,-7],[0,1,9]]),(x.shape[1],x.shape[0])); sd=cv2.GaussianBlur(sd,(0,0),4)*.6*back[...,3]; back[...,:3]*=(1-sd)[...,None]; o[...,:3]*=warm*np.linspace(1.05,.8,1); back=over(back,o)
    for n,a in(('tower_back',back),('tower_front',front)): al=np.maximum(a[...,3:],1e-4); save(np.dstack([a[...,:3]/al*255,a[...,3]*255]),C+n+'.png')
    c=over(np.dstack([np.full(x.shape+(3,),.3),np.ones(x.shape)]),over(back,front)); save(c[...,:3]*255,O+'tower_check.jpg')
if __name__=='__main__':
    if 'scroll' in sys.argv: scroll()
    if 'tower' in sys.argv: tower()
    if 'drum' in sys.argv:       # the strap on the cat's cymbal looked like a letter: painted out with the olive paint beside it
        a=np.asarray(Image.open('assets/cut/cast/cat/drum.png').convert('RGBA')).astype(np.float32); h,w=a.shape[:2]; m=np.zeros((h,w),np.uint8); cv2.polylines(m,[np.array([(206,300),(197,275),(193,240),(197,205),(206,182)],np.int32)],False,255,62,cv2.LINE_AA); cv2.circle(m,(213,178),36,255,-1,cv2.LINE_AA)
        c=a[168:236,246:300,:3]; lo=cv2.GaussianBlur(c,(0,0),12); det=c-lo; det=np.concatenate([np.concatenate([det,det[:,::-1]],1),np.concatenate([det[::-1],det[::-1,::-1]],1)],0); t=np.tile(det,(h//det.shape[0]+1,w//det.shape[1]+1,1))[:h,:w]; fl=c.reshape(-1,3).mean(0)*1.04+t*1.1+(fbm(h,w,60,3,5)[...,None]-.5)*26; k=cv2.GaussianBlur(m,(0,0),2.2)[...,None]/255.
        a[...,:3]=a[...,:3]*(1-k)+fl*k; save(a,C+'cat_drum.png')
