"""CPU stand-in for the Stage, with the page kit's vine and ribbons. python scenes/s18/cpu18.py page out.jpg t camx camy zoom [k=.5]   layout checks without the GPU queue"""
import os,sys,math,contextlib,numpy as np,cv2
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); sys.path[:0]=[R,os.path.join(R,'scenes','s18')]; cv2.setNumThreads(4)
import importlib.util
from PIL import Image
sp=importlib.util.spec_from_file_location('cpu02','scenes/s02/cpu.py'); c2=importlib.util.module_from_spec(sp); sp.loader.exec_module(c2)
import kit.page as KP, json
class C(c2.CStage):
    def __init__(s,k=.5): super().__init__(k); s.w,s.h=1920,1080; s.F=np.zeros((s.H,s.W,3),np.float32); s.at=s.tex(KP.A+'atlas.png').p[0]; s.pagekit=dict(items=json.load(open(KP.A+'atlas.json'))['items'],vines={},white=None,soft='soft',ramp='x',glow='x'); s.post=c2.Post(); s.sun=(1,.6); s.light=(0,0); s.post.update(paper=.5)
    def tex(s,i,key=None):
        if isinstance(i,np.ndarray): a=i.astype(np.float32)/(255. if i.dtype==np.uint8 else 1.); return c2.T(a)
        return super().tex(i,key)
    def cammat(s,z=0,screen=False): return s.cm(z)
    def cm(s,z):
        if len(s.cam)<5: s.cam=list(s.cam)+[0]
        return super().cm(z)
    def project(s,x,y,z=0): v=s.cm(z)@np.array([x,y,1.]); return (v[0]-s.W/2)/s.k,(v[1]-s.H/2)/s.k
    def shader(s,*a,**k): pass
    @contextlib.contextmanager
    def group(s,**k): b=s.F.copy(); g=dict(tex=None); yield g; g['i']=s.F.copy(); g['m']=(np.abs(s.F-b).max(2)>.004)[...,None]; s.F[:]=b if k.get('keep') else s.F
    def layer(s,g,*a,**k): s.F[:]=np.where(g['m'],g['i'],s.F)
    def layer_sprite(s,*a,**k): pass
def inst(S,arr,z=0,shadow=0.,off=(2,3),blur=5,glint=.5,tint=(1,1,1),sat=1.):
    Cm=S.cm(z)
    for a in arr:
        X=Cm@np.array([[a[2],a[4],a[0]],[a[3],a[5],a[1]],[0,0,1.]]); sc=math.sqrt(abs(np.linalg.det(X[:2,:2]))); 
        if sc<.004: continue
        c=X@np.array([[0,a[8],0,a[8]],[0,0,a[9],a[9]],[1,1,1,1.]]); x0,y0=np.floor(c[:2].min(1)).astype(int)-1; x1,y1=np.ceil(c[:2].max(1)).astype(int)+2
        if x1<=0 or y1<=0 or x0>=S.W or y0>=S.H: continue
        b=S.at[int(a[7]):int(a[7]+a[9]),int(a[6]):int(a[6]+a[8])]; f=max(1,int(.6/sc))
        if f>1: b=cv2.resize(b,None,fx=1/f,fy=1/f,interpolation=cv2.INTER_AREA)
        Y=X[:2].copy(); Y[:,:2]*=[a[8]/b.shape[1],a[9]/b.shape[0]]; X0,Y0=max(x0,0),max(y0,0); Y[:,2]-=(X0,Y0); w=cv2.warpAffine(b,Y,(min(x1,S.W)-X0,min(y1,S.H)-Y0),flags=cv2.INTER_LINEAR); F=S.F[Y0:Y0+w.shape[0],X0:X0+w.shape[1]]; F[:]=w[...,:3]*a[11]*a[10]+F*(1-w[...,3:]*a[10])
COL=dict(green=(.20,.47,.33),blue=(.12,.30,.60),ink=(.15,.12,.10),silk=(.80,.16,.13))
def ribbons(S,tex,rib,scale=1.,z=0,opacity=1.,tint=(1,1,1),blend='over',off=(0,0)):
    if not isinstance(tex,str) or opacity<.5 and 'stem' not in str(tex) and 'silk' not in str(tex): return
    col=next((v for k,v in COL.items() if k in tex),(.75,.15,.12)); Cm=S.cm(z); k=S.k*S.cam[3]
    for P,w,v in rib:
        q=np.int32(np.round((np.asarray(P)@Cm[:2,:2].T+Cm[:2,2])*8)); 
        for d,c in((1.,[x*.6 for x in col]),(.72,col)): cv2.polylines(S.F,[q],False,c,max(1,int(round(np.max(w)*2*k*d))),cv2.LINE_AA,3)
KP._inst=inst; KP._ribbons=ribbons; KP._P=lambda S:S.pagekit
def sheet(S):
    a=S.tex(KP.A+'vellum.png'); S.sprite(a,0,KP.PAGE_DY,w=KP.PAGE[0])
if __name__=='__main__':
    import pagecast,layout as LY,time; pagecast._ribbons=ribbons
    pagecast.outsider=lambda S,t,x,y,size,**k:S.points([[x,y]],size*2.2,(.5,.3,.9,1))
    out,t,cx,cy,zm=sys.argv[2],*map(float,sys.argv[3:7]); k=float(sys.argv[7]) if len(sys.argv)>7 else .5
    S=C(k); t0=time.time(); Cst=pagecast.Cast(S); V=LY.border(S); V.S=S; V.P=S.pagekit; S.T=t; S.camera(cx,cy,0,zm); S.F[:]=(.10,.07,.05); sheet(S); V.draw(1.); KP.frame(S,0,0,1)
    vp='out/frames/s18v_1.50.png'
    if os.path.exists(vp): S.sprite(vp,0,0,w=1920)
    Cst.draw(S,t); Image.fromarray((np.clip(S.F,0,1)*255).astype(np.uint8)).save(out,quality=92); print(round(time.time()-t0,1),'s')
