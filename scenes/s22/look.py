"""sheet of cut-outs on grey: look.py out.jpg cell cols files.."""
import sys
from PIL import Image
o,c,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); F=sys.argv[4:]; r=(len(F)+n-1)//n; S=Image.new('RGB',(n*c,r*c),(122,112,140))
for i,f in enumerate(F):
    m=Image.open(f).convert('RGBA'); m.thumbnail((c-12,c-12),Image.LANCZOS); S.paste(m,((i%n)*c+6,(i//n)*c+6),m)
S.save(o,quality=92)
