"""s15 THE FOLDED LAND. The land is made in Blender (world.py; the paper is solved in sim.py; the film clock is in geo.py); the Fool is a paper puppet put into it here (act.py says what he does), with his shadow on the ground and the folds in front of him."""
from kit import *
from kit.hands import fists
import numpy as np, os, sys, glob, json, math, skia
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0,os.path.join(R,'scenes/s15'))
import importlib,geo,act,wish; importlib.reload(geo); importlib.reload(act); importlib.reload(wish)
CUT={k:v for k,v in np.load(os.path.join(R,'scenes/s15/lid.npz')).items()}; T0=359/24.      # lid.py: the line of the cut in paper coordinates; the frame before the tear, from which the cap is cut
DUR=18.0; DIRS=[os.path.join(R,'out/frames3d/s15_few'),os.path.join(R,'out/frames3d/s15_ink2'),os.path.join(R,'out/frames3d/s15_ink'),os.path.join(R,'out/frames3d/s15_d2')]      # ink.py: the 3D frames gone over with the pen; the bare ones where one is missing
MOON='''uniform vec3 mp; uniform float dm; vec4 image(vec2 p){ p=(p-vec2(mp.x,-mp.y)/540.)*300./mp.z; float R=.55556,r=length(p),a=1.5/540.*300./mp.z; if(r>R+.02) return vec4(0.); vec3 n=vec3(p/R,sqrt(max(0.,1.-dot(p,p)/R/R))); float l=dot(n,normalize(vec3(-.62,.42,.66)))*.5+.5; vec3 c=mix(vec3(.62,.64,.63),vec3(.93,.90,.82),smoothstep(.30,.36,l)*.5+smoothstep(.52,.56,l)*.5);
 float lat=n.y*.92+n.x*.18; float w=smoothstep(.62,.10,l); float lv=clamp(log2(300./mp.z)*.86,0.,3.),l0=floor(lv),f0=46.*exp2(-l0),as=asin(clamp(lat,-1.,1.)); float h=mix(abs(fract(as*f0)-.5),abs(fract(as*f0*.5)-.5),smoothstep(.25,.75,lv-l0))*2.; c*=1.-.42*w*smoothstep(1.-w*.75,1.-w*.75+.22,h)*smoothstep(1.,.96,r/R); c*=1.-.035*step(.5,fbm(p*5.+3.))*smoothstep(.3,.6,l); c=mix(c,vec3(.20,.24,.28),smoothstep(R-3.*a,R-1.2*a,r)*.85); return vec4(c*dm,smoothstep(R+a*.7,R-a*.7,r)); }'''      # the inked moon of scene 14; it stays ours to the end: the same outline, the hatching always the same width on the page
SKY14='''uniform vec3 mp; uniform float T14; vec4 image(vec2 p){ float r=length(p); float y=p.y+.05*sin(p.x*1.3+T14*.05); vec2 q=vec2(p.x*.55,y*1.9)+vec2(T14*.006,0.); float f=fbm(q*1.5+fbm(q*2.1+3.)*1.1); float g=y*.5+.5+(f-.5)*.42-.07*exp(-3.*max(r-.37037,0.));
 vec3 b=mix(vec3(.80,.80,.74),vec3(.60,.67,.69),smoothstep(.05,.42,g)); b=mix(b,vec3(.42,.51,.57),smoothstep(.42,.75,g)); b=mix(b,vec3(.33,.42,.50),smoothstep(.75,1.1,g)); return vec4(b,smoothstep(mp.z/540.-.004,mp.z/540.,length(p-vec2(mp.x,-mp.y)/540.))); }'''      # the last sky of scene 14 (scenes/s14/sky.glsl, ecl=1): it dissolves into ours, round the moon, while the lens opens
SUN=np.array([.811,.507,-.292])       # the way the light travels in world.py
def setup(S):
    S.have=[{int(os.path.basename(p)[:5]):p for p in glob.glob(d+'/?????.png')+glob.glob(d+'/?????.jpg')} for d in DIRS]; S.ft=None; S.fool=fists(S,Puppet(S,'assets/cut/fool/motley')); S.lid=S.tex('assets/cut/s15/lid.png'); S.under=S.tex('assets/cut/s15/lid_under.png'); S.mar=Puppet(S,'assets/cut/fool/marotte'); S.near=wish.load(S)
