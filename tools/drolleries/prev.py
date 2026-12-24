"""quick CPU look: prev.show(out, [(name, height, pose, face, flip), ...], cell=(w,h), cols)"""
import sys,os,types,math,numpy as np,cv2
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R)
pk=types.ModuleType('kit'); pk.__path__=[R+'/kit']; sys.modules['kit']=pk
from kit.puppet import Puppet
from PIL import Image
class D: tex=staticmethod(lambda *a:None)
_c={}
def rd(p):
    if p not in _c: _c[p]=np.asarray(Image.open(p).convert('RGBA'))
    return _c[p]
def show(out,items,cell=(480,480),cols=4,bg=(222,208,178)):
    n=len(items); rows=(n+cols-1)//cols; S=np.zeros((rows*cell[1],cols*cell[0],3),np.float32)+np.array(bg,np.float32)
    for i,(nm,h,pose,face,flip) in enumerate(items):
        p=Puppet(D,'assets/cut/cast/'+nm); ox,oy=(i%cols+.5)*cell[0],(i//cols)*cell[1]+cell[1]*.93; M=p.solve(ox,oy,h,pose,flip,jitter=0)
        x0,y0=(i%cols)*cell[0],(i//cols)*cell[1]
        for q in sorted(p.parts,key=lambda n:p.parts[n].get('z',0)):
            f=p.parts[q].get('faces',{}); im=f.get(face,p.parts[q]['img']) if f else p.parts[q]['img']; a=rd(p.dir+'/'+im); m=M[q]; sc=math.sqrt(abs(np.linalg.det(m[:2,:2]))); 
            if sc<.6: k=max(.04,sc*1.5); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); m=m@np.diag([1/k,1/k,1])
            m=m.copy(); m[0,2]-=x0; m[1,2]-=y0; pre=a.astype(np.float32); pre[...,:3]*=pre[...,3:]/255; b=cv2.warpAffine(pre,m[:2],cell,flags=cv2.INTER_LINEAR); al=b[...,3:]/255; T=S[y0:y0+cell[1],x0:x0+cell[0]]; sh=cv2.GaussianBlur(np.roll(al[...,0],(4,3),(0,1)),(0,0),4)[...,None]; T*=1-.28*sh*(1-al); T[:]=T*(1-al)+b[...,:3]
    Image.fromarray(np.clip(S,0,255).astype(np.uint8)).save(out,quality=91)
