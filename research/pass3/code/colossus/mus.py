import sys,json,urllib.parse
sys.path.insert(0,'tools'); import net
sys.stdout.reconfigure(encoding='utf-8')
def j(u,p=None):
    try: return net.get(u,p,40).json()
    except (Exception,SystemExit) as e: print('  ERR',str(e)[:120]); return {}
for q in ['choir book leaf gradual','antiphonary','blackwork ornament niello print','Piranesi Carceri','Trouvelot','Ledoux','organ design','nebula']:
    d=j('https://openaccess-api.clevelandart.org/api/artworks/',dict(q=q,cc0=1,has_image=1,limit=8)); print('CMA',q)
    for a in d.get('data',[]): im=a['images'].get('full') or a['images'].get('print'); print('  ',a['id'],a['title'][:70],a.get('creation_date'),im and (im['width'],im['height'],im['url'][-60:]))
for q in ['orion nebula hubble mosaic','eagle nebula pillars','carina nebula cosmic cliffs','milky way center spitzer','solar eclipse corona']:
    d=j('https://images-api.nasa.gov/search',dict(q=q,media_type='image',page_size=6)); print('NASA',q)
    for a in d.get('collection',{}).get('items',[])[:6]: print('  ',a['data'][0]['nasa_id'],a['data'][0]['title'][:80],a['data'][0].get('center'))
