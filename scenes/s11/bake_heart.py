"""The crisp ground of the last touch (24 Dec, 10:05). python scenes/s11/bake_heart.py ground|set|sun   -> assets/cut/s11/h_*.png
Ground: grass from scene 2's own meadow (Spinola July), sand from the strokes of its path (Spinola September), quilted; layout and colours of the old plates/s11/ground.png. 2 picture points for one stage unit.
Set: the enlarged sky, roofs, booth, castles: edges tightened along the brush (coherence shock filter), paper grain, pen hatching in the shades. The old plates stay: the dusk after 15.375 s (and s12) uses them."""
import sys,os,ast,math,numpy as np,cv2; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H_,'..','s02'))
from bakelib import *; cv2.setNumThreads(6); O='assets/cut/s11/'; PL='assets/plates/s11/'; want=sys.argv[1:]
_t=ast.parse(open('scenes/s02/bake9.py',encoding='utf8').read()); exec(compile(ast.Module([n for n in _t.body if isinstance(n,ast.FunctionDef) and n.name in('clean','quilt2','flatten','low','curve','blades','patches')],[]),'bake9','exec'))
SEP='research/raw/landscapes/spinola_sep_plowing.jpg'; B2='assets/plates/s02/'
G=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
def sv(a,al,n): Image.fromarray(np.dstack([np.clip(a,0,255),np.clip(al,0,1)*255]).astype(np.uint8),'RGBA').save(O+n,compress_level=3); print(n,a.shape)
def over(a,p,x,y,k,flip=False,tint=(1,1,1),op=1.):
    """lay a small cut-out into the picture, standing on (x,y)"""
    s=src(p,None,k,flip); h,w=s.shape[:2]; x0,y0=int(x-w/2),int(y-h); X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(a.shape[1],x0+w),min(a.shape[0],y0+h)
    if X1<=X0 or Y1<=Y0: return
    q=s[Y0-y0:Y1-y0,X0-x0:X1-x0]; m=q[...,3:]/255*op; a[Y0:Y1,X0:X1]=a[Y0:Y1,X0:X1]*(1-m)+np.clip(q[...,:3]*np.array(tint),0,255)*m
