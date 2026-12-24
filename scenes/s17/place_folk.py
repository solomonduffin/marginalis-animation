"""where the feet of the small ones must be so that their eyes look over the torn edge. Prints the list FOLK for scene.py"""
import sys,os; sys.path.insert(0,os.getcwd()); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode=True
import scene as X
class S0: tex=staticmethod(lambda *a:type('T',(),{'size':(1,1)})())
#   name, f, height, over the edge, mirrored, face, pose, hidden, eyes: part and point in it (pixels)
W=[('cat',42,480,74,True,'shock',dict(head=10),('armR','drum'),('eye',(62,35))),('dog',-37,430,28,True,'shock',dict(head=46),('armR',),('eye',(44,59))),('worrier',17,440,66,True,'worry',dict(head=-6),('armL','foreL','armR'),('head',None)),('oni',-11,450,26,False,'shock',dict(head=-4),('hand','sleeve','jaw'),('head',None)),('rabbit',65,440,36,True,'front_shock',dict(earL=-24,earR=22),('armR',),('head',None)),('cock',-62,400,36,True,'shock',dict(head=-4),('lamp',),('eye',(38,50)))]
from PIL import Image
FR=dict(worrier=(.58,.50),oni=(.57,.66),rabbit=(.50,.62))
o=[]
for n,f,h,up,fl,face,q,no,(part,pt) in W:
    P=X.Puppet(S0(),X.CC_+n); M=P.solve(0,0,h,q,flip=fl,jitter=0,seed=1,t=0)
    if pt is None: im=Image.open(os.path.join(P.dir,P.parts[part]['faces'][face])); pt=(im.width*FR[n][0],im.height*FR[n][1])
    ex,ey=P.point(M,part,*pt); x,y=X.rim_(f,-up/370.); o.append((n,f,h,round(x-ex),round(y-ey),fl,face,q,no))
print('FOLK='+repr(o))
