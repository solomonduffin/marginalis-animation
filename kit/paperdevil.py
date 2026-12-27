"""THE PAPER DEVIL: one devil of the Vigne book (green d7, Bodleian MS. Douce 134 fol. 99r), cut out of paper that was folded in the middle. Snip him, and there are two; two unfold into eight, eight into sixty.
Sheet: docs/cast/paperdevil.jpg. Test: scenes/t_paperdevil, research/pass3/img/paperdevil_test.mp4. Art: assets/cut/paperdevil (made by scenes/t_paperdevil/bake.py).

    from kit import paperdevil as PD          # nothing to load in setup(); the first call loads (0.3 s)
    PD.devil(S,x,y,h,t,act='walk',face='busy')                       one devil. (x,y) = the ground under the crease, h = from the soles to the tips of the horns
    PD.snip(S,x,y,h,t-T0)                                            the whole trick from the cut on: two halves, silence, twitch, two, eight (times in SNIP)
    PD.row(S,x,y,h,n,t,open=n,face='glee')                           a straight chain, hand in hand, x = its middle (or anchor=0 its left end)
    PD.chain(S,path,n,h,t,open=n)                                    a chain along any line: path = points (X,Y) or (X,Y,Z) on the stage, Z away from us
    PD.ring(S,x,y,rx,h,n,t,part='back'); ...tower...; PD.ring(...,part='front')         a garland round something. The far side shows the bare backs of the paper
    PD.garland(S,x,y,rx,h,turns,rise,n,t,part=...)                   the same winding upwards, for a tower or a figure
    c=PD.claps(t-T1,(60,24,8,1)); PD.row(...,n=60,open=c.open,pad=c.pad); S.shake=c.shake          the chain folds itself up: clap, clap, clap
    PD.hide(S,x,y,h,t,out=.6)                                        the last one hides behind the Fool who stands at (x,y) with height h: draw it before him
Everything about a devil depends only on t. Bodies move 8 poses a second by themselves; paths and cameras may be smooth.

WORDS
 act / pose: 'walk' (busy, hook on his shoulder, 2 steps a second; rate=), 'still' (stands with the hook), 'march' (chain step), 'stand', 'stop' (feet apart, THE pose when all stop), 'cower' (hides, fists at his cheeks), 'lift' (walks with both arms up: carries something on his head).
   The names of single drawings work too: stand stepL stepR stop walkA walkB still cower liftA liftB.
 face: 'busy' 'glee' 'fear' 'wrong' (the smile hangs down; it is the glee mouth turned upside down, so at the end of the film 'glee' IS his smile turned round). A word, or a function i -> word. They all change at once if you change the word.
 wrong=5: devil no. 5 has the wrong smile and is always half a step late. In fear he has the fear face like all.
 fold: how far the zigzag stays open, degrees (12 = nearly flat, 35 = clearly paper, 88 = shut). wave=(amp degrees, devils per second, width in devils): a fold runs along the chain.
 open: how many devils are unfolded; the rest is a thin stack at the end that travels along. May be a fraction. side='end' | 'both' (unfolds from the middle to both sides).
 part: 'all' | 'back' | 'front' (behind or in front of the path's own middle line Z=0).
 back=1 on devil(): shows his bare vellum back. pitch: how far we look down (.0 from the side, .30 default for rings, .80 for the halves on the floor: more than the floor really has, so that the bare paper is seen).
 look: tint=(r,g,b) bright=1 opacity=1 flat=0..1 flatcol=(r,g,b) shadow=.4 thick=1 (cut edge). Works inside S.group, so TR.lit(S,g,T) gives him the light of the hole.
SIZES: the drawing is 1180 px high; good to h=1300. Under h=60 use shadow=.2. The test film (sixty of them, the tower, the hole, the Fool) takes about 0.035 s a frame at 960 x 540.
LIMITS: the arms do not bend in a chain (hands must meet), only legs, bounce and folds move. What hangs over the hands is cut there: that is right, the next one begins there."""
import os,json,math
import numpy as np
from .motion import step,clamp,smooth,rnd,rnds,pick,keys
from .engine import LIB,ROOT
D='assets/cut/paperdevil/'
POSES=('stand','stepL','stepR','stop','walkA','walkB','still','cower','liftA','liftB'); FACES=('glee','busy','fear','wrong')
VSH='''#version 430
in vec2 pos; in vec3 uvw; in vec4 a; in vec2 b; uniform vec2 R; out vec3 q; flat out vec4 A; out vec2 B; void main(){ q=uvw; A=a; B=b; vec2 s=pos/R; gl_Position=vec4((s.x*2.-1.)*uvw.z,(1.-s.y*2.)*uvw.z,0.,uvw.z); q=vec3(uvw.xy,1.); }'''
FSH='''#version 430
'''+LIB+'''
in vec3 q; flat in vec4 A; in vec2 B; out vec4 o; uniform sampler2DArray body,face; uniform vec4 fb; uniform vec2 sz; uniform float halfw,opacity,flatk,crease; uniform vec3 tint,flatc,vel;
// A: body layer, face layer, side (1 front, -1 back), mode (0 paper, 1 shadow, 2 cut edge) ; B: shade, strength
void main(){ vec2 u=q.xy; vec4 c=texture(body,vec3(u,A.x),A.w>.5&&A.w<1.5?2.6:-.6);
 if(A.w>1.5){ o=vec4(vel*.50*tint*B.x,1.)*smoothstep(.3,.7,c.a)*opacity; o.rgb=mix(o.rgb,flatc*o.a,flatk); return; }
 if(A.w>.5){ o=vec4(vec3(.05,.025,.03),1.)*c.a*B.y*opacity; return; }
 float a=c.a; vec3 r; float du=(u.x-.5)*sz.x; 
 if(A.z>0.){ r=c.rgb; vec2 f=(u-fb.xy)/(fb.zw-fb.xy); vec4 k=(f.x<0.||f.y<0.||f.x>1.||f.y>1.)?vec4(0):texture(face,vec3(f,A.y),-.6); r=r*(1.-k.a)+k.rgb; r*=a>1e-3?1.:0.; }
 else { float n=fbm(u*sz*.018)*.7+.3*vnoise(u*sz*vec2(.5,.09)); float g=dot(c.rgb,vec3(.33)); r=vel*(.86+.26*n)*mix(1.,.86+.14*smoothstep(.1,.7,g),.8)*a; }
 float e=exp(-du*du/3.)*.55+exp(-abs(du)/11.)*.22; float side=du>0.?1.:-1.; r*=1.-crease*(e*.75); r+=vel*a*crease*.30*exp(-(du-3.2)*(du-3.2)/3.);          // the fold: worn dark line, light lip beside it
 float dh=(abs(u.x-.5)-halfw)*sz.x; r*=1.-crease*.5*exp(-dh*dh/10.);
 r*=B.x*tint; r=mix(r,flatc*a,flatk); o=vec4(r,a)*opacity; }'''
