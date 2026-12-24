"""The light behind the page, drawn, not blurred: an endless funnel of engraved tongues (feathers, flames, scales) that open towards us
in rings, each with an ink contour and fine lines that follow its shape. Cyan, magenta, violet, white in the middle. Smooth 24 fps: it is from outside.
  rift(S,x,y,r)   x,y,r in world units: middle of the light and the radius at which the white has given way to colour.
  white 0..1 floods it; pw brightness; N tongues in a ring; sp speed in rings a second; dark strength of the ink."""
import math
SRC='''
uniform vec2 c; uniform float r,white,pw,side,N,sp,ink,px;
// one tongue: a pointed leaf standing outward. q.x across (-.5...5), q.y along (0 root, 1 tip). returns distance inside (+) in cell units
float leaf(vec2 q,float len){ float y=q.y/len; if(y>1.) return -length(vec2(q.x*.42,(y-1.)*len)); float w=.60*pow(max(1.-y,0.),.50)*(1.-.10*y); return (w-abs(q.x))*(.42+.58*smoothstep(1.,.55,y)); }
vec4 image(vec2 p){ vec2 q=(vec2(p.x*540.,-p.y*540.)-c)/r; float d=length(q)+1e-5; float a=atan(q.y,q.x); float t=T;
 float K=6.28318/N; float lr=log(d)/K*.80; float mv=t*sp; float R=lr-mv; float cell=d*K*r;   // cell: width of one tongue here, in pixels
 vec3 W=vec3(1.02,.985,1.09),V=vec3(.40,.17,1.02),D=vec3(.17,.05,.60),Cy=vec3(.05,.80,1.04),M=vec3(1.10,.15,.66),I=vec3(.07,.02,.27);
 vec3 o=vec3(0.); float got=0.; 
 // inner rings lie over outer ones, like the feathers of a wing seen from its root
 for(int jj=0;jj<10;jj++){ int j=jj/2; float i=floor(R)-3.+float(j); if(got>.995) break; float n=mod(i,2.);
  float tw=.05*sin(i*1.7+t*.35)+.012*i*0.; float A=a/K+tw*N*.16+n*.5; float k=floor(A+.5); if(jj%2==1) k+=(A-k)>0.?1.:-1.; float id=mod(k,N);
  vec2 g=vec2(A-k,R-i); float h1=hash12(vec2(id*1.31+3.,mod(i,64.)*7.7+1.)),h2=hash12(vec2(id*2.17+9.,mod(i,64.)*3.1+5.));
  g.x+=.055*sin(g.y*3.1+h1*6.28+t*1.1)*g.y; float len=2.35+.75*h1+.18*sin(t*1.3+h2*6.28);
  float wob=vnoise(vec2(g.y*2.6+h1*40.,i*3.+k)); float s=leaf(g,len)+.022*(wob-.5); float aa=1.2/cell; if(s<-aa) continue;
  // colour by slow currents, one flat colour to a tongue, a lighter root
  float dr=exp((i+mv)*K/.80); vec2 e=vec2(cos(k*K),sin(k*K)); float f1=fbm(e*1.6+vec2(i*.07,t*.10)),f2=fbm(e*2.3+vec2(4.-t*.13,i*.09+f1));
  float cy=smoothstep(.45,.56,f1+.10*(h1-.5)-.10*side*e.x), mg=smoothstep(.50,.60,f2+.12*(h2-.5)+.12*side*e.x);
  vec3 b=mix(V,Cy,cy); b=mix(b,M,mg*.96); b=mix(b,D,step(.86,h2)*.75);
  float y=clamp(g.y/len,0.,1.); 
  // engraving: lines that follow the outline; they swell on the shaded side
  float shade=clamp(.36+.55*g.x*1.6*sign(cos(k*K+.8)+.01)+.42*(1.-y)-.25*cy*0.,0.,1.); 
  float wd=mix(.10,.62,shade); float lv=clamp(log2(max(cell,1.)/34.),0.,3.); float l0=floor(lv),lf=smoothstep(.35,.65,lv-l0); float fa=6.*exp2(l0),ln=abs(fract(s*fa)-.5)*2.,lb=abs(fract(s*fa*2.)-.5)*2.; float la=fa*2.2/cell; float vis=smoothstep(14.,30.,cell);
  float L=mix(smoothstep(wd+la,wd-la,ln),smoothstep(wd+la*2.,wd-la*2.,lb),lf)*smoothstep(.02,.07,s)*vis; 
  L*=.72+.5*vnoise(vec2(g.y*9.,g.x*30.+h2*50.)); vec3 x=b*mix(1.12,.74,shade); x=mix(x,x*vec3(.34,.26,.56),clamp(L*ink,0.,1.)); 
  // quill and a white ridge of light along it
  float qu=smoothstep(2.4/cell+.012,0.,abs(g.x))*step(y,.86); x=mix(x,W,qu*.85); x+=W*.34*smoothstep(.34,0.,abs(g.x-.16*sign(-cos(k*K+.8))))*(1.-y)*.5;
  float rim=smoothstep(.085+aa,.085-aa,s)*smoothstep(.035-aa,.035+aa,s); x=mix(x,mix(W,b,.35),rim*.62);
  float cw=.026+.030*wob; float con=smoothstep(cw+aa,cw-aa,s); x=mix(x,I,con*.92);
  // depth: the next ring throws a shadow on the root of this one is drawn by darkening near the inner ring's tips
  float sh=smoothstep(1.75,.70,g.y)*.0; 
  float m=smoothstep(-aa,aa,s); o+=(1.-got)*m*x; got+=(1.-got)*m; }
 if(got<1.) o+=(1.-got)*I;
 // the heart: white swallows the rings where they become too fine to draw
 float core=smoothstep(.40,.12,d); o=mix(o,W*1.02,core); o=mix(o,W,.50*smoothstep(.85,.18,d));
 o*=mix(1.,.72,smoothstep(1.3,2.6,d));
 o=mix(o*pw,vec3(.930,.890,1.),white); return vec4(o,1.); }'''
def rift(S,x,y,r,white=0.,pw=1.,side=-1.,N=30,sp=.55,ink=.85):
    a=S.project(x,y); b=S.project(x+r,y); R=math.hypot(b[0]-a[0],b[1]-a[1])
    if getattr(S,'cpu',0): S.fill((.80,.72,.98)); return
    S.shader(SRC,dict(c=(a[0],a[1]),r=R,white=white,pw=pw,side=side,N=float(N),sp=sp,ink=ink,px=1.))
