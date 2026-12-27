import sys,subprocess
sys.path.insert(0,'tools'); import commons
def go(q,key,name,title,by,date,holder,notes):
    try: r=commons.search(q,None,10)
    except BaseException as e: print('ERR',str(e)[:90]); return
    for x in r:
        if key in x['title']:
            lic='CC0' if 'CC0' in x['lic'] else 'Public domain'
            subprocess.run([sys.executable,'tools/fetch.py',x['url'],'colossus3',name,'--title',title,'--creator',by,'--date',date,'--holder',holder,'--page',x['page'],'--license',lic,'--use','film','--max','5000','--notes',notes]); return
    print('not found',q)
go('Boullée cénotaphe Newton BnF','btv1b531645749','boullee_newton','A Newton, elevation in perspective','Etienne-Louis Boullee','1784','Bibliotheque nationale de France','tiny trees against one great plain mass')
go('Boullée Newton coupe intérieur nuit','04 - Coupe','boullee_newton_night','Cenotaph for Newton, section, night inside by day','Etienne-Louis Boullee','1784','Bibliotheque nationale de France','stars are holes in the wall: source of the box of night')
go('Carceri Piranesi','16Pfeiler','piranesi_carceri_16','Carceri, plate 16, the pier with chains','Giovanni Battista Piranesi','1761','see page','line weight, tiny people, great piers')
