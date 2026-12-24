"""s16 THE GEOMETER. Smooth things come from tl.py (one clock for 2D and 3D); the plaster is rendered by render3d.py; paper lives here at 8 poses a second."""
from kit import *
import numpy as np, skia, os, sys
sys.path.insert(0,'scenes/s16'); import tl, solid, give
from tl import cl, sm, s3
DUR=29.5
VEL=(0xE9/255*1.143,0xDD/255*1.055,0xC0/255*.998)      # measured against the first frame of s17
# Two clocks. t = the scene on screen. T = the clock everything in tl.py and the plaster frames were made on. WARP says which T is shown at t.
WARP=[(0,0),(.4,.85),(2.75,4.5),(3.4,5.25),(5.3,8.75),(9.15,12.80),(10.4,16.55),(10.72,17.25),(11.35,17.90),(tl.S0,26.15),(tl.G2-1e-4,26.15),(tl.G2,29.72),(29.5,31.0)]
# From G0 to G2 the giving has its own clock: T = 100 + t (see tl.py). give.py holds the acting.
NOW=[0.]      # screen clock of this frame
def W(t): return tl.pl(t) if tl.S0<=t<tl.G2 else float(np.interp(t,[a for a,_ in WARP],[b for _,b in WARP]))
_kstep=step
def step(T): return W(_kstep(NOW[0]))      # paper keeps its 8 poses a second on the screen, whatever the other clock does
SPEC=np.array([(1.,.10,.06),(1.,.42,.05),(.85,.80,.08),(.18,.95,.22),(.06,.75,.85),(.12,.35,1.),(.50,.10,.95)]); SPEC=SPEC/SPEC.sum(0)
WAVE='''
uniform vec3 C,rt,up,fw,ex,ey,ez; uniform float FF,wt,LAM,ring,cont,amp,lvl,only; uniform vec2 s0,s1,s2; uniform vec3 AA; uniform vec3 sp[7];
float hh(vec2 q){ float h=0.; vec2 S[3]=vec2[3](s0,s1,s2); for(int j=0;j<3;j++){ vec2 d=q-S[j]; float r=sqrt(dot(d,d)+.0025); h+=AA[j]*sin(6.2831853*r/LAM-wt)/(1.+1.5*r);} return h; }
vec4 image(vec2 p){
 vec3 d=fw+(rt*p.x+up*p.y)*540./FF; float cn=dot(C,ez),dn=dot(d,ez); float s=-cn/dn; vec3 P=C+d*s; vec2 q=vec2(dot(P,ex),dot(P,ey));
 for(int i=0;i<5;i++){ float h=amp*hh(q); s=(h-cn)/dn; P=C+d*s; q=vec2(dot(P,ex),dot(P,ey)); }
 vec2 S[3]=vec2[3](s0,s1,s2); vec3 o=vec3(0); float W=R.y/1080.; float asum=AA.x+AA.y+AA.z; float px=length(vec2(length(dFdx(q)),length(dFdy(q))))*.7071*W;   // world units per 1080p pixel
 for(int i=0;i<7;i++){ float k=float(3-i); float lam=LAM*(1.+(.0062-.0030*cont)*k); float psi=0.; float L=0.;
  for(int j=0;j<3;j++){ float r=length(q-S[j]); float ph=r/lam-wt/6.2831853; psi+=AA[j]*sin(6.2831853*ph); float w=max(1.25,.0062*r/max(px,1e-6)*.62); float e=abs(fract(ph-.25+.5)-.5)*lam/max(px,1e-6)/w; L+=AA[j]*exp(-e*e)*pow(1.25/w,.62)/(1.+.05*r); }
  psi/=max(asum,1e-3); float fw_=max(length(vec2(dFdx(psi),dFdy(psi))),1e-4)*W; float cell=clamp((psi-lvl)/fw_*.8+.5,0.,1.); cell*=.34+.66*smoothstep(lvl,1.,psi);
  o+=sp[i]*(L*ring+cell*cont); }
 float far=exp(-pow(length(q)/5.2,4.)); float disc=mix(1.,smoothstep(2.02+.02,2.02-.02,length(q)),only); return vec4(o*far*disc,1.); }'''
ROOM='''uniform float k,n; uniform vec2 c; vec4 image(vec2 p){ float r=length((p-c)*vec2(.62,.9)); float g=exp(-r*r*1.15); vec3 a=mix(vec3(.0165,.0165,.0185),vec3(.060,.060,.064),g*k); a=mix(a,vec3(.026,.036,.046),n); return vec4(a,1); }'''
DRAIN='''uniform sampler2D pic; uniform float Rb,sw,ink,raw; uniform vec3 vel;
float lobe(vec2 u,float f,float z){ return fbm3(vec3(u*f,z))*2.-1.; }
vec4 image(vec2 p){ float r=length(p)*540.; float th=atan(p.y,p.x); 
 float ta=th+ink*1.1*log(max(r/max(Rb,1.),.05)); vec2 u=vec2(cos(ta),sin(ta));      // the arms trail behind as it turns
 float n=smoothstep(-.6,.7,lobe(u,1.1,raw*.5)); float arms=0.; for(int i=0;i<9;i++){ float a0=float(i)*.698+1.7*sin(float(i)*7.3); float d=abs(mod(ta-a0+3.14159,6.28318)-3.14159); float l=.35+.65*fract(sin(float(i)*12.7)*43.1); arms+=l*exp(-d*d/(.0035+.02*fract(sin(float(i)*4.1)*91.7))); }
 float B=Rb*(1.+ink*(.22*(n-.5)+1.25*arms*smoothstep(0.,.35,raw))); float g=max(fwidth(r-B),1e-3); float a=clamp((B-r)/g+.5,0.,1.);
 float x=clamp(r/clamp(Rb,1.,1100.),0.,1.4); float t2=th+sw*(1.-x*.55); float rr=pow(x,mix(1.,.80,ink))*1100.; vec2 q=vec2(cos(t2),sin(t2))*rr/540.; vec2 uv=vec2(q.x/(16./9.),q.y)*.5+.5; vec3 c=(uv.x<0.||uv.y<0.||uv.x>1.||uv.y>1.)?vec3(.018):textureLod(pic,uv,clamp(log2(1100./max(Rb,1.))-.3,0.,3.)).rgb;
 c=mix(c,vec3(.012,.010,.010),smoothstep(.25,.95,raw)); return vec4(c,a); }'''
