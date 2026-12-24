"""python scenes/s04/mont.py out.jpg cols width t1 t2 ...   the stills of out/frames side by side"""
import sys; from PIL import Image,ImageDraw
o,c,w,*T=sys.argv[1:]; c,w=int(c),int(w); h=w*9//16; im=Image.new('RGB',(c*(w+4),((len(T)+c-1)//c)*(h+18))); d=ImageDraw.Draw(im)
for i,t in enumerate(T): x,y=(i%c)*(w+4),(i//c)*(h+18); im.paste(Image.open(f'out/frames/s04_{float(t):.2f}.png').convert('RGB').resize((w,h),Image.LANCZOS),(x,y+16)); d.text((x+4,y+2),t,fill='white')
im.save(o,quality=90)
