"""s21 helpers. Everything is in 'P' pixels: the scan spinola_may_music cropped at [4040:5530,1420:4260] (P.png). Masks are float 0..1 on the P canvas."""
import os,sys,json,urllib.request,numpy as np,cv2
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); cv2.setNumThreads(4)
F='assets/cut/_inputs/s21/'; C='assets/cut/s21/'; L='assets/plates/s21/'; PH,PW=1490,2840
for d in(F,C,L): os.makedirs(d,exist_ok=True)
def P(): return np.asarray(Image.open(F+'P.png').convert('RGB')).astype(np.float32)
def call(op,j): return json.loads(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8765/'+op,json.dumps(j).encode()),timeout=90).read())
def sam(n,box=None,again=False,src=F+'P.png',shape=(PH,PW),**k):
    f=F+'m_'+n+'.png'
    if again or not os.path.exists(f):
        r=call('cut',dict(src=src,box=box,out=F+'t.png',border=0,**k)); a=np.asarray(Image.open(F+'t.png'))[...,3]; m=np.zeros(shape,np.uint8); x,y=r['origin']; x0,y0=max(0,x),max(0,y); a=a[y0-y:,x0-x:]; h=min(a.shape[0],shape[0]-y0); w=min(a.shape[1],shape[1]-x0); m[y0:y0+h,x0:x0+w]=a[:h,:w]; Image.fromarray(m).save(f); print(n,r['score'])
    return np.asarray(Image.open(f)).astype(np.float32)/255
def poly(pts,f=0,shape=(PH,PW)):
    z=np.zeros(shape,np.uint8); cv2.fillPoly(z,[np.array(pts,float).round().astype(np.int32)],255,lineType=cv2.LINE_AA); z=z.astype(np.float32)/255; return cv2.GaussianBlur(z,(0,0),f) if f else z
def grow(m,r):
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*abs(r)+1,)*2); return cv2.dilate(m,k) if r>0 else cv2.erode(m,k)
def lama(rgb,m,maxs=1400):
    Image.fromarray(np.clip(rgb,0,255).astype(np.uint8)).save(F+'t_a.png'); Image.fromarray((np.clip(m,0,1)*255).astype(np.uint8)).save(F+'t_m.png'); r=call('patch',dict(src=F+'t_a.png',mask=F+'t_m.png',out=F+'t_o.png',maxs=maxs)); assert 'error' not in r,r; return np.asarray(Image.open(F+'t_o.png').convert('RGB')).astype(np.float32)
def put(name,rgb,m,off=(0,0),d=C):
    """save a layer cropped to its mask; <name>.json keeps x,y of the crop in P pixels"""
    ys,xs=np.where(m>.02); y0,y1,x0,x1=max(0,ys.min()-3),ys.max()+4,max(0,xs.min()-3),xs.max()+4; a=np.dstack([np.clip(rgb,0,255),np.clip(m,0,1)*255]).astype(np.uint8)[y0:y1,x0:x1]; Image.fromarray(a).save(d+name+'.png',compress_level=3); json.dump(dict(x=int(x0+off[0]),y=int(y0+off[1]),w=a.shape[1],h=a.shape[0]),open(d+name+'.json','w'))
def over(bg,rgb,m): return bg*(1-m[...,None])+rgb*m[...,None]
def show(f,a,box=None,s=1.):
    if box: a=a[box[1]:box[3],box[0]:box[2]]
    a=np.clip(a,0,255).astype(np.uint8); a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); Image.fromarray(a).save(F+f)
