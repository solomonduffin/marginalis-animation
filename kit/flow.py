"""THE CROWD: streams, bursts, far masses, small groups with a job, hidden events, hits and light for the chaos scenes. Everything depends only on t.
Examples that run: scenes/t_flow/scene.py (the four pictures of research/pass3/img/flow_test.mp4), jobs.py (the nine jobs), more.py (hits, hinge, states).   Check: python tools/chaos.py sNN

  from kit import *
  from kit.flow import *
  def setup(S):
      S.march=cast(S,kind='march',n=44,seed=3)                       # on the ground
      S.fly  =cast(S,kind='fly',n=44,seed=5)                         # in the air
      S.small=cast(S,kind='wild',n=60,size='far',seed=2)             # small pictures, for far() only
      S.others=cast(S,kind='march',n=40,seed=8,without=S.march)      # nobody twice: a second crew for the second stream
  def draw(S,t):
      L=night(); S.camera(0,0,60*t); shake(S,t,[(1.,1.)],trem=3)     # shake always right after S.camera
      ...land, far away...
      far(S,t,S.small,[(-960,-80),(0,-140),(960,-60)],n=900,light=L)
      veil(S,t,-20,240,light=L,k=.5)                                 # smoke between two planes
      stream(S,t,S.march,[(60,-215,60,30),(0,60,900,150),(0,760,2600,480)],light=L)
      S.post.update(**L.post)

CAST  cast(S, names=None, tradition=None, kind='march', plan=None, n=60, size='mid', seed=0, without=(), europe=1/3, sharp=0) -> Crew
  kind: march (walks, runs, crawls) | fly | wild (all living ones) | sit | big | thing (machines, houses, props; all European) | head | any.   tradition='Japan' (the parade), 'India', 'Persia', 'China', 'Siyah Qalam', 'Turkey' ... or a list.
  names=['griet','strap_head']: exactly these.   plan='Y': those that the plan names for events Y...   without= a Crew, or names.   n is at most: with one third Europe march 99, fly 45, wild 130, sit 28.
  The order is mixed (a third Europe, then Japan and the rest of the world by turns) and never the like side by side. Pazuzu, Lamashtu and the Sri Lankan masks come only by name; refonly never.
  size 'far' 112 px, 'mid' 448, 'near' 1120. What becomes larger on screen than its picture fetches the finer one by itself.
  index() = {name: record}; largest('griet') = the greatest height in 1080p pixels (1.6 times the scan). All pictures are made ready once (rim, tones, colour) in out/texcache/flow; `python -m kit.flow` fills it (25 s).
LIGHT  night() fire() day() cold(). Give the same L to every call. Change single values: night(key=(1.4,.8,.5)); light from a point: at=(x,y); a second, cold light: night(key2=(1.,.9,2.),at2=(60,-330),r2=420) = the hole.
  Puppets and other sprites in the same mood: P.draw(..., **L.fx(z)), S.sprite(..., **L.fx(z)). For S.post: S.post.update(**L.post). dir = where the light comes FROM (y down: -1 above); fall<0: shadows come towards us.
  deep / fogk: how soon and how much figures sink into the haze with z.
STREAM  stream(S,t,crew,pts,dens=1,n=None,rate=None,speed=2,closed=False,air=False,light=L,part=(),hits=(),start=None,stop=None,seed=0,half=None,split=None,...)
  pts: (x, y, width, h[, z]) along the way, 2 to 9 points, sizes as seen with the camera at rest. h = height of a standing figure there. h growing to 400 and more = they come at us.
  dens 1 = a full crowd, .4 = loose; or n = figures on the line; or rate = figures a second. speed in body heights a second (1.2 walk, 2 run, 4 flood). air=True: they fly and turn into their direction.
  start=2.5: the head of the stream leaves the first point at 2.5 s (else it is full from the beginning). stop=6: nobody new after 6 s. gait='cheer' forces one movement. tint=(.4,.3,.35): dark ones close to the lens.
  part=[(x,y,r)]: they go round this circle and close behind it; r may be a function of t (his palm goes up: lambda t: 180*ramp(t,2,2.25)). To put him INTO the crowd: stream(...,half='back',split=his foot y); him; stream(...,half='front',split=his foot y), all other values the same.
  hits=[(time,'stop'|'reverse'|'scatter'|'lean'|'hop',strength .5 to 1.5)]: how the crowd takes a blow. Own clock: clock=[(0,1),(3,1),(3.1,0),(4,0),(4.2,2)] = speed factor over time.
BURST  rings(S,t,crew,x,y,rate=70,life=1.7,h=(9,1100),light=L,start=None,stop=None,keep=(x,y,r),wipes=[(time, degrees, name)],aim=(degrees,0..1),spread=(.75,1.9))
  rate 85 is a full hell, 14 with h=(20,1700) are the near ones: call it twice, him between the two. keep = nobody inside this circle (his head). wipes: at this time one body covers most of the frame and leaves towards the angle (0 right, 90 down).
  A crew of 100 or more, or copies show. lens(...) = one wipe alone.
FAR  far(S,t,crew,[(x,y),...],n=600,h=(16,30),rows=6,depth=90,z=1500,move='mill'|'march',drift=14,wave=1,lances=.1,torches=.05): a mass standing on this contour, rows down to `depth` below it; waves of raised arms run through it.
  ('swarm',x,y,rx,ry) instead of the contour: a cloud in the air. By day torches are off. Hide its lower edge behind the next plane or a veil().
ISLANDS  islands(S,t,TABLE,crew,light=L,off=(),only=None).   TABLE=[dict(id='ring',job='dance',x=-300,y=220,h=110,n=8,z=300,thing='army_cauldron'), ...]
  jobs: haul (drag a thing on a rope) dance (round it) carry (many legs under one thing) stack (a tower of bodies) chase (w=width) queue feed (pass things on and throw them in) tug (two parties, one thing) flyaway (lift it off the ground).
  Keys: thing (name), big (size of the thing in h), face 1 | -1, who=[names], seed, start, end, w, go. To be understood: h 100 or more on calm ground, nothing of the stream in front of it.
EVENTS  events(S,t,TABLE,L,off={'A3'},only=None,z=(from,to)): one row for each hidden event; z draws only the rows of that depth, so call it between your planes. Returns [(id,x,y,h)] of what is on screen.
  dict(id='A6', pic='kasa_oneleg_shut', z=0, start=1, end=6, face=1, gait='still', path=[(1,-300,420,180,0),(3,60,430,180,5)],     # path: (t, x, y of the feet, h, degrees)
       states=[(1.,'kasa_oneleg_shut'),(2.5,'kasa_oneleg_open',dict(dh=.9)),(4.,'kasa_flying_open',dict(gait='fly',dy=-200))],        # hard changes, the last one stays
       hinge=dict(at=(.62,.36),box=(.62,.25,1.,.42),swing=(28,1.2)))                                                                   # one moving part: pivot and box in 0..1 of the CUT picture, +-28 degrees 1.2 times a second; or swing=dict(keys=[(0,0),(.5,-60)])
  pic may be a name, a path 'assets/cut/...png', or a function fn(S,t,x,y,h,rot,k) (k: z, light, t0, row). One figure without a table: one(S,t,'griet',x,y,h,face=-1,gait='run',light=L).
CAMERA  shake(S,t,[(time,strength)],trem=4): the hit = 38 px and 1.5 degrees, three poses, dying away; strength .5 = a middle one; third value -1 = to the left. hit() and tremor() give the bare (dx,dy,degrees). It says so when large hits are closer than 4 s.

SIZES (1080p pixels). Everything has the dark rim, the common tones and a body; engravings are washed with colour. So all families hold up to largest(name):
  painted ones (Bosch, Bruegel, Vigne, India, Persia, Japan's scrolls, oni): up to 1000 and as wipes. Line drawings (China, kk_, tr_, beast_, engravings): good to 600, as full figures near the lens up to 900 beside others of their kind, not beside his face. sq_: to 500. The many small Bosch cuts (skate_letter, cape_knife, pink_snout ...) 250 to 500: ask largest().
  Plain bodies are dull when near: and small scans go soft. For everything that comes to the lens: cast(...,sharp=1300) takes only figures that stay sharp up to 1300 px and are not plain.
SPEED  measured at 1080p, whole frame: burst 28 ms, parted stream 22, wide night land with 2500 far, 150 middle, 3 islands 32, day 19. Figures cost next to nothing, tear(), veil() and large plates do. Setup 1 to 2 s.
TRAPS  Figures move at 8 poses a second, each on its own beat, so with a fast camera they stay in the world and do not smear. A stream that starts in the hole grows out of it (edge=.35 s; edge=0 off). One crew in two streams = twins: use without=.
"""
import os,json,math,hashlib,zlib
import numpy as np, moderngl
from PIL import Image
from .engine import ROOT,F,BL
from .motion import step,keys,rnd,clamp,smooth
Image.MAX_IMAGE_PIXELS=None
VER=5; CACHE=os.path.join(ROOT,'out','texcache','flow'); TIER=dict(far=112,mid=448,near=1120)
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
        w0=(p.split() or ['-'])[0]; e['gait']='still' if e['thing'] or e['head'] else 'sit' if w0 in('sits','sit','lies','sleeps','kneels','squats','reads','looks') else next((g for g,w in MOVE if any(f' {k} ' in p for k in w.split())),'walk'); e['face']={'right':1,'left':-1}.get(e.get('facing'),0)
        t=e['tradition']; e['part']='Europe' if t=='Europe' else 'Japan' if t=='Japan' else 'other'
    return _IX
