"""THE TEAR: the one hole of the whole film. One outline, the same at every size. Manual with pictures: docs/TEAR.md
    from kit.tear import *          (or: from kit import tear as TR)
  T=tear(S,x,y,r,t,glow=1,open=1,shut=0,grow=0,ring=1,...)     draw it over the picture so far; between=fn draws figures between the light and the edge
  small(S,x,y,r,t)   crack(S,points,t,open)   bulge(S,shape,amount)   page_after(S,t,...)   lit(S,group,T)   sew(S,T,k)
x, y, r are stage units, r = mean radius of the opening. The outline reaches from about -1.05 r to +1.05 r.
Everything here takes the picture painted so far (the current layer) and paints into it: call it after the background, before what stands in front."""
import os,math
import numpy as np, moderngl
from .engine import LIB,FULL,ROOT,BL
from .motion import clamp,smooth
D=os.path.join(ROOT,'assets','plates','tear'); VEL='assets/cut/page/vellum.png'
RING=1.22                                  # radius of the gold circle round the tear, in r
GROW=1.9                                   # grow=1 is so many times as wide
PAGE_XY=(0.,80.); PAGE_R=370.; CIRCLE_R=1000.   # on the page (page units = stage units of kit/page.py): middle and radius of the tear, radius of the great gold circle of scene 9
# ---------------------------------------------------------------- the outline (never change a number here: it is the face of the tear)
AJ=np.radians([26.5,99.,130.,161.,193.,226.,259.,333.5]); PH=np.array([.3,2.1,4.4,1.2,5.5,3.3,.9,2.7])      # the eight cracks of scene 9; angles from straight down, clockwise on screen (left 90, up 180, right 270)
KJ=np.array([1.,.55,.95,.45,.60,1.,.50,.85]); WJ=np.array([.034,.024,.036,.020,.024,.036,.024,.032])          # how far each runs, how wide it gapes
def _off(j,r): p=PH[j]; return 34*np.sin(.0095*r+p)+13*np.sin(.025*r+2.3*p)+5*np.sin(.071*r+4.1*p)+2.2*np.sin(.163*r+1.7*p)
def crack_angle(j,m):
    """angle of crack j at m radii from the middle"""
    r=np.maximum(np.asarray(m,float),1.)*PAGE_R; o=_off(j,np.asarray(m,float)*PAGE_R)/np.maximum(np.asarray(m,float)*PAGE_R,70.); s=np.arcsin(np.clip((238+.20*r)/r,0,1)); return s+o*.6 if j==0 else 2*np.pi-s+o*.6 if j==7 else AJ[j]+o
def _pol(f,m): f=np.asarray(f,float); return np.stack([-m*np.sin(f),m*np.cos(f)],-1)
_C={}
def contour(n=5760):
    """the opening, unit radius, (n,2), y down"""
    if 'con' in _C: return _C['con']
    f=np.arange(n)/n*2*np.pi; N=np.array([float(crack_angle(j,1.05)) for j in range(8)]); dep=[.055,.13,.05,.10,.04,.10,.075,-.035]; rho=np.full(n,1.035)       # lobes of paper between the notches; dep = how far each comes in
    for i in range(8):
        a,b=N[i],N[(i+1)%8]; w=(b-a)%(2*np.pi); u=((f-a)%(2*np.pi))/w; m=u<1; rho[m]-=dep[i]*np.sin(np.pi*u[m])**.7
    dl=lambda c:(f-c+np.pi)%(2*np.pi)-np.pi
    for i,c in enumerate(N): rho+=[.035,.11,.15,.08,.09,.15,.10,.04][i]*np.exp(-np.abs(dl(c))/[.045,.035,.045,.03,.03,.05,.035,.04][i])          # the notches run into the cracks
    z=dl(np.radians(209.)); w=np.where(z<0,.115,.17); rho-=.40*np.clip(1-np.abs(z)/w,0,1)**.62*(1+.12*np.sin(z*60))                                 # THE TOOTH: a tongue of skin that hangs into the light, right of the top
    z=dl(np.radians(282.)); rho-=.11*np.clip(1-np.abs(z)/.15,0,1)**.8; z=dl(np.radians(22.)); rho+=.05*np.clip(1-np.abs(z)/.2,0,1); z=dl(np.radians(338.)); rho-=.075*np.clip(1-np.abs(z)/.22,0,1)
    R=np.random.default_rng(1410); q=np.zeros(n)
    for m,a in((5,.012),(9,.012),(14,.011),(23,.011),(37,.0085),(61,.0060),(97,.0040),(151,.0026),(263,.0015)):
        for k in range(2): q+=a*.7*np.sin((m+k)*f+R.uniform(0,6.28))
    rho=rho+q*(1+.5*np.sin(3*f+1)); P=_pol(f,rho); _C['con']=P; _C['rho']=rho; return P
def rho(f): contour(); r=_C['rho']; n=len(r); i=(np.asarray(f,float)%(2*np.pi))/(2*np.pi)*n; return np.interp(i,np.arange(n+1),np.r_[r,r[0]])
def rhos(f):
    """the outline without its teeth and crumbs: where the flaps are hinged"""
    if 'rs' not in _C: contour(); r=_C['rho']; k=np.hanning(301); k/=k.sum(); _C['rs']=np.convolve(np.pad(np.maximum(r,.9),150,'wrap'),k,'valid')
    r=_C['rs']; n=len(r); return np.interp((np.asarray(f,float)%(2*np.pi))/(2*np.pi)*n,np.arange(n+1),np.r_[r,r[0]])
SPAN=1.6
def _sdf():
    import cv2
    p=os.path.join(D,'sdf.npy')
    if os.path.exists(p): return np.load(p)
    n=4096; q=((contour()/SPAN*.5+.5)*n-.5); m=np.zeros((n,n),np.uint8); cv2.fillPoly(m,[np.round(q*256).astype(np.int32)],255,shift=8); i=cv2.distanceTransform(m,cv2.DIST_L2,5); o=cv2.distanceTransform(255-m,cv2.DIST_L2,5); d=(np.where(m>0,-i+.5,o-.5))*(2*SPAN/n); d=cv2.resize(d.astype(np.float32),(2048,2048),interpolation=cv2.INTER_AREA).astype(np.float16)
    os.makedirs(D,exist_ok=True); np.save(p,d); return d
def _rows():
    if 'rows' in _C: return _C['rows']
    ya,yb=-1.34,1.30; y=np.linspace(ya,yb,64); e=np.sqrt(np.clip(1-(y/1.06)**2,0,1)); k=np.exp(-.5*(np.arange(-9,10)/3.2)**2); e=np.convolve(np.pad(e,9),k/k.sum(),'valid'); e[0]=e[-1]=0.; xc=.05*np.sin((y+.3)*2.6)+.03*np.sin(y*6.+1.); xl=xc-e*.97; xr=xc+e*.97; _C['rows']=(ya,yb,y,xl,xr,xc); return _C['rows']      # xc: the line where the two sides meet
LAM=1.45                                   # how far (in r) the skin beside the seam is pulled along
def _uy(y,u,zp):
    """how far the row y is closed"""
    ya,yb,*_=_rows(); v=np.clip((np.asarray(y,float)-ya)/(yb-ya),0,1); k=np.clip(u*(1+zp)-zp*v,0,1); return k*k*(3-2*k) if zp>0 else np.full_like(v,u)
def fwd(P,shut=0.,zp=0.):
    """where points of the skin (unit coordinates) go when the tear is pulled shut"""
    P=np.asarray(P,float)
    if shut<=0: return P
    ya,yb,y,xl,xr,xc=_rows(); q=P.reshape(-1,2).copy(); c=np.interp(q[:,1],y,xc); ed=np.where(q[:,0]>c,np.interp(q[:,1],y,xr),np.interp(q[:,1],y,xl))-c; ed=np.where((q[:,1]<ya)|(q[:,1]>yb),0,ed)*_uy(q[:,1],shut,zp); d0=q[:,0]-c; d=d0.copy()
    for _ in range(40): d+=.5*(d0-ed*np.exp(-(d/LAM)**2)-d)
    d=np.where(ed>0,np.maximum(d,0),np.where(ed<0,np.minimum(d,0),d)); q[:,0]=c+d; return q.reshape(P.shape)
# ---------------------------------------------------------------- the light: the engraved tongues of kit/riftlight.py, which can burn low
FLAMES='''
uniform vec2 c; uniform float r,white,side,N,ink,gl,fl,pw,sx,bright;
float leaf(vec2 q,float len){ float y=q.y/len; if(y>1.) return -length(vec2(q.x*.42,(y-1.)*len)); float w=.60*pow(max(1.-y,0.),.50)*(1.-.10*y); return (w-abs(q.x))*(.42+.58*smoothstep(1.,.55,y)); }
vec4 image(vec2 p){ vec2 q=(vec2(p.x*540.,-p.y*540.)-c)/r; q.x*=sx; float d=length(q)+1e-5; float a=atan(q.y,q.x); float t=T;
 float K=6.28318/N; float lr=log(d)/K*.80; float mv=fl; float R=lr-mv; float cell=d*K*r;
 vec3 W=vec3(1.02,.985,1.09),V=vec3(.40,.17,1.02),D=vec3(.17,.05,.60),Cy=vec3(.05,.80,1.04),M=vec3(1.10,.15,.66),I=vec3(.07,.02,.27);
 float hot=smoothstep(.45,.95,gl),low=1.-smoothstep(.30,.95,gl),on=smoothstep(0.,.14,gl); float thr=mix(.80,-.40,pow(gl,.62));
 vec3 o=vec3(0.); float got=0.;
 for(int jj=0;jj<10;jj++){ int j=jj/2; float i=floor(R)-3.+float(j); if(got>.995) break; float n=mod(i,2.);
  float tw=.05*sin(i*1.7+t*.35); float A=a/K+tw*N*.16+n*.5; float k=floor(A+.5); if(jj%2==1) k+=(A-k)>0.?1.:-1.; float id=mod(k,N);
  vec2 g=vec2(A-k,R-i); float h1=hash12(vec2(id*1.31+3.,mod(i,64.)*7.7+1.)),h2=hash12(vec2(id*2.17+9.,mod(i,64.)*3.1+5.));
  g.x+=.055*sin(g.y*3.1+h1*6.28+t*1.1)*g.y; float len=2.35+.75*h1+.18*sin(t*1.3+h2*6.28);
  float wob=vnoise(vec2(g.y*2.6+h1*40.,i*3.+k)); float s=leaf(g,len)+.022*(wob-.5); float aa=1.2/cell; if(s<-aa) continue;
  vec2 e=vec2(cos(k*K),sin(k*K)); float f1=fbm(e*1.6+vec2(i*.07,t*.10)),f2=fbm(e*2.3+vec2(4.-t*.13,i*.09+f1));
  float cy=smoothstep(.45,.56,f1+.10*(h1-.5)-.17*side*e.x), mg=smoothstep(.50,.60,f2+.12*(h2-.5)+.18*side*e.x);
  vec3 b=mix(V,Cy,cy*(1.-.35*low)); b=mix(b,M,mg*.96); b=mix(b,D,step(.86,h2)*.75);
  float y=clamp(g.y/len,0.,1.);
  float shade=clamp(.36+.55*g.x*1.6*sign(cos(k*K+.8)+.01)+.42*(1.-y),0.,1.);
  float wd=mix(.10,.62,shade); float lv=clamp(log2(max(cell,1.)/34.),0.,3.); float l0=floor(lv),lf=smoothstep(.35,.65,lv-l0); float fa=6.*exp2(l0),ln=abs(fract(s*fa)-.5)*2.,lb=abs(fract(s*fa*2.)-.5)*2.; float la=fa*2.2/cell; float vis=smoothstep(14.,30.,cell);
  float L=mix(smoothstep(wd+la,wd-la,ln),smoothstep(wd+la*2.,wd-la*2.,lb),lf)*smoothstep(.02,.07,s)*vis;
  L*=.72+.5*vnoise(vec2(g.y*9.,g.x*30.+h2*50.)); vec3 x=b*mix(1.12,.74,shade); x=mix(x,x*vec3(.34,.26,.56),clamp(L*ink,0.,1.));
  // each tongue has its own fire: 1 burning, 0 gone to dark blue coal
  float fr=smoothstep(thr,thr+.30,.86*vnoise(vec2(id*3.7+mod(i,64.)*11.3,t*.55+h1*9.))+.14*h2); float tip=mix(1.,smoothstep(.10,.85,y)*1.15,low);
  float qu=smoothstep(2.4/cell+.012,0.,abs(g.x))*step(y,.86); x=mix(x,W,qu*.85*mix(1.,.45,low)); x+=W*.34*smoothstep(.34,0.,abs(g.x-.16*sign(-cos(k*K+.8))))*(1.-y)*.5*(1.-low);
  float rim=smoothstep(.085+aa,.085-aa,s)*smoothstep(.035-aa,.035+aa,s);
  x*=mix(mix(.10,.80,fr*tip),1.,1.-low); x=mix(x,I*.30+x*.8,low*(1.-fr)*.6); x=mix(x,mix(mix(W,b,.35),b*mix(.34,1.05,fr),low),rim*mix(.62,.80,low));
  float cw=.026+.030*wob; float con=smoothstep(cw+aa,cw-aa,s); x=mix(x,I*mix(1.,.35,low),con*.92);
  float m=smoothstep(-aa,aa,s); o+=(1.-got)*m*x; got+=(1.-got)*m; }
 if(got<1.) o+=(1.-got)*I*mix(1.,.3,low);
 vec3 b_=mix(V,mix(M,Cy,smoothstep(.4,.6,vnoise(vec2(q.y*2.,t*.4)))),.45); vec3 bk=vec3(.031,.027,.047); float core=smoothstep(.36,.17,d+.05*sin(a*13.+t*.7)*sin(a*5.-t*.4));
 vec3 hotc=mix(o,W*1.02,core); hotc=mix(hotc,W,.22*smoothstep(.62,.20,d)); hotc*=mix(1.,.80,smoothstep(1.6,4.2,d));
 float dk=smoothstep(.92,.30,d+.10*(vnoise(vec2(a*3.,t*.3))-.5)); vec3 cold=mix(o,bk,dk);
 o=mix(cold,hotc,hot)*mix(1.,pw,hot); o*=mix(vec3(1.),vec3(.62,.26,1.30),4.*hot*(1.-hot)*smoothstep(.75,.25,d));     // the white heart cools through violet, never through grey
 o=mix(bk,o,on); o=mix(o,mix(b_,W,.35),bright*on); o=mix(o,vec3(.930,.890,1.),white); return vec4(o,1.); }'''
