#version 430
layout(location=0) out vec4 oC; layout(location=1) out vec4 oN;
uniform vec3 RO,F,Rr,U; uniform float TAN,ORTHO,SS,T; uniform vec2 RES;
#define PI 3.14159265
float h11(float n){return fract(sin(n*127.1)*43758.5453);}
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
vec2 h22(vec2 p){float n=h21(p);return vec2(n,h21(p+n+7.1));}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3-2*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0;for(int i=0;i<5;i++){s+=a*vn(p);p=p*2.03+17.3;a*=.5;}return s;}
float box(vec3 p,vec3 b){vec3 q=abs(p)-b;return length(max(q,0))+min(max(q.x,max(q.y,q.z)),0);}
float box2(vec2 p,vec2 b){vec2 q=abs(p)-b;return length(max(q,0))+min(max(q.x,q.y),0);}
float rep(float x,float P){return x-P*round(x/P);}
uniform vec2 DUV; uniform float RF,BAND; // the page spreads in a circle from the pale disc: a sharp ragged edge, like wet ink drawing back
float pgr(vec2 v){return length(v)+.52*(vn(v*1.5+7.)-.5)+.24*(vn(v*4.7+3.)-.5)+.10*(vn(v*15.)-.5)+.05*(vn(v*47.)-.5);}
float pgl(vec2 uv,float band){return RF<=-.45?0.:1-smoothstep(RF-band,RF,pgr(uv-DUV));}
float PGL=0.,PGW=0.; vec2 UV0; // PGL: how much of the page has come here, PGW: how dry it is
float PIX; // size in the world of one output pixel at distance 1 (or everywhere, if ORTHO)
float PX(float t){return ORTHO>0?PIX:PIX*t;}
// ruled lines: u runs across the lines, fw = footprint of one output pixel in u, tone 0..1 = share of light, px = wanted spacing in pixels
float ruled(float u,float fw,float tone,float px){ float L=log2(max(fw,1e-7)*px),l=floor(L),f=L-l,P0=exp2(l+1); f=smoothstep(.15,.85,f);
 float a=abs(fract(u/P0)-.5)*2,b=1-a,w=clamp(tone,0,1),aa=clamp(fw/P0*1.6,0,.5),wa=mix(w*.5,w,f),wb=w*.5*(1-f);
 float ma=smoothstep(1-wa-aa,1-wa+aa,a)*smoothstep(0.,.03,wa),mb=smoothstep(1-wb-aa,1-wb+aa,b)*smoothstep(0.,.03,wb); return max(ma,mb);}
float foot(float u,float cap){return clamp(length(vec2(dFdx(u),dFdy(u)))*SS,cap*.7,cap*14);}
// a maze of blocks: height 0..1 by dividing a square again and again
float blocks(vec2 p,float seed,out vec2 lc,out float lv){ vec2 c=floor(p),f=p-c; float id=h21(c+seed); lv=0;
 for(int i=0;i<3;i++){ float r=h11(id*91.7+float(i)*3.1); if(r<.28)break; float k=.35+.3*h11(id*17.3+float(i));
  if(h11(id*51.+float(i)*7.7)<.5){ if(f.x<k){f.x/=k;id=fract(id*7.13+.13);}else{f.x=(f.x-k)/(1-k);id=fract(id*5.77+.61);} }
  else { if(f.y<k){f.y/=k;id=fract(id*3.33+.37);}else{f.y=(f.y-k)/(1-k);id=fract(id*9.17+.83);} } lv+=1; }
 lc=f; return h11(id*331.7+seed);}
struct Hit{float d;int m;};
//SCENE
float mapd(vec3 p){return map(p).d;}
vec3 nor(vec3 p,float e){vec2 k=vec2(1,-1);return normalize(k.xyy*mapd(p+k.xyy*e)+k.yyx*mapd(p+k.yyx*e)+k.yxy*mapd(p+k.yxy*e)+k.xxx*mapd(p+k.xxx*e));}
float shadow(vec3 p,vec3 l,float e,float mx){float t=e*4;for(int i=0;i<150;i++){float d=mapd(p+l*t);if(d<e*.5)return 0.;t+=max(d*STEP,e);if(t>mx)break;}return 1.;}
float ao(vec3 p,vec3 n,float s){float o=0,k=1,w=0;for(int i=1;i<=5;i++){float h=s*float(i)/5.;o+=clamp((h-mapd(p+n*h))/h,0,1)*k;w+=k;k*=.8;}return 1-o/w;}
//SHADE
void main(){ vec2 uv=(gl_FragCoord.xy*2-RES)/RES.y; PIX=(ORTHO>0?ORTHO:TAN)*2*SS/RES.y; vec3 ro=RO,rd; UV0=uv; PGL=pgl(uv,BAND); PGW=pgl(uv,.9);
 if(ORTHO>0){ro=RO+(uv.x*Rr+uv.y*U)*ORTHO;rd=F;}else rd=normalize(F+(uv.x*Rr+uv.y*U)*TAN);
 float t=T0,d=0,e=0; int m=-1;
#ifdef START
 t=max(t,START);
#endif

 for(int i=0;i<NSTEP;i++){vec3 p=ro+rd*t;e=PX(t)*.35/SS;Hit h=map(p);d=h.d;if(d<e){m=h.m;break;}t+=max(d*STEP,e*.5);if(t>TMAX)break;}
 vec3 n=vec3(0);vec4 col;
 if(m<0){t=TMAX*1.5;col=vec4(sky(rd,uv),0);oN=vec4(0,0,0,t);}
 else{vec3 p=ro+rd*t;n=nor(p,max(e*1.5,2e-4));col=shade(p,n,rd,t,m);oN=vec4(n,t);}

#ifdef POST
 col.rgb=post(col.rgb,rd,m);
#endif
 oC=vec4(col.rgb,float(m)+col.a);}
