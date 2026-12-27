"""Folded, torn paper in space, drawn inside the engine (kit/engine.py): sheets made of flat facets, one light, hard creases on which the paint cracks off, thick torn vellum rims, and shadows of every sheet on the one below.
    R=Paper(S)                       once
    R.begin()                        once a frame, after S.camera
    R.draw(tex,geo,P,...)            sheet after sheet, back to front; P = (n,3) world position of every point now
    R.end()                          shadows, then on to the picture
World units: z=0 is the focus plane, F=1600 to the eye, y down, z away from us. A point seen at rest at (x,y) in depth z lies at (x,y)*(F+z)/F."""
import numpy as np, moderngl, cv2, math
from kit.engine import LIB, F
VSH='''#version 430
in vec4 pos; in vec2 uv; in vec2 ru; in vec3 ed; in vec3 fold; in vec3 shade; in vec4 mis; in float emb; out float eb; out vec2 v_; out vec2 q; out vec3 e; flat out vec3 fo; flat out vec3 sh; out float hg; out float op; flat out float bk; flat out float sd;
void main(){ gl_Position=pos; v_=uv; q=ru; e=ed; fo=fold; sh=shade; hg=mis.x; op=mis.y; bk=mis.z; sd=mis.w; eb=emb; }'''
FSH='''#version 430
'''+LIB+'''
in vec2 v_; in vec2 q; in vec3 e; uniform int mirr; flat in vec3 fo; flat in vec3 sh; in float hg; in float op; in float eb; flat in float bk; flat in float sd; layout(location=0) out vec4 o; layout(location=1) out vec4 oh;
uniform sampler2D tex; uniform sampler2D dm; uniform int hasd; uniform vec4 dbox; uniform float k; uniform vec3 tint; uniform float flatc,sat,ember,opacity,crackk,T,rimk; uniform vec3 flatcol; uniform vec3 vell;
void main(){ vec2 v=v_; if(mirr>0){ v=abs(v); v=1.-abs(1.-v); } vec4 c=(v.x<0.||v.y<0.||v.x>1.||v.y>1.)?vec4(0):texture(tex,v,-.5); float a=c.a; vec3 r=a>1e-3?c.rgb/a:vec3(0); r=mix(vec3(dot(r,vec3(.3,.6,.1))),r,sat)*tint; r=mix(r,flatcol,flatc);
 float n1=vnoise(q*.9+sd), n2=vnoise(q*.21+sd*3.), n3=fbm(q*.035+sd*7.); vec3 vel=vell*(.90+.16*n1)*(.86+.24*n3); 
 float bare=0., dark=0., lite=0.;
 for(int i=0;i<3;i++){ float f=fo[i], m=min(1.,abs(f)); if(m<.09) continue; m*=smoothstep(.09,.22,m); float d=e[i]+(n1-.5)*1.3*k+(n2-.5)*5.*k*m; 
   if(f>0.){ float w=k*(.6+8.*m*m*smoothstep(.25,.85,n2+.2*n3)); bare=max(bare,(1.-smoothstep(w*.75,w*1.05+.4*k,d))*smoothstep(.12,.40,m)); lite=max(lite,(1.-smoothstep(0.,16.*k,e[i]))*m);
     float fl=smoothstep(.60,.66,vnoise(q*.055/k+sd*11.)+.12*n1)*(1.-smoothstep(10.*k,34.*k*m,d)); bare=max(bare,fl*smoothstep(.3,.6,m)); }
   else { dark=max(dark,(1.-smoothstep(.2*k,2.8*k,e[i]))*m*.55+(1.-smoothstep(0.,26.*k,e[i]))*m*.38); } }
 bare*=crackk; r=mix(r,vel,bare); 
 if(bk>.5){ r=vel*mix(vec3(1),r*1.3+.2,.22)*vec3(.98,.95,.90); }
 r*=sh; r*=1.-dark; r*=1.+.16*lite;
 float hb=hg; vec3 em=vec3(0);
 if(hasd>0){ vec2 u=(q-dbox.xy)/dbox.zw; float d=texture(dm,u).r; vec2 px=vec2(3.)/dbox.zw; vec2 g=vec2(texture(dm,u+vec2(px.x,0)).r-texture(dm,u-vec2(px.x,0)).r,texture(dm,u+vec2(0,px.y)).r-texture(dm,u-vec2(0,px.y)).r); g/=max(length(g),1e-3);
   float w0=op*k*(1.+13.*fbm(q*.022/k+sd*5.)+3.*n2), w1=w0+op*k*rimk*(5.+30.*fbm(q*.03/k+sd*13.)*n3*1.7+5.*n1); if(op>.01){ float fw=max(fwidth(d-w0)*.75,.25*k); float cut=smoothstep(w0-fw,w0+fw,d); a*=mix(1.,cut,step(.01,op)); 
     float fr=max(fwidth(d-w1)*.75,.4*k); float rm=(1.-smoothstep(w1-fr,w1+fr,d)); float t=clamp((d-w0)/max(w1-w0,.1),0.,1.); vec3 rc=vel*(.70+.45*t-.25*dot(g,vec2(.55,.8))*(1.-t))*mix(vec3(1),sh,.75)*(.9+.2*vnoise(vec2(dot(q,vec2(-g.y,g.x))*.5,d*.08))); rc*=1.-.35*(1.-smoothstep(0.,.12,t)); r=mix(r,rc,rm); r*=1.-.35*smoothstep(w1+7.*k,w1,d)*(1.-rm);
     float ember_=max(ember,eb*smoothstep(.30,.62,n3+.25*eb)); if(ember_>.01){ float fk=.65+.5*vnoise(vec2(dot(q,vec2(.02,.03)),T*7.)); float ln=exp(-abs(d-w1)/(2.6*k)); r=mix(r,vec3(.055,.03,.025),ember_*.88*(1.-smoothstep(w1,w1+26.*k*(.4+n3),d))); em=ember_*fk*(vec3(1.9,.62,.10)*ln+vec3(.75,.16,.02)*exp(-abs(d-w1)/(16.*k))*.7*step(w0,d)); r+=em; } } }
 a*=opacity; o=vec4(max(r,0.)*a,a); oh=vec4(hb*a,0,0,a); }'''
