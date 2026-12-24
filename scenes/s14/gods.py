"""The builder-gods and what they build. Everything is stacked masonry: tapered blocks, ledges, spires, turned drums, with etched ornament on the walls.
Bones: 0 robe, 1 chest, 2 head, 3 upper lids, 4 brows L, 5 brows R, 6 pupils, 7 halo wheel; arm k: 8+8k upper, +1 fore, +2 hand, +3 index a, +4 index b, +5 fingers a, +6 fingers b, +7 thumb"""
from ink3d import *
STONE,TEAL,RUST,GOLD,DARK,EYE,BLACK,BONE=0,1,2,3,4,9,10,5
def spire(m,x,y,z,w,h,mat=None,n=3,tex='auto'):
    r=m.rng; yy=y; ww=w; k=np.array([.5,.3,.2,.12])[:n]; k=k/k.sum()*h*.62
    for i in range(n):
        m.box(x,yy,z,ww,k[i],ww,top=.93,tex=tex if w>.25 else 'win',mat=mat); m.box(x,yy+k[i],z,ww*1.18,ww*.13,ww*1.18,tex=None,mat=GOLD if r.random()<.3 else mat); yy+=k[i]+ww*.13
        if w>.3:
            for sx in(-1,1):
                for sz in(-1,1): m.box(x+sx*ww*.52,yy,z+sz*ww*.52,ww*.12,ww*.75,ww*.12,top=.05,tex=None,mat=mat)
        ww*=.68
    m.box(x,yy,z,ww*1.1,h*.38,ww*1.1,top=.03,tex=None,mat=mat)
    if w>.2: m.lathe([(0,-ww*.18),(ww*.18,0),(0,ww*.18)],6,x,yy+h*.38,z,mat=GOLD)
def ledge(m,x,y,z,sx,sz,h,mat=None,teeth=0,over=.12):
    """cornice: two slabs and a row of teeth"""
    m.box(x,y,z,sx+over,h*.4,sz+over,tex=None,mat=mat); m.box(x,y+h*.4,z,sx+over*2.4,h*.6,sz+over*2.4,top=1.0,tex='frieze' if h>.16 else None,mat=mat)
    if teeth:
        w=sx/teeth
        for i in range(teeth):
            m.box(x-sx/2+(i+.5)*w,y-h*.55,z-sz/2-over*.35,w*.45,h*.55,over*.9,tex=None,mat=mat,only=(0,2,3,5))
def town(m,w,d,h,seed,n=5,mat=None):
    r=np.random.default_rng(seed)
    for i in range(n):
        for j in range(max(2,int(n*d/w))):
            a,b=(i+.5)/n-.5,(j+.5)/max(2,int(n*d/w))-.5; hh=h*(.25+1.1*r.random()**2)*(1.25-abs(a)*1.3); ww=w/n*(.62+.35*r.random()); x,z=a*w+r.normal()*.04*w,b*d
            if r.random()<.45: spire(m,x,0,z,ww*.8,hh*1.9,mat=r.choice([STONE,STONE,TEAL,RUST]) if mat is None else mat,tex='win')
            else:
                mm=r.choice([STONE,STONE,TEAL,RUST]) if mat is None else mat; m.box(x,0,z,ww,hh,ww,top=.96,tex='win',mat=mm); 
                if r.random()<.5: m.box(x,hh,z,ww*1.05,ww*.5,ww*1.05,top=.05,tex=None,mat=RUST)
                else: m.lathe([(ww*.55,0),(ww*.5,ww*.25),(ww*.28,ww*.5),(0,ww*.62)],8,x,hh,z,mat=GOLD)
