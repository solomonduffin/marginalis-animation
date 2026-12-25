"""s15 THE FOLDED LAND. The land is made in Blender (world.py; the paper is solved in sim.py; the film clock is in geo.py); the Fool is a paper puppet put into it here (act.py says what he does), with his shadow on the ground and the folds in front of him."""
from kit import *
from kit.hands import fists
import numpy as np, os, sys, glob, json, math, skia
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0,os.path.join(R,'scenes/s15'))
import importlib,cv2,geo,act,act2; importlib.reload(geo); importlib.reload(act); importlib.reload(act2); from act2 import *; from kit.tear import crack; from hands15 import fingers; cv2.setNumThreads(4)
CUT={k:v for k,v in np.load(os.path.join(R,'scenes/s15/lid.npz')).items()}; T0=359/24.      # lid.py: the line of the cut in paper coordinates; the frame before the tear, from which the cap is cut
DIRS=[os.path.join(R,'out/frames3d/s15_rk'),os.path.join(R,'out/frames3d/s15_nk'),os.path.join(R,'out/frames3d/s15_few'),os.path.join(R,'out/frames3d/s15_ink2'),os.path.join(R,'out/frames3d/s15_ink'),os.path.join(R,'out/frames3d/s15_d2')]      # ink.py: the 3D frames gone over with the pen; the bare ones where one is missing
MOON='''uniform vec3 mp; uniform float dm; vec4 image(vec2 p){ p=(p-vec2(mp.x,-mp.y)/540.)*300./mp.z; float R=.55556,r=length(p),a=1.5/540.*300./mp.z; if(r>R+.02) return vec4(0.); vec3 n=vec3(p/R,sqrt(max(0.,1.-dot(p,p)/R/R))); float l=dot(n,normalize(vec3(-.62,.42,.66)))*.5+.5; vec3 c=mix(vec3(.62,.64,.63),vec3(.93,.90,.82),smoothstep(.30,.36,l)*.5+smoothstep(.52,.56,l)*.5);
 float lat=n.y*.92+n.x*.18; float w=smoothstep(.62,.10,l); float lv=clamp(log2(300./mp.z)*.86,0.,3.),l0=floor(lv),f0=46.*exp2(-l0),as=asin(clamp(lat,-1.,1.)); float h=mix(abs(fract(as*f0)-.5),abs(fract(as*f0*.5)-.5),smoothstep(.25,.75,lv-l0))*2.; c*=1.-.42*w*smoothstep(1.-w*.75,1.-w*.75+.22,h)*smoothstep(1.,.96,r/R); c*=1.-.035*step(.5,fbm(p*5.+3.))*smoothstep(.3,.6,l); c=mix(c,vec3(.20,.24,.28),smoothstep(R-3.*a,R-1.2*a,r)*.85); return vec4(c*dm,smoothstep(R+a*.7,R-a*.7,r)); }'''      # the inked moon of scene 14; it stays ours to the end: the same outline, the hatching always the same width on the page
SKY14='''uniform vec3 mp; uniform float T14; vec4 image(vec2 p){ float r=length(p); float y=p.y+.05*sin(p.x*1.3+T14*.05); vec2 q=vec2(p.x*.55,y*1.9)+vec2(T14*.006,0.); float f=fbm(q*1.5+fbm(q*2.1+3.)*1.1); float g=y*.5+.5+(f-.5)*.42-.07*exp(-3.*max(r-.37037,0.));
 vec3 b=mix(vec3(.80,.80,.74),vec3(.60,.67,.69),smoothstep(.05,.42,g)); b=mix(b,vec3(.42,.51,.57),smoothstep(.42,.75,g)); b=mix(b,vec3(.33,.42,.50),smoothstep(.75,1.1,g)); return vec4(b,smoothstep(mp.z/540.-.004,mp.z/540.,length(p-vec2(mp.x,-mp.y)/540.))); }'''      # the last sky of scene 14 (scenes/s14/sky.glsl, ecl=1): it dissolves into ours, round the moon, while the lens opens
SUN=np.array([.811,.507,-.292])       # the way the light travels in world.py
def setup(S):
    S.have=[{int(os.path.basename(p)[:5]):p for p in glob.glob(d+'/?????.png')+glob.glob(d+'/?????.jpg')} for d in DIRS]; S.ft=None; S.fool=fingers(S,fists(S,Puppet(S,'assets/cut/fool/motley'))); S.lid=S.tex('assets/cut/s15/lid.png'); S.under=S.tex('assets/cut/s15/lid_under.png'); S.mar=Puppet(S,'assets/cut/fool/marotte'); S.near=near_rig(S); S.folk={n:Puppet(S,'assets/cut/cast/'+n) for n in('vil_green','vil_orange','vil_yellow')}; S.home=None; S.top=S.tex('assets/cut/s15/tower_top.png')
    for n in('legA','legB','joint'): S.tex(f'assets/cut/fool/compass/{n}.png')
    for n in('chunk0','stone0','stone1','stone2'): S.tex(f'assets/cut/s14/{n}.png')
def frame(S,n):
    for H in S.have:
        if n in H: return H[n]
    H=S.have[-1]; return H[min(H,key=lambda q:(abs(q-n),q))]
def shadow(S,g,a,CF):
    """the Fool's own long shadow: every point of the cut-out is carried along the light to the ground he stands on"""
    g['tex'].build_mipmaps()      # a layer used before keeps old small sizes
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
    b=act2.fool(LOOSE-.01); i0=act2.isle(LOOSE); e=1-ramp(t,LOOSE,LOOSE+.5); s=a['h']/act.TOP; x=a['x']+(b['x']-i0[0])*e; y=a['y']+(b['y']-i0[1])*e; w=math.radians(a['irot']); c,q=s*math.cos(w),s*math.sin(w); M=np.array([[c,-q,x-c*b['x']+q*b['y']],[q,c,y-q*b['x']-c*b['y']],[0,0,1.]])
    st=ramp(step(t),LOOSE+.375,LOOSE+.75); g=0.; return M,dict(x=x-20*s*g,y=y-4*s*g,h=b['h']*s,rot=b['rot']*(1-st)+a['irot']*(.8+.2*(1-st))),s
def edge(cv,M,t):
    """the torn lower edge of the cap: the thickness of the paper, and what is left of the gold"""
    P=CUT['pts']@M[:2,:2].T+M[:2,2]; fr=CUT['free']; k=0; N=len(P); z=lens(t)[0]
    while k<N:
        m=k
        while m<N and fr[m]: m+=1
        if m-k>3:
            p=skia.Path(); p.addPoly([skia.Point(float(x),float(y)) for x,y in P[k:m:2]],False)
            for w,dy,co in ((3.6,1.6,(.13,.08,.05,.8)),(2.6,.4,(.80,.68,.48,1.))): cv.save(); cv.translate(0,dy); cv.drawPath(p,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kRound_Join,Color4f=skia.Color4f(*co))); cv.restore()
            pass
        k=m+1