_FL={}
def _flow(t,glow,sp):
    """how far the rings have run: the speed goes with the fire. glow may be a function of time; then the speed is summed up, so that nothing jumps"""
    if sp is not None: return t*sp
    f=lambda g:.07+.48*clamp((g-.25)/.6)
    if not callable(glow): return t*f(float(glow))
    c=getattr(glow,'__code__',None); k=(c or id(glow),repr([getattr(q,'cell_contents',None) for q in getattr(glow,'__closure__',None) or ()]),repr(getattr(glow,'__defaults__',None))); a=_FL.setdefault(k,[0.]); n=int(max(t,0)*24)
    while len(a)<n+2: a.append(a[-1]+f(float(glow(len(a)/24-1/24)))/24)
    return a[n]+(a[n+1]-a[n])*(t*24-n)
def flames(S,x,y,r,t=None,glow=1.,white=0.,side=1.,N=30,sp=None,ink=.85,pw=1.,z=0,sx=1.,bright=0.):
    """only the light, over the whole layer. r = radius of the tear it belongs to"""
    t=S.T if t is None else t; g=float(glow(t)) if callable(glow) else float(glow); A,c=_aff(S,z); q=A@np.array([x,y])+c; R=r*math.sqrt(abs(np.linalg.det(A)))*.95; S.shader(FLAMES,dict(c=(float(q[0]),float(q[1])),r=max(R,1e-3),white=float(white),side=float(side),N=float(N),ink=float(ink),gl=clamp(g),fl=float(_flow(t,glow,sp)),pw=float(pw),sx=float(sx),bright=float(bright)))
