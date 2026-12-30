"""s16 THE GEOMETER. Smooth things come from tl.py (one clock for 2D and 3D); the plaster is rendered by render3d.py; paper lives here at 8 poses a second."""
from kit import *
import cv2
import numpy as np, skia, os, sys
sys.path.insert(0,'scenes/s16'); import tl, act, rings as R, void as V
from tl import cl, sm, s3
DUR=40.0
# VERSION 4. 0 to V.LOOSE1 (12.8): the void, 15 seconds of mathematics without the Fool (void below, void.py, render_void.py). To V.END6 (15.4) the pictures are still new (the being out of the net); from there on the scene is version 3, moved by SHIFT once, in draw(): every other number in this file is still a second of version 3.
SHIFT=11.5
# VERSION 3. Three shots. 0 to CUT: no Fool on the stage; rings, wings, the eye, and he tiny in its pupil (plaster: out/frames3d/s16/v4, clock rings.py; he: v4o).
# CUT to HOME: he, carved, before the great eye; his shadow; dust; the shadow opens its eyes (he: v4s). From HOME on version 2: its clock is o = old(t), everything below called t in close() is o.
CUT,HOME=9.625,15.0      # (inner clock)
SOON=1.25                # last order: the rings become the wings sooner. From RUN[1] on everything of the first half comes this much earlier
RUN=(3.25,.40,.60)       # until when the ring clock runs fast, how long it takes to get faster and slower again
NEAR=(17.75,20.25)       # (scene seconds) the close view of his face, before he gives
SEG=[(15.,1.),(17.25,5.),(18.5,1.),(19.7,2.),(20.2,1.),(20.25,1.75/2.875),(22.,1.),(23.75,2.),(24.125,1.),(24.45,.85),(25.4,1.),(25.85,.75),(26.45,1.)]      # from this old second on the old clock runs so fast. 20.25 to 22.0 is the close view (near) and three poses of the wide picture after it
def old(t):
    """scene second -> second of version 2"""
    if t<HOME-SOON: return t+SOON
    a=HOME-SOON
    for (o0,r),q in zip(SEG,SEG[1:]+[(99.,1.)]):
        d=(q[0]-o0)/r
        if t<a+d: return o0+(t-a)*r
        a+=d
def new(o):
    """the other way round, for the notes and the sound"""
    if o<15.: return o-SOON
    a=HOME-SOON
    for (o0,r),q in zip(SEG,SEG[1:]+[(99.,1.)]):
        if o<q[0]: return a+(o-o0)/r
        a+=(q[0]-o0)/r
STILL,SHAD=(6.25,6.75),(12.625,13.125)
def early(t):
    """scene second -> the clock of `first` and `second` (all their times below are in it): the waiting eye passes half a second sooner, that half second goes to the shadow, alone and still"""
    e,a,b=RUN; k=SOON/(e-(a+b)/2)      # how much faster than the screen
    if t<e: return t+k*(t*t/(2*a) if t<a else t-a/2 if t<e-b else e-(a+b)/2-(e-t)**2/(2*b))      # it starts and ends at the speed of its neighbours: s40 before it, the wings after it
    t+=SOON
    if t<STILL[0]: return t
    if t<STILL[1]: return STILL[0]+2*(t-STILL[0])
    return t+.5 if t<SHAD[0] else SHAD[1] if t<SHAD[1] else t
NOW=[0.]      # clock of version 2 for this frame
INK=14.75     # (old clock) his picture stands in the pupil as ink
CHIP=[0.]
def W(t): return tl.W_(t)
S0=tl.S0; _kstep=step
ROOM='''uniform float k,n; uniform vec2 c; vec4 image(vec2 p){ float r=length((p-c)*vec2(.62,.9)); float g=exp(-r*r*1.15); vec3 a=mix(vec3(.0165,.0165,.0185),vec3(.060,.060,.064),g*k); a=mix(a,vec3(.026,.036,.046),n); return vec4(a,1); }'''
from kit.hands import fists
def setup(S):
    d='assets/cut/fool/'; S.fool=fists(S,Puppet(S,d+'motley')); S.inkf=fists(S,Puppet(S,d+'outline'),'outline'); S.shd=None
    for n in('eyes','brows','mouth'):      # his drawn face, firmer in line (firm_face.py)
        q=S.inkf.parts[n]; f=lambda i:'../../s16/firm/'+i
        q['img']=f(q['img']); q['faces']={k:f(v) for k,v in q['faces'].items()}; [S.tex(os.path.join(S.inkf.dir,v)) for v in set(q['faces'].values())]
    for n,k in(('eyes','ndown'),('eyes','nup'),('eyes','soft'),('brows','let')): q=S.inkf.parts[n]; q['faces'][k]=f(f'{n}_{k}.png'); S.tex(os.path.join(S.inkf.dir,q['faces'][k]))      # the close view (near_face.py)
    S.big={}; S.marE=Puppet(S,'assets/cut/s16/marotte')      # her own copy without the pale border: cut_marotte.py
    S.cp={n:S.tex(f'assets/cut/fool/compass/{n}.png') for n in('legA','legB','joint')}
    S.hc=S.fool.parts['h_compass']; S.hct=S.tex(d+'motley/'+S.hc['img']); S.hcp=S.hct
    S._last=None
def Image_open(p):
    from PIL import Image; return Image.open(p)
