"""the close shot of the touch on the CPU: tcheck.py out.png t,t,t ; without times: solve the reaching arm"""
import sys,math,types; sys.path.insert(0,'.'); sys.path.insert(0,'scenes/s04'); import posecheck as pc; from posecheck import *
def F_(): S=pc.Fake(960,540,.5,0,0); S.fool2=Puppet(S,m.C+'motley2s'); return S
if len(sys.argv)<3:
    S=F_(); X,Y=m.TXY; b=None
    for a in range(5,80,4):
        for f in range(50,170,5):
            for h in range(-60,61,6):
                T=dict(m.TP,armL=a,foreLh=f,handLh=(-126+h,0,0,-1,1)); M=S.fool2.solve(X+14,Y-4,m.TH,T,True,jitter=0); g=S.fool2.point(M,'handLh',334,38); w=S.fool2.point(M,'handLh',116,245); d=math.degrees(math.atan2(g[1]-w[1],g[0]-w[0])); e=math.hypot(g[0]-float(sys.argv[1].split(',')[0]),g[1]-float(sys.argv[1].split(',')[1]))+abs(d+38)*2
                if b is None or e<b[0]: b=(e,a,f,h,g,d,S.fool2.point(M,'foreLh',98,56),S.fool2.point(M,'armL',290,125),S.fool2.point(M,'armR',165,300))
    print(b)
else:
    R=[]
    for t in [float(v) for v in sys.argv[2].split(',')]:
        S=F_(); p=m.step(t); pose,sw,dx,dy=m.tpose(p)[:4]; pose={**pose,**m.RARM,'m_stick':m.MST-pose['armR']-m.RARM['foreRs']-m.RARM['handRs']}; S.fool2.draw(m.TXY[0]+dx,m.TXY[1]+dy,m.TH,t=t,pose=pose,flip=True,seed=4,swap={**sw,'handLh':'point' if p>=7.25 else 'open'},show=('reach','gripS','marotte')); o=np.ascontiguousarray((S.im.clip(0,1)*255).astype(np.uint8)); cv2.putText(o,f'{t:.3f}',(8,20),0,.6,(255,255,255),1); R.append(o)
    while len(R)%3: R.append(R[0]*0)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+3]) for i in range(0,len(R),3)]))
