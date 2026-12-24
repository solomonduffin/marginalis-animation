"""Drawn 3D for scene 14: solid architecture rasterised into colour + line buffers, then inked.
Flat inks by light, hard shadows, engraved ornament from real etchings (mip-mapped, so it never crawls), contour lines from ids and normals.
World units: y up, camera looks along +z. A model is a bag of tapered boxes and turned solids, each bound to one bone."""
import numpy as np, math, moderngl, zlib
def T(x=0,y=0,z=0): m=np.eye(4); m[:3,3]=(x,y,z); return m
def Sc(x,y=None,z=None): return np.diag([x,x if y is None else y,x if z is None else z,1.])
def Rx(d): a=math.radians(d); c,s=math.cos(a),math.sin(a); return np.array([[1,0,0,0],[0,c,-s,0],[0,s,c,0],[0,0,0,1.]])
def Ry(d): a=math.radians(d); c,s=math.cos(a),math.sin(a); return np.array([[c,0,s,0],[0,1,0,0],[-s,0,c,0],[0,0,0,1.]])
def Rz(d): a=math.radians(d); c,s=math.cos(a),math.sin(a); return np.array([[c,-s,0,0],[s,c,0,0],[0,0,1,0],[0,0,0,1.]])
# unit box faces: corner signs (x,y,z) for uv (0,0),(1,0),(1,1),(0,1); normal axis
_F=[((-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1)),((1,-1,1),(-1,-1,1),(-1,1,1),(1,1,1)),((1,-1,-1),(1,-1,1),(1,1,1),(1,1,-1)),((-1,-1,1),(-1,-1,-1),(-1,1,-1),(-1,1,1)),((-1,1,-1),(1,1,-1),(1,1,1),(-1,1,1)),((-1,-1,1),(1,-1,1),(1,-1,-1),(-1,-1,-1))]
FACES=np.array(_F,float)
class Atlas:
    """texture-array layers grouped by use. aspect = width/height the layer wants on the wall"""
    def __init__(s): s.layers=[]; s.groups={}; s.asp=[]
    def add(s,group,img,aspect): s.groups.setdefault(group,[]).append(len(s.layers)); s.layers.append(img); s.asp.append(aspect)
