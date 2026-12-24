"""Things for critique 1, round 1: the shoe, the painter's shocked face, the Compass leg without its arc (the arc is drawn between the legs in scene.py), the battlement of his tower.
Sources: the red of the shoe and its line from vil_green/shinL (cast), the stone from h_middle.png (s11), the leg from the Fool's Compass."""
import numpy as np, skia
from PIL import Image,ImageFilter
import os; os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
C='assets/cut/s11/'; rs=np.random.RandomState(4)
def sk(im): return skia.Image.fromarray(np.ascontiguousarray(np.array(im.convert('RGBA'))),colorType=skia.kRGBA_8888_ColorType)
def out(sf,p,keep=None): a=sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kUnpremul_AlphaType) if False else sf.toarray(colorType=skia.kRGBA_8888_ColorType); Image.fromarray(a).save(p); print(p,a.shape)
def pen(w,c=0xFF24130C): return skia.Paint(AntiAlias=True,Color=c,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
# ---- the shoe: a boot of orange leather, so that nobody takes it for one of the red hats. Toe to the left, turned up; cuff, laces, heel. 480x560
sh=Image.open('assets/cut/cast/vil_green/shinL.png').convert('RGB').crop((92,45,134,100)).resize((240,300),Image.LANCZOS); T=Image.new('RGB',(480,600)); [T.paste(sh.transpose(Image.FLIP_LEFT_RIGHT) if i%2 else sh,(i*240,j*300)) for i in range(2) for j in range(2)]
a=np.asarray(T).astype(float); g=a.mean(2); g=g/np.asarray(Image.fromarray(g.astype('uint8')).filter(ImageFilter.GaussianBlur(24))).astype(float); tex=np.clip(np.stack([214*g,122*g,40*g],2)*(.88+.12*g[...,None]),0,255).astype('uint8'); TX=sk(Image.fromarray(tex)); fill=lambda col:skia.Paint(AntiAlias=True,Color=col)
sf=skia.Surface(480,560); c=sf.getCanvas()
b=skia.Path(); b.moveTo(214,66); b.cubicTo(222,150,226,220,214,292); b.cubicTo(190,352,110,380,54,372); b.cubicTo(36,368,24,350,20,330); b.cubicTo(4,372,14,420,52,446); b.cubicTo(120,476,190,470,250,462); b.lineTo(430,470); b.cubicTo(448,420,432,360,418,300); b.cubicTo(408,220,414,140,420,60); b.close()
so=skia.Path(); so.moveTo(34,432); so.cubicTo(110,476,190,468,262,458); so.lineTo(436,462); so.lineTo(434,520); so.lineTo(336,520); so.lineTo(326,486); so.cubicTo(220,500,110,502,34,432); so.close()
for q in(b,so): c.drawPath(q,pen(30,0xFFD9C79E))
c.drawPath(b,skia.Paint(AntiAlias=True,Shader=TX.makeShader(skia.TileMode.kMirror,skia.TileMode.kMirror))); c.save(); c.clipPath(b,skia.ClipOp.kIntersect,True)
for i in range(34): y_=130+10*i; c.drawLine(440,y_,378-rs.uniform(0,22)-(20 if y_>330 else 0),y_+22,pen(3.4,0xA05A2408))      # shade by hatching, on the side away from the light
for i in range(6): c.drawLine(76+26*i,398-6*i-(i>3)*8*(i-3),98+26*i,404-6*i-(i>3)*8*(i-3),pen(6,0xC0F6C882))
c.drawPath((lambda k:(k.moveTo(214,292),k.cubicTo(270,318,300,360,306,462),k)[2])(skia.Path()),pen(6)); c.restore()
c.drawPath(so,fill(0xFF3A2114)); c.drawPath(so,pen(7))
for i in range(4): y_=170+42*i; c.drawLine(226,y_,276,y_+16,pen(9)); c.drawLine(226,y_+18,276,y_-2,pen(9)); c.drawLine(228,y_,274,y_+15,pen(4,0xFFF0E0B4)); c.drawLine(228,y_+17,274,y_-1,pen(4,0xFFF0E0B4))
cu=skia.Path(); cu.moveTo(196,56); cu.lineTo(436,46); cu.lineTo(430,128); cu.cubicTo(350,146,280,146,204,136); cu.close(); c.drawPath(cu,fill(0xFFEADBB2)); [c.drawLine(210+22*i,70,206+22*i,128,pen(3,0x906A4A28)) for i in range(1,10)]; c.drawPath(cu,pen(9))
o=skia.Rect.MakeLTRB(196,22,436,82); c.drawOval(o,fill(0xFF2A160C)); c.drawOval(o,pen(10)); c.drawPath(b,pen(10)); c.drawPath(cu,pen(9)); c.drawOval(o,fill(0xFF2A160C)); c.drawArc(skia.Rect.MakeLTRB(208,30,424,76),190,160,False,pen(4,0xFF8A5A2A)); out(sf,C+'shoe.png')
# ---- the painter, shocked
h=Image.open('assets/cut/cast/painter_rig/head.png').convert('RGBA'); k=3; H=h.resize((541*k,600*k),Image.LANCZOS); sf=skia.Surface(541*k,600*k); c=sf.getCanvas(); c.drawImage(sk(H),0,0); c.scale(k,k); skin=0xFFCFC8BC
def blob(x,y,rx,ry,col=skin,s=5): c.drawOval(skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry),skia.Paint(AntiAlias=True,Color=col,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,s)))
blob(436,330,34,14); blob(440,368,32,22)
c.drawArc(skia.Rect.MakeLTRB(404,286,474,340),205,120,False,pen(6))
c.drawOval(skia.Rect.MakeLTRB(420,343,467,390),skia.Paint(AntiAlias=True,Color=0xFFE9E2D2)); c.drawOval(skia.Rect.MakeLTRB(420,343,467,390),pen(3.6)); c.drawCircle(451,366,9,skia.Paint(AntiAlias=True,Color=0xFF20120C)); c.drawCircle(456,362,3,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF))
blob(462,452,20,18); m=skia.Rect.MakeLTRB(446,430,480,486); c.drawOval(m,skia.Paint(AntiAlias=True,Color=0xFF4A0F0C)); c.drawOval(m,pen(8,0xFFB8443A)); c.drawOval(skia.Rect.MakeLTRB(441,425,485,491),pen(3))
im=Image.fromarray(sf.toarray(colorType=skia.kRGBA_8888_ColorType)).resize((541*2,1200),Image.LANCZOS); q=np.array(im); q[...,3]=np.minimum(q[...,3],np.array(h.resize((1082,1200),Image.LANCZOS))[...,3]); Image.fromarray(q).resize((541,600),Image.LANCZOS).save(C+'painter_shock.png')
# ---- the leg of the Compass without the arc
L=np.array(Image.open('assets/cut/fool/compass/legA.png').convert('RGBA')); y,x=np.mgrid[:L.shape[0],:L.shape[1]]; x0,y0,x1,y1=800.,120.,30.,2560.; d=((x-x0)*(y1-y0)-(y-y0)*(x1-x0))/np.hypot(x1-x0,y1-y0); L[...,3]=np.where((d>118)&(y>330),0,L[...,3]); L[...,3]=np.where((x>980),0,L[...,3]); Image.fromarray(L).save(C+'legA_plain.png'); print('leg')
# ---- the battlement of his tower: 1500 x 520, merlons 230 wide
W,HH=1500,560; p=Image.open(C+'h_middle.png').convert('RGB').crop((720,1130,1500,1470)); p=p.resize((1100,480)); wall=Image.new('RGB',(W,HH)); [wall.paste(p.transpose(Image.FLIP_LEFT_RIGHT) if i%2 else p,(i*1100,j*480)) for i in range(2) for j in range(2)]
a=np.asarray(wall).astype(float); g=a.mean(2); lo=np.asarray(Image.fromarray(g.clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(40))).astype(float); g=(g/lo)[...,None]; tex=np.clip(np.array([204,166,112.])*(.35+.65*g),0,255).astype('uint8'); TX=sk(Image.fromarray(tex))
sf=skia.Surface(W,HH); c=sf.getCanvas(); b=skia.Path(); b.moveTo(20,HH); b.lineTo(16,34)
X=16; 
for i in range(5): b.lineTo(X,34+3*(i%2)); b.lineTo(X+206,30+4*(i%2)); b.lineTo(X+204,176); b.lineTo(X+316,178); X+=316
b.lineTo(W,178); b.lineTo(W,HH); b.close()
c.drawPath(b,skia.Paint(AntiAlias=True,Shader=TX.makeShader())); c.save(); c.clipPath(b,skia.ClipOp.kIntersect,True)
for j,yy in enumerate(range(92,HH,62)):
    c.drawLine(0,yy+rs.uniform(-3,3),W,yy+rs.uniform(-3,3),pen(4,0xC04A3420))
    for xx in range(-40+(j%2)*70,W,140): xj=xx+rs.uniform(-10,10); c.drawLine(xj,yy,xj+rs.uniform(-3,3),yy+60,pen(4,0xB04A3420))
