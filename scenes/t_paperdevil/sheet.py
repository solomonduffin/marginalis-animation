"""docs/cast/paperdevil.jpg and docs/cast/chaosfool.jpg out of stills. First: render.py t_paperdevil --at 60,..,67 ; render.py t_chaosfool --at 60,..,65,69,70,..,75 (names out/frames/SCENE_60.00.png). Then: python scenes/t_paperdevil/sheet.py"""
from PIL import Image,ImageDraw,ImageFont
import os
F=lambda n:ImageFont.truetype('C:/Windows/Fonts/georgia.ttf',n)
def sheet(scene,rows,out,cols=2,w=960):
    h=w*9//16; c=34; R=(len(rows)+cols-1)//cols; W=Image.new('RGB',(cols*w,R*(h+c)),'#1c1820'); d=ImageDraw.Draw(W)
    for i,(t,txt) in enumerate(rows):
        x,y=i%cols*w,i//cols*(h+c); f=f'out/frames/{scene}_{t:.2f}.png'; W.paste(Image.open(f).convert('RGB').resize((w-4,h),Image.LANCZOS),(x+2,y+c)); d.text((x+10,y+6),txt,font=F(19),fill='#e8dcc0')
    W.save(out,quality=88); print(out,W.size)
sheet('t_paperdevil',[(60,'faces: busy, glee, fear, wrong'),(61,'act: walk, walk, march, march, lift, stop, cower'),(62,'snip(t): 0  .3  .45  1.2  1.68  2.4'),(63,'snip(t): 2.7  2.85  3.05  3.4  3.62  3.8'),(64,'row: march with one wrong (half a step late); stop, fold=24, fear'),(65,'row with wave=(60,1,1.6); open=4.4 of 24'),(66,'ring (back, figure, front); chain up="path"'),(67,'claps(t): 0  .125  .25  .75 / 1.375  1.5  1.625  2.2')],'docs/cast/paperdevil.jpg')
sheet('t_chaosfool',[(60,'STOP  STOPUP  STOP2'),(61,'PULL  PUSH  HEAD'),(62,'AFTER  LIES  SHEARS'),(63,'SNIPDOWN  TOE  LOOK'),(64,'SPLIT  SIT  BACK'),(65,'BACKHEAD  BACKSTOP  STAND'),(66,'faces: shock  worry  cry  happy  wonder  concentrate'),(67,'flip=True: a true mirror picture'),(68,'flip=True: LIES, carried()'),(69,'wrapped()  carried()')]+[(70+i,'the same, black') for i in range(6)],'docs/cast/chaosfool.jpg')
