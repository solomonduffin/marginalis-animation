"""python scenes/s16/sheet3d.py lo|hi t0 t1 every out.png"""
from PIL import Image,ImageDraw; import glob,sys
m,a,b,e,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; L=[p for p in sorted(glob.glob(f'out/frames3d/s16/{m}/*.png')) if a<=int(p[-9:-4])/24<=b and 'tmp' not in p][::e]; c=4; r=(len(L)+c-1)//c; o=Image.new('RGB',(c*600,r*338),(17,17,18)); d=ImageDraw.Draw(o)
for i,p in enumerate(L): q=Image.open(p).convert('RGBA').resize((600,338),Image.LANCZOS); o.paste(q,((i%c)*600,(i//c)*338),q); d.text(((i%c)*600+5,(i//c)*338+4),f'{int(p[-9:-4])/24:.2f}',fill=(255,210,90))
o.save(out); print(len(L))
