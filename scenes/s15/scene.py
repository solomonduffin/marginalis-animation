"""s15 THE FOLDED LAND. The land is made in Blender (world.py; the paper is solved in sim.py; the film clock is in geo.py); the Fool is a paper puppet put into it here (act.py says what he does), with his shadow on the ground and the folds in front of him."""
from kit import *
import numpy as np, os, sys, glob, json, math, skia
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0,os.path.join(R,'scenes/s15'))
import importlib,geo,act; importlib.reload(geo); importlib.reload(act)
DUR=18.0; DIRS=[os.path.join(R,'out/frames3d/s15_d2'),os.path.join(R,'out/frames3d/s15_d2_look')]
MOON='''uniform vec3 mp; vec4 image(vec2 p){ p=(p-vec2(mp.x,-mp.y)/540.)*300./mp.z; float R=.55556,r=length(p),a=1.5/540.; if(r>R+.02) return vec4(0.); vec3 n=vec3(p/R,sqrt(max(0.,1.-dot(p,p)/R/R))); float l=dot(n,normalize(vec3(-.62,.42,.66)))*.5+.5; vec3 c=mix(vec3(.62,.64,.63),vec3(.93,.90,.82),smoothstep(.30,.36,l)*.5+smoothstep(.52,.56,l)*.5);
 float lat=n.y*.92+n.x*.18; float w=smoothstep(.62,.10,l); float h=abs(fract(asin(clamp(lat,-1.,1.))*46.)-.5)*2.; c*=1.-.42*w*smoothstep(1.-w*.75,1.-w*.75+.22,h)*smoothstep(1.,.96,r/R); c*=1.-.035*step(.5,fbm(p*5.+3.))*smoothstep(.3,.6,l); c=mix(c,vec3(.20,.24,.28),smoothstep(R-3.*a,R-1.2*a,r)*.85); return vec4(c,smoothstep(R+a*.7,R-a*.7,r)); }'''      # the inked moon of scene 14, which turns into ours in the first second
SKY14='''uniform vec3 mp; uniform float T14; vec4 image(vec2 p){ float r=length(p); float y=p.y+.05*sin(p.x*1.3+T14*.05); vec2 q=vec2(p.x*.55,y*1.9)+vec2(T14*.006,0.); float f=fbm(q*1.5+fbm(q*2.1+3.)*1.1); float g=y*.5+.5+(f-.5)*.42-.07*exp(-3.*max(r-.37037,0.));
 vec3 b=mix(vec3(.80,.80,.74),vec3(.60,.67,.69),smoothstep(.05,.42,g)); b=mix(b,vec3(.42,.51,.57),smoothstep(.42,.75,g)); b=mix(b,vec3(.33,.42,.50),smoothstep(.75,1.1,g)); return vec4(b,smoothstep(mp.z/540.-.004,mp.z/540.,length(p-vec2(mp.x,-mp.y)/540.))); }'''      # the last sky of scene 14 (scenes/s14/sky.glsl, ecl=1): it dissolves into ours, round the moon, while the lens opens
SUN=np.array([.811,.507,-.292])       # the way the light travels in world.py
def setup(S):
    S.have=[{int(os.path.basename(p)[:5]):p for p in glob.glob(d+'/?????.png')} for d in DIRS]; S.ft=None; S.fool=Puppet(S,'assets/cut/fool/motley'); S.island=S.tex('assets/cut/s15/last_scrap.png')
def frame(S,n):
    H=S.have[0]; return H[n] if n in H else H[min(H,key=lambda q:(abs(q-n),q))]
def shadow(S,g,a,CF):
    """the Fool's own long shadow: every point of the cut-out is carried along the light to the ground he stands on"""
    c,r,u,f,F=geo.viewc(CF); w=a['world']; n=a['up']; k=c-w; k[2]=0; k/=np.linalg.norm(k); X=np.linspace(a['x']-a['h']*.75,a['x']+a['h']*.75,25); Y=np.linspace(a['y']-a['h']*1.2,a['y']+a['h']*.03,33); gx,gy=np.meshgrid(X,Y)
    d=f[None,None]+gx[...,None]/F*r-gy[...,None]/F*u; q=((w-c)@k)/(d@k); P=c+d*q[...,None]; h=(P-w)@n; Q=P+SUN*(h/max(-(SUN@n),.12))[...,None]; e=Q-c; z=e@f
    if z.min()<.4: return
    S.mesh(g['tex'],np.stack([F*(e@r)/z,-F*(e@u)/z],-1),uv=np.stack([(gx+960)/1920,1-(gy+540)/1080],-1),tint=(.02,.03,.05),opacity=a.get('sh',.62))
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
def fool(S,t):
    a=act.fool(t)
    if a is None: return
    CF=geo.camF(t); s=step(t); A=a['shot']!='C'; mask=None; h=a['h']; d=ramp(geo.told(t),15.2,18.9); a['z']=a['depth']
    if not A:
        fn=before(S,a,t,CF)
        if fn:
            with S.group(keep=True) as mk: S.draw2d(fn,key=None,screen=True)
            mask=mk['tex']
    k=(1.-.10*d)*a.get('dim',1.)
    if 'isl' in a:      # the scrap comes out from between the folds: those nearer to us stay in front of it
        with S.group(keep=True) as sc: scrap(S,a,t,k)
        S.layer(sc,**(dict(mask=mask,invert=True) if mask is not None else {}))
    with S.group(keep=True) as g: S.fool.draw(a['x'],a['y'],h,t=t,pose=a['pose'],face=a['face'],swap=a['swap'],show=a['show'],rot=a['rot'],seed=3,jitter=.6,shadow=.30,shadow_off=(1.5,2.5),shadow_blur=max(2.,h*.010),sat=.90,contrast=1.02,tint=(k*.97,k*.95,k*.90))
    on=0. if 'isl' in a else 1. if A else 1-ramp(geo.told(t),11.6,12.6)
    if on>0:
        a['sh']=.62*on
        if A: shadow(S,g,a,CF)
        else:
            with S.group(keep=True) as lm: S.draw2d(land(t,CF),key=None,screen=True)
            with S.group(keep=True) as sg: shadow(S,g,a,CF)
            S.layer(sg,mask=lm['tex'])
    S.layer(g,**(dict(mask=mask,invert=True) if mask is not None else {}))