def frame(S,n):
    for H in S.have:
        if n in H: return H[n]
    H=S.have[-1]; return H[min(H,key=lambda q:(abs(q-n),q))]
def shadow(S,g,a,CF):
    """the Fool's own long shadow: every point of the cut-out is carried along the light to the ground he stands on"""
    c,r,u,f,F=geo.viewc(CF); w=a['world']; n=a['up']; k=c-w; k[2]=0; k/=np.linalg.norm(k); X=np.linspace(a['x']-a['h']*.75,a['x']+a['h']*.75,25); Y=np.linspace(a['y']-a['h']*1.2,a['y']+a['h']*.03,33); gx,gy=np.meshgrid(X,Y)
    d=f[None,None]+gx[...,None]/F*r-gy[...,None]/F*u; q=((w-c)@k)/(d@k); P=c+d*q[...,None]; h=(P-w)@n; Q=P+SUN*(h/max(-(SUN@n),.12))[...,None]; e=Q-c; z=e@f
    if z.min()<.4: return
    S.mesh(g['tex'],np.stack([F*(e@r)/z,-F*(e@u)/z],-1),uv=np.stack([(gx+960)/1920,1-(gy+540)/1080],-1),tint=(.02,.03,.05),opacity=a.get('sh',.62))
def pshadow(S,g,a,CF,t):
    """the same shadow on the folded land: every facet that looks at the sun takes its own piece of it"""
    c,r,u,f,F=geo.viewc(CF); w=a['world']; k=c-w; k[2]=0; k/=np.linalg.norm(k); X=geo.ap(geo.body(geo.told(t)),geo.paper(t)); s=((X-w)@k)/(SUN@k); B=X-SUN*s[...,None]; e=B-c; z=np.maximum(e@f,.4); sx,sy=F*(e@r)/z,-F*(e@u)/z; uv=np.stack([(sx+960)/1920,1-(sy+540)/1080],-1); q=geo.pxc(X,CF); h=a['h']
    i0,i1=(uv[...,0]*1920-960),(540-uv[...,1]*1080)
    for i in range(geo.NI-1):
        for j in range(geo.NJ-1):
            Q=(slice(i,i+2),slice(j,j+2)); A,D=i0[Q],(1-uv[...,1][Q])*1080-540
            if s[Q].max()<=.02 or A.max()<a['x']-h or A.min()>a['x']+h or D.max()<a['y']-h*1.25 or D.min()>a['y']+h*.05 or q[Q][...,2].min()<.4: continue
            P=X[Q]; n=np.cross(P[0,1]-P[0,0],P[1,0]-P[0,0]); n=n if n[2]>0 else -n; n/=np.linalg.norm(n)+1e-9
            if n@SUN>-.03 or n@(c-P[0,0])<=0: continue      # turned away from the sun: dark already
            S.mesh(g['tex'],q[Q][...,:2],uv=uv[Q],tint=(.02,.03,.05),opacity=1.)      # full here, one strength for all of it in fool(): facets lie over each other and would add up to black
def before(S,a,t,CF):
    """the folds that stand between him and us"""
    X=geo.ap(geo.body(geo.told(t)),geo.paper(t).reshape(-1,3)); q=geo.pxc(X,CF)[geo.TR]; z=a['z']; h=a['h']; m=(q[...,2].max(1)<z-.35)&(q[...,2].min(1)>.3)&(q[...,0].min(1)<a['x']+h)&(q[...,0].max(1)>a['x']-h)&(q[...,1].min(1)<a['y']+h*.5)&(q[...,1].max(1)>a['y']-h*1.4); q=q[m]
    def f(c):
        pa=skia.Paint(AntiAlias=True,Color=0xffffffff,Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=1.2)
        for k in q: p=skia.Path(); p.addPoly([skia.Point(float(x),float(y)) for x,y in k[:,:2]],True); c.drawPath(p,pa)      # one by one: in one path front and back faces cancel each other
    return f if len(q) else None
