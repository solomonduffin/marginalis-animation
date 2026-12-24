import moderngl,numpy as np
from PIL import Image
VS="#version 330\nin vec2 p;void main(){gl_Position=vec4(p,0,1);}"
COMMON='''#version 330
out vec4 o; uniform vec2 R; uniform float T;
float h11(float n){return fract(sin(n)*43758.5453);} float h21(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*vn(p);p=p*2.03+17.;a*=.5;}return s;}
float cap(vec3 p,vec3 a,vec3 b,float r){vec3 q=p-a,d=b-a;return length(q-d*clamp(dot(q,d)/dot(d,d),0.,1.))-r;}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
// engraved tone: line WIDTH carries value, lines follow the form, slight hand wobble. d=0 black .. 1 paper
float engrave(float d,float coord,float px,float seed){coord+=.18*(vn(vec2(coord*.7,seed*9.+px*0.))-.5); float w=fwidth(coord); float tri=abs(fract(coord)-.5)*2.; return smoothstep(-w,w,tri-(1.-d));}
'''
IRIS=COMMON+'''
const float N=36.; uniform float phi;
float rods(vec3 p,out float id){ // straight rods between two rings; polar repetition, test 5 neighbours
 float best=1e9; id=0.; float t=clamp(p.z*.5+.5,0.,1.); float rr=length(p.xy);
 for(int s=-1;s<=1;s+=2) for(float k=0.;k<N;k++){ float a=6.2831853*k/N; float b=a+float(s)*phi; vec3 A=vec3(cos(a),sin(a),-1.),B=vec3(cos(b),sin(b),1.); float d=cap(p,A,B,.011); if(d<best){best=d;id=k+(s>0?50.:0.);} }
 return best;}
float map(vec3 p,out float id){float d=rods(p,id); float a=1e9; for(int s=-1;s<=1;s+=2){ vec2 q=vec2(length(p.xy)-1.,p.z-float(s)); float t=length(q)-.03; a=min(a,t);} if(a<d){d=a;id=99.;} return d;}
void main(){ vec2 uv=(gl_FragCoord.xy-.5*R)/R.y; vec3 ro=vec3(1.5,.5,-3.1),ta=vec3(0),f=normalize(ta-ro),r=normalize(cross(vec3(0,1,0),f)),u=cross(f,r); vec3 rd=normalize(f*1.55+uv.x*r+uv.y*u);
 float t=1.,id=0.,d; bool hit=false; for(int i=0;i<110;i++){d=map(ro+rd*t,id); if(d<.0006*t){hit=true;break;} t+=d*.95; if(t>8.)break;}
 vec3 c=vec3(.0065); if(hit){ vec3 p=ro+rd*t; float z; vec2 e=vec2(.0008,0); vec3 n=normalize(vec3(map(p+e.xyy,z)-map(p-e.xyy,z),map(p+e.yxy,z)-map(p-e.yxy,z),map(p+e.yyx,z)-map(p-e.yyx,z)));
  vec3 l=normalize(vec3(-.8,.62,-.35)); float k=max(dot(n,l),0.); float s=1.,tt=.03; for(int i=0;i<36;i++){float hh=map(p+l*tt,z); s=min(s,14.*hh/tt); tt+=clamp(hh,.01,.15); if(s<.01||tt>3.)break;} s=clamp(s,0.,1.);
  vec3 alb=vec3(.86,.85,.82); c=alb*(.95*k*s+.012+.02*max(n.x,0.)); c*=mix(1.,.55,smoothstep(3.2,5.,t)); }
 c=pow(c,vec3(1./2.2)); c+= (h21(gl_FragCoord.xy)-.5)*.018; o=vec4(c,1);} '''
