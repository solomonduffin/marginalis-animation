"""find2.py NAME commons|met "query" [n] : waits politely when the search is busy; sheet + list"""
import sys,time,io; sys.path.insert(0,'tools'); sys.stdout.reconfigure(encoding='utf-8'); import net,commons; from PIL import Image,ImageDraw
name,src,q=sys.argv[1:4]; n=int(sys.argv[4]) if len(sys.argv)>4 else 15; D='out/check/reader/find/'; its=[]
if src=='commons':
    for i in range(12):
        p=dict(action='query',format='json',list='search',srsearch=q+' filetype:bitmap',srnamespace=6,srlimit=n); d=net.get(commons.API,p,40).json()
        if 'error' not in d: break
        time.sleep(8+4*i)
    ts=[x['title'] for x in d.get('query',{}).get('search',[])]
    if ts:
        p=dict(action='query',format='json',prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=330,iiextmetadatafilter='LicenseShortName|Artist|DateTimeOriginal',titles='|'.join(ts)); d=net.get(commons.API,p,40).json()
        for g in d['query']['pages'].values():
            ii=g.get('imageinfo',[{}])[0]
            if ii.get('url'): its.append(dict(title=g['title'],w=ii['width'],h=ii['height'],lic=ii.get('extmetadata',{}).get('LicenseShortName',{}).get('value','?'),url=ii['url'].split('?')[0],thumb=ii['thumburl'],page=ii['descriptionurl']))
else:
    d=net.get('https://collectionapi.metmuseum.org/public/collection/v1/search',dict(hasImages='true',q=q),40).json()
    for o in (d.get('objectIDs') or [])[:n]:
        try: r=net.get(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{o}',timeout=40,tries=3).json()
        except Exception as e: continue
        if r.get('isPublicDomain') and r.get('primaryImage'): its.append(dict(title=f"{o} {r['title'][:60]} | {r['artistDisplayName']} | {r['objectDate']}",w=0,h=0,lic='CC0',url=r['primaryImage'],thumb=r['primaryImageSmall'],page=r['objectURL']))
for i,r in enumerate(its): print(f"{i}: {r['title']} | {r['w']}x{r['h']} | {r['lic']} | {r['url']} | {r['page']}")
if its: commons.sheet(its,D+name+'.jpg')
