"""s16 THE GEOMETER. Smooth things come from tl.py (one clock for 2D and 3D); the plaster is rendered by render3d.py; paper lives here at 8 poses a second."""
from kit import *
import cv2
import numpy as np, skia, os, sys
sys.path.insert(0,'scenes/s16'); import tl, solid, act
from tl import cl, sm, s3
DUR=29.0
# AFTER THE FIRST VIEWING OF THE WHOLE FILM (24 December, 15:10): two shots, see act.shot. Two clocks: t = the scene on screen, T = the clock the plaster frames were made on (tl.W_ turns t into T; from the cut into the close shot on T = 100 + plaster second).
NOW=[0.]      # screen clock of this frame
def W(t): return tl.W_(t)
S0=tl.S0; _kstep=step
SPEC=np.array([(1.,.10,.06),(1.,.42,.05),(.85,.80,.08),(.18,.95,.22),(.06,.75,.85),(.12,.35,1.),(.50,.10,.95)]); SPEC=SPEC/SPEC.sum(0)
WAVE='''
uniform vec3 C,rt,up,fw,ex,ey,ez; uniform float FF,wt,LAM,ring,cont,amp,lvl,only,fr; uniform vec2 s0,s1,s2; uniform vec3 AA; uniform vec3 sp[7];
float hh(vec2 q){ float h=0.; vec2 S[3]=vec2[3](s0,s1,s2); for(int j=0;j<3;j++){ vec2 d=q-S[j]; float r=sqrt(dot(d,d)+.0025); h+=AA[j]*sin(6.2831853*r/LAM-wt)/(1.+1.5*r);} return h; }
vec4 image(vec2 p){
 vec3 d=fw+(rt*p.x+up*p.y)*540./FF; float cn=dot(C,ez),dn=dot(d,ez); float s=-cn/dn; vec3 P=C+d*s; vec2 q=vec2(dot(P,ex),dot(P,ey));
 for(int i=0;i<5;i++){ float h=amp*hh(q); s=(h-cn)/dn; P=C+d*s; q=vec2(dot(P,ex),dot(P,ey)); }
 vec2 S[3]=vec2[3](s0,s1,s2); vec3 o=vec3(0); float W=R.y/1080.; float asum=AA.x+AA.y+AA.z; float px=length(vec2(length(dFdx(q)),length(dFdy(q))))*.7071*W;   // world units per 1080p pixel
 for(int i=0;i<7;i++){ float k=float(3-i); float lam=LAM*(1.+(.0062-.0030*cont)*k); float psi=0.; float L=0.;
  for(int j=0;j<3;j++){ float r=length(q-S[j]); float ph=r/lam-wt/6.2831853; psi+=AA[j]*sin(6.2831853*ph); float w=max(1.25,.0062*r/max(px,1e-6)*.62); float e=abs(fract(ph-.25+.5)-.5)*lam/max(px,1e-6)/w; L+=AA[j]*exp(-e*e)*pow(1.25/w,.62)/(1.+.05*r)*smoothstep(fr,fr-.30,r); }
  psi/=max(asum,1e-3); float fw_=max(length(vec2(dFdx(psi),dFdy(psi))),1e-4)*W; float cell=clamp((psi-lvl)/fw_*.8+.5,0.,1.); cell*=.34+.66*smoothstep(lvl,1.,psi);
  o+=sp[i]*(L*ring+cell*cont); }
 float far=exp(-pow(length(q)/5.2,4.)); float disc=mix(1.,smoothstep(2.02+.02,2.02-.02,length(q)),only); return vec4(o*far*disc,1.); }'''
ROOM='''uniform float k,n; uniform vec2 c; vec4 image(vec2 p){ float r=length((p-c)*vec2(.62,.9)); float g=exp(-r*r*1.15); vec3 a=mix(vec3(.0165,.0165,.0185),vec3(.060,.060,.064),g*k); a=mix(a,vec3(.026,.036,.046),n); return vec4(a,1); }'''
def soft_line():
    x=np.linspace(-1,1,64); a=np.exp(-(x*3.2)**2); im=np.zeros((64,4,4),np.uint8); im[...,:3]=255; im[...,3]=(a[:,None]*255).astype(np.uint8); return im
from kit.hands import fists
def setup(S):
    d='assets/cut/fool/'; S.fool=fists(S,Puppet(S,d+'motley')); S.inkf=fists(S,Puppet(S,d+'outline'),'outline'); S.island=S.tex('assets/cut/s16/island_fold.png'); S.ln=S.tex(soft_line(),key='ln')
    S.big={}; S.marE=Puppet(S,'assets/cut/s16/marotte')      # her own copy without the pale border: cut_marotte.py
    S.cp={n:S.tex(f'assets/cut/fool/compass/{n}.png') for n in('legA','legB','joint')}
    S.hc=S.fool.parts['h_compass']; S.hct=S.tex(d+'motley/'+S.hc['img']); S.hcp=S.hct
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
PL='''uniform sampler2D pic; uniform float z,hk,op,ct; uniform vec2 off; uniform vec4 dk,dk2; uniform float mr,on; uniform vec3 oc,gz; uniform float FF; uniform vec2 anc;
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

 float g=fbm3(vec3(q*.012,1.)),g2=fbm3(vec3(q*.11,4.)); vec3 pap=vec3(1.05,1.0,.90)*(.90+.13*g+.10*g2); vec3 e=pow(L1,.80)*pap*1.06; e*=1.-ink*.66*hs; b*=1.; vec2 dd=(s0-dk.xy)/dk.z; float qd=dot(dd,dd); e*=1.-dk.w*exp(-(dk.w>.9?qd*qd:qd)); dd=(s0-dk2.xy)/dk2.z; e*=1.-dk2.w*exp(-dot(dd,dd)); return vec4(mix(b,e,hk),a*op); }'''
