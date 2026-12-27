import sys,json
sys.path.insert(0,'tools'); import net
sys.stdout.reconfigure(encoding='utf-8')
def j(u,p=None):
    try: return net.get(u,p,40).json()
    except (Exception,SystemExit) as e: print('  ERR',str(e)[:120]); return {}
B='https://collectionapi.metmuseum.org/public/collection/v1/'
for q in ['Piranesi Carceri prison','Boullée','Lequeu','Ledoux architecture','blackwork ornament print','organ builder engraving','Jantar Mantar','loom Encyclopédie','Vredeman de Vries perspective']:
    d=j(B+'search',dict(q=q,hasImages='true')); ids=(d.get('objectIDs') or [])[:7]; print('MET',q,d.get('total'))
    for i in ids:
        o=j(B+f'objects/{i}')
        if o.get('isPublicDomain'): print('  ',i,o['title'][:70],'|',o['artistDisplayName'][:30],o['objectDate'],o['primaryImage'])
for n in ['carina_nebula','PIA03653','GSFC_20171208_Archive_e002054']:
    d=j('https://images-api.nasa.gov/asset/'+n); print(n,[x['href'] for x in d.get('collection',{}).get('items',[])][:4])
