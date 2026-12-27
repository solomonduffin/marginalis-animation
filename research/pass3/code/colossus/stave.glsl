// THE STAVE: four beams without end, black slabs that ride on them
#define STEP .72
#define NSTEP 420
uniform float TMX;
#define TMAX TMX
#define T0 .5
#define START (abs(ro.x)>150.&&ro.x*rd.x<0.?(abs(ro.x)-60.)/abs(rd.x):0.)
#define H 60.
#define SY 430.
uniform vec4 NT[14]; uniform int NN; uniform vec3 BALL; uniform float BARZ,BR,PG,BROT; uniform vec3 L; uniform sampler2D car,neb,ball,gate,vel;
float beam(vec3 q,out int m){ // q.y relative to the axis of the beam
 m=1; float a=abs(q.x),b=abs(q.y); float d=box2(q.xy,vec2(8,4.5));
 if(d<14.){ d=max(d,-max(-(a-5.4),b-2.7)); // channel in both sides
  float z=q.z; vec2 lc;float lv; float g=blocks(vec2(z/9.,(q.y+2.7)/5.4),1.7,lc,lv); d=min(d,max(max(a-5.4-2.1*g*g,b-2.65),-(a-3.)));
  float rk=max(abs(rep(z,6.))-.22,max(a-7.4,b-2.8)); d=min(d,rk); d=max(d,-max(max(abs(rep(z,.75))-.17,abs(b-3.6)-.3),-(a-7.5))); d=min(d,max(max(abs(rep(z,1.5))-.1,b-2.75),a-6.1)); d=max(d,-max(max(abs(rep(q.x,1.6))-.14,-(b-4.1)),a-6.4));
  float zz=abs(rep(z,2.)); float len=abs(rep(z,10.))<1.?2.6:1.1; d=max(d,-max(max(zz-.22,-(a-8+len)),-(b-4.2)));
  float c=box(vec3(q.x,q.y,rep(z,90.)),vec3(9.6,6,1.7)); c=min(c,box(vec3(q.x,q.y,rep(z+4.4,90.)),vec3(8.9,5.3,.6))); if(c<d){d=c;m=4;} }
 return d;}
float slab(vec3 q,float seed,float ride,out int m){ // half 12 x 30 x 30
 m=2; float d=box(q,vec3(12,30,30)); if(d>6.)return d; float a=abs(q.x);
 float inn=max(abs(q.y),abs(q.z))-26.8; d=max(d,-max(10.6-a,inn));
 float fr=max(box(q,vec3(12,30,30)),-(max(abs(q.y),abs(q.z))-28.6)); fr=max(fr,-box(q,vec3(11.,29,40))); fr=max(fr,-box(q,vec3(11.,40,29)));
 vec2 lc;float lv; vec2 uv=vec2(q.z,q.y)/13.4+vec2(2.,2.); float g=blocks(uv,seed,lc,lv);
 if(inn<0.){ float hh=9.+1.9*floor(g*4.)/3.; d=min(d,max(a-hh,inn));
   vec2 hi=floor(vec2(q.z,q.y)/.95); vec2 hc=vec2(q.z,q.y)-(hi+.5)*.95; float on=step(.55,h21(hi+seed*3.))*step(.55,h21(floor(hi/vec2(9.,4.))+seed)); if(on>.5)d=max(d,-max(max(abs(hc.x)-.18,abs(hc.y)-.34),-(a-6.)));
   vec2 l2;float v2; float g2=blocks(uv*4.,seed+5.,l2,v2); if(h21(floor(uv*2.)+seed)<.55){d=min(d,max(a-hh-.35*floor(g2*3.),inn)); vec2 e3=min(l2,1-l2); if(v2>1.5)d=max(d,-max(abs(min(e3.x,e3.y)-.2)-.05,-(a-hh+.2)));}
   vec2 e2=min(lc,1-lc); float gr=min(e2.x,e2.y); if(lv>1.5)d=max(d,-max(abs(gr-.16)-.022,-(a-hh+.35)));}
 float gz=abs(rep(q.x,1.15))-.2; float ez=max(abs(q.y),abs(q.z)); d=max(d,-max(max(gz,28.4-ez+.9*h11(round(q.x/1.15)+seed)),a-10.4)); // the narrow sides: leaves, like the edge of a closed book
 float sl=ride>.5?max(abs(q.y)-6.2,a-9.6):max(abs(abs(q.y)-30.)-6.2,a-9.6); d=max(d,-sl);
 fr=max(fr,-sl); if(fr<d+.02){d=min(d,fr);m=3;}
 return d;}
