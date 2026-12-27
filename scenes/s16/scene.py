"""s16 THE GEOMETER. Smooth things come from tl.py (one clock for 2D and 3D); the plaster is rendered by render3d.py; paper lives here at 8 poses a second."""
from kit import *
import cv2
import numpy as np, skia, os, sys
sys.path.insert(0,'scenes/s16'); import tl, act, rings as R
from tl import cl, sm, s3
DUR=28.0
# VERSION 3. Three shots. 0 to CUT: no Fool on the stage; rings, wings, the eye, and he tiny in its pupil (plaster: out/frames3d/s16/v3, clock rings.py; he: v3o).
# CUT to HOME: he, carved, before the great eye; his shadow; dust; the shadow opens its eyes (he: v3s). From HOME on version 2 frame by frame: its clock is o = t + SHIFT, everything below called t in close() is o.
CUT,HOME,SHIFT=11.25,14.0,1.0
NOW=[0.]      # clock of version 2 for this frame
INK=14.625     # (old clock) his picture stands in the pupil as ink
def W(t): return tl.W_(t)
S0=tl.S0; _kstep=step
ROOM='''uniform float k,n; uniform vec2 c; vec4 image(vec2 p){ float r=length((p-c)*vec2(.62,.9)); float g=exp(-r*r*1.15); vec3 a=mix(vec3(.0165,.0165,.0185),vec3(.060,.060,.064),g*k); a=mix(a,vec3(.026,.036,.046),n); return vec4(a,1); }'''
from kit.hands import fists
def setup(S):
    d='assets/cut/fool/'; S.fool=fists(S,Puppet(S,d+'motley')); S.inkf=fists(S,Puppet(S,d+'outline'),'outline'); S.shd=None
    S.big={}; S.marE=Puppet(S,'assets/cut/s16/marotte')      # her own copy without the pale border: cut_marotte.py
    S.cp={n:S.tex(f'assets/cut/fool/compass/{n}.png') for n in('legA','legB','joint')}
    S.hc=S.fool.parts['h_compass']; S.hct=S.tex(d+'motley/'+S.hc['img']); S.hcp=S.hct
    S._last=None
def Image_open(p):
    from PIL import Image; return Image.open(p)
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
# ------------------------------------------------------------------ the Fool: poses, faces and times are in act.py
HAND={n:dict(tint=(.979,.933,.822)) for n in('foreL','foreR','foreLo','foreRo')}      # the paper of the forearms is a little greyer than the body: brought to one paper
def ink(S,x,y,h,a,t,has,tint=(.93,.90,.83),comp=True,**fx):
    """the drawn Fool; the Compass keeps its gold"""
    kw=dict(t=t,pose=a['pose'],seed=5,jitter=.6); k=dict(face=a['face'],swap=a['swap'],parts_fx={n:dict(tint=tuple(np.array(v['tint'])*np.array(tint)/np.array([.93,.90,.83]))) for n,v in HAND.items()},tint=tint,**fx); sh=('crown',)+a['show']
    if not has: return S.inkf.draw(x,y,h,show=sh+('openR',),**kw,**k)
    M=S.inkf.draw(x,y,h,show=sh,hide=('handR',),**kw,**k)
    if comp: S.sprite_m(S.hct,act.compass(S.inkf,M,a),glint=.35,emit=.08,shadow=(.35 if a['fl']>.8 else .6) if h>600 else 0.,shadow_off=(4,7) if a['fl']>.8 else (1,6),shadow_blur=7 if a['fl']>.8 else 4)
    S.inkf.draw(x,y,h,hide=set(S.inkf.parts)-{'handR'},tint=tint,**kw); return M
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
    if INK<t<act.LIT:      # it sees him: he stands in its pupil, until she stands there in his place
        x,y,h=act.PLACE; q=np.array([x,y-.5*h])-e; q=q/np.hypot(*q); g=True; c=e+q*k*(.12 if not g else .02); hh=k*(.42 if not g else .62); a=act.state(t,S.fool); b=True; 
        with S.group(keep=True) as r_: (S.inkf if b else S.fool).draw(c[0],c[1]+hh*.5,hh,t=t,pose=a['pose'],face=a['face'],seed=5,jitter=0,show=('crown','compass')+a['show'],edge=0.)
        S.layer(r_,opacity=float((.50 if not g else .46)*o*tl.ramp(t,INK,INK+.35)*(1-tl.ramp(t,act.LIT-.45,act.LIT-.05))))      # drawn first, then thinned as ONE picture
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
    A=act.state(t,S.inkf); M=ink(S,*act.PLACE,A,t,act.has(t),tint=(.93+.05*w*o,.90-.03*w*o,.83-.10*w*o)); M=M if M is not None else S.inkf.solve(*act.PLACE,A['pose'],False,0,1.,0,5,t); S.fm=(*act.PLACE,0.,M); tears(S,t,M); last_colour(S,t,M); gift(S,t,M)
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
BLACK=(8/255,7/255,12/255)
# ================================================================== VERSION 3: the new first half
VD=D3+'v3/'; _nv=[None]
def v3(i):
    if _nv[0] is None: _nv[0]=np.array(sorted(int(f[:5]) for f in os.listdir(VD) if len(f)==9))
    a=_nv[0]; return f'{VD}{a[np.abs(a-i).argmin()]:05d}.png'
