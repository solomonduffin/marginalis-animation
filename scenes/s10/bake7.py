"""hands that HOLD the scroll (tug of war, 9.0-10.75): arms, closed fists in two layers (hand and thumb behind the strip, fingers in front of it) and open hands for the green devil and the white angel.
Painted with their own paint: hair and skin of the devil (v82_demons), sleeve of the angel (cloisters_vial_angels). Writes assets/cut/s10/tug_*.png. Fists: 10 px = 1 unit, middle of the picture = middle of the grip, the other one pulls from the LEFT, the wrist lies at (24,13)."""
import cv2,numpy as np
cv2.setNumThreads(4); C='assets/cut/s10/tug_'; rs=np.random.RandomState(5)
def rd(f): return cv2.imread(f,-1)
def warp(a,top,bot,L,H):
    """the painted limb between two edge lines as a straight strip"""
    u=np.linspace(0,1,L)[None,:]; v=np.linspace(0,1,H)[:,None]; f=lambda P,i:np.interp(u[0],np.linspace(0,1,len(P)),[p[i] for p in P])[None,:]; X=f(top,0)*(1-v)+f(bot,0)*v; Y=f(top,1)*(1-v)+f(bot,1)*v; return cv2.remap(a,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def noise(h,w,s): n=cv2.GaussianBlur(rs.normal(0,1,(h,w)).astype(np.float32),(0,0),s); return n/n.std()
arms=rd('assets/cut/cast/stocking/arms.png'); tor=rd('assets/cut/s10/clean_stocking_torso.png'); aR=rd('assets/cut/cast/helper/armR.png'); L,H=640,160
hair=warp(tor,[(440,150),(442,260),(436,372)],[(362,120),(364,250),(372,372)],L,H)[...,:3].astype(np.float32); skinD=warp(arms,[(215,112),(300,140),(402,176)],[(212,160),(300,200),(396,226)],L,H)[...,:3].astype(np.float32)[:,::-1]
U=np.linspace(0,1,L)[None,:]; V=np.abs(np.linspace(-1,1,H))[:,None]; Vs=np.linspace(-1,1,H)[:,None]
def strip(col,prof,ink,wd,name,cap=True,fade=0):
    """prof: half height (0..1) along the limb"""
    hw=np.interp(U[0],*prof)*H/2; hw=hw+cv2.GaussianBlur(rs.normal(0,1,(1,L)).astype(np.float32),(0,0),9)[0]*3.; d=hw[None,:]-np.abs(np.arange(H)-H/2+.5)[:,None]
    if cap: r=hw[0]; x=np.arange(L)[None,:]; y=np.arange(H)[:,None]-H/2; q=r-np.hypot(np.minimum(x-r,0),y); d=np.where(x<r,np.minimum(d,q),d)
    e=np.clip((wd-d)/2.2,0,1)*(np.clip((np.arange(L)-fade)/60,0,1) if fade else 1.); e=e[...,None]; col=col*(1-.88*e)+np.array(ink,np.float32)*.88*e; al=np.clip(d+.5,0,1)
    if fade: al=al*np.clip((np.arange(L)-4)/fade,0,1)[None,:]; 
    cv2.imwrite(C+name+'.png',np.dstack([np.clip(col,0,255),al*255]).astype(np.uint8)); return col
# the devil: shaggy green down to the elbow, then his brown forearm
cut=.50+.035*np.sin(np.arange(H)*.31)[:,None]+.02*np.sin(np.arange(H)*.83+1)[:,None]; m=np.clip((U-cut)*L/3,0,1)[...,None]; shd=np.exp(-np.clip(U-cut,0,1)*26)[...,None]*m
form=(1.12-.50*np.clip(Vs*.8+.35,0,1)**1.5)[...,None]; col=(hair*1.12*(1-m)+skinD*1.08*(1-.55*shd)*m)*form; e=np.exp(-((U-cut)*L/3.4)**2)[...,None]*.8; col=col*(1-e)+np.array((22,40,26))*e
strip(col,([0,.12,.44,.54,.56,.72,1],[.88,.88,.80,.80,.60,.60,.42]),(16,26,22),7,'devil_limb',fade=46)
# the angel: the painted sleeve, its cuff, a thin rosy forearm
sl0=warp(aR,[(120,92),(250,52),(380,24),(500,14),(588,12)],[(110,300),(255,212),(330,172),(430,138),(530,112)],int(L*.70),H)[...,:3].astype(np.float32); sl=sl0
def fold(a,pts,w,c,al):
    q=np.zeros(a.shape[:2],np.uint8); cv2.polylines(q,[np.array(pts,np.int32)],False,255,w,cv2.LINE_AA); z=(cv2.GaussianBlur(q,(0,0),1.3+w*.12)/255.*al)[...,None]; a[:]=a*(1-z)+np.array(c,np.float32)*z
v_=np.linspace(-1,1,H)[:,None]; k=(np.clip(v_*1.5-.15,0,1)**1.3*.55)[...,None]*(1+.10*noise(H,sl.shape[1],2.2)[...,None]); sl=sl*(1-k)+np.array((172,148,122),np.float32)*k; BL_=(128,104,84)
for q_ in ([(60,150),(130,118),(210,104)],[(120,152),(200,126),(290,112)],[(200,20),(236,62),(250,112)],[(228,16),(262,50),(284,96)],[(262,146),(330,112),(410,100)],[(330,140),(390,116),(440,112)],[(90,30),(150,44),(200,40)]): fold(sl,q_,13,(186,164,140),.45); fold(sl,q_,4,BL_,.72)
col=np.zeros((H,L,3),np.float32); n=sl.shape[1]; col[:,:n]=sl
SK=np.array((176,204,240),np.float32); PK=np.array((104,126,222),np.float32); INKA=(44,58,84); g=(noise(H,L,1.2)*3+noise(H,L,7)*4)[...,None]; pk=np.clip(.25+.75*np.clip(-Vs*2.2,0,1)+.25*np.clip(Vs*2.4,0,1),0,1)[...,None]; ar=SK*(1-pk*.75)+PK*pk*.75+g; cu=.685-.05*Vs**2*np.sign(1)-.02*Vs; m=np.clip((U-cu)*L/2.5,0,1)[...,None]; col=col*(1-m)+ar*(1-.40*np.exp(-np.clip(U-cu,0,1)*30)[...,None])*m; e=(np.exp(-((U-cu)*L/3.6)**2)*(V<.66))[...,None]*.9; col=col*(1-e)+np.array(INKA)*e
strip(col,([0,.2,.45,.66,.695,.70,.85,1],[.98,.96,.80,.66,.64,.34,.33,.27]),INKA,6,'angel_limb',fade=46)
# ---- hands
K=10; N=560; c0=N/2; yy,xx=np.mgrid[0:N,0:N].astype(np.float32)
class Hand:
    def __init__(s,who):
        s.w=who; s.img=np.zeros((N,N,3),np.float32); s.a=np.zeros((N,N),np.float32)
        if who=='devil': t=skinD[24:136,60:560]; t=cv2.resize(t,(N,130)); t=np.concatenate([t,t[::-1]]*3)[:N]; s.tex=t*.55+t.reshape(-1,3).mean(0)*.45; s.tex=s.tex*1.16; s.ink=np.array((14,24,34.)); s.ow=9
        else: s.tex=SK+(noise(N,N,1.4)*3+noise(N,N,9)*4)[...,None]; s.ink=np.array((36,48,78.)); s.ow=8
    def shape(s,m,pink=.0,ow=None):
        ow=ow or s.ow; d=cv2.distanceTransform((m>127).astype(np.uint8),cv2.DIST_L2,5); r=np.clip(d,0,1); gy=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),16); lo=np.clip((np.roll(gy,14,0)+np.roll(gy,10,1))/2-gy+.0,-.4,.4); c=s.tex*(1.+(.9 if s.w=='devil' else .30)*lo)[...,None]
        if s.w=='angel': k=np.clip(.22+pink-1.6*lo+np.clip(1-d/26,0,1)*.45,0,1)[...,None]*.8; c=c*(1-k)+PK*k
        e=np.clip((ow-d)/3.,0,1)[...,None]*.94; c=c*(1-e)+s.ink*e; r=r[...,None]; s.img=s.img*(1-r)+c*r; s.a=np.maximum(s.a,r[...,0])
    def chain(s,pts,**k):
        """a finger: circles (x, y, radius) in units"""
        m=np.zeros((N,N),np.uint8)
        for (x0,y0,r0),(x1,y1,r1) in zip(pts,pts[1:]):
            for u in np.linspace(0,1,40): cv2.circle(m,(int(c0+K*(x0+(x1-x0)*u)),int(c0+K*(y0+(y1-y0)*u))),int(K*(r0+(r1-r0)*u)),255,-1)
        s.shape(m,**k)
    def poly(s,pts,sm=14,**k): m=np.zeros((N,N),np.uint8); cv2.fillPoly(m,[np.array([(int(c0+K*x),int(c0+K*y)) for x,y in pts])],255); m=((cv2.GaussianBlur(m,(0,0),sm)>127)*255).astype(np.uint8); s.shape(m,**k)
    def line(s,pts,w=.7,col=None,a=.9): m=np.zeros((N,N),np.uint8); cv2.polylines(m,[np.array([(int(c0+K*x),int(c0+K*y)) for x,y in pts])],False,255,max(1,int(w*K)),cv2.LINE_AA); q=(cv2.GaussianBlur(m,(0,0),1.2)/255.*a*(s.a>0))[...,None]; s.img=s.img*(1-q)+np.array(s.ink if col is None else col)*q
    def nail(s,x,y,an,r=2.0):
        t=np.radians(an); m=np.zeros((N,N),np.uint8); cv2.ellipse(m,(int(c0+K*x),int(c0+K*y)),(int(K*r*.62),int(K*r)),an,0,360,255,-1,cv2.LINE_AA); q=(m/255.*(s.a>0))[...,None]; c=np.array((96,206,214.) if s.w=='devil' else (206,222,246.)); s.img=s.img*(1-q)+c*q; d=cv2.dilate(m,np.ones((7,7),np.uint8))/255.-m/255.; q=(np.clip(d,0,1)*.8*(s.a>0))[...,None]; s.img=s.img*(1-q)+s.ink*q
    def save(s,n): cv2.imwrite(C+f'{s.w}_{n}.png',np.dstack([np.clip(s.img,0,255),cv2.GaussianBlur(s.a,(0,0),1.)*255]).astype(np.uint8))