Hit map(vec3 p){ Hit h; h.d=1e5;h.m=1; int m;
 float r=clamp(round(p.y/SY),-3.,3.); vec3 q=vec3(p.x,p.y-r*SY,p.z);
 float k=clamp(round(q.y/H+1.5),0.,3.); vec3 b=q; b.y-=(k-1.5)*H; b.z+=k*37.+r*211.; h.d=beam(b,m);h.m=m;
 if(abs(r)<.5){ for(int i=0;i<NN;i++){ vec3 s=q-vec3(0,(NT[i].y*.5-1.5)*H,NT[i].x); float o=box(s,vec3(12,30,30)); if(o<h.d+.5){float d=slab(s,NT[i].w,1.-mod(NT[i].y,2.),m); if(d<h.d){h.d=d;h.m=m;}} } }
 else { float P=170.; float c=floor(q.z/P); float id=h21(vec2(c,r)); vec3 s=q; s.z-=(c+.5)*P;
  if(id>.22){ s.y-=(floor(h11(id*77.)*7.)*.5-1.5)*H; float o=box(s,vec3(12,30,30)); if(o<h.d+.5){float d=slab(s,id*20.,1.-mod(floor(h11(id*77.)*7.),2.),m); if(d<h.d){h.d=d;h.m=m;}} } h.d=min(h.d,P*.5+20.-abs(s.z)); }
 if(abs(p.y)<3.*SY) h.d=min(h.d,SY-125.-abs(q.y));
 if(abs(r)<.5){float bl=box(q-vec3(0,0,BARZ),vec3(3.,96.,1.3)); if(bl<h.d){h.d=bl;h.m=4;}}
 float bd=length(p-BALL)-BR; if(bd<h.d){h.d=bd;h.m=5;}
 return h;}
//#SHADE
vec2 ll(vec3 d){return vec2(atan(d.x,d.z),asin(clamp(d.y,-1,1)));}
uniform vec3 VP; uniform float SR;
vec3 sky(vec3 rd,vec2 uv){ vec2 a=ll(rd); float th=acos(clamp(dot(rd,VP),-1,1)); vec3 e1=normalize(cross(VP,vec3(0,1,0))),e2=cross(e1,VP); float ph=atan(dot(rd,e2),dot(rd,e1)); float px=PIX;
 vec2 g0=vec2(cos(ph+.35),sin(ph+.35))*th; vec2 nuv=vec2(.55,.47)+g0*vec2(.36,.50); vec2 cv=vec2((a.x-1.62)*.62+.5,a.y*.95+.42); float cw=smoothstep(.45,1.0,a.x)*(1-smoothstep(2.2,2.7,a.x));nuv=1.-abs(mod(nuv,2.)-1.); float nb=texture(neb,nuv).r; float nd=texture(neb,nuv).g; nb=clamp(nb+(nb-nd)*1.6,0,1); if(cw>0.){float cc=texture(car,cv).r,cd=texture(car,cv).g; nb=mix(nb,clamp(cc*1.1+(cc-cd)*.9,0,1),cw);}
 float glow=exp(-max(th-SR,0.)*3.4); float tone=clamp(pow(nb,1.35)*1.35+glow*.28-.04,0,1);
 float u=th+.0035*(fbm(g0*9.)-.5); tone=mix(tone,1.,smoothstep(0.,.8,PG)); float ln=ruled(u,px,tone,4.6);
 vec3 deep=vec3(.030,.034,.095),blu=vec3(.13,.21,.50),red=vec3(.84,.22,.11),yel=vec3(1.,.74,.28);
 float w=(glow*.75+nb*.75)*mix(1.,.62,cw); vec3 ink=mix(blu,red,smoothstep(.22,.55,w)); ink=mix(ink,yel,smoothstep(.72,1.15,w)); ink=mix(ink,vec3(.86,.62,.30),smoothstep(.0,.45,PG)); vec3 c=mix(mix(deep,vec3(.22,.035,.07),smoothstep(.35,.95,w)),ink,ln);
 for(int s=0;s<3;s++){ float G=s==0?46.:s==1?17.:5.; vec2 g=a*G; vec2 ci=floor(g); vec2 o=h22(ci+float(s)*31.); float pr=s==0?.42*(.5+nb):s==1?.34:.30; if(h21(ci*1.7+3.+float(s))<pr){ vec2 dlt=(g-ci-.2-.6*o)/G; dlt.x*=cos(a.y); float r=length(dlt)/px; float R0=(s==0?.55:s==1?.95:1.9)*(.8+.6*h21(ci+9.)); float st=1-smoothstep(R0-.45,R0+.45,r); if(s==2){vec2 q=abs(dlt)/px; float l=22.*o.x+12.; float mn=min(q.x,q.y),mx=max(q.x,q.y); st=max(st,(1-smoothstep(.0,1.1*(1-mx/l)+.15,mn))*step(mx,l)); q=abs(vec2(dlt.x+dlt.y,dlt.x-dlt.y))*.707/px; l*=.45; mn=min(q.x,q.y);mx=max(q.x,q.y); st=max(st,(1-smoothstep(.0,.9*(1-mx/l)+.1,mn))*step(mx,l)); } c=mix(c,vec3(.97,.90,.70),st*(1-smoothstep(.55,.8,glow))); } }
 if(PG>0.){ float q0=-RO.x/rd.x; vec3 w0=RO+rd*q0; vec3 ve=texture(vel,vec2(w0.z,w0.y)/900.).rgb; ve=mix(ve,vec3(.80,.70,.53),.25); c=mix(c,ve,smoothstep(.25,1.,PG)*mix(ln,1.,smoothstep(.6,1.,PG))); }
 float dd=(th-SR)/px; float in_=1-smoothstep(-.7,.7,dd); float q=th/SR; float tex=fbm(vec2(ph*2.+3.,q*5.)+4.); float dl=ruled(ph+.3*q,px/max(th,1e-3),clamp(.95-.55*pow(q,3.)+.7*(tex-.5),0,1),6.); vec3 dc=mix(vec3(.95,.52,.15),vec3(1.,.88,.55),dl); c=mix(c,dc,in_); c=mix(c,vec3(.12,.02,.05),(1-smoothstep(1.,2.2,abs(dd))));
 float r2=abs(th-SR*1.07)/px; c=mix(c,vec3(1.,.78,.34),(1-smoothstep(.7,1.6,r2))*.9);
 return c;}
