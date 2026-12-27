"""the torn star in the tower floor: the same eight rips as in the close shot (macro.py), seen from the side. They run over the floor, up the inner wall, over the parapet, and go on as the rips of the page (tear.py).
Also the beam that stands on the hole, the light it throws on the page, and the drawn light on the front of the drum. Picture units, measured from C=(0,80)."""
import numpy as np, math
from kit import *
import world as Wd, tear as Te
def _exit(j):
    """where rip j of the page comes out behind the parapet: angle on the floor"""
    for r in np.arange(70.,420.,2.):
        x,y=Te.crack_xy(j,r)
        if abs(x)>240 or y<-68-78*math.sqrt(max(0,1-(x/268)**2)): return -math.acos(np.clip(x/252,-.95,.95))
PHI=np.array([math.radians(102.),math.radians(184.)]+[_exit(j) for j in(2,3,4,5)]+[math.radians(-10.),math.radians(70.)])          # rip j goes on as rip j of the page: it reaches the parapet where that one comes out behind it
TT=16.95
HEAD='''
uniform vec2 c,sk; uniform float zm; vec2 wpos(vec2 p){ return (vec2(p.x*540.,-p.y*540.)-sk)/zm+c-vec2(0.,80.); }
'''
STAR=HEAD+'''
uniform sampler2D drawn,back; uniform float ph[8],Lf[8]; uniform float hole,wd,th,lite,ss;
vec2 polar_(vec2 w){ float Y=w.y/74.; Y=Y/(1.+.05*Y); float X=w.x/(252.*(1.+.10*Y)); float r=length(vec2(X,Y))*252.; float f=atan(Y,X); if(r>251.&&w.y<14.){ float x0=clamp(w.x/249.,-1.,1.); float e=sqrt(1.-x0*x0); f=atan(-max(e,.0001),x0); r=max(252.+(-74.*e-w.y),251.); } return vec2(r,f); }
float opn(vec2 w){ vec2 q=polar_(w); float r=q.x,f=q.y; if((w.y>14.&&r>249.)||(r>252.&&abs(w.x)>238.)) return 40.; vec2 u=r*vec2(cos(f),sin(f)); float n=(vnoise(u*.09)*.60+vnoise(u*.22+5.)*.30+vnoise(u*.5+2.)*.10-.5); float d=r-hole*(1.+.20*sin(3.*f+1.)+.14*sin(5.*f+3.))-n*9.;
 for(int j=0;j<8;j++){ float F=float(j); float da=mod(f-ph[j]+3.14159,6.28318)-3.14159; if(cos(da)<=0.) continue; float R_=min(r,252.); float x=r<252.?r*cos(da):r; float me=(8.*sin(.036*r+F*2.1)+3.2*sin(.11*r+F*4.7)+1.2*sin(.29*r+F*1.3))*smoothstep(0.,50.,r)*(1.-smoothstep(180.,300.,r)); float y=R_*sin(da)-me; float w_=wd*sqrt(clamp(1.-x/Lf[j],0.,1.))*(.80+.28*sin(F*3.+1.)+.20*sin(r*.05+F*2.)); d=min(d,x<Lf[j]?abs(y)-w_+n*5.:length(vec2(y,x-Lf[j]))); }
 return d; }
vec4 image(vec2 p){ vec2 w=wpos(p); float B=texture(back,v).a; if(B<.02||w.y>70.) return vec4(0.); float d=opn(w); if(d>9.) return vec4(0.); float aa=.6/(zm*ss);
 float d2=opn(w-vec2(0.,th)); vec2 g=vec2(opn(w+vec2(2.5,0.))-d,opn(w+vec2(0.,2.5))-d)/2.5; g/=max(length(g),.2); float r=length(w*vec2(1.,3.4));
 vec3 lg=mix(vec3(1.25,.55,1.10),vec3(.45,.95,1.35),smoothstep(-.35,.45,g.x));
 if(d>0.){ float ink=smoothstep(2.1+aa,2.1-aa,d); float lip=smoothstep(6.4,5.2,d+2.4*vnoise(w*.35)); vec3 k=mix(vec3(.93,.80,.62)*(.62+.38*lite)+lg*.16*lite,vec3(.11,.05,.06),ink); return vec4(k,max(ink,lip*.92)*B); }
 vec3 o=texture(drawn,v).rgb*1.04; 
 if(d2>-1.2){ float k=clamp((d2+1.2)/3.,0.,1.); float ln=smoothstep(.30,.55,abs(fract(w.x*.17+.8*vnoise(w*.08))-.5)*2.); vec3 cut=mix(vec3(.16,.075,.075),vec3(.52,.33,.24),ln)*(.55+.45*lite)+lg*.20*lite*ln; float foot=smoothstep(.0,.35,k); o=mix(o,cut,foot); o=mix(o,vec3(.11,.05,.06),smoothstep(.0,.2,k)*(1.-smoothstep(.35,.6,k))); }
 o=mix(vec3(.11,.05,.06),o,smoothstep(0.,1.1,-d)); return vec4(o,B); }'''
