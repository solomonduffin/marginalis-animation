"""Hands and back view for kit/chaosfool.py. The skin is a quilt of his own cheek and forehead (Cloisters Playing Cards scan, assets/cut/fool/motley/head.png), the line his own brown line.
Writes assets/cut/chaosfool/palm.png back.png grab.png gown_back.png. Run: python -m kit.gpuq cpu "chaosfool bake" -- .venv/Scripts/python.exe scenes/t_chaosfool/bake.py"""
import sys; sys.path.insert(0,'scenes/s07'); from lib import *
D='assets/cut/chaosfool/'; os.makedirs(D,exist_ok=True)
H=rgba('assets/cut/fool/motley/head.png')[...,:3]; SK=np.array([.915,.685,.530],np.float32); INK=np.array([.375,.285,.235],np.float32); RIM=np.array([.86,.79,.66],np.float32); BL=np.array([.90,.44,.27],np.float32)
def skin(h,w,seed=1):
    P=[H[y:y+150,x:x+190] for y,x in((330,330),(330,440),(400,430),(470,480),(560,400),(790,250))]; q=quilt(h,w,P,seed); lo=blur(q,60); return np.clip((q/np.maximum(lo,.05))**1.05*(lo*.35+SK*.65),0,1)
def capsule(m,a,b,r0,r1,bulge=.06):
    a,b=np.array(a,float),np.array(b,float); n=40
    for i in range(n+1):
        u=i/n; r=r0+(r1-r0)*u; r*=1+bulge*(math.exp(-((u-.42)/.09)**2)+.8*math.exp(-((u-.72)/.08)**2))-bulge*.5*math.exp(-((u-.57)/.08)**2); c=a+(b-a)*u; cv2.circle(m,(int(c[0]*8),int(c[1]*8)),int(r*8),255,-1,cv2.LINE_AA,3)
def curve(P,n=12,closed=False):
    P=np.array(P,np.float32); m=len(P); o=[]
    for i in range(m if closed else m-1):
        a,b,c,d=(P[(i-1)%m],P[i],P[(i+1)%m],P[(i+2)%m]) if closed else (P[max(i-1,0)],P[i],P[i+1],P[min(i+2,m-1)])
        for u in np.linspace(0,1,n,endpoint=False): o.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    return np.array(o if closed else o+[P[-1]])
def pen(z,P,w,seed,taper=True):
    """one stroke of his brush: swells in the middle"""
    c=curve(P); n=len(c); r=np.random.RandomState(seed); nz=np.interp(np.arange(n),np.arange(0,n+9,8),r.randn(len(np.arange(0,n+9,8)))); 
    for i in range(n-1): u=i/max(n-1,1); ww=w*((.45+.55*math.sin(math.pi*min(1,u*1.05))**.6) if taper else 1)*(1+.15*nz[i]); cv2.line(z,tuple(int(v*8) for v in c[i]),tuple(int(v*8) for v in c[i+1]),1.,max(1,int(round(ww))),cv2.LINE_AA,3)