def block(at,w=6,h=4.,d=5,seed=3):
    """a piece of world as large as a town: carved cube, streets on top, broken roots underneath"""
    m=Model(at,seed); m.mat=STONE; r=m.rng
    m.box(0,-h,0,w*.94,h*.72,d*.94,top=1.03,tex='panel'); m.box(0,-h*.30,0,w*1.02,h*.12,d*1.02,tex='frieze',mat=TEAL); m.box(0,-h*.18,0,w*.98,h*.10,d*.98,tex='frieze'); ledge(m,0,-h*.09,0,w,d,h*.09,mat=GOLD,teeth=16)
    for s in(-1,1):
        m.box(s*w*.47,-h*1.04,-d*.47,w*.09,h*.9,w*.09,tex='pil',mat=RUST); m.box(s*w*.2,-h,-d*.475,w*.05,h*.7,w*.05,tex=None,mat=RUST)
    for i in range(9):
        for j in range(5): a,b=(i+.5)/9-.5,(j+.5)/5-.5; k=h*(.15+.8*r.random()**1.6)*(1.1-abs(a)-abs(b)*.7); m.box(a*w*.92,-h-k,b*d*.9,w*.105,k,w*.105,tex=None,mat=DARK if r.random()<.5 else STONE,top=1.); m.box(a*w*.92,-h-k-k*.5,b*d*.9,w*.06,k*.5,w*.06,tex=None,mat=DARK)
    town(m,w*.92,d*.9,h*.55,seed,8); return m
def hang(at,w,h,seed,mat=None):
    """a tower that grows downward from the sky, tip at y=0"""
    m=Model(at,seed); m.mat=mat if mat is not None else STONE; r=m.rng; y=0; ww=w*.16; m.box(0,0,0,ww*.02,h*.10,ww*.02,top=34.,tex=None); y=h*.10
    k=0
    while y<h:
        hh=h*(.05+.045*r.random()+.02*k); g=1.12+.10*r.random(); m.box(0,y,0,ww,hh,ww,top=g,tex='auto' if k>1 else None,mat=[STONE,TEAL,RUST][k%3] if mat is None else mat); ww*=g; y+=hh; m.box(0,y,0,ww*1.16,hh*.10,ww*1.16,tex='frieze',mat=GOLD if k%2 else m.mat); y+=hh*.10; ww*=1.10
        if k>0:
            for a in range(8): q=a*math.pi/4; f=.62 if a%2 else .5; x,z=math.cos(q)*ww*f,math.sin(q)*ww*f; l=hh*(.5+.8*r.random()); m.box(x,y-hh*.06-l,z,ww*.02,l,ww*.02,top=6.,tex=None,mat=RUST if a%2 else None)
        k+=1
    return m
def beam(at,L,w,seed,n=40,mat=STONE,mat2=RUST):
    """a causeway along +z, walking side up: carved flank, parapet, posts with spires, arcade below"""
    m=Model(at,seed); r=m.rng; d=L/n; proto=[]
    for v in range(4):
        q=Model(at,seed*7+v)
        q.box(0,-.9,d/2,w,.9,d*1.001,tex=('auto','frieze'),mat=mat); q.box(0,-.98,d/2,w*1.08,.12,d*1.001,tex=(None,'plain'),mat=GOLD)
        for s in(-1,1):
            q.box(s*w*.52,0,d/2,w*.09,.42,d*1.001,tex=(None,'frieze'),mat=mat2); q.box(s*w*.52,.42,d/2,w*.14,.09,d*1.001,tex=None,mat=GOLD); q.box(s*w*.545,-1.6,d*.06,w*.13,2.2,d*.13,tex='pil',mat=mat2); spire(q,s*w*.53,.6,d*.06,w*.13,1.5+.9*(v==0),mat=mat2,n=2,tex=None)
            for i in range(4): q.box(s*w*.545,-.72,d*(.24+.2*i),w*.05,.55,d*.05,tex=None,mat=DARK)
        q.box(0,-2.7,d*.06,w*.5,1.75,d*.16,top=1.9,topz=1.4,tex=None,mat=DARK); q.box(0,-3.6,d*.06,w*.06,.95,d*.02,top=7.,topz=8,tex=None,mat=mat2); proto.append(q)
    for i in range(n): m.merge(proto[0 if i%5==0 else 1+int(r.integers(3))],T(0,0,i*d))
    return m
