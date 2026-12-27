"""Download one image and log its source. Every asset that may appear in the film MUST come through here.
python tools/fetch.py URL TOPIC NAME --title "..." --creator "..." --date "..." --holder "..." --page "source page url" --license "Public domain" --use film|refonly --notes "what it is good for" [--max 7000] [--crop x0,y0,x1,y1]
Saves research/raw/TOPIC/NAME.(jpg|png) and appends research/sources/TOPIC.jsonl. Licences allowed for --use film: public domain, CC0, CC BY, CC BY-NC(-SA), Gallica non-commercial. NEVER -ND, never plain BY-SA (it cannot be mixed with NC material; the film itself is CC BY-NC-SA 4.0), never "all rights reserved"."""
import argparse,requests,io,json,os,time,sys,hashlib
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
UA={'User-Agent':'Mozilla/5.0 (compatible; AssetResearch/1.0; generic research script)'}
a=argparse.ArgumentParser(); a.add_argument('url'); a.add_argument('topic'); a.add_argument('name')
for k in ('title','creator','date','holder','page','license','notes'): a.add_argument('--'+k,default='')
a.add_argument('--use',choices=['film','refonly'],required=True); a.add_argument('--max',type=int,default=7000); a.add_argument('--crop',help='x0,y0,x1,y1 in pixels of the original, or fractions 0..1: keep only this part, before --max')
o=a.parse_args(); sys.stdout.reconfigure(encoding='utf-8')
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if o.use=='film':
    l=o.license.lower()
    if not l or 'nd' in l.replace('-',' ').split() or 'all rights' in l: sys.exit('REFUSED: licence missing or not usable in the film: '+o.license)
    q=l.replace('-',' ').split()
    if 'by' in q and 'sa' in q and 'nc' not in q: sys.exit('REFUSED for film: plain BY-SA cannot be mixed with the NC sources. Use --use refonly, or find another scan.')
    if not o.page: sys.exit('REFUSED: --page is required for film assets')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import net
r=net.get(o.url)
im=Image.open(io.BytesIO(r.content)); full=im.size; crop=None
if o.crop:
    v=[float(q) for q in o.crop.split(',')]; v=[v[0]*full[0],v[1]*full[1],v[2]*full[0],v[3]*full[1]] if max(v)<=1 else v; crop=[int(round(q)) for q in v]; im=im.crop(crop)
im=im.convert('RGBA' if im.mode in('RGBA','LA','P') and 'transparency' in im.info or im.mode=='RGBA' else 'RGB')
if max(im.size)>o.max: im.thumbnail((o.max,o.max),Image.LANCZOS)
d=os.path.join(root,'research','raw',o.topic); os.makedirs(d,exist_ok=True)
ext='png' if im.mode=='RGBA' else 'jpg'; p=os.path.join(d,o.name+'.'+ext)
im.save(p,**({} if ext=='png' else dict(quality=96,subsampling=0)))
rec=dict(name=o.name,topic=o.topic,file=os.path.relpath(p,root).replace('\\','/'),w=im.size[0],h=im.size[1],orig=list(full),**(dict(crop=crop) if crop else {}),url=o.url,page=o.page,title=o.title,creator=o.creator,date=o.date,holder=o.holder,license=o.license,use=o.use,notes=o.notes,sha1=hashlib.sha1(r.content).hexdigest())
os.makedirs(os.path.join(root,'research','sources'),exist_ok=True)
with open(os.path.join(root,'research','sources',o.topic+'.jsonl'),'a',encoding='utf-8') as f: f.write(json.dumps(rec,ensure_ascii=False)+'\n')
print('OK',rec['file'],im.size,'from',full)
