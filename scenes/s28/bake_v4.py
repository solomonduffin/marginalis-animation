"""s28, version 4 -> assets/cut/s28/lit/div4.png, div4_fists.png, assets/plates/s28/right.png
The div who lifts the man in blue has the colour of his own old picture again (assets/cut/demons3/div_yellow_lifter.png: yellow skin, red horns, the ears and whiskers of a beast). Black, with the horns hidden behind the man, he could be taken for a caricature of a person. His head is a third larger and sits lower, so that horns, ears and tongue are always free under the man he carries.
right.png: the right edge of the yard once more, mirrored, set against it where the camera of 3d looks past the end of the plate.
 python scenes/s28/bake_v4.py   (15 s; -m kit.gpuq cpu)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); _a=sys.argv; sys.argv=[sys.argv[0],'none']
from bake_light import *
b=rd('assets/cut/demons3/div_yellow_lifter.png'); rgb,a=b[...,:3],b[...,3]; h,w=a.shape; Z=1.6
rgb=cv2.bilateralFilter(rgb.astype(np.float32),7,.16,3)          # the grain of the enlarged scan goes, his ink lines stay
a2=np.clip(bl(cv2.erode((a>.5).astype(np.float32),np.ones((13,13))),1.),0,1); up=lambda q:cv2.resize(q,None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC)
s=up(np.dstack([rgb*a2[...,None],a2])); H,W=s.shape[:2]
HEAD=[(120,212),(135,200),(168,206),(158,170),(162,135),(172,116),(186,118),(200,96),(240,86),(282,96),(300,122),(314,118),(328,134),(328,176),(322,196),(352,204),(366,218),(352,238),(330,236),(318,290),(290,326),(250,341),(212,328),(184,292),(168,240),(140,236)]          # hair, horns, ears, beard: pixels of the scan cut
m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.array([(x+0,y) for x,y in HEAD],np.int32)],255); hm=up(bl(m.astype(np.float32)/255,1.2)); hm=np.clip(hm,0,1)*np.clip(s[...,3],0,1)
if len(_a)>1: Image.fromarray((np.dstack([np.clip(rgb,0,1)*(.35+.65*(m[...,None]>0)),a])*255).astype(np.uint8)).save(_a[1])
H0=H; T0,T1,EX=int(45*Z),int(100*Z),int(70*Z); mid=lambda q:np.concatenate([q[:T0],cv2.resize(q[T0:T1],(W,T1-T0+EX),interpolation=cv2.INTER_CUBIC).reshape((T1-T0+EX,)+q.shape[1:]),q[T1:]]); pad=lambda q:np.concatenate([np.zeros((EX,)+q.shape[1:],q.dtype),q]); src=pad(s); hm=pad(hm); s=np.clip(mid(s),0,1).astype(np.float32); H+=EX          # his forearms are longer than on the page, so that there is air between the horns and the man he carries
K_,CX_,CY_,DY=1.32,243*Z,341*Z+EX,62*Z; M=np.array([[K_,0,CX_-K_*CX_],[0,K_,CY_-K_*CY_+DY]],np.float32); hd=np.dstack([src[...,:3]*(hm/np.maximum(np.clip(src[...,3],.02,1),.02))[...,None],hm]); hd=np.clip(cv2.warpAffine(hd,M,(W,H),flags=cv2.INTER_CUBIC),0,1)
sh=np.roll(bl(hd[...,3],16),(18,10),(0,1))*np.clip(s[...,3],0,1); s[...,:3]*=1-.50*sh[...,None]; s=s*(1-hd[...,3:])+hd          # the head lies on his breast, with its shadow
A=np.clip(s[...,3],0,1); o=np.clip(s[...,:3]/np.maximum(s[...,3:],.02),0,1); mx,mn=o.max(-1,keepdims=True),o.min(-1,keepdims=True); o=np.clip(o.mean(-1,keepdims=True)+(o-o.mean(-1,keepdims=True))*1.12,0,1)*np.array([1.0,1.02,.95])
o=strokes(o.astype(np.float32),A,field(o,2.,10.),[(6,2.,20,.30,1,.04,.35)],3); o=relit(o,A,44,-1,.42,.62,.9); c0,cv,s0=canvas(W,H)
hq=np.zeros((h,w),np.uint8); [cv2.fillPoly(hq,[np.array(q,np.int32)],255) for q in([(160,180),(162,135),(172,116),(188,118),(184,150),(192,180)],[(306,180),(312,150),(308,118),(328,134),(330,178)])]; hq=np.clip(cv2.warpAffine(pad(up(bl(hq.astype(np.float32)/255,1.5))),M,(W,H)),0,1)*np.clip((o[...,0]-1.25*o[...,1])/.12,0,1); o=np.clip(o*(1+hq[...,None]*np.array([.95,.55,.35])),0,1)          # the red horns shine
P_=lambda x,y:(CX_+K_*(x*Z-CX_),CY_+K_*(y*Z+EX-CY_)+DY)
for x,y in((211,241),(274,241)):          # his eyes: wide, yellow, the slit of a cat, so that they carry from far
    x,y=P_(x,y); poly(cv,[(x-34,y+2),(x-14,y-20),(x+16,y-20),(x+34,y+2),(x+14,y+18),(x-14,y+18)],(1.,.90,.40)); poly(cv,[(x-7,y-17),(x+7,y-17),(x+5,y+15),(x-5,y+15)],(.05,.02,.02)); ink(cv,[(x-37,y+3),(x-14,y-22),(x+16,y-22),(x+37,y+3)],7,(.08,.04,.03),1); ink(cv,[(x-34,y+3),(x-14,y+19),(x+14,y+19),(x+34,y+3)],4,(.08,.04,.03),1)
o=on(o,c0,s0); put('div4.png',o,A); print('div4',o.shape)
Y,X=np.mgrid[0:H,0:W].astype(np.float32); Hn,H=H,H0; d=((X-W*.61)/(W*.21))**2+((Y-H*.055)/(H*.066))**2; f=np.clip((1.12-d)/.24,0,1)*A; f*=np.clip((.090*H-Y)/6,0,1); H=Hn; ac,c,s1=canvas(W,H)
for k in range(8):          # eight fingers with pale claws, bent over the belt
    H=H0; x=W*(.445+.043*k+(.022 if k>3 else 0)); y0=H*(.040+.005*abs(k-3.5)); y1=H*(.092-.005*abs(k%4-1.5)); poly(c,[(x-W*.016,y1+H*.002),(x+W*.016,y1+H*.002),(x-W*.002,y1+H*.030)],(.12,.06,.04),1.,False); poly(c,[(x-W*.011,y1+H*.004),(x+W*.011,y1+H*.004),(x-W*.002,y1+H*.024)],(.93,.86,.66),1.,False)
    q=skia.Path(); q.moveTo(x+3,y0); q.quadTo(x+W*.012,(y0+y1)/2,x-2,y1)
    for wd,col,dx,al in((W*.050,(.12,.06,.03),0,1.),(W*.036,(.74,.56,.15),0,1.),(W*.010,(1.,.86,.42),-W*.010,.8)): pt=skia.Paint(AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap,StrokeWidth=wd,Color4f=skia.Color4f(*col,al)); pt.setStyle(skia.Paint.kStroke_Style); c.save(); c.translate(dx,0); c.drawPath(q,pt); c.restore()
q,al=get(ac,s1); fo=o*(1-al)+q*al; f=np.maximum(f,al[...,0]); fo=strokes(np.clip(fo,0,1).astype(np.float32),f,field(fo,2.,8.),[(5,1.8,18,.35,1,.05,.3)],3); put('div4_fists.png',fo,f); print('fists')
im=Image.open('assets/plates/s23/mid.png').convert('RGBA'); w,h=im.size; im.crop((w-420,0,w,h)).transpose(Image.FLIP_LEFT_RIGHT).save('assets/plates/s28/right.png')
