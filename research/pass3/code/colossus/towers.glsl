// THE HOLES ARE TOWERS: a cabinet of square pits, seen without perspective. INV: the light goes round, no line changes, near is far
#define STEP .95
#define NSTEP 700
#define TMAX 2600.
#define T0 1.
uniform vec3 BALL,LA,LB; uniform float BR,BROT,SW,SA; uniform sampler2D ball;
#define C 8.
float pit(vec2 c,vec2 o,float R,float w,float D,float core,float cd){ vec2 a=abs(c-o); float r=max(a.x,a.y); if(r>=R)return 0.; float k=floor((R-r-.001)/w)+1; float m=floor((R-core)/w)+1; if(r<core)return -(m-1)*D-cd; return -k*D; }
float hgt(vec2 c){ vec2 o=vec2(0); float r=max(abs(c.x),abs(c.y)); 
 if(r<34.5){ float h=pit(c,o,33.5,5.,32.,3.5,26.); float k=mod(33.-r,5.); float al=abs(c.x)>abs(c.y)?c.y:c.x; float ring=floor((33.-r)/5.);
  if(r>4.5&&k==2.&&mod(al+ring,3.)!=0.&&abs(al)<r-2.&&h21(vec2(ring*3.+sign(c.x+c.y),floor((al+ring)/12.)))<.72)h-=mod(ring,2.)<1.?16.:34.; return h; }
 vec2 g=floor((c+34.5)/23.),q=c-(g*23.-34.5+11.5); q=floor(q+.5); float s=h21(g+3.7); float rr=max(abs(q.x),abs(q.y)); if(rr>10.)return 0.;
 if(s<.38) return pit(q,vec2(0),10.5,2.,14.,2.5,50.);
 if(s<.62){ vec2 z=mod(q+10.,3.); return (z.x<2.&&z.y<2.&&rr<11.)?-20.-60.*step(.6,h21(floor((q+10.)/3.)+g)):0.; }
 if(s<.80) return rr<8.5?-90.:0.;
 float z=mod(q.x+10.,3.); return z<2.?-46.:0.; }
float cols(vec3 p,float sg){ vec2 c=floor(p.xz/C+.5); float d=C*.75; for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){ vec2 k=c+vec2(i,j); vec2 q=abs(p.xz-k*C)-C*.5; float y=sg*(p.y-hgt(k)); vec3 v=vec3(q.x,y,q.y); d=min(d,length(max(v,0))+min(max(v.x,max(v.y,v.z)),0)); } return d; }
Hit map(vec3 p){ Hit h; h.m=1; h.d=p.y>8.?p.y-2.:cols(p,1.); float b=length(p-BALL)-BR; if(b<h.d){h.d=b;h.m=5;} return h; }
//#SHADE
vec3 sky(vec3 rd,vec2 uv){return vec3(.9,.8,.6);}
float shInv(vec3 p,vec3 l){ float t=.25; for(int i=0;i<260;i++){ vec3 q=p+l*t; float d=cols(q,-1.); if(d<.01)return 0.; t+=max(d*.95,.05); if(q.y>2.||t>700.)break; } return 1.; }
vec4 shade(vec3 p,vec3 n,vec3 rd,float t,int m){ float px=PX(t); vec2 uv=vec2(dot(p-RO,Rr),dot(p-RO,U))/ORTHO; float side=uv.x*cos(SA)+uv.y*sin(SA)-SW; bool inv=side>0.; vec3 an=abs(n);
 if(m==5){ vec3 nv=vec3(dot(n,Rr),dot(n,U),-dot(n,F)); vec3 k=texture(ball,nv.xy*.49+.5).rgb*vec3(1.08,1.02,.92); float l=dot(n,LA); return vec4(k*mix(vec3(.42,.42,.55),vec3(1),smoothstep(-.35,.1,l)),0); }
 float nl=inv?dot(-n,LB):dot(n,LA); float lit=0.; if(nl>.02) lit=inv?shInv(p-n*.05,LB):shadow(p+n*.05,LA,.02,700.);
 vec3 c0,c1; float tone; int f=an.y>.7?0:an.x>.7?1:2;
 vec3 BONE=vec3(.95,.87,.68),VERD=vec3(.25,.55,.49),INKB=vec3(.075,.10,.20),VERM=vec3(.82,.22,.12);
 vec2 cc=floor((p.xz-n.xz*.1)/C+.5); float hh=hgt(cc); float r=max(abs(cc.x),abs(cc.y));
 float A=inv?1.:ao(p,n,14.); 
 float u; if(f==0)u=p.x; else u=p.y; float fw=foot(u,px/max(abs(dot(n,rd)),.15));
 if(lit>.5){ c1=f==0?BONE:f==1?mix(BONE,VERM,.0):vec3(.90,.74,.45); c0=c1*vec3(.72,.60,.48); tone=.80+.2*A; if(f!=0)tone-=.12; }
 else { c1=f==0?vec3(.36,.62,.56):f==1?VERD:VERD*.8; c0=INKB; tone=f==0?.62*A+.1:.20+.30*A; }
 if(r<3.5&&f==0){ c1=lit>.5?vec3(1.,.80,.38):vec3(.80,.50,.20); c0=lit>.5?vec3(.80,.50,.18):vec3(.30,.13,.08); }
 if(r<34.5){ float lv=clamp(floor((-p.y+(f==0?1.:0.))/32.),0.,6.); if(f==0)lv-=1.; vec3 K=lv<0.?BONE:lv<1.?vec3(.95,.90,.78):lv<2.?vec3(.20,.18,.24):lv<3.?vec3(.74,.17,.10):lv<4.?vec3(.10,.22,.50):lv<5.?vec3(.88,.50,.16):lv<6.?vec3(.70,.74,.74):vec3(1.,.78,.32); if(lv>=0.&&r>=3.5||f!=0){ bool li=lit>.5; float up=f==0?1.:f==1?.62:.86; c1=li?mix(K,vec3(1.,.93,.75),f==0?.10:0.)*up:mix(K*.42,INKB*1.7,.45); c0=li?c1*vec3(.66,.52,.46):mix(INKB,K*.15,.4); if(mod(-p.y,32.)<1.6&&f!=0){c1=li?vec3(1.,.82,.42):vec3(.62,.42,.18);c0=c1*.7;} } }
 if(f!=0){ float dp=-p.y; float band=mod(dp,32.); 
  float al=f==1?p.z:p.x; vec2 wn=vec2(rep(al,2.),rep(p.y+1.,4.)); if(r<33.5&&band>6.&&band<27.&&max(abs(wn.x)-.28,abs(wn.y)-1.)<0.&&h21(floor(vec2(al/16.,p.y/32.))+r)<.55){ c0=INKB*.6;c1=INKB*.7;tone=0.; } }
 float wr=fbm(p.xz*.05+p.y*.07),w2=fbm(p.xz*.6+p.y*.5); c1*=.80+.42*wr; { float chip=smoothstep(.62,.66,w2+.35*(wr-.5)); if(r<34.5&&lit>.5)c1=mix(c1,BONE*.93,chip*.28); }
 if(f==0){ vec2 st=abs(fract(p.xz/C+.5)-.5)*C; float gl=min(C*.5-st.x,C*.5-st.y); c1*=1-.20*(1-smoothstep(px*.6,px*1.4,gl)); }
 float ln=ruled(u,fw,clamp(tone,0,1),5.); vec3 c=mix(c0,c1,ln);
 float ed=abs(side); if(ed<.004) c=vec3(1.,.93,.70);
 return vec4(c,0); }