D3='out/frames3d/s16/'
PL='''uniform sampler2D pic; uniform float z,hk,op,ct,chip; uniform vec2 off; uniform vec4 dk,dk2; uniform float mr,on; uniform vec3 oc,gz; uniform float FF; uniform vec2 anc;
vec4 image(vec2 p){ vec2 q=(p*vec2(540.,-540.)-off)/z; vec2 px=1./vec2(1920.,1080.),uv=q*px+.5; vec4 c=texture(pic,uv); float a=c.a; vec3 b=PRE; vec3 mx=b; if(mr>=0.) for(int i=0;i<8;i++){ float an=float(i)*.7854; vec4 e=texture(pic,uv+vec2(cos(an),sin(an))*2.3*px); if(e.a>.9) mx=max(mx,e.rgb/e.a); if(mr>0.){ e=texture(pic,uv+vec2(cos(an+.39),sin(an+.39))*mr*px); if(e.a>.9) mx=max(mx,min(e.rgb/e.a,vec3(1.35)*max(mx,vec3(.02)))); } }
 float sl=0.,sa=0.; for(int i=-3;i<=3;i++)for(int j=-3;j<=3;j++){ vec4 e=texture(pic,uv+vec2(i,j)*4.*px); sl+=dot(e.rgb,vec3(.3,.59,.11)); sa+=e.a; } float ab=sa/49.;
 b=mix(b,mx,.8*hk*step(0.,mr)); b=(b-.5)*ct+.5; float L=clamp((sl/max(sa,1e-3)-.5)*ct+.5,0.,1.); float hs=smoothstep(.45,.9,ab); float L1=clamp(dot(b,vec3(.3,.59,.11)),0.,1.);
 vec2 s0=p*vec2(540.,-540.),s=s0-anc; float w1=.5+.5*sin(6.28318*(s.y*.80+s.x*.42+L*58.)/7.5); float w2=.5+.5*sin(6.28318*(s.y*.55-s.x*.75-L*40.)/7.5);      // two sets of ruled lines that bend with the light on the form
 float v=clamp((.88-L)/.86,0.,1.),pq=(s.y*.80+s.x*.42+L*58.)/5.4,par=mod(floor(pq-.25),2.); w1=.5+.5*sin(6.28318*pq);      // the darker the form the thicker the line; every second line begins only in the half-shade, so the net grows closer towards the dark
 float vv=mix(v,clamp((v-.30)/.70,0.,1.),par),d1=clamp(pow(vv,.92)*1.06,0.,.93);
 float ink=smoothstep(d1+.13,d1-.13,w1)*smoothstep(.0,.07,vv)*mix(.50,1.,smoothstep(.05,.62,v));
 float cp=0.,sc=0.,em=0.; if(chip>0.){ vec2 k=s*.052; float big=smoothstep(.50,.62,fbm3(vec3(s*.0055,2.))); float n0=fbm3(vec3(k,7.))+.05*big-.05,n1=fbm3(vec3(k+vec2(.050,.068),7.))+.05*big-.05; cp=smoothstep(.665,.69,n0); em=(smoothstep(.665,.69,n1)-cp)*.55; vec2 r=vec2(s.x*.86+s.y*.5,s.y*.86-s.x*.5); float f0=fbm3(vec3(r.x*.0065,r.y*.115,3.)),f1=fbm3(vec3(r.x*.0065,r.y*.115+.12,3.)); sc=smoothstep(.62,.72,f0); em+=(f1-f0)*.55*smoothstep(.5,.62,f0); em*=chip; ink*=1.-chip*max(.75*sc,.55*cp); }      // scraped by hand, chipped here and there: the raking light catches the rims, the lines stop
 if(on>0.){      // THE GREAT EYE: circles round the pupil, like the rings an engraver cuts on a globe. They lie on the ball itself (the true sphere, met by the ray of sight) and turn with it.
  vec3 d=normalize(vec3(p.x*540.,FF,p.y*540.)); float b0=dot(oc,d),q2=dot(oc,oc)-b0*b0; float in_=1.-smoothstep(1.068,1.080,sqrt(q2)); if(in_>0.){
   float la; vec3 N=normalize(oc*-1.+d*(b0-sqrt(max(0.,1.0-q2)))); la=acos(clamp(dot(N,gz),-1.,1.)); if(q2>1.) la+=(sqrt(q2)-1.)*1.2;
   float ph=la*66.+(fbm3(N*2.3)-.5)*.55; float tri=abs(fract(ph)-.5)*2.,pr=mod(floor(ph),2.); float aw=clamp(1.9*fwidth(ph),.10,1.); float ve=clamp((.90-L)/.86,0.,1.),dk1=clamp(pow(mix(ve,clamp((ve-.30)/.70,0.,1.),pr),.92)*1.06,0.,.93); dk1*=smoothstep(.0,.06,dk1);
   float i1=clamp((dk1-tri)/aw+.5*smoothstep(0.,.12,dk1),0.,1.); i1=mix(i1,dk1,smoothstep(.38,.62,fwidth(ph))); i1*=mix(.50,1.,smoothstep(.05,.62,ve))*(1.-chip*max(.75*sc,.55*cp)); i1*=smoothstep(.56,.60,la); ink=mix(ink,i1,in_*on); } }

 float g=fbm3(vec3(q*.012,1.)),g2=fbm3(vec3(q*.11,4.)); vec3 pap=vec3(1.05,1.0,.90)*(.90+.13*g+.10*g2); vec3 e=pow(L1,.80)*pap*1.06; e*=1.-.20*smoothstep(.0,.55,v)*hs; e*=1.-ink*.80*hs; e*=1.-.15*smoothstep(.62,1.,L)*hk; e=e*(1.+1.1*em*hs)+.05*max(em,0.)*hs*smoothstep(.10,.5,L); b*=1.; vec2 dd=(s0-dk.xy)/dk.z; float qd=dot(dd,dd); e*=1.-dk.w*exp(-(dk.w>.9?qd*qd:qd)); dd=(s0-dk2.xy)/dk2.z; e*=1.-dk2.w*exp(-dot(dd,dd)); return vec4(mix(b,e,hk),a*op); }'''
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
    S.shader(PL.replace('PRE','c.rgb/max(c.a,1e-3)'),dict(pic=S._last[1],z=z,chip=CHIP[0],anc=tuple(float(v) for v in (tl.project(tl.root(t),t)[0] if t>16. else (0.,0.))),off=(ox,oy),op=float(op),ct=1.10,dk=dark(S,t),dk2=dark2(t),mr=-1. if t>16. else 0.,**ball(t),hk=float(hk)))
# ------------------------------------------------------------------ the Fool: poses, faces and times are in act.py
HAND={n:dict(tint=(.979,.933,.822)) for n in('foreL','foreR','foreLo','foreRo')}      # the paper of the forearms is a little greyer than the body: brought to one paper
def ink(S,x,y,h,a,t,has,tint=(.93,.90,.83),comp=True,**fx):
    """the drawn Fool; the Compass keeps its gold"""
    kw=dict(t=t,pose=a['pose'],seed=5,jitter=.6); k=dict(face=a['face'],swap=a['swap'],parts_fx={n:dict(tint=tuple(np.array(v['tint'])*np.array(tint)/np.array([.93,.90,.83]))) for n,v in HAND.items()},tint=tint,**fx); sh=('crown',)+a['show']
    if S.cam[3]>2: k['parts_fx']['eyes']=dict(tint=(1.16,1.13,1.06))      # near: the whites of his eyes are the lightest thing in his face
    if not has:
        M=S.inkf.draw(x,y,h,show=sh+('openR',),**kw,**k)
        if heart(NOW[0])>0: seamlight(S,NOW[0],M); S.inkf.draw(x,y,h,show=sh+('openR',),hide=set(S.inkf.parts)-{'foreRo'},tint=tint,parts_fx=k['parts_fx'],**kw)      # the light is under the jacket, his hand lies over it
        return M
    over=('foreR','handR') if comp and a['ca']>60 else ('handR',); M=S.inkf.draw(x,y,h,show=sh,hide=over,**kw,**k)      # reaching out: the leg of the Compass runs behind his forearm, the fist closes over it
    if comp: S.sprite_m(S.hct,act.compass(S.inkf,M,a),glint=.35,emit=.08,shadow=(.35 if a['fl']>.8 else .6) if h>600 else 0.,shadow_off=(4,7) if a['fl']>.8 else (1,6),shadow_blur=7 if a['fl']>.8 else 4)
    S.inkf.draw(x,y,h,hide=set(S.inkf.parts)-set(over),tint=tint,parts_fx=k['parts_fx'],**kw); return M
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
    """how bright the Marotte stands in the eye; what she gives him she has less of"""
    g=t-act.GLOW; return tl.ramp(t,act.LIT,act.LIT+.75)*(1-.42*tl.ramp(t,act.THERE-.1,act.THERE+.6)),(tl.ramp(g,0,.35)*(1-.75*tl.ramp(g,.55,1.3)) if g>0 else 0.)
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
    if k not in S.big:
        p=f'{D3}{d}/{i:05d}.png'
        if not os.path.exists(p): S.big[k]=None; return None
        a=np.asarray(Image_open(p).convert('RGBA')).copy(); y,x=np.mgrid[0:a.shape[0],0:a.shape[1]].astype(np.float32)*1920./a.shape[1]; q=(lambda v:v*v*(3-2*v))(np.clip((1580-x)/100,0,1)); a[...,3]=(a[...,3]*q).astype(np.uint8); S.big[k]=S.tex(np.ascontiguousarray(a),key=f'big{d}{i}')      # the old elbow is cut off: from the wrist on the arm is `sleeve`
    return S.big[k]
def DIP(t):
    """the weight of the Compass: the palm gives way when he lets go"""
    a=t-act.LAY-.30; return 0. if a<0 else 11.*math.exp(-3.2*a)*math.sin(min(a*7.5,60.))*(1 if a<3 else 0)