SHD='''#version 430
'''+LIB+'''
in vec2 v; out vec4 o; uniform sampler2D h0; uniform vec2 R; uniform float s; uniform vec2 L;
float H(vec2 u){ vec4 h=texture(h0,u); return h.a>.02?h.r/h.a:-200.; }
void main(){ float h=H(v); float sh=0.; float j=hash12(gl_FragCoord.xy); 
 for(int i=0;i<22;i++){ float d=(float(i)+j)*3.8+1.; float a=(hash12(gl_FragCoord.yx+float(i)*7.)-.5)*.7; vec2 dir=vec2(L.x*cos(a)-L.y*sin(a),L.x*sin(a)+L.y*cos(a)); vec2 u=v+dir*d*s/R; float dh=H(u)-h-d*.62; sh=max(sh,smoothstep(0.,20.,dh)*(1.-d/90.)); }
 float ao=0.; for(int i=0;i<10;i++){ float a=(float(i)+j)*2.399, d=sqrt((float(i)+.5)/10.)*30.; float dh=H(v+vec2(cos(a),sin(a))*d*s/R)-h; ao+=smoothstep(4.,40.,dh)*(1.-d/42.); }
 o=vec4(sh,ao*.1,h,1.); }'''
CO='''#version 430
in vec2 v; out vec4 o; uniform sampler2D c0; uniform sampler2D s0; uniform float k; uniform vec2 R;
void main(){ vec4 c=texture(c0,v); vec3 m=texture(s0,v).rgb; vec2 a=vec2(0); float w=0.; for(int y=-3;y<=3;y++) for(int x=-3;x<=3;x++){ vec3 q=texture(s0,v+vec2(x,y)*1.4/R).rgb; float g=exp(-float(x*x+y*y)/7.)*exp(-abs(q.b-m.b)*.12)+1e-5; a+=q.rg*g; w+=g; } a/=w;
 float q=1.-k*(.60*a.x+.50*a.y); o=vec4(c.rgb*mix(vec3(q),pow(vec3(max(q,0.)),vec3(.82,1.,1.08)),.7),c.a); }'''
