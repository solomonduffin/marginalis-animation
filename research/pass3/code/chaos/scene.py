"""rough proof stills for the chaos: 0.5 the valley swallowed | 1.5 the burst | 2.5 the threshing yard"""
import sys,os,math; sys.path.insert(0,'scenes/t_villagers'); sys.path.insert(0,'scenes/s10')
from kit import *
from kit.tear import *
import numpy as np, skia
import moves as vm
DUR=4.; O='out/check/chaos/a_'; CA='assets/cut/cast/'; S25='assets/cut/s25/'; S10='assets/cut/s10/'; P2='assets/plates/s02/'
DEM='laundry sewer worrier sulker whome stocking giant sitter hellmouth neck snail_knight wolf boar rabbit_spear cock'.split()
VIL='vil_green vil_redlady vil_yellow vil_orange vil_redhood vil_pilgrim vil_bluelady vil_rosegown vil_pointer vil_overseer'.split()
FLY=['d1','d3','d4','d5','d9','d10']
def setup(S):
    S.D={n:Puppet(S,CA+n) for n in DEM}; S.V={n:Puppet(S,CA+n) for n in VIL}; S.fool=Puppet(S,'assets/cut/fool/motley'); S.mar=Puppet(S,'assets/cut/fool/marotte')
def R(*a): return rnd(*a)
def dark(x,y,w,k=.6): return [(x,y)],[(w,w*.2)],(.03,.01,.03,k)
WARM=dict(edge=.9)
def fly(S,i,x,y,h,rot=0,fl=False,**k): S.sprite(S25+FLY[i%6]+'.png',x,y,h=h,rot=rot,flip=fl,edge=.9,**k)
def dem(S,n,x,y,h,t,rot=0,fl=False,face=None,pose=None,**k): S.D[n].draw(x,y,h,t=t,rot=rot,flip=fl,face=face,pose=pose or {},seed=int(abs(x))%97,**{**dict(shadow=.45,shadow_off=(10,14)),**k})
def vil(S,n,x,y,h,t,fl=False,rot=0,run=True,face='scared',up=False,**k):
    P=S.V[n]; q=vm.VWALK(P,t,h,rate=2.5,ph=x*.013,amp=1.5) if run else {}
    if up: q.update(P.rig.get('up',{}))
    P.draw(x,y,h,t=t,rot=rot,flip=fl,pose=q,face=face,seed=int(abs(x))%89,**{**dict(shadow=.45,shadow_off=(8,10)),**k})
def fire(S,x,y,w,k=1.,rot=0,fl=False,z=0): S.sprite(O+'fire.png',x,y,w=w,rot=rot,flip=fl,opacity=k,blend='screen',z=z)
def fire2(S,x,y,r,t,k=1.):
    """engraved tongues in red, as in the hellmouth of s10"""
    import hell
    with S.group(keep=True) as F: flames(S,x,y,r,t,1.,0.,1.,22)
    with S.group(opacity=k): S.shader(hell.RED,dict(g=F['tex']))
def smoke(S,i,x,y,w,k=.9,**q): S.sprite(S10+f'smoke{i%5}.png',x,y,w=w,opacity=k,**q)
def him(S,x,y,h,t,pose,face='shock',fl=True,rot=0,**k): S.fool.draw(x,y,h,t=t,pose=add(dangle(t,1.6),pose),face=face,show=('crown','openL','openR','robe'),sleeves='front',flip=fl,rot=rot,seed=3,**{**dict(shadow=.5),**k})
# ------------------------------------------------------------- 1
def current(u): 
    """the river of devils: out of the hole, over the head of the valley, round, down to the lens. u 0..1 -> x,y,size"""
    P=np.array([(-250,-300,.10),(40,-430,.16),(420,-420,.24),(730,-250,.36),(760,20,.52),(480,190,.72),(120,300,1.),(-420,400,1.35),(-1000,430,1.7)],float); s=u*(len(P)-1); i=min(int(s),len(P)-2); f=s-i; a,b=P[i],P[i+1]; p0,p3=P[max(0,i-1)],P[min(len(P)-1,i+2)]
    return .5*((2*a)+(-p0+b)*f+(2*p0-5*a+4*b-p3)*f*f+(-p0+3*a-3*b+p3)*f**3)
