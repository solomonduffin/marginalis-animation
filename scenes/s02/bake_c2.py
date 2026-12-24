"""Round c1r2: drawings that a stranger could not read. Reads cast4/builder1, cast6/poet, bfly.png, dog4 and writes new files beside them (nothing old is changed).
  bfly_red.png            the butterfly in vermilion and gold: it must be seen on a white page
  cast6/builder1          the man in red: his head painted like his coat (warm, grained, hatched), and a face 'work', eyes OPEN and down on his spade
  cast6/poet (added)      armUp2.png: the raised arm sewn from his own painted sleeve and hand, joined at the shoulder
  .venv/Scripts/python.exe scenes/s02/bake_c2.py"""
import json,os,shutil,math,numpy as np,cv2
from PIL import Image
cv2.setNumThreads(4); C='assets/cut/s02/'; rd=lambda f:np.asarray(Image.open(f).convert('RGBA')).astype(np.float32)/255
def wr(f,a): Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(f)
# ---- butterfly ----
a=rd(C+'bfly.png'); h,w=a.shape[:2]; lum=a[...,:3].mean(-1); line=np.clip((.80-lum)/.45,0,1); Y,X=np.mgrid[0:h,0:w].astype(np.float32); bx,by=.70*w,.835*h; d=np.hypot(X-bx,Y-by)/h
al=a[...,3]; dist=cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5); rim=np.clip(1-dist/13,0,1)*np.clip((d-.22)/.12,0,1)
q=np.clip(d/.75,0,1)[...,None]; col=np.array([.98,.66,.16])*(1-q)+np.array([.87,.23,.10])*q; col=col*(.86+.28*np.clip(lum,0,1)[...,None]); ink=np.maximum(line*.85,rim*.88)[...,None]; col=col*(1-ink)+np.array([.17,.08,.07])*ink
sp=np.zeros((h,w),np.float32)
for i in range(7): t=i/6.; cv2.circle(sp,(int(18+t*66),int(205-t*150)),4,1.,-1,cv2.LINE_AA)      # a row of pale spots along the edge of the wing
col=col*(1-.8*sp[...,None])+np.array([.98,.93,.80])*.8*sp[...,None]; wr(C+'bfly_red.png',np.dstack([col,al]))
# ---- the man in red: his head ----
B=C+'cast6/builder1/'
if os.path.isdir(B): shutil.rmtree(B)
shutil.copytree(C+'cast4/builder1',B); tor=rd(B+'torso.png'); g=tor[...,:3].mean(-1); g=(g-cv2.GaussianBlur(g,(0,0),6)); gy,gx=np.unravel_index(np.argmax(cv2.boxFilter((tor[...,3]>.98).astype(np.float32),-1,(120,120))),g.shape); gr=np.clip(g[max(0,gy-60):gy+60,max(0,gx-60):gx+60],-.12,.12); gr=cv2.resize(gr,None,fx=4.17,fy=4.17,interpolation=cv2.INTER_CUBIC); gr=np.hstack([gr,gr[:,::-1]]); gr=np.vstack([gr,gr[::-1]])
def paint(a):
    """the pale pink with its thin pen lines becomes flesh painted with the same brush as the coat: ochre red, the back of the skull and the nape in shade, hatching along the round of the head, the grain of the coat, softer lines"""
    h,w=a.shape[:2]; rgb=a[...,:3].copy(); al=a[...,3]; Y,X=np.mgrid[0:h,0:w].astype(np.float32); R,G,Bl=rgb[...,0],rgb[...,1],rgb[...,2]; skin=cv2.GaussianBlur(np.clip((R-Bl-.10)/.12,0,1)*np.clip((R-.55)/.2,0,1),(0,0),2.2)
    n=gr[:h,:w]; 
    if n.shape!=(h,w): n=cv2.resize(gr,(w,h))
    sh=np.clip(((X/w-.18)*-1.1+(Y/h-.30)*.55+.28),0,1); hot=np.exp(-(((X/w-.36)/.20)**2+((Y/h-.24)/.11)**2)); br=cv2.GaussianBlur(np.random.RandomState(2).randn(h,w).astype(np.float32),(0,0),1); k=np.zeros((41,41),np.float32)
    for i in range(41): k[int(np.clip(20+(i-20)*.55,0,40)),i]=1
    br=cv2.filter2D(br,-1,k/k.sum()); br/=br.std(); ha=(np.sin((X*.55+Y)*.62)*.5+.5)**4
    base=rgb*np.array([.90,.76,.66],np.float32); m=base*(1-.42*sh)[...,None]*(1+.05*br+1.1*n)[...,None]; m=m*(1-.26*(ha*np.clip(sh*2.2-.25,0,1))[...,None]); m=m+np.array([.14,.11,.08])*(hot*.8)[...,None]
    gy=rgb*np.array([.95,.90,.84])*(1+.9*n)[...,None]; o=gy*(1-skin[...,None])+m*skin[...,None]; return np.dstack([o,al])
