"""PLACEHOLDER_DOC"""
import os,json,math,hashlib,zlib
import numpy as np, moderngl
from PIL import Image
from .engine import ROOT,F,BL
from .motion import step,keys,rnd,clamp,smooth
Image.MAX_IMAGE_PIXELS=None
VER=4; CACHE=os.path.join(ROOT,'out','texcache','flow'); TIER=dict(far=112,mid=448,near=1120)
# ================================================================ the figures
HEADS={'jp_grin_mask','ar_jinn_boar','ar_jinn_hare','ar_jinn_goat','jug_head_devil','hair_head','giant_head_smoking','giant_fish_head'}
NEVER={'ms_pazuzu_head','ms_lamashtu','lk_mask_bird','lk_mask_cobra'}          # no jokes with these; only by name
EXTRA=[('vigne_wing','s25/d1','right','walks'),('vigne_yellow','s25/d3','left','walks'),('vigne_blue','s25/d4','left','walks'),('vigne_hook','s25/d5','left','walks'),('vigne_green','s25/d9','left','walks'),('vigne_red','s25/d10','right','walks'),('hook_black','s10/hell_devil_body','left','flies'),('lens_horns','s10/lens_us_grin','front','head only')]
MOVE=(('fly','flies fly wing dives floats'),('fall','falls tumbles tumble hangs'),('crawl','crawls crawl creeps swims lies slides crouches'),('run','runs run leaps strides lunges skates strikes hunts dances hops rides walks,winged'),('walk','walks walk carries climbs pushes pulls works stands balances lifts'),('sit','sits sit squats kneels sleeps reads eats bends looks pecks half'))
_IX={}
def index():
    """{name: record} of every cut that may be used"""
    if _IX: return _IX
    for d in('hell3','demons3'):
        for e in json.load(open(os.path.join(ROOT,'assets','cut',d,'index.json'),encoding='utf-8')):
            if 'refonly' in (e.get('use') or '') or 'refonly' in e.get('license',''): continue
            e=dict(e); e['set']=d; e['line']=bool(e.get('line_only')); e['src']=e.get('tinted') or e['file']; e['washed']=bool(e.get('tinted')); _IX[e['name']]=e
    for n,f,fa,po in EXTRA: _IX[n]=dict(name=n,file=f'assets/cut/{f}.png',src=f'assets/cut/{f}.png',tradition='Europe',kind='creature',facing=fa,pose=po,w=800,h=1700,set='cast',line=False,washed=False,plan=[],what='devil of the film')
    for n,e in _IX.items():
        p=' '+e.get('pose','').lower().replace(',',' ')+' '
        e['big']='LARGE' in e.get('pose','') or n in('griet','porter_block','red_shaggy','sq_antler_big','in_dog_dragon'); e['thing']=e.get('kind') in('machine or building','prop'); e['head']=n in HEADS|{'lens_horns'} or 'head only' in p
        e['gait']='still' if e['thing'] or e['head'] else next((g for g,w in MOVE if any(f' {k} ' in p for k in w.split())),'walk'); e['face']={'right':1,'left':-1}.get(e.get('facing'),0)
        t=e['tradition']; e['part']='Europe' if t=='Europe' else 'Japan' if t=='Japan' else 'other'
    return _IX
