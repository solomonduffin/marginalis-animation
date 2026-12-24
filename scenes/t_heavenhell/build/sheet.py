"""labels the rendered family frame -> out/frames/cast_heavenhell.jpg"""
from PIL import Image,ImageDraw,ImageFont; import sys; sys.path.insert(0,'.')
from scenes.t_heavenhell.scene import SHEET
i=Image.open('out/frames/t_heavenhell_10.50.png').convert('RGB').resize((2880,1620),Image.LANCZOS); d=ImageDraw.Draw(i); f=ImageFont.truetype('C:/Windows/Fonts/georgia.ttf',34); g=ImageFont.truetype('C:/Windows/Fonts/georgiai.ttf',24)
N=dict(sitter='the Sitter',laundry='basket carrier',sewer='sews and pulls',worrier='bites his nails',sulker='arms folded',whome='"who, me?"',stocking='second puller',giant='big and shy',little='the Little Angel',helper='steadies, catches',violet='bare hands',lute='musician',trumpeter='horn',waver='half figure',golden='rings, gilded')
X=dict(helper=30,lute=20,waver=0,laundry=0,sewer=-10,worrier=30,trumpeter=-20,little=-10)
for q,x,y,h in SHEET:
    cx=(x+X.get(q,0)+960)*1.5; cy=(y+540)*1.5+22
    for t,k,o,c in((q,f,0,(70,44,28)),(N[q],g,40,(125,92,64))): d.text((cx-d.textlength(t,font=k)/2,cy+o),t,font=k,fill=c)
i.save('out/frames/cast_heavenhell.jpg',quality=93); print(i.size)