def ball(t):
    """the great eye for the shader: is it there, its centre seen from the lens (right, forward, up), where the pupil looks"""
    if t<90: return dict(on=0.,oc=(0.,9.,0.),gz=(0.,-1.,0.),FF=1.)
    E=tl.root(t); C=tl.CB; g=tl.ry(tl.tilt(t)*tl.D2R)@(tl.eye_rot(t)@np.array([0,-1.,0])); return dict(on=1.,oc=tuple(float(v) for v in E-C),gz=tuple(float(v) for v in g),FF=float(tl.FB))
def dark(S,t):      # the plaster behind the great hand steps back: x, y, size, how much
    if t<90 and NOW[0]>7.3: x,y,h,_=act.wide(NOW[0]); k=tl.ramp(NOW[0],tl.GO0+.1,tl.GO1); return x+30.,y-.40*h,h*(.80-.10*k),.80*tl.ramp(NOW[0],7.3,8.2)+.17*k      # black and quiet round him while he is measured
    return (0.,0.,1.,0.) if t<90 else (260.,250.,430.,.62*tl.ramp(NOW[0],act.HIN,act.HARR))
def dark2(t):
    """the lower right wing has a hard step in its edge: it hangs in the shade; from GO1 on so does the long arm, until it is needed"""
    if t>90 or NOW[0]<6.9: return (0.,0.,1.,0.)
    s=NOW[0]; return tuple(float(v) for v in tl.keys(s,[(6.9,(150.,130.,150.,0.)),(7.3,(170.,190.,170.,.80)),(8.0,(323.,440.,266.,.80)),(tl.GO0,(323.,450.,266.,.80)),(tl.GO1,(540.,310.,350.,.74))]))
_im={}
def pic(p):
    if p not in _im:
        while len(_im)>5: _im.pop(next(iter(_im)))
        a=np.asarray(Image_open(p).convert('RGBA'))
        if '/hi/' in p.replace(os.sep,'/'):
            f=int(os.path.basename(p)[:5])
            if 18.9*24<f<700: a=nohands(a,f/24)
        _im[p]=a
    return _im[p]
def nohands(a,T):
    """version 1 let the being hold out two hands from the start. Now its hand is seen once only, in the close shot: here they are taken out of the picture"""
    m=np.zeros((1080,1920),np.uint8)
    for sp in tl.parts_spec():
        if sp[3] not in('palm','finger'): continue
        P=tl.part((sp[0],20,40,*sp[3:]) if sp[3]=='palm' else (sp[0],12,24,*sp[3:]),T)
        if P is None: continue
        xy,d=tl.project(P.reshape(-1,3),T); q=np.round((xy.reshape(*P.shape[:2],2)+[960,540])*8).astype(np.int32); Q=np.stack([q[:-1,:-1],q[1:,:-1],q[1:,1:],q[:-1,1:]],2).reshape(-1,4,2)
        for z in Q: cv2.fillConvexPoly(m,z,255,cv2.LINE_8,3)
    if not m.any(): return a
    m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13))); a=a.copy(); a[m>0]=0; return a
ZOOM=tl.ZOOM
_ls={}
def frames(d):
    if d not in _ls: _ls[d]=np.array(sorted(int(f[:5]) for f in os.listdir(D3+d) if f.endswith('.png') and 'tmp' not in f)) if os.path.isdir(D3+d) else np.array([],int)
    return _ls[d]
def two(d,x):
    """the two frames round number x and the weight of the second"""
    a=frames(d); k=int(np.searchsorted(a,x)); k=max(1,min(len(a)-1,k)); u=cl((x-a[k-1])/(a[k]-a[k-1])); return f'{D3}{d}/{a[k-1]:05d}.png',f'{D3}{d}/{a[k]:05d}.png',float(u)
def one(d,x): a=frames(d); return f'{D3}{d}/{a[np.abs(a-x).argmin()]:05d}.png',None,0.
def frame_of(t):
    """the plaster picture for this moment: one file, or two with a weight (where the clock runs slowly)"""
    s=NOW[0]
    if s>=tl.LID0: return (*one('li2' if len(frames('li2'))>20 else 'lid',cl((s-tl.LID0)/(tl.LID1-tl.LID0))*tl.NLID),'lid')
    if t>90: return (*two('hi',t*24),'hi')
    if s>=tl.SCR0 and not tl.C1-1e-6<=s<tl.QOK and len(frames('scr')): return (*(two if s>tl.GO1+.2 or 9.25<s<tl.GO0 else one)('scr',s*24),'clo' if tl.C0<=s<tl.C1 else 'scr')      # round 2: real frames, one for every picture on the screen
    if tl.C0<=s<tl.C1: return (*one('clo',(s-tl.C0)*24),'clo')
    if s>=tl.C1:
        return (*(two if s>tl.GO1+.2 else one)('q',t*240),'q')
    return (*one('hi',t*24),'hi')
