"""s22: the running hare, from the painted hare of the Florilegium (assets/cut/s22/hare/src.npz by bake_v3.py). Taken apart (trunk, four legs, skull, two ears), bent with warp22 into the drawings of a gallop, and toned to the browns of this page.
-> assets/cut/s22/hare/<pose>.png, 900 x 700 at 0.6 of the scan, running LEFT; the point between chest and hips is the middle."""
import sys,cv2,numpy as np,os,math
sys.path.insert(0,'scenes/s22'); from warp22 import bend,fwd
z=np.load('assets/cut/s22/hare/src.npz'); c,a=z['c'].astype(np.float32),z['a'].astype(np.float32)/255; h,w=a.shape; Y,X=np.mgrid[0:h,0:w].astype(np.float32)
G=lambda q,s: cv2.GaussianBlur(np.asarray(q,np.float32),(0,0),s)
# tone: warm brown like the bay horse, pale belly and breast, a white scut
v=c.mean(2,keepdims=True)/255; v=np.clip((v-.18)/.40,0,1); lo,mi,hi=[np.array(q,np.float32) for q in((18,22,30),(52,78,112),(128,166,196))]; t=np.where(v<.5,lo+(mi-lo)*v*2,mi+(hi-mi)*(v*2-1)); c=.72*t+.28*c*1.15; c=c*(1.10-.34*np.clip((330-Y)/60,0,1)*(X<520)[...,None] if 0 else 1.)
bk=np.exp(-((Y-292-.02*(X-400))/26)**2)*(X<540)+np.exp(-((Y-425)/22)**2)*((X>240)&(X<345)); c=c*(1-.34*np.clip(G(bk,6),0,1))[...,None]
pale=np.exp(-(((X-470)/150)**2+((Y-440)/38)**2))+np.exp(-(((X-655)/42)**2+((Y-345)/60)**2))*.8+1.2*np.exp(-(((X-212)/20)**2+((Y-292)/42)**2)); pale=np.clip(pale,0,1)[...,None]*.75; c=c*(1-pale)+np.array([176,204,222],np.float32)*pale*(.72+.5*v)
def cut(p,soft=2.,root=None):
    m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.array(p,np.int32)],255); m=G(m/255.,soft)*a
    if root: m=m*np.clip((np.hypot(X-root[0],Y-root[1])*0+((X-root[0])*root[2]+(Y-root[1])*root[3]))/root[4]+.5,0,1)
    return np.dstack([c*m[...,None],m*255]).astype(np.float32)
trunk=cut([(190,240),(245,240),(262,290),(330,280),(420,298),(520,270),(560,262),(640,180),(705,180),(706,300),(676,390),(640,408),(560,450),(420,440),(330,432),(290,446),(236,440),(205,400),(212,345),(236,330),(195,320)],3)
hA=cut([(215,330),(290,330),(330,400),(300,440),(240,462),(190,470),(172,500),(190,556),(100,556),(120,500),(140,425)],4)
hB=cut([(262,345),(350,350),(345,425),(312,470),(290,500),(332,530),(326,565),(255,562),(236,490),(240,440)],4)
fA=cut([(585,345),(640,370),(660,398),(750,405),(750,450),(700,452),(660,440),(600,420),(560,400)],5)
fB=cut([(530,370),(590,360),(612,410),(690,440),(700,478),(620,466),(540,452),(520,420)],5)
skull=cut([(500,255),(535,205),(556,168),(600,150),(645,166),(690,200),(694,232),(668,268),(610,284),(540,280)],2.5)
earL=cut([(535,40),(580,40),(615,110),(618,172),(556,176)],2); earR=cut([(640,178),(700,110),(785,75),(780,112),(705,196),(668,204)],2)
flip=lambda q: q[:,::-1].copy()       # about x = 425; brought back to the neck with an offset
W0,H0=1300,1060; OX,OY=330,300
def over(d,s,o):
    x,y=int(round(o[0]+OX)),int(round(o[1]+OY)); hh,ww=s.shape[:2]; x0,y0=max(0,x),max(0,y); x1,y1=min(W0,x+ww),min(H0,y+hh)
    if x1<=x0 or y1<=y0: return
    q=s[y0-y:y1-y,x0-x:x1-x]; r=d[y0:y1,x0:x1]; r[:]=r*(1-q[...,3:]/255)+q
