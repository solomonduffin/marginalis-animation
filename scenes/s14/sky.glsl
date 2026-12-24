// The sky as an inked plate: flat bands, engraved horizontal line-work that thickens with the dark, rays and rings round the sun.
uniform float sr,ecl,warm,calm; uniform vec2 off;
float eng(float y,float x,float n,float w){ float h=y*n+.55*sin(x*1.7+y*3.)+.22*sin(x*5.3+2.*y)+.5*vnoise(vec2(x*2.2,y*n*.5)); float d=abs(fract(h)-.5)*2.; float a=fwidth(h)*1.6; return smoothstep(1.-w-a,1.-w+a,d); }
vec4 image(vec2 p){ p-=off;
  float r=length(p); float y=p.y+.05*sin(p.x*1.3+T*.05);
  vec2 q=vec2(p.x*.55,y*1.9)+vec2(T*.006,0.); float f=fbm(q*1.5+fbm(q*2.1+3.)*1.1); float g=y*.5+.5+(f-.5)*.42; g+=.07*exp(-3.*max(r-sr,0.))*-1.;
  vec3 c0=vec3(1.,.83,.46),c1=vec3(.98,.62,.22),c2=vec3(.90,.36,.10),c3=vec3(.62,.15,.09),c4=vec3(.20,.13,.17),c5=vec3(.07,.22,.26);
  float w=.006; vec3 s=mix(c0,c1,smoothstep(.20-w,.20+w,g)); s=mix(s,c2,smoothstep(.40-w,.40+w,g)); s=mix(s,mix(c2,c3,.55),smoothstep(.57-w,.57+w,g)); s=mix(s,c3,smoothstep(.68-w,.68+w,g)); s=mix(s,c4,smoothstep(.83-w,.83+w,g)); s=mix(s,c5,smoothstep(.93-w,.93+w,g));
  vec3 ink=vec3(.10,.05,.07); float k=fract(g*0.+f*6.); float ed=0.; float gg[6]=float[6](.20,.40,.57,.68,.83,.93); for(int i=0;i<6;i++) ed=max(ed,smoothstep(.0055,.0022,abs(g-gg[i]))); 
  float dk=smoothstep(.36,1.0,g); float ln=eng(y,p.x,62.,.10+.62*dk)*smoothstep(.30,.50,g); vec3 lc=mix(mix(c3,ink,.45),ink,dk); s=mix(s,lc,ln*(.30+.45*dk)*(1.-ecl)); s=mix(s,lc,ed*.75*(1.-.8*ecl));
  // glow, rays and rings
  float d=max(r-sr,0.); s=mix(s,vec3(1.,.72,.26),.60*exp(-5.5*d)); s=mix(s,vec3(1.,.86,.50),.55*exp(-14.*d));
  float an=atan(p.y,p.x)+T*.012; float ra=an/6.28318*72.; float id=floor(ra); float le=.16+.34*hash11(mod(id,72.)+3.)+.22*step(.5,fract(id*.25)); float u=(r-sr*1.07)/le; float wd=(.34*(1.-u))*step(0.,u)*step(u,1.); float ry=smoothstep(wd+.05,wd-.05,abs(fract(ra)-.5)*(r/sr)*.8)*step(.02,wd); s=mix(s,vec3(.55,.16,.06),ry*.42*(1.-ecl));
  for(int i=1;i<5;i++){ float R=sr*(1.+.10*float(i)+.055*float(i*i)); s=mix(s,vec3(.36,.10,.06),.55*smoothstep(.0045,.0020,abs(r-R))*(1.-ecl)); }
  // dusty blue once the pale sphere has come
  if(ecl>0.){ vec3 b0=vec3(.80,.80,.74),b1=vec3(.60,.67,.69),b2=vec3(.42,.51,.57),b3=vec3(.33,.42,.50); vec3 b=mix(b0,b1,smoothstep(.05,.42,g)); b=mix(b,b2,smoothstep(.42,.75,g)); b=mix(b,b3,smoothstep(.75,1.1,g)); float l=dot(s,vec3(.3,.55,.15)); float q=clamp(p.y*.5+.5,0.,1.)*4.; vec3 k0=vec3(.63,.66,.66),k1=vec3(.535,.595,.617),k2=vec3(.457,.533,.574),k3=vec3(.38,.465,.52),k4=vec3(.31,.40,.465);          // the empty sky that scene 15 opens with
    vec3 k=q<1.?mix(k0,k1,q):q<2.?mix(k1,k2,q-1.):q<3.?mix(k2,k3,q-2.):mix(k3,k4,q-3.); b=mix(b,k,calm); s=mix(s,b,ecl); }
  float su=r/sr; vec3 sw=mix(vec3(1.24,1.14,.62),vec3(1.16,.88,.28),smoothstep(.475,.485,su)); sw=mix(sw,vec3(1.26,.80,.20),smoothstep(.625,.635,su)); sw=mix(sw,vec3(1.20,.58,.12),smoothstep(.755,.765,su)); sw=mix(sw,vec3(1.12,.40,.08),smoothstep(.885,.895,su)); for(int i=0;i<4;i++) sw=mix(sw,vec3(.62,.22,.05),.7*smoothstep(.0035,.0012,abs(r-sr*(.48+.135*float(i))))); vec3 sun=mix(vec3(1.35,1.12,.62),sw,warm); sun=mix(sun,vec3(.9,.88,.78),ecl); s=mix(s,vec3(.25,.07,.05),smoothstep(sr+.0085,sr+.0060,r)*.9*(1.-ecl)); s=mix(s,sun,smoothstep(sr+.001,sr-.001,r)); return vec4(s,1.); }
