"""s10: the six beings of the outburst, each with its own picture from its later scene, as cut-outs of this scene.
python scenes/s10/bake_six.py -> assets/cut/s10/six_*.png   (hand: s18's cut of the giant; pyramid: the etched stone of s15; wing: the Geometer of s16 in s18's cut; arms: the Form of s12, assembled by its own code)"""
import sys,os,math; os.environ['CK']='1.4'; sys.path[:0]=['.','scenes/s10','scenes/s12']
import numpy as np,cv2
from PIL import Image
O='assets/cut/s10/'
def save(n,a): a=np.clip(a,0,255).astype(np.uint8); m=a[...,3]>8; y=np.where(m.any(1))[0]; x=np.where(m.any(0))[0]; a=a[y[0]:y[-1]+1,x[0]:x[-1]+1]; Image.fromarray(a).save(O+n+'.png'); print(n,a.shape,(x[0],y[0]))
def rd(p): return np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)
def rs(a,k): b=a.copy(); b[...,:3]*=b[...,3:]/255; b=cv2.resize(b,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); b[...,:3]/=np.maximum(b[...,3:],1)/255; return b
def hands():
    for i in(0,1):          # the arm comes out of the light: towards the elbow it dissolves in it
        a=rs(rd(f'assets/cut/s18/giant_hand{i}.png'),.6); w=a.shape[1]; u=np.clip((np.arange(w)/w-.80)/.17,0,1)[None,:,None]; a[...,:3]=a[...,:3]*(1-u)+np.array((255,250,255.))*u; a[...,3:]*=1-u**2*(3-2*u); Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(O+f'six_hand{i}.png')
def pyramid():
    """seen from below: a pale face and a dark one, both in the engraved stone of s15"""
    e=np.asarray(Image.open('assets/plates/s15/etched.jpg').convert('RGB')).astype(np.float32); W,H=900,1360; o=np.zeros((H,W,4),np.float32); A,B,C,T=(40,70),(330,20),(860,52),(372,1330); K=[]
    for tri,s,g in(((A,B,T),((20,10),(1000,10),(505,985)),1.16),((B,C,T),((1050,10),(2010,10),(1530,985)),.62)):
        M=cv2.getAffineTransform(np.float32(s),np.float32(tri)); w=cv2.warpAffine(e,M,(W,H),flags=cv2.INTER_AREA if g>1 else cv2.INTER_LINEAR); m=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(m,np.int32(tri),255,cv2.LINE_AA); m=m[...,None]/255.; y=np.linspace(0,1,H)[:,None,None]
        c=w*g*np.array((.96,.99,1.04))+(26 if g>1 else 6); o[...,:3]=o[...,:3]*(1-m)+c*(1.04-.22*y)*m; o[...,3:]=np.maximum(o[...,3:],255*m)
    n=26          # engraved courses on the dark face
    for i in range(1,n): u=(i/n)**1.12; p=[tuple(int(a+(b-a)*u) for a,b in zip(q,T)) for q in(B,C)]; cv2.line(o,p[0],p[1],(34,38,46,255),3,cv2.LINE_AA)
    for a,b in((A,B),(B,C),(A,T),(B,T),(C,T)): cv2.line(o,a,b,(24,26,34,255),7,cv2.LINE_AA)
    save('six_pyr',o)
def wing():
    """the winged eye without the Compass and the hands it holds in s18"""
    a=rd('assets/cut/s18/geometer.png'); h,w=a.shape[:2]; r,g,b=a[...,0],a[...,1],a[...,2]; gold=((r-b)>38).astype(np.uint8); gold=cv2.dilate(gold,np.ones((7,7))); a[...,3]*=1-gold*(np.arange(h)[:,None]<h*.2)
    n,l,s,_=cv2.connectedComponentsWithStats((a[...,3]>30).astype(np.uint8)); big=1+np.argmax(s[1:,4]); keep=cv2.dilate((l==big).astype(np.uint8),np.ones((3,3))); a[...,3]*=keep; a[...,:3]=np.minimum(255,a[...,:3]*1.12+np.array((6,8,14))); save('six_wing',rs(a,1.5))
def arms():
    """three layers with one common frame (1680 x 1420): the arms of one side, the arms of the other, body and heads; they are turned about (840,1130)"""
    import cpu,form
    S=cpu.St(); S.begin(0.); F=form.Form(S); k=.30; Y=300.; W=dict(F.WHEEL); q=cpu.K
    def shot(fn):
        with S.group(keep=True) as g: fn()
        a=(g['tex'].a*255).copy(); a[...,:3]/=np.maximum(a[...,3:],1)/255; return a
    def cut(n,a): h,w=a.shape[:2]; x=int(w/2-700*q); a=a[:,x:x+int(1400*q)]; Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(O+n+'.png'); print(n,a.shape)
    for sd in 'LR': F.WHEEL={'L':[],'R':[],sd:W[sd]}; cut('six_arms'+sd,shot(lambda:F.wheel(0,Y,k,99.,1.,.05,.3,{},None)))
    a=shot(lambda:(F.body(0,Y,k),F.heads(0,Y,k,lambda r:1.,{}))); hsv=cv2.cvtColor(np.clip(a[...,:3],0,255).astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.float32); h,w=a.shape[:2]; yy=np.arange(h)[:,None]
    m=((hsv[...,0]>4)&(hsv[...,0]<17)&(hsv[...,1]>85)&(hsv[...,2]<150)&(yy>h*.42)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((15,15),np.uint8)); mm=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5)[...,None]
    l=a[...,:3].mean(-1,keepdims=True)/95.; a[...,:3]=a[...,:3]*(1-mm)+l*np.array((26,34,128.))*mm; r=np.random.default_rng(5)
    for _ in range(150):
        x,y=int(r.integers(0,w)),int(r.integers(int(h*.45),h))
        if m[y,x]: cv2.circle(a,(x,y),int(r.integers(2,4)),(236,200,96,255),-1,cv2.LINE_AA)
    cut('six_form',a)
if __name__=='__main__': [globals()[n]() for n in(sys.argv[1:] or ['hands','pyramid','wing','arms'])]
