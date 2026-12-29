"""A small real 3D world inside the paper engine: a painted ground with hills, seen in true perspective, and paper cards that stand on it. The camera can fly, turn and bank.
Units: 1 = the height of a man. X right, Y up, Z forward; heading 0 looks along +Z. Along the flight everything is placed by s (way along the line) and u (sideways, right is +).
Order without a depth buffer: ground rows and cards are drawn together from far to near, in slices of view depth."""
import numpy as np, moderngl, math
FOC=1150.      # focal length in 1080p pixels: 80 degrees wide
GV='''#version 430
in vec3 pos; in vec2 su; uniform mat4 VP; uniform vec3 C; out vec3 P; out vec2 q; void main(){ P=pos; q=su; gl_Position=VP*vec4(pos-C,1.); }'''
SKYF='''
uniform sampler2D skyt,fart; uniform vec4 look; uniform vec3 skyc; uniform float skyb; uniform float skyg; uniform float T;
vec2 yp(vec3 d){ return vec2(atan(d.x,d.z),atan(d.y,length(d.xz))); }
float mir(float x){ x=mod(x,2.); return x>1.?2.-x:x; }
vec3 skyat(vec3 d,float l){ vec2 a=yp(d); float b=pow(clamp(a.y,0.,1.4)/.80,.85); vec3 c=textureLod(skyt,vec2(.25+.47*mir(a.x/2.6+.60),mix(.385,.02,clamp(b,0.,1.))),l).rgb; c=(c-.17)*1.25+.045; c=max(c,vec3(.012,.008,.012)); { float q=dot(c,vec3(.3,.6,.1)); c=mix(c,vec3(q)*vec3(1.35,.80,.52),smoothstep(.16,.42,q)*.75)*(1.-.52*smoothstep(.10,.45,q)); } float g=exp(-abs(a.y)*7.); float L=dot(c,vec3(.3,.6,.1)); return max(mix(c,vec3(L+.03)*vec3(.80,1.04,1.50),skyb),0.)*skyc+vec3(.26,.062,.012)*g*(.55+.45*sin(a.x*3.+1.))*skyg; }
'''
GF='''#version 430
//LIB
in vec3 P; in vec2 q; out vec4 o; uniform sampler2DArray G; uniform vec3 C; uniform float B[8]; uniform vec3 stat; uniform float statk; uniform float fogd; uniform vec4 hole; uniform float wide,mayk,wade,road; uniform vec3 boat; uniform sampler2D mayt;
//SKY
vec3 tx(int i,vec2 u){ u=u; vec2 m=abs(mod(u,2.)-1.); vec2 dx=dFdx(u),dy=dFdy(u); return textureGrad(G,vec3(m,float(i)),dx*1.0,dy*1.0).rgb; }
void main(){ float d=length(P-C); float s=q.x,u=q.y; vec2 w=vec2(u,s);
 float n=fbm(vec2(u,s)*.55), n2=fbm(vec2(u,s)*2.3+7.);
 // which place: torn paper edges between the paintings
 float jag=((n-.5)*7.+(n2-.5)*1.6)*(1.-.45*wide); int k=0; for(int i=1;i<6;i++){ float jq=mix(i>=4?.38:i==3?.7:1.,1.,wide); float a=(s-B[i])/jq+jag; if(a>0.) k=i; else break; }
 vec3 c; float em=0.; vec3 lit=vec3(1.);
 if(k==0){ c=tx(5,w*vec2(.16,.085)); c*=1.5; em=smoothstep(.60,.80,n); }
 else if(k==1){ float bank=mix(abs(u-1.2*sin(s*.21))-3.4,abs(s-mix(B[1],B[2],.42)-1.0*sin(u*.16))-1.5-.02*u,wide)+(n-.5)*1.2; vec3 V=normalize(P-C); vec3 W=tx(0,w*vec2(.09,.05)+vec2(sin(s*2.+T*4.)*.006,-T*.04)); float rp=vnoise(vec2(u*1.1+s*.2,s*5.-T*3.))*.6+vnoise(vec2(u*2.7,s*12.+T*4.))*.4; vec3 Rf=skyat(normalize(vec3(V.x+(rp-.5)*.12,-V.y+.10*rp,V.z)),2.); vec2 mu=vec2(atan(V.x,V.z)/1.9+.5+(rp-.5)*.035,1.-clamp((-V.y+.10*rp-.02)*1.75,0.,.99)); vec3 May=textureLod(mayt,vec2(mir(mu.x*1.3),mu.y),1.).rgb; float far_=smoothstep(.30,.06,-V.y); Rf=mix(Rf,May*May*vec3(1.35,1.45,1.55),mayk*(.25+.75*far_)); float fr=mix(pow(1.-clamp(-V.y,0.,1.),2.5),.92*far_+.10,mayk*.75); float wy=s*2.6+.5*sin(u*1.7+T*2.)+.9*vnoise(vec2(u*1.3,s*.6-T))-T*1.6; float dl=smoothstep(.16+fwidth(wy),.02,abs(fract(wy)-.5))*smoothstep(.38,.62,vnoise(vec2(u*1.9+floor(wy)*7.,floor(wy)*3.1)))*(1.-smoothstep(.25,.9,fwidth(wy))); vec3 wt=mix(vec3(.050,.125,.135),W*vec3(.30,.44,.46),.55)*(.60+.6*smoothstep(.35,.75,rp))+vec3(.34,.44,.40)*dl*.55+Rf*fr*1.0+vec3(.95,.85,.62)*smoothstep(.66,.80,rp)*.30+vec3(1.4,.42,.08)*smoothstep(.70,.82,rp)*smoothstep(1.2,3.2,abs(u-1.2*sin(s*.21)))*.55; { float Lw=dot(wt,vec3(.3,.6,.1)); if(Lw>.16) wt*=(.16+.20*(1.-exp(-(Lw-.16)/.20)))/Lw; } vec3 gr=tx(4,w*vec2(.17,.09))*vec3(.92,.95,.80); { vec2 e=P.xz-stat.xz; float r=length(e*vec2(.8,1.15)); float ph=r*7.-T*13.; float w1=wade*(1.-wide)*exp(-r*.75)*smoothstep(.2,.6,r)*smoothstep(.35,.95,sin(ph+2.*vnoise(e*3.))); wt+=vec3(1.15,.95,.62)*w1*.9; wt=mix(wt,vec3(.55,.36,.12)*(.6+.6*rp),wade*(1.-wide)*.55*exp(-abs(dot(e,normalize(vec2(-V.z,V.x)+1e-4)))*1.3)*smoothstep(-9.,-.5,dot(e,normalize(V.xz)))*step(dot(e,normalize(V.xz)),.3)); e=P.xz-boat.xy; r=length(e*vec2(.55,1.3)); wt+=vec3(.85,.90,.80)*boat.z*(1.-wide)*exp(-r*.8)*smoothstep(.4,.9,sin(r*6.-T*12.+3.*vnoise(e*2.)))*.6; } wt+=vec3(.9,.95,.85)*smoothstep(.13,.0,abs(bank+.16+.05*sin(s*3.+T*3.)))*.28*(1.-wide); c=mix(wt,gr,smoothstep(-.05,.10,bank)); c*=1.-.7*exp(-pow((bank-.03)/.10,2.)); if(bank<.0) c/=vec3(.74,.50,.40)*1.15; em=smoothstep(.62,.8,n)*smoothstep(.6,1.4,bank); }
 else if(k==2){ c=tx(1,w*vec2(.15,.075))*vec3(1.15,1.0,.75); float mow=smoothstep(.1,.5,sin(u*1.1+n*3.)); c=mix(c,c*vec3(1.35,1.05,.55),mow*.6); { float q=dot(c,vec3(.3,.6,.1)); c=mix(c,q*vec3(2.3,1.55,.42),.80*wide); } em=smoothstep(.54,.72,n); }
 else if(k==3){ c=tx(2,w*vec2(.13,.07)); { float q=dot(c,vec3(.33)); c=mix(c,vec3(1.02,1.03,1.05)*clamp((q-.42)*2.1+.42,.10,1.15),wide); c*=1.-wide*.38*smoothstep(.50,.62,vnoise(vec2(u*.35-s*.55,s*.12+u*.1)*2.2)); } c=c*vec3(.86,.93,1.05); float rr=length(vec2(u+.9,s-89.))-2.; c=mix(c,c*vec3(.55,.68,.80),smoothstep(.12,-.02,rr)*.75); c+=vec3(.5,.55,.6)*exp(-pow(rr/.05,2.)); /* his circle, scratched into the ice */ }
 else if(k==4){ float f=smoothstep(-.15,.15,sin(u*.42+1.2)+(n-.5)*.9); vec3 a=tx(3,w*vec2(.15,.05))*mix(vec3(1.25),vec3(1.7,1.25,.95),wide), b=tx(4,w*vec2(.17,.09))*1.1; c=mix(a,b,f); em=smoothstep(.62,.8,n)*.8; }
 else { c=tx(5,w*vec2(.12,.075))*1.7; em=smoothstep(.62,.82,n)*.7; }
 vec3 N=normalize(cross(dFdx(P),dFdy(P))); if(N.y<0.) N=-N; float sl=clamp(.62+.75*dot(N,normalize(vec3(-.55,.55,.25))),.12,1.5); if(k==3) sl=mix(1.,sl,.6);
 vec3 amb=k==3?mix(vec3(.42,.50,.70),vec3(.64,.68,.82),wide):vec3(.74,.50,.40); c*=amb*sl;
 // smouldering patches: cracks of ember in the painted ground
 if(k!=3){ float cr=smoothstep(.075,.0,abs(fbm(vec2(u,s)*1.7+3.)-.5)); vec3 hot=vec3(1.5,.42,.07); c=mix(c,c*vec3(.28,.20,.18),em*.85); c+=hot*em*(cr*.85+.10*(.6+.4*sin(T*7.+n*40.))); }
 // the torn, burning edge
 float ed=k>0?(s-B[k])/mix(k>=4?.38:k==3?.7:1.,1.,wide)+jag:9.; ed*=k>=4?.8:1.; if(k>0&&ed<.55){ c=mix(vec3(.86,.72,.52)*(.75+.4*n2),c,smoothstep(.14,.20,ed)); c*=mix(.35,1.,smoothstep(.12,.6,ed)*step(.16,ed)+step(ed,.16)); c+=vec3(2.,.55,.08)*exp(-pow(ed/.05,2.))*.9; }
 if(k<5){ float en=(s-B[k+1])/mix(k+1>=4?.38:k+1==3?.7:1.,1.,wide)+jag; float fw=max(.05,fwidth(s)*1.2); c+=vec3(1.7,.50,.08)*exp(-pow(en/fw,2.))*.8; c*=1.-.45*smoothstep(-.8,0.,en); }
 if(road>0.){ float q=clamp((157.-s)/30.,0.,1.); float cu=-3.3+3.6*sin(q*5.)*q; float rd=exp(-pow((u-cu)/(1.5+2.6*q),2.))*step(s,158.); float fl=vnoise(vec2((u-cu)*2.6,s*.34-T*4.2)); float st=smoothstep(.42,.72,fl); c+=road*rd*(vec3(.95,.27,.035)*(.10+.85*st)+vec3(1.3,.85,.3)*smoothstep(.68,.85,fl)*.7)*(.55+.75*(1.-q)); c=mix(c,(dot(c,vec3(.4))*vec3(.30,.30,.46)+vec3(.006,.007,.018)),road*(1.-rd)*.80); }
 c+=vec3(1.35,.80,.26)*statk*c*2.6/(1.+pow(length(P-stat)/1.5,2.)); c+=vec3(.55,.35,1.3)*hole.w*.9*(c+.03)/(1.+pow(length(P-hole.xyz)/3.5,2.));
 vec3 D=normalize(P-C); vec3 F=skyat(vec3(D.x,max(D.y,.0)+.03,D.z),5.); float f=1.-exp(-pow(d/fogd,1.4)); c=mix(c,F*.85,f); o=vec4(max(c,0.),1.); }'''
