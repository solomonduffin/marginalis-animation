"""python scenes/s19/keep18.py [folder]     keeps the code of scene 18 as it is now (and of the scenes it borrows from) for the page of scene 19 -> out/versions/s19_s18page4 (PIN in scene.py)
Run it when scene 18 has its last final, then render scene 19 again. The copy reads only itself, the kit, the assets, scenes/t_* and scenes/s19/margin.py."""
import os,re,shutil,sys,glob
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); OUT=(sys.argv[1] if len(sys.argv)>1 else 'out/versions/s19_s18page4').replace('\\','/'); SUB=('s17','s02','s12','s13'); tmp=OUT+'_new'
shutil.rmtree(tmp,ignore_errors=True); n=0
for s in ('s18',)+SUB:
    d=tmp if s=='s18' else f'{tmp}/{s}'; os.makedirs(d,exist_ok=True)
    for f in glob.glob(f'scenes/{s}/*.py')+glob.glob(f'scenes/{s}/*.json'):
        x=open(f,encoding='utf-8').read(); x=re.sub(r'scenes/(s18|s17|s02|s12|s13)(?=[/\'"])',lambda m:OUT if m[1]=='s18' else f'{OUT}/{m[1]}',x)
        if f.endswith('.py'): compile(x,f,'exec')          # somebody is typing in it: stop, the old copy stays
        open(d+'/'+os.path.basename(f),'w',encoding='utf-8',newline='\n').write(x); n+=1
shutil.rmtree(OUT,ignore_errors=True); os.replace(tmp,OUT); print(OUT,n,'files')