def under(S,t,M):
    """its folds spring out below it, like a paper lantern; first there is only the dark edge"""
    q=keys(t,[(0,.10),(LOOSE+.25,.12),(LOOSE+.55,1.10),(LOOSE+.70,.94),(LOOSE+.85,1.)]); p0,p1=np.array([-6.,-150.]),np.array([236.,-138.]); d=p1-p0; n=np.array([-d[1],d[0]]); L=math.hypot(*d); H=L*549/1404*q; X,Y=np.meshgrid(np.linspace(0,1,9),np.linspace(0,1,9)); P=p0+X[...,None]*d+Y[...,None]*n/L*H; P=np.stack([M[0,0]*P[...,0]+M[0,1]*P[...,1]+M[0,2],M[1,0]*P[...,0]+M[1,1]*P[...,1]+M[1,2]],-1); k=.40+.52*min(max(q,0),1); S.mesh(S.under,P,shade=(.62+.38*np.minimum(Y*3,1))*k)
    # the shadow of the cap on the ball while it is near
    return
def foolC(S,t):
    a=act2.fool(t); o=old(t)
    CF=geo.camF(o); s=step(t); A=False; mask=None; h=a['h']; d=ramp(geo.told(o),15.2,18.9); a['z']=a['depth']
    # round 1: he sits ON the ridge with both legs over the slope in front of him; nothing cuts him off, and no shadow of his is torn over the folds
    k=(1.-.10*d)*a.get('dim',1.)*(1+.09*calm_k(t))
    k=min(k*1.04,1.+.09*calm_k(t))
    if 'isl' in a:      # he stays exactly where he was: the same castle, the same two men, the same folds, cut loose
        k=1.; M,b,q=lidpose(t,a); a.update(b); sh=1-ramp(t,LOOSE+.35,LOOSE+.85)
        if sh>0:      # its shadow lies in the hole it leaves
            Q=M.copy(); Q[:2,2]+=(16,26-.0*q)
            with S.group(keep=True) as lm: S.draw2d(sil(o),key=None,screen=True)
            with S.group(keep=True) as sg: S.sprite_m(S.lid,Q@np.array([[1,0,-100.],[0,1,-480.],[0,0,1]]),tint=(.02,.02,.03))
            S.layer(sg,mask=lm['tex'],opacity=.62*sh*ramp(t,LOOSE,LOOSE+.08))
        under(S,t,M)
        S.mesh(S.lid,quad(M,-100,-480,480,480),screen=False,tint=(1.03,1.02,1.))
        S.draw2d(lambda cv:edge(cv,M,t),key=None,screen=True)
    S.fool.parts['palmL']['scale']=.42*(1.45 if step(t)>=T_REACH+.125 else 1.)      # the hand he stretches out to her is the largest thing about him
    with S.group(keep=True) as g: S.fool.draw(a['x'],a['y'],h,t=t,flip=a.get('flip',False),pose=a['pose'],face=a['face'],swap=a['swap'],show=a['show'],rot=a['rot'],seed=3,jitter=.6,shadow=.30,shadow_off=(1.5,2.5),shadow_blur=max(2.,h*.010),sat=.90,contrast=1.02,tint=(k*.97,k*.95,k*.90))
    on=0.
    if 'isl' not in a: contact(S,a['x']+.02*h,a['y']+.02*h,h*.17,h*.035,.55)
    if on>0:
        a['sh']=(.62 if A else .40)*on
        if A: shadow(S,g,a,CF)
        else:
            with S.group(keep=True) as lm: S.draw2d(land(o,CF),key=None,screen=True)
            with S.group(keep=True) as sg: pshadow(S,g,a,CF,o)
            S.layer(sg,mask=lm['tex'],opacity=a['sh']*.7*(1-ramp(o,10.6,11.4)))      # lying down he has no long shadow
    S.layer(g,**(dict(mask=mask,invert=True) if mask is not None else {}))
def calm_k(t): return 1-ramp(t,TC+1.625,TC+2.225)      # while the folds carry him the folds behind him are a little quieter (no dark edge round him any more); on the top he sits against the sky
def calm(S,t):
    """the folds behind him lie in quiet shade, so that his blue and ochre stand before them; only the paper, soft towards the outside, never the sky"""
    k=calm_k(t); a=act2.fool(t)
    if k<=0 or 'isl' in a: return
    CF=geo.camF(old(t)); f=sil(old(t)); h=a['h']; x,y=a['x'],a['y']-h*.44
    def m(c):
        c.saveLayer(); f(c); c.save(); c.translate(x,y); c.scale(1.,1.0); c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kDstIn,Shader=skia.GradientShader.MakeRadial(skia.Point(0,0),h*1.05,[0xffffffff,0xf4ffffff,0x90ffffff,0x00ffffff],[0.,.42,.70,1.]))); c.restore(); c.restore()
    with S.group(keep=True) as mk: S.draw2d(m,key=None,screen=True)
    with S.group(keep=True) as q: S.sprite(S.ft,0,0,w=1920,screen=True,sat=.62,contrast=.52,tint=(.50,.50,.54))
    S.layer(q,mask=mk['tex'],opacity=.42*k)
def leaf(cv,P,W0,seed=0,al=1.,glint=None):
    """a line of burnished leaf in a scored crease: P screen points, W0 widths. Dark groove, gold of uneven width, light along the upper edge, broken"""
    P=np.asarray(P,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; n=max(int(d[-1]/2.5),2); D=np.linspace(0,d[-1],n); X=np.interp(D,d,P[:,0]); Y=np.interp(D,d,P[:,1]); W_=np.interp(D,d,W0)*(.62+.62*np.array([.6*rnd(seed,int(q/23.))*(1-q/23.%1)+.6*rnd(seed,int(q/23.)+1)*(q/23.%1)+.4*rnd(seed,'b',int(q/7.)) for q in D])); tx,ty=np.gradient(X),np.gradient(Y); l=np.hypot(tx,ty)+1e-6; nx,ny=-ty/l,tx/l; s_=np.sign(ny.mean()) or 1.; nx,ny=nx*s_,ny*s_; tp=np.clip(np.minimum(D,d[-1]-D)/14.,.25,1)
    def band(a_,b_,co):
        p=skia.Path(); L=[(x+u*q*w,y+v*q*w) for x,y,u,v,w,q in zip(X,Y,nx,ny,W_,a_*tp)]+[(x+u*q*w,y+v*q*w) for x,y,u,v,w,q in list(zip(X,Y,nx,ny,W_,b_*tp))[::-1]]; p.addPoly([skia.Point(float(x),float(y)) for x,y in L],True); cv.drawPath(p,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*co)))
    o=np.ones(n); band(-.62*o,1.15*o,(.16,.10,.06,.62*al)); band(-.5*o,.5*o,(.74,.52,.17,al)); band(.12*o,.5*o,(.50,.31,.08,.75*al))
    for i in range(n-1):      # where the leaf catches the light
        b=.25+.75*rnd(seed,'g',int(D[i]/17.)); b=min(b+(0 if glint is None else 1.4*math.exp(-((D[i]/d[-1]-glint)/.07)**2)),1.5) if d[-1]>0 else b
        cv.drawLine(float(X[i]-nx[i]*W_[i]*.24*tp[i]),float(Y[i]-ny[i]*W_[i]*.24*tp[i]),float(X[i+1]-nx[i+1]*W_[i+1]*.24*tp[i+1]),float(Y[i+1]-ny[i+1]*W_[i+1]*.24*tp[i+1]),skia.Paint(AntiAlias=True,StrokeWidth=float(max(W_[i]*.34,.8)),Color4f=skia.Color4f(1.,.90,.60,float(min(b,1.)*al))))