XF=(-11.4,-3.9,3.6,10.6)          # four fingers side by side along the strip, the first finger leads
for w in('devil','angel'):
    # behind the strip: thumb of the near hand (looks over the upper edge); palm and thumb of the far hand
    h=Hand(w); h.chain([(12,2,4.5),(4,-9,4.4),(-5,-14.5,3.9),(-11,-15.5,3.3)],pink=.15); h.nail(-11.2,-16,-80,1.9); h.save('thumb')
    h=Hand(w); h.poly([(28,8),(27,19),(12,15),(-10,12),(-16,4),(-15,-9),(-6,-13),(10,-13),(18,-4)]); h.chain([(6,9,4.4),(-6,13.5,4.2),(-15,13.5,3.5)],pink=.15); h.nail(-15.6,13.6,88,1.8); h.save('palm')
    # in front, far hand: fingers come over the upper edge, tips and nails towards us
    h=Hand(w)
    for i in (3,2,1,0): x=XF[i]; y1=(7.6,9.4,8.8,6.2)[i]; h.chain([(x+2.8,-11.2,4.3),(x+.8,-1,4.1),(x-1.2,y1,3.6)],pink=.12); h.line([(x-.9,-3.4),(x+.9,-2.7),(x+2.9,-3.2)],.55); h.nail(x-1.3,y1+.4,8,2.1)
    h.save('tips')
    # in front, near hand: the back of the hand, knuckles, fingers going over the upper edge
    h=Hand(w); h.poly([(29,8),(27,20),(14,18.5),(2,16),(-12,13.5),(-15,8),(-10,2),(4,1),(15,1),(21,4)],pink=.0)
    for i in (3,2,1,0): x=XF[i]; h.chain([(x+.2,8.4,4.5),(x+.6,-2,4.2),(x+3.0,-11.6-(i==1)*.8,3.9)],pink=.10); h.line([(x-2.2,-3.6),(x+.4,-4.6),(x+2.8,-3.8)],.55); h.line([(x-2.4,7.4),(x+.0,8.9),(x+2.5,7.7)],.6,None if w=='devil' else (70,84,190),.8)
    if w=='devil':
        for i in range(4): h.line([(XF[i]-1.4,3.8),(XF[i]-1.2,-.6)],.9,(98,190,200),.55)
    h.save('fist')
    # open: wrist at (0,16), fingers up, spread
    h=Hand(w)
    for x,y,an,l,r in ((-5.6,-2,-26,15,3.0),(-1.9,-4,-8,18,3.2),(2.2,-3.6,9,17,3.1),(5.8,-1,28,13,2.8)):
        t=np.radians(an); e=(x+np.sin(t)*l,y-np.cos(t)*l); b=np.radians(an*1.25); q=(e[0]+np.sin(b)*0,e[1]); h.chain([(x,y+3,r+.5),(x+np.sin(t)*l*.55,y-np.cos(t)*l*.55,r),(e[0],e[1],r*.80)],pink=.10); h.nail(e[0],e[1]-.2,an,1.8) if w=='devil' else None
        for u in(.42,.72): cx,cy=x+np.sin(t)*l*u,y-np.cos(t)*l*u; h.line([(cx-np.cos(t)*1.7,cy-np.sin(t)*1.7),(cx+np.cos(t)*1.7,cy+np.sin(t)*1.7)],.45,None,.65)
    h.chain([(-5,8,4.2),(-11.5,3,3.5),(-16.5,-3.5,2.7)],pink=.15); h.nail(-16.4,-3.6,-38,1.6) if w=='devil' else None
    h.poly([(-4.6,20),(4.6,20),(6,11),(9.4,4),(8.6,-3.5),(3,-6.5),(-4,-6),(-8.6,-2.5),(-8.4,5),(-6,11)],pink=.02); h.line([(-5.5,1),(0,3.2),(6.5,1.2)],.5,None,.6); h.line([(-3,10),(-1.2,4),(-5,.0)],.5,None,.6); h.save('open')