def walkers(at,L,seed,P=26.):
    """a procession in long coats, small as grain, for one road: +z, repeats every P so it can glide on for ever"""
    m=Model(at,seed); r=m.rng; q=Model(at,seed+1); z=0.
    while z<P-1.2:
        n=int(r.integers(1,4))
        for i in range(n):
            x=(i-(n-1)/2)*.62+r.normal()*.07; zz=z+r.random()*.4; h=.50+.10*r.random(); mt=[RUST,TEAL,BONE,RUST][int(r.integers(4))]; q.box(x,0,zz,.34,h*.78,.30,top=.42,tex=None,mat=mt,size=.3); q.box(x,h*.78,zz,.13,h*.22,.13,top=.8,tex=None,mat=GOLD if r.random()<.4 else BONE,size=.3); q.box(x,h,zz,.10,h*.34,.10,top=.05,tex=None,mat=mt,size=.3)
            if r.random()<.5: q.box(x-.24,.52,zz-.12,.13,.17,.13,tex=None,mat=EYE,size=.3); q.box(x-.24,.69,zz-.12,.17,.05,.17,tex=None,mat=DARK,size=.3)          # lanterns
            if r.random()<.22: q.box(x+.2,0,zz-.05,.035,1.25,.035,tex=None,mat=DARK,size=.3); q.box(x+.2+.17,.86,zz-.05,.34,.36,.03,tex=None,mat=[GOLD,RUST][int(r.integers(2))],size=.3)
        z+=.75+1.5*r.random()**2
    for k in range(int(L/P)+2): m.merge(q,T(0,0,(k-1)*P))
    return m
def ball(at,seed=5,R=5.):
    """a sphere with a stair that climbs its outside"""
    m=Model(at,seed); a=np.linspace(-math.pi/2,math.pi/2,25); m.mat=TEAL
    for i in range(24):
        b=[a[i]+(a[i+1]-a[i])*j/3 for j in range(4)]; m.lathe([(R*math.cos(q),R*math.sin(q)) for q in b],72,nprof=((math.cos(b[0]),math.sin(b[0])),(math.cos(b[-1]),math.sin(b[-1]))),tex='frieze' if i in(5,8,12,15,18) else None,reps=5,mat=TEAL if i%3 else STONE,size=R)
    N=330; turns=3.2
    for i in range(N):
        t=i/(N-1); q=-1.25+2.65*t; an=turns*2*math.pi*t; r=R*math.cos(q); y=R*math.sin(q); m.push(T(math.sin(an)*r,y,-math.cos(an)*r)@Ry(-math.degrees(an))); g=1. ; m.box(0,-.10,-.16,.30*g,.13,.62,tex=None,mat=GOLD if i%11 else RUST)
        if i%11==0: spire(m,0,0,-.44,.09,.62,mat=RUST,n=1,tex=None)
        m.pop()
    for s in(-1,1): m.push(Rx(0 if s>0 else 180)); spire(m,0,R*.97,0,R*.22,R*.55,mat=RUST); m.pop()
    return m
