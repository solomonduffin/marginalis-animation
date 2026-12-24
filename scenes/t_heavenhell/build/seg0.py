"""masks for the two enlarged pages, taken at the original scale and scaled up"""
from seg import *
import numpy as np,cv2; from PIL import Image
OLD=dict(pourer=('v',[40,20,645,1475],[[150,1000],[300,420],[350,560],[180,300],[270,250],[360,650],[540,540],[90,1430],[340,1410]],[[400,850],[480,850]]),orangel=('v',[635,170,1270,910],[[1020,630],[1020,470],[830,450],[1130,320],[1220,600],[1130,690],[720,550],[910,700]],[[1200,850]]),violet=('v',[1115,95,1865,1500],[[1620,900],[1570,430],[1380,400],[1700,350],[1800,650],[1560,590],[1500,1460],[1670,1450]],[[1420,900]]),horner=('b',[700,320,1165,835],[[880,600],[895,400],[820,390],[980,380],[840,750],[1080,400],[740,450],[1040,600]],[[700,700]]))
P=dict(v=(HH+'cloisters_vial_angels.jpg',1.,(480,200),2.5,(480,200)),b=(HH+'beatus_met_seventh_angel.jpg',1.7425,(0,0),2.,(1202,549)))
for n,(s,b,p,q) in OLD.items():
    f,K,O,k,c=P[s]; g=lambda a:[a[0]*K+O[0],a[1]*K+O[1]]; j=dict(src=f,box=[*g(b[:2]),*g(b[2:])],pos=[g(a) for a in p],neg=[g(a) for a in q],out=T+n+'_0.png',border=0,keep=1,refine=True)
    r=json.loads(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8765/cut',json.dumps(j).encode()),timeout=100).read()); a=np.asarray(Image.open(T+n+'_0.png'))[...,3].astype(np.float32); a=cv2.resize(cv2.GaussianBlur(a,(0,0),.8),None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); a=np.clip((a-128)*2.2+128,0,255).astype(np.uint8)
    Image.fromarray(np.dstack([np.zeros_like(a)]*3+[a])).save(T+n+'_raw.png'); json.dump(dict(origin=[int((r['origin'][0]-c[0])*k),int((r['origin'][1]-c[1])*k)]),open(T+n+'_raw.json','w')); print(n,r['score'])
