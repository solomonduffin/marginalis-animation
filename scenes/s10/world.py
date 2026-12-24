"""s10 tools: the light behind the page, backlight on paper figures, true ground shadows, waves of figures."""
from kit import *
from kit.page import hole,hole_mask,leaves,names,vine,plan,rays
import numpy as np,math,sys,os
import importlib.util as _iu
def _mod(n,f): q=_iu.spec_from_file_location(n,f); m=_iu.module_from_spec(q); q.loader.exec_module(m); return m
dm=_mod('dm10','scenes/t_drolleries/moves.py'); hh=_mod('hh10','scenes/t_heavenhell/moves.py')
P='assets/plates/s10/'; C='assets/cut/s10/'; LIGHT=(.93,.89,1.); VIO=(0xED/255,0xE3/255,1.)
RIFT='''
uniform vec2 c; uniform float r,white,pw,side;
vec4 image(vec2 p){ vec2 q=(vec2(p.x*540.,-p.y*540.)-c)/r; float d=length(q); float a=atan(q.y,q.x); float t=T;
 float f1=fbm(q*1.5+vec2(0.,t*.13)); float f2=fbm(q*2.6+vec2(4.-t*.17,f1*2.)); 
 vec3 W=vec3(1.03,.99,1.10),V=vec3(.42,.19,1.04),D=vec3(.25,.06,.80),Cy=vec3(.06,.80,1.05),K=vec3(1.12,.16,.68);
 vec3 o=mix(W,V,smoothstep(.05,.52,d+.28*(f1-.5))); o=mix(o,D,smoothstep(.85,1.75,d+.3*(f2-.5)));
 o=mix(o,Cy,.90*smoothstep(.44,.62,f1+.11*sin(a*2.+t*.5)-.10*side*cos(a))*smoothstep(.14,.52,d)); o=mix(o,K,.90*smoothstep(.50,.66,f2+.07*sin(a*3.-t*.4)+.12*side*cos(a))*smoothstep(.16,.55,d));
 // two sets of drawn rings that cross: moire, the way an engraver would show light
 float w1=.5+.5*sin(62.*(length(q-vec2(.10*sin(t*.5),.07*cos(t*.4)))+.05*f1)-t*5.); float w2=.5+.5*sin(62.*(length(q+vec2(.11*cos(t*.37),.08*sin(t*.46)))+.05*f2)-t*4.2); float m=w1*w2; float ln=smoothstep(.30,.0,w1)*.5+smoothstep(.30,.0,w2)*.5;
 float k=smoothstep(.06,.55,d); o=mix(o,o*vec3(.60,.50,.90),ln*.42*k); o+=vec3(.95,.92,1.05)*smoothstep(.72,1.,m)*.26*k;
 float fan=pow(.5+.5*sin(a*46.+f1*7.+t*.25),4.)*.6+pow(.5+.5*sin(a*97.-f2*6.-t*.4),6.)*.5; o+=W*fan*.20*smoothstep(1.7,.2,d);
 o=mix(o*pw,vec3(.930,.890,1.),white); return vec4(o,1.); }'''
def rift(S,x,y,r,white=0.,pw=1.08,side=-1.):
    a=S.project(x,y); b=S.project(x+r,y); R=math.hypot(b[0]-a[0],b[1]-a[1])
    if getattr(S,'cpu',0): S.fill((.80,.72,.98)); return
    S.shader(RIFT,dict(c=(a[0],a[1]),r=R,white=white,pw=pw,side=side))
