#version 430
out vec4 o; uniform sampler2D C,N; uniform vec2 RES; uniform float SS,INKW,FARD,TMAXI; uniform vec3 INK; uniform float DJ,FDI,EI,BX; 
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3-2*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
uniform float RF,RR; // the night is a painted sheet and is rolled up like a scroll, from right to left: RF = where the roll lies, RR = its radius (both in half heights of the picture)
const vec2 RD=vec2(.99504,-.09950);
float pgs(vec2 uv){return dot(uv,RD)-RF;}

// contour: jump in depth, normal or material. weight falls with distance
void main(){ ivec2 q=ivec2(gl_FragCoord.xy); float sd=pgs((gl_FragCoord.xy*2-RES)/RES.y),SOFT=step(-RR,sd); vec4 c=texelFetch(C,q,0),n=texelFetch(N,q,0); float t=n.w; float e=0; float near=t; float mm=c.a;
 float R=ceil(INKW*SS*1.0); 
 for(float y=-R;y<=R;y++)for(float x=-R;x<=R;x++){ float r=length(vec2(x,y)); if(r<.5||r>R)continue; ivec2 k=clamp(q+ivec2(x,y),ivec2(0),ivec2(RES)-1); vec4 m=texelFetch(N,k,0); float tn=min(t,m.w); float w=INKW*SS*clamp(1.25-.75*log(1+tn/FARD*3.)/log(4.),.28,1.25); if(r>w+.5)continue; float cov=clamp(w+.5-r,0,1);
  bool sk=length(n.xyz)<.5||length(m.xyz)<.5; float j=0; if(sk){ if((length(n.xyz)<.5)!=(length(m.xyz)<.5)) j=1; }
  else { float g=max(abs(dot(n.xyz,vec3(0)))+.0,0); j=smoothstep(.35,.6,1-dot(n.xyz,m.xyz)); j=max(j,smoothstep(.03,.06,abs(t-m.w)/tn-.0*g)*step(.9,dot(n.xyz,m.xyz))*0.+smoothstep(.12,.2,abs(t-m.w)/tn*(1+DJ))); }
  if(j*cov>e){e=j*cov;} if(m.w<near-.0&&tn<near){near=tn; if(j>.5)mm=texelFetch(C,k,0).a;} }
 float fade=1-smoothstep(TMAXI*.35,TMAXI,t<TMAXI?t:0.); vec3 ik=INK; float mi=floor(mm+.01); if(mi==2.||mi==3.)ik=mix(vec3(.42,.24,.12),vec3(.95,.68,.30),clamp(fract(mm+.001)*2.5,0,1))*(1-EI); o=vec4(mix(c.rgb,ik,e*fade*(1-SOFT*(mi==5.&&sd>RR?.2:1.))*(1-FDI)*(mi==5.?1-BX:1-EI)),1);}