def face_plane(m,x,y,z,sx,sy,sz,rx=0,ry=0,rz=0,**k): m.push(T(x,y,z)@Ry(ry)@Rx(rx)@Rz(rz)); m.box(0,-sy/2,0,sx,sy,sz,**k); m.pop()
def head(m,style,mat):
    """origin at the top of the neck. The mask looks along -z. About 3.2 high without the crown."""
    s=style; alt=RUST if mat!=RUST else TEAL; m.push(np.eye(4),2)
    m.box(0,.15,.40,1.62,2.5,1.45,top=1.10,tex=('panel','auto'),mat=mat)                                 # skull
    m.box(0,-.30,-.30,.78,.62,.66,top=1.42,topz=1.1,tex='mason',mat=mat); m.box(0,.32,-.32,1.12,.66,.74,top=1.40,topz=1.02,tex='mason',mat=mat); m.box(0,.98,-.28,1.58,1.10,.62,top=1.10,tex='mason',mat=mat)      # chin, muzzle, face
    m.box(0,2.02,-.34,1.86,.60,.80,top=.94,tex='frieze',mat=mat); ledge(m,0,2.60,-.1,1.8,1.3,.16,mat=GOLD,teeth=11)
    alm=[(-.36,-.02),(-.24,-.13),(-.08,-.185),(.10,-.175),(.26,-.10),(.37,.04),(.24,.15),(.06,.20),(-.12,.18),(-.27,.09)]
    for e in(-1,1):
        m.box(e*.47,1.36,-.61,.80,.56,.03,tex=None,mat=DARK)                                              # socket
        m.poly([(e*(.46+x),1.62+y) for x,y in alm][::e],-.640,EYE)
        for i,(yy,ww,hh,xx) in enumerate([(.62,.40,.30,.44),(.92,.52,.30,.50),(1.22,.62,.13,.50)]): m.box(e*xx,yy,-.66+.015*i,ww,hh,.15+.03*i,top=1.12,tex=['mason','win','frieze'][i],mat=[mat,mat,GOLD][i])          # cheek in three courses
        m.box(e*.98,.10,.10,.34,2.55,1.25,top=1.05,tex=('pil','pil'),mat=alt)                              # head-cloth
        for i in range(8): m.box(e*(1.04+.022*i),-.10+i*.335,-.50+.012*i,.30,.27,.34,tex=['frieze','win','mason'][i%3],mat=[GOLD,mat,alt][i%3])
        m.box(e*1.16,1.02,-.32,.10,.95,.40,tex=None,mat=mat); m.push(T(e*1.20,.80,-.42)@Rx(-90)); m.lathe([(.10,-.05),(.20,-.05),(.20,.05),(.10,.05)],16,mat=GOLD); m.pop()          # ear and ring
        m.box(e*.27,.56,-.80,.16,.20,.14,tex=None,mat=mat)
    m.box(0,.86,-.84,.26,1.26,.32,top=.70,topz=.42,tex='pil',mat=mat); m.box(0,.78,-.90,.44,.17,.36,top=.8,tex=None,mat=mat); m.box(0,.95,-1.015,.10,1.05,.06,top=.8,tex=None,mat=GOLD)     # nose
    m.box(0,.50,-.73,.62,.075,.18,top=.86,tex=None,mat=alt); m.box(0,.455,-.71,.68,.045,.14,tex=None,mat=BLACK); m.box(0,.35,-.73,.50,.105,.18,top=1.18,tex=None,mat=alt)
    m.box(0,-1.65,-.52,.34,1.45,.32,top=1.60,tex='pil',mat=alt); m.box(0,-.24,-.52,.60,.10,.42,tex=None,mat=GOLD); m.box(0,-2.05,-.52,.05,.42,.05,top=5.,tex=None,mat=GOLD)                              # beard, a tower that hangs
    m.bone=3
    for e in(-1,1): m.box(e*.47,0,-.665,.80,.40,.07,tex=None,mat=mat); m.box(e*.47,-.03,-.69,.80,.055,.09,tex=None,mat=GOLD)
    for e,b in((-1,4),(1,5)): m.bone=b; m.box(e*.03,-.08,-.12,.86,.17,.36,tex=None,mat=GOLD); m.box(e*.03,.09,-.08,.90,.10,.30,tex=None,mat=mat)
    m.bone=6
    for e in(-1,1):
        for r,c,z in((.165,BLACK,-.645),(.145,GOLD,-.648),(.095,BLACK,-.651),(.035,EYE,-.654)): m.poly([(e*.46+r*math.cos(q)+(.035 if r<.05 else 0),1.62+r*math.sin(q)+(.045 if r<.05 else 0)) for q in np.linspace(0,2*np.pi,28,endpoint=False)],z,c)
    m.bone=2
    if s=='fan':
        m.box(0,2.75,.0,1.75,.55,1.2,top=.9,tex='frieze',mat=RUST); m.bone=7
        for i in range(13):
            a=(i-6)/6*88; m.push(T(0,2.35,.42)@Rz(-a)); L=2.0+.55*(i%2==0); m.box(0,1.45,0,.34,L,.20,top=1.55,tex='pil',mat=[TEAL,RUST][i%2]); m.box(0,1.45+L,0,.62,.12,.28,tex=None,mat=GOLD); m.box(0,1.57+L,0,.10,.55,.10,top=.05,tex=None,mat=GOLD); m.pop()
        m.push(T(0,2.35,.30)@Rx(-90)); m.lathe([(1.30,-.12),(1.52,-.12),(1.52,.12),(1.30,.12),(1.30,-.12)],56,tex=None,mat=GOLD); m.pop()
    elif s=='tower':
        y=2.75; w=1.9
        for i in range(4): h=[.7,.62,.52,.42][i]; m.box(0,y,.2,w,h,w*.8,top=.9,tex='auto',mat=[mat,RUST,TEAL,mat][i]); ledge(m,0,y+h,.2,w*.92,w*.74,.12,mat=GOLD,teeth=9); y+=h+.12; [spire(m,e*w*.42,y,-.1,.17,1.0,mat=RUST,n=2,tex=None) for e in(-1,1)]; w*=.74
        spire(m,0,y,.2,.62,2.5,mat=TEAL)
    elif s=='horns':
        m.box(0,2.75,.1,1.7,.5,1.2,top=.92,tex='frieze',mat=RUST)
        for e in(-1,1):
            x,y,a=e*.7,3.1,e*70
            for i in range(11): L=.52; m.push(T(x,y,.15)@Rz(-a)); m.box(0,0,0,.52*(1-i*.075),L*1.12,.52*(1-i*.075),top=.93,tex=None,mat=[GOLD,mat][i%2]); m.pop(); x+=math.sin(math.radians(a))*L; y+=math.cos(math.radians(a))*L; a-=e*13.5
        m.disc(0,4.5,.1,.92,'disc',mat=GOLD); m.box(0,3.25,.1,.3,.5,.3,tex=None,mat=GOLD)
    elif s=='wheel':
        m.box(0,2.75,.1,1.7,.6,1.2,top=.8,tex='frieze',mat=TEAL); spire(m,0,3.35,.1,.7,1.7,mat=RUST); m.bone=7; m.push(T(0,1.7,.75)@Rx(-90)); m.lathe([(2.35,-.1),(2.75,-.1),(2.75,.1),(2.35,.1),(2.35,-.1)],72,mat=GOLD); m.lathe([(1.7,-.06),(1.85,-.06),(1.85,.06),(1.7,.06),(1.7,-.06)],56,mat=GOLD); m.pop()
        for i in range(24): m.push(T(0,1.7,.75)@Rz(i*15)); m.box(0,1.8,0,.09,.62,.08,tex=None,mat=GOLD); m.box(0,2.7,0,.26,.5 if i%2 else .85,.12,top=.1,tex=None,mat=RUST if i%2 else GOLD); m.pop()
    m.pop()
