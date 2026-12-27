"""version 3, repairs of round 2: the lady's raised forearm and hand as one drawing (her painted sleeve and its white lining stay where they are), her eyes to the bridge, a darker hull, the green scrap beside the flute player,
the fingers that hold the falconer's hat.   No graphics card.   python scenes/s21/bake12.py"""
import os,sys,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib21 import *
import skia
r=np.random.RandomState(12); V=lambda *p: np.array(p,float); col=lambda c,al=1.: skia.Color4f(c[0]/255,c[1]/255,c[2]/255,al)
def canvas(n,d=C):
    a=np.asarray(Image.open(d+n+'.png').convert('RGBA')).astype(np.float32); j=json.load(open(d+n+'.json')); c=np.zeros((PH,PW,4),np.float32); y,x=j['y'],j['x']; h=min(a.shape[0],PH-y); w=min(a.shape[1],PW-x); c[y:y+h,x:x+w]=a[:h,:w]; return c[...,:3],c[...,3]/255
def path(P,close=True):
    q=skia.Path(); P=[np.array(p,float) for p in P]; n=len(P); q.moveTo(*map(float,P[0]))
    for i in range(n if close else n-1):
        g=lambda k: P[k%n] if close else P[max(0,min(n-1,k))]; b=g(i)+(g(i+1)-g(i-1))/6; c=g(i+1)-(g(i+2)-g(i))/6; q.cubicTo(*map(float,(*b,*c,*g(i+1))))
    if close: q.close()
    return q
class Pen:
    """drawn six times too large and brought down; origin at (ox,oy)"""
    def __init__(s,w,h,ox,oy,Q=6): s.w,s.h,s.Q=w,h,Q; s.buf=np.zeros((h*Q,w*Q,4),np.uint8); s.sf=skia.Surface(s.buf); s.c=s.sf.getCanvas(); s.c.scale(Q,Q); s.c.translate(ox,oy)
    def fill(s,p,c,al=1.): s.c.drawPath(p if isinstance(p,skia.Path) else path(p),skia.Paint(AntiAlias=True,Color4f=col(c,al)))
    def line(s,P,c,w,al=1.): s.c.drawPath(path(P,False),skia.Paint(AntiAlias=True,Color4f=col(c,al),Style=skia.Paint.kStroke_Style,StrokeWidth=float(w),StrokeCap=skia.Paint.kRound_Cap))
    def clip(s,P): s.c.save(); s.c.clipPath(path(P),doAntiAlias=True)
    def done(s,name,soft=.7,grain=.035):
        b=s.buf.astype(np.float32); b[...,:3]*=b[...,3:]/255; b=b.reshape(s.h,s.Q,s.w,s.Q,4).mean((1,3)); b=b[...,[2,1,0,3]] if skia.kN32_ColorType==skia.kBGRA_8888_ColorType else b
        g=cv2.GaussianBlur(r.normal(0,1,(s.h,s.w)).astype(np.float32),(0,0),1.); b[...,:3]*=(1+grain*g/g.std())[...,None]
        w=cv2.GaussianBlur(r.normal(0,1,(s.h,s.w,2)).astype(np.float32),(0,0),4); w=w/w.std()*.7; Y,X=np.mgrid[0:s.h,0:s.w].astype(np.float32); b=cv2.GaussianBlur(cv2.remap(b,X+w[...,0],Y+w[...,1],cv2.INTER_LINEAR),(0,0),soft); al=b[...,3:]
        Image.fromarray(np.dstack([np.clip(b[...,:3]*255/np.maximum(al,1),0,255),al[...,0]]).astype(np.uint8)).save(C+name+'.png')