def cutline(t):
    """the line of the cut on the folded paper itself: it climbs over every fold"""
    X=geo.ap(geo.body(geo.told(t)),geo.paper(t)).reshape(-1,3)[geo.TR[CUT['tri']]]; return geo.pxc((X*CUT['ba'][...,None]).sum(1),geo.camF(t))[:,:2]
def spark(cv,p,t,r=20.,seed=0):
    """where the point cuts: short burin strokes, no glow"""
    n=int(t*12); 
    for i in range(9):
        a=2*math.pi*(i+rnd(seed,n,i)*.7)/9; r0=r*.30; r1=r*(.55+.6*rnd(seed,n,i,'b')); cv.drawLine(float(p[0]+r0*math.cos(a)),float(p[1]+r0*math.sin(a)),float(p[0]+r1*math.cos(a)),float(p[1]+r1*math.sin(a)),skia.Paint(AntiAlias=True,StrokeWidth=1.2,StrokeCap=skia.Paint.kRound_Cap,Color4f=skia.Color4f(.98,.72,.30,.95)))
def chips(S,t):
    """the tear throws a few crumbs of paper"""
    u=t-LOOSE
    if not 0<=u<.75: return
    P=cutline(old(LOOSE-.01)); st=step(t)-LOOSE+.06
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

# ---------------------------------------------------------------- the 3D frames on the new clock
def cam_K(c): p,r,u,f,F=geo.viewc(c); return p,np.stack([r,-u,f]),np.array([[F,0,960.],[0,F,540.],[0,0,1.]])
def homog(c0,c1,n=None,d0=0.):
    """the picture of camera c0 seen by camera c1: far things (n None), or a plane n.x=d0"""
    p0,R0,K0=cam_K(c0); p1,R1,K1=cam_K(c1); T=np.eye(3) if n is None else np.eye(3)+np.outer(p0-p1,n)/(d0-n@p0); return K1@R1@T@R0.T@np.linalg.inv(K0)
def pic(S,n): im=Image.open(frame(S,n)).convert('RGB'); im=im if im.size==(1920,1080) else im.resize((1920,1080),Image.BICUBIC); return np.asarray(im)
def put(S,a):
    a=np.ascontiguousarray(np.dstack([a,np.full(a.shape[:2],255,np.uint8)]))
    if S.ft is None: S.ft=S.tex(a,key='s15frame')
    else: S.ft.write(a.tobytes()); S.ft.build_mipmaps()