def valley(S,t):
    S.camera(0,0,0,1.,-4.5)
    S.sprite(O+'bosch.png',210,-70,w=2700,contrast=1.05,sat=1.1)
    fire(S,-760,-190,760,.6); fire(S,900,-330,800,.5)
    T=tear(S,-330,-270,215,t,grow=.35)
    for i in range(150):
        x,y,k=current(.004+.985*(i/150.)**1.25); j=24+150*k; X,Y=x+(R('a',i)-.5)*2*j*1.15,y+(R('b',i)-.5)*j*1.15; b=.40+.60*min(1,k*2.2)
        if k<.62: fly(S,i,X,Y,190*k+16,rot=R('c',i)*360 if k<.22 else -40+80*R('c',i),fl=R('d',i)<.5,tint=(b,b*.9,b*.95),shadow=.3)
    g=dict(tint=(.86,.62,.50),sat=.95,shadow=.65,shadow_off=(-6,22),shadow_blur=24)
    # the good valley of the opening, torn in two, goes down
    S.sprite(O+'slabR.png',330,300,w=690,rot=17,**g); S.sprite(O+'slabL.png',-520,335,w=900,rot=-13,**g)
    fire(S,-560,-20,620,.9,rot=-13); fire(S,250,10,560,.9,rot=17); fire(S,-90,430,420,.7); fire(S,-800,30,460,1.,rot=-10); fire(S,440,60,420,1.,rot=12); smoke(S,0,-860,-120,330,.8,rot=14); smoke(S,2,520,-60,240,.75,rot=30)
    S.sprite(S10+'tower_back.png',-330,-150,w=230,rot=5,anchor=(.5,0)); him(S,-332,-78,250,t,dict(armL=62,foreLo=60,armR=-88,foreRo=-50,torso=-6,head=8),shadow=.35); S.sprite(S10+'tower_front.png',-330,-150,w=230,rot=5,anchor=(.5,0),shadow=.5,crop=(0,0,1,.62))
    S.sprite(O+'tower.png',905,640,h=1080,rot=7,anchor=(.5,1),tint=(1.0,.80,.68),shadow=.6,shadow_off=(-14,10))
    # they run to the left over the broken land, the devils after them
    for i,(n,x,y,h) in enumerate([('vil_redlady',150,452,185),('vil_pointer',62,436,190),('vil_yellow',-120,470,215),('vil_green',-262,492,225),('vil_orange',-420,508,235),('vil_bluelady',-585,520,240)]): vil(S,n,x,y,h,t+i*.21,fl=True,up=i%2==0)
    for i,(d,x,y,h,ro) in enumerate([(4,262,372,230,-10),(5,390,410,270,-8),(0,520,380,300,-16),(2,640,455,340,-9),(1,770,420,380,-14),(4,560,560,330,-10)]): fly(S,d,x,y,h,rot=ro,fl=True,shadow=.45)
    dem(S,'worrier',-20,190,250,t,rot=20,face='happy',pose=dict(wingL=16,wingR=-10)); vil(S,'vil_rosegown',0,335,180,t,rot=-24,run=False,face='shock',up=True)
    S.sprite(S10+'lens_us.png',-900,500,h=760,rot=14,tint=(.50,.32,.30),shadow=.6); S.sprite(S25+'d5.png',930,560,h=900,rot=-14,flip=True,tint=(.34,.20,.20),shadow=.6)
    smoke(S,2,860,640,620,.95); smoke(S,1,420,650,560,.95); smoke(S,3,-380,720,520,.95); smoke(S,1,-60,730,420,.95)
    emb(S,t,260); S.post.update(vig=.5,vcol=(.14,.05,.06),bloom=.6,paper=.35,sat=1.08,contrast=1.08,expo=1.10)
def emb(S,t,n): 
    xy=np.array([[R('ex',i)*2000-1000,R('ey',i)*1100-550] for i in range(n)]); sz=np.array([3+9*R('es',i)**3 for i in range(n)]); S.points(xy,sz,(1.9,.75,.2,.9),blend='add')