FACE_FIX={}
WASH=[((.86,.60,.34),(.55,.30,.17)),((.70,.30,.20),(.42,.20,.16)),((.56,.58,.34),(.34,.32,.20)),((.45,.52,.54),(.34,.27,.26)),((.88,.68,.50),(.60,.34,.24)),((.78,.52,.22),(.46,.24,.13)),((.62,.42,.46),(.36,.22,.26))]
def _bake(e,cell):
    """one cut, made ready: cream rim off, dark ink rim on, one range of tones, engravings washed with colour and given a body. Kept in out/texcache/flow"""
    src=os.path.join(ROOT,e['src']); st=os.stat(src); k=hashlib.md5(f"{e['src']}|{st.st_mtime_ns}|{cell}|{VER}".encode()).hexdigest()[:16]; f=os.path.join(CACHE,f"{e['name']}_{cell}_{k}.npy")
    try: return np.load(f)
    except (OSError,ValueError,EOFError): pass
    import cv2
    im=Image.open(src).convert('RGBA'); pad=.016 if cell<200 else .011 if cell<700 else .0065; rw=max(1.2,cell*pad); room=int(math.ceil(rw))+2; s=(cell-2*room)/max(im.size); up=min(s,1.) if cell>700 else s
    a=np.asarray(im,np.float32)/255.; a[...,:3]*=a[...,3:]; sz=(max(2,round(im.width*up)),max(2,round(im.height*up))); a=cv2.resize(a,sz,interpolation=cv2.INTER_AREA if up<1 else cv2.INTER_CUBIC); a=np.pad(a,((room,room),(room,room),(0,0))); A=np.clip(a[...,3],0,1); C=np.clip(a[...,:3]/np.maximum(A,1e-3)[...,None],0,1); size=max(sz)
    L=C@np.array([.299,.587,.114],np.float32); mx,mn=C.max(-1),C.min(-1)
    if e['set']=='demons3':        # the cream paper rim: eaten away from outside, only where it is pale
        pale=((L>.66)&(mx-mn<.30)).astype(np.uint8); out=(A<.5).astype(np.uint8); K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3)); g=out.copy()
        for _ in range(max(1,round(size*.016))): g=cv2.dilate(g,K)&(pale|out)
        body=cv2.morphologyEx(1-g,cv2.MORPH_OPEN,K) if cell>200 else 1-g; A=np.minimum(A,cv2.GaussianBlur(body.astype(np.float32),(0,0),.7))
    ins=A>.6; ll=L[ins]
    if ll.size<20: ins=A>.2; ll=L[ins]
    grey=float((mx-mn)[ins].mean()); D=cv2.distanceTransform((A>.5).astype(np.uint8),cv2.DIST_L2,5)/size; B=cv2.GaussianBlur(np.clip(D/.07,0,1),(0,0),size*.012); yy=np.linspace(0,1,A.shape[0],dtype=np.float32)[:,None]
    line=e['line'] or grey<.10
    if line and not e['washed']:   # an engraving or grey drawing gets a wash of two colours with an uneven border, like a hand-coloured print
        h=zlib.crc32(e['name'].encode()); c1,c2=WASH[h%len(WASH)]; r=np.random.RandomState(h%9999); no=cv2.resize(r.rand(5,5).astype(np.float32),(A.shape[1],A.shape[0]),interpolation=cv2.INTER_CUBIC)
        m=np.clip((yy*.8+no*.7-.62)*7,0,1)[...,None]; w=np.array(c1,np.float32)*(1-m)+np.array(c2,np.float32)*m; flesh=np.clip((no-.70)*8,0,1)[...,None]; w=w*(1-flesh)+np.array((.90,.70,.54),np.float32)*flesh; lo,hi=np.percentile(ll,4),np.percentile(ll,92); t=np.clip((L-lo)/max(.05,hi-lo),0,1)[...,None]; C=(t**.85)*w*1.12*.88+C*.12
    elif e['washed']: C=np.clip(C*1.02,0,1)
    L=C@np.array([.299,.587,.114],np.float32); m=float(np.clip(L[ins].mean(),.03,.97)); target=.40; g=float(np.clip(math.log(target)/math.log(m),.55,1.7)); C=np.clip(C,1e-4,1)**g
    sd=float((C@np.array([.299,.587,.114],np.float32))[ins].std()); c=float(np.clip(.19/max(sd,.03),1.,1.55)); C=np.clip((C-target)*c+target,0,1); L=(C@np.array([.299,.587,.114],np.float32))[...,None]; C=np.clip(L+(C-L)*(1.0 if grey>.35 else 1.35 if grey<.22 else 1.15),0,1)
    vol=(.50 if (line or e['washed']) else .66); C*=(vol+(1.08-vol)*B)[...,None]*(1.06-.20*yy)[...,None]          # a body: darker to the edge and to the foot
    R=cv2.distanceTransform((A<.5).astype(np.uint8),cv2.DIST_L2,5); rim=np.clip(rw+.5-R,0,1); ink=np.array((.055,.030,.028),np.float32); inr=np.clip(1-cv2.distanceTransform((A>.5).astype(np.uint8),cv2.DIST_L2,5)/max(1.,rw*.55),0,1)[...,None]*.6
    C=C*(1-inr)+ink*inr; P=C*A[...,None]+ink*(rim*(1-A))[...,None]; AA=A+rim*(1-A); o=(np.concatenate([P,AA[...,None]],-1)*255+.5).clip(0,255).astype(np.uint8)
    ys,xs=np.where(AA>.1); o=np.ascontiguousarray(o[max(0,ys.min()-1):ys.max()+2,max(0,xs.min()-1):xs.max()+2])
    try: os.makedirs(CACHE,exist_ok=True); tmp=f'{f}.{os.getpid()}.tmp'; open_=open(tmp,'wb'); np.save(open_,o); open_.close(); os.replace(tmp,f)
    except OSError: pass
    return o
def bake_all(tiers=('far','mid','near'),jobs=6):
    """fills the cache for everybody: .venv/Scripts/python.exe -m kit.flow"""
    from concurrent.futures import ProcessPoolExecutor
    w=[(n,c) for c in tiers for n in index()]
    with ProcessPoolExecutor(jobs) as ex: n=sum(ex.map(_b1,w,chunksize=8))
    print('ready:',n)