# ---------------------------------------------------------------- the torn edge
WARP='''
uniform sampler2D sdf; uniform mat2 iA,A_; uniform vec2 c0; uniform float op,G,Gw,U,zp,YA,YB,pz; uniform float XL[64],XR[64],XC[64]; uniform float aj[8],pj[8],Lj[8],wj[8]; uniform float arc;
float SD(vec2 c){ vec2 k=clamp(c,-1.58,1.58); return texture(sdf,k/3.2+.5).r+length(c-k); }
vec2 unshut(vec2 q,out float pk,out float dd){ pk=0.; dd=1e3; if(U<=0.) return q; float v=(q.y-YA)/(YB-YA); float f=v*63.; if(f<=0.||f>=63.) return q; int i=int(f); float a=fract(f),l=mix(XL[i],XL[i+1],a),r=mix(XR[i],XR[i+1],a),c=mix(XC[i],XC[i+1],a); float cw=.012*sin(q.y*41.)+.008*sin(q.y*97.+1.);
 float u=U; if(zp>0.){ u=clamp(U*(1.+zp)-zp*v,0.,1.); u=u*u*(3.-2.*u); } float d=q.x-c; dd=d-cw; float k=exp(-d*d/2.1025)*u; pk=smoothstep(0.,.05,r-l)*u; q.x+=(dd>0.?(r-c):(l-c))*k; return q; }
float offj(int j,float r){ float p=pj[j]; return 34.*sin(.0095*r+p)+13.*sin(.025*r+2.3*p)+5.*sin(.071*r+4.1*p)+2.2*sin(.163*r+1.7*p); }
float CT=0.; float crk(vec2 c){                    // distance to the nearest crack, negative inside
 float m=length(c),r=m*370.,f=atan(-c.x,c.y); if(f<0.) f+=6.2831853; float d=1e3; for(int j=0;j<8;j++){ if(Lj[j]<=.01) continue; float o=offj(j,r)/max(r,70.),rr=max(r,370.),s=asin(clamp((238.+.20*rr)/rr,0.,1.)); float a=j==0?s+o*.6:j==7?6.2831853-s+o*.6:aj[j]+o; float e=(f-a)*m; float w=wj[j]*1.35*pow(clamp(1.-m/Lj[j],0.,1.),1.15)*(.80+.34*sin(r*.017+pj[j]*3.1)+.22*sin(r*.043+pj[j]*5.)); float dj=m<Lj[j]?abs(e)-w:length(vec2(e,m-Lj[j])); if(dj<d){ d=dj; CT=clamp((Lj[j]-m)/max(Lj[j]-.95,.05),0.,1.); } }
 if(arc>0.&&abs(m-2.7027)<.3){ float pr=sin(f*1.0+2.6)*.6+sin(f*3.+.8)*.5+sin(f*7.+2.)*.25-.05; float w=arc*.026*smoothstep(0.,.8,pr)*(.8+.4*sin(f*23.)); float e=abs(m-2.7027-.010*sin(f*31.)-.006*sin(f*83.+1.)-.004*sin(f*171.))-w; if(pr>0.&&e<d){ d=e; CT=smoothstep(0.,.8,pr)*.45; } } return d; }
vec2 canon(vec2 q){ if(G<=1.001) return q/op; vec2 k=q/op; float l=length(k); return k/max(l,1e-5)*max(1.+(l-G)/Gw,0.); }
float rag(vec2 c){ return (vnoise(c*13.+3.)-.5)*.034+(vnoise(c*33.+7.)-.5)*.020+(vnoise(c*82.)-.5)*.010*smoothstep(.02,.006,pz)+(vnoise(c*210.+5.)-.5)*.0045*smoothstep(.008,.002,pz); }
'''
EDGE='''#version 430
'''+LIB+WARP+'''
in vec2 v; out vec4 o; uniform sampler2D under,beh,fla,vel; uniform vec3 amb; uniform float spill,ring,snap,rhot,rw,band,shk,llod,glo,fin,thick,ringr,cop; uniform vec2 LD; uniform vec4 fcol;
const vec2 WH=vec2(1920.,1080.); vec2 toUV(vec2 s){ return vec2(s.x/WH.x+.5,.5-s.y/WH.y); }
float width(vec2 c){ return band*(.040+.165*smoothstep(.34,.80,vnoise(c*2.3+11.))+.085*smoothstep(.2,.9,vnoise(c*6.1+2.))+.055*(vnoise(c*19.+8.)-.5)+.030*(vnoise(c*47.+4.)-.5)*fin+.012*(vnoise(c*120.+4.)-.5)*fin); }        // how far the paint has flaked off
vec3 skin(vec2 c){ vec2 u=c*vec2(.115,.163)+vec2(.44,.52); u=.05+.90*(1.-abs(1.-mod(u,2.))); vec3 k=textureLod(vel,u,max(0.,log2(pz*.115*4125.))).rgb; float fi=vnoise(c*vec2(60.,190.))*.5+vnoise(c*vec2(210.,70.)+4.)*.5; float rl=abs(fract((c.y*.97+c.x*.05)*4.2+.3)-.5)/4.2; k*=mix(vec3(1.),vec3(.80,.58,.50),.50*smoothstep(.0045+pz,.0015,rl)*smoothstep(.25,.6,vnoise(c*vec2(3.,40.)))); return k*vec3(.95,.93,.92)*(.90+.20*mix(.5,fi,fin)); }
void main(){ vec2 s=(vec2(v.x,1.-v.y)-.5)*WH; vec2 q=iA*(s-c0); float pk,dd; vec2 cq=canon(q); vec2 c=unshut(cq,pk,dd); vec2 dq=(c-cq)*op*mix(1.,G,.5); vec2 uv=toUV(s+A_*dq);
 vec4 pg=textureLod(under,uv,0.); float ga=pg.a; vec3 col=pg.rgb/max(ga,1e-3); if(ga<.002) col=vec3(0.);
 float sd=SD(c); float sh1=1.-smoothstep(.80,1.,pk); float rg=rag(c)*mix(1.,.25,smoothstep(.85,1.,pk)); float d=sd+rg+.03*pk*pk+.22*smoothstep(.84,1.,pk); vec2 E=vec2(.006,0.); vec2 gd=vec2(SD(c+E)-SD(c-E),SD(c+E.yx)-SD(c-E.yx))/.012; gd/=max(length(gd),.3); float face=dot(gd,-LD);      // +1: this edge faces the lamp
 float ck=1e3; float cc=length(c)*op; if(Lj[0]+Lj[5]>.02&&cc<3.4){ ck=crk(c*op)/op; ck+=rg*.42/op; ck=max(ck,-.2); } ck+=.07*U; float W=width(c); float wc=band*(.004+.060*CT*CT+.050*CT*smoothstep(.35,.8,vnoise(c*7.+3.))+.016*vnoise(c*31.)*sqrt(CT))*(1.-.80*U);
 float dm=min(d,ck); float bo=min(sd+rg-W,ck-wc);                 // <0 raw skin
 vec2 ci=normalize(c+1e-4)*mix(.70,.25,U); ci.x=mix(ci.x,.0,U); vec3 Lc=textureLod(fla,toUV(c0+A_*(ci*op*G)),llod).rgb*(1.-smoothstep(.55,1.,U)*.999); vec3 Lh=Lc/max(max(Lc.r,max(Lc.g,Lc.b)),.05); float Lm=clamp(dot(Lc,vec3(.34,.33,.33))*1.5,0.,1.);
 float aa=pz*.9; vec3 ink=vec3(.115,.062,.052);
 // ---- the page round it: pulled, puckered, lit from inside
 float bt=exp(-abs(dd)/.17)*pk; float yy=c.y; col*=1.+bt*(.13*sin(yy*76.+2.*sin(yy*17.))+.07*sin(yy*173.+dd*7.)); { float fo=abs(fract(yy*13.+.6*sin(yy*9.)+.9*abs(dd))-.5)*2.; col*=1.-.42*pk*smoothstep(.14,.03,fo)*exp(-abs(dd)/.20)*smoothstep(.0,.05,abs(dd)); }
 float ou=bo; { vec2 of=(vec2(.020,.034)/G); float ds=SD(c-of); float bs=min(ds+rag(c-of)*.8-width(c-of),0.*ds+1e3); if(Lj[0]+Lj[5]>.02) bs=min(bs,(crk((c-of)*op)/op)-wc*.8+.10*U); float sh=smoothstep(.030,-.022,bs); col*=1.-shk*.62*sh*vec3(.92,1.,.90)*(1.-.75*smoothstep(.9,1.,pk)); }      // the raw skin stands up a little: its shadow
 { float an=atan(c.x,c.y); float dist=max(bo,0.); float ln=abs(fract(an*32.+.8*vnoise(c*3.)+.25*vnoise(c*17.))-.5)*2.; float wd=.86*exp(-dist/.20)-.10+.22*(vnoise(c*9.)-.5); float aw=min(32.*pz/max(length(c),.2)*2.2,1.); float st=smoothstep(wd+aw,wd-aw,ln)*step(dist,.75); float fb=smoothstep(.026+.02*vnoise(c*11.),.020,dist); float ca=smoothstep(1.7,1.0,cc)*step(d,ck)+step(ck,d)*.35*smoothstep(.10,.0,dist); float k=spill*(.16*fb+.52*st*exp(-dist/.50))*ca; col=col*(1.-.50*k)+Lc*(col*1.15+.03)*k; }
 // ---- his gold circle
 if(ring>0.){ float m=length(c),a=atan(c.x,-c.y); if(a<0.) a+=6.2831853; float f=atan(-c.x,c.y); if(f<0.) f+=6.2831853; int sec=7; for(int j=0;j<8;j++) if(f>aj[j]) sec=j; float sj=float(sec); float hs=hash12(vec2(sj*3.1,2.)); float dr=snap*((hs-.5)*.050+(f-aj[0]-sj*.7)*.012*(hs>.5?1.:-1.)); float R0=ringr+dr; float w=.0085*rw*(.75+.5*vnoise(vec2(f*40.,1.))); float e=abs(m-R0)-w; float gp=mix(1.,smoothstep(.36,.42,vnoise(vec2(f*2.6+1.7,5.))+.16*(vnoise(vec2(f*31.,m*40.))-.5))*(1.-.6*smoothstep(.55,.75,vnoise(c*70.)*fin)),snap); float on=ring>=1.?1.:step(a,ring*6.2831853);
  float k=smoothstep(aa,-aa,e)*gp*on; float sp=.55+.45*sin(a*2.+.9)+.5*vnoise(c*38.); vec3 au=mix(vec3(.42,.235,.05),vec3(.98,.72,.27),clamp(sp,0.,1.)); au=mix(au,vec3(1.,.93,.66),smoothstep(1.05,1.4,sp)); au=mix(au*max(amb,vec3(.35)),vec3(1.7,1.12,.36),rhot); au*=mix(1.,.62,smoothstep(w*.4,w,abs(m-R0))); float sk=smoothstep(.014,-.002,abs(length(c-vec2(.005,.009))-R0)-w)*gp*on; col*=1.-.40*sk*(1.-k); col=mix(col,au,k); ga=max(ga,k); }
 // ---- raw skin
 float cov=smoothstep(aa,-aa,bo); if(cov>0.&&dm>-.2){ float dc=mix(min(d,ck),min(sd+rg,ck)+.02,smoothstep(.6,1.,pk)); float isC=step(ck-wc,d-W); vec3 k=skin(c); float lip=exp(-max(d,0.)/.030)*(1.-isC); float li=1.+.30*face*lip-.15*lip*step(face,0.); li-=.16*exp(-pow((d-.055)/.020,2.))*(1.-isC)*(.6+.6*face); float ed=smoothstep(.020,.002,-bo); li*=1.-.30*ed*step(face,.2)+.10*ed*step(.2,face);
  // hatching on the shaded side, as in the engravings
  { float hv=(c.x*.52+c.y*.85)*46.+1.2*vnoise(c*8.),hw=46.*pz*1.6; float sd_=clamp(.50-.42*face*lip-.25*face,0.,1.)*smoothstep(.10,.0,dc); float wd=mix(-.12,.46,sd_); float h=smoothstep(wd+hw,wd-hw,abs(fract(hv)-.5)*2.)*smoothstep(.6,.25,hw); li*=1.-.30*h; }
  vec3 kk=k*li*amb; kk*=1.-.55*smoothstep(.0045+aa,.0012,-bo)*step(face,.3);           // ink line where the paint ends, on the dark side
  float nr=exp(-max(dc,0.)/.085),tr=exp(-max(dc,0.)/.026); float hv=atan(c.x,c.y)*58.+1.*vnoise(c*9.); float hh=smoothstep(.75*nr+.1+pz*60.,.75*nr-.1-pz*60.,abs(fract(hv)-.5)*2.); kk+=Lc*(k*.95+.05)*(.60*tr+.52*nr*mix(1.,hh,.6))*mix(1.,.45,isC); kk=mix(kk,vec3(1.02,.96,.98)*(.45+.55*Lh)*mix(.25,1.05,Lm),smoothstep(.0085,.0025,dc)*(.35+.65*Lm)*(1.-pk*.9)*Lm);
  float fb=vnoise(vec2(atan(c.x,c.y)*140.,sd*22.)); kk*=1.-.16*smoothstep(.55,.85,fb)*exp(-max(dc,0.)/.05)*fin;
  { float cl=smoothstep(.82,1.,pk); kk*=1.-cl*.80*smoothstep(.0065+pz+.004*vnoise(c*40.),.0025,abs(dd)); float pf=abs(fract(yy*11.+.35*sin(yy*13.)+.25*sin(yy*37.))-.5)*2.; float pl=smoothstep(.16+pz*11.,.02,pf-.10*exp(-abs(dd)/.05))*exp(-abs(dd)/(.07+.10*vnoise(vec2(yy*9.,sign(dd))))); kk*=1.-cl*.42*pl; kk*=1.+cl*.16*smoothstep(.16,.34,pf)*smoothstep(.62,.36,pf)*exp(-abs(dd)/.10); kk*=1.-cl*.20*exp(-abs(dd)/.030); }      // the closed seam: a deep fold with puckers
  col=mix(col,kk,cov); ga=max(ga,cov); }
 // ---- the opening
 float ho=smoothstep(aa,-aa,dm)*(1.-smoothstep(.985,1.,pk)); if(ho>0.){ vec3 b=textureLod(beh,toUV(s),0.).rgb; float Tk=thick*(isnan(d)?0.:(.018+.020*vnoise(c*12.+3.)+.010*vnoise(c*40.)))*(1.-.55*smoothstep(-.2,.8,face)); if(ck<d) Tk*=.30; float k=clamp(-dm/max(Tk,1e-4),0.,1.); float lay=vnoise(vec2(dm*160.+7.*vnoise(c*9.),dot(c,vec2(gd.y,-gd.x))*12.)); vec3 w=mix(vec3(.24,.135,.085),vec3(.60,.42,.27),smoothstep(-.3,.9,-face)*.7+.3*lay)*(.55+.7*lay)*mix(1.15,.40,k)*(.35+.65*amb); w+=Lc*.75*smoothstep(.45,1.,k)+Lc*.10; float in_=smoothstep(1.,1.-pz/max(Tk,1e-4)*1.5,k); vec3 x=b; x*=1.-.62*smoothstep(.055,.0,-dm-Tk)*smoothstep(.6,-.6,face)*mix(.5,1.,1.-Lm); x=mix(x,w,in_); x=mix(x,ink*.8,smoothstep(aa*1.2+.0028,.0008,-dm)*.55*(1.-Lm*.6)); col=mix(col,x,ho); ga=max(ga,ho); }
 o=vec4(col*ga,ga); }'''
MASKF='''#version 430
'''+LIB+WARP+'''
in vec2 v; out vec4 o; void main(){ vec2 s=(vec2(v.x,1.-v.y)-.5)*vec2(1920.,1080.); float pk,dd; vec2 cq=canon(iA*(s-c0)); vec2 c=unshut(cq,pk,dd); float rg=rag(c)*mix(1.,.25,smoothstep(.85,1.,pk)); float d=SD(c)+rg+.03*pk*pk+.22*smoothstep(.84,1.,pk); if(Lj[0]+Lj[5]>.02&&length(c)*op<3.4) d=min(d,max((crk(c*op)+rg*.42)/op,-.2)+.07*U); float a=smoothstep(pz*.9,-pz*.9,d)*(1.-smoothstep(.985,1.,pk)); o=vec4(a); }'''
# ---------------------------------------------------------------- the flaps
#        from, to (degrees), length, bend back, curl of the tip, lean, seed
FLAPS=[(131.,162.,.86,2.55,2.5,.16,1.),        # THE GREAT FLAP, upper left. He hauls on this one (haul=1 lays it over the light)
       (227.,258.,.52,2.45,2.9,-.14,2.),       # right, a little above the middle
       (322.,372.,.24,2.30,1.8,.05,3.),        # the sill below, a low lip: things climb over it
       (62.,97.,.34,2.50,2.6,.10,4.)]          # left, below the middle
