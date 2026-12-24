"""Six storeys of tower, 1000 units each, painted with the greys, the lead-white mortar strokes, windows and doors of the Getty Babel."""
from lib import *
G='architecture/babel_getty_ms33.jpg'; ox,oy=1000,2280; g=lambda a,b,c,d:crop(G,ox+a,oy+b,ox+c,oy+d)
CL=[g(596,480,756,590),g(775,470,935,580),g(1010,620,1160,730),g(775,620,850,730),g(600,240,700,350),g(1010,430,1100,540)]
CL=[cv2.resize(p,(150,120)) for p in CL]
CD=[cv2.resize(p,(120,100)) for p in (g(120,560,190,630),g(110,300,170,360),g(215,640,285,730),g(130,820,200,900))]
hp=lambda ps:[np.clip(p-p.mean((0,1))[None,None]*0-blur(p,14)+.0,-.25,.25) for p in ps]
HL,HD=hp(CL),hp(CD)
# openings: image, polygon of the outer white line (crop pixels)
WA=(g(690,76,858,384),[(8,292),(12,280),(10,120),(18,62),(40,28),(78,8),(110,12),(140,34),(156,70),(158,140),(154,284),(148,288),(20,298)])
WB=(g(1062,36,1222,334),[(8,278),(10,170),(12,90),(28,38),(60,14),(92,12),(122,34),(142,72),(148,130),(138,276),(130,284),(14,290)])
DR=(g(350,300,550,1000),[(8,696),(12,500),(14,180),(24,80),(50,36),(90,12),(130,10),(164,34),(184,74),(190,140),(188,500),(186,696)])
H1=[g(598,414,650,490),g(876,390,950,462),g(1048,386,1114,436),g(576,810,624,884),g(284,798,354,866),g(886,816,944,884)]
W2,Hh=1020,1000; w,h=int(W2*K),int(Hh*K)
XC=[-500,-353,0,353,500]                       # corners
YC=[-80,-23,0,-23,-80]                         # how far the courses rise towards the outside
def yoff(x): return np.interp(x,XC,YC)
TONE=[(.335,.325,.290),(.655,.612,.548),(.555,.520,.465),(.300,.295,.262)]   # left dark, lit, half, right dark
MORT=[(.52,.50,.44),(.845,.80,.70),(.79,.75,.655),(.47,.455,.40)]
def random_quad(r,x,y,a,b): return [(x-a+rand(r)*1.5,y-b+rand(r)*1.5),(x+a+rand(r)*1.5,y-b+rand(r)*1.5),(x+a+rand(r)*1.5,y+b+rand(r)*1.5),(x-a+rand(r)*1.5,y+b+rand(r)*1.5)]
def storey(i,holes,openings,courses=10,warm=(1,1,1),crown=False):
    X=(np.arange(w)/K-W2/2)[None].repeat(h,0).astype(np.float32); Y=(np.arange(h)/K)[:,None].repeat(w,1).astype(np.float32); V=Y-yoff(X); r=np.random.RandomState(100+i)
    base=np.zeros((h,w,3),np.float32); f=np.clip(np.searchsorted(XC,X[0])-1,0,3); ql=quilt(h,w,HL,i*7+1); qd=quilt(h,w,HD,i*7+2)
    for k in range(4): m=f==k; base[:,m]=np.array(TONE[k],np.float32); 
    grain=np.where(((f==0)|(f==3))[None,:,None],qd,ql*1.15)
    # each stone its own wash
    ch=Hh/courses; joints=[]; tone=np.ones((h,w),np.float32); cs=[]
    for k in range(4):
        a,b=XC[k],XC[k+1]; n=1 if k in(0,3) else 2
        for c in range(-1,courses+2):
            y0=c*ch; cut=[]
            if n==1: cut=[a+(b-a)*(.35+.35*r.rand())] if (c+k)%2 else []
            else: cut=[a+(b-a)*u for u in ((.30+.12*r.rand(),.72+.1*r.rand()) if c%2 else (.52+.12*r.rand(),))]
            e=[a]+cut+[b]; joints+=[(x,y0,y0+ch,k) for x in cut]
            for u,v in zip(e[:-1],e[1:]):
                m=(X>=u)&(X<v)&(V>=y0)&(V<y0+ch); tone[m]=1+r.uniform(-.075,.075)
    tone=blur(tone,2.2); mott=fbm(h,w,150,i*3+5,4); wash=fbm(h,w,46,i*3+9,3,2.2); drip=fbm(h,w,16,i*3+11,3,9)
    base*=(tone*(1+.34*(mott-.5)+.20*(wash-.5)-.16*ss(.60,.80,drip)))[...,None]; base+=grain*.95
    # soft roundness: a dark wash down each side of a corner
    for xc,s,a in ((-500,60,.30),(-353,26,.16),(0,34,.13),(353,30,.20),(500,70,.40)): base*=(1-a*np.exp(-((X-xc)/s)**2))[...,None]
    base*=np.array(warm,np.float32)
    # mortar: brushed lines, broken where the brush ran dry
    dry=fbm(h,w,7,i+50,3); dr2=fbm(h,w,60,i+60,2)
    for k in range(4):
        m=np.zeros((h,w),np.float32); a,b=XC[k],XC[k+1]
        for c in range(0,courses+2):
            y=c*ch; q=[(a+(3 if k else 6),y+yoff(a)),(b-(3 if k<3 else 6),y+yoff(b))]; q=[((x+W2/2)*K,yy*K) for x,yy in q]; stroke(m,q,(7.5 if k in(1,2) else 8.5),r.randint(1<<30),2.2)
        for x,y0,y1,kk in joints:
            if kk==k: stroke(m,[((x+W2/2)*K,(y0+yoff(x)+5)*K),((x+rand(r)*3+W2/2)*K,(y1+yoff(x)-3)*K)],6.5,r.randint(1<<30),1.8)
        sh=np.roll(np.roll(m,4,0),2,1); base*=(1-.42*blur(sh,1.1)*(1-m))[...,None]
        al=m*(.93 if k in(1,2) else .72)*np.clip(.55+1.5*(dry-.33),.22,1)*(.72+.5*dr2); over(base,np.array(MORT[k])*np.array(warm),np.clip(al,0,.97))
    # corner edges: thin pale line on the lit side
    m=np.zeros((h,w),np.float32); stroke(m,[((-353+W2/2)*K,0),((-353+W2/2)*K,h)],5,i+3,2.); over(base,(.80,.755,.66),m*.45*np.clip(.4+1.6*(dry-.35),0,1))
    # openings
    for (im,poly),x,y,ww,sq,fl in openings:
        im=im[:,::-1] if fl else im; ih,iw=im.shape[:2]; s=ww*K/iw; p=[((iw-u if fl else u),v) for u,v in poly]; x0,y0=(x+W2/2-ww/2)*K,y*K; hh=ih*s
        dy=lambda u:(yoff(u)-yoff(x))*K; q=[(x0,y0+dy(x-ww/2)),(x0+ww*K*sq,y0+dy(x-ww/2+ww*sq)),(x0+ww*K*sq,y0+hh+dy(x-ww/2+ww*sq)),(x0,y0+hh+dy(x-ww/2))]
        I=warpq(im,q,h,w); Mx=cv2.warpPerspective(polym(ih,iw,p,1.2),cv2.getPerspectiveTransform(np.float32([[0,0],[iw,0],[iw,ih],[0,ih]]),np.float32(q)),(w,h)); k=int(np.clip(np.searchsorted(XC,x)-1,0,3)); t=(.62 if k in(0,3) else 1. if k==1 else .9)
        base*=(1-.22*blur(Mx,9)*(1-Mx))[...,None]; over(base,I*t*np.array(warm),Mx)
    OP=np.zeros((h,w),np.float32)
    for (im,poly_),x,y,ww,sq,fl in openings: hh=im.shape[0]*ww/im.shape[1]; OP=np.maximum(OP,((np.abs(X-x)<ww/2+26)&(Y>y+yoff(x)-30)&(Y<y+yoff(x)+hh+30)).astype(np.float32))
    for x,y,n in holes:                          # putlog holes, square, with a lit reveal on the side away from the light
        yy,xx=int((y+yoff(x))*K),int((x+W2/2)*K)
        if not(0<=yy<h) or OP[yy,xx]>0: continue
        q=random_quad(r,x,y+yoff(x),11+2*(n%3),12+n%2); k=int(np.clip(np.searchsorted(XC,x)-1,0,3)); t=(.55 if k in(0,3) else 1.)
        def poly(pts): m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.round(np.array([((u+W2/2)*K,v*K) for u,v in pts])*16).astype(np.int32)],255,cv2.LINE_AA,4); return blur(m.astype(np.float32)/255,.7)
        c=np.mean(q,0); big=[tuple(c+(np.array(p)-c)*1.32) for p in q]; over(base,np.array((.80,.755,.66))*t*np.array(warm),poly(big)*.55); over(base,(.075,.068,.062),poly(q)*.96)
        (x0,y0),(x1,y1),(x2,y2),(x3,y3)=q; over(base,np.array((.50,.465,.40))*t*np.array(warm),poly([(x1-6,y1+4),(x1,y1),(x2,y2),(x2-6,y2-4)])*.95); over(base,np.array((.62,.58,.50))*t*np.array(warm),poly([(x3,y3),(x3+4,y3-5),(x2-6,y2-4),(x2,y2)])*.95)
        Z=np.zeros((h,w),np.float32); stroke(Z,[((x+W2/2)*K,(c[1]+14)*K),((x+2+W2/2)*K,min(h-2,(c[1]+80)*K))],14,i+n,2); base*=(1-.20*blur(Z,8))[...,None]
    a=ss(-502,-499,X-3*(noise(h,w,40,40,i)-.5))*ss(502,499,X-3*(noise(h,w,40,40,i+9)-.5))
    ink=np.exp(-((X+499)/2.2)**2)+np.exp(-((X-499)/2.2)**2); over(base,(.09,.08,.07),np.clip(ink,0,1)*.85)
    wr(f'{PL}wall{i}.png',base,a)
    if i in(1,2,3):
        A=np.zeros((h,w),np.float32); D=(blur(base.mean(-1),.8)<.21).astype(np.uint8); n,lab,st,ce=cv2.connectedComponentsWithStats(D)
        for (im,poly_),x,y,ww,sq,fl in openings:
            if abs(x)>350: continue
            hh=im.shape[0]*ww/im.shape[1]; box=(np.abs(X-x)<ww/2+75+(130 if i==1 else 0))&(Y>y-30)&(Y<min(Hh,y+hh+330)); A[box]=1
            for l in range(1,n):
                if st[l,4]>2500 and abs(ce[l][0]/K-W2/2-x)<ww/2 and y<ce[l][1]/K<y+hh: m=cv2.morphologyEx((lab==l).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)); A=A*(1-blur(m.astype(np.float32),.9)); print('opening',i,x,(st[l][:4]/K-np.array([W2/2,0,0,0])).round())
        wr(f'{PL}hole{i}.png',base,A*a)