# folds in the strip where it is gripped
m=np.zeros((240,560),np.float32)
for i,(y,b) in enumerate(((-.66,-1),(-.36,-.55),(-.08,-.1),(.26,.45),(.60,.95))):
    for sd in(-1,1):
        q=np.zeros_like(m,np.uint8); pts=[(int(280+sd*(100+u*(150-22*abs(i-2)))),int(120+(y*62+b*u*u*30))) for u in np.linspace(0,1,24)]
        for j,(p0,p1) in enumerate(zip(pts,pts[1:])): cv2.line(q,p0,p1,int(230*(1-j/24)),max(1,int(8*(1-j/24))),cv2.LINE_AA)
        m=np.maximum(m,q.astype(np.float32))
m=cv2.GaussianBlur(m,(0,0),1.2); cv2.imwrite(C+'folds.png',np.dstack([np.full(m.shape+(3,),(30,52,78),np.uint8),(m*.85).astype(np.uint8)]))
# the angel's body: a chest with an edge and folds instead of the blurred patch under the old arm
b=rd('assets/cut/cast/helper/body.png').astype(np.float32); hh,ww=b.shape[:2]; cl=warp(aR,[(130,130),(330,60),(480,40)],[(130,230),(330,140),(480,90)],420,380)[...,:3].astype(np.float32); Y,X=np.mgrid[0:hh,0:ww].astype(np.float32)
edge=np.interp(Y[:,0],[150,190,240,300,370,440,500,540,560],[430,436,452,470,478,470,446,420,395])[:,None]; reg=np.clip((X-edge)/2,0,1)*(Y<585)*(X>330); b[...,3]*=1-reg
soft=np.clip((Y-190)/20,0,1)*np.clip((520-Y)/120,0,1)*np.clip((X-250-(Y-200)*-.18)/60,0,1); ci=np.zeros_like(b[...,:3]); ci[170:550,150:570]=cl; soft=soft*(ci.sum(-1)>0); b[...,:3]=b[...,:3]*(1-.75*soft[...,None])+ci*.75*soft[...,None]
al=b[...,3]>128
def st(pts,w,c,a):
    q=np.zeros((hh,ww),np.uint8); cv2.polylines(q,[np.array(pts,np.int32)],False,255,w,cv2.LINE_AA); z=(cv2.GaussianBlur(q,(0,0),1.1)/255.*a*al)[...,None]; b[...,:3]=b[...,:3]*(1-z)+np.array(c,np.float32)*z
