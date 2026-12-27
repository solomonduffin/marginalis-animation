import sys,glob,os; from PIL import Image,ImageDraw
d,o=sys.argv[1:3]; cols=int(sys.argv[3]) if len(sys.argv)>3 else 3; w=int(sys.argv[4]) if len(sys.argv)>4 else 640; fs=[int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else None
L=[p for p in sorted(glob.glob(d+'/?????.png')) if fs is None or int(os.path.basename(p)[:5]) in fs]; h=w*9//16; S=Image.new('RGB',(cols*w,-(-len(L)//cols)*h))
for i,p in enumerate(L): a=Image.open(p).convert('RGB').resize((w-4,h-4),3); ImageDraw.Draw(a).text((5,3),'%.2f'%(int(os.path.basename(p)[:5])/24),fill=(255,255,0)); S.paste(a,(i%cols*w,i//cols*h))
S.save(o,quality=90)
