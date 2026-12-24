"""the point on the skin: a height field of vellum, seen from close by, that dimples, breaks and tears"""
import numpy as np, math, cv2, os
from kit import *
SRC='''
uniform sampler2D hub,vel; uniform float press,hr,hair,rip,rw,li,zm,dk; uniform vec2 pan;
float hf(vec2 q){ float r=length(q); float a=atan(q.y,q.x); float d=pow(r/215.,1.25); float h=-150.*exp(-d)*press; float pk=(sin(a*11.+.6*sin(r*.012))+.6*sin(a*17.+2.)+.5*sin(a*7.+4.+r*.004)); h+=pk*11.*press*smoothstep(26.,110.,r)*exp(-r/300.); h-=rip*0.; h+=li*0.; h+=hr>0.?10.*exp(-pow((r-hr*1.35)/11.,2.)):0.; h+=rip*34.*exp(-r/420.)*(.6+.4*sin(a*7.+1.)); return h; }
float cr(int j,float r){ float f=float(j); return 16.*sin(.017*r+f*2.1)+8.*sin(.051*r+f*4.7)+4.*sin(.13*r+f*1.3)+2.*sin(.31*r+f*5.); }
float open_(vec2 q){ float r=length(q); float a=atan(q.y,q.x); float n=vnoise(q*.09)-.5; float d=1e3; if(hr>0.) d=r-hr*(1.+.17*sin(3.*a+1.)+.13*sin(5.*a+3.)+.10*sin(9.*a))-n*5.;
 if(rip>0.) for(int j=0;j<8;j++){ float A=float(j)*.7854+.42*sin(float(j)*2.7)+.2; float L=rip*(560.+330.*sin(float(j)*4.1)); float da=mod(a-A+3.14159,6.28318)-3.14159; float x=r*cos(da),y=r*sin(da)-cr(j,r)*smoothstep(0.,120.,r); if(cos(da)<=0.) continue; float w=rw*sqrt(clamp(1.-x/L,0.,1.))*(.75+.25*sin(float(j)*3.)); d=min(d,x<L?abs(y)-w+n*6.:length(vec2(y,x-L))); } return d; }
vec3 iris(float a,float r){ vec3 v=vec3(.56,.30,1.0),c=vec3(.10,.86,1.0),k=vec3(1.0,.22,.66); float s=.5+.5*sin(a*2.+T*1.3+r*.004); float q=.5+.5*sin(a*3.-T*1.7+1.7+r*.006); return mix(mix(v,c,smoothstep(.45,1.,s)),k,smoothstep(.5,1.,q)); }
vec4 image(vec2 p){
 float z=1./(1.+.20*p.y); vec2 s=vec2(p.x,-p.y)*z*540./zm+pan; const float C_=.80,S_=.60; vec2 q=vec2(s.x,s.y/C_); for(int i=0;i<5;i++) q.y=(s.y+hf(q)*S_)/C_;
 vec2 u=(q+vec2(10.,8.)+1100.)/2200.; vec3 c=texture(hub,vec2(u.x,u.y),-.4).rgb; vec3 pv=texture(vel,q/2600.+.5,-.5).rgb; c*=mix(vec3(1.),pv/vec3(.86,.79,.66),.55); float gr=fbm(q*.35)*.6+vnoise(q*1.1)*.4; c*=.90+.20*gr;
 float e=1.5; vec2 g=vec2(hf(q+vec2(e,0))-hf(q-vec2(e,0)),hf(q+vec2(0,e))-hf(q-vec2(0,e)))/(2.*e); float mg=fbm(q*.10+3.)*1.; g+=(vec2(fbm(q*.14+vec2(.35,0)),fbm(q*.14+vec2(0,.35)))-fbm(q*.14))*.55; vec3 n=normalize(vec3(-g,1.)); vec3 L=normalize(vec3(-.62,-.58,.62)); float k=max(dot(n,L),0.)/L.z; float r=length(q),a=atan(q.y,q.x);
 float sh=.30+.72*k; sh*=1.-.38*press*exp(-r/70.); vec3 col=c*sh*vec3(1.05,.95,.80); float sp=pow(max(dot(n,normalize(L+vec3(0,0,1.))),0.),40.); col+=vec3(1.,.85,.6)*sp*.10;
 if(hair>0.){ float t=0.; for(int j=0;j<13;j++){ float A=float(j)*.4833+.3*sin(float(j)*5.); float da=mod(a-A+3.14159,6.28318)-3.14159; if(cos(da)<0.) continue; float x=r*cos(da),y=r*sin(da)-(vnoise(vec2(x*.045,float(j)*7.))-.5)*22.*smoothstep(0.,50.,x); float LL=hair*(70.+110.*hash11(float(j)+3.)); if(x<LL) t=max(t,smoothstep(2.4,.6,abs(y)/(.45+1.4*(1.-x/LL)))); }
  for(int j=0;j<3;j++){ float rr=38.+34.*float(j)+(vnoise(vec2(a*2.6,float(j)*9.))-.5)*26.; float m=step(.46,vnoise(vec2(a*2.2+3.*float(j),4.))); t=max(t,m*smoothstep(1.9,.4,abs(r-rr))*smoothstep(.25,.9,hair)); } col=mix(col,vec3(.90,.82,.66)*sh*.98,t*.85); col*=1.-.35*smoothstep(0.,1.,t)*step(t,.6); }
 float d=open_(q); vec3 I=iris(a,r);
 if(d<200.){ float m=vnoise(q*.4); float band=smoothstep(9.+8.*m,1.,d)*step(0.,d)*step(.5,max(hr,rip*50.)); col=mix(col,vec3(.95,.88,.73)*(.72+.5*vnoise(q*vec2(.7,.2)*1.3))*sh,band); float dn=max(-d,0.); vec3 in_=mix(vec3(.30,.20,.13)*(.4+.9*vnoise(vec2(a*14.,1.))),vec3(.018,.010,.014),smoothstep(0.,7.,dn)); 
  vec3 ly=mix(I*1.35,vec3(1.35,1.28,1.5),smoothstep(2.,26.,dn)); in_=mix(in_,ly,clamp(li*1.4,0.,1.)); col=mix(col,in_,smoothstep(.8,-.8,d)); }
 col+=I*li*(exp(-max(d,0.)/22.)*.9+exp(-max(d,0.)/150.)*.35)*(.4+c)*step(0.,d)*(1.-.0); col+=I*li*rip*.30*exp(-r/700.); col*=1.-dk; return vec4(col,1.); }
'''
def prep(root):
    o=os.path.join(root,'assets/cut/s09/needle.png')
    if os.path.exists(o): return
    im=cv2.imread(os.path.join(root,'assets/cut/fool/compass/legA.png'),-1)[1300:2583,0:760]; k=3; a=im[...,3].astype(np.float32)/255; a=cv2.GaussianBlur(cv2.erode(a,np.ones((5,5))),(0,0),1.2); rgb=im[...,:3].astype(np.float32); w=(a>.6).astype(np.float32); f=cv2.GaussianBlur(rgb*w[...,None],(0,0),4)/np.maximum(cv2.GaussianBlur(w,(0,0),4),1e-3)[...,None]; rgb=np.where(w[...,None]>0,rgb,f)
    I=cv2.resize(rgb,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); I=I+(I-cv2.GaussianBlur(I,(0,0),4))*1.3; H,Wd=I.shape[:2]; R=np.random.default_rng(1); n=cv2.GaussianBlur(R.normal(size=(H,Wd)).astype(np.float32),(0,0),.8); M=cv2.getRotationMatrix2D((Wd/2,H/2),0,1); st=cv2.filter2D(R.normal(size=(H,Wd)).astype(np.float32),-1,cv2.warpAffine(np.eye(25,dtype=np.float32)*0+np.pad(np.ones((25,1),np.float32),((0,0),(12,12))),cv2.getRotationMatrix2D((12,12),-17,1),(25,25))/25.); I=I*(1+n[...,None]*.10+st[...,None]*.38); A2=cv2.resize(a,(Wd,H),interpolation=cv2.INTER_CUBIC); A2=np.clip((cv2.GaussianBlur(A2,(0,0),2.5)-.5)*3+.5,0,1); yy,xx=np.mgrid[0:H,0:Wd].astype(np.float32); p0=np.array([153.,3452.]); p1=np.array([26.,3829.]); L=np.hypot(*(p1-p0)); d=(p1-p0)/L; u=(xx-p0[0])*d[0]+(yy-p0[1])*d[1]; v=-(xx-p0[0])*d[1]+(yy-p0[1])*d[0]; t=np.clip(u/L,0,1); hw=27*(1-t**1.3)+1.; cone=np.clip(hw-np.abs(v)+.5,0,1)*(u<L); A2=np.where(yy>3466,cone,A2); q=v/np.maximum(hw,1); sh=np.interp(q,[-1,-.5,-.15,.1,.5,1],[.35,.8,1.9,1.15,.6,.25]); I=np.where((yy>3466)[...,None],np.array([48,112,176.])*sh[...,None]*(1+st[...,None]*.5+n[...,None]*.08),I); cv2.imwrite(o,np.dstack([I.clip(0,255),A2*255]).astype(np.uint8))
    s=cv2.resize(A2,None,fx=1/6,fy=1/6,interpolation=cv2.INTER_AREA); s=np.pad(s,40); out=np.zeros_like(s); h=s.shape[0]
    for i,b in enumerate((1.2,3,6,10,15)): q=cv2.GaussianBlur(s,(0,0),b); y=np.arange(h)[:,None]; c=h-40-(i)*h*.22; m=np.clip(1-np.abs(y-c)/(h*.22),0,1); m=np.where((i==0)&(y>c),1,m); m=np.where((i==4)&(y<c),1,m); out+=q*m
    cv2.imwrite(o.replace('needle','needle_sh'),np.dstack([np.zeros((*s.shape,3)),out.clip(0,1)*255]).astype(np.uint8))
