"""s10 tools: the light behind the page, backlight on paper figures, true ground shadows, waves of figures."""
from kit import *
from kit.page import hole,hole_mask,leaves,names,vine,plan,rays
import numpy as np,math,sys,os
import importlib.util as _iu
def _mod(n,f): q=_iu.spec_from_file_location(n,f); m=_iu.module_from_spec(q); q.loader.exec_module(m); return m
dm=_mod('dm10','scenes/t_drolleries/moves.py'); hh=_mod('hh10','scenes/t_heavenhell/moves.py')
P='assets/plates/s10/'; C='assets/cut/s10/'; LIGHT=(.93,.89,1.); VIO=(0xED/255,0xE3/255,1.)
def _light():
    """kit/riftlight.py with the numbers of this scene: a small white heart, no white haze over the engraved rings, cyan kept on the side of the Fool"""
    from kit import riftlight as k; q=k.SRC
    for a,b in (("float core=smoothstep(.40,.12,d);","float core=smoothstep(.36,.17,d+.05*sin(a*13.+t*.7)*sin(a*5.-t*.4));"),("o=mix(o,W,.50*smoothstep(.85,.18,d));","o=mix(o,W,.22*smoothstep(.62,.20,d));"),("o*=mix(1.,.72,smoothstep(1.3,2.6,d));","o*=mix(1.,.80,smoothstep(1.6,4.2,d));"),
                ("-.10*side*e.x)","-.17*side*e.x)"),("+.12*side*e.x)","+.18*side*e.x)")): assert a in q,a; q=q.replace(a,b)
    return q
_SRC=None
def rift(S,x,y,r,white=0.,pw=1.,side=-1.,N=30,sp=.55,ink=.85):
    """the drawn light. r = where the white heart has ended (about .3 r it is full)"""
    global _SRC
    if getattr(S,'cpu',0): S.fill((.80,.72,.98)); return
    if _SRC is None: _SRC=_light()
    a=S.project(x,y); b=S.project(x+r,y); R=math.hypot(b[0]-a[0],b[1]-a[1])
    S.shader(_SRC,dict(c=(a[0],a[1]),r=R,white=white,pw=pw,side=side,N=float(N),sp=sp,ink=ink,px=1.))
LIT='''
uniform sampler2D g,hm; uniform vec2 L; uniform vec3 amb,veilc; uniform float rw,rim,dark,hem,hk,veil,rr;
float A(vec2 v){ return texture(g,v).a; }
vec4 image(vec2 p){ vec2 q=vec2(p.x*540.,-p.y*540.); vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5; vec4 c=texture(g,v); if(c.a<.004) return vec4(0.); vec3 k=c.rgb/c.a; vec2 d=L-q; float D=length(d); d/=D+1e-3; vec2 n=vec2(d.x,-d.y)/vec2(1920.,1080.),u=n*rw;
 float s=0.,o=0.,o2=0.; for(int i=1;i<=6;i++){ float f=float(i)/6.; s+=1.-A(v+n*rr*f); o+=1.-A(v-u*3.4*f); o2+=1.-A(v-u*.9*f); } s/=6.; o/=6.; o2/=6.; float l=dot(k,vec3(.3,.6,.1));
 float eg=0.; for(int i=0;i<8;i++){ float a=float(i)*.7854; eg=max(eg,1.-A(v+vec2(cos(a),sin(a))*rw*1.15/vec2(1920.,1080.))); } k=mix(k,k*vec3(.70,.58,.46),hem*eg*smoothstep(.45,.80,l));
 k*=amb; k*=1.-dark*o; k=mix(k,k*vec3(.52,.42,.42),.80*smoothstep(.06,.75,o2)); 
 float h=hk<0.?1.:hk*texture(hm,v+n*(rr+5.)).a; float e=smoothstep(.10,.75,s)*rim*h; k=mix(k,vec3(1.02,.97,.93)*(.55+.45*l),clamp(e,0.,1.)); k=mix(k,veilc,veil); return vec4(k,c.a); }'''