def plaster(S,t,op=1.,**fx):
    p,p2,u,kind=frame_of(t)
    if not p: return
    key=(p,p2 if u>.02 else None,round(u,2) if u>.02 else 0)
    if S._last and S._last[0]!=key: S._last[1].release(); S._texs.pop('plaster',None); S._last=None
    if not S._last:
        a=pic(p)
        if key[1] and p2!=p:
            b=pic(p2); A=cv2.multiply(a[...,3].astype('f4'),1-u); B=cv2.multiply(b[...,3].astype('f4'),u); al=A+B; c=(a[...,:3]*A[...,None]+b[...,:3]*B[...,None])/np.maximum(al,1e-3)[...,None]; a=np.dstack([c,al]).clip(0,255).astype(np.uint8)
        S._last=(key,S.tex(np.ascontiguousarray(a),key='plaster'))
    if t<5.4: S.sprite(S._last[1],0,0,w=1920,opacity=op,**{**dict(contrast=1.10,bright=1.0),**fx}); return
    z,ox,oy=1.,0.,0.; u=cl((NOW[0]-tl.C0)/(tl.C1-tl.C0)); hk=tl.ramp(9.6,9.2,10.4); hk=hk+(1-hk)*tl.ramp(u,0,.7) if kind=='clo' else tl.ramp(t,9.2,10.4)*(1-.25*tl.ramp(t,17.9,19.))      # hk: how much of the engraver
    S.shader(PL.replace('PRE','c.rgb/max(c.a,1e-3)'),dict(pic=S._last[1],z=z,anc=tuple(float(v) for v in (tl.project(tl.root(t),t)[0] if t>16. else (0.,0.))),off=(ox,oy),op=float(op),ct=1.10,dk=dark(S,t),dk2=dark2(t),mr=-1. if t>16. else 0.,**ball(t),hk=float(hk)))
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
    S.shader(WAVE.replace('uniform vec3 sp[7];','const vec3 sp[7]=vec3[7](%s);'%','.join('vec3(%.4f,%.4f,%.4f)'%tuple(x) for x in SPEC)),dict(C=tuple(C),rt=tuple(r),up=tuple(u),fw=tuple(f),ex=tuple(R[:,0]),ey=tuple(R[:,1]),ez=tuple(R[:,2]),FF=float(F),wt=tl.OM*t,LAM=tl.LAM,s0=a,s1=b,s2=c,AA=tuple(A),ring=float(tl.ramp(t,5.3,6.0)*(1.05-.80*k)),cont=float(.92*tl.ramp(t,6.2,7.0)),lvl=float(.965-.20*k),fr=1e3,only=float(tl.ramp(t,8.7,9.6)),amp=float(.075*tl.ramp(t,7.9,8.9))),opacity=op,blend='add')
# ------------------------------------------------------------------ the Fool: poses, faces and times are in act.py
HAND={n:dict(tint=(.979,.933,.822)) for n in('foreL','foreR','foreLo','foreRo')}      # the paper of the forearms is a little greyer than the body: brought to one paper
def shine(t):
    """the light of what he sees, on him: warm from the painted ball, cold and restless from the waves, white from the plaster"""
    p=_kstep(t); return tuple(float(v) for v in keys(p,[(0,np.array([.86,.78,.68])),(1.6,np.array([.86,.78,.70])),(2.9,np.array([.70,.76,.92])),(4.4,np.array([.74,.79,.92])),(5.1,np.array([.92,.90,.86])),(6.7,np.array([1.,.98,.94]))])*(1+.07*math.sin(p*9.)*tl.ramp(p,2.2,2.9)*(1-tl.ramp(p,4.5,5.1))*np.array([1,-.6,-.3])))
def fall(S,t,g):
    """the light of the ball, the waves and the plaster falls on him and on his land from the right: the rings themselves run over him"""
    T=W(t); k=1-tl.ramp(t,8.6,tl.GO0)
    if k<=0: return
    x,y,h,_=act.wide(t); c=tl.keys(t,[(.1,(.55,.40,.22)),(1.5,(.50,.40,.26)),(2.8,(.22,.31,.55)),(4.3,(.25,.33,.52)),(5.0,(.50,.47,.41)),(6.6,(.36,.34,.31))])*k*(1+.12*math.sin(_kstep(t)*8.)*tl.ramp(t,2.2,2.8)*(1-tl.ramp(t,4.5,5.)))
    with S.group(keep=True) as l:
        S.points([(x+.62*h,y-.62*h)],[1.5*h],(*(float(v) for v in c),.62),blend='add')
        w=wave_op(T)
        if w>0 and T<9.75: waves(S,T,.26*w)      # a breath of the rings on his land and coat; his face stays clear
    S.layer(l,mask=g['tex'],blend='add')
def ink(S,x,y,h,a,t,has,tint=(.93,.90,.83),comp=True,**fx):
    """the drawn Fool; the Compass keeps its gold"""
    kw=dict(t=t,pose=a['pose'],seed=5,jitter=.6); k=dict(face=a['face'],swap=a['swap'],parts_fx={n:dict(tint=tuple(np.array(v['tint'])*np.array(tint)/np.array([.93,.90,.83]))) for n,v in HAND.items()},tint=tint,**fx); sh=('crown',)+a['show']
    if not has: return S.inkf.draw(x,y,h,show=sh+('openR',),**kw,**k)
    M=S.inkf.draw(x,y,h,show=sh,hide=('handR',),**kw,**k)
    if comp: S.sprite_m(S.hct,act.compass(S.inkf,M,a),glint=.35,emit=.08,shadow=(.35 if a['fl']>.8 else .6) if h>600 else 0.,shadow_off=(4,7) if a['fl']>.8 else (1,6),shadow_blur=7 if a['fl']>.8 else 4)
    S.inkf.draw(x,y,h,hide=set(S.inkf.parts)-{'handR'},tint=tint,**kw); return M