def arm(m,k,mat,mat2,hs=1.35,LU=4.6,LF=4.4):
    """arm k hangs along -y from its own origin; hand and fingers go on along -y, palm to -z"""
    b=8+8*k; side=1 if k%2 else -1; m.push(np.eye(4),b)
    m.push(Rz(90)); m.lathe([(0,-.75),(.55,-.75),(.78,-.55),(.78,.55),(.55,.75),(0,.75)],12,mat=mat2,smooth=False); m.pop(); m.box(0,-1.5,0,1.25,1.0,1.25,top=1.1,tex='panel',mat=mat); m.box(0,-1.62,0,1.45,.2,1.45,tex=None,mat=GOLD)
    m.box(0,-LU+.45,0,.80,LU-2.0,.80,top=1.28,tex='pil',mat=mat); m.box(0,-LU*.62,0,1.12,.18,1.12,tex=None,mat=GOLD); m.box(0,-LU*.75,0,1.02,.14,1.02,tex=None,mat=GOLD)
    for e in(-1,1): m.box(e*.52,-LU+.6,0,.13,LU-2.2,.55,tex=None,mat=mat2)
    m.bone=b+1; m.push(Rz(90)); m.lathe([(0,-.62),(.5,-.62),(.62,-.45),(.62,.45),(.5,.62),(0,.62)],12,mat=mat2,smooth=False); m.pop()
    m.push(T(.63,0,0)@Ry(-90)); m.disc(0,0,0,.44,'disc',mat=GOLD,n=24,depth=.03); m.pop(); m.push(T(-.63,0,0)@Ry(90)); m.disc(0,0,0,.44,'disc',mat=GOLD,n=24,depth=.03); m.pop()
    m.box(0,-LF+.2,0,.72,LF-.6,.72,top=1.25,tex='pil',mat=mat); m.box(0,-1.5,0,1.22,.7,1.22,top=1.08,tex='panel',mat=mat2); m.box(0,-1.62,0,1.34,.14,1.34,tex=None,mat=GOLD); m.box(0,-LF+.05,0,1.0,.42,1.0,top=.9,tex='frieze',mat=mat2); m.box(0,-LF-.05,0,1.12,.12,1.12,tex=None,mat=GOLD)
    for e in(-1,1): spire(m,e*.62,-1.0,.1,.16,1.1,mat=mat2,n=1,tex=None)
    m.bone=b+2; m.push(Sc(hs)); m.box(0,-1.15,0,1.02,1.15,.42,top=.72,topz=1.2,tex=('panel',None),mat=mat); m.box(0,-1.2,0,1.10,.14,.50,tex=None,mat=GOLD); m.pop()
    def fing(x,bones,L1,L2,w):
        m.bone=bones[0]; m.box(x,-L1,0,w,L1,w*.95,top=1.06,tex='pil',mat=mat); m.box(x,-L1-.02,0,w*1.12,.09,w*1.08,tex=None,mat=GOLD); m.box(x,-L1*.5,0,w*1.08,.06,w*1.04,tex=None,mat=mat2)
        m.bone=bones[1]; m.box(x,-L2,0,w*.86,L2,w*.84,top=1.08,tex='pil',mat=mat); m.box(x,-L2-w*.18,0,w*.55,w*.18,w*.6,top=1.5,tex=None,mat=mat); m.box(x,-L2+w*.02,w*.44,w*.66,L2*.60,.05,tex=None,mat=GOLD,size=1.); m.box(x,-L2+w*.09,w*.475,w*.5,L2*.44,.03,tex=None,mat=EYE if False else GOLD,size=1.)
    s=hs; fing(0,(b+3,b+4),.62*s,.60*s,.235*s)
    for i,(x,l) in enumerate([(-.26,1.06),(-.51,1.),(-.76,.82)]): fing(x*s*side*-1 if False else x*s,(b+5,b+6),.62*s*l,.58*s*l,.225*s)
    m.bone=b+7; m.box(0,-.62*s,0,.27*s,.62*s,.25*s,top=1.1,tex='pil',mat=mat); m.box(0,-1.12*s,0,.22*s,.5*s,.21*s,top=1.1,tex=None,mat=mat); m.box(0,-.64*s,0,.29*s,.07,.27*s,tex=None,mat=GOLD); m.box(0,-1.08*s,.10*s,.15*s,.3*s,.03,tex=None,mat=GOLD)
    m.pop()
