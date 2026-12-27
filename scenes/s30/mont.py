"""stills side by side: python scenes/s30/mont.py OUT.jpg cols file..."""
import sys; from PIL import Image
o,c,*f=sys.argv[1:]; c=int(c); w=1920//c; a=[Image.open(x).convert('RGB') for x in f]; h=w*9//16; s=Image.new('RGB',(w*c,h*((len(a)+c-1)//c)))
for i,x in enumerate(a): s.paste(x.resize((w,h),Image.LANCZOS),(i%c*w,i//c*h))
s.save(o,quality=88)