def land(t,CF):
    """where a shadow may fall: the paper, and the plain below the horizon; never the sky"""
    X=geo.ap(geo.body(geo.told(t)),geo.paper(t).reshape(-1,3)); q=geo.pxc(X,CF)[geo.TR]; q=q[q[...,2].min(1)>.3]; c,r,u,f,F=geo.viewc(CF); hy=float(F*f[2]/math.hypot(f[0],f[1]))
    def d(cv):
        pa=skia.Paint(AntiAlias=True,Color=0xffffffff,Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=1.2); cv.drawRect(skia.Rect(-970,hy+2,970,560),pa)
        for k in q: p=skia.Path(); p.addPoly([skia.Point(float(x),float(y)) for x,y in k[:,:2]],True); cv.drawPath(p,pa)
    return d
def leg(S,a,t):
    M=S.fool.solve(a['x'],a['y'],a['h'],a['pose'],rot=a['rot'],jitter=.6,seed=3,t=t); p0,p1=(S.fool.point(M,'h_compass',*q) for q in ((4,1175),(215,520)))
    return lambda c:c.drawLine(float(p0[0]),float(p0[1]),float(p1[0]),float(p1[1]),skia.Paint(AntiAlias=True,StrokeWidth=11.,StrokeCap=skia.Paint.kRound_Cap,Color=0xffffffff,BlendMode=skia.BlendMode.kDstOut))
def quad(M,x,y,w,h,n=2): X,Y=np.meshgrid(np.linspace(x,x+w,n),np.linspace(y,y+h,n)); return np.stack([M[0,0]*X+M[0,1]*Y+M[0,2],M[1,0]*X+M[1,1]*Y+M[1,2]],-1)
def lidpose(t,a):
    """the cap keeps the place, size and tilt of the frame before the tear and moves from there: matrix, and where he is on it"""
    b=act.fool(T0); i0=act.isle(act.TEAR); e=1-ramp(t,act.TEAR,act.TEAR+.4); s=a['h']/act.TOP; x=a['x']+(b['x']-i0[0])*e; y=a['y']+(b['y']-i0[1])*e; w=math.radians(a['irot']); c,q=s*math.cos(w),s*math.sin(w); M=np.array([[c,-q,x-c*b['x']+q*b['y']],[q,c,y-q*b['x']-c*b['y']],[0,0,1.]])
    st=ramp(step(t),15.25,15.5); g=ramp(step(t),15.25,15.375); return M,dict(x=x-20*s*g,y=y-4*s*g,h=b['h']*s,rot=b['rot']*(1-st)+a['irot']*(.8+.2*(1-st))),s
def edge(cv,M,t):
    """the torn lower edge of the cap: the thickness of the paper, and what is left of the gold"""
    P=CUT['pts']@M[:2,:2].T+M[:2,2]; fr=CUT['free']; k=0; N=len(P); z=lens(t)[0]
    while k<N:
        m=k
        while m<N and fr[m]: m+=1
        if m-k>3:
            p=skia.Path(); p.addPoly([skia.Point(float(x),float(y)) for x,y in P[k:m:2]],False)
            for w,dy,co in ((3.6,1.6,(.13,.08,.05,.8)),(2.6,.4,(.80,.68,.48,1.))): cv.save(); cv.translate(0,dy); cv.drawPath(p,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kRound_Join,Color4f=skia.Color4f(*co))); cv.restore()
            leaf(cv,P[k:m]-[0,2.4],np.full(m-k,2.6),11,1.,(t*.8)%1.4)
        k=m+1
def under(S,t,M):
    """its folds spring out below it, like a paper lantern; first there is only the dark edge"""
    q=keys(t,[(0,.10),(act.TEAR+.25,.12),(act.TEAR+.50,1.10),(act.TEAR+.62,.94),(act.TEAR+.74,1.)]); p0,p1=np.array([-6.,-150.]),np.array([236.,-138.]); d=p1-p0; n=np.array([-d[1],d[0]]); L=math.hypot(*d); H=L*549/1404*q; X,Y=np.meshgrid(np.linspace(0,1,9),np.linspace(0,1,9)); P=p0+X[...,None]*d+Y[...,None]*n/L*H; P=np.stack([M[0,0]*P[...,0]+M[0,1]*P[...,1]+M[0,2],M[1,0]*P[...,0]+M[1,1]*P[...,1]+M[1,2]],-1); k=.40+.52*min(max(q,0),1); S.mesh(S.under,P,shade=(.62+.38*np.minimum(Y*3,1))*k)
    # the shadow of the cap on the ball while it is near
    return
