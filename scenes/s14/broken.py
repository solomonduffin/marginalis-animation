"""The Fool's tower on its last stones, cut from tower_dial.png (nothing new is drawn but the ink of the broken edges). python scenes/s14/broken.py
-> assets/cut/s14/tower_broken.png (two great bites out of the shaft), tower_b1.png (the wall behind right is gone too), tower_b2.png (and the turret in front of it), chunk0.png chunk1.png (what broke off), stub.png (what is left at the end)"""
import cv2,numpy as np
D='assets/cut/s14/'; t=cv2.imread(D+'tower_dial.png',-1); H,W=t.shape[:2]; r=np.random.default_rng(3)
def steps(pts,cw=46,ch=34,j=9):
    """a broken masonry edge: the line from point to point in uneven steps of stone"""
    o=[np.array(pts[0],float)]
    for a,b in zip(pts,pts[1:]):
        a,b=np.array(a,float),np.array(b,float); n=max(2,int(max(abs(b-a)[0]/cw,abs(b-a)[1]/ch)))
        for i in range(1,n+1): q=a+(b-a)*i/n+(r.normal(size=2)*j if i<n else 0); o+=[np.array([o[-1][0],q[1]]) if i%2 else np.array([q[0],o[-1][1]]),q]
    o=np.array(o); o[1:-1]+=r.normal(size=(len(o)-2,2))*(6,5); q=[o[0]]          # version 3: crooked, chipped corners: a break, not a staircase
    for a,b in zip(o,o[1:]): d=b-a; n=np.array([-d[1],d[0]])/max(np.hypot(*d),1e-6); q+=[a+d*.35+n*r.normal()*5,a+d*.7+n*r.normal()*5,b]
    return np.array(q)
def mask(poly): m=np.zeros((H*2,W*2),'u1'); cv2.fillPoly(m,[(poly*2).astype(int)],255); return cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255
def bite(im,poly,depth=26):
    """take the polygon out; the stone round the hole is dark inside and has an ink line"""
    m=mask(poly); o=im.copy().astype('f4'); near=cv2.GaussianBlur(cv2.dilate(m,np.ones((depth,depth),'u1')),(0,0),4); line=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11))); k=(1-.50*near)[...,None]; o[...,:3]=o[...,:3]*k; o[...,:3]=o[...,:3]*(1-line[...,None])+np.array((22,30,46.))*line[...,None]; o[...,3]*=1-m; n,l,st,_=cv2.connectedComponentsWithStats((o[...,3]>20).astype('u1')); big=1+int(np.argmax(st[1:,4])); keep=np.isin(l,[i for i in range(1,n) if st[i,4]>3000]+[big]); o[...,3]*=keep; return o.clip(0,255).astype('u1')
def chunk(im,poly):
    m=mask(poly); o=im.copy().astype('f4'); in_=cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))[...,None]; o[...,:3]=o[...,:3]*in_+np.array((22,30,46.))*(1-in_); o[...,3]*=m; y,x=np.where(o[...,3]>30); return o[y.min():y.max()+1,x.min():x.max()+1].clip(0,255).astype('u1'),((x.min()+x.max())/2,(y.min()+y.max())/2)
# ---- the shaft: two bites, a narrow waist between them
L=np.concatenate([steps([(100,930),(300,960),(420,1040),(455,1130),(430,1230),(300,1300),(100,1330)]),[(60,1330),(60,930)]])
R=np.concatenate([steps([(900,1040),(690,1010),(640,1080),(618,1180),(650,1290),(720,1400),(900,1440)]),[(960,1440),(960,1040)]])
b=bite(bite(t,L),R); cv2.imwrite(D+'tower_broken.png',b)
C0=np.array([(872,30),(1134,30),(1134,236),(1040,238),(1000,218),(968,196),(930,176),(900,160),(884,150),(890,120),(872,96)],float)
C1=np.concatenate([[(1040,262),(1134,250),(1134,420)],steps([(1134,452),(1090,440),(1040,404),(1010,372),(1014,320),(1032,290)],30,26,5)])
c0,p0=chunk(b,C0); b1=bite(b,C0,14); c1,p1=chunk(b1,C1); b2=bite(b1,C1,18); cv2.imwrite(D+'chunk0.png',c0); cv2.imwrite(D+'chunk1.png',c1); cv2.imwrite(D+'tower_b1.png',b1); cv2.imwrite(D+'tower_b2.png',b2); print('chunks at',p0,p1,c0.shape,c1.shape)
U=np.concatenate([[(-10,-10),(W+10,-10)],[(W+10,1500)],steps([(900,1500),(760,1450),(640,1560),(520,1500),(430,1620),(300,1560),(130,1660),(-10,1640)])]); s=bite(b,U); cv2.imwrite(D+'stub.png',s)
for i,n in enumerate(['tower_broken','tower_b2','stub']):
    q=cv2.imread(D+n+'.png',-1).astype('f4'); a=q[...,3:]/255; v=(q[...,:3]*a+np.array((70,140,210.))*(1-a)).astype('u1'); O=v if i==0 else np.hstack([O,v])
import sys; cv2.imwrite(sys.argv[1],cv2.resize(O,None,fx=.45,fy=.45,interpolation=cv2.INTER_AREA)) if len(sys.argv)>1 else None
