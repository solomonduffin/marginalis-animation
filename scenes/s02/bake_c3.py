"""Round c1r2, after the first viewing of the whole film: the poet's book was read as "a brown box stuck on his head". Adds to cast6/poet (nothing old is changed; run after bake_c2.py):
  openbook.png            his own red book (the one he reads from), OPEN, seen from outside: two covers, the ribbed spine between them, the thick cream block of the leaves standing out above and at both sides
  armBR.png, armBL.png    both his arms raised to it, from his own painted sleeve and hand, the fingers round the edge of the cover
  the group 'openbook' in rig.json shows them and hides his hanging arm, the reading hand and the small book
  .venv/Scripts/python.exe scenes/s02/bake_c3.py"""
import json,math,numpy as np,cv2,skia
from PIL import Image
cv2.setNumThreads(4); P='assets/cut/s02/cast6/poet/'; rd=lambda f:np.asarray(Image.open(f).convert('RGBA')).astype(np.float32)/255
def wr(f,a): Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(f)
# ---- the book: 660 x 420, the spine in the middle ----
W,H=660,420; K=3; INK=(44,24,22); CX=W/2
def sk(f):
    b=np.zeros((H*K,W*K,4),np.uint8); s=skia.Surface(b,colorType=skia.kRGBA_8888_ColorType); c=s.getCanvas(); c.scale(K,K); f(c); s.flushAndSubmit(); q=cv2.resize(b.astype(np.float32),(W,H),interpolation=cv2.INTER_AREA)/255.; return q       # premultiplied
fl=lambda q:skia.Paint(AntiAlias=True,Color=skia.Color(*q)); st=lambda v,q=INK:skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=v,Color=skia.Color(*q),StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
def path(pts,close=True):
    p=skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q) if len(q)==2 else p.cubicTo(*q)
    if close: p.close()
    return p
def leaves(c):
    for m in(0,1):
        c.save()
        if m: c.translate(W,0); c.scale(-1,1)
        blk=path([(CX,58),(CX-34,14,CX-120,2,CX-190,12),(CX-250,20,30,34,14,52),(20,160,22,260,24,372),(60,384,CX-60,392,CX,392)]); c.drawPath(blk,fl((240,226,192))); c.save(); c.clipPath(blk,True)
        for i in range(1,9):                                 # the edges of the leaves: along the top, and down the side
            u=i/9.; c.drawPath(path([(CX,58+4*i),(CX-34,14+6.2*i,CX-120,2+6.4*i,CX-190,12+6.*i),(CX-250,20+5.4*i,30+3*i,34+5*i,14+4.6*i,52+4*i),(20+4.6*i,160,22+4.6*i,260,24+4.6*i,372)],False),st(2.2 if i%3==0 else 1.3,(128,98,68) if i%3==0 else (182,156,114)))
        c.restore(); c.drawPath(blk,st(6)); c.restore()
def covers(c):
    for m in(0,1):
        c.save()
        if m: c.translate(W,0); c.scale(-1,1)
        q=path([(CX-14,84),(CX-90,60,CX-200,64,58,98),(62,190,62,290,64,380),(150,396,CX-90,398,CX-14,404)]); sh=skia.GradientShader.MakeLinear([(CX,0),(56,0)],[skia.Color(*v) for v in((160,50,40),(142,40,35),(108,28,29))],[0,.45,1]); c.drawPath(q,skia.Paint(AntiAlias=True,Shader=sh)); c.restore()
def lines(c):
    for m in(0,1):
        c.save()
        if m: c.translate(W,0); c.scale(-1,1)
        c.drawPath(path([(CX-14,84),(CX-90,60,CX-200,64,58,98),(62,190,62,290,64,380),(150,396,CX-90,398,CX-14,404)]),st(7))
        c.drawPath(path([(CX-44,104),(CX-110,84,CX-190,88,84,118),(87,200,87,280,88,358),(160,371,CX-110,374,CX-44,379)]),st(4.2,(214,164,70))); c.restore()
    s=path([(CX-20,80),(CX-8,74,CX+8,74,CX+20,80),(CX+23,190,CX+23,300,CX+20,406),(CX+8,412,CX-8,412,CX-20,406),(CX-23,300,CX-23,190,CX-20,80)]); c.drawPath(s,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(CX-22,0),(CX+22,0)],[skia.Color(*v) for v in((84,20,22),(178,70,50),(84,20,22))],[0,.42,1]))); c.drawPath(s,st(5.5))
    for y in(130,192,254,316,366): c.drawPath(path([(CX-21,y),(CX-8,y+7,CX+8,y+7,CX+21,y)],False),st(9,(60,18,20))); c.drawPath(path([(CX-19,y-2),(CX-8,y+4,CX+8,y+4,CX+19,y-2)],False),st(4,(222,170,76)))