CV='''#version 430
in vec2 c; in vec3 ip; in vec3 ir; in vec3 iu; in vec4 iuv; in vec4 icol; in vec4 iex; uniform mat4 VP; uniform vec3 C; uniform float T;
out vec2 uv; out vec2 loc; flat out vec4 col; flat out vec4 ex; out vec3 P; flat out vec4 box;
void main(){ vec2 a=c; vec3 p=ip+ir*(a.x-.5)+iu*a.y; if(iex.y>.5&&iex.y<1.5){ float sw=a.y*a.y*.12; p+=ir*sw*sin(T*9.+iex.z*40.+a.y*4.)+iu*a.y*.10*sin(T*13.+iex.z*70.); }
 P=p; loc=a; uv=vec2(mix(iuv.x,iuv.z,a.x),mix(iuv.w,iuv.y,a.y)); col=icol; ex=iex; box=iuv; gl_Position=VP*vec4(p-C,1.); }'''
CF='''#version 430
//LIB
in vec2 uv; in vec2 loc; flat in vec4 col; flat in vec4 ex; in vec3 P; flat in vec4 box; out vec4 o; uniform sampler2DArray A; uniform vec3 C; uniform vec3 stat; uniform float statk; uniform float fogd; uniform vec4 hole; uniform vec3 amb,low; uniform float txl,hotk;
//SKY
void main(){ float d=length(P-C); int m=int(ex.y+.5);      // ex: layer, mode, seed, cold. mode 0 paper, 1 flame, 2 soft light (adds), 3 gold, 4 smoke, 5 spark
 if(m==2||m==5){ vec2 z=(loc-.5)*2.; float r=length(z); float a=exp(-r*r*(m==5?7.:3.6))*smoothstep(1.,.7,r); o=vec4(col.rgb*a*col.a,0.); return; }
 vec4 c=texture(A,vec3(uv,ex.x),-.4); if(c.a<.004) discard; vec3 r=c.rgb/max(c.a,1e-3); float near=smoothstep(.78,1.25,d);
 vec3 D=normalize(P-C); vec3 F=skyat(vec3(D.x,max(D.y,0.)+.03,D.z),4.); float f=1.-exp(-pow(d/fogd,1.4));
 if(m==1){ float fl=.85+.3*sin(T*8.+ex.z*50.); r=(r-.25)*1.25+.22; r=r*vec3(1.05,.86,.72)*col.rgb*(.92+.30*(1.-loc.y))*fl; { float ho=hotk*smoothstep(.95,.05,loc.y)*smoothstep(.18,.55,dot(r,vec3(.4,.5,.1))); r=mix(r,vec3(1.75,1.50,.98)*(.75+.5*dot(r,vec3(.4,.5,.1))),ho*.85); } float k=c.a*col.a*near*smoothstep(0.,.13,loc.y+.05*sin(loc.x*37.+ex.z*20.))*smoothstep(0.,.10,loc.x+loc.y*.4)*smoothstep(0.,.10,1.-loc.x+loc.y*.4); r=mix(r,F*1.2+vec3(.30,.075,.01),f*.75*(1.-.6*hotk)); o=vec4(r*k,k*.92); return; }
 if(m==7){ float g=dot(r,vec3(.35,.5,.15)); r=mix(vec3(.16,.07,.01),vec3(1.42,.96,.27),smoothstep(.04,.80,g*1.5)); r+=vec3(.7,.6,.35)*smoothstep(.40,.75,g); float k=c.a*col.a; o=vec4(r*k,k); return; }
 if(m==3){ float g=dot(r,vec3(.3,.6,.1)); r=(r-.05)*1.12*vec3(1.06,.95,.80)+vec3(.95,.62,.22)*pow(g,3.)*1.1; r*=.95+.05*sin(T*5.); float k=c.a*col.a; r=mix(r,F,f*.25); o=vec4(r*k,k); return; }
 // the pale cut edge ages to brown
 vec2 e=vec2(max(txl*(textureSize(A,0).x>1500?11.:5.),length(vec2(dFdx(uv.x),dFdy(uv.y)))*1.6)); float n=min(min(texture(A,vec3(uv+vec2(e.x,0),ex.x)).a,texture(A,vec3(uv-vec2(e.x,0),ex.x)).a),min(texture(A,vec3(uv+vec2(0,e.y),ex.x)).a,texture(A,vec3(uv-vec2(0,e.y),ex.x)).a)); float lu=dot(r,vec3(.3,.6,.1)); if(m!=6) r*=mix(vec3(1.),vec3(.40,.27,.19),(1.-smoothstep(.05,.95,n))*smoothstep(.30,.55,lu));
 r=mix(vec3(dot(r,vec3(.3,.6,.1))),r,m==4?.42:1.22); r=max((r-.5)*1.12+.46,0.); r*=col.rgb; vec3 lt=amb+low*(1.-loc.y)*(1.-ex.w); 
 lt+=vec3(1.35,.80,.30)*statk*1.25/(1.+pow(length(P-stat)/1.15,2.2)); lt=min(lt,vec3(1.75)); lt+=vec3(.55,.45,1.5)*hole.w*1.3/(1.+pow(length(P-hole.xyz)/3.,2.)); r*=lt;
 if(m==4) f*=.8; r=mix(r,F*.9,f*(m==4?.8:1.)); r*=mix(.52,1.,smoothstep(.8,3.0,d)); float k=c.a*col.a*near; o=vec4(r*k,k); }'''
