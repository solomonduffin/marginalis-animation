// THE NIGHT IS A BOX: an endless hall whose stars are holes in the wall
#define STEP .8
#define NSTEP 420
#define TMAX 9000.
#define T0 .5
uniform vec3 HALL,BALL,LD; uniform float BR,BROT; uniform sampler2D ball,win; uniform vec4 WIN; uniform vec2 VPL;
#define CE 40.
// a wall seen flat: q.xy in the wall, q.z distance from it into the hall. stepped coffers, a hole at the bottom of some
float hole(vec2 c,float sd){ float r=h21(c+sd); return r<.30?0.:r<.90?1.+1.5*h21(c*1.3+sd+3.):r<.991?2.9:7.5; }
float wall(vec3 q,float sd){ if(q.z>9.)return q.z-6.; vec2 c=floor(q.xy/CE),f=q.xy-(c+.5)*CE; float a=max(abs(f.x),abs(f.y)); float d=q.z;
 d=max(d,-max(a-17.5,-(q.z+1.5))); d=max(d,-max(a-13.8,-(q.z+3.))); d=max(d,-max(a-10.4,-(q.z+4.5)));
 float rb=max(abs(rep(q.x,5.))-.35,abs(q.z)-1.1); float rc=max(abs(rep(q.y,5.))-.35,abs(q.z)-1.1); if(a>17.5)d=min(d,min(rb,rc));
 vec2 lc;float lv;float g=blocks(q.xy/CE*2.,sd,lc,lv); if(a<10.4&&h21(c+sd+8.)<.5)d=min(d,max(q.z+4.5-1.6*g,a-10.));
 float h=hole(c,sd); if(h>0.)d=max(d,-max(max(abs(f.x),abs(f.y))-h,-(q.z+60.))); return d;}
Hit map(vec3 p){ Hit h; h.m=1; vec3 b=HALL; 
 h.d=wall(vec3(p.z,p.y,b.x-p.x),1.); h.d=min(h.d,wall(vec3(p.z,p.y,p.x+b.x),2.)); h.d=min(h.d,wall(vec3(p.z,p.x,b.y-p.y),3.)); h.d=min(h.d,wall(vec3(p.z,p.x,p.y+b.y),4.));
 h.d=max(h.d,p.z-b.z-14.); { float bz=0; vec3 qq; if(b.x-abs(p.x)<b.y-abs(p.y)) qq=vec3(p.z,p.y,b.x-abs(p.x)); else qq=vec3(p.z,p.x,b.y-abs(p.y)); if(qq.z<-4.9)h.m=3; } vec2 w=abs(p.xy-WIN.xy)-WIN.zw; float ew=max(w.x,w.y); float e=wall(vec3(p.x,p.y,b.z-p.z),5.); e=max(max(e,-ew),p.z-b.z-70.); float fr=max(abs(ew-7.)-7.,b.z-26.-p.z); fr=max(fr,-(max(abs(ew-5.)-1.2,b.z-22.-p.z-60.)));  fr=max(fr,p.z-b.z-20.); if(e<h.d){h.d=e;h.m=b.z-p.z<-4.9&&ew>1.?3:1;} if(fr<h.d){h.d=fr;h.m=2;}
 float bd=length(p-BALL)-BR; if(bd<h.d){h.d=bd;h.m=5;} return h;}
//#SHADE
const vec3 CREAM=vec3(.96,.89,.70);
vec3 sky(vec3 rd,vec2 uv){ // only seen through holes: the day outside. the window shows the painted world
 float q=(HALL.z+30.-RO.z)/rd.z; vec3 w=RO+rd*q; vec2 k=(w.xy-WIN.xy)/(WIN.zw*1.06); if(rd.z>0.&&max(abs(k.x),abs(k.y))<1.1){ k.x*=-1.; return min(texture(win,clamp(k*.5+.5,0,1)).rgb*1.12,1.); } return CREAM; }
float beamAt(vec3 p,out float id){ // follow the light back to the wall it came through (ceiling and the wall at +x)
 float t1=(HALL.y-p.y)/(-LD.y); vec3 w=p-LD*t1; float r=0; id=0; if(abs(w.x)<HALL.x&&w.z<HALL.z){ vec2 q=vec2(w.z,w.x); vec2 c=floor(q/CE),f=q-(c+.5)*CE; float h=hole(c,3.); if(h>5.&&max(abs(f.x),abs(f.y))<h&&w.z>RO.z+190.){r=1.;id=h21(c);} }
 float t2=(HALL.x-p.x)/(-LD.x); w=p-LD*t2; if(LD.x<0.&&abs(w.y)<HALL.y&&w.z<HALL.z){ vec2 q=vec2(w.z,w.y); vec2 c=floor(q/CE),f=q-(c+.5)*CE; float h=hole(c,1.); if(h>5.&&max(abs(f.x),abs(f.y))<h&&w.z>RO.z+190.){r=1.;id=h21(c);} } return r; }