def brush(seed,ang,sx=9,s=1.1):
    r=np.random.RandomState(seed).randn(H,W).astype(np.float32); r=cv2.GaussianBlur(r,(0,0),s); n=31; k=np.zeros((n,n),np.float32)
    for i in range(n): a=math.radians(ang); k[int(np.clip(n//2+(i-n//2)*math.sin(a),0,n-1)),int(np.clip(n//2+(i-n//2)*math.cos(a),0,n-1))]=1
    r=cv2.filter2D(r,-1,k/k.sum()); return r/r.std()
def over(a,b): return b+a*(1-b[...,3:])
L,C,N=sk(leaves),sk(covers),sk(lines); L[...,:3]*=(1+.035*brush(1,80))[...,None]; Y,X=np.mgrid[0:H,0:W].astype(np.float32); C[...,:3]*=(1+.085*brush(2,72)+.05*brush(3,10))[...,None]; ha=((np.sin((X*.5+Y)*.55)*.5+.5)**4)*np.clip((np.abs(X-CX)-150)/120,0,1); C[...,:3]*=(1-.22*ha)[...,None]
s=cv2.GaussianBlur(np.maximum(C[...,3],0),(0,0),7); L[...,:3]*=(1-.38*np.roll(s,-4,0)*(1-C[...,3]))[...,None]      # the covers lie before the leaves
o=over(over(L,C),N); al=np.maximum(o[...,3:],1e-4); wr(P+'openbook.png',np.dstack([o[...,:3]/al,o[...,3]]))
# ---- his arms ----
A=rd(P+'armL.png'); hh,ww=A.shape[:2]; pm=lambda a:np.dstack([a[...,:3]*a[...,3:],a[...,3]]); OX,OY,AW,AH=420,-190,460,720       # canvas in the pixels of the torso
def part(poly,f=5):
    m=np.zeros((hh,ww),np.uint8); cv2.fillPoly(m,[np.array(poly,np.int32)],255); q=A.copy(); q[...,3]*=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),f*.4); return q
def place(img,src,dst,flip=True):
    s0,s1=np.array(src,float); d0,d1=np.array(dst,float); v,u=s1-s0,d1-d0
    if flip: v=v*[-1,1]
    k=np.hypot(*u)/np.hypot(*v); a=math.atan2(u[1],u[0])-math.atan2(v[1],v[0]); c,s=math.cos(a)*k,math.sin(a)*k; f=-1 if flip else 1; M=np.array([[c*f,-s],[s*f,c]]); t=d0-M@s0-[OX,OY]; return cv2.warpAffine(pm(img),np.float32(np.column_stack([M,t])),(AW,AH),flags=cv2.INTER_LINEAR),k
hand=part([(16,350),(15,306),(38,280),(66,252),(84,240),(112,247),(128,274),(124,297),(100,303),(84,318),(66,334),(61,360),(57,380),(40,370)],3)
fore=part([(66,226),(100,185),(150,128),(238,140),(245,200),(238,282),(200,302),(136,300),(118,262),(84,240)]); puff=part([(200,0),(300,0),(348,90),(342,190),(285,240),(200,238),(150,142),(126,112),(126,45)])
F,k1=place(fore,((222,222),(98,262)),((744,420),(706,212))); D,k2=place(puff,((270,20),(212,232)),((612,262),(722,430))); G,k3=place(hand,((108,262),(44,362)),((706,214),(572,96)))
def shade(o,top,dx,dy,k=.42,s=6): q=np.roll(cv2.GaussianBlur(top[...,3],(0,0),s),(dy,dx),(0,1)); o=o.copy(); o[...,:3]*=(1-k*q)[...,None]; return o
o=over(shade(G,F,-3,-3),F); o=over(shade(o,D,-3,4),D); al=np.maximum(o[...,3:],1e-4); a=np.dstack([o[...,:3]/al,o[...,3]]); wr(P+'armBR.png',a); wr(P+'armBL.png',a[:,::-1]); print('scales',k1,k2,k3)
MID=396.; r=json.load(open(P+'rig.json')); Q=r['parts']; px,py=712.-OX,400.-OY
Q['openbook']=dict(img='openbook.png',pivot=[CX,240.],parent='torso',at=[MID,70.],scale=.90,z=8.5,grp='openbook',rest=0)
Q['armBR']=dict(img='armBR.png',pivot=[px,py],parent='torso',at=[712.,400.],scale=1.,z=8.6,grp='openbook'); Q['armBL']=dict(img='armBL.png',pivot=[AW-px,py],parent='torso',at=[2*MID-712.,400.],scale=1.,z=8.6,grp='openbook')
r['hides']['openbook']=['foreR','book','armL']; json.dump(r,open(P+'rig.json','w')); print('done')