ARMDK=(900.,40.,330.,.55)      # the arm goes into the shade towards its root
def sleeve(S,t,dy):
    """the arm from the wrist on: grooved like the wings, thinner and thinner, and behind the ball of the eye (render_sleeve.py). Its root stays there while the hand comes in"""
    n=min(18,int(round((t-act.HIN)*24))); k=('slv',n)
    if k not in S.big: S.big[k]=S.tex(np.ascontiguousarray(np.asarray(Image_open(f'{D3}slv/{n:05d}.png').convert('RGBA').resize((1920,1080),3))),key=f'slv{n}')
    T=W(t); o=tl.root(T)-tl.CB; src=PL.replace('PRE','c.rgb/max(c.a,1e-3)').replace('return vec4(mix(b,e,hk),a*op);','''vec3 rd=normalize(vec3(p.x*540.,FB_,p.y*540.)); float bb=dot(ec,rd),rr=sqrt(max(0.,dot(ec,ec)-bb*bb)),lim=mix(.55,1.075,smoothstep(1590.,1700.,p.x*540.+960.)); return vec4(mix(b,e,hk)*.90*mix(.30,1.,smoothstep(lim,lim+.17,rr)),a*op*smoothstep(lim-.003,lim+.003,rr));''')
    with S.group(keep=True) as g: S.shader('uniform vec3 ec; uniform float FB_;\n'+src,dict(ec=tuple(float(v) for v in o),FB_=float(tl.FB),pic=S.big[k],z=1.,chip=.0,anc=(tl.HAT[0],tl.HAT[1]+dy),off=(0.,dy),op=1.,ct=1.10,dk=ARMDK,dk2=(0.,0.,1.,0.),mr=-1.,on=0.,oc=(0.,9.,0.),gz=(0.,-1.,0.),FF=1.,hk=.72))
    S.layer_sprite(g)
def great_hand(S,t,part='hand'):
    if t<act.HIN: return
    u=tl.cl((t-act.HIN)/(act.HARR-act.HIN)); u=1-(1-u)**3; d,i=('arm',0) if t<act.HARR else act.arm_at(t)      # it comes in from the right, hand first, already open, in one long move
    if part=='fing' and (d!='arm' or i<5): return
    q=big(S,'fing3' if part=='fing' else d,i)
    if q is None: return
    dx=1130.*(1-u); dy=DIP(t)+70.*(1-u)**2; lm=.90; op_=1.; sh_=0.
    if part=='hand': sleeve(S,t,dy); S.sprite(q,dx,dy,w=1920,anchor=(.5,.5),shadow=.62,shadow_off=(-16,40),shadow_blur=46,shadow_col=(.0,.0,.004))
    T=W(t); S.shader('uniform float LM;\n'+PL.replace('PRE','c.rgb/max(c.a,1e-3)').replace('mix(b,e,hk),a*op','mix(b,e,hk)*LM,a*op'),dict(LM=float(lm),pic=q,z=1.,chip=.0,anc=(tl.HAT[0]+dx,tl.HAT[1]+dy),off=(dx,dy),op=float(op_),ct=1.10,dk=ARMDK,dk2=(0.,0.,1.,0.),mr=-1.,on=0.,oc=(0.,9.,0.),gz=(0.,-1.,0.),FF=1.,hk=.72))
def leg_a(S,sh):
    """the leg with the arc; of the arc only what lies between the legs while they close"""
    k=int(round(cl(sh)*10)); c=S.__dict__.setdefault('_la',{})
    if k==0: return S.cp['legA'],1.
    if k not in c:
        if not hasattr(S,'_laa'): im=Image_open('assets/cut/fool/compass/legA.png').convert('RGBA'); S._laa=np.asarray(im.resize((im.size[0]//2,im.size[1]//2),3))
        a=S._laa.copy(); y,x=np.mgrid[0:a.shape[0],0:a.shape[1]]*2.; arc=(y>880)&(x>745-(y-470)*.345+10)|(x>1250); an=np.degrees(np.arctan2(x-871.,y-52.)); full=an[arc&(a[...,3]>60)]; lo,hi=full.min(),full.max(); lim=lo+(hi-lo)*(1-k/10.)**1.2-(1. if k==10 else 0.); a[...,3]=np.where(arc&(an>lim),0,a[...,3]); c[k]=S.tex(np.ascontiguousarray(a),key=f'legA{k}')
    return c[k],2.
def parts(S,M,sh,**fx):
    for n,m in act.legs(M,sh):
        if n=='legA': q,z=leg_a(S,sh); m=m@np.diag([z,z,1.])
        else: q=S.cp[n]
        S.sprite_m(q,m,**{**fx,**({} if n!='joint' else dict(shadow=0.))})
def laid(S,t):
    """the Compass in the great palm: it lies where he let go of it, and slides a little deeper when the hand closes"""
    if t<act.OFF: return
    M,sh=act.laid(t,S.inkf); M=np.array([[1,0,0],[0,1,DIP(t)],[0,0,1.]])@M; fx=dict(glint=.35,emit=.08)
    if sh<.01: S.sprite_m(S.hct,M,shadow=.60,shadow_off=(1,6),shadow_blur=4,**fx); return
    parts(S,M,sh,shadow=.45,shadow_off=(2,6),shadow_blur=5,**fx)      # the great hand folds it shut
def tears(S,t,M):
    """one tear, drawn with the pen: it stands in the eye, runs down the cheek and leaves its wet line"""
    p=_kstep(t)-new(act.CRY)-.375      # (scene seconds)
    if p<0: return
    H=M['head']; path=TEAR; u=keys(p,[(0,0.),(.5,.06),(1.5,.78),(2.2,1.)]); q=np.array([[np.interp(v,np.linspace(0,1,len(path)),[a[i] for a in path]) for i in(0,1)]+[1.] for v in np.linspace(0,max(u,.02),12)])@H.T; q=q[:,:2]; c=q[-1]; r=5.2*min(1.,.45+p*1.2)
    def fn(cv):
        P=skia.Path(); P.moveTo(*q[0].tolist()); [P.lineTo(*v.tolist()) for v in q[1:]]
        cv.drawPath(P,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=4.4,Color=0xFF8FA9B4,StrokeCap=skia.Paint.kRound_Cap)); cv.drawPath(P,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=2.4,Color=0xFFE9F1EE,StrokeCap=skia.Paint.kRound_Cap))
        x,y=c.tolist(); D=skia.Path(); D.moveTo(x,y-2.6*r); D.cubicTo(x+.5*r,y-1.2*r,x+1.15*r,y-.5*r,x+1.1*r,y+.25*r); D.cubicTo(x+1.05*r,y+1.4*r,x-1.05*r,y+1.4*r,x-1.1*r,y+.25*r); D.cubicTo(x-1.15*r,y-.5*r,x-.5*r,y-1.2*r,x,y-2.6*r)
        cv.drawPath(D,skia.Paint(AntiAlias=True,Color=0xFFBFD8E2)); cv.drawPath(D,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=1.7,Color=0xFF5A4634)); cv.drawCircle(x-.35*r,y+.1*r,.32*r,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF))
    S.draw2d(fn,res=S.ss*(3 if S.cam[3]>2 else 1))
TEAR=[(468,592),(535,660),(578,745),(588,830),(566,930)]      # in the pixels of his head
def close(S,t,ts):
    """from HOME on: he, the eye, the hand. t: old clock, ts: scene second"""
    T=W(t); plaster(S,T,.86); eye_light(S,t); she(S,t); great_hand(S,t); laid(S,t); great_hand(S,t,'fing')
    if ts+SOON<FALL[1]: sheet(S,ts+SOON)
    a,g=lit(t); k=tl.ramp(t,act.THERE-.05,act.THERE+.4); w=.5*a+.5*g+.45*k; o=1-.35*tl.ramp(t,tl.LID0,tl.LID1);      # her warmth stays on him when the eye is shut
    A=act.state(t,S.inkf); M=ink(S,*act.PLACE,A,t,act.has(t),tint=(.93+.05*w*o,.90-.03*w*o,.83-.10*w*o)); M=M if M is not None else S.inkf.solve(*act.PLACE,A['pose'],False,0,1.,0,5,t); S.fm=(*act.PLACE,0.,M); tears(S,ts,M); last_colour(S,t,M); gift(S,t,M)