HK=(5.2,6.2)                   # the engraver sets in when the rings have grown together
OP=9.40                        # his parts begin to open
OPW=lambda t:int(np.clip(math.floor((t-OP)*24+1e-6),0,43))
def fig(S,key,p):
    """one picture of the carved Fool; only the newest two are kept"""
    c=S.__dict__.setdefault('figs',{})
    if key not in c:
        while len(c)>7: k=next(iter(c)); c.pop(k).release(); S._texs.pop('fig'+k,None)
        c[key]=S.tex(Image_open(p).convert('RGBA'),key='fig'+key)
    return c[key]
def first(S,t):
    """0 to CUT. Nobody but the rings, the being and its eye"""
    S.shader(ROOM,dict(k=float(.35+.65*tl.ramp(t,3.,6.)),c=(0.,.05),n=0.)); q=1-tl.ramp(t,0,1.2)
    if q>0: S.shader('uniform vec3 col; vec4 image(vec2 p){ float r=length(p*vec2(.62,1.)); return vec4(col*(1.35-.85*smoothstep(.0,1.25,r)),1.); }',dict(col=(.0040,.0065,.0200)),opacity=float(q)); S.post.update(paper=.25*q,sat=1+.04*q,contrast=1+.03*q)      # the night of s40
    T=R.clock(t); p=v3(round(t*24)); key=(p,None,0)
    if S._last and S._last[0]!=key: S._last[1].release(); S._texs.pop('plaster',None); S._last=None
    if not S._last: S._last=(key,S.tex(np.asarray(Image_open(p).convert('RGBA')),key='plaster'))
    anc=R.project(tl.root(T),t); hk=.78*tl.ramp(t,*HK); w=tl.ramp(t,5.4,5.9)*(1-tl.ramp(t,*R.PUSH)); z_=R.cam(t)[4]/3116.
    S.shader(PL.replace('PRE','c.rgb/max(c.a,1e-3)'),dict(pic=S._last[1],z=1.,anc=tuple(float(v) for v in anc),off=(0.,0.),op=float(tl.ramp(t,.10,1.15)),ct=1.10,dk=(0.,0.,1.,0.),dk2=(323.*z_,440.*z_,266.*z_,float(.8*w)),mr=-1.,on=0.,oc=(0.,9.,0.),gz=(0.,-1.,0.),FF=1.,hk=float(hk)))
    if t<1.5: light40(S,t)
    if t>R.PUSH[0]-.1: inside(S,t)
    elif t>R.OPEN[0]+.2: e=R.project(tl.root(T)+np.array([0,-.9,0]),t); S.points([e],[620.],(.80,.86,1.,.05*tl.ramp(t,R.OPEN[0]+.2,R.OPEN[1])),blend='add')
def light40(S,t):
    """the 1200 rings of light of s40 go on turning while they become plaster (bake_rings40.py)"""
    p=f'{D3}v3r/{round(t*24):05d}.png'; o=1-tl.ramp(t,.25,1.45)
    if not os.path.exists(p) or o<=0: return
    x=np.linspace(0,1,256); L=(255*np.stack([x**1.22,x**1.08,x**.90],1)*(1.,1.,.985)).clip(0,255).astype(np.uint8); a=L[np.asarray(Image_open(p))]
    if getattr(S,'r40',None): S.r40.release(); S._texs.pop('r40',None)
    S.r40=S.tex(np.ascontiguousarray(np.dstack([a,np.full(a.shape[:2],255,np.uint8)])),key='r40'); S.sprite(S.r40,0,0,w=1920,opacity=float(o),tint=(1.10,1.10,1.10),blend='add',screen=True)
