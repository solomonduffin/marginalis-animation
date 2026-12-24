"""The painted ones on the wall: my own drawing in the manner of very old rock painting. Ochre, charcoal, white clay. Pigment is stored /2.5 and MULTIPLIED on the stone (emit 1.5), so the wall shows through."""
from bakelib import *
import skia
W_,H_=1000,1400; GX,GY=500,1130   # drawing is shifted 220 down;    # ground point; body 1000 px tall
OC,DK,WH,RD=(1.95,.62,.30),(.34,.24,.24),(2.5,2.28,1.75),(1.5,.36,.20)
def col(c): return skia.Color(*[int(min(1,v/2.5)*255) for v in c])
class Ink:
    def __init__(s,seed,w=W_,h=H_): s.a=np.zeros((h,w,4),np.uint8); s.s=skia.Surface(s.a); s.c=s.s.getCanvas(); s.r=np.random.RandomState(seed); s.h,s.w=h,w; s.c.translate(0,220) if h==H_ else None
    def p(s,c,w=0): return skia.Paint(AntiAlias=True,Color=col(c),Style=skia.Paint.kStroke_Style if w else skia.Paint.kFill_Style,StrokeWidth=w or 0,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
    def line(s,pts,c,w,w1=None):
        """brush stroke, thick to thin, slightly uneven"""
        pts=np.array(pts,float); n=len(pts); t=np.linspace(0,n-1,max(2,(n-1)*12)); q=np.stack([np.interp(t,range(n),pts[:,i]) for i in (0,1)],1)
        if n>2: k=np.array([1,2,3,2,1])/9; q[2:-2]=np.stack([np.convolve(q[:,i],k,'same')[2:-2] for i in (0,1)],1)
        w1=w if w1 is None else w1
        for i,(a,b) in enumerate(zip(q,q[1:])): u=i/len(q); s.c.drawLine(*a,*b,s.p(c,(w+(w1-w)*u)*s.r.uniform(.86,1.12)))
    def shape(s,pts,c):
        path=skia.Path(); path.addPoly([skia.Point(float(x+s.r.normal(0,1.6)),float(y+s.r.normal(0,1.6))) for x,y in pts],True); s.c.drawPath(path,s.p(c))
    def dot(s,x,y,r,c): s.c.drawCircle(float(x),float(y),float(r),s.p(c))
    def ell(s,x,y,a,b,c,w=0): s.c.drawOval(skia.Rect.MakeLTRB(float(x-a),float(y-b),float(x+a),float(y+b)),s.p(c,w))
    def out(s,name,flake=.42,seed=7):
        a=s.a.astype(np.float32)/255
        if skia.kN32_ColorType==skia.kBGRA_8888_ColorType: a=a[...,[2,1,0,3]]
        al=a[...,3]; rgb=a[...,:3]/np.maximum(al[...,None],1e-3); h,w=al.shape
        dx=(noise(h,w,16,seed,2)-.5)*7; dy=(noise(h,w,16,seed+4,2)-.5)*7; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); al=cv2.remap(al,xx+dx,yy+dy,cv2.INTER_LINEAR); rgb=cv2.remap(rgb,xx+dx,yy+dy,cv2.INTER_LINEAR)
        n=noise(h,w,13,seed+9,3); n2=noise(h,w,90,seed+2,3); keep=ss(flake-.10-.10*n2,flake+.03-.10*n2,n); al=np.clip(al*(.10+.90*keep)*(.80+.30*noise(h,w,40,seed+1,2)),0,1); wr(C+name+'.png',rgb,al)
def hand(k,x,y,ang,n,c,l=78,spread=138,w=12):
    k.dot(x,y,21,c)
    for i in range(n):
        a=math.radians(ang-spread/2+spread*i/(n-1)); ll=l*(1-.25*abs(i/(n-1)-.5)*2)*k.r.uniform(.9,1.1); k.line([(x,y),(x+math.cos(a)*ll*.6,y+math.sin(a)*ll*.6),(x+math.cos(a+.06)*ll,y+math.sin(a+.06)*ll)],c,w,w*.62)
def arm(k,sx,sy,a1,a2,c,l1=230,l2=210,w=26,n=8,sp=138):
    """angles in degrees, 90 = down, 0 = right"""
    ex,ey=sx+math.cos(math.radians(a1))*l1,sy+math.sin(math.radians(a1))*l1; hx,hy=ex+math.cos(math.radians(a2))*l2,ey+math.sin(math.radians(a2))*l2; k.line([(sx,sy),(ex,ey),(hx,hy)],c,w,w*.62); hand(k,hx,hy,a2,n,c,spread=sp)
