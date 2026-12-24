"""The page tears. A real 3D sheet: the whole painted page is one texture; sectors of it curl back like parchment along a round hinge, lit from below by light that is not of this world.
Units are page units; p is measured from the compass point C. Angles f run from straight down, clockwise on screen (left = 90, up = 180, right = 270 degrees)."""
import numpy as np, math, moderngl
from kit.engine import LIB, FULL
from kit.motion import *
from kit.riftlight import SRC as DRAWN
C=np.array([0.,80.]); R=1000.; VK=.4655                       # VK: scale at which the page texture is painted (whole page = whole frame)
AJ=np.radians([26.5,99.,130.,161.,193.,226.,259.,333.5]); NJ=len(AJ)
PH=np.array([.3,2.1,4.4,1.2,5.5,3.3,.9,2.7])
def off(j,r): p=PH[j]; return 34*np.sin(.0095*r+p)+13*np.sin(.025*r+2.3*p)+5*np.sin(.071*r+4.1*p)+2.2*np.sin(.163*r+1.7*p)
def ang(j,r):
    r=np.asarray(r,float); o=off(j,r)/np.maximum(r,70.); s=np.arcsin(np.clip((238+.20*r)/np.maximum(r,1),0,1)); return (s+o*.6 if j==0 else 2*np.pi-s+o*.6 if j==NJ-1 else AJ[j]+o)
