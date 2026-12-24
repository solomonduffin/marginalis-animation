"""His left arm and hand for the last flower, drawn new (24 Dec, 06:00; replaces bake_arm.py): the pen and brush of scenes/t_arm/build_fist.py, cloth from his own tunic at the size the tunic is shown.
hb0..4.png  behind the stem: wrist, palm and every finger that is already open.   hf0..3.png  in front of the stem: the closed fingers and the thumb.
0 all closed, 1 little finger open, 2 ring finger, 3 middle finger, 4 index and thumb: empty. Frame 860 x 860, two pixels for one on the screen; the stem runs through (340,360), upright; the wrist turns at (628,662).
sl_fore.png  forearm, elbow at (165,150), wrist 370 further down (at 1.5 px).  sl_up.png  upper arm, shoulder at (165,150), elbow 400 further down."""
import ast,sys; sys.path[:0]=['scenes/s07','scenes/s06','.']; from lib import *
src_=open('scenes/s07/bake_r1.py',encoding='utf-8').read(); keep=[n for n in ast.parse(src_).body if (isinstance(n,ast.FunctionDef) and n.name in('av','grade','curve','fill','grain','pen')) or (isinstance(n,ast.Assign) and n.lineno<12)]
exec(compile(ast.Module(keep,[]),'r1','exec'))
O='assets/cut/s06/'; w=h=860
SK=np.array([.905,.700,.520],np.float32); INK=np.array([.27,.16,.11],np.float32); EDGE=np.array([.80,.68,.50],np.float32); gr=grain(h,w,2.0,2)
class Lay:
    def __init__(s): s.c=SK*np.ones((h,w,3),np.float32); s.a=np.zeros((h,w),np.float32)
    def lay(s,L,seed,pink=None,shade=None,th=9.,cast=.5):
        m=fill(h,w,L); f=SK*np.ones((h,w,3),np.float32)
        for q in (shade or []): over(f,SK*np.array([.74,.60,.54],np.float32),blur(fill(h,w,q),9)*.62)
        for q in (pink or []): over(f,np.array([.90,.47,.34],np.float32),blur(fill(h,w,q),10)*.52)
        sh=np.roll(np.roll(m,8,0),-5,1)*(1-m)*s.a; over(s.c,INK*1.6,blur(sh,2.5)*cast); s.c=s.c*(1-m[...,None])+f*m[...,None]; s.a=np.maximum(s.a,m); z=np.zeros((h,w),np.float32); pen(z,L,th,seed,True); z*=ss(0,2,blur(s.a,1)); over(s.c,INK,blur(z,.8)*.92)
    def ink(s,L,th,seed,k=.9): z=np.zeros((h,w),np.float32); pen(z,L,th,seed); over(s.c,INK,blur(z,.8)*s.a*k)
    def hatch(s,x,y,dx,dy,n,l,a,seed):
        r=np.random.RandomState(seed); c_,s_=math.cos(math.radians(a)),math.sin(math.radians(a))
        for i in range(n): X,Y=x+dx*i+r.uniform(-2,2),y+dy*i+r.uniform(-2,2); q=l*r.uniform(.7,1.1); s.ink([(X-c_*q/2,Y-s_*q/2),(X+r.uniform(-1.5,1.5),Y+1.5),(X+c_*q/2,Y+s_*q/2)],3.2,seed+i,.42)
    def out(s,n):
        d=cv2.distanceTransform((s.a>.5).astype(np.uint8),cv2.DIST_L2,5); c=s.c.copy(); over(c,EDGE,(1-ss(1.5,4,d))*.9); wr(O+n,np.clip(c*(1+(gr-1)*.42),0,1),blur(s.a,.9))
def finger(x0,y0,x1,y1,r0,r1,bow=0.):
    """outline of an open finger from root to tip, with two joints"""
    d=np.array([x1-x0,y1-y0],np.float32); l=np.hypot(*d); d/=l; n=np.array([-d[1],d[0]]); u=np.array([0,.18,.38,.52,.72,.88,.97]); r=np.interp(u,[0,1],[r0,r1])*np.array([1.,.96,1.06,.95,1.03,.95,.66]); c=np.array([x0,y0])+d*(u*l)[:,None]+n*(bow*np.sin(u*np.pi))[:,None]
    return [tuple(q) for q in c+n*r[:,None]]+[(x1,y1)]+[tuple(q) for q in (c-n*r[:,None])[::-1]],c,d,n,r