def hand(name,F,body,creases,joints,nails=(),pink=(),W=1240,HH=1560,seed=1,seps=()):
    m=np.zeros((HH,W),np.uint8); cv2.fillPoly(m,[np.round(curve(body,closed=True)*8).astype(np.int32)],255,cv2.LINE_AA,3)
    for f in F: capsule(m,*f)
    a=blur((m>127).astype(np.float32),11); a=(a>.5).astype(np.float32); r=np.random.RandomState(seed); yy,xx=np.mgrid[0:HH,0:W].astype(np.float32); wob=cv2.resize(r.randn(HH//70+3,W//70+3,2).astype(np.float32),(W,HH),interpolation=cv2.INTER_CUBIC)*3.2; a=cv2.remap(a,xx+wob[...,0],yy+wob[...,1],cv2.INTER_LINEAR); a=(blur(a,3)>.5).astype(np.float32)
    c=skin(HH,W,seed); d=cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5)
    e=np.clip(blur(a,26)-np.roll(np.roll(blur(a,26),-16,1),-14,0),-1,1); over(c,SK*np.array([.74,.60,.52],np.float32),np.clip(e*2.6,0,.62)); over(c,np.array([1.,.86,.72],np.float32),np.clip(-e*2.0,0,.42))
    b=np.zeros((HH,W),np.float32)
    for x,y,rx,ry,k in pink: b=np.maximum(b,k*np.exp(-(((xx-x)/rx)**2+((yy-y)/ry)**2)))
    n=fbm(HH,W,34,seed+5); over(c,BL,np.clip(b*(.45+1.0*n),0,.75)*.8)
    z=np.zeros((HH,W),np.float32); ct,_=cv2.findContours((a>.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); q=max(ct,key=len)[:,0].astype(np.float32); k=np.interp(np.arange(len(q)),np.arange(0,len(q)+61,60),15+3.5*r.randn(len(np.arange(0,len(q)+61,60))))
    for i in range(0,len(q),4): j=(i+4)%len(q); cv2.line(z,tuple(int(v*8) for v in q[i]),tuple(int(v*8) for v in q[j]),1.,max(4,int(k[i])),cv2.LINE_AA,3)
    for i,(P,w) in enumerate(creases): pen(z,P,w,seed*50+i)
    for i,(P,w) in enumerate(joints): pen(z,P,w,seed*70+i)
    for x,y,rr,an in nails:
        N=[(x+rr*(.78*math.cos(t)*math.cos(an)-1.15*math.sin(t)*math.sin(an)),y+rr*(.78*math.cos(t)*math.sin(an)+1.15*math.sin(t)*math.cos(an))) for t in np.linspace(0,6.283,12)[:-1]]; over(c,np.array([.97,.82,.70],np.float32),polym(HH,W,curve(N,closed=True),2)*.85); pen(z,N+[N[0]],11,seed*9+int(x),False)
    z=blur(z,1.5); gr=.72+.42*fbm(HH,W,9,seed+9); over(c,INK*gr[...,None],np.clip(z,0,1)*.93)
    pa=(cv2.GaussianBlur((cv2.distanceTransform((a<.5).astype(np.uint8),cv2.DIST_L2,5)<24).astype(np.float32),(0,0),7)>.5).astype(np.float32); rim=pa*(1-np.clip(blur(a,1.5)+z,0,1)); v=RIM*(.9+.2*fbm(HH,W,12,3))[...,None]; over(c,v,rim); al=blur(np.maximum(pa,a),1.3)
    # the wrist runs out under the cuff
    s=.62; sz=(round(W*s),round(HH*s)); wr(D+name+'.png',cv2.resize(c,sz,interpolation=cv2.INTER_AREA),cv2.resize(al,sz,interpolation=cv2.INTER_AREA))
def bar(x,y,w,tilt=0,b=8): return [(x-w,y-tilt),(x,y+b),(x+w,y+tilt)]
import math
if __name__=='__main__':
    # ---- the palm turned to the front, thumb on the LEFT, five fingers spread. The middle of the palm = (600,960)
    F=[((420,800),(236,330),66,50),((548,760),(500,196),68,52),((676,772),(770,236),66,50),((790,850),(1004,452),57,42),((430,1060),(112,770),84,58,.03)]
    body=[(452,1540),(446,1400),(392,1270),(352,1120),(356,960),(362,840),(440,770),(560,742),(690,752),(806,810),(856,900),(860,1040),(836,1180),(784,1300),(744,1400),(742,1540)]
    def J(F,us,w=11,k=.72):
        o=[]
        for f in F:
            (x0,y0),(x1,y1),r0,r1=f[:4]; dx,dy=x1-x0,y1-y0; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L; nx,ny=-uy,ux
            for u in us: r=(r0+(r1-r0)*u)*k; cx,cy=x0+dx*u,y0+dy*u; o.append(([(cx-nx*r,cy-ny*r),(cx-ux*9,cy-uy*9),(cx+nx*r,cy+ny*r)],w))
        return o
    tips=[(f[1][0],f[1][1]+10,60,70,.95) for f in F]; mounts=[(440,860,70,55,.55),(560,836,70,50,.6),(690,850,70,50,.55),(790,930,60,60,.5),(470,1150,90,120,.55),(790,1160,70,130,.6)]
    cr=[([(372,930),(470,918),(560,960),(600,1070),(588,1210),(552,1330)],17),([(388,922),(520,934),(650,1000),(776,1086)],15),([(838,948),(730,934),(610,896),(548,826)],16),([(620,1390),(606,1300),(640,1200)],8),([(470,1436),(600,1452),(724,1434)],9)]
    hand('palm',F,body,cr,J(F[:4],(.30,.62),12)+J(F[4:],(.62,),12)+J(F[:4],(.655,),7,.5),pink=tips+mounts,seed=2)
    # ---- the back of the hand, fingers spread (thumb on the left), nails: for hands on the head and the hand stretched after something
    F2=[((430,820),(268,404),64,46),((552,780),(520,250),66,49),((676,790),(752,300),64,47),((786,860),(944,520),55,39),((430,1060),(178,850),78,54,.03)]
    kn=[([(430,850),(452,812),(480,846)],9),([(548,822),(566,786),(596,822)],9),([(662,828),(684,792),(708,832)],9),([(770,886),(792,856),(812,892)],8),([(470,960),(482,1080),(500,1180)],7),([(570,940),(576,1060),(580,1170)],7),([(672,948),(664,1060),(650,1170)],7),([(392,1000),(440,1040),(462,1110)],10)]
    nl=[]
    for f in F2: (x0,y0),(x1,y1),r0,r1=f[:4]; L=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/L,(y1-y0)/L; nl.append((x1-ux*6,y1-uy*6,r1*.62,math.atan2(ux,-uy)))
    hand('back',F2,body,kn,J(F2[:4],(.42,),10,.5)+J(F2[:4],(.46,),8,.4)+J(F2[4:],(.55,),10,.5),nails=nl,pink=[(f[1][0],f[1][1]+30,54,70,.6) for f in F2]+[(450,830,50,40,.5),(572,800,50,40,.5),(686,806,50,40,.5),(790,870,45,40,.5)],seed=4)
    # ---- the gown from behind: the chain goes, cloth of the skirt comes up, a spotted collar and a seam
    g=rgba('assets/cut/s09/king/gown.png'); C,A=g[...,:3].copy(),g[...,3].copy(); h,w=A.shape
    src=C[860:1500]; up=cv2.resize(src,(w,900),interpolation=cv2.INTER_CUBIC)[::-1]; m=np.zeros((h,w),np.float32); m[:760]=1; m=blur(m,26); full=np.zeros_like(C); full[:900]=up; bad=(blur((A<.95).astype(np.float32),6)>.02).astype(np.float32)
    # columns of the skirt narrow to the shoulders: take them from the middle
    xx=np.linspace(0,1,w)[None].repeat(900,0); mx=(300+(xx*w)*.55).astype(np.float32); my=np.linspace(560,20,900)[:,None].repeat(w,1).astype(np.float32); up=cv2.remap(src,mx,my,cv2.INTER_LINEAR); full[:900]=up*1.02; over(C,full,m)
    l=np.zeros((h,w),np.float32); stroke(l,[(560,150),(566,420),(556,690),(560,900)],8,3,2); over(C,np.array([.23,.05,.05],np.float32),blur(l,1.2)*.8); [stroke(l,P,6,i,2) for i,P in enumerate(([(420,300),(400,560),(420,820)],[(720,280),(752,560),(722,830)],[(260,300),(250,600),(280,860)]))]; over(C,np.array([.23,.05,.05],np.float32),blur(l,1.2)*.35)
    hem=C[1640:1860,40:1240].copy(); al=A[1640:1860,40:1240]
    col=cv2.resize(hem[60:190],(760,170)); H0=np.zeros((h,w),np.float32); poly=[(372,34),(470,8),(577,0),(690,8),(786,34),(840,70),(820,96),(716,108),(577,114),(440,108),(338,96),(318,70)]; pm=polym(h,w,curve(poly,closed=True),1.2); fur=np.zeros_like(C); fur[0:160,240:920]=cv2.resize(hem[88:158,0:1100],(680,160)); over(C,np.array([.12,.03,.03],np.float32),blur(np.roll(pm,14,0),9)*(1-pm)*.55); over(C,fur,pm); l=np.zeros((h,w),np.float32); stroke(l,np.concatenate([curve(poly,closed=True),curve(poly,closed=True)[:1]]),9,5,1.5); over(C,np.array([.22,.13,.10],np.float32),blur(l,1.1)*.8); A=np.maximum(A,pm)
    wr(D+'gown_back.png',C,A)
