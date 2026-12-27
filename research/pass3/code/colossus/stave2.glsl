// THE STAVE: four beams without end, black slabs that ride on them
#define STEP .72
#define NSTEP 420
uniform float TMX;
#define TMAX TMX
#define T0 .5
#define START (abs(ro.x)>150.&&ro.x*rd.x<0.?(abs(ro.x)-60.)/abs(rd.x):0.)
#define H 60.
#define SY 430.
uniform vec4 NT[14]; uniform int NN; uniform vec3 BALL; uniform float BARZ,BR,PG,BROT; uniform vec3 L; uniform sampler2D skt,ball,world,holes,page,bare; uniform float EX,EB,ED,ZF,BMIX,FD,CROP; 
#define POST 1
float beam(vec3 q,out int m){ // q.y relative to the axis of the beam
 m=1; float a=abs(q.x),b=abs(q.y); float d=box2(q.xy,vec2(8,4.5));
 if(d<14.){ d=max(d,-max(-(a-5.4),b-2.7)); // channel in both sides
  float z=q.z; vec2 lc;float lv; float g=blocks(vec2(z/9.,(q.y+2.7)/5.4),1.7,lc,lv); d=min(d,max(max(a-5.4-2.1*g*g,b-2.65),-(a-3.)));
  float rk=max(abs(rep(z,6.))-.22,max(a-7.4,b-2.8)); d=min(d,rk); d=max(d,-max(max(abs(rep(z,.75))-.17,abs(b-3.6)-.3),-(a-7.5))); d=min(d,max(max(abs(rep(z,1.5))-.1,b-2.75),a-6.1)); d=max(d,-max(max(abs(rep(q.x,1.6))-.14,-(b-4.1)),a-6.4));
  float zz=abs(rep(z,2.)); float len=abs(rep(z,10.))<1.?2.6:1.1; d=max(d,-max(max(zz-.22,-(a-8+len)),-(b-4.2)));
  float c=box(vec3(q.x,q.y,rep(z,90.)),vec3(9.6,6,1.7)); c=min(c,box(vec3(q.x,q.y,rep(z+4.4,90.)),vec3(8.9,5.3,.6))); if(c<d){d=c;m=4;} }
 return d;}
// a slab: quiet black plane in a gilt frame, a seam of small holes along the frame, and a picture made of round holes that go right through
#define PT 1.8
float cell(vec2 zy,float id,out vec2 lc){ vec2 g=zy/PT+13.; vec2 c=floor(g); lc=(g-c-.5)*PT; if(c.x<0.||c.y<0.||c.x>25.||c.y>25.)return 0.; 
 if(mod(id,4.)==3.){ float b=mod(c.y,8.); return (b>1.&&b<5.&&c.x>1.&&c.x<24.&&h21(vec2(floor(c.x/2.),c.y)+id)<.62)?1.:.5; }
 return texelFetch(holes,ivec2(int(mod(id,16.))*26+int(c.x),int(c.y)),0).r>.5?1.:(c.y<21.?.5:0.); }
float slab(vec3 q,float seed,float id,float ride,out int m){ // half 12 x 30 x 30
 m=2; float d=box(q,vec3(12,30,30)); if(d>6.)return d; float a=abs(q.x),e=max(abs(q.y),abs(q.z));
 d=max(d,-max(10.4-a,e-27.4));
 float fr=max(box(q,vec3(12,30,30)),-(e-28.4)); fr=max(fr,-box(q,vec3(11.,29,40))); fr=max(fr,-box(q,vec3(11.,40,29)));
 if(e<27.){ vec2 lc; float k=cell(q.zy,id,lc); if(k>.9)d=max(d,.74-length(lc)); 
  vec2 s=abs(q.y)>abs(q.z)?vec2(q.z,abs(q.y)-25.35):vec2(q.y,abs(q.z)-25.35); if(abs(s.x)<24.8)d=max(d,-max(max(abs(rep(s.x,1.2))-.30,abs(s.y)-.42),9.-a)); }
 float gz=abs(rep(q.x,1.15))-.2; d=max(d,-max(max(gz,28.4-e+.9*h11(round(q.x/1.15)+seed)),a-10.4)); // the narrow sides: leaves, like the edge of a closed book
 float sl=ride>.5?max(abs(q.y)-6.2,a-9.6):max(abs(abs(q.y)-30.)-6.2,a-9.6); d=max(d,-sl);
 fr=max(fr,-sl); if(fr<d+.02){d=min(d,fr);m=3;}
 return d;}
