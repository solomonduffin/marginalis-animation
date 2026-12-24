"""Download one recording (or a JSONL list of them), check that it decodes, measure it, and log its source. The audio twin of tools/fetch.py.
python tools/fetch_audio.py URL NAME --title "..." --creator "..." --date "..." --holder "..." --page "source page url" --license "CC BY 4.0" --use film|refonly --notes "what it is good for"
python tools/fetch_audio.py --list items.jsonl      (each line: url,name,title,creator,date,holder,page,license,use,notes)
Saves audio/raw/NAME.ext and appends research/sources/sound.jsonl: the fields of fetch.py (w,h are 0) plus dur (s), peak (dBTP), lufs, lra, codec, rate, ch.
Licences allowed for --use film: public domain, CC0, CC BY, CC BY-NC(-SA). NEVER -ND, never plain BY-SA (cannot be mixed with NC). A NAME already logged is skipped, so a list can be re-run to rebuild audio/raw."""
import argparse,requests,json,os,time,sys,hashlib,subprocess,re
from urllib.parse import urlparse
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import net   # shared polite turns per host
UA={'User-Agent':'Mozilla/5.0 (compatible; AssetResearch/1.0; generic research script)'}
F=('title','creator','date','holder','page','license','notes')
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); LOG=os.path.join(root,'research','sources','sound.jsonl')
def measure(p):
    j=json.loads(subprocess.run(['ffprobe','-v','error','-print_format','json','-show_format','-show_streams','-select_streams','a:0',p],capture_output=True,text=True,encoding='utf-8',errors='replace').stdout or '{}')
    if not j.get('streams'): return None
    s=j['streams'][0]; e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-map','0:a:0','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,encoding='utf-8',errors='replace').stderr
    t=e[e.rfind('Summary:'):] if 'Summary:' in e else ''
    g=lambda k:(lambda m:float(m[1]) if m else None)(re.search(k+r':\s+(-?[\d.]+)',t))
    return dict(dur=round(float(j['format'].get('duration',0)),2),peak=g('Peak'),lufs=g('I'),lra=g('LRA'),codec=s['codec_name'],rate=int(s['sample_rate']),ch=s['channels'])
def fetch(it):
    done=[json.loads(l) for l in open(LOG,encoding='utf-8')] if os.path.exists(LOG) else []
    old=[d for d in done if d['name']==it['name']]
    if old and os.path.exists(os.path.join(root,old[0]['file'])): print('have',it['name']); return
    l=it.get('license','').lower()
    if it['use']=='film' and (not l or 'nd' in l.replace('-',' ').split() or 'all rights' in l or ('by' in l.replace('-',' ').split() and 'sa' in l.replace('-',' ').split() and 'nc' not in l.replace('-',' ').split()) or not it.get('page')): print('REFUSED licence/page',it['name']); return
    for i in range(6):
        try:
            net.turn(urlparse(it['url']).netloc); r=requests.get(it['url'],headers=UA,timeout=240)
            if r.status_code==200: break
            print('http',r.status_code,it['name'])
            if r.status_code in(401,403,404): return
            w=r.headers.get('retry-after') or '0'; w=int(w) if w.isdigit() else 0
            if w>90: sys.exit(f'STOP: server asks for a {w} s pause. Run the list again after that; finished items are skipped.')
            time.sleep(max(w,5*(i+1)))
        except Exception as e: print('retry',e); time.sleep(4*(i+1))
    else: print('FAILED',it['name']); return
    ext=(re.search(r'\.(wav|flac|mp3|ogg|oga|opus|aiff?|m4a)(?:$|\?)',it['url'],re.I) or [0,'mp3'])[1].lower()
    d=os.path.join(root,'audio','raw'); os.makedirs(d,exist_ok=True); p=os.path.join(d,it['name']+'.'+ext)
    open(p,'wb').write(r.content); m=measure(p)
    if not m or m['dur']<=0: os.remove(p); print('NOT AUDIO',it['name']); return
    rec=dict(name=it['name'],topic='sound',file=os.path.relpath(p,root).replace('\\','/'),w=0,h=0,orig=[0,0],url=it['url'],**{k:it.get(k,'') for k in F},use=it['use'],sha1=hashlib.sha1(r.content).hexdigest(),**m)
    os.makedirs(os.path.dirname(LOG),exist_ok=True)
    if not old:
        with open(LOG,'a',encoding='utf-8') as f: f.write(json.dumps(rec,ensure_ascii=False)+'\n')
    print('OK',rec['file'],m)
if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8',line_buffering=True)
    a=argparse.ArgumentParser(); a.add_argument('url',nargs='?'); a.add_argument('name',nargs='?'); a.add_argument('--list'); a.add_argument('--use',choices=['film','refonly'])
    for k in F: a.add_argument('--'+k,default='')
    o=a.parse_args()
    if o.list:
        for l in open(o.list,encoding='utf-8'):
            if l.strip(): fetch(json.loads(l)); time.sleep(.5)
    else:
        if not(o.url and o.name and o.use): a.error('URL, NAME and --use are required')
        fetch({k:getattr(o,k) for k in F}|dict(url=o.url,name=o.name,use=o.use))