def robe(m,mat,mat2,seated=False):
    m.push(np.eye(4),0); r=m.rng; y=0.; w=2.7
    for i in range(7):
        h=[.9,1.5,2.0,1.3,2.8,2.0,4.][i]; g=1.20 if i else 1.12; w2=w*g; y-=h; M=[mat,mat2,mat,STONE,mat2,mat,mat][i]
        m.box(0,y,0,w2,h,w2*.72,top=w/w2,tex='auto',mat=M); ledge(m,0,y+h-.18,0,w*1.02,w*.76,.2,mat=GOLD,teeth=13+3*i)
        nb=3+i//2
        for j in range(nb+1):
            x=(j/nb-.5)*w*.98; m.box(x,y,-w2*.36-.1,.26+.03*i,h*.96,.5,top=.8,topz=.5,tex='pil' if i>1 else None,mat=[mat2,mat][i%2]); 
            if i>0: spire(m,x,y+h*.86,-w*.36-.22,.2+.02*i,1.0+.15*i,mat=RUST,n=2,tex=None)
        if i in(1,2,4,5): m.box(0,y+h*.04,-w2*.36-.28,w*.30,h*.86,.55,top=.92,tex='panel',mat=GOLD); m.box(0,y+h*.9,-w2*.36-.28,w*.36,.16,.68,tex=None,mat=mat)
        w=w2*1.02
    m.pop()
