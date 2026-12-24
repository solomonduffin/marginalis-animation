"""contact sheet of baked poses: look_bk.py OUT.png H name1,name2.."""
import sys,json,glob; from PIL import Image,ImageDraw
J={}; [J.update(json.load(open(f))) for f in glob.glob('assets/cut/s08/bk/bk_*.json')]; out,H,ns=sys.argv[1],int(sys.argv[2]),sys.argv[3].split(','); cols=int(sys.argv[4]) if len(sys.argv)>4 else 7; W=int(H*.92) if len(sys.argv)<6 else int(sys.argv[5]); r=(len(ns)+cols-1)//cols; I=Image.new('RGB',(cols*W,r*(H+30)),(96,62,46)); d=ImageDraw.Draw(I)
for i,n in enumerate(ns):
    a=Image.open(f'assets/cut/s08/bk/{n}.png'); s=H*.84/J[n]['h']; b=a.resize((int(a.size[0]*s),int(a.size[1]*s)),Image.LANCZOS); f=J[n]['p']['foot']; x,y=(i%cols)*W+W//2,(i//cols)*(H+30)+H; d.line([(x-W//2,y),(x+W//2,y)],fill=(140,100,80)); I.paste(b,(int(x-f[0]*s),int(y-f[1]*s)),b); d.text((x-W//2+4,y+4),n,fill='#fff')
I.save(out)
