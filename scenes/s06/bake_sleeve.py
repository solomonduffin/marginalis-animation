"""The two sleeves of his left arm at the flower (24 Dec, 09:40; run after bake_hand.py, whose sl_up.png and sl_fore.png are no longer used).
Cloth: one uncut piece of his own tunic for each, no mirrored patches, at the size and softness the tunic is shown. Edge: the buff paper edge of his body, cut a little unevenly, and inside it the soft painted line.
sl_fore2.png  forearm, elbow at (165,150), wrist 360*1.5 further down.  sl_up2.png  upper arm, its shoulder at (165,150) stands outside the picture, elbow 600*1.5 further down. 1.5 px for one on the screen."""
import ast,sys; sys.path[:0]=['scenes/s07','scenes/s06','.']; from lib import *
src_=open('scenes/s07/bake_r1.py',encoding='utf-8').read(); exec(compile(ast.Module([n for n in ast.parse(src_).body if isinstance(n,ast.FunctionDef) and n.name in('curve','fill')],[]),'r1','exec'))
O='assets/cut/s06/'; t=rgba('assets/cut/fool/motley/torso.png'); Q=1.5; k=1.374*Q; BUFF=np.array([.80,.715,.56],np.float32); LINE=np.array([.10,.135,.165],np.float32)
def brush(m,pts,w,seed):
    """a soft stroke as on his tunic: thin at both ends, dry in places"""
    c=curve(pts,closed=False); n=len(c); u=np.linspace(0,1,n); r=np.random.RandomState(seed); wd=w*(.25+.75*np.sin(np.pi*u**.8)**.6)*(1+.25*np.interp(u,np.linspace(0,1,9),r.randn(9))); z=np.zeros(m.shape,np.uint8)
    for i in range(n-1): cv2.line(z,tuple(int(v*8) for v in c[i]),tuple(int(v*8) for v in c[i+1]),255,max(1,int(round(wd[i]))),cv2.LINE_AA,3)
    np.maximum(m,z.astype(np.float32)/255,out=m)
def sleeve(n,W,H,shape,seed,box,turn,folds,hatch=(),cuff=None,pin=None):
    x0,y0,x1,y1=box; c=t[y0:y1,x0:x1,:3]; c=c[::-1] if turn else c; c=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); 
    if c.shape[0]<H: c=np.concatenate([c,c[::-1]],0)
    c=c[:H,:W].copy(); assert c.shape[:2]==(H,W),c.shape; y,x=np.mgrid[:H,:W].astype(np.float32); a=fill(H,W,shape)
    over(c,np.array([.03,.16,.27],np.float32),np.clip(1-blur(fill(H,W,[(W/2+(p-W/2)*.55-8,q) for p,q in shape]),30),0,1)*.34)      # rounder at its sides
    z=np.zeros((H,W),np.float32); [brush(z,q,8.,seed+i) for i,q in enumerate(folds)]; dry=ss(.30,.60,fbm(H,W,22,seed+3,2)); over(c,LINE,blur(z,1.5)*(.35+.45*dry))
    z=np.zeros((H,W),np.float32); [brush(z,q,4.2,seed+50+i) for i,q in enumerate(hatch)]; over(c,LINE,blur(z,1.4)*(.25+.35*dry))
    if cuff:
        yc,x_0,x_1,hh=cuff; X=(x-x_0)/(x_1-x_0); arc=yc+16*np.sin(np.clip(X,0,1)*np.pi); m=ss(0,2,y-arc)*ss(0,2,arc+hh-y)*(X>-.02)*(X<1.02); g=gold(H,W); g=g*(1.18-.62*np.abs(X-.42)[...,None]); a=np.maximum(a*(y<arc+4),m); c=c*(1-m[...,None])+g*m[...,None]
        for off,wd in((0,6),(hh,6),(9,3),(hh-9,3)): over(c,np.array([.20,.11,.05],np.float32),blur((1-ss(wd*.35,wd*.6+.6,np.abs(y-arc-off)))*(X>-.02)*(X<1.02),.9)*.85)
        for i in range(9):      # a row of plain round studs
            u=(i+.5)/9; w_=max(.45,math.sin(u*np.pi)**.5); px=x_0+(x_1-x_0)*(.5-.5*math.cos(u*np.pi)); py=yc+16*math.sin((px-x_0)/(x_1-x_0)*np.pi)+hh/2; d=np.hypot((x-px)/w_,y-py); over(c,np.array([.22,.12,.05],np.float32),(1-ss(8,12,d))*.8); over(c,np.array([.90,.71,.35],np.float32),1-ss(5.5,8.5,d)); over(c,np.array([1.,.93,.72],np.float32),(1-ss(1,4.5,np.hypot(x-px+2,y-py+2.5)))*.8)
    keep=1.-(m if cuff else 0.)      # the cuff has no paper edge: it is metal
    # the cut edge: paper, then the painter's line, soft and now and then gone
    e=cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5)+(fbm(H,W,60,seed+7,3)-.5)*13; wob=fbm(H,W,26,seed+9,3); over(c,LINE,(ss(9,13,e)*(1-ss(14,22+9*(wob-.5),e)))*(.40+.45*ss(.32,.6,wob))*keep); over(c,BUFF*(1+(fbm(H,W,5,seed+12,2)[...,None]-.5)*.22),(1-ss(9.5,13.5,e))*keep)
    if pin:
        px,py=pin; s=rgba('assets/cut/fool/motley/armL.png'); R=25; s=s[82-R:82+R,265-R:265+R]; s=cv2.resize(s,None,fx=2.16,fy=2.16,interpolation=cv2.INTER_CUBIC); q=s.shape[0]; gg=np.hypot(*(np.mgrid[:q,:q]-q/2+.5)); mm=1-ss(q/2-4,q/2-1.5,gg); d=np.hypot(x-px-3,y-py-6); over(c,np.array([.03,.07,.12],np.float32),(1-ss(q/2-4,q/2+12,d))*.55); sl=(slice(int(py-q/2),int(py-q/2)+q),slice(int(px-q/2),int(px-q/2)+q)); c[sl]=c[sl]*(1-mm[...,None])+s[...,:3]*mm[...,None]
    wr(O+n,np.clip(c,0,1),blur(a,1.))