def ground():
    W,H=6880,1216; r=np.random.RandomState(4); old=np.asarray(Image.open(PL+'ground.png').convert('RGB').resize((W,H),Image.BICUBIC)).astype(np.float32)
    gr=G(old[...,1]-old[...,0],5); m=np.clip((gr+2+5.*low(H,W,60,20,3)+3.5*low(H,W,17,8,4))/7.+.5,0,1).astype(np.float32); yy=(np.arange(H)/H)[:,None].astype(np.float32)
    M=B2+'meadow2.png'; up=[flatten(src(M,b)[...,:3],40) for b in((1250,215,2300,330),(3000,215,4300,330),(4300,240,5300,345))]; lo=[flatten(src(M,b)[...,:3],40) for b in((1200,430,2600,600),(2600,430,4000,620),(4000,430,5300,620),(1200,600,3200,815),(3200,600,5300,815))]
    gq=quilt2(lambda y:up if y<230 else up+lo if y<420 else lo,W,H,96,34,5,24)
    S=patches(SEP,[(3130,4670,3680,4765),(2460,4715,2800,4850),(2140,4660,2370,4865)],.9); S=[flatten(np.pad(b,((40,40),(40,40),(0,0)),'reflect'),60)[36:-36,36:-36] for b in S]
    def blot(b):      # stubble and holes of the ploughed field: not on a road
        l=G(b,1.4).mean(-1); w=(np.abs(l-G(l,14))>11).astype(np.uint8); w=cv2.dilate(w,np.ones((5,5),np.uint8)); n,lab,st,_=cv2.connectedComponentsWithStats(w); k=np.zeros(n,bool); k[1:]=(st[1:,3]>13); return k[lab]
    OK={id(b):blot(b).astype(np.float32) for b in S}; print('clean',[round(1-float(v.mean()),2) for v in OK.values()]); sq=quilt2(lambda y:S,W,H,72,26,6,60,OK)
    # colours of the old plate, without its smears
    def region(k):
        w=(m if k else 1-m); w3=w[...,None]; q=lambda a:cv2.resize(cv2.GaussianBlur(cv2.resize(a,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),16),(W,H),interpolation=cv2.INTER_LINEAR); n=q(old*w3)/np.maximum(q(w.astype(np.float32)),1e-3)[...,None]; mean=(old*w3).sum((0,1))/w3.sum((0,1)); g=np.clip(q(w.astype(np.float32))*4,0,1)[...,None]; return n*g+mean*(1-g)
    sand=region(0)*np.array([1.05,1.035,1.0])+sq*np.array([1.,.96,.88])*1.5; gd=gq.mean(-1,keepdims=True)*1.25+(gq-gq.mean(-1,keepdims=True))*.7; grass=region(1)*np.array([.93,.925,.80])+gd*1.25
    sand+=low(H,W,420,130,20)[...,None]*np.array([6,5,3]); X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
    # worn tracks, along the road
    wob=low(H,W,700,900,31)*26; 
    for k,(y0,w,s) in enumerate(((330,9,.12),(420,11,.14),(560,14,.15),(668,16,.14))): d=(Y-y0-wob*(1+k*.2)-26*np.sin(X/900.+k))/w; b=np.clip(.55+.5*low(H,W,260,60,40+k),0,1); sand*=(1-s*np.exp(-d**2)*b)[...,None]; sand+=(9*np.exp(-(d-1.9)**2)*b)[...,None]
    ed=np.exp(-((m-.5)/.33)**2)[...,None]; a=sand*(1-m[...,None])+grass*m[...,None]; a*=1-.20*ed; a=np.ascontiguousarray(a.astype(np.float32))
    def pick(n,y0,y1,free=.12):
        o=[]
        while len(o)<n:
            x,y=r.randint(20,W-20),r.randint(y0,y1)
            if m[y,x]<free: o.append((x,y))
        return o
    ink=(92.,60.,34.)
    # pen strokes of the ground: short, lying, in small sheaves
    for x,y in pick(820,60,1000):
        s=.8+y/520.; n=r.randint(2,6); l=r.uniform(10,40)*s; bw=r.normal(0,2.2)*s
        for i in range(n): yy_=y+i*3.1*s; xx_=x+r.uniform(-5,5)*s; b=bw+r.uniform(-1.,1.); u_=np.linspace(-1,1,9); p=np.int32(np.stack([xx_+u_*l/2,yy_+b*(1-u_**2)+r.uniform(-.6,.6)*u_],1)*8); q=a[int(np.clip(yy_,0,H-1)),x]; cv2.polylines(a,[p],False,tuple(float(v) for v in q*.72+np.array(ink)*.10),1,cv2.LINE_AA,3)
    # stones: lit from the upper left, ink line below, two hatches
    for x,y in sorted(pick(520,40,1040,.05),key=lambda q:q[1]):
        s=(1.6+y/260.)*r.uniform(.6,1.5)*(1.7 if r.rand()<.12 else 1.); c=(int(x*8),int(y*8)); ax=(int(s*8*1.5),int(s*8*.95)); an=r.uniform(-14,14); col=np.array([[206,186,150],[188,170,142],[196,168,124],[176,164,146]][r.randint(4)],float)*r.uniform(.9,1.06)
        cv2.ellipse(a,(c[0]+int(s*5),c[1]+int(s*6)),(int(ax[0]*1.15),int(ax[1]*.8)),an,0,360,(142.,112.,76.),-1,cv2.LINE_AA,3); cv2.ellipse(a,c,ax,an,0,360,tuple(col),-1,cv2.LINE_AA,3); cv2.ellipse(a,(c[0]-int(s*3),c[1]-int(s*3)),(int(ax[0]*.5),int(ax[1]*.4)),an,0,360,tuple(np.minimum(col*1.13,250)),-1,cv2.LINE_AA,3); cv2.ellipse(a,c,ax,an,-20,200,ink,1,cv2.LINE_AA,3)
        if s>4: cv2.ellipse(a,c,(int(ax[0]*.7),int(ax[1]*.65)),an,20,110,(126.,96.,64.),1,cv2.LINE_AA,3)
    # blades: along every edge of grass and sand, and on the skyline
    al=np.ones((H,W),np.float32); C1=[(120,160,62),(150,180,84),(96,138,52),(176,192,104),(84,122,48)]; C2=[(88,120,48),(116,144,62),(70,100,42),(146,164,82)]
    b=(m>.5).astype(np.uint8); by,bx=np.where((b[1:]!=b[:-1])); i=r.permutation(len(bx))[:9000]; o=i[np.argsort(by[i])]
    def blade(x0,y0,l,c,w=1,sp=.5):
        k=r.normal(0,sp); t=np.linspace(0,1,6); cv2.polylines(a,[np.int32(np.stack([x0+k*l*t**2,y0-l*t*(1-.12*k*k*t)],1)*8)],False,tuple(float(v) for v in np.array(c)*r.uniform(.82,1.14)),w,cv2.LINE_AA,3)
    for j in o:
        y0=by[j]; s=.75+y0/620.
        if y0<14: continue
        blade(bx[j],y0+r.uniform(0,7)*s,r.uniform(7,17)*s,(C1 if y0<500 else C2)[r.randint(4)],1+int(y0>600 and r.rand()<.5))
    for _ in range(5200):      # loose blades inside the meadow
        x,y=r.randint(W),r.randint(30,H)
        if m[y,x]>.8: s=.75+y/620.; blade(x,y,r.uniform(8,20)*s,(C1 if y<500 else C2)[r.randint(4)],1+int(y>700 and r.rand()<.4))
    P0=['tuft0','tuft1','tuft2']; near=lambda x,y,q:abs(float(m[min(H-1,y),x])-.5)<q
    for _ in range(9000):      # tufts in the sand near the grass
        x,y=r.randint(60,W-60),r.randint(60,960); d=m[max(0,y-34):y+34,x-50:x+50].mean()
        if .03<d<.45 and m[y,x]<.3 and r.rand()<.05: over(a,B2+P0[r.randint(3)]+'.png',x,y,(.16+y/2600.)*r.uniform(.8,1.25),r.rand()<.5,(1.02,1.10,.80) if y<500 else (.80,.92,.70))
    fl=dict(r=((206,58,40),(150,34,28)),w=((244,236,214),(214,196,150)),b=((70,104,188),(40,62,130)),y=((236,192,78),(180,128,40)))
    def flower(x,y,s,k):
        c,d=fl[k]; blade(x,y,8*s,(76,112,44),1,.2); y-=8*s
        for q in range(5): t=q*2*math.pi/5+.3; cv2.circle(a,(int((x+1.7*s*math.cos(t))*8),int((y+1.3*s*math.sin(t))*8)),int(1.35*s*8),tuple(map(float,c)),-1,cv2.LINE_AA,3)
        cv2.circle(a,(int(x*8),int(y*8)),int(.9*s*8),tuple(map(float,d if k!='w' else (232,184,70))),-1,cv2.LINE_AA,3)
    n=0
    while n<64:      # little families of three to six of one colour
        x,y=r.randint(60,W-60),int(26+r.rand()**1.2*1100)
        if m[y,x]<.7: continue
        k='rwbyw'[r.randint(5)]; s=1.75+y/430.; n+=1
        for _ in range(r.randint(3,7)):
            u,v=int(x+r.normal(0,20*s)),int(y+r.normal(0,5.5*s))
            if 20<u<W-20 and 16<v<H and m[v,u]>.5: flower(u,v,s*r.uniform(.8,1.15),k)
    # the skyline: single blades against the wall
    top=np.asarray(Image.open(PL+'ground.png').resize((W,H)))[...,3]/255.; ty=np.argmax(G(top,4)>.5,0).astype(np.float32); ty=G(ty[None],9)[0]+9; al=np.clip(Y-ty[None],0,1); al=np.ascontiguousarray(al.astype(np.float32)); a+=np.exp(-np.clip(Y-ty[None],0,999)/16)[...,None]*np.array([20,18,2])*m[...,None]
    blades(a,al,ty+2,6200,(7,19),77,C1,.45,(0,1),(1,2),10)
    a*=(1.0+.012*r.normal(0,1,(H,W)))[...,None]; sv(a,al,'h_ground.png')
