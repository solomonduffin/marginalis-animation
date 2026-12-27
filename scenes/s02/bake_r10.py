"""Version 3, round 2 of repairs. New files only; run after bake_c3.py and bake_r9.py.
  cast6/poet/upR, upL.png   his own hanging sleeve from the shoulder down to the elbow, for the pose with the raised book
  cast6/poet/lowR, lowL.png forearm, white cuff and hand in one piece; it turns at the elbow, so that shoulder, sleeve, forearm and hand are ONE arm (act2.poet_book sets the hands to the edges of the book)
  torso_book.png            the robe without the white point of the cape
  they are in the group 'openbook' of rig.json. Names: L is at the left of the picture.
  .venv/Scripts/python.exe scenes/s02/bake_r10.py [check.png]"""
import json,sys,os,numpy as np,cv2
from PIL import Image
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); cv2.setNumThreads(4); P='assets/cut/s02/cast6/poet/'
rd=lambda f:np.asarray(Image.open(f).convert('RGBA')).astype(np.float32)/255
def wr(f,a): Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(f)
A=rd(P+'armL.png'); h,w=A.shape[:2]
def cut(poly,f=1.6):
    m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.array(poly,np.int32)],255); q=A.copy(); q[...,3]*=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),f); return q
pm=lambda a:np.dstack([a[...,:3]*a[...,3:],a[...,3]]); un=lambda o:np.dstack([o[...,:3]/np.maximum(o[...,3:],1e-4),o[...,3]])
over=lambda a,b:a+b*(1-a[...,3:])
# the sleeve without the forearm: where the forearm lay, the cloth of the sleeve goes on (a piece of it, moved over)
full=pm(cut([(0,0),(w,0),(w,h),(0,h)],.1)); keep=pm(cut([(112,-4),(w+4,-4),(w+4,h+4),(205,h+4),(196,318),(190,262),(168,176),(118,130)],2.))
wr(P+'upL.png',un(keep)); wr(P+'upR.png',un(keep)[:,::-1])
# forearm + cuff + hand: elbow at (232,252)
low=pm(cut([(-4,214),(66,190),(98,176),(150,136),(208,142),(252,176),(268,222),(262,268),(236,298),(196,306),(150,304),(118,330),(70,h),(-4,h)],1.8))
l=un(low); X=np.mgrid[0:h,0:w][1].astype(np.float32); Y=np.mgrid[0:h,0:w][0].astype(np.float32)
d=np.hypot(X-232,Y-240); l[...,:3]*=(1-.10*np.clip((d-20)/60,0,1)*(X>170))[...,None]; wr(P+'lowL.png',l); wr(P+'lowR.png',l[:,::-1])
r=json.load(open(P+'rig.json')); Q=r['parts']; SH=(261.,58.); EL=(232.,240.)
for k in('upL','upR','lowL','lowR'): Q.pop(k,None)
SL=(86.,226.); SR=(596.,226.)      # the shoulders on the torso
S_=.98; dx,dy=(EL[0]-SH[0])*S_,(EL[1]-SH[1])*S_
for s,at,f in(('L',SL,1),('R',SR,-1)):
    pv=lambda p:[p[0] if f==1 else w-1-p[0],p[1]]
    Q['up'+s]=dict(img=f'up{s}.png',pivot=pv(SH),parent='torso',at=list(at),scale=S_,z=8.3,grp='openbook'); Q['low'+s]=dict(img=f'low{s}.png',pivot=pv(EL),parent='torso',at=[64.,385.] if s=='L' else [640.,410.],scale=1.16,z=8.7,grp='openbook')
Q['openbook'].update(scale=.84,at=[396.,84.]); [Q[k].update(grp='oldarms') for k in('armBR','armBL')]
# the point of the white cape stuck out beside the book like a scrap of paper: for the pose with the book before his face it is blue cloth, in its own light and shade
T=rd(P+'torso.png'); hh,ww=T.shape[:2]; Y,X=np.mgrid[0:hh,0:ww].astype(np.float32); L=T[...,:3].mean(-1); blue=np.clip((T[...,2]-T[...,0])*6,0,1); m=(1-blue)*(X<305)*(Y<330)*np.clip((X-Y*0+0)/1.,0,1); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),2.)[...,None]
st=1+.10*cv2.GaussianBlur(np.random.RandomState(3).randn(hh,ww).astype(np.float32),(0,0),sigmaX=1.2,sigmaY=9)[...,None]*6; c=np.array((.17,.38,.60),np.float32)*(.45+.62*L)[...,None]*np.clip(st,.75,1.25); T[...,:3]=T[...,:3]*(1-m)+c*m; wr(P+'torso_book.png',T); Q['torso']['faces']={'cape':'torso.png','book':'torso_book.png'}
json.dump(r,open(P+'rig.json','w')); print({k:Q[k]['at'] for k in('upL','lowL','lowR')})