ENG=COMMON+'''
// one mass, one sun, engraved black over flat colour, sky a printed ramp
float box(vec3 p,vec3 b){vec3 q=abs(p)-b;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.);}
float map(vec3 p){ float d=p.y+1.2+.05*sin(p.x*.6)*sin(p.z*.35); for(int i=0;i<3;i++){ float f=float(i); vec3 q=p-vec3(-3.6+4.2*f,1.4+f*1.5,8.+f*7.); q.xy*=rot(.32-.36*f); if(i==1){q.y=-q.y;} float tap=1.-.12*q.y; vec3 b=vec3(1.25,3.6,1.1); float m=box(vec3(q.x/tap,q.y,q.z/tap),b)*.8; vec3 g=q; g.y=mod(g.y+.3,.6)-.3; m=max(m,-(box(g-vec3(0,0,-1.1*tap),vec3(.72*tap,.17,.22)))); m=max(m,-box(q-vec3(0,-.4,0),vec3(.34,2.3,3.))); d=min(d,m);} return d;}
void main(){ vec2 uv=(gl_FragCoord.xy-.5*R)/R.y; vec3 ro=vec3(0.,-.75,-3.),rd=normalize(vec3(uv.x,uv.y+.27,1.12)); float t=.2; bool hit=false; for(int i=0;i<190;i++){float d=map(ro+rd*t); if(d<.0008*t){hit=true;break;} t+=d*.85; if(t>70.)break;}
 float y=clamp(uv.y+.5,0.,1.); vec3 sky=mix(vec3(.96,.74,.28),vec3(.87,.30,.10),smoothstep(.12,.85,y)); sky*=.95+.09*fbm(vec2(uv.x*2.,uv.y*26.)); float sd=length(uv-vec2(.36,.13)); sky=mix(sky,vec3(.99,.88,.52),smoothstep(.2015,.2,sd)); sky*=1.-.85*smoothstep(.0025,.0008,abs(sd-.2)); vec3 c=sky;
 if(hit){ vec3 p=ro+rd*t; vec2 e=vec2(.002,0); vec3 n=normalize(vec3(map(p+e.xyy)-map(p-e.xyy),map(p+e.yxy)-map(p-e.yxy),map(p+e.yyx)-map(p-e.yyx))); vec3 l=normalize(vec3(.62,.36,.30)); vec3 L=normalize(vec3(-.55,.62,-.42)); float s=1.,tt=.05; for(int i=0;i<40;i++){float hh=map(p+L*tt); s=min(s,10.*hh/tt); tt+=clamp(hh,.03,.8); if(s<.01||tt>30.)break;}
  float k=clamp(dot(n,L),0.,1.)*clamp(s,0.,1.); float tone=clamp(.10+1.05*k,0.,1.); vec3 lit=vec3(.95,.79,.36),sh=vec3(.33,.13,.27); vec3 base=mix(sh,lit,smoothstep(.12,.5,k)); if(p.y<-1.05){base=mix(vec3(.55,.17,.10),vec3(.93,.60,.22),smoothstep(.1,.5,k));}
  vec3 a=abs(n); float coord=(a.y>.6?p.z*3.+p.x*1.2:(a.x>a.z?p.y*9.+p.z*3.:p.y*9.+p.x*3.)); float freq=clamp(9./t,.25,1.6); coord*=freq; float ink=engrave(clamp(tone*1.35,0.,1.),coord,0.,floor(p.x)); float far=smoothstep(8.,34.,t); vec3 inkc=vec3(.075,.045,.075); c=mix(inkc,base,mix(ink,1.,far*.85)); c=mix(c,vec3(.95,.62,.27),far*.72);
 }
 c*=.985+.03*h21(gl_FragCoord.xy); o=vec4(c,1);} '''
ctx=moderngl.create_standalone_context(); print(ctx.info['GL_RENDERER'])
def draw(fs,w,h,**u):
    pr=ctx.program(vertex_shader=VS,fragment_shader=fs); 
    for k,v in {'R':(w,h),'T':0.,**u}.items():
        if k in pr: pr[k].value=v
    vb=ctx.buffer(np.array([-1,-1,3,-1,-1,3],'f4').tobytes()); va=ctx.vertex_array(pr,[(vb,'2f','p')]); fb=ctx.simple_framebuffer((w,h),4); fb.use(); va.render(); ctx.finish(); return Image.frombytes('RGBA',(w,h),fb.read(components=4)).transpose(1).convert('RGB')
W,H=640,560; S=Image.new('RGB',(W*3,H+1080*W*3//1920))
for i,ph in enumerate((.55,1.9,2.95)): S.paste(draw(IRIS,W*2,H*2,phi=ph).resize((W,H),1),(i*W,0))
S.paste(draw(ENG,3840,2160).resize((W*3,1080*W*3//1920),1),(0,H)); S.save('research/sheets/modern_ref_glsl_test.jpg',quality=92); print(S.size)
