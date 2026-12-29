"""s35 The Loom. See NOTES.md. loom.py: every time and place. bake.py: the plates. Everything is drawn here: ground, sky and the woven round are ray-cast, threads and leaves are drawn as true places in the same space."""
import sys,os; sys.path[:0]=['scenes/s35']
from kit import *; from kit.acting import beats
import numpy as np,math,cv2,moderngl,skia; from PIL import Image
import loom as K; from loom import ease,sm
DUR=10.5; P='assets/plates/s35/'; FO=K.FOC
# ---------------------------------------------------------------- sky and ground
WORLD='''
uniform vec3 E,Rr,Uu,Ff,CC; uniform float rh,nf,shd,lt,ln,dg; uniform sampler2D land,lbare,far,fbare,day,night;
// the wheel is the only light once night has come: E falls off with the distance from its middle
vec3 lamp(float e){ return vec3(.33,.38,.54)+vec3(.86,.62,.34)*min(e,1.1); }
vec3 nightat(vec3 d,out float st,out float r){ vec3 c0=normalize(CC-E),ex=normalize(cross(c0,vec3(0,0,1))),ey=cross(ex,c0); float k=max(dot(d,c0),.05); vec2 z=vec2(dot(d,ex),dot(d,ey))/k*1400./1.09; r=length(z); float a=atan(z.y,z.x); st=vnoise(vec2(a*110.,r*.004))*.55+vnoise(vec2(a*320.,r*.007))*.45; vec3 n=texture(night,vec2(.5)+vec2(z.x,-z.y)/2800.).rgb;
 float in_=smoothstep(292.,262.,r); float f=mix(1.40,.95,smoothstep(300.,560.,r))*mix(1.,.36,smoothstep(520.,1150.,r+(st-.5)*220.)); n=mix(n,mix(n*f,n*.55+vec3(.012,.022,.085),in_),ln); n+=ln*vec3(.95,.60,.24)*(1.-in_)*exp(-pow(max(r-270.,0.)/105.,1.2)-(st-.5)*1.8)*.60; return n; }
vec3 sky(vec3 d){ vec3 c0=normalize(CC-E),ex=normalize(cross(c0,vec3(0,0,1))),ey=cross(ex,c0); float az=atan(d.x,d.y),el=atan(d.z,length(d.xy)); vec2 q=vec2(az,el)*1400.;
 vec2 u=vec2(.47+q.x/5200.,1.-(q.y-70.)/950.); vec3 c=texture(day,vec2(u.x,clamp(u.y,.004,.99))).rgb; c=mix(c,vec3(.10,.24,.52)*(.75+.6*c.b),smoothstep(.35,-.02,u.y)*.75); c=mix(c,vec3(dot(c,vec3(.33)))*vec3(.70,1.0,1.34),.50); c=(c-.5)*1.10+.5; c=mix(c,vec3(.90,.92,.88),smoothstep(260.,90.,q.y)*.70);
 float k=dot(d,c0); if(k>.05){ vec2 z=vec2(dot(d,ex),dot(d,ey))/k*1400.; float r=length(z),a=atan(z.y,z.x); float st=vnoise(vec2(a*110.,r*.004))*.55+vnoise(vec2(a*320.,r*.007))*.45;
  float br=vnoise(vec2(a*26.,r*.006))*.6+vnoise(vec2(a*70.,r*.011))*.4; float gd=dg*exp(-pow(length(z*vec2(.82,1.25))/(330.+240.*(br-.35)),2.)); c*=1.-.20*dg*smoothstep(300.,900.,r); c=mix(c,vec3(1.04,.98,.84)*(.93+.16*br),gd*.86);          // the day gathers inside the ring, in strokes
   float m=smoothstep(-1.,1.,(nf-r+(st-.5)*620.)/90.); float s2,r2; vec3 n=nightat(d,s2,r2); c=mix(c,n,m); }
 return c; }
vec4 image(vec2 p){ vec3 d=normalize(Ff*1400.+Rr*p.x*540.+Uu*p.y*540.); vec3 c=sky(d); float FY=185.;
 float tf=(FY-E.y)/d.y; vec3 Q=E+d*tf; float jag=(fbm(vec2(Q.x*.12,Q.z*.2+Q.y*.12))-.5)*16.;
 if(tf>0.&&Q.z<32.){ vec2 u=vec2(.5+Q.x/280.,1.-(Q.z+44.)/76.6); vec3 LD=CC-Q; float el=1900./dot(LD,LD); vec4 f=texture(far,u,-.4),b=texture(fbare,u,-.4); float q=length(vec2(Q.x/.82,(FY-92.)/.78+Q.z*1.2)); float m=smoothstep(-.6,.6,rh+jag-q); vec4 g=mix(f,b*vec4(vec3(.93),1.),m); float e=exp(-pow((rh+jag-q)/1.3,2.)); g.rgb+=vec3(.5,.36,.12)*e*g.a*step(1.,rh); g.rgb*=mix(vec3(1),lamp(el),lt); float s2,r2; vec3 n2=nightat(d,s2,r2); float dn=smoothstep(3.,26.,Q.z+(s2-.5)*46.)*lt; g.rgb=mix(g.rgb,n2*g.a,dn*.92); c=c*(1.-g.a)+g.rgb; }
 if(d.z<0.){ float t=-E.z/d.z; vec3 G=E+d*t; if(G.y<FY){ vec2 u=vec2((G.x+120.)/240.,1.-(G.y-20.)/161.); u.x=1.-abs(1.-mod(abs(u.x),2.)); vec3 l=texture(land,u,-.5).rgb,b=texture(lbare,u,-.5).rgb; float j=(fbm(G.xy*.16)-.5)*15.+(fbm(G.xy*.9)-.5)*3.; float q=length(vec2(G.x/.82,(G.y-92.)/.78)); float s=rh+j-q; float w=t/1400.*1.5; float m=smoothstep(-w,w,s);
   float hz=smoothstep(60.,185.,G.y); l=mix(l,vec3(.55,.68,.74),hz*.42); l*=1.02+.16*smoothstep(.45,.75,fbm(G.xy*.035+3.))-.10; b=mix(b,vec3(.84,.79,.68),hz*.45);
   vec3 LG=CC-G; float eg=pow(38./length(LG),3.); vec2 lg=G.xy-vec2(CC.x,CC.y-8.); eg*=.86+.34*vnoise(vec2(atan(lg.y,lg.x)*26.,length(lg)*.02)); if(rh>1.){ b*=1.-.42*exp(-max(s,0.)/1.1); l+=vec3(.45,.32,.10)*exp(-pow((s+.7)/.8,2.)); }
   vec3 g=mix(l,b,m); vec2 sq=(G.xy-CC.xy)/vec2(30.,26.); g*=1.-shd*(1.-lt)*exp(-pow(length(sq),3.)); g*=mix(vec3(1)+dg*(vec3(.16,.13,.05)*exp(-dot(lg,lg)/1500.)-.10*smoothstep(30.,90.,length(lg))),lamp(eg),lt); float fe=smoothstep(FY,FY-26.,G.y+(fbm(G.xy*vec2(.05,.2))-.5)*16.); float al=1.; c=mix(c,g,fe); } }
 return vec4(c,1.); }'''
