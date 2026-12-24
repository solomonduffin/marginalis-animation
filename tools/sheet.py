"""Contact sheet: python tools/sheet.py out.jpg [--cols 5] [--cell 380] img1 img2 ... (or a folder)"""
import argparse,os,glob
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
a=argparse.ArgumentParser(); a.add_argument('out'); a.add_argument('imgs',nargs='+'); a.add_argument('--cols',type=int,default=5); a.add_argument('--cell',type=int,default=380); o=a.parse_args()
fs=[]
for p in o.imgs:
    fs+= sorted(sum([glob.glob(os.path.join(p,e)) for e in('*.jpg','*.png','*.jpeg')],[])) if os.path.isdir(p) else [p]
c=o.cell; rows=(len(fs)+o.cols-1)//o.cols; S=Image.new('RGB',(o.cols*c,rows*(c+16)),'#2a2a2a'); d=ImageDraw.Draw(S)
for i,f in enumerate(fs):
    im=Image.open(f); im.draft('RGB',(c*2,c*2)); w,h=im.size; im=im.convert('RGBA'); im.thumbnail((c-6,c-6)); x,y=(i%o.cols)*c,(i//o.cols)*(c+16); S.paste(im,(x+3,y+16),im); d.text((x+4,y+2),os.path.basename(f)[:46],fill='#ffd')
S.save(o.out,quality=88); print(o.out,S.size,len(fs))