def fool(S,t):
    a=act.fool(t)
    if a is None: return
    CF=geo.camF(t); s=step(t); A=a['shot']!='C'; mask=None; h=a['h']; d=ramp(geo.told(t),15.2,18.9); a['z']=a['depth']
    if not A and 'isl' not in a:
        fn=before(S,a,t,CF)
        if fn:
            bite=leg(S,a,t) if act.STAB<=t else (lambda c:None)      # the point of the Compass stays in sight down to the paper it bites
            with S.group(keep=True) as mk: S.draw2d(lambda c:(fn(c),bite(c)),key=None,screen=True)
            mask=mk['tex']
    k=(1.-.10*d)*a.get('dim',1.)*(1+.09*calm_k(t))
    k=min(k*1.04,1.+.09*calm_k(t))
    if 'isl' in a:      # he stays exactly where he was: the same castle, the same two men, the same folds, cut loose
        k=1.; M,b,q=lidpose(t,a); a.update(b); sh=1-ramp(t,15.3,15.75)
        if sh>0:      # its shadow lies in the hole it leaves
            Q=M.copy(); Q[:2,2]+=(16,26-.0*q)
            with S.group(keep=True) as lm: S.draw2d(sil(t),key=None,screen=True)
            with S.group(keep=True) as sg: S.sprite_m(S.lid,Q@np.array([[1,0,-100.],[0,1,-480.],[0,0,1]]),tint=(.02,.02,.03))
            S.layer(sg,mask=lm['tex'],opacity=.62*sh*ramp(t,act.TEAR,act.TEAR+.08))
        under(S,t,M)
        S.mesh(S.lid,quad(M,-100,-480,480,480),screen=False,tint=(1.03,1.02,1.))
        S.draw2d(lambda cv:edge(cv,M,t),key=None,screen=True)
        if step(t)<15.375:
            fn=before(S,act.fool(T0)|{'z':act.fool(T0)['depth']},T0,geo.camF(T0))
            with S.group(keep=True) as mk: S.draw2d(lambda c:(c.save(),c.concat(skia.Matrix([float(v) for v in M.reshape(-1)])),fn(c),c.drawRect(skia.Rect(228,-160,360,-20),skia.Paint(Color=0xffffffff)),c.restore()),key=None,screen=True)
            mask=mk['tex']
    with S.group(keep=True) as g: S.fool.draw(a['x'],a['y'],h,t=t,flip=a.get('flip',False),pose=a['pose'],face=a['face'],swap=a['swap'],show=a['show'],rot=a['rot'],seed=3,jitter=.6,shadow=.30,shadow_off=(1.5,2.5),shadow_blur=max(2.,h*.010),sat=.90,contrast=1.02,tint=(k*.97,k*.95,k*.90))
    on=0. if 'isl' in a else 1. if A else 1-ramp(geo.told(t),11.6,12.6)
    if on>0:
        a['sh']=(.62 if A else .40)*on
        if A: shadow(S,g,a,CF)
        else:
            with S.group(keep=True) as lm: S.draw2d(land(t,CF),key=None,screen=True)
            with S.group(keep=True) as sg: pshadow(S,g,a,CF,t)
            S.layer(sg,mask=lm['tex'],opacity=a['sh']*(1-ramp(t,10.0,10.25)))      # lying down he has no long shadow
    ed=calm_k(t)
    if ed>0:      # a dark edge of paper all round him, and his shadow close behind him
        M_=dict(mask=mask,invert=True) if mask is not None else {}
        with S.group(keep=True) as gg:
            S.layer_sprite(g,7*h/420.,11*h/420.,flat=1.,flatcol=(.02,.015,.02),opacity=.5*ed)
            e_=max(1.4,min(2.7,2.7*(h/420.)**1.2))
            for i in range(12): S.layer_sprite(g,e_*math.cos(i*math.pi/6),e_*math.sin(i*math.pi/6),flat=1.,flatcol=(.055,.035,.03),opacity=ed)
        S.layer(gg,**M_)
    S.layer(g,**(dict(mask=mask,invert=True) if mask is not None else {}))