FV='''#version 430
in vec2 pos; in vec3 P3; in vec3 nor; in vec4 uv; out vec3 P; out vec3 N; out vec4 E; void main(){ P=P3; N=nor; E=uv; gl_Position=vec4(pos,0.,1.); } '''
FF='''#version 430
'''+LIB+'''
in vec3 P; in vec3 N; in vec4 E; out vec4 o; uniform float seed,pz,mode,fade,over; uniform sampler2D vel,fla,under; uniform vec3 amb; uniform float llod,Uu; uniform mat2 A_; uniform vec2 c0;
void main(){ float s=E.x,v=E.y,hw=E.z,ln=E.w; vec2 m=vec2(s*ln,v*hw); float n=(vnoise(m*7.+seed*9.)-.5)*.10+(vnoise(m*19.+seed*5.)-.5)*.045+(vnoise(m*52.+seed)-.5)*.016+(vnoise(m*140.+seed)-.5)*.006;
 float wd=(1.-.80*pow(s,1.5))*(1.+.10*sin(s*5.+seed*2.)); float e=min((wd-abs(v))*hw,(1.-s)*ln*.9+.02)+n*smoothstep(0.,.25,s)*.9; if(mode>.5){ float a=smoothstep(-.01,.075,e)*smoothstep(.0,.16,s+.02); o=vec4(0.,0.,0.,a*fade); return; }
 float aa=max(pz,fwidth(e)*.6); float a=smoothstep(-aa,aa,e); if(a<=0.) discard; vec3 nn=normalize(N); vec3 key=normalize(vec3(-.45,-.62,.72)); float l=max(dot(nn,key),0.)/key.z;
 vec2 u=m*vec2(.16,.115)+vec2(.3+seed*.09,.5+.07*seed); vec3 k=textureLod(vel,u,max(0.,log2(pz*.14*4125.))).rgb*vec3(1.,.97,.95); k*=.90+.12*vnoise(vec2(m.x*30.,m.y*140.))+.08*vnoise(m*60.); float rl=abs(fract(m.y*4.6+.37+.1*seed)-.5)/4.6; k*=mix(vec3(1.),vec3(.82,.60,.52),.45*smoothstep(.0045+pz,.0015,rl)*smoothstep(.2,.6,vnoise(m*vec2(20.,3.))));
 vec2 dir=normalize(P.xy+1e-4); vec3 toL=normalize(vec3(-P.xy*1.0,-.28-P.z*.8)); float f1=max(dot(nn,toL),0.),b1=max(dot(-nn,toL),0.); vec3 Lc=textureLod(fla,vec2(.5,.5)+vec2(1.,-1.)*(c0+A_*(dir*.62*(1.-Uu)))/vec2(1920.,1080.),llod).rgb;
 vec3 x=k*amb*min(.34+.66*l,1.02); float sh=clamp(1.02-l*.95,0.,1.);
 { float hv=m.y*62.+.8*vnoise(m*6.),fw=62.*pz*1.7; float w_=mix(-.16,.55,smoothstep(.10,.9,sh))*(.8+.4*vnoise(m*24.)); x*=1.-.40*smoothstep(w_+fw,w_-fw,abs(fract(hv)-.5)*2.)*smoothstep(.8,.3,fw); }
 x+=Lc*(k*.9+.05)*(1.05*f1+.62*b1); float ed=max(e,0.); x*=1.-.16*smoothstep(.035,.012,ed)*smoothstep(.004,.012,ed); x=mix(x,k*amb*1.06+Lc*.35,smoothstep(.016,.006,ed)*.75); x=mix(x,vec3(.13,.07,.055),smoothstep(.0050+aa,.0016,ed)*.80);
 if(over>0.){ // hauled back over the light we see its front again: the painted picture that belongs here (under), creased towards the hand that pulls
  vec4 un=textureLod(under,gl_FragCoord.xy/vec2(textureSize(under,0)),0.); vec3 pt=un.rgb/max(un.a,1e-3); pt=mix(k*amb,pt,smoothstep(.1,.6,un.a));
  float sd=clamp(.06+.55*smoothstep(.45,1.,abs(v))+.35*smoothstep(.22,0.,s),0.,1.),hv=dot(m,vec2(.80,.60))*50.+1.1*vnoise(m*5.),fw=50.*pz*1.7; float ln_=smoothstep(sd*.62+fw,sd*.62-fw,abs(fract(hv)-.5)*2.);
  float fo=0.,hi=0.; for(int i=0;i<4;i++){ float c=(i==0?-.62:i==1?-.20:i==2?.24:.66)*(1.-.80*s)+.05*(vnoise(vec2(s*3.,float(i)*7.))-.5); float q=(v-c)*hw,on=smoothstep(.12,.45,s)*smoothstep(1.02,.90,s); fo=max(fo,smoothstep(.030+aa,.0,q)*step(0.,q)*on); hi=max(hi,smoothstep(.022+aa,.0,-q)*step(q,0.)*on); }
  vec3 th=pt*(.86-.26*ln_)*(1.-.45*fo)*(1.+.30*hi)+Lc*pt*.18; float raw=smoothstep(.034,.026,ed+.012*(vnoise(m*40.)-.5)); th=mix(th,k*amb*1.02+Lc*.12,raw); th=mix(th,vec3(.13,.07,.055),smoothstep(.0050+aa,.0016,ed)*.80);
  float w_=s-(over*1.25-.12); float fr=smoothstep(.012+aa,-.012-aa,w_); th*=1.-.45*smoothstep(-.10,0.,w_)*step(w_,.02)*step(over,.985); x=mix(x,th,fr); }   // it unrolls from the hinge: front near the hinge, back at the tip that is still curled
 o=vec4(x,1.)*a*fade; }'''
FLAPSH='''#version 430
in vec2 v; out vec4 o; uniform sampler2D tex,mk; uniform float k; void main(){ float a=texture(tex,v).a*k*(1.-.80*texture(mk,v).a); o=vec4(vec3(.05,.025,.04)*a,a); }'''
def _P(S):
    P=getattr(S,'_tearkit',None)
    if P is None:
        S._tearkit=P=dict(prog={}); d=_sdf(); t=S._gl.texture(d.shape[::-1],1,np.ascontiguousarray(d).tobytes(),dtype='f2'); t.repeat_x=t.repeat_y=False; t.filter=(moderngl.LINEAR,moderngl.LINEAR); P['sdf']=t; v=S.tex(VEL); P['vel']=v
    return P
def _prog(S,k,fs,vs=FULL,quad=True):
    G=_P(S)['prog']
    if k not in G: p=S._gl.program(vertex_shader=vs,fragment_shader=fs); G[k]=(p,S._gl.simple_vertex_array(p,S._quad,'uv') if quad else None)
    return G[k]
def _set(S,p,u):
    n=0
    for a,v in u.items():
        if a not in p: continue
        if isinstance(v,moderngl.Texture): v.use(n); p[a]=n; n+=1
        elif isinstance(v,np.ndarray) and v.ndim==2: p[a].write(np.ascontiguousarray(v.T).astype('f4').tobytes())
        else: p[a]=v
def _pass(S,k,fs,u,box=None,blend=None):
    """one full-screen pass into the current layer. blend None = replace. box: only this part (1080p pixels, origin at the middle, y down)"""
    p,va=_prog(S,k,fs); _set(S,p,u); f=S._cur; f.use(); g=S._gl
    if box is not None:
        s=S.ss; x0=max(0,int((box[0]+S.w/2)*s)); x1=min(S.RW,int((box[2]+S.w/2)*s)+1); y0=max(0,int((S.h/2-box[3])*s)); y1=min(S.RH,int((S.h/2-box[1])*s)+1)
        if x1<=x0 or y1<=y0: return
        f.scissor=(x0,y0,x1-x0,y1-y0)
    g.blend_func=BL[blend] if blend else (moderngl.ONE,moderngl.ZERO); va.render(moderngl.TRIANGLE_STRIP); f.scissor=None
def grab(S):
    """the picture painted so far on this layer, as a texture (free again after the frame)"""
    f=S._pool.pop() if S._pool else S._fbo(); S._gl.copy_framebuffer(f,S._cur); S._stack.append(f); S._cur.use(); return f.color_attachments[0]
def _aff(S,z=0):
    """stage units at depth z -> 1080p pixels, origin at the middle of the screen, y down"""
    C=S.cammat(z); s=S.ss; return C[:2,:2]/s,np.array([C[0,2]/s-S.w/2,C[1,2]/s-S.h/2])
class Tear:
    """what tear() gives back. mask: texture, alpha = the opening. light: texture of the flames. pt(ux,uy): stage position of a point of the skin given in radii (after pulling). edge(f): stage position of the torn edge at angle f (degrees from straight down, clockwise: left 90, up 180, right 270)."""
    def pt(s,ux,uy): q=fwd(np.array([ux,uy],float),s.shut,s.zp); k=np.hypot(*q); q=q*s.op if s.G<=1.001 else q/max(k,1e-6)*(s.G+(k-1)*s.Gw)*s.op; return float(s.x+q[0]*s.r),float(s.y+q[1]*s.r)
    def edge(s,f,out=0.): a=math.radians(f); m=float(rho(a))+out; return s.pt(-m*math.sin(a),m*math.cos(a))
    def scr(s,p): q=s.A@np.asarray(p,float)+s.b; return float(q[0]),float(q[1])
def _flap(S,T,i,t,k,haul):
    f0,f1,ln,bend,curl,lean,seed=FLAPS[i]; nu,nv=44,14; a=np.radians(np.linspace(f0,f1,nv)); hin=_pol(a,rhos(a)+.030); mid=math.radians((f0+f1)/2); din=-_pol(mid,1.); tn=np.array([-din[1],din[0]]); hw=float(np.hypot(*(hin[-1]-hin[0])))/2; v=np.linspace(-1,1,nv)
    if ((hin[-1]-hin[0])@tn)<0: v=-v
    s=np.linspace(0,1,nu); us=float(_uy(-math.cos(mid)*-1.,T.shut,T.zp)) if T.shut>0 else 0.; L=ln*(1-.72*smooth(clamp(us*1.25)))*(1 if i else 1+.62*haul); wind=.10*math.sin(t*2.3+seed*2)+.05*math.sin(t*5.1+seed); B=bend*k*(1-(.94 if i==0 else 0)*haul)*(1+.35*us); Cu=(curl*(1-.80*haul if i==0 else 1)*k+wind); ph=B*(1-np.exp(-s*L/.085))+Cu*s**1.4+.10*np.sin(s*7.+t*1.7+seed)*s; ds=L/(nu-1); X=np.r_[0,np.cumsum(np.cos(ph[1:]))]*ds; Z=np.r_[0,np.cumsum(np.sin(ph[1:]))]*ds; Z=np.maximum(Z,.006)+.004
    wx=1+(0 if i else 1.1*haul)*np.sin(np.pi*np.clip(s*1.05,0,1)); hc=hin.mean(0); q=hc+(hin-hc)[None]*wx[:,None,None]+din*X[:,None,None]+tn*(lean*Z)[:,None,None]+tn*(lean*.5*(L-np.abs(X)))[:,None,None]*0; h=fwd(hin,T.shut,T.zp); q=q-hin[None]+h[None]
    if T.G>1.001: m=np.hypot(h[...,0],h[...,1])[:,None]; h2=h/np.maximum(m,1e-6)*(T.G+(m-1)*T.Gw); q=(q-h[None])*T.Gw+h2[None]; Z=Z*T.Gw
    q=q*T.op; Z=Z*T.op; per=1+.16*Z[:,None,None]; c=q.mean(1,keepdims=True); q=c+(q-c)*per; P=np.concatenate([q,np.broadcast_to(Z[:,None,None],(nu,nv,1))],-1)
    N=np.cross(np.gradient(P,axis=1),np.gradient(P,axis=0)); N/=np.maximum(np.linalg.norm(N,axis=-1,keepdims=True),1e-9); N=np.where(N[...,2:]<0,-N,N); uv=np.stack(np.broadcast_arrays(s[:,None],v[None],hw,L),-1); return P,N,uv,seed,1-smooth(clamp((us-.45)/.30)),(0. if i else smooth(clamp((haul-.50)/.40)))
def _mesh(S,name,T,P,N,uv,off=(0,0),**u):
    p,_=_prog(S,'flap',FF,FV,False); q=(P[...,:2]+P[...,2:]*np.array(off))*T.r; q=(q+np.array([T.x,T.y]))@T.A.T+T.b; r,c=P.shape[:2]; d=np.concatenate([q/np.array([S.w/2,-S.h/2]),P,N,uv],-1).reshape(-1,12).astype('f4')
    o=np.argsort((P[:-1,:,2].mean(1)+P[1:,:,2].mean(1)),kind='stable'); j=(o[:,None]*c+np.arange(c-1)[None]).ravel(); ix=np.stack([j,j+1,j+c,j+1,j+c+1,j+c],1).astype('i4'); g=S._gl; vb,ib=g.buffer(d.tobytes()),g.buffer(ix.tobytes()); names=[('2f','pos'),('3f','P3'),('3f','nor'),('4f','uv')]; va=g.vertex_array(p,[(vb,' '.join(a if b in p else a.replace('f','x4') for a,b in names),*[b for a,b in names if b in p])],ib); _set(S,p,u); S._cur.use(); va.render(); va.release(); vb.release(); ib.release()
