# python crop.py out.jpg maxsize src x0 y0 x1 y1 [src x0 y0 x1 y1 ...] : side-by-side crops
import sys; from PIL import Image; Image.MAX_IMAGE_PIXELS=None
out,m=sys.argv[1],int(sys.argv[2]); a=sys.argv[3:]; ims=[]
for i in range(0,len(a),5):
    im=Image.open('research/raw/'+a[i]).convert('RGB'); b=[int(v) for v in a[i+1:i+5]]
    if b[2]>0: im=im.crop(b)
    im.thumbnail((m,m),Image.LANCZOS); ims.append(im)
W=sum(i.width+8 for i in ims); H=max(i.height for i in ims); S=Image.new('RGB',(W,H),(90,90,90)); x=0
for i in ims: S.paste(i,(x,0)); x+=i.width+8
S.save(out,quality=88); print(S.size)