def shock(a,n=2,st=15,k=.55):
    """tighten blurred edges (OpenCV's coherence sample): along an edge nothing changes, across it the darker or the lighter side wins"""
    a=np.clip(a,0,255).astype(np.uint8); h,w=a.shape[:2]
    for _ in range(n):
        g=cv2.GaussianBlur(cv2.cvtColor(a,cv2.COLOR_RGB2GRAY),(0,0),1.6); e=cv2.cornerEigenValsAndVecs(g,st,3).reshape(h,w,3,2); f=(e[:,:,0,0]>=e[:,:,0,1])[...,None]; ac=np.where(f,e[:,:,1],e[:,:,2]); x,y=ac[...,0],ac[...,1]
        q=lambda i,j:cv2.Sobel(g,cv2.CV_32F,i,j,ksize=5); v=x*x*q(2,0)+2*x*y*q(1,1)+y*y*q(0,2); b=np.where((v<0)[...,None],cv2.dilate(a,None),cv2.erode(a,None)); a=np.clip(a*(1-k)+b*k,0,255).astype(np.uint8)
    l1,l2=np.maximum(e[:,:,0,0],e[:,:,0,1]),np.minimum(e[:,:,0,0],e[:,:,0,1]); return a.astype(np.float32),-y,x,(l1-l2)/(l1+l2+1e-9),l1       # the direction ALONG the edge, how clear it is, how strong
