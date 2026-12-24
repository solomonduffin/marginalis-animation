"""The small thing from outside the page. Smooth 24 fps, never stepped, never jittered, casts light instead of shadow.
outsider(S, t, x, y, size, z=0, open=1, hue=0, opacity=1): size = radius in stage units; open 0..1 unfolds it from a point; t = smooth time."""
SRC='''
uniform vec2 C; uniform float SZ; uniform float OP; uniform float HU; uniform float TT;
const float PHI=1.6180339;
vec2 solid(vec3 p,float m){ vec3 a=abs(p); float ico=max(max(dot(a,normalize(vec3(1,1,1))),dot(a,normalize(vec3(0,1./PHI,PHI)))),max(dot(a,normalize(vec3(1./PHI,PHI,0))),dot(a,normalize(vec3(PHI,0,1./PHI))))); float dod=max(dot(a,normalize(vec3(0,PHI,1))),max(dot(a,normalize(vec3(1,0,PHI))),dot(a,normalize(vec3(PHI,1,0))))); float oct=dot(a,normalize(vec3(1)))*1.12;
 float k=mod(m,3.); float f=smoothstep(.55,1.,fract(k)); float d=k<1.?mix(ico,dod,f):k<2.?mix(dod,oct,f):mix(oct,ico,f); return vec2(d-.78,0); }
float spikes(vec3 p,float m){ vec3 a=abs(p); vec3 n1=normalize(vec3(0,PHI,1)); float s=1e3; vec3 ds[3]=vec3[3](n1,n1.yzx,n1.zxy); for(int i=0;i<3;i++){ float h=dot(a,ds[i]); vec3 q=a-ds[i]*h; vec3 u=normalize(cross(ds[i],vec3(.3,.2,1.))),w=cross(ds[i],u); float r=max(abs(dot(q,u)),abs(dot(q,w))); s=min(s,max(r+(h-1.42)*.36,.0-h)); } return s*.78; }
float map(vec3 p){ float m=TT*.42; float s=.5+.5*sin(TT*1.3); float b=solid(p,m).x; float k=spikes(p,m)+.05*(1.-s); float c=length(p)-.40; float shell=max(b,-(b+.05)); float win=length(max(abs(fract(p*1.9+TT*.13)-.5)-.23,0.))-.02; return min(min(max(shell,-win*.35),k),c); }
vec4 image(vec2 p){ vec2 q=(p-C)/SZ; float R2=dot(q,q); if(R2>12.) return vec4(0); q/=max(OP,.001); float r=length(q); vec3 glow=mix(vec3(.55,.25,1.),vec3(.1,.8,1.),.5+.5*sin(TT*.9+HU))*exp(-R2*.9)*.32*OP; if(r>1.55) return vec4(glow/max(.001,max(glow.r,max(glow.g,glow.b))),max(glow.r,max(glow.g,glow.b)));
 vec3 ro=vec3(0,0,4.6),rd=normalize(vec3(q,-4.6)); float t=2.6; bool hit=false; vec3 P; mat2 A=rot2(TT*.8),B=rot2(TT*.53+1.); for(int i=0;i<90;i++){ P=ro+rd*t; P.xz=A*P.xz; P.xy=B*P.xy; float d=map(P); if(d<.0012){ hit=true; break; } t+=d*.7; if(t>6.6) break; }
 vec3 col=vec3(0); float al=0.; if(hit){ vec2 e=vec2(.002,0); vec3 n=normalize(vec3(map(P+e.xyy)-map(P-e.xyy),map(P+e.yxy)-map(P-e.yxy),map(P+e.yyx)-map(P-e.yyx))); vec3 v=rd; v.xz=A*v.xz; v.xy=B*v.xy; float f=1.-abs(dot(n,v)); vec3 L=normalize(vec3(-.5,.8,.6)); L.xz=A*L.xz; L.xy=B*L.xy; float df=max(dot(n,L),0.); float sp=pow(max(dot(reflect(v,n),L),0.),40.);
  vec3 film=pal(f*1.1+dot(n,vec3(.21,.33,.17))+HU,vec3(.5,.42,.62),vec3(.48,.42,.40),vec3(1.,1.,1.),vec3(.78,.42,.18)); col=film*(.22+.9*df)+pow(f,2.5)*vec3(.5,.85,1.)*.9+sp*1.6; float core=smoothstep(.47,.43,length(P)); col=mix(col,vec3(1.9,1.35,2.4),core*.85); al=1.; }
 if(al<.5){ return vec4(glow/max(.001,max(glow.r,max(glow.g,glow.b))),max(glow.r,max(glow.g,glow.b))); } return vec4(col,al); }
'''
AA=SRC.replace('vec4 image(vec2 p)','vec4 img1(vec2 p)')+'vec4 image(vec2 p){ vec4 s=vec4(0); if(dot(p-C,p-C)>SZ*SZ*12.) return s; for(int i=0;i<4;i++){ vec2 o=(vec2(i&1,i>>1)-.25)*1.0/R.y; vec4 c=img1(p+o); s+=vec4(c.rgb*c.a,c.a); } s*=.25; return vec4(s.rgb/max(s.a,1e-4),s.a); }'
def outsider(S,t,x,y,size,z=0,open=1.,hue=0.,opacity=1.):
    if open<=.01: return
    px,py=S.project(x,y,z); x2,_=S.project(x+100,y,z); k=abs(x2-px)/100
    S.shader(AA,dict(C=(px/540,-py/540),SZ=size*k/540,OP=float(open),HU=float(hue),TT=float(t)),opacity=opacity)