def calm_k(t): return 0. if t<geo.TC else 1-float(geo.ss(t,10.9,11.9))
def calm(S,t):
    """7.75 to 11.5: the folds behind him lie in quiet shade, so that his blue and ochre stand before them; only the paper, soft towards the outside, never the sky"""
    k=calm_k(t); a=act.fool(t)
    if k<=0 or a is None or 'isl' in a: return
    CF=geo.camF(t); f=sil(t); h=a['h']; x,y=a['x'],a['y']-h*.44
    def m(c):
        c.saveLayer(); f(c); c.save(); c.translate(x,y); c.scale(1.,1.0); c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kDstIn,Shader=skia.GradientShader.MakeRadial(skia.Point(0,0),h*1.05,[0xffffffff,0xf4ffffff,0x90ffffff,0x00ffffff],[0.,.42,.70,1.]))); c.restore(); c.restore()
    with S.group(keep=True) as mk: S.draw2d(m,key=None,screen=True)
    with S.group(keep=True) as q: S.sprite(S.ft,0,0,w=1920,screen=True,sat=.62,contrast=.52,tint=(.50,.50,.54))
    S.layer(q,mask=mk['tex'],opacity=.86*k)
def leaf(cv,P,W0,seed=0,al=1.,glint=None):
    """a line of burnished leaf in a scored crease: P screen points, W0 widths. Dark groove, gold of uneven width, light along the upper edge, broken"""
    P=np.asarray(P,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; n=max(int(d[-1]/2.5),2); D=np.linspace(0,d[-1],n); X=np.interp(D,d,P[:,0]); Y=np.interp(D,d,P[:,1]); W_=np.interp(D,d,W0)*(.62+.62*np.array([.6*rnd(seed,int(q/23.))*(1-q/23.%1)+.6*rnd(seed,int(q/23.)+1)*(q/23.%1)+.4*rnd(seed,'b',int(q/7.)) for q in D])); tx,ty=np.gradient(X),np.gradient(Y); l=np.hypot(tx,ty)+1e-6; nx,ny=-ty/l,tx/l; s_=np.sign(ny.mean()) or 1.; nx,ny=nx*s_,ny*s_; tp=np.clip(np.minimum(D,d[-1]-D)/14.,.25,1)
    def band(a_,b_,co):
        p=skia.Path(); L=[(x+u*q*w,y+v*q*w) for x,y,u,v,w,q in zip(X,Y,nx,ny,W_,a_*tp)]+[(x+u*q*w,y+v*q*w) for x,y,u,v,w,q in list(zip(X,Y,nx,ny,W_,b_*tp))[::-1]]; p.addPoly([skia.Point(float(x),float(y)) for x,y in L],True); cv.drawPath(p,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*co)))
    o=np.ones(n); band(-.62*o,1.15*o,(.16,.10,.06,.62*al)); band(-.5*o,.5*o,(.74,.52,.17,al)); band(.12*o,.5*o,(.50,.31,.08,.75*al))
    for i in range(n-1):      # where the leaf catches the light
        b=.25+.75*rnd(seed,'g',int(D[i]/17.)); b=min(b+(0 if glint is None else 1.4*math.exp(-((D[i]/d[-1]-glint)/.07)**2)),1.5) if d[-1]>0 else b
        cv.drawLine(float(X[i]-nx[i]*W_[i]*.24*tp[i]),float(Y[i]-ny[i]*W_[i]*.24*tp[i]),float(X[i+1]-nx[i+1]*W_[i+1]*.24*tp[i+1]),float(Y[i+1]-ny[i+1]*W_[i+1]*.24*tp[i+1]),skia.Paint(AntiAlias=True,StrokeWidth=float(max(W_[i]*.34,.8)),Color4f=skia.Color4f(1.,.90,.60,float(min(b,1.)*al))))
