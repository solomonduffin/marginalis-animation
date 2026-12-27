"""The falcon, drawn after the painter's own bird on the glove and in his hand: warm grey-brown, small cream lights, every quill a stroke of its own, no even contour (dark strokes that break off).
9 drawings, facing right: sit (on the glove) and 8 in the air.   python scenes/s21/falcon.py  -> assets/cut/s21/fal2/POSE.png, 560 x 560, origin = centre (sit: the feet are at 0,96)"""
import skia,numpy as np,cv2,os
from PIL import Image
OUT='assets/cut/s21/fal2/'; N=560; cv2.setNumThreads(4)
BACK,DARK,MID,LIGHT,LINE,CREAM,BAR,BILL,FOOT,RED=(112,98,90),(70,58,54),(142,124,110),(214,196,166),(44,34,34),(212,194,162),(122,92,72),(178,146,84),(204,158,76),(168,48,38)
C=lambda c,a=1.: skia.Color4f(c[0]/255,c[1]/255,c[2]/255,a); V=lambda *p: np.array(p,float); unit=lambda v: v/(np.linalg.norm(v)+1e-6); perp=lambda v: V(-v[1],v[0])
def smooth(P,close=True):
    P=[np.array(p,float) for p in P]; n=len(P); p=skia.Path(); p.moveTo(*map(float,P[0]))
    for i in range(n if close else n-1):
        a,b,c,d=P[(i-1)%n] if close or i else P[0],P[i],P[(i+1)%n],P[(i+2)%n] if close or i+2<n else P[-1]; q=b+(c-a)/6; r=c-(d-b)/6; p.cubicTo(*map(float,(*q,*r,*c)))
    if close: p.close()
    return p
