import sys; sys.path.insert(0,'tools'); import net; sys.stdout.reconfigure(encoding='utf-8')
for q in ("polychromed wood sculpture saint Germany 15th century","jointed wooden mannequin lay figure","stained glass medieval French 13th century","gold ground panel painting Italian 14th century"):
    print('##',q)
    try: d=net.get('https://api.artic.edu/api/v1/artworks/search',{'q':q,'limit':14,'query[term][is_public_domain]':'true','fields':'id,title,date_display,medium_display,image_id,alt_image_ids'}).json()['data']
    except BaseException as e: print('ERR',str(e)[:200]); continue
    for x in d: print(x['id'],'|',x['title'][:60],'|',x['date_display'],'|',(x['medium_display'] or '')[:60],'|',x['image_id'],'| alt',len(x.get('alt_image_ids') or []))