float faceGold(vec2 zy,float id,float px,out float dim){ float e=max(abs(zy.x),abs(zy.y)); float w=max(px*.6,.02); float g=0.; dim=0.; vec2 lc; float k=cell(zy,id,lc); float r=length(lc);
 if(k>.9)g=1-smoothstep(.12,.12+w,abs(r-.82)-.0); else if(k>.4)dim=(1-smoothstep(.13-w*.5,.13+w*.5,r))*clamp(.13/w,0.,1.);
 g=max(g,1-smoothstep(.10,.10+w,abs(e-26.6))); g=max(g,(1-smoothstep(.16,.16+w,abs(e-24.1)))); return g*clamp(.35/w,0.,1.); }
Hit map(vec3 p){ Hit h; h.d=1e5;h.m=1; int m;
 float r=clamp(round(p.y/SY),-3.,3.); vec3 q=vec3(p.x,p.y-r*SY,p.z);
 float k=clamp(round(q.y/H+1.5),0.,3.); vec3 b=q; b.y-=(k-1.5)*H; b.z+=k*37.+r*211.; h.d=beam(b,m);h.m=m;
 if(abs(r)<.5){ for(int i=0;i<NN;i++){ vec3 s=q-vec3(0,(NT[i].y*.5-1.5)*H,NT[i].x); float o=box(s,vec3(12,30,30)); if(o<h.d+.5){float d=slab(s,NT[i].w,float(i),1.-mod(NT[i].y,2.),m); if(d<h.d){h.d=d;h.m=m;}} } }
 else { float P=170.; float c=floor(q.z/P); float id=h21(vec2(c,r)); vec3 s=q; s.z-=(c+.5)*P;
  if(id>.22){ s.y-=(floor(h11(id*77.)*7.)*.5-1.5)*H; float o=box(s,vec3(12,30,30)); if(o<h.d+.5){float d=slab(s,id*20.,floor(id*97.),1.-mod(floor(h11(id*77.)*7.),2.),m); if(d<h.d){h.d=d;h.m=m;}} } h.d=min(h.d,P*.5+20.-abs(s.z)); }
 if(abs(p.y)<3.*SY) h.d=min(h.d,SY-125.-abs(q.y));
 if(abs(r)<.5){float bl=box(q-vec3(0,0,BARZ),vec3(3.,96.,1.3)); if(bl<h.d){h.d=bl;h.m=4;}}
 float bd=length(p-BALL)-BR; if(bd<h.d){h.d=bd;h.m=5;}
 return h;}
//#SHADE
vec2 ll(vec3 d){return vec2(atan(d.x,d.z),asin(clamp(d.y,-1,1)));}
uniform vec3 VP; uniform float SR;
vec3 sky(vec3 rd,vec2 uv){ vec2 a=ll(rd); float th=acos(clamp(dot(rd,VP),-1,1)); vec3 e1=normalize(cross(VP,vec3(0,1,0))),e2=cross(e1,VP); float ph=atan(dot(rd,e2),dot(rd,e1)); float px=PIX;
 vec2 g0=vec2(cos(ph+.35),sin(ph+.35))*th; vec2 sm=texture(skt,vec2((a.x+1.15)/3.4,(a.y+.95)/1.9)).rg; float nb=clamp(sm.g*1.15+(sm.r-sm.g)*1.15,0,1); float qt=smoothstep(.0,.42,PG); nb=mix(nb,.14,qt); float cw=0.;
 float glow=exp(-max(th-SR,0.)*3.4)*(1-qt); float tone=clamp(pow(nb,1.35)*1.35+glow*.28-.04,0,1);
 float u=th; tone=mix(tone,1.,smoothstep(.16,.95,PG))*EX; float ln=ruled(u,px,tone,4.6);
 vec3 deep=vec3(.030,.034,.095),blu=vec3(.13,.21,.50),red=vec3(.84,.22,.11),yel=vec3(1.,.74,.28);
 float w=(glow*.75+nb*.75)*mix(1.,.62,cw); vec3 ink=mix(blu,red,smoothstep(.22,.55,w)); ink=mix(ink,yel,smoothstep(.72,1.15,w)); ink=mix(ink,vec3(.93,.84,.66),smoothstep(.12,.6,PG)); deep=mix(vec3(.008,.006,.018),deep,EX); deep=mix(deep,vec3(.60,.43,.28),smoothstep(.10,.62,PG)); vec3 c=mix(mix(deep,vec3(.22,.035,.07)*EX,smoothstep(.35,.95,w)),ink,ln); c=mix(c,vec3(.93,.84,.66),smoothstep(.6,1.,PG));
 for(int s=0;s<3;s++){ float G=s==0?46.:s==1?17.:5.; vec2 g=a*G; vec2 ci=floor(g); vec2 o=h22(ci+float(s)*31.); float pr=s==0?.42*(.5+nb):s==1?.34:.30; if(h21(ci*1.7+3.+float(s))<pr){ vec2 dlt=(g-ci-.2-.6*o)/G; dlt.x*=cos(a.y); float r=length(dlt)/px; float R0=(s==0?.55:s==1?.95:1.9)*(.8+.6*h21(ci+9.)); float st=1-smoothstep(R0-.45,R0+.45,r); if(s==2){vec2 q=abs(dlt)/px; float l=22.*o.x+12.; float mn=min(q.x,q.y),mx=max(q.x,q.y); st=max(st,(1-smoothstep(.0,1.1*(1-mx/l)+.15,mn))*step(mx,l)); q=abs(vec2(dlt.x+dlt.y,dlt.x-dlt.y))*.707/px; l*=.45; mn=min(q.x,q.y);mx=max(q.x,q.y); st=max(st,(1-smoothstep(.0,.9*(1-mx/l)+.1,mn))*step(mx,l)); } c=mix(c,vec3(.97,.90,.70),st*(1-smoothstep(.55,.8,glow))*smoothstep(.3,1.,EX)*(1-smoothstep(.0,.35,PG))); } }
 float dd=(th-SR)/px; float in_=1-smoothstep(-.7,.7,dd); float q=th/SR; float tex=fbm(vec2(ph*2.+3.,q*5.)+4.); float dl=ruled(ph+.3*q,px/max(th,1e-3),clamp(.95-.55*pow(q,3.)+.7*(tex-.5),0,1)*ED,6.); vec3 dc=mix(mix(vec3(.10,.02,.03),vec3(.95,.52,.15),ED*ED),vec3(1.,.88,.55),dl); in_*=smoothstep(0.,.25,ED); c=mix(c,dc,in_); c=mix(c,vec3(.12,.02,.05)*ED,(1-smoothstep(1.,2.2,abs(dd)))*ED);
 float r2=abs(th-SR*1.07)/px; c=mix(c,vec3(1.,.78,.34),(1-smoothstep(.7,1.6,r2))*.9*ED);
 return c;}
