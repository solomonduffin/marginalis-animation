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
    if kind=='A':    # broad shoulders, white ribs
        k.shape([(g-96,268),(g-40,252),(g+40,252),(g+96,268),(g+92,420),(g+74,640),(g+56,900),(g+48,1118),(g+10,1130),(g+4,1000),(g-4,1000),(g-12,1130),(g-48,1118),(g-60,900),(g-76,640),(g-94,420)],OC)
        for i in range(9): y=330+i*46; w=78-i*4; k.line([(g-w,y),(g-10,y+20)],WH,7,4); k.line([(g+w,y),(g+10,y+20)],WH,7,4)
        k.line([(g,280),(g,760)],WH,8,5); k.line([(g-94,272),(g-92,420),(g-60,900),(g-50,1110)],WH,5); k.line([(g+94,272),(g+92,420),(g+58,900),(g+50,1110)],WH,5)
    if kind=='B':    # very long, dark, dotted
        k.shape([(g-62,262),(g+62,262),(g+74,420),(g+66,700),(g+46,1000),(g+40,1130),(g-40,1130),(g-46,1000),(g-66,700),(g-74,420)],DK)
        for i in range(15):
            y=300+i*54; w=58-i*1.6
            for j in range(4): k.dot(g+(j-1.5)*w*.55+k.r.normal(0,3),y+k.r.normal(0,5),6.5,WH)
        k.line([(g-66,266),(g-76,420),(g-68,700),(g-42,1126)],RD,9); k.line([(g+66,266),(g+76,420),(g+68,700),(g+42,1126)],RD,9)
    if kind=='C':    # striped robe
        k.shape([(g-60,262),(g+60,262),(g+88,560),(g+104,1000),(g+96,1124),(g-96,1124),(g-104,1000),(g-88,560)],RD)
        for i in range(7): x=(i-3)/3; k.line([(g+x*46,290),(g+x*70,600),(g+x*88,1100)],WH if i%2 else OC,8,6)
        k.line([(g-98,1010),(g+98,1010)],DK,14); k.line([(g-94,1050),(g+94,1050)],WH,7)
    if kind=='D':    # wasp waist, two legs
        k.shape([(g-86,264),(g+86,264),(g+70,430),(g+26,600),(g+56,760),(g+50,960),(g+44,1126),(g+14,1126),(g+16,900),(g,800),(g-16,900),(g-14,1126),(g-44,1126),(g-50,960),(g-56,760),(g-26,600),(g-70,430)],DK if 0 else OC)
        for i in range(5): k.line([(g-72+i*7,310+i*48),(g,336+i*52),(g+72-i*7,310+i*48)],DK,10,8)
        k.line([(g-52,770),(g,800),(g+52,770)],WH,9); 
        for i in range(5): k.dot(g-30+i*15,720,6,WH)
def fig(kind,pose,seed,n):
    k=Ink(seed); a=ARMS[pose]; c={'A':OC,'B':DK,'C':RD,'D':OC}[kind]; sx={'A':90,'B':64,'C':62,'D':82}[kind]
    k.line([(GX,262),(GX,190)],c,34); body(k,kind); arm(k,GX-sx,286,a[0],a[1],c,n=n); arm(k,GX+sx,286,a[2],a[3],c,n=n+(kind=='B')); k.out(f'fig{kind}_{pose}',seed=seed)
for kind,s,n in (('A',1,7),('B',2,8),('C',3,7),('D',4,9)):
    for p in ARMS: fig(kind,p,s*10,n)
# heads: 300x300, centre 150,150, r 96. Eyes slide round the ball
def head(kind,look,seed):
    k=Ink(seed,300,300); r=96; g=150; c={'A':OC,'B':DK,'C':RD,'D':OC}[kind]; yaw,pit=dict(shut=(0,0),dl=(-.62,.34),dr=(.62,.34),d=(0,.55),ul=(-.55,-.42),ur=(.55,-.42),u=(0,-.6))[look]; mx,my=g+yaw*r*.55,g+pit*r*.6
    if kind=='A':
        for i in range(17): a=math.radians(-200+i*13.75+yaw*16); k.line([(g+math.cos(a)*r,g+math.sin(a)*r),(g+math.cos(a)*(r+30+6*(i%2)),g+math.sin(a)*(r+30+6*(i%2)))],c,7,4)
    if kind=='B':
        for s in(-1,1): k.line([(g+s*30+yaw*20,g-r*.9),(g+s*46+yaw*34,g-r-22),(g+s*30+yaw*50,g-r-44)],c,9,5)
    if kind=='D':
        for s in(-1,0,1): k.line([(g+s*34+yaw*24,g-r*.92),(g+s*50+yaw*30,g-r-38)],c,8,8); k.dot(g+s*50+yaw*30,g-r-40,9,WH)
    k.ell(g,g,r,r*1.04,c); k.ell(g,g,r-3,r*1.04-3,WH if kind!='A' else RD,8 if kind!='B' else 6)
    # a line of paint down the face turns with it
    k.line([(g+yaw*30,g-r*.92),(mx,my-40),(mx,my+18)],WH if kind in'BC' else DK,8,6)
    if kind in'CD': k.line([(g-r*.8,my+52),(mx,my+62),(g+r*.8,my+52)],DK if kind=='D' else WH,8)
    else:
        for i in range(5): k.dot(mx+(i-2)*17*(1-abs(yaw)*.3),my+58-abs(i-2)*3,5.5,WH)
    for s in(-1,1):
        ex=mx+s*38*(1-abs(yaw)*.28)+(4*s if 0 else 0); ey=my-8; sq=1-.45*max(0,s*yaw) 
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