def torso(m,mat,mat2,arms):
    m.push(np.eye(4),1)
    m.box(0,-.25,0,2.9,.55,2.1,tex='frieze',mat=GOLD); m.disc(0,.05,-1.18,.62,'disc',mat=GOLD)                 # belt
    m.box(0,.3,0,2.3,1.15,1.6,top=1.18,tex='auto',mat=mat); m.box(0,1.45,0,2.95,.22,2.0,tex=None,mat=GOLD); m.box(0,1.67,0,3.1,1.5,2.0,top=1.22,tex=('panel','auto'),mat=mat2); m.box(0,3.17,0,4.1,.24,2.35,tex='frieze',mat=GOLD); m.box(0,3.41,0,4.3,1.0,2.2,top=1.12,tex='frieze',mat=mat)
    for e in(-1,1):
        for i in range(4): m.box(e*(.62+.36*i),1.62-.05*i,-1.08-.02*i,.20,1.62+.05*i,.36,top=1.1,tex=None,mat=[mat,GOLD][i%2])
        m.box(e*1.65,.35,-.55,.5,2.9,.8,top=1.5,tex='pil',mat=mat2)
    m.disc(0,2.75,-1.45,1.02,'disc',mat=GOLD); m.box(0,1.62,-1.24,.7,.5,.4,tex='panel',mat=GOLD)
    ledge(m,0,4.41,0,4.7,2.4,.26,mat=GOLD,teeth=19)
    for e in(-1,1):                                                                                                   # shoulders: gates with a town on top
        m.box(e*3.05,3.05,0,2.0,1.35,2.2,top=1.08,tex='panel',mat=mat2); ledge(m,e*3.05,4.4,0,2.1,2.3,.24,mat=GOLD,teeth=9); m.push(T(e*3.1,4.64,0)); town(m,2.1,2.0,.95,int(m.rng.integers(999)),4); m.pop()
        for i in range(3): m.box(e*(2.3+.75*i),2.45,-1.05,.18,.62,.2,top=2.2,tex=None,mat=mat)
    for e in(-1,1):                                                                                                   # streets on the collar bones, and stairs down to them
        m.push(T(e*1.42,4.66,.08)); town(m,1.15,2.15,.42,int(m.rng.integers(999)),4); m.pop()
        for i in range(6): m.box(e*(.98+.09*i),4.64,-.95,.10,.34-.055*i,.42,tex=None,mat=STONE)
    m.box(0,4.6,.05,1.7,.5,1.5,top=.8,tex='frieze',mat=mat); m.lathe([(.72,0),(.62,.25),(.62,.55),(.75,.72)],14,0,5.0,.05,tex='win',reps=2,mat=mat2)
    if len(arms)>2: m.box(0,.9,.3,4.6,.7,1.4,top=1.05,tex='frieze',mat=mat)
    m.pop()
