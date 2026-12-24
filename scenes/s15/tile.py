"""python scenes/s15/tile.py out.png t,t,.. [dir] [cols] [cellw]"""
import sys; from PIL import Image
T=sys.argv[2].split(','); d=sys.argv[3] if len(sys.argv)>3 else 'out/frames3d/s15_test'; c=int(sys.argv[4]) if len(sys.argv)>4 else 2; w=int(sys.argv[5]) if len(sys.argv)>5 else 960; h=w*9//16; S=Image.new('RGB',(w*c,h*((len(T)+c-1)//c)))
for k,t in enumerate(T):
    p=f'{d}/{int(t):05d}.png' if len(sys.argv)>3 and 'test' not in d else f'{d}/t{float(t):05.2f}.png'; S.paste(Image.open(p).convert('RGB').resize((w,h),Image.LANCZOS),((k%c)*w,(k//c)*h))
S.save(sys.argv[1])