# index, middle, ring, little: open (root, tip, thickness) and closed (knuckle at the left, tip at the right)
OP=[((300,262),(66,96),36,25,-8),((268,322),(-0+14,232),37,26,-6),((268,392),(22,378),35,25,4),((290,452),(78,508),31,21,8)]
CL=[(212,252,452,268,35),(196,322,462,334,36),(204,392,450,398,35),(228,456,424,456,30)]
PALM=[(262,262),(300,226),(372,206),(452,214),(520,262),(566,350),(628,452),(716,566),(760,628),(690,712),(566,760),(520,690),(468,600),(398,530),(318,504),(262,486),(240,420),(236,330)]
def closed(L,i):
    x0,y0,x1,y1,r=CL[i]; q=[(x0+14,y0-r*.80),(x0+66,y0-r*1.02),((x0+x1)/2+20,(y0+y1)/2-r*.99),(x1-38,y1-r*1.02),(x1-6,y1-r*.70),(x1+8,y1+r*.06),(x1-8,y1+r*.74),(x1-44,y1+r),((x0+x1)/2,(y0+y1)/2+r*.95),(x0+52,y0+r*.98),(x0+8,y0+r*.70),(x0-8,y0)]
    L.lay(q,i+3,pink=[[(x0-4,y0-r*.6),(x0+44,y0-r*.7),(x0+44,y0+r*.6),(x0-2,y0+r*.6)],[(x1-52,y1-r*.2),(x1,y1-r*.5),(x1,y1+r*.7),(x1-52,y1+r*.7)]],shade=[[(x0+30,y0+r*.35),(x1-30,y1+r*.45),(x1-30,y1+r),(x0+30,y0+r)]])
    L.ink([(x1-10,y1-r*.42),(x1-44,y1-r*.44),(x1-52,y1-r*.04),(x1-44,y1+r*.30),(x1-10,y1+r*.32)],5.5,i+20); jx=(x0+x1)/2-6; L.ink([(jx,y0-r*.60),(jx+7,y0-r*.15),(jx+2,y0+r*.28)],5,i+30,.8); L.ink([(x0+38,y0-r*.55),(x0+30,y0-r*.1),(x0+37,y0+r*.35)],5,i+40,.8)
def back(k):
    """k: how many fingers are open, counted from the little one; 4 is all and the thumb"""
    L=Lay()
    for j in (0,1,2,3):
        if 3-j<k:
            (x0,y0),(x1,y1),r0,r1,b=OP[j]; q,c,d,n,r=finger(x0,y0,x1,y1,r0,r1,b); e=np.array([x1,y1]); L.lay(q,j+50,pink=[[tuple(e-d*4+n*r1*.6),tuple(e-d*4-n*r1*.6),tuple(e-d*46-n*r1*.7),tuple(e-d*46+n*r1*.7)]],shade=[[tuple(c[1]-n*r0*.35*np.sign(n[1]) if 0 else c[1]+n*r0*.4*np.sign(n[1])),tuple(c[5]+n*r1*.4*np.sign(n[1])),tuple(c[5]+n*r1*1.0*np.sign(n[1])),tuple(c[1]+n*r0*1.0*np.sign(n[1]))]])
            for m in(2,4): L.ink([tuple(c[m]+n*r[m]*.62),tuple(c[m]+d*5),tuple(c[m]-n*r[m]*.62)],4.5,j*7+m+60,.75)
    if k==4:      # the thumb stands off
        L.lay([(470,296),(438,236),(404,160),(384,92),(392,48),(420,34),(450,54),(470,112),(506,180),(552,262),(560,330)],70,pink=[[(390,50),(446,50),(456,96),(396,96)]],shade=[[(500,180),(552,262),(530,320),(480,220)]]); L.ink([(404,132),(430,138),(456,124)],4.5,71,.75)
    L.lay(PALM,1,shade=[[(300,470),(420,512),(520,640),(600,740),(540,740),(440,600),(330,510)],[(640,470),(740,600),(720,640),(620,520)]],pink=[[(262,320),(284,300),(290,440),(268,440)]],cast=.35)
    # the lines of the palm, the ball of the thumb, the wrist
    L.ink([(452,232),(420,300),(424,380),(470,470),(520,530)],6,80,.8); L.ink([(270,356),(330,372),(392,360)],5,81,.7); L.ink([(280,430),(340,436),(404,410)],5,82,.65); L.ink([(576,690),(620,652),(676,600)],5,83,.6); L.hatch(560,600,14,-8,7,46,58,84); L.hatch(420,520,16,16,8,40,-38,95); L.hatch(520,300,12,20,7,34,-20,105)
    L.out(f'hb{k}.png')
