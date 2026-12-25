"""s25: the hellmouth (cut by s10/bake_hell.py; here its jaws close by bending, because two stiff curves cannot), and the light: dusk, then the red of its throat."""
from base import *
CLOCK={}
GY,MX,MS=446.,566.,.80              # the ground it lies on; the hinge; its scale
def openq(p):
    """1 shut, 0 wide open"""
    c=CLOCK; O,N,CH=c['OPEN'],c['SNAP'],c['CHEW']; NC=2; q=pick(p,[(0,1.),(O,.93),(O+.125,.82),(O+.25,.66),(O+.375,.48),(O+.5,.30),(O+.625,.14),(O+.75,.03),(O+.875,-.03),(O+1.,0.)])
    if O+1.<p<N: q=.018*math.sin(p*3.1)
    W=c['SWALLOW']
    if W<=p<N: q=pick(p,[(W,.62),(W+.125,1.06),(W+.25,1.),(W+.5,.965),(W+.625,1.),(c['BACK'],0.)])      # it shuts on the tree and the caps and swallows; out of sight it opens again
    if p>=N: q=pick(p,[(N,.62),(N+.125,1.05),(N+.25,1.)]+[(CH+.25*i+.125*j,(.86,1.03)[j]) for i in range(NC) for j in(0,1)]+[(c['SPIT']-.125,1.05),(c['SPIT'],.80),(c['SPIT']+.125,.97),(c['SPIT']+.25,1.)])
    return q
def drop(p):
    L=CLOCK['LAND']; return -1010+820*clamp((p-L+.17)/.128)**1.2 if L-.17<=p<L else pick(p,[(0,-1900),(L,16),(L+.125,-22),(L+.25,6),(L+.375,0)])
def fire(t):
    """how much red light there is"""
    q=openq(step(t)) if t>=CLOCK['OPEN'] else 1.; s=openq(t) if 0 else q; k=lerp(1.,.55 if t>CLOCK['SNAP'] else 0.,clamp(q)**1.3) if t>=CLOCK['OPEN'] else 0.; return k*(1+.05*math.sin(t*9)+.035*math.sin(t*23))
def darkness(t):
    """he blows out the light: it flickers twice and is gone"""
    D=CLOCK['DARK']; return keys(t,[(D-.06,0.),(D+.04,.45),(D+.10,.25),(D+.2,.7),(D+.27,.55),(D+.42,1.)]) if t<D+.5 else 1.
GR='''
uniform sampler2D g; uniform vec2 L; uniform float k,dk,rim,hy,fl,rw,au,amb,im,own,rx;
float A(vec2 v){ return texture(g,v).a; }
vec4 image(vec2 p){ vec2 q=vec2(p.x*540.,-p.y*540.); vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5; vec4 c=texture(g,v); if(c.a<.004) return vec4(0.); vec3 a=c.rgb/c.a; float l=dot(a,vec3(.32,.52,.16)); vec2 d=L-q; float D=length(d); vec2 e=d/(D+1e-3);
 float f=k*exp(-D/980.); f*=mix(1.,.40,step(q.y,hy)); f*=mix(1.,smoothstep(hy-10.,hy+420.,q.y)*.75+.45,fl);
 vec3 du=mix(a,vec3(l),.22)*vec3(.52,.40,.74)*1.12*amb+vec3(.016,.004,.034); vec3 ni=mix(a,vec3(l),.5)*vec3(.085,.035,.085)+vec3(.010,.002,.012); vec3 b=mix(du,ni,dk);
 b*=1.-.42*min(1.,f*1.2)*(1.-dk); vec3 re=(mix(a,vec3(l),.50-.36*own)*mix(vec3(1.42,.40,.17),vec3(1.55,.80,.50),own)+vec3(.05,.004,.0)*l)*f*(1.-.45*im); 
 if(au>0.) re+=a*vec3(1.1,.62,.22)*l*au*k*.9;
 vec3 o=b+re;
 if(rim>0.){ vec2 n=vec2(e.x,-e.y)/vec2(1920.,1080.); float s=0.; if(q.x<rx) for(int i=1;i<=6;i++) s+=1.-A(v+n*float(i)/6.*rw*2.2); s/=6.; float w=0.; for(int i=1;i<=5;i++) w+=1.-A(v-n*float(i)/5.*rw*3.2); w/=5.; o*=1.-.40*w*min(1.,.4+k); o+=vec3(1.35,.44,.10)*smoothstep(.10,.85,s)*rim*k*exp(-D/1300.)*(.55+.7*l); }
 return vec4(o,c.a); }'''
def grade(S,g,L,k,dk,rim=0.,hy=-2000.,floor=0.,rw=6.,au=0.,amb=1.,im=0.,own=0.,rx=1e5):
    if S.cpu: S.layer(g,tint=(.75,.62,.85) if dk<.5 else (.35,.2,.25)); return
    S.shader(GR,dict(g=g['tex'],L=(float(L[0]),float(L[1])),k=float(k),dk=float(dk),rim=float(rim),hy=float(hy),fl=float(floor),rw=float(rw),au=float(au),amb=float(amb),im=float(im),own=float(own),rx=float(rx)))