FACE_FIX={}; PLAIN={'red_blob','kk_red_blob','cloth_ghost','kk_cloth_maple','sq_red_cap','sq_curled','white_pilgrim'}      # dull when large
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
    line=e['line'] or (grey<.10 and not e['name'].startswith('sq_'))
    if line and not e['washed']:   # an engraving or grey drawing gets a wash of two colours with an uneven border, like a hand-coloured print
        h=zlib.crc32(e['name'].encode()); c1,c2=WASH[h%len(WASH)]; r=np.random.RandomState(h%9999); no=cv2.resize(r.rand(5,5).astype(np.float32),(A.shape[1],A.shape[0]),interpolation=cv2.INTER_CUBIC)
        m=np.clip((yy*.8+no*.7-.62)*7,0,1)[...,None]; w=np.array(c1,np.float32)*(1-m)+np.array(c2,np.float32)*m; flesh=np.clip((no-.70)*8,0,1)[...,None]; w=w*(1-flesh)+np.array((.90,.70,.54),np.float32)*flesh; lo,hi=np.percentile(ll,4),np.percentile(ll,92); t=np.clip((L-lo)/max(.05,hi-lo),0,1)[...,None]; C=(t**.85)*w*1.12*.88+C*.12
    elif e['washed']: C=np.clip(C*1.02,0,1)
    L=C@np.array([.299,.587,.114],np.float32); m=float(np.clip(L[ins].mean(),.03,.97)); target=.40; g=float(np.clip(math.log(target)/math.log(m),.55,1.7)); C=np.clip(C,1e-4,1)**g
    sd=float((C@np.array([.299,.587,.114],np.float32))[ins].std()); c=float(np.clip(.19/max(sd,.03),1.,1.5 if not e['name'].startswith('sq_') else 1.15)); C=np.clip((C-target)*c+target,0,1); L=(C@np.array([.299,.587,.114],np.float32))[...,None]; C=np.clip(L+(C-L)*(1.0 if grey>.35 else 1.35 if grey<.22 else 1.15),0,1)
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
def largest(name):
    """up to which height (1080p pixels) a figure may be shown: 1.6 times its own pixels, at most 1800"""
    e=index()[name]; w,h=Image.open(os.path.join(ROOT,e['src'])).size; return int(min(1.6*h,1800))
def pickn(names=None,tradition=None,kind='march',plan=None,n=40,seed=0,without=(),europe=1/3,sharp=0):
    """the list behind cast(), names only"""
    ix=index(); without=without.names if isinstance(without,Crew) else [q for w in without for q in(w.names if isinstance(w,Crew) else [w])]
    if names is not None: return [q for q in ([names] if isinstance(names,str) else names)]
    KIND=dict(march=lambda e:e['gait'] in('walk','run','crawl') and not e['big'],fly=lambda e:(e['gait'] in('fly','fall') or e['gait']=='run') and not e['big'],wild=lambda e:e['gait']!='still' and not e['big'],sit=lambda e:e['gait']=='sit',big=lambda e:e['big'],thing=lambda e:e['thing'],head=lambda e:e['head'],any=lambda e:True)[kind]
    tr=None if tradition is None else [tradition] if isinstance(tradition,str) else list(tradition)
    P=[e for m,e in ix.items() if m not in NEVER and m not in without and KIND(e) and (tr is None or any(q.lower() in e['tradition'].lower() for q in tr)) and (plan is None or any(p.startswith(plan) for p in e.get('plan') or []))]
    if sharp: P=[e for e in P if e['name'] not in PLAIN and 1.6*max(e['w'],e['h'])>=sharp]
    P.sort(key=lambda e:rnd('cast',seed,e['name']))
    E=[e['name'] for e in P if e['part']=='Europe']; J=[e['name'] for e in P if e['part']=='Japan']; X=[e['name'] for e in P if e['part']=='other']; out=[]
    if not(J or X) or not E: return [e['name'] for e in P][:n]
    a=0.; tog=0                    # a third from Europe, the rest by turns from Japan and from everywhere else, so that the like never stand together
    while len(out)<n and (E or J or X):
        a+=europe
        if a>=1-1e-6 and E or not(J or X): a-=1; out.append(E.pop()); continue
        q=(J,X)[tog] or (X,J)[tog]; tog^=1; out.append(q.pop())
    if europe<=.34 and sum(ix[q]['part']=='Europe' for q in out)>.36*len(out)+1: print(f'NOTE flow.cast: kind={kind!r}, n={n}: not enough figures from outside Europe, take a smaller n',flush=True)
    return out