def inside(S,t):
    """in the pupil: he, tiny, carved; it sees him from all sides at once. Very quietly the rings of the angels round him"""
    P=R.pupil(t); c=P.mean(0); r=np.ptp(P[:,0])/2; a=tl.ramp(t,R.PUSH[0]+.15,R.PUSH[0]+.55); i=OPW(t); k=r/560.
    def hole(cv): q=skia.Path(); q.addPoly([skia.Point(*v) for v in (c+(P-c)*.965).tolist()],True); cv.drawPath(q,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF))
    with S.group(keep=True) as m: S.draw2d(hole)
    o=tl.ramp(t,OP,OP+.5)*(1-tl.ramp(t,OP+1.35,OP+1.75)); ro=t*9
    def orn(cv):      # thin circles, the ring of the angels as small strokes, and the marks of the Stave
        cv.translate(*c.tolist()); pa=lambda al,w:skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,Color=skia.Color(214,206,188,int(255*al)))
        for q,al,w in((.955,.34,1.6),(.935,.16,1.),(.30,.20,1.2),(.62,.10,1.)): cv.drawCircle(0,0,560*k*q,pa(al*(.35+.65*o),w))
        for n in range(72): an=math.radians(n*5+ro); u,v=math.cos(an),math.sin(an); q0,q1=.90,.925 if n%6 else .945; cv.drawLine(u*560*k*q0,v*560*k*q0,u*560*k*q1,v*560*k*q1,pa(.26*(.35+.65*o),1.3))
    with S.group(keep=True) as g:
        S.points([c],[(2.4*r,2.4*r)],(.030,.034,.050,.9)); S.draw2d(orn); f=fig(S,f'o{i}',f'{D3}v3o/{i:05d}.png'); S.sprite(f,*c,w=1920*k,contrast=1.05,bright=1.08)
    S.layer(g,mask=m['tex'],opacity=float(a))
