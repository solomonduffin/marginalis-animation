"""Search Wikimedia Commons. Usage: python tools/commons.py "query" [-n 20] [--cat "Category:..."] [--min 1500]
Prints: title | WxH | MB | licence | original url. With --sheet out.jpg also makes a numbered thumbnail sheet so you can look at the results."""
import sys,argparse,requests,io,time,re
from PIL import Image,ImageDraw
UA={'User-Agent':'Mozilla/5.0 (compatible; AssetResearch/1.0; generic research script)'}
API='https://commons.wikimedia.org/w/api.php'
def get(params,tries=5):
    for i in range(tries):
        r=requests.get(API,params=params,headers=UA,timeout=40)
        if r.status_code==200: return r.json()
        time.sleep(2*(i+1))
    r.raise_for_status()
def search(q=None,cat=None,n=20):
    p=dict(action='query',format='json',prop='imageinfo',iiprop='url|size|extmetadata|mime',iiurlwidth=330,iiextmetadatafilter='LicenseShortName|Artist|ObjectName|DateTimeOriginal|Credit')
    if cat: p.update(generator='categorymembers',gcmtitle=cat,gcmtype='file',gcmlimit=n)
    else: p.update(generator='search',gsrsearch=q+' filetype:bitmap',gsrnamespace=6,gsrlimit=n)
    d=get(p); out=[]
    for pg in sorted(d.get('query',{}).get('pages',{}).values(),key=lambda x:x.get('index',0)):
        ii=pg.get('imageinfo',[{}])[0]
        if not ii.get('url'): continue
        em=ii.get('extmetadata',{})
        out.append(dict(title=pg['title'],w=ii['width'],h=ii['height'],mb=ii['size']/1e6,lic=em.get('LicenseShortName',{}).get('value','?'),url=ii['url'],thumb=ii.get('thumburl'),page=ii.get('descriptionurl'),credit=re.sub('<[^>]+>','',em.get('Credit',{}).get('value',''))[:80]))
    return out
def sheet(items,path,cols=5,cell=300):
    rows=(len(items)+cols-1)//cols; im=Image.new('RGB',(cols*cell,max(1,rows)*(cell+18)),'#222'); d=ImageDraw.Draw(im)
    for i,it in enumerate(items):
        x,y=(i%cols)*cell,(i//cols)*(cell+18)
        try:
            t=Image.open(io.BytesIO(requests.get(it['thumb'],headers=UA,timeout=30).content)).convert('RGB'); t.thumbnail((cell-6,cell-6)); im.paste(t,(x+3,y+18))
        except Exception as e: pass
        d.text((x+4,y+3),f"{i}: {it['w']}x{it['h']}",fill='#fff'); time.sleep(.05)
    im.save(path,quality=85)
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('q',nargs='?'); a.add_argument('-n',type=int,default=20); a.add_argument('--cat'); a.add_argument('--min',type=int,default=0); a.add_argument('--sheet')
    o=a.parse_args(); sys.stdout.reconfigure(encoding='utf-8')
    res=[r for r in search(o.q,o.cat,o.n) if max(r['w'],r['h'])>=o.min]
    for i,r in enumerate(res): print(f"{i}: {r['title']} | {r['w']}x{r['h']} | {r['mb']:.1f}MB | {r['lic']} | {r['url']}")
    if o.sheet: sheet(res,o.sheet); print('sheet:',o.sheet)
