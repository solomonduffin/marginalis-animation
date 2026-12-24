import sys; from PIL import Image,ImageDraw
ts=sys.argv[2].split(','); n=int(sys.argv[3]) if len(sys.argv)>3 else 2; w=1920//n if n>1 else 1600; h=w*9//16; S=Image.new('RGB',(w*n,h*((len(ts)+n-1)//n))); d=ImageDraw.Draw(S)
for i,t in enumerate(ts): S.paste(Image.open(f'out/frames/s04_{float(t):.2f}.png').resize((w-4,h-4),Image.LANCZOS),((i%n)*w,(i//n)*h)); d.text(((i%n)*w+8,(i//n)*h+6),t,fill='#fff')
S.save(sys.argv[1],quality=88)
