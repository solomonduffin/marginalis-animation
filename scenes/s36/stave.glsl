// THE STAVE: four beams without end, black slabs that ride on them
#define STEP .72
#define NSTEP 420
uniform float TMX;
#define TMAX TMX
#define T0 .5
#define START (abs(ro.x)>150.&&ro.x*rd.x<0.?(abs(ro.x)-60.)/abs(rd.x):0.)
#define H 60.
#define SY 430.
uniform vec4 NT[14]; uniform int NN; uniform vec3 BALL; uniform float BARZ,BR; uniform vec3 L; uniform sampler2D skt,ball,world,holes,page,bare; uniform float EX,EB,ED,ZF,BMIX,FD,CROP,PLATE,PL,ROT,TURN,WAV,PUA,FL,OPF,EBR,EBL,FRO,SLD,SPIN,PLK,SGL; uniform vec3 DOT[2]; uniform float DR; uniform vec2 GATE; // cos and sin of the turn of slab number 5: a gate that swings shut round its upright axis while we fly
uniform vec4 TR[14]; uniform float GZ,LID; // the answer of the machine: each slab turns its face to us: cos, sin, how far it comes out of its rail, light in its windows. LID: 0 = open, 1 = all windows shut for a blink. GZ: 0 = the lights look at the small world, 1 = at us
vec3 gdir(vec3 s,int i){ if(i==5)s.xz=mat2(GATE.x,-GATE.y,GATE.y,GATE.x)*s.xz; s.xz=mat2(TR[i].x,-TR[i].y,TR[i].y,TR[i].x)*s.xz; return s; }
vec3 gate(vec3 s,int i){ s.x+=TR[i].z; return gdir(s,i); }
float ebl(vec3 p){float e=length(p.xy-vec2(-8.,-34.5));return (1-smoothstep(EBR*.35,EBR*1.25,e))*smoothstep(1.,3.,EBR);} // the light comes out of the red line: first its own beam, then the others
float pleat(vec2 b,out float lat){lat=asin(clamp(b.y,-.999,.999));float ph=asin(clamp(b.x/max(cos(lat),.05),-1.,1.));return ph+.30*abs(fract(lat/.66+.5)-.5)*2.;} // number of the pleat, its pole is at the right
vec2 trn(vec2 q){return mat2(cos(TURN),-sin(TURN),sin(TURN),cos(TURN))*q;}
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
// 36 x 36 holes, the great slab (number 4) 48 x 48. The ring of light that leaves the small world (WAV = its radius) opens each hole as it passes; NT[].z shuts them
float cell(vec2 zy,float id,out vec2 lc){ bool big=id>2.5&&id<6.5; float N=big?48.:36.,P=big?.975:1.30; vec2 g=zy/P+N*.5; vec2 c=floor(g); lc=(g-c-.5)*P; if(c.x<0.||c.y<0.||c.x>=N||c.y>=N)return 0.;
 float v=texelFetch(holes,ivec2((big?576+48*int(id-3.):int(mod(id,16.))*36)+int(c.x),int(c.y)),0).r; float sh=1.,op=OPF;
 if(id<16.){ vec4 nt=NT[int(min(id,13.))]; sh=(1-smoothstep(0.,1.,nt.z*1.3-.3*h21(c)))*(1-LID*.93); float ds=length(vec2(nt.x,(nt.y*.5-1.5)*H)+(c-N*.5+.5)*P-BALL.zy); op=smoothstep(0.,8.+.06*WAV,WAV-ds-5.*h21(c+3.)); }
 return v>.02&&op>.02?max(.0,.46*P*v*sh*op*(1.+.5*op*(1.-op))):-1.; } // radius of the hole, -1: only a small point
