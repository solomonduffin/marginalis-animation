"""the flat village seen straight from above: page 5.33 x 3 units, 720 px a unit. village.py z -> page.png (no discs), flat.jpg (discs at height z)"""
import sys,numpy as np; sys.path[:0]=['.','out/check/dim']
from PIL import Image,ImageDraw,ImageFilter; from scipy import ndimage as nd; from prep_hand import section
K=720; W,H=3840,2160; Z=float(sys.argv[1]) if len(sys.argv)>1 else 1.3
px=lambda x,y:(W/2+x*K,H/2-y*K)
v=Image.open('assets/plates/s01/vel_a.jpg').convert('RGB').resize((W,H),Image.LANCZOS).convert('RGBA')
rng=np.random.default_rng(4)
def put(f,x,y,h,flip=False,rot=0,box=None):
    a=Image.open('assets/cut/'+f).convert('RGBA'); a=a.crop(a.getbbox()); 
    if flip: a=a.transpose(Image.FLIP_LEFT_RIGHT)
    k=h*K/a.height; a=a.resize((max(1,round(a.width*k)),round(h*K)),Image.LANCZOS)
    if rot: a=a.rotate(rot,expand=True,resample=Image.BICUBIC)
    X,Y=px(x,y); p=(round(X-a.width/2),round(Y-a.height)); sh=Image.new('RGBA',v.size,(0,0,0,0)); m=a.getchannel('A').filter(ImageFilter.GaussianBlur(5)).point(lambda q:q*.45); sh.paste((40,22,8,255),(p[0]+5,p[1]+7),m); v.alpha_composite(sh); v.alpha_composite(a,(max(0,p[0]),max(0,p[1]))) if p[0]>=0 and p[1]>=0 else v.paste(a,p,a)
d=ImageDraw.Draw(v)
# ruled lines, as in a book before it is written
for y in np.arange(-1.42,1.45,.142): X0,Y=px(-2.6,y); X1,_=px(2.6,y); d.line((X0,Y,X1,Y),fill=(176,120,96,90),width=2)
S15='s15/w_vil_'
put('s15/p_castle.png',1.75,.62,.80); put('s05/chapel.png',2.35,-.55,.80); put('s02/tree_round.png',-2.2,.85,.42); put('s02/tree_flora.png',2.12,.10,.55); put('s02/tree_flora3.png',.88,.72,.60); put('s02/tree_round.png',-1.55,1.05,.34); put('s15/p_moathouse.png',-2.25,-.35,.70); put('s02/tree_flora.png',-1.95,-.55,.52)
# the locked house: a thick wall all round, a barred door, a man asleep inside
hx,hy=-1.27,-1.02; im=Image.open('assets/cut/s05/h2_done.png').convert('RGBA')
put('s15/p_house.png',hx+.02,hy-.02,1.0)
a,b=px(hx-.40,hy+.50); c,e=px(hx+.30,hy+.045); d=ImageDraw.Draw(v); d.rectangle((a,b,c,e),fill=(233,213,172,255),outline=(60,34,16,255),width=16); d.rectangle((a+13,b+13,c-13,e-13),outline=(120,80,44,255),width=4)
for i in range(4): d.line((c-46,b+40+i*62,c+22,b+40+i*62),fill=(60,34,16,255),width=13)
put('s02/b1.png',hx-.24,hy+.055,.26)
put('s02/sheep_group.png',-.35,-1.42,.34); put('s02/dog.png',.62,-1.02,.20,flip=True); put('s02/pig.png',1.42,-1.24,.22); put('s02/goose.png',.2,-1.36,.12); put('s02/plough_v.png',-2.05,-1.28,.40); put('s02/lamb2.png',1.95,-1.3,.2)
PPL=[('orange_3',-.42,.42,1),('redhood_2',1.12,-.10,0),('green_4',.30,.50,0),('pointer_1',-.28,-1.02,0),('yellow_3',.98,-.72,0),('pinkrobe_1',1.38,-.35,0),('pilgrim_4',-.95,.35,1),('redlady_2',.22,-.98,0)]
for n,x,y,f in PPL: put(f'{S15}{n}.png',x,y,.42,flip=bool(f))
v=v.convert('RGB'); v.save('out/check/dim/village.png')
xs=(np.arange(0,W,3)-W/2)/K; ys=(H/2-np.arange(0,H,3))/K; D=section(Z,xs,ys); D=np.asarray(Image.fromarray(D.astype(np.float32)).resize((W,H),Image.BICUBIC)); np.save('out/check/dim/sec.npy',D[::4,::4].astype(np.float32))
A=np.asarray(v).astype(np.float32); n=nd.gaussian_filter(rng.normal(size=(H//2,W//2)),6); n=n/n.std(); n=np.asarray(Image.fromarray(n.astype(np.float32)).resize((W,H)))
D2=D+.006*n; ins=np.clip(-D2*K/2+.5,0,1)[...,None]; rings=np.abs(((D2/.022)%1)-.5)*2; ln=np.clip((rings-.72)/.2,0,1)*np.clip(-D2/.01,0,1); red=np.array([176,34,26.])*(1+.10*n[...,None]); red=red*(1-.5*ln[...,None]); 
sh=np.clip(-(np.roll(np.roll(D2,10,0),7,1))*K/14+.3,0,1); sh=nd.gaussian_filter(sh,7)[...,None]*.5; A=A*(1-sh); A=A*(1-ins)+red*ins
def band(w0,w1,col): 
    global A
    m=np.clip(((w1-w0)/2-abs(D2-(w0+w1)/2))*K/1.5+.5,0,1)[...,None]; A=A*(1-m)+np.array(col)*m
band(-.004,.010,(214,158,48)); band(.010,.0135,(70,38,14)); band(-.009,-.005,(70,14,10))
Image.fromarray(A.clip(0,255).astype(np.uint8)).save('out/check/dim/village_discs.png'); c=Image.fromarray(A.clip(0,255).astype(np.uint8)).crop((W//2-1280-230,H//2-720+60,W//2+1280-230,H//2+720+60)).resize((1280,720),Image.LANCZOS); c.save('out/check/dim/flat.jpg',quality=93)