def sweep_y(t):
    """how far down the line of light has come (screen)"""
    x,y,h,_=act.wide(t); top=y-1.02*h; low=y+.02*h; end=y+.28*h; return top+(low-top)*tl.ramp(t,act.SW0,act.SW1,0,1,lambda u:cl(u)) if t<act.SW1 else low+(end-low)*cl((t-act.SW1)/(act.SW2-act.SW1))
def colour(S,t,x,y,h,rot,a,kw,fc,tn,**fx):
    M=S.fool.draw(x,y,h,rim=.25,tint=tn,hide=('handR',),show=('crown',)+a['show'],**kw,**fc,**fx); S.sprite_m(S.hct,act.compass(S.fool,M,a),glint=.35,emit=.08,tint=tn); S.fool.draw(x,y,h,tint=tn,hide=set(S.fool.parts)-{'handR'},**kw,**fx); return M
def fool(S,t):
    """the wide shots: in colour on his scrap of land; the line of light goes down over him and leaves him bare; then the land goes"""
    q=act.shot(t); x,y,h,rot=q['place']; a=act.state(t,S.inkf if t>=act.SW1 else S.fool,(x,y,h),rot); tn=shine(t); isl=h*(.98-.10*tl.ramp(t,tl.GO0,tl.GO1)); kw=dict(t=t,pose=a['pose'],rot=rot,seed=5,jitter=.35 if h<300 else .6); fc=dict(face=a['face'],swap=a['swap']); on=t>=act.SW0; S.fm=(x,y,h,rot,None)
    land=lambda: S.sprite(S.island,x,y,w=isl,rot=rot*1.2,anchor=act.ISL,bright=.95,tint=tn)
    if not on:
        if t>=tl.GO0: land(); colour(S,t,x,y,h,rot,a,kw,fc,tn); return
        with S.group(keep=True) as g: land(); colour(S,t,x,y,h,rot,a,kw,fc,tn)
        S.layer(g); fall(S,t,g); return
    ly=sweep_y(t)
    def cut(up):
        def fn(cv): cv.drawRect(skia.Rect.MakeLTRB(-960,-540 if up else ly,960,ly if up else 540),skia.Paint(AntiAlias=True,Color=0xFFFFFFFF))
        return fn
    if t<act.SW2:
        with S.group(keep=True) as m: S.draw2d(cut(False))
        with S.group(keep=True) as g: land()
        S.layer(g,mask=m['tex'])
    if t>=act.SW1: ink(S,x,y,h,a,t,True); return
    with S.group(keep=True) as m1: S.draw2d(cut(True))
    with S.group(keep=True) as g1: ink(S,x,y,h,a,t,True)
    S.layer(g1,mask=m1['tex'])
    with S.group(keep=True) as g2: colour(S,t,x,y,h,rot,a,kw,fc,tn)
    S.layer(g2,mask=m['tex'])
def flakes(S,t):
    """his colour and then his land, leaving like dust where the line of light has passed"""
    if not act.SW0-.1<t<S0+1.0: return
    if not hasattr(S,'fk'):
        from PIL import Image; rng=np.random.default_rng(8); q0=act.SW0; x,y,h,rot=act.wide(q0); a=act.state(q0,S.fool,(x,y,h),rot); M=S.fool.solve(x,y,h,a['pose'],False,rot,1.,0,5,q0); o=[]
        def put(im,m): m=np.linalg.inv(np.array([[1,0,960],[0,1,540],[0,0,1.]])@m); return np.asarray(im.transform((1920,1300),Image.AFFINE,tuple(m[:2].ravel()),Image.BILINEAR))
        buf=Image.new('RGBA',(1920,1300))
        for n in sorted(S.fool.parts,key=lambda n:S.fool.parts[n].get('z',0)):
            q=S.fool.parts[n]
            if q.get('grp') and q['grp']!='openL' or n in('foreL','handL','tasA'): continue
            buf.alpha_composite(Image.fromarray(put(Image.open(os.path.join(S.fool.dir,q['img'])).convert('RGBA'),M[n])))
        im=Image.open('assets/cut/s16/island_fold.png').convert('RGBA'); r=h*.88/im.size[0]
        for A,N,sat in((np.asarray(buf),8000,.10),(put(im,np.array([[r,0,x-act.ISL[0]*r*im.size[0]],[0,r,y-.455*r*im.size[1]],[0,0,1.]])),9000,.0)):
            yy,xx=np.nonzero(A[...,3]>200); i=rng.choice(len(xx),N); X=np.stack([xx[i]-960.,yy[i]-540.],1); c=A[yy[i],xx[i],:3]/255.; j=c.max(1)-c.min(1)>sat; o.append((X[j],c[j]))
        X=np.concatenate([v[0] for v in o]); c=np.concatenate([v[1] for v in o]); sw=np.array([sweep_y(v) for v in np.linspace(act.SW0,act.SW2,400)]); r=rng.random((4,len(X))); T=np.interp(X[:,1],sw,np.linspace(act.SW0,act.SW2,400)); n0=len(o[0][0]); T[n0:]=np.maximum(T[n0:],act.SW1); S.fk=dict(X=X,c=c,T=T+.10*r[0],r=r,at=(x,y,h))
    k=S.fk; a=t-k['T']; on=(a>0)&(a<2.4)
    if not on.any(): return
    a=a[on]; r=k['r'][:,on]; X=k['X'][on].copy(); x,y,h=S.fm[:3]; s=h/k['at'][2]; X=(X-np.array(k['at'][:2]))*s; X[:,0]+=s*(-90*a*(.15+r[1])-30*a*a*r[2]+9*np.sin(5*a+6*r[3])); X[:,1]+=s*(26*a*(r[2]-.5)+60*a*a*(.4+r[1])); al=np.clip(1-a/(1.0+1.3*r[3]),0,1)*(1-tl.ramp(t,S0+.3,S0+1.)); S.points(X+np.array([x,y]),(3.8+6*r[1]**2)*min(s,2.),np.concatenate([k['c'][on]*1.15,al[:,None]],1))