ROUND='''
uniform vec3 E,Rr,Uu,Ff,CC,RR,RU,RN; uniform float w,ws,sc,wp,sp,lit,mesh_,part,gap; uniform sampler2D rnd,rma;
// while the land is small, what stands on its rim is drawn taller, or nobody would know it
vec2 un(vec2 q){ float r=length(q)/sc,s=mix(1.7,1.,clamp((sc-.64)/.36,0.,1.)); return q/sc*(r>.6?(.6+(r-.6)/s)/r:1.); }
vec3 pic(vec2 q,float px){ vec2 u=vec2(.5)+un(q)*.5; return textureLod(rnd,u,max(0.,log2(px/sc*2048.))).rgb; }
float ma(vec2 q,float px){ vec2 u=vec2(.5)+un(q)*.5; if(abs(u.x-.5)>.5||abs(u.y-.5)>.5) return 0.; return textureLod(rma,u,max(0.,log2(px/sc*1024.))).r; }
// tapestry: every ring is one thread that runs on, over one ray and under the next; its colour changes along the thread
vec4 weave(float r,float a,float n,float px){ float rc=r*n,ri=floor(rc),x=rc-ri-.5,dv=exp2(floor(log2(max(6.28318*(ri+.5)*.55,6.))+.5)),ac=a/6.28318*dv; float h0=hash12(vec2(ri,3.)),h1=hash12(vec2(ri,9.));
 float up=.5+.5*cos(3.14159*(ac+ri)); float a2=a+(h0-.5)*.9/n/max(r,.02); vec3 c=pic((ri+.5)/n*vec2(cos(a2),sin(a2)),.34/n);
 float hw=.415+.075*up+.03*(h1-.5); float b=sqrt(max(0.,1.-pow(x/hw,2.))); float ply=.5+.5*sin(6.28318*(ac*2.6+x*1.25+h1)); float th=(.34+.72*b)*(.74+.30*up)*(.86+.20*ply)*(.92+.16*h0); th=mix(gap,th,smoothstep(hw+.03,hw-.06,abs(x)));
 float vis=smoothstep(.34,.11,px*n); float sh=mix(1.,th*1.12,vis); return vec4(c*sh,sh); }
vec4 image(vec2 p){ vec3 d=normalize(Ff*1400.+Rr*p.x*540.+Uu*p.y*540.); float dn=dot(d,RN); if(abs(dn)<.0005) return vec4(0); float t=dot(CC-E,RN)/dn; if(t<0.) return vec4(0); vec3 H=E+d*t-CC; vec2 z=vec2(dot(H,RR),-dot(H,RU))/RAD; float r=length(z); float px=t/1400./RAD/max(abs(dn),.15);
 if(r>1.02) return vec4(0); float a0=atan(z.y,z.x),a=mod(a0-sp+6.28318*2.,6.28318); vec2 q=r*vec2(cos(a),sin(a)); vec4 o=vec4(0); float rim=.60*sc*smoothstep(0.,.5,w);
 if(part<1.5){          // the bare warp: gold rays that wait for their weft, and the light of the small land on them
  float gl=lit*exp(-max(r-rim*.94,0.)*5.5)*smoothstep(.02,.2,w); o=vec4(vec3(1.30,.86,.36)*(.55+.75*gl),gl*.62);
  float nw=128.; float wv=abs(fract(a0/6.28318*nw)-.5)/nw*6.28318*r; float tw=max(px*1.15,.0030); float al=smoothstep(tw+px*.5,tw-px*.5,wv)*step(r,wp)*step(.012,r); vec3 gc=vec3(1.22,.88,.38)*(.78+.30*sqrt(max(0.,1.-pow(wv/tw,2.))))*(.90+.16*sin(a0*37.))*mix(1.,.72+1.05*exp(-max(r-rim,0.)*3.2),lit); o=vec4(mix(o.rgb,gc,al),max(o.a,al)); }
 if(part!=1.&&w>0.){ float n0=48.; float ri=floor(r*n0); float seg=floor(a/6.28318*48.); float e=max((ri+hash12(vec2(seg,ri))*.9)/n0*.985,r-1./n0); float W=w*sc; float dl=1.-smoothstep(W-px,W+px,e); dl*=ma(q,px); float ds=ws>0.?1.-smoothstep(ws-px,ws+px,e):0.; float dn_=max(dl,ds);
  if(dn_>0.){ float L=max(log2(mesh_/max(px,1e-5)/n0),0.),l0=floor(L),k=smoothstep(.25,.75,L-l0); vec4 cw=weave(r,a,n0*exp2(l0),px); if(k>.001) cw=mix(cw,weave(r,a,n0*exp2(l0+1.),px),k); vec3 fine=pic(q,px); vec3 c=mix(cw.rgb,fine*(.12+.92*cw.a),.74);
   float bl=smoothstep(.02,.16,c.b-c.r)*smoothstep(.60,.52,r/sc); c+=vec3(.20,.23,.22)*bl*smoothstep(.62,.90,vnoise(vec2(a*2.+r/sc*16.-T*1.5-2.25,r/sc*46.+a*2.)));          // the river runs
   float W2=ws>0.?ws:W; float fr=exp(-pow((r-W2)*16.,2.))*step(W2,.999)*smoothstep(.88,.80,ws>0.?0.:w); c+=vec3(.55,.40,.16)*fr*.8;
   c*=1.05+.13*dot(z,vec2(-.55,-.75))-.22*smoothstep(.93,1.,r); float rs=r/sc; float st=floor(rs*6.+.35*sin(a*5.))/6.; c*=mix(vec3(1),mix(vec3(1.30,1.18,1.0),vec3(.96,.95,1.02),smoothstep(.0,1.,mix(rs,st,.35))),lit); c*=1.-.30*lit*smoothstep(.61,.65,rs)*(1.-smoothstep(.72,1.,sc))*(1.-ds); float sn=exp(-pow(rs/.11,2.)); c=mix(c,vec3(1.30,1.10,.70)*(.55+.55*dot(c,vec3(.4))),lit*sn*.60); c+=lit*vec3(.26,.16,.045)*exp(-pow(rs/.30,2.));
   o=vec4(mix(o.rgb,c,dn_),max(o.a,dn_)); } }
 if(part<1.5){ float g=smoothstep(.012+px,.012,abs(r-1.004)); vec3 cord=vec3(.86,.62,.24)*(.6+.55*abs(sin(a0*150.+r*200.)))*(1.1-.3*z.y)*mix(1.,.86,lit); o=vec4(mix(o.rgb,cord,g),max(o.a,g)); } return o; }'''.replace('RAD','%.1f'%K.R)