float slab(vec3 q,float seed,float id,float ride,out int m){ // half 12 x 30 x 30
 m=2; float d=box(q,vec3(12,30,30)); if(d>6.)return d; float a=abs(q.x),e=max(abs(q.y),abs(q.z));
 d=max(d,-max(10.4-a,e-27.4));
 float fr=max(box(q,vec3(12,30,30)),-(e-28.4)); fr=max(fr,-box(q,vec3(11.,29,40))); fr=max(fr,-box(q,vec3(11.,40,29)));
 if(e<27.){ vec2 lc; float k=cell(q.zy,id,lc); if(k>.05)d=max(d,id<14.&&TR[int(id)].w>0.?-max(length(lc)-k,10.1-a):k-length(lc)); 
  vec2 s=abs(q.y)>abs(q.z)?vec2(q.z,abs(q.y)-25.35):vec2(q.y,abs(q.z)-25.35); float shs=id<16.?1-smoothstep(.55,.95,NT[int(min(id,13.))].z):1.; if(abs(s.x)<24.8&&shs>.05)d=max(d,-max(max(abs(rep(s.x,1.2))-.30*shs,abs(s.y)-.42*shs),9.-a)); }
 float gz=abs(rep(q.x,1.15))-.2; d=max(d,-max(max(gz,28.4-e+.9*h11(round(q.x/1.15)+seed)),a-10.4)); // the narrow sides: leaves, like the edge of a closed book
 float sl=ride>.5?max(abs(q.y)-6.2,a-9.6):max(abs(abs(q.y)-30.)-6.2,a-9.6); d=max(d,-sl);
 fr=max(fr,-sl); if(fr<d+.02){d=min(d,fr);m=3;}
 return d;}
float faceGold(vec2 zy,float id,float px,out float dim){ float e=max(abs(zy.x),abs(zy.y)); float w=max(px*.6,.02); float g=0.; dim=0.; vec2 lc; float k=cell(zy,id,lc); float r=length(lc),qs=id>2.5&&id<6.5?.75:1.;
 if(k>.05)g=(1-smoothstep(.055*qs,.055*qs+w,abs(r-k-.045*qs)))*smoothstep(.05,.2,k); else if(k<-.5)dim=(1-smoothstep(.13*qs-w*.5,.13*qs+w*.5,r))*clamp(.13*qs/w,0.,1.);
 float cl=id<16.?1-smoothstep(.70,1.,NT[int(min(id,13.))].z):1.; dim*=cl; g=max(g,cl*(1-smoothstep(.10,.10+w,abs(e-26.6)))); g=max(g,cl*(1-smoothstep(.16,.16+w,abs(e-24.1)))); return g*clamp(.35/w,0.,1.); }
Hit map(vec3 p){ Hit h; h.d=1e5;h.m=1; int m;
 float r=clamp(round(p.y/SY),-3.,3.); vec3 q=vec3(p.x,p.y-r*SY,p.z);
 float k=clamp(round(q.y/H+1.5),0.,3.); vec3 b=q; b.y-=(k-1.5)*H; b.z+=k*37.+r*211.; h.d=beam(b,m);h.m=m;
 if(abs(r)<.5){ for(int i=0;i<NN;i++){ vec3 s0=q-vec3(0,(NT[i].y*.5-1.5)*H,NT[i].x),s=gate(s0,i); float o=box(s,vec3(12,30,30)); if(o<h.d+.5){float d=slab(s,NT[i].w,float(i),1.-mod(NT[i].y,2.),m); if((i==5&&GATE.y!=0.)||TR[i].y!=0.)d=max(d,-max(mod(NT[i].y,2.)>.5?abs(abs(s0.y)-30.)-6.2:abs(s0.y)-6.2,abs(s0.x)-9.6)); if(d<h.d){h.d=d;h.m=m;}} } }
 else { float P=170.; float c=floor(q.z/P); float id=h21(vec2(c,r)); vec3 s=q; s.z-=(c+.5)*P;
  if(id>.22){ s.y-=(floor(h11(id*77.)*7.)*.5-1.5)*H; float o=box(s,vec3(12,30,30)); if(o<h.d+.5){float d=slab(s,id*20.,16.+floor(id*97.),1.-mod(floor(h11(id*77.)*7.),2.),m); if(d<h.d){h.d=d;h.m=m;}} } h.d=min(h.d,P*.5+20.-abs(s.z)); }
 if(abs(p.y)<3.*SY) h.d=min(h.d,SY-125.-abs(q.y));
 if(abs(r)<.5){float bl=box(q-vec3(0,0,BARZ),vec3(3.,96.,1.3)); if(bl<h.d){h.d=bl;h.m=4;}}
 if(abs(r)<.5){float dd=min(length(p-DOT[0]),length(p-DOT[1]))-DR; if(dd<h.d){h.d=dd;h.m=6;}}
 float bd=length(p-BALL)-BR; if(BALL.z>200.)bd=max(bd,p.z-BARZ+1.5); if(bd<h.d){h.d=bd;h.m=5;}
 return h;}
