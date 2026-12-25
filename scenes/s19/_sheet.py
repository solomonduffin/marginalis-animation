import sys,os
from PIL import Image,ImageDraw
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); T=sys.argv[4:]; h=w*9//16; n=len(T); o=Image.new('RGB',(cols*(w+4),((n+cols-1)//cols)*(h+18))); d=ImageDraw.Draw(o)
for i,t in enumerate(T):
    p=f'out/frames/s19_{float(t):.2f}.png'; x,y=(i%cols)*(w+4),(i//cols)*(h+18); d.text((x+5,y+3),t,fill='white')
    if os.path.exists(p): o.paste(Image.open(p).convert('RGB').resize((w,h),Image.LANCZOS),(x,y+16))
o.save(out,quality=92)