# ------------------------------------------------------------- 2
def burst(S,t):
    S.camera(0,0,0,1.,5.); S.sprite('assets/plates/s10/sky2.jpg',0,0,w=2700,bright=.7)
    T=tear(S,40,-40,470,t,grow=1.,white=.05)
    # rings of bodies that fly at us, larger and larger, each ring in the gaps of the last
    for ring,(rad,h,n,b) in enumerate([(120,46,20,.30),(205,90,24,.48),(320,150,24,.72),(470,235,20,.92),(690,350,13,1.)]):
        for i in range(n):
            a=(i+.5*(ring%2)+.35*R('r',ring,i))/n*2*math.pi; q=rad*(1+.22*(R('q',ring,i)-.5)); x,y=40+q*1.25*math.cos(a),-40+q*.92*math.sin(a)
            if ring>=1 and abs(x+60)<215 and -260<y<330: continue
            ro=math.degrees(a)+90+40*(R('t',ring,i)-.5); k=dict(tint=(b,b*.88,b*1.02),shadow=.45); w=int(R('w',ring,i)*10)
            if ring<4 or w<3: fly(S,int(R('f',ring,i)*6),x,y,h*1.15,rot=ro,fl=w%2==0,**k)
            else: n_=[n for n in DEM if n!='hellmouth'][i%14]; dem(S,n_,x+h*.5*math.sin(-math.radians(ro))*1.,y+h*.5*math.cos(math.radians(ro)),h*1.05,t,rot=ro,fl=w%2==0,**k)
    dem(S,'hellmouth',640,520,720,t,rot=-24,face='angry',pose=dict(head=6),shadow=.5)
    S.sprite(S10+'lens_us_grin.png',-690,-260,h=760,rot=-20,shadow=.6,edge=.9); S.sprite(S25+'d1.png',760,-300,h=900,rot=52,flip=True,shadow=.6,edge=.9)
    dem(S,'sewer',-880,620,800,t,rot=34,face='happy',shadow=.6)
    # the broken tower lifts and tips; he hangs on to it, against the white heart of the hole
    S.sprite(S10+'tower_back.png',-70,150,w=520,rot=-14,anchor=(.5,0)); him(S,-40,300,560,t,dict(armL=78,foreLo=44,armR=-100,foreRo=-34,torso=-10,head=12),rot=-13,shadow=.55); S.sprite(S10+'tower_front.png',-70,150,w=520,rot=-14,anchor=(.5,0),shadow=.6)
    smoke(S,1,330,640,560,.9); S.sprite(S25+'d4.png',260,650,h=700,rot=-20,tint=(.34,.24,.34),shadow=.6)
    S.post.update(vig=.5,bloom=.7,paper=.3,sat=1.06,contrast=1.06,ca=3.)
# ------------------------------------------------------------- 3
def yard(S,t):
    S.camera(0,-10,0,1.05,3.); W=1920; C='assets/cut/s23/men/'
    S.sprite('assets/plates/s23/back.png',0,-30,w=W); S.sprite('assets/plates/s23/mid.png',0,-30,w=W)
    with S.group(blend='mul'): S.shader('vec4 image(vec2 p){ float u=smoothstep(-.2,.75,p.y); return vec4(mix(vec3(.92,.66,.52),vec3(.40,.13,.09),u),1.);}')
    fire(S,-560,-330,980,1.); fire(S,130,-350,900,1.,fl=True); fire(S,700,-350,860,1.); fire(S,360,-230,520,1.)
    for i,(k,x,y,w,r_) in enumerate([(0,-520,-500,520,25),(2,-120,-470,420,10),(4,420,-520,560,40),(2,850,-430,420,-10)]): smoke(S,k,x,y,w,.85,rot=r_)
    for i in range(46): x=-900+1800*R('fx',i); y=-470+250*R('fy',i); fly(S,i,x,y,60+90*R('fh',i),rot=-40+80*R('fr',i),fl=R('ff',i)<.5,shadow=.3,tint=(.62,.42,.40))
    S.points([(0,250)],[(1500,560)],(.05,.015,.02,.9))
    S.sprite(O+'head.png',10,60,h=700,rot=-4,tint=(1.16,.88,.74),shadow=.7,shadow_off=(0,26))
    for i in range(44):
        a=math.pi*(-.06+1.12*i/43); d=1+.12*R('sb',i); S.sprite(P2+f'curl{i%3}.png',10+math.cos(a)*430*d,300+math.sin(a)*125*d,h=80+60*R('sd',i),rot=R('se',i)*360,tint=(1.,.72,.55),shadow=.45)
    S.sprite(C+'red_high2.png',-430,300,h=560,shadow=.5,shadow_off=(10,16),tint=(1.05,.88,.80)); S.sprite(C+'blue_high2.png',440,290,h=600,flip=True,shadow=.5,shadow_off=(10,16),tint=(1.05,.90,.84))
    for i,(d,x,y,h,ro,f) in enumerate([(0,-700,-150,300,24,False),(3,-330,-250,230,-30,True),(4,330,-270,260,18,True),(2,640,-190,330,-12,True)]): fly(S,d,x,y,h,rot=ro,fl=f,shadow=.45)
    dem(S,'worrier',740,150,430,t,rot=14,face='happy',pose=dict(wingL=18,wingR=-10)); vil(S,'vil_bluelady',760,410,300,t,rot=-18,run=False,up=True,face='shock')
    dem(S,'stocking',-800,520,600,t,face='effort',rot=7,fl=True); S.sprite('assets/cut/s23/pigC.png',-170,455,h=150,rot=-14,flip=True,shadow=.5); S.sprite('assets/cut/s23/pigD.png',190,480,h=150,rot=10,shadow=.5)
    S.sprite(S25+'d3.png',905,600,h=1050,rot=-14,flip=True,tint=(.34,.20,.20),shadow=.6); smoke(S,3,-640,700,560,.95)
    emb(S,t,220); S.post.update(vig=.5,vcol=(.14,.05,.06),bloom=.55,paper=.35,contrast=1.06,expo=1.12)
def draw(S,t): (valley,burst,yard,yard)[int(t)](S,t)
