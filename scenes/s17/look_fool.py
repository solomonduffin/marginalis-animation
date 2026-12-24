"""CPU check of a seated rig in a few poses (no GPU queue). python scenes/s17/look_fool.py out.jpg H  name:kind:poseindex ..."""
import sys,os,math,types,json; sys.path.insert(0,os.getcwd())
import numpy as np,cv2
from PIL import Image
pk=types.ModuleType('kit'); pk.__path__=['kit']; sys.modules['kit']=pk
from kit.puppet import Puppet
class D: tex=staticmethod(lambda *a:None)
def comp(img,path,m):
    a=np.asarray(Image.open(path).convert('RGBA')); sc=math.sqrt(abs(np.linalg.det(m[:2,:2])))
    if sc<.6: k=max(.05,sc*1.4); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); m=m@np.diag([1/k,1/k,1])
    a=a.astype(np.float32); a[...,:3]*=a[...,3:]/255; b=cv2.warpAffine(a,m[:2],(img.shape[1],img.shape[0]),flags=cv2.INTER_LINEAR); al=b[...,3:]/255; img[:]=img*(1-al)+b[...,:3]
def crest(im,d,M,c,lag=0.):
    from poses import crest_grid
    kind=d.split('_')[-1]; a=np.asarray(Image.open(f'assets/cut/s17/crest_{kind}.png').convert('RGBA')).astype(np.float32); a[...,:3]*=a[...,3:]/255; org=json.load(open('assets/cut/s17/crest.json'))['org']; G,U=crest_grid(c,lag); r=json.load(open(d+'/rig.json'))['parts']['crest']; o=np.array([1186-4,640-4.]); q=(G-o).reshape(-1,2); q=q@M[:2,:2].T+M[:2,2]; q=q.reshape(G.shape).astype(np.float32); u=(U-org).astype(np.float32); H,W=im.shape[:2]
    for i in range(G.shape[0]-1):
        for j in range(G.shape[1]-1):
            for t in(((i,j),(i,j+1),(i+1,j)),((i,j+1),(i+1,j+1),(i+1,j))):
                D=np.array([q[k] for k in t]); S=np.array([u[k] for k in t]); x0,y0=np.floor(D.min(0)).astype(int)-1; x1,y1=np.ceil(D.max(0)).astype(int)+2; x0,y0=max(0,x0),max(0,y0); x1,y1=min(W,x1),min(H,y1)
                if x1<=x0 or y1<=y0: continue
                A=cv2.getAffineTransform(S,(D-[x0,y0]).astype(np.float32)); b=cv2.warpAffine(a,A,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR); m=np.zeros((y1-y0,x1-x0),np.uint8); cv2.fillConvexPoly(m,np.round((D-[x0,y0])*16).astype(np.int32),1,cv2.LINE_8,4); b=b*m[...,None]; al=b[...,3:]/255; im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-al)+b[...,:3]
def render(items,W,H,k,bg=(222,208,178)):
    im=np.tile(np.array(bg,np.float32),(H,W,1))
    for d,x,y,pose,kw in items:
        p=Puppet(D,d); M=p.solve(x,y,p.h*k,pose,jitter=0,flip=kw.get('flip',False)); fc=kw.get('face'); sw=kw.get('swap',{}); hide=kw.get('hide',())
        for n in sorted(p.parts,key=lambda n:kw.get('zo',{}).get(n,11.9 if n=='crest' and 'head' not in kw.get('hide',()) else p.parts[n].get('z',0))):
            q=p.parts[n]
            if n in hide or q.get('grp'): continue
            if n=='crest': crest(im,d,M[n],kw.get('c',0.),kw.get('lag',0.)); continue
            f=q.get('faces',{}); i=f.get(sw.get(n,fc),q['img']) if f else q['img']; comp(im,os.path.join(d,i),M[n])
    return im.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    A='assets/cut/s17/'; from poses import *
    k=.46; it=[]; T=('tasA','tasB'); U=('armUp',)
    F=lambda **q:{**SIT0,**q}; B=lambda **q:{**BACK0,**q}; z=dict(armL=6.5)
    L=[('back',B(neck=(-5,0,8)),dict(hide=('hood','earBL','tasBL')+NOBR+U,c=0)),('back',B(neck=(5,0,8,-1,1),armUp=46),dict(hide=('hood','earBL','tasBL','armR')+NOBR,c=0)),('back',B(armUp=0),dict(hide=FRONTHEAD+NOBR+('armR','cape'),c=0)),
       ('sit',F(armL=26,foreL=22,armR=-34,foreR=-14),dict(hide=T,c=1,face='wonder')),('sit',F(armL=(44,70,0),foreL=22,armR=10,foreR=58),dict(hide=T,c=1,face='happy',zo=z)),('sit',F(armL=(36,70,0),foreL=112,armR=10,foreR=58),dict(hide=T,c=1,face='happy',zo=z)),('sit',F(armL=(20,60,0),foreL=138,armR=10,foreR=58),dict(hide=T,c=1,face='happy',zo=z)),('sit',F(armL=(60,70,0),foreL=60,armR=10,foreR=58),dict(hide=T,c=1,face='happy',zo=z))]
    for i,(v,q,kw) in enumerate(L): it.append((A+v+('_line' if i<4 else '_col'),330+(i%4)*640,640+(i//4)*700,q,kw))
    Image.fromarray(render(it,2560,1400,k)).save(sys.argv[1] if len(sys.argv)>1 else 'out/frames/_s17/fool.png')