def J(p,n,c,a): n=np.array(n,float); return dict(p=p,n=tuple(n/np.linalg.norm(n)),c=c,a=a)
def rigid(p,a): return dict(p=p,n=(1.,0.),c=(-1e6,-1e6+1),a=a)
def pose(rump,A,A2,B,B2,F,F2,E,E2,head,ears,rot,back=False):
    d=np.zeros((H0,W0,4),np.float32); sp=J((455,350),(-1,.05),(-90,120),rump); al=rigid((425,360),rot)
    dk=lambda s: s*np.array([.80,.80,.80,1],np.float32)
    def leg(img,o,js): i,o2=bend(img,(0,0),js); over(d,i,o2)
    leg(dk(hB),0,[al,sp,J((300,385),(-.35,.94),(-20,60),B),J((262,480),(.3,.95),(-20,30),B2)]); leg(dk(fB),0,[al,J((560,395),(.9,.42),(-20,50),E),J((640,440),(1,.2),(-20,25),E2)])
    leg(trunk,0,[al,sp]); leg(hA,0,[al,sp,J((255,365),(-.75,.66),(-15,70),A),J((165,445),(-.2,.98),(-22,30),A2)]); leg(fA,0,[al,J((600,385),(.95,.3),(-15,50),F),J((680,420),(1,.1),(-20,25),F2)])
    if back:
        for e in(earL,earR,skull): leg(e,0,[al])
    else:      # the skull looks where he runs: mirrored, set on the neck, ears laid back
        o=(440,6); q=lambda p:(849-p[0]+o[0],p[1]+o[1])
        for e,p,g in((earL,(588,172),ears),(earR,(662,186),ears*.35),(skull,None,0)):
            js=[al,rigid(q((655,225)),head)]+([rigid(q(p),g)] if p else []); i,o2=bend(flip(e),o,js); over(d,i,o2)
    return d
#        rump   A   A2    B   B2    F   F2    E   E2  head ears rot
POSES=dict(
 reach=(4,  38, 12,  62, 10,  -8,  0, -14, -4,   4, -48, -5),
 land =(-2, 48, 20,  70, 25,  52,-14,  30,-10,   0, -40, 12),
 gath =(-44,-52,-14,-38,-20, 100, 24,  78, 26,  -4, -52, 6),
 push =(-16,-14, -8,  -6,-14,  42, 60,  20, 74,   6, -56,-20),
)
def tidy(d):
    d=d[::1,::-1]; s=cv2.resize(d,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA); al=s[...,3:]; b=G(s[...,:3],1.); rgb=s[...,:3]+.8*(s[...,:3]-b); rgb=np.clip(rgb,0,al); u=rgb/np.maximum(al,1)*255; return np.dstack([u,al]).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    T=[]
    for n,p in list(POSES.items())+[('look',(4,30,10,50,10,-2,0,-8,0,0,0,-8,True))]:
        im=tidy(pose(*p)); cv2.imwrite(f'assets/cut/s22/hare/{n}.png',im); q=im.astype(float); q=(q[...,:3]*q[...,3:]/255+np.array([84,140,62])*(1-q[...,3:]/255)).astype(np.uint8); cv2.putText(q,n,(8,30),0,1,(255,255,255),2); T.append(q)
    X,Y=np.meshgrid(np.linspace(-1,1,256),np.linspace(-1,1,64)); q=np.clip(1-np.hypot(X,Y),0,1)**.7; q=np.dstack([q*0+14,q*0+34,q*0+18,q*255]).astype(np.uint8); cv2.imwrite('assets/cut/s22/hare/shadow.png',q)
    print(im.shape); T.append(T[0]*0); sc=os.environ.get('SC'); sc and cv2.imwrite(sc+'/gallop.png',np.vstack([np.hstack(T[:3]),np.hstack(T[3:])]))
