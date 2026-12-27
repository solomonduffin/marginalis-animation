"""Version 3, round 1 of repairs. Nothing old is changed; new files only (scenes 6, 7 and 18 go on using the old ones).
  assets/cut/s02/roof/   beam_v3, timber_v3, cap_v3, sparrow_*_v3, head_laugh_v3: the same drawings without the even black outline: a broken brown brush line, the grain of a painted coat, no pale rim
  assets/cut/s02/cast6/poet/head_up.png   the poet with his eyes open and raised from the page
  assets/plates/s02/town0_v3, town1_v3    the far towns, sinking into the mist instead of ending in a straight cut
  assets/plates/s02/lawn_v3.png           fine strokes of grass for the empty lawn, larger and warmer near the path, small and cool at its far edge
  .venv/Scripts/python.exe scenes/s02/bake_r9.py [check.jpg]"""
import sys,math,os,numpy as np,cv2,skia
from PIL import Image
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); sys.path[:0]=['.','scenes/s02']; cv2.setNumThreads(4)
C='assets/cut/s02/'; Q=C+'roof/'; P='assets/plates/s02/'; rd=lambda f:np.asarray(Image.open(f).convert('RGBA')).astype(np.float32)/255
def wr(f,a): Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(f)
ss=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
def noise(h,w,s,seed): q=cv2.GaussianBlur(np.random.RandomState(seed).randn(h,w).astype(np.float32),(0,0),s); return q/(q.std()+1e-6)
def hatch(h,w,ang,seed,n=15):
    k=np.zeros((n,n),np.float32); a=math.radians(ang)
    for i in range(n*3): u=(i/3.-n/2); k[int(np.clip(n/2+u*math.sin(a),0,n-1)),int(np.clip(n/2+u*math.cos(a),0,n-1))]=1
    q=cv2.filter2D(noise(h,w,.7,seed),-1,k/k.sum()); return q/(q.std()+1e-6)
def brushy(a,dark=.34,brown=(.30,.19,.13),keep=.75,ang=70,g=.07,seed=1,box=None,s=2.):
    """take the hard outline away (the colour beside it flows in) and lay it again as a broken brown stroke"""
    h,w=a.shape[:2]; rgb=a[...,:3]; al=a[...,3]; L=rgb.mean(-1); m=(L<dark)&(al>.2)
    if box is not None: b=np.zeros((h,w),bool); b[box[1]:box[3],box[0]:box[2]]=True; m&=b
    fill=cv2.inpaint((np.clip(rgb,0,1)*255).astype(np.uint8),cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8)),4,cv2.INPAINT_TELEA).astype(np.float32)/255
    ln=cv2.GaussianBlur(m.astype(np.float32),(0,0),.6)*np.clip(keep*(.72+.42*noise(h,w,s,seed)),.08,.95); o=fill*(1-ln[...,None])+np.array(brown,np.float32)*ln[...,None]
    tone=(1+g*hatch(h,w,ang,seed+5)+.5*g*hatch(h,w,ang+75,seed+9,9))[...,None]
    if box is not None: q=cv2.GaussianBlur(b.astype(np.float32),(0,0),4)[...,None]; o=rgb*(1-q)+o*q; tone=1+(tone-1)*q
    return np.dstack([np.clip(o*tone,0,1),al])
def rimless(a,col,px=7,lo=.10):
    """the pale paper rim goes down to old brown"""
    d=cv2.distanceTransform((np.pad(a[...,3],1)>.5).astype(np.uint8),cv2.DIST_L2,5)[1:-1,1:-1]; k=(1-ss(px*.5,px,d))[...,None]; return np.dstack([a[...,:3]*(1-k)+np.array(col,np.float32)*k,a[...,3]])
wr(Q+'timber_v3.png',brushy(rd(P+'timber.png'),.30,ang=4,seed=3))
wr(Q+'beam_v3.png',rimless(brushy(rd(C+'cast4/builder2/beam.png'),.30,ang=4,seed=4),(.45,.32,.22),4))
wr(Q+'cap_v3.png',rimless(rd(C+'b_cap.png'),(.27,.20,.30),7))
for i,n in enumerate(('up','mid','down','fold','sit','peck')):
    a=rd(Q+f'sparrow_{n}.png'); h,w=a.shape[:2]; o=brushy(a,.27,(.27,.17,.12),.62,ang=35,g=.08,seed=20+i,s=1.2); ys=np.where(a[...,3]>.5)[0]; v=np.clip((np.arange(h)-ys.min())/max(1,ys.max()-ys.min()),0,1)[:,None,None]; o[...,:3]*=1.05-.30*v; wr(Q+f'sparrow_{n}_v3.png',o)      # the light from above, the belly in shade