class Bird:
    def __init__(s,cv,seed): s.c=cv; s.r=np.random.RandomState(seed)
    def fill(s,p,col): s.c.drawPath(p,skia.Paint(AntiAlias=True,Color4f=C(col)))
    def line(s,P,col,w,a=.8): s.c.drawPath(smooth(P,False),skia.Paint(AntiAlias=True,Color4f=C(col,a),Style=skia.Paint.kStroke_Style,StrokeWidth=float(w),StrokeCap=skia.Paint.kRound_Cap))
    def vary(s,c,k=.10): q=1+s.r.uniform(-k,k); return tuple(int(max(0,min(255,v*q))) for v in c)
    def edge(s,P,w=4.2,a=.62):
        """a dark edge that swells, thins out and breaks off, as with a brush"""
        P=[np.array(p,float) for p in P]; Q=[P[i]+(P[i+1]-P[i])*u for i in range(len(P)-1) for u in np.linspace(0,1,5)[:-1]]+[P[-1]]; i=0
        while i<len(Q)-2: n=s.r.randint(3,7); s.line(Q[i:i+n+1] if i+n<len(Q) else Q[i:],LINE,s.r.uniform(.45,1.)*w,a*s.r.uniform(.7,1.)); i+=n+(s.r.rand()<.25)
    def quill(s,o,b,w,col,tip,hi,bars):
        """one feather: from o to its point b"""
        d=b-o; n=perp(unit(d)); p=smooth([o-n*w*.3,o+d*.5-n*w*.55,o+d*.88-n*w*.45,b,o+d*.90+n*w*.34,o+d*.5+n*w*.5,o+n*w*.3]); s.fill(p,s.vary(col)); s.c.save(); s.c.clipPath(p,doAntiAlias=True)
        for k in range(5): m=s.r.uniform(-.45,.45)*w; s.line([o+d*s.r.uniform(.5,.66)+n*m,o+d*.84+n*m*.9,b],tip,s.r.uniform(2.5,5),.5)
        for k in range(4): m=s.r.uniform(-.45,.45)*w; u=s.r.uniform(.1,.6); s.line([o+d*u+n*m,o+d*(u+.24)+n*m],hi if k%2 else tip,1.8,.45)
        if bars:
            for u in np.arange(.38,.92,.13): s.line([o+d*u-n*w*.5,o+d*(u+.03),o+d*u+n*w*.5],BAR,3.4,.5)
        s.c.restore(); s.line([o+d*.25-n*w*.46,o+d*.62-n*w*.5,o+d*.93-n*w*.3],hi,2.6,.85); s.line([o+d*.3+n*w*.44,o+d*.65+n*w*.48,b-d*.02],LINE,2.,.55)
    def wing(s,root0,wrist,tip,root1,under=False,nf=15):
        """root0 front of the root, wrist, tip, root1 back of the root. Long primaries from the hand, shorter ones along the arm, two rows of coverts, a round shoulder"""
        r0,w,t,r1=V(*root0),V(*wrist),V(*tip),V(*root1); ctl=w*.30+r1*.70; base,tipc,hi=(CREAM,MID,(232,218,190)) if under else (BACK,DARK,LIGHT); np_=8; F=[]
        for i in range(nf):
            u=(i+.15)/(nf-1+.3); b=(1-u)**2*t+2*u*(1-u)*ctl+u*u*r1; o=w+(t-w)*.34*(1-i/np_) if i<np_ else w+(r0-w)*((i-np_+.5)/(nf-np_)); F.append((o,b))
        E=[f[1] for f in F]; sp=np.mean([np.linalg.norm(E[i+1]-E[i]) for i in range(nf-1)])
        for i,(o,b) in enumerate(F): s.quill(o,b+unit(b-o)*(9 if i<np_ else 3)*(1 if i%2 else .6),max(15,sp*1.45),base if not (under and i<2) else MID,tipc,hi,under or i>=np_)
        for row,(u0,ln) in enumerate(((.50,.24),(.30,.22),(.12,.2))):       # coverts, short round feathers like tiles
            for i,(o,b) in enumerate(F):
                d=b-o; a=o+d*u0*(1. if i>=np_ else .72)-d*.10; e=a+d*ln*(1. if i>=np_ else .7); n=perp(unit(d)); q=max(13,sp*1.25)*.5; p=smooth([a-n*q*.7,(a+e)/2-n*q,e-n*q*.4,e+n*q*.4,(a+e)/2+n*q,a+n*q*.7]); s.fill(p,s.vary(MID if row<2 else BACK,.12) if not under else s.vary(CREAM,.07)); s.line([a+(e-a)*.6-n*q*.8,e-n*q*.3,e+n*q*.3,a+(e-a)*.6+n*q*.8],hi,2.2,.75); s.line([a,a+(e-a)*.7],DARK if not under else BAR,3.,.5)
        L=[r0,r0+(w-r0)*.5+unit(w-t)*3,w+unit(w-(t+r1)/2)*4,w+(t-w)*.5+unit(w-r1)*3,t]; s.line(L[:4],BACK if not under else CREAM,13,1.); s.line([r0+(w-r0)*.1,w,w+(t-w)*.35],hi,4.,.7)
        for q in range(22):
            u=s.r.uniform(0,1); a=r0+(w-r0)*u if s.r.rand()<.6 else w+(t-w)*u*.45; o=unit((t+r1)/2-w)*s.r.uniform(7,20); s.line([a,a+o],(hi,DARK,MID)[s.r.randint(3)],2.8,.6)
        s.edge(L,4.6); s.edge([f[1] for f in F],2.4,.35)
    def tail(s,a,b,sp):
        a,b=V(*a),V(*b); d=b-a; n=perp(unit(d))
        for j in(-1,1,-.66,.66,-.33,.33,0): s.quill(a+n*j*7,b+n*j*sp-d*.04*abs(j),max(11,sp*.55),MID if j else BACK,DARK,LIGHT,True)
        for j in(-1,1): s.edge([a+n*j*11,a+d*.6+n*j*sp*.9,b+n*j*(sp+4)],3.2,.5)
    def feet(s,x,y,open_=False,jess=(-60,26)):
        for dx in(-10,8):
            q=V(x+dx,y); s.line([q-V(-6,20),q],FOOT,7,1.)
            for e in((13,5),(9,12),(-7,9)): s.line([q,q+V(*e)*(1.35 if open_ else .8)],FOOT,4.,1.); s.line([q+V(*e)*(1.3 if open_ else .8),q+V(*e)*(1.6 if open_ else 1.)+V(0,3)],LINE,2.6,.9)
            s.line([q-V(0,3),q+V(jess[0]*.45,jess[1]*.8+dx*.3),q+V(jess[0],jess[1]+dx*.6)],RED,4.2,.95)
    def head(s,h):
        """profile: a flat crown, a hooked bill, the dark cheek stripe, a dark eye with a small light"""
        hp=smooth([h+V(-30,4),h+V(-22,-12),h+V(-4,-21),h+V(14,-17),h+V(25,-6),h+V(22,8),h+V(6,19),h+V(-18,20)]); s.fill(hp,CREAM); s.c.save(); s.c.clipPath(hp,doAntiAlias=True); s.fill(smooth([h+V(-36,10),h+V(-26,-18),h+V(0,-30),h+V(30,-16),h+V(27,-3),h+V(4,-1),h+V(-14,4)]),DARK); s.line([h+V(7,-3),h+V(5,8),h+V(0,18)],DARK,9,1.)
        for i in range(9): s.line([h+V(-22+i*5,-15+abs(i-4)),h+V(-27+i*5,-4)],(BACK,MID,LIGHT)[i%3],2.6,.6)
        s.c.restore(); s.edge([h+V(-30,4),h+V(-22,-13),h+V(-4,-22),h+V(14,-18),h+V(24,-8)],3.6,.7); s.fill(smooth([h+V(20,-9),h+V(30,-6),h+V(35,1),h+V(33,10),h+V(28,6),h+V(20,6)]),BILL); s.line([h+V(29,-6),h+V(35,1),h+V(33,10)],LINE,3.,.8); s.line([h+V(22,3),h+V(31,5)],LINE,2.2,.7)
        e=h+V(9,-7); s.c.drawCircle(*map(float,e),6.6,skia.Paint(AntiAlias=True,Color4f=C((206,160,84)))); s.c.drawCircle(*map(float,e),5.2,skia.Paint(AntiAlias=True,Color4f=C((20,14,16)))); s.c.drawCircle(*map(float,e+V(-1.6,-1.8)),1.5,skia.Paint(AntiAlias=True,Color4f=C((250,240,220))))
    def trunk(s,B,front,spots):
        p=smooth(B); s.fill(p,BACK); s.c.save(); s.c.clipPath(p,doAntiAlias=True); s.fill(smooth(front),CREAM); s.r2=s.r
        for x,y in spots: s.line([(x-6,y-1),(x,y+3),(x+6,y-1)],BAR,3.2,.75)
        for i in range(40): x,y=s.r.uniform(-90,80),s.r.uniform(-40,44); s.line([(x+9,y-2),(x-9,y+2)],((255,246,222),MID,DARK,LIGHT)[s.r.randint(4)],2.4,.35)
        s.c.restore(); s.edge(B+[B[0]],4.4,.6)
    def body(s,hy=-22,hx=84):
        s.trunk([(70,-26),(76,2),(46,33),(-8,34),(-62,14),(-80,0),(-40,-20),(14,-32)],[(96,-12),(90,40),(40,48),(-30,48),(-84,16),(-30,10),(30,-4)],[(s.r.uniform(-60,72),s.r.uniform(2,32)) for _ in range(30)]); s.head(V(hx,hy))
