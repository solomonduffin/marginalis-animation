"""sheet.py out.jpg cols width files..."""
import sys; from PIL import Image
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=[Image.open(f).convert('RGB') for f in sys.argv[4:]]; h=round(L[0].height*w/L[0].width); W=Image.new('RGB',(c*w,-(-len(L)//c)*h))
for i,a in enumerate(L): W.paste(a.resize((w,h),Image.LANCZOS),(i%c*w,i//c*h))
W.save(o,quality=91)