TV='''#version 430
in vec2 c; in vec4 ab; in vec2 wd; in vec4 ca; in vec4 cb; uniform vec2 RS; out float x; out float hw; out vec4 col; out float al;
void main(){ vec2 a=ab.xy,b=ab.zw,d=b-a; float L=max(length(d),1e-4); d/=L; vec2 n=vec2(-d.y,d.x); float W=mix(wd.x,wd.y,c.x); hw=W*.5; x=(c.y*2.-1.)*(hw+1.); col=mix(ca,cb,c.x); al=c.x*L; vec2 p=mix(a,b,c.x)+n*x; gl_Position=vec4(p.x/RS.x*2.-1.,1.-p.y/RS.y*2.,0.,1.); }'''
TF='''#version 430
in float x; in float hw; in vec4 col; in float al; out vec4 o; void main(){ float h=max(hw,.5); float k=clamp(h+.5-abs(x),0.,1.)*min(1.,hw/.5+.0); float s=clamp(x/h,-1.,1.); vec3 c=col.rgb*(.62+.55*sqrt(max(0.,1.-s*s))-.16*s); float a=k*col.a; o=vec4(c*a,a); }'''
class Threads:
    def __init__(s,S):
        g=S._gl; s.S=S; s.p=g.program(vertex_shader=TV,fragment_shader=TF); s.q=g.buffer(np.array([0,0,0,1,1,0,1,1],'f4').tobytes()); s.n=30000; s.b=g.buffer(reserve=s.n*56,dynamic=True); s.va=g.vertex_array(s.p,[(s.q,'2f','c'),(s.b,'4f 2f 4f 4f/i','ab','wd','ca','cb')])
    def draw(s,P0,P1,w0,w1,c0,c1):
        d=np.concatenate([P0,P1,w0[:,None],w1[:,None],c0,c1],1).astype('f4')[:s.n]; S=s.S
        if not len(d): return
        s.b.write(d.tobytes()); S._cur.use(); S._gl.blend_func=(moderngl.ONE,moderngl.ONE_MINUS_SRC_ALPHA); s.p['RS']=(S.RW,S.RH); s.va.render(moderngl.TRIANGLE_STRIP,instances=len(d))