def pose(b,n):
    T0,T1=(-66,4),(-168,10); c=b.c
    if n=='up': b.wing((44,-22),(92,-112),(18,-262),(0,-20),True); b.tail(T0,T1,17); b.body(); b.wing((30,-18),(22,-124),(-88,-246),(-40,-10),True)
    elif n=='half': b.wing((46,-22),(108,-88),(70,-226),(2,-20),True); b.tail(T0,T1,19); b.body(); b.wing((34,-14),(20,-92),(-134,-176),(-42,-6),True)
    elif n=='mid': b.wing((48,-20),(112,-56),(128,-164),(6,-20)); b.tail(T0,T1,21); b.body(); b.wing((38,-10),(40,44),(-120,112),(-46,4))
    elif n=='down': b.wing((52,0),(98,62),(74,186),(12,8)); b.tail(T0,(-168,20),17); b.body(-26); b.wing((40,-14),(52,84),(-52,234),(-40,8))
    elif n=='stoop': b.wing((40,-22),(72,-74),(-110,-122),(-16,-18)); b.tail(T0,(-170,4),13); b.body(-16,88); b.wing((42,-14),(56,34),(-158,58),(-48,2))
    elif n=='bank': b.wing((44,-20),(96,-108),(6,-256),(-26,-16)); b.tail((-64,2),(-160,18),40); b.body(-20); b.wing((38,2),(34,80),(-98,214),(-40,12),True)
    elif n=='flare': c.save(); c.rotate(-48); b.wing((46,-20),(74,-112),(-26,-248),(-8,-18),True); b.tail((-62,4),(-154,30),44); b.body(8,82); b.wing((26,-14),(-10,-118),(-136,-216),(-44,-6),True); c.restore(); b.feet(8,33,True,(-14,46))
    elif n=='throw': c.save(); c.rotate(-30); b.wing((46,-22),(86,-116),(6,-262),(0,-18),True); b.tail((-62,6),(-162,22),26); b.body(); b.wing((28,-16),(6,-122),(-116,-232),(-42,-8),True); c.restore(); b.feet(0,56,False,(-26,44))
    elif n=='sit':
        b.tail((-46,62),(-104,166),15); b.feet(0,96,False,(-26,40)); b.trunk([(22,-76),(48,-30),(46,26),(18,74),(-22,80),(-52,48),(-44,-20),(-18,-70)],[(60,-90),(70,30),(24,90),(-10,86),(4,20),(2,-40)],[(b.r.uniform(2,46),b.r.uniform(-40,70)) for _ in range(24)]); b.wing((-10,-62),(24,-34),(-88,134),(-44,10),nf=11); b.head(V(8,-92))
    if n in('up','half','mid'): b.feet(-34,38,False,(-74,20))
