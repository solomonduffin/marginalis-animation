"""out/frames/cast_page.jpg from the rendered test frames of scenes/t_page"""
from PIL import Image,ImageDraw,ImageFont
F='out/frames/t_page_'; W,H=960,540; g=34; C=[('0.50',"page(S,'ivy')   act 1, leaves only"),('1.50',"page(S,'full')   scene 18, finished"),('9.10',"page(S,'full',k=.10,red=900)   the thread turns into a vine"),('9.45',"page(S,'full',k=.45)"),('2.50',"full border at scale 1"),('3.50',"ivy border at scale 1"),('4.50',"hole()   r 14 to 260, tear 0 to 1, with and without light"),('7.50',"hole(slit)   seam(k)   thread()   dimple()"),('8.35',"suck=(x,y,.35)   buckle()   rays()"),('8.70',"suck=(x,y,.70)"),('13.95',"vine() on any path   sprig_*.png"),('14.40',"page(S,'bare')   wind=.8   spiral_in()"),('6.50',"hole()   r 900"),('15.50',"punched()   part='back', part='lip'   dimple()"),('17.50',"tear_open()   tug()")]
bg=Image.open('assets/cut/page/patch.png').convert('RGB'); bg=Image.merge('RGB',[c.point(lambda v,m=m:int(v*m)) for c,m in zip(bg.split(),(.93,.975,1.02))]); o=Image.new('RGB',(W*3+g*4,(H+58)*5+110)); 
for x in range(0,o.width,1024):
    for y in range(0,o.height,1024): o.paste(bg,(x,y))
d=ImageDraw.Draw(o); f=ImageFont.truetype('georgia.ttf',44); f2=ImageFont.truetype('georgia.ttf',24); d.text((g,28),'THE PAGE   vellum, holes, red silk, borders that grow    (kit/page.py)',fill=(60,36,24),font=f)
for i,(n,t) in enumerate(C):
    x=g+(i%3)*(W+g); y=100+(i//3)*(H+58); im=Image.open(F+n+'.png').convert('RGB').resize((W,H),Image.LANCZOS); o.paste(im,(x,y)); d.rectangle([x-1,y-1,x+W,y+H],outline=(90,60,40)); d.text((x,y+H+8),t,fill=(70,42,28),font=f2)
o.save('out/frames/cast_page.jpg',quality=91); print(o.size)
