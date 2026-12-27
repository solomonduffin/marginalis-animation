"""version 3, repairs of round 1: the falconer's hat loose and his hair under it; clean ground beside barn and trees where riders had covered the painting; a rounder cuff for the lady.
No graphics card.   python scenes/s21/bake11.py"""
import os,sys,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib21 import *
import skia
def canvas(n,d=C):
    a=np.asarray(Image.open(d+n+'.png').convert('RGBA')).astype(np.float32); j=json.load(open(d+n+'.json')); c=np.zeros((PH,PW,4),np.float32); y,x=j['y'],j['x']; h=min(a.shape[0],PH-y); w=min(a.shape[1],PW-x); c[y:y+h,x:x+w]=a[:h,:w]; return c[...,:3],c[...,3]/255
r=np.random.RandomState(11)
def down(buf,H,W,Q): b=buf.astype(np.float32); b[...,:3]*=b[...,3:]/255; return b.reshape(H,Q,W,Q,4).mean((1,3))      # a surface over an array keeps its colours unmultiplied
# --- the hat, and the head without it
rgb,a=canvas('r1_head'); hat=poly([(370,280),(500,280),(500,330),(489,333),(482,344),(474,343),(468,335),(456,327),(437,323),(415,324),(403,329),(398,339),(390,339),(383,331),(370,325)],.6)*a; put('r1_hat',rgb,hat)
under=np.zeros((PH,PW),np.uint8); cv2.ellipse(under,(438,327),(43,13),4,0,360,255,-1,cv2.LINE_AA); under=cv2.GaussianBlur(under.astype(np.float32)/255,(0,0),.8); ur=np.full((PH,PW,3),(34,28,32),np.float32); ur+=r.normal(0,5,(PH,PW,1)); put('r1_hatoff',over(ur,rgb,hat),1-(1-under)*(1-hat))      # in his hand one sees into it
X0,Y0,W,H,Q=360,280,150,130,6; buf=np.zeros((H*Q,W*Q,4),np.uint8); sf=skia.Surface(buf); cv=sf.getCanvas(); cv.scale(Q,Q); cv.translate(-X0,-Y0)
col=lambda c,al=1.: skia.Color4f(c[0]/255,c[1]/255,c[2]/255,al)
def path(P,close=True):
    q=skia.Path(); P=[np.array(p,float) for p in P]; n=len(P); q.moveTo(*map(float,P[0]))
    for i in range(n if close else n-1):
        g=lambda k: P[k%n] if close else P[max(0,min(n-1,k))]; b=g(i)+(g(i+1)-g(i-1))/6; c=g(i+1)-(g(i+2)-g(i))/6; q.cubicTo(*map(float,(*b,*c,*g(i+1))))
    if close: q.close()
    return q
fill=lambda p,c,al=1.: cv.drawPath(p,skia.Paint(AntiAlias=True,Color4f=col(c,al)))
line=lambda P,c,w,al=1.: cv.drawPath(path(P,False),skia.Paint(AntiAlias=True,Color4f=col(c,al),Style=skia.Paint.kStroke_Style,StrokeWidth=float(w),StrokeCap=skia.Paint.kRound_Cap))
dome=path([(395,352),(397,330),(403,311),(419,300),(441,298),(462,306),(475,323),(479,348),(462,352),(440,346),(412,346)]); fill(dome,(112,68,42)); cv.save(); cv.clipPath(dome,doAntiAlias=True)
HAIR=((138,86,54),(158,106,68),(86,52,36),(122,76,48),(170,122,82))
skin=path([(402,348),(403,330),(409,318),(420,313),(431,317),(438,328),(441,348)]); fill(skin,(172,138,106))
for i in range(12): x=r.uniform(406,436); line([(x,320+r.uniform(0,6)),(x+1,331),(x,344)],((190,156,122),(150,114,86))[i%2],1.2,.4)
for i in range(150):         # loose hair from the parting, falling beside the face and into it
    u=r.uniform(0,1); s=-1 if r.rand()<.3 else 1; top=np.array([420+r.uniform(-4,4),301+r.uniform(-1,8)]); end=np.array([398+r.uniform(-3,7),350+r.uniform(-6,4)]) if s<0 else np.array([436+43*u,348+r.uniform(-6,6)]); mid=np.array([(top[0]+end[0])/2+s*(5+8*u),308+12*(1-u)+r.uniform(-3,3)]); line([top,mid,end],HAIR[r.randint(5)],r.uniform(.7,1.7),r.uniform(.45,.85))