NZ,NC=3.2,(-309.,-17.)          # the close view: how near, what it looks at
BZ,BP=1.12,(700.,-250.)          # the eye behind him: how large, where its pupil stands on the screen (softer and further away than he is)
NSOFT="""uniform sampler2D pic; uniform float r; vec4 image(vec2 p){ vec2 uv=p*vec2(540.,540.)/vec2(1920.,1080.)+.5; vec4 c=vec4(0.); for(int i=0;i<40;i++){ float a=float(i)*2.39996,d=sqrt((float(i)+.5)/40.)*r; c+=texture(pic,uv+vec2(cos(a),sin(a))*d/vec2(1920.,1080.)); } return vec4(c.rgb/40.,1.); }"""
NLIT="""uniform sampler2D pic; uniform float k; vec4 image(vec2 p){ vec2 uv=p*vec2(540.,540.)/vec2(1920.,1080.)+.5; vec4 c=texture(pic,uv); vec3 b=c.rgb/max(c.a,1e-3); float x=p.x*.85+p.y*.35; float l=smoothstep(-1.25,.35,x); vec3 q=mix(vec3(.60,.55,.56),vec3(1.16,1.03,.92),l); q=mix(q,vec3(1.28,.84,.62),smoothstep(-.10,.75,x)*.55*k); float mx=max(b.r,max(b.g,b.b)),mn=min(b.r,min(b.g,b.b)); q*=mix(1.,.66,smoothstep(.50,.72,(mx-mn)/max(mx,.01))); return vec4(b*q,c.a); }"""
def near(S,o,ts):
    """close to him, once, before he gives: he looks at the Compass; up at her in the eye; his face lets go. The light of the eye lies on him from the right"""
    T=W(o)
    with S.group(keep=True) as bg: plaster(S,T,.86); eye_light(S,o); she(S,o)
    c=pupil(T).mean(0); S.camera(0,0,0,1)
    with S.group(keep=True) as b2: S.layer_sprite(bg,BP[0]-c[0]*BZ,BP[1]-c[1]*BZ,1920*BZ)
    S.shader(NSOFT,dict(pic=b2['tex'],r=7.)); 
    A=act.state(ts,S.inkf,L=act.NB)
    S.camera(*NC,0,NZ)
    F=S.inkf.parts['eyes']['faces']; f0=dict(F); F['down'],F['up']=F['ndown'],F['nup']      # the same eyes, here with whites
    with S.group(keep=True) as g: M=ink(S,*act.PLACE,A,ts,True,tint=(.96,.90,.81))
    F.update(f0)
    S.camera(0,0,0,1); S.shader(NLIT,dict(pic=g['tex'],k=1.)); S.camera(*NC,0,NZ); tears(S,ts,M)
