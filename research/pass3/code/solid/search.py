"""search CC0 museum APIs: search.py met|cma "query" [n]"""
import sys,os; sys.path.insert(0,'tools'); import net; sys.stdout.reconfigure(encoding='utf-8')
w,q=sys.argv[1:3]; n=int(sys.argv[3]) if len(sys.argv)>3 else 12
if w=='cma':
    d=net.get('https://openaccess-api.clevelandart.org/api/artworks/',dict(q=q,limit=n,has_image=1,cc0='')).json()['data']
    for x in d:
        im=x.get('images') or {}; f=(im.get('full') or im.get('print') or im.get('web') or {}); print(x['accession_number'],'|',x['title'][:70],'|',x['creation_date'],'|',(x.get('type')),'|',f.get('width'),f.get('height'),'|',(im.get('print') or {}).get('url'),'| alt',len(x.get('alternate_images') or []),'|',x['url'])
else:
    ids=net.get('https://collectionapi.metmuseum.org/public/collection/v1/search',dict(q=q,hasImages='true',**({'departmentId':17} if w=='met' else {}))).json().get('objectIDs') or []
    k=0
    for i in ids:
        try: x=net.get(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}').json()
        except BaseException as e: continue
        if not x.get('isPublicDomain') or not x.get('primaryImage'): continue
        print(i,'|',x['title'][:70],'|',x['objectDate'],'|',x['medium'][:60],'|',x['primaryImage'],'| more',len(x['additionalImages'])); k+=1
        if k>=n: break