def crack_xy(j,r): a=ang(j,r); return np.stack([-r*np.sin(a),r*np.cos(a)],-1)
OPEN='''
uniform float aj[8]; uniform float pj[8]; uniform float Lj[8]; uniform float wj[8]; uniform float Rh[8]; uniform float gj[8]; uniform float r0; uniform float wr;
float offj(int j,float r){ float p=pj[j]; return 34.*sin(.0095*r+p)+13.*sin(.025*r+2.3*p)+5.*sin(.071*r+4.1*p)+2.2*sin(.163*r+1.7*p); }
float angj(int j,float r){ float o=offj(j,r)/max(r,70.); float s=asin(clamp((238.+.20*r)/max(r,1.),0.,1.)); return j==0?s+o*.6:j==7?6.2831853-s+o*.6:aj[j]+o; }
float opening(vec2 p){                       // signed distance in page units, negative = nothing there any more
 float r=length(p); float f=atan(-p.x,p.y); if(f<0.) f+=6.2831853; float d=1e3; int sec=7; float e[8];
 for(int j=0;j<8;j++){ float ac=angj(j,r); e[j]=(f-ac)*r; if(f>ac) sec=j; }
 for(int j=0;j<8;j++){ if(Lj[j]>0.){ float w=wj[j]*sqrt(clamp(1.-r/Lj[j],0.,1.))*(.80+.42*sin(r*.017+pj[j]*3.1)+.22*sin(r*.043+pj[j]*5.)); d=min(d,r<Lj[j]?abs(e[j])-w:length(vec2(e[j],r-Lj[j]))); }
  if(gj[j]>0.){ float ex=abs(f-aj[j])*r; float w=wr*sqrt(clamp(1.-ex/gj[j],0.,1.)); float q=r-1000.-6.*sin(f*31.)-3.*sin(f*83.+1.); d=min(d,ex<gj[j]?abs(q)-w:length(vec2(q,ex-gj[j]))); }
  int o=-1; if(sec==j) o=(j+7)%8; else if(sec==(j+7)%8) o=j; if(o>=0) d=min(d,length(max(vec2(abs(e[j]),r-Rh[o]),0.))); }
 d=min(d,r-Rh[sec]); if(r0>0.) d=min(d,r-r0*(1.+.25*sin(f*3.+1.)+.12*sin(f*7.)));
 return d; }
'''
VS='''#version 430
in vec3 pos; in vec2 rest; in vec3 nor; in vec3 P3; in vec2 edge; out vec2 p; out vec3 N; out vec3 W; out vec2 E; void main(){ p=rest; N=nor; W=P3; E=edge; gl_Position=vec4(pos.xy,pos.z,1.);} '''
LIGHT='''
uniform sampler2D page,vel; uniform sampler2D shadow; uniform float amb,rift,T; uniform vec2 RR;
vec3 iris(float a,float r){ vec3 v=vec3(.56,.30,1.0),c=vec3(.10,.86,1.0),k=vec3(1.0,.22,.66); float s=.5+.5*sin(a*2.+T*.7+r*.0016); float q=.5+.5*sin(a*3.-T*.9+1.7+r*.0023); vec3 o=mix(v,c,smoothstep(.45,1.,s)); return mix(o,k,smoothstep(.50,1.,q)); }
uniform vec3 pv; vec4 pagetex(vec2 p){ vec2 u=vec2(((p.x-pv.x)*pv.z+960.)/1920.,((p.y-pv.y)*pv.z+540.)/1080.); return texture(page,vec2(u.x,1.-u.y)); }
vec3 vellum(vec2 p){ vec2 u=vec2(p.x/3300.+.5,p.y/2320.+.5); u=1.-abs(1.-mod(u,2.)); return texture(vel,.04+.92*u).rgb; }   // mirrored: the lookup must never run off the sheet
float CB=1.; vec3 tint(vec3 I){ return mix(vec3(.60,.52,.42),I,CB); }      // CB: 1 in the band along a torn edge (coloured light), 0 on the open page (warm light of the same strength: parchment and vine keep their colour)
vec3 lit(vec3 col,vec3 n,vec3 W,float trans,float shadowv){        // n faces the viewer; W relative to C (y down, z to the viewer)
 vec3 key=normalize(vec3(-.45,-.62,.72)); float k=max(dot(n,key),0.)/key.z; float a=amb*(.30+.70*k)*shadowv;
 float r=length(W.xy); float an=atan(-W.x,W.y); vec3 L=vec3(-W.xy*.75,-190.-W.z*.35); float D=length(L); L/=D; float at=1./(1.+pow(D/760.,2.)); float fr=max(dot(n,L),0.); float bk=max(dot(-n,L),0.); vec3 I=tint(iris(an,r));
 vec3 o=col*(a*vec3(1.,.96,.90)); o+=rift*at*I*(fr*1.75*(col*.85+.12)+bk*trans*1.35*vec3(1.05,.72,.80)*(col*.85+.12)); return o; }
'''.replace('%VK%',str(VK))
FSH='''#version 430
'''+LIB+OPEN+LIGHT+'''
in vec2 p; in vec3 N; in vec3 W; in vec2 E; out vec4 o; uniform float buck; uniform float lip,glo;
float rdg(float v){ return 1.-abs(2.*v-1.)*2.2; }
float crease(vec2 q){ float r=max(length(q),1.); vec2 w=q+38.*vec2(vnoise(q*.011),vnoise(q*.011+7.)); return 44.*rdg(vnoise(w/r*4.6+w*.0015+4.))+20.*rdg(vnoise(w*.0052+9.))+6.*rdg(vnoise(w*.0125+2.)); }     // creases that run into the hole, and small crumples
void main(){ vec4 c=pagetex(p); if(c.a<.02) discard; vec3 col=c.rgb/max(c.a,1e-3); float glow=0.; float r=length(p); float an=atan(-p.x,p.y); vec3 I=iris(an,r);
 float raw0=opening(p),raw=raw0-1.; float n=vnoise(p*.034)*.60+vnoise(p*.085+5.)*.30+vnoise(p*.2+1.)*.10,m=vnoise(p*.36); float d=raw+(n-.5)*(15.+8.*smoothstep(200.,900.,r))+(m-.5)*1.8; float h=vnoise(vec2(atan(p.x,p.y)*420.,3.7))*7.*step(.0,raw);
 vec2 gd=vec2(0.); if(raw0<110.) gd=vec2(opening(p+vec2(5.,0.))-raw0,opening(p+vec2(0.,5.))-raw0)/5.; float sd=dot(gd,normalize(vec2(.55,.83)))/max(length(gd),.2);      // +1: this paper lies to the lower right of the tear, its cut face looks into the lamp; -1: its cut face is in the dark
 // the thickness of the torn sheet, seen inside the tear: layers of old skin, dark, with a ragged foot; the light only starts behind it
 float T_=mix(17.,8.,smoothstep(-.5,.6,sd))*(.70+.60*vnoise(p*.05+3.))+2.*(vnoise(p*.16+9.)-.5);
 if(d<0.){ if(d<-T_) discard; float k=-d/T_; float lay=vnoise(vec2(d*.55+n*9.,dot(p,vec2(gd.y,-gd.x))*.045)),fi=vnoise(p*vec2(.42,.42)+17.); vec3 w=mix(vec3(.125,.070,.046),vec3(.34,.215,.125),smoothstep(-.2,.9,sd)*.75+.25*lay); w*=(.55+.75*lay)*(.75+.5*fi)*mix(1.25,.45,k); w=mix(w,vec3(.46,.33,.21),smoothstep(3.2,.6,-d)*(.30+.45*smoothstep(-.1,.8,sd)))*(.35+.75*amb); w+=I*rift*glo*.34*smoothstep(.72,1.,k); o=vec4(w,1.); return; }
 { float bw=mix(.38,1.,smoothstep(-.4,.7,sd)); float band=smoothstep((21.+14.*m)*bw,5.*bw,d); vec3 rawc=vellum(p*2.3+vec2(300,40))*(.86+.35*vnoise(p*vec2(.5,.11)*2.))*vec3(.86,.73,.57); col=mix(col,rawc,band*step(raw,60.)); glow=(.07*exp(-max(d,0.)/7.)+.05*exp(-max(d,0.)/60.))*step(raw,200.); col*=1.-.42*smoothstep(34.*bw,13.*bw,d)*smoothstep(7.*bw,15.*bw,d)*step(raw,60.); col*=1.-.75*smoothstep(3.4,.4,d)*step(raw,60.); }
 vec2 su=gl_FragCoord.xy/RR; float sh=1.-.72*texture(shadow,su).r; vec3 nn=normalize(N); float hat=0.; if(buck>.01){ float a=buck*smoothstep(R0_-20.,R0_+160.,r); float h0=crease(p); vec2 g=vec2(crease(p+vec2(7.,0.))-h0,crease(p+vec2(0.,7.))-h0)/7.; nn=normalize(nn+vec3(-g*a*.47,0.)); float hv=dot(p,vec2(.52,.85))*.088+1.6*vnoise(p*.0055)+.25*vnoise(p*.03),fw=fwidth(hv); float sh_=clamp(1.02-dot(nn,normalize(vec3(-.45,-.62,.72)))*1.05,0.,1.); float wd=mix(.02,.46,smoothstep(.12,.85,sh_))*(.75+.5*vnoise(p*.05)); hat=a*smoothstep(wd+fw*1.6,wd-fw*1.6,abs(fract(hv)-.5)*2.)*smoothstep(.55,.22,fw)*smoothstep(.010,.040,fw); }
 if(raw0<110.&&lip>.01){ float q=max(raw0,0.); nn=normalize(nn+vec3(gd*lip*(.75*exp(-q/18.)+.18*exp(-q/70.)),0.)); col*=1.-.42*lip*exp(-pow((q-46.)/26.,2.))*smoothstep(-.2,.9,dot(gd,normalize(vec2(.55,.83)))); } { float b_=raw0+9.*vnoise(p*.045)+3.*vnoise(p*.2); CB=.85*smoothstep(20.5,19.,b_)+.15*smoothstep(40.5,39.,b_)*step(.5,fract(dot(p,vec2(.52,.85))*.11)); } vec3 x=lit(col,nn,W,.0,sh);          // coloured light: one flat band and a row of strokes, no glow x+=I*rift*glow*(.35+.8*col)*1.25*glo;
 float fo=exp(-max(r-R0_,0.)/420.); x+=tint(I)*rift*col*fo*.42*sh; x*=mix(vec3(1.),vec3(.40,.34,.42),hat*.26); o=vec4(x*c.a,c.a); }'''.replace('R0_','1000.')