vec4 shade(vec3 p,vec3 n,vec3 rd,float t,int m){ float px=PX(t); vec3 an=abs(n);
 if(m==5){ vec3 nv=vec3(dot(n,Rr),dot(n,U),-dot(n,F)); vec2 b=nv.xy*.485; float cr=cos(BROT),sr=sin(BROT); b=mat2(cr,-sr,sr,cr)*b; vec4 c=texture(ball,b+.5); float l=dot(n,L)*.5+.5; vec3 k=pow(c.rgb,vec3(.85))*1.55; float gy=dot(k,vec3(.3,.6,.1)); k=mix(k,clamp(gy+(k-gy)*2.,0,1)*.8,PG); k=mix(k*vec3(.18,.16,.30),k,max(smoothstep(.42,.5,l),PG)); return vec4(k,0);}
 float cosv=max(abs(dot(n,rd)),.06); float cap=px/cosv; float sh=dot(n,L)>.02?shadow(p+n*px*1.5,L,max(px*.7,.01),1400.):0.; float lit=sh*smoothstep(.02,.12,dot(n,L));
 float A=ao(p,n,m==2||m==3?3.2:2.4); float u; if(an.x>.7)u=p.y; else if(an.y>.7)u=p.x; else u=p.x;
 float g=fbm(vec2(p.z*.021,p.y*.05+p.x*.07)); float face=an.x>.7?1.:an.y>.7?1.25:.75;
 float tone=lit>.5? clamp((.52+.5*g)*face*(.35+.75*A)*1.25,.05,1.) : clamp((.10+.34*g)*(.25+.95*A)*(an.y>.7&&n.y<0.?.75:1.),.0,.55);
 u+=.12*cap*(vn(p.zy*.6/max(px*18.,.001))-.5); float ln=ruled(u,foot(u,cap),tone,lit>.5?6.:5.2);
 vec3 dk,lt;
 if(m==1){ dk=lit>.5?vec3(.52,.10,.09):vec3(.11,.025,.07); lt=lit>.5?vec3(.95,.36,.19):vec3(.50,.10,.12); }
 else if(m==4){ dk=lit>.5?vec3(.55,.28,.08):vec3(.13,.05,.06); lt=lit>.5?vec3(1.,.80,.36):vec3(.55,.27,.12); }
 else if(m==3){ dk=lit>.5?vec3(.70,.38,.10):vec3(.16,.07,.05); lt=lit>.5?vec3(1.,.87,.48):vec3(.66,.36,.13); }
 else { dk=lit>.5?vec3(.020,.020,.050):vec3(.012,.009,.024); lt=lit>.5?vec3(.10,.125,.26):vec3(.045,.04,.11); }
 if(m==2&&an.x>.7&&PG<.9){ vec3 rf=sky(normalize(reflect(rd,vec3(sign(n.x),0,0))+vec3(0,.012,.012)*(vn(p.zy*.5)-.5)),vec2(0)); float fr=mix(.10,.62,pow(1-abs(dot(rd,n)),2.2)); float band=.55+.45*step(.5,fract(h21(floor(p.zy/13.4+vec2(2,2.)))*7.)); float o=smoothstep(.75,.95,A); dk+=rf*fr*o*band; lt+=rf*fr*o*band; }
 vec3 c=mix(dk,lt,ln); float hz=1-exp(-abs(p.z)/3600.); c=mix(c,mix(vec3(.30,.07,.11),vec3(.86,.33,.15),.35+.4*lit),hz*.8); if(PG>0.){ float w=smoothstep(.15,.85,PG); vec3 fl=m==4&&abs(p.z-BARZ)<1.4?vec3(.06,.04,.04):m==1||m==4?mix(vec3(.60,.11,.07),vec3(.80,.22,.13),vn(p.zy*.05)*.6+.4*ln):mix(vec3(.05,.035,.04),vec3(.17,.13,.12),.35*ln+.5*fbm(p.zy*.06)); c=mix(c,fl,w);} return vec4(c,lit*.4*(1-PG));}