LIT='''
uniform sampler2D g; uniform vec2 L; uniform vec3 amb; uniform float rw,wash,rim,dark,hem;
float A(vec2 v){ return texture(g,v).a; }
vec3 iris(vec2 q){ vec3 i=vec3(.88,.68,1.28); i=mix(i,vec3(.50,.98,1.15),.65*smoothstep(.35,.9,.5+.5*sin(q.x*.006-q.y*.004+T*.6))); return mix(i,vec3(1.2,.58,.92),.6*smoothstep(.5,1.,.5+.5*sin(q.x*.004+q.y*.007-T*.5))); }
vec4 image(vec2 p){ vec2 q=vec2(p.x*540.,-p.y*540.); vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5; vec4 c=texture(g,v); if(c.a<.004) return vec4(0.); vec3 k=c.rgb/c.a; vec2 d=L-q; float D=length(d); d/=D+1e-3; vec2 u=vec2(d.x,-d.y)*rw/vec2(1920.,1080.);
 float s=0.,o=0.,o2=0.; for(int i=1;i<=6;i++){ float f=float(i)/6.; s+=1.-A(v+u*f); o+=1.-A(v-u*3.4*f); o2+=1.-A(v-u*.9*f); } s/=6.; o/=6.; o2/=6.; float fl=exp(-D/1300.); float l=dot(k,vec3(.3,.6,.1)); vec3 ir=iris(q);
 float eg=0.; for(int i=0;i<8;i++){ float a=float(i)*.7854; eg=max(eg,1.-A(v+vec2(cos(a),sin(a))*rw*1.15/vec2(1920.,1080.))); } k=mix(k,k*vec3(.70,.58,.46),hem*eg*smoothstep(.45,.80,l));
 k*=amb; k*=1.-dark*o; k=mix(k,k*vec3(.50,.40,.44),.85*smoothstep(.06,.75,o2)); k=mix(k,k*vec3(.84,.76,1.14)+ir*.06,clamp(wash*exp(-D/620.),0.,1.)); float e=smoothstep(.04,.80,s)*rim*(.42+.78*fl); k=mix(k,ir*(.42+.72*l),clamp(e,0.,1.)); return vec4(k,c.a); }'''
CRISP='''
uniform sampler2D g; uniform vec2 c; uniform float zm,seed;
vec4 image(vec2 p){ vec2 q=vec2(p.x*540.,-p.y*540.); vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5; vec4 t=texture(g,v); vec2 w=(q-c)/zm+seed; float n=fbm(w*.021)*.74+vnoise(w*.13)*.21+vnoise(w*.45)*.05; float th=.50+.60*(n-.5); float e=smoothstep(th-.035,th+.035,t.a); if(e<=0.) return vec4(0.); vec3 k=t.rgb/max(t.a,.01);
 vec2 d=normalize(c-q); vec2 u=vec2(d.x,-d.y)/vec2(1920.,1080.); float s=0.; for(int i=1;i<=6;i++) s+=1.-smoothstep(.2,.6,texture(g,v+u*float(i)*3.5*min(zm,1.6)).a); s/=6.; vec3 ir=mix(vec3(.92,.74,1.25),vec3(.55,.96,1.12),.6*smoothstep(.35,.9,.5+.5*sin(atan(d.x,d.y)*3.+T*.5)));
 float ed=smoothstep(.16,.0,t.a-th); k=mix(k,vec3(.93,.88,.78)*(.86+.2*vnoise(w*.35)),max(ed*.9,.45)*(1.-smoothstep(.0,.5,s))); k*=1.-.16*smoothstep(.34,.17,t.a-th)*smoothstep(.08,.17,t.a-th); k=mix(k,ir*1.02,s*.72); return vec4(k,e); }'''
def tear(S,x,y,r,t,tr,seed,behind,near=0.):
    '''a torn hole in the painted page: what is behind, then the raw skin round it, crisp where the paint has flaked off'''
    m=hole_mask(S,x,y,r,t,tr,seed); S.layer(behind,mask=m['tex'])
    with S.group(keep=True) as a: hole(S,x,y,r,t,tr,light=LIGHT,behind=False,seed=seed,power=.02)
    c=S.project(x,y); b=S.project(x+100,y); zm=math.hypot(b[0]-c[0],b[1]-c[1])/100
    with S.group(keep=True) as g: S.shader(CRISP,dict(g=a['tex'],c=(c[0],c[1]),zm=zm,seed=float(seed)*17.3))
    g['tex'].build_mipmaps(); 
    with S.group(mask=m['tex'],invert=True): S.layer_sprite(g,9*zm,17*zm,opacity=.42,flat=1.,flatcol=(.02,.01,.08),sharp=2.2+math.log2(max(zm,.5)),screen=True)
    S.layer(g); return m