vec4 shade(vec3 p,vec3 n,vec3 rd,float t,int m){ float px=PX(t); vec3 an=abs(n);
 if(m==5){ vec3 nv=vec3(dot(n,Rr),dot(n,U),-dot(n,F)); vec2 b=nv.xy*.485; vec3 k0=texture(ball,b+.5).rgb; vec3 up=vec3(0,1,0); vec2 uu=normalize(vec2(dot(up,Rr),dot(up,U))); float an_=atan(uu.x,uu.y)+BROT; mat2 M=mat2(cos(an_),sin(an_),-sin(an_),cos(an_)); vec2 w2=M*nv.xy; 
  vec3 k1=texture(world,w2*.49+.5).rgb; k1=mix(vec3(dot(k1,vec3(.3,.6,.1))),k1,.88)*vec3(1.10,1.04,.92); float l=dot(nv,normalize(vec3(-.45,.55,.62))); float sh=smoothstep(-.12,.30,l); k1*=mix(mix(vec3(.30,.30,.46),vec3(1),sh),vec3(1),PG*.8); return vec4(k1,0);}
 float cosv=max(abs(dot(n,rd)),.06); float cap=px/cosv; float sh=dot(n,L)>.02?shadow(p+n*px*1.5,L,max(px*.7,.01),1400.):0.; float lit=sh*smoothstep(.02,.12,dot(n,L));
 float A=ao(p,n,m==2||m==3?3.2:2.4); float u; if(an.x>.7)u=p.y; else if(an.y>.7)u=p.x; else u=p.x;
 float g=fbm(vec2(p.z*.021,p.y*.05+p.x*.07)); float face=an.x>.7?1.:an.y>.7?1.25:.75;
 float tone=lit>.5? clamp((.52+.5*g)*face*(.35+.75*A)*1.25,.05,1.) : clamp((.10+.34*g)*(.25+.95*A)*(an.y>.7&&n.y<0.?.75:1.),.0,.55);
 u+=.12*cap*(vn(p.zy*.6/max(px*18.,.001))-.5); float ln=ruled(u,foot(u,cap),tone,lit>.5?6.:5.2);
 vec3 dk,lt;
 if(m==1){ dk=lit>.5?vec3(.52,.10,.09):vec3(.11,.025,.07); lt=lit>.5?vec3(.95,.36,.19):vec3(.50,.10,.12); }
 else if(m==4){ dk=lit>.5?vec3(.55,.28,.08):vec3(.13,.05,.06); lt=lit>.5?vec3(1.,.80,.36):vec3(.55,.27,.12); }
 else if(m==3){ dk=lit>.5?vec3(.70,.38,.10):vec3(.16,.07,.05); lt=lit>.5?vec3(1.,.87,.48):vec3(.66,.36,.13); }
 if(m==2) { dk=lit>.5?vec3(.020,.020,.042):vec3(.012,.009,.024); lt=lit>.5?vec3(.070,.080,.150):vec3(.032,.030,.070); }
 float gd=0.; vec3 gc=vec3(0); if(m==2&&an.x>.7&&PG<.9){ float r=clamp(round(p.y/SY),-3.,3.); vec3 q=vec3(p.x,p.y-r*SY,p.z); vec2 zy=vec2(0); float id=0.; 
  if(abs(r)<.5){ float bb=1e9; for(int i=0;i<NN;i++){ vec3 s=q-vec3(0,(NT[i].y*.5-1.5)*H,NT[i].x); float e=max(abs(s.y),abs(s.z)); if(e<bb){bb=e;zy=s.zy;id=float(i);} } }
  else { float P=170.,c0=floor(q.z/P),i0=h21(vec2(c0,r)); zy=vec2(q.z-(c0+.5)*P,q.y-(floor(h11(i0*77.)*7.)*.5-1.5)*H); id=floor(i0*97.); }
  float dim; gd=faceGold(zy,id,cap,dim); gc=(lit>.5?vec3(1.,.80,.40):vec3(.60,.34,.13)); vec3 gc2=gc*.62; gc=mix(gc2,gc,step(dim,gd)); gd=max(gd,dim*.8);
  vec3 rf=sky(normalize(reflect(rd,vec3(sign(n.x),0,0))+vec3(0,.010,.010)*(vn(p.zy*.35)-.5)),vec2(0)); float fr=mix(.05,.50,pow(1-abs(dot(rd,n)),2.4)); dk+=rf*fr*.8; lt+=rf*fr; }
 vec3 c=mix(dk,lt,ln); c=mix(c,gc,gd); float hz=1-exp(-abs(p.z)/3600.); c=mix(c,mix(vec3(.30,.07,.11),vec3(.86,.33,.15),.35+.4*lit),hz*.8); if(PG>0.){ float w=smoothstep(.15,.85,PG); vec3 fl=m==4&&abs(p.z-BARZ)<1.4?vec3(.06,.04,.04):m==1||m==4?mix(vec3(.60,.11,.07),vec3(.80,.22,.13),vn(p.zy*.05)*.6+.4*ln):mix(vec3(.05,.035,.04),vec3(.17,.13,.12),.35*ln+.5*fbm(p.zy*.06)); c=mix(c,fl,w);} c=mix(vec3(.008,.006,.018),c,EB);  return vec4(c,lit*.4*(1-PG)*EB);}