def cast(S,names=None,tradition=None,kind='march',plan=None,n=60,size='mid',seed=0,without=(),europe=1/3,sharp=0): return Crew(S,pickn(names,tradition,kind,plan,n,seed,without,europe,sharp),size)
# ================================================================ the light
class Light(dict):
    """a preset. Change single things: night(key=(1.4,.7,.3)). L.fx(z) = the same mood for S.sprite and Puppet.draw. L.post = numbers for S.post.update"""
    def __call__(s,**k): return Light({**s,**k})
    def haze(s,z): return 0. if z<=0 else (1-math.exp(-z/s['deep']))*s['fogk']
    def fx(s,z=0,**k):
        h=s.haze(z); m=np.array(s['amb'])+np.array(s['key'])*.62; return {**dict(tint=tuple(float(v) for v in m),sat=1-.35*s['unify'],flat=h,flatcol=tuple(s['fog']),edge=1.,shadow=s['shadow']*.8,shadow_off=(7,12),shadow_blur=9),**k}
    @property
    def post(s): return dict(s['pp'])
_L=dict(torch=1.,at=None,dir=(-.5,-.86),key2=(0,0,0),at2=(0,0),r2=700.,ink=(.035,.018,.022),skew=.25,fall=.42,con=1.06,sat=1.,rim=(1.,.8,.5))
def night(**k): return Light({**_L,**dict(amb=(.34,.27,.34),key=(1.24,.88,.58),dir=(-.35,-.94),rim=(1.8,.85,.30),tone=(1.08,.86,.70),unify=.20,fog=(.27,.105,.06),fogk=.88,deep=2100.,shadow=.55,fall=-.55,pp=dict(vig=.5,vcol=(.14,.05,.06),bloom=.6,paper=.35,contrast=1.06,sat=1.05)),**k})
def fire(**k): return Light({**_L,**dict(amb=(.40,.25,.24),key=(1.55,.88,.42),dir=(0.,.96),rim=(2.6,1.05,.25),tone=(1.18,.84,.58),unify=.28,fog=(.62,.20,.05),fogk=.90,deep=1500.,shadow=.5,fall=-.7,pp=dict(vig=.45,vcol=(.20,.05,.04),bloom=.7,paper=.35,contrast=1.07,sat=1.08)),**k})
def day(**k): return Light({**_L,**dict(amb=(.62,.60,.58),key=(.72,.65,.52),dir=(-.55,-.83),rim=(.55,.48,.34),tone=(1.06,.98,.86),unify=.16,fog=(.74,.72,.62),fogk=.80,deep=2600.,torch=0.,shadow=.36,fall=.40,skew=.55,sat=1.04,pp=dict(vig=.32,bloom=.45,paper=.5)),**k})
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
 if(fC.w>0.){ float a=textureLod(tex,tc,max(textureQueryLod(tex,tc.xy).x,ll*.30)).a*fC.w; o=vec4(ink*a*.5,a); return; }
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
    order=np.asarray(order); order=order[ok[order]]
    if not len(order): return 0
    if crew.size!='near' and len(crew)>1:            # what becomes larger than its texture is drawn from the fine one, loaded when first needed
        px=(hh*k*np.maximum(1.,asp))[order]/S.ss; bg=px>(560 if crew.size=='mid' else 190)
        if bg.any():
            n_=0; cut=np.flatnonzero(np.diff(np.concatenate([[-1],np.where(bg,2+np.arange(len(bg)),0),[-1]])))
            for a_,b_ in zip(cut[:-1],cut[1:]):
                o_=order[a_:b_]; c_=solo(S,crew.names[who[o_[0]]],'near' if px[a_]>560 else 'mid') if bg[a_] else crew; _emit(S,c_,np.zeros(len(o_),int) if bg[a_] else who[o_],I[o_],L,shadow,cast_ or ('ground' if anchor=='foot' else 'air'),fine); n_+=len(o_)
            return n_
    _emit(S,crew,who[order],I[order],L,shadow,cast_ or ('ground' if anchor=='foot' else 'air'),fine); return len(order)