SH='uniform sampler2D g; uniform vec2 off; uniform float lo,k; vec4 image(vec2 p){ vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5-vec2(off.x/1920.,-off.y/1080.); return vec4(.02,.0,.05,k*clamp(textureLod(g,v,lo).a,0.,1.)); }'
def figs(S,t,fn,off=(13,16),drop=.38,edge=.9,gold=0.,amb=1.,rw=6.,L=None,k=None,dk=None,inmouth=False,floor=False,own=.45):
    """figures in the light of this scene: dusk and the red edge on the side of the fire"""
    with S.group(keep=True) as g: fn()
    if drop>0 and not S.cpu: g['tex'].build_mipmaps(); z=S.cam[3]; S.shader(SH,dict(g=g['tex'],off=(-off[0]*z*(1 if fire(t)>.2 else -1),off[1]*z),lo=2.9,k=float(drop)))
    grade(S,g,L if L is not None else S.L,fire(t) if k is None else k,darkness(t) if dk is None else dk,edge,rw=rw*(1.25 if S.cam[3]>1.2 else 1.),au=gold,amb=amb,im=1. if inmouth else 0.,floor=0.,own=own)
# ---------------------------------------------------------------- the jaws
def _paths(S):
    if not hasattr(S,'hellp'): S.hellp=np.load(C10+'hell_paths.npy',allow_pickle=True).item()
    return S.hellp
SU=([480,600,700,800,900,1000,1090,1200,1340],[720,712,668,600,535,480,455,350,220]); SL=([180,600,900,1060,1340],[30,66,44,10,0])
def J(x,y,q,up,dy): x,y=np.asarray(x,float),np.asarray(y,float); s=np.interp(x,*SU)*q if up else -np.interp(x,*SL)*q; Y=np.minimum(y+s,1196.) if up else y+s; return np.stack([MX+(x-1100)*MS,GY+(Y-1186)*MS+dy],-1)
def jaw(S,f,up,q,dy):
    xs=np.linspace(*((470,1180,26) if up else (186,1180,28))); ys=np.linspace(*((30,802,12) if up else (536,1192,8))); X,Y=np.meshgrid(xs,ys); S.mesh(f,J(X,Y,q,up,dy),uv=np.stack([X/1340,Y/1240],-1),shade=np.ones(X.shape))
RED='''uniform sampler2D g; uniform float b,z; uniform vec2 c; vec4 image(vec2 p){ vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5; vec4 a_=texture(g,v); vec3 cr=a_.rgb; float d=length(vec2(p.x*540.,-p.y*540.)-c)/z; float l=clamp(dot(cr,vec3(.42,.42,.16))*1.15,0.,1.3); float h=smoothstep(.0,.5,cr.b-cr.r); vec3 k=mix(vec3(.30,.022,.02),vec3(.66,.055,.025),smoothstep(.0,.22,l)); k=mix(k,vec3(1.0,.30,.05),smoothstep(.30,.66,l)*(1.-.45*h)); k=mix(k,vec3(1.08,.72,.26),smoothstep(.68,1.0,l)); k+=vec3(.45,.13,.02)*exp(-d*d/62000.)*.6+vec3(.42,.34,.34)*exp(-d*d/7000.); return vec4(k*b,1.); }'''
def throat(S,t,p,q,dy):
    P=_paths(S); U,L=J(P['up'][:,0],P['up'][:,1],q,True,dy),J(P['lo'][:,0],P['lo'][:,1],q,False,dy); e0,e1=L[-1],U[0]+np.array([20,-34]); d=e1-e0; n=np.array([d[1],-d[0]])/max(1,np.hypot(*d)); n=n if n[0]<0 else -n; w=clamp((p-CLOCK['OPEN']-.25)/.5)*clamp(1-q*1.6); lick=[]
    for i in range(6): ln=(46+80*rnd('fl',i)+26*math.sin(p*9+i*2.3))*w; A,B=e0+d*i/6+n*12*w,e0+d*(i+1)/6+n*12*w; T=e0+d*(i+.70)/6+n*ln*1.15+np.array([0,-46*w]); lick+=[(1-v)**2*A+2*v*(1-v)*(A+d*.02+n*ln*1.0)+v*v*T for v in np.linspace(0,1,9)]+[(1-v)**2*T+2*v*(1-v)*(B-d*.045+n*ln*.30)+v*v*B for v in np.linspace(.12,1,8)]
    pts=np.vstack([U,L,np.array(lick)])
    if S.cpu:
        A,c=TR._aff(S); m=S.polymask(pts@A.T+c)
        with S.group(keep=True) as F: S.fill((.85,.25,.05))
        S.layer(F,mask=m['tex']); return
    with S.group(keep=True) as F: S.shader('vec4 image(vec2 p){ return vec4(1.,1.,.9,1.); }',{}); TR.flames(S,MX-150,60+dy,420,t*1.2,1.,0.,1.,26)
    with S.group(keep=True) as M:
        def fn(c):
            k=skia.Path(); k.moveTo(*pts[0]); [k.lineTo(*v) for v in pts[1:]]; k.close(); c.drawPath(k,skia.Paint(AntiAlias=True,Color=skia.ColorWHITE,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,2.2)))
        S.draw2d(fn,w=2400,h=1500)
    with S.group(mask=M['tex']): c_=S.project(MX-150,60+dy); S.shader(RED,dict(g=F['tex'],b=lerp(1.,.55,clamp(q)),c=(float(c_[0]),float(c_[1])),z=float(S.cam[3])))
    if w>.1:
        def ln(c):
            k=skia.Path(); k.moveTo(*lick[0]); [k.lineTo(*v) for v in lick[1:]]; c.drawPath(k,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=9,StrokeJoin=skia.Paint.kRound_Join,Color=skia.Color(214,58,18))); c.drawPath(k,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=3.4,StrokeJoin=skia.Paint.kRound_Join,Color=skia.Color(255,176,66)))
        S.draw2d(ln,w=2400,h=1500)