BEAM=HEAD+'''
uniform float bw,a,top,ss,lines; 
vec4 image(vec2 p){ vec2 w=wpos(p); float up=-w.y; if(bw<.5||abs(w.x)>bw*5.) return vec4(0.); float wid=bw*(.80+max(up,0.)*.00185); float sd=w.x<0.?-1.:1.; float aa=1./(zm*ss);
 float e=1.+.20*(vnoise(vec2(up*.020-T*10.,sd*3.+7.))-.5)+.13*(vnoise(vec2(up*.060-T*17.,sd*5.+2.))-.5); float x=abs(w.x)/wid; float foot=up+10.*sqrt(max(1.-x*x,0.)); if(foot<0.) return vec4(0.);
 float hem=smoothstep(aa/wid,-aa/wid,x-e); if(hem<.002) return vec4(0.);
 float e2=.80+.16*(vnoise(vec2(up*.026-T*12.,sd*9.+1.))-.5)*2.,e3=.56+.14*(vnoise(vec2(up*.034-T*14.,sd*4.+11.))-.5)*2.;
 vec3 c0=sd<0.?vec3(.24,.72,1.05):vec3(1.05,.24,.82), c1=mix(c0,vec3(1.05,.92,1.10),.55); vec3 o=mix(c0,c1,smoothstep(.02,-.02,x-e2)); o=mix(o,mix(vec3(1.02,.97,1.05),vec3(1.40,1.34,1.44),1.-lines*.9),smoothstep(.02,-.02,x-e3)); { float sx=x*sd; float c1=sx*10.+.35*vnoise(vec2(up*.008-T*4.,5.)); float id=floor(c1); float ph2=fract(up*.0030-T*1.9+hash11(id+17.)); float on=smoothstep(0.,.18,ph2)*smoothstep(.92,.55,ph2)*(.45+.55*hash11(id+3.)); float ww=.34*on*lines; o=mix(o,mix(c0,vec3(.34,.20,.62),.62),smoothstep(ww+.10,ww-.06,abs(fract(c1)-.5)*2.)*step(.03,ww)*step(x,e3)*.9); } { float a_=x*sd*15.+.5*vnoise(vec2(up*.010-T*5.,3.)); float cell=floor(a_),fx=abs(fract(a_)-.5)*2.; float ph_=fract(up*.0042-T*2.6+hash11(cell+40.)); float st=smoothstep(0.,.25,ph_)*smoothstep(.75,.30,ph_)*step(.42,hash11(cell+9.)); o=mix(o,mix(c0,vec3(.46,.24,.78),.5),smoothstep(.34*st+.06,.34*st-.10,fx)*step(.05,st)*.62*step(x,e3)); }          // strokes that race upwards
 float ln=abs(fract(x*13.+.7*vnoise(vec2(up*.012-T*6.,x*4.+sd*2.)))-.5)*2.; float lw=.42*smoothstep(e3-.05,e,x); o=mix(o,o*vec3(.42,.30,.62),smoothstep(lw+.12,lw-.12,ln)*smoothstep(e3-.04,e3+.10,x)*.85);
 o=mix(o,vec3(.10,.03,.20),smoothstep(e-2.6/wid,e-1.2/wid,x)*.92); return vec4(o,hem*a); }'''
THROW=HEAD+'''
uniform float e; 
vec4 image(vec2 p){ vec2 w=wpos(p); vec2 q=vec2(w.x,min(w.y+40.,0.)*.35+max(w.y,0.)); float r=length(vec2(w.x,w.y*.55)); float an=atan(w.x,-w.y+30.); float st=floor(T*12.); float ry=sin(an*13.+2.*sin(an*5.+st*1.7)+st*.9)+.55*sin(an*29.+st*2.3); float wedge=smoothstep(.05,.16,ry)*smoothstep(70.,260.,length(w));
 vec3 dk=vec3(.23,.12,.34); vec3 sd=w.x<0.?vec3(.62,.86,1.30):vec3(1.36,.62,1.12); vec3 m=mix(dk,vec3(1.35,1.08,1.36),exp(-r/210.)); m+=sd*wedge*.62*exp(-r/620.); return vec4(mix(vec3(1.),m,e),1.); }'''
