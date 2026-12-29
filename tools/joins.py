"""python tools/joins.py [film.mp4] [-o out/frames/joins.jpg]   every join of the film: 6 frames before, last, first, 6 after"""
import sys,os,subprocess,io,json; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,R); os.chdir(R)
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
a=sys.argv[1:]; out=a[a.index('-o')+1] if '-o' in a else 'out/frames/joins.jpg'; v=a[0] if a and a[0].endswith('.mp4') else 'out/film/film_draft.mp4'
F=json.load(open('edit/film.json',encoding='utf-8')); q=F['scenes'] if 'scenes' in F else F; L=[(x['id'],x.get('dur') or x.get('len')) if isinstance(x,dict) else tuple(x[:2]) for x in (q if isinstance(q,list) else [dict(id=k,**w) for k,w in q.items()])]
L=[x for x in L if x[0] not in F.get('skip',[])]
t=0; J=[]
for i,(s,d) in enumerate(L[:-1]): t+=round(float(d)*24); J.append((s,L[i+1][0],t))
def g(n): r=subprocess.run(['ffmpeg','-v','error','-ss',str(max(0,n/24-.001)),'-i',v,'-frames:v','1','-vf','scale=480:270','-f','image2pipe','-c:v','png','-'],capture_output=True); return Image.open(io.BytesIO(r.stdout)).convert('RGB')
with ThreadPoolExecutor(4) as ex: P=list(ex.map(g,[n+k for *_,n in J for k in(-6,-1,0,6)]))
h=(len(J)+1)//2; im=Image.new('RGB',(3872,h*292),'#111'); d=ImageDraw.Draw(im)
for j,(s,z,n) in enumerate(J):
    x,y=(j//h)*1936,(j%h)*292; d.text((x+4,y+4),f'{s} -> {z}  {n/24:.2f}s   (6 before, last, first, 6 after)',fill='#fff'); [im.paste(P[j*4+k],(x+k*484,y+20)) for k in range(4)]
im.save(out,quality=88); print(out)
