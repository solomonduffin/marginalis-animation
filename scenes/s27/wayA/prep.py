"""Finishes the baked parts: closes the ground painting, cuts the hedge at its foot, takes castle and hill apart, makes the hell slab and the paper textures.  .venv/Scripts/python.exe scenes/s27/wayA/prep.py"""
import json,os,numpy as np,cv2; from PIL import Image,ImageDraw,ImageFilter; Image.MAX_IMAGE_PIXELS=None
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..')); O='assets/plates/s27/wayA_'; P=json.load(open(O+'parts.json')); op=lambda n:Image.open(O+n+'.png').convert('RGBA')
g=op('ground'); x0,y0,w,h=P['ground']; a=np.asarray(g).copy()
gr=a[700:900,4200:6400,:3]; tile=np.concatenate([gr,gr[::-1]],0); tile=np.concatenate([tile,tile[:,::-1]],1); base=np.tile(tile,(h//tile.shape[0]+1,w//tile.shape[1]+1,1))[:h,:w].astype(np.float32); rgb=a[...,:3].astype(np.float32); al=a[...,3:]/255.
lum=rgb.mean(2); strip=np.zeros((h,w),bool); strip[:98]=True; strip&=(lum<92)                 # the dark helper strip under hills and hedge becomes grass
strip|=(np.arange(h)[:,None]>430)&(np.arange(w)[None]<1720)&(lum<75)&(np.arange(h)[:,None]<500)&(np.arange(w)[None]<1720)
m=cv2.GaussianBlur((al[...,0]>.6).astype(np.float32)*(~strip),(0,0),3)[...,None]; m=np.clip(m*1.6-.6,0,1); base[:140]=base[:140]*1.12; Image.fromarray((rgb*m+base*(1-m)).clip(0,255).astype(np.uint8)).save(O+'ground2.png')
hd=op('hedge'); k=150-P['hedge'][1]; hd.crop((0,0,hd.width,k)).save(O+'hedge2.png'); P['hedge2']=[P['hedge'][0],P['hedge'][1],hd.width,k]
c=op('castle'); poly=[(66,400),(62,225),(150,225),(158,100),(290,30),(370,30),(378,240),(470,240),(476,165),(575,165),(577,318),(500,356),(455,372),(420,398),(330,432),(290,434),(150,430)]; mk=Image.new('L',c.size,0); ImageDraw.Draw(mk).polygon(poly,fill=255); mk=np.asarray(mk.filter(ImageFilter.GaussianBlur(1)))/255.; A=np.asarray(c).astype(np.float32)
k=A.copy(); k[...,3]*=mk; k=k[:440]; Image.fromarray(k.astype(np.uint8)).save(O+'keep.png'); P['keep']=[P['castle'][0],P['castle'][1],k.shape[1],k.shape[0]]; q=A.copy(); q[...,3]*=1-mk; Image.fromarray(q.astype(np.uint8)).save(O+'hill.png'); P['hill']=P['castle']
# hell: a slab cut from the brown foreground
j={q['file']:q for q in json.load(open('assets/plates/hell3/layers.json'))}; lift=lambda im,k=1.9,g=.85:Image.fromarray(np.dstack([(np.clip((np.asarray(im)[...,:3]/255.)**g*k,0,1)*255).astype(np.uint8),np.asarray(im)[...,3]]))
for n,wd in(('mid_house',1500),('mid_rock',1000),('near_left',1300),('near_wall',2000),('near_right',1700),('far',3600)): im=Image.open(f'assets/plates/hell3/{n}.png').convert('RGBA'); im=im.resize((wd,int(im.height*wd/im.width)),3); im=lift(im); im.save(O+f'h_{n}.png'); P['h_'+n]=[0,0,im.width,im.height]
s=Image.open('assets/plates/hell3/sky.jpg').convert('RGB').crop((2600,0,7394,1500)); s=s.resize((2400,int(1500*2400/4794)),3); Image.fromarray((np.clip((np.asarray(s)/255.)**.85*1.7,0,1)*255).astype(np.uint8)).save(O+'h_sky.png')
# crumple height: sums of |distance to a line| are flat facets with sharp creases, at three sizes; the coordinates are bent by the coarser one so that no line runs right through
R=np.random.RandomState(5); n=1024; Y,X=np.mgrid[0:n,0:n]/n*8.
def folds(X,Y,m,s):
    h=np.zeros_like(X)
    for i in range(m): an=R.rand()*6.283; d=(X*np.cos(an)+Y*np.sin(an))*s+R.rand()*2; h+=np.abs(d%2-1)*R.choice([-1,1])
    return h/m**.5
h1=folds(X,Y,7,.45); h2=folds(X+h1*.9,Y-h1*.7,8,1.1); h3=folds(X+h2*.35,Y+h2*.4,9,2.6); hh=h1*.55+h2*.28+h3*.13; hh=(hh-hh.min())/np.ptp(hh); Image.fromarray((hh*65535).astype(np.uint16)).save(O+'crumple.png'); json.dump(P,open(O+'parts.json','w'),indent=0)
v=np.asarray(Image.open('assets/plates/s15/land_back.jpg').convert('RGB').resize((1024,1024))); Image.fromarray(v).save(O+'vellum.png')