Z=lambda f:'assets/plates/s35/t/'+f
# what stands on the land: picture, x, y, height
TH=[('chapel',60,172,11),('clump_c',70,170,9),('clump',-66,172,10),('castle',-27,170,19),('clump_a',-52,160,9),('tree_flora3',50,158,11),('clump_c',18,166,8),('house_done',37,150,9),('clump_a',62,146,11),('maytree',-70,143,12),('clump',88,138,12),('moathouse',-88,150,12),
    ('sheep1',22,136,2.8),('sheep3',28,133,3.1),('clump_a',52,128,10),('horses',46,116,5.4),('clump_c',-62,118,10),('tree_flora3',67,112,13),('sheep1',36,103,2.7),('sheep3',41,100,3.),('house_done',-54,104,9.5),('maytree',-70,96,13),('maytree',61,92,13)]
BAND=[('clump_c',9),('tree_round',7),('clump_a',9),('clump_c',7)]
_g=np.random.default_rng(4)
for i in range(26): TH.append((BAND[i%4][0],-118+236*i/25+_g.normal(0,3),178+_g.normal(0,2.5),4.5+3*_g.random()))
TH.sort(key=lambda o:-o[2])
MAN=(-34.,87.5,9.2)
def setup(S):
    global T0; T0={(x,y):t_at(x,y) for _,x,y,_h in TH}; prepare(S); S.edge=.85; S.fool=Puppet(S,'assets/cut/fool/motley'); S.th=Threads(S); S.cards=Cards(S)
    for n in ('land.jpg','land_bare.jpg','far.png','far_bare.png','day.jpg','night.jpg','round.jpg'): S.tex(P+n)
    S.tex(P+'night.jpg').repeat_x=False
    L=cv2.GaussianBlur(np.asarray(Image.open(P+'land.jpg').convert('RGB').resize((960,644),Image.BOX)).astype('f4')/255,(0,0),2.2); F=np.asarray(Image.open(P+'far.png').convert('RGB').resize((600,164),Image.BOX)).astype('f4')/255; S.lmap,S.fmap=L,F[70:150].mean(0)
def color(S,tau):
    x,y=K.base(tau); L=S.lmap; u=np.clip(((x+120)/240*L.shape[1]).astype(int),0,L.shape[1]-1); v=np.clip(((1-(y-20)/161)*L.shape[0]).astype(int),0,L.shape[0]-1); c=L[v,u]
    f=S.fmap[np.clip(((.5+K.FARX/280)*600).astype(int),0,599)]*np.array([.80,1.,1.22]); f=np.where((K.JB[:,3:]*7.13%1.)<.22,f,S.fcol)[:,None]; k=np.clip((tau-K.T_FAR-.1)/.35,0,1)[...,None]; c=c*(1-k)+f*k; m=c.mean(-1,keepdims=True); c=np.clip(m+(c-m)*1.45,0,1); return np.clip(c*1.22+.03,0,1.15)
smv=lambda u:(lambda w:w*w*(3-2*w))(np.clip(u,0,1))
def strands(S,t,cm,A,B,tl,hd,M,c,wd,al,g0=1.,g1=1.,rn=None):
    "threads from A to B (NT x 3), seen from tl to hd of their length"
    rn=K.RND if rn is None else rn; s=S.ss; v=tl[:,None]+(np.maximum(hd,tl)-tl)[:,None]*np.linspace(0,1,M)[None]; Pw=A[:,None]*(1-v[...,None])+B[:,None]*v[...,None]; c=c(v)
    q,z=K.project(Pw.reshape(-1,3),t,cm); q=q.reshape(-1,M,2); z=z.reshape(-1,M); i=np.where((hd>tl)&(z.min(1)>1.))[0]; q=(q+np.array([960,540]))*s; W=np.maximum(wd*(.7+.8*rn)[:,None]*FO/z*s,.6*s)
    pu=np.clip(1-abs(((v*1.3-t*1.25+rn[:,None]*7)%1.)-.5)/.07,0,1)[...,None]; c=c*(1+.55*pu)*(1-.35*rn)[:,None,None]*(np.asarray(g0)*(1-v[...,None])+np.asarray(g1)*v[...,None])          # light runs up them
    c4=np.concatenate([c,np.full(v.shape+(1,),al)],-1); f=lambda a,b:a[i][:,b].reshape(-1,*a.shape[2:]); a_,b_=slice(0,M-1),slice(1,M); S.th.draw(f(q,a_),f(q,b_),f(W,a_),f(W,b_),f(c4,a_),f(c4,b_))
def threads(S,t,low,cm):
    lt=light(t); lo=1-lt*np.array([.50,.46,.34]); hi=1+lt*np.array([.30,.16,-.08])
    if t<K.T_UP[0] or t>K.T_OFF[1]+.1: return
    J=K.JB; Lf=[K.leaf(k,t) for k in range(K.NL)]; O=np.stack([l[3] for l in Lf]); Ax=np.stack([l[2] for l in Lf]); r,u,n=K.basis(t); o=O[K.KK]+Ax[K.KK]*(J[:,2:3]-.5)*.5
    if low:
        hd=smv((t-K.T_UP[0]-J[:,3]*.45)/(K.T_UP[1]-K.T_UP[0]-.2)); tl=np.clip((t-K.T_FAR-J[:,3]*.35)/.55,0,1)**1.6
        unravel(S,t,cm,O,lo); x,y=K.base(np.full((K.NT,1),t)); strands(S,t,cm,np.stack([x[:,0],y[:,0],np.zeros(K.NT)],-1),o,tl,hd,11,lambda v:color(S,np.maximum(t-v*.9,K.T_UP[0]+.02)),.085,.80,lo,1.)
        hd=smv((t-K.T_FAR-.05-J[:,2]*.5)/.7); tl=np.clip((t-K.T_OFF[0]-J[:,3]*.30)/.55,0,1)**1.6; strands(S,t,cm,np.stack([K.FARX,np.full(K.NT,K.FAR-1.),K.FARZ],-1),o,tl,hd,8,lambda v:color(S,np.full_like(v,99.)),.10,.80,lo,1.)
    else:
        w=K.edge(t); hd=np.clip((t-K.T_IN[0]-J[:,3]*.12)/(K.T_IN[1]-K.T_IN[0]-.12),0,1)**1.3; tl=np.clip((t-K.T_OFF[0]-.45-J[:,3]*.12)/.38,0,1)**1.5
        lr=O-K.C; aa=np.arctan2(lr@u,lr@r)[K.KK]+K.FAN*(.62+.36*sm((t-6.2)/.9)); re=K.R*w; En=K.C+re*(np.cos(aa)[:,None]*r+np.sin(aa)[:,None]*u)+n*.06; strands(S,t,cm,o,En,tl,hd,5,lambda v:np.clip(color(S,np.maximum(t-.9-v*.25,K.T_UP[0]+.02))*1.08,0,1.2),.10,.96,1-.12*lt,hi)
