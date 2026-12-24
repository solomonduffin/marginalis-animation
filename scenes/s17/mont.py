import sys; from PIL import Image,ImageDraw
ts=[float(x) for x in sys.argv[2].split(',')]; c=int(sys.argv[3]) if len(sys.argv)>3 else 4; tag=sys.argv[4] if len(sys.argv)>4 else 's17'; w=1920//c; h=w*9//16; S=Image.new('RGB',(c*w,((len(ts)+c-1)//c)*h)); d=ImageDraw.Draw(S)
for i,t in enumerate(ts): a=Image.open(f'out/frames/{tag}_{t:.2f}.png').convert('RGB').resize((w-3,h-3),Image.LANCZOS); S.paste(a,((i%c)*w,(i//c)*h)); d.text(((i%c)*w+6,(i//c)*h+4),f'{t:.2f}',fill='#a00')
S.save(sys.argv[1],quality=90)