def front(k):
    L=Lay()
    for j in(3,2,1,0):
        if 3-j>=k: closed(L,j)
    # the thumb lies over the index finger and presses the stem
    T=[(520,330),(470,300),(418,262),(352,238),(286,226),(262,204),(268,176),(300,164),(364,166),(436,180),(500,206),(530,250),(548,312),(538,372)]
    z=Lay(); z.lay(T,12,pink=[[(268,178),(318,172),(318,222),(272,214)],[(400,190),(440,196),(430,240),(392,232)]],shade=[[(330,222),(420,250),(510,320),(480,330),(410,276),(330,240)]]); z.ink([(272,180),(302,176),(316,188),(306,206),(276,206)],5.5,61); z.ink([(402,192),(410,212),(402,236)],5,62,.8); z.hatch(500,232,10,14,6,30,-30,120)
    root=ss(0,60,(xx-300)*0+np.hypot(xx-556,yy-352)); z.a*=root      # its root melts into the ball of the thumb behind it
    m=z.a; sh=np.roll(np.roll(m,9,0),-5,1)*(1-m)*L.a; over(L.c,INK*1.6,blur(sh,3)*.5); L.c=L.c*(1-m[...,None])+z.c*m[...,None]; L.a=np.maximum(L.a,m); L.out(f'hf{k}.png')
yy,xx=np.mgrid[:h,:w].astype(np.float32)
for k in range(5): back(k)
for k in range(4): front(k)
# ---- the sleeves: the blue of his tunic, as large as on the tunic beside it
t=rgba('assets/cut/fool/motley/torso.png'); Q=1.5; k=1.374*Q
def sleeve(n,W,Hh,shape,seed,crop_,folds,cuff=None,pin=None):
    x0,y0,x1,y1=crop_; c=t[y0:y1,x0:x1,:3]; c=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); c=np.concatenate([c,c[::-1]],0); c=np.concatenate([c,c[:,::-1]],1)[:Hh,:W].copy(); a=fill(Hh,W,shape); y,x=np.mgrid[:Hh,:W].astype(np.float32)
    inn=fill(Hh,W,[(W/2+(p-W/2)*.62-10,q) for p,q in shape]); over(c,np.array([.035,.12,.22],np.float32),np.clip(blur(a,2)-blur(inn,26),0,1)*.55)
    for i,q in enumerate(folds): z=np.zeros((Hh,W),np.float32); pen(z,q,6,seed+i); over(c,np.array([.03,.09,.17],np.float32),blur(z,.8)*.75); z=np.zeros((Hh,W),np.float32); pen(z,[(u+7,v+3) for u,v in q],9,seed+i+40); over(c,np.array([.05,.20,.32],np.float32),blur(z,3)*.45)
    if cuff:
        yc,x_0,x_1,hh=cuff; X=(x-x_0)/(x_1-x_0); arc=yc+16*np.sin(np.clip(X,0,1)*np.pi); m=ss(0,2,y-arc)*ss(0,2,arc+hh-y)*(X>-.02)*(X<1.02); g=crop_gold(Hh,W); g=g*(1.18-.62*np.abs(X-.42)[...,None]); a=np.maximum(a*(y<arc+4),m); c=c*(1-m[...,None])+g*m[...,None]
        for off,wd in((0,6),(hh,6),(9,3),(hh-9,3)): over(c,np.array([.20,.11,.05],np.float32),(1-ss(wd*.35,wd*.6+.6,np.abs(y-arc-off)))*(X>-.02)*(X<1.02)*.9)
        for i in range(9):      # a row of plain round studs
            u=(i+.5)/9; px=x_0+(x_1-x_0)*(.5-.5*math.cos(u*np.pi)); py=yc+16*math.sin((px-x_0)/(x_1-x_0)*np.pi)+hh/2; rr=8.5*max(.45,math.sin(u*np.pi)**.5); d=np.hypot((x-px)/max(.5,math.sin(u*np.pi)**.5),y-py); over(c,np.array([.22,.12,.05],np.float32),(1-ss(9,11,d))*.85); over(c,np.array([.93,.74,.36],np.float32),1-ss(6,8,d)); over(c,np.array([1.,.95,.75],np.float32),(1-ss(1,3.5,np.hypot(x-px+2,y-py+2.5)))*.9)
    z=np.zeros((Hh,W),np.float32); e=cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5); nb=1+.5*(fbm(Hh,W,40,seed)-.5); over(c,np.array([.70,.60,.44],np.float32),(1-ss(2.5,4.5,e))*.85); over(c,np.array([.05,.09,.14],np.float32),ss(2.5,4.5,e)*(1-ss(7*1.,10,e*nb))*.85)
    if pin:
        px,py=pin; s=rgba('assets/cut/fool/motley/armL.png'); R=25; s=s[82-R:82+R,265-R:265+R]; s=cv2.resize(s,None,fx=2.3,fy=2.3,interpolation=cv2.INTER_CUBIC); q=s.shape[0]; gg=np.hypot(*(np.mgrid[:q,:q]-q/2+.5)); mm=(1-ss(q/2-4,q/2-1.5,gg)); d=np.hypot(x-px-3,y-py-6); over(c,np.array([.03,.07,.12],np.float32),(1-ss(q/2-4,q/2+12,d))*.6); sl=(slice(int(py-q/2),int(py-q/2)+q),slice(int(px-q/2),int(px-q/2)+q)); c[sl]=c[sl]*(1-mm[...,None])+s[...,:3]*mm[...,None]
    wr(O+n,np.clip(c,0,1),blur(a,1.))
