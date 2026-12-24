"""The arms of the close shots for the small Fool of the wide shots (motley_w), with the dark ink edge the rest of him has there. Run after bake_arm.py.
Lengths and rest angles are those of the shared rig of 01:24 (elbow to fist 240; here 262, 4 px on the screen), so that every pose, and the cut to s05, fits. Groups: openL = reaching arm (long, open hand); openS = the same short forearm as at rest, open hand."""
from bakelib import *
import json
D=C+'motley_w/'; M2=C+'motley2/'
def rda(p): a=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32)/255; return a[...,2::-1].copy(),a[...,3].copy()
def edge(r,a,s=1.):      # s = scale at which the part hangs in the rig
    n=11/s; e=cv2.distanceTransform(np.pad((a>.5).astype(np.uint8),1),cv2.DIST_L2,5)[1:-1,1:-1]; b=ss(n*1.55,n*.7,e); return r*(1-b[...,None])+(r*np.array([.30,.27,.24])+.02)*b[...,None]
def short(n,cut=190):      # foreshortened: the lower part with a new round elbow, as in bake_arm.py
    r,a=rda(M2+n); h,w=a.shape; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); cap=ss(92,84,np.hypot((xx-98),np.minimum(0,yy-cut-60)*1.35)); return r[cut-20:],(a*np.where(yy<cut+60,cap,1))[cut-20:]
r,a=short('foreLh.png'); wr(D+'foreLs.png',edge(r,a),a)
r,a=rda(M2+'foreRs.png'); wr(D+'foreRs.png',edge(r,a),a)
r,a=rda(M2+'foreLh.png'); wr(D+'foreLl.png',edge(r,a,.80),a)
r,a=rda(M2+'handRh.png'); wr(D+'fist.png',edge(r,a,.5),a)
r,a=rda(M2+'hand_open.png'); wr(D+'hand_open.png',edge(r,a,.9),a)
for f in('armR',): r,a=rda('assets/cut/fool/motley/armR_v3.png'); wr(D+'armR3.png',edge(r,a),a)
for f in('tasA','tasB'): r,a=rda('assets/cut/fool/motley/'+f+'.png'); wr(D+f+'s.png',edge(r,a,.62),a)
J=json.load(open(D+'rig.json')); PT=J['parts']; G2=json.load(open(M2+'rig.json'))['parts']; WR=G2['handRh']['pivot']
sys.path.insert(0,'.'); GRIP=json.load(open(C+'motley2g/rig.json'))['parts']['h_compass']['at']
RR_,RL_=-46.2,-18.1      # the forearms of the shared rig are drawn slanting; these hang straight
EL=PT['foreL']['at']; ER=[189.,373.]; YE,YW=74.,318.
for k in('foreLo','foreRo','handLo','handLs','handL','handR','foreL','foreR','tasA','tasB'): PT.pop(k,None)
PT['armR'].update(img='armR3.png')
PT['foreL']=dict(img='foreLs.png',pivot=[98.,YE],z=9,zr=7.1,parent='armL',at=EL,scale=.88,rest=RL_)
PT['handL']=dict(img='fist.png',pivot=WR,z=8.9,zr=7.05,parent='foreL',at=[98.,248.],scale=.48,rest=0)
PT['handLs']=dict(img='hand_open.png',pivot=[75.8,245.6],z=8.9,zr=7.05,parent='foreL',at=[98.,YW-4],scale=.88,rest=129,grp='openS')
PT['foreLo']=dict(img='foreLl.png',pivot=[98.,56.],z=9,zr=7.1,parent='armL',at=EL,scale=.75,grp='openL')
PT['handLo']=dict(img='hand_open.png',pivot=[75.8,245.6],z=8.9,zr=7.05,parent='foreLo',at=[98.,490.],scale=.98,rest=129,grp='openL')
PT['foreR']=dict(img='foreRs.png',pivot=[98.,YE],z=12.5,parent='armR',at=ER,scale=.88,rest=RR_)
PT['handR']=dict(img='fist.png',pivot=WR,z=12,parent='foreR',at=[98.,240.],scale=.51)
PT['tasA']=dict(img='tasAs.png',pivot=[153.,45.],z=8,zr=6.05,parent='foreL',at=[60.,120.],scale=.70,rest=-RL_)
PT['tasB']=dict(img='tasBs.png',pivot=[101.,30.],z=5.9,parent='foreR',at=[98.,60.],scale=.70,rest=-RR_)
for k in('m_stick','h_compass'):      # stick and compass lie in the grip of this fist, and keep the angles they always had
    v=PT[k]; b=.86 if k=='h_compass' else 1.; v.update(parent='handR',at=GRIP,scale=b/(.88*.51),rest=-RR_)
J['hides'].update(openL=['foreL','tasA','handL'],openS=['handL'],openR=['foreR','handR','tasB']); json.dump(J,open(D+'rig.json','w'),indent=1)