wp=lambda a,H:cv2.warpPerspective(a,H,(1920,1080),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def plate(S,t):
    """the land at its own time, the camera at the time of the film: far things turn, the ground slides as a plane"""
    if t<TP:
        o=old(t); n=int(round(o*24)); a=pic(S,n); c0,c1=geo.camF(n/24.),geo.camA(camt(t))
        if abs(n/24.-camt(t))<1e-6: return a
        A=wp(a,homog(c0,c1)); G=wp(a,homog(c0,c1,np.array([0,0,1.]),0.)); p,r,u,f,F=geo.viewc(c1); hy=int(540+F*f[2]/math.hypot(f[0],f[1]))
        if hy<1080: A=A.copy(); A[max(hy,0):]=G[max(hy,0):]
        return A
    o=old(t); lo=o<15.; n=min(int(round(o*24)),431); n=min(n,359) if t<LOOSE else max(n,360); a=pic(S,n)
    if abs(n/24.-o)<1e-4: return bare(a,o)
    c0,c1=geo.camF(n/24.),geo.camF(o); f=geo.viewc(c1)[3]; m=geo.ap(geo.body(geo.told(o)),geo.BC); return bare(wp(a,homog(c0,c1,f,float(f@m))),o)
def bare(a,o):
    """at the end nothing is left round the ball: the last grey of the moon and the hanging stones goes into the dark"""
    k=float(geo.ss(o,16.75,17.5))
    if k<=0: return a
    q=geo.pxc(geo.ap(geo.body(geo.told(o)),geo.paper(o).reshape(-1,3)),geo.camF(o)); m=np.zeros(a.shape[:2],np.uint8)
    for t_ in geo.TR:
        if q[t_,2].min()>.3: cv2.fillConvexPoly(m,np.round((q[t_,:2]+[960,540])*16).astype(np.int32),255,cv2.LINE_AA,4)
    m=cv2.GaussianBlur(cv2.dilate(m,np.ones((7,7),np.uint8)),(0,0),1.5)[...,None]/255.; c=np.median(a[:60,:60].reshape(-1,3),0); return (a*(1-(1-m)*k)+c*(1-m)*k).clip(0,255).astype(np.uint8)
def moon(S,a,c,t,o):
    m=geo.pxc(geo.MOON,c); mp=(float(m[0]),float(m[1]),float(geo.viewc(c)[4]*geo.MR/np.linalg.norm(geo.MOON-c[0]))); dm=1.
    if m[2]>0 and abs(mp[0])<960+mp[2] and abs(mp[1])<540+mp[2]:
        x,y=int(mp[0]+960),int(mp[1]+540); q=a[max(y-14,0):max(y+14,1),max(x-14,0):max(x+14,1),:3]
        if o>3 and q.size: dm=float(np.clip(q.mean()/238.,0,1))*(1-float(geo.ss(o,15.6,16.6)))      # night takes it with the rest, to nothing
        if dm>.03: S.shader(MOON,dict(mp=mp,dm=dm))
    return mp
def finish(S,e=1.,d=0.):
    mix=lambda a,b:a+(b-a)*e; w0=(.42,.30,.22); w1=(.34,.36,.40); S.post.update(bloom=mix(.30,.12),vig=.30+.1*d,paper=mix(.30,.13),grain=.02,sat=1.0,contrast=mix(1.,1.03),sharpen=.10,vcol=tuple(mix(a,b) for a,b in zip(w0,w1)))
def contact(S,x,y,w,h,a=.5): S.draw2d(lambda c:c.drawOval(skia.Rect(x-w,y-h,x+w,y+h),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(0,0,0,a*.92),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,max(h*.5,1.)))),key=None)
# ---------------------------------------------------------------- A: the empty plain, and home
STONES=[('stone0',2.0,-22.9,.42,10),('chunk0',-2.9,-22.3,1.15,-24),('stone2',-1.5,-23.3,.42,0),('stone1',.95,-23.7,.46,30)]      # picture, place, height in the world, turn
TOP_=(3.55,-22.0,3.3)      # the top of his tower with the battlements and the great dial: where it lies, its height
ZA,XA,YA=1.42,1178.,650.       # the page comes nearer: how much, and which point of the picture is then in the middle
def shotA(S,t):
    T=ta(t); e=ramp(T,.05,1.25); a=plate(S,t); put(S,a); CF=geo.camA(camt(t)); e2=float(geo.ss(T,.9,2.5)); z=1+(ZA-1)*e2; S.camera()      # a little nearer and to the right: the turned frame ends 57 px before the right edge
    with S.group(keep=True) as G:
        S.sprite(S.ft,0,0,w=1920); C0=geo.camF(min(T,1.99)); m=geo.pxc(geo.MOON,C0); mp=(float(m[0]),float(m[1]),float(geo.viewc(C0)[4]*geo.MR/np.linalg.norm(geo.MOON-C0[0])))
        if e<1: S.shader(SKY14,dict(mp=mp,T14=21.+T),opacity=1-e)
        moon(S,a,CF,T,0.)
        if T>=.75:
            F=geo.viewc(CF)[4]; q=geo.pxc(geo.FOOL,CF); up=np.array([0,0,1.]); b=beats(t,BA,seed=3); h=F*geo.FH/q[2]*1.06; A=dict(x=float(q[0]),y=float(q[1]),h=h,world=geo.FOOL,up=up)
            def stone(n,x,y,hh,ro):
                p=geo.pxc(np.array([x,y,0.]),CF); k=F/p[2]; s=geo.pxc(np.array([x,y,0.])+np.array([.811,.507,0])*hh*1.5,CF); S.draw2d(lambda c:c.drawLine(float(p[0]),float(p[1]-hh*k*.10),float(s[0]),float(s[1]),skia.Paint(AntiAlias=True,StrokeWidth=hh*k*.30,StrokeCap=skia.Paint.kRound_Cap,Color4f=skia.Color4f(.02,.03,.05,.62))),key=None)
                S.sprite(f'assets/cut/s14/{n}.png',float(p[0]),float(p[1])+hh*k*.08,h=hh*k,rot=ro,anchor=(.5,1),tint=(1.16,1.12,1.04),sat=.7,contrast=.72,bright=1.05)
            wt=np.array([TOP_[0],TOP_[1],0.]); pt_=geo.pxc(wt,CF); ht=F*TOP_[2]/pt_[2]
            with S.group(keep=True) as tg: S.sprite(S.top,float(pt_[0]),float(pt_[1])+.05*ht,h=ht,anchor=(.5,1),tint=(1.12,1.08,1.0),sat=.78,contrast=.80)
            shadow(S,tg,dict(x=float(pt_[0]),y=float(pt_[1]),h=ht*1.6,world=wt,up=up,sh=.55),CF)
            for r in STONES:
                if r[2]>-22.6: stone(*r)
            with S.group(keep=True) as g: S.fool.draw(A['x'],A['y'],h,t=t,pose=scaled(b['pose'],h),face=b['face'],swap=b['swap'],show=b['show'] or C,seed=3,jitter=.5,sat=.90,contrast=1.02,shadow=.30,shadow_off=(1.5,2.5),shadow_blur=2,tint=(.93,.91,.86))
            shadow(S,g,A,CF); S.layer(tg); S.layer(g)
            for r in STONES:
                if r[2]<=-22.6: stone(*r)
    S.layer_sprite(G,(960-XA)*z*e2,(540-YA)*z*e2,w=1920*z); finish(S,e)
# ---------------------------------------------------------------- H: his face over the little valley. HOME
HRX=1.7                                 # the still of N1 is rendered so much larger for this shot
HX,HY,HH=905.,600.,3750.                # the middle of the close view in the picture of N1
FOLK=[('vil_yellow',(1040,655),1.9,(1,-.25),2),('vil_green',(742,756),2.2,(-1,.12),1),('vil_orange',(822,660),2.05,(-1.,-.2),4)]      # who, where the feet stand in the picture of N1, height in the world, where he steps back to, seed
def ground(CF,x,y):
    """the place on the flat land under a point of the picture"""
    p,r,u,f,F=geo.viewc(CF); d=f+(x-960)/F*r-(y-540)/F*u; return p+d*(-p[2]/d[2])