def _emit(S,crew,who,I,L,shadow,mode,fine):
    Q=_st(S); I[:,6]=who; I[:,18]=crew.wf[who]; I[:,19]=crew.hf[who]
    sh=L['shadow'] if shadow is None else shadow
    if sh>0:                      # each shadow lies directly under its own figure, so the crowd has depth inside itself
        J=I.copy()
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
    S._cur.use(); crew.tex.use(0); S._gl.blend_func=BL['over']; Q['va'][m].render(moderngl.TRIANGLES,instances=len(I))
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
    if rate is None: rate=n/Ln.T if n else dens*speed*(1+W/Hm)/(.42 if not air else .85)
    ck=clock or (react(hits) if hits else None); m=len(crew)
    if closed:
        N=max(3,int(round(rate*Ln.T))); i=np.arange(N); ti=poses(t,i+seed*31,fps); T=_clock(ck,ti); tau=np.mod(T+(i+.7*(hsh(i,seed+1)-.5))*Ln.T/N,Ln.T)
    else:
        t0=start if start is not None else None; base=_clock(ck,np.array([t]))[0]-(t0 if t0 is not None else -Ln.T); lo=int(math.floor((base-Ln.T)*rate))-5; hi=int(math.ceil(base*rate))+5
        if t0 is not None: lo=max(lo,0)
        if hi<=lo: return 0
        i=np.arange(lo,hi); ti=poses(t,i+seed*31,fps); T=_clock(ck,ti)-(t0 if t0 is not None else -Ln.T); born=(i+.7*(hsh(i,seed+1)-.5)+(3.2*(hsh(i//4,seed+14)-.5) if air else 0))/rate; tau=T-born; ok=(tau>=0)&(tau<=Ln.T)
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
            j=int(np.argmin((Ln.Q[:,0]-ox)**2+(Ln.Q[:,1]-oy)**2)); b0=-(ox-Ln.Q[j,0])*Ln.t[j,1]+(oy-Ln.Q[j,1])*Ln.t[j,0]; a=s-Ln.s[j]; R=(r+.30*h)*np.exp(-np.abs(a/np.where(a<0,1.35*r+.4*h,1.35*r+.3*h))**3); d=b-b0; side=np.where(np.abs(u-2*b0/max(W,1))<1e-6,1.,np.sign(u-2*b0/max(W,1))); b=b0+side*np.sqrt(d*d+R*R)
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
    if not closed and edge>0: h=h*np.clip(tau/edge*1.4,.12,1)*np.clip((Ln.T-tau)/edge*1.4,.12,1)       # they do not fade in, they grow out of the hole
    if half: k=(y<(split if split is not None else 0)); op=np.where(k if half=='back' else ~k,op,0.)
    c=draw_(S,crew,who,x,y+oy,h,rot+lean,flip,z,ph,amp,g,'mid' if air else 'foot',haze,op,tint,sil,1.,.05*np.sin(ph*2)*hop,light,None,shadow,np.argsort(y if not air else h,kind='stable')); return c
_PM={}
def _perm(m,seed):
    if (m,seed) not in _PM: r=np.arange(m); _PM[(m,seed)]=np.roll(r,-(seed*7)%max(m,1))
    return _PM[(m,seed)]
# ================================================================ one figure, any size, in the same light
_ONE={}
def solo(S,name,size=None,h=300):
    """a crew of one, loaded once"""
    size=size or('near' if h>330 else 'mid'); q=_st(S)['one']; k=(name,size)
    if k not in q: q[k]=Crew(S,[name],size)
    return q[k]
def one(S,t,name,x,y,h,rot=0,flip=False,z=0,gait=None,amp=1.,rate=1.6,anchor='foot',light=None,face=None,seed=0,size=None,**k):
    """a single figure of the index, alive (gait: walk run fly crawl fall sit cheer still). face=1 looks right, -1 left; or flip=True turns it from how it was painted. Other values as draw_()"""
    c=solo(S,name,size,h*S.cam[3]*F/max(60.,F+z-S.cam[2])*(F+z)/F); p=float(poses(t,np.array([seed]))[0]); f=(-1. if flip else 1.) if face is None else float(c.face[0]*face); return draw_(S,c,[0],x,y,h,rot,f,z,2*math.pi*(p*rate+rnd('one',seed,name)),amp,gait,anchor,light=light,**k)
# ================================================================ the burst
def rings(S,t,crew,x=0,y=0,rate=70.,life=1.7,h=(9,1100),spread=(.75,1.9),light=None,start=None,stop=None,keep=None,wipes=(),wide=(1.2,.95),aim=None,black=(26,120),spin=70.,seed=0,clock=None,near=None,shadow=.4,gap=()):
    """The burst: bodies thrown at us out of (x, y). See the manual at the top"""
    T0=start if start is not None else -life; b0=float(_clock(clock,np.array([t]))[0])-T0; lo,hi=int((b0-life*1.55)*rate)-6,int(b0*rate)+8; i=np.arange(max(0,lo) if start is not None else lo,hi); m=len(crew); n=0
    if len(i):
        ti=poses(t,i+seed*17); T=_clock(clock,ti)-T0; c=i//3; born=(i+7*(hsh(c,seed+1)-.5)+3*(hsh(i,seed+2)-.5))/rate; L=life*(.8+.45*hsh(i,seed+3)); u=(T-born)/L; ok=(u>=0)&(u<=1.22)&(born>=0 if start is not None else True)
        if stop is not None: ok&=born+T0<stop
        i,u,c,ti=i[ok],u[ok],c[ok],ti[ok]
    if len(i):
        H=h[0]*(h[1]/h[0])**(u**1.12)*(.75+.6*hsh(i,seed+4)); a=2*math.pi*(np.mod(c*.61803+.55*hsh(c,seed+5),1.))+.9*(hsh(i,seed+6)-.5)      # in clots of three, each clot its own way: never a clock face
        if aim is not None: d=np.mod(math.radians(aim[0])-a+math.pi,2*math.pi)-math.pi; a=a+d*aim[1]
        r=H*(spread[0]+(spread[1]-spread[0])*hsh(i,seed+7)**1.2)+6*u; dx,dy=r*np.cos(a)*wide[0],r*np.sin(a)*wide[1]; X,Y=x+dx,y+dy
        if keep: vx,vy=X-keep[0],Y-keep[1]; d=np.maximum(np.hypot(vx,vy),1.); e=np.sqrt(d*d+(keep[2]+.42*np.minimum(H,keep[2]*1.6))**2); X,Y=keep[0]+vx/d*e,keep[1]+vy/d*e
        s=1-np.clip((H-black[0])/(black[1]-black[0]),0,1); way=np.where(dx>=0,1.,-1.); who=np.asarray(_perm(m,seed))[np.mod(i,m)]; ang=np.degrees(np.arctan2(dy*way,np.abs(dx)+1e-6)); rot=.75*ang+(hsh(i,seed+8)-.5)*120+way*spin*(hsh(i,seed+9)-.3)*u*life; g=np.where(np.isin(crew.g[who],(0,1,6)),np.where(hsh(i,seed+10)<.5,5,7),crew.g[who])
        n=draw_(S,crew,who,X,Y,H,rot,crew.face[who]*way,0.,2*math.pi*(ti*(1.6+1.2*hsh(i,seed+11))+hsh(i,seed+12)),1.35,g,'mid',np.zeros(len(i)),np.clip(u*12,0,1)  ,(1,1,1),s*.93,1.,0.,light,None,shadow)
    for w in wipes: lens(S,t,near or crew,x,y,*w[:3],light=light,seed=seed)
    return n
def lens(S,t,crew,x,y,tw,ang,name=None,light=None,size=2300,seed=0,before=.55,after=.34):
    """one body flies past the lens: at the time tw it covers most of the frame. ang = where it leaves, degrees, 0 right, 90 down"""
    p=step(t); u=(p-(tw-before))/(before+after)
    if u<0 or u>1: return
    um=before/(before+after); H=26*(size/26)**((u/um)**1.05) if u<um else size*(1+.75*(u-um)/(1-um)); a=math.radians(ang); k=(u/um)**2*.16 if u<um else .16+.95*((u-um)/(1-um))**1.3; dx,dy=math.cos(a)*size*k,math.sin(a)*size*k; c=crew if name is None else solo(S,name,'near'); j=0 if name else int(rnd('lens',tw,seed)*len(crew)); s=1 if dx>=0 else -1
    draw_(S,c,[j],x*(1-min(1,u/um))+dx,y*(1-min(1,u/um))+dy,H,math.degrees(math.atan2(dy*s,abs(dx)+1e-6))*.35+(rnd('lr',tw)-.5)*36+22*(u-um)*s,c.face[j]*s,0,2*math.pi*p*1.8,1.3,'cheer' if c.gait[j]!='still' else None,'mid',np.zeros(1),1.,(.80,.72,.70),0.,.9,light=light,shadow=.25)
# ================================================================ thousands, far away
def far(S,t,crew,shape,n=600,h=(16,30),rows=6,depth=90,light=None,z=1500,move='mill',drift=14.,wave=1.,lances=.10,torches=.05,seed=0,haze=None,face=0,shadow=.35,opacity=1.):
    """masses as texture. shape: list of (x, y), a contour: they stand on it, row before row down to `depth` below it. Or ('swarm', x, y, rx, ry): in the air. See the manual at the top"""
    L=light or night(); i=np.arange(n); ti=poses(t,i+seed*13); m=len(crew); who=np.asarray(_perm(m,seed))[np.mod(i+(i//m)*3,m)]; q=hsh(i,seed+1)
    if shape[0]=='swarm':
        _,x0,y0,rx,ry=shape; r=np.sqrt(hsh(i,seed+2)); w=(.35+.5*hsh(i//9,seed+3))*np.where(hsh(i//9,seed+4)<.8,1,-1); a=6.283*(hsh(i//9,seed+5)+.10*hsh(i,seed+6))+w*ti*.8; x=x0+rx*r*np.cos(a)+30*np.sin(ti+i); y=y0+ry*r*np.sin(a)*(.8+.2*np.sin(ti*.7+i//9)); H=h[0]+(h[1]-h[0])*r*hsh(i,seed+7); way=np.where(-np.sin(a)*w>=0,1.,-1.)
        return draw_(S,crew,who,x,y,H,20*np.sin(ti*2+i),crew.face[who]*way,z,6.28*(ti*2+q),1.4,'fly','mid',haze,opacity,light=L,shadow=0)
    P=np.array(shape,float); row=np.floor(rows*np.sqrt(hsh(i,seed+2)*.999)); f=((row+.35*hsh(i,seed+3))/max(1,rows-1+.35))**1.25; cl=hsh(i//7,seed+4); u=np.mod(i*.7548776662+.05*cl+(drift*ti*(.6+.6*f)/max(1.,abs(P[-1,0]-P[0,0])) if move=='march' else 0.),1.); x=P[0,0]+(P[-1,0]-P[0,0])*u; y=np.interp(x,P[:,0],P[:,1])+depth*f**1.15*(.72+.30*np.sin(x*.0113+seed)+.22*np.sin(x*.031+2*seed)); H=(h[0]+(h[1]-h[0])*f)*(.8+.45*q)
    sg=np.maximum(0,np.sin(x*.0065-ti*2.4+row*.5+seed))**6*wave; up=hsh(i,seed+5)<.5; y2=y-H*.55*sg*up; g=np.where(sg>.35,7,np.where(crew.g[who]==0,6,crew.g[who])); way=np.where(hsh(i//7,seed+6)<.5,1.,-1.) if not face else np.full(n,float(np.sign(face)))
    if move=='march': way=np.full(n,float(np.sign(drift) or 1))
    if move=='mill': x=x+H*.8*np.sin(ti*(.5+.6*q)+i)
    dim=np.clip(.62+.55*f,0,1.1)*(1+.35*sg); od=np.argsort(y,kind='stable')
    lx=np.where(hsh(i,seed+8)<lances)[0]
    if len(lx): _sticks(S,x[lx],y2[lx]-H[lx]*.4,H[lx]*(1.5+1.2*hsh(lx,seed+9)),8*np.sin(ti[lx]*2+lx)+14*(hsh(lx,3.)-.5),z,L,haze)
    c=draw_(S,crew,who,x,y2,H,7*np.sin(ti*2.6+i),crew.face[who]*way,z,6.28*(ti*(1.2+q)+q),1.3,g,'foot',haze,opacity,np.stack([dim]*3,1),0.,1.,0.,L,None,shadow,od)
    tx=np.where(hsh(i,seed+10)<torches*L['torch'])[0]
    if len(tx):
        fl=.7+.5*hsh(np.floor(ti[tx]*8)+tx,2.); fy=y2[tx]-H[tx]*1.25; k=(1-.5*(L.haze(z) if haze is None else haze)); S.points(np.stack([x[tx],fy],1),H[tx]*.9*fl,(2.6*k,1.05*k,.25*k,.95),z=z,blend='add'); S.points(np.stack([x[tx],fy],1),H[tx]*4.*fl,(.50*k,.15*k,.03*k,.5),z=z,blend='add')
    return c
_DOT={}
def _white(S): 
    if 'w' not in _st(S)['one']: _st(S)['one']['w']=S._gl.texture((1,1),4,b'\xff'*4)
    return _st(S)['one']['w']
def _sticks(S,x,y,l,rot,z,L,haze=None,col=(.10,.05,.04),w=None):
    h=L.haze(z) if haze is None else haze; c=np.array(col)*(1-h)+np.array(L['fog'])*h*.8; a=np.radians(np.broadcast_to(rot,np.shape(x))); w=np.maximum(1.2,l*.022) if w is None else w
    S.points(np.stack([x+np.sin(a)*l*.5,y-np.cos(a)*l*.5],1),np.stack([np.broadcast_to(w,np.shape(x)),l*S_AR],1),(*c,1.),rot=np.degrees(a),img=_white(S),z=z)
S_AR=1.
def rope(S,p,q,light=None,z=0,w=5,sag=0.,col=(.30,.19,.10),n=10):
    """a rope or pole from p to q"""
    u=np.linspace(0,1,n+1); x=p[0]+(q[0]-p[0])*u; y=p[1]+(q[1]-p[1])*u+sag*4*u*(1-u); dx,dy=np.diff(x),np.diff(y); l=np.hypot(dx,dy); L=light or night()
    for k,c,o in((1.7,(.05,.025,.02),0.),(1.,col,0.)): _sticks(S,x[:-1],y[:-1],l*1.06,np.degrees(np.arctan2(dx,-dy)),z,L,None,np.array(c)*(np.array(L['amb'])+np.array(L['key'])*.6 if k==1 else 1),w*k)
def veil(S,t,y,h=260,col=None,k=.7,light=None,drift=.05,seed=0,res=.5,z=0):
    """a bank of smoke between two rows of figures (screen height y, thickness h): this is what turns stickers into depth. One or two a picture, about 1 ms each"""
    L=light or night(); c=col or tuple(np.array(L['fog'])*.9); s=1/540.; _,Y=S.project(0,y,z); r=math.radians(S.cam[4])
    S.shader('''uniform vec3 col; uniform vec4 q; uniform vec4 w; vec4 image(vec2 p){ p.y+=p.x*w.x; vec2 v=vec2(p.x+w.y*T+w.z,p.y*1.7); float n=fbm(v*1.6+vec2(0,T*.05)); n=mix(n,fbm(v*4.2+n*2.+vec2(-T*.06,T*.09)),.42); float b=(p.y-q.x)/q.y; float d=exp(-b*b*1.6); float a=smoothstep(.30,.72,n+.42*d-.12)*smoothstep(0.,.35,d); return vec4(col*(.65+.7*n),clamp(a*q.z,0.,1.)); }''',dict(col=tuple(float(x) for x in c),q=(-Y*s,h*s*.6,k,0.),w=(math.tan(r),drift,seed*3.7+S.cam[0]*s*.8,0.)),res=res)
# ================================================================ islands: small groups with one job
THINGS='mortar_tub army_cauldron egg_nest barrel_house lantern egg_cart book_furnace jar_tower pumpkin_fort egg_white'.split()
def islands(S,t,TABLE,crew,light=None,off=(),only=None):
    """rows: dict(id, job, x, y, h, n=7, z=0, thing='army_cauldron', seed, start, end, face=1, w=...). See the manual"""
    for r in sorted(TABLE,key=lambda r:(-r.get('z',0),r['y'])):
        if r['id'] in off or (only and r['id'] not in only) or not r.get('start',-1e9)<=t<r.get('end',1e9): continue
        JOBS[r['job']](S,t,r,crew,light or night())
def _grp(r,crew):
    n=r.get('n',7); sd=r.get('seed',zlib.crc32(str(r['id']).encode())%97); m=len(crew)
    if r.get('who'): w=[crew.i(q) for q in r['who']]; w=np.array([w[k%len(w)] for k in range(n)])
    else: w=np.mod(np.arange(n)*1+sd*5,m)
    return n,sd,w,np.arange(n)
def _put(S,t,r,crew,L,w,x,y,h,way,gait=None,rot=0.,rate=1.7,amp=1.1,anchor='foot',order=None,sd=0,k=None):
    i=np.arange(len(w)); ti=poses(t,i+sd); draw_(S,crew,w,x,y,h,rot,crew.face[w]*way,r.get('z',0),6.283*(ti*rate*(.85+.3*hsh(i,sd))+hsh(i,sd+1)),amp,gait,anchor,r.get('haze'),light=L,order=order)
def _thing(S,t,r,L,x,y,h,rot=0,name=None,amp=0.): 
    nm=name or r.get('thing') or THINGS[int(rnd('th',r['id'])*len(THINGS))]; one(S,t,nm,x,y,h,rot,z=r.get('z',0),light=L,gait='still',amp=amp,flip=r.get('tflip',False),haze=r.get('haze'))
def j_haul(S,t,r,crew,L):      # they drag a heavy thing on a rope; it comes in jerks
    n,sd,w,i=_grp(r,crew); h,f=r['h'],r.get('face',1); p=step(t); c=(p*.9+rnd(sd))%1; pull=smooth(min(1,c/.35)); d=f*h*.9*(math.floor(p*.9+rnd(sd))+pull)*r.get('go',.5); x0=r['x']+d-(f*r['go0'] if 'go0' in r else 0); H=h*r.get('big',1.7); _thing(S,t,r,L,x0-f*h*1.1,r['y'],H,rot=-f*5*(1-pull)); a=(x0-f*h*.6,r['y']-H*.45); x=x0+f*h*(.35+.52*i)+f*h*.08*pull; y=r['y']+h*.10*np.where(i%2,1,-.6); rope(S,a,(x[-1]+f*h*.2,r['y']-h*.5),L,r.get('z',0),max(2.5,h*.03),sag=h*.10*(1-pull)); _put(S,t,r,crew,L,w,x,y,h*(.9+.2*hsh(i,sd)),f,'walk',f*(16-12*(1-pull))*np.ones(n),1.8,1.2,sd=sd)
def j_dance(S,t,r,crew,L):     # a ring round something, like a round dance
    n,sd,w,i=_grp(r,crew); h=r['h']; R=r.get('w',h*1.7); a=6.283*(i/n+.04*hsh(i,sd))+poses(t,i+sd)*r.get('speed',1.); x,y=r['x']+R*np.cos(a),r['y']+R*.30*np.sin(a); hop=np.abs(np.sin(poses(t,i)*6.3+i%2*1.57)); way=np.where(np.sin(a)<0,1.,-1.)*np.sign(r.get('speed',1.)); b=np.sin(a)<0; H=h*(.92+.10*np.sin(a))*(.9+.2*hsh(i,sd+2))
    for q in(b,~b):
        if q.any(): _put(S,t,r,crew,L,w[q],x[q],(y-h*.16*hop)[q],H[q],way[q],'cheer',(9*np.sin(poses(t,i)*6.3+i))[q],2.,1.3,sd=sd)
        if q is b: _thing(S,t,r,L,r['x'],r['y']+h*.05,h*r.get('big',1.35),rot=4*math.sin(step(t)*5))
def j_carry(S,t,r,crew,L):     # many legs under one big thing, as ants
    n,sd,w,i=_grp(r,crew); h,f=r['h'],r.get('face',1); x0=r['x']+f*r.get('go',60)*step(t); W=r.get('w',h*.42*n); x=x0+W*((i+.5)/n-.5); bob=h*.05*math.sin(step(t)*9); _put(S,t,r,crew,L,w,x,r['y']+h*.09*(i%2),h*(.88+.2*hsh(i,sd)),f,'walk',0.,2.1,1.2,sd=sd); _thing(S,t,r,L,x0,r['y']-h*.72+bob,h*r.get('big',1.8),rot=5*math.sin(step(t)*4.1+sd))
def j_stack(S,t,r,crew,L):     # a tower of bodies that sways, so as to reach something
    n,sd,w,i=_grp(r,crew); h=r['h']; k=0; y=0; X=[];Y=[];p=step(t); lay=[]; m=n; base=1
    while sum(lay)<n: lay.append(0); lay[-1]=1; 
    B=[3,2,1,1,1,1,1,1] if n>=6 else [2,1,1,1,1,1]; q=0; c=0
    while c<n: b=min(B[q],n-c); [ (X.append((j-(b-1)/2)*h*.52),Y.append(q)) for j in range(b)]; c+=b; q+=1
    Y=np.array(Y,float); X=np.array(X); sw=math.sin(p*1.9+sd)*h*.075; _put(S,t,r,crew,L,w,r['x']+X+sw*Y**1.6,r['y']-Y*h*.60,h*(1-.03*Y),np.where(hsh(i,sd)<.5,1.,-1.),['sit' if a<Y.max() else 'cheer' for a in Y],2.6*sw/h*10*Y**.7,1.5,1.,order=np.argsort(-Y,kind='stable')[::-1],sd=sd)
def j_chase(S,t,r,crew,L):     # one runs, the others after it, there and back
    n,sd,w,i=_grp(r,crew); h=r['h']; W=r.get('w',h*6); v=r.get('speed',3.)*h; ti=poses(t,i+sd); s=np.mod(v*ti+sd*77-i*h*.62-np.where(i>0,h*.75,0),2*W); x=r['x']-W/2+np.where(s<W,s,2*W-s); way=np.where(s<W,1.,-1.); _put(S,t,r,crew,L,w,x,r['y']+h*.14*np.where(way>0,1,-1)+h*.07*(i%2)-h*.07*np.abs(np.sin(ti*11+i)),h*np.where(i==0,.8,1.),way,'run',way*10,2.4,1.3,sd=sd)
def j_queue(S,t,r,crew,L):     # they wait in line, stretch, look round; now and then one step forward
    n,sd,w,i=_grp(r,crew); h,f=r['h'],r.get('face',1); g=r.get('every',1.5); T=poses(t,i+sd)-.10*i; k=np.floor(T/g); u=np.clip((T-k*g)/.35,0,1); s=(k+u-(math.floor(step(t)/g))); x=r['x']-f*h*.62*(i-s); st=(u>0)&(u<1); _put(S,t,r,crew,L,np.mod(w+int(math.floor(step(t)/g)),len(crew)),x,r['y']+h*.05*(i%2),h*(.85+.3*hsh(i+math.floor(step(t)/g),sd)),f*1.,np.where(st,1.,6.),0.,1.2,1.,sd=sd)
def j_feed(S,t,r,crew,L):      # they pass things on and throw them in
    n,sd,w,i=_grp(r,crew); h,f=r['h'],r.get('face',1); H=h*r.get('big',2.); X=r['x']; _thing(S,t,r,L,X,r['y'],H,rot=3*math.sin(step(t)*7)); x=X-f*(H*.42+h*.7*(i+.4)); p=step(t); 
    for j in range(4):
        u=(p*.55+j/4)%1; q=u*(n-1); a=1-u*1.; xx=X-f*(H*.42+h*.7*(n-1)*(1-u)); yy=r['y']-h*(.80+.35*abs(math.sin(u*(n-1)*math.pi))); 
        if u>.9: xx=X-f*H*.42*(1-(u-.9)/.1); yy=r['y']-h*.9-H*.5*math.sin((u-.9)/.1*math.pi)
        c=int(sd+math.floor(p*.55+j/4)*3+j)%len(crew); draw_(S,crew,[c],xx,yy,h*.42,360*(p*.8+j*.3),1.,r.get('z',0),6.28*p*2,1.4,'fall','mid',r.get('haze'),light=L,shadow=0)
    _put(S,t,r,crew,L,w,x,r['y']+h*.07*(i%2),h*(.9+.2*hsh(i,sd)),f*1.,'cheer',f*6*np.sin(p*7-i*1.5),1.7,1.3,sd=sd)
def j_tug(S,t,r,crew,L):       # two parties pull at one thing
    n,sd,w,i=_grp(r,crew); h=r['h']; p=step(t); d=h*.5*math.sin(p*1.7+sd)+h*.15*math.sin(p*5.1); s=np.where(i%2,1.,-1.); x=r['x']+d+s*h*(.75+.5*(i//2)); rope(S,(r['x']+d-h*.75-h*.5*(n//2),r['y']-h*.45),(r['x']+d+h*.75+h*.5*(n//2),r['y']-h*.45),L,r.get('z',0),max(2.5,h*.03)); _put(S,t,r,crew,L,w,x,r['y']+h*.07*(i//2%2),h*(.9+.2*hsh(i,sd)),-s,'walk',s*20,2.,1.2,sd=sd); _thing(S,t,r,L,r['x']+d,r['y']-h*.1,h*r.get('big',.9),rot=12*math.sin(p*5.1))
def j_flyaway(S,t,r,crew,L):   # winged ones lift something off the ground
    n,sd,w,i=_grp(r,crew); h=r['h']; p=step(t); H=h*r.get('big',1.6); up=r.get('up',30)*(p-r.get('start',0))+h*.2*math.sin(p*3); x0,y0=r['x']+r.get('go',0)*p,r['y']-up; x=x0+h*.62*(i-(n-1)/2); y=y0-H*.75-h*(.9+.35*np.sin(i*2.2))+h*.09*np.sin(poses(t,i)*9+i)
    for a,b in zip(x,y): rope(S,(x0+(a-x0)*.35,y0-H*.42),(a,b),L,r.get('z',0),max(2,h*.02),n=3)
    _thing(S,t,r,L,x0,y0,H,rot=6*math.sin(p*3)); _put(S,t,r,crew,L,w,x,y,h*(.85+.3*hsh(i,sd)),np.sign(x-x0+.01),'fly',0.,2.4,1.5,'mid',sd=sd)
JOBS=dict(haul=j_haul,dance=j_dance,carry=j_carry,stack=j_stack,chase=j_chase,queue=j_queue,feed=j_feed,tug=j_tug,flyaway=j_flyaway)
# ================================================================ the hidden events
_SEEN={}
def _pathat(P,t,ease=smooth):
    P=[tuple(q)+(0,)*(5-len(q)) for q in P]; return keys(t,[(q[0],q[1:5]) for q in P],ease)
def _hinge(S,name,size,hg):
    """cuts one moving part off: two pictures of the same size"""
    q=_st(S)['one']; k=('hinge',name,size,tuple(hg['box']),tuple(hg['at']))
    if k not in q:
        a=_bake(index()[name],TIER[size]) if name in index() else np.asarray(Image.open(os.path.join(ROOT,name)).convert('RGBA'))
        if name not in index(): a=a.copy(); a[...,:3]=(a[...,:3].astype(np.uint16)*a[...,3:]//255).astype(np.uint8)
        H,W=a.shape[:2]; u,v=np.meshgrid((np.arange(W)+.5)/W,(np.arange(H)+.5)/H); b=hg['box']; m=((u>=b[0])&(u<=b[2])&(v>=b[1])&(v<=b[3])).astype(np.float32); r=np.hypot((u-hg['at'][0])*W,(v-hg['at'][1])*H)<hg.get('lap',.05)*H; body=(a*(1-m*(~r))[...,None]).astype(np.uint8); part=(a*np.maximum(m,0)[...,None]).astype(np.uint8); o=[]
        for z in(body,part): T=S._gl.texture((W,H),4,np.ascontiguousarray(z).tobytes()); T.build_mipmaps(); T.repeat_x=T.repeat_y=False; o.append(T)
        q[k]=o
    return q[k]
def events(S,t,TABLE,light=None,off=(),only=None,z=None,soft=1.):
    """The hidden events, one row each. z=(from, to) draws only the rows of that depth, so that they can sit between your layers. See the manual"""
    L=light or night(); drawn=[]
    for r in sorted(TABLE,key=lambda r:-r.get('z',0)):
        Z=r.get('z',0)
        if r['id'] in off or (only is not None and r['id'] not in only) or (z is not None and not z[0]<=Z<z[1]): continue
        a,b=r.get('start',r['path'][0][0] if r.get('path') else 0),r.get('end',1e9)
        if not a<=t<b: continue
        p=step(t); x,y,h,rot=_pathat(r['path'],p,r.get('ease',smooth)); pic,ex=r.get('pic'),{}
        for q in r.get('states',()):
            if p>=q[0]-1e-6: 
                if len(q)>1 and q[1] is not None: pic=q[1]
                ex=q[2] if len(q)>2 else {}
        op=clamp((t-a)/.125 if r.get('fade') else 1); lt=L if soft==1 else L(fogk=L['fogk']*soft); drawn.append((r['id'],round(x),round(y),round(h)))
        if callable(pic): pic(S,t,x,y,h,rot,dict(z=Z,light=lt,t0=a,row=r)); continue
        kw={**dict(gait=r.get('gait','still'),amp=r.get('amp',1.),rate=r.get('rate',1.4),face=r.get('face'),flip=r.get('flip',False),seed=zlib.crc32(str(r['id']).encode())%89),**{k:v for k,v in ex.items() if k not in('hinge','dy','dx','drot','dh')}}; x+=ex.get('dx',0); y+=ex.get('dy',0); rot+=ex.get('drot',0); h*=ex.get('dh',1.)
        hg=ex.get('hinge',r.get('hinge')); path=pic if '/' in pic else None
        if hg or path:
            n=path or pic; size='near' if h>330 else 'mid'; hz=lt.haze(Z); fl=kw['flip'] if kw['face'] is None or path else index()[n]['face']*kw['face']<0; fx=dict(tint=tuple(np.array(lt['amb'])+np.array(lt['key'])*.62),flat=hz,flatcol=lt['fog'],sat=1-.3*lt['unify']); g=kw['gait']; w=6.283*(p*kw['rate']); bob=0 if g=='still' else -abs(math.sin(w))*h*.05*kw['amp']; rr=rot+(0 if g=='still' else 4*math.sin(w)*kw['amp'])
            if not hg: S.sprite(n,x,y+bob,h=h,rot=rr,anchor=r.get('anchor',(.5,1)),flip=fl,z=Z,edge=1.,shadow=lt['shadow']*.7*(1-hz),**fx); continue
            B,Pt=_hinge(S,n,size,hg); k=h/B.size[1]; W,H=B.size; s=hg.get('swing',(20,1.)); an=(keys(p-a,s['keys']) if isinstance(s,dict) else s[0]*math.sin(6.283*s[1]*p)); from_=math.radians(rr); c,q=math.cos(from_),math.sin(from_); sx=-1 if fl else 1; ax,ay=(.5*W,H) ; M=np.array([[c*k*sx,-q*k,x-(c*k*sx*ax-q*k*ay)],[q*k*sx,c*k,y+bob-(q*k*sx*ax+c*k*ay)],[0,0,1.]]); al=math.radians(an); cx,cy=hg['at'][0]*W,hg['at'][1]*H; Q=np.array([[math.cos(al),-math.sin(al),cx-(math.cos(al)*cx-math.sin(al)*cy)],[math.sin(al),math.cos(al),cy-(math.sin(al)*cx+math.cos(al)*cy)],[0,0,1.]])
            J=[(B,M),(Pt,M@Q)]; J=J[::-1] if hg.get('behind') else J
            for T_,m_ in J: S.sprite_m(T_,m_,z=Z,shadow=lt['shadow']*.5*(1-hz),**fx)
            continue
        one(S,t,pic,x,y,h,rot,z=Z,light=lt,anchor=r.get('anchor','foot'),opacity=op,**kw)
    _SEEN[round(t,3)]=drawn; return drawn
# ================================================================ the camera
_TOLD=set()
def hit(t,hits,px=38.,deg=1.5):
    """large hits: [(time, strength 0..1.2[, direction +1/-1]), ...] -> (dx, dy, degrees). Three poses that die away. Says so when two large ones (>= .7) are closer than 4 s"""
    big=sorted(h[0] for h in hits if h[1]>=.7)
    for a,b in zip(big,big[1:]):
        if b-a<4 and (a,b) not in _TOLD: _TOLD.add((a,b)); print(f'WARNING flow.hit: large hits at {a:g} s and {b:g} s are only {b-a:.2f} s apart; the rule is 4 s',flush=True)
    x=y=r=0.; p=step(t)
    for h in hits:
        n=int(round((p-step(h[0]+1e-4))*8)); s=h[1]*(h[2] if len(h)>2 else 1)
        if 0<=n<6: k=(1.,-.62,.34,-.16,.07,-.03)[n]; x+=px*s*k; y+=px*.42*abs(s)*(1.,-.5,.2,-.1,.04,0)[n]; r+=deg*s*(1.,.55,-.35,.16,-.07,.02)[n]
    return x,y,r
def tremor(t,px=4.,t0=-1e9,t1=1e9,fade=.4,seed=0):
    """small shaking, 3 to 6 px, a new place at every pose -> (dx, dy, degrees)"""
    k=clamp((t-t0)/fade)*clamp((t1-t)/fade); q=step(t); return px*k*(rnd('tx',seed,q)*2-1),px*.7*k*(rnd('ty',seed,q)*2-1),.05*px*k*(rnd('tr',seed,q)*2-1)
def shake(S,t,hits=(),trem=0.,px=38.,deg=1.5,over=1.03,**k):
    """call right after S.camera(...). over = how much the picture is enlarged so that the corners stay covered"""
    a=hit(t,hits,px,deg) if hits else (0,0,0); b=tremor(t,trem,**k) if trem else (0,0,0); S.shake=(S.shake[0]+a[0]+b[0],S.shake[1]+a[1]+b[1]); S.cam[4]+=a[2]+b[2]; S.cam[3]*=over; return a[0]+b[0],a[1]+b[1],a[2]+b[2]
if __name__=='__main__': bake_all()
