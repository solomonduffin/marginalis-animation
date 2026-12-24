"""where must he hang so that his open hand lies on the stone finger? prints x,y for each pose"""
import sys; sys.path.insert(0,'.'); sys.path.insert(0,'scenes/s04'); import posecheck as pc; from posecheck import *
S=pc.Fake(700,520,2.2,-190,250); S.fool=Puppet(S,m.C+'motley_w'); im=cv2.imread(m.C+'motley/foreL_open.png',-1); ys,xs=np.where(im[...,3]>128); print('hand tip px',xs[ys>ys.max()-20].mean(),ys.max()); HP=(float(xs[ys>ys.max()-120].mean()),ys.max()-70.)
P=[(dict(torso=8,armL=136,foreL=-22,armR=-24,foreR=-30,legL=34,shinL=-52,legR=-6,shinR=8,head=-22,crest=-8),1.05,(-160,205)),
   (dict(torso=26,armL=106,foreL=-30,armR=-44,foreR=-24,legL=74,shinL=-60,legR=-14,shinR=4,head=-34,crest=14),1.02,(-156,205)),
   (dict(torso=50,armL=40,foreL=-34,armR=-54,foreR=-20,legL=104,shinL=-98,legR=-8,shinR=-26,head=-46,crest=20),.97,(-150,206))]
R=[]; hc=cv2.imread('assets/plates/s04/hand_c.png',-1).astype(np.float32)/255; hf=cv2.resize(hc,None,fx=.28*2.2,fy=.28*2.2,interpolation=cv2.INTER_AREA)
for q,sq,(tx,ty) in P:
    pose=dict(q,foreLo=q['foreL']); M=S.fool.solve(0,0,m.FH,pose,True,squash=sq,jitter=0); hx,hy=S.fool.point(M,'foreLo',*HP); x,y=tx-hx,ty-hy; print(round(x,1),round(y,1))
    S.im[:]=.32; X0=int((-192.9+190)*2.2+350); Y0=int((-214.1-250)*2.2+260); a=hf[max(0,-Y0):][:520]; w=min(a.shape[1],700-X0); g=S.im[max(0,Y0):max(0,Y0)+a.shape[0],X0:X0+w]; a=a[:g.shape[0],:w]; g[:]=g*(1-a[...,3:])+np.clip(a[...,:3]*1.6,0,1)*a[...,3:]
    cv2.line(S.im,(0,int((366-250)*2.2+260)),(330,int((366-250)*2.2+260)),(.1,.1,.1),2); S.fool.draw(x,y,m.FH,t=6.,pose=pose,flip=True,seed=4,show=('marotte','openL'),squash=sq); R.append((S.im.clip(0,1)*255).astype(np.uint8))
cv2.imwrite(sys.argv[1],np.hstack(R))
