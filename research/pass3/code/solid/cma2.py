import sys; sys.path.insert(0,'tools'); import net; sys.stdout.reconfigure(encoding='utf-8')
B='https://openaccess-api.clevelandart.org/api/artworks/'
for p in (dict(type='Sculpture',medium='wood',created_after=1350,created_before=1560,limit=60),dict(type='Sculpture',q='polychromy',limit=30),dict(type='Glass',created_after=1150,created_before=1450,limit=40),dict(type='Painting',medium='gold',created_after=1250,created_before=1480,limit=40)):
    print('##',p)
    try: d=net.get(B,dict(has_image=1,cc0='',**p)).json()['data']
    except BaseException as e: print('ERR',str(e)[:200]); continue
    for x in d:
        im=x.get('images') or {}; f=im.get('full') or im.get('print') or {}; print(x['accession_number'],'|',x['title'][:60],'|',x['creation_date'],'|',(x.get('technique') or '')[:60],'|',(im.get('print') or {}).get('url'),'| alt',[ (a.get('print') or a.get('web') or {}).get('url','').split('/')[-1] for a in (x.get('alternate_images') or [])][:9])
