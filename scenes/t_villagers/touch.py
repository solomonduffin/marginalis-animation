"""Step 2b: small hand repairs after build.py. Polygons are in the coordinates of the 430 px high preview (parts.jpg). python scenes/t_villagers/touch.py"""
import numpy as np,cv2; from PIL import Image
def part(n,p): f=f'assets/cut/cast/{n}/{p}.png'; a=np.asarray(Image.open(f).convert('RGBA')).astype(np.float32); return f,a,min(1,430/max(a.shape[:2]))
def poly(a,s,pts,soft=1.2,off=0): m=np.zeros(a.shape[:2],np.float32); cv2.fillPoly(m,[np.round((np.array(pts,float)-[off,0 if off<1e6 else 0])/s).astype(np.int32)],1.); return cv2.GaussianBlur(m,(0,0),soft)
def save(f,a): Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(f)
def green():
    f,a,s=part('vil_green','foreL'); ox,oy=179,453
    for q in ([(286,688),(334,688),(338,740),(392,741),(389,716),(430,684),(436,790),(286,790)],[(205,618),(262,650),(316,668),(320,690),(296,740),(205,700)],[(364,642),(392,618),(440,640),(440,700),(392,700),(374,668)]):
        a[...,3]*=1-poly(a,s,[(x-ox,y-oy) for x,y in q])
    save(f,a)
def yellow():
    f,a,s=part('vil_yellow','torso'); ox,oy=4,4; hsv=a[...,:3]; tgt=np.array([238,206,118.])
    m=np.maximum(poly(a,s,[(100-ox,262-oy),(150-ox,246-oy),(278-ox,322-oy),(276-ox,378-oy),(190-ox,362-oy),(112-ox,318-oy)],6),poly(a,s,[(6-ox,140-oy),(60-ox,60-oy),(130-ox,120-oy),(150-ox,200-oy),(130-ox,245-oy),(96-ox,270-oy),(40-ox,225-oy)],16))
    sat=(hsv.max(-1)-hsv.min(-1))/np.maximum(hsv.max(-1),1); ink=np.clip((hsv.mean(-1)-90)/60,0,1); lo=cv2.GaussianBlur(hsv,(0,0),14); L=np.clip(lo.mean(-1,keepdims=True)/185,.86,1.04); new=(tgt*L+(hsv-cv2.GaussianBlur(hsv,(0,0),3))*1.4)
    H_,W_=m.shape; X,Y=np.meshgrid(np.arange(W_),np.arange(H_)); rr=np.random.RandomState(2); n=cv2.GaussianBlur(rr.normal(0,1,(H_,W_)).astype(np.float32),(0,0),1.3); new+=n[...,None]/n.std()*4.5
    for x0,y0,x1,y1,w in [(118,262,196,350,3.2),(150,262,246,352,2.4),(100,276,140,330,2.2),(196,286,262,356,2.6),(40,120,60,220,2.6),(66,100,92,235,2.2)]:   # red folds as in the rest of the coat
        t=np.clip(((X*s+ox-x0)*(x1-x0)+(Y*s+oy-y0)*(y1-y0))/((x1-x0)**2+(y1-y0)**2),0,1); d=np.hypot(X*s+ox-x0-t*(x1-x0)-6*np.sin(t*3.1),Y*s+oy-y0-t*(y1-y0)); k=np.clip(1-d/(w*(.3+np.sin(np.pi*t))),0,1)**.8*.62; new=new*(1-k[...,None])+np.array([176,72,52])*k[...,None]
    k=(m*ink)[...,None]; a[...,:3]=hsv*(1-k)+new*k; save(f,a)
green(); yellow()
