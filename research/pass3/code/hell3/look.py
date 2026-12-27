# the look test: the land with parallax and a dozen of the cast on it, 1280 px
import json; from PIL import Image,ImageEnhance; O='assets/plates/hell3/'; K='assets/cut/hell3/'; R={r['file'][:-4]:r for r in json.load(open(O+'layers.json'))}
W,H=5400,3037; c=Image.new('RGB',(W,H)); ox,oy=-1500,-150
def lay(n,dx=0,dy=0,s=1):
    im=Image.open(O+R[n]['file']); a=im.getchannel('A') if im.mode=='RGBA' else None; im=im.convert('RGB')
    if s!=1: im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS); a=a and a.resize(im.size,Image.LANCZOS)
    c.paste(im,(R[n]['at'][0]+ox+dx,R[n]['at'][1]+oy+dy),a)
def fig(n,x,y,h,flip=False,g=1.,rot=0,warm=.08):
    im=Image.open(K+n+'.png').convert('RGBA'); im=im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im; im=im.rotate(rot,expand=True,resample=Image.BICUBIC) if rot else im; s=h/im.height; im=im.resize((max(1,int(im.width*s)),h),Image.LANCZOS); a=im.getchannel('A'); r=ImageEnhance.Brightness(im.convert('RGB')).enhance(g); r=Image.blend(r,Image.new('RGB',r.size,(96,42,14)),warm); c.paste(r,(x-im.width//2,y-h),a)
lay('sky'); lay('far',0,40); 
fig('fish_fly',2500,700,240,g=.8); fig('trumpet_knight',900,520,330,g=.75); fig('puffer',4300,560,210,g=.8); fig('egg_fly',3500,380,150,g=.7)
fig('tower_toes',900,1400,900,g=.62,warm=.35); lay('mid_rock',-60,60); lay('mid_house',150,30)
fig('house_woman',4500,1700,640,g=.6,warm=.35)
lay('near_wall',-250,260,1.1); fig('griet',3350,2380,900,g=.8,flip=True)
for i,(n,h) in enumerate((('hood_grin',430),('deer_man',470),('mason_red',360),('boat_giant',400),('porter_block',430))): fig(n,1050+i*330,2120+i*28,h,g=.72,flip=n in('porter_block',) and False)
lay('near_right',-200,120); lay('near_left',900,300)
fig('horn_hunter',4300,2800,760,g=.95); fig('mouse_moth',1150,2980,560,g=.9); fig('hat_devil',2550,2960,330,g=.8); fig('official_snout',5000,2990,900,g=.85,flip=True); fig('fish_boots',3300,3010,330,g=.85)
im=c.resize((1280,720),Image.LANCZOS).point([int(255*(i/255)**.8) for i in range(256)]*3); im.save('research/pass3/img/hell_land.jpg',quality=90)