def _b1(a): _bake(index()[a[0]],TIER[a[1]]); return 1
class Crew:
    """what cast() gives: a list of figures in one block of graphics memory. len(c), c.names, c.i('name')"""
    def __init__(s,S,names,size):
        s.S=S; s.names=list(names); s.size=size; cell=TIER[size]; ix=index(); s.recs=[ix[n] for n in s.names]; n=len(s.names)
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(6) as ex: P=list(ex.map(lambda e:_bake(e,cell),s.recs))
        big=max(max(p.shape[:2]) for p in P); cell=min(cell+8,big+4); cell+=cell%2; s.cell=cell; blk=np.zeros((n,cell,cell,4),np.uint8); s.wf=np.zeros(n); s.hf=np.zeros(n)
        for i,p in enumerate(P): h,w=p.shape[:2]; x=(cell-w)//2; blk[i,cell-2-h:cell-2,x:x+w]=p; s.wf[i]=w/cell; s.hf[i]=h/cell
        s.tex=S._gl.texture_array((cell,cell,n),4,blk.tobytes()); s.tex.build_mipmaps(); s.tex.anisotropy=4.; s.tex.repeat_x=s.tex.repeat_y=False
        s.asp=s.wf/s.hf; s.face=np.array([FACE_FIX.get(e['name'],e['face']) or 1 for e in s.recs],float); s.gait=[e['gait'] for e in s.recs]; s.g=np.array([GAIT[g] for g in s.gait],float)
    def __len__(s): return len(s.names)
    def i(s,n): return s.names.index(n)
GAIT=dict(still=0,walk=1,run=2,fly=3,crawl=4,fall=5,sit=6,cheer=7)
def pickn(names=None,tradition=None,kind='march',plan=None,n=40,seed=0,without=(),europe=1/3):
    """the list behind cast(), names only"""
    ix=index()
    if names is not None: return [q for q in ([names] if isinstance(names,str) else names)]
    KIND=dict(march=lambda e:e['gait'] in('walk','run','crawl') and not e['big'],fly=lambda e:e['gait'] in('fly','fall') or (e['gait']=='run' and not e['thing']),wild=lambda e:e['gait']!='still' and not e['big'],sit=lambda e:e['gait']=='sit',big=lambda e:e['big'],thing=lambda e:e['thing'],head=lambda e:e['head'],any=lambda e:True)[kind]
    tr=None if tradition is None else [tradition] if isinstance(tradition,str) else list(tradition)
    P=[e for m,e in ix.items() if m not in NEVER and m not in without and KIND(e) and (tr is None or any(q.lower() in e['tradition'].lower() for q in tr)) and (plan is None or any(p.startswith(plan) for p in e.get('plan') or []))]
    P.sort(key=lambda e:rnd('cast',seed,e['name']))
    E=[e['name'] for e in P if e['part']=='Europe']; J=[e['name'] for e in P if e['part']=='Japan']; X=[e['name'] for e in P if e['part']=='other']; out=[]
    if not(J or X) or not E: return [e['name'] for e in P][:n]
    a=0.; tog=0                    # a third from Europe, the rest by turns from Japan and from everywhere else, so that the like never stand together
    while len(out)<n and (E or J or X):
        a+=europe
        if a>=1-1e-6 and E or not(J or X): a-=1; out.append(E.pop()); continue
        q=(J,X)[tog] or (X,J)[tog]; tog^=1; out.append(q.pop())
    return out
def cast(S,names=None,tradition=None,kind='march',plan=None,n=40,size='mid',seed=0,without=(),europe=1/3): return Crew(S,pickn(names,tradition,kind,plan,n,seed,without,europe),size)
# ================================================================ the light
class Light(dict):
    """a preset. Change single things: night(key=(1.4,.7,.3)). L.fx(z) = the same mood for S.sprite and Puppet.draw. L.post = numbers for S.post.update"""
    def __call__(s,**k): return Light({**s,**k})
    def haze(s,z): return 0. if z<=0 else (1-math.exp(-z/s['deep']))*s['fogk']
    def fx(s,z=0,**k):
        h=s.haze(z); m=np.array(s['amb'])+np.array(s['key'])*.62; return {**dict(tint=tuple(float(v) for v in m),sat=1-.35*s['unify'],flat=h,flatcol=tuple(s['fog']),edge=1.,shadow=s['shadow']*.8,shadow_off=(7,12),shadow_blur=9),**k}
    @property
    def post(s): return dict(s['pp'])
