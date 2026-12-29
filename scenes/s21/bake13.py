"""finishing order: the goose's open wings, and three faces each for the lady and the man in blue (painted ones, only mouth and pupils worked over).   No graphics card.   python scenes/s21/bake13.py"""
import os,sys,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,cv2,skia,falcon as F
from PIL import Image
C='assets/cut/s21/'; V=F.V
# --- wings, facing right, 640 x 640, origin = the shoulder in the middle. White goose, grey hand quills
F.BACK,F.DARK,F.MID,F.LIGHT,F.LINE,F.CREAM,F.BAR=(214,210,196),(112,110,110),(176,174,168),(244,240,226),(70,64,62),(232,227,211),(186,180,168)
N=640; S=2
W=dict(up=((26,4),(58,-122),(-46,-296),(-72,-4)),back=((26,2),(22,-112),(-176,-226),(-74,4)),mid=((28,0),(66,-56),(-120,-214),(-70,2)),down=((28,0),(64,92),(-58,264),(-72,6)))
def wash(b,i):
    r=np.random.RandomState(i+70); n=b.shape[0]; g=cv2.GaussianBlur(r.normal(0,1,(n,n)).astype(np.float32),(0,0),2.); b[...,:3]*=(1+.05*g/g.std())[...,None]; w=cv2.GaussianBlur(r.normal(0,1,(n,n,2)).astype(np.float32),(0,0),5); w=w/w.std()*1.6; Y,X=np.mgrid[0:n,0:n].astype(np.float32); return cv2.GaussianBlur(cv2.remap(b,X+w[...,0],Y+w[...,1],cv2.INTER_LINEAR),(0,0),1.1)
def flat(a,s):
    b=a.astype(np.float32); b[...,:3]*=b[...,3:]/255; h,w=a.shape[0]//s,a.shape[1]//s; b=b.reshape(h,s,w,s,4).mean((1,3)); return b[...,[2,1,0,3]] if skia.kN32_ColorType==skia.kBGRA_8888_ColorType else b
for i,(n,q) in enumerate(W.items()):
    a=np.zeros((N*S,N*S,4),np.uint8); cv=skia.Surface(a).getCanvas(); cv.scale(S,S); cv.translate(N/2,N/2); F.Bird(cv,i+11).wing(*q,nf=15); b=wash(flat(a,S),i); al=b[...,3:]; Image.fromarray(np.dstack([np.clip(b[...,:3]*255/np.maximum(al,1),0,255),al[...,0]]).astype(np.uint8)).save(C+f'gwing_{n}.png')
    json.dump(dict(x=0,y=0,w=N,h=N),open(C+f'gwing_{n}.json','w'))
# --- faces
INK,LIP,DEEP,TOOTH,SKIN,SHADE,WHITE=(58,34,30),(150,82,64),(66,28,26),(212,196,168),(204,162,128),(146,102,80),(200,184,158)
def face(src,name,fn,Q=8):
    im=np.asarray(Image.open(C+src+'.png').convert('RGBA')).astype(np.float32); h,w=im.shape[:2]; a=np.zeros((h*Q,w*Q,4),np.uint8); cv=skia.Surface(a).getCanvas(); cv.scale(Q,Q); fn(cv); b=cv2.GaussianBlur(flat(a,Q),(0,0),.55); r=np.random.RandomState(3); g=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),.9); b[...,:3]*=(1+.05*g/g.std())[...,None]
    k=b[...,3:]/255; im[...,:3]=im[...,:3]*(1-k)+b[...,:3]; Image.fromarray(np.clip(im,0,255).astype(np.uint8)).save(C+name+'.png'); json.dump(json.load(open(C+src+'.json')),open(C+name+'.json','w'))