FUL='''#version 430
in vec2 uv; out vec2 v; void main(){ v=uv; gl_Position=vec4(uv*2.-1.,0,1);} '''
class Paper:
    def __init__(s,S,samples=4):
        s.S=S; c=s.c=S._gl; z=(S.RW,S.RH); s.ms=c.framebuffer([c.texture(z,4,samples=samples,dtype='f2'),c.texture(z,4,samples=samples,dtype='f2')]); s.t=[c.texture(z,4,dtype='f2') for _ in range(2)]; s.fb=c.framebuffer(s.t)
        for t in s.t: t.repeat_x=t.repeat_y=False
        s.p=c.program(vertex_shader=VSH,fragment_shader=FSH); s.co=c.program(vertex_shader=FUL,fragment_shader=CO); s.va=c.simple_vertex_array(s.co,S._quad,'uv'); s.sd=c.program(vertex_shader=FUL,fragment_shader=SHD); s.vs=c.simple_vertex_array(s.sd,S._quad,'uv'); s.st=c.texture(z,4,dtype='f2'); s.st.repeat_x=s.st.repeat_y=False; s.sf=c.framebuffer([s.st]); s.L=np.array([-.60,-.50,-.62]); s.L/=np.linalg.norm(s.L); s.glow=(0.,(0,0,0),0.,1.); s.n=0
        s.white=c.texture((1,1),4,b'\xff'*4)
    def begin(s): s.ms.use(); s.ms.clear(0,0,0,0); s.n=0
    def project(s,P):
        S=s.S; cx,cy,cz,zm,r=S.cam; w=np.maximum(F+P[:,2]-cz,80.); f=F/w*zm; a=math.radians(r); co,si=math.cos(a),math.sin(a); x=(P[:,0]-cx)*f; y=(P[:,1]-cy)*f; return np.stack([co*x-si*y+S.shake[0],si*x+co*y+S.shake[1],w],1)
    def set(s,k,v):
        if k in s.p: s.p[k]=v
    def draw(s,tex,g,P,UV,hgt=0.,op=0.,order=None,dm=None,tint=(1,1,1),flat=0.,flatcol=(.8,.88,.93),sat=1.,k=1.,ember=0.,opacity=1.,crack=1.,vell=(.86,.76,.60),N0=None,amb=.34,relief=.35,shmax=1.45,shmin=.16,rimk=1.,rimedge=0.,mirror=False,emb=0.,tile=False):
        """g: Geo. hgt: height of the sheet in the pile (number or per point). op: how far the tears are open (per point). N0: normals at rest (then the light is exactly 1 at rest)."""
        c=s.c; T=g.T; Q=s.project(P); A=P[T]; n=np.cross(A[:,1]-A[:,0],A[:,2]-A[:,0]); ar=np.linalg.norm(n,axis=1)+1e-6; n=n/ar[:,None]; q=Q[T]; sg=(q[:,1,0]-q[:,0,0])*(q[:,2,1]-q[:,0,1])-(q[:,1,1]-q[:,0,1])*(q[:,2,0]-q[:,0,0]); vis=(q[...,0].min(1)<1000)&(q[...,0].max(1)>-1000)&(q[...,1].min(1)<580)&(q[...,1].max(1)>-580)
        if not vis.any(): return
        C=A.mean(1); eye=np.array([s.S.cam[0],s.S.cam[1],s.S.cam[2]-F]); fl=np.where((n*(eye-C)).sum(1)<0,-1.,1.); n=n*fl[:,None]; back=(np.sign(sg)*g.sgn*(-1 if mirror else 1)<0)
        lam=lambda m:amb+(1-amb)*np.maximum(0,m@s.L); l=lam(n); l0=lam(N0) if N0 is not None else .72; sd=np.clip(l/l0,.22,shmax); sd=1+(sd-1)*1.12; sd=np.clip(sd,shmin,shmax)
        warm=np.clip(sd[:,None],0,2)*np.where(sd[:,None]>1,np.array([1.03,1.,.94]),1)+(np.minimum(sd,1)[:,None]-1)*np.array([-.02,-.04,-.10])
        ga,gc,gx,gw=s.glow
        if ga>0: gl=np.maximum(0,n@np.array([-.90,-.18,-.39]))**1.5; f=1/(1+np.maximum(0,(q[...,0].mean(1)-gx)/gw)**2); warm=warm*(1-.25*ga*f[:,None])+np.array(gc)[None]*(ga*gl*f)[:,None]
        nb=g.nb; ok=nb>=0; n2=n[np.maximum(nb,0)]; C2=C[np.maximum(nb,0)]; dt=np.clip((n[:,None]*n2).sum(-1),-1,1); an=np.degrees(np.arccos(dt))/70.; rg=np.where((n[:,None]*(C2-C[:,None])).sum(-1)<0,1.,-1.); fo=np.where(ok&(an>.02),np.clip(an,0,1.2)*rg,rimedge*(~ok))
        hv=np.broadcast_to(np.asarray(hgt,float),(len(P),)); ov=np.broadcast_to(np.asarray(op,float),(len(P),)); od=(order if order is not None else 0)+relief*0+(-C[:,2])*1e-3; ix=np.argsort(od,kind='stable'); ix=ix[vis[ix]]; m=len(ix); d=np.empty((m,3,22),'f4'); q=q[ix]
        d[...,0]=q[...,0]/960*q[...,2]; d[...,1]=-q[...,1]/540*q[...,2]; d[...,2]=0; d[...,3]=q[...,2]; d[...,4:6]=UV[T[ix]]; d[...,6:8]=g.V[T[ix]]; d[...,8:11]=g.ed[ix]; d[...,11:14]=fo[ix][:,None]; d[...,14:17]=warm[ix][:,None]; d[...,17]=hv[T[ix]]; d[...,18]=ov[T[ix]]; d[...,19]=back[ix][:,None]; d[...,20]=g.sh[ix][:,None]*1.37+.5; d[...,21]=np.broadcast_to(np.asarray(emb,float),(len(P),))[T[ix]]
        b=c.buffer(d.tobytes()); va=c.vertex_array(s.p,[(b,'4f 2f 2f 3f 3f 3f 4f 1f','pos','uv','ru','ed','fold','shade','mis','emb')]); s.ms.use(); tex.use(0); s.set('tex',0); s.set('hasd',0 if dm is None else 1)
        if dm is not None: dm[0].use(1); s.set('dm',1); s.set('dbox',dm[1])
        for a,v in dict(k=k,tint=tuple(tint),flatc=flat,flatcol=tuple(flatcol),sat=sat,ember=ember,opacity=opacity,crackk=crack,vell=tuple(vell),T=s.S.T,rimk=rimk,mirr=int(tile)).items(): s.set(a,v)
        c.blend_func=(moderngl.ONE,moderngl.ONE_MINUS_SRC_ALPHA); va.render(moderngl.TRIANGLES); va.release(); b.release(); s.n+=m
    def end(s,shadow=1.):
        c=s.c
        c.copy_framebuffer(s.fb,s.ms); s.sf.use(); s.t[1].use(1); p=s.sd; c.blend_func=(moderngl.ONE,moderngl.ZERO)
        for a,v in dict(h0=1,R=(s.S.RW,s.S.RH),s=s.S.ss,L=(-.62,.78)).items():
            if a in p: p[a]=v
        s.vs.render(moderngl.TRIANGLE_STRIP); s.S._cur.use(); s.t[0].use(0); s.st.use(1); p=s.co; p['c0']=0; p['s0']=1; p['k']=shadow; p['R']=(s.S.RW,s.S.RH)
        c.blend_func=(moderngl.ONE,moderngl.ONE_MINUS_SRC_ALPHA); s.va.render(moderngl.TRIANGLE_STRIP)