CRISP='''
uniform sampler2D g; uniform vec2 c; uniform float zm,seed;
vec4 image(vec2 p){ vec2 q=vec2(p.x*540.,-p.y*540.); vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5; vec2 w=(q-c)/zm+seed; vec2 jg=(vec2(vnoise(w*.024),vnoise(w*.024+31.))-.5)*34.+(vec2(vnoise(w*.085+7.),vnoise(w*.085+53.))-.5)*15.+(vec2(vnoise(w*.31+3.),vnoise(w*.31+71.))-.5)*5.; v+=vec2(jg.x,-jg.y)*zm/vec2(1920.,1080.); vec4 t=textureLod(g,v,0.); float n=fbm(w*.021)*.74+vnoise(w*.13)*.21+vnoise(w*.45)*.05; float th=.50+.60*(n-.5); float e=smoothstep(th-.035,th+.035,t.a); vec3 k=t.rgb/max(t.a,.01); e*=1.-(1.-smoothstep(.30,.50,dot(k,vec3(.3,.6,.1))))*(1.-smoothstep(.90,.985,t.a)); if(e<=0.) return vec4(0.);
 vec2 d=normalize(c-q); vec2 u=vec2(d.x,-d.y)/vec2(1920.,1080.); float s=0.; for(int i=1;i<=6;i++) s+=1.-smoothstep(.2,.6,textureLod(g,v+u*float(i)*1.1*min(zm,1.6),0.).a); s/=6.; vec3 ir=mix(vec3(.92,.74,1.25),vec3(.55,.96,1.12),.6*smoothstep(.35,.9,.5+.5*sin(atan(d.x,d.y)*3.+T*.5)));
 float ed=smoothstep(.16,.0,t.a-th); k=mix(k,vec3(.93,.88,.78)*(.86+.2*vnoise(w*.35)),max(ed*.9,.45)*(1.-smoothstep(.0,.5,s))); k*=1.-.16*smoothstep(.34,.17,t.a-th)*smoothstep(.08,.17,t.a-th); vec2 fl=(q-c)/zm; float po=vnoise(fl*.55+9.)*vnoise(fl*.9+3.); k*=1.-.20*smoothstep(.30,.62,po); k*=.93+.14*fbm(fl*.012+seed); float ru=abs(fract((fl.y*.96+fl.x*.27+5.*vnoise(fl*.01))/46.)-.5)*46.; k=mix(k,k*vec3(.80,.55,.50),.55*smoothstep(1.7,.5,ru)*smoothstep(.1,.5,vnoise(fl*vec2(.03,.2)))); k=mix(k,vec3(1.,.97,.92),s*.60); return vec4(k,e); }'''
def tear(S,x,y,r,t,tr,seed,behind,near=0.,neat=False):
    '''a torn hole in the painted page: what is behind, then the raw skin round it, crisp where the paint has flaked off'''
    m=hole_mask(S,x,y,r,t,tr,seed); S.layer(behind,mask=m['tex'])
    from kit import page as pg; keep=pg._ribbons        # neat: without the thin cracks that run on over the blue like stray scribbles, and a crisper paper shadow. (s11 uses this function too, without neat)
    if neat: pg._ribbons=lambda *a_,**k_:None
    try:
        with S.group(keep=True) as a: hole(S,x,y,r,t,tr,light=LIGHT,behind=False,seed=seed,power=.02)
    finally: pg._ribbons=keep
    c=S.project(x,y); b=S.project(x+100,y); zm=math.hypot(b[0]-c[0],b[1]-c[1])/100
    with S.group(keep=True) as g: S.shader(CRISP,dict(g=a['tex'],c=(c[0],c[1]),zm=zm,seed=float(seed)*17.3))
    g['tex'].build_mipmaps(); 
    with S.group(mask=m['tex'],invert=True): S.layer_sprite(g,(7 if neat else 9)*zm,(13 if neat else 17)*zm,opacity=.46 if neat else .42,flat=1.,flatcol=(.02,.01,.08),sharp=(1.3 if neat else 2.2)+math.log2(max(zm,.5)),screen=True)
    S.layer(g); return m
def lit(S,g,L,amb=(1.02,.985,.95),rc=None,rw=6.,wash=0.,rim=.85,dark=.26,hem=.8,inhole=False,veil=0.,veilc=(1.02,.985,1.05),rr=3.2):
    """inhole: the whole group stands before the light. Otherwise the thin light edge shows only where the opening (S.hm) is right behind it. (wash is no longer used)"""
    if getattr(S,'cpu',0): S.layer(g); return
    h=getattr(S,'hm',None); S.shader(LIT,dict(g=g['tex'],hm=(h or g)['tex'],hk=-1. if inhole else 1. if h else 0.,L=(float(L[0]),float(L[1])),amb=amb,rw=rw,rim=rim,dark=dark,hem=hem,veil=float(veil),veilc=veilc,rr=float(rr)))