_L=dict(at=None,dir=(-.5,-.86),key2=(0,0,0),at2=(0,0),r2=700.,ink=(.035,.018,.022),skew=.25,fall=.42,con=1.06,sat=1.,rim=(1.,.8,.5))
def night(**k): return Light({**_L,**dict(amb=(.34,.23,.25),key=(1.30,.76,.42),dir=(-.35,-.94),rim=(1.7,.80,.28),tone=(1.12,.82,.62),unify=.36,fog=(.30,.105,.05),fogk=.90,deep=1500.,shadow=.55,fall=-.55,pp=dict(vig=.5,vcol=(.14,.05,.06),bloom=.6,paper=.35,contrast=1.06,sat=1.05)),**k})
def fire(**k): return Light({**_L,**dict(amb=(.40,.20,.17),key=(1.65,.80,.30),dir=(0.,.96),rim=(2.6,1.05,.25),tone=(1.25,.80,.50),unify=.42,fog=(.62,.20,.05),fogk=.92,deep=1100.,shadow=.5,fall=-.7,pp=dict(vig=.45,vcol=(.20,.05,.04),bloom=.7,paper=.35,contrast=1.07,sat=1.08)),**k})
def day(**k): return Light({**_L,**dict(amb=(.62,.60,.58),key=(.72,.65,.52),dir=(-.55,-.83),rim=(.55,.48,.34),tone=(1.06,.98,.86),unify=.16,fog=(.74,.72,.62),fogk=.80,deep=2600.,shadow=.36,fall=.40,skew=.55,sat=1.04,pp=dict(vig=.32,bloom=.45,paper=.5)),**k})
def cold(**k): return Light({**_L,**dict(amb=(.30,.32,.46),key=(.66,.86,1.35),dir=(0.,-1.),rim=(.9,1.2,2.1),tone=(.86,.95,1.12),unify=.40,fog=(.24,.20,.44),fogk=.88,deep=1400.,shadow=.5,fall=-.5,pp=dict(vig=.45,vcol=(.12,.06,.18),bloom=.65,paper=.35,contrast=1.05)),**k})
# ================================================================ the painter: thousands of figures in one call, each with its own moving legs and arms
_VS='''#version 430
in vec2 g; in vec4 iM,iP,iG,iC,iK; uniform vec2 R; uniform float cell; out vec3 tc; out vec2 sp; flat out vec4 fM,fC,fK; flat out vec2 fH;
void main(){ vec2 q=mix(vec2(-.02),vec2(1.02),g); float asp=iK.z/iK.w; float x=(q.x-.5)*asp,y=q.y; vec2 p=vec2(x,y); float ph=iG.x,am=iG.y; int k=int(iG.z+.5); float s=sin(ph),c=cos(ph); float w=max(.18,asp*.5);
 float side=clamp(x/w*3.,-1.,1.); float leg=smoothstep(.56,1.,y); float arm=smoothstep(.72,.30,y)*smoothstep(.25*w,w,abs(x)); float head=smoothstep(.34,.0,y);
 if(k==1||k==2){ float a=am*(k==2?1.5:1.); p.x+=leg*.085*a*side*c+head*.018*a*s; p.y-=leg*.085*a*max(0.,side*s); p.y+=arm*.05*a*sin(ph+side*1.6); p.x+=(k==2?.06:.02)*am*(1.-y); }
 else if(k==3){ float f=smoothstep(.12*w,w,abs(x)); p.y+=am*.20*f*f*s; p.y-=am*.045*s; p.x*=1.-am*.10*abs(s)*f; p.x+=leg*.05*am*c; }
 else if(k==4){ p.y+=am*.045*sin(x*7.+ph)*smoothstep(1.02,.5,y); p.y-=leg*.10*am*max(0.,sin(ph+x*9.)); p.x*=1.+.06*am*c; }
 else if(k==5){ p.x+=am*.10*s*(y-.5)*(y-.5)*4.; p.y+=arm*.09*am*c*side; p.x+=leg*.07*am*side*s; }
 else if(k==6){ p.x+=am*.05*s*pow(1.-y,2.); p.y+=arm*.05*am*sin(ph+side); p.y+=head*.02*am*c; }
 else if(k==7){ p.y-=arm*.13*am*(.5+.5*s); p.x+=arm*.05*am*side*c; p.x+=(1.-y)*.05*am*sin(ph*.5); p.y-=leg*.05*am*max(0.,side*s); }
 sp=iP.xy+mat2(iM.xy,iM.zw)*vec2(p.x,p.y-1.); tc=vec3(.5+(q.x-.5)*iK.z,1.-2./cell-iK.w+q.y*iK.w,iP.z); fM=iM; fC=iC; fK=iK; fH=vec2(iP.w,iG.w); gl_Position=vec4(sp.x/R.x*2.-1.,1.-sp.y/R.y*2.,0,1);} '''