def god(at,style='fan',seed=1,mat=TEAL,mat2=RUST,arms=2):
    m=Model(at,seed); robe(m,mat,mat2); torso(m,mat,mat2,range(arms)); head(m,style,mat)
    for k in range(arms): arm(m,k,mat if k<2 else mat2,mat2 if k<2 else mat)
    return m
# ---------- posing ----------
SH=[(-3.15,3.75,0.),(3.15,3.75,0.),(-2.6,1.6,.4),(2.6,1.6,.4),(-2.9,2.6,.7),(2.9,2.6,.7)]
def aim(p,d,zhint):
    """matrix at p whose -y runs along d and whose -z leans to zhint"""
    y=-np.asarray(d,float); y/=np.linalg.norm(y); z=-np.asarray(zhint,float); x=np.cross(y,z); x/=max(np.linalg.norm(x),1e-6); z=np.cross(x,y); m=np.eye(4); m[:3,0],m[:3,1],m[:3,2],m[:3,3]=x,y,z,p; return m
def pose(root,chest=np.eye(4),headM=np.eye(4),lid=0.,brow=(0.,0.),browup=0.,look=(0.,0.),wheel=0.,arms=(),LU=4.6,LF=4.4,hs=1.35):
    """root: world matrix (with scale). chest, headM: local. arms: list of dict(to=(x,y,z) in ROOT space for the wrist, pole=dir, hand=3x3 or dir, curl=, index=, thumb=)"""
    B=np.tile(np.eye(4),(48,1,1)); B[0]=root; C=root@chest; B[1]=C; H=C@T(0,5.72,0)@headM; B[2]=H; B[3]=H@T(0,1.83-.36*lid,0); B[4]=H@T(-.46,1.98+browup,-.62)@Rz(brow[0]); B[5]=H@T(.46,1.98+browup,-.62)@Rz(brow[1]); B[6]=H@T(look[0],look[1],0); B[7]=H@T(0,1.7,0)@Rz(wheel)@T(0,-1.7,0) if wheel else H
    inv=np.linalg.inv(root); CL=chest
    for k,a in enumerate(arms):
        s=(CL@np.array([*SH[k],1.]))[:3]; w=np.asarray(a['to'],float)
        if a.get('space')=='world': w=(inv@np.array([*w,1.]))[:3]
        d=w-s; D=np.linalg.norm(d); D2=min(D,(LU+LF)*.995); d=d/max(D,1e-6); w=s+d*D2; pole=np.asarray(a.get('pole',(0,-1,.3)),float); pole=pole-d*(pole@d); pole/=max(np.linalg.norm(pole),1e-6); x=(LU*LU-LF*LF+D2*D2)/(2*D2); hh=math.sqrt(max(LU*LU-x*x,0)); e=s+d*x+pole*hh; zz=np.cross(d,pole)
        b=8+8*k; fz=a.get('front',(0,0,-1)); B[b]=root@aim(s,e-s,fz); B[b+1]=root@aim(e,w-e,fz); h=aim(w,a.get('hand',w-e),a.get('palm',fz)); B[b+2]=root@h
        hd=root@h; c1,c2=a.get('curl',(18,24)); i1,i2=a.get('index',(c1,c2)); m1=-1 if k%2==0 else 1
        B[b+3]=hd@T(.36*hs*1.,-1.15*hs,0)@Rx(-i1); B[b+4]=B[b+3]@T(0,-.62*hs,0)@Rx(-i2)
        B[b+5]=hd@T(.36*hs,-1.15*hs,0)@Rx(-c1); B[b+6]=B[b+5]@T(0,-.62*hs,0)@Rx(-c2); th=a.get('thumb',(35,10)); B[b+7]=hd@T(.50*hs,-.45*hs,-.05)@Rz(th[0])@Rx(-th[1])
    return B
