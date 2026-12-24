import sys; from PIL import Image
fs=sys.argv[1].split(','); c=int(sys.argv[2]); w=int(sys.argv[3]); h=w*9//16; o=Image.new('RGB',(c*w,-(-len(fs)//c)*h))
for i,f in enumerate(fs): o.paste(Image.open(f'out/frames/t_tear_{float(f):.2f}.png').resize((w,h),Image.LANCZOS),((i%c)*w,(i//c)*h))
o.save('out/frames/_tt.png')