//#SHADE
vec2 ll(vec3 d){return vec2(atan(d.x,d.z),asin(clamp(d.y,-1,1)));}
uniform vec3 VP; uniform float SR;
vec3 sky(vec3 rd,vec2 uv){ if(PGL>.5)return vec3(.93,.84,.66); vec2 a=ll(rd); float th=acos(clamp(dot(rd,VP),-1,1)); vec3 e1=normalize(cross(VP,vec3(0,1,0))),e2=cross(e1,VP); float ph=atan(dot(rd,e2),dot(rd,e1)); float px=PIX;
 vec2 g0=vec2(cos(ph+.35),sin(ph+.35))*th; vec2 sm=texture(skt,vec2((a.x+1.15)/3.4,(a.y+.95)/1.9)).rg; float nb=clamp(sm.g*1.15+(sm.r-sm.g)*1.15,0,1); const float qt=0.,cw=0.; vec3 bc=BALL-RO; float bz=dot(bc,F); vec2 pb=vec2(dot(bc,Rr),dot(bc,U))/bz/TAN; float rb=BR/(bz*TAN),db=length(uv-pb);
 float glow=exp(-max(th-SR,0.)*3.4)*(1-qt); float tone=clamp(pow(nb,1.35)*1.35+glow*.28-.04,0,1);
 float u=th; tone*=EX; float ln=mix(ruled(u,px,tone,4.6),tone,.30+.55*exp(-db*db*9.));   // the ruling is quieter, most of all round the small world
 vec3 deep=vec3(.030,.034,.095),blu=vec3(.13,.21,.50),red=vec3(.84,.22,.11),yel=vec3(1.,.74,.28);
 float w=(glow*.75+nb*.75)*mix(1.,.62,cw); vec3 ink=mix(blu,red,smoothstep(.22,.55,w)); ink=mix(ink,yel,smoothstep(.72,1.15,w)); deep=mix(vec3(.008,.006,.018),deep,EX); vec3 c=mix(mix(deep,vec3(.22,.035,.07)*EX,smoothstep(.35,.95,w)),ink,ln);
 for(int s=0;s<3;s++){ float G=s==0?46.:s==1?17.:5.; vec2 g=a*G; vec2 ci=floor(g); vec2 o=h22(ci+float(s)*31.); float pr=s==0?.42*(.5+nb):s==1?.34:.30; if(h21(ci*1.7+3.+float(s))<pr){ vec2 dlt=(g-ci-.2-.6*o)/G; dlt.x*=cos(a.y); float r=length(dlt)/px; float R0=(s==0?.55:s==1?.95:1.9)*(.8+.6*h21(ci+9.)); float st=1-smoothstep(R0-.45,R0+.45,r); if(s==2){vec2 q=abs(dlt)/px; float l=22.*o.x+12.; float mn=min(q.x,q.y),mx=max(q.x,q.y); st=max(st,(1-smoothstep(.0,1.1*(1-mx/l)+.15,mn))*step(mx,l)); q=abs(vec2(dlt.x+dlt.y,dlt.x-dlt.y))*.707/px; l*=.45; mn=min(q.x,q.y);mx=max(q.x,q.y); st=max(st,(1-smoothstep(.0,.9*(1-mx/l)+.1,mn))*step(mx,l)); } c=mix(c,vec3(.97,.90,.70),st*(1-smoothstep(.55,.8,glow))*smoothstep(.3,1.,EX)); } }
 float dd=(th-SR)/px; float in_=1-smoothstep(-.7,.7,dd); float q=th/SR; float tex=fbm(vec2(ph*2.+3.,q*5.)+4.); float dl=ruled(ph+.3*q,px/max(th,1e-3),clamp(.95-.55*pow(q,3.)+.7*(tex-.5),0,1)*ED,6.); vec3 dc=mix(mix(vec3(.10,.02,.03),vec3(.95,.52,.15),ED*ED),vec3(1.,.88,.55),dl); in_*=smoothstep(0.,.25,ED); c=mix(c,dc,in_); const float dk_=1.; c=mix(c,vec3(.12,.02,.05)*ED,(1-smoothstep(1.,2.2,abs(dd)))*ED*dk_);
 float r2=abs(th-SR*1.07)/px; c=mix(c,vec3(1.,.78,.34),(1-smoothstep(.7,1.6,r2))*.9*ED*dk_);
 c=mix(c,mix(vec3(.72,.90,1.),vec3(1.,.97,.80),FL*.6),min(1.,.75+.25*FL)*exp(-max(db/rb-1.,0.)*7./(1.+5.*FL))*EX);   // air round the small world
 if(PUA>0.&&bz>0.){ float d1=(db-WAV/(bz*TAN)),pw=px/TAN; c=mix(c,vec3(1.,.95,.72),PUA*(d1>0.?1-smoothstep(pw,2.5*pw,d1):.92*exp(d1/(3.*pw))+.30*exp(d1/.16))); } // the ring of light that leaves it
 return c;}