def lit(S,g,L,amb=(1.02,.985,.95),rc=None,rw=6.,wash=.7,rim=.85,dark=.26,hem=.8):
    if getattr(S,'cpu',0): S.layer(g); return
    S.shader(LIT,dict(g=g['tex'],L=(float(L[0]),float(L[1])),amb=amb,rw=rw,wash=wash,rim=rim,dark=dark,hem=hem))
class _Sh:
    """stands in for the stage: draws a puppet as its own flat shadow lying on the ground"""
    def __init__(s,S,foot,v,op,z=0): s.S=S; fx,fy=foot; s.A=np.array([[1,-v[0],v[0]*fy],[0,-v[1],fy+v[1]*fy],[0,0,1.]]); s.op=op
    def sprite_m(s,img,M,z=0,**k): s.S.sprite_m(img,s.A@M,z=z,opacity=k.get('opacity',1.)*s.op,flat=1.,flatcol=(.09,.04,.14))
def shadow_dir(foot,L,k=.55):
    """ground vector for one unit of height, away from the light"""
    dx,dy=foot[0]-L[0],foot[1]-L[1]; n=max(1.,math.hypot(dx,dy)); return (dx/n*k*1.0,max(.12,dy/n*k*.62))
def wave(S,t,items,L,road=None,sh=.42,Ls=None,shk=.6,drop=.30,off=(13,20),hm=None,**lk):
    """items: (puppet, x, y, height, kwargs). Shadows first (on the road only), then the figures, backlit."""
    if not items: return
    Ls=Ls or L
    if sh>0:
        with S.group(keep=True) as g:
            for p,x,y,h,k in items:
                if k.get('air'): continue
                q={a:b for a,b in k.items() if a not in('air','shadow')}; p.S=_Sh(S,(x,y-2),shadow_dir((x,y),Ls,shk),1.); p.draw(x,y,h,t=t,**q); p.S=S
        g['tex'].build_mipmaps(); S.layer_sprite(g,3,3,opacity=sh,sharp=2.6,screen=True,mask=road['tex'] if road else None)
    with S.group(keep=True) as g:
        for p,x,y,h,k in items: q={a:b for a,b in k.items() if a!='air'}; p.draw(x,y,h,t=t,**q)
    if drop>0:
        if not getattr(S,'cpu',0): g['tex'].build_mipmaps()
        dropsh(S,g,off,drop,hm)
    lit(S,g,L,**lk); return g
def dropsh(S,g,off,k,hm=None,sharp=2.4):
    """paper shadow on the page, but never on the light"""
    q=dict(opacity=k,flat=1.,flatcol=(.02,.01,.08),sharp=sharp,screen=True)
    if hm is None or getattr(S,'cpu',0): S.layer_sprite(g,off[0],off[1],**q); return
    with S.group(mask=hm['tex'],invert=True): S.layer_sprite(g,off[0],off[1],**q)
DUSK='uniform float k,y0; vec4 image(vec2 p){ return vec4(.07,.03,.16,k*smoothstep(y0,-1.05,p.y)); }'
def dusk(S,k=.4,y0=-.15):
    if not getattr(S,'cpu',0): S.shader(DUSK,dict(k=k,y0=y0))
def road_mask(S,name,box,**k):
    with S.group(keep=True) as m: S.sprite(P+name+'_mask.png',(box[0]+box[2])/2,(box[1]+box[3])/2,w=box[2]-box[0],**k)
    return m
def star(S,i,x,y,s,rot=0,**k): S.sprite(C+f'star{i%14:02d}.png',x,y,scale=s,rot=rot,**k)
def bez(P,u):
    """smooth curve through points, u 0..1 by number of points"""
    P=np.asarray(P,float); n=len(P)-1; x=clamp(u)*n; i=min(int(x),n-1); f=x-i; a,b=P[i],P[i+1]; m0=(P[i+1]-P[i-1])/2 if i>0 else P[1]-P[0]; m1=(P[i+2]-P[i])/2 if i<n-1 else P[n]-P[n-1]
    return a*(1+2*f)*(1-f)**2+m0*f*(1-f)**2+b*f*f*(3-2*f)+m1*f*f*(f-1)