class Geo:
    """V (n,2) points at rest, T (m,3) facets, sh (m,) number of the shard. Points on a tear must be doubled, one for each shard."""
    def __init__(g,V,T,sh):
        g.V=np.asarray(V,float); g.T=np.asarray(T,int); g.sh=np.asarray(sh,int); A=g.V[g.T]; ar=(A[:,1,0]-A[:,0,0])*(A[:,2,1]-A[:,0,1])-(A[:,1,1]-A[:,0,1])*(A[:,2,0]-A[:,0,0]); g.sgn=np.where(ar<0,-1.,1.); g.ed=np.zeros((len(g.T),3,3)); E={}; g.nb=np.full((len(g.T),3),-1)
        for i in range(3): L=np.linalg.norm(A[:,(i+1)%3]-A[:,(i+2)%3],axis=1)+1e-6; g.ed[:,i,i]=np.abs(ar)/L
        for f,t in enumerate(g.T):
            for i in range(3):
                a,b=t[(i+1)%3],t[(i+2)%3]; key=(min(a,b),max(a,b))
                if key in E: f2,j=E.pop(key); g.nb[f,i]=f2; g.nb[f2,j]=f
                else: E[key]=(f,i)
        g.vs=np.zeros(len(g.V),int); g.vs[g.T.ravel()]=np.repeat(g.sh,3)
