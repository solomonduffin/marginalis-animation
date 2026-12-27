"""Quick look at the leaves without the graphics card: python scenes/s33/look.py OUT.jpg t t t ...   black cards with gold rims over the land"""
import sys; sys.path.insert(0,'scenes/s33'); import cv2,numpy as np; from PIL import Image; from reader import *
P='assets/plates/s33/'; cv2.setNumThreads(2)
At=np.asarray(Image.open(P+'w/atlas.png').convert('L')).astype('f4')/255; NP=At.shape[1]//15
def rd(f,w=960): return np.asarray(Image.open(f).convert('RGBA').resize((w,540))).astype('f4')/255
def over(b,a): b[...,:3]=b[...,:3]*(1-a[...,3:])+a[...,:3]*a[...,3:]; return b
sky,land=rd(P+'sky_A.png'),rd(P+'land_A.png'); IM={o['n']:np.asarray(Image.open(o['f']).convert('RGBA').resize((int(o['h']*o['ar']/2),int(o['h']/2)))).astype('f4')/255 for o in ALL}
def put(b,a,x,y):
    h,w=a.shape[:2]; x,y=int(x),int(y); x0,y0,x1,y1=max(0,x),max(0,y),min(960,x+w),min(540,y+h)
    if x1>x0 and y1>y0: over(b[y0:y1,x0:x1],a[y0-y:y1-y,x0-x:x1-x])
def one(t):
    cx,cy,z=cam(t); b=sky.copy(); over(b,land)
    act=lambda o:TIME[o['n']][0]<=t
    for o in ALL[::-1]:
        if quad(t,o)=='still' and not act(o): w=o['h']*o['ar']/2; put(b,IM[o['n']],o['x']/2-w/2,(o['y']-o['h'])/2)
    b=np.ascontiguousarray((b[...,:3]*255).astype('u1')); M=np.float32([[z,0,480-z*(480+cx/2)],[0,z,270-z*(270+cy/2)]]); b=cv2.warpAffine(b,M,(960,540))
    pr=lambda p:(lambda q:np.stack([(960+(q[...,0]-960-cx)*z)/2,(540+(q[...,1]-540-cy)*z)/2],-1))(screen(p))
    for q in sorted(leaves(t),key=lambda q:-q['c'][1]):
        h=q['h']; u=np.array([[-.2,-.5],[.2,-.5],[.2,.5],[-.2,.5]]); f=lambda a:pr(q['c']+h*(a[...,:1]*q['B'][:,0]+a[...,1:]*q['B'][:,1])); p=np.round(f(u)*8).astype(int)
        cv2.fillPoly(b,[p],(26,22,30),cv2.LINE_AA,3); cv2.polylines(b,[p],True,(190,140,60),1,cv2.LINE_AA,3)
        g=q['b'] if q['m']>.5 else q['a']; A=At[:,int(g)*15:int(g)*15+15]; yy,xx=np.nonzero(A>.2); xy=np.stack([(-.5+.105+.79*(xx+.5)/15)*.4,-.5+.075+.4213*(20-yy-.5)/20],-1)
        if h/q['c'][1]>.1:
            for (x,y),v in zip(f(xy),A[yy,xx]):
                if abs(x)<2000 and abs(y)<2000: cv2.circle(b,(int(x),int(y)),max(1,int(3*v*h/q['c'][1]/.25*z)),(235,205,140),-1,cv2.LINE_AA)
    for o in ALL[::-1]:
        if act(o) and t<CUT:
            q=quad(t,o)
            if q is None: continue
            if q=='still': w=o['h']*o['ar']/2; bb=np.dstack([b/255.,np.ones(b.shape[:2])]).astype('f4'); put(bb,IM[o['n']],o['x']/2-w/2,(o['y']-o['h'])/2); b=np.ascontiguousarray((bb[...,:3]*255).astype('u1')); continue
            g=q[0]; a=IM[o['n']]; H_=cv2.getPerspectiveTransform(np.float32([[0,0],[a.shape[1],0],[a.shape[1],a.shape[0]],[0,a.shape[0]]]),np.float32([g[0,0],g[0,-1],g[-1,-1],g[-1,0]])/2); w=cv2.warpPerspective(a,H_,(960,540)); b=np.ascontiguousarray((over(b.astype('f4')/255,w)*255).astype('u1'))
    fx=(316-960-cx)*z/2+480; fy=(1000-540-cy)*z/2+270
    if t<CUT: cv2.rectangle(b,(int(fx-30*z),int(fy-170*z)),(int(fx+30*z),int(fy)),(40,90,200),2)
    cv2.putText(b,f'{t:.2f}',(6,18),0,.6,(255,0,0),2); return b
T=[float(x) for x in sys.argv[2:]]; k=4; im=[cv2.resize(one(t),(640,360),interpolation=cv2.INTER_AREA) for t in T]; im+=[im[0]*0]*(-len(im)%k); Image.fromarray(np.vstack([np.hstack(im[i:i+k]) for i in range(0,len(im),k)])).save(sys.argv[1],quality=88)