SK,SKL,SKM,SKD,INK=(204,164,126),(232,202,166),(176,130,98),(134,90,68),(78,46,40)
PK,PKL,PKD,PKX,GOLD=(184,88,102),(206,134,140),(150,50,72),(106,32,50),(206,172,106)
# --- forearm and hand, straight up; origin = the elbow (92,212) of a 184 x 230 sheet
def arm(spread,name):
    p=Pen(184,240,92,215)
    # the wide sleeve has slipped down: first its white lining behind the arm
    p.fill([(-31,-58),(-14,-70),(12,-70),(31,-55),(20,-43),(-18,-44)],(168,160,146)); [p.line([(x,-67+abs(x)*.12),(x*1.02,-46)],((206,200,186),(118,108,100))[i%2],1.5,.6) for i,x in enumerate(range(-24,28,4))]
    # the bones of the drawing: forearm, palm, four fingers, thumb: one outline
    fore=[(-15,-30),(-14,-62),(-10,-92),(-9,-112),(-13,-122),(-18,-136),(-18,-150),(18,-151),(19,-136),(15,-122),(10,-110),(11,-88),(16,-58),(17,-30)]
    F=[((-14,-146),-12*spread,30,7.4),((-5,-150),-4*spread,40,7.8),((4.6,-150),4*spread,38,7.8),((13.6,-146),13*spread,31,7.2)]
    def finger(o,deg,ln,w):
        a=np.radians(deg); d=V(np.sin(a),-np.cos(a)); n=V(-d[1],d[0]); o=V(*o); bend=n*(1.4 if deg<0 else -1.4); return [o-d*9-n*w*.5,o+d*ln*.45-n*w*.53+bend,o+d*ln*.85-n*w*.42,o+d*ln,o+d*ln*.85+n*w*.42,o+d*ln*.45+n*w*.53+bend,o-d*9+n*w*.5],o,d,n
    th=[(10,-120),(17,-130),(24,-141),(32,-155),(37.5,-160),(40,-154),(36,-142),(29,-128),(21,-114),(12,-108)]
    for P in [th,fore]: p.line(P+[P[0]],INK,2.8,.9)
    G=[finger(*f) for f in F]
    for P,*_ in G: p.line(P,INK,2.8,.9)
    p.fill(th,SK); p.fill(fore,SK)
    for (P,o,d,n),f in zip(G,F):
        p.fill(P,SK); w,ln=f[3],f[2]; p.line([o+d*2-n*w*.24,o+d*ln*.5-n*w*.24,o+d*ln*.86-n*w*.16],SKL,2.3,.85); p.line([o-d*2+n*w*.36,o+d*ln*.5+n*w*.40,o+d*ln*.86+n*w*.28],SKM,2.,.9)
        for u in(.34,.66): p.line([o+d*ln*u-n*w*.34,o+d*(ln*u+.7),o+d*ln*u+n*w*.36],SKD,1.,.7)
    for (P,o,d,n),f in zip(G[:-1],F[:-1]): p.line([o+n*f[3]*.62+d*9,o+n*f[3]*.6+d*1,o+n*f[3]*.55-d*3.5],INK,1.7,.9)      # dark between the fingers, down to the palm
    p.line([(13,-122),(22,-136),(33,-155)],SKL,2.6,.7); p.line([(20,-113),(29,-128),(37,-146)],SKM,2.2,.9)
    # palm: ball of the thumb, two lines, a shadow side to the right (the light comes from the left)
    p.clip(fore); 
    p.line([(15,-46),(12,-84),(9,-110),(13,-124)],SKM,7,.55)
    for i in range(16): y=r.uniform(-128,-60); x=r.uniform(4,12); p.line([(x,y),(x+.6,y+9),(x+1.6,y+18)],(SKM,SKD)[i%4==0],1.2,.4)
    for i in range(16): y=r.uniform(-140,-60); x=r.uniform(-13,-3); p.line([(x,y),(x-.4,y+8),(x-1,y+16)],SKL,1.6,.45)
    p.line([(7,-116),(5,-128),(9,-139),(17,-142)],SKD,1.4,.8); p.line([(-15,-139),(-4,-141),(9,-146)],SKD,1.2,.7); p.line([(-9,-113),(0,-111),(9,-112)],SKD,1.3,.6); p.line([(12,-104),(13,-80),(17,-50)],SKD,3.,.55); p.c.restore()
    for y0 in(-60,-54,-48): p.line([(-15,y0),(0,y0+5),(17,y0+1)],SKD,3.,.35)      # the shade of the sleeve on the arm
    # the sleeve in front: a soft bell, its white edge broken by the folds
    B=[(-36,26),(-37,0),(-35,-28),(-31,-56),(-22,-49),(-13,-44),(-4,-46),(6,-41),(16,-45),(24,-49),(31,-54),(33,-30),(29,-4),(26,24),(6,40),(-20,38)]
    p.fill(B,PK); p.clip(B)
    for i in range(30): x=r.uniform(-34,-4); y=r.uniform(-46,18); p.line([(x,y),(x+r.uniform(-2,3),y+13),(x+r.uniform(-3,4),y+27)],PKL if i%3 else (218,152,154),r.uniform(1.6,3.2),.6)
    for i in range(30): x=r.uniform(4,34); y=r.uniform(-50,16); p.line([(x,y),(x-2,y+12),(x-5,y+26)],PKD if i%3 else PKX,r.uniform(1.4,2.8),.55)
    for P,w in (([(-22,-46),(-19,-26),(-24,0),(-18,24)],2.6),([(-4,-43),(-7,-20),(-1,2),(-8,24)],3.),([(15,-43),(10,-22),(13,0),(4,22)],3.2),([(-34,2),(-20,8),(-8,20)],2.6),([(27,-10),(12,2),(-2,14)],2.4)): p.line(P,PKD,w,.85); p.line([V(*q)+V(2.6,1) for q in P],PKX,1.,.6)
    for i in range(64):        # gold, short and broken, on the light side
        x=r.uniform(-32,6); y=r.uniform(-42,24); p.line([(x,y),(x+r.uniform(-1,1.6),y+r.uniform(2.5,7))],GOLD,r.uniform(.8,1.5),r.uniform(.5,.95))
    p.c.restore(); p.line([(-37,4),(-35,-28),(-31,-56)],PKX,1.8,.75); p.line([(31,-54),(33,-30),(29,-4),(27,14)],PKX,2.,.8)
    E=[(-31,-57),(-22,-50),(-13,-45),(-4,-47),(6,-42),(16,-46),(24,-50),(31,-55)]
    for a,b,w in((0,3,3.4),(2,5,4.2),(4,6,3.),(5,8,3.8)): p.line([V(*q)+V(0,r.uniform(-.6,.6)) for q in E[a:b]],(206,196,178),w,.92)
    for x,y in((-20,-49),(-12,-45),(7,-42),(17,-46),(25,-51)): p.line([(x,y-3),(x+1,y+3)],(132,112,104),1.3,.7)
    p.line([V(*q)+V(0,2.6) for q in E],PKX,1.,.5)
    p.done(name); a=np.asarray(Image.open(C+name+'.png')).copy(); y=np.arange(a.shape[0])[:,None]; a[...,3]=(a[...,3]*np.clip((243-y)/22.,0,1)).astype(np.uint8); Image.fromarray(a).save(C+name+'.png'); json.dump(dict(x=0,y=0,w=184,h=240),open(C+name+'.json','w'))