def _geo(S,x,y,r,z,op,grow,shut,zp,reach,cracks,arc=0.):
    T=Tear(); T.x,T.y,T.r,T.z=float(x),float(y),float(r),z; T.A,T.b=_aff(S,z); T.op=max(op,1e-4); T.G=1+grow*(GROW-1); T.Gw=T.G**.55; T.shut=float(shut); T.zp=float(zp); T.R=r*math.sqrt(abs(np.linalg.det(T.A))); ya,yb,_y,xl,xr,xc=_rows(); c0=T.A@np.array([x,y],float)+T.b; T.c=(float(c0[0]),float(c0[1])); A=T.A*r
    L=(np.full(8,reach) if reach>=2 else 1.06+(reach-1.06)*KJ)*cracks; w=WJ*(1+.25*(reach>=2)); T.L=L
    T.u=dict(sdf=_P(S)['sdf'],iA=np.linalg.inv(A),A_=A,c0=T.c,op=T.op,G=T.G,Gw=T.Gw,U=T.shut,zp=T.zp,YA=ya,YB=yb,pz=1/max(T.R*S.ss*T.op*T.Gw,1e-3),XL=xl.tolist(),XR=xr.tolist(),XC=xc.tolist(),aj=AJ.tolist(),pj=PH.tolist(),Lj=[float(v) for v in L],wj=[float(v*min(1,op*1.6)) for v in w],arc=float(arc))
    m=max(1.75,float(reach)*1.04 if cracks>0 else 0)*T.G*max(op,.0)+.02; m=max(m,(float(L.max())+.03) if cracks>0 else 0,.0); m=max(m,(LAM*2.4) if shut>0 else 0); m=max(m,1.75*T.op*T.G); e=m*r; h=np.array([[x-e,y-e],[x+e,y-e],[x-e,y+e],[x+e,y+e]])@T.A.T+T.b; T.box=(h[:,0].min()-4,h[:,1].min()-4,h[:,0].max()+4,h[:,1].max()+4); return T
def tear(S,x,y,r,t,glow=1.,open=1.,shut=0.,grow=0.,ring=1.,snap=1.,ringhot=0.,between=None,behind=None,flaps=1.,haul=0.,cracks=1.,reach=1.62,amb=(1.,.985,.95),spill=1.,shadow=1.,band=1.,zip=0.,white=0.,side=1.,N=30,sp=None,pw=1.,ringw=1.,z=0,thick=1.,arc=0.):
    """The tear, painted over the picture so far. (x,y) its middle, r its mean radius (stage units). Returns a Tear (mask, light, edge(f), pt(ux,uy)).
    glow     1 the blaze of s10, .25 low slow embers, 0 out. May be a function of time: use that when it changes during the shot.
    open     0..1 from a pinhole to the whole outline; the cracks run ahead
    grow     0..1 torn on, 1.9 times as wide, the same features
    shut     0..1 pulled together to a seam; zip 0: everywhere at once, 1..2: from the top down
    ring     0..1 his gold circle, drawn clockwise from the top; snap 0 whole, 1 broken; ringhot 0..1 burning gold as in s09
    between  function: draws figures (same camera) before the light and behind the torn edge. behind: a kept group instead of the flames
    haul     0..1 the great flap is dragged over the light. flaps, cracks, spill (light on the page round it), shadow, band (width of the raw skin): strength
    amb      colour of the light that falls on the skin from outside: make it darker in a dark picture"""
    P=_P(S); op=clamp(float(open)); shut=clamp(float(shut)); shut=.90*shut+.10*smooth(clamp((shut-.86)/.14))
    cr=float(cracks)*(1. if op>=1 else smooth(clamp(op*2.2))); T=_geo(S,x,y,r,z,max(op,.001)**1.0,float(grow),shut,float(zip),float(reach),cr,arc); g_=float(glow(t)) if callable(glow) else float(glow)
    with S.group(keep=True) as F:
        if behind is None: flames(S,x,y,r*max(T.op,.15)*T.G,t,glow,white,side,N,sp,.85,pw,z,1/(1-.86*smooth(shut)),.8*smooth(clamp((shut-.62)/.3)))
        else: S.layer(behind)
    F['tex'].build_mipmaps(); B=F
    if between is not None:
        with S.group(keep=True) as B: S.layer(F); between()
    with S.group(keep=True) as M: _pass(S,'mask',MASKF,T.u,T.box)
    T.mask=M['tex']; T.light=F['tex']; T.glow=g_; T.group=M; T.F=F; T.lod=math.log2(max(T.R*T.op*T.G*S.ss*.42,2.)); S.hm=M
    un=grab(S); pr=1/max(T.R*S.ss,1e-3)
    _pass(S,'edge',EDGE,dict(T.u,under=un,beh=B['tex'],fla=F['tex'],vel=P['vel'],amb=tuple(map(float,amb)),spill=float(spill),ring=float(ring),snap=float(snap),rhot=float(ringhot),rw=float(ringw),band=float(band)*(1 if op>=1 else .5+.5*op),shk=float(shadow),llod=T.lod,fin=float(smooth(clamp((T.R*T.op-60)/160))),thick=float(thick),ringr=RING,LD=(.62,.78)),T.box)
    if flaps>0 and T.op*T.R>12:
        k=smooth(clamp(op*1.15-.1)); ms=[_flap(S,T,i,t,k,float(haul)) for i in range(len(FLAPS))]; u=dict(vel=P['vel'],fla=F['tex'],under=un,amb=tuple(map(float,amb)),llod=T.lod,A_=T.u['A_']*T.op*T.G,c0=T.c,pz=pr/T.op,Uu=T.shut); ms=[m_ for m_ in ms if m_[4]>.004]; fl=float(flaps)
        with S.group(keep=True) as H:
            S._gl.blend_equation=moderngl.MAX; S._gl.blend_func=(moderngl.ONE,moderngl.ONE)
            for a,n,uv,sd,fd,ov in ms: _mesh(S,'flap',T,a,n,uv,off=(.42,.70),seed=sd,mode=1.,fade=fd*fl,over=ov,**u)
            S._gl.blend_equation=moderngl.FUNC_ADD
        _pass(S,'flapsh',FLAPSH,dict(tex=H['tex'],mk=M['tex'],k=.52*shadow),T.box,'over')
        S._gl.blend_func=BL['over']
        for a,n,uv,sd,fd,ov in ms: _mesh(S,'flap',T,a,n,uv,seed=sd,mode=0.,fade=fd*fl,over=ov,**u)
    return T
# ---------------------------------------------------------------- something BEHIND the page
GB='''#version 430
in vec2 v; out vec4 o; uniform sampler2D tex; uniform vec2 dir; uniform float lod,src; void main(){ vec4 s=vec4(0.); float w=0.; for(int i=-9;i<=9;i++){ float g=exp(-float(i*i)/28.); vec4 c=textureLod(tex,v+dir*float(i),lod); if(src>.5) c=vec4(c.a,dot(c.rgb,vec3(.3,.6,.1)),0.,0.); s+=c*g; w+=g; } o=s/w; }'''
HT='''#version 430
'''+LIB+'''
in vec2 v; out vec4 o; uniform sampler2D b0,b1,b2,b3; uniform float seed,amt,wr,det; uniform vec2 O;
vec4 cub(float x){ vec4 n=vec4(1,2,3,4)-x; vec4 s=n*n*n; float a=s.x,b=s.y-4.*s.x,c=s.z-4.*s.y+6.*s.x; return vec4(a,b,c,6.-a-b-c)/6.; }
vec2 bic(sampler2D t,vec2 u){ vec2 z=vec2(textureSize(t,0)); u=u*z-.5; vec2 f=fract(u); u-=f; vec4 x=cub(f.x),y=cub(f.y); vec4 c=u.xxyy+vec4(-.5,1.5,-.5,1.5); vec4 s=vec4(x.xz+x.yw,y.xz+y.yw); vec4 q=c+vec4(x.yw,y.yw)/s; q/=z.xxyy; float sx=s.x/(s.x+s.y),sy=s.z/(s.z+s.w); return mix(mix(texture(t,q.yw).rg,texture(t,q.xw).rg,sx),mix(texture(t,q.yz).rg,texture(t,q.xz).rg,sx),sy); }
void main(){ vec2 a0=bic(b0,v),a1=bic(b1,v),a2=bic(b2,v),a3=bic(b3,v); vec2 px=vec2(1./1920.,1./1080.); vec2 q=vec2(v.x*1920.,(1.-v.y)*1080.)-O;
 // the skin lies tight over the thing and hangs from it like a tent
 float h0=.12*smoothstep(.10,.95,a0.r)+.30*a1.r+.52*a2.r+.62*a3.r; h0+=det*(a0.g-a1.g)*.55*smoothstep(.3,.9,a0.r);
 // tension folds: noise combed along the pull of the skin, away from the thing
 float e=22.; vec2 g=vec2(bic(b3,v+vec2(e*px.x,0.)).r-bic(b3,v-vec2(e*px.x,0.)).r,bic(b3,v-vec2(0.,e*px.y)).r-bic(b3,v+vec2(0.,e*px.y)).r)*1.3+vec2(bic(b2,v+vec2(e*px.x,0.)).r-bic(b2,v-vec2(e*px.x,0.)).r,bic(b2,v-vec2(0.,e*px.y)).r-bic(b2,v+vec2(0.,e*px.y)).r); float gl=length(g); vec2 d=g/max(gl,1e-5);
 float n=0.,w=0.; for(int i=-9;i<=9;i++){ vec2 p=q+d*float(i)*17.; float k=1.-abs(float(i))/10.; n+=k*(vnoise(p*.019+seed)*.66+vnoise(p*.047+seed+9.)*.34); w+=k; } n=(n/w-.5)*3.4; float r=1.-abs(n)*2.6; r=smoothstep(-.35,1.,r); 
 float env=smoothstep(.02,.22,a2.r+.7*a3.r)*(1.-.92*smoothstep(.25,.85,a0.r))*smoothstep(.004,.04,gl); float h=h0+wr*.115*r*env; o=vec4(h,h0,a0.r,a1.r); }'''
