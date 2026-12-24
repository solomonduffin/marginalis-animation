// A builder-god: a robed figure made of architecture. Ink line, flat banded colour, hatching. Design by the director.
uniform vec3 camp, camt; uniform float fov; uniform float lift; uniform float lean; uniform float turn; uniform float seed;
mat2 R2(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
float box(vec3 p,vec3 b){vec3 q=abs(p)-b;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.);}
float cap(vec3 p,vec3 a,vec3 b,float r1,float r2){vec3 pa=p-a,ba=b-a;float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);vec3 q=pa-ba*h;return max(max(abs(q.x),abs(q.z))*.86+abs(q.y)*.3,length(q)*.80)-mix(r1,r2,h);}
// carved ornament: folded boxes at three scales, like towers grown on towers
float orn(vec3 p,float s0){float d=-1e3,s=1.;p/=s0;for(int i=0;i<4;i++){vec3 a=mod(p*s+1.,2.)-1.;s*=2.7;vec3 r=abs(1.-3.*abs(a));float c=(min(max(r.x,r.y),min(max(r.y,r.z),max(r.z,r.x)))-1.)/s;d=max(d,c);p.xz=R2(.12*float(i))*p.xz;p.y+=.37/s;}return d*s0;}
float mat_; 
float figure(vec3 p){
  vec3 q=p; q.x=abs(q.x); float d=1e3;
  // robe: stepped buttresses falling to the clouds
  float fl=smoothstep(2.,-9.,p.y); float w=1.5+fl*3.6; float steps=floor(p.y*1.4)/1.4; w+=.22*(p.y-steps)*-1.; vec3 b=q; b.z*=1.15; float robe=max(max(b.x,abs(b.z))*.82+(b.x+abs(b.z))*.16-w,p.y-2.3); robe=max(robe,-p.y-14.); d=robe;
  // shoulders like a gate
  d=min(d,box(q-vec3(1.7,2.35,0),vec3(1.35,.42,.95))-.05); d=min(d,box(q-vec3(2.9,2.95,0),vec3(.42,.95,.55))); d=min(d,box(q-vec3(3.15,4.0,0),vec3(.12,1.1,.16)));
  // neck, mask, crown
  vec3 h=p-vec3(0,3.55,.15); h.yz=R2(lean)*h.yz; h.xz=R2(turn)*h.xz; vec3 k=h; k.x=abs(k.x); float mask=max(box(k-vec3(0,.55,-.1),vec3(.62-.16*k.y*step(k.y,.6),1.05,.55)),dot(k-vec3(.55,-.2,0),normalize(vec3(.9,-.65,-.35)))-.10); d=min(d,mask);
  d=min(d,box(k-vec3(0,.62,-.72),vec3(.09,.62,.16))); d=min(d,box(k-vec3(.36,.98,-.66),vec3(.30,.07,.12)));
  float a=atan(k.x,h.y-.9); float rr=length(vec2(k.x,h.y-.9)); float fan=max(abs(h.z-.15)-.10,abs(rr-1.75)-.75); float seg=abs(fract(a*4.2)-.5); fan=max(fan,(seg-.30)*rr*.22); fan=max(fan,-(h.y-.55)); d=min(d,fan); d=min(d,max(abs(rr-1.45)-.09,abs(h.z-.05)-.16));
  // arms: upper pair lifts, lower pair folded
  vec3 el=vec3(4.3,1.6+lift*1.3,-1.0), ha=vec3(3.4-.4*lift,1.0+lift*3.4,-3.0); d=min(d,cap(q,vec3(2.7,2.4,0),el,.42,.34)); d=min(d,cap(q,el,ha,.38,.26)); d=min(d,box(q-ha-vec3(-.1,.25,-.15),vec3(.52,.12,.42)));
  for(int i=0;i<4;i++) d=min(d,cap(q,ha+vec3(-.42+.27*float(i),.3,-.3),ha+vec3(-.62+.33*float(i),.95,-.62),.08,.05));
  vec3 e2=vec3(2.9,-.6,-1.3); d=min(d,cap(q,vec3(2.0,1.7,-.2),e2,.34,.28)); d=min(d,cap(q,e2,vec3(.35,-.25,-2.3),.28,.18));
  return d;}