NAMES=('sit','throw','up','half','mid','down','stoop','bank','flare')
def make():
    os.makedirs(OUT,exist_ok=True); S=2; sh=Image.new('RGB',(5*340,2*340),(128,150,132))
    for i,n in enumerate(NAMES):
        a=np.zeros((N*S,N*S,4),np.uint8); su=skia.Surface(a); cv=su.getCanvas(); cv.scale(S,S); cv.translate(N/2,N/2); pose(Bird(cv,i+3),n); b=a.astype(np.float32); b[...,:3]*=b[...,3:]/255; b=b.reshape(N,S,N,S,4).mean((1,3)); b=b[...,[2,1,0,3]] if skia.kN32_ColorType==skia.kBGRA_8888_ColorType else b
        r=np.random.RandomState(i+40); g=cv2.GaussianBlur(r.normal(0,1,(N,N)).astype(np.float32),(0,0),2.2); g2=cv2.resize(r.normal(0,1,(40,40)).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC); b[...,:3]*=(1+.10*g/g.std()+.08*g2)[...,None]
        w=cv2.GaussianBlur(r.normal(0,1,(N,N,2)).astype(np.float32),(0,0),5); w=w/w.std()*2.; Y,X=np.mgrid[0:N,0:N].astype(np.float32); b=cv2.GaussianBlur(cv2.remap(b,X+w[...,0],Y+w[...,1],cv2.INTER_LINEAR),(0,0),1.5); al=b[...,3:]; rgb=b[...,:3]*255/np.maximum(al,1); o=np.dstack([np.clip(rgb,0,255),al[...,0]]).astype(np.uint8); im=Image.fromarray(o); im.save(OUT+n+'.png'); im=im.resize((340,340),Image.LANCZOS); sh.paste(im,(i%5*340,i//5*340),im)
    sh.save('assets/cut/_inputs/s21/v3/falcon2.png')
if __name__=='__main__': make()