_FS='''#version 430
in vec3 tc; in vec2 sp; flat in vec4 fM,fC,fK; flat in vec2 fH; out vec4 o; uniform sampler2DArray tex; uniform float cell,unify,con,sat,scol; uniform vec3 amb,key,rimc,fog,ink,tone,key2,at2; uniform vec4 kd;
float A(vec2 u,float l){ return textureLod(tex,vec3(u,tc.z),l).a; }
void main(){ float ll=max(0.,log2(cell*.035));
 if(fC.w>0.){ float a=textureLod(tex,tc,max(textureQueryLod(tex,tc.xy).x,ll*.75)).a*fC.w; o=vec4(ink*a*.5,a); return; }
 vec4 c=texture(tex,tc,-.5); if(c.a<.003) discard; vec3 r=c.rgb/c.a; float e=.034; vec2 gr=vec2(A(tc.xy+vec2(e,0),ll)-A(tc.xy-vec2(e,0),ll),A(tc.xy+vec2(0,e),ll)-A(tc.xy-vec2(0,e),ll)); float el=length(gr); vec2 n=-(mat2(normalize(fM.xy),normalize(fM.zw))*gr);
 float l=dot(r,vec3(.299,.587,.114)); r=mix(r,l*tone*1.05,unify); r=max((r-.36)*con+.36,0.); float l2=dot(r,vec3(.299,.587,.114)); r=mix(vec3(l2),r,sat)*fC.rgb;
 vec2 d=kd.z>0.?normalize(kd.xy-sp+1e-3):kd.xy; float k=dot(n,d); float body=clamp(.62+.75*k,.10,1.25); vec3 li=amb+key*body*fK.y; float ed=smoothstep(.30,.95,el);
 vec3 add=rimc*ed*pow(max(k,0.),2.)*(.10+.55*l);
 if(at2.z>0.){ vec2 v=at2.xy-sp; float ds=length(v)/at2.z; float at=1./(1.+ds*ds*2.2); float k2=dot(n,normalize(v+1e-3)); li+=key2*at*clamp(.25+.9*k2,0.,1.2); add+=key2*at*ed*pow(max(k2,0.),2.)*(.12+.5*l); }
 r=r*li+add; r=mix(r,ink,fK.x); r=mix(r,fog*(.80+.45*l),fH.x); o=vec4(r*c.a,c.a)*fH.y; }'''
def _st(S):
    q=getattr(S,'_flow',None)
    if q is None:
        c=S._gl; q=S._flow=dict(prog=c.program(vertex_shader=_VS,fragment_shader=_FS),grid={},one={},buf=c.buffer(reserve=80*4096,dynamic=True),va={})
        for n in(2,9):
            g=np.stack(np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,n)),-1).reshape(-1,2).astype('f4'); a=(np.arange(n-1)[:,None]*n+np.arange(n-1)).ravel(); q['grid'][n]=(c.buffer(g.tobytes()),c.buffer(np.stack([a,a+1,a+n,a+1,a+n+1,a+n],1).astype('i4').tobytes()))
    return q
def cam_(S,x,y,z):
    """stage points at depth z (arrays) -> render pixels, and the size factor"""
    cx,cy,cz,zm,r=S.cam; f0=F/(F+z); d=F+z-cz; ok=d>60; f=F/np.where(ok,d,1e9); a=math.radians(r); co,si=math.cos(a)*zm*S.ss,math.sin(a)*zm*S.ss; u,v=x*f/f0-cx*f,y*f/f0-cy*f
    return co*u-si*v+S.RW/2+S.shake[0]*S.ss,si*u+co*v+S.RH/2+S.shake[1]*S.ss,f/f0*zm*S.ss,ok
