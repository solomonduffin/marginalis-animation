#!/bin/sh
# look.sh name cols t,t,t  : stills in one job, then one contact sheet in the scratch folder given as $SP
cd "$(dirname "$0")/../.."; .venv/Scripts/python.exe render.py s17 --at "$3" --tag "_$1" > /dev/null 2>&1; .venv/Scripts/python.exe - "$1" "$2" "$3" "$SP" <<'P'
import sys,glob,os
from PIL import Image,ImageDraw
n,c,ts,sp=sys.argv[1:5]; c=int(c); ts=[float(x) for x in ts.split(',')]; w=1920//c*1; h=w*9//16; o=Image.new('RGB',(c*w,((len(ts)+c-1)//c)*h)); d=ImageDraw.Draw(o)
for i,t in enumerate(ts):
    f=[g for g in glob.glob('out/frames/s17*') if f'_{t:.2f}' in g and n in g]
    if not f: print('missing',t); continue
    im=Image.open(sorted(f,key=os.path.getmtime)[-1]).convert('RGB').resize((w,h),Image.LANCZOS); o.paste(im,(i%c*w,i//c*h)); d.text((i%c*w+6,i//c*h+4),f'{t:.2f}',fill=(255,60,60))
o.save(f'{sp}/{n}.jpg',quality=90); print('done',n)
P
