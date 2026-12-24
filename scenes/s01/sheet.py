import sys
from PIL import Image,ImageDraw
out,sid,ts,c,W=sys.argv[1],sys.argv[2],sys.argv[3].split(','),int(sys.argv[4]),int(sys.argv[5]); H=W*9//16; S=Image.new('RGB',(W*c,H*-(-len(ts)//c)))
for i,t in enumerate(ts): S.paste(Image.open(f'out/frames/{sid}_{float(t):.2f}.png').convert('RGB').resize((W,H),Image.LANCZOS),(i%c*W,i//c*H)); ImageDraw.Draw(S).text((i%c*W+6,i//c*H+4),t,fill=(255,255,0))
S.save(out,quality=91)
