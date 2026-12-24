// The blue heaven: a sky painted in strokes that follow slow currents. Design by the director. Smooth 24, never stepped.
// uniforms: ring = radius of the calm opening at the centre (in p units, 300 px = .5556), warm = 0..1 orange light growing in it, drift = camera drift upward
uniform float ring,warm,drift,calm;
vec2 flow(vec2 p){ vec2 v=vec2(0); vec2 c[5]; float s[5]; float r[5];
 c[0]=vec2(-1.15,.42); s[0]=1.; r[0]=.62; c[1]=vec2(1.22,-.38); s[1]=-1.; r[1]=.70; c[2]=vec2(1.05,.72); s[2]=.8; r[2]=.40; c[3]=vec2(-.95,-.75); s[3]=-.8; r[3]=.46; c[4]=vec2(0.); s[4]=1.4; r[4]=.75;
 for(int i=0;i<5;i++){ vec2 q=c[i]+.05*vec2(sin(T*.11+float(i)*2.),cos(T*.09+float(i))); if(i==4) q=vec2(0); vec2 d=p-q; float l=dot(d,d); v+=s[i]*vec2(-d.y,d.x)*exp(-l/(r[i]*r[i]))*3.2/r[i]; }
 float e=.03; vec2 q=p*1.3+vec2(T*.02,-drift); float a=fbm(q+vec2(0,e))-fbm(q-vec2(0,e)),b=fbm(q+vec2(e,0))-fbm(q-vec2(e,0)); v+=vec2(a,-b)/e*.55; v+=vec2(.35,.10); return v/(length(v)+.08); }
float dab(vec2 p,float k){ vec2 i=floor(p*k),f=fract(p*k); f=f*f*(3.-2.*f); return mix(mix(hash12(i),hash12(i+vec2(1,0)),f.x),mix(hash12(i+vec2(0,1)),hash12(i+vec2(1,1)),f.x),f.y); }
vec4 image(vec2 p){
 float w=0.,s1=0.,s2=0.,g=0.; vec2 q=p; const int N=22; float st=.0062; 
 for(int d=0;d<2;d++){ q=p; float sg=d==0?1.:-1.; for(int i=0;i<N;i++){ vec2 v=flow(q); q+=v*st*sg; float s=sg*float(i)*st; float ph=fract(s/.27-T*.16+dab(q+vec2(0,-drift),7.)*.6); float k=(.35+.65*sin(3.14159*ph)*sin(3.14159*ph))*(1.-float(i)/float(N)*.75); vec2 u=q+vec2(0,-drift); s1+=k*dab(u,82.); s2+=k*dab(u+7.,31.); g+=k*step(.955,dab(u+31.,46.)); w+=k; } }
 s1=(s1/w-.5)*3.6+.5; s2=(s2/w-.5)*2.8+.5; g/=w; float big=fbm(p*1.5+vec2(3.,-drift)+.6*flow(p)); float r=length(p); 
 float v=clamp(s1*.42+s2*.38+(big-.5)*1.3+.02,0.,1.); vec3 c=mix(vec3(.020,.035,.14),vec3(.045,.095,.36),smoothstep(.05,.40,v)); c=mix(c,vec3(.10,.24,.66),smoothstep(.38,.66,v)); c=mix(c,vec3(.36,.60,.92),smoothstep(.66,.88,v)); c=mix(c,vec3(.86,.93,1.),smoothstep(.88,1.05,v)*.8);
 float ridge=smoothstep(.40,.75,s1)-smoothstep(.75,1.1,s1); c*=.82+.36*ridge; c=mix(c,vec3(1.15,.80,.32),smoothstep(.10,.26,g)*.85);
 // calm opening in the middle
 float o=smoothstep(ring+.10,ring-.16,r)*calm; c=mix(c,vec3(.018,.03,.11)+.10*vec3(.1,.25,.7)*v,o*.85); c=mix(c,mix(vec3(.75,.22,.05),vec3(1.5,.95,.42),smoothstep(ring,0.,r)),smoothstep(ring*1.05,ring*.55,r)*warm); c+=vec3(.6,.26,.06)*warm*exp(-5.*max(r-ring*.8,0.));
 return vec4(c,1.);}