# ------------------------------------------------------------------ measuring, after Villard
def measure(S,t):
    MS=act.MS
    if not MS[0]<=t<act.SW2+.2: return
    x,y,h,rot,_=S.fm; hx,hy=x+.012*h,y-.872*h; R=.135*h; top=y-1.02*h; hw=.51*h; TR=[(x,top),(x+.40*h,y),(x-.40*h,y)]; SQ=[(x-hw,y+.01*h),(x-hw,top),(x+hw,top),(x+hw,y+.01*h)]; out=1-tl.ramp(t,act.SW0,act.SW0+.5); pen=None; W1,SP=4.0,2.6
    a=tl.ramp(t,MS[1],MS[2],0,1,s3)
    if a>0 and out>0: a0=-math.pi/3; a1=a0+2*math.pi*a; arc_light(S,(hx,hy),R,a0,a1,out,W1*.8,SP); pen=(hx+R*math.cos(a1),hy+R*math.sin(a1)) if t<MS[2]+.02 else None
    def poly(pts,t0,t1,op,w):
        k=tl.ramp(t,t0,t1,0,1,s3)*len(pts); q=None
        for i in range(len(pts)):
            f=cl(k-i)
            if f<=0: break
            A,B=np.array(pts[i]),np.array(pts[(i+1)%len(pts)]); light(S,A,A+(B-A)*f,op,w,SP); q=tuple(A+(B-A)*f)
        return q
    q=poly(TR,MS[3],MS[4],out,W1); pen=q if MS[3]<=t<MS[4]+.02 else pen
    q=poly(SQ,MS[5],MS[6],out,W1); pen=q if MS[5]<=t<MS[6]+.02 else pen
    ly=None
    if t>=act.SW0:      # the upper side of the square comes down over him: above it he is bare
        ly=sweep_y(t); k=1-tl.ramp(t,act.SW2-.15,act.SW2+.1); light(S,(x-hw,ly),(x+hw,ly),1.25*k,W1*1.15,SP); S.points([(x,ly)],[(2.3*hw,150)],(.75,.85,1.,.10*k),blend='add'); pen=(x+hw,ly)
    on=tl.ramp(t,MS[0],MS[1])*(1-tl.ramp(t,act.SW2-.2,act.SW2+.1))
    if on>0:
        T=W(t); E=tl.root(T)+tl.ry(tl.tilt(T)*tl.D2R)@(tl.eye_rot(T)@np.array([0,-1.0,0])); e,_=tl.project(E,T)
        if pen is None: pen=(hx+R*.5,hy-R*.866) if t<MS[2] else TR[0] if t<MS[4] else SQ[0] if t<MS[5] else SQ[0]
        q=e+(np.array(pen)-e)*tl.ramp(t,MS[0],MS[1]); light(S,e,q,.75*on,2.4,1.8); S.points([q],[44],(.8,.9,1.,.55*on),blend='add'); S.points([q],[15],(1.6,1.6,1.7,on),blend='add')
# ------------------------------------------------------------------ the eye
def pupil(T):
    """middle of the pupil on the screen, half width, half height, turn"""
    M=tl.ry(tl.tilt(T)*tl.D2R)@tl.eye_rot(T); R=tl.root(T); a=np.linspace(0,2*np.pi,48,endpoint=False); P=np.stack([.52*np.cos(a),a*0-.858,.52*np.sin(a)],-1); xy,_=tl.project(P@M.T+R,T); return xy
def lid_edges(T,op):
    """the rims of the two lids on the screen, left to right"""
    R0=tl.root(T); ti=tl.tilt(T)*tl.D2R; d=tl.look_at(T)-R0; o=[]
    for up,k in((True,.90),(False,.80)):
        az=(np.linspace(0,1,40)-.5)*np.pi*1.02; r=1.063; P=np.stack([r*np.sin(az),-r*np.cos(az),az*0],-1); v=op*k; P=P@tl.rx(-(90*v-(1-v)*.6)*tl.D2R).T*[1,1,1 if up else -1]; P=P@tl.rz(math.atan2(d[0],-d[1])*.55).T@tl.ry(ti).T+R0; o.append(tl.project(P,T)[0])
    return o
