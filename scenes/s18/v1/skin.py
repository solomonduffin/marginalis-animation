"""the vellum of s17 inside the whole page of kit/page.py, with a hole that can be pulled shut. Page units outside, s17 units (w) inside."""
import numpy as np
SKIN='''
uniform vec2 cam,H,WH; uniform float zoom,F,U,YA,YB; uniform float XL[64],XR[64],XC[64]; uniform sampler2D plate,sdf,sheet,fig; uniform int hasf;
uniform vec4 pool,glow; uniform vec3 dark,warm; uniform float relief,far,gy,shk,night,tn,eg;
vec2 PU0(vec2 w){ return vec2((w.x+1500.)/2500.,(w.y+760.)/1520.); }
vec2 PU(vec2 w){ vec2 u=PU0(w); return 1.-abs(1.-mod(u,2.)); }      // beyond its edges the plate goes on mirrored
float N2(vec2 w,float t){ return vnoise(w*.0021+vec2(t*.045,-t*.02)+3.1)*1.0+.45*vnoise(w*.0052+vec2(-t*.06,t*.03)+9.7); }
float FA(vec2 w){ vec2 s=(w*F+H-cam)*zoom/WH; s.y=-s.y; s+=.5; if(s.x<0.||s.y<0.||s.x>1.||s.y>1.) return 0.; return texture(fig,s).a; }
vec3 stars(vec2 q){ vec3 c=vec3(0); for(int i=0;i<2;i++){ float k=i==0?26.:44.; vec2 g=q*k+vec2(T*.10*(i+1),-T*.05); vec2 id=floor(g); vec2 h=hash22(id+7.3*float(i)); vec2 f=fract(g)-.2-.6*h; float b=step(.86,hash12(id+3.)); c+=b*exp(-dot(f,f)*mix(620.,150.,h.y*h.y))*(.5+.5*sin(T*(.6+h.x)+h.y*6.28))*mix(vec3(.55,.62,.85),vec3(.85,.78,.62),h.x)*.42; } return c; }
vec2 shut(vec2 w,out float pk,out float dd,out float cr){ float f=(w.y-YA)/(YB-YA)*63.; pk=0.; dd=1e3; cr=0.; if(f<=0.||f>=63.) return w; int i=int(f); float a=fract(f); float l=mix(XL[i],XL[i+1],a),r=mix(XR[i],XR[i+1],a),c=mix(XC[i],XC[i+1],a); c=mix(c,c+5.*sin(w.y*.11)+3.*sin(w.y*.31+1.),U); float d=w.x-c; dd=d; cr=smoothstep(0.,14.,r-l); float k=exp(-abs(d)/250.)*U; pk=cr*U; w.x+=(d>0.?(r-c):(l-c))*k; return w; }
vec4 image(vec2 p){
 vec2 q=vec2(p.x,-p.y)*WH.y*.5; vec2 g=cam+q/zoom; vec2 w=(g-H)/F; float zw=zoom*F; vec3 base=vec3(.914,.867,.753);
 vec2 su=(g-vec2(-1650.,-1080.))/vec2(3300.,2320.); vec4 sh=(su.x<0.||su.y<0.||su.x>1.||su.y>1.)?vec4(0):texture(sheet,su); vec3 sc=sh.rgb/max(sh.a,.02);
 float pk,dd,cr; vec2 v=shut(w,pk,dd,cr); vec2 u=PU(v); vec4 pl=textureGrad(plate,u,dFdx(v)/vec2(2500.,1520.)*.76,dFdy(v)/vec2(2500.,1520.)*.76); vec3 c=pl.rgb/max(pl.a,.02); vec2 ldir=vec2(-.62,-.78);
 vec2 e=ldir*1.15; float em=dot(texture(plate,u+e/vec2(2500.,1520.)).rgb-texture(plate,u-e/vec2(2500.,1520.)).rgb,vec3(.333)); c*=1.+em*relief; c=mix(c,base,far);
 float bt=exp(-abs(dd)/62.)*pk; c*=1.+bt*(.10*sin(v.y*.21+2.*sin(v.y*.045))+.05*sin(v.y*.47+dd*.02)); c*=1.-.55*pk*exp(-dd*dd/60.); c*=1.-.16*pk*exp(-abs(dd)/30.);
 vec3 tone=textureLod(sheet,su,5.).rgb/max(textureLod(sheet,su,5.).a,.05)/vec3(.905,.858,.742); c*=mix(vec3(1.),clamp(tone,0.,1.15),tn);
 vec2 u0=PU0(v); vec2 pe=min(u0,1.-u0); float M=smoothstep(.0,.13,pe.x)*smoothstep(.0,.16,u0.y); c=mix(mix(c,sc,step(.5,sh.a)),c,mix(1.,M,tn));
 vec2 d=vec2(26.,0.); vec2 gr=vec2(N2(w+d,T+29.)-N2(w-d,T+29.),N2(w+d.yx,T+29.)-N2(w-d.yx,T+29.)); float rk=dot(gr,ldir)*2.1; float edge=length(vec2(w.x,w.y*.72)); rk+=.10*dot(normalize(vec2(w.x,w.y*.8)+1e-3),ldir)*smoothstep(330.,120.,edge)*(1.-U); c*=1.+(rk>0.?.34:.60)*rk*(1.-far)*mix(.45,1.,night);
 vec2 pq=(w-pool.xy)/pool.zw; float fall=exp(-dot(pq,pq)); vec3 li=mix(dark,warm,fall); li+=glow.w*exp(-pow(length((w-glow.xy)/vec2(glow.z,glow.z*.72)),2.))*vec3(.30,.20,.09); c*=mix(vec3(1.),li,night);
 if(hasf>0){ float s=0.; float j=hash12(gl_FragCoord.xy)*6.283; for(int i=0;i<14;i++){ float r=sqrt((float(i)+.5)/14.)*17.; float a=float(i)*2.39996+j; s+=FA(w-vec2(13.,9.)+vec2(cos(a),sin(a))*r); } s/=14.;
  float y=w.y-gy; float G=0.; if(y>-6.){ float yy=max(y,0.); float bl=3.+yy*.16; for(int i=0;i<18;i++){ float r=sqrt((float(i)+.5)/18.)*bl; float a=float(i)*2.39996+j; vec2 o=vec2(cos(a),sin(a))*r; G+=FA(vec2(w.x-yy*1.05+o.x,gy-8.-yy*1.75+o.y)); } G/=18.; G*=exp(-yy/210.)*smoothstep(-6.,4.,y); }
  float k=max(s*.36,G*.62)*shk; c*=1.-k*vec3(.78,.88,.95); }
 float sd=(texture(sdf,u).r-.5)*320.; float h0=1.-smoothstep(-.8,.8,sd*zw); float ho=max(1.-pl.a,h0*smoothstep(-3.,-9.,sd)); if(u0.x<0.||u0.x>1.||u0.y<0.||u0.y>1.) ho=0.;
 vec3 vo=vec3(.030,.026,.028); float in_=smoothstep(0.,-120.,sd); vo+=(stars(w*.0031)*smoothstep(-8.,-60.,sd)+vec3(.020,.022,.034)*in_)*(1.-U); float lip=smoothstep(-16.,0.,sd)*step(sd,2.); vo+=lip*vec3(.10,.075,.05)*max(0.,dot(normalize(w+1e-3),ldir)+.35);
 c=mix(c,vo,ho); return vec4(c,mix(1.,sh.a,eg)); }
'''
class Closing:
    """the shape of s17's hole, row by row, and where a point of the skin goes when it is pulled shut"""
    def __init__(s,con):
        s.ya,s.yb=float(con[:,1].min())-4,float(con[:,1].max())+4; y=np.linspace(s.ya,s.yb,64); d=(s.yb-s.ya)/63
        a=[con[np.abs(con[:,1]-v)<d*1.1][:,0] for v in y]; xl=np.array([q.min() if len(q) else np.nan for q in a]); xr=np.array([q.max() if len(q) else np.nan for q in a]); ok=~np.isnan(xl); xl=np.interp(y,y[ok],xl[ok]); xr=np.interp(y,y[ok],xr[ok]); xc=(xl+xr)/2; xc=np.convolve(np.pad(xc,6,'edge'),np.ones(13)/13,'valid'); xl[0]=xr[0]=xc[0]; xl[-1]=xr[-1]=xc[-1]; xl=np.minimum(xl,xc); xr=np.maximum(xr,xc)
        s.y=y; s.xl,s.xr,s.xc=(tuple(map(float,q)) for q in(xl,xr,xc))
    def fwd(s,q,u):
        x,y=q; 
        if u<=0: return float(x),float(y)
        l,r,c=(float(np.interp(y,s.y,v)) for v in(s.xl,s.xr,s.xc)); 
        if y<s.y[0] or y>s.y[-1]: return float(x),float(y)
        E=(r-c) if x>c else (l-c); d=x-c
        for _ in range(24): d=d+.5*((x-c)-E*u*np.exp(-abs(d)/250.)-d)
        return float(c+d),float(y)