a=rd(Q+'head_laugh.png'); o=.45*a+.55*brushy(a,.30,(.30,.16,.13),.95,ang=60,g=.05,seed=31,box=(395,200,545,335),s=3); Y,X=np.mgrid[0:a.shape[0],0:a.shape[1]]; k=sum(np.exp(-(((X-x)/36.)**2+((Y-255)/30.)**2)**3) for x in(432,515)); o[...,:3]*=(1-.16*k)[...,None]; wr(Q+'head_laugh_v3.png',o)
# ---- the poet looks up ----
h=rd(C+'cast6/poet/head.png'); H,W=h.shape[:2]; b=np.zeros((H*4,W*4,4),np.uint8); s=skia.Surface(b,colorType=skia.kRGBA_8888_ColorType); c=s.getCanvas(); c.scale(4,4); ink=skia.Color(62,38,32)
def eye(x,y,r,k):
    c.save(); c.translate(x,y); c.rotate(24); p=skia.Path(); p.moveTo(-r,1); p.cubicTo(-r*.5,-r*.72*k,r*.5,-r*.78*k,r,0); p.cubicTo(r*.5,r*.62*k,-r*.5,r*.62*k,-r,1); c.drawPath(p,skia.Paint(AntiAlias=True,Color=skia.Color(226,212,190))); c.save(); c.clipPath(p,True); c.drawCircle(r*.42,-r*.10,r*.46,skia.Paint(AntiAlias=True,Color=skia.Color(66,44,34))); c.drawCircle(r*.34,-r*.24,r*.12,skia.Paint(AntiAlias=True,Color=skia.Color(230,220,205))); c.restore()
    q=skia.Path(); q.moveTo(-r,1); q.cubicTo(-r*.5,-r*.72*k,r*.5,-r*.78*k,r*1.08,1); c.drawPath(q,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=3.4,Color=ink,StrokeCap=skia.Paint.kRound_Cap)); c.restore()
eye(154,181,17,1.05); eye(208,226,13,1.05); s.flushAndSubmit(); o=cv2.resize(b.astype(np.float32),(W,H),interpolation=cv2.INTER_AREA)/255
f=h[...,:3]*(1-o[...,3:])+o[...,:3]; wr(C+'cast6/poet/head_up.png',np.dstack([f,h[...,3]]))
# ---- the far towns ----
for n in(0,1):
    a=rd(P+f'town{n}.png'); H,W=a.shape[:2]; v=np.arange(H,dtype=np.float32)[:,None]/H+.05*noise(H,W,60,n)+.012*noise(H,W,9,n+4); x=np.arange(W,dtype=np.float32)[None]/W; side=ss(0,.10,x+.02*noise(H,W,30,n+8))*ss(0,.10,1-x) if n else 1.
    low=ss(.55,.75,v); side=1-(1-side)*ss(.35,.6,v); a[...,3]*=(1-ss(.52,.90,v))*side; wr(P+f'town{n}_v3.png',a)
# ---- the lawn ----
import valley
X0,X1,Y0,Y1,K=2250.,4450.,120.,404.,1.7; W,H=int((X1-X0)*K),int((Y1-Y0)*K); b=np.zeros((H,W,4),np.uint8); s=skia.Surface(b,colorType=skia.kRGBA_8888_ColorType); c=s.getCanvas(); c.scale(K,K); c.translate(-X0,-Y0); r=np.random.RandomState(12); top=lambda x:valley.meadow_y(x)
pat=noise(60,440,3.,6); n=26000; xs=r.uniform(X0,X1,n); us=np.sort(r.uniform(0,1,n)**.8)
for x,u in zip(xs,us):
    yt=top(x)+16; y=yt+(396-yt)*u
    if y<yt: continue
    q=pat[min(59,int(u*59)),int((x-X0)/(X1-X0)*439)]
    if r.rand()>.55+.22*q: continue
    ln=(5+13*u)*r.uniform(.7,1.3); a=math.radians(-90+14*q+r.uniform(-24,24)); ex,ey=x+ln*math.cos(a),y+ln*math.sin(a); lit=r.rand()<.42; far=np.array((112,140,92)); col=np.array((168,178,74) if lit else (62,92,34)); col=col*(.35+.65*u)+far*(.65-.65*u)*(1.15 if lit else .8); p=skia.Path(); p.moveTo(x,y); p.quadTo((x+ex)/2+2*u*r.uniform(-1,1),(y+ey)/2,ex,ey)
    c.drawPath(p,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=.7+1.0*u,StrokeCap=skia.Paint.kRound_Cap,Color=skia.Color(*[int(np.clip(v+r.uniform(-9,9),0,255)) for v in col],int(255*(.30+.26*u)))))
s.flushAndSubmit(); o=b.astype(np.float32)/255; al=np.maximum(o[...,3:],1e-3); vv=np.arange(H,dtype=np.float32)[:,None]/H; hh=np.arange(W,dtype=np.float32)[None]/W; wr(P+'lawn_v3.png',np.dstack([o[...,:3]/al,o[...,3]*(1-ss(.90,1.,vv))*ss(0,.05,hh)*ss(0,.05,1-hh)]))
if len(sys.argv)>1:
    S=Image.new('RGB',(1900,1150),(140,160,120)); x=y=rh=0
    for f,z in((Q+'timber_v3.png',460),(Q+'beam_v3.png',928),(Q+'cap_v3.png',215),(Q+'sparrow_up_v3.png',180),(Q+'sparrow_sit_v3.png',180),(Q+'sparrow_fold_v3.png',180),(Q+'head_laugh_v3.png',500),(C+'cast6/poet/head_up.png',335),(P+'town0_v3.png',300),(P+'town1_v3.png',420),(P+'lawn_v3.png',1900)):
        q=Image.open(f); q.thumbnail((z,z))
        if x+q.width>1900: x=0; y+=rh+6; rh=0
        S.paste(q,(x,y),q); x+=q.width+6; rh=max(rh,q.height)
    S.save(sys.argv[1],quality=92)