def eye_light(S,t):
    T=W(t)
    if T<20.3: return
    E=tl.root(T)+tl.ry(tl.tilt(T)*tl.D2R)@(tl.eye_rot(T)@np.array([0,-.90,0])); e,d=tl.project(E,T); k=tl.cam(T)[4]/d; o=tl.lids(T)*tl.ramp(T,20.35,20.9) if t<S0 else tl.lidk(t)/.92 if t>=tl.LID0 else 1.; S.points([e],[k*3.4],(.80,.86,1.,.045*o),blend='add'); S.points([e],[k*7.5],(.60,.72,1.,.028*o),blend='add')
    if tl.GO0+.3<t<act.LIT:      # it sees him: he stands in its pupil, until she stands there in his place
        x,y,h=S.fm[:3] if t<S0 else act.PLACE; q=np.array([x,y-.5*h])-e; q=q/np.hypot(*q); g=t>=S0; c=e+q*k*(.12 if not g else .02); hh=k*(.42 if not g else .62); a=act.state(t,S.fool); b=t>act.SW0+.5; 
        with S.group(keep=True) as r_: (S.inkf if b else S.fool).draw(c[0],c[1]+hh*.5,hh,t=t,pose=a['pose'],face=a['face'],seed=5,jitter=0,show=('crown','compass')+a['show'],edge=0.)
        S.layer(r_,opacity=float((.50 if not g else .46)*o*tl.ramp(t,tl.GO0+.35,tl.GO1)*(1-tl.ramp(t,act.LIT-.45,act.LIT-.05))))      # drawn first, then thinned as ONE picture
def lit(t):
    """how bright the Marotte stands in the eye"""
    g=t-act.GLOW; return tl.ramp(t,act.LIT,act.LIT+.75),(tl.ramp(g,0,.35)*(1-.75*tl.ramp(g,.55,1.3)) if g>0 else 0.)
def she(S,t):
    """WHAT HE HAS LOST: in the great pupil, red and warm, the only red in this world"""
    a,g=lit(t); a*=cl(tl.lidk(t)/.12) if t>=tl.LID0 else 1.
    if a<=0: return
    T=W(t); P=pupil(T); c=P.mean(0); w=np.ptp(P[:,0])/2; h=np.ptp(P[:,1])/2; L=lid_edges(T,tl.lidk(t)) if t>=tl.LID0 else None
    def hole(cv):
        path=skia.Path(); path.addPoly([skia.Point(*q) for q in (c+(P-c)*.955).tolist()],True)
        if L: q=skia.Path(); q.addPoly([skia.Point(*v) for v in L[0].tolist()+L[1][::-1].tolist()],True); path=skia.Op(path,q,skia.PathOp.kIntersect_PathOp)
        cv.drawPath(path,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF))
    with S.group(keep=True) as m: S.draw2d(hole)
    p=_kstep(t); fl=1+.04*math.sin(p*7.1)
    with S.group(keep=True) as q:
        S.points([c],[[8*w,8*h]],(.012,.008,.012,float(cl(a*1.6))))      # the pupil goes quite dark behind her: no window light beside her cap
        S.points([c+[4,-40]],[1.9*w],(1.,.27,.13,(.34+.34*g)*a*fl),blend='add'); S.points([c+[4,-70]],[1.0*w],(1.,.50,.22,(.20+.20*g)*a),blend='add')
        S.marE.draw(c[0]+act.SHE[0],c[1]+act.SHE[1],act.SHE[2],t=t,pose=dict(head=-6,earL=8+3*math.sin(p*2),earR=-8,crest=6),jitter=0.,seed=2,swap=act.she_face(t),tint=(.96+.05*g,.91+.05*g,.88+.04*g),sat=1.14,emit=.05,edge=0.,opacity=a)
        S.points([[c[0]+6,c[1]+h*.98]],[[w*1.5,h*.95]],(.012,.008,.012,1.)); S.points([[c[0]+6,c[1]+h*1.0]],[[w*1.2,h*.6]],(.012,.008,.012,1.))      # the stick goes down into the dark
    S.layer(q,mask=m['tex'])
    S.points([c],[(5.2+1.6*g)*w],(1.,.26,.12,(.055+.15*g)*a*(tl.lidk(t)/.92 if t>=tl.LID0 else 1.)),blend='add')      # a breath of it outside the eye
# ------------------------------------------------------------------ THE THIRD HAND
def big(S,d,i):
    k=(d,i)
    if k not in S.big: p=f'{D3}{d}/{i:05d}.png'; S.big[k]=S.tex(Image_open(p).convert('RGBA'),key=f'big{d}{i}') if os.path.exists(p) else None
    return S.big[k]
def great_hand(S,t,part='hand'):
    d,i=act.arm_at(t)
    if part=='fing' and (d!='arm' or i<5): return
    q=big(S,'fing3' if part=='fing' else d,i); dx=dy=0.
    if q is None: return
    lm=.34+.66*tl.ramp(t,act.HIN,act.HIN+.55)      # it hangs in the shade until it is needed
    if part=='hand': S.sprite(q,dx,dy,w=1920,anchor=(.5,.5),shadow=.62,shadow_off=(-16,40),shadow_blur=46,shadow_col=(.0,.0,.004))
    T=W(t); S.shader('uniform float LM;\n'+PL.replace('PRE','c.rgb/max(c.a,1e-3)').replace('mix(b,e,hk),a*op','mix(b,e,hk)*LM,a*op'),dict(LM=float(lm),pic=q,z=1.,anc=(tl.HAT[0]+dx,tl.HAT[1]+dy),off=(dx,dy),op=1.,ct=1.10,dk=(0.,0.,1.,0.),dk2=(0.,0.,1.,0.),mr=-1.,on=0.,oc=(0.,9.,0.),gz=(0.,-1.,0.),FF=1.,hk=.72))