ys=np.arange(190,560,6); st([(np.interp(y,ys,np.interp(ys,Y[:,0],edge[:,0]))-4,y) for y in ys],9,INKA,.85); st([(np.interp(y,ys,np.interp(ys,Y[:,0],edge[:,0]))-16,y) for y in ys],16,(150,132,112),.35)
for pts,w_ in (([(452,330),(410,400),(350,470),(290,520)],6),([(462,400),(420,460),(370,520),(330,570)],6),([(440,260),(400,330),(350,390)],5)): st(pts,w_+10,(168,150,128),.30); st(pts,w_,(96,84,82),.60)
# the neckline: the robe closes round the neck, the head stands behind it; the heads without the two paper spikes of the old cut
xs=np.arange(340,500); ny=np.interp(xs,[340,362,385,410,436,460,500],[150,196,222,234,230,214,196]); top=np.full(ww,-1.); top[xs]=ny; cutm=np.clip(top[None,:]-Y,0,1.); b[...,3]*=1-cutm*(X>344); al=b[...,3]>128
st([(x,np.interp(x,xs,ny)+4) for x in range(362,450,4)],7,INKA,.8); st([(x,np.interp(x,xs,ny)+15) for x in range(366,448,4)],12,(150,132,112),.35)
for f in('head','head_smile','head_wonder','head_blink','head_joy','head_sad'):
    a=rd(f'assets/cut/cast/helper/{f}.png'); m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.array([(200,0),(300,0),(300,66),(262,62),(200,62)])],255); cv2.fillPoly(m,[np.array([(60,503),(60,486),(150,464),(196,452),(252,440),(318,422),(352,398),(392,340),(543,340),(543,503)])],255); d=cv2.GaussianBlur(m,(0,0),1.1)/255.; q=np.hypot(np.mgrid[0:504,0:543][1]-211,np.mgrid[0:504,0:543][0]-266)<213; keep=q&(np.mgrid[0:504,0:543][0]<424)&(np.mgrid[0:504,0:543][1]>330); d=np.where(keep,0,d); a[...,3]=(a[...,3]*(1-d)).astype(np.uint8); cv2.imwrite(C+f'angel_{f}.png',a)
cv2.imwrite(C+'angel_body.png',np.clip(b,0,255).astype(np.uint8))