def folk(S,t,CF,mode,k=0,pic=None,V=None):
    """the people of the valley are puppets: they see him and lift their arms (home) | they look at the crack and start back, all together | they stand afraid. pic: turns a point of the picture into the place on the screen (close view)"""
    p=step(t); N0=geo.camN(100.); L=[]
    for n,xy,h,bk,sd in FOLK:
        g=ground(N0,*xy); P=S.folk[n]; up=P.rig['up']; q=1. if mode=='afraid' else 0. if mode=='home' else min(max(round((p-T_FOLK)*8)+1,0),4)/4.
        sc=1. if not k else geo.stands(k,g[0],g[1])
        if sc is None: continue
        h=h*sc
        if mode=='home':
            u=min(max(round((p-GREET)*8)+1,0),3)/3. if t<T1 else 1.; pose={j:v*u for j,v in up.items()}; w=[0,9,-9,9,-9,0][min(max(round((p-GREET-.5)*8)//2+1,0),5)] if u>=1 else 0; pose.update({j:pose[j]+w for j in up if 'arm' in j}); pose.update(head=-4*u,torso=2*u); face='happy' if u>0 else 'calm'; hop=.04*(0<u<1)
            if k: u=0.; pose={j:0. for j in up}; face='calm'; hop=0.
        else:
            u=1-min(q*2,1.); pose={j:v*u for j,v in up.items()}; pose.update(torso=-9*q,head=6*q); hop=[0,.05,0,.05,0][int(q*4)] if q<1 else 0.; face='scared' if q>0 else 'happy'
            if q>0 and 'armR' in P.parts and n!='vil_orange': pose.update(armL=-62*q,foreL=-58*q)      # the arm comes up before him
        g=g+np.array([bk[0],bk[1]*1.8,0.])*.85*q; b=geo.pxc(g,CF); z=0.
        if V is not None: i=float(np.interp(g[1],geo.Y0[:,0],np.arange(geo.NI))); j=float(np.interp(g[0],geo.X0[0],np.arange(geo.NJ))); v=geo.bil(V,i,j); b=geo.pxc(v,CF); z=v[2]
        L.append((float(b[2]),n,b,h,pose,face,sd,g,z,hop))
    for d,n,b,h,pose,face,sd,g,z,hop in sorted(L,key=lambda a:-a[0]):
        H=geo.viewc(CF)[4]*h/d; x,y=float(b[0]),float(b[1]); K=1.
        if pic is not None: (x,y),K=pic(x,y)
        fx=dict(sat=.92,contrast=.98,tint=(.93,.89,.82),shadow=.28,shadow_off=(2*K,3*K),shadow_blur=3*K)
        with S.group(keep=True) as gg: S.folk[n].draw(x,y-hop*H*K,H*K,t=t,pose=pose,face=face,seed=sd,jitter=.4,**fx)
        if pic is None and z<.02: shadow(S,gg,dict(x=x,y=y,h=H,world=np.array([g[0],g[1],0.]),up=np.array([0,0,1.]),sh=.5),CF)
        elif pic is not None:      # the long shadow, on the enlarged picture
            e=pic(*geo.pxc(g+np.array([.811,.507,0])*h*1.55,CF)[:2])[0]; S.draw2d(lambda c,x=x,y=y,e=e,w=H*K*.17:c.drawPath(wedge(x,y,e,w),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.02,.03,.05,.5))),key=None)
        contact(S,x,y,H*K*.16,H*K*.022,.45); S.layer(gg)
def wedge(x,y,e,w):
    """a long shadow, narrow at the feet and at the end"""
    d=np.array([e[0]-x,e[1]-y]); n=np.array([-d[1],d[0]])/(np.hypot(*d)+1e-6); p=skia.Path(); P=[(0,.28),(.18,.34),(.5,.52),(.8,.36),(.93,.30),(1.,.10)]; L=[np.array([x,y])+d*u+n*w*v*.5 for u,v in P]+[np.array([x,y])+d*u-n*w*v*.5 for u,v in P[::-1]]; p.addPoly([skia.Point(float(a),float(b)) for a,b in L],True); return p
def home(S):
    """the background of the close view: the same land as in the next shot, rendered larger; where the pen went over the small picture its lines are taken from there"""
    if S.home is not None: return S.home
    up=lambda a:cv2.resize(a,(3264,1836),interpolation=cv2.INTER_LANCZOS4); ink=pic(S,2400); big=os.path.exists(os.path.join(R,'out/frames3d/s15_r1/hr/t100.00.png')); raw=pic_('out/frames3d/s15_r1/02400.png') if big else ink; hr=pic_('out/frames3d/s15_r1/hr/t100.00.png',(3264,1836)) if big else up(ink)
    m=np.abs(ink.astype(np.float32)-raw.astype(np.float32)).max(-1); m=np.clip((cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8)),(0,0),1.6)-9)/14,0,1); m=up(m)[...,None]; a=hr.astype(np.float32); a=a*(1-m)+up(ink).astype(np.float32)*m; d=a-cv2.GaussianBlur(a,(0,0),2.4); a=a+d*.55
    n=np.random.default_rng(5).normal(0,1,a.shape[:2]).astype(np.float32); n=cv2.GaussianBlur(n,(0,0),.9); a=a*(1+n[...,None]*.045); x0,y0=int(HX*HRX-985),int(HY*HRX-555); a=a[max(y0,0):max(y0,0)+1110,x0:x0+1970].clip(0,255).astype(np.uint8); S.home=S.tex(np.ascontiguousarray(np.dstack([a,np.full(a.shape[:2],255,np.uint8)])),key='s15home'); return S.home
def pic_(p,size=(1920,1080)): im=Image.open(os.path.join(R,p)).convert('RGB'); im=im if im.size==size else im.resize(size,Image.BICUBIC); return np.asarray(im)
def near_rig(S): return fingers(S,fists(S,Puppet(S,'assets/cut/fool/motley')))
def shotH(S,t):
    q=(t-TH)/(T1-TH); z=1+.02*q; S.camera(); S.sprite(home(S),0,0,w=1970*z,screen=True); CF=geo.camN(100.); K=HRX*z; folk(S,t,CF,'home',pic=lambda x,y:((((x+960)-HX)*K,((y+540)-HY)*K),K))
    B=[dict(t=TH,pose=dict(torso=-8,head=6,armL=8,foreLo=10,armR=-26,foreR=20,earL=4,earR=-3),face='happy',swap=dict(eyes='left'),mv=3),dict(t=T_LAUGH,pose=dict(torso=-8,head=10,armL=30,foreLo=118,armR=-26,foreR=20,earL=4,earR=-3),face='happy',mv=4,fs=2)]
    b=beats(t,B,seed=3); P=S.near; x,y=P.point(P.solve(0,0,HH,pose=dict(torso=-8),rot=-6,jitter=0),'head',573,900)
    P.draw(480-x,-70-y,HH,t=t,pose=b['pose'],rot=-6,jitter=.35,seed=3,face=b['face'],swap=b['swap'],show=('crown','openL'),hide=['crest','tasA','handR','foreR'],shadow=.55,shadow_blur=46,shadow_off=(-30,34),tint=(.97,.93,.87))
    S.post.update(bloom=.12,vig=.36,paper=.13,grain=.02,sat=1.0,contrast=1.03,sharpen=.16,vcol=(.34,.36,.40))
# ---------------------------------------------------------------- N: the crack
HI,HJ=np.linspace(1.42,2.72,7),np.linspace(15.92,15.22,7)      # where the hole lies in the land: rows and columns of the paper
HI2,HJ2=np.linspace(1.30,2.45,7),np.linspace(14.90,14.24,7)      # the second one, beside the fold: on the strip of field that then rises first
def hole(S,CF,t,V,op=1.,run=1.,at=None,seed=4):
    """the hole of the film, small, in the middle of the valley: kit/tear.py, short and wide, laid on the ground. The heart of its light lies up and to the left in both shots, so it is violet in both"""
    M=np.array([geo.bil(V,float(i),float(j)) for i,j in zip(*(at or (HI,HJ)))]); q=geo.pxc(M,CF); w=.27*np.array([.45,.85,1.,1.05,.95,.75,.4])*geo.viewc(CF)[4]/q[:,2]; r=float(w.max())*3.8; c=q[3,:2]+[-.80*r,-.50*r]
    crack(S,q[:,:2],t,open=op,run=run,width=np.maximum(w,3.),amb=(.96,.93,.88),seed=seed,jag=.14,r=r,center=c)