def tearmap(c,geo,res=.8,pad=0,img=None):
    """distance (rest units) of every point to the edge of its shard, as a texture"""
    V=geo.V; x0,y0=V.min(0); x1,y1=V.max(0); w,h=int((x1-x0)*res)+1,int((y1-y0)*res)+1; lab=np.zeros((h+2,w+2),np.int32)
    for i in np.unique(geo.sh):
        for t in geo.T[geo.sh==i]: cv2.fillConvexPoly(lab,np.round((V[t]-[x0,y0])*res*16).astype(np.int32)+16,int(i)+1,shift=4)
    ed=np.zeros(lab.shape,np.uint8); ed[:,1:]|=(lab[:,1:]!=lab[:,:-1]); ed[1:]|=(lab[1:]!=lab[:-1]); ed[0]=ed[-1]=1; ed[:,0]=ed[:,-1]=1
    if not pad: ed[:2]=0          # the upper edge of a sheet is its painted outline, not a tear
    if img:
        al=cv2.resize(cv2.imread(img,-1)[...,3],(w,h),interpolation=cv2.INTER_AREA); ed[1:-1,1:-1]|=(al<128).astype(np.uint8)
    d=cv2.distanceTransform(1-ed,cv2.DIST_L2,5)/res if ed.any() else np.full(lab.shape,999.,np.float32); d=cv2.GaussianBlur(np.minimum(d,400),(0,0),1.8)[1:-1,1:-1].astype('f4'); t=c.texture((d.shape[1],d.shape[0]),1,np.ascontiguousarray(d).tobytes(),dtype='f4'); t.repeat_x=t.repeat_y=False; return t,(x0,y0,x1-x0,y1-y0)
