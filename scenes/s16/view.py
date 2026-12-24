"""python scenes/s16/view.py out.png a.png b.png ...  put stills on the dark ground, side by side, to look at them"""
import sys; from PIL import Image
L=[Image.open(p).convert('RGBA') for p in sys.argv[2:]]; n=len(L); c=1 if n==1 else 2 if n<5 else 4; w=1920 if n==1 else 960 if n<5 else 640; h=w*9//16; r=(n+c-1)//c; o=Image.new('RGB',(c*w,r*h),(17,17,18))
for i,m in enumerate(L): m=m.resize((w,h),Image.LANCZOS); o.paste(m,((i%c)*w,(i//c)*h),m)
o.save(sys.argv[1])