# ------------------------------------------------------------------ he, the light, his shadow
FL,HIT=11.625,11.75               # the eye grows bright | the light hits him: his shadow stands on the vellum
D0,D1=12.375,13.0                 # the wood goes to dust, from the side of the light
PALE=(12.875,13.25); EYES=13.25   # the shadow pales to ink | it opens its eyes
FALL=(13.5,14.0)                  # the sheet drops away: he is a cut-out again
SHEET=(-520.,-10.,840.,1180.,-1.6)      # middle, width, height, tilt
def pose3(t): return 0 if t<HIT else 1 if t<HIT+.125 else 2
def dustmap(S):
    if hasattr(S,'dm'): return S.dm
    a=np.asarray(Image_open(D3+'v3s/00002.png').convert('RGBA').resize((1920,1080),3)).astype(np.float32); b=np.asarray(Image_open(D3+'v3s/00012.png').convert('RGBA').resize((1920,1080),3)).astype(np.float32) if os.path.exists(D3+'v3s/00012.png') else a*0
    r=np.random.default_rng(6); n=lambda z:cv2.resize(r.random((1080//z+1,1920//z+1)).astype(np.float32),(1920,1080),interpolation=cv2.INTER_CUBIC); yy,xx=np.mgrid[0:1080,0:1920].astype(np.float32); m=a[...,3]>30; x0,x1=xx[m].min(),xx[m].max(); u=(x1-xx)/(x1-x0)*.55+yy/1080*.25+.16*n(60)+.10*n(14)+.10*n(3); u=(u-u[m].min())/(u[m].max()-u[m].min()); T=D0+(D1-D0)*u
    ys,xs=np.nonzero(m&(b[...,3]<40)); i=r.choice(len(xs),15000); S.dm=dict(a=a,b=b,T=T,X=np.stack([xs[i]-960.,ys[i]-540.],1),c=a[ys[i],xs[i],:3]/255.,t=T[ys[i],xs[i]],r=r.random((4,15000))); return S.dm
def wood(S,t):
    if t<D0: S.sprite(fig(S,f's{pose3(t)}',f'{D3}v3s/{pose3(t):05d}.png'),0,0,w=1920,contrast=1.04); return
    d=dustmap(S)
    if t<D1+.02:
        a=d['a'].copy(); a[...,3]*=np.clip((d['T']-t)/.035,0,1); S.dx=S.tex(a[:,300:1300].astype(np.uint8),key='dust') if not getattr(S,'dx',None) else S.dx
        S.dx.write(np.ascontiguousarray(prem(a[:,300:1300]))); S.dx.build_mipmaps(); S.sprite(S.dx,-160,0,w=1000,contrast=1.04)
def prem(a): a=a.copy(); a[...,:3]*=a[...,3:]/255.; return a.clip(0,255).astype(np.uint8)
def grains(S,t):
    if not D0<t<D1+1.3: return
    d=dustmap(S); a=t-d['t']; on=(a>0)&(a<1.25)
    if not on.any(): return
    a=a[on]; r=d['r'][:,on]; X=d['X'][on].copy(); X[:,0]+=-150*a*(.3+r[1])-120*a*a*r[2]+14*np.sin(4*a+6*r[3]); X[:,1]+=-60*a*r[2]+230*a*a*(.25+r[1])+10*np.cos(5*a+6*r[0]); al=np.clip(1.15-a/(.55+.75*r[3]),0,1); S.points(X,3.2+4.2*r[1]**3,np.concatenate([d['c'][on]*1.12,al[:,None]],1))
def lit3(t): return tl.ramp(t,FL,HIT,0,1,s3)
def sheet(S,t,A,dk):
    """the hanging vellum with what stands on it. dk: 1 shadow .. 0 paper"""
    x,y,w,h,ro=SHEET; L=.10+.90*lit3(t)
    if not hasattr(S,'vel'): S.vel=S.tex('assets/plates/s01/vel_a.jpg')
    f=tl.cl((t-FALL[0])/(FALL[1]-FALL[0])); dy=1500*f**2.1; rr=ro-9*f**1.6
    if f>=1: return
    def edge(cv):
        r=np.random.default_rng(3); q=[]; n=26
        for (ax,ay),(bx,by) in(((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))):
            for i in range(n): u=i/n; b=.0065*r.normal()+.012*math.sin(u*math.pi)*(-1 if ax==bx else .5); q.append(((ax+(bx-ax)*u)*w/2*(1+b*(ax==bx)),(ay+(by-ay)*u)*h/2*(1+b*(ay==by))))
        P=skia.Path(); P.addPoly([skia.Point(*v) for v in q],True); cv.drawPath(P,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF))
    with S.group(keep=True) as m: S.draw2d(edge,key='sheetedge')
    with S.group(keep=True) as g:
        with S.group(keep=True) as v:
            S.sprite(S.vel,0,0,h=h*1.06,tint=(1.14*L,1.06*L,.97*L)); X=np.array([w*.5+90,-h*.18]); S.points([X*[-1.3,-1.2]],[2100],(.05,.035,.02,.62),blend='over'); S.points([X-[150,0]],[900],(.30,.29,.25,.55*lit3(t)),blend='add'); S.points([[-w*.18,0]],[(90,h*1.5)],(0,0,0,.10)); S.points([[w*.30,0]],[(70,h*1.5)],(1,1,1,.05),blend='add')      # two soft waves of the skin
        S.layer(v,mask=m['tex'])
    S.layer_sprite(g,x,y+dy,shadow=.6,shadow_off=(-22,26),shadow_blur=34) if not rr else rotated(S,g,x,y+dy,rr)
def rotated(S,g,x,y,ro):
    a=math.radians(ro); c,s_=math.cos(a),math.sin(a); k=1920/g['tex'].size[0]; H_=g['tex'].size[1]*k; M=np.array([[c,-s_,x],[s_,c,y],[0,0,1.]])@np.array([[k,0,-960.],[0,-k,H_/2],[0,0,1.]]); S.sprite_m(g['tex'],M,shadow=.6,shadow_off=(-22,26),shadow_blur=34)
CONE="""uniform vec2 e; uniform float w,k; vec4 image(vec2 p){ vec2 q=p*vec2(540.,-540.),d=q-e; float a=-d.x; float h=w*.93+max(a,0.)*.40; float y=abs(d.y-max(a,0.)*.16); float i=smoothstep(h,h*.70,y)*smoothstep(-w*.4,w*.5,a)*exp(-max(a,0.)/620.); i*=.86+.14*fbm(vec2(d.y/(h+1.)*5.,1.)); return vec4(vec3(1.,.98,.92)*i*k,1.); }"""
def second(S,t):
    o=t+SHIFT; NOW[0]=max(o,S0); T=W(NOW[0]); S.shader(ROOM,dict(k=1.,c=(0.,.05),n=0.)); plaster(S,T,.86); eye_light(S,NOW[0])
    A=act.state(max(o,S0+.01) if o>=act.GREY-.5 else S0+.2,S.inkf); ls=lit3(t)*(1-tl.ramp(t,13.1,13.75)); e=pupil(T).mean(0); w=np.ptp(pupil(T)[:,0])/2
    if t<HIT+.5: k=.32*w/440; S.sprite(fig(S,'o0',f'{D3}v3o/00000.png'),*(e+[-.06*w,.02*w]),w=1920*k*1.5,opacity=.55*(1-lit3(t)))      # he stands in it, tiny
    pal=tl.ramp(t,*PALE); sheet(S,t,A,1-pal)
    if ls>0:      # the light: out of the pupil, over him, on to the sheet
        S.points([e],[2.0*w],(1.25,1.24,1.15,.95*ls),blend='add'); S.points([e],[5.5*w],(.9,.93,1.,.24*ls),blend='add')
        S.shader(CONE,dict(e=(float(e[0]),float(e[1])),w=float(w),k=float(.20*ls)),blend='add')
    if t>=HIT or t>=PALE[0]:
        a={**A}; 
        if t<EYES: a['swap']={**a['swap'],'eyes':'closed'}
        dk=1-pal; has=t>=CMP[1]
        f=tl.ramp(t,FALL[0]-.125,FALL[0]+.10)
        if f<1:
            with S.group(keep=True) as g: ink(S,*act.PLACE,a,0.,False,tint=(1.18,1.17,1.20))
            if dk<.996: S.layer(g,blend='mul',opacity=float((1-dk)*(1-f)))      # only its lines stand on the vellum
            if dk>.004: S.layer(g,tint=(.040,.030,.030),opacity=float(.93*dk))
        if f>0: ink(S,*act.PLACE,a,o,has,shadow=.45*tl.ramp(t,*FALL),shadow_off=(-16,20),shadow_blur=22,**({} if f>=1 else dict(opacity=f)))
        elif has:
            M=S.inkf.solve(*act.PLACE,a['pose'],False,0,1.,0,5,o); S.sprite_m(S.hct,act.compass(S.inkf,M,a),glint=.35,emit=.08,shadow=.35,shadow_off=(4,7),shadow_blur=7); S.inkf.draw(*act.PLACE,hide=set(S.inkf.parts)-{'handR'},tint=(1.12,1.07,.96),t=o,pose=a['pose'],seed=5,jitter=0.)
    if t<D1+.02: wood(S,t)
    grains(S,t); belt(S,t,A)
CMP=(12.75,13.375)                # the gold does not go to dust: the Compass goes from his belt into the hand of the shadow, and opens
def belt(S,t,A):
    if not D0<=t<CMP[1]: return
    d=dustmap(S); b=d['b']; m=b[...,3]>128
    if not m.any(): return
    ys,xs=np.nonzero(m); top=np.array([np.median(xs[ys<ys.min()+14])-960,ys.min()-540.]); bot=np.array([np.median(xs[ys>ys.max()-10])-960,ys.max()-540.]); L=np.hypot(*(bot-top)); u=tl.ramp(t,*CMP,0,1,s3); M1=S.inkf.solve(*act.PLACE,A['pose'],False,0,1.,0,5,0.); C1=act.compass(S.inkf,M1,A)
    j1=(C1@np.array([*act.JT,1.]))[:2]; s1=math.hypot(*C1[:2,0]); a1=math.degrees(math.atan2(C1[1,0],C1[0,0])); s0=L/1210.; j=top*(1-u)+j1*u+np.array([0,-46*math.sin(math.pi*u)]); s=s0*(1-u)+s1*u; an=2*(1-u)+a1*u; Mx=act.compass_m(j,an,s,act.JT); sh=1-tl.ramp(u,.35,1.)
    for n,mm in act.legs(Mx,sh): S.sprite_m(S.cp[n],mm,glint=.35,emit=.12,shadow=.35 if n!='joint' else 0.,shadow_off=(3,7),shadow_blur=6)
END=27.75      # from here plain near-black
def draw(S,t):
    o=t+SHIFT; NOW[0]=o if t>=HOME else S0; S.camera(0,0,0,1)
    S.post.update(paper=0.,vig=.22,vcol=(.5,.5,.55),bloom=.42,thresh=.94,grain=.020,contrast=1.,sharpen=.12,fade=0.,fcol=BLACK)
    if t>=END: S.shader('vec4 image(vec2 p){ return vec4(0.,0.,0.,1.); }'); S.post.update(fade=1.); return      # the eye is closed: plain near-black, where scene 17 begins
    if t<CUT: first(S,t)
    elif t<HOME: second(S,t)
    else: S.shader(ROOM,dict(k=1.,c=(0.,.05),n=0.)); close(S,o)
    if o>tl.LID1: S.post.update(fade=tl.ramp(o,tl.LID1,END+SHIFT,0,1,s3))      # the lids close in full light; only then it gets dark