def crisp(p,out,seed=1,hatch=1.,sky=False):
    im=src(p); r=np.random.RandomState(seed); h,w=im.shape[0]*2,im.shape[1]*2; al=cv2.resize(im[...,3]/255.,(w,h),interpolation=cv2.INTER_CUBIC); al=np.clip((al-.5)*1.7+.5,0,1); a0=cv2.resize(im[...,:3],(w,h),interpolation=cv2.INTER_CUBIC); a0=np.clip(a0,0,255); a=a0.copy()
    if not sky:
        b=cv2.bilateralFilter(a0.astype(np.uint8),9,34,5); b,vx,vy,co,l1=shock(b); l=G(a0,2.5).mean(-1); E=np.hypot(cv2.Sobel(l,cv2.CV_32F,1,0),cv2.Sobel(l,cv2.CV_32F,0,1))/8; ke=np.clip((G(E,1.5)-2.2)/3.5,0,1)[...,None]; a=a0*(1-ke)+b*ke
        L=np.clip(G(a,1.2).mean(-1),0,255).astype(np.uint8); bh=cv2.morphologyEx(L,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13))).astype(np.float32)-L; a-=np.clip(bh-16,0,60)[...,None]*np.array([.50,.55,.55])      # the painter's own dark lines, one shade firmer
    a=a+(a-G(a,2.4))*(.5 if sky else .55); a=np.ascontiguousarray(a.astype(np.float32)); l=G(a,2.).mean(-1); wide=G(l,38); sh=np.clip((wide-l)/36.,0,1); lt=np.clip((l-wide)/36.,0,1)
    n=int(w*h/(1100. if not sky else 1500.)*hatch); xs,ys=r.randint(6,w-6,n),r.randint(6,h-6,n)
    for x,y in zip(xs,ys):
        if al[y,x]<.9: continue
        d,b=sh[y,x],lt[y,x]
        if sky: dark=r.rand()<.45; pr=.8; an=r.normal(0,.045); ln=r.uniform(20,80); m=r.randint(1,4)
        else:      # a sheaf of thin strokes along the form, mostly in the shade; where the form says nothing, the slope of a right hand
            dark=r.rand()<(.92 if d>=b else .45); pr=(.10+1.1*d) if dark else .08+.45*b; an=math.atan2(vy[y,x],vx[y,x]) if co[y,x]>.62 else 1.08+r.normal(0,.05); ln=r.uniform(16,40); m=r.randint(3,8)
        if r.rand()>pr: continue
        dx,dy=math.cos(an),math.sin(an); c0=a[y,x].copy(); ph=r.uniform(-3,3)
        for j in range(m):
            o=(j-(m-1)/2.)*5.2; cx,cy=x-dy*o+dx*r.uniform(-3,3),y+dx*o+dy*r.uniform(-3,3); q=ln*r.uniform(.75,1.05)/2
            if not(3<cx-dx*q<w-3 and 3<cx+dx*q<w-3 and 3<cy-dy*q<h-3 and 3<cy+dy*q<h-3) or al[int(cy-dy*q),int(cx-dx*q)]<.9 or al[int(cy+dy*q),int(cx+dx*q)]<.9 or max(abs(l[int(cy),int(cx)]-l[y,x]),abs(l[int(cy-dy*q),int(cx-dx*q)]-l[y,x]),abs(l[int(cy+dy*q),int(cx+dx*q)]-l[y,x]))>(15 if not sky else 40): continue
            c=c0*(.93 if sky else .76)+np.array([0,0,2]) if dark else c0+np.array([15,14,11])*(.6 if sky else 1.)
            cv2.polylines(a,[np.int32(np.array([[cx-dx*q,cy-dy*q],[cx-dy*r.uniform(-1.2,1.2),cy+dx*r.uniform(-1.2,1.2)],[cx+dx*q,cy+dy*q]])*8)],False,tuple(float(v) for v in c),1 if r.rand()<.8 else 2,cv2.LINE_AA,3)
    nz=lambda s:(lambda q:q/q.std())(G(r.normal(0,1,(h,w)).astype(np.float32),s)); fib=(lambda q:q/q.std())(cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),sigmaX=6,sigmaY=.9)); a*=(1+.030*nz(1.0)+.014*nz(2.)+.018*fib)[...,None]
    a+=G(a0,30)-G(np.clip(a,0,255),30); sv(a,al,out)      # the colours stay where they were
