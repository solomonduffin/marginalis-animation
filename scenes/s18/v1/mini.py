"""s18: small copies of the shared puppets (the page holds thirty at once). Same rigs, same paint, about twice their size on screen. Only reads assets/cut/cast."""
import json,os,sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cv2; cv2.setNumThreads(2)
O='assets/cut/s18/mini/'; SRC='assets/cut/cast/'
H=dict(rabbit=900,rabbit_spear=900,rabbit_horn=900,worrier=820,oni=860,cock=620,laundry=900,lord_feather=820,violet=820,simurgh=760,cloak_one=720,ethiopian_green=640,ethiopian_halo=640,nasca_sun=900,tengu_toy=760,elephant_blue=820,elephant_pink=820,lantern=700,neck=800,dog=760,pig=700,cat=900,snail_knight=640,knight=600,sulker=820,hellmouth=1200,giant=900,stocking=1000,sewer=1000,nurikabe=600,snail=700,whome=800,sitter=900,helper=800,red_one=520,div=760,bull=820,sheep=820)
def one(n):
    r=json.load(open(SRC+n+'/rig.json',encoding='utf-8')); k=min(1.,H[n]/r['height']); os.makedirs(O+n,exist_ok=True); fs=set()
    for p in r['parts'].values():
        fs|={p['img'],*p.get('faces',{}).values()}; p['pivot']=[v*k for v in p['pivot']]
        if 'at' in p: p['at']=[v*k for v in p['at']]
    r['height']*=k; r['foot']=[v*k for v in r.get('foot',(0,0))] if 'foot' in r else r['parts'][next(a for a,b in r['parts'].items() if not b.get('parent'))]['pivot']; r['mini']=k
    for f in fs:
        a=cv2.imread(SRC+n+'/'+f,-1).astype(np.float32); w,h=max(2,round(a.shape[1]*k)),max(2,round(a.shape[0]*k)); 
        if a.shape[2]==3: a=np.dstack([a,np.full(a.shape[:2],255,np.float32)])
        a[...,:3]*=a[...,3:]/255; a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA); a[...,:3]/=np.maximum(a[...,3:],1e-3)/255; os.makedirs(os.path.dirname(O+n+'/'+f),exist_ok=True); cv2.imwrite(O+n+'/'+f,a.clip(0,255).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,2])
    json.dump(r,open(O+n+'/rig.json','w')); return n,round(k,3),len(fs)
if __name__=='__main__':
    ns=sys.argv[1:] or list(H)
    with ThreadPoolExecutor(4) as ex: print(list(ex.map(one,ns)))
    print(sum(os.path.getsize(os.path.join(d,f)) for d,_,q in os.walk(O) for f in q)/1e6,'MB')
