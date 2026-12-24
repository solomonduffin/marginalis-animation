"""Round c1: the poet gets a second face, 'oh' (eyes wide on his empty hand, brows up, mouth open). Copies assets/cut/s02/cast5/poet to cast6/poet and adds it there; cast5 stays as it is.
  .venv/Scripts/python.exe scenes/s02/bake_c1.py"""
import json,os,shutil,math,numpy as np,cv2,skia
from PIL import Image
A='assets/cut/s02/cast5/poet/'; B='assets/cut/s02/cast6/poet/'; K=4; ANG=42.
os.makedirs('assets/cut/s02/cast6',exist_ok=True)
if os.path.isdir(B): shutil.rmtree(B)
shutil.copytree(A,B)
im=np.asarray(Image.open(B+'head.png').convert('RGBA')).astype(np.float32); h,w=im.shape[:2]
m=np.zeros((h,w),np.uint8)                                   # skin over the old lids, brow and mouth
cv2.ellipse(m,(160,176),(34,22),ANG*.5,0,360,255,-1); cv2.ellipse(m,(212,224),(20,20),0,0,360,255,-1); cv2.ellipse(m,(143,256),(30,17),32,0,360,255,-1); cv2.polylines(m,[np.array([(130,158),(150,155),(172,157),(186,166),(196,176)])],False,255,9)
rgb=cv2.inpaint(im[...,:3].astype(np.uint8),m,7,cv2.INPAINT_TELEA).astype(np.float32); n=np.random.RandomState(3).randn(h,w).astype(np.float32); n=cv2.GaussianBlur(n,(0,0),1.1); n=n/n.std()*4; k=cv2.GaussianBlur(m,(0,0),3)[...,None]/255.; rgb=np.clip(rgb+n[...,None]*k,0,255)
W,H=w*K,h*K; buf=np.zeros((H,W,4),np.uint8); sf=skia.Surface(buf); c=sf.getCanvas(); c.scale(K,K); INK=(56,36,34)
fl=lambda q,a=255: skia.Paint(AntiAlias=True,Color=skia.Color(*q,a)); st=lambda v,q=INK: skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=v,Color=skia.Color(*q),StrokeCap=skia.Paint.kRound_Cap)
def eye(x,y,ew,eh,px,py,lift):
    c.save(); c.translate(x,y); c.rotate(ANG); q=skia.Path(); q.moveTo(-ew/2,1); q.cubicTo(-ew*.28,-eh*.72,ew*.28,-eh*.72,ew/2,1); q.cubicTo(ew*.24,eh*.62,-ew*.24,eh*.62,-ew/2,1); q.close(); c.drawPath(q,fl((236,226,212)))
    c.save(); c.clipPath(q,True); r=eh*.33; c.drawCircle(px,py,r,fl((96,66,44))); c.drawCircle(px,py,r*.66,fl((30,20,20))); c.drawCircle(px-r*.3,py-r*.45,r*.24,fl((244,238,226))); c.restore()
    e=skia.Path(); e.moveTo(-ew*.54,2); e.cubicTo(-ew*.28,-eh*.76,ew*.28,-eh*.76,ew*.54,2); c.drawPath(e,st(3.)); e=skia.Path(); e.moveTo(-ew*.42,eh*.2); e.cubicTo(-ew*.2,eh*.6,ew*.2,eh*.6,ew*.42,eh*.2); c.drawPath(e,st(1.3))
    b=skia.Path(); b.moveTo(-ew*.58,-eh*.62-lift*.6); b.quadTo(0,-eh*1.05-lift*1.5,ew*.56,-eh*.62-lift*.7); c.drawPath(b,st(3.6)); c.restore()
eye(159,177,48,38,12,5,7); eye(212,225,33,35,8,4,6)
c.save(); c.translate(143,257); c.rotate(ANG); c.drawOval(skia.Rect.MakeLTRB(-11.5,-11,11.5,15),fl((186,92,84))); c.drawOval(skia.Rect.MakeLTRB(-8.,-7.5,8.,11),fl((66,22,26))); c.drawArc(skia.Rect.MakeLTRB(-11.5,-11,11.5,15),200,140,False,st(1.6)); c.restore()
sf.flushAndSubmit(); f=cv2.resize(buf.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA); a=f[...,3:4]/255.; col=f[...,:3] if skia.kN32_ColorType==skia.kRGBA_8888_ColorType else f[...,2::-1]
rgb=rgb*(1-a)+col; Image.fromarray(np.dstack([np.clip(rgb,0,255),im[...,3]]).astype(np.uint8)).save(B+'head_oh.png')
r=json.load(open(B+'rig.json')); r['parts']['head']['faces']=dict(calm='head.png',oh='head_oh.png'); json.dump(r,open(B+'rig.json','w')); print('cast6/poet done')
