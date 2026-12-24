import sys,json,concurrent.futures as cf; sys.path.insert(0,'tools'); import net
sys.stdout.reconfigure(encoding='utf-8')
B='https://collectionapi.metmuseum.org/public/collection/v1/'
Q=[('screens gold clouds Kyoto','Japan'),('Battles of Ichinotani Yashima screen','Japan'),('Tale of Genji folding screen','Japan'),('Scenes in and around the Capital','Japan'),('pine tree folding screen gold','Japan'),('autumn grasses screen','Japan'),('Shahnama garden','Iran'),('Shah Tahmasp','Iran'),('hunting landscape folio','Iran')]
def g(u):
    try: return json.loads(net.get(u).content)
    except Exception as e: return {}
ids=[]
for q,c in Q:
    r=g(B+f'search?hasImages=true&isPublicDomain=true&geoLocation={c}&q='+q.replace(' ','%20')); l=(r.get('objectIDs') or [])[:14]; ids+=[(i,q) for i in l if i not in [x[0] for x in ids]]
with cf.ThreadPoolExecutor(4) as ex: O=list(ex.map(lambda i:g(B+f'objects/{i[0]}'),ids))
for (i,q),o in zip(ids,O):
    if o.get('isPublicDomain') and o.get('primaryImage'): print(i,q[:14],o['title'][:70],o.get('artistDisplayName','')[:20],o.get('objectDate'),o.get('medium','')[:40],len(o.get('additionalImages',[])),o['primaryImage'],sep='|')