def line(S,t):
    """as in scene 6: from the point of the Compass one thin gold line runs over the land. This time the land folds along it"""
    q=t-geo.TOUCH
    if q<-.02 or t>geo.TC+.9: return
    CF=geo.camF(t); V=geo.paper(t); M=geo.body(geo.told(t)); n=min(max(q,0.)/.20,1.)*11.6; I=np.append(np.arange(0,n,.5),n); U=np.clip(geo.ridge(t)[:,geo.TJ]/.05,0,1) if t<geo.TC else np.ones(geo.NI); w=np.interp(I,np.arange(geo.NI),U)[:,None]; Z=np.array([geo.bil(V,float(i),float(geo.TJ)) for i in I]); x1=float(geo.X0[:,geo.TJ].mean()); T_=np.stack([geo.TP[0]+(x1-geo.TP[0])*np.minimum(I/6.,1.),np.interp(I,np.arange(geo.NI),geo.Y0[:,geo.TJ]),0*I],-1); o=T_*(1-w)+Z*w+[0,0,.03];      # ruled dead straight; where the paper rises the line becomes its edge
    P=geo.pxc(o,CF); P=P[P[:,2]>.5]
    if len(P)<2: P=np.repeat(P,2,0)
    al=1-ramp(t,geo.TC+.1,geo.TC+.8); tip=P[0]; K=viewscale=geo.viewc(CF)[4]
    def f(cv):
        for (x0,y0,z0),(x1,y1,z1) in zip(P,P[1:]):
            for wd,co in ((.075,(1.,.55,.12,.20)),(.022,(1.,.70,.24,1.))): cv.drawLine(float(x0),float(y0),float(x1),float(y1),skia.Paint(AntiAlias=True,StrokeWidth=max(1.6 if wd<.05 else 5.,K*wd/((z0+z1)/2)),StrokeCap=skia.Paint.kRound_Cap,Color=skia.Color4f(*co).toColor()))
    S.draw2d(f,key=None,screen=True,opacity=al,emit=.35)
    if q<.8:
        h=P[-1]; S.points([tip[:2]],[max(26,120*(1-q/.35))],(1.4,1.0,.42,.75*(1-q/.8)),blend='add',screen=True)
        if q<.45: S.points([h[:2]],[46 if n<11.5 else 90*(1-(q-.2)/.25)],(1.5,1.1,.5,.9),blend='add',screen=True)
def scrap(S,a,t,k):
    """the last piece, which does not go into the ball: the same one on which he comes into scene 16"""
    S.sprite(S.island,a['x'],a['y'],w=a['h']*1.0,rot=a['rot']*1.1,anchor=(.60,.455),tint=(k*.86,k*.82,k*.76),sat=.74,opacity=a.get('isl',1.))
def draw(S,t):
    n=min(int(round(t*24)),431); im=Image.open(frame(S,n)).convert('RGBA'); im=im if im.size==(1920,1080) else im.resize((1920,1080),Image.BICUBIC); a=np.ascontiguousarray(np.asarray(im)); tb=geo.told(t)
    if S.ft is None: S.ft=S.tex(a,key='s15frame')
    else: S.ft.write(a.tobytes()); S.ft.build_mipmaps()
    S.camera(); S.sprite(S.ft,0,0,w=1920,screen=True); CF=geo.camF(min(t,1.99)); m=geo.pxc(geo.MOON,CF); mp=(float(m[0]),float(m[1]),float(geo.viewc(CF)[4]*geo.MR/np.linalg.norm(geo.MOON-CF[0])))
    e=ramp(t,.05,1.25)
    if e<1: S.shader(SKY14,dict(mp=mp,T14=21.+t),opacity=1-e)
    o=1-ramp(t,.15,1.05)
    if o>0: S.shader(MOON,dict(mp=mp),opacity=o)
    line(S,t); fool(S,t)
    d=ramp(tb,15.2,18.9) if t>=geo.TC else 0.
    mix=lambda a,b:a+(b-a)*e; w0=(.42,.30,.22); w1=(.34,.36,.40)      # from the finish of scene 14 to ours
    S.post.update(bloom=mix(.30,.12),vig=.30+.1*d,paper=mix(.30,.13),grain=.02,sat=1.0,contrast=mix(1.,1.03),sharpen=.10,vcol=tuple(mix(a,b) for a,b in zip(w0,w1)))
