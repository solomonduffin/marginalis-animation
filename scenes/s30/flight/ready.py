"""The devils of the flight, made ready as in s26 (dark rim, one clear colour each, a body) instead of raw cuts. After pack.py: python scenes/s30/flight/ready.py
Reads cards_*.npy + cards.json, writes cards_r0.npy, cards_r1.npy, cards_r.json (the flight loads these). New pictures for the scene are added at the end of the first array."""
import sys,json,os,numpy as np,cv2
sys.path[:0]=['.',os.path.dirname(os.path.abspath(__file__))]; cv2.setNumThreads(4)
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
import tune; from kit import flow as FL
tune.on(); O='assets/plates/s30/'; J=json.load(open(O+'cards.json')); IX=FL.index()
src=open('scenes/s26/scene.py',encoding='utf-8').read(); W=[]
for k in('WHO','EXTRA','JOBS'): W+=src.split(k+"='''" if k!='JOBS' else "JOBS='",1)[1].split("'''" if k!='JOBS' else "'",1)[0].split()
W=[n for n in dict.fromkeys(W) if n in IX]
ALIAS={'dv_d1':'vigne_wing','dv_d3':'vigne_yellow','dv_d4':'vigne_blue','dv_d5':'vigne_hook','dv_d9':'vigne_green','dv_d10':'vigne_red'}
A=[np.load(O+f'cards_{k}.npy',mmap_mode='r') for k in(0,1)]
def cell(im,N):
    h,w=im.shape[:2]; m=6; s=min(1.,(N-2*m)/max(h,w))
    if s<1: im=cv2.resize(im,(round(w*s),round(h*s)),interpolation=cv2.INTER_AREA)
    h2,w2=im.shape[:2]; c=np.zeros((N,N,4),np.uint8); x,y=(N-w2)//2,(N-h2)//2; c[y:y+h2,x:x+w2]=im; return c,[x/N,y/N,(x+w2)/N,(y+h2)/N],w,h,h2
out={}; new=[]
for n,e in J.items():
    q=ALIAS.get(n,n)
    if q in IX:
        im=FL._bake(IX[q],1120 if e['arr']==0 else 2040); c,uv,w,h,p=cell(im,(1024,2048)[e['arr']]); out[(e['arr'],e['layer'])]=c; e.update(uv=uv,w=w,h=h,px=p)
add=[(n,None) for n in W if n not in J]+[(f'star{i:02d}',f'assets/cut/s10/star{i:02d}.png') for i in range(14)]
add+=[(n,p) for n,p in(('bridge_far','assets/cut/s21/bridge8.png'),('toadstool','assets/cut/gags/umbrella/toadstool.png')) if os.path.exists(p)]
for n,p in add:
    if p is None: im=FL._bake(IX[n],1120)
    else: im=np.asarray(Image.open(p).convert('RGBA')).astype(np.float32); im[...,:3]*=im[...,3:]/255; im=im.astype(np.uint8)
    c,uv,w,h,px=cell(im,1024); i=IX.get(n,{}); J[n]=dict(arr=0,layer=len(A[0])+len(new),uv=uv,w=w,h=h,px=px,face=(i.get('facing') or 'front').split()[0],trad=i.get('tradition',''),pose=i.get('pose','')); new.append(c)
for k in(0,1):
    n0=len(A[k]); n=n0+(len(new) if k==0 else 0); M=np.lib.format.open_memmap(O+f'cards_r{k}.npy','w+',np.uint8,(n,*A[k].shape[1:]))
    for i in range(n): M[i]=out[(k,i)] if (k,i) in out else A[k][i] if i<n0 else new[i-n0]
    M.flush(); print(k,n0,n)
for n in W: J[n]['crew']=1
json.dump(J,open(O+'cards_r.json','w')); print('made ready',len(out),'new',len(new),'crew',len(W))