vec3 post(vec3 c,vec3 rd,int m){ if(EB<1.&&m!=5){ // the edge of one beam, before there is light: a line drawn with a ruler
  vec2 o=vec2(-8.,-34.5)-RO.xy; float l2=dot(rd.xy,rd.xy); float s=dot(o,rd.xy)/l2; vec2 q=o-rd.xy*s; float z=RO.z+rd.z*s; float w=length(q)/(PIX*max(s,1e-3)); if(s>0.) c=max(c,vec3(.93,.25,.13)*(1-smoothstep(.6,1.5,w))*smoothstep(ZF,ZF*1.06+8.,z)*(1-EB)*step(ZF,5900.)); }
 if(BMIX<1.){ // the last picture of the scene before, as it is, melting away
  vec3 bc=BALL-RO; float dz=dot(bc,F); vec2 pc=vec2(dot(bc,Rr),dot(bc,U))/dz/TAN,p=vec2(dot(rd,Rr),dot(rd,U))/dot(rd,F)/TAN; vec2 q=(p-pc)/((198./540.)*6.75/(dz*TAN))*.5+.5; if(all(greaterThan(q,vec2(0)))&&all(lessThan(q,vec2(1)))){ vec4 s=texture(ball,q); c=mix(c,s.rgb,s.a*(1-BMIX)); } }

  if(PG>0.&&rd.x>.05){ float q0=-RO.x/rd.x; vec3 w=RO+rd*q0; vec2 uv=vec2((w.z+360.)/820.,(w.y+250.)/460.); vec3 a=texture(page,uv).rgb,b=texture(bare,uv).rgb; vec3 v=mix(a,b,FD); if(m==5)c=mix(c,b,FD); else c=mix(c,v,smoothstep(.5,1.,PG)); } return c; }