vec4 shade(vec3 p,vec3 n,vec3 rd,float t,int m){ if(PGL>.5&&m!=5)return vec4(0); float px=PX(t); vec3 an=abs(n); int own=-1; vec3 os=vec3(0); if((m==2||m==3)&&abs(p.y)<SY*.5){ float bb=1e9; for(int i=0;i<NN;i++){ vec3 s=gate(p-vec3(0,(NT[i].y*.5-1.5)*H,NT[i].x),i); float e=box(s,vec3(12,30,30)); if(e<bb){bb=e;own=i;os=s;} } an=abs(gdir(n,own)); }
 if(m==5){ vec3 nv=vec3(dot(n,Rr),dot(n,U),-dot(n,F)); vec2 b=nv.xy*.485; vec3 k0=texture(ball,b+.5).rgb; vec3 up=vec3(0,1,0); vec2 uu=normalize(vec2(dot(up,Rr),dot(up,U))); float an_=atan(uu.x,uu.y); mat2 M=mat2(cos(an_),sin(an_),-sin(an_),cos(an_)); vec2 w2=mat2(cos(SPIN),sin(SPIN),-sin(SPIN),cos(SPIN))*M*nv.xy; 
  vec3 q3=normalize(vec3(w2,max(nv.z,.0))); vec2 lo=vec2(atan(q3.x,q3.z),asin(clamp(q3.y,-1.,1.)));
  float lt_; float pn=pleat(trn(nv.xy),lt_); float pl=PL*(1-smoothstep(0.,1.5,pn-FRO)); float st=fract(pn/.17); lo+=pl*vec2(.16,.05)*(st-.5); float pr=mix(1.,mix(1.22,.55,smoothstep(.44,.56,st))*(.7+.3*smoothstep(0.,.10,min(st,1-st))),pl)*(1-.65*PL*exp(-max(pn-FRO,0.)*9.)); // pleats that lie down behind the edge
  vec2 wuv=vec2(.5+(lo.x+ROT)/(2.*PI),.5+lo.y/PI); float lod=log2(4096./(2.*PI)*px/BR)-.6; vec3 k1=textureLod(world,wuv,max(lod,0.)).rgb; k1*=vec3(1.06,1.02,.95); 
k1*=pr; float l=dot(nv,normalize(vec3(-.45,.55,.62))); float sh=smoothstep(-.12,.30,l); k1*=mix(mix(vec3(.30,.30,.46),vec3(1),sh),vec3(1),PGL*.8); k1=mix(k1,vec3(.66,.88,1.),.55*pow(1-clamp(nv.z,0.,1.),3.)*EX*(1-PGL)); k1=mix(k1,k1*1.5+vec3(.25,.24,.16),FL*.7); return vec4(k1,0);}
 float cosv=max(abs(dot(n,rd)),.06); float cap=px/cosv; float sh=dot(n,L)>.02?shadow(p+n*px*1.5,L,max(px*.7,.01),1400.):0.; float lit=sh*smoothstep(.02,.12,dot(n,L));
 float A=ao(p,n,m==2||m==3?3.2:2.4); float u; if(an.x>.7)u=p.y; else if(an.y>.7)u=p.x; else u=p.x;
 float g=fbm(vec2(p.z*.021,p.y*.05+p.x*.07)); float face=an.x>.7?1.:an.y>.7?1.25:.75;
 float tone=lit>.5? clamp((.52+.5*g)*face*(.35+.75*A)*1.25,.05,1.) : clamp((.10+.34*g)*(.25+.95*A)*(an.y>.7&&n.y<0.?.75:1.),.0,.55);
 u+=.12*cap*(vn(p.zy*.6/max(px*18.,.001))-.5); float ln=ruled(u,foot(u,cap),tone,lit>.5?6.:5.2);
 vec3 dk,lt;
 if(m==1){ dk=lit>.5?vec3(.52,.10,.09):vec3(.11,.025,.07); lt=lit>.5?vec3(.95,.36,.19):vec3(.50,.10,.12); }
 else if(m==4){ dk=lit>.5?vec3(.55,.28,.08):vec3(.13,.05,.06); lt=lit>.5?vec3(1.,.80,.36):vec3(.55,.27,.12); }
 else if(m==3){ dk=lit>.5?vec3(.70,.38,.10):vec3(.16,.07,.05); lt=lit>.5?vec3(1.,.87,.48):vec3(.66,.36,.13); }
 if(m==2||m==6) { dk=lit>.5?vec3(.020,.020,.042):vec3(.012,.009,.024); lt=lit>.5?vec3(.070,.080,.150):vec3(.032,.030,.070); }
 float gd=0.; vec3 gc=vec3(0); if(m==2&&an.x>.7&&PGL<.9){ float r=clamp(round(p.y/SY),-3.,3.); vec3 q=vec3(p.x,p.y-r*SY,p.z); vec2 zy=vec2(0); float id=0.; 
  if(abs(r)<.5){ zy=os.zy;id=float(own); }
  else { float P=170.,c0=floor(q.z/P),i0=h21(vec2(c0,r)); zy=vec2(q.z-(c0+.5)*P,q.y-(floor(h11(i0*77.)*7.)*.5-1.5)*H); id=16.+floor(i0*97.); }
  float dim; gd=faceGold(zy,id,cap,dim); gc=(lit>.5?vec3(1.,.80,.40):vec3(.60,.34,.13)); vec3 gc2=gc*.62; gc=mix(gc2,gc,step(dim,gd)); gd=max(gd,dim*.8);
  vec3 rf=sky(normalize(reflect(rd,own>=0&&TR[max(own,0)].y!=0.?n:vec3(sign(n.x),0,0))+vec3(0,.010,.010)*(vn(p.zy*.35)-.5)),vec2(99)); float fr=mix(.14,.62,pow(max(1-abs(dot(rd,n)),0.),2.4)); dk+=rf*fr*.8; lt+=rf*fr;
  if(id==4.&&SGL>0.){ float ds=length((zy-vec2(36.,-4.))*vec2(1.,.8)),to=SGL*exp(-max(ds-8.,0.)/19.); vec3 g=to*(.25+.75*ruled(ds,foot(ds,cap),clamp(to*1.1,0.,1.),6.))*vec3(.80,.27,.08); dk+=g; lt+=g; } } // the pale sun shines in the polished face of the great slab
 if(PUA>0.){ float dz=length(p-BALL)-WAV; dz/=dz>0.?2.+.03*WAV:9.+.22*WAV; float pu=PUA*exp(-dz*dz); gc=mix(gc,vec3(1.,.97,.80),pu); if(m!=2&&m!=6){ dk=mix(dk,vec3(.80,.26,.08),pu*.7); lt=mix(lt,vec3(1.,.95,.72),pu);} else { dk+=pu*vec3(.05,.045,.05); lt+=pu*vec3(.17,.15,.13); } }
 vec3 c=mix(dk,lt,ln); c=mix(c,gc,gd);
 float lamp=0.; if(own>=0&&m==2&&an.x>.7&&TR[own].w>0.){ vec2 lc; float k=cell(os.zy,float(own),lc),rl=length(lc); if(k>.05&&rl<k+cap){ // a light behind each round window; in the large ones it has a pupil and looks
  float q=rl/k,w=cap/k; vec3 la=mix(vec3(1.,1.,.90),vec3(1.,.80,.40),smoothstep(.45,1.,q)); vec2 g=mix(gdir(normalize(BALL-p),own).zy,gdir(normalize(RO-p),own).zy,GZ); la=mix(la,vec3(.05,.03,.10),(1-smoothstep(.34-w*.5,.34+w*.5,length(lc/k-g*.50)))*smoothstep(.34,.20,w)); float on=(1-smoothstep(1-w*.5,1+w*.5,q)); c=mix(c,mix(vec3(.05,.03,.07),la,min(TR[own].w,1.)),on); lamp=on*min(TR[own].w,1.); } }
 float hz=1-exp(-abs(p.z)/3600.); c=mix(c,mix(vec3(.30,.07,.11),vec3(.86,.33,.15),.35+.4*lit),hz*.8); float eb=ebl(p); if(eb<1.)c=mix(mix(vec3(.008,.006,.018),sky(rd,UV0),smoothstep(0.,.06,EX)),c,eb); // a beam the light has not reached yet is not there yet: the sky shows
 return vec4(c,lamp>.5?.98:lit*.4*(1-PGL)*eb);}
