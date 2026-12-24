"""s17 set: the blank skin with its hole, light raking over it, and whatever stands on it throwing a shadow.
 W=World(S); W.page(t, light=..., fig=group or None) after S.camera(...). World units: hole centre (0,0), the Fool sits on the ruled line GY.
 s18 may import this to start from exactly the same picture:  import sys; sys.path.insert(0,'scenes/s17'); from world import *"""
import math
import numpy as np
from kit.motion import *
from kit.motion import clamp, smooth
P='assets/plates/s17/'; GY=212.; Z0=14/168.7          # zoom at which the hole is a dot of radius 14
SRC='''
uniform vec2 cam; uniform float zoom, morph, far, tex_; uniform sampler2D plate, sdf, skin, fig; uniform int hasf;
uniform vec4 pool; uniform vec3 dark, warm; uniform float relief, breathe, gy, shk, night; uniform vec4 glow; uniform vec2 ldir; uniform float soft; uniform vec2 soff; uniform sampler2D pap; uniform float papw, veins;
// the veins and stains of the parchment (the house's paper tile), fixed to the page. Layer 0 is what scene 16 shows in its last frame; denser copies take over as we come nearer
float veined(vec2 w){ float L=log(zoom*168.7/14.)/log(3.2), s=0., n=0.; for(int i=0;i<4;i++){ float k=max(0.,1.-abs(L-float(i))); k=k*k*(3.-2.*k); vec2 x=w*(14./168.7)*pow(3.2,float(i))/papw+vec2(.37,.61)*float(i); if(i==1) x=vec2(x.y,-x.x); if(i==3) x=vec2(-x.y,x.x); s+=k*(texture(pap,x).r*2.-1.); n+=k*k; } return s/sqrt(max(n,.25)); }
vec3 graded(vec3 c,float k){ c=mix(c,.8+(1.-exp(-(c-.8)*3.))*.2,step(vec3(.8),c))*k; return mix(c,.8-log(max(1.-(c-.8)/.2,.004))/3.,step(vec3(.8),c)); }          // multiplies the finished colour, as the grade does with its own paper
vec2 PU(vec2 w){ return vec2((w.x+1500.)/2500.,(w.y+760.)/1520.); }
float H(vec2 w,float t){ return vnoise(w*.0021+vec2(t*.045,-t*.02)+3.1)*1.0+.45*vnoise(w*.0052+vec2(-t*.06,t*.03)+9.7); }
float FA(vec2 w,float l){ vec2 s=(w-cam)*zoom/vec2(1920.,1080.); s.y=-s.y; s+=.5; if(s.x<0.||s.y<0.||s.x>1.||s.y>1.) return 0.; return texture(fig,s).a; }
vec3 stars(vec2 q){ vec3 c=vec3(0); for(int i=0;i<2;i++){ float k=i==0?26.:44.; vec2 g=q*k+vec2(T*.10*(i+1),-T*.05); vec2 id=floor(g); vec2 h=hash22(id+7.3*float(i)); vec2 f=fract(g)-.2-.6*h; float b=step(.86,hash12(id+3.)); c+=b*exp(-dot(f,f)*mix(620.,150.,h.y*h.y))*(.5+.5*sin(T*(.6+h.x)+h.y*6.28))*mix(vec3(.55,.62,.85),vec3(.85,.78,.62),h.x)*.42; } return c; }
// the pores without a repeat: two shifted copies, chosen by a slow noise
float pores(vec2 x){ float k=vnoise(x*1.7+5.3)*7.; float i=floor(k), f=smoothstep(.15,.85,fract(k)); vec2 a=sin(vec2(3.1,7.3)*i+i*i)*3., b=sin(vec2(3.1,7.3)*(i+1.)+(i+1.)*(i+1.))*3.; return clamp(mix(texture(skin,abs(fract((x+a)*.5)*2.-1.)).r,texture(skin,abs(fract((x.yx+b)*.5)*2.-1.)).r,f)*2.-1.,-.13,.13)*1.5; }
vec4 image(vec2 p){
 vec2 q=vec2(p.x,-p.y)*540.; vec2 w=cam+q/zoom; vec2 u=PU(w); vec3 base=vec3(.914,.867,.753);
 // far away the skin has no scale: three octaves of the same pores fade through one another
 vec3 c=base; if(far>0.){ float L=log2(zoom)+8.; float f=fract(L); float n0=floor(L); float a=0., st=0.; for(int i=0;i<3;i++){ float x=float(i)+f; float k=sin(3.14159*x/3.); k*=k; float id=n0-float(i); vec2 o=hash22(vec2(id,id*1.7))*9.; float th=id*1.1; mat2 rt=mat2(cos(th),sin(th),-sin(th),cos(th)); vec2 v2=rt*q; a+=k*(pores(v2/(760.*exp2(x))+o)*.9+pores(v2.yx/(330.*exp2(x))+o+3.7)*.22); st+=k*(fbm(v2/(250.*exp2(x))+o)-.5); }
  c=base*(1.+a*.40*tex_)*(1.+st*vec3(.20,.27,.40)*tex_); }
 vec4 pl=texture(plate,clamp(u,0.,1.),-.4); vec3 near=pl.rgb/max(pl.a,.02);
 vec2 e=ldir*1.15; float em=dot(texture(plate,u+e/vec2(2500.,1520.)).rgb-texture(plate,u-e/vec2(2500.,1520.)).rgb,vec3(.333)); near*=1.+em*relief;
 c=mix(near,c,far);
 // light: the sheet is not flat, and it breathes a little when the wind comes through
 vec2 d=vec2(26.,0.); vec2 g=vec2(H(w+d,T*breathe)-H(w-d,T*breathe),H(w+d.yx,T*breathe)-H(w-d.yx,T*breathe)); float rk=dot(g,ldir)*2.1; float edge=length(vec2(w.x,w.y*.72)); rk+=.10*dot(normalize(vec2(w.x,w.y*.8)+1e-3),ldir)*smoothstep(330.,120.,edge)*(1.-far);
 float o=(1.-far)*tex_; c*=1.+(rk>0.?.34:.60)*rk*o;
 vec2 pq=(w-pool.xy)/pool.zw; float fall=exp(-dot(pq,pq)); vec3 li=mix(dark,warm,fall); li+=glow.w*exp(-pow(length((w-glow.xy)/vec2(glow.z,glow.z*.72)),2.))*vec3(.30,.20,.09); c*=mix(vec3(1.182,1.078,1.004),li,night);   // the first factor makes the finished, graded frame exactly #E9DDC0
 // shadows: a soft one on the skin right behind the paper, a long one on the ground
 if(hasf>0){ float s=0.; float j=hash12(gl_FragCoord.xy)*6.283; for(int i=0;i<14;i++){ float r=sqrt((float(i)+.5)/14.)*soft; float a=float(i)*2.39996+j; s+=FA(w-soff+vec2(cos(a),sin(a))*r,0.); } s/=14.;
  float y=w.y-gy; float g=0.; if(y>-6.){ float yy=max(y,0.); float bl=3.+yy*.16; for(int i=0;i<18;i++){ float r=sqrt((float(i)+.5)/18.)*bl; float a=float(i)*2.39996+j; vec2 v=vec2(cos(a),sin(a))*r; g+=FA(vec2(w.x-yy*1.05+v.x,gy-8.-yy*1.75+v.y),0.); } g/=18.; g*=exp(-yy/210.)*smoothstep(-6.,4.,y); }
  float k=max(s*.36,g*.62)*shk; c*=1.-k*vec3(.78,.88,.95); }
 // the hole
 float sd=(texture(sdf,u).r-.5)*320.; float ci=length(w)-168.7; float D=mix(ci,sd,morph)*zoom; float ho=1.-smoothstep(-.8,.8,D); if(far<1.){ float ap=1.-pl.a; ho=mix(max(ap,ho*smoothstep(-3.,-9.,sd)),ho,far); }
 vec3 vo=vec3(.030,.026,.028); if(far<1.){ float in_=smoothstep(0.,-120.,sd); vo+=(1.-far)*(stars(w*.0031)*smoothstep(-8.,-60.,sd)*night+vec3(.020,.022,.034)*in_*night); }
 float lip=(1.-far)*smoothstep(-16.,0.,sd)*step(sd,2.); vo+=lip*vec3(.10,.075,.05)*max(0.,dot(normalize(w+1e-3),ldir)+.35);
 if(veins>0.) c=graded(c,(1.+veins*far*veined(w))*mix(1.,.994,far));
 c=mix(c,vo,ho); return vec4(c,1.); }
'''
class World:
    def __init__(s,S):
        s.S=S; s.plate=S.tex(P+'vellum.png'); s.sdf=S.tex(P+'sdf.png'); s.skin=S.tex(P+'skin.png'); s.con=np.load(P+'hole_contour.npy'); c=s.con; d=np.hypot(*np.diff(np.vstack([c,c[:1]]),axis=0).T); s.L=np.r_[0,np.cumsum(d)]
        a=np.zeros((8,16,4),np.uint8); x=np.abs(np.arange(16)-7.5)/7.5; a[...,:3]=255; a[...,3]=(np.clip((1.-x)*2.2,0,1)*255); s.hairtex=S.tex(a,'s17hair')
        r=np.random.default_rng(12); s.f=[dict(u=r.random(),l=r.uniform(7,26)*(1.9 if r.random()<.13 else 1),w=r.uniform(.45,1.25),b=r.normal()*.8,p=r.random()*9,c=r.normal()*1.6,k=r.uniform(.6,1.2),g=r.uniform(-1,1)) for _ in range(150)]
        for i in range(0,150,3):                                  # hairs come away in tufts
            for j in(1,2): s.f[i+j]['u']=s.f[i]['u']+r.normal()*.006; s.f[i+j]['b']=s.f[i]['b']+r.normal()*.35
        s.m=r.random((60,5))
    def at(s,u):
        c=s.con; i=int((u%1)*len(c)); j=(i+14)%len(c); k=(i-14)%len(c); t=c[j]-c[k]; t=t/max(1e-6,np.hypot(*t)); n=np.array([t[1],-t[0]]); n=n if (n@c[i])>0 else -n; return c[i],t,n       # n points away from the hole, into the skin
    def page(s,t,fig=None,pool=(-250,-60,1150,820),dark=(.50,.37,.255),warm=(1.06,1.0,.90),relief=.9,night=1.,breathe=1.,glow=(0,0,1,0),shk=1.,tex=1.,ldir=(-.62,-.78),gy=GY,soft=17.,soff=(13.,9.),veins=0.):
        S=s.S; cx,cy,_,zm,_=S.cam; far=1-smooth((zm-.50)/.62); mo=smooth((math.log(zm)-math.log(Z0*1.25))/(math.log(.55)-math.log(Z0*1.25)))
        u=dict(cam=(cx,cy),zoom=zm,far=far,morph=mo,tex_=tex,plate=s.plate,sdf=s.sdf,skin=s.skin,hasf=0,pool=tuple(map(float,pool)),dark=tuple(dark),warm=tuple(warm),relief=relief,breathe=breathe,gy=gy,shk=shk,night=night,glow=tuple(map(float,glow)),ldir=ldir,soft=float(soft),soff=tuple(map(float,soff)))
        if veins>0 and S._pap is not None: u.update(veins=float(veins),pap=S._pap,papw=float(S._papw*.6))
        else: u['veins']=0.
        if fig is not None: u['fig']=fig['tex'] if isinstance(fig,dict) else fig; u['hasf']=1
        S.shader(SRC,u)
    def ribbon(s,rows,tint,opacity=1.,z=0):
        """rows: list of (points Nx2, widths N)"""
        G=[];U=[]
        for q,w in rows:
            T=np.gradient(q,axis=0); T/=np.maximum(np.hypot(*T.T),1e-6)[:,None]; n=np.stack([-T[:,1],T[:,0]],1); a=q-n*w[:,None]; b=q+n*w[:,None]; g=np.stack([a,b],1); v=np.linspace(.1,.9,len(q)); uu=np.stack([np.stack([v*0,v],1),np.stack([v*0+1,v],1)],1); G+=[np.repeat(q[:1],2,0)[None],g,np.repeat(q[-1:],2,0)[None]]; U+=[uu[:1],uu,uu[-1:]]
        if G: s.S.mesh(s.hairtex,np.concatenate(G),uv=np.concatenate(U),tint=tint,opacity=opacity,z=z)
    def fibres(s,t,wind=1.,op=1.):
        """torn collagen hairs at the edge; the draught draws them into the hole and lets them go again"""
        A=[];B=[]
        for f in s.f:
            c,tn,n=s.at(f['u']); g=wind*(.55+.45*math.sin(t*1.25+c[0]*.013)+.35*noise1(t*1.9+f['p'],f['p'])); fl=wind*.16*math.sin(t*(7.+3*f['k'])+f['p']*3)
            a=f['b']*(1-.35*wind)+fl; d=-n*math.cos(a)+tn*math.sin(a); d=d+np.array([.35,-.12])*g; d/=np.hypot(*d); e=np.array([-d[1],d[0]]); v=np.linspace(0,1,9)[:,None]; bend=f['c']*.35+fl*1.6; q=c+n*2+d*f['l']*v+e*f['l']*(bend*v*v+f['g']*.22*np.sin(v*5.)); w=f['w']*np.linspace(1.,.25,9); (A if (f['p']*7)%1<.6 else B).append((q,w))
        s.ribbon([(q+np.array([2.4,3.2]),w*1.2) for q,w in A+B if 1],(.08,.05,.04),.22*op); s.ribbon(A,(.80,.71,.54),.95*op); s.ribbon(B,(.60,.49,.35),.9*op)
    def dust(s,t,k=1.):
        """pigment dust and skin flakes travelling into the dark; smooth, because the wind is not of the page"""
        m=s.m; u=(m[:,0]+t*(.030+.035*m[:,1]))%1; x0=-1250+m[:,2]*900; y0=-480+m[:,3]*840; e=u**1.7; x=x0*(1-e); y=y0*(1-e)+np.sin(t*.9+m[:,4]*6.28)*16*(1-e)+np.sin(u*9+m[:,1]*6)*24*(1-e); a=np.clip(u*6,0,1)*np.clip((1-u)*7,0,1)*(.30+.45*m[:,4])*k; C=np.stack([a*0+.36,a*0+.27,a*0+.19,a],1); s.S.points(np.stack([x,y],1),2.2+3.6*m[:,1]**2,C)

MASK='uniform vec2 cam; uniform float zoom; uniform sampler2D plate,sdf; uniform float mode; vec4 image(vec2 p){ vec2 q=vec2(p.x,-p.y)*540.; vec2 w=cam+q/zoom; vec2 u=vec2((w.x+1500.)/2500.,(w.y+760.)/1520.); float sd=(texture(sdf,u).r-.5)*320.; float h=(1.-texture(plate,u).a)*smoothstep(2.,-2.,sd-3.); if(mode<-.5) return vec4(1.,1.,1.,1.-h); if(mode<.5) return vec4(1.,1.,1.,h); float k=(mode>2.9?smoothstep(-6.,-52.,sd):smoothstep(-12.,-112.,sd)*.97)*step(sd,6.); return vec4(.026,.023,.027,k*(mode<1.5||mode>2.9?1.:mode-1.5)); }'
def hole_layer(S,W,mode): cx,cy,_,zm,_=S.cam; S.shader(MASK,dict(cam=(cx,cy),zoom=zm,plate=W.plate,sdf=W.sdf,mode=float(mode)))      # -1 = mask of the skin, 0 = mask of the opening, 1 = the dark swallowing what is deep inside, 1.5..2.5 the same, weaker, 3 = the dark for limbs: black 52 units in