def last_colour(S,t,M,a0=1.):
    """the last of his colour: one sleeve and the hand are still painted. He holds them up and looks: the paint leaves them grain by grain, from the elbow to the finger tips"""
    if not 14.4<t<act.LIT+.9 or 'foreLo' not in M: return
    if not hasattr(S,'lc'):
        a=np.asarray(Image_open('assets/cut/fool/motley/foreL_open.png').convert('RGBA')).astype(np.float32); h,w=a.shape[:2]; r=np.random.default_rng(5); n=lambda z:cv2.resize(r.random((h//z+1,w//z+1)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); yy,xx=np.mgrid[0:h,0:w].astype(np.float32); m=a[...,3]>60
        u=yy/h*.8+.14*n(60)+.10*n(16)+.12*n(3); u=(u-u[m].min())/(u[m].max()-u[m].min()); T=LC0+(LC1-LC0)*u; b=a.copy(); g=a[...,:3].mean(-1,keepdims=True); b[...,:3]=np.clip(g+(a[...,:3]-g)*1.25,0,255); a=b; ys,xs=np.nonzero(m); i=r.choice(len(xs),5200,replace=False); S.lc=dict(a=a,T=T,q=np.stack([xs[i],ys[i],np.ones(len(i))],1).astype(float),t=T[ys[i],xs[i]],c=a[ys[i],xs[i],:3]/255.,r=r.random((3,len(i))))
    d=S.lc
    if t<LC1+.05:
        a=d['a'].copy(); a[...,3]*=np.clip((d['T']-t)/.04,0,1); a=np.ascontiguousarray(prem(a))
        if not getattr(S,'lcx',None): S.lcx=S.tex(np.zeros_like(a),key='lcx')
        S.lcx.write(a); S.lcx.build_mipmaps(); S.sprite_m(S.lcx,M['foreLo'],opacity=float(a0))
    a=t-d['t']; on=(a>0)&(a<1.1)
    if on.any(): a=a[on]; r=d['r'][:,on]; X=(d['q'][on]@M['foreLo'].T)[:,:2]; X=X+np.stack([-46*a*r[0]+10*np.sin(6*a+7*r[1]),30*a+300*a*a*(.45+.6*r[2])],1); S.points(X,2.8+5.*r[1]**3,np.concatenate([d['c'][on]*1.12,np.clip(1.15-a*(.9+.5*r[2]),0,1)[:,None]],1))
LC0,LC1=15.60,16.55      # (old clock) the paint begins to leave his sleeve | the finger tips are bare
SEAM=(330.,330.)      # the middle of the seam in the pixels of his torso: there the thread comes out in s18 (scenes/s18/bake_seam.py, AT)
def palm(M): return (M['foreRo']@np.array([205.,560.,1.]))[:2]+[4,-16]
def gift(S,t,M):
    """what he gets for it: a spark of her light leaves the eye and comes down into his empty open hand. He looks at it, lays the hand on his breast, and it goes in there: the seam lights up once from behind"""
    if t<act.SPARK or 'foreRo' not in M: return
    c=palm(M); e=pupil(W(t)).mean(0)+[0,-20]; fl=1+.05*math.sin(_kstep(t)*7.1)
    if t<act.THERE:
        f=lambda v:(lambda u:(1-u)**2*e+2*u*(1-u)*np.array([-60.,-120.])+u*u*c)(cl(v)**2*(3-2*cl(v))*.6+cl(v)*.4); D=act.THERE-act.SPARK; on=tl.ramp(t,act.SPARK,act.SPARK+.12); n=46; u=np.array([(t-act.SPARK)/D-.0062*i for i in range(n)]); w=(1-np.arange(n)/n)*on*(u>0); X=np.stack([f(v) for v in u])
        S.points(X,16.+22.*(1-np.arange(n)/n),np.stack([w*0+1.2,w*0+.52,w*0+.20,.26*w**1.5],1),blend='add'); S.points(X[:1],[230],(1.,.32,.12,.30*on),blend='add'); S.points(X[:1],[58],(1.5,.95,.50,.95*on),blend='add')      # the spark and its tail
        return
    s=(M['torso']@np.array([*SEAM,1.]))[:2]; k=tl.ramp(t,act.IN0,act.IN1); g=(1+.8*(1-tl.ramp(t,act.THERE,act.THERE+.5)))*(1-k); c=c*(1-k)+s*k
    if g>0: S.points([c],[330],(1.,.30,.12,.17*fl*g),blend='add'); S.points([c],[140],(1.,.42,.17,.28*fl*g),blend='add'); S.points([c],[46],(1.1,.76,.42,.50*fl*(1-k)),blend='add')
def heart(t):
    """the light under his jacket: up, a moment, and down to a last ember"""
    return tl.ramp(t,act.IN0+.05,act.IN1+.05)*(1-.80*tl.ramp(t,act.IN1+.45,act.IN1+1.35))
def seamlight(S,t,M):
    a=heart(t)
    if a<=0: return
    q=lambda y:(M['torso']@np.array([SEAM[0]+4.7*math.sin(y*.018),SEAM[1]+y,1.]))[:2]; s=q(0.)
    S.points([s],[300],(1.,.30,.10,.26*a),blend='add'); S.points([s],[150],(1.,.44,.16,.40*a),blend='add')
    y=np.linspace(-92,92,60); w=np.cos(y/92*np.pi/2)**.7*(.22+.78*np.abs(np.sin(y*np.pi/27.))**.6); S.points(np.stack([q(v) for v in y]),3.+8.*w,np.stack([w*0+1.35,w*0+.74,w*0+.34,.26*w*a],1),blend='add')      # the seam itself: a thin line of light between its stitches
BLACK=(8/255,7/255,12/255)
# ================================================================== VERSION 3: the new first half
VD=D3+'v5/'; _nv=[None]
def v3(i):
    if _nv[0] is None: _nv[0]=np.array(sorted(int(f[:5]) for f in os.listdir(VD) if len(f)==9))
    a=_nv[0]; return f'{VD}{a[np.abs(a-i).argmin()]:05d}.png'
HK=(4.3,5.25)                   # the engraver sets in when the rings have grown together
OP=8.45                        # his parts begin to open
OPW=lambda t:int(np.clip(math.floor((t-OP)*24+1e-6),0,44))
def fig(S,key,p):
    """one picture of the carved Fool; only the newest two are kept"""
    c=S.__dict__.setdefault('figs',{})
    if key not in c:
        while len(c)>7: k=next(iter(c)); c.pop(k).release(); S._texs.pop('fig'+k,None)
        c[key]=S.tex(Image_open(p).convert('RGBA'),key='fig'+key)
    return c[key]
PIC=[None]      # version 4: another picture than v5 for this moment (v6)
def first(S,t):
    """0 to CUT. Nobody but the rings, the being and its eye"""
    S.shader(ROOM,dict(k=float(.35+.65*tl.ramp(t,2.4,5.)),c=(0.,.05),n=0.)); q=1-tl.ramp(t,0,.95)
    if q>0: S.shader('uniform vec3 col; vec4 image(vec2 p){ float r=length(p*vec2(.62,1.)); return vec4(col*(1.35-.85*smoothstep(.0,1.25,r)),1.); }',dict(col=(.0040,.0065,.0200)),opacity=float(q)); S.post.update(paper=.25*q,sat=1+.04*q,contrast=1+.03*q)      # the night of s40
    T=R.clock(t); p=PIC[0] or v3(round(t*24)); key=(p,None,0)
    if S._last and S._last[0]!=key: S._last[1].release(); S._texs.pop('plaster',None); S._last=None
    if not S._last: S._last=(key,S.tex(np.asarray(Image_open(p).convert('RGBA')),key='plaster'))
    anc=R.project(tl.root(T),t); hk=.78*tl.ramp(t,*HK); CHIP[0]=0.; z_=R.cam(t)[4]/3116.
    pl=lambda:S.shader(PL.replace('PRE','c.rgb/max(c.a,1e-3)'),dict(pic=S._last[1],z=1.,chip=CHIP[0],anc=tuple(float(v) for v in anc),off=(0.,0.),op=1.,ct=1.10,dk=(-300.,-150.,1000.,float(.34*tl.ramp(t,*R.PUSH))),dk2=(323.*z_,440.*z_,266.*z_,0.),mr=-1.,on=0.,oc=(0.,9.,0.),gz=(0.,-1.,0.),FF=1.,hk=float(hk)))
    if t<SET[1]:      # the light sets into plaster from the middle outwards: never two nets over each other
        light40(S,t)
        with S.group(keep=True) as g: pl()
        with S.group(keep=True) as m: front(S,t,0.)
        S.layer(g,mask=m['tex'])
    else: pl()
    if t>R.FIND: inside(S,t)
    if R.PUSH[0]+.3>t>R.OPEN[0]+.2: e=R.project(tl.root(T)+np.array([0,-.9,0]),t); S.points([e],[620.],(.80,.86,1.,.05*tl.ramp(t,R.OPEN[0]+.2,R.OPEN[1])*(1-tl.ramp(t,*R.PUSH))),blend='add')
SET=(.06,1.10); SETC=(150.,-10.)      # when and from where the light sets into plaster: the dark middle of the rings
def front(S,t,inv):
    S.shader('uniform float Rad,inv; uniform vec2 ctr; vec4 image(vec2 p){ vec2 q=p*vec2(540.,-540.)-ctr; float a=1.-smoothstep(Rad-150.,Rad+90.,length(q)+55.*(fbm(q*.012)-.5)); return vec4(mix(a,1.-a,inv)); }',dict(Rad=float(-100.+1500.*tl.ramp(t,*SET,0,1,lambda u:tl.cl(u)**1.5)),inv=float(inv),ctr=SETC))
def light40(S,t):
    """the 1200 rings of light of s40 go on turning while they become plaster (bake_rings40.py)"""
    p=f'{D3}v3r/{round(t*24):05d}.png'
    if not os.path.exists(p): return
    x=np.linspace(0,1,256); L=(255*np.stack([x**1.22,x**1.08,x**.90],1)*(1.,1.,.985)).clip(0,255).astype(np.uint8); a=L[np.asarray(Image_open(p))]
    if getattr(S,'r40',None): S.r40.release(); S._texs.pop('r40',None)
    S.r40=S.tex(np.ascontiguousarray(np.dstack([a,np.full(a.shape[:2],255,np.uint8)])),key='r40')
    with S.group(keep=True) as g: S.sprite(S.r40,0,0,w=1920,tint=(1.10,1.10,1.10),screen=True)
    with S.group(keep=True) as m: front(S,t,1.)
    S.layer(g,mask=m['tex'],blend='add')
LOOKUP=8.95                      # he raises his head: he sees what looks at him
def inside(S,t):
    """in the pupil: he, tiny, carved and whole. Very quietly the rings of the angels round him"""
    P=R.pupil(t); c=P.mean(0); r=np.ptp(P[:,0])/2; a=tl.ramp(t,R.FIND+.02,R.FIND+.24); k=r/560.; ro=t*9
    def hole(cv): q=skia.Path(); q.addPoly([skia.Point(*v) for v in (c+(P-c)*.965).tolist()],True); cv.drawPath(q,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF))
    with S.group(keep=True) as m: S.draw2d(hole)
    def orn(cv):      # thin circles, the ring of the angels as small strokes, and the marks of the Stave
        cv.translate(*c.tolist()); pa=lambda al,w:skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,Color=skia.Color(214,206,188,int(255*al)))
        for q,al,w in((.955,.34,1.6),(.935,.16,1.),(.80,.10,1.1),): cv.drawCircle(0,0,560*k*q,pa(al*.5,w))
        for n in range(72): an=math.radians(n*5+ro); u,v=math.cos(an),math.sin(an); q0,q1=.90,.925 if n%6 else .945; cv.drawLine(u*560*k*q0,v*560*k*q0,u*560*k*q1,v*560*k*q1,pa(.13,1.3))
    i=int(_kstep(t+1e-6)>=LOOKUP)
    with S.group(keep=True) as g:
        S.points([c],[(2.4*r,2.4*r)],(.030,.034,.050,.9)); S.points([c+[0,.30*r]],[(1.9*r,1.7*r)],(.16,.17,.20,.55)); S.draw2d(orn); S.sprite(fig(S,f'p{i}',f'{D3}v5p/{i:05d}.png'),*c,h=1.42*r*1100/900,contrast=1.06,bright=1.1-.36*tl.ramp(t,*R.PUSH))
    S.layer(g,mask=m['tex'],opacity=float(a))
# ------------------------------------------------------------------ he, the light, his shadow. One thing after the other: sheet, light, shadow; wood to dust; gold to the hand; ink; eyes; the sheet falls
COME=(CUT+.375,CUT+.875)          # he stands there alone, his reflection in the eye; then the vellum comes down behind him
FL,HIT=10.75,10.875               # the eye grows bright | the light hits him: his shadow stands on the vellum
D0,D1=11.5,12.625                 # the wood goes to dust, from the side of the light
MORPH=(11.8,12.7)                 # behind the dust the shadow straightens itself: from the wooden man's to the drawn man's, with the shadow of the open Compass in its fist
IN,BACK=(11.9,12.9),(14.625,14.98)    # the lens goes a little nearer | back
PALE=(13.375,13.75)               # till here the shadow alone, still. It pales to ink, its Compass turns to gold; its eyes are shut
EYES=13.875                       # it opens them
FALL=(14.625,15.35)               # the sheet drops away: he is a cut-out again
SHEET=(-485.,-10.,910.,1180.,-1.6)      # middle, width, height, tilt
BOX=(-165.,132.,760.,865.)        # the piece of the screen in the pictures v4s (render_fool.py)
FOOT0,H0=(-150.,690.),930.        # where the carved Fool stands
ZM=(1.38,-262.,-52.)              # how near the lens comes, what it looks at
def pose3(t): return 0 if t<HIT else 1 if t<HIT+.125 else 2
def crop3(i):
    a=np.asarray(Image_open(f'{D3}v4s/{i:05d}.png').convert('RGBA')).astype(np.float32); b=cv2.GaussianBlur(a[...,:3],(0,0),1.1); a[...,:3]=np.clip(a[...,:3]+.7*(a[...,:3]-b),0,255); return a
def dustmap(S):
    if hasattr(S,'dm'): return S.dm
    a=crop3(2); b=crop3(12); h,w=a.shape[:2]; k=BOX[2]/w
    r=np.random.default_rng(6); n=lambda z:cv2.resize(r.random((h//z+1,w//z+1)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); yy,xx=np.mgrid[0:h,0:w].astype(np.float32); m=a[...,3]>30; x0,x1=xx[m].min(),xx[m].max(); u=(x1-xx)/(x1-x0)*.62+yy/h*.16+.10*n(70)+.10*n(14)+.16*n(2); u=(u-u[m].min())/(u[m].max()-u[m].min()); T=D0+(D1-D0)*u
    ys,xs=np.nonzero(m&(b[...,3]<40)); i=r.choice(len(xs),min(len(xs),26000),replace=False); S.dm=dict(a=a,b=b,T=T,X=np.stack([BOX[0]+(xs[i]-w/2)*k,BOX[1]+(ys[i]-h/2)*k],1),c=a[ys[i],xs[i],:3]/255.,t=T[ys[i],xs[i]],r=r.random((4,len(i)))); return S.dm
def wood(S,t):
    if t<D0:
        i=pose3(t); c=S.__dict__.setdefault('w3',{})
        if i not in c: c[i]=S.tex(crop3(i).astype(np.uint8),key=f'w3{i}')
        S.sprite(c[i],BOX[0],BOX[1],w=BOX[2],contrast=1.04); return
    d=dustmap(S)
    if t<D1+.05:
        a=d['a'].copy(); a[...,3]*=np.clip((d['T']-t)/.03,0,1); S.dx=S.tex(np.ascontiguousarray(a.astype(np.uint8)),key='dust') if not getattr(S,'dx',None) else S.dx
        S.dx.write(np.ascontiguousarray(prem(a))); S.dx.build_mipmaps(); S.sprite(S.dx,BOX[0],BOX[1],w=BOX[2],contrast=1.04)
def prem(a): a=a.copy(); a[...,:3]*=a[...,3:]/255.; return a.clip(0,255).astype(np.uint8)
def grains(S,t):
    """every grain keeps its paint: it lifts off, is blown away from the eye, along the sheet, and sinks"""
    if not D0<t<D1+1.2: return
    d=dustmap(S); a=t-d['t']; on=(a>0)&(a<1.15)
    if not on.any(): return
    a=a[on]; r=d['r'][:,on]; X=d['X'][on].copy(); X[:,0]+=-130*a*(.2+r[1])-260*a*a*r[2]+16*np.sin(4*a+6*r[3]); X[:,1]+=-70*a*r[2]+190*a*a*(.15+r[1])+12*np.cos(5*a+6*r[0]); al=np.clip(1.15-a/(.45+.60*r[3]),0,1)*(1-tl.ramp(t,D1+.05,D1+.40)); S.points(X,2.6+4.6*r[1]**3,np.concatenate([d['c'][on]*1.12,al[:,None]],1))
def goldgrains(S,t):
    """the gold does not blow away: the grains of the Compass at his belt go into the fist of the shadow"""
    if not D0<t<MORPH[1]+.3: return
    d=dustmap(S)
    if 'g' not in d:
        r=np.random.default_rng(8); ys,xs=np.nonzero(d['b'][...,3]>90); i=r.choice(len(xs),1300); k=BOX[2]/d['b'].shape[1]; h,w=d['b'].shape[:2]; F=field(S,'comp'); Y,X=np.nonzero(F<-1)
        if not len(X): return      # tools/acting.py draws nothing
        o=np.argsort(Y[(q:=r.choice(len(X),1300))]); i=i[np.argsort(ys[i])]
        d['g']=dict(a=np.stack([BOX[0]+(xs[i]-w/2)*k,BOX[1]+(ys[i]-h/2)*k],1),b=np.stack([X[q][o]-960.,Y[q][o]-540.],1),c=d['b'][ys[i],xs[i],:3]/255.,t=d['T'][ys[i],xs[i]],r=r.random((3,1300)))
    g=d['g']; u=np.clip((t-g['t'])/(.55+.30*g['r'][0]),0,1); on=(u>0)&(u<1); u=u[on,None]; e=u*u*(3-2*u); X=g['a'][on]*(1-e)+g['b'][on]*e+np.stack([26*(g['r'][1][on]-.5),-60-70*g['r'][2][on]],1)*np.sin(np.pi*u)
    if len(X): S.points(X,4.4,np.concatenate([np.clip(g['c'][on]*1.5,0,1.4),np.clip(6*(1-u),0,1)],1))
def lit3(t): return tl.ramp(t,FL,HIT,0,1,s3)
def sheet_at(t):
    """where the vellum hangs: it comes down like a blind, sways once, and drops away"""
    x,y,w,h,ro=SHEET; u=cl((t-COME[0])/(COME[1]-COME[0])); a=t-COME[1]; f=max(0.,(t-FALL[0])/(FALL[1]-FALL[0])); return x+(3.*math.sin(a*9)*math.exp(-4*a) if a>0 else 0),y-1330*(1-u)**1.8+1550*f**2.3,ro+(2.4*math.sin(a*11)*math.exp(-3.5*a) if a>0 else 0)*.6-10*f**1.7,f
def sheet(S,t):
    x,y,ro,f=sheet_at(t); _,_,w,h,_=SHEET; L=.34+.66*lit3(t)
    if f>=1: return
    if not hasattr(S,'vel'): S.vel=S.tex('assets/plates/s01/vel_a.jpg')
    if not hasattr(S,'rim_'):
        r=np.random.default_rng(3); q=[]; n=26
        for (ax,ay),(bx,by) in(((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))):
            for i in range(n): u=i/n; b=.0032*r.normal()+.012*math.sin(u*math.pi)*(-1 if ax==bx else .5); q.append(((ax+(bx-ax)*u)*w/2*(1+b*(ax==bx)),(ay+(by-ay)*u)*h/2*(1+b*(ay==by))))
        S.rim_=q
    z,cx,cy=S.cam[3],S.cam[0],S.cam[1]
    def edge(cv,bl=0.,dx=0.,dy=0.):
        cv.scale(z,z); cv.translate(x-cx+dx,y-cy+dy); cv.rotate(ro); P=skia.Path(); P.addPoly([skia.Point(*v) for v in S.rim_],True); p=skia.Paint(AntiAlias=True,Color=0xFFFFFFFF if not bl else 0xB0000000)
        if bl: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,bl))
        cv.drawPath(P,p)
    S.draw2d(lambda cv:edge(cv,26.,-20.,24.),screen=True)      # its shadow on the plaster behind
    with S.group(keep=True) as m: S.draw2d(edge,screen=True)
    a=math.radians(ro); q=lambda X,Y:[x+math.cos(a)*X-math.sin(a)*Y,y+math.sin(a)*X+math.cos(a)*Y]
    with S.group(keep=True) as v:
        S.sprite(S.vel,x,y,h=h*1.06,rot=ro,tint=(1.14*L,1.075*L,1.02*L)); X=(w*.5+90,-h*.18); S.points([q(-1.3*X[0],-1.2*X[1])],[2100],(.05,.035,.02,.62)); S.points([q(X[0]-150,X[1])],[900],(.30,.29,.25,.42*lit3(t)),blend='add'); S.points([q(-w*.18,0)],[(90,h*1.5)],(0,0,0,.10)); S.points([q(w*.30,0)],[(70,h*1.5)],(1,1,1,.05),blend='add')      # two soft waves of the skin
        yield_=getattr(S,'on_sheet',None)
        if yield_: yield_()
    S.layer(v,mask=m['tex'])
# ---- the shadow: a distance field, so that its edge can be sharp near him and soft far away, and one outline can turn into the other
def sdf(a): a=(a>.5).astype(np.uint8); return cv2.distanceTransform(1-a,cv2.DIST_L2,5)-cv2.distanceTransform(a,cv2.DIST_L2,5)
def field(S,k):
    c=S.__dict__.setdefault('_sd',{})
    if k not in c:
        if k in('ink','comp'):
            cam=S.cam; S.camera(0,0,0,1); a=act.state(S0+.01,S.inkf); a['swap']={**a['swap'],'eyes':'closed'}
            
            with S.group(keep=True) as g:
                if k=='ink': ink(S,*act.PLACE,a,0.,True,comp=False)
                else: S.sprite_m(S.hct,act.compass(S.inkf,S.inkf.solve(*act.PLACE,a['pose'],False,0,1.,0,5,0.),a))
            t=g['tex']; q=np.frombuffer(t.read(),np.float16).reshape(t.size[1],t.size[0],4)[::-1,:,3].astype(np.float32); S.cam=cam; S._cur.use(); q=cv2.resize(q,(1920,1080),interpolation=cv2.INTER_AREA)
        else:      # the carved man, thrown on the sheet: from his feet to the feet of the drawn man, larger
            a=crop3(k)[...,3]/255.; h,w=a.shape; z=act.PLACE[2]/H0; e=BOX[2]/w*z; ox=960+act.PLACE[0]+(BOX[0]-FOOT0[0])*z-w/2*e; oy=540+act.PLACE[1]+(BOX[1]-FOOT0[1])*z-h/2*e; q=cv2.warpAffine(a,np.array([[e,0,ox],[0,e,oy]],np.float32),(1920,1080))
        c[k]=cv2.GaussianBlur(sdf(q),(0,0),1.4)[:,:1240]
    return c[k]
def shade(S,t,pal):
    """pal 0: his shadow, sharp and flat. pal 1: it has paled, only a dark breath round the drawn man is left, so that he stands light on the vellum"""
    k=tl.ramp(t,*MORPH,0,1,s3); i=pose3(t); key=(i,round(k,3),round(pal,3))
    if getattr(S,'_shk',None)!=key:
        mix=None
        D=field(S,i); I=field(S,'ink'); C=field(S,'comp')
        if k>=1: D=I
        elif k>0 and (I<0).any():      # first both outlines are brought over each other (crown on crown, hand on hand, the same feet), then one turns into the other grain by grain, as the wood does: so no arm gets lost on the way
            bb=lambda F:(lambda y,x:(x.min(),x.max(),y.min()))(*np.nonzero(F<0)); (a0,a1,at_),(b0,b1,bt)=bb(D),bb(I); ft=1525.; sx,sy=(b1-b0)/(a1-a0),(ft-bt)/(ft-at_); W_=lambda F,u,v,c,d:cv2.warpAffine(F,np.array([[u,0,c],[0,v,d]],np.float32),(1240,1080),borderMode=cv2.BORDER_REPLICATE)
            ux,uy=1+(sx-1)*k,1+(sy-1)*k; l=a0+(b0-a0)*k; vx,vy=ux/sx,uy/sy; A_=W_(D,ux,uy,l-a0*ux,ft-ft*uy); B_=W_(I,vx,vy,l-b0*vx,ft-ft*vy); mix=(A_,B_)
        if not hasattr(S,'shx'): S.shx=S.tex(np.zeros((1080,1240,4),np.uint8),key='shx')
        e=lambda F:(lambda u:u*u*(3-2*u))(np.clip(.5-F/2.4,0,1)); u=e(D)
        if mix:
            if not hasattr(S,'_shn'): q=np.random.default_rng(12); z=lambda n:cv2.resize(q.random((1080//n+1,1240//n+1)).astype(np.float32),(1240,1080),interpolation=cv2.INTER_CUBIC); n_=.45*z(2)+.25*z(9)+.30*z(80); S._shn=(n_-n_.min())/(n_.max()-n_.min())
            mm=np.clip((k*1.16-.08-np.clip((S._shn-.2)/.6,0,1))/.08+.5,0,1); u=e(mix[0])*(1-mm)+e(mix[1])*mm; D=mix[0]*(1-k)+mix[1]*k
        uc=e(C)*np.clip((tl.ramp(t,MORPH[0]+.35,MORPH[1]+.05)*1.16-.08-np.clip((S._shn-.2)/.6,0,1))/.08+.5,0,1) if k>0 and hasattr(S,'_shn') else e(C) if k>=1 else 0.
        al=np.maximum(u,uc)*(1-pal)*.93; ha=(1-u)*pal*(.20+.36*np.exp(-np.maximum(D,0)/55.)); al=al+ha; a=np.zeros((1080,1240,4),np.uint8); a[...,3]=al*255; c=(.050,.036,.030) if pal<=0 else tuple(x+(y-x)*pal for x,y in zip((.050,.036,.030),(.13,.080,.045)))
        for n in range(3): a[...,n]=al*255*c[n]
        S.shx.write(a); S.shx.build_mipmaps(); S._shk=key
    S.sprite(S.shx,-340,0,w=1240)
CONE="""uniform vec2 e; uniform float w,k; uniform vec3 cm; vec4 image(vec2 p){ vec2 q=p*vec2(540.,-540.)/cm.z+cm.xy,d=q-e; float a=-d.x; float h=w*.93+max(a,0.)*.40; float y=abs(d.y-max(a,0.)*.16); float i=smoothstep(h,h*.70,y)*smoothstep(w*.5,w*1.6,a)*exp(-max(a,0.)/620.); i*=.86+.14*fbm(vec2(d.y/(h+1.)*5.,1.)); return vec4(vec3(1.,.98,.92)*i*k,1.); }"""
def lens3(t): k=tl.ramp(t,*IN)*(1-tl.ramp(t,*BACK)); z=ZM[0]**k; w=(1-1/z)/(1-1/ZM[0]); return z,ZM[1]*w,ZM[2]*w
def second(S,t):
    o=t; NOW[0]=max(o,S0); T=W(NOW[0]); z,cx,cy=lens3(t); S.shader(ROOM,dict(k=1.,c=(0.,.05),n=0.)); e=pupil(T).mean(0); w=np.ptp(pupil(T)[:,0])/2; ls=lit3(t)*(1-.72*tl.ramp(t,*PALE))*(1-tl.ramp(t,14.45,14.85))
    with S.group(keep=True) as bg:
        plaster(S,T,.86); eye_light(S,NOW[0])
        if t<HIT+.5: S.sprite(fig(S,'p1',f'{D3}v5p/00001.png'),*(e+[-.04*w,.04*w]),h=1.55*w,opacity=.80*(1-lit3(t)))      # his reflection, as we have just seen it
        if ls>0: S.points([e],[1.30*w],(1.1,1.09,1.02,.85*ls),blend='add'); S.points([e],[3.0*w],(.9,.93,1.,.16*ls),blend='add')      # only the core of the lens is white
    S.camera(cx,cy,0,z); S.layer_sprite(bg)
    A=act.state(S0+.01,S.inkf); pal=tl.ramp(t,*PALE); shut=t<EYES
    if shut: A={**A,'face':'calm','swap':dict(eyes='closed',mouth='flat',brows='calm')}
    elif t<EYES+.125: A={**A,'swap':{**A['swap'],'eyes':'half'}}
    else: A={**A,'swap':{**A['swap'],'eyes':'wide'}}
    f=tl.ramp(t,FALL[0]-.125,FALL[0]+.06); g=None
    if t>=PALE[0] and f<1:
        with S.group(keep=True) as g: ink(S,*act.PLACE,A,0.,True,tint=(1.18,1.17,1.20),comp=False)
    def on():
        if HIT<=t: shade(S,t,pal)
    S.on_sheet=on; sheet(S,t); S.on_sheet=None
    if g is not None: S.layer(g,blend='mul',opacity=float(pal*(1-f)))      # only its lines stand on the vellum
    if ls>0: S.shader(CONE,dict(e=(float(e[0]),float(e[1])),w=float(w),k=float(.17*ls),cm=(cx,cy,z)),blend='add')
    if f>0: M=ink(S,*act.PLACE,A,0.,True,shadow=.45*tl.ramp(t,*FALL),shadow_off=(-16,20),shadow_blur=22,**({} if f>=1 else dict(opacity=f))); last_colour(S,o,M,tl.ramp(t,FALL[0],FALL[0]+.25))
    elif t>=PALE[0]:
        M=S.inkf.solve(*act.PLACE,A['pose'],False,0,1.,0,5,0.); S.sprite_m(S.hct,act.compass(S.inkf,M,A),glint=.35,emit=.08,shadow=.35*pal,shadow_off=(4,7),shadow_blur=7,opacity=float(pal)); S.inkf.draw(*act.PLACE,hide=set(S.inkf.parts)-{'handR'},tint=(1.16,1.05,.84),t=0.,pose=A['pose'],seed=5,jitter=.6,opacity=float(pal))
    if EYES+.125<=t: S.fool.draw(*act.PLACE,face=A['face'],swap=A['swap'],hide=set(S.fool.parts)-{'eyes'},tint=(1.22,1.21,1.17),t=0.,pose=A['pose'],seed=5,jitter=.6)      # its eyes are the whitest thing on the sheet
    if t<D1+.05: wood(S,t)
    grains(S,t); goldgrains(S,t)
# ================================================================== VERSION 4: the void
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
def waves(S,t,op):
    """the shader of version 1: one, two, three sources of light on a plane that faces us"""
    T=V.Tw(t); C=V.CAM0; r,u,f=V.basis(np.array([0,1.,0])); M=tl.rx(90*tl.D2R); (a,b,c),A=tl.sources(T); k=tl.ramp(T,6.5,8.0)
    S.shader(WAVE.replace('uniform vec3 sp[7];','const vec3 sp[7]=vec3[7](%s);'%','.join('vec3(%.4f,%.4f,%.4f)'%tuple(x) for x in SPEC)),dict(C=tuple(C),rt=tuple(r),up=tuple(u),fw=tuple(f),ex=tuple(M[:,0]),ey=tuple(M[:,1]),ez=tuple(M[:,2]),FF=float(V.F0),wt=tl.OM*T,LAM=tl.LAM,s0=a,s1=b,s2=c,AA=tuple(A),ring=float(tl.ramp(T,5.3,6.0)*(1.05-.80*k)*(1+.8*(1-tl.ramp(T,6.4,7.4)))),cont=float(.92*tl.ramp(T,6.2,7.0)*(1+.5*(1-tl.ramp(T,6.4,7.4)))),lvl=float(.965-.20*k),fr=1e3,only=0.,amp=0.),opacity=float(op),blend='add')
V6=D3+'v6/'
def void(S,t):
    """RG to LOOSE1: the hole, the waves, the net of 246 threads"""
    S.shader(ROOM,dict(k=.35,c=(0.,.05),n=0.)); w=tl.ramp(t,V.DV-.32,V.DV)*(1-tl.ramp(t,*V.WAVEOUT))
    if w>0: waves(S,t,w)
    op=1-tl.ramp(t,V.DV-.16,V.DV+.16) if t<4.2 else 1.
    if op<=0 or 4<t<V.RISE[0]-1e-6: return
    p=f'{V6}{round(t*24):05d}.png'; key=(p,None,0)
    if S._last and S._last[0]!=key: S._last[1].release(); S._texs.pop('plaster',None); S._last=None
    if not S._last: S._last=(key,S.tex(np.asarray(Image_open(p).convert('RGBA')),key='plaster'))
    S.shader(PL.replace('PRE','c.rgb/max(c.a,1e-3)'),dict(pic=S._last[1],z=1.,chip=0.,anc=(0.,0.),off=(0.,0.),op=float(op),ct=1.10,dk=(0.,0.,1.,0.),dk2=(0.,0.,1.,0.),mr=-1.,on=0.,oc=(0.,9.,0.),gz=(0.,-1.,0.),FF=1.,hk=0.))
END=28.375      # from here plain near-black
def draw(S,t):
    if t<V.LOOSE1-1e-6:
        S.camera(0,0,0,1); S.post.update(paper=0.,vig=.22,vcol=(.5,.5,.55),bloom=.36,thresh=.96,grain=.020,contrast=1.,sharpen=.12,fade=0.,fcol=BLACK)
        if t<V.RG-1e-6: NOW[0]=S0; PIC[0]=f'{V6}{round(t*24):05d}.png'; first(S,t); PIC[0]=None      # the light sets into plaster, the rings turn: at normal speed
        else: void(S,t)
        return
    PIC[0]=f'{V6}{round(t*24):05d}.png' if t<V.END6-1e-6 else None      # the threads lie down as the being, all wings together
    t-=SHIFT; o=old(t); NOW[0]=o if t>=HOME-SOON else S0; S.camera(0,0,0,1)
    S.post.update(paper=0.,vig=.22,vcol=(.5,.5,.55),bloom=.36,thresh=.96,grain=.020,contrast=1.,sharpen=.12,fade=0.,fcol=BLACK)
    if t>=END: S.shader('vec4 image(vec2 p){ return vec4(0.,0.,0.,1.); }'); S.post.update(fade=1.); return      # the eye is closed: plain near-black, where scene 17 begins
    if early(t)<CUT: first(S,early(t))
    elif t<HOME-SOON: second(S,early(t))
    elif NEAR[0]-1e-6<=t<NEAR[1]-1e-6: near(S,o,t)
    else: S.shader(ROOM,dict(k=1.,c=(0.,.05),n=0.)); close(S,o,t)
    if t>new(tl.LID1)-.06: S.post.update(fade=tl.ramp(t,new(tl.LID1)-.06,END,0,1,s3))      # the lids close in full light; only then it gets dark