if 'ground' in want: ground()
def sunshock():
    """the sun of s05, awake, when the Compass shuts on it: eyes wide open, brows up, a round mouth, in the pen and the brown of the engraving"""
    a=src('assets/cut/s05/sun2_awake.png'); al=a[...,3]/255.; c=np.ascontiguousarray(a[...,:3].copy()); h,w=al.shape; k=w/400.; ink=(112.,38.,12.); P=lambda *q:[int(v*k*16) for v in q]; T=lambda v:max(1,int(round(v*k)))
    def skin(x,y,rx,ry): m=np.zeros((h,w),np.float32); cv2.ellipse(m,tuple(P(x,y)),tuple(P(rx,ry)),0,0,360,1.,-1,cv2.LINE_AA,4); m=G(m,2.5*k)[...,None]; ref=np.median(c[int((y-3)*k):int((y+3)*k),int(196*k):int(204*k)].reshape(-1,3),0) if 0 else np.array([252.,205.,96.]); n=np.random.RandomState(3).normal(0,1,(h,w)).astype(np.float32); c[:]=c*(1-m)+(ref+G(n,1.2)[...,None]*9)*m
    for x in(136,246): skin(x,146,44,33)
    skin(196,272,44,26)
    for x in(136,246):
        cv2.ellipse(c,tuple(P(x,166)),tuple(P(29,27)),0,0,360,(255.,246.,222.),-1,cv2.LINE_AA,4); cv2.ellipse(c,tuple(P(x,166)),tuple(P(29,27)),0,0,360,ink,T(4),cv2.LINE_AA,4); cv2.ellipse(c,tuple(P(x,166)),tuple(P(11,11)),0,0,360,ink,-1,cv2.LINE_AA,4); cv2.ellipse(c,tuple(P(x-4,162)),tuple(P(3.4,3.4)),0,0,360,(255.,246.,222.),-1,cv2.LINE_AA,4)
        cv2.ellipse(c,tuple(P(x,146)),tuple(P(37,28)),0,205,335,ink,T(6),cv2.LINE_AA,4)
        for q in range(7): t=math.radians(30+q*20); cv2.line(c,tuple(P(x+33*math.cos(t),166+31*math.sin(t))),tuple(P(x+39*math.cos(t),166+37*math.sin(t))),ink,T(1.8),cv2.LINE_AA,4)
    cv2.ellipse(c,tuple(P(196,276)),tuple(P(17,22)),0,0,360,ink,-1,cv2.LINE_AA,4); cv2.ellipse(c,tuple(P(196,281)),tuple(P(9,11)),0,0,360,(176.,62.,34.),-1,cv2.LINE_AA,4); cv2.ellipse(c,tuple(P(196,276)),tuple(P(24,29)),0,20,160,ink,T(2),cv2.LINE_AA,4)
    sv(c,al,'h_sunshock.png')
if 'sun' in want: sunshock()
if 'set' in want:
    for n,(p,k) in dict(castle=(PL+'castle.png',{}),middle=(PL+'middle.png',{}),town=(PL+'town.png',{}),jround=(PL+'jround.png',{}),sky=(PL+'sky_day.png',dict(sky=True))).items():
        if len(want)==1 or n in want: crisp(p,'h_'+n+'.png',seed=len(n)+3,**k)
