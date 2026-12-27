"""s27: the two paintings as torn sheets with an uneven outline, for 2b, 2d and 2e.   python -m kit.gpuq run "s27 panels" -- .venv/Scripts/python.exe scenes/s27/bake_panels.py
 needs assets/plates/s27/hellbig.jpg (bake.py).  Writes assets/plates/s27/panel_hell.png, panel_val.png (the valley of s02 without its people, 2880 x 1620), val_clean.png"""
import sys,os; sys.path[:0]=[os.getcwd(),'scenes/s02']
import numpy as np,cv2; from kit.engine import Stage; import valley; cv2.setNumThreads(4); O='assets/plates/s27/'
def outline(h,w,seed,big=70,right=1.,left=1.,top=1.,bot=1.):
    """a torn outline: large bites, middle teeth, fibres"""
    r=np.random.RandomState(seed); m=np.full((h//4,w//4),255,np.uint8); H,W=m.shape
    def noise(n,a,p): k=max(3,int(n/p)); return np.interp(np.arange(n),np.linspace(0,n,k),r.normal(0,1,k))*a
    f=lambda n,k:np.maximum(0,(k*big*(.75+.5*0)+noise(n,big*.62*k,105)+noise(n,big*.26*k,30)+noise(n,big*.07*k,7)))/4
    l,ri=f(H,left),f(H,right); t,b=f(W,top),f(W,bot); y,x=np.mgrid[0:H,0:W]; ok=(x>l[:,None])&(x<W-1-ri[:,None])&(y>t[None])&(y<H-1-b[None]); m=(ok*255).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(m); m=((lab==1+np.argmax(st[1:,4]))*255).astype(np.uint8); m=cv2.GaussianBlur(cv2.resize(m,(w,h),interpolation=cv2.INTER_CUBIC),(0,0),2.2); return np.clip((m.astype('f4')-90)*2.2,0,255).astype(np.uint8)
S=Stage(ss=2); V=valley.load(S); V['near_tree']=V['near_grass']; V['field']=S.tex('assets/plates/s02/field3.png'); V['clump_b']=S.tex('assets/plates/s02/clump_b3.png'); V['patmos']=S.tex('assets/plates/s02/patmos3.png')
S.begin(0.); S.camera(0,0,0,1.)
with S.group(keep=True) as g: valley.draw_valley(S,0.,V,skip=('near_branch','near_tree','fg_hedge'))
a=np.frombuffer(g['fbo'].read(components=4,dtype='f2'),'f2').reshape(S.RH,S.RW,4)[::-1].astype('f4'); a=np.clip(a[...,:3]*255,0,255)[...,::-1]; S.finish(); print(a.shape,a.mean())
a=np.clip(a*np.array([.955,1.,1.025]),0,255); a=cv2.resize(a,(2880,1620),interpolation=cv2.INTER_AREA); cv2.imwrite(O+'val_clean.png',a.astype(np.uint8)); cv2.imwrite(O+'panel_val.png',np.dstack([a,outline(1620,2880,5,80,right=.8,top=.7,bot=.7)]).astype(np.uint8))
h=cv2.imread(O+'hellbig.jpg')[:,470:3130]; cv2.imwrite(O+'panel_hell.png',np.dstack([h,outline(h.shape[0],h.shape[1],11,85,left=.8,top=.7,bot=.7)])); print(h.shape)
v=[cv2.resize(cv2.imread(O+n,-1).astype('f4'),(900,510)) for n in('panel_hell.png','panel_val.png')]; v=np.hstack(v); m=v[...,3:]/255; cv2.imwrite('out/check/s27_panels.jpg',v[...,:3]*m+(150,130,150)*(1-m))