def laid(S,t):
    """the Compass in the great palm: it lies where he let go of it, and slides a little deeper when the hand closes"""
    if t<act.OFF: return
    M,sh=act.laid(t,S.inkf); fx=dict(glint=.35,emit=.08)
    if sh<.01: S.sprite_m(S.hct,M,shadow=.60,shadow_off=(1,6),shadow_blur=4,**fx); return
    for n,m in act.legs(M,sh): S.sprite_m(S.cp[n],m,shadow=.45 if n!='joint' else 0.,shadow_off=(2,6),shadow_blur=5,**fx)      # the great hand folds it shut
def tears(S,t,M):
    """one tear, drawn with the pen: it stands in the eye, runs down the cheek and leaves its wet line"""
    p=_kstep(t)-act.CRY-.375
    if p<0: return
    H=M['head']; path=TEAR; u=keys(p,[(0,0.),(.5,.06),(1.5,.78),(2.2,1.)]); q=np.array([[np.interp(v,np.linspace(0,1,len(path)),[a[i] for a in path]) for i in(0,1)]+[1.] for v in np.linspace(0,max(u,.02),12)])@H.T; q=q[:,:2]; c=q[-1]; r=5.2*min(1.,.45+p*1.2)
    def fn(cv):
        P=skia.Path(); P.moveTo(*q[0].tolist()); [P.lineTo(*v.tolist()) for v in q[1:]]
        cv.drawPath(P,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=4.4,Color=0xFF8FA9B4,StrokeCap=skia.Paint.kRound_Cap)); cv.drawPath(P,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=2.4,Color=0xFFE9F1EE,StrokeCap=skia.Paint.kRound_Cap))
        x,y=c.tolist(); D=skia.Path(); D.moveTo(x,y-2.6*r); D.cubicTo(x+.5*r,y-1.2*r,x+1.15*r,y-.5*r,x+1.1*r,y+.25*r); D.cubicTo(x+1.05*r,y+1.4*r,x-1.05*r,y+1.4*r,x-1.1*r,y+.25*r); D.cubicTo(x-1.15*r,y-.5*r,x-.5*r,y-1.2*r,x,y-2.6*r)
        cv.drawPath(D,skia.Paint(AntiAlias=True,Color=0xFFBFD8E2)); cv.drawPath(D,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=1.7,Color=0xFF5A4634)); cv.drawCircle(x-.35*r,y+.1*r,.32*r,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF))
    S.draw2d(fn)
TEAR=[(468,592),(535,660),(578,745),(588,830),(566,930)]      # in the pixels of his head
def close(S,t):
    """from the cut on: he, the eye, the hand"""
    T=W(t); plaster(S,T,.86); eye_light(S,t); she(S,t); great_hand(S,t); laid(S,t); great_hand(S,t,'fing')
    a,g=lit(t); k=tl.ramp(t,act.THERE-.05,act.THERE+.4); w=.5*a+.5*g+.45*k; o=1-.35*tl.ramp(t,tl.LID0,tl.LID1);      # her warmth stays on him when the eye is shut
    A=act.state(t,S.inkf); M=ink(S,*act.PLACE,A,t,act.has(t),tint=(.93+.05*w*o,.90-.03*w*o,.83-.10*w*o)); M=M if M is not None else S.inkf.solve(*act.PLACE,A['pose'],False,0,1.,0,5,t); S.fm=(*act.PLACE,0.,M); tears(S,t,M); flakes(S,t); last_colour(S,t,M); gift(S,t,M)
def last_colour(S,t,M):
    """the last grains of his colour run out of the hand he looks at"""
    if not S0<t<act.LIT+.6 or 'foreLo' not in M: return
    if not hasattr(S,'lc'):
        r=np.random.default_rng(5); n=170; C=np.array([(.16,.42,.62),(.86,.55,.20),(.80,.22,.14),(.20,.50,.70)]); S.lc=dict(q=np.stack([r.uniform(120,280,n),r.uniform(470,760,n),np.ones(n)],1),t=act.GREY+.45+1.0*r.random(n)**1.4,r=r.random((3,n)),c=C[r.integers(0,4,n)])
    d=S.lc; a=t-d['t']; on=(a>0)&(a<1.1)
    if not on.any(): return
    a=a[on]; r=d['r'][:,on]; X=(d['q'][on]@M['foreLo'].T)[:,:2]; X=X+np.stack([-26*a*r[0]+7*np.sin(6*a+7*r[1]),30*a+210*a*a*(.6+.5*r[2])],1); S.points(X,5.+6.*r[1]**2,np.concatenate([d['c'][on]*1.1,(np.clip(a*8,0,1)*np.clip(1.1-a,0,.5)*2)[:,None]],1))