FPE='''#version 430
'''+LIB+LIGHT+'''
in vec2 p; in vec3 N; in vec3 W; in vec2 E; out vec4 o; uniform float seed; uniform float camz;
void main(){ float m=vnoise(p*.36+seed); float n=vnoise(p*.034+seed)*.60+vnoise(p*.085+5.+seed)*.30+vnoise(p*.2+seed)*.10; float d=E.x-3.+(n-.5)*15.+(m-.5)*1.8; float hair=vnoise(vec2(length(p)*.55,seed*7.))*vnoise(vec2(length(p)*1.9,seed*3.)); if(d<0.&&E.x>hair*9.-2.) discard;
 vec3 nn=normalize(N); bool front=dot(nn,normalize(vec3(-W.xy,camz-W.z)))>.05; vec4 c=pagetex(p); vec3 col; float tr;
 vec3 v=vellum(p*1.4+seed*90.); v*=.90+.16*fbm(p*vec2(.03,.012)+seed); 
 if(front){ col=c.rgb/max(c.a,1e-3); tr=.35; } else { col=v*vec3(1.02,.98,.93); vec3 g=c.rgb; float ink=dot(g,vec3(.3,.6,.1)); col*=mix(.86,1.,smoothstep(.0,.6,ink)); tr=1.; }
 float band=smoothstep(13.+8.*m,4.,d); col=mix(col,v*vec3(.95,.83,.68),band); if(!front) nn=-nn; CB=(front?.05:.22)+(front?.95:.78)*exp(-max(d,0.)/62.); vec3 x=lit(col,nn,W,tr,1.); { float sh_=clamp(1.05-dot(nn,normalize(vec3(-.45,-.62,.72))),0.,1.); float hv=atan(-p.x,p.y)*62.+.9*vnoise(p*.012+seed)+.3*vnoise(p*.05),fw=fwidth(hv); float wd=mix(-.14,.40,smoothstep(.20,.95,sh_))*(.55+.9*vnoise(p*.05+seed)); x*=mix(vec3(1.),vec3(.46,.38,.46),.30*smoothstep(wd+fw*1.6,wd-fw*1.6,abs(fract(hv)-.5)*2.)*smoothstep(.55,.22,fw)*(front?.7:1.)); } float ed=exp(-max(d,0.)/7.); x+=iris(atan(-W.x,W.y),length(W.xy))*rift*ed*.10; x=mix(x,vec3(.13,.075,.05)*(.5+.6*rift),smoothstep(5.5,2.,d)*.85); o=vec4(x,1.); }'''