def line(S,t):
    """as in scene 6: from the point of the Compass one thin gold line runs over the land. This time the land folds along it"""
    q=t-geo.TOUCH
    if q<-.02 or t>geo.TC+.9: return
    CF=geo.camF(t); V=geo.paper(t); n=min(max(q,0.)/.20,1.)*11.6; I=np.append(np.arange(0,n,.5),n); U=np.clip(geo.ridge(t)[:,geo.TJ]/.05,0,1) if t<geo.TC else np.ones(geo.NI); w=np.interp(I,np.arange(geo.NI),U)[:,None]; Z=np.array([geo.bil(V,float(i),float(geo.TJ)) for i in I]); x1=float(geo.X0[:,geo.TJ].mean()); T_=np.stack([geo.TP[0]+(x1-geo.TP[0])*np.minimum(I/6.,1.),np.interp(I,np.arange(geo.NI),geo.Y0[:,geo.TJ]),0*I],-1); o=T_*(1-w)+Z*w+[0,0,.03];      # ruled dead straight; where the paper rises the line becomes its edge
    P=geo.pxc(o,CF); P=P[P[:,2]>.5]
    if len(P)<2: return
    al=1-ramp(t,geo.TC+.1,geo.TC+.8); K=geo.viewc(CF)[4]
    S.draw2d(lambda cv:leaf(cv,P[:,:2],np.maximum(K*.050/P[:,2],4.),5,1.,(t*1.6)%1.6-.2),key=None,screen=True,opacity=al,emit=.08)
    if q<.55:
        h=P[-1]; tip=P[0]; S.points([tip[:2]],[max(16,60*(1-q/.35))],(1.3,.95,.42,.6*(1-q/.55)),blend='add',screen=True)
        if q<.42: S.points([h[:2]],[30 if n<11.5 else 46*(1-(q-.2)/.22)],(1.4,1.05,.5,.8),blend='add',screen=True)
def cutline(t):
    """the line of the cut on the folded paper itself: it climbs over every fold"""
    X=geo.ap(geo.body(geo.told(t)),geo.paper(t)).reshape(-1,3)[geo.TR[CUT['tri']]]; return geo.pxc((X*CUT['ba'][...,None]).sum(1),geo.camF(t))[:,:2]
def spark(cv,p,t,r=20.,seed=0):
    """where the point cuts: short burin strokes, no glow"""
    n=int(t*12); 
    for i in range(9):
        a=2*math.pi*(i+rnd(seed,n,i)*.7)/9; r0=r*.30; r1=r*(.55+.6*rnd(seed,n,i,'b')); cv.drawLine(float(p[0]+r0*math.cos(a)),float(p[1]+r0*math.sin(a)),float(p[0]+r1*math.cos(a)),float(p[1]+r1*math.sin(a)),skia.Paint(AntiAlias=True,StrokeWidth=1.2,StrokeCap=skia.Paint.kRound_Cap,Color4f=skia.Color4f(.98,.72,.30,.95)))
def ring(S,t):
    """the second line of his Compass: he only wanted to hold on. From the point down to the cut, then both ways round, over the folds"""
    if not act.RING-.02<=t<act.TEAR: return
    a=act.fool(t); M=S.fool.solve(a['x'],a['y'],a['h'],a['pose'],rot=a['rot'],jitter=.6,seed=3,t=t); tip=np.array(S.fool.point(M,'h_compass',10,1165)); g=ramp(t,act.RING-.02,act.RING+.07); P=cutline(t); i0=int(np.argmin(np.abs(P[:,0]-tip[0]-6))); N=len(P); q=ramp(t,act.RING+.07,act.TEAR-.05); i1=max(int(i0*(1-q)),0); i2=min(int(i0+(N-1-i0)*q)+2,N); fr=CUT['free']
    def f(cv):
        leaf(cv,np.linspace(tip,tip+(P[i0]-tip)*max(g,.08),6),np.full(6,4.6),3)
        if g>=1:
            k=i1
            while k<i2:
                m=k
                while m<i2 and fr[m]: m+=1
                if m-k>3: leaf(cv,P[k:m],np.full(m-k,5.2),11,1.,q)
                k=m+1
            if q<1: spark(cv,P[i1],t,9,1); spark(cv,P[i2-1],t,9,2)
        else: spark(cv,tip+(P[i0]-tip)*g,t,12,3)
    S.draw2d(f,key=None,screen=True,emit=.10)
