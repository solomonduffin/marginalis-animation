"""draws the eyes of the wood large on the CPU: eyecheck.py out.png"""
import sys,cv2,numpy as np,importlib.util as U; sys.path.insert(0,'.')
sp=U.spec_from_file_location('sc','scenes/s03/scene.py'); m=U.module_from_spec(sp); sp.loader.exec_module(m)
class S:
    _texs={}
    def tex(s,a,key=None): s._texs[key]=a; return a
R=[]
for k in('owl','cat','dog'):
    row=[]
    for sh in(0,1,2):
        a=m.eyetex(S(),k,sh,1,.7,.7).astype(np.float32); al=a[...,3:]/255; X=np.zeros_like(a[...,:3])+np.array([30,52,50]); X=X*(1-.6*np.exp(-(((np.mgrid[0:300,0:320][1]-160)/110.)**2+((np.mgrid[0:300,0:320][0]-150)/60.)**2))[...,None]); row.append((X*(1-al)+a[...,:3]*al)[...,::-1].astype(np.uint8))
    R.append(np.hstack(row+[cv2.resize(cv2.resize(x,(80,75),interpolation=cv2.INTER_AREA),(320,300),interpolation=cv2.INTER_NEAREST) for x in row[2:]]))
cv2.imwrite(sys.argv[1],np.vstack(R))