def _load(S):
    if hasattr(S,'_pdv'): return S._pdv
    from PIL import Image
    g=S._gl; m=json.load(open(os.path.join(ROOT,D+'meta.json'))); V=type('PD',(),{})(); prem=lambda a:np.concatenate([(a[...,:3].astype(np.uint16)*a[...,3:]//255).astype(np.uint8),a[...,3:]],-1)
    B=[prem(np.asarray(Image.open(os.path.join(ROOT,D+f'body_{n}.png')).convert('RGBA'))) for n in POSES]; F_=[prem(np.asarray(Image.open(os.path.join(ROOT,D+f'face_{n}.png')).convert('RGBA'))) for n in FACES]
    def arr(L): t=g.texture_array((L[0].shape[1],L[0].shape[0],len(L)),4,np.ascontiguousarray(np.stack(L)).tobytes()); t.build_mipmaps(); t.anisotropy=8.; t.repeat_x=t.repeat_y=False; return t
    V.body,V.face=arr(B),arr(F_); V.p=g.program(vertex_shader=VSH,fragment_shader=FSH); V.w,V.h=m['size']; V.foot=m['foot']; V.top=16.; V.fb=m['face_box']; V.half=m['half']; V.H=V.foot-V.top; S._pdv=V; return V
def halfwidth(h): """length of one panel (half a devil, crease to hand) for the height h: a devil is two of these wide"""; return h*(.41346*686)/(1222.98-16)
def _draw(S,Q,part='all',shadow=.4,shadow_off=(5,8),thick=1.,tint=(1,1,1),bright=1.,opacity=1.,flat=0.,flatcol=(0,0,0),crease=1.,z=0,pad=0,sort=True):
    """Q: list of panels (P (rows,2,3) = left and right edge from top to sole in stage units: x, y, depth | u0,u1 | body | face)"""
    import moderngl
    V=_load(S); C=S.cammat(z)
    if C is None or not Q or opacity<=0: return
    if sort: Q=sorted(Q,key=lambda q:-q[0][...,2].mean())
    ss=S.ss*S.cam[3]; out=[]; tw=np.array(tint,float)*bright
    for P,u0,u1,bd,fc in Q:
        n=len(P); vv=np.linspace(0,1,n); W=1+P[...,2]/2600.; xy=P[...,:2]@C[:2,:2].T+C[:2,2]
        d1=xy[0,1]-xy[0,0]; d2=xy[-1,0]-xy[0,0]; ar=d1[0]*d2[1]-d1[1]*d2[0]; sd=1. if ar>0 else -1.
        e1=P[0,1]-P[0,0]; e2=P[-1,0]-P[0,0]; N=np.cross(e1,e2); N=N/max(np.linalg.norm(N),1e-6); N=N if N[2]<0 else -N; sh=clamp(1+.95*(N@np.array([-.92,-.36,-.70])-.70),.60,1.22)
        if abs(ar)/max(np.hypot(*d2),1e-6)<1.2*S.ss: continue          # edge on: nothing to see
        k=float(np.hypot(*(xy[-1,0]-xy[0,0])))/max(S.ss,1e-6)
        q=np.zeros((n,2,11)); q[...,2]=np.array([u0,u1]); q[...,3]=vv[:,None]; q[...,4]=W; q[...,5]=bd; q[...,6]=fc; q[...,7]=sd; q[...,9]=sh; q[...,10]=1
        if n>2:          # a bent sheet is shaded row by row
            t=np.gradient(P[:,0],axis=0); t/=np.maximum(np.linalg.norm(t,axis=1),1e-6)[:,None]; ew=e1/max(np.linalg.norm(e1),1e-6); M=np.cross(np.broadcast_to(ew,t.shape),t); M=np.where(M[:,2:3]<0,M,-M); q[...,9]=np.clip(1+.95*(M@np.array([-.62,-.36,-.70])-.70),.62,1.20)[:,None]
        def put(off,mode,st=1.):
            r=q.copy(); r[...,:2]=xy+np.array(off)*ss; r[...,8]=mode; r[...,10]=st; i=np.arange(n-1); 
            for a,b,c in((r[:-1,0],r[:-1,1],r[1:,0]),(r[:-1,1],r[1:,1],r[1:,0])): out.append(np.stack([a,b,c],1).reshape(-1,11))
        s=clamp(k/500.,.25,1.6)
        if shadow>0: put((shadow_off[0]*s,shadow_off[1]*s),1,shadow)
        for j in range(int(pad),0,-1): put((1.5*thick*s*(1+j*1.5),1.1*thick*s*(1+j*1.5)),2 if j%2 else 2)
        if thick>0: put((1.5*thick*s,1.7*thick*s),2)
        put((0,0),0)
    if not out: return
    d=np.concatenate(out).astype('f4'); g=S._gl; b=g.buffer(d.tobytes()); p=V.p; va=g.vertex_array(p,[(b,'2f 3f 4f 2f','pos','uvw','a','b')])
    S._cur.use(); V.body.use(0); V.face.use(1); u=dict(body=0,face=1,R=(S.RW,S.RH),fb=tuple(V.fb),sz=(V.w,V.h),halfw=V.half,opacity=float(opacity),flatk=float(flat),crease=float(crease),tint=tuple(tw),flatc=tuple(map(float,flatcol)),vel=(.85,.78,.635))
    for a_,v in u.items():
        if a_ in p: p[a_]=v
    g.blend_func=(moderngl.ONE,moderngl.ONE_MINUS_SRC_ALPHA); va.render(moderngl.TRIANGLES); va.release(); b.release()
LOOK=('shadow','shadow_off','thick','tint','bright','opacity','flat','flatcol','crease','z','pad')
def _look(k): return {a:k.pop(a) for a in LOOK if a in k}
def _proj(P,o,pitch):
    """world (X right, Y down, Z away) -> stage x, y, depth, seen from a little above"""
    c,s=math.cos(pitch),math.sin(pitch); P=np.asarray(P,float); y=P[...,1]*c-P[...,2]*s; z=P[...,2]*c+P[...,1]*s; m=1/(1+z/2600.); return np.stack([o[0]+P[...,0]*m,o[1]+y*m,z],-1)
def _pose(act,t,i,wrong,rate):
    """name of the drawing, and how high the step lifts him (0..1)"""
    late=.5 if wrong is not None and i==wrong else 0.; b=step(t)*rate*2-late; k=int(math.floor(b+1e-6)); u=b-k
    if act in('march','walk','lift'): a=dict(march=('stepL','stepR'),walk=('walkA','walkB'),lift=('liftA','liftB'))[act]; return a[k%2],(1. if u<.45 else .35)
    return act,0.
def _face(f,i,wrong):
    f=f(i) if callable(f) else (f[i%len(f)] if isinstance(f,(list,tuple)) else f); return FACES.index('wrong' if (i==wrong and f in('glee','wrong')) else f)
def _strip(K,U,V,h,n,acts,faces,i0=0):
    """panels between the knots K (2n+1,3) with up vectors U; every devil has a hand, a crease, a hand"""
    s=h/V.H; up=V.foot*s; dn=(V.h-V.foot)*s; Q=[]
    for i in range(n):
        for j in(0,1):
            a,b=2*i+j,2*i+j+1
            P=np.stack([np.stack([K[a]+U[a]*up,K[b]+U[b]*up]),np.stack([K[a]-U[a]*dn,K[b]-U[b]*dn])]); Q.append((P,.5-V.half if j==0 else .5,.5 if j==0 else .5+V.half,POSES.index(acts[i]),faces[i]))
    return Q
# ---------------------------------------------------------------- one devil
def devil(S,x,y,h,t,act='walk',face='busy',flip=False,fold=14.,turn=0.,rot=0.,rate=1.,bounce=1.,pitch=0.,back=0,bend=0.,wrong=False,**k):
    """one paper devil. turn: degrees about his upright axis (90 = edge on, 180 = his bare back), rot: he leans on the picture, fold: the crease, bend: degrees his paper curls forwards (minus: backwards)"""
    V=_load(S); L=_look(k); a,lift=_pose(act,t,0,0 if wrong else None,rate); w=halfwidth(h)
    if act in('walk','march','lift'): rot=rot+(3.2 if a.endswith(('A','L')) else -3.2)*bounce; y=y-lift*.022*h*bounce
    f=math.radians(fold); K=np.array([[-w*math.cos(f),0,w*math.sin(f)*.5],[0,0,-w*math.sin(f)*.5],[w*math.cos(f),0,w*math.sin(f)*.5]])
    Q=_strip(K,np.repeat(np.array([[0,-1.,0]]),3,0),V,h,1,[a],[_face(face,0,0 if wrong else None)])
    if bend: Q=[(_curl(P,bend),*q) for P,*q in Q]
    if flip: Q=[(P[:,::-1]*np.array([-1.,1,1]),u1,u0,c,d) for P,u0,u1,c,d in Q]
    M=_rot(0,turn+(180 if back else 0),rot); _draw(S,[(_proj(P@M.T,(x,y),pitch),*q) for P,*q in Q],**L)
def hide(S,x,y,h,t,out=.6,side=1,face='fear',**k):
    """the last one hides behind the Fool who stands at (x,y) with the height h. Draw it BEFORE him. out 0..1: how far he looks out, side 1 = at the right, -1 = at the left. His knees shake while face='fear'"""
    p=step(t); j=(1 if int(p*8)%2 else -1)*(.0045 if face=='fear' else 0.); devil(S,x+side*(.02+.20*out)*h+j*h,y-.035*h,.51*h,t,act='cower',face=face,rot=side*(4+7*out),**k)
def _rot(ax,ay,az):
    """ax: falls towards us, ay: turns about the upright, az: leans to the right"""
    a,b,c=map(math.radians,(ax,ay,az)); X=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]); Y=np.array([[math.cos(b),0,-math.sin(b)],[0,1,0],[math.sin(b),0,math.cos(b)]]); Z=np.array([[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1.]]); return Y@X@Z
def _curl(P,deg,n=9):
    """bend a flat panel: it curls towards us from the soles up"""
    e=P[0,0]-P[1,0]; L=np.linalg.norm(e); u=e/L; w=P[1,1]-P[1,0]; w=w/max(np.linalg.norm(w),1e-6); N=np.cross(w,u); an=np.radians(deg)*np.linspace(0,1,n); st=L/(n-1); c=np.zeros((n,3))
    for i in range(1,n): c[i]=c[i-1]+st*(u*math.cos(an[i])+N*math.sin(an[i]))
    c=c[::-1]; return np.stack([P[1,0]+c,P[1,1]+c],1)
# ---------------------------------------------------------------- the chain
class _Path:
    def __init__(s,pts):
        p=np.asarray(pts,float); p=np.concatenate([p,np.zeros((len(p),1))],1) if p.shape[1]==2 else p; s.p=p; s.s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; s.L=s.s[-1]
    def at(s,q):
        q=np.asarray(q,float); o=np.stack([np.interp(q,s.s,s.p[:,i]) for i in range(3)],-1); a=s.p[1]-s.p[0]; b=s.p[-1]-s.p[-2]; a=a/np.linalg.norm(a); b=b/np.linalg.norm(b); o=o+np.minimum(q,0)[...,None]*a+np.maximum(q-s.L,0)[...,None]*b; return o
def chain(S,path,n,h,t,open=None,act='march',face='glee',fold=13.,wave=None,wrong=None,side='end',mid=None,anchor=0.,shift=0.,up='upright',part='all',rate=1.,bounce=1.,origin=(0.,0.),pitch=0.,pad=None,stay=0,hidden=(),ret=False,**k):
    """n devils hand in hand along path (points in stage units, x right, y down, z away; the ground they walk on).
    open: how many are unfolded (float). side 'end': the first stays, the others unfold after him; 'both': from devil mid to both sides. anchor 0..1: where on the path the first (or mid) devil stands; shift: stage units along the path (march: shift=v*step(t)).
    up: 'upright' | 'path' (they stand square on the line, for borders and frames). hidden: numbers that are left out. ret=True: returns the crease points of all open devils on the stage, draws nothing"""
    V=_load(S); L=_look(k); w=halfwidth(h); G=path if isinstance(path,_Path) else _Path(path); p=step(t); o=float(n if open is None else open); m=(0. if side=='end' else (n-1)/2 if mid is None else float(mid))
    j=np.arange(2*n); c=(j+.5)/2; d=(c-.0) if side=='end' else np.abs(c-(m+.5))*2; sh=np.clip((d-(o-.75))/1.0,0,1)*(o<n); ph=fold+(88.-fold)*sh*sh*(3-2*sh)
    if wave: A,v,wd=wave; T=n+4*wd; ph=np.minimum(ph+A*np.exp(-(((c-v*p+2*wd)%T-2*wd)/wd)**2),88.)
    shut=sh>=.999; r=np.radians(ph); adv=np.where(shut,0.,w*np.cos(r)); s=np.r_[0,np.cumsum(adv)]; a0=np.interp(2*m+(1 if side!='end' else 0),np.arange(2*n+1),s); s=s-a0+anchor*G.L+shift
    if side=='end' and anchor==.5 : s=s-(s[-1]-s[0])/2
    X=G.at(s); Tn=G.at(s+2)-G.at(s-2); Tn/=np.maximum(np.linalg.norm(Tn,axis=1),1e-6)[:,None]; N=np.stack([-Tn[:,2],0*s,Tn[:,0]],1); N/=np.maximum(np.linalg.norm(N,axis=1),1e-6)[:,None]
    rr=np.r_[r[0],(r[1:]+r[:-1])/2,r[-1]]; rr=np.where(np.r_[shut[0],shut[1:]&shut[:-1],shut[-1]],0,rr); K=X+N*((np.where(np.arange(2*n+1)%2==0,1,-1)*w*np.sin(rr)*.5)[:,None])
    acts,faces,lf=[],[],[]
    for i in range(n): a,l=_pose(act(i) if callable(act) else act,t,i,wrong,rate); acts.append(a); faces.append(_face(face,i,wrong)); lf.append(l)
    lf=np.array(lf); lk=np.zeros(2*n+1); lk[1::2]=lf; lk[0]=lf[0]; lk[-1]=lf[-1]; lk[2:-1:2]=np.minimum(lf[1:],lf[:-1]); U=np.repeat(np.array([[0,-1.,0]]),2*n+1,0)
    if up=='path': U=np.stack([Tn[:,1],-Tn[:,0],0*s],1); U/=np.maximum(np.linalg.norm(U,axis=1),1e-6)[:,None]
    K=K+U*(lk*.024*h*bounce)[:,None]
    if ret: return _proj(K[1::2],origin,pitch)[~shut[::2]]
    Q=_strip(K,U,V,h,n,acts,faces); last=max([i for i in range(2*n) if not shut[i]] or [0]); first=min([i for i in range(2*n) if not shut[i]] or [0]); O=[]
    zc=G.p[:,2].mean() if part!='all' else 0
    for i,(P,*q) in enumerate(Q):
        if shut[i] or i//2 in hidden: continue
        if part!='all' and (P[...,2].mean()<=zc)!=(part=='front'): continue
        O.append((_proj(P,origin,pitch),*q,i))
    ns=int(shut.sum()); th=min(5,int(round(ns/9))) if pad is None else pad; O.sort(key=lambda q:-q[0][...,2].mean()); A=[q[:5] for q in O if not(th and q[5] in(last,first) and (q[5]==last or side!='end'))]; B=[q[:5] for q in O if th and q[5] in(last,first) and (q[5]==last or side!='end')]
    if A: _draw(S,A,sort=False,**L)
    if B: _draw(S,B,sort=False,**{**L,'pad':th})
def row(S,x,y,h,n,t,open=None,anchor=.5,side='both',**k):
    """a straight chain on the ground line y. x = the place of the devil who stays (side 'both': the middle; side 'end', anchor=0: the first one)"""
    return chain(S,[(x-10,y),(x+10,y)],n,h,t,open=open,anchor=.5 if side=='both' else 0.5 if anchor==.5 else 0.,side=side,**k)
def ring(S,x,y,rx,h,n,t,part='all',turn=0.,open=None,pitch=.30,gap=0.,inside=False,**k):
    """n devils round something that stands at (x,y). rx: half width of the ring; None = just as wide as n devils need. turn: degrees (dance: turn=30*step(t)). Draw part='back', then the thing, then part='front'"""
    w=halfwidth(h); f=math.radians(k.get('fold',13.)); rx=rx or n*2*w*math.cos(f)/(2*math.pi-math.radians(gap))
    a=np.radians(turn)+np.linspace(0,2*math.pi,181); s=-1 if inside else 1; P=np.stack([-rx*np.cos(a)*s,0*a,-rx*np.sin(a)],1); return chain(S,P,n,h,t,open=open,part=part,origin=(x,y),pitch=pitch,**k)
def garland(S,x,y,rx,h,turns,rise,n,t,part='all',turn=0.,open=None,pitch=.22,taper=1.,**k):
    """a chain that winds round and up: (x,y) the foot of the tower, rx its half width (add a little), rise: stage units from the first to the last turn, taper: width at the top / width at the foot. open grows: the chain climbs. n = how_many(rx,h,turns); or turns=None: as many turns as n devils need. turn=90 puts the first devil in front in the middle"""
    turns=n*2*halfwidth(h)*math.cos(math.radians(k.get('fold',13.)))/(math.pi*rx*(1+taper)) if turns is None else turns
    u=np.linspace(0,1,int(90*turns)+2); a=np.radians(turn)+u*2*math.pi*turns; r=rx*(1+(taper-1)*u); P=np.stack([-r*np.cos(a),-rise*u,-r*np.sin(a)],1); return chain(S,P,n,h,t,open=open,part=part,origin=(x,y),pitch=pitch,**k)
def how_many(rx,h,turns=1.,fold=13.): """devils that a ring or garland of this size needs"""; return max(1,round(2*math.pi*rx*turns/(2*halfwidth(h)*math.cos(math.radians(fold)))))
class _O: pass
def claps(t,seq=(60,24,8,1),every=.625,hit=34.):
    """the chain folds itself up. t since the first clap begins; clap no. i lands at i*every+.25. Returns .open (give it to row/chain/ring), .pad, .shake (for S.shake), .landed (claps that have landed), .since (seconds since the last one landed)"""
    o=_O(); p=step(t); q=[(-9,seq[0])]; L=[]
    for i,(a,b) in enumerate(zip(seq[:-1],seq[1:])): T=i*every; q+=[(T,a*1.),(T+.125,b+(a-b)*.55),(T+.25,float(b))]; L.append(T+.25)
    o.open=pick(p,q); o.landed=sum(p>=l-1e-6 for l in L); o.since=p-L[o.landed-1] if o.landed else -1.; e=pick(o.since,[(-9,0),(0,1.),(.125,-.55),(.25,.25),(.375,0.)]) if o.landed else 0.; o.shake=(hit*e,hit*.3*e); o.pad=None if p<L[-1] else pick(p-L[-1],[(0,5),(.125,4),(.25,3),(.375,2)]); return o
def grow(t,seq=((0,8),(.5,16),(1.125,60)),dur=.375):
    """how many are open: from number to number, each jump takes dur seconds"""
    p=step(t); v=float(seq[0][1])
    for (a,b) in seq[1:]:
        if p>=a: v=v+(b-v)*pick((p-a)/dur,[(0,.25),(.33,.62),(.66,.9),(1,1.)])
    return v
# ---------------------------------------------------------------- snip
SNIP=dict(fall=.125,twitch=1.5,rise=2.25,two=2.625,eight=3.5,end=4.125)
def snip(S,x,y,h,t,pitch=.80,face='glee',before='busy',pose='still',n=8,times=None,floor=True,**k):
    """from the cut on (t=0: the blades have closed on the crease). 0 he stands in two halves, .125 to .625 both fall on their faces: bare backs; silence; 1.5 they twitch; 2.25 they rise and each unfolds its missing half: two; 3.5 to 4.125 the others unfold out of these two: eight, hand in hand.
    Afterwards go on with PD.row(S,x,y,h,60,t,open=PD.grow(t-T)). x,y stay the same."""
    q={**SNIP,**(times or {})}; V=_load(S); L=_look(k); p=step(t); w=halfwidth(h); s=h/V.H; FA=_face(before if p<q['twitch'] else face,0,None); R=lambda ks:keys(p,ks,ease=lambda u:u)
    if p>=q['eight']-1e-6:
        o=R([(q['eight'],2.4),(q['eight']+.125,3.6),(q['eight']+.25,5.4),(q['eight']+.375,7.2),(q['eight']+.5,float(n))]); return chain(S,[(-10,0,0),(10,0,0)],n,h,t,open=o,act='stand' if p<q['end'] else 'march',face=face,side='both',anchor=.5,origin=(x,y),pitch=pitch*R([(q['eight'],.15),(q['end'],0.)]),**L,**k)
    F=q['fall']; up=V.foot*s; dn=(V.h-V.foot)*s; bd=POSES.index(pose if p<q['rise'] else 'stand'); Z=[]
    for sd in(-1,1):
        z=.6 if sd>0 else 0.          # the right one a little later
        lie=R([(0,0.),(F,0.),(F+.125,.10),(F+.25,.42-.1*z),(F+.375,.86),(F+.5,1.),(q['rise'],1.),(q['rise']+.125,.72),(q['rise']+.25,.22),(q['rise']+.375,0.)]); go=R([(0,.05),(F,.12),(F+.125,.25),(F+.25,.5),(F+.375,.86),(F+.5,1.)]); roll=sd*R([(0,1.5),(F,6.),(F+.125,11),(F+.25,10),(F+.5,0.),(q['rise'],0.)]); yaw=-sd*(16 if sd<0 else 11)*lie
        tw=q['twitch']; be=-R([(0,0.),(F+.25,0.),(F+.375,34.),(F+.5,14.),(F+.625,24.),(F+.75,18.),(tw,18.),(tw+.125,58. if sd<0 else 18.),(tw+.25,20.),(tw+.375,18. if sd<0 else 64.),(tw+.5,40.),(tw+.625,16.),(q['rise'],60.),(q['rise']+.125,70.),(q['rise']+.25,30.),(q['rise']+.375,0.)])
        X0=np.array([sd*w*go,0,0]); P=np.array([[[-w if sd<0 else 0,-up,0],[0 if sd<0 else w,-up,0]],[[-w if sd<0 else 0,dn,0],[0 if sd<0 else w,dn,0]]],float); P=_curl(P,be,9); M=_rot(90*lie,yaw,roll); u=(.5-V.half,.5) if sd<0 else (.5,.5+V.half); Z.append((_proj(P@M.T+X0,(x,y),pitch*R([(0,0.),(F+.375,1.),(q['rise'],1.),(q['two'],.3),(q['eight'],.15)])),*u,bd,FA))
        if p>=q['two']-1e-6:          # the missing half swings round the crease like a page: first its bare back, then the paint
            a=math.radians(R([(q['two'],22.),(q['two']+.125,64.),(q['two']+.25,118.),(q['two']+.375,160.),(q['two']+.5,186.),(q['two']+.625,172.)])-(0 if p<q['two']+.5 else 0)); e=np.array([sd*math.cos(a),0,-math.sin(a)])*w; c=X0; pts=[(c-e*0+np.array([0,-up,0]),c+e+np.array([0,-up,0])),(c+np.array([0,dn,0]),c+e+np.array([0,dn,0]))]; pts=np.array(pts); u=(.5,.5+V.half) if sd<0 else (.5,.5-V.half)
            if sd>0: pts=pts[:,::-1]; u=u[::-1]
            Z.append((_proj(pts,(x,y),pitch*R([(0,1.),(q['rise'],1.),(q['two'],.3),(q['eight'],.15)])),*u,bd,FA))
    _draw(S,Z,**L)