def chips(S,t):
    """the tear throws a few crumbs of paper"""
    u=t-act.TEAR
    if not 0<=u<.75: return
    P=cutline(T0); st=step(t)-act.TEAR+.06
    def f(cv):
        for i in range(11):
            p=P[int(rnd('c',i)*(len(P)-1))]; vx=(p[0]-115)*1.5+90*(rnd('x',i)-.5); vy=-60-150*rnd('y',i); x=p[0]+vx*st; y=p[1]+vy*st+420*st*st; r=2.+2.4*rnd('r',i); w=6.28*rnd('w',i)+st*14; co=[(.80,.68,.48),(.50,.52,.28),(.66,.46,.30),(.72,.62,.44)][i%4]; q=skia.Path(); q.addPoly([skia.Point(float(x+r*e*math.cos(w+b)),float(y+r*e*.7*math.sin(w+b))) for b,e in ((0,1.2),(1.7,.8),(3.0,1.1),(4.6,.7))],True); cv.drawPath(q,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*co,float(1-ramp(u,.5,.75)))))
    S.draw2d(f,key=None,screen=True)
def sil(t):
    CF=geo.camF(t); X=geo.ap(geo.body(geo.told(t)),geo.paper(t).reshape(-1,3)); q=geo.pxc(X,CF)[geo.TR]; q=q[q[...,2].min(1)>.3]
    def f(cv):
        pa=skia.Paint(AntiAlias=True,Color=0xffffffff,Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=1.2)
        for k in q: p=skia.Path(); p.addPoly([skia.Point(float(x),float(y)) for x,y in k[:,:2]],True); cv.drawPath(p,pa)
    return f
def rest(t):
    """the outline of the ball without the piece that was cut out"""
    CF=geo.camF(t); X=geo.ap(geo.body(geo.told(t)),geo.paper(t)).reshape(-1,3); q=geo.pxc(X,CF); lm=float(geo.ss(t,16.3,17.1))*(CUT['s'].max()+.01); v=CUT['s']; o=[]
    for tr in geo.TR:
        if q[tr,2].min()<.3: continue
        e=[]
        for a,b in ((0,1),(1,2),(2,0)):
            A,B=tr[a],tr[b]
            if v[A]<=lm: e.append(q[A,:2])
            if (v[A]<=lm)!=(v[B]<=lm): k=(lm-v[A])/(v[B]-v[A]); e.append(q[A,:2]*(1-k)+q[B,:2]*k)
        if len(e)>2: o.append(e)
    def f(c):
        pa=skia.Paint(AntiAlias=True,Color=0xffffffff,Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=1.)
        for e in o: p=skia.Path(); p.addPoly([skia.Point(float(x),float(y)) for x,y in e],True); c.drawPath(p,pa)
    return f
def marotte(S,t):
    """it has climbed after him and comes too late: alone on top of the finished ball, it looks up at him. He does not look back"""
    s=step(t)
    if not 15.75<=s<17.25: return
    cx,cy,*_=act.cut(t); up=pick(s,[(0,-.60),(15.875,-.25),(16.,.10),(16.125,0.),(16.875,-.0),(17.,-.35),(17.125,-.95)]); h=345.; up=up*.62-.40; x=cx-70; y=act.cut(t)[4]-up*h; al=1.      # the stick stands in a fold, the head is what matters
    po=pick(s,[(0,dict(head=-10,stick=6)),(16.,dict(head=8,stick=-6,crest=16)),(16.125,dict(head=16,stick=6,crest=-14,earL=12,earR=-10)),(16.5,dict(head=20,stick=8,crest=-20)),(16.75,dict(head=2,stick=4,crest=20,earL=-14,earR=14))]); fa=pick(s,[(0,'curious'),(16.125,'wonder'),(16.5,'worry'),(16.75,'sad')])
    with S.group(keep=True) as g: S.mar.draw(x,y,h,t=t,pose=add(po,dangle(t,.8)),face=fa,swap={'eyes':'up'} if 16.125<=s<16.75 else {},flip=True,seed=8,jitter=.5,shadow=.3,shadow_off=(1.5,2.5),shadow_blur=2,tint=(1.08,1.04,.96))
    if up<-.01 or y>cy: 
        with S.group(keep=True) as m: S.draw2d(rest(t),key=None,screen=True)
        S.layer(g,mask=m['tex'],invert=True)
    else: S.layer(g)