class Model:
    def __init__(s,atlas,seed=1): s.at=atlas; s.v=[]; s.M=np.eye(4); s.bone=0; s.rng=np.random.default_rng(seed); s.mat=0; s._st=[]
    def push(s,M,bone=None): s._st.append((s.M,s.bone)); s.M=s.M@M; s.bone=s.bone if bone is None else bone; return s
    def pop(s): s.M,s.bone=s._st.pop(); return s
    def __enter__(s): return s
    def __exit__(s,*a): s.pop()
    def _emit(s,P,N,uv,layer,eid,mat,size,ao):
        n=len(P); R=s.M[:3,:3]; P=P@R.T+s.M[:3,3]; NI=np.linalg.inv(R).T; N=N@NI.T; N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
        k=abs(np.linalg.det(R))**(1/3); o=np.empty((n,14),'f4'); o[:,:3]=P; o[:,3:6]=N; o[:,6:8]=uv; o[:,8]=layer; o[:,9]=eid; o[:,10]=s.bone; o[:,11]=mat; o[:,12]=size*k; o[:,13]=ao
        if np.linalg.det(R)<0: o=o.reshape(-1,3,14)[:,::-1].reshape(-1,14)
        s.v.append(o)
    def box(s,x,y,z,sx,sy,sz,top=1.,topz=None,tex='auto',mat=None,shear=0.,ao=(.72,1.),size=None,only=None):
        """box standing on y (its base), centred on x,z; full sizes. top: taper of the upper face. tex: 'auto', None, group name or (front,side)"""
        mat=s.mat if mat is None else mat; tz=top if topz is None else topz; C=FACES.copy(); up=(C[...,1]>0); w=np.where(up,top,1.); wz=np.where(up,tz,1.)
        P=np.stack([C[...,0]*w*sx/2+x+shear*up,(C[...,1]+1)/2*sy+y,C[...,2]*wz*sz/2+z],-1); eid=s.rng.random()
        dims=[(sx*(1+top)/2,sy),(sx*(1+top)/2,sy),(sz*(1+tz)/2,sy),(sz*(1+tz)/2,sy),(sx*top,sz*tz),(sx,sz)]
        R=[]; UV=[]; LA=[]; NN=[]; AO=[]; ix=[0,2,1,0,3,2]
        for f in (only or range(6)):
            p=P[f]; n=np.cross(p[1]-p[0],p[3]-p[0]); L=math.sqrt(n@n)
            if L<1e-9: n=np.cross(p[1]-p[0],p[2]-p[0]); L=math.sqrt(n@n)
            n=-n/max(L,1e-9); tx=tex if not isinstance(tex,tuple) else (tex[0] if f<2 else tex[1]); lay,ru,rv=s.pick(tx if f<4 else ('plain' if tx else None),*dims[f])
            u0=s.rng.integers(0,3)/3. if ru>=2 else 0.; R.append(p[ix]); UV+=[(u0,0),(u0+ru,rv),(u0+ru,0),(u0,0),(u0,rv),(u0+ru,rv)]; LA+=[lay]*6; NN+=[n]*6; AO+=[ao[0],ao[1],ao[0],ao[0],ao[1],ao[1]] if f<4 else [1. if f==4 else .55]*6
        s._emit(np.concatenate(R),np.array(NN),np.array(UV,float),np.array(LA,float),eid,mat,size or min(sx,sy,sz*2),np.array(AO))
    def pick(s,tex,w,h):
        g=s.at.groups; r=w/max(h,1e-6)
        if tex is None or tex=='plain' and 'plain' not in g: return -1,1,1
        if isinstance(tex,int): lay=tex
        else:
            if tex=='auto': tex='frieze' if r>2.3 else 'pil' if r<.5 else 'panel'
            c=g[tex]; lay=c[s.rng.integers(len(c))]
        a=s.at.asp[lay]
        if tex=='plain' or tex=='mason': k=s.at.asp[lay]; return lay,max(.2,w/k),max(.2,h/k)
        if r>=a: return lay,max(1,round(r/a)),1
        return lay,1,max(1,round(a/r)) if tex in('pil',) else 1
    def lathe(s,prof,n=12,x=0,y=0,z=0,tex=None,mat=None,smooth=True,reps=4,rot=0.,arc=360.,size=None,ao=1.,flat_id=True,nprof=None):
        """turned solid. prof: [(radius,y),..] going up"""
        mat=s.mat if mat is None else mat; pr=np.asarray(prof,float); a=np.radians(rot+np.linspace(0,arc,n+1)); eid=s.rng.random(); tot=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(pr,axis=0),axis=1))]); tot/=max(tot[-1],1e-9); lay=s.pick(tex,1,1)[0] if tex is not None else -1
        am=(a[:-1]+a[1:])/2; A0,A1=(a[:-1],a[1:]) if smooth else (am,am); P=[];N=[];U=[]; sg=np.diff(pr,axis=0); sn=np.stack([sg[:,1],-sg[:,0]],1); sn/=np.maximum(np.linalg.norm(sn,axis=1,keepdims=True),1e-9); lo=sn.copy(); hi=sn.copy()
        for i in range(1,len(sn)):
            if smooth and sn[i]@sn[i-1]>.8: q=sn[i]+sn[i-1]; q/=np.linalg.norm(q); lo[i]=q; hi[i-1]=q
        for i,w in((0,nprof[0]),(-1,nprof[1])) if nprof else (): (lo if i==0 else hi)[i]=w
        for i in range(len(pr)-1):
            (r0,y0),(r1,y1)=pr[i],pr[i+1]; 
            def pt(r,yy,an): return np.stack([x+r*np.sin(an),np.full_like(an,y+yy),z-r*np.cos(an)],-1)
            def nn(an,d): return np.stack([d[0]*np.sin(an),np.full_like(an,d[1]),-d[0]*np.cos(an)],-1)
            p00,p10,p11,p01=pt(r0,y0,a[:-1]),pt(r0,y0,a[1:]),pt(r1,y1,a[1:]),pt(r1,y1,a[:-1]); b0,b1,t0,t1=nn(A0,lo[i]),nn(A1,lo[i]),nn(A0,hi[i]),nn(A1,hi[i]); u0=np.arange(n)/n*reps; u1=(np.arange(n)+1)/n*reps
            for q,m,u,v in((p00,b0,u0,tot[i]),(p11,t1,u1,tot[i+1]),(p10,b1,u1,tot[i]),(p00,b0,u0,tot[i]),(p01,t0,u0,tot[i+1]),(p11,t1,u1,tot[i+1])): P.append(q);N.append(m);U.append(np.stack([u,np.full(n,v)],-1))
        k=len(pr)-1; P=np.array(P).reshape(k,6,n,3).transpose(0,2,1,3).reshape(-1,3); N=np.array(N).reshape(k,6,n,3).transpose(0,2,1,3).reshape(-1,3); U=np.array(U).reshape(k,6,n,2).transpose(0,2,1,3).reshape(-1,2)
        s._emit(P,N,U,lay,eid,mat,size or pr[:,0].max(),np.full(len(P),ao))
    def disc(s,x,y,z,r,tex,mat=None,n=40,depth=.1,face=-1):
        """a round medallion facing -z, picture fitted to the circle"""
        mat=s.mat if mat is None else mat; a=np.linspace(0,2*np.pi,n+1); eid=s.rng.random(); c=np.stack([x+r*np.sin(a),y+r*np.cos(a),np.full(n+1,z)],-1); u=np.stack([.5+.5*np.sin(a),.5+.5*np.cos(a)],-1); lay=s.pick(tex,1,1)[0] if tex is not None else -1
        P=np.stack([np.repeat([[x,y,z]],n,0),c[1:],c[:-1]],1).reshape(-1,3); U=np.stack([np.repeat([[.5,.5]],n,0),u[1:],u[:-1]],1).reshape(-1,2); s._emit(P,np.repeat([[0,0,-1.]],len(P),0),U,lay,eid,mat,r,np.ones(len(P)))
        s.push(T(x,y,z)@Rx(-90)); s.lathe([(r*1.08,-depth*1.6),(r*1.08,depth*.4),(r,depth*.4),(r,0)][::-1],n,tex=None,mat=mat); s.pop()
    def poly(s,pts,z,mat,size=9.):
        '''flat shape facing -z, convex, given as (x,y) points'''
        p=np.asarray(pts,float); c=p.mean(0); q=np.roll(p,-1,0); n=len(p); P=np.stack([np.repeat(c[None],n,0),p,q],1).reshape(-1,2); P=np.concatenate([P,np.full((len(P),1),z)],1); s._emit(P,np.repeat([[0,0,-1.]],len(P),0),np.zeros((len(P),2)),-1,s.rng.random(),mat,size,np.ones(len(P)))
    def merge(s,o,M,bone=None):
        s.push(M,bone)
        for v in o.v:
            R=s.M[:3,:3]; w=v.copy(); w[:,:3]=v[:,:3]@R.T+s.M[:3,3]; N=v[:,3:6]@np.linalg.inv(R); w[:,3:6]=N/np.linalg.norm(N,axis=1,keepdims=True); w[:,9]=(v[:,9]+s.rng.random())%1.; w[:,12]*=abs(np.linalg.det(R))**(1/3)
            if bone is not None or len(s._st): w[:,10]=s.bone
            if np.linalg.det(R)<0: w=w.reshape(-1,3,14)[:,::-1].reshape(-1,14)
            s.v.append(w)
        s.pop()
    def data(s): return np.concatenate(s.v).astype('f4')
