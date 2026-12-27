"""docs/cast/gags.jpg from the still pages of scene.py. First: python render.py t_gags --at 3.4,13.4,...   Then: python scenes/t_gags/sheet.py"""
import glob,re,sys
from PIL import Image
F=[f'out/frames/t_gags_{i*10+3.4:.2f}.png' for i in range(13)]; W,H,T=1920,1000,75; n=(len(F)+1)//2; o=Image.new('RGB',(W*2,H*n),(110,100,84))
for i,f in enumerate(F): o.paste(Image.open(f).convert('RGB').crop((0,T,W,T+H)),((i%2)*W,(i//2)*H))
o.save('docs/cast/gags.jpg',quality=80); print(o.size)