def flapmask(k):
    """the outline of the lifted flap in the picture: what lies behind it is not seen"""
    CF=geo.camN(100+geo.K2/24.); E=[[geo.pxc(p,CF)[:2] for p in geo.edgeF(k,float(i))] for i in np.arange(0,4.51,.5)]
    G=[[geo.pxc(geo.edgeF(k,float(i))[0]+[d,0,0],CF)[:2] for d in (0.,1.6)] for i in np.arange(0,4.51,.5)]      # nothing of the hole shows on the far side of the crease
    def f(cv):
        pa=skia.Paint(AntiAlias=True,Color=0xffffffff,Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=2.)
        for a,b in zip(E,E[1:]):
            for m in (0,1): p=skia.Path(); p.addPoly([skia.Point(float(x),float(y)) for x,y in (a[m],a[m+1],b[m+1],b[m])],True); cv.drawPath(p,pa)
        for a,b in zip(G,G[1:]): p=skia.Path(); p.addPoly([skia.Point(float(x),float(y)) for x,y in (a[0],a[1],b[1],b[0])],True); cv.drawPath(p,pa)
        for a in E[:1]: p=skia.Path(); p.addPoly([skia.Point(float(x),float(y)) for x,y in a],True); cv.drawPath(p,pa)
    return f
def shotN1(S,t):
    S.fool.parts['palmL']['scale']=.42
    p=step(t); CF=geo.camN(100.); a=pic(S,2400); put(S,a); S.camera(); S.sprite(S.ft,0,0,w=1920); moon(S,a,CF,5.,5.)
    if p>=HOLE: n=int(round((p-HOLE)*8)); hole(S,CF,t,geo.FV[0],[.30,.66,1.10,1.][min(n,3)],[.55,.85,1.,1.][min(n,3)])
    folk(S,t,CF,'start')
    w=geo.bil(geo.paperN(0),*geo.MAN); q=geo.pxc(w,CF); h=geo.viewc(CF)[4]*geo.FH/q[2]; b=beats(t,B1,seed=3); A=dict(x=float(q[0]),y=float(q[1]),h=h,world=w,up=np.array([0,0,1.])); pose=scaled(b['pose'],h)
    if b['i']>0:      # his hand goes to his mouth
        SO=lambda e:S.fool.solve(A['x'],A['y'],h,{**pose,**e},jitter=0,seed=3,t=t); M=SO({}); m=np.array(S.fool.point(M,'head',318,901)); a0=np.array(S.fool.point(M,'foreLo',200,640)); u=[.45,.9,1.][min(int(round((p-T_WORRY)*8)),2)]; pose.update(ik(S.fool,SO,a0*(1-u)+(m+[.004*h,.040*h])*u,'L',-1))
    with S.group(keep=True) as g: S.fool.draw(A['x'],A['y'],h,t=t,pose=pose,face=b['face'],swap=b['swap'],show=CO,seed=3,jitter=.5,sat=.92,contrast=1.02,shadow=.30,shadow_off=(2,3),shadow_blur=4,tint=(.95,.93,.88))
    shadow(S,g,A,CF); M=S.fool.solve(A['x'],A['y'],h,pose,jitter=0,seed=3,t=t)
    for n in('shinL','shinR'): w_,h_=S.tex(os.path.join(S.fool.dir,S.fool.parts[n]['img'])).size; X,Y=S.fool.point(M,n,w_*.5,h_*.96); contact(S,X-.01*h,max(Y,A['y']-.02*h)+2,h*.055,h*.010)      # one under each foot, where the foot is
    S.layer(g); finish(S)
def legs(S,ap_,pl,pr,fx):
    """the Compass between his fist and two points on the ground"""
    d='assets/cut/fool/compass/'
    for n,pv,tp,to in (('legB',(78,-52),(943,2454),pr),('legA',(871,52),(16,2575),pl)):
        v=np.array(tp,float)-pv; u=np.asarray(to,float)-ap_; s=float(np.hypot(*u)/np.hypot(*v)); r=math.atan2(u[1],u[0])-math.atan2(v[1],v[0]); c,q=s*math.cos(r),s*math.sin(r); S.sprite_m(d+n+'.png',np.array([[c,-q,ap_[0]-c*pv[0]+q*pv[1]],[q,c,ap_[1]-q*pv[0]-c*pv[1]],[0,0,1.]]),**fx)
    v=(np.asarray(pl)+pr)/2-ap_; s=float(np.hypot(*(np.asarray(pl)-ap_))/2664.); r=math.atan2(v[1],v[0])-math.pi/2; c,q=s*math.cos(r),s*math.sin(r); S.sprite_m(d+'joint.png',np.array([[c,-q,ap_[0]-c*144+q*129],[q,c,ap_[1]-q*144-c*129],[0,0,1.]]),**fx)
TH0,THS=48.,(74.,100.,126.,152.,178.,202.)      # the sweep of the arc, in degrees on the ground
def sweep(p): return TH0 if p<DRAW else THS[min(int(round((p-DRAW)*8)),5)]
def onarc(a,r=None): r=geo.RAD if r is None else r; a=math.radians(a); return geo.ARC+[r*math.cos(a),r*math.sin(a),0]
def held(chest,h):
    f=np.asarray(chest,float); L=.335*h; ax,hf=math.radians(14),math.radians(7); return (f,*(f+L*np.array([-math.sin(ax+q*hf),math.cos(ax+q*hf)]) for q in(1,-1)))
mixp=lambda A,B,u:tuple(np.asarray(a)*(1-u)+np.asarray(b)*u for a,b in zip(A,B))
def toolsP(p,CF,h,chest):
    """P: hinge, the point that stands, the point that draws"""
    H_=held(chest,h); a=geo.pxc(geo.ARC,CF)[:2]; b=geo.pxc(onarc(sweep(p)),CF)[:2]; on=(a+[0,-.275*h]+(b-a)*.07,a,b); up=lambda A,z:tuple(np.asarray(e)-[0,z] for e in A)
    if p<SET-.125: return H_
    if p<DRAW: return [mixp(H_,up(on,.10*h),.6),up(on,.045*h),on][min(int(round((p-(SET-.125))*8)),2)]
    if p<T_HAPPY-.125: return on
    return mixp(up(on,.09*h),H_,min(.35+int(round((p-(T_HAPPY-.125))*8))*.33,1.))
def nearer(t):
    """N2: close to the hole and his face; when the folds run on, the page goes back"""
    u=1-float(geo.ss(t,RUN1,BURST+.5)); z=1+.13*u; return z,-(960*(z-1)-2*u),-(540*(z-1)-1.5*u)      # the lower edge of the picture stays the lower edge of the frame