def gift(S,t,M):
    """what he gets for it: a spark of her light leaves the eye, comes down into his empty open hand and stays there, also when the eye is shut"""
    if t<act.SPARK or 'foreRo' not in M: return
    c=(M['foreRo']@np.array([205.,560.,1.]))[:2]+[4,-16]; e=pupil(W(t)).mean(0)+[0,-20]; fl=1+.05*math.sin(_kstep(t)*7.1)
    if t<act.THERE:
        f=lambda v:(lambda u:(1-u)**2*e+2*u*(1-u)*np.array([-60.,-120.])+u*u*c)(cl(v)**2*(3-2*cl(v))*.6+cl(v)*.4); D=act.THERE-act.SPARK; on=tl.ramp(t,act.SPARK,act.SPARK+.12); n=46; u=np.array([(t-act.SPARK)/D-.0062*i for i in range(n)]); w=(1-np.arange(n)/n)*on*(u>0); X=np.stack([f(v) for v in u])
        S.points(X,16.+22.*(1-np.arange(n)/n),np.stack([w*0+1.2,w*0+.52,w*0+.20,.26*w**1.5],1),blend='add'); S.points(X[:1],[230],(1.,.32,.12,.30*on),blend='add'); S.points(X[:1],[58],(1.5,.95,.50,.95*on),blend='add')      # the spark and its tail
        return
    g=1+.8*(1-tl.ramp(t,act.THERE,act.THERE+.5)); S.points([c],[330],(1.,.30,.12,.17*fl*g),blend='add'); S.points([c],[140],(1.,.42,.17,.28*fl*g),blend='add'); S.points([c],[46],(1.1,.76,.42,.50*fl),blend='add')
# ------------------------------------------------------------------ the points run past him
def stream(S,t,front):
    """large grains of the painted ball: they run out of it to the left, past him, behind him and before him, round him, and back to their places on the rings"""
    if not .3<t<3.9: return
    if not hasattr(S,'st'):
        r=np.random.default_rng(12); n=620; a=r.uniform(-np.pi,np.pi,n); q=r.random((6,n)); i=r.choice(len(S.pt['col']),n); ra=165*np.sqrt(q[0]); th=np.pi+r.normal(0,.95,n); rr=(np.round(r.uniform(2,14,n))+.25)*tl.LAM*266.7
        S.st=dict(p0=np.stack([ra*np.cos(a),ra*np.sin(a)],1),p1=np.stack([-700-420*q[1],-190+700*q[2]],1),p2=np.stack([rr*np.cos(th),rr*np.sin(th)],1),t=.42+1.05*q[3],d=1.30+.60*q[4],s=q[5],c=S.pt['col'][i])
    d=S.st; f=(d['s']>.74) if front else (d['s']<=.74); u=(t-d['t'][f])/d['d'][f]; on=u>0
    if not on.any(): return
    u=np.clip(u[on],0,1)[:,None]; e=u*u*(3-2*u)*.6+u*.4; P0,P1,P2=(d[k][f][on] for k in('p0','p1','p2')); X=(1-e)**2*P0+2*e*(1-e)*P1*1.25+e*e*P2; c=d['c'][f][on]; m=c.mean(1,keepdims=True); c=np.clip((c-m)*1.6+c*1.35,0,1.25); w=np.clip((e-.72)/.25,0,1); c=c*(1-w)+np.array([.86,.92,1.05])*w
    al=np.clip(u[:,0]*9,0,1)*(1-tl.ramp(t,2.9,3.7)); s=d['s'][f][on]; near=np.sin(np.pi*e[:,0]); S.points(X,(5.+7.*(s%.26)/.26)*(1.+(.9 if front else .3)*near),np.concatenate([c,(al*.95)[:,None]],1))
# ------------------------------------------------------------------
def wave_op(T): return tl.ramp(T,5.0,5.9)*(1-tl.ramp(T,8.95,9.75))
def world(S,t):
    T=W(t); n=act.shot(t)['name']; S.shader(ROOM,dict(k=float(tl.ramp(T,8.6,10.6)*(.75+.25*tl.ramp(T,17,20))),c=(0.,.05),n=float(1-tl.ramp(T,0,2.4))))
    if n=='G': close(S,t); return
    beh=t>=.125 and act.behind(t)
    if beh: fool(S,t)      # his scrap comes from behind the ball
    if T<5.4: plaster(S,T,contrast=1+.10*tl.ramp(T,0,2.4))
    if T<6.1: paint_points(S,T)
    w=wave_op(T)
    if w>0 and T<9.0: waves(S,T,w)
    if 8.7<=T: plaster(S,T,tl.ramp(T,8.75,9.5))
    if 9.0<=T<9.75: waves(S,T,w)
    stream(S,t,False)
    if t>=.125:
        if not beh: fool(S,t)
        stream(S,t,True); flakes(S,t); measure(S,t); eye_light(S,t)
BLACK=(8/255,7/255,12/255)
END=28.75      # from here plain near-black
def draw(S,t):
    NOW[0]=t; T=W(t); S.camera(0,0,0,1)
    S.post.update(paper=0.,vig=.22,vcol=(.5,.5,.55),bloom=.42,thresh=.94,grain=.020,contrast=1.,sharpen=.12,fade=0.,fcol=BLACK)
    if T<2.4: z=1-tl.ramp(T,0,2.4); S.post.update(paper=.18*z,vig=.22+.18*z,bloom=.42-.30*z,contrast=1+.03*z,sharpen=.10*z,vcol=tuple(np.array([.5,.5,.55])*(1-z)+np.array([.34,.36,.40])*z))      # out of the light of scene 15
    if t>=END: S.shader('vec4 image(vec2 p){ return vec4(0.,0.,0.,1.); }'); S.post.update(fade=1.); return      # the eye is closed: plain near-black, where scene 17 begins
    world(S,t)
    if t>tl.LID1: S.post.update(fade=tl.ramp(t,tl.LID1,END,0,1,s3))      # the lids close in full light; only then it gets dark