def look(p):
    c=CLOCK; return 'l' if c['OPEN']+1.4<p<c['SWALLOW'] or c['BACK']<=p<c['SNAP'] else 'us'
def gullet(S,p,dy=0.):
    """mask: all that lies in front of the throat, up to the corner of its jaws. What goes in there cannot come out through the cheek"""
    q=openq(p); P=_paths(S); U,L=J(P['up'][:,0],P['up'][:,1],q,True,dy),J(P['lo'][:,0],P['lo'][:,1],q,False,dy); return [(-1600,-1200),(U[0][0]+40,-1200)]+[tuple(v) for v in U]+[tuple(v) for v in L]+[(L[-1][0]-20,560),(-1600,560)]
def mouth(S,t,p,inside,far=False):
    q=openq(p); dy=drop(t if t<CLOCK['LAND'] else p) if p<CLOCK['LAND']+.5 else 0.; k=fire(t); dk=darkness(t); L=S.L
    if dy>-300: S.points([(MX-60,GY+6),(MX+60,GY+10)],[(1500,130),(1100,90)],(.01,.0,.03,.66))
    xs=np.linspace(1040,1680,14); ys=np.linspace(0,1240,10); X,Y=np.meshgrid(xs,ys); D=np.interp(X,[1040,1120,1240,1400,1680],[430,385,220,70,0])*q*np.clip((1186-Y)/1110,0,1)
    with S.group(keep=True) as g: S.mesh(S25+'hell_back2.png',np.stack([MX+(X-1100)*MS,GY+(Y+D-1186)*MS+dy],-1),uv=np.stack([(X-1040)/640,Y/1240],-1),shade=np.ones(X.shape))
    grade(S,g,L,k*.80,dk,.0)
    if q<.985 or p>=CLOCK['OPEN']: throat(S,t,p,q,dy)
    inside()
    f=S25+f'hell_up_{look(p)}.png'
    for up,fl in((False,S25+'hell_low.png'),(True,f)):
        with S.group(keep=True) as g: jaw(S,fl,up,q,dy)
        if not S.cpu and up: g['tex'].build_mipmaps(); S.shader(SH,dict(g=g['tex'],off=(-6.,12.),lo=2.4,k=.30))
        grade(S,g,L,k*1.05,dk,1.,rw=8.,amb=1.08,own=.25,rx=S.project(MX-52*MS,0)[0])
    ex,ey=J(1042,300,q,True,dy)
    if not S.cpu:      # its eye and its nostrils glow of themselves
        S.points([(ex,ey)],[(190,170)],(1.3,.34,.04,.10+.42*max(dk,.3*k)),blend='add')
        if k>0: S.points([(MX-260,70)],[(1700*k,1400*k)],(1.0,.15,.03,.20*k*(1-.3*dk)),blend='add')
    steam(S,t,p,q,dy,k)
def steam(S,t,p,q,dy,k):
    """steam where it struck the canal, one breath out of its nostrils"""
    u=t-CLOCK['LAND']
    if 0<=u<1.9:
        for i in range(7): v=clamp(u/1.6); x=MX-880+i*150; S.sprite(C10+f'smoke{i%5}.png',x+(i-3)*46*v**.5,GY-16-190*v**.6-40*(i%3)*v,scale=(.30+.62*v**.5)*(1.1 if i%2 else .85),rot=i*53+26*v,opacity=.72*min(1,u*9)*(1-v)**1.1,flat=.80,flatcol=(.50,.40,.60),edge=0)
    u=t-CLOCK['SWALLOW']-.125
    if 0<=u<CLOCK['BACK']-CLOCK['SWALLOW']:          # it has shut on the tree and the caps: dark smoke out of its nostrils, up into the sky
        for i,(x,y,dx,g,d) in enumerate(((84,196,-150,1.05,0.),(120,182,20,1.,.03),(96,190,-60,.85,.16),(70,200,-250,.8,.10))):
            v=clamp((u-d)/.80)
            if v>0: S.sprite(C10+f'smoke{i%5}.png',x+dx*v**.8,y-30-470*g*v**.7,scale=g*(.12+.56*v**.6),rot=i*61+34*v,opacity=.92*min(1,v*9)*(1-v)**.35,flat=.90,flatcol=(.045,.022,.06),edge=0)
