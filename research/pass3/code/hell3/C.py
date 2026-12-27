# C.py batch.py [names...] : cut through the server, clean the edge colour, contact sheet
import sys,json,os,urllib.request,urllib.error,runpy; import numpy as np,cv2
from PIL import Image,ImageDraw
H=os.path.dirname(os.path.abspath(__file__)); T='out/check/hell3_tmp'; O='assets/cut/hell3'; os.makedirs(T,exist_ok=True); os.makedirs(O,exist_ok=True)
def call(j):
    try: return json.loads(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8765/cut',json.dumps(j).encode()),timeout=300).read())
    except urllib.error.HTTPError as e: return json.loads(e.read())
def clean(p,shrink=1.0,soft=.8,smooth=1.6):
    """pull the edge in by about one pixel and carry the inner colours outwards, so no background colour is left"""
    a=(p if isinstance(p,np.ndarray) else np.asarray(Image.open(p).convert('RGBA'))).astype(np.float32); A=np.pad(a[...,3]/255,4); A=np.clip((cv2.GaussianBlur(A,(0,0),smooth)-.5)*2+.5,0,1) if smooth else A; C=np.pad(a[...,:3],((4,4),(4,4),(0,0)),mode='edge')
    hard=(A>.5).astype(np.uint8); d=cv2.distanceTransform(hard,cv2.DIST_L2,5); al=np.clip((d-shrink)/soft+.5,0,1); al=cv2.GaussianBlur(al,(0,0),.5)
    core=(d>shrink+1.6).astype(np.uint8)
    if core.sum()<50: core=hard
    _,l=cv2.distanceTransformWithLabels(1-core,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); ys,xs=np.where(core>0); m=np.zeros(l.max()+1,np.int64); m[l[ys,xs]]=np.arange(len(ys)); k=m[l]; F=C[ys[k],xs[k]]; F=cv2.GaussianBlur(F,(0,0),1.); w=np.clip((d-shrink)/2.2,0,1)[...,None]; C=C*w+F*(1-w)
    ys,xs=np.where(al>.02); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; return np.dstack([C,al*255]).clip(0,255).astype(np.uint8)[y0:y1,x0:x1]
def sheet(L,p,bg=(18,14,16),c=264,n=7):
    r=(len(L)+n-1)//n; s=Image.new('RGB',(n*c,r*(c+16)),bg); d=ImageDraw.Draw(s)
    for i,f in enumerate(L): im=Image.open(f).convert('RGBA'); t=f"{os.path.basename(f)[:-4]} {im.width}x{im.height}"; im.thumbnail((c-10,c-10),Image.LANCZOS); s.paste(im,((i%n)*c+5,(i//n)*(c+16)+16),im); d.text(((i%n)*c+4,(i//n)*(c+16)+2),t,fill='#cc9')
    s.save(p,quality=90); print('sheet',p,s.size)

Image.MAX_IMAGE_PIXELS=None
def lifted(s,g):
    """a brighter copy for the segmenter: it sees dark figures on dark ground better; also the colours we keep when the source is very dark"""
    f=f"{T}/_{os.path.basename(s)[:-4]}_{g}.jpg"
    if not os.path.exists(f):
        a=np.asarray(Image.open(s).convert('RGB')); lut=(255*np.minimum(1,(np.arange(256)/255.)**(1/g))).astype(np.uint8); Image.fromarray(lut[a]).save(f,quality=95,subsampling=0)
    return f
def make(n,j,O=O):
    """keys: src box pos neg add sub keep as in tools/cut.py | seg: gamma of the copy the segmenter sees | col: gamma of the colours kept | parts: further jobs joined to the first | cut: polygons taken away | join: polygons added"""
    j=json.loads(json.dumps(j)); j.pop("cut",0); s=j.pop('src'); q=s.replace('print_','')
    if s.startswith('print_') and q in REG:
        M=np.array(REG[q]); f=lambda P:cv2.perspectiveTransform(np.float32(P).reshape(-1,1,2),M).reshape(-1,2).round().tolist(); s='rprint_'+q; j.setdefault('smooth',2.2)
        for u in [j]+j.get('parts',[]):
            if 'box' in u: b=np.array(f([[u['box'][0],u['box'][1]],[u['box'][2],u['box'][3]]])); u['box']=[*b.min(0).tolist(),*b.max(0).tolist()]
            for k in ('pos','neg'):
                if k in u: u[k]=f(u[k])
            for k in ('add','sub'):
                if k in u: u[k]=[f(w) for w in u[k]]
            if 'poly' in u: u['poly']=f(u['poly'])
    s=s; s=s if '/' in s else f'research/raw/hell3/{s}.jpg'; seg=j.pop('seg',1.6); col=j.pop('col',1.); g={k:j.pop(k) for k in ('shrink','smooth') if k in j}; parts=[{k:v for k,v in j.items() if k!='parts'}]+[dict(q) for q in j.get('parts',[])]; R=[]
    for q in parts:
        q.update(src=lifted(s,seg) if seg!=1 else s,out=f'{T}/{n}.png'); q.setdefault('border',0); r=call(q)
        if 'error' in r: print(n,r['error'][:200]); return None
        R.append((np.asarray(Image.open(q['out']))[...,3],r['origin'],r['score']))
    x0=min(o[0] for _,o,_ in R); y0=min(o[1] for _,o,_ in R); x1=max(o[0]+m.shape[1] for m,o,_ in R); y1=max(o[1]+m.shape[0] for m,o,_ in R); M=np.zeros((y1-y0,x1-x0),np.uint8)
    for m,o,_ in R: v=M[o[1]-y0:o[1]-y0+m.shape[0],o[0]-x0:o[0]-x0+m.shape[1]]; np.maximum(v,m,out=v)
    im=SRC(lifted(s,col) if col!=1 else s); W,H_=im.size; c=np.zeros((*M.shape,3),np.uint8); a0,b0,a1,b1=max(0,x0),max(0,y0),min(W,x1),min(H_,y1); c[b0-y0:b1-y0,a0-x0:a1-x0]=np.asarray(im.crop((a0,b0,a1,b1)).convert('RGB'))
    a=clean(np.dstack([c,M]),**g); f=f'{O}/{n}.png'; Image.fromarray(a).save(f); print(n,a.shape[1],a.shape[0],[r[2] for r in R],flush=True); json.dump(dict(src=s,origin=[x0,y0],col=col),open(f'{T}/{n}.meta','w')); return f
_c={}; REG=json.load(open(f'{H}/reg.json')) if os.path.exists(f'{H}/reg.json') else {}
def SRC(p):
    if p not in _c:
        if len(_c)>2: _c.clear()
        _c[p]=Image.open(p); _c[p].load()
    return _c[p]
if __name__=='__main__':
    B=runpy.run_path(sys.argv[1])['B']; W=set(sys.argv[2:]); L=[f for f in (make(n,j) for n,j in B.items() if not W or n in W) if f]
    k=os.path.basename(sys.argv[1])[:-3]+('_x' if W else ''); sheet(L,f'{H}/{k}_d.jpg'); sheet(L,f'{H}/{k}_g.jpg',(120,126,132))