BU='''#version 430
'''+LIB+'''
in vec2 v; out vec4 o; uniform sampler2D under,ht; uniform float amt,hgt,thin,crk,seed,hat,pxs; uniform vec2 LD,O; uniform vec3 amb;
vec2 GR(vec2 px,int k,float e){ vec4 a=texture(ht,v+vec2(e*px.x,0.)),b=texture(ht,v-vec2(e*px.x,0.)),c=texture(ht,v-vec2(0.,e*px.y)),d=texture(ht,v+vec2(0.,e*px.y)); return (k==0?vec2(a.x-b.x,c.x-d.x):vec2(a.y-b.y,c.y-d.y))/(2.*e); }
void main(){ vec2 px=vec2(1./1920.,1./1080.); vec4 H=texture(ht,v); if(H.x<.003){ o=textureLod(under,v,0.); return; } float K=hgt*amt; vec2 g=GR(px,0,1.6)*K,g0=GR(px,1,3.)*K; float L=length(g0);
 vec2 sh=g*K*.22; sh*=min(1.,60./max(length(sh),1e-3)); vec4 c=textureLod(under,v+vec2(sh.x,-sh.y)*px,0.); float al=c.a; vec3 k=c.rgb/max(al,1e-3); vec2 q=vec2(v.x*1920.,(1.-v.y)*1080.)-O;
 vec3 key=normalize(vec3(LD,.86)); vec3 N=normalize(vec3(-g*1.05,1.)),N0=normalize(vec3(-g0*1.05,1.)); float l=max(dot(N,key),0.)/key.z,l0=max(dot(N0,key),0.)/key.z; float in_=smoothstep(.35,.75,H.z);
 // the shadow it throws, and the groove round it
 float cs=0.; for(int i=1;i<=9;i++){ float f=float(i)*9.; float hh=texture(ht,v+vec2(LD.x,-LD.y)*px*f).y; cs=max(cs,(hh-H.y)*K-f*.52); } cs=smoothstep(0.,14.,cs);
 float gro=smoothstep(.04,.26,H.w-H.z*.8)*(1.-in_); float f=l>1.?1.+(l-1.)*.62:mix(1.,l,.96); f*=1.-.46*cs; f*=1.-.34*gro*amt; vec3 x=k*mix(vec3(.30,.21,.30),vec3(1.),clamp(f,0.,1.))*max(f,.34); x=x*(1.+.0*f)+k*vec3(1.,.90,.72)*max(f-1.,0.)*.30; x+=vec3(1.,.92,.78)*pow(max(dot(N,normalize(key+vec3(0.,0.,1.))),0.),60.)*.10*clamp(L*2.,0.,1.);
 // engraved shade: lines that ride over the form
 float f0=min(l0,1.3)*(1.-.5*cs); float hv=dot(q,vec2(.52,.85))*.145+H.y*K*.060+.6*vnoise(q*.02),fw=.145*pxs*1.7+.02; float sd=clamp(1.04-f0,0.,1.); float w=mix(-.16,.62,smoothstep(.10,.80,sd))*(.84+.32*vnoise(q*.11)); float ln=smoothstep(w+fw,w-fw,abs(fract(hv)-.5)*2.); x*=mix(vec3(1.),vec3(.40,.31,.38),ln*hat);
 // light from behind leaks round the thing; the thing itself stands dark in it
 vec3 V=mix(vec3(.36,.16,1.05),vec3(.86,.18,.92),smoothstep(.42,.72,vnoise(q*.006+seed))); V=mix(V,vec3(.10,.55,1.1),smoothstep(.55,.75,vnoise(q*.005+seed+20.))*.7); float lk=smoothstep(.16,.42,H.w)*smoothstep(.62,.18,H.z)*thin*amt*smoothstep(.36,.66,vnoise(q*.0075+seed+5.))*1.25; float lh=abs(fract(dot(q,vec2(.85,-.52))*.12+.5*vnoise(q*.03))-.5)*2.; x=mix(x,V*(.30+.80*dot(k,vec3(.33))),smoothstep(lk+.12*pxs,lk-.12*pxs,lh*.92)*.72*step(.03,lk)); x*=1.-.16*thin*amt*in_;
 // where it pushes hardest the skin breaks
 if(crk>.001){ vec2 s=q+14.*vec2(vnoise(q*.045+seed)-.5,vnoise(q*.045+40.)-.5)+5.*vec2(vnoise(q*.16+seed)-.5,vnoise(q*.16+40.)-.5); float r=abs(vnoise(s*.0125+seed*3.)-.5+.55*sin(dot(s,vec2(.83,.56))*.0125+seed*2.))+.05*abs(vnoise(s*.05+seed)-.5); float gr=.0195; float ten=smoothstep(.45,.95,H.z)*smoothstep(.36,.78,vnoise(s*.0065+seed*7.+3.)+.12*crk); float wd=crk*.074*ten*(.55+.9*vnoise(s*.03+2.)); float d=(r-wd)/gr,hw=wd/gr; float aa=pxs*.7; if(hw>.35){ float lw=min(hw*.75,5.)*(.6+.7*vnoise(q*.10)); float lip=smoothstep(lw+aa,lw-aa,d); x=mix(x,vec3(.94,.86,.73)*amb*clamp(f,.60,1.10)+V*.16,lip*.95); x=mix(x,vec3(.12,.06,.06),smoothstep(1.1,.3,abs(d-lw))*.6); float op=smoothstep(aa,-aa,d); float st=abs(fract(dot(q,vec2(.80,-.60))*.16+.8*vnoise(q*.04))-.5)*2.; vec3 fl=mix(V*1.1,vec3(1.02,.985,1.09),smoothstep(.45,1.,-d/9.)); fl=mix(fl,fl*vec3(.34,.26,.56),smoothstep(.42,.22,st)*.85*smoothstep(1.2,2.4,-d)); x=mix(x,fl,op); x=mix(x,vec3(.08,.03,.12),smoothstep(1.2+aa,.4,abs(d))*.9); } }
 float a1=max(al,0.); o=vec4(x*a1,a1); }'''
def _rt(S,k,w,h):
    P=_P(S); 
    if k not in P: t=S._gl.texture((w,h),4,dtype='f2'); t.repeat_x=t.repeat_y=False; P[k]=S._gl.framebuffer([t])
    return P[k]
def bulge(S,shape,amount=1.,x=0,y=0,h=None,height=1.,crack=0.,thin=.5,wrinkle=1.,hatch=.6,detail=.5,light=(-.62,-.78),amb=(1.,.96,.90),seed=0.,z=0,**fx):
    """Something behind the page pushes against it. The picture painted so far on this layer is stretched over the silhouette, shaded, creased and hatched.
    shape    a function that draws the figure(s) (any sprites or puppets, any camera; only the silhouette and a little of its drawing count), or a kept group, or a picture file / texture (then x, y, h, rot, flip ... as in S.sprite)
    amount   0..1 how hard it pushes. Several things at once: draw them in one function, each with its own opacity, that is its own push
    height   how far it comes out, 1 = about 90 units. Big things (a head that fills the frame) 1.5, fingers .6
    crack    0..1 the skin breaks where it is tightest, light inside. thin 0..1 violet light leaks through the stretched skin round the thing
    wrinkle, hatch, detail (how much of the drawing inside the silhouette shows as relief): strength"""
    amount=float(amount)
    if amount<=.004: return
    if isinstance(shape,dict): g=shape
    else:
        with S.group(keep=True) as g:
            if callable(shape): shape()
            else: S.sprite(shape,x,y,h=h,z=z,**fx)
    P=_P(S); g['tex'].build_mipmaps(); cur=S._cur; gl=S._gl; gl.disable(moderngl.BLEND); k0=math.log2(S.ss)
    for i,(w,hh,lod) in enumerate(((960,540,1.),(480,270,2.),(240,135,3.),(120,68,4.))):
        a,b=_rt(S,f'bA{i}',w,hh),_rt(S,f'bB{i}',w,hh); sp=(.95,1.25,1.7,2.5)[i]; p,va=_prog(S,'gb',GB)
        a.use(); g['tex'].use(0); p['tex']=0; p['dir']=(sp/w,0.); p['lod']=float(max(0,lod+k0-.5)); p['src']=1.; va.render(moderngl.TRIANGLE_STRIP); b.use(); a.color_attachments[0].use(0); p['dir']=(0.,sp/hh); p['lod']=0.; p['src']=0.; va.render(moderngl.TRIANGLE_STRIP)
    c0=S.project(0,0,z); O=(c0[0]+S.w/2,c0[1]+S.h/2); H=_rt(S,'bH',S.w,S.h); H.use(); p,va=_prog(S,'ht',HT); _set(S,p,dict({f'b{i}':P[f'bB{i}'].color_attachments[0] for i in range(4)},seed=float(seed),wr=float(wrinkle),det=float(detail),O=O)); va.render(moderngl.TRIANGLE_STRIP); gl.enable(moderngl.BLEND)
    S._cur=cur; un=grab(S); ld=np.array(light,float); ld/=max(np.hypot(*ld),1e-6)
    _pass(S,'bulge',BU,dict(under=un,ht=H.color_attachments[0],amt=amount,hgt=92.*float(height),thin=float(thin),crk=float(crack),seed=float(seed),hat=float(hatch),pxs=1/S.ss,LD=(float(ld[0]),float(ld[1])),O=O,amb=tuple(map(float,amb))))
    return g
def hand(S,x,y,h,n=5,spread=1.,curl=0.,claw=0.,rot=0.,wrist=1.,flip=False,z=0,**fx):
    """a drawn hand, only to be pushed up under the page with bulge(): n fingers (5, or 7 to 9 for something that is not a man), spread 0..1.3, curl 0..1 (fingers bend, a fist at 1), claw 0..1 (pointed nails), wrist: length of the arm. (x,y) = middle of the palm, h = from the finger tips to the wrist"""
    import skia
    k=h/1000.; q=lambda v,m:round(v*m)/m; spread,curl,claw=q(spread,12),q(curl,12),q(claw,4)
    def fn(c):
        c.scale(k,k); 
        def cap(a,b,r0,r1,g):
            a,b=np.array(a,float),np.array(b,float); d=b-a; L=max(np.hypot(*d),1e-3); d/=L; e=np.array([-d[1],d[0]]); p=skia.Path(); p.moveTo(*(a+e*r0)); p.lineTo(*(b+e*r1)); p.lineTo(*(b-e*r1)); p.lineTo(*(a-e*r0)); p.close(); t=skia.Paint(Color4f=skia.Color4f(g,g,g,1),AntiAlias=True); c.drawPath(p,t); c.drawCircle(*map(float,a),r0,t); c.drawCircle(*map(float,b),r1,t)
        cap((0,120),(0,120+560*wrist),118,150,.35); cap((-60,60),(70,60),150,140,.45); cap((-70,-30),(90,-40),120,105,.55)
        for i in range(n):
            th=n>=5 and i==0; u=(i-(n-1)/2)/max((n-1)/2,1); a=math.radians((-72 if th else 12+u*34*(1 if n<6 else 1.35))*(.35+.65*spread)-8); L=(300 if th else 430*(1-.16*u*u-.05*u))*(1-.62*curl); b=np.array([-120.,40.]) if th else np.array([u*150+14,-90+30*u*u]); d=np.array([math.sin(a),-math.cos(a)]); r=(50 if th else 44)*(1 if n<6 else .80); j=(.0,.42,.74,1.); bend=math.radians((10 if u<0 else -8)*(1-curl)); q0=b
            for m in range(3):
                q1=q0+d*L*(j[m+1]-j[m]); cap(q0,q1,r*(1-.10*m),r*(.90-.10*m),.55+.10*m); t=skia.Paint(Color4f=skia.Color4f(1,1,1,1),AntiAlias=True); c.drawCircle(*map(float,q0),r*(.86-.08*m),t); co,si=math.cos(bend),math.sin(bend); d=np.array([d[0]*co-d[1]*si,d[0]*si+d[1]*co]); q0=q1
            if claw>0: e=np.array([-d[1],d[0]]); p=skia.Path(); p.moveTo(*(q0+e*r*.66)); p.quadTo(*(q0+d*r*1.6+e*r*.7),*(q0+d*(r*1.2+150*claw)-e*r*.2)); p.quadTo(*(q0+d*r-e*r*.7),*(q0-e*r*.66)); p.close(); c.drawPath(p,skia.Paint(Color4f=skia.Color4f(1,1,1,1),AntiAlias=True))
    S.draw2d(fn,key=('tearhand',n,spread,curl,claw,round(wrist,1),round(h)),w=int(h*1.7),h=int(h*1.9),x=x,y=y,z=z,rot=rot,flip=flip,**fx)
def small(S,x,y,r,t,**k):
    """the same tear far away in a sky (s11, s12), r 25..160: fewer and larger tongues, wider skin, bolder circle. Takes everything tear() takes"""
    q=dict(N=18,band=1.35,ringw=1.9,spill=.7,thick=1.3,reach=1.55); q.update(k); return tear(S,x,y,r,t,**q)