FAR,OUT=(120.,-10.),(-.012,.03)      # how far the shoulder goes in (pixels of the torso) and the fist out (parts of his height) when he bends down
def man(S,t,CF,B,T_of,right=None,V=None,k=6,holes=()):
    """on his knees, large: the Compass in his left fist all the time, the right hand open"""
    p=step(t); w=geo.bil(geo.paperN(geo.K2),*geo.MAN); q=geo.pxc(w,CF); h=geo.viewc(CF)[4]*geo.FH/q[2]; x,y=float(q[0]),float(q[1]); b=beats(t,B,seed=3); pose=scaled(b['pose'],h); P=S.fool; up=B is B2 and p>=BURST
    if up:      # the fold springs up under him and takes him with it
        r=geo.pxc(geo.bil(V,1.0,19.),CF); u=[.45,.85,1.][min(int(round((p-BURST)*8)),2)]; x,y=x+(float(r[0])+.02*h-x)*u,y+(float(r[1])-y)*u
    lean=0. if right is None or up else min(max((-pose['torso']-24)/6.,0.),1.)      # N2, bent forward: his far shoulder lies under the chest, not on its edge, and the arm hangs out from behind it
    far=lambda q:{**q,'armL':(q.get('armL',0.),FAR[0]*lean,FAR[1]*lean)} if lean else q
    SO=lambda e:P.solve(x,y,h,far({**pose,**e}),rot=0,jitter=0,seed=3,t=t); pt=lambda part,a,b_:np.array(P.point(SO({}),part,a,b_))
    if up: f=pt('handL',*P.parts['handL']['pivot']); L=.335*h; T_=(f,*(f+L*np.array([-math.sin(v),math.cos(v)]) for v in(math.radians(150),math.radians(112))))
    else:
        chest=pt('head',*P.parts['head']['pivot'])+[(-.085+OUT[0]*lean)*h,(.135+OUT[1]*lean)*h]; T_=T_of(p,CF,h,chest); pose.update(ik(P,SO,T_[0],'Lc',1)); rest_=T_[0]*.86+(T_[1]+T_[2])*.07+[.035*h,.02*h]; g_=None if right is None else right(p); pose.update(ikR(P,SO,rest_ if g_ is None else rest_*(1-g_[1])+g_[0]*g_[1]))
    pose=far(pose); arm=('armL','foreL') if lean>.3 else ()
    A=dict(x=x,y=y,h=h,world=w,up=np.array([0,0,1.])); fx=dict(sat=.92,contrast=1.02,tint=(.95,.93,.88)); kw=dict(t=t,pose=pose,face=b['face'],swap=b['swap'],show=('crown','openR'),seed=3,jitter=.5,**fx); lay=dict(tint=(.98,.95,.88),shadow=.4,shadow_off=(3,5),shadow_blur=6)
    for e in holes(p,T_) if holes else (): S.draw2d(lambda c,e=e:c.drawOval(skia.Rect(float(e[0])-9,float(e[1])-4,float(e[0])+9,float(e[1])+5),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.05,.03,.04,.85))),key=None)
    with S.group(keep=True) as g:
        if arm: P.draw(x,y,h,hide=[n for n in P.parts if n not in arm],shadow=.3,shadow_off=(3,5),shadow_blur=7,**kw)
        P.draw(x,y,h,hide=('handL',)+arm,shadow=.32,shadow_off=(3,5),shadow_blur=7,**kw); legs(S,*T_,lay); P.draw(x,y,h,hide=[n for n in P.parts if n!='handL'],shadow=.3,shadow_off=(2,3),shadow_blur=4,**kw)
        if not up: P.draw(x,y,h,hide=[n for n in P.parts if n not in('foreRo','palmR')],shadow=.3,shadow_off=(2,3),shadow_blur=4,**kw)      # the open hand lies on it
    if k==geo.KE or k<=geo.K2 or 31<=k<=46: shadow(S,g,A,CF)
    if not up: contact(S,x-.02*h,y+.012*h,h*.17,h*.02)
    S.layer(g)
def arcline(S,CF,a0,a1,al=1.):
    """the arc on the ground: bone-white, like the line of light of the old valley"""
    P=np.array([geo.pxc(onarc(a),CF) for a in np.linspace(a0,a1,max(int(abs(a1-a0)/4),2))]); F=geo.viewc(CF)[4]
    def f(cv):
        for i,k,co in [(i,1.45,(.10,.08,.07,.6)) for i in range(len(P)-1)]+[(i,1.,(1.,.96,.84,1.)) for i in range(len(P)-1)]:
            w=max(F*.04/P[i,2],2.5); dy=w*.4*(k>1); cv.drawLine(float(P[i,0]),float(P[i,1]+dy),float(P[i+1,0]),float(P[i+1,1]+dy),skia.Paint(AntiAlias=True,StrokeWidth=float(w*k),StrokeCap=skia.Paint.kRound_Cap,Color4f=skia.Color4f(*co[:3],1.) if k==1. else skia.Color4f(*co[:3],.6)))
    S.draw2d(f,key=None,opacity=al,emit=.25)
def shotP(S,t):
    """he kneels in the foreground, draws one arc, and the valley stands up out of the ground: he has made it"""
    p=step(t); k=landP(p); CF=geo.camN(100+geo.K2/24.); a=pic(S,2400+k); put(S,a); S.camera(); S.sprite(S.ft,0,0,w=1920); moon(S,a,CF,5.,5.)
    if DRAW<=p<RUNS: arcline(S,CF,TH0,sweep(p))
    if k!=geo.KE: folk(S,t,CF,'home',k=k if k!=geo.K2 else 40)
    man(S,t,CF,BP,toolsP,k=k,holes=lambda p,T:(T[1],) if SET+.125<=p<T_HAPPY-.125 else ()); finish(S)
def shotN2(S,t):
    z,X_,Y_=nearer(t); S.camera()
    with S.group(keep=True) as G: paintN2(S,t)
    S.layer_sprite(G,X_,Y_,w=1920*z); finish(S); S.post.update(sharpen=.10+.35*(z-1))