cv.restore(); line([(396,346),(396,326),(403,308),(420,299),(442,298),(462,306),(474,322),(478,344)],(64,40,30),1.,.4)
b=down(buf,H,W,Q); b=b[...,[2,1,0,3]] if skia.kN32_ColorType==skia.kBGRA_8888_ColorType else b; al=b[...,3:]/255; c=b[...,:3]/np.maximum(al,1e-3)*(1+.05*cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(np.float32),(0,0),.9)[...,None]*2)
full=np.zeros((PH,PW,3),np.float32); fa=np.zeros((PH,PW),np.float32); full[Y0:Y0+H,X0:X0+W]=cv2.GaussianBlur(c,(0,0),.7); fa[Y0:Y0+H,X0:X0+W]=cv2.GaussianBlur(al[...,0],(0,0),.6)
low=a*(1-cv2.GaussianBlur(grow(np.clip(hat*1.5,0,1),3),(0,0),2.2)); m=1-(1-fa)*(1-low); put('r1_bare',full*(1-low[...,None])+rgb*low[...,None],m)
# --- the ground beside the barn and under the trees, as the painter left it elsewhere
lr,la=canvas('land',L); br,ba=canvas('barn'); bg=over(lr,br,ba); Image.fromarray(np.clip(bg[380:820,600:1560],0,255).astype(np.uint8)).resize((1440,660),3).save(F+'v3/ground0.png')
fix=bg.copy(); m=np.zeros((PH,PW),np.float32)
def clone(sx,sy,x,y,w,h,f,k=1.):        # painted ground (sx,sy) laid over (x,y), its colour drawn towards the place
    global m
    s=bg[sy:sy+h,sx:sx+w].copy(); e=np.zeros((h,w),np.float32); cv2.ellipse(e,(w//2,h//2),(max(1,w//2-2*f),max(1,h//2-2*f)),0,0,360,1.,-1); e=cv2.GaussianBlur(e,(0,0),f)*k; fix[y:y+h,x:x+w]=fix[y:y+h,x:x+w]*(1-e[...,None])+s*e[...,None]; m[y:y+h,x:x+w]=np.maximum(m[y:y+h,x:x+w],np.clip(e*1.5,0,1))
SPOTS=json.load(open(F+'v3/spots.json')) if os.path.exists(F+'v3/spots.json') else [(860,470,985,462,64,52,6),(860,470,1008,512,64,52,6),(860,480,1030,580,64,52,6),(840,462,965,520,80,66,7),(860,470,1000,476,76,58,8),(856,474,1032,508,60,50,7),(830,462,590,480,50,40,5)]
for s in SPOTS: clone(*s)
# --- short strokes of light and earth on the plain bank behind the river, and a few tufts: his ground has them further left
Q=3; X0,Y0,W,H=1090,560,900,220; buf=np.zeros((H*Q,W*Q,4),np.uint8); sf=skia.Surface(buf); cv=sf.getCanvas(); cv.scale(Q,Q); cv.translate(-X0,-Y0)
for i in range(120):
    x=r.uniform(1240,1960); y=r.uniform(588,684)+(x-1100)*.012; n=r.uniform(40,150); s=r.uniform(-2,2); light=r.rand()<.6; line([(x,y),(x+n*.3,y-1.5+s),(x+n*.7,y-1+s*.4),(x+n,y+s)],(204,190,166) if light else (120,106,92),r.uniform(1.2,3.6),r.uniform(.08,.22))
for i in range(30):         # tufts only where the grass begins
    x=r.uniform(1380,1950); y=r.uniform(668,700); k=.8+(y-668)/90
    for q in range(r.randint(4,8)): dx=r.uniform(-7,7)*k; line([(x+dx*.35,y),(x+dx*.6,y-5*k),(x+dx,y-r.uniform(6,12)*k)],((66,112,72),(92,136,88),(52,88,66),(128,146,100))[r.randint(4)],1.2,.5)
b=down(buf,H,W,Q); b=b[...,[2,1,0,3]] if skia.kN32_ColorType==skia.kBGRA_8888_ColorType else b; al=b[...,3]/255; c=b[...,:3]/np.maximum(al,1e-3)[...,None]
s=np.zeros((PH,PW),np.float32); s[Y0:Y0+H,X0:X0+W]=cv2.GaussianBlur(al,(0,0),.6)*(1-ba[Y0:Y0+H,X0:X0+W]); sc=np.zeros((PH,PW,3),np.float32); sc[Y0:Y0+H,X0:X0+W]=c
m2=1-(1-m)*(1-s); col2=(fix*(m*(1-s))[...,None]+sc*s[...,None])/np.maximum(m2,1e-4)[...,None]; put('landfix',col2,m2)
o=over(bg,col2,m2); Image.fromarray(np.clip(o[380:820,600:1960],0,255).astype(np.uint8)).save(F+'v3/ground1.png')
# --- the lady's cuff: one soft round fold of linen instead of a jagged one
a0=np.asarray(Image.open(F+'v3/lady_arm0.png' if os.path.exists(F+'v3/lady_arm0.png') else C+'lady_arm.png').convert('RGBA')); Image.fromarray(a0).save(F+'v3/lady_arm0.png')
a=a0.astype(np.float32); h,w=a.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); cx=39.; hand=((abs(xx-cx+.5)<10)|(yy<44))&(yy<76); keep=np.where(yy<72,hand,1.).astype(np.float32); hd=a[...,3]/255*keep*(yy<76); sl=a[...,3]/255*(yy>=68)
Q=6; buf=np.zeros((h*Q,w*Q,4),np.uint8); sf=skia.Surface(buf); cv=sf.getCanvas(); cv.scale(Q,Q); oval=lambda x,y,rx,ry: skia.Path().addOval(skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry))
fill(oval(cx,69,23,8),(206,188,162)); fill(oval(cx,68,18,5),(98,58,58)); back=down(buf,h,w,Q); buf2=np.zeros((h*Q,w*Q,4),np.uint8); sf2=skia.Surface(buf2); cv=sf2.getCanvas(); cv.scale(Q,Q); line([(17,69),(24,75),(39,78),(54,75),(61,69)],(212,196,170),5.5); line([(18,72),(26,78),(39,80.5),(52,78),(60,72)],(120,70,66),1.2,.7)
for x in range(20,60,5): line([(x,72+3*(1-abs(x-39)/20)),(x+.6,77+3*(1-abs(x-39)/20))],(160,132,112),1.1,.6)
front_=down(buf2,h,w,Q); sw=lambda b: b[...,[2,1,0,3]] if skia.kN32_ColorType==skia.kBGRA_8888_ColorType else b; back,front_=sw(back),sw(front_); o=np.zeros((h,w,4),np.float32)
for rgbp,al in((back[...,:3],back[...,3]/255),(a[...,:3]*sl[...,None],sl),(a[...,:3]*hd[...,None],hd),(front_[...,:3],front_[...,3]/255)): o[...,:3]=o[...,:3]*(1-al[...,None])+rgbp; o[...,3]=o[...,3]*(1-al)+al
Image.fromarray(np.dstack([np.clip(o[...,:3]/np.maximum(o[...,3:],1e-3),0,255),np.clip(o[...,3],0,1)*255]).astype(np.uint8)).save(C+'lady_arm2.png'); json.dump(json.load(open(C+'lady_arm.json')),open(C+'lady_arm2.json','w'))
im=Image.new('RGB',(900,520),(150,170,190))
for i,n in enumerate(('r1_hatoff','r1_bare','lady_arm2')): q=Image.open(C+n+'.png').convert('RGBA'); q=q.resize((int(q.width*2.4),int(q.height*2.4)),3); im.paste(q,(10+i*300,10),q)
im.save(F+'v3/r2_cuts.png')
