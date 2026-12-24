"""Local-only helper that keeps the segmentation and patching models loaded. Start once: python tools/cutserver.py  (listens on 127.0.0.1:8765)"""
import json,os,sys,threading,traceback,urllib.request
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
import numpy as np,cv2,torch
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); LK=threading.Lock(); C={}; M={}
def img(p):
    k=(p,os.path.getmtime(p))
    if k not in C:
        if len(C)>10: C.pop(next(iter(C)))
        C[k]=np.asarray(Image.open(p).convert('RGB'))
    return C[k]
def sam():
    if 'sam' not in M:
        from transformers import Sam2Processor,Sam2Model
        n='facebook/sam2.1-hiera-large'; M['samp']=Sam2Processor.from_pretrained(n); M['sam']=Sam2Model.from_pretrained(n,torch_dtype=torch.float16).to('cuda').eval()
    return M['samp'],M['sam']
def lama():
    if 'lama' not in M:
        p='tools/models/big-lama.pt'
        if not os.path.exists(p): urllib.request.urlretrieve('https://github.com/enesmsahin/simple-lama-inpainting/releases/download/v0.1.0/big-lama.pt',p+'.tmp'); os.replace(p+'.tmp',p)
        M['lama']=torch.jit.load(p,map_location='cuda').eval()
    return M['lama']
def segment(a,box=None,pos=(),neg=()):
    h,w=a.shape[:2]
    if box: x0,y0,x1,y1=box
    else:
        P=np.array(pos); x0,y0=P.min(0)-200; x1,y1=P.max(0)+200
    pad=.12*max(x1-x0,y1-y0); X0,Y0,X1,Y1=int(max(0,x0-pad)),int(max(0,y0-pad)),int(min(w,x1+pad)),int(min(h,y1+pad)); c=a[Y0:Y1,X0:X1]; pr,m=sam(); kw={}
    if box: kw['input_boxes']=[[[x0-X0,y0-Y0,x1-X0,y1-Y0]]]
    if pos or neg: kw['input_points']=[[[[p[0]-X0,p[1]-Y0] for p in list(pos)+list(neg)]]]; kw['input_labels']=[[[1]*len(pos)+[0]*len(neg)]]
    with torch.inference_mode():
        i=pr(images=Image.fromarray(c),return_tensors='pt',**kw).to('cuda'); i['pixel_values']=i['pixel_values'].half(); o=m(**i,multimask_output=not box); s=o.iou_scores[0,0].float().cpu().numpy(); lo=o.pred_masks[0,0].float().cpu().numpy(); b=int(s.argmax()); L=cv2.resize(lo[b],(c.shape[1],c.shape[0]),interpolation=cv2.INTER_CUBIC)
    return c,L,(X0,Y0),float(s[b])
def refine(c,L,k=None):
    m=(L>0).astype(np.uint8); s=max(c.shape[:2]); r=k or max(4,int(s*.007)); el=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*n+1,2*n+1)); sf=min(1.,1400/s); cs=cv2.resize(c,None,fx=sf,fy=sf,interpolation=cv2.INTER_AREA); ms=cv2.resize(m,(cs.shape[1],cs.shape[0]),interpolation=cv2.INTER_NEAREST); rr=max(3,int(r*sf)); g=np.where(ms>0,cv2.GC_PR_FGD,cv2.GC_PR_BGD).astype(np.uint8); g[cv2.erode(ms,el(rr))>0]=cv2.GC_FGD; g[cv2.dilate(ms,el(rr))==0]=cv2.GC_BGD
    try: cv2.grabCut(cs[...,::-1].copy(),g,None,np.zeros((1,65)),np.zeros((1,65)),3,cv2.GC_INIT_WITH_MASK); ms=((g==1)|(g==3)).astype(np.uint8)
    except cv2.error: pass
    f=cv2.resize(ms.astype(np.float32),(c.shape[1],c.shape[0]),interpolation=cv2.INTER_CUBIC); f=cv2.GaussianBlur(f,(0,0),max(1.2,.6/sf)); return np.clip((f-.5)*3+.5,0,1)
