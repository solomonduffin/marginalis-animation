"""python scenes/s29/parts.py out.jpg cell file...: cut-outs side by side on grey"""
import sys,os; from PIL import Image,ImageDraw
F=sys.argv[3:]; c=int(sys.argv[2]); n=min(6,len(F)); W=Image.new('RGB',(n*c,((len(F)+n-1)//n)*c),(120,128,132)); d=ImageDraw.Draw(W)
for i,f in enumerate(F):
    im=Image.open(f).convert('RGBA'); s=im.size; k=(c-24)/max(s); im=im.resize((max(1,int(s[0]*k)),max(1,int(s[1]*k))),Image.LANCZOS); W.paste(im,(i%n*c+12,i//n*c+20),im); d.text((i%n*c+4,i//n*c+2),f"{f.split('/')[-1]} {s}",fill='white')
W.save(sys.argv[1],quality=90)