class _Sh:
    """stands in for the stage: draws a puppet as its own flat shadow lying on the ground"""
    def __init__(s,S,foot,v,op,z=0): s.S=S; fx,fy=foot; s.A=np.array([[1,-v[0],v[0]*fy],[0,-v[1],fy+v[1]*fy],[0,0,1.]]); s.op=op
    def sprite_m(s,img,M,z=0,**k): s.S.sprite_m(img,s.A@M,z=z,opacity=k.get('opacity',1.)*s.op,flat=1.,flatcol=(.09,.04,.14))
def shadow_dir(foot,L,k=.55):
    """ground vector for one unit of height, away from the light"""
    dx,dy=foot[0]-L[0],foot[1]-L[1]; n=max(1.,math.hypot(dx,dy)); return (dx/n*k*1.0,max(.12,dy/n*k*.62))
def wave(S,t,items,L,road=None,sh=.42,Ls=None,shk=.6,drop=.30,off=(13,20),hm=None,contact=.55,**lk):
    """items: (puppet, x, y, height, kwargs). Shadows first (on the road only), then the figures, backlit."""
    if not items: return
    Ls=Ls or L
    if sh>0:
        with S.group(keep=True) as g:
            for p,x,y,h,k in items:
                if k.get('air'): continue
                q={a:b for a,b in k.items() if a not in('air','shadow','gy','gx')}; p.S=_Sh(S,(x,k.get('gy',y)-2),shadow_dir((x,y),Ls,shk),1.); p.draw(x,y,h,t=t,**q); p.S=S
        if getattr(S,'cpu',0): S.layer_sprite(g,3,3,opacity=sh,sharp=2.6,screen=True,mask=road['tex'] if road else None)
        else:
            g['tex'].build_mipmaps()
            with S.group(mask=road['tex'] if road else None): S.shader(SHIFT,dict(g=g['tex'],off=(3.,3.),lo=2.6,k=float(sh),col=(.09,.04,.14)))
    if road and contact>0: S.points([(k.get('gx',x),k.get('gy',y)-1) for p,x,y,h,k in items if not k.get('air')],[(h*w_,h*w_*.17) for w_,h in ((1.5 if p in(getattr(S,'snail',0),getattr(S,'snail_knight',0)) else .30 if 'gx' in k else .46,h) for p,x,y,h,k in items if not k.get('air'))],(.05,.02,.06,contact))
    with S.group(keep=True) as g:
        for p,x,y,h,k in items: q={a:b for a,b in k.items() if a not in('air','gy','gx')}; p.draw(x,y,h,t=t,**q)
    if drop>0:
        if not getattr(S,'cpu',0): g['tex'].build_mipmaps()
        dropsh(S,g,off,drop,hm)
    lit(S,g,L,**lk); return g
SHIFT='uniform sampler2D g; uniform vec2 off; uniform float lo,k; uniform vec3 col; vec4 image(vec2 p){ vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5-vec2(off.x/1920.,-off.y/1080.); return vec4(col,k*clamp(textureLod(g,v,lo).a,0.,1.)); }'        # a layer as its own moved shadow; it goes on at the edge of the frame, so nothing is cut off there
def dropsh(S,g,off,k,hm=None,sharp=2.4):
    """paper shadow on the page, but never on the light"""
    if getattr(S,'cpu',0): S.layer_sprite(g,off[0],off[1],opacity=k,flat=1.,flatcol=(.02,.01,.08),sharp=sharp,screen=True); return
    q=dict(g=g['tex'],off=(float(off[0]),float(off[1])),lo=float(sharp),k=float(k),col=(.02,.01,.08))
    if hm is None: S.shader(SHIFT,q); return
    with S.group(mask=hm['tex'],invert=True): S.shader(SHIFT,q)
def bwalk(p,rate=2.,amp=1.,ph=0.):
    """the W.102 beasts are drawn in mid stride, so a swing round that pose hardly shows. This one closes the legs (body up) and opens them again (body down)"""
    q=dm.beast_walk(p+ph,rate,amp); a=math.sin(2*math.pi*(p+ph)*rate); q['legL']=(-5+12*a)*amp; q['legR']=(6-12*a)*amp; q['root']=(1.6*math.sin(math.pi*(p+ph)*rate)*amp,0,(-13 if a<-.3 else -4 if a<.3 else 0)*amp); return q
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
