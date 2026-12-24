"""Shared polite downloader: every process takes turns per host, and a 429 makes everybody wait."""
import os,time,msvcrt,requests
from urllib.parse import urlparse
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D=os.path.join(R,'logs','net'); os.makedirs(D,exist_ok=True)
UA={'User-Agent':'Mozilla/5.0 (compatible; AssetResearch/1.0; generic research script)'}
GAP={'commons.wikimedia.org':.25,'upload.wikimedia.org':.12}
def turn(host,push=0):
    p=os.path.join(D,host.replace(':','_')+'.slot'); f=open(p,'a+')
    while True:
        try: f.seek(0); msvcrt.locking(f.fileno(),msvcrt.LK_NBLCK,1); break
        except OSError: time.sleep(.03)
    try:
        f.seek(0); s=f.read().strip(); nxt=float(s) if s else 0.; now=time.time(); at=max(now,nxt); at2=at+(push or GAP.get(host,.15)); f.seek(0); f.truncate(); f.write(repr(at2)); f.flush()
    finally: f.seek(0); msvcrt.locking(f.fileno(),msvcrt.LK_UNLCK,1); f.close()
    if at>now: time.sleep(min(60,at-now))
def get(url,params=None,timeout=180,tries=8):
    h=urlparse(url).netloc; r=None
    for i in range(tries):
        turn(h)
        try: r=requests.get(url,params=params,headers=UA,timeout=timeout)
        except requests.RequestException as e: print('retry',str(e)[:90]); time.sleep(2*(i+1)); continue
        if r.status_code==200: return r
        if r.status_code in(429,503): turn(h,push=min(20,float(r.headers.get('Retry-After') or 3+2*i))); continue
        if r.status_code in(400,403,404,410): break
        time.sleep(2)
    if r is not None: r.raise_for_status()
    raise SystemExit('FAILED '+url)