VS='''#version 430
in vec3 p; in vec3 n; in vec2 uv; in vec4 a; in vec2 b; uniform mat4 VP; uniform mat4 bones[48]; uniform float px; uniform vec3 eye;
out vec3 wp; out vec3 lp; out vec3 wn; out vec3 ln; out vec2 u; flat out vec4 f; out float ao; flat out float size;
void main(){ mat4 M=bones[int(a.z+.5)]; vec4 w=M*vec4(p,1); wp=w.xyz; lp=p; mat3 R=mat3(M); wn=R*n; ln=n; u=uv; f=a; ao=b.y; size=b.x*length(R[0]); gl_Position=VP*w; }'''
SHV='''#version 430
in vec3 p; in vec4 a; uniform mat4 VP; uniform mat4 bones[48]; void main(){ gl_Position=VP*bones[int(a.z+.5)]*vec4(p,1); }'''
SHF='''#version 430
void main(){}'''
FS='''#version 430
//LIB
in vec3 wp; in vec3 lp; in vec3 wn; in vec3 ln; in vec2 u; flat in vec4 f; in float ao; flat in float size;
layout(location=0) out vec4 o0; layout(location=1) out vec4 o1;
uniform float px; uniform vec3 eye; uniform vec3 L; uniform vec3 sun; uniform float ksun; uniform float kkey; uniform sampler2DArray atl; uniform sampler2DShadow shm; uniform mat4 SM; uniform vec3 PL[70]; uniform vec3 inkc; uniform float hatch; uniform float ornk; uniform float shon; uniform float amb;
float ln1(float h,float P,float sp,float w){ float q=1./(sp*P); float l=log2(q); float f0=exp2(floor(l)); float fr=l-floor(l); float a=h*f0; float d=abs(fract(a+.5)-.5)/f0/P; float d2=abs(fract(a)-.5)/f0/P; float w2=w*smoothstep(.15,.9,fr); return max(smoothstep(w+.55,w-.55,d)*step(.01,w), smoothstep(w2+.55,w2-.55,d2)*smoothstep(.05,.35,w2)); }
void main(){ vec3 N=normalize(wn); vec3 V=wp-eye; float d=length(V); float P=d*px; int m=int(f.w+.5)*5;
 float sh=1.; if(shon>0.){ vec4 q=SM*vec4(wp+N*.06,1); vec3 s=q.xyz/q.w*.5+.5; if(all(greaterThan(s.xy,vec2(.001)))&&all(lessThan(s.xy,vec2(.999)))){ float a=0.; vec2 e=.7/vec2(textureSize(shm,0)); for(int i=0;i<4;i++) a+=texture(shm,vec3(s.xy+e*vec2(i%2*2-1,i/2*2-1),s.z-.0012)); sh=a*.25; if(f.z>1.5&&f.z<6.5) sh=mix(sh,1.,.62); } }
 float key=max(dot(N,L),0.); vec3 S=normalize(sun-wp); float ks=max(dot(N,S),0.); 
 float v=amb+kkey*key*sh+.10*N.y+ksun*pow(ks,.8); v*=mix(.62,1.,ao); if(f.z>1.5&&f.z<6.5) v=max(v+.04,.13+.43*dot(N,vec3(.45,.10,-.888))); v+=.09*(fbm3(lp*1.3+f.y*17.)-.5);
 float od=0.; if(f.x>=0.){ float t=texture(atl,vec3(u,f.x)).r; float t2=texture(atl,vec3(u+vec2(-.004,.004),f.x)).r; od=(1.-t); v+=.22*(t-t2); }
 float w=max(fwidth(v)*.7,.004); vec3 c=PL[m]; 
 c=mix(c,PL[m+1],smoothstep(.20-w,.20+w,v)); c=mix(c,PL[m+2],smoothstep(.36-w,.36+w,v)); c=mix(c,PL[m+3],smoothstep(.56-w,.56+w,v)); c=mix(c,PL[m+4],smoothstep(.76-w,.76+w,v));
 vec3 A=abs(ln); vec2 q=A.x>A.y&&A.x>A.z?lp.zy:(A.y>A.z?lp.xz:lp.xy); float big=smoothstep(5.,16.,size/P);
 float t1=clamp((.50-v)*2.6,0.,1.); float h=ln1(dot(q,vec2(.52,.85)),P,4.6,t1*1.15*step(.02,t1)); float t2=clamp((.26-v)*4.,0.,1.); h=max(h,ln1(dot(q,vec2(-.7,.71)),P,5.2,t2*1.2*step(.02,t2))); h*=big*hatch;
 vec3 dk=mix(inkc,PL[m]*.55,.25); if(f.w>8.5){ o0=vec4(PL[m+2],1.); } else { c=mix(c,dk,clamp(h*.80,0.,1.)); float k=ornk*mix(.95,.70,smoothstep(.2,.7,v)); c=mix(c,dk,clamp(od*k,0.,1.)); 
   // in the deep shadows the ornament glimmers the other way round, like scraperboard
   c+=PL[m+1]*(f.x>=0.?(1.-od):0.)*.35*smoothstep(.22,.10,v); }
 if(f.w<=8.5) o0=vec4(c,1.); vec3 n=N; n/=abs(n.x)+abs(n.y)+abs(n.z); vec2 oc=n.z>=0.?n.xy:(1.-abs(n.yx))*sign(n.xy+1e-6); o1=vec4(oc,f.y+f.w,smoothstep(3.,11.,size/P)); }'''