def soft_line():
    x=np.linspace(-1,1,64); a=np.exp(-(x*3.2)**2); im=np.zeros((64,4,4),np.uint8); im[...,:3]=255; im[...,3]=(a[:,None]*255).astype(np.uint8); return im
from kit.hands import fists
def setup(S):
    d='assets/cut/fool/'; S.fool=Puppet(S,d+'motley'); S.inkf=fists(S,Puppet(S,d+'outline'),'outline'); S.island=S.tex('assets/cut/s16/island_fold.png'); S.ln=S.tex(soft_line(),key='ln')
    S.marE=Puppet(S,'assets/cut/fool/marotte_short')
    S.hc=S.fool.parts['h_compass']; S.hct=S.tex(d+'motley/'+S.hc['img']); S.hcp=S.tex(d+'motley/h_compass_plain.png')
    # ---- the paint of the solid, as points
    rng=np.random.default_rng(3); V,Q,UV=solid.load(); N=104000; A=V[Q]; e1=A[:,1]-A[:,0]; e2=A[:,3]-A[:,0]; ar=np.linalg.norm(np.cross(e1,e2),axis=1); f=rng.choice(len(Q),N,p=ar/ar.sum()); a,b=rng.random((2,N,1)); B=lambda T:(1-a)*(1-b)*T[f,0]+a*(1-b)*T[f,1]+a*b*T[f,2]+(1-a)*b*T[f,3]
    P=B(A); uv=B(UV[Q]); nr=P/np.linalg.norm(P,axis=1,keepdims=True); m=solid.release_map(); n=m.shape[0]; ix=np.clip((uv[:,0]*(n-1)).astype(int),0,n-1); iy=np.clip(((1-uv[:,1])*(n-1)).astype(int),0,n-1); T=solid.rel_time(m[iy,ix])
    land=np.asarray(Image_open(LAND()).convert('RGB').resize((1024,1024)))/255.; col=land[np.clip(((1-uv[:,1])*1023).astype(int),0,1023),np.clip((uv[:,0]*1023).astype(int),0,1023)]
    # ring places: evenly on the crests of the first wave
    lam=tl.LAM; k=np.arange(1,20); w=k/k.sum(); kk=rng.choice(k,N,p=w); order=np.argsort(kk,kind='stable'); th=np.zeros(N); pos=0
    for q in k: c=int((kk==q).sum()); th[order[pos:pos+c]]=2*np.pi*(np.arange(c)+rng.random(c)*.25)/max(c,1)+rng.random(); pos+=c
    xy0,_=tl.project(P@solid.turn(0.).T,0.); d0=np.hypot((xy0[:,0]-150)/1.,(xy0[:,1]-14)/2.2); w0=(P@solid.turn(0.).T)[:,1]<-.05; ii=np.nonzero((d0<42)&w0)[0]; ii=ii[np.argsort(d0[ii]+rng.random(len(ii))*30)][:900]; T=T.copy(); T[ii]=np.linspace(0,1,len(ii))**.80*1.30-.15; S.early=ii[:60]; S.hot=np.zeros(N); S.hot[ii]=np.linspace(1,0,len(ii))      # frame 1: the first grains leave the seam
    rr=rng.random((4,N)); rr[0,S.early]=1.3; rr[2,S.early]=.80+.18*rng.random(60); S.pt=dict(P=P,n=nr,T=T,col=col,k=kk,th=th,r=rr,pin=rng.normal(size=(N,3)))
    S._last=None
def Image_open(p):
    from PIL import Image; return Image.open(p)
def LAND(): return next(p for p in('assets/plates/s15/land.jpg','assets/plates/s16/land.jpg','out/frames/s02_7.50.png') if os.path.exists(p))
D3='out/frames3d/s16/'
PL='''uniform sampler2D pic; uniform float z,hk,op,ct; uniform vec2 off; uniform vec4 dk; uniform float mr,on; uniform vec3 oc,gz; uniform float FF; uniform vec2 anc;
vec4 image(vec2 p){ vec2 q=(p*vec2(540.,-540.)-off)/z; vec2 px=1./vec2(1920.,1080.),uv=q*px+.5; vec4 c=texture(pic,uv); float a=c.a; vec3 b=PRE; vec3 mx=b; if(mr>=0.) for(int i=0;i<8;i++){ float an=float(i)*.7854; vec4 e=texture(pic,uv+vec2(cos(an),sin(an))*2.3*px); if(e.a>.9) mx=max(mx,e.rgb/e.a); if(mr>0.){ e=texture(pic,uv+vec2(cos(an+.39),sin(an+.39))*mr*px); if(e.a>.9) mx=max(mx,min(e.rgb/e.a,vec3(1.35)*max(mx,vec3(.02)))); } }
 float sl=0.,sa=0.; for(int i=-3;i<=3;i++)for(int j=-3;j<=3;j++){ vec4 e=texture(pic,uv+vec2(i,j)*4.*px); sl+=dot(e.rgb,vec3(.3,.59,.11)); sa+=e.a; } float ab=sa/49.;
 b=mix(b,mx,.8*hk*step(0.,mr)); b=(b-.5)*ct+.5; float L=clamp((sl/max(sa,1e-3)-.5)*ct+.5,0.,1.); float hs=smoothstep(.45,.9,ab); float L1=clamp(dot(b,vec3(.3,.59,.11)),0.,1.);
 vec2 s0=p*vec2(540.,-540.),s=s0-anc; float w1=.5+.5*sin(6.28318*(s.y*.80+s.x*.42+L*58.)/7.5); float w2=.5+.5*sin(6.28318*(s.y*.55-s.x*.75-L*40.)/7.5);      // two sets of ruled lines that bend with the light on the form
 float d1=clamp((.80-L)*1.25,0.,.92),d2=0.;      // one set of lines only, nothing crosses
 float ink=max(smoothstep(d1+.16,d1-.16,w1)*step(.02,d1),smoothstep(d2+.16,d2-.16,w2)*step(.02,d2));
 if(on>0.){      // THE GREAT EYE: circles round the pupil, like the rings an engraver cuts on a globe. They lie on the ball itself (the true sphere, met by the ray of sight) and turn with it.
  vec3 d=normalize(vec3(p.x*540.,FF,p.y*540.)); float b0=dot(oc,d),q2=dot(oc,oc)-b0*b0; float in_=1.-smoothstep(1.068,1.080,sqrt(q2)); if(in_>0.){
   float la; vec3 N=normalize(oc*-1.+d*(b0-sqrt(max(0.,1.0-q2)))); la=acos(clamp(dot(N,gz),-1.,1.)); if(q2>1.) la+=(sqrt(q2)-1.)*1.2;
   float ph=la*52.+(fbm3(N*2.3)-.5)*.55; float tri=abs(fract(ph)-.5)*2.; float aw=clamp(1.9*fwidth(ph),.10,1.); float dk1=clamp((.86-L)*1.16,0.,.80); dk1*=smoothstep(.0,.06,dk1);
   float i1=clamp((dk1-tri)/aw+.5*smoothstep(0.,.12,dk1),0.,1.); i1=mix(i1,dk1,smoothstep(.38,.62,fwidth(ph))); i1*=smoothstep(.56,.60,la); ink=mix(ink,i1,in_*on); } }

 float g=fbm3(vec3(q*.012,1.)),g2=fbm3(vec3(q*.11,4.)); vec3 pap=vec3(1.05,1.0,.90)*(.90+.13*g+.10*g2); vec3 e=pow(L1,.80)*pap*1.06; e*=1.-ink*.66*hs; b*=1.; vec2 dd=(s0-dk.xy)/dk.z; e*=1.-dk.w*exp(-dot(dd,dd)); return vec4(mix(b,e,hk),a*op); }'''