FSM='''#version 430
in vec2 p; in vec3 N; in vec3 W; in vec2 E; out vec4 o; void main(){ o=vec4(1.); }'''
BLUR='''#version 430
in vec2 v; out vec4 o; uniform sampler2D tex; uniform vec2 dir; void main(){ vec4 s=vec4(0); float w=0.; for(int i=-8;i<=8;i++){ float g=exp(-float(i*i)/26.); s+=texture(tex,v+dir*float(i))*g; w+=g; } o=s/w; }'''
RAYS='''#version 430
'''+LIB+'''
in vec2 v; out vec4 o; uniform sampler2D tex; uniform vec2 c; uniform float len; void main(){ vec2 d=(c-v)*len/40.; vec2 u=v+d*hash12(gl_FragCoord.xy); vec3 s=vec3(0); float w=0.; for(int i=0;i<40;i++){ float g=1.-float(i)/46.; s+=texture(tex,clamp(u,.002,.998)).rgb*g; w+=g; u+=d; } o=vec4(s/w,0.); }'''
BRIGHT='''#version 430
in vec2 v; out vec4 o; uniform sampler2D li,pa; void main(){ float a=textureLod(pa,v,2.).a; o=vec4(textureLod(li,v,2.).rgb*(1.-a),1.); }'''
SKY=DRAWN.replace('uniform vec2 c;','uniform vec2 c; uniform float hr;').replace('return vec4(o,1.); }','return vec4(o,smoothstep(1.075,1.06,length(vec2(p.x*540.,-p.y*540.)-c)/hr)); }'); SKY=SKY.replace('-.10*side*e.x','-.22*side*e.x').replace('+.12*side*e.x','+.14*side*e.x'); SKY=SKY.replace('uniform float hr;','uniform float hr; uniform vec2 hc; uniform float hs,hk;').replace(' o*=mix(1.,.72,smoothstep(1.3,2.6,d));',' o*=mix(vec3(1.),vec3(.50,.44,.66),smoothstep(.95,2.3,d)); { float hh=exp(-pow(length((vec2(p.x*540.,-p.y*540.)-hc)*vec2(1.,.82))/max(hs,1.),2.4)); o=mix(o,mix(dot(o,vec3(.3333))*W,vec3(.985,.93,1.03),.86),hk*hh); }'); assert 'hk*hh' in SKY      # a pale, quiet place behind the Fool, and depth: darker towards the rim
assert 'smoothstep(1.075' in SKY and '.22*side' in SKY      # kit/riftlight.py: the same drawn light as in scene 10
class Tear:
    def __init__(s,S):
        c=S._gl; s.S=S; mk=lambda f:c.program(vertex_shader=VS,fragment_shader=f); s.sheet=mk(FSH); s.petal_=mk(FPE); s.shad=mk(FSM); full=lambda f:c.program(vertex_shader=FULL,fragment_shader=f); s.blur=full(BLUR); s.rays=full(RAYS); s.bri=full(BRIGHT); s.va={k:c.simple_vertex_array(getattr(s,k),S._quad,'uv') for k in('blur','rays','bri')}
        s.col=c.texture((S.RW,S.RH),4,dtype='f2'); s.fbo=c.framebuffer([s.col],c.depth_renderbuffer((S.RW,S.RH))); q=(S.RW//4//S.ss*1,S.RH//4//S.ss*1); q=(480,270); s.q=[c.framebuffer([c.texture(q,4,dtype='f2')]) for _ in range(2)]; s.r=[c.framebuffer([c.texture((960,540),4,dtype='f2')]) for _ in range(2)]
        for f in s.q+s.r: t=f.color_attachments[0]; t.repeat_x=t.repeat_y=False
        s.vel=S.tex('assets/cut/page/vellum.png'); n,m=150,106; gx,gy=np.meshgrid(np.linspace(-1650,1650,n),np.linspace(-1080-80+80-0,1240,m)); s.g=np.stack([gx,gy-80.],-1); a=(np.arange(m-1)[:,None]*n+np.arange(n-1)).ravel(); s.gi=np.stack([a,a+1,a+n,a+1,a+n+1,a+n],1).astype('i4')
    # ---- geometry
    def heights(s,p,b,t):
        """buckling: ridges that run into the hole, and corners that lift"""
        r=np.hypot(p[...,0],p[...,1]); f=np.arctan2(-p[...,0],p[...,1]); out=np.clip((r-R)/140,0,1); e=np.exp(-np.clip(r-R,0,None)/520); h=0
        for k,a,ph,sp in((9,30,.4,.9),(14,20,2.2,-1.3),(23,9,1.,2.1),(5,34,3.,.6)): h=h+a*np.sin(k*f+ph+sp*t+.9*np.sin(2*f+t*.7))
        h=h*e*out+13*np.sin((r-R)*.020-t*7.)*out*np.exp(-np.clip(r-R,0,None)/380); cx=np.clip((np.abs(p[...,0])-1050)/600,0,1); cy=np.clip((np.abs(p[...,1])-650)/600,0,1); h=h*3.3+340*(cx*cy)**1.4*b; q=1-np.clip((.62-np.abs((f+np.pi)%(2*np.pi)-np.pi))/.5,0,1)*0; return h*b*.5
    def pull(s,p,b):
        """the sheet is dragged towards the hole"""
        r=np.hypot(p[...,0],p[...,1])[...,None]; return p*(1-.055*b*np.clip((r-R)/600,0,1)*np.clip(R/np.maximum(r,1),0,1))
    def put(s,P,cam):
        cx,cy,m,sh=cam; f=2600./(2600.-P[...,2]*m); x=((P[...,0]+C[0]-cx)*f)*m+sh[0]; y=((P[...,1]+C[1]-cy)*f)*m+sh[1]; return np.stack([x/960.,-y/540.,1-2*np.clip((P[...,2]+300)/1700.,0,1)],-1)
    def normals(s,P):
        a=np.gradient(P,axis=1); b=np.gradient(P,axis=0); n=np.cross(a,b); return n/np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),1e-9)
    def draw_mesh(s,prog,P,rest,nor,edge,cam,idx=None,**u):
        c=s.S._gl; q=s.put(P,cam) if 'proj' not in u else u.pop('proj'); r,k=P.shape[:2]
        if idx is None: a=(np.arange(r-1)[:,None]*k+np.arange(k-1)).ravel(); idx=np.stack([a,a+1,a+k,a+1,a+k+1,a+k],1).astype('i4')
        d=np.concatenate([q.reshape(-1,3),rest.reshape(-1,2),nor.reshape(-1,3),P.reshape(-1,3),edge.reshape(-1,2)],1).astype('f4'); vb=c.buffer(d.tobytes()); ib=c.buffer(idx.tobytes()); names=[('3f','pos'),('2f','rest'),('3f','nor'),('3f','P3'),('2f','edge')]; fmt=' '.join(a if b in prog else a.replace('f','x4') for a,b in names); va=c.vertex_array(prog,[(vb,fmt,*[b for a,b in names if b in prog])],ib)
        for a,v in u.items():
            if a in prog: prog[a]=v
        va.render(); va.release(); vb.release(); ib.release()
    def petal(s,i,H,curl,t,b,nr=110,nv=26):
        """sector i, torn free up to radius H and rolled back"""
        r=np.linspace(24.,H+3,nr); v=np.linspace(0,1,nv); j=i+1; a0=ang(i,r); a1=np.maximum(ang(j,r),a0+.02); A=a0[:,None]*(1-v)+a1[:,None]*v; rest=np.stack([-r[:,None]*np.sin(A),r[:,None]*np.cos(A)],-1); am=(AJ[i]+AJ[j])/2+.10*math.sin(i*2.7)+(.30 if i==0 else -.30 if i==NJ-2 else 0); d=np.array([-math.sin(am),math.cos(am)]); n=np.array([-d[1],d[0]]); sx=rest@d; l=rest@n; Hl=np.sqrt(np.clip(H*H-l*l,1,None)); dd=np.clip(Hl-sx,0,None)
        q=np.linspace(0,1300,520); rho=np.interp(q,[0,50,260,1000,1300],[420,170,140,66,60])*(1+.10*math.sin(i*1.9)); k=curl/rho*(1+.16*np.sin(q/150.+i*1.3-t*4.2)+.07*np.sin(q/60.-t*9+i)); ph=np.cumsum(k)*(q[1]-q[0]); X=np.cumsum(np.cos(ph))*(q[1]-q[0]); Z=np.cumsum(np.sin(ph))*(q[1]-q[0]); lean=.10*math.sin(i*3.1+1)+.035*math.sin(t*3+i)
        X=np.interp(dd,q,X); Z=np.interp(dd,q,Z); tw=1+.0*dd; Lp=l*tw+lean*Z; xy=(Hl-X)[...,None]*d+Lp[...,None]*n; xy=np.where(dd[...,None]>0,xy,rest); hb=s.heights(d*H*1.02+l[...,None]*n,b,t) if b>0 else 0; P=np.concatenate([xy,(Z+hb*np.clip(1-dd/300,0,1)+1.5)[...,None]],-1); wd=np.hypot(*(rest[:,-1]-rest[:,0]).T)[:,None]; E=np.minimum(v,1-v)[None]*wd; return P,rest,np.stack([E,dd],-1)
    # ---- one frame
    def draw(s,S,page,cam,st):
        """page: a kept group painted with camera (0,80,0,VK). cam=(cx,cy,zoom,(shake)). st: dict of the tear's state (see scene.py)"""
        c=S._gl; t=S.T; prev=S._cur; H=st['H']; Lj=st['L']; U=dict(pv=tuple(st.get('pv',(0.,0.,VK))),buck=float(st['buck']),lip=float(st['lip']),glo=float(st['glo']),aj=[float(v) for v in AJ],pj=[float(v) for v in PH],Lj=[float(v) for v in Lj],wj=[float(v) for v in st['w']],Rh=[float(v) for v in H]+[0.],gj=[float(v) for v in st['g']],r0=float(st.get('r0',0)),wr=float(st.get('wr',5)),T=t,amb=float(st['amb']),rift=float(st['rift']),RR=(S.RW,S.RH))
        U['Rh']=[float(h) if h>30 else 0. for h in U['Rh']]
        with S.group(keep=True) as L:
            S.shader(SKY,dict(c=((C[0]-cam[0])*cam[2]+cam[3][0],(C[1]-cam[1])*cam[2]+cam[3][1]),hr=1000.*st.get('hsc',1.)*cam[2],r=float(st['rr'])*cam[2],white=float(st.get('flood',0)),pw=float(st.get('pow',1)),side=1.,N=30.,sp=.55,ink=.85,px=1.,hc=(st.get('hc',(0,0))[0]*cam[2]+cam[3][0],st.get('hc',(0,0))[1]*cam[2]+cam[3][1]),hs=335.*cam[2],hk=float(st.get('halo',0))))
        pet=[(i,s.petal(i,H[i],st['curl'][i],t,st['buck'])) for i in range(NJ-1) if H[i]>40]
        # shadows thrown outwards by the curls
        c.disable(moderngl.BLEND); f=s.q[0]; f.use(); f.clear()
        for i,(P,rest,E) in pet:
            r=np.hypot(P[...,0],P[...,1])[...,None]; Q=P.copy(); Q[...,:2]=P[...,:2]+P[...,:2]/np.maximum(r,1)*P[...,2:]*.62+np.array([.10,.22])*P[...,2:]; Q[...,2]=0; s.draw_mesh(s.shad,Q,rest,Q*0,E,cam)
        for k in range(4): a,b=s.q[k%2],s.q[1-k%2]; b.use(); a.color_attachments[0].use(0); s.blur['tex']=0; s.blur['dir']=((1/480*(1+k//2),0.) if k%2==0 else (0.,1/270*(1+k//2))); s.va['blur'].render(moderngl.TRIANGLE_STRIP)
        s.fbo.use(); s.fbo.clear(0,0,0,0,depth=1.); c.enable(moderngl.DEPTH_TEST); page['tex'].use(0); s.vel.use(1); s.q[0].color_attachments[0].use(2)
        p=s.g; h=s.heights(p,st['buck'],t) if st['buck']>0 else np.zeros(p.shape[:2]); xy=s.pull(p,st['buck']); P=np.concatenate([xy,h[...,None]],-1); s.draw_mesh(s.sheet,P,p,s.normals(P),np.zeros((*p.shape[:2],2)),cam,idx=s.gi,page=0,vel=1,shadow=2,**U)
        for i,(P,rest,E) in pet: n=s.normals(P); n=-n if np.median(n[-4:,:,2])<0 else n; s.draw_mesh(s.petal_,P,rest,n,E,cam,page=0,vel=1,shadow=2,seed=float(i)*1.7,camz=2600./cam[2],**U)
        c.disable(moderngl.DEPTH_TEST)
        s.col.build_mipmaps(); L['tex'].build_mipmaps(); f=s.r[0]; f.use(); L['tex'].use(0); s.col.use(1); s.bri['li']=0; s.bri['pa']=1; s.va['bri'].render(moderngl.TRIANGLE_STRIP); cs=(((C[0]-cam[0])*cam[2]+cam[3][0])/1920+.5,.5-((C[1]-cam[1])*cam[2]+cam[3][1])/1080)
        for k in range(2): a,b=s.r[k%2],s.r[1-k%2]; b.use(); a.color_attachments[0].use(0); s.rays['tex']=0; s.rays['c']=cs; s.rays['len']=.62 if k==0 else .16; s.va['rays'].render(moderngl.TRIANGLE_STRIP)
        c.enable(moderngl.BLEND); S._cur=prev; prev.use(); S.layer(L); prev.use(); S._comp(s.col); 
        s.raytex=s.r[0].color_attachments[0]; return L
    def add_rays(s,S,k=1.,flood=0.):
        """rays lie on the paper only, never over the drawn light, until the white comes"""
        if k>0: S._cur.use(); S._comp(s.raytex,mask=s.col,opacity=k,blend='add')
        if flood>0: S._cur.use(); S._comp(s.raytex,opacity=flood,blend='add')