def clean(m,holes=.002,keep=1):
    b=(m>.5).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(b)
    if n>1:
        o=np.argsort(-st[1:,4])[:keep]+1; m=m*np.isin(l,o)
    b=(m<=.5).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(b); A=m.size
    for i in range(1,n):
        x,y,w,h,a=st[i]
        if a<holes*A and x>0 and y>0 and x+w<m.shape[1] and y+h<m.shape[0]: m[l==i]=1
    return m
def paper(h,w,seed=1):
    r=np.random.RandomState(seed); n=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),1.2)*9+cv2.resize(r.normal(0,1,(h//24+2,w//24+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*5; return np.clip(np.array([236,224,198],np.float32)+n[...,None]*np.array([1,1,1.1]),0,255)
def finish(rgb,m,border,out,seed=1,wob=1.):
    """m float mask; border in px: cream paper rim cut slightly unevenly, like scissors"""
    p=border+6; rgb=cv2.copyMakeBorder(rgb,p,p,p,p,cv2.BORDER_REPLICATE).astype(np.float32); m=np.pad(m,p); al=m
    if border>0:
        d=cv2.distanceTransform((m<.5).astype(np.uint8),cv2.DIST_L2,5); d=cv2.GaussianBlur(d,(0,0),max(1,border*.7)); r=np.random.RandomState(seed); h,w=m.shape; nz=cv2.resize(r.normal(0,1,(max(2,h//int(border*9+4)),max(2,w//int(border*9+4)))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); e=border*(1+.22*wob*nz); al=np.maximum(np.clip(e-d+.5,0,1),m); rgb=rgb*m[...,None]+paper(h,w,seed)*(1-m[...,None])
    ys,xs=np.where(al>.02); y0,y1,x0,x1=max(0,ys.min()-3),ys.max()+4,max(0,xs.min()-3),xs.max()+4; a=np.dstack([np.clip(rgb,0,255),al*255]).astype(np.uint8)[y0:y1,x0:x1]; os.makedirs(os.path.dirname(out),exist_ok=True); Image.fromarray(a).save(out,compress_level=3); return a.shape[1],a.shape[0],(int(x0)-p,int(y0)-p)
def poly(shape,pts,off): z=np.zeros(shape[:2],np.uint8); cv2.fillPoly(z,[(np.array(pts,float)-off).round().astype(np.int32)],255,lineType=cv2.LINE_AA); return z.astype(np.float32)/255
def do_cut(j):
    a=img(j['src']); s=1.
    if j.get('poly'):
        P=np.array(j['poly'],float); x0,y0=np.maximum(P.min(0)-20,0).astype(int); x1,y1=(P.max(0)+20).astype(int); c=a[y0:y1,x0:x1]; off=(x0,y0); m=poly(c.shape,j['poly'],off)
    elif j.get('rect'): x0,y0,x1,y1=j['rect']; c=a[y0:y1,x0:x1]; off=(x0,y0); m=np.ones(c.shape[:2],np.float32)
    else:
        c,L,off,s=segment(a,j.get('box'),j.get('pos',[]),j.get('neg',[])); m=refine(c,L,j.get('band')) if j.get('refine',True) else np.clip(L*.5+.5,0,1)
    for q in j.get('add',[]): m=np.maximum(m,poly(c.shape,q,off))
    for q in j.get('sub',[]): m=np.minimum(m,1-poly(c.shape,q,off))
    m=clean(m.astype(np.float32),j.get('holes',.002),j.get('keep',1)) if not j.get('raw') else m; b=j.get('border',.006); b=int(round(b*c.shape[0])) if b<1 else int(b)
    w,h,o=finish(c,m,b,j['out'],j.get('seed',1)); r=dict(out=j['out'],w=w,h=h,score=round(s,3),origin=[int(off[0]+o[0]),int(off[1]+o[1])]); json.dump({**r,'src':j['src']},open(j['out'][:-4]+'.json','w')); return r
def inpaint(a,m,maxs=1400):
    h,w=m.shape; ys,xs=np.where(m>.02)
    if not len(ys): return a
    pd=int(max(120,.35*max(np.ptp(ys),np.ptp(xs)))); y0,y1,x0,x1=max(0,ys.min()-pd),min(h,ys.max()+pd),max(0,xs.min()-pd),min(w,xs.max()+pd); c=a[y0:y1,x0:x1]; k=m[y0:y1,x0:x1]; s=min(1.,maxs/max(c.shape[:2])); H,W=[max(8,int(round(d*s/8))*8) for d in c.shape[:2]]; ci=cv2.resize(c,(W,H),interpolation=cv2.INTER_AREA); ki=(cv2.resize(k,(W,H))>.02).astype(np.float32)
    with torch.inference_mode(): o=lama()(torch.from_numpy(ci).permute(2,0,1)[None].float().cuda()/255,torch.from_numpy(ki)[None,None].cuda())[0].permute(1,2,0).clamp(0,1).cpu().numpy()*255
    o=cv2.resize(o,(c.shape[1],c.shape[0]),interpolation=cv2.INTER_CUBIC)
    if s<.95:   # borrow the scan's own grain so the patch does not look smooth
        hp=c.astype(np.float32)-cv2.GaussianBlur(c,(0,0),1/s); g=hp[k<.02]; sd=float(np.std(g)) if len(g) else 4.; n=cv2.GaussianBlur(np.random.RandomState(3).normal(0,1,c.shape[:2]).astype(np.float32),(0,0),.8); o=o+(n/n.std()*sd*.6)[...,None]
    kk=cv2.GaussianBlur(k,(0,0),2)[...,None]; kk=np.maximum(kk,k[...,None]); r=a.copy(); r[y0:y1,x0:x1]=np.clip(c*(1-kk)+o*kk,0,255).astype(np.uint8); return r
def do_patch(j):
    p=Image.open(j['src']); al=np.asarray(p.getchannel('A')) if p.mode=='RGBA' else None; a=np.asarray(p.convert('RGB')).copy(); m=np.zeros(a.shape[:2],np.float32)
    for q in j.get('polys',[]): m=np.maximum(m,poly(a.shape,q,(0,0)))
    for b in j.get('boxes',[]):   # find the object in the box and remove it
        c,L,off,s=segment(a,b); k=(L>0).astype(np.uint8); n=j.get('grow',9); k=cv2.dilate(k,np.ones((n*2+1,n*2+1),np.uint8)); m[off[1]:off[1]+k.shape[0],off[0]:off[0]+k.shape[1]]=np.maximum(m[off[1]:off[1]+k.shape[0],off[0]:off[0]+k.shape[1]],k)
    if j.get('mask'): m=np.maximum(m,np.asarray(Image.open(j['mask']).convert('L').resize((a.shape[1],a.shape[0])),np.float32)/255)
    r=inpaint(a,m,j.get('maxs',1400)); os.makedirs(os.path.dirname(j['out']),exist_ok=True); r=Image.fromarray(np.dstack([r,al]) if al is not None else r); r.save(j['out'],**({'quality':96} if j['out'].endswith('jpg') else {})); return dict(out=j['out'],size=r.size)
OPS=dict(cut=do_cut,patch=do_patch)
class H(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def do_POST(self):
        try:
            j=json.loads(self.rfile.read(int(self.headers['Content-Length'])))
            with LK: r=OPS[self.path.strip('/')](j)
            torch.cuda.empty_cache(); b=json.dumps(r).encode(); self.send_response(200)
        except Exception as e: b=json.dumps(dict(error=str(e),trace=traceback.format_exc()[-900:])).encode(); self.send_response(500)
        self.end_headers(); self.wfile.write(b)
if __name__=='__main__': sam(); lama(); print('ready',flush=True); ThreadingHTTPServer(('127.0.0.1',8765),H).serve_forever()