def sheet(box,panel,row,shard,seed,slant=.18,rows_cut=(),tears=None,jag=.22,coast=0.):
    """a crumple pattern over box=(x0,y0,x1,y1): crease columns about panel wide (they lean, wander and are not parallel), rows about row high, torn into shards about shard wide (or at the x of tears). rows_cut: heights at which it is torn across as well.
    Returns Geo with .sig (n,) up/down of every point, .col, .rowi"""
    r=np.random.RandomState(seed); x0,y0,x1,y1=box; xs=[x0]
    while xs[-1]<x1-panel*.6: xs.append(xs[-1]+panel*r.choice([.55,.8,1.,1.25,1.6]))
    xs[-1]=x1; xs=xs if len(xs)>2 else [x0,(x0+x1)/2,x1]; nc=len(xs); nr=max(2,int(round((y1-y0)/row))+1); ys=np.linspace(y0,y1,nr); xs=np.array(xs); G=np.zeros((nr,nc,2)); lean=np.cumsum(r.normal(0,1,nc))*.35; lean=(lean-lean.mean())*slant; w=np.gradient(xs)
    for j in range(nr):
        G[j,:,0]=xs+np.clip(lean,-.5,.5)*(ys[j]-(y0+y1)/2)*(.6 if nr>2 else 1)+r.normal(0,jag*.8,nc)*w*(0<j<nr-1 or nr<=2); G[j,:,1]=ys[j]+(r.normal(0,jag,nc)*(y1-y0)/(nr-1) if 0<j<nr-1 else 0)
        G[j,:,0]=np.maximum.accumulate(G[j,:,0]+np.arange(nc)*1e-3); G[j,0,0]=x0; G[j,-1,0]=x1
        for i in range(1,nc): G[j,i,0]=max(G[j,i,0],G[j,i-1,0]+w.min()*.25)
    if coast:
        q=np.cumsum(r.normal(0,1,nr)); q=(q-q.max())/max(np.ptp(q),1e-6)*coast; G[:,-1,0]=x1+q; G[:,-2,0]=np.minimum(G[:,-2,0],G[:,-1,0]-panel*.35)
        for i in range(nc-3,0,-1): G[:,i,0]=np.minimum(G[:,i,0],G[:,i+1,0]-panel*.2)
    if tears is None:
        cut=[]; x=x0
        while x<x1-shard*.7: x+=shard*r.uniform(.65,1.35); cut.append(x)
    else: cut=list(tears)
    cc=sorted({int(np.argmin(abs(xs-c))) for c in cut}-{0,nc-1}); rc=sorted({int(np.argmin(abs(ys-c))) for c in rows_cut}-{0,nr-1}); cs=np.searchsorted(cc,np.arange(nc-1),side='right'); rs=np.searchsorted(rc,np.arange(nr-1),side='right')
    ns=(len(cc)+1); V=[];T=[];sh=[];sig=[];ids={}; am=(.45+.55*r.rand(nr,nc)); sg=np.where(np.arange(nc)%2==0,1.,-1.)[None]*am+r.normal(0,.22,(nr,nc)); jx=r.normal(0,1,(nr,nc,2))
    J=[]
    for j in range(nr-1):
        for i in range(nc-1):
            s=rs[j]*ns+cs[i]
            def vid(a,b):
                k=(s,a,b)
                if k not in ids: ids[k]=len(V); V.append(G[a,b]); sig.append(sg[a,b]); J.append(jx[a,b])
                return ids[k]
            a,b,c,d=vid(j,i),vid(j,i+1),vid(j+1,i),vid(j+1,i+1)
            T+= [(a,b,c),(b,d,c)] if r.rand()<.5 else [(a,b,d),(a,d,c)]; sh+=[s,s]
    g=Geo(V,T,sh); g.sig=np.array(sig); g.jit=np.array(J); g.box=box; g.ns=ns*(len(rc)+1); g.sc=np.array([g.V[g.vs==i].mean(0) if (g.vs==i).any() else (0,0) for i in range(g.ns)]); g.sb=np.array([g.V[g.vs==i][:,1].max() if (g.vs==i).any() else 0 for i in range(g.ns)]); g.sw=np.array([np.ptp(g.V[g.vs==i][:,0]) if (g.vs==i).any() else 1 for i in range(g.ns)]); q=np.random.RandomState(seed+77); g.rnd=q.rand(g.ns,6); return g
