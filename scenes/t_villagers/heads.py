"""grid view of finished heads: python heads.py out.jpg H name..."""
import sys; from PIL import Image,ImageDraw
H=int(sys.argv[2]); I=[]
for n in sys.argv[3:]:
    a=Image.open(f'assets/cut/cast/{n}/head.png').convert('RGBA'); b=Image.new('RGB',a.size,(120,126,134)); b.paste(a,(0,0),a); k=H/a.height; b=b.resize((int(a.width*k),H),Image.LANCZOS); d=ImageDraw.Draw(b)
    for x in range(0,a.width,20): d.line([x*k,0,x*k,H],fill=(0,230,230) if x%100==0 else (0,130,140)); d.text((x*k+1,1),str(x),fill=(255,255,0))
    for y in range(0,a.height,20): d.line([0,y*k,b.width,y*k],fill=(0,230,230) if y%100==0 else (0,130,140)); d.text((1,y*k+1),str(y),fill=(255,255,0))
    d.text((60,H-16),n,fill=(255,40,40)); I.append(b)
cols=int(len(I)**.5+.99); rows=[I[i:i+cols] for i in range(0,len(I),cols)]; S=Image.new('RGB',(max(sum(i.width+6 for i in r) for r in rows),len(rows)*(H+6)))
for j,r in enumerate(rows):
    x=0
    for i in r: S.paste(i,(x,j*(H+6))); x+=i.width+6
S.save(sys.argv[1],quality=88); print(S.size)
