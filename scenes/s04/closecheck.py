"""the gold close-up on the CPU: closecheck.py out.jpg t,t,t   (real seconds, 13.875 to 17.75)"""
import sys; sys.path.insert(0,'.'); sys.path.insert(0,'scenes/s04'); import posecheck as pc; from posecheck import *
R=[]; F=None
for t in [float(v) for v in sys.argv[2].split(',')]:
    S=pc.Fake(960,540,.5*1.03,0,2); F=F or Puppet(S,m.C+'motley2g'); F.S=S; pose,sw,mad=m.cpose(m.cclock(t)); th=np.linspace(0,6.283,200); P=np.stack([(-40+500*np.cos(th))*.515+480,(10+500*np.sin(th)-2)*.515+270],1)
    cv2.polylines(S.im,[P.astype(np.int32)],True,(.5,.8,1),2,cv2.LINE_AA); M=F.draw(*m.CXY,m.CH,t=t,pose=pose,swap=sw,seed=4,show=('compass','reach','grip')); cv2.circle(S.im,(int(480+m.OX*.515),int(270+m.OY*.515)),12,(1,.2,.6),-1); cv2.circle(S.im,tuple(int(o+(v-c)*.515) for o,v,c in zip((480,270),F.point(M,'head',*m.CK),(0,2))),4,(1,.2,.6),-1)
    o=np.ascontiguousarray((S.im.clip(0,1)*255).astype(np.uint8)); cv2.putText(o,f'{t:.3f}',(8,20),0,.6,(255,255,255),1); R.append(o)
c=3
while len(R)%c: R.append(R[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+c]) for i in range(0,len(R),c)]))