CVS='''#version 430
in vec2 uv; in vec3 pos; in vec4 inf; in vec2 inf2; uniform mat4 VP; uniform vec2 asp[16]; out vec2 q; flat out vec4 g; flat out vec2 g2; out vec3 wp;
void main(){ q=vec2(inf.z>0.?uv.x:1.-uv.x,1.-uv.y); g=inf; g2=inf2; vec2 a=asp[int(inf.y+.5)]; wp=pos+vec3((uv.x-.5)*inf.x,(uv.y-.5)*inf.x*a.y/a.x,0.); q*=a; gl_Position=VP*vec4(wp,1); }'''
CFS='''#version 430
in vec2 q; flat in vec4 g; flat in vec2 g2; in vec3 wp; layout(location=0) out vec4 o0; layout(location=1) out vec4 o1; uniform sampler2DArray ctex; uniform vec3 CP[16]; uniform vec3 inkc; uniform float sunx;
void main(){ vec4 t=texture(ctex,vec3(q,g.y)); if(t.a<.5) discard; int m=int(g.w+.5)*4; float v=t.g+.16*(t.r-.3)+g2.y; float w=max(fwidth(t.g)*.8,.002); vec3 c=mix(CP[m],CP[m+1],smoothstep(.36-w,.36+w,v)); c=mix(c,CP[m+2],smoothstep(.68-w,.68+w,v)); c=mix(c,CP[m+3],smoothstep(.10,.62,t.r)*.92); o0=vec4(c,1.); o1=vec4(0.,0.,40.+g2.x,-1.); }'''
RES='''#version 430
//LIB
in vec2 v; out vec4 o; uniform sampler2D c0,c1,dz; uniform vec2 R; uniform float ss; uniform vec2 nf; uniform float foc; uniform vec3 eye; uniform mat3 cam; uniform vec3 inkc; uniform vec4 hz; uniform vec3 hzc,hzc2; uniform vec3 low; uniform vec3 lowc; uniform float lw; uniform float ecl; uniform vec3 ea,eb; uniform float jump; uniform float opac; uniform float cut;
float Z(vec2 u){ float z=texture(dz,u).r*2.-1.; return 2.*nf.x*nf.y/(nf.y+nf.x-z*(nf.y-nf.x)); }
vec3 un(vec2 e){ vec3 n=vec3(e,1.-abs(e.x)-abs(e.y)); if(n.z<0.) n.xy=(1.-abs(n.yx))*sign(n.xy+1e-6); return normalize(n); }
void main(){ vec2 px=1./R; vec4 a=texture(c0,v); vec4 b=texture(c1,v); float z=Z(v); bool on=a.a>.5; float cr=0.,ol=0.; vec3 n=un(b.xy); float zm=on?z:1e9; float cov=a.a;
 // cut paper: what stands far in front drops a soft shadow down to the right, and shows a thin rim of old paper
 float shd=0.,rm=0.,ri=0.; float z0=on?z:1e9; if(cut>0.){
  for(int i=0;i<14;i++){ float r=sqrt((float(i)+.5)/14.)*6.5,t=float(i)*2.39996; ivec2 q=ivec2(v*R+(vec2(-6.,8.5)+r*vec2(cos(t),sin(t)))*ss); if(texelFetch(c0,q,0).a>.5){ float z3=Z((vec2(q)+.5)/R); if(z3<z0*.90-1.) shd+=(1.-.85*clamp((z3-hz.x)/(hz.y-hz.x),0.,1.)*hz.z)/14.; } }
  shd=smoothstep(.0,1.,shd)*.46*cut;
  if(on) for(int i=0;i<8;i++){ float t=float(i)*.785398; vec2 k=vec2(cos(t),sin(t)); for(int j=0;j<2;j++){ ivec2 q=ivec2(v*R+k*(j==0?2.3:3.7)*ss); bool f=texelFetch(c0,q,0).a<.5||Z((vec2(q)+.5)/R)>z*1.10+1.; if(f){ if(j==0) rm=1.; else ri=1.; } } } }
 float r1=.62*lw*ss,r2=1.35*lw*ss; 
 for(int i=0;i<8;i++){ float t=float(i)*.785398; vec2 k=vec2(cos(t),sin(t)); vec2 u1=v+k*r1*px; vec4 q=texelFetch(c1,ivec2(u1*R),0); float al=texelFetch(c0,ivec2(u1*R),0).a; 
   if(on&&al>.5&&b.w>=0.&&q.w>=0.){ float fd=min(b.w,q.w); cr+=fd*(abs(q.z-b.z)>.0004?1.:smoothstep(.93,.80,dot(un(q.xy),n))); }
   vec2 u2=v+k*r2*px; float a2=texelFetch(c0,ivec2(u2*R),0).a; float z2=Z((floor(u2*R)+.5)/R); float w2=texelFetch(c1,ivec2(u2*R),0).w; bool cl=(a2>.5&&(!on||z2<z))?w2<0.:b.w<0.; if(a2>.5) zm=min(zm,z2); if(cl) ol+=0.; else if(on!=(a2>.5)) ol+=1.; else if(on&&abs(z2-z)>jump+z*.004) ol+=max(.0,min(1.,abs(z2-z)/jump-.6)); cov+=a2; }
 if(!on&&ol<.5||(!on&&cut>0.)){ o=vec4(vec3(.16,.07,.05)*shd,shd)*opac; return; }
 float ink=clamp(max(cr*.42,ol*.42),0.,1.); vec3 c=a.a>.5?a.rgb:inkc; float rw=cut*(b.w<0.?1.:b.w)*(on?1.:0.); if(b.w>=0.) ink=mix(ink,max(cr*.42*(1.-rm),max(ri-rm,0.)*.75),rw); c=mix(c,inkc,clamp(ink,0.,1.)*.94); c=mix(c,vec3(.80,.67,.46),rm*rw*.72); c*=1.-shd; float zz=min(z,zm); if(on) zz=z;
 vec3 ray=cam*vec3((v*2.-1.)*R/ss/foc*.5,1.); vec3 w=eye+ray*zz; float h=clamp((zz-hz.x)/(hz.y-hz.x),0.,1.); h=hz.z*h+hz.w; vec3 hc=mix(hzc,hzc2,smoothstep(-.7,.8,v.y*2.-1.)); c=mix(c,hc,h); float lo=smoothstep(low.x,low.y,(w.y-eye.y)*60./zz)*low.z; c=mix(c,lowc,lo);
 if(ecl>0.){ float l=dot(c,vec3(.3,.55,.15)); c=mix(c,mix(ea,eb,smoothstep(0.,.9,l)),ecl); }
 float al=on?1.:clamp(ol*.45,0.,1.); o=vec4(c,1.)*al*opac; }'''