def crop_gold(Hh,W): g=src('../../assets/cut/s06/port0.png')[62:110,440:480]; g=np.concatenate([g,g[:,::-1]],1); g=np.concatenate([g,g[::-1]],0); g=np.tile(cv2.resize(g,None,fx=2.5,fy=2.5,interpolation=cv2.INTER_CUBIC),(8,4,1)); return g[:Hh,:W]*np.array([1.05,.93,.72],np.float32)
X=165; Y=150
sleeve('sl_fore.png',330,740,[(X-6,Y-122),(X+66,Y-102),(X+116,Y-36),(X+118,Y+50),(X+112,Y+200),(X+98,Y+360),(X+86,Y+500),(X+80,Y+560),(X-80,Y+560),(X-86,Y+480),(X-104,Y+320),(X-122,Y+140),(X-124,Y+20),(X-104,Y-60),(X-62,Y-108)],5,(190,150,330,470),
 [[(X+104,Y+60),(X+50,Y+96),(X-8,Y+92)],[(X+106,Y+130),(X+62,Y+150),(X+24,Y+140)],[(X-112,Y+90),(X-66,Y+132),(X-30,Y+134)],[(X-20,Y+210),(X-34,Y+330),(X-30,Y+440)],[(X+44,Y+240),(X+38,Y+350),(X+40,Y+470)],[(X-92,Y+330),(X-74,Y+390),(X-64,Y+470)]],cuff=(Y+508,X-88,X+88,50),pin=(X,Y))
sleeve('sl_up.png',330,880,[(X,Y-140),(X+80,Y-116),(X+132,Y-30),(X+136,Y+80),(X+124,Y+320),(X+118,Y+560),(X+100,Y+680),(X+40,Y+722),(X-40,Y+722),(X-100,Y+680),(X-118,Y+560),(X-128,Y+320),(X-138,Y+80),(X-130,Y-30),(X-80,Y-116)],9,(205,250,390,470),
 [[(X-96,Y+640),(X-30,Y+560),(X+40,Y+540)],[(X-104,Y+560),(X-50,Y+490),(X+10,Y+470)],[(X+20,Y+120),(X+6,Y+260),(X+20,Y+400)],[(X-60,Y+60),(X-74,Y+200),(X-66,Y+340)]])