float shafts(vec3 ro,vec3 rd,float t,out float win_){ float s=0,id; float n=420.; float mx=min(t,1100.); float ds=mx/n; for(float i=.5;i<n;i++){ s+=beamAt(ro+rd*(i*ds),id)*ds; } 
 win_=0; return s; }
vec4 shade(vec3 p,vec3 n,vec3 rd,float t,int m){ float px=PX(t); vec3 an=abs(n); 
 float dummy; float s=shafts(RO,rd,t,dummy); float vis=.45*smoothstep(1.,3.,s)+.55*smoothstep(9.,12.,s); if(m==3)return vec4(mix(vec3(1.,.93,.72),vec3(.80,.62,.33),smoothstep(0.,1.,t/2600.)),0); 
 // rays of the ruling run with the light: from the vanishing point of the light on the picture
 vec2 uv=vec2(dot(rd,Rr),dot(rd,U))/dot(rd,F); float ang=atan(uv.y-VPL.y,uv.x-VPL.x); 
 vec3 c;
 if(m==5){ vec3 nv=vec3(dot(n,Rr),dot(n,U),-dot(n,F)); vec2 b=nv.xy*.485; float cr=cos(BROT),sr=sin(BROT); b=mat2(cr,-sr,sr,cr)*b; vec4 tx=texture(ball,b+.5); float l=dot(n,normalize(-LD*.55-F*.6+Rr*.35)); vec3 k=pow(tx.rgb,vec3(.8))*1.75; return vec4(k*mix(vec3(.16,.16,.26),vec3(1),smoothstep(.02,.2,l)),0); }
 float lit=0; float id; vec3 q=p+n*.6; if(dot(n,-LD)>.02){ if(beamAt(q,id)>.5) lit=shadow(q,-LD,max(px*.5,.02),1200.); } 
 vec3 W=vec3(WIN.xy,HALL.z-4.); vec3 dw=W-p; float r2=dot(dw,dw); float ww=max(dot(n,normalize(dw)),0.)*step(p.z,HALL.z-3.)*WIN.z*WIN.w*22./max(r2,1.); ww*=smoothstep(0.,.35,normalize(dw).z);
 float A=ao(p,n,9.); float cosv=max(abs(dot(n,rd)),.06),cap=px/cosv; float g=fbm(p.zy*.011+p.x*.013); 
 float tone=.045+.10*g*A+ww*.75*(.4+.6*A); tone*=.35+.65*A; if(lit>.5)tone=1.; if(m==2)tone=max(tone,.5*A);
 float u=an.x>.7?p.y:an.y>.7?p.x:p.y; u+=.1*cap*(vn(p.zy*.5)-.5); float ln=ruled(u,foot(u,cap),clamp(tone,0,1),5.); float l2=ruled((an.z>.7?p.x:p.z),foot(an.z>.7?p.x:p.z,cap),clamp(tone*1.8-.8,0,1),6.); ln=max(ln,l2);
 vec3 dk=vec3(.022,.028,.085),lt=mix(vec3(.17,.26,.60),CREAM,smoothstep(.16,.8,tone));
 { vec3 b=HALL; vec2 qw; float sd,dp; if(an.z>.7&&p.z>b.z-9.){qw=p.xy;sd=5.;dp=b.z-p.z;} else if(b.x-abs(p.x)<b.y-abs(p.y)){qw=p.zy;sd=p.x>0?1.:2.;dp=b.x-abs(p.x);} else {qw=p.zx;sd=p.y>0?3.:4.;dp=b.y-abs(p.y);} vec2 cc=floor(qw/CE),f=qw-(cc+.5)*CE; float hh=hole(cc,sd); 
 if(hh>0.&&hh<5.&&m==1){ float rr=length(f),th=atan(f.y,f.x); float k=8.,w=abs(mod(th,2*PI/k)-PI/k)/(PI/k); float R1=min(hh*3.6+2.,10.2); float edge=mix(hh*1.25,R1,pow(w,2.2)); float st=smoothstep(-.6*cap,.6*cap,edge-rr); if(st>0.){ float gl=.45+.55*step(.5,fract(th*k/(2*PI))); vec3 go=mix(vec3(.50,.27,.09),vec3(1.,.78,.36),gl*(.75+.25*A)); dk=mix(dk,go,st); lt=mix(lt,go,st); } } } if(lit>.5){dk=vec3(.80,.62,.32);lt=vec3(1.,.95,.78);} if(m==2){dk=mix(dk,vec3(.30,.17,.06),.8);lt=vec3(1.,.80,.40);} 
 c=mix(dk,lt,ln); float hz=smoothstep(200.,1500.,t)*.35; c=mix(c,vec3(.09,.13,.30),hz*(1-smoothstep(.2,.8,tone)));
 float rl=ruled(ang,PIX/max(length(uv-VPL),.05),clamp(.35+vis*.6,0,1),4.); c=mix(c,mix(vec3(.36,.30,.24),vec3(.99,.90,.66),.35+.65*rl),clamp(vis*.85,0,.88)*(.35+.65*rl));
 return vec4(c,0);}