vec3 post(vec3 c,vec3 rd,int m){ if(EBL<1.&&m!=5){ // the edge of one beam, before there is light: a line drawn with a ruler
  vec2 o=vec2(-8.,-34.5)-RO.xy; float l2=dot(rd.xy,rd.xy); float s=dot(o,rd.xy)/l2; vec2 q=o-rd.xy*s; float z=RO.z+rd.z*s; float w=length(q)/(PIX*max(s,1e-3)); if(s>0.) c=max(c,vec3(.98,.33,.17)*(1-smoothstep(.7,1.7,w))*smoothstep(ZF,ZF*1.06+8.,z)*(1-EBL)*step(ZF,5900.)); }
 if(FRO>-1.95){ // the last picture of the scene before, as it is. Its pleats open one after the other, from the pole at the right: a sharp edge runs over it
  vec3 bc=BALL-RO; float dz=dot(bc,F); vec2 pc=vec2(dot(bc,Rr),dot(bc,U))/dz/TAN,p=vec2(dot(rd,Rr),dot(rd,U))/dot(rd,F)/TAN; vec2 b=trn((p-pc)/((198./540.)*6.75/(dz*TAN))); vec2 q=b*.5+.5; if(all(greaterThan(q,vec2(0)))&&all(lessThan(q,vec2(1)))){ float la; float pn=pleat(b*198./189.,la); float cl=1-smoothstep(-.012,.012,pn-FRO); if(m==5)c=mix(c,vec3(.008,.006,.018),cl); vec4 s=texture(ball,q); c=mix(c,s.rgb*(1+.35*exp(-max(FRO-pn,0.)*14.)*step(FRO,1.95)),s.a*cl); } }
 if(PGL>.5&&rd.x>.05){ // the leaf under the night: real ink
  float q0=-RO.x/rd.x; vec3 w=RO+rd*q0; float bw=w.z-BARZ; float zb=w.z-PLK*exp(-bw*bw/300.)*cos(PI*clamp(w.y/200.,-.5,.5)); vec2 uv=vec2((zb+360.)/820.,(w.y+250.)/460.); vec3 b=textureLod(bare,uv,0.).rgb;   // PLK: the bar line trembles like a string
  float S=w.z<BARZ?SLD:SLD*.30,d0=sqrt(bw*bw+S*S),zs=w.z<BARZ?BARZ-d0:BARZ+d0; vec3 k=vec3(1);     // the ink runs into the bar line, faster the nearer it is, and is drawn out long as it goes in
  vec2 us=vec2((zs+360.)/820.,uv.y); if((S==0.||abs(bw)>2.2)&&zs>-352.+9.*vn(w.yy*.7)&&zs<452.) k=clamp(textureLod(page,us,0.).rgb/max(textureLod(bare,us,0.).rgb,vec3(.02)),0.,1.15); { float st=1-abs(bw)/d0; k=mix(k,vec3(1),smoothstep(-.07,.07,.78*st*st-vn(vec2(w.y*1.7,zs*.05)))); } // drawn out, the ink parts into threads
  if(m==5){ // the small world as it is painted on the skin: flat body colour, worn, the skin looks through
   vec2 o=w.zy-BALL.zy+vec2(50.,-46.); float g2=vn(o*1.7)*.55+vn(o*.7)*.45; vec3 g=floor(c*6.+.5)/6.; g=mix(c,g,.5); g=max(mix(vec3(dot(g,vec3(.3,.55,.15))),g,1.4),0.)*mix(b,vec3(.95),.45)*1.02; c=mix(b,g,.98-.45*smoothstep(.62,.76,g2)); }
  else c=b*k; }
 if(RF<5.){ // the roll itself: the back of the sheet, bare skin, inked like everything else
  float sd=pgs(UV0),x=sd/RR,pw=PIX/TAN; if(x>=1.)c*=1-.62*exp(-(x-1.)*1.7); else if(x<=-1.)c*=1-.6*exp((x+1.)*3.);
  else { float nz=sqrt(1-x*x),ph=PI-asin(x),sg=RF+RR*ph,al=dot(UV0,vec2(-RD.y,RD.x)); vec3 b=textureLod(bare,vec2(.04+.70*abs(fract(sg*.187)*2-1),.5+al*.40),0.).rgb; b*=mix(vec3(1),vec3(.80,.78,.84),smoothstep(.40,.75,fbm(vec2(sg*2.2,al*1.7)+5.)));
   float lam=clamp(-.62*x+.78*nz,0.,1.); float ln=ruled(sd,pw,clamp(.12+1.15*lam+.25*(vn(vec2(sg*9.,al*5.))-.5),0.,1.),5.); c=b*mix(vec3(.40,.27,.22),vec3(1.05),mix(ln,smoothstep(.1,.9,lam),.45)); c=mix(c,vec3(.05,.03,.05),smoothstep(1-3.2*pw/RR,1-1.8*pw/RR,abs(x))); } }
 return c; }