def fill(cv,P,c,a=1.): cv.drawPath(F.smooth(P),skia.Paint(AntiAlias=True,Color4f=F.C(c,a)))
def line(cv,P,c,w,a=1.): cv.drawPath(F.smooth(P,False),skia.Paint(AntiAlias=True,Color4f=F.C(c,a),Style=skia.Paint.kStroke_Style,StrokeWidth=float(w),StrokeCap=skia.Paint.kRound_Cap))
def ring(cx,cy,rx,ry,n=10,rot=0.): t=np.linspace(0,2*np.pi,n,endpoint=False); c,s=np.cos(np.radians(rot)),np.sin(np.radians(rot)); x,y=rx*np.cos(t),ry*np.sin(t); return [(cx+c*a-s*b,cy+s*a+c*b) for a,b in zip(x,y)]
def mouth(cv,cx,cy,w,laugh,rot=0.):
    cv.save(); cv.translate(cx,cy); cv.rotate(rot); fill(cv,ring(0,1,w*.72,w*.46),SKIN,.96)          # the painted mouth under a skin of his own colour
    if laugh:
        M=[(-w*.60,-w*.20),(-w*.2,-w*.10),(w*.2,-w*.10),(w*.60,-w*.22),(w*.44,w*.20),(w*.14,w*.44),(-w*.14,w*.44),(-w*.44,w*.20)]; line(cv,M+[M[0]],LIP,2.4); fill(cv,M,DEEP); fill(cv,[(-w*.50,-w*.13),(-w*.2,-w*.05),(w*.2,-w*.05),(w*.50,-w*.15),(w*.36,w*.06),(0,w*.12),(-w*.36,w*.07)],TOOTH); fill(cv,ring(0,w*.32,w*.2,w*.08),(150,78,68)); line(cv,[(-w*.74,-w*.42),(-w*.80,-w*.16),(-w*.66,w*.06)],SHADE,1.6,.8); line(cv,[(w*.74,-w*.44),(w*.80,-w*.18),(w*.66,w*.04)],SHADE,1.6,.8)
    else: O=ring(0,w*.08,w*.30,w*.42); line(cv,O+[O[0]],LIP,2.4); fill(cv,O,DEEP); fill(cv,ring(0,w*.30,w*.15,w*.10),(120,58,52))
    cv.restore()
def wide(cv,x,y,rx,ry,dx,dy=0.):
    fill(cv,ring(x,y,rx+1.2,ry+1.4),INK,.75); fill(cv,ring(x,y,rx,ry),WHITE); fill(cv,ring(x+dx,y+dy,ry*.62,ry*.66),(34,22,22)); cv.drawCircle(x+dx-1.2,y+dy-1.4,1.,skia.Paint(AntiAlias=True,Color4f=F.C((240,232,214)))); line(cv,[(x-rx-2,y-ry-5),(x,y-ry-8),(x+rx+2,y-ry-5)],SHADE,2.,.8)
def merry(cv,x,y,rx): fill(cv,ring(x,y,rx+2,6.4),SKIN,.95); line(cv,[(x-rx,y+3),(x-rx*.4,y-3),(x+rx*.4,y-3),(x+rx,y+3)],INK,2.8,.95); line(cv,[(x-rx*.7,y+6.5),(x,y+4.5),(x+rx*.7,y+6.5)],SHADE,1.3,.7)
def lsh(cv): wide(cv,53,59,9,7.5,4.,1.); wide(cv,97,59,9.5,7.5,4.5,1.); mouth(cv,75,108,24,False)
def lla(cv): merry(cv,53,60,9); merry(cv,97,60,9.5); mouth(cv,75,106,26,True)
def dark(): global SKIN; SKIN=(176,138,110)
def bsh(cv): dark(); wide(cv,114,55,8,6.6,3.6,.6); wide(cv,150,47,5.4,6.2,2.2,.6); mouth(cv,140,100,21,False,-8)
def bla(cv): dark(); merry(cv,114,55,8.5); merry(cv,150,47,5.4); mouth(cv,138,98,23,True,-10)
face('lady_head','lady_shock',lsh); face('lady_head','lady_laugh',lla); face('blue_head','blue_shock',bsh); face('blue_head','blue_laugh',bla)
if len(sys.argv)>1:
    im=Image.new('RGB',(1640,900),(110,150,110)); x=5
    for n in('lady_shock','lady_laugh','blue_shock','blue_laugh'): q=Image.open(C+n+'.png').convert('RGBA'); q=q.resize((q.width*2,q.height*2),3); im.paste(q,(x,5),q); x+=q.width+8
    x=5
    for n in W: q=Image.open(C+f'gwing_{n}.png').resize((400,400),3); im.paste(q,(x,440),q); x+=405
    im.save(sys.argv[1])