def paintN2(S,t):
    """he takes hold of the land beside the hole and folds it over, once: gone. Then the folds run on by themselves"""
    p=step(t); k=land2(p); CF=geo.camN(100+geo.K2/24.); a=pic(S,2400+k); put(S,a); S.camera(); S.sprite(S.ft,0,0,w=1920); moon(S,a,CF,5.,5.); V=geo.paperN(k)
    if p<GONE:
        hole(S,CF,t,V)
        if k in (43,44,45):      # the flap comes over it
            with S.group(keep=True) as g: S.sprite(S.ft,0,0,w=1920)
            with S.group(keep=True) as m: S.draw2d(flapmask(k),key=None)
            S.layer(g,mask=m['tex'])
    if HOLE2<=p<BURST:      # it is open again, beside his fold; the strip it lies in rises and squeezes it shut
        n=int(round((p-HOLE2)*8)); u={47:.86,48:.5,49:.26}.get(k,[.34,.72,1.08,1.][min(n,3)]); hole(S,CF,t,V,u,[.55,.85,1.,1.][min(n,3)],(HI2,HJ2),9)
    folk(S,t,CF,'afraid',V=V)
    def right(p):
        if p<GRIP or p>=T_GLAD: return None
        e=geo.edgeF(min(k,46),{43:1.6,44:1.05}.get(k,.9)) if k>=geo.KF0 else geo.edgeF(41,.9); T=geo.pxc(e[1],CF)[:2]+({43:[-14.,24.],44:[-34.,14.]}.get(k,[0.,0.]))      # upright, its front corner is behind him: he holds it where one sees the edge, his fingers over it
        if k<geo.KF0: T=geo.pxc(geo.bil(V,.9,17.),CF)[:2]
        return T,min((p-GRIP)*8+1,3)/3.
    man(S,t,CF,B2,lambda p,CF,h,chest:held(chest,h),right=right,V=V,k=k)
def ikR(P,SO,T):
    """the open right hand (openR)"""
    q=SO(dict(armR=0.,foreRo=0.)); s=np.array(P.point(q,'armR',*P.parts['armR']['pivot'])); e=np.array(P.point(q,'foreRo',220,70)); h=np.array(P.point(q,'foreRo',220,640)); a,b=e-s,h-e; la,lb=np.hypot(*a),np.hypot(*b); D=min(max(np.hypot(*(T-s)),abs(la-lb)+2),la+lb-1); an=lambda v:math.atan2(v[1],v[0]); ph=math.acos(max(-1,min(1,(D*D-la*la-lb*lb)/(2*la*lb)))); be=ph-(an(b)-an(a)); c,z=math.cos(be),math.sin(be); r=a+np.array([c*b[0]-z*b[1],z*b[0]+c*b[1]]); w=lambda x:(math.degrees(x)+180)%360-180; return dict(armR=w(an(T-s)-an(r)),foreRo=w(be))
# ---------------------------------------------------------------- C, D: the great folding; the cap; the goodbye
def lens(t):
    """the page comes nearer while he is carried up; near for the moment the cap breaks off; then she and he in one picture; at the end the ball alone"""
    s=lambda a,b:float(geo.ss(t,a,b))
    K=[np.array([1.62,-150.,235.]),np.array([1.98,-435.,479.]),np.array([1.,0,0])]; u=s(TC+.6,LOOSE-1.05); a0=s(LOOSE-1.35,LOOSE-.35); a=s(LOOSE+.375,LOOSE+1.5); b=s(GO,GO+1.25); c=1-s(TC+.2,TC+1.425); v=(np.array([1+.16*u,-20*u,30*u])*(1-c)+np.array([1.55,-528.,-297.])*c)*(1-a0)+K[0]*a0; v=v*(1-a)+K[1]*a; v=v*(1-b)+K[2]*b; return tuple(v)
def tearline(S,t):
    """the cap breaks loose: a dark crack runs over the folds from both sides, with crumbs"""
    if not LOOSE-.625<=step(t)<LOOSE: return
    o=old(t); P=cutline(o); N=len(P); g=min((step(t)-(LOOSE-.625)+.125)/.5,1.); i0=N//2; i1,i2=int(i0*(1-g)),int(i0+(N-1-i0)*g); fr=CUT['free']
    def f(cv):
        for w,dy,co in ((5.5,1.4,(.82,.72,.54,1.)),(3.2,0,(.07,.04,.05,1.))):
            k=i1
            while k<i2:
                m=k
                while m<i2 and fr[m]: m+=1
                if m-k>3: p=skia.Path(); p.addPoly([skia.Point(float(x),float(y+dy+1.5*(rnd('tl',int(x/7))-.5))) for x,y in P[k:m]],False); cv.drawPath(p,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kRound_Join,Color4f=skia.Color4f(*co)))
                k=m+1
    S.draw2d(f,key=None)
def marotte(S,t):
    """she has climbed after him and comes too late: on top of the ball, large enough to see her face; she looks after him"""
    s=step(t)
    if not MAR<=s<GO+.5: return
    o=old(t); c=geo.pxc(geo.ap(geo.body(geo.told(o)),geo.BC),geo.camF(o)); F=geo.viewc(geo.camF(o))[4]; r=geo.SOLR*F/c[2]; up=pick(s,[(0,.60),(MAR+.125,.74),(MAR+.25,.90),(MAR+.375,1.05),(MAR+.5,1.),(GO,.90),(GO+.125,.76),(GO+.25,.62),(GO+.375,.48)]); H=720.; hd=236.; x=float(c[0])-r*.40; y=float(c[1])-r*1.02+(1-up)*hd*1.3; lean=0 if s<T_SEES-.125 else 13      # she comes up, sees him, leans after him
    with S.group(keep=True) as g: M=S.mar.solve(0,0,H,flip=True); q=S.mar.point(M,'head',*S.mar.parts['head']['pivot']); S.mar.draw(x-q[0],y-q[1],H,t=t,pose=add(dict(head=-5-lean,crest=-10-lean*.5),dangle(t,.5)),face='sad',swap={'eyes':'left'},flip=True,seed=8,jitter=.4,shadow=.3,shadow_off=(1.5,2.5),shadow_blur=2,tint=(1.0,.96,.88))
    with S.group(keep=True) as m: S.draw2d(rest(o),key=None)
    S.layer(g,mask=m['tex'],invert=True)
def shotC(S,t):
    z,x,y=lens(t)
    if z>1.0005:
        with S.group(keep=True) as G: paintC(S,t)
        S.camera(); S.layer_sprite(G,x,y,w=1920*z)
    else: paintC(S,t)
    o=old(t); finish(S,1.,ramp(geo.told(o),15.2,18.9)); S.post.update(sharpen=.10+.5*max(z-1.2,0))
def paintC(S,t):
    o=old(t); a=plate(S,t); put(S,a); S.camera(); S.sprite(S.ft,0,0,w=1920); moon(S,a,geo.camF(o),5.,o); calm(S,t); tearline(S,t)
    if t>=LOOSE: marotte(S,t)
    foolC(S,t); chips(S,t)

def draw(S,t):
    shotA(S,t) if t<TP else shotP(S,t) if t<TH else shotH(S,t) if t<T1 else shotN1(S,t) if t<T2 else shotN2(S,t) if t<TC else shotC(S,t)