def rand(r): return r.uniform(-1,1)
if __name__=='__main__':
    a=lambda x,y,ww=105,fl=0:(WA,x,y,ww,1.,fl); b=lambda x,y,ww=100,fl=0:(WB,x,y,ww,1.,fl); d=lambda x,y,ww=140,fl=0:(DR,x,y,ww,1.,fl)
    side=lambda x,y,fl=0:(WB,x,y,74,.92,fl)
    storey(0,[(-290,700,0),(-60,560,1),(70,700,2),(300,580,1),(-430,520,4),(430,640,4),(-300,430,3),(200,430,5)],[d(-190,610,190),a(-245,250,112),a(150,250,112,1),side(-428,300),side(430,330,1),b(255,560,100)],10)
    storey(1,[(-330,640,0),(-30,700,1),(60,420,2),(310,660,1),(-450,700,4),(440,480,4)],[a(-180,470,118),b(170,470,112),side(-425,560),side(432,250,1)],10)
    storey(2,[(-300,280,0),(40,250,1),(300,760,2),(-60,820,3),(420,560,4)],[a(-255,560,108),a(-110,560,108),b(120,560,104),b(262,560,104),side(-430,300),side(430,600,1)],10,(1.0,.965,.93))
    storey(3,[(-300,700,0),(40,760,1),(320,420,2),(-440,470,4),(130,300,5)],[d(-170,330,170),d(180,330,170,1),side(-428,620),side(430,300,1)],10,(1.03,.95,.89))
    storey(4,[(-280,760,0),(300,740,1),(-60,280,2),(440,640,4)],[a(-240,430,112),b(235,430,108),side(-428,420),side(430,420,1)],10,(1.05,.93,.85))
    storey(5,[(-320,560,0),(310,520,1)],[a(-250,300,108),b(250,300,106),side(-428,300),side(430,300,1)],10,(1.06,.91,.82))