SKINF=EDGE[EDGE.index('vec3 skin(vec2 c)'):EDGE.index('void main()')]
CRACK='#version 430\n'+LIB+"""
in vec2 v; out vec4 o; uniform sampler2D under,fla,vel; uniform vec4 pt[48]; uniform int n; uniform mat2 iA; uniform vec2 c0; uniform float pz,fin,llod,lip,spill,shk,op,glo,W0; uniform vec3 amb;
"""+SKINF+"""
vec2 D2(vec2 q){ float d=1e9,u=0.; for(int i=0;i<n-1;i++){ vec2 a=pt[i].xy,b=pt[i+1].xy,e=b-a; float h=clamp(dot(q-a,e)/max(dot(e,e),1e-6),0.,1.); float w=mix(pt[i].z,pt[i+1].z,h); float k=length(q-a-e*h)-w; if(k<d){ d=k; u=w; } } return vec2(d,u); }
void main(){ vec2 s=(vec2(v.x,1.-v.y)-.5)*vec2(1920.,1080.); vec2 q=iA*(s-c0); vec4 pg=textureLod(under,v,0.); float ga=pg.a; vec3 col=pg.rgb/max(ga,1e-3); vec2 c=q/W0*.16; vec2 dd=D2(q+W0*(vec2(vnoise(c*9.),vnoise(c*9.+30.))-.5)*.5); float rg=((vnoise(c*24.)-.5)*.34+(vnoise(c*70.+3.)-.5)*.17+(vnoise(c*190.)-.5)*.07)*W0*min(1.,dd.y/W0*2.+.15); float d=dd.x+rg; float big=clamp(dd.y/W0*1.3,0.,1.); float L=lip*W0*(.12+.36*smoothstep(.3,.8,vnoise(c*5.+7.))+.22*vnoise(c*21.)+.10*(vnoise(c*80.)-.5))*big; float aa=pz*.9;
 vec3 Lc=textureLod(fla,v,llod).rgb; float bo=d-L; vec2 of=vec2(.30,.50)*W0*.5; vec2 ds=D2(q-of); col*=1.-shk*.60*smoothstep(W0*.42,-W0*.2,ds.x-L*.9)*vec3(.92,1.,.90)*step(1e-4,dd.y);
 float dist=max(bo,0.)/W0; float ln=abs(fract(dot(q,vec2(.83,-.55))/W0*2.1+.5*vnoise(c*7.))-.5)*2.; float wd=.8*exp(-dist/1.1)-.10; float aw=pz/W0*4.4; { float k_=spill*.72*smoothstep(wd+aw,wd-aw,ln)*exp(-dist/1.8)*big; vec3 Lv=mix(Lc,Lc*vec3(.62,.34,1.05),.6); col=col*(1.-.62*k_)+Lv*(col*1.05+.03)*k_; }
 float cov=smoothstep(aa,-aa,bo)*step(1e-4,L); vec3 k=skin(c); float e=W0*.05; vec2 g=normalize(vec2(D2(q+vec2(e,0.)).x-dd.x,D2(q+vec2(0.,e)).x-dd.x)+1e-6); float face=dot(g,vec2(-.62,-.78)); k*=amb*(1.+.24*face*exp(-max(d,0.)/W0*4.)); k*=1.-.55*smoothstep(.10*W0,.02*W0,-bo)*step(face,.3); k+=Lc*(k*.95+.05)*.75*exp(-max(d,0.)/W0*4.); k=mix(k,vec3(1.02,.96,.98)*(.4+.6*Lc/max(max(Lc.r,max(Lc.g,Lc.b)),.05)),smoothstep(.10*W0,.03*W0,d)*.7*glo); col=mix(col,k,cov); ga=max(ga,cov);
 float ho=smoothstep(aa,-aa,d)*step(1e-4,dd.y); vec3 f=textureLod(fla,v,0.).rgb; float T_=W0*(.14+.12*vnoise(c*22.))*(1.-.5*smoothstep(-.2,.8,face)); float kk=clamp(-d/T_,0.,1.); vec3 w=mix(vec3(.24,.135,.085),vec3(.58,.40,.26),smoothstep(-.3,.9,-face))*(.6+.6*vnoise(vec2(d/W0*30.,c.x*20.)))*amb+Lc*.6*smoothstep(.4,1.,kk); vec3 x=mix(w,f,smoothstep(1.-pz/T_*1.5,1.,kk)); col=mix(col,x,ho); ga=max(ga,ho); o=vec4(col*ga,ga); }"""
def crack(S,points,t,open=1.,run=1.,width=26.,glow=1.,seed=1,jag=1.,lip=1.,spill=1.,shadow=1.,amb=(1.,.985,.95),center=None,r=None,z=0,sp=None,white=0.,N=42):
    """A crack with the same light in it (the valley of s15). points: the way it runs, 2..20 stage points. run 0..1 how far it has got, open 0..1 how wide it gapes, width = half its width in the middle (a number, or one for every point: near is wide, far is thin).
    center, r: where the flames behind it have their heart, and their radius (default: under the middle of the crack). Returns the points of its middle line."""
    if run<=0 or open<=0: return None
    from .page import resample
    P=np.asarray(points,float); w=np.broadcast_to(np.asarray(width,float),(len(P),)); s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; L=s[-1]; u=np.linspace(0,1,48); q=np.stack([np.interp(u*L,s,P[:,i]) for i in(0,1)],1); wi=np.interp(u*L,s,w); R=np.random.default_rng(seed); T=np.gradient(q,axis=0); T/=np.maximum(np.hypot(*T.T),1e-6)[:,None]; nn=np.stack([-T[:,1],T[:,0]],1); a=np.zeros(48)
    for m,k in ((5,1.),(11,.62),(23,.42)): a+=np.interp(u,np.linspace(0,1,m+1),R.normal(size=m+1))*k
    a*=np.clip(np.minimum(u,1-u)*12,0,1); q=q+nn*(a*wi*1.0*jag)[:,None]; e=np.clip((run-u)/.22,0,1)**.75*np.clip(u/.06,0,1)**.6*np.where(run>=1,np.clip((1-u)/.16,0,1)**.8,1); W=wi*open*e*(.72+.28*np.interp(u,np.linspace(0,1,13),R.random(13)))
    A,b=_aff(S,z); k=math.sqrt(abs(np.linalg.det(A))); c=q[24] if center is None else np.asarray(center,float); rr=(max(float(w.max())*3.4,L*.10) if r is None else r)
    with S.group(keep=True) as F: flames(S,c[0],c[1],rr,t,glow,white,1.,N,sp,.85,1.,z)
    F['tex'].build_mipmaps(); W0=float(wi.max()); un=grab(S); h=q@A.T+b; m=W0*k*5+12; box=(h[:,0].min()-m,h[:,1].min()-m,h[:,0].max()+m,h[:,1].max()+m)
    p,_=_prog(S,'crack',CRACK); p['pt'].write(np.concatenate([q,W[:,None],u[:,None]],1).astype('f4').tobytes()); g=float(glow(t)) if callable(glow) else float(glow)
    _pass(S,'crack',CRACK,dict(under=un,fla=F['tex'],vel=_P(S)['vel'],n=48,iA=np.linalg.inv(A),c0=(float(b[0]),float(b[1])),pz=1/(k*S.ss),W0=W0,fin=1.,llod=float(max(0,math.log2(max(W0*k*S.ss*2.,1.)))),lip=float(lip),spill=float(spill),shk=float(shadow),op=float(open),glo=clamp(g),amb=tuple(map(float,amb))),box); return q
# ---------------------------------------------------------------- light from the tear on figures near it
LIT="""
uniform sampler2D g,fla; uniform vec2 L; uniform vec3 amb; uniform float rw,k,llod,rr,dark; uniform vec2 lp;
float A(vec2 v){ return textureLod(g,v,0.).a; }
vec4 image(vec2 p){ vec2 q=vec2(p.x*540.,-p.y*540.),v=(p/vec2(R.x/R.y,1.)+1.)*.5; vec4 c=textureLod(g,v,0.); if(c.a<.004) return vec4(0.); vec3 x=c.rgb/c.a; vec2 d=L-q; float D=length(d); d/=D+1e-3; vec2 n=vec2(d.x,-d.y)/vec2(1920.,1080.); float s=0.,o=0.; for(int i=1;i<=6;i++){ float f=float(i)/6.; s+=1.-A(v+n*rw*f); o+=1.-A(v+n*rw*5.*f*(.6+.8*vnoise(q*.05))); } s/=6.; o/=6.;
 vec3 Lc=textureLod(fla,lp,llod).rgb; float at=k/(1.+pow(D/(rr*1.5),2.)); float h=abs(fract(dot(q,vec2(.52,.85))*.16+.5*vnoise(q*.03))-.5)*2.; float st=smoothstep(o*1.5+.1,o*1.5-.1,h); vec3 y=x*amb*(1.-dark*(1.-o)*k); y+=Lc*(x*.95+.06)*at*(1.0*st+.35*o); y=mix(y,mix(vec3(1.),Lc/max(max(Lc.r,max(Lc.g,Lc.b)),.05),.45)*min(1.1,.35+dot(Lc,vec3(.6))),smoothstep(.25,.75,s)*clamp(at*1.6,0.,1.)*.85); return vec4(y,c.a); }"""
def lit(S,g,T,k=1.,amb=(1,1,1),rim=4.,dark=.18):
    """paint a kept group (figures near the tear) with the light of the tear on the sides that look to it: a crisp thin edge and strokes, no glow. Use instead of S.layer(g)"""
    a=T.c; S.shader(LIT,dict(g=g['tex'] if isinstance(g,dict) else g,fla=T.light,L=T.c,amb=tuple(map(float,amb)),rw=float(rim),k=float(k)*clamp(T.glow*1.6),llod=T.lod,rr=T.R*T.op*T.G,dark=float(dark),lp=(a[0]/S.w+.5+.0,.5-(a[1]+.55*T.R*T.op*T.G)/S.h)))
# ---------------------------------------------------------------- the sewing
def stitch(T,i,n=7):
    """the two needle holes of stitch i (stage positions, moving with the skin): left, right"""
    v=(i+.5)/n; y=-.93+1.86*v; f=lambda s,yy:np.array(T.pt(s*(math.sqrt(max(0,1-(yy/1.05)**2))+.17),yy)); return f(-1,y-.03),f(1,y+.05)
def shut_for(k,n=7):
    """how far the tear is shut when k of n stitches are pulled tight; use with zip=1.5: tear(...,shut=shut_for(k),zip=1.5)"""
    return clamp(k/n)
def sew(S,T,k,n=7,width=None,z=0):
    """Few, large stitches of the red thread, from the top down. k = 0..n stitches done (2.5 = the third is half way across). Draw it after tear(...). Returns (x,y,angle) of the end of the thread: the needle (the Marotte) goes there"""
    from .page import thread,A as PA
    w=width or T.r*.034; k=max(0.,min(float(k),n)); P=[]; 
    for i in range(n): a,b=stitch(T,i,n); P+=[a,b]
    m=k*2; d=int(m); f=m-d; end=(*P[0],0.)
    if k<=0: return end
    for p in P[:min(d+1,2*n)]: S.sprite(PA+'prick.png',p[0],p[1],w=w*4.2,z=z)
    for i in range(min(d+1,2*n-1)):
        a,b=P[i],P[i+1]; u=np.linspace(0,1,9)[:,None]; L=np.hypot(*(b-a)); taut=1. if i<d-1 else .35; q=a+(b-a)*u+np.array([0,1.])*np.sin(np.pi*u)*L*.10*(1-taut)
        if i<d or f>.02: r=thread(S,q,1. if i<d else f,width=w*(1. if i%2==0 else .72),fray=i>=d,z=z,tint=(1,1,1) if i%2==0 else (.72,.62,.64),shadow=.38 if i%2==0 else .2); end=r
    return end