def t_at(x,y): d=math.hypot((x-K.G0[0])/.82,(y-K.G0[1])/.78)-2; return next((i/96. for i in range(170,900) if K.rho(i/96.)>d),9.)
def bare_at(x,y,t): return min(1.,max(0.,(t-T0[(x,y)])/.75))          # how far it is unravelled, from the top down
def prepare(S):
    "threads that a house, a tree, a sheep gives up: twelve for each, in its own colours"
    A,C,TB,V=[],[],[],[]; g=np.random.default_rng(12)
    for n,x,y,h in TH:
        a=np.asarray(Image.open(Z(n+'.png'))).astype('f4')/255; H,Wd=a.shape[:2]; m=26 if h>8 and y<175 else 12
        for i in range(m):
            u=(i+.5)/m; col=a[:,int(u*Wd)]; k=np.where(col[:,3]>.6)[0]
            if len(k)<8: continue
            v=k[0]/H; c=col[k][int(g.random()*len(k)*.8):][:max(4,H//8),:3].mean(0); e=c.mean(); A.append((x+(u-.5)*h*Wd/H,y-.3,h)); C.append(np.clip((e+(c-e)*1.7)*1.35+.03,0,1.1)); TB.append(T0[(x,y)]); V.append(v)
    S.u=dict(A=np.array(A),C=np.array(C),t=np.array(TB),v=np.array(V),k=g.integers(0,16,len(A)),r=g.random(len(A)))
    cc=S.u['C']; PL=np.array([[.86,.52,.20],[.26,.56,.76],[.40,.60,.18],[.74,.68,.22],[.70,.30,.15],[.20,.44,.72],[.52,.66,.20],[.88,.62,.26]]); j=(K.KK*3)%8; q_=np.random.default_rng(3); S.fcol=np.where(q_.random((K.NT,1))<.80,PL[j],PL[q_.integers(0,8,K.NT)])          # each leaf takes one thing: field, river, meadow, ploughland, roofs
def unravel(S,t,cm,O,lo):
    q=S.u; b=np.clip((t-q['t'])/.75,0,1); 
    if b.max()<=0 or t>8: return
    hd=smv((t-q['t']-q['r']*.15)/.55); tl=np.clip((t-q['t']-.75-q['r']*.25)/.6,0,1)**1.5; P0=np.stack([q['A'][:,0],q['A'][:,1],q['A'][:,2]*(1-np.maximum(b,q['v']))],-1)
    ox=O[:,0]; order=np.argsort(ox); f=np.clip((q['A'][:,0]+75)/150,0,.999)*16; to=order[np.clip(f+(q['r']-.5)*3,0,15).astype(int)]
    strands(S,t,cm,P0,O[to],tl,hd,9,lambda v:np.broadcast_to(q['C'][:,None],v.shape+(3,)),.10,.90,lo,1.,rn=q['r'])
def fall(S,t,cm,x,y,h,wd,q,lt,op=.62):
    "the long shadow on the land, away from the wheel"
    if lt<=0: return
    b=np.array([x-K.C[0],y-K.C[1]+4.]); d=np.linalg.norm(b); L=min(34.,h*d/max(6.,K.C[2]-h)); e=b/d; T_=np.array([[x+e[0]*L,max(40.,y+e[1]*L),0.]]); (q2,),_=K.project(T_,t,cm); v=q2-q; l=math.hypot(*v); S.sprite(P+'shade.png',q[0]+v[0]*.46,q[1]+v[1]*.46,w=l*1.15+wd*.6,h=max(wd*.24,6),rot=math.degrees(math.atan2(v[1],v[0])),opacity=op*lt)
def toward(S,t,cm,q,k=2.6):
    c=K.project(K.C[None],t,cm)[0][0]; v=c-np.asarray(q); v=v/max(1.,np.linalg.norm(v)); S.light=(v[0]*k,v[1]*k)
def things(S,t,cm,near=False):
    e=cm[0]; lt=light(t); L0=S.light
    for n,x,y,h in TH:
        (q,),(z,)=(lambda a:(a[0],a[1]))(K.project(np.array([[x,y,0.]]),t,cm))
        if z<8: continue
        px=h*FO/z
        if abs(q[0])>1100+px or q[1]-px>560: continue
        b=bare_at(x,y,t); hz=min(.45,max(0,(y-70)/115*.40)); tn=lamp(x,y-6,h*.5,lt); fx=dict(tint=tn,rim=.55*lt*min(1,px/90)); far=n=='castle'; cr=(0,0,1,.955) if n in('castle','chapel') else (0,0,1,1); fx['crop']=cr
        if y<150: fall(S,t,cm,x,y,h,px*.8,q,lt)
        S.sprite(P+'shade.png',q[0]+px*.10*(1-lt),q[1],w=px*1.25,h=px*.20,opacity=(.55-.75*hz)*(1-.4*b)); toward(S,t,cm,(q[0],q[1]-px*.5)); dy=px*(.055 if far else .03)
        if b>0: S.sprite(Z(n+'_bare.png'),q[0],q[1]+dy,h=px,anchor=(.5,1),**{**fx,'rim':.20*lt,'tint':tuple(np.array(tn)*(1+lt*np.array([.20,.24,.22])))})
        if b<1:          # its picture runs off upwards as threads: strips of uneven length
            N=1 if b<=0 else 24
            for i in range(N):
                v0=0 if b<=0 else max(0.,b*1.12-.12*rnd(n,x,i))
                if v0<cr[3]: S.sprite(Z(n+'.png'),q[0],q[1]+dy,h=px,anchor=(.5,1),flat=hz*.8*(1-.6*lt),flatcol=(.50,.66,.74),edge=.35*(b<=0),sat=1.12,**{**fx,'crop':(i/N,v0,(i+1)/N,cr[3])})
        if px>60 and n in('house_done','moathouse','chapel','castle','maytree','clump'):          # grass at the foot: nothing hangs over the field
            w=px*{'house_done':1.36,'moathouse':.86,'chapel':.62,'castle':1.36}.get(n,.5); r=np.random.default_rng(int(x*7+y)+2000); m=max(2,int(w/42))
            for i in range(m):
                xx=q[0]+(i-(m-1)/2)*w/m*.98+r.normal(0,3); hh=13+px*.07*r.random(); f_='assets/plates/s02/tuft%d.png'%(i%2); yy=q[1]+dy+4+(px*.02 if n!='house_done' else px*(-.075+.02*abs(i-m*.45)/m*0) if i==0 else 0)
                S.sprite(f_,xx,yy,h=hh,anchor=(.5,.9),opacity=1-b*.999,flip=bool(i%3==1),tint=tn); S.sprite(f_,xx,yy,h=hh,anchor=(.5,.9),opacity=b*.8,sat=0,tint=tuple(np.array(tn)*np.array([1.15,1.0,.8])),flat=.45,flatcol=(.62,.54,.42)) if b>0 else None
    S.light=L0
BIRD=[(-300,-250,26,-34,3),(-250,-228,20,-31,1),(-352,-215,22,-33,5),(420,-300,18,-26,2),(462,-282,15,-25,6)]
def small(S,t,cm):
    "life in the quiet valley: a boat on the river, birds that leave when the row comes"
    p=step(t); lt=light(t); x=-4-2.2*min(p,2.375); (q,),(z,)=K.project(np.array([[x,85.,0.]]),t,cm); px=2.7*FO/z; b=sm((t-2.3)/.3); dr=p>=2.375; ro=0 if not dr else pick(p,[(0,-7),(2.5,4),(2.625,7)]); tn=lamp(x,85,1,lt); L0=S.light; toward(S,t,cm,q)
    if t<K.T_GO[0]+1:
        if dr: S.sprite(P+'shade.png',q[0]+4,q[1]+px*.07,w=px*4.3,h=px*.52,opacity=.95,rot=3); S.sprite(P+'shade.png',q[0]+px*.1,q[1]+px*.10,w=px*2.6,h=px*.24,opacity=1.,rot=4)
        yy=q[1]+(1.5*math.sin(p*3) if not dr else px*.10); S.sprite(Z('skiff.png'),q[0],yy,h=px,anchor=(.5,.9),rot=ro,shadow=.2*(not dr),tint=tn,rim=.4*lt)
        if b>0: S.sprite(Z('skiff_bare.png'),q[0],yy,h=px,anchor=(.5,.9),opacity=b,rot=ro,tint=tuple(np.array(tn)*(1+.12*lt)),rim=.2*lt)
    S.light=L0
    if t<5:
        fl=0 if p<.75 else (p-.75)
        for x,y,h,v,i in BIRD: k=(int(p*8)+i)%4; S.sprite(f'assets/plates/s02/crow{(0,1,2,1)[k]}.png',x+v*p-fl*170,y+math.sin(p*2+i)*6-fl*fl*70,h=h,flat=.35,flatcol=(.3,.4,.5),screen=True)
KN=dict(root=(0,-20,352),hips=2,torso=13,head=31,crest=-14,armL=66,foreLo=58,armR=8,foreR=-6,legL=34,shinL=-127,legR=4,shinR=-97,mouth=(0,0,0,1.6,1.7),eyes=(0,0,0,1.15,1.15))          # leans back, head in his neck, mouth open, one open hand up to the light, the Compass forgotten on the ground
WLK=(4.375,5.0)          # five steps out onto the emptied ground, where nothing stands behind him
A=[dict(t=0,pose=dict(torso=0,head=-4,armL=-10,armR=8,legL=-9,shinL=3,legR=9,shinR=-3),face='calm'),
   dict(t=1.0,pose=dict(torso=-9,head=-18,armL=-16,armR=12,legL=-10,shinL=3,legR=10,shinR=-3),face='wonder',mv=2),          # something over his head
   dict(t=2.625,pose=dict(torso=-16,head=-14,armL=-34,foreL=-10,armR=34,legL=-28,shinL=14,legR=16,shinR=0),face='shock',mv=2),          # he starts back
   dict(t=4.375,pose=dict(torso=4,head=20,armL=14,foreLo=20,armR=6,mouth=(0,0,0,1.6,1.7),eyes=(0,0,0,1.15,1.15)),face='wonder',mv=2,ant=False),          # drawn towards it, head up
   dict(t=5.0,pose=KN,face='wonder',mv=3,ant=False)]          # the wheel stands in the night: he goes down on his knees, and stays there
def man(S,t,cm):
    if t>K.T_GO[0]+.9: return
    x,y,h=MAN; p=step(t); k=min(1,max(0,(p-WLK[0]+.125)/(WLK[1]-WLK[0]))); x,y,h=x+11.5*k,y-9.*k,h*(1+.10*k); q,z=K.project(np.array([[x,y,0.]]),t,cm); q=q[0]; px=h*FO/z[0]; a=beats(t,A); lt=light(t); w={j:v for j,v in walk(p,rate=2.,amp=.9).items() if j in('legL','legR','shinL','shinR')} if 0<k<1 else {}; a['pose']={**a['pose'],**w}; fall(S,t,cm,x,y,h,px*.34,q,lt,.85); L0=S.light; toward(S,t,cm,(q[0],q[1]-px*.6),3.2); tn=tuple(np.maximum(lamp(x+8,y,h,lt),1.18*lt))
    S.sprite(P+'shade.png',q[0]+px*.10*(1-lt),q[1]+1,w=px*.55,h=px*.12,opacity=.95); S.fool.draw(q[0],q[1]+px*.02,px,t=t,pose={**a['pose'],'root':tuple(np.array(a['pose'].get('root',(0,0,0)))*(1,px/1000,px/1000))},face=a['face'],show=('compass','crown','openL'),flip=True,rim=.45+.35*lt,shadow=.3*(1-lt),seed=3,tint=tn); S.light=L0
CV="""#version 430
in vec4 p; in vec2 uv; in vec3 wp; in vec4 k; out vec2 v; out vec3 P; out vec4 q; uniform vec2 RS; void main(){ v=uv; P=wp; q=k; gl_Position=p; }"""
CF="""#version 430
in vec2 v; in vec3 P; in vec4 q; out vec4 o; uniform sampler2DArray tx; uniform vec3 CC,E; uniform float lt,gl,dg;
void main(){ vec4 c=q.y<0.?vec4(.80,.58,.25,1.):texture(tx,vec3(v,q.y),-.4); float d=length(P-CC); float in_=1.-smoothstep(23.5,36.5,d); vec3 r=c.rgb; float g=smoothstep(.10,.55,max(r.r,r.g));
 vec3 day=mix(vec3(1.04,1.03,1.0),mix(vec3(.62,.70,.86),vec3(1.50,1.30,.96),smoothstep(46.,20.,d))*(.82+.36*smoothstep(-.1,1.1,v.x)),dg); vec3 nt=mix(vec3(.84,.86,.98),vec3(1.40,1.20,.90),in_); r*=mix(day,nt,lt); r+=c.a*lt*vec3(.24,.14,.05)*pow(in_,2.); r+=c.a*vec3(.20,.33,.50)*pow(1.-q.z,3.)*.55; r+=c.a*(1.-g)*vec3(.10,.12,.17)*q.w; float far_=smoothstep(66.,150.,length(P-E)); r=mix(r,c.a*vec3(.42,.55,.68),far_*.50*dg);
 float h=length((v-vec2(.5,.235))*vec2(.4,1.)*11.6); r+=c.a*gl*vec3(1.,.72,.34)*exp(-pow((h-.42)/.34,2.))*.8; o=vec4(r,c.a); }"""
class Cards:
    def __init__(s,S):
        g=S._gl; a=np.load(P+'cards.npy'); s.t=g.texture_array((a.shape[2],a.shape[1],a.shape[0]),4,a.tobytes()); s.t.build_mipmaps(); s.t.anisotropy=8.; s.t.repeat_x=s.t.repeat_y=False; s.p=g.program(vertex_shader=CV,fragment_shader=CF); s.b=g.buffer(reserve=400000,dynamic=True); s.va=g.vertex_array(s.p,[(s.b,'4f 2f 3f 4f','p','uv','wp','k')])
    def draw(s,S,t,cm,lt):
        e,r,u,f=cm; D=[]
        def vert(Pw,uv,k):
            d=Pw-e; z=d@f; X=d@r*K.FO_/960.; Y=d@u*K.FO_/540.; return np.concatenate([np.stack([X,Y,0*z,z],-1),uv,Pw,np.broadcast_to(k,(len(z),4))],1)
        for o in sorted(K.leaves(t),key=lambda o:-float((o['p']+o['ax']*K.HL*.5-e)@f)):
            p,ax,w=o['p'],o['ax'],o['w']; h=K.HL; hw=K.HW*.5; n=np.cross(ax,w); c=p+ax*h*.5; face=float(n@nz3(e-c)); si=1. if face>=0 else -1.; n=n*si; th=.075; fl=si if o['on']==0 else -si
            q=lambda x,y,z:p+w*hw*x+ax*h*y+n*th*z
            if min((q(x,y,0)-e)@f for x in(-1,1) for y in(0,1))<2.: continue
            m=[.95,.905,.90,.905,.95]; ys=np.linspace(0,1,9); wd=1-.10*np.sin(np.pi*ys)          # the sides swing in like a stretched skin
            sheen=.35+.65*max(0.,float(n@nz3(np.array([-.5,-.6,.62]))))**2
            for sd in(-1,1):          # gilt edges
                E_=[]
                for y,x in zip(ys,wd): E_+=[q(sd*x*.995,y,-1),q(sd*x*.995,y,1)]
                E_=np.array(E_); ix=np.array([[i,i+1,i+2,i+1,i+3,i+2] for i in range(0,16,2)]).ravel(); D.append(vert(E_[ix],np.zeros((48,2)),(0,-1.,1.,0)))
            for y in(.012,.988): E_=np.array([q(-.97,y,-1),q(.97,y,-1),q(-.97,y,1),q(.97,y,1)]); D.append(vert(E_[[0,1,2,1,3,2]],np.zeros((6,2)),(0,-1.,1.,0)))
            F_=np.array([q(-1,0,1),q(1,0,1),q(-1,1,1),q(1,1,1)]); U_=np.array([[0,0],[1,0],[0,1],[1,1]],float); 
            if si*o.get('flip',1)<0: U_[:,0]=1-U_[:,0]
            D.append(vert(F_[[0,1,2,1,3,2]],U_[[0,1,2,1,3,2]],(0,float(o['pic']),abs(face),sheen)))
        if not D: return
        d=np.concatenate(D).astype('f4'); s.b.write(d.tobytes()); S._cur.use(); S._gl.blend_func=(moderngl.ONE,moderngl.ONE_MINUS_SRC_ALPHA); s.t.use(7); s.p['tx']=7; s.p['CC']=tuple(map(float,K.C)); s.p['lt']=lt; s.p['E']=tuple(map(float,e)); s.p['dg']=daylight(t)
        s.p['gl']=float(sm((t-K.T_UP[0]-.4)/.5)*(1-sm((t-K.T_OFF[0]-.4)/.5))); s.va.render(moderngl.TRIANGLES,vertices=len(d))
K.FO_=FO; nz3=lambda v:v/np.linalg.norm(v)
def ground_shadows(S,t,cm,lt):
    "by day each leaf drags its shadow over river and field"
    if lt>=1: return
    for o in K.leaves(t):
        c=o['p']+o['ax']*K.HL*.5
        if c[1]<42: continue
        (q,),(z,)=K.project(np.array([[c[0]+2.,c[1]+1.,0.]]),t,cm); w=K.HW*FO/z; tip=min(1.,abs(o['ax'][2])); S.sprite(P+'shade.png',q[0],q[1],w=w*2.1*(1+1.0*(1-tip)*abs(o['ax'][0])),h=max(6.,w*.34),opacity=.34*(1-lt)*(1-.5*sm((t-3.2)/1.2)))
def leaves(S,t,cm): S.cards.draw(S,t,cm,light(t))
def light(t): return ease((t-K.T_SUN[0]-.20)/(K.T_SUN[1]-K.T_SUN[0]-.20))
def daylight(t): return sm((t-.35)/1.4)*(1-light(t))          # the ring gathers the light of the day
def lamp(x,y,z,lt):
    "the colour of the light at a place, as in WORLD"
    d=K.C-np.array([x,y,z]); e=min(1.1,(38./np.linalg.norm(d))**2.4); return tuple((1-lt)+lt*(np.array([.42,.44,.56])+np.array([.92,.66,.36])*e))
def draw(S,t):
    cm=K.cam(t); e,r,u,f=cm; V=lambda v:tuple(float(x) for x in v); U=dict(E=V(e),Rr=V(r),Uu=V(u),Ff=V(f),CC=V(K.C)); rr,ru,rn=K.basis(t)
    lt=light(t); go=ease((t-K.T_GO[0]-.2)/1.5)
    nf=-350+2450*sm((t-K.T_SUN[0]+.30)/(K.T_SUN[1]-K.T_SUN[0]+.75))+4000*(t>7.)
    S.shader(WORLD,{**U,'rh':K.rho(t),'nf':nf,'lt':lt,'ln':lt*(1-go),'shd':.16*sm((t-1.)/1.2),'dg':daylight(t),'land':P+'land.jpg','lbare':P+'land_bare.jpg','far':P+'far.png','fbare':P+'far_bare.png','day':P+'day.jpg','night':P+'night.jpg'})
    if t<K.T_GO[1]-.6: ground_shadows(S,t,cm,lt); things(S,t,cm); small(S,t,cm)
    threads(S,t,True,cm); man(S,t,cm)          # he stands in front of the threads
    def rnd_(part): S.shader(ROUND,{**U,'RR':V(rr),'RU':V(ru),'RN':V(rn),'w':K.land(t),'ws':K.sky(t),'sc':K.size(t),'wp':sm((t-3.75)/.6)*1.01,'sp':K.spin(t),'lit':lt*(1-.80*go),'mesh_':.172,'gap':.74-.30*go,'part':part,'rnd':P+'round.jpg','rma':P+'round_a.png'})
    # the bare warp, the leaves, their threads, and over the ends of the threads the land; when the threads are gone the leaves are the nearest
    if K.T_IN[0]-.3<t<K.T_OFF[1]+.1: rnd_(1.); leaves(S,t,cm); threads(S,t,False,cm); rnd_(2.)
    else:
        if t>=K.T_OFF[1]: rnd_(0.)
        leaves(S,t,cm); threads(S,t,False,cm)
    S.post.update(paper=.42,vig=.32+.18*lt*(1-go),sat=1.04,contrast=1.05,gain=(1.02,1.,.97),bloom=.28)