X=16
for i in range(5):
    for q in range(11): c.drawLine(X+204-3*q-rs.uniform(0,3),46+13*q,X+150-rs.uniform(0,16)-q,64+13*q,pen(3.4,0xA03A2616))      # hatching on the side away from the light
    X+=316
for q in range(40): c.drawLine(16+38*q,196,40+38*q+rs.uniform(-6,6),236+rs.uniform(-10,14),pen(3.2,0x803A2616))
c.restore(); c.drawPath(b,pen(9)); X=16
for i in range(5): c.drawLine(X+8,42,X+196,40,pen(5,0xD0F4E2B8)); X+=316
out(sf,C+'battlement.png')
# ---- the painted town for the close shot, without the pale ghost of a spire that would stand before the hole
m=Image.open(C+'h_middle.png').convert('RGBA'); from PIL import ImageDraw
al=Image.new('L',m.size,255); ImageDraw.Draw(al).polygon([(1560,0),(1810,0),(1810,520),(1750,560),(1690,560),(1640,590),(1560,590)],fill=0); al=al.filter(ImageFilter.GaussianBlur(2)); a=np.array(m); a[...,3]=np.minimum(a[...,3],np.array(al)); Image.fromarray(a).save(C+'h_middle_c.png'); Image.fromarray(a).crop((1300,0,2300,900)).save('out/frames/s11_ghost.png')
A=[Image.open(C+f).convert('RGBA') for f in('shoe.png','painter_shock.png','battlement.png','legA_plain.png')]; S=Image.new('RGBA',(1500,1300),(90,130,170,255)); S.paste(A[0],(0,0),A[0]); S.paste(A[1],(660,0),A[1]); S.paste(A[2],(0,620),A[2]); A[3].thumbnail((300,600)); S.paste(A[3],(1210,0),A[3]); S.save('out/frames/s11_bake.png')