def draw_(S,crew,who,x,y,h,rot=0.,flip=1.,z=0.,phase=0.,amp=1.,gait=None,anchor='foot',haze=None,opacity=1.,tint=(1,1,1),sil=0.,gain=1.,sq=0.,light=None,cast_=None,shadow=None,order=None,fine=None):
    """the common brush. All values may be arrays. h = height of a standing figure (wide ones are made lower, so that all weigh the same). anchor 'foot' or 'mid'. flip 1 = as painted"""
    Q=_st(S); L=light or night(); who=np.atleast_1d(np.asarray(who,int)); n=len(who)
    if not n: return 0
    b=lambda v:np.broadcast_to(np.asarray(v,float),(n,)); x,y,h,rot,flip,z,phase,amp,opacity,sil,gain,sq=map(b,(x,y,h,rot,flip,z,phase,amp,opacity,sil,gain,sq)); asp=crew.asp[who]; hh=h/np.sqrt(np.maximum(1.,asp)); X,Y,k,ok=cam_(S,x,y,z); a=np.radians(rot+S.cam[4]); c,s=np.cos(a)*hh*k,np.sin(a)*hh*k
    M=np.stack([c*flip*(1+sq),s*flip*(1+sq),-s*(1-sq),c*(1-sq)],1)
    if anchor=='mid': X=X+M[:,2]*.5; Y=Y+M[:,3]*.5
    r=np.maximum(asp,1.)*hh*k*1.1; ok=ok&(X>-r)&(X<S.RW+r)&(Y>-r)&(Y<S.RH+r*1.2)&(opacity>.002)&(hh*k>1.)
    g=crew.g[who] if gait is None else b([GAIT[q] for q in gait] if isinstance(gait,(list,tuple)) else GAIT[gait] if isinstance(gait,str) else gait)
    if haze is None: haze=np.where(z>0,(1-np.exp(-np.maximum(z,0)/L['deep']))*L['fogk'],0.)
    tint=np.broadcast_to(np.asarray(tint,float),(n,3)); I=np.zeros((n,20),'f4'); I[:,0:4]=M; I[:,4]=X; I[:,5]=Y; I[:,6]=who; I[:,7]=b(haze); I[:,8]=np.mod(phase,2*math.pi); I[:,9]=amp; I[:,10]=g; I[:,11]=opacity; I[:,12:15]=tint; I[:,16]=sil; I[:,17]=gain; I[:,18]=crew.wf[who]; I[:,19]=crew.hf[who]
    if order is None: order=np.argsort(y,kind='stable') if anchor=='foot' else np.argsort(h,kind='stable')
    order=np.asarray(order); order=order[ok[order]]; I=I[order]
    if not len(I): return 0
    sh=L['shadow'] if shadow is None else shadow
    if sh>0:                      # each shadow lies directly under its own figure, so the crowd has depth inside itself
        J=I.copy(); mode=cast_ or ('ground' if anchor=='foot' else 'air')
        if mode=='ground': u=np.hypot(I[:,2],I[:,3]); J[:,2]=-u*L['skew']*np.sign(L['fall']); J[:,3]=u*L['fall']
        else: u=np.hypot(I[:,2],I[:,3]); J[:,4]+=u*.035; J[:,5]+=u*.055
        J[:,15]=sh*I[:,11]*(1-.75*I[:,7]); J[:,16]=0; K=np.empty((len(I)*2,20),'f4'); K[0::2]=J; K[1::2]=I; I=K
    if fine is None: fine=float(np.max(np.hypot(I[:,2],I[:,3])))>26*S.ss
    P=Q['prog']; data=I.astype('f4').tobytes()
    if len(data)>Q['buf'].size: Q['buf'].release(); Q['buf']=S._gl.buffer(reserve=len(data)*2,dynamic=True); [v.release() for v in Q['va'].values()]; Q['va']={}
    Q['buf'].orphan(); Q['buf'].write(data); m=9 if fine else 2
    if m not in Q['va']: g_,i_=Q['grid'][m]; Q['va'][m]=S._gl.vertex_array(P,[(g_,'2f','g'),(Q['buf'],'4f 4f 4f 4f 4f/i','iM','iP','iG','iC','iK')],i_)
    def pt(p):
        q=cam_(S,np.array([p[0]],float),np.array([p[1]],float),np.array([p[2] if len(p)>2 else 0.]))
        return float(q[0][0]),float(q[1][0]),float(q[2][0])
    if L['at'] is not None: q=pt(L['at']); kd=(q[0],q[1],1.,0.)
    else: d=np.array(L['dir'],float); d/=np.hypot(*d); kd=(d[0],d[1],0.,0.)
    q=pt(L['at2']); on=max(L['key2'])>0
    for a_,v in dict(R=(S.RW,S.RH),cell=float(crew.cell),unify=L['unify'],con=L['con'],sat=L['sat'],amb=tuple(L['amb']),key=tuple(L['key']),rimc=tuple(L['rim']),fog=tuple(L['fog']),ink=tuple(L['ink']),tone=tuple(L['tone']),key2=tuple(L['key2']),at2=(q[0],q[1],L['r2']*q[2] if on else 0.),kd=kd,tex=0).items():
        if a_ in P: P[a_]=v
    S._cur.use(); crew.tex.use(0); S._gl.blend_func=BL['over']; Q['va'][m].render(moderngl.TRIANGLES,instances=len(I)); return len(order)
def hsh(i,k=0.): 
    """0..1, stable, for arrays of numbers"""
    v=np.sin(np.asarray(i,float)*12.9898+k*78.233+4.1)*43758.5453; return v-np.floor(v)
def poses(t,i,fps=8.):
    """every figure its own clock of 8 poses a second: a third of them moves at each frame"""
    p=np.floor(hsh(i,9.)*3)/24.; return np.floor((t+p)*fps+1e-6)/fps-p
