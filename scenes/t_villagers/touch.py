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
def folds(n,p,strokes,col,al=.7,light=None,belt=None):
    """tapered brush folds on invented cloth, in the colour of the painted ones; part pixels"""
    import os,shutil; f=f'assets/cut/cast/{n}/{p}.png'; raw=f'assets/cut/_tmp/vil/raw_{n}_{p}.png'
    if not os.path.exists(raw): shutil.copy(f,raw)
    a=np.asarray(Image.open(raw).convert('RGBA')).astype(np.float32); H_,W_=a.shape[:2]; X,Y=np.meshgrid(np.arange(W_,dtype=np.float32),np.arange(H_,dtype=np.float32)); rr=np.random.RandomState(4); g=cv2.GaussianBlur(rr.normal(0,1,(H_,W_)).astype(np.float32),(0,0),1.1); g/=g.std(); a[...,:3]+=g[...,None]*3*(a[...,3:]>0)
    for i,(x0,y0,x1,y1,w) in enumerate(strokes):
        for c,dx,ww,k_ in((light,-w*1.5,w*1.3,.45),(col,0,w,al)):
            if c is None: continue
            t=np.clip(((X-x0)*(x1-x0)+(Y-y0)*(y1-y0))/((x1-x0)**2+(y1-y0)**2),0,1); d=np.abs(X-x0-dx-t*(x1-x0)-5*np.sin(t*3.1+i))+.0*Y; d=np.hypot(d,np.maximum(0,np.abs(Y-y0-t*(y1-y0))-2)); k=np.clip(1.25-d/(ww*(.25+np.sin(np.pi*np.clip(t,.02,.98)**.8))),0,1)*k_*np.clip(.85+.12*g,0,1); a[...,:3]=a[...,:3]*(1-k[...,None])+np.array(c,np.float32)*k[...,None]
    if belt:
        m=np.zeros((H_,W_),np.float32); cv2.fillPoly(m,[np.array(belt,np.int32)],1.); m=cv2.GaussianBlur(m,(0,0),1.)[...,None]; a[...,:3]=a[...,:3]*(1-m)+np.array([38,32,28],np.float32)*m; a[...,3]=np.maximum(a[...,3],0)
    Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(f)
def cloth():
    O=(98,100,28); L=(196,204,150)
    folds('vil_green','torso',[(40,125,34,330,4),(62,140,58,350,3.2),(82,230,80,360,3),(248,135,254,340,4),(228,190,236,352,3)],(104,116,44),.75,(178,206,186),[(24,322),(100,334),(100,352),(24,338)])
    folds('vil_pilgrim','torso',[(255,70,292,330,4.5),(222,90,262,345,4),(286,120,316,300,4),(180,110,226,320,3.2),(140,90,170,230,2.6)],O,.62,L)
    folds('wrk_hod','torso',[(150,85,140,190,3.6),(205,80,205,235,4.4),(255,85,262,235,4),(300,95,306,225,3.6)],(74,82,24),.62,(172,180,96))
    folds('vil_overseer','torso',[(222,70,212,300,2.6),(238,150,236,310,2.4)],(150,92,96),.6,(232,206,198),[(188,326),(250,318),(251,342),(186,352)])
    folds('wrk_mason','torso',[(120,215,112,460,5),(155,200,146,455,4.4),(318,215,322,430,5),(290,330,300,450,4)],(60,84,62),.7,(140,176,160))
if __name__=='__main__':
    import sys
    if 'cloth' not in sys.argv: green(); yellow()   # these two once only, directly after build.py
    cloth()