def lens(t):
    """the page comes nearer while he is alone up there; close for the cut; it draws back as the cap lifts"""
    ss=lambda a,b:float(geo.ss(t,a,b)); w=.20*ss(10.8,12.6)*(1-ss(14.95,16.)); u=ss(13.8,14.5)*(1-ss(15.06,15.66)); return 1+w+.42*u,150*w-195*u,100*w+205*u
def draw(S,t):
    if wish.on(t): return near(S,t)
    z,x,y=lens(t)
    if z>1.0005:
        with S.group(keep=True) as G: paint(S,t)
        S.layer_sprite(G,x,y,w=1920*z,screen=True)
    else: paint(S,t)
    S.post.update(sharpen=.10+.5*max(z-1.2,0))
def near(S,t):
    """the close shot before the fold (wish.py) over a frame of shot B"""
    a=np.ascontiguousarray(np.asarray(Image.open(frame(S,int(round(wish.platet(t)*24)))).convert('RGBA')))
    if S.ft is None: S.ft=S.tex(a,key='s15frame')
    else: S.ft.write(a.tobytes()); S.ft.build_mipmaps()
    wish.wish(S,t,S.ft); S.post.update(bloom=.12,vig=.36,paper=.13,grain=.02,sat=1.0,contrast=1.03,sharpen=.22,vcol=(.34,.36,.40))
def paint(S,t):
    n=min(int(round(t*24)),431); n=min(n,359) if t<act.TEAR else max(n,360); im=Image.open(frame(S,n)).convert('RGBA'); im=im if im.size==(1920,1080) else im.resize((1920,1080),Image.BICUBIC); a=np.ascontiguousarray(np.asarray(im)); tb=geo.told(t)
    if S.ft is None: S.ft=S.tex(a,key='s15frame')
    else: S.ft.write(a.tobytes()); S.ft.build_mipmaps()
    S.camera(); S.sprite(S.ft,0,0,w=1920,screen=True); CF=geo.camF(min(t,1.99)); m=geo.pxc(geo.MOON,CF); mp=(float(m[0]),float(m[1]),float(geo.viewc(CF)[4]*geo.MR/np.linalg.norm(geo.MOON-CF[0])))
    e=ramp(t,.05,1.25)
    if e<1: S.shader(SKY14,dict(mp=mp,T14=21.+t),opacity=1-e)
    CM=geo.camF(t); m=geo.pxc(geo.MOON,CM); mp=(float(m[0]),float(m[1]),float(geo.viewc(CM)[4]*geo.MR/np.linalg.norm(geo.MOON-CM[0]))); dm=1.
    if m[2]>0 and abs(mp[0])<960+mp[2] and abs(mp[1])<540+mp[2]:
        x,y=int(mp[0]+960),int(mp[1]+540); q=a[max(y-14,0):max(y+14,1),max(x-14,0):max(x+14,1),:3]
        if t>3 and q.size: dm=float(np.clip(q.mean()/238.,0,1))      # night takes it with the rest
        if dm>.03: S.shader(MOON,dict(mp=mp,dm=dm),opacity=1. if t>1.2 else 1.)
    calm(S,t); line(S,t); ring(S,t)
    if t>=act.TEAR: marotte(S,t)
    fool(S,t); chips(S,t)
    d=ramp(tb,15.2,18.9) if t>=geo.TC else 0.
    mix=lambda a,b:a+(b-a)*e; w0=(.42,.30,.22); w1=(.34,.36,.40)      # from the finish of scene 14 to ours
    S.post.update(bloom=mix(.30,.12),vig=.30+.1*d,paper=mix(.30,.13),grain=.02,sat=1.0,contrast=mix(1.,1.03),sharpen=.10,vcol=tuple(mix(a,b) for a,b in zip(w0,w1)))