FRONT='''
uniform sampler2D g; uniform vec2 px,c,sk; uniform float zm,k,rw,ss;
vec4 image(vec2 p){ vec4 a=texture(g,v); if(a.a<.004) return vec4(0.); vec3 q=a.rgb/max(a.a,1e-3); vec2 w=(vec2(p.x*540.,-p.y*540.)-sk)/zm+c;
 float u1=1.-texture(g,v+vec2(0.,px.y)*rw).a, u2=1.-texture(g,v+vec2(0.,px.y)*rw*2.3).a, s1=1.-min(texture(g,v+vec2(px.x,0.)*rw*.55).a,texture(g,v-vec2(px.x,0.)*rw*.55).a), ed=1.-min(min(texture(g,v+vec2(0.,px.y)*1.6*ss).a,texture(g,v-vec2(0.,px.y)*1.6*ss).a),min(texture(g,v+vec2(px.x,0.)*1.6*ss).a,texture(g,v-vec2(px.x,0.)*1.6*ss).a));
 float x=clamp(w.x/284.,-1.,1.); float lum=dot(q,vec3(.3,.6,.1)); 
 float sh=clamp(.42+.62*pow(abs(x),2.2)+.35*smoothstep(150.,330.,w.y)-.10*smoothstep(.0,.4,1.-abs(x)),0.,1.);                  // the light stands behind the drum: its front lies in violet shade, darker towards the sides and the foot
 float hv=(w.y+w.x*.55+16.*x*x*sign(x))*.155+.35*vnoise(w*.03); float fw=fwidth(hv); float wd=mix(.16,.66,sh)*(.8+.4*vnoise(w*.07)); float hat=smoothstep(wd+fw*1.5,wd-fw*1.5,abs(fract(hv)-.5)*2.);
 vec3 d=q*mix(vec3(.72,.56,.92),vec3(.42,.30,.66),sh); d=mix(d,d*vec3(.40,.30,.58),hat*.80); vec3 o=mix(q,d,k);
 vec3 hot=mix(vec3(.62,.93,1.12),vec3(1.16,.78,1.10),smoothstep(-.35,.35,x)); float tr=smoothstep(.45,.55,u1); float hf=smoothstep(.45,.55,u2)*(1.-tr); o=mix(o,hot*(.72+.40*lum),tr*k); o=mix(o,mix(o,hot*.60,.55),hf*k*step(.5,fract(w.x*.42+w.y*.05)));                              // a flat, crisp edge of light on the top of the stones, then a row of short strokes
 o=mix(o,vec3(.075,.030,.075),smoothstep(.35,.75,ed)); return vec4(o,a.a); }'''
def lengths(t):
    """how far each rip has run: over the floor (252), up the wall (about 320) and away"""
    s0=np.array([176,150,205,250,244,200,170,160.]); s1=np.array([.42,.44,.26,.10,.14,.32,.50,.52]); return [float(np.interp(t,[TT,TT+b*.6,TT+b,TT+b+.5],[a,a+(330-a)*.45,340,760])) for a,b in zip(s0,s1)]
def beam_w(t): return keys(t,[(TT,50.),(17.08,42.),(17.30,37.),(17.55,26.),(17.85,11.),(18.05,0.)])
def light(t): return keys(t,[(TT,1.),(17.2,.92),(17.55,.55),(18.0,0.)])
def cam_u(cam): return dict(c=(cam[0],cam[1]),zm=cam[2],sk=tuple(cam[3]))
def throw(S,t,cam,e=None):
    e=light(t) if e is None else e
    if e>.01: S.shader(THROW,dict(e=e,**cam_u(cam)),blend='mul')
def floor(S,t,cam,back,pw=1.):
    """back: kept group with the floor and the inner wall"""
    cx,cy,z,sh=cam; X,Y=(0.-cx)*z+sh[0],(80.-cy)*z+sh[1]
    with S.group(keep=True) as lg: S.shader(Te.SKY,dict(c=(X,Y),hr=9e3,r=keys(t,[(TT,118.),(18.6,150.),(20.4,205.),(22.2,225.)])*z,white=0.,pw=pw,side=1.,N=22.,sp=.55,ink=.85,px=1.,hc=(0.,0.),hs=1.,hk=0.))
    S.shader(STAR,dict(drawn=lg['tex'],back=back['tex'],ph=[float(v) for v in PHI],Lf=lengths(t),hole=keys(t,[(TT,26.),(17.4,29.),(19.5,37.),(22.,40.)]),wd=keys(t,[(TT,20.),(17.3,18.),(19.4,23.),(22.,25.)]),th=keys(t,[(TT,6.),(19.,9.)]),lite=.6+.4*light(t),ss=float(S.ss),**cam_u(cam)))
def beam(S,t,cam,b=None,lines=0.):
    b=beam_w(t) if b is None else b
    if b>.5: S.shader(BEAM,dict(bw=b,a=1.,top=1.,lines=float(lines),ss=float(S.ss),**cam_u(cam)))
def front(S,g,cam,k): S.shader(FRONT,dict(g=g['tex'],px=(1/S.RW,1/S.RH),k=float(k),rw=4.6*S.ss*max(.6,cam[2]),ss=float(S.ss),**cam_u(cam)))
