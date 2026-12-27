import sys,subprocess
sys.path.insert(0,'tools'); import net,commons
sys.stdout.reconfigure(encoding='utf-8')
r=commons.search('Boullée cénotaphe Newton',None,8)
for x in r: print(x['title'][:100],x['w'],x['h'],x['lic'],x['url'])
u="File:A Newton - élévation perspective - projet n° 14 - planche n° 6 - dessin - Boullée (sig.) - btv1b531645749.jpg"
for x in r:
    if 'btv1b531645749' in x['title']: subprocess.run([sys.executable,'tools/fetch.py',x['url'],'colossus3','boullee_newton','--title','A Newton, elevation perspective','--creator','Etienne-Louis Boullee','--date','1784','--holder','Bibliotheque nationale de France','--page',x['page'],'--license','Public domain','--use','film','--max','5000','--notes','tiny trees against one great plain mass; wash sky'])
for q in ('Boullée Newton coupe intérieur nuit','Carceri Piranesi','Samrat Yantra','Encyclopédie métier'):
    try:
        for x in commons.search(q,None,6): print(q,'|',x['title'][:90],x['w'],x['h'],x['lic'],x['url'])
    except BaseException as e: print('ERR',q,str(e)[:90])