fs=sorted({v for v in json.load(open(B+'rig.json'))['parts']['head']['faces'].values()})
import skia
def eyes_down(a):
    """from the face that looks down its nose: the lids lifted a little, the pupils low: he looks at his spade"""
    h,w=a.shape[:2]; rgb=(a[...,:3]*255).astype(np.uint8); m=np.zeros((h,w),np.uint8); cv2.ellipse(m,(410,400),(112,70),0,0,360,255,-1); cv2.ellipse(m,(528,400),(46,58),0,0,360,255,-1); m[a[...,3]<.98]=0
    rgb=cv2.inpaint(rgb,m,7,cv2.INPAINT_TELEA); K=3; buf=np.zeros((h*K,w*K,4),np.uint8); sf=skia.Surface(buf); c=sf.getCanvas(); c.scale(K,K); INK=(48,28,26); fl=lambda q:skia.Paint(AntiAlias=True,Color=skia.Color(*q)); st=lambda v,q=INK:skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=v,Color=skia.Color(*q),StrokeCap=skia.Paint.kRound_Cap)
    def eye(x,y,ew,eh,px):
        p=skia.Path(); p.moveTo(x-ew/2,y); p.cubicTo(x-ew*.25,y-eh*.55,x+ew*.25,y-eh*.55,x+ew/2,y+2); p.cubicTo(x+ew*.22,y+eh*.62,x-ew*.22,y+eh*.62,x-ew/2,y); p.close(); c.drawPath(p,fl((232,218,198))); c.save(); c.clipPath(p,True); r=eh*.40; c.drawCircle(x+px,y+eh*.16,r,fl((92,60,38))); c.drawCircle(x+px,y+eh*.18,r*.62,fl((26,16,16))); c.drawCircle(x+px-r*.3,y,r*.2,fl((244,236,222))); c.restore()
        q=skia.Path(); q.moveTo(x-ew*.56,y+1); q.cubicTo(x-ew*.25,y-eh*.62,x+ew*.25,y-eh*.62,x+ew*.54,y+3); c.drawPath(q,st(5.5)); q=skia.Path(); q.moveTo(x-ew*.42,y+eh*.26); q.cubicTo(x-ew*.18,y+eh*.66,x+ew*.18,y+eh*.66,x+ew*.42,y+eh*.28); c.drawPath(q,st(2.4)); q=skia.Path(); q.moveTo(x-ew*.46,y-eh*.50); q.cubicTo(x-ew*.2,y-eh*.92,x+ew*.2,y-eh*.92,x+ew*.46,y-eh*.46); c.drawPath(q,st(2.2,(120,74,60))); q=skia.Path(); q.moveTo(x-ew*.62,y-eh*1.02); q.quadTo(x,y-eh*1.62,x+ew*.62,y-eh*.98); c.drawPath(q,st(7.5,(70,58,54)))
    eye(432,412,84,50,12); eye(526,408,48,46,8); sf.flushAndSubmit(); f=cv2.resize(buf.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA)/255.; al=f[...,3:4]; co=f[...,:3] if skia.kN32_ColorType==skia.kRGBA_8888_ColorType else f[...,2::-1]
    return np.dstack([rgb/255.*(1-al)+co,a[...,3]])
wr(B+'head_work.png',paint(eyes_down(rd(C+'cast4/builder1/head.png'))))
for f in fs: wr(B+f,paint(rd(C+'cast4/builder1/'+f)))
r=json.load(open(B+'rig.json')); r['parts']['head']['faces']['work']='head_work.png'; json.dump(r,open(B+'rig.json','w'))
# ---- the poet's raised arm, in the pixels of his torso ----
P=C+'cast6/poet/'; L=rd(P+'armL.png'); hh,ww=L.shape[:2]; pm=lambda a:np.dstack([a[...,:3]*a[...,3:],a[...,3]]); OX,OY=380,-190; W,H=460,700      # canvas: x 380..840, y -190..510 of the torso
Y,X=np.mgrid[0:hh,0:ww].astype(np.float32)
def place(img,src,dst,sx=1.,flip=True):
    """two points of the drawing go to two points on the torso"""
    s0,s1=np.array(src,float); d0,d1=np.array(dst,float); v,u=s1-s0,d1-d0
    if flip: v=v*[-1,1]
    k=np.hypot(*u)/np.hypot(*v); a=math.atan2(u[1],u[0])-math.atan2(v[1],v[0]); c,s=math.cos(a)*k,math.sin(a)*k; f=-1 if flip else 1; A=np.array([[c*f,-s],[s*f,c]]); t=d0-A@s0-[OX,OY]; return cv2.warpAffine(pm(img),np.float32(np.column_stack([A,t])),(W,H),flags=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR),k
def part(poly,f=5):
    m=np.zeros((hh,ww),np.uint8); cv2.fillPoly(m,[np.array(poly)],255); q=L.copy(); q[...,3]*=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),f*.4); return q
fore=part([(0,215),(75,200),(100,185),(150,128),(238,140),(245,200),(238,282),(200,302),(110,434),(0,434)]); puff=part([(200,0),(300,0),(348,90),(342,190),(285,240),(200,238),(150,142),(126,112),(126,45)])
A,k1=place(fore,((222,222),(45,330)),((668,412),(636,142))); D,k2=place(puff,((270,20),(212,232)),((548,172),(640,366)))
o=A.copy(); sh=cv2.GaussianBlur(D[...,3],(0,0),7); sh=np.roll(sh,(5,-3),(0,1)); o[...,:3]*=(1-.45*sh)[...,None]; o=D+o*(1-D[...,3:]); al=np.maximum(o[...,3:],1e-4); wr(P+'armUp2.png',np.dstack([o[...,:3]/al,o[...,3]])); print('arm scale',k1,k2)
r=json.load(open(P+'rig.json')); r['parts']['armUp'].update(img='armUp2.png',pivot=[712.-OX,400.-OY],at=[712.,400.],scale=1.,rest=0); r['parts']['bookUp'].update(rest=5); json.dump(r,open(P+'rig.json','w')); print('done')