arm(1.,'lady_fore'); arm(.45,'lady_fore2')
# --- the falconer's fingers over the brim of his hat (origin 20,20)
p=Pen(40,40,20,20)
for i in range(4): x=-8.4+i*5.6; P=[(x,-9),(x+.4,-2),(x+.8,5-abs(i-1.4))]; p.line(P,INK,6.2,.95); p.line(P,SK,4.6,1.); p.line([(x-1,-8),(x-.6,2)],SKL,1.5,.8)
p.done('grip',.5); json.dump(dict(x=0,y=0,w=40,h=40),open(C+'grip.json','w'))
# --- her eyes: the old whites were too white; same pupils, up and to the left
a=np.asarray(Image.open(C+'lady_up.png').convert('RGBA')).astype(np.float32); b=np.asarray(Image.open(C+'lady_head.png').convert('RGBA')).astype(np.float32); d=np.abs(a[...,:3]-b[...,:3]).max(-1); m=a[...,:3].min(-1); wh=np.clip((m-150)/60,0,1)*(cv2.dilate((d>6).astype(np.uint8),np.ones((3,3)))>0); a[...,:3]=a[...,:3]*(1-.55*wh[...,None])+np.array([196,174,146.])*.55*wh[...,None]; Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(C+'lady_up2.png'); json.dump(json.load(open(C+'lady_up.json')),open(C+'lady_up2.json','w'))
# --- the flute player without the green scrap at his hem; the hull gets its weight (a shade that is deepest at the turn of the planks and at the waterline)
rgb,al=canvas('flut'); hsv=cv2.cvtColor(np.clip(rgb,0,255).astype(np.uint8),cv2.COLOR_RGB2HSV); m=((hsv[...,0]>68)&(hsv[...,0]<100)&(hsv[...,1]>95)&(al>.1)).astype(np.uint8); m[:1150]=0; m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3))); ys,xs=np.where(m); print('scrap',len(ys),xs.min(),xs.max(),ys.min(),ys.max()); put('flut2',rgb,al*(1-cv2.GaussianBlur(cv2.dilate(m,np.ones((7,7))).astype(np.float32),(0,0),.8)))
yy,xx=np.mgrid[0:PH,0:PW]; rgb,al=canvas('boat10'); hsv=cv2.cvtColor(np.clip(rgb,0,255).astype(np.uint8),cv2.COLOR_RGB2HSV)
h=np.asarray(Image.open(F+'m_hull.png').convert('L').resize((PW,PH))).astype(np.float32)/255; h=np.minimum(cv2.erode(cv2.morphologyEx(h,cv2.MORPH_CLOSE,np.ones((15,15))),np.ones((5,5))),al); top=np.argmax(h>.5,0).astype(np.float32); n=np.maximum((h>.5).sum(0),1); top=cv2.GaussianBlur(top[None],(0,0),6)[0]; u=np.clip((yy-top)/n,0,1); warm=((hsv[...,1]>95)&(hsv[...,2]>90)).astype(np.float32); warm=cv2.GaussianBlur(cv2.dilate(warm,np.ones((3,3))),(0,0),1.)
sh=(.10+.50*np.clip((u-.12)/.75,0,1)**.8)*h*(1-warm); sh=cv2.GaussianBlur(sh,(0,0),1.2)*(1+.12*cv2.GaussianBlur(r.normal(0,1,(PH,PW)).astype(np.float32),(0,0),3)*4); put('hullshade',np.full((PH,PW,3),(24,18,26),np.float32),np.clip(sh,0,.75))
# --- the white horse without the piece of road and the dark foot that hung below its belly
rgb,al=canvas('horse1c'); al[624:,428:]=0; al=np.minimum(al,cv2.GaussianBlur((al>.5).astype(np.float32),(0,0),.8)); put('horse1d',rgb,al)
im=Image.new('RGB',(1500,820),(110,150,110)); x=5
for n,k in(('lady_fore',3),('lady_fore2',3),('grip',4),('lady_up2',1.5),('flut2',1)):
    q=Image.open(C+n+'.png').convert('RGBA'); q=q.resize((int(q.width*k),int(q.height*k)),3); im.paste(q,(x,5),q); x+=q.width+5
im.save(F+'v3/r3_cuts.png')