# ================================================================ the current
class Line:
    """a smooth line through (x, y, width, h[, z]). speed in body heights a second"""
    def __init__(s,pts,speed=2.,closed=False):
        P=np.array([tuple(p)+(0.,)*(5-len(p)) for p in pts],float); n=len(P); m=n if closed else n-1; g=np.linspace(0,m,m*60+1); i=np.minimum(g.astype(int),m-1); f=(g-i)[:,None]
        at=(lambda j:P[j%n]) if closed else (lambda j:P[np.clip(j,0,n-1)]); a,b,c,d=at(i-1),at(i),at(i+1),at(i+2); Q=.5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f**2+(-a+3*b-3*c+d)*f**3); Q[:,3]=np.maximum(Q[:,3],4); Q[:,2]=np.maximum(Q[:,2],0)
        s.Q=Q; ds=np.hypot(np.diff(Q[:,0]),np.diff(Q[:,1])); s.s=np.concatenate([[0],np.cumsum(ds)]); v=np.maximum(speed*Q[:,3],20); s.tau=np.concatenate([[0],np.cumsum(ds/((v[1:]+v[:-1])/2))]); s.T=s.tau[-1]; s.len=s.s[-1]; s.closed=closed; s.speed=speed
        T=np.gradient(Q[:,:2],axis=0); T/=np.maximum(np.hypot(T[:,0],T[:,1]),1e-6)[:,None]; s.t=T
    def at(s,tau):
        q=[np.interp(tau,s.tau,s.Q[:,j]) for j in range(5)]; tx,ty=np.interp(tau,s.tau,s.t[:,0]),np.interp(tau,s.tau,s.t[:,1]); m=np.maximum(np.hypot(tx,ty),1e-6); return q,tx/m,ty/m,np.interp(tau,s.tau,s.s)
_LN={}; _CK={}
def _line(pts,speed,closed):
    if isinstance(pts,Line): return pts
    k=(tuple(map(tuple,pts)),speed,closed)
    if k not in _LN: _LN[k]=Line(pts,speed,closed)
    return _LN[k]
def _clock(ks,t):
    """time of the current: factor 1 = as set, 0 = stands, -1 = runs back"""
    if not ks: return t
    k=tuple(map(tuple,ks))
    if k not in _CK:
        g=np.arange(0,k[-1][0]+.02,1/96); f=np.array([keys(float(x),list(k)) for x in g]); _CK[k]=(g,np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2/96)]),f[-1])
    g,c,l=_CK[k]; return np.where(t<=0,t,np.where(t>g[-1],c[-1]+(t-g[-1])*l,np.interp(t,g,c)))
def react(hits):
    """[(time, 'stop'|'reverse'|'scatter'|'lean'|'hop', strength)] -> keys for the clock of the current"""
    o=[(0,1.)]
    for t0,kind,k in sorted(hits):
        if kind=='stop': o+=[(t0,1.),(t0+.10,0.),(t0+.10+.6*k,0.),(t0+.5+.6*k,1.)]
        elif kind=='reverse': o+=[(t0,1.),(t0+.10,-1.3),(t0+.10+.7*k,-1.3),(t0+.6+.7*k,1.)]
        elif kind=='scatter': o+=[(t0,1.),(t0+.10,.25),(t0+.5*k,.25),(t0+.5+.5*k,1.)]
        elif kind=='lean': o+=[(t0,1.),(t0+.10,.35),(t0+.10+.8*k,.35),(t0+.5+.8*k,1.)]
    return o
