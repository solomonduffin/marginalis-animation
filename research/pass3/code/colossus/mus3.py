import sys,json
sys.path.insert(0,'tools'); import net, commons
sys.stdout.reconfigure(encoding='utf-8')
def j(u,p=None):
    try: return net.get(u,p,40).json()
    except (Exception,SystemExit) as e: print('  ERR',str(e)[:120]); return {}
for q in ['Piranesi Carceri imaginary prisons','Boullee','Ledoux architecture','loom machine engraving','perspective architecture Vredeman de Vries','ruled antiphonary leaf']:
    d=j('https://api.artic.edu/api/v1/artworks/search',{'q':q,'query[term][is_public_domain]':'true','fields':'id,title,artist_display,date_display,image_id','limit':6}); print('AIC',q)
    for a in d.get('data',[]): print('  ',a['id'],a['title'][:70],'|',(a['artist_display'] or '')[:30].replace('\n',' '),a['image_id'])
for c in ["Newton's cenotaph","Carceri d'invenzione",'Etienne-Louis Boullée','Boullée Newton','Doppelmayr Atlas Coelestis','Jantar Mantar Jaipur 19th century','Trouvelot nebula','organ Bédos','Carceri Piranesi']:
    try: r=commons.search(c,None,12)
    except (Exception,SystemExit) as e: print('ERR',c,str(e)[:80]); continue
    print('COM',c)
    for x in r[:8]:
        if x['w']>1400: print('  ',x['title'][:90],x['w'],x['h'],x['lic'],x['url'])