def ball(t):
    """the great eye for the shader: is it there, its centre seen from the lens (right, forward, up), where the pupil looks"""
    if not(t>90 and NOW[0]<tl.S1): return dict(on=0.,oc=(0.,9.,0.),gz=(0.,-1.,0.),FF=1.)
    E=tl.root(t); C=tl.CB; g=tl.ry(tl.tilt(t)*tl.D2R)@(tl.eye_rot(t)@np.array([0,-1.,0])); return dict(on=1.,oc=tuple(float(v) for v in E-C),gz=tuple(float(v) for v in g),FF=float(tl.FB))
def dark(S,t):      # the plaster behind his open hand steps back: x, y, size, how much
    if not(t>90 and NOW[0]<tl.S1): return (0.,0.,1.,0.)
    return (-20.,150.,210.,.62)
ZOOM=[(10.2,(1.,0,0)),(11.25,(1.52,-250,30)),(11.85,(1.56,-300,50)),(12.4,(1.60,330,-20)),(12.85,(1.62,370,-40)),(13.6,(1.45,150,0)),(16.3,(1.32,0,0)),(17.0,(1.30,0,0)),(17.85,(1.,0,0))]
def plaster(S,t,op=1.,**fx):
    f=int(round(t*24)) if t>90 else min(int(round(t*24)),628); p=None
    if 29.5<t<90: f=3077      # the last picture of the wide shot stays while everything is drawn into the dot
    for g in(0,-1,1,-2,2,-3,3):
        for m in('hi','lo'):
            q=f'{D3}{m}/{f+g:05d}.png'
            if os.path.exists(q): p=q; break
        if p: break
    hf=f'{D3}half/{int(t*24+1e-6):05d}.png'
    if abs((t*24)%1-.5)<=.25 and os.path.exists(hf): p=hf      # between two frames, where the clock runs slowly
    kf=int(round(NOW[0]*24))
    if tl.KN0*24<=kf<=tl.KN1*24:      # the third form, rendered near the lens
        for g in(0,-1,1,-2,2,-3,3,-4,4):
            q=f'{D3}knot/{kf+g:05d}.png'
            if os.path.exists(q): p=q; break
    nw=False
    if 427<=f<=455 and t<90:      # the ball and the first wings, without the grid
        for g in(0,-1,1):
            q=f'{D3}nw/{f+g:05d}.png'
            if os.path.exists(q): p=q; nw=True; break
    if not p: return
    if S._last and S._last[0]!=p: S._last[1].release(); S._texs.pop('plaster',None); S._last=None
    if not S._last: S._last=(p,S.tex(Image_open(p).convert('RGBA'),key='plaster'))
    kn=p.startswith(D3+'knot')
    if t<5.4: S.sprite(S._last[1],0,0,w=1920,opacity=op,**{**dict(contrast=1.10,bright=1.0),**fx}); return
    z,ox,oy=(float(v) for v in tl.keys(t,ZOOM)); an=(ox,oy)
    if kn: an=tuple(tl.kz(NOW[0])[1:]); z,ox,oy=1.,0.,0.
    S.shader(PL.replace('PRE','c.rgb/max(c.a,1e-3)'),dict(pic=S._last[1],z=z,anc=tuple(float(v) for v in (tl.project(tl.root(t),t)[0] if t>17.9 else an)),off=(ox,oy),op=float(op),ct=1.10,dk=dark(S,t),mr=-1. if t>=tl.NOWIRE or kn or nw else 0.,**ball(t),hk=float(tl.ramp(t,9.2,10.4)*(1-.25*tl.ramp(t,17.9,19.)))))
def line(S,a,b,w=2.,col=(1,1,1),op=1.,blend='add'):
    """a perfect line of light; w = visible width in pixels"""
    a,b=np.asarray(a,float),np.asarray(b,float); d=b-a; L=np.hypot(*d)
    if L<.5 or op<=0: return
    S.sprite(S.ln,*((a+b)/2),scale=1.,sx=L/4,sy=w*3.2/64,rot=math.degrees(math.atan2(d[1],d[0])),opacity=op,tint=col,blend=blend)
def light(S,a,b,op=1.,w=1.7,sp=1.3):
    """white line whose edges fall apart into colour, with a breath of glow"""
    a,b=np.asarray(a,float),np.asarray(b,float); d=b-a; L=np.hypot(*d)
    if L<.5 or op<=0: return
    n=np.array([-d[1],d[0]])/L*sp
    line(S,a-n,b-n,w,(1.,.22,.12),op*.75); line(S,a,b,w,(.45,1.,.50),op*.75); line(S,a+n,b+n,w,(.20,.35,1.),op*.75); line(S,a,b,w*8,(.55,.65,1.),op*.07)