class Cam:
    def __init__(s,eye,pitch=0.,yaw=0.,foc=1500.,roll=0.): s.eye=np.array(eye,float); s.foc=foc; s.R=(Ry(yaw)@Rx(-pitch)@Rz(roll))[:3,:3]
    def vp(s,n=2.,f=4000.):
        V=np.eye(4); V[:3,:3]=s.R.T; V[:3,3]=-s.R.T@s.eye; P=np.zeros((4,4)); P[0,0]=s.foc/960; P[1,1]=s.foc/540; P[2,2]=(f+n)/(f-n); P[2,3]=-2*f*n/(f-n); P[3,2]=1; return P@V
    def proj(s,p):
        """world point -> (x,y,scale): 1080p stage units, y down, and pixels per world unit there"""
        q=s.R.T@(np.asarray(p,float)-s.eye); k=s.foc/max(q[2],1e-3); return q[0]*k,-q[1]*k,k
    def unproj(s,x,y,z): return s.eye+s.R@np.array([x/s.foc*z,-y/s.foc*z,z])
class Ink:
    def __init__(s,S,atlas,sm=3072):
        from kit.engine import LIB,FULL
        g=S._gl; s.S=S; s.g=g; s.pf=g.program(vertex_shader=VS,fragment_shader=FS.replace('//LIB',LIB)); s.ps=g.program(vertex_shader=SHV,fragment_shader=SHF); s.pr=g.program(vertex_shader=FULL,fragment_shader=RES.replace('//LIB',LIB)); s.vr=g.simple_vertex_array(s.pr,S._quad,'uv')
        n=atlas.layers[0].shape[0]; t=g.texture_array((n,n,len(atlas.layers)),1,np.stack(atlas.layers).astype('u1').tobytes()); t.build_mipmaps(); t.anisotropy=16.; t.repeat_x=t.repeat_y=True; s.atl=t
        W,H=S.RW,S.RH; mk=lambda c,d:g.texture((W,H),c,dtype=d); s.t0=mk(4,'f2'); s.t1=mk(4,'f2'); s.td=g.depth_texture((W,H)); s.td.compare_func=''; s.t0.repeat_x=s.t0.repeat_y=s.t1.repeat_x=s.t1.repeat_y=s.td.repeat_x=s.td.repeat_y=False; s.fb=g.framebuffer([s.t0,s.t1],s.td)
        for t in(s.t1,s.td): t.filter=(moderngl.NEAREST,moderngl.NEAREST)
        s.at=mk(4,'f2'); s.at.filter=(moderngl.NEAREST,moderngl.NEAREST); s.af=g.framebuffer([s.at]); s.pb=g.program(vertex_shader=FULL,fragment_shader='''#version 430
in vec2 v; out vec4 o; uniform sampler2D a; void main(){ o=texture(a,v); }'''); s.vb=g.simple_vertex_array(s.pb,S._quad,'uv')
        s.sd=g.depth_texture((sm,sm)); s.sd.compare_func='<='; s.sd.filter=(moderngl.LINEAR,moderngl.LINEAR); s.sf=g.framebuffer(depth_attachment=s.sd)
    def upload(s,model):
        d=model.data() if hasattr(model,'data') else model; b=s.g.buffer(d.tobytes()); F='3f 3f 2f 4f 2f'
        return (s.g.vertex_array(s.pf,[(b,F,'p','n','uv','a','b')]),s.g.vertex_array(s.ps,[(b,'3f 20x 4f 8x','p','a')]),len(d))
    def clouds(s,files):
        '''load the woodcut clouds (r ink, g height, a shape) into one texture array'''
        from PIL import Image
        g=s.g; s.pc=g.program(vertex_shader=CVS,fragment_shader=CFS); N=1024; L=[]; s.casp=np.zeros((16,2),'f4')
        for i,f in enumerate(files):
            im=Image.open(f).convert('RGBA'); w,h=im.size; k=min(1.6,(N-8)/max(w,h)); im=im.resize((int(w*k),int(h*k)),Image.LANCZOS); a=np.zeros((N,N,4),'u1'); q=np.asarray(im); a[:q.shape[0],:q.shape[1]]=q; L.append(a); s.casp[i]=(q.shape[1]/N,q.shape[0]/N)
        t=g.texture_array((N,N,len(L)),4,np.stack(L).tobytes()); t.build_mipmaps(); t.anisotropy=8.; t.repeat_x=t.repeat_y=False; s.ctex=t
    def draw(s,cam,items,pal,cl=None,cpal=None,light=(-.5,.6,-.62),sun=(0,0,3000),bounds=((0,0,0),20.),haze=(0,1,0,0),hazec=((1,.5,.2),(1,.5,.2)),low=(-1e9,-1e9,0),lowc=(1,.6,.3),ink=(.03,.025,.045),lw=1.,ksun=.35,kkey=.62,amb=.17,hatch=1.,ornk=1.,ecl=0.,ea=(.1,.2,.3),eb=(.7,.75,.8),jump=.5,cut=0.,shadow=True,opacity=1.,acc=(0,1)):
        """items: [(vao from upload, bones (n,4,4))]. Draws and composites onto the current layer."""
        g=s.g; S=s.S; g.disable(moderngl.BLEND); g.enable(moderngl.DEPTH_TEST); L=np.array(light,float); L/=np.linalg.norm(L); B=[]
        for it,bo in items: a=np.tile(np.eye(4,dtype='f4'),(48,1,1)); a[:len(bo)]=bo; B.append(a.transpose(0,2,1).tobytes())
        c,r=np.array(bounds[0],float),bounds[1]; up=np.array([0,1.,0]); x=np.cross(up,-L); x/=np.linalg.norm(x); y=np.cross(-L,x); V=np.eye(4); V[:3,:3]=np.stack([x,y,-L]); V[:3,3]=-V[:3,:3]@(c+L*r*2.5); O=np.diag([1/r,1/r,2/(5*r),1.]); O[2,3]=-1.; SM=(O@V)
        if shadow:
            s.sf.use(); s.sf.clear(depth=1.); s.ps['VP'].write(SM.astype('f4').T.tobytes())
            for (it,bo),b in zip(items,B):
                if id(it) in getattr(s,'nocast',()): continue
                s.ps['bones'].write(b); it[1].render(moderngl.TRIANGLES)
        s.fb.use(); s.fb.clear(0,0,0,0,depth=1.); p=s.pf
        def u(P,k,v):
            if k in P: P[k]=v
        p['VP'].write(cam.vp().astype('f4').T.tobytes()); u(p,'SM',tuple(SM.T.ravel())); u(p,'px',1/cam.foc); u(p,'eye',tuple(cam.eye)); u(p,'L',tuple(L)); u(p,'sun',tuple(sun)); u(p,'ksun',ksun); u(p,'kkey',kkey); u(p,'amb',amb); u(p,'hatch',hatch); u(p,'ornk',ornk); u(p,'inkc',tuple(ink)); u(p,'shon',1. if shadow else 0.); q=np.zeros((70,3),'f4'); a=np.array(pal,'f4').reshape(-1,3); q[:len(a)]=a; p['PL'].write(q.tobytes()); s.atl.use(4); u(p,'atl',4); s.sd.use(5); u(p,'shm',5)
        for (it,bo),b in zip(items,B): p['bones'].write(b); it[0].render(moderngl.TRIANGLES)
        if cl is not None and len(cl):
            p=s.pc; b=g.buffer(np.asarray(cl,'f4').tobytes()); va=g.vertex_array(p,[(S._quad,'2f','uv'),(b,'3f 4f 2f/i','pos','inf','inf2')]); p['VP'].write(cam.vp().astype('f4').T.tobytes()); p['asp'].write(s.casp.tobytes()); q=np.zeros((16,3),'f4'); a=np.array(cpal,'f4').reshape(-1,3); q[:len(a)]=a; p['CP'].write(q.tobytes()); s.ctex.use(4); p['ctex']=4; va.render(moderngl.TRIANGLE_STRIP,instances=len(cl)); va.release(); b.release()
        g.disable(moderngl.DEPTH_TEST); g.enable(moderngl.BLEND); k_,n_=acc
        if n_==1: g.blend_func=(moderngl.ONE,moderngl.ONE_MINUS_SRC_ALPHA); S._cur.use()
        else:
            s.af.use(); g.blend_func=(moderngl.ONE,moderngl.ONE)
            if k_==0: s.af.clear(0,0,0,0)
        p=s.pr; s.t0.use(4); s.t1.use(5); s.td.use(6)
        for k,v in dict(c0=4,c1=5,dz=6,R=(float(S.RW),float(S.RH)),ss=float(S.ss),nf=(2.,4000.),foc=cam.foc,eye=tuple(cam.eye),cam=tuple(cam.R.T.ravel()),inkc=tuple(ink),hz=tuple(haze),hzc=tuple(hazec[0]),hzc2=tuple(hazec[1]),low=tuple(low),lowc=tuple(lowc),lw=lw,ecl=ecl,ea=tuple(ea),eb=tuple(eb),jump=jump,cut=cut,opac=opacity/n_).items(): u(p,k,v)
        s.vr.render(moderngl.TRIANGLE_STRIP)
        if n_>1 and k_==n_-1: g.blend_func=(moderngl.ONE,moderngl.ONE_MINUS_SRC_ALPHA); S._cur.use(); s.at.use(4); s.pb['a']=4; s.vb.render(moderngl.TRIANGLE_STRIP)
