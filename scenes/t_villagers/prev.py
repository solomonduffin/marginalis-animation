"""python prev.py out.jpg H name...  quick CPU look at rigs in several poses (rows = puppets)"""
import sys,os,types,json,math; import numpy as np,cv2; from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); pk=types.ModuleType('kit'); pk.__path__=[R+'/kit']; sys.modules['kit']=pk
from kit.puppet import Puppet; from kit.motion import walk,add
sys.path.insert(0,R+'/scenes/t_villagers')
class D: tex=staticmethod(lambda *a:None)
def paint(S,p,M,face=None,show=(),hide=()):
    hid=set(hide)
    for g in show: hid|=set(p.rig.get('hides',{}).get(g,()))
    for n in sorted(p.parts,key=lambda n:p.parts[n].get('z',0)):
        q=p.parts[n]
        if n in hid or (q.get('grp') and q['grp'] not in show): continue
        a=np.asarray(Image.open(os.path.join(p.dir,q.get('faces',{}).get(face,q['img']))).convert('RGBA')).astype(np.float32); m=M[n]; sc=math.sqrt(abs(np.linalg.det(m[:2,:2]))); a[...,:3]*=a[...,3:]/255
        if sc<.6: k=max(.05,sc*1.5); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); m=m@np.diag([1/k,1/k,1])
        b=cv2.warpAffine(a,m[:2],(S.shape[1],S.shape[0]),flags=cv2.INTER_LINEAR); al=b[...,3:]/255
        sh=cv2.GaussianBlur(np.roll(al[...,0],(3,2),(0,1)),(0,0),3)[...,None]*.3; S[:]=S*(1-sh); S[:]=S*(1-al)+b[...,:3]
def poses(p,H=400):
    from moves import KNEEL
    k=p.parts; up=p.rig.get('up',{})
    R=p.rig; from moves import VWALK,MARCH,TREMBLE
    if os.environ.get('GAIT'): return [(VWALK(p,i/8/1.4,H),()) for i in range(4)]+[({**R.get('side',{}),**MARCH(p,x/1.5,H)},('order',)) for x in(.1,.4,.6)]
    return [(VWALK(p,.1,H),()),(VWALK(p,.38,H),()),({**R.get('up',{}),'head':-8},()),({**R.get('point',{}),'torso':3},()),({**R.get('side',{})},('order',)),({**MARCH(p,0,H),**R.get('side',{})},('order',)),(KNEEL(p,H),())]
if __name__=='__main__':
    H=int(sys.argv[2]); ns=sys.argv[3:]; bg=np.asarray(Image.open('research/raw/book/vellum_ljs225_endleaf.jpg').convert('RGB').resize((1700,2200))).astype(np.float32); W_=int(H*.72); S=None; rows=[]
    for n in ns:
        p=Puppet(D,'assets/cut/cast/'+n); ps=poses(p,H); S=np.resize(bg[200:200+int(H*1.22)],(int(H*1.22),1700,3)).copy(); S=cv2.resize(S,(W_*len(ps),int(H*1.22)))
        for i,(q,sh) in enumerate(ps): paint(S,p,p.solve(W_*(i+.5),H*1.16,H,q,jitter=0),show=sh)
        rows.append(S)
    a=np.concatenate(rows); Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(sys.argv[1],quality=90); print(a.shape)