def gold(H,W): g=rgba(O+'port0.png')[62:110,440:480,:3]; g=np.concatenate([g,g[:,::-1]],1); g=np.concatenate([g,g[::-1]],0); g=np.tile(cv2.resize(g,None,fx=2.5,fy=2.5,interpolation=cv2.INTER_CUBIC),(8,4,1)); return g[:H,:W]*np.array([1.05,.93,.72],np.float32)
X=165; Y=150
sleeve('sl_fore2.png',330,740,[(X-6,Y-136),(X+74,Y-116),(X+128,Y-44),(X+132,Y+50),(X+122,Y+200),(X+106,Y+360),(X+92,Y+500),(X+86,Y+560),(X-86,Y+560),(X-92,Y+480),(X-112,Y+320),(X-132,Y+140),(X-136,Y+20),(X-116,Y-70),(X-68,Y-122)],5,(236,130,398,492),True,
 [[(X+112,Y+66),(X+58,Y+104),(X-6,Y+104)],[(X+110,Y+140),(X+66,Y+164),(X+26,Y+158)],[(X-116,Y+92),(X-72,Y+138),(X-34,Y+144)],[(X-26,Y+214),(X-40,Y+330),(X-32,Y+446)],[(X+46,Y+246),(X+36,Y+350),(X+42,Y+474)],[(X-94,Y+330),(X-76,Y+394),(X-66,Y+470)]],
 [[(X+100-i*2,Y+214+i*26),(X+72-i*2,Y+220+i*26)] for i in range(10)],cuff=(Y+490,X-94,X+94,50),pin=(X,Y))
sleeve('sl_up2.png',330,1190,[(X,Y-140),(X+90,Y-112),(X+146,Y-20),(X+150,Y+80),(X+146,Y+420),(X+136,Y+760),(X+132,Y+920),(X+96,Y+1000),(X+20,Y+1030),(X-60,Y+1014),(X-116,Y+950),(X-132,Y+860),(X-138,Y+560),(X-146,Y+320),(X-150,Y+80),(X-142,Y-30),(X-86,Y-116)],9,(300,96,462,506),True,
 [[(X-118,Y+800),(X-54,Y+728),(X+22,Y+712)],[(X-122,Y+716),(X-70,Y+650),(X-4,Y+632)],[(X+112,Y+770),(X+70,Y+720),(X+48,Y+650)],[(X+40,Y+330),(X+26,Y+470),(X+44,Y+590)],[(X-52,Y+240),(X-66,Y+390),(X-52,Y+540)]],
 [[(X-126,Y+300+i*30),(X-92,Y+306+i*30)] for i in range(9)])