def arc_light(S,c,r,a0,a1,op=1.,w=1.7,sp=1.3):
    n=max(2,int(abs(a1-a0)*r/1.0)); a=np.linspace(a0,a1,n)[:,None]; u=np.concatenate([np.cos(a),np.sin(a)],1)
    for q,c3 in((-sp,(1.,.22,.12)),(0,(.45,1.,.50)),(sp,(.20,.35,1.))): S.points(np.asarray(c)+u*(r+q),w*2.6,(*c3,op*.42),blend='add')
# ------------------------------------------------------------------ 0-5 the paint lets go
def paint_points(S,t):
    p=S.pt; T=p['T']; on=(t>T)&(t<6.1); 
    if not on.any() or NOW[0]<.02: return      # frame 0 is scene 15's last picture, untouched; on frame 1 the first grains are off the seam
    P,n,T,c,k,th=p['P'][on],p['n'][on],T[on],p['col'][on],p['k'][on],p['th'][on]; r=p['r'][:,on]; pin=p['pin'][on]; a=(t-T)[:,None]
    ang=np.array([solid.angle(x) for x in np.linspace(0,6,601)]); A=np.interp(T,np.linspace(0,6,601),ang); slow=1-np.exp(-1.1*a[:,0]); A=A-slow*(1.1+.9*r[1]); QQ=solid.frame(); rad=1+(.95+1.0*r[0][:,None])*(1-np.exp(-1.25*a))
    X=P*rad+pin*.05*np.minimum(a,1.5)+np.stack([np.sin(3*P[:,1]+t+6*r[2]),np.cos(2.6*P[:,2]+t*.8),np.sin(2.8*P[:,0]-t*.9)],-1)*.10*np.minimum(a,2); ca,sa=np.cos(A),np.sin(A); X=X@QQ; X=np.stack([ca*X[:,0]-sa*X[:,1],sa*X[:,0]+ca*X[:,1],X[:,2]],-1)@QQ.T
    rr=tl.LAM*(k+.25+tl.OM*t/(2*np.pi)-tl.OM*5.2/(2*np.pi)//1-1); rr=np.maximum(rr,0.); G=np.stack([rr*np.cos(th),0*rr,rr*np.sin(th)],-1)
    t1=np.maximum(T+.9,4.75+.75*r[3]); u=np.clip((t-(t1-1.25))/1.25,0,1); u=(u*u*u*(u*(u*6-15)+10))[:,None]; X=X*(1-u)+G*u; xy,d=tl.project(X,t); hid=(X[:,1]>.0)&(np.hypot(X[:,0],X[:,2])<.72*solid.size(t))&(u[:,0]<.3)
    w=np.clip((u-.15)/.7,0,1); li=X/(np.linalg.norm(X,axis=1,keepdims=True)+1e-6)@np.array([[-.545],[-.633],[.550]]); li=.42+.85*np.clip(.25+.75*li,0,1)**1.3; col=np.clip(c*1.12*li,0,1.2)*(1-w)+np.array([.86,.90,1.])*w;      # the cloud is lit from the same side as the solid
    ht=(S.hot[on]*np.exp(-a[:,0]/1.1))[:,None]; col=col*(1-ht)+np.array([1.45,1.15,.70])*ht      # the first grains catch the light
    al=np.minimum(a[:,0]*8,1)*(1-tl.ramp(t,5.45,6.05))*(.95-.25*w[:,0]); al=np.where(hid,0,al); sz=(2.5+4.2*r[2]**5+1.0*ht[:,0])*(tl.cam(t)[4]/d/266.7)*(1-.15*u[:,0]); o=np.argsort(-d); S.points(xy[o],sz[o]*1.35,np.concatenate([col,al[:,None]],1)[o])
# ------------------------------------------------------------------ 5-10 waves
def waves(S,t,op):
    C,r,u,f,F=tl.cam(t); R,_=tl.main_pose(t); (a,b,c),A=tl.sources(t); k=tl.ramp(t,6.5,8.0)
    S.shader(WAVE.replace('uniform vec3 sp[7];','const vec3 sp[7]=vec3[7](%s);'%','.join('vec3(%.4f,%.4f,%.4f)'%tuple(x) for x in SPEC)),dict(C=tuple(C),rt=tuple(r),up=tuple(u),fw=tuple(f),ex=tuple(R[:,0]),ey=tuple(R[:,1]),ez=tuple(R[:,2]),FF=float(F),wt=tl.OM*t,LAM=tl.LAM,s0=a,s1=b,s2=c,AA=tuple(A),ring=float(tl.ramp(t,5.3,6.0)*(1.05-.80*k)),cont=float(.92*tl.ramp(t,6.2,7.0)),lvl=float(.965-.20*k),only=float(tl.ramp(t,8.7,9.6)),amp=float(.075*tl.ramp(t,7.9,8.9))),opacity=op,blend='add')
# ------------------------------------------------------------------ the Fool
ARR=[(17.9,-8.2),(20.2,0.)]
def fool_place(t,p):
    """screen point of his feet and his height; the camera is smooth, he is not"""
    x=float(tl.keys(p,[(17.45,-8.),(19.75,0.)],lambda u:1-(1-cl(u))**2.2)); bob=.07*math.sin(p*2.1)+.05*math.sin(p*3.4+1); fade=1-tl.ramp(p,20,23)*.75; up=58.*tl.ramp(p,22.2,23.1); W=tl.FOOL+[x,0,bob*fade+x*.05]; xy,d=tl.project(W,t); return xy[0],xy[1]-up,tl.FOOLH*tl.cam(t)[4]/d,(2.2*math.sin(p*1.9)+1.4*math.sin(p*3.1))*fade
def fool_pose(p):
    w=lambda f,a,s=0:a*math.sin(p*f+s)
    bal=dict(armL=104+w(9,20),foreL=16+w(7,14),armR=-24+w(8,16,1),foreR=-12+w(6,10),torso=w(5,6),head=w(4,6,2),h_compass=40,legL=13+w(5,6),legR=-9-w(5,6))
    still=dict(armL=12,foreL=6,armR=14,foreR=64,h_compass=-78,head=-13,torso=-3)
    back=dict(still,head=-16,torso=-7,armL=30,root=(0,-7,0))
    cat=dict(still,head=9,torso=2); tee=dict(armL=116,foreL=14,armR=-112,foreR=-16,h_compass=118,head=-4,torso=0,legL=15,legR=-15)
    up=dict(armL=10,foreL=8,armR=-48,foreR=-70,h_compass=118,head=-9,torso=0); look=dict(armL=10,foreL=8,armR=-55,foreR=-100,h_compass=155,head=16,torso=-5); up1=dict(armL=10,foreL=8,armR=-34,foreR=-118,h_compass=152,head=-10,torso=-3); give=dict(armL=-14,foreL=-6,armR=112,foreR=-6,h_compass=-44,head=-12,torso=14,root=(0,6,0)); empty=dict(give,armR=106,foreR=-10,head=-18); down=dict(armL=8,foreL=4,armR=6,foreR=14,head=-12,torso=-2); shock=dict(armL=128,foreL=16,armR=-22,foreR=-30,head=-14,torso=-10,legL=12,legR=-16,root=(0,0,-6))
    K=[(18,bal),(20.1,bal),(20.4,still),(21.6,still),(21.75,back),(22.6,back),(22.85,still),(23.35,still),(23.6,cat),(23.95,cat),(24.2,tee),(26.05,tee),(26.35,up),(26.7,up),(26.9,look),(27.38,look),(27.52,up1),(27.86,up1),(28.0,give),(28.34,give),(28.45,empty),(29.05,empty),(29.2,down),(29.5,down),(29.65,shock)]
    P=keys(p,K,smooth) if p>=18 else bal; P={a:(b if isinstance(b,tuple) else float(b)) for a,b in P.items()}; P=add(P,dangle(p,.55 if p<20.4 else .16))
    sx=-1 if 26.85<=p<27.40 else .42 if 26.68<p<26.85 or 27.40<=p<27.46 else 1
    if sx!=1: P['head']=(P['head'],0,0,sx,1)      # he turns his face away from the eye, to the compass
    if 24.02<p<FRONT: r=P.get('root',(0,0,0)); P['root']=(*(r if isinstance(r,tuple) else (r,0,0)),.40,1)      # the paper turns over
    if p>=FRONT: h=P['head']; P['head']=(h[0] if isinstance(h,tuple) else h,0,0,-1,1)
    return P
FRONT=24.15      # measured, he turns his front to us: from here the Compass hand is on the side of the eye
def fool_face(p):
    f=pick(p,[(0,'worry'),(19.4,'shock'),(20.2,'wonder'),(20.9,'stare'),(21.75,'shock'),(22.5,'wonder'),(23.5,'curious'),(24.1,'worry'),(24.6,'curious'),(25.4,'wonder'),(26.25,'wonder'),(26.875,'sad'),(27.46,'wonder'),(27.9,'calm'),(28.6,'calm'),(28.9,'happy'),(29.5,'wonder'),(29.65,'shock')]); sw={}
    if 20.2<=p<21.75 or 22.5<=p<23.5 or 27.46<=p<28.75 or 28.9<=p<29.5: sw={'eyes':'up'}
    if 26.85<=p<27.40: sw={'eyes':'right'}
    if 24.6<=p<25.0: sw={'eyes':'left'}
    if 25.0<=p<25.4: sw={'eyes':'right'}
    if any(a<=p<a+b for a,b in((21.0,.125),(24.5,.125),(27.13,.055))): sw={'eyes':'closed'}
    return f,sw
PAINT=(24.95,26.1)
HAND={n:dict(tint=(.979,.933,.822)) for n in('foreL','foreR','foreLo','foreRo')}      # the paper of the forearms is a little greyer than the body: brought to one paper
def late(): return NOW[0]>=tl.S0
def ink_fool(S,x,y,h,p,t,**fx):
    """the drawn Fool, from the giving on: crown and all"""
    f,sw=give.face(p); has=p<give.LAY; return S.inkf.draw(x,y,h,t=t,pose=give.pose(p),face=f,swap=sw,seed=5,jitter=1. if h>250 else .5,show=('crown',) if has else('crown','openR'),hide=('handR',) if has else(),parts_fx=HAND,**{**dict(tint=(.93,.90,.83)),**fx})
def fool_late(S,t):
    s=NOW[0]; p=_kstep(s)
    if s<tl.S1:
        x,y,h=give.PLACE; M=ink_fool(S,x,y,h,p,t); rot=0.
        if p<give.LAY: S.sprite_m(S.hct,M['h_compass'],glint=.35,emit=.08,shadow=.35,shadow_off=(4,7),shadow_blur=7); S.inkf.draw(x,y,h,t=t,pose=give.pose(p),seed=5,hide=set(S.inkf.parts)-{'handR'},tint=(.93,.90,.83))
    else:
        W=tl.FOOL+[0,0,.02*math.sin(p*2.1)]; tt=t if t>90 else 129.; xy,d=tl.project(W,tt); x,y=xy; h=tl.FOOLH*tl.cam(tt)[4]/d; rot=1.2*math.sin(p*1.9); M=ink_fool(S,x,y,h,p,t,rot=rot)
    S.fm=(x,y,h,rot,M); return M
def fool(S,t):
    if late(): return fool_late(S,t)
    p=step(t); x,y,h,rot=fool_place(t,p); pose=fool_pose(p); face,sw=fool_face(p); g=cl((p-PAINT[0])/(PAINT[1]-PAINT[0])); k=dict(t=t,pose=pose,face=face,swap=sw,flip=p<FRONT,rot=rot,seed=5,jitter=1. if h>250 else .5); isl=h*.80
    if g<1: S.sprite(S.island,x,y,w=isl,rot=rot*1.2,anchor=(.60,.455),dissolve=cl(g*1.1),dissolve_col=(.75,.70,.60),bright=.95,opacity=1-s3(cl(g*2.7-.30)))
    ink=dict(tint=(.93,.90,.83),parts_fx=HAND); allp=set(S.fool.parts)
    if g>0: S.inkf.draw(x,y,h,hide=('handR',),show=('crown',),**k,**ink)
    if g<1: M=S.fool.draw(x,y,h,rim=.25,dissolve=g*1.0,dissolve_col=(1.,.96,.86),hide=('handR',),show=('crown',),**k)
    else: M=S.fool.solve(x,y,h,pose,p<FRONT,rot,1.,k['jitter'],5,t)
    S.sprite_m(S.hct,M['h_compass'],glint=.35,emit=.08)
    if g>0: S.inkf.draw(x,y,h,hide=allp-{'handR'},**k,**ink)
    if g<1: S.fool.draw(x,y,h,dissolve=g,dissolve_col=(1.,.96,.86),hide=allp-{'handR'},**k)
    S.fm=(x,y,h,rot,M); return M
def flakes(S,t):
    """the paint, leaving"""
    if late(): t=26.15+(NOW[0]-tl.S0)*.8      # the last of it still falls past him in the close shot
    if not 24.9<t<28 or NOW[0]>tl.S0+1.6: return
    if not hasattr(S,'fk'):
        from PIL import Image; rng=np.random.default_rng(8); C=[]; 
        x,y,h,rot=fool_place(25.5,25.5); M=S.fool.solve(x,y,h,fool_pose(25.5),False,rot,1.,0,5,25.5); buf=Image.new('RGBA',(1920,1080))
        for n in sorted(S.fool.parts,key=lambda n:S.fool.parts[n].get('z',0)):
            q=S.fool.parts[n]
            if q.get('grp'): continue
            im=Image.open(os.path.join(S.fool.dir,q['img'])).convert('RGBA'); m=np.linalg.inv(np.array([[1,0,960],[0,1,540],[0,0,1.]])@M[n]); buf.alpha_composite(im.transform((1920,1080),Image.AFFINE,tuple(m[:2].ravel()),Image.BILINEAR))
        a=np.asarray(buf); yy,xx=np.nonzero(a[...,3]>200); i=rng.choice(len(xx),7000); X=np.stack([xx[i]-960.,yy[i]-540.],1); c=a[yy[i],xx[i],:3]/255.; j=c.max(1)-c.min(1)>.10; X,c=X[j],c[j]; r=rng.random((4,len(X))); n=(X[:,1]-X[:,1].min())/np.ptp(X[:,1]); S.fk=dict(X=X,c=c,T=PAINT[0]+(PAINT[1]-PAINT[0])*(.10+.55*n+.35*r[0]),r=r,at=fool_place(25.5,25.5)[:3])
    k=S.fk; a=t-k['T']; on=(a>0)&(a<2.2); 
    if not on.any(): return
    a=a[on]; r=k['r'][:,on]; X=k['X'][on].copy(); x,y,h=S.fm[:3]; s=h/k['at'][2]; X=(X-np.array(k['at'][:2]))*s; X[:,0]+=s*(-26*a*(.4+r[1])-22*a*a*r[2]+7*np.sin(5*a+6*r[3])); X[:,1]+=s*(30*a*(r[2]-.35)+70*a*a*(.5+r[1])); al=np.clip(1-a/(1.1+1.1*r[3]),0,1)*(1-tl.ramp(NOW[0],tl.S0+.8,tl.S0+1.55)); S.points(X+np.array([x,y]),(3.6+5*r[1]**2)*s,np.concatenate([k['c'][on]*1.15,al[:,None]],1))
# ------------------------------------------------------------------ measuring, after Villard
def measure(S,t):
    lt=late(); s=NOW[0]
    if lt and s>tl.LEAVE+1.1 or not lt and t<23.3: return
    x,y,h,rot,M=S.fm; hx,hy=x+.012*h,y-.872*h; R=.122*h; top=y-1.0*h; hw=.5*h; TR=[(x,top),(x+.40*h,y),(x-.40*h,y)]; SQ=[(x-hw,y),(x-hw,top),(x+hw,top),(x+hw,y)]; out=(1-tl.ramp(t,28.5,29.2))*(1-.74*tl.ramp(t,26.1,26.8)); pen=None; ex=tl.ramp(t,25.25,25.95)
    if lt: out=.21*(1-tl.ramp(s,tl.LEAVE,tl.LEAVE+1.1))
    a=tl.ramp(t,23.62,24.15,0,1,s3); 
    if a>0: a0=-math.pi/3; a1=a0+2*math.pi*a; arc_light(S,(hx,hy),R,a0,a1,out*.95); pen=(hx+R*math.cos(a1),hy+R*math.sin(a1)) if t<24.2 else None
    def poly(pts,t0,t1,op,w):
        k=tl.ramp(t,t0,t1,0,1,s3)*len(pts); q=None
        for i in range(len(pts)):
            f=cl(k-i)
            if f<=0: break
            A,B=np.array(pts[i]),np.array(pts[(i+1)%len(pts)]); light(S,A,A+(B-A)*f,op,w); q=tuple(A+(B-A)*f)
        return q
    q=poly(TR,24.22,24.72,out*.85,1.6); pen=q if 24.2<=t<24.78 else pen
    q=poly(SQ,24.78,25.32,out*.85,1.6); pen=q if 24.78<=t<25.4 else pen
    if ex>0:      # the thinner lines that follow by themselves
        o=out*.30*ex
        for A,B in(((x,top),(x,y)),((x-hw,y),(x+hw,top)),((x+hw,y),(x-hw,top)),((x-hw,(y+top)/2),(x+hw,(y+top)/2))):
            A,B=np.array(A),np.array(B); c=(A+B)/2; light(S,c+(A-c)*ex,c+(B-c)*ex,o,1.1,.8)
        for (cx,cy),s0 in(((x-hw,y),-math.pi/2),((x+hw,y),-math.pi),((x-hw,top),0),((x+hw,top),math.pi/2)): arc_light(S,(cx,cy),.16*h,s0,s0+math.pi/2*ex,o*1.1,1.1,.8)
        arc_light(S,(x,(y+top)/2),hw,-math.pi/2-math.pi*ex,-math.pi/2+math.pi*ex,o*.9,1.1,.8)
    light(S,(x-hw-4000*ex**2,y),(x+hw+4000*ex**2,y),out*.22*ex,1.2,.8) if ex>0 and not lt else None
    on=tl.ramp(t,23.30,23.62)*(1-tl.ramp(t,25.32,25.62))
    if on>0:
        E=tl.root(t)+tl.ry(tl.tilt(t)*tl.D2R)@(tl.eye_rot(t)@np.array([0,-1.0,0])); e,_=tl.project(E,t); tgt=np.array(pen if pen is not None else (hx+R*.5,hy-R*.866)); q=e+(tgt-e)*(tl.ramp(t,23.30,23.62) if t<24 else 1.); fade=1-tl.ramp(t,25.32,25.62); light(S,e,q,.62*fade,1.3,1.1); S.points([q],[26],(.8,.9,1.,.55*fade),blend='add'); S.points([q],[9],(1.6,1.6,1.7,fade),blend='add')
# ------------------------------------------------------------------ the compass goes home
def ring_place(t):
    th=tl.ry(tl.tilt(t-.3)*tl.D2R*.6); home,dh=tl.project(th@tl.halo_at(tl.HOME)+tl.root(t),t); return th,home,dh,1.02*tl.cam(t)[4]/dh/S_H[0]
S_H=[1170.]
import os as _os
LIE,BIG,UP=float(_os.environ.get('LIE','22')),1.9,float(_os.environ.get('UP','0'))   # the Compass lies along the ring: upright it reads as a letter A
def upright(S,xy,s,a=0.):
    w,H=S.hct.size; r=math.radians(a); c,q=math.cos(r)*s,math.sin(r)*s; px,py=w*.42,H*.45; return np.array([[c,-q,xy[0]-(c*px-q*py)],[q,c,xy[1]-(q*px+c*py)],[0,0,1.]])
def compass(S,t):
    S_H[0]=float(S.hct.size[1]); empty_place(S,t); s=NOW[0]
    if s<give.LAY: return
    if s<tl.S1:      # on the open hand, then in the air
        M=give.compass_matrix(s,S.hct.size,S.inkf,S.fm[4]); on=1-tl.ramp(s,tl.LEAVE,tl.LEAVE+.5); S.sprite_m(S.hct,M,glint=.35+.2*(1-on),emit=.08+.10*(1-on),shadow=.45*on,shadow_off=(4,7+22*(1-on)),shadow_blur=6+14*(1-on)); return
    th,home,dh,sh=ring_place(t); F=tl.cam(t)[4]; dt=s-tl.SCL
    u=1-(1-cl((s-tl.S1)/(tl.SCL-.09-tl.S1)))**2.4; off=0. if dt>=0 else (1-u)*2.55*F/dh+7*F/dh/84.; S.sprite_m(S.hcp,upright(S,home+np.array([0,off-UP*S_H[0]*sh*BIG]),sh*BIG*(1+.18*(1-u)),LIE-7*(1-u) if dt<0 else LIE),glint=.6,emit=.14+1.1*math.exp(-max(0,dt)/.28)*(dt>=0))
    if dt>=0:   # click: the ring closes, light runs round it
        k=math.exp(-dt/.30); g=tl.ramp(dt,0,.18)
        for sg in(-1,1):
            an=tl.HOME+sg*np.linspace(.115,.115-.075*g,30); L,_=tl.project(np.stack([tl.HALO_R*np.cos(an),an*0+1.7,tl.HALO_R*np.sin(an)],-1)@th.T+tl.root(t),t); S.points(L,3.2,(.9,.88,.8,.9),blend='add')
        S.points([home],[620],(1.,.86,.55,.60*k),blend='add'); S.points([home],[190],(1.,.92,.70,.55*k),blend='add'); an=np.linspace(0,2*np.pi,1400); w2=np.exp(-((np.abs(((an-tl.HOME+np.pi)%(2*np.pi))-np.pi)-dt*5.2)/.35)**2); L,_=tl.project(np.stack([(tl.HALO_R+.3)*np.cos(an),an*0+1.75,(tl.HALO_R+.3)*np.sin(an)],-1)@th.T+tl.root(t),t); S.points(L,7,np.concatenate([np.tile([1.4,1.25,.95],(1400,1)),(w2*.55)[:,None]],1),blend='add')
def empty_place(S,t):
    """the gap in the ring has the shape of the Compass: something is missing there"""
    if t<19.7 or late() and not tl.S1<=NOW[0]<tl.SCL: return
    th,home,dh,sh=ring_place(t); o=tl.ramp(t,19.7,20.4); pu=.5+.5*math.sin(tl.tp(t)*3.4-1.2); hi=math.exp(-((t-20.95)/.30)**2)+.5*late()
    S.sprite_m(S.hcp,upright(S,home-np.array([0,UP*S_H[0]*sh*BIG]),sh*BIG,LIE),flat=1.,flatcol=(.62,.66,.78),opacity=o*(.20+.14*pu+.45*hi)); S.points([home],[230],(.55,.62,.85,o*(.05+.05*pu+.22*hi)),blend='add')
def eye_light(S,t):
    if t<20.3: return
    E=tl.root(t)+tl.ry(tl.tilt(t)*tl.D2R)@(tl.eye_rot(t)@np.array([0,-.90,0])); e,d=tl.project(E,t); F=tl.cam(t)[4]; k=F/d; o=tl.lids(t)*tl.ramp(t,20.35,20.9); S.points([e],[k*3.4],(.80,.86,1.,.045*o),blend='add'); S.points([e],[k*7.5],(.60,.72,1.,.028*o),blend='add')
    if late() and NOW[0]<tl.S1:      # close: he sees himself in the eye, and the Compass leaving him
        s=NOW[0]; p=_kstep(s); x,y,h=S.fm[:3]; q=np.array([-250.,40.])-e; q=q/np.hypot(*q); hh=k*.50; c=e+q*k*.10+np.array([0,hh*.42]); kk=hh/h; op=.46*tl.lids(t)**2
        with S.group(opacity=op):
            M=ink_fool(S,c[0],c[1],hh,p,t,edge=0.)
            if p<give.LAY: S.sprite_m(S.hct,M['h_compass'],emit=.1); S.inkf.draw(c[0],c[1],hh,t=t,pose=give.pose(p),seed=5,jitter=.5,hide=set(S.inkf.parts)-{'handR'},tint=(.93,.90,.83))
            else: m=give.compass_matrix(s,S.hct.size,S.inkf,S.fm[4]); T=np.array([[kk,0,c[0]-kk*x],[0,kk,c[1]-kk*y],[0,0,1.]]); S.sprite_m(S.hct,T@m,emit=.1,opacity=1-tl.ramp(s,tl.LEAVE+.55,tl.LEAVE+.95))
        k2=tl.ramp(s,20.75,21.10)*(s<21.62)*(tl.lids(t)/.92)**2
        if k2>0: at=e+np.array([88.,-8.]); S.sprite_m(S.hct,upright(S,at,215./S.hct.size[1],-9.),sat=0.,tint=(.80,.90,1.12),contrast=1.25,opacity=.52*k2,emit=.05); S.points([at],[430],(.55,.65,.95,.17*k2),blend='add')      # a ghost of the real thing, never a sign or a letter
        k3=(s>=21.62)*(1-tl.ramp(s,23.35,23.75))*min(1.,tl.lids(t)/.92)**2
        if k3>0:      # THE HINGE: the eye blinks, and where the Compass was stands his Marotte, the only red in this world. It knows what he really misses
            at=e+np.array([84.,112.]); S.points([at-np.array([0,105.])],[420],(1.,.30,.16,.11*k3),blend='add')
            with S.group(opacity=.90*k3): S.marE.draw(at[0],at[1],236,t=p,pose=dict(head=-7 if p<22.25 else -11,earL=8,earR=-8,crest=6),jitter=0,swap=dict(eyes='left',brows='sad',mouth='wobble'),tint=(1.,.95,.93),sat=1.12,emit=.10,edge=0.)
        return
    if late(): return
    if 21.8<t<28.7:      # he is in its eye
        x,y,h,_,_=S.fm; q=np.array([x,y-.5*h])-e; q=q/np.hypot(*q); p=step(t); c=e+q*k*.17; f,sw=fool_face(p); hh=k*.30; op=.42*o*tl.ramp(t,21.8,22.6)*(1-tl.ramp(t,28.35,28.65)); g=cl((p-PAINT[0])/(PAINT[1]-PAINT[0])); kw=dict(t=t,pose=fool_pose(p),face=f,flip=p>=FRONT,seed=5,jitter=0,rot=-math.degrees(math.atan2(q[0],q[1]))*.25)
        (S.fool if g<.6 else S.inkf).draw(c[0],c[1]+hh*.5,hh,show=('compass',) if g<.6 else (),opacity=op,**kw)
# ------------------------------------------------------------------
def world(S,t):
    S.shader(ROOM,dict(k=float(tl.ramp(t,8.6,10.6)*(.75+.25*tl.ramp(t,17,20))),c=(0.,.05),n=float(1-tl.ramp(t,0,2.4))))
    if t<5.35: plaster(S,t,contrast=1+.10*tl.ramp(t,0,2.4))
    if t<6.1: paint_points(S,t)
    w=tl.ramp(t,5.25,5.9)*(1-tl.ramp(t,8.95,9.75))
    if w>0 and t<9.0: waves(S,t,w)
    if 8.7<=t: plaster(S,t,tl.ramp(t,8.75,9.5))
    if 9.0<=t<9.75: waves(S,t,w)
    if t>=17.45: eye_light0(S,t); fool(S,t); flakes(S,t); measure(S,t); eye_light(S,t); compass(S,t)
def eye_light0(S,t): pass
STOP=29.72; DR=1.0
def page(S):
    """the page of the next scene, drawn by scene 17's own code with its own first camera: the cut is the same picture"""
    if not hasattr(S,'pg'):
        try: sys.path.append('scenes/s17'); import world as w17; S.pg=(w17.World(S),w17.Z0)
        except Exception as e: print('s17 page not available, flat page instead:',e); S.pg=None
    if S.pg:
        S.camera(0,0,0,S.pg[1])
        try: S.pg[0].page(0.,None,night=0.); return
        except Exception as e: print('s17 page not available, flat page instead:',e); S.pg=None
        finally: S.camera(0,0,0,1)
    S.shader('uniform vec3 vel; vec4 image(vec2 p){ return vec4(vel,1.); }',dict(vel=VEL))
def draw(S,t):
    NOW[0]=t; t=W(t)
    S.post.update(paper=0.,vig=.22,vcol=(.5,.5,.55),bloom=.42,thresh=.94,grain=.020,contrast=1.,sharpen=.12)
    if t<2.4: z=1-tl.ramp(t,0,2.4); S.post.update(paper=.18*z,vig=.22+.18*z,bloom=.42-.30*z,contrast=1+.03*z,sharpen=.10*z,vcol=tuple(np.array([.5,.5,.55])*(1-z)+np.array([.34,.36,.40])*z))      # out of the light of scene 15
    if t<29.72 or t>90 and NOW[0]<27.48: world(S,t); return
    def full_stop():       # the compass, home again, draws one circle round the pupil
        th,home,dh,_=ring_place(t); F=tl.cam(t)[4]; tip=home+np.array([0,.5*F/dh]); e,d=tl.project(np.array([0,-.858,0]),t); r=.535*F/d+5; a=tl.ramp(NOW[0],27.66,28.19,0,1,s3); q=e+np.array([0,-r]); u=tl.ramp(NOW[0],27.48,27.66); a1=-math.pi/2+2*math.pi*a; pen=e+r*np.array([math.cos(a1),math.sin(a1)]); o=1-tl.ramp(NOW[0],tl.G2,tl.G2+.12)
        light(S,tip,(tip+(q-tip)*u) if a<=0 else pen,.7*o,1.4,1.2)
        if a>0: arc_light(S,e,r,-math.pi/2,a1,o,2.2,1.6); S.points([pen],[34],(.85,.92,1.,.7*o),blend='add')
    if t>90: world(S,t); full_stop(); return
    e=cl((t-STOP)/DR); S.post.update(vig=.35*e,vcol=(.42,.30,.22),grain=.022,bloom=.42*(1-e),thresh=1.02,sharpen=.12*e,paper=.30*e)      # at the end: the grade of scene 17's first frame
    if e<1:
        with S.group(keep=True) as g: world(S,t); full_stop()
        page(S); q=e; Rb=14+(1420-14)*(1-ease_io(q,2.1))**1.45; S.shader(DRAIN,dict(pic=g['tex'],Rb=float(Rb),sw=float(2.6*q**1.6),ink=float(min(1,q*7)*(1-tl.ramp(q,.68,.95))),raw=float(q),vel=VEL))
    else:
        page(S); w=t-(STOP+DR); r=14*(1+.22*math.exp(-w*13)*math.sin(w*34)); S.shader('uniform float r; uniform vec3 vel; vec4 image(vec2 p){ float a=clamp((r-length(p)*540.)/1.05*(R.y/1080.)+.5,0.,1.); return vec4(vec3(.030,.026,.028),a); }',dict(r=float(r)))