def stream(S,t,crew,pts,dens=1.,n=None,rate=None,speed=2.,closed=False,air=False,light=None,part=(),hits=(),clock=None,start=None,stop=None,turn=1.,hop=1.,seed=0,half=None,split=None,edge=.35,fps=8.,sil=0.,opacity=1.,shadow=None,haze=None,gait=None,tint=(1,1,1),count=False):
    """A current. See the manual at the top"""
    Ln=_line(pts,speed,closed); W=float(np.mean(Ln.Q[:,2])); Hm=float(np.mean(Ln.Q[:,3]))
    if rate is None: rate=n/Ln.T if n else dens*speed*(1.6+W/Hm)/(1.15 if not air else 1.7)
    ck=clock or (react(hits) if hits else None); m=len(crew)
    if closed:
        N=max(3,int(round(rate*Ln.T))); i=np.arange(N); ti=poses(t,i+seed*31,fps); T=_clock(ck,ti); tau=np.mod(T+(i+.7*(hsh(i,seed+1)-.5))*Ln.T/N,Ln.T)
    else:
        t0=start if start is not None else None; base=_clock(ck,np.array([t]))[0]-(t0 if t0 is not None else -Ln.T); lo=int(math.floor((base-Ln.T)*rate))-3; hi=int(math.ceil(base*rate))+3
        if t0 is not None: lo=max(lo,0)
        if hi<=lo: return 0
        i=np.arange(lo,hi); ti=poses(t,i+seed*31,fps); T=_clock(ck,ti)-(t0 if t0 is not None else -Ln.T); born=(i+.7*(hsh(i,seed+1)-.5))/rate; tau=T-born; ok=(tau>=0)&(tau<=Ln.T)
        if stop is not None: ok&=born+(t0 if t0 is not None else -Ln.T)<stop
        i,ti,T,tau=i[ok],ti[ok],T[ok],tau[ok]
    if not len(i): return 0
    u=np.mod(i*.61803398875+hsh(i,seed+2)*.12+seed*.37,1.)*2-1                     # its lane, -1..1
    tau=np.clip(tau+.10/max(speed,.5)*np.sin(ti*(1.5+2*hsh(i,seed+3))+i),0,Ln.T)          # they jostle: one gains, one falls back
    lane=u+.10*np.sin(ti*(1.+hsh(i,seed+4))+i*1.7)
    def place(tau):
        (x,y,w,h,z),tx,ty,s=Ln.at(tau); h=h*(.82+.42*hsh(i,seed+5)); b=lane*w/2
        for p in part:
            ox,oy,r=p[0],p[1],p[2]; r=float(r(t)) if callable(r) else r
            if r<=0: continue
            j=int(np.argmin((Ln.Q[:,0]-ox)**2+(Ln.Q[:,1]-oy)**2)); b0=-(ox-Ln.Q[j,0])*Ln.t[j,1]+(oy-Ln.Q[j,1])*Ln.t[j,0]; a=s-Ln.s[j]; R=(r+.30*h)*np.exp(-np.abs(a/np.where(a<0,1.35*r+.4*h,1.9*r+.4*h))**3); d=b-b0; side=np.where(np.abs(u-2*b0/max(W,1))<1e-6,1.,np.sign(u-2*b0/max(W,1))); b=b0+side*np.sqrt(d*d+R*R)
        return x-ty*b,y+tx*b,h,z,tx,ty
    x,y,h,z,tx,ty=place(tau); x2,y2,*_=place(np.minimum(tau+.06,Ln.T+.0)); dx,dy=x2-x,y2-y; q=np.hypot(dx,dy)<1e-3; dx,dy=np.where(q,tx,dx),np.where(q,ty,dy)
    who=np.mod(i*1,m); who=np.asarray(_perm(m,seed))[who]; fc=crew.face[who]; way=np.where(dx>=0,1.,-1.); flip=fc*way; ang=np.degrees(np.arctan2(dy*way,np.abs(dx)+1e-6)); ph=2*math.pi*(ti*(1.7+.9*hsh(i,seed+6))*min(1.5,.6+.25*speed)+hsh(i,seed+7)); amp=hop*(.8+.5*hsh(i,seed+8))
    lim=80 if air else 24; rot=turn*np.clip(ang,-lim,lim)*(1. if air else .85)+(7 if air else 4.5)*np.sin(ph*.5+i)*hop; oy=np.zeros(len(i))
    if not air: oy=-.055*h*np.abs(np.sin(ph))*amp
    else: oy=.05*h*np.sin(ph*.7)*amp
    lean=np.zeros(len(i)); arms=np.zeros(len(i))
    for t0,kind,k in hits:
        v=ti-t0; on=(v>=0)&(v<3); e=np.where(on,np.exp(-np.maximum(v,0)*1.9),0.)*k; j=np.where(on,np.abs(np.sin(np.clip(v,0,.75)/.75*math.pi)),0.)*k
        if kind=='scatter': g=hsh(i,seed+11)*6.28; e2=np.where(on,np.exp(-np.maximum(v-.4,0)*2.2)*(1-np.exp(-np.maximum(v,0)*9)),0.)*k; x=x+np.cos(g)*h*1.3*e2; oy=oy+np.sin(g)*h*.7*e2-j*h*.9; lean+=np.sin(g)*70*e2
        elif kind=='hop': oy=oy-j*h*(.35+.5*hsh(i,seed+12)); lean+=12*e*np.sin(i*2.)
        elif kind=='lean': lean-=way*26*np.where(on,np.clip(v/.12,0,1)*np.exp(-np.maximum(v-.8*k,0)*3),0.)*k
        else: lean-=way*20*e; oy=oy-.4*j*h
        arms=np.maximum(arms,np.where(on&(v<1.3),1.,0.))
    g=crew.g[who].copy() if gait is None else np.full(len(i),GAIT[gait],float)
    if gait is None: g=np.where(np.isin(g,(0,6)),1,g); g=np.where((arms>0)&(hsh(i,seed+13)<.55),7,g); g=np.where(air&(g==1),5,g) if air else g
    op=np.full(len(i),float(opacity))
    if not closed and edge>0: op*=np.clip(tau/edge*2,0,1)*np.clip((Ln.T-tau)/edge*2,0,1)
    if half: k=(y<(split if split is not None else 0)); op=np.where(k if half=='back' else ~k,op,0.)
    c=draw_(S,crew,who,x,y+oy,h,rot+lean,flip,z,ph,amp,g,'mid' if air else 'foot',haze,op,tint,sil,1.,.05*np.sin(ph*2)*hop,light,None,shadow,np.argsort(y if not air else h,kind='stable')); return c
_PM={}
def _perm(m,seed):
    if (m,seed) not in _PM: r=np.arange(m); _PM[(m,seed)]=np.roll(r,-(seed*7)%max(m,1))
    return _PM[(m,seed)]