class World:
    def __init__(w,S,lib,arrays,ground,sky):
        """arrays: list of (n,H,W,4) premultiplied uint8; ground: (n,H,W,4)"""
        w.S=S; g=S._gl; w.g=g; w.tex=[]
        for a in arrays+[ground]:
            n,h,q=a.shape[:3]; t=g.texture_array((q,h,n),4,np.ascontiguousarray(a)); t.build_mipmaps(); t.anisotropy=8.; t.repeat_x=t.repeat_y=False; w.tex.append(t)
        w.sky=sky; mk=lambda v,f:g.program(vertex_shader=v,fragment_shader=f.replace('//LIB',lib.replace('uniform float T;','')).replace('//SKY',SKYF))
        w.pg=mk(GV,GF); w.pc=mk(CV,CF); w.q=g.buffer(np.array([0,0,1,0,0,1,1,1],'f4').tobytes()); w.nc=20000; w.ib=g.buffer(reserve=w.nc*21*4,dynamic=True); w.cb=g.buffer(reserve=16,dynamic=True)
        w.vc=g.vertex_array(w.pc,[(w.q,'2f','c'),(w.ib,'3f 3f 3f 4f 4f 4f/i','ip','ir','iu','iuv','icol','iex')])
        w.NR,w.NC=150,120; w.gb=g.buffer(reserve=w.NR*w.NC*5*4,dynamic=True); j,i=np.meshgrid(np.arange(w.NR-1),np.arange(w.NC-1),indexing='ij'); a=(j*w.NC+i); w.gi=g.buffer(np.stack([a,a+1,a+w.NC,a+1,a+w.NC+1,a+w.NC],-1).reshape(-1).astype('i4').tobytes()); w.vg=g.vertex_array(w.pg,[(w.gb,'3f 2f','pos','su')],w.gi)
        w.zr=np.geomspace(170.,.42,w.NR)
    def look(w,C,yaw,pitch,roll,foc=FOC):
        """camera at C (3), degrees; roll + = the picture turns clockwise"""
        w.C=np.array(C,float); a,b,c=np.radians([yaw,pitch,roll]); f=np.array([math.sin(a)*math.cos(b),math.sin(b),math.cos(a)*math.cos(b)]); r=np.array([math.cos(a),0,-math.sin(a)]); u=np.cross(f,r); w.f0=np.array([math.sin(a),0,math.cos(a)]); w.r0=r
        u=u if u[1]>0 else -u; R=r*math.cos(c)-u*math.sin(c); U=u*math.cos(c)+r*math.sin(c); w.F,w.R,w.U=f,R,U; w.foc=foc; w.roll=roll
        n,fa=.25,400.; P=np.array([[foc/960,0,0,0],[0,foc/540,0,0],[0,0,(fa+n)/(fa-n),-2*fa*n/(fa-n)],[0,0,1,0]]); V=np.eye(4); V[0,:3],V[1,:3],V[2,:3]=R,U,f; w.VP=P@V
    def look_d(w,p): return float((np.array(p)-w.C)@w.F)
    def project(w,p):
        """-> x,y on the 1080p stage (y down), depth"""
        d=np.asarray(p,float)-w.C; z=d@w.F; q=np.maximum(z,1e-3); return d@w.R/q*w.foc,-(d@w.U)/q*w.foc,z
    def frame(w,T,ground,cards,mid=(),un=None):
        """ground(X,Z)->(Y,s,u). cards: dict of arrays pos(n,3) right(n,3) up(n,3) uv(n,4) col(n,4) ex(n,4) arr(n). mid: [(depth, function)] things the paper engine draws in between"""
        g=w.g; S=w.S; Zr=w.zr; half=960/w.foc*1.16+.35*abs(math.sin(math.radians(w.roll))); xs=np.linspace(-1,1,w.NC)*half; Z,Xk=np.meshgrid(Zr,xs,indexing='ij'); X=Xk*(Z+.4); PX=w.C[0]+w.f0[0]*Z+w.r0[0]*X; PZ=w.C[2]+w.f0[2]*Z+w.r0[2]*X; Y,s,u=ground(PX,PZ); w.gb.write(np.stack([PX,Y,PZ,s,u],-1).astype('f4').tobytes())
        z=(cards['pos']-w.C)@w.F; zg=(cards['pos'][:,[0,2]]-w.C[[0,2]])@w.f0[[0,2]]; px=(cards['pos']+cards['up']*.5-w.C)@w.R; sz=np.linalg.norm(cards['right'],axis=1)+np.linalg.norm(cards['up'],axis=1); ok=np.flatnonzero((z>.30)&(zg<175)&(np.abs(px)-sz<z*1.05+.5)&(cards['col'][:,3]>.003)); ok=ok[np.argsort(-zg[ok],kind='stable')][-w.nc:]; w.shown=len(ok)
        D=np.concatenate([cards['pos'][ok],cards['right'][ok],cards['up'][ok],cards['uv'][ok],cards['col'][ok],cards['ex'][ok]],1).astype('f4'); arr=cards['arr'][ok]; zo=zg[ok]
        if len(ok): w.ib.write(D.tobytes())
        st=lambda p:[p.__setitem__(k,v) for k,v in {**dict(VP=tuple(w.VP.T.ravel()),C=tuple(w.C),T=T),**(un or {})}.items() if k in p]
        st(w.pg); st(w.pc)
        def bind():
            S._cur.use(); g.blend_func=(moderngl.ONE,moderngl.ONE_MINUS_SRC_ALPHA); [t.use(3+i) for i,t in enumerate(w.tex)]; w.sky[0].use(1); w.pg['G']=3+len(w.tex)-1; w.may.use(2); w.pg['mayt']=2
            for p in(w.pg,w.pc): p['skyt']=1
        bind(); row=6*(w.NC-1); i=0; mid=sorted(mid,key=lambda m:-m[0]); step=3; last=None
        def cardsto(zlim):
            nonlocal i,last
            j=int(np.searchsorted(-zo,-zlim,side='right')) if zlim>-1e8 else len(zo)
            while i<j:
                a=arr[i]; k=i
                while k<j and arr[k]==a: k+=1
                w.pc['A']=3+int(a); w.pc['txl']=1./w.tex[int(a)].size[0]; w.draw(i,k-i); i=k
        for r in range(0,w.NR-1,step):
            zn=Zr[min(r+step,w.NR-1)]
            while mid and mid[0][0]>=Zr[r]: cardsto(mid[0][0]); mid.pop(0)[1](); bind()
            cardsto(Zr[r]) if r==0 else None
            w.vg.render(moderngl.TRIANGLES,vertices=row*min(step,w.NR-1-r),first=row*r)
            while mid and mid[0][0]>=zn: cardsto(mid[0][0]); mid.pop(0)[1](); bind()
            cardsto(zn)
        for m in mid: cardsto(m[0]); m[1](); bind()
        cardsto(-1e9)
    def draw(w,first,n):
        """n cards from number `first` on (an indirect draw, because it can start in the middle of the list)"""
        w.cb.write(np.array([4,n,0,first],'u4').tobytes()); w.vc.render_indirect(w.cb,moderngl.TRIANGLE_STRIP,count=1)