# ---------------------------------------------------------------- the page of scenes 17 and 18
SEAT_Y=372.; WIDE=(0.,80.,.4655)                # the ruled line he sits on; the camera (x, y, zoom) of s09 at 26.1 to 26.8 s (film 4:01)
PG='#version 430\n'+LIB+"""
in vec2 v; out vec4 o; uniform mat2 iA; uniform vec2 c0; uniform float zoom; uniform sampler2D sheet,plain,bord,fig,und; uniform int hasf; uniform vec4 pool; uniform vec3 dark,warm; uniform float night,relief,rags,frm,circ,gy,shk,soft,heal; uniform vec2 ldir,soff;
float N2(vec2 w){ return vnoise(w*.0021+vec2(4.5,2.6))+.45*vnoise(w*.0052+vec2(8.2,10.4)); }
float FA(vec2 w){ vec2 s=inverse(iA)*w+c0; vec2 u=vec2(s.x/1920.+.5,.5-s.y/1080.); if(u.x<0.||u.y<0.||u.x>1.||u.y>1.) return 0.; return textureLod(fig,u,0.).a; }
void main(){ vec2 s=(vec2(v.x,1.-v.y)-.5)*vec2(1920.,1080.); vec2 w=iA*(s-c0); vec4 un=textureLod(und,v,0.); vec2 su=(w-vec2(-1650.,-1080.))/vec2(3300.,2320.); vec2 dx=dFdx(w),dy=dFdy(w); if(su.x<0.||su.y<0.||su.x>1.||su.y>1.){ o=un; return; } vec4 sh=textureGrad(sheet,su,dx/vec2(3300.,2320.)*.75,dy/vec2(3300.,2320.)*.75); vec3 c=sh.rgb/max(sh.a,.02);
 vec2 k=vec2(2500.,1520.); vec2 pu=(w-vec2(0.,160.)+vec2(1500.,760.))/k; float px=length(dx); vec2 bx=abs(w)-vec2(975.,555.); float ins=max(bx.x,bx.y); 
 vec4 pl=textureGrad(plain,pu,dx/k*.75,dy/k*.75); vec3 pc=pl.rgb/max(pl.a,.02); vec2 e=ldir*1.15/k; float em=dot(textureGrad(plain,pu+e,dx/k,dy/k).rgb-textureGrad(plain,pu-e,dx/k,dy/k).rgb,vec3(.333)); pc*=1.+em*relief; pc*=1.+.05*(vnoise(w*1.9)-.5)+.05*(vnoise(w*.9)-.5); float edg=ins+7.*(vnoise(w*.05)-.5); float inside=smoothstep(px,-px,ins);
 // where the picture was: the skin is scraped, paler, with a line of old paint along the frame and a few crumbs of colour
 float near_=smoothstep(-95.,-4.,ins); float fl=vnoise(w*.055+3.)*.6+vnoise(w*.16)*.3+vnoise(w*.5)*.1; float cr=smoothstep(.80-.29*near_*near_,.812-.29*near_*near_,fl)*step(.42,vnoise(w*.006+9.)+.34*near_); float hu=vnoise(w*.0045+20.); vec3 pig=hu<.36?vec3(.10,.17,.36):hu<.50?vec3(.20,.11,.07):hu<.66?vec3(.66,.24,.09):vec3(.50,.36,.14); pig*=.75+.5*vnoise(w*.3); pc=mix(pc,pig,cr*.88*rags*(1.-heal)); pc*=1.-.14*rags*smoothstep(-60.,-8.,ins)*vnoise(w*.03); 
 c*=vec3(.985,1.,1.045); pc*=vec3(1.,.968,.925); c=mix(c,pc,inside);
 // rags of the border, the broken frame
 float r=length(w-vec2(0.,80.)); float fz=abs(max(abs(w.x)-975.,abs(w.y)-555.)); float onf=step(max(abs(w.x)-994.,abs(w.y)-574.),0.)*step(0.,max(abs(w.x)-958.,abs(w.y)-538.)); vec2 bw=w; if(onf>.5){ float sg=floor((abs(w.x)>957.?w.y+3000.:w.x)/330.); vec2 h=hash22(vec2(sg,step(0.,w.x)+2.*step(0.,w.y)))-.5; bw-=h*11.*frm; }
 float ls=vnoise(w*.0038+4.)*.62+vnoise(w*.013+1.)*.28+vnoise(w*.05)*.10; float lose=ls+.22*smoothstep(1120.,900.,r)-.10; float kp=smoothstep(.515,.505,lose+.03*(vnoise(w*.2)-.5)); float kf=smoothstep(.60,.59,vnoise(w*.0052+13.)*.7+vnoise(w*.031)*.3); float kk=mix(1.,mix(kp,kf,onf),rags); vec2 bu=(bw-vec2(-1650.,-1080.))/vec2(3300.,2320.); vec4 bo=textureGrad(bord,bu,dx/vec2(3300.,2320.)*.75,dy/vec2(3300.,2320.)*.75); 
 float wear=1.-rags*.24*smoothstep(.45,.75,vnoise(w*.11)*.6+vnoise(w*.4)*.4); vec3 bc=bo.rgb/max(bo.a,.01); bc=mix(vec3(dot(bc,vec3(.3,.6,.1))),bc,1.-.06*rags); c*=1.-.13*bo.a*(1.-kk)*rags*(.6+.4*vnoise(w*.08)); /* the ghost of what is gone */ c=mix(c,bc,bo.a*kk*wear);
 // the great circle of scene 9, broken
 { float f=atan(w.x,80.-w.y); float hs=vnoise(vec2(f*2.2+8.,3.)); float gp=smoothstep(.34,.40,hs+.20*(vnoise(vec2(f*70.,r*.3))-.5)); float ed=abs(r-1000.-3.*(vnoise(vec2(f*9.,1.))-.5))-3.1; float kc=smoothstep(px,-px,ed)*gp*circ; vec3 au=mix(vec3(.45,.27,.07),vec3(.93,.68,.27),.5+.5*sin(f*3.+.6)*vnoise(w*.06)*1.4); c=mix(c,au,kc*.95); }
 // the light: the sheet is not flat; a warm pool on it, the corners in the dark
 vec2 d=vec2(26.,0.); vec2 gr=vec2(N2(w+d)-N2(w-d),N2(w+d.yx)-N2(w-d.yx)); float rk=dot(gr,ldir)*2.1; c*=1.+(rk>0.?.34:.60)*rk; vec2 pq=(w-pool.xy)/pool.zw; vec3 li=mix(dark,warm,exp(-dot(pq,pq))); c*=mix(vec3(1.),li,night);
 if(hasf>0){ float S_=0.; float j=hash12(gl_FragCoord.xy)*6.283; for(int i=0;i<14;i++){ float rr=sqrt((float(i)+.5)/14.)*soft; float a=float(i)*2.39996+j; S_+=FA(w-soff+vec2(cos(a),sin(a))*rr); } S_/=14.; float y=w.y-gy; float G=0.; if(y>-6.){ float yy=max(y,0.); float bl=3.+yy*.16; for(int i=0;i<18;i++){ float rr=sqrt((float(i)+.5)/18.)*bl; float a=float(i)*2.39996+j; vec2 q=vec2(cos(a),sin(a))*rr; G+=FA(vec2(w.x-yy*1.05+q.x,gy-8.-yy*1.75+q.y)); } G/=18.; G*=exp(-yy/210.)*smoothstep(-6.,4.,y); } c*=1.-max(S_*.36,G*.62)*shk*vec3(.78,.88,.95); }
 o=vec4(mix(un.rgb,c,sh.a),max(un.a,sh.a)); }"""
def _border(S):
    """leaves and frame of the page of s09 (kit/page.py, 'ivy'), painted once into assets/plates/tear/border.png"""
    f='assets/plates/tear/border.png'; q=os.path.join(ROOT,f)
    if not os.path.exists(q):
        from .page import page; from PIL import Image
        cam,sun=S.cam,S.sun; O=np.zeros((2900,4125,4),np.float32); k=1.25; nx,ny=1536,864
        for j in range(3):
            for i in range(3):
                x0,y0=-1650+i*nx,-1080+j*ny; S.camera(x0+nx/2,y0+ny/2,0,k)
                with S.group(keep=True) as g: page(S,'ivy',0,0,1.,sheet=False,paper=None,glint=.25)
                a=np.frombuffer(g['fbo'].read(components=4,dtype='f2'),np.float16).reshape(S.RH,S.RW,4)[::-1].astype(np.float32)
                if S.ss!=1: a=a.reshape(1080,S.ss,1920,S.ss,4).mean((1,3))
                X,Y=int(round((x0+1650)*k)),int(round((y0+1080)*k)); h,w=min(1080,2900-Y),min(1920,4125-X); O[Y:Y+h,X:X+w]=a[:h,:w]
        al=np.clip(O[...,3:],0,1); rgb=np.clip(O[...,:3]/np.maximum(al,1e-3),0,1); os.makedirs(D,exist_ok=True); Image.fromarray((np.concatenate([rgb,al],-1)*255+.5).astype(np.uint8)).save(q,compress_level=3); S.cam=cam; S.sun=sun
    return S.tex(f)
def page_after(S,t,fig=None,glow=.25,rags=1.,frame=1.,circle=1.,pool=(-330.,20.,1250.,880.),dark=(.50,.37,.255),warm=(1.06,1.0,.90),night=1.,relief=.9,shk=1.,gy=SEAT_Y,soft=17.,soff=(13.,9.),ldir=(-.62,-.78),table=True,heal=0.,skin=True,**k):
    """The page after everything (s17, s18): the page of s09 at 26.1 s without its picture, with the tear in it. Set the camera first: S.camera(0,80,0,.4655) is the same picture.
    fig     a kept group with the figures: they throw their shadow on the skin (it is not painted: S.layer(fig) afterwards)
    rags    1 = most of the border torn off, 0 = whole. frame, circle: how broken the frame, how visible the great circle. heal 0..1: the crumbs of paint fade
    pool, dark, warm, night: the lamp as in scenes/s17/world.py (middle x, y, width, height; colour in the dark, in the light; night 0 = plain day)
    all other parameters go to tear(): shut, zip, open, ring, between, white ... skin=False: only the page. Returns the Tear"""
    if table: S.sprite('research/raw/book/table_wood_worn.jpg',0,80,w=5200,bright=.30,tint=(.95,.90,.85)); S.sprite(VEL,0,80,w=3300,shadow=.75,shadow_off=(10,16),shadow_blur=26,opacity=1.)
    b=_border(S); A,c=_aff(S); un=grab(S); w=np.array([PAGE_XY[0]-pool[0],PAGE_XY[1]-pool[1]])/np.array(pool[2:]); f=math.exp(-float(w@w)); li=np.array(dark)*(1-f)+np.array(warm)*f; li=1+(li-1)*night
    _pass(S,'pageafter',PG,dict(iA=np.linalg.inv(A),c0=(float(c[0]),float(c[1])),sheet=S.tex(VEL),plain=S.tex('assets/plates/s17/vellum_plain.png'),bord=b,und=un,hasf=0 if fig is None else 1,fig=(fig['tex'] if isinstance(fig,dict) else fig) if fig is not None else un,pool=tuple(map(float,pool)),dark=tuple(dark),warm=tuple(warm),night=float(night),relief=float(relief),rags=float(rags),frm=float(frame),circ=float(circle),gy=float(gy),shk=float(shk),soft=float(soft),heal=float(heal),ldir=ldir,soff=tuple(map(float,soff))))
    if not skin: return None
    k={**dict(reach=2.7,arc=1.,amb=tuple(float(v) for v in li*np.array([1.03,1.0,.95])),x=PAGE_XY[0],y=PAGE_XY[1],r=PAGE_R),**k}; x,y,r=k.pop('x'),k.pop('y'),k.pop('r'); return tear(S,x,y,r,t,glow=glow,**k)
__all__=['page_after','small','crack','lit','sew','stitch','shut_for','SEAT_Y','WIDE','hand','bulge','tear','flames','grab','fwd','contour','RING','GROW','PAGE_XY','PAGE_R','CIRCLE_R','Tear']