# arm poses: (left a1,a2 , right a1,a2)
ARMS=dict(still=(98,92,82,88),lean=(128,60,52,20),reachL=(140,128,118,136),reachR=(62,44,40,52),awe=(212,262,-32,-82),hide=(118,-70,62,250))
SH=290   # shoulder height above top of canvas: neck at y 250, ground 1130
def body(k,kind):
    g=GX
    # what they are painted with belongs to plants, fish and trees, and to no people on earth
    if kind=='A':    # a leaf with shoulders: one midrib, veins that climb
        k.shape([(g-96,268),(g-40,252),(g+40,252),(g+96,268),(g+104,420),(g+84,640),(g+52,900),(g+22,1100),(g,1132),(g-22,1100),(g-52,900),(g-84,640),(g-104,420)],OC); k.line([(g,268),(g+5,560),(g,1100)],WH,10,4)
        for i in range(8):
            y=430+i*82; w=88-i*9.5
            for s in(-1,1): yy=y+(18 if s>0 else 0); k.line([(g,yy),(g+s*w*.5,yy-34),(g+s*w*.94,yy-88)],WH,7,3)
    if kind=='B':    # a long dark fish: scales
        k.shape([(g-62,262),(g+62,262),(g+80,420),(g+72,700),(g+40,960),(g+30,1040),(g+66,1130),(g,1096),(g-66,1130),(g-30,1040),(g-40,960),(g-72,700),(g-80,420)],DK)
        for i in range(12):
            y=318+i*56; w=[62,68,72,72,71,69,66,62,56,50,43,36][i]; n=3 if i%2 else 4 if i<9 else 2; q=2*w/n
            for m in range(n): x=g-w+q*(m+.5); k.line([(x+q*.5*math.cos(a),y+30*math.sin(a)) for a in np.linspace(math.pi,0,9)],WH,6,6)
        for s in(-1,1): k.line([(g+s*12,1046),(g+s*50,1118)],WH,5,3)
    if kind=='C':    # a bell of a robe with one climbing vine
        k.shape([(g-60,262),(g+60,262),(g+88,560),(g+112,1000),(g+118,1124),(g+58,1104),(g,1128),(g-58,1104),(g-118,1124),(g-112,1000),(g-88,560)],RD); st=[(g+math.sin(i*.52)*(16+i*2.6),1080-i*41) for i in range(19)]; k.line(st,WH,10,5)
        for i in range(2,17,3):
            x,y=st[i]; s=1 if (i//3)%2 else -1; R=21+(17-i)*1.5; k.line([(x,y)]+[(x+s*(R*1.15)+math.cos(a)*R*(1-a/9.5)*-s,y-R*.6-math.sin(a)*R*(1-a/9.5)) for a in np.linspace(0,7.6,18)],WH,7,3)
    if kind=='D':    # two onions, one on the other, and small feet
        k.shape([(g-86,264),(g+86,264),(g+96,360),(g+70,500),(g+24,600),(g+70,700),(g+84,820),(g+60,960),(g+42,1126),(g+12,1126),(g+10,1000),(g-10,1000),(g-12,1126),(g-42,1126),(g-60,960),(g-84,820),(g-70,700),(g-24,600),(g-70,500),(g-96,360)],OC)
        for cy,b,a in((400,170,78),(808,170,68)):
            for f in(.92,.62,.30): 
                for s in(-1,1): k.line([(g+s*a*f*math.sin(u),cy-b*math.cos(u)*(.96 if f>.9 else .9)) for u in np.linspace(.12,3.02,9)],DK,8,5)
def fig(kind,pose,seed,n):
    k=Ink(seed); a=ARMS[pose]; c={'A':OC,'B':DK,'C':RD,'D':OC}[kind]; sx={'A':90,'B':64,'C':62,'D':82}[kind]
    k.line([(GX,262),(GX,190)],c,34); body(k,kind); arm(k,GX-sx,286,a[0],a[1],c,n=n); arm(k,GX+sx,286,a[2],a[3],c,n=n+(kind=='B')); k.out(f'fig{kind}_{pose}',seed=seed)
for kind,s,n in (('A',1,7),('B',2,8),('C',3,7),('D',4,9)):
    for p in ARMS: fig(kind,p,s*10,n)
# heads: 300x300, centre 150,150, r 96. Eyes slide round the ball
def head(kind,look,seed):
    k=Ink(seed,300,300); r=96; g=150; c={'A':OC,'B':DK,'C':RD,'D':OC}[kind]; yaw,pit=dict(shut=(0,0),dl=(-.62,.34),dr=(.62,.34),d=(0,.55),ul=(-.55,-.42),ur=(.55,-.42),u=(0,-.6))[look]; mx,my=g+yaw*r*.55,g+pit*r*.6
    q=lambda deg:((deg+180)%360)-180
    def rad(d):      # d: degrees from straight up. a bulb, an owl's tufts, a flower, an acorn
        if kind=='A': return r*(1+.40*math.exp(-(q(d-yaw*14)/19)**2)-.05*math.cos(math.radians(2*d)))
        if kind=='B': return r*(1+sum(.42*math.exp(-(q(d-s*40-yaw*16)/11)**2) for s in(-1,1)))
        if kind=='C': return r*(.98+.17*abs(math.cos(math.radians((d-yaw*24)*4.5))))
        return r*(1.0+.06*math.cos(math.radians(2*d)))
    ed=lambda f:[(g+math.sin(math.radians(d))*rad(d)*f,g-math.cos(math.radians(d))*rad(d)*f) for d in range(0,360,4)]
    if kind=='A':
        x0,y0=g+yaw*22,g-r*1.36
        for s in(-1,1): k.line([(x0,y0),(x0+s*20,y0-16),(x0+s*38,y0-8)],c,12,4)
    if kind=='D': k.line([(g+yaw*24,g-r),(g+yaw*24+10,g-r-34)],DK,15,11)
    k.shape(ed(1.),c); pp=ed(.965); k.line(pp+pp[:2],WH if kind!='A' else RD,6)
    if kind=='D':    # the cap of the acorn
        cap=[(g+math.sin(math.radians(d))*r*1.05,g-math.cos(math.radians(d))*r*1.06) for d in range(-68,69,8)]; low=[(g+x*r*.97,g-r*.40+(1-x*x)*-r*.02+yaw*x*6) for x in np.linspace(1,-1,9)]; k.shape(cap+low,DK)
        for i in range(-3,4): k.line([(g+i*24+yaw*16,g-r*.46),(g+i*17+yaw*22,g-r*.93)],OC,5,4)
    if kind=='B':
        for s in(-1,1): k.line([(mx+s*64,my-34),(mx+s*42,my-50),(mx+s*18,my-56)],WH,8,5)
    if kind=='C':
        for d in range(0,360,40): a=math.radians(d+20+yaw*24); k.line([(g+math.sin(a)*r*.80,g-math.cos(a)*r*.80),(g+math.sin(a)*r*.98,g-math.cos(a)*r*.98)],WH,6,3)
    mo=[(mx-22,my+60),(mx-8,my+53),(mx+8,my+53),(mx+22,my+60)] if look!='shut' else [(mx-15,my+56),(mx,my+58),(mx+15,my+56)]; k.line(mo,WH if kind in'BC' else DK,8,7)      # one small worried mouth
    for s in(-1,1):
        ex=mx+s*38*(1-abs(yaw)*.28)+(4*s if 0 else 0); ey=my-(8 if kind!='D' else -2); sq=1-.45*max(0,s*yaw) 
        if look=='shut': k.line([(ex-19,ey+2),(ex,ey+7),(ex+19,ey+2)],WH,8)
        else: k.ell(ex,ey,28*sq,29,WH); k.ell(ex+yaw*13*sq,ey+pit*13,12*sq,13,(.10,.08,.08)); k.ell(ex,ey,28*sq,29,(.2,.14,.14),5)
    k.out(f'head{kind}_{look}',flake=.33 if look=='shut' else .25,seed=seed)
for kind,s in zip('ABCD',(31,32,33,34)):
    for l in('shut','dl','dr','d','ul','ur','u'): head(kind,l,s)
# blown hand stencils, too many fingers
for i in range(5):
    h=w=300; k=Ink(60+i,w,h); n=[6,7,6,8,7][i]; k.line([(150,290),(150,190)],WH,58,50); k.ell(150,175,40,44,WH)
    for j in range(n): a=math.radians(-90-62+124*j/(n-1)); l=[92,104,98,88,100][i]*(1-.22*abs(j/(n-1)-.5)*2); k.line([(150+math.cos(a)*26,170+math.sin(a)*26),(150+math.cos(a)*l,170+math.sin(a)*l)],WH,17,13)
    m=blur(k.a[...,3].astype(np.float32)/255,1.6); m=np.clip((m-.35)*3,0,1); yy,xx=np.mgrid[0:h,0:w]; d=np.hypot((xx-150)/1.0,(yy-155)/1.08); sp=ss(148,70,d+34*(noise(h,w,40,70+i,3)-.5)*2); sp*=ss(.30,.62,noise(h,w,4,80+i,2)*.6+.5*sp); c=[OC,RD,DK,OC,RD][i]; wr(C+f'stencil{i}.png',np.ones((h,w,3))*np.array(c)/2.5,np.clip(sp*(1-m)*.92,0,1))

if len(sys.argv)>1:
    S=np.zeros((1000,2300,3),np.float32)+.55
    for i,kd in enumerate('ABCD'):
        for (n,x,y,sc) in ((f'fig{kd}_still',i*560,150,.6),(f'fig{kd}_hide',i*560+270,150,.6),(f'head{kd}_dl',i*560+300-128+8,85+0,.85),(f'head{kd}_shut',i*560+300-128+278,85,.85)):
            b=cv2.imread(C+n+'.png',cv2.IMREAD_UNCHANGED).astype(np.float32)/255; b=cv2.resize(b,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA)[:,:2300-x]; b=b[:1000-y]; a=b[...,3:]; q=S[y:y+b.shape[0],x:x+b.shape[1]]; q[:]=q*(1-a)+q*b[...,2::-1]*2.5*a
    cv2.imwrite(sys.argv[1],(np.clip(S,0,1)[...,::-1]*255).astype(np.uint8))