float map(vec3 p){float f=figure(p); if(f>.35) return f-.06; float o=orn(p+vec3(0,.3,0),1.9); float o2=orn(p*1.0+vec3(.4,.1,.2),.62); float d=max(f,o-.02)*.8; d=min(d,f+.16); d=max(d,min(o2*.9,f+.05)); return d*.72;}
vec3 nor(vec3 p,float e){vec2 k=vec2(1,-1);return normalize(k.xyy*map(p+k.xyy*e)+k.yyx*map(p+k.yyx*e)+k.yxy*map(p+k.yxy*e)+k.xxx*map(p+k.xxx*e));}
vec4 image(vec2 uv){
  vec3 f=normalize(camt-camp),r=normalize(cross(vec3(0,1,0),f)),u=cross(f,r); vec3 rd=normalize(f*fov+uv.x*r+uv.y*u); float t=.0; vec3 ro=camp; bool hit=false; float px=1.1/fov/540.;
  float bs=dot(-ro+vec3(0,-2,0),rd); t=max(0.,bs-13.); for(int i=0;i<150;i++){float d=map(ro+rd*t); if(d<px*t*.7){hit=true;break;} t+=d; if(t>bs+16.)break;}
  if(!hit) return vec4(0); vec3 p=ro+rd*t; vec3 n=nor(p,px*t*1.0), n2=nor(p,px*t*3.2);
  vec3 L=normalize(vec3(-.55,.45,-.62)); float dif=dot(n2,L)*.5+.5; float ao=clamp(figure(p-n2*0.)*0.+map(p+n2*.30)/.30,0.,1.)*clamp(map(p+n2*.9)/.9*1.5,0.,1.); float back=pow(clamp(1.+dot(n2,rd),0.,1.),2.5); float v=dif*(.35+.65*ao)+.10*fbm(p.xy*3.); float hz=smoothstep(-2.5,-10.,p.y);
  // four flat inks
  vec3 c1=vec3(.035,.10,.13),c2=vec3(.06,.30,.32),c3=vec3(.62,.20,.07),c4=vec3(.95,.55,.13),c5=vec3(1.,.86,.46); vec3 c=c1; c=mix(c,c2,smoothstep(.17,.19,v)); c=mix(c,c3,smoothstep(.30,.32,v)); c=mix(c,c4,smoothstep(.46,.48,v)); c=mix(c,c5,smoothstep(.64,.66,v)); c=mix(c,c5,smoothstep(.55,.6,back)*.8);
  // hatching follows the form
  float h1=abs(fract((uv.x*.8+uv.y+.02*vnoise(uv*40.))*95.)-.5)*2.; float hs=smoothstep(.34,.10,v); c*=1.-.65*hs*smoothstep(.55,.35,h1); float h2=abs(fract((uv.x-uv.y*.7)*110.)-.5)*2.; c*=1.-.35*smoothstep(.50,.36,v)*smoothstep(.45,.25,h2);
  float edge=smoothstep(.10,.42,length(n-n2))+smoothstep(.16,.05,abs(dot(n2,rd))); c=mix(c,vec3(.03,.025,.04),clamp(edge,0.,1.)*.92);
  // eyes
  vec3 h=p-vec3(0,3.55,.15); h.yz=R2(lean)*h.yz; h.xz=R2(turn)*h.xz; float ey=smoothstep(.12,.09,length((vec2(abs(h.x)-.33,h.y-.72))*vec2(.62,1.25)))*step(h.z,-.2); c=mix(c,vec3(2.4,2.2,1.3),ey);
  c=mix(c,vec3(.93,.45,.14),hz*.92); return vec4(c,1.);}
