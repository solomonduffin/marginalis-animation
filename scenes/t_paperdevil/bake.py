"""Bakes the paper devil: the green devil d7 of the Vigne book (Bodleian MS. Douce 134, fol. 99r, CC BY-NC 4.0), its right half taken apart into six pieces and mirrored on the crease.
Writes assets/cut/paperdevil/body_*.png (front, no face), face_*.png, back.png, meta.json. Run: python -m kit.gpuq cpu "paperdevil bake" -- .venv/Scripts/python.exe scenes/t_paperdevil/bake.py
Doll canvas: 1040 x 1900 source pixels, crease at x=520, hands end exactly on the two side edges (there the next devil begins), soles at y=1845. Saved at .66."""
import sys,json,os,math; sys.path.insert(0,'scenes/s07'); from lib import *
D='assets/cut/paperdevil/'; os.makedirs(D,exist_ok=True)
A=cv2.cvtColor(cv2.imread('research/raw/cast_heavenhell/v99_low.jpg'),cv2.COLOR_BGR2RGB)[80:1900,1640:2360].astype(np.float32)/255
CW,CH,CX,OY,Q=1040,1900,520,30,.66; HW=430.          # HW: half width of one devil = length of a panel; hands at CX+-HW
VEL=np.array([.905,.835,.685],np.float32); INK=np.array([.085,.075,.05],np.float32)
def curve(P,n=10):
    P=np.array(P,np.float32); m=len(P); o=[]
    for i in range(m):
        a,b,c,d=P[(i-1)%m],P[i],P[(i+1)%m],P[(i+2)%m]
        for u in np.linspace(0,1,n,endpoint=False): o.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    return np.array(o)
# ---- clean the scan: things that lie in front of him (hook, hands) are covered with his own skin
B=A.copy()
def clone(dst,srcxy,flipy=False,f=9):
    x0,y0,x1,y1=dst; sx,sy=srcxy; h,w=y1-y0,x1-x0; p=A[sy:sy+h,sx:sx+w].copy(); p=p[::-1] if flipy else p; m=np.zeros((h+2*f,w+2*f),np.float32); m[f:-f,f:-f]=1; m=blur(m,f*.45)[f:-f,f:-f]; over(B[y0:y1,x0:x1],p,np.clip(m*1.15,0,1))
B[425:705,320:398]=A[425:705,398:476][:,::-1]; B[700:790,320:480]=B[610:700,320:480][::-1]; B[790:890,320:480]=B[690:790,320:480][::-1]          # mirrored at the seam, so no seam shows
clone((325,866,488,985),(335,985),False,16)
def piece(pts,img=None,half=None):
    m=polym(1820,720,curve(pts),.9)
    if half: m[:,:half-1]=0
    return (B if img is None else img),m
HEAD=[(250,190),(300,184),(340,190),(343,178),(353,163),(377,150),(386,121),(396,95),(395,62),(384,47),(368,37),(350,33),(343,25),(357,13),(380,7),(405,9),(426,21),(439,48),(441,80),(434,120),(426,150),(420,185),(424,206),(445,214),(472,210),(506,209),(507,226),(497,251),(478,269),(452,282),(440,290),(443,300),(437,322),(446,342),(443,362),(430,378),(410,390),(380,402),(350,408),(250,408)]
TORSO=[(320,405),(420,412),(440,424),(470,434),(520,448),(562,470),(592,505),(601,540),(607,577),(586,588),(545,582),(505,584),(493,600),(486,640),(479,700),(472,760),(466,810),(472,860),(484,910),(480,960),(430,985),(320,985)]
UPARM=[(500,560),(540,560),(604,560),(622,640),(643,712),(641,735),(622,752),(600,750),(572,738),(545,720),(528,670),(505,610)]
FORE=[(640,700),(646,728),(625,757),(590,790),(540,835),(500,870),(486,892),(470,940),(440,962),(420,969),(385,963),(355,946),(333,906),(344,880),(370,856),(420,836),(470,815),(500,785),(530,750),(560,722),(600,702)]
THIGH=[(336,930),(400,905),(470,905),(490,940),(492,1000),(487,1080),(478,1160),(468,1230),(470,1285),(480,1312),(440,1328),(398,1322),(384,1290),(362,1230),(345,1170),(336,1060)]
SHIN=[(396,1298),(440,1285),(478,1296),(505,1370),(530,1430),(560,1500),(590,1570),(625,1610),(665,1632),(685,1630),(713,1674),(690,1669),(650,1674),(626,1670),(629,1700),(622,1740),(606,1770),(592,1786),(576,1819),(552,1814),(545,1791),(520,1802),(500,1807),(488,1782),(496,1758),(540,1755),(558,1730),(563,1700),(558,1660),(543,1625),(513,1540),(478,1460),(443,1390),(413,1340)]
def T(px,py,tx,ty,rot=0,s=1.,sy=None): r=math.radians(rot); c,q=math.cos(r),math.sin(r); sy=s if sy is None else sy; return np.array([[c*s,-q*sy,tx-(c*s*px-q*sy*py)],[q*s,c*sy,ty-(q*s*px+c*sy*py)]],np.float32)
MIR=np.array([[-1,0,2*CX],[0,1,0]],np.float32)
def mul(a,b): return (np.vstack([a,[0,0,1]])@np.vstack([b,[0,0,1]]))[:2].astype(np.float32)
def lay(cv,al,pc,M,side,sh=.45,line=3.2,axis=False):
    img,m=pc; M=mul(MIR,M) if side<0 else M; f=cv2.INTER_LINEAR; i=cv2.warpAffine(img,M,(CW,CH),flags=f,borderMode=cv2.BORDER_REPLICATE); a=cv2.warpAffine(m,M,(CW,CH),flags=f)
    s=blur(np.roll(np.roll(a,7,0),4,1),7)*(1-a)*np.minimum(al,1); over(cv,INK*1.3,s*sh)
    e=np.maximum(a,cv2.warpAffine(a,MIR,(CW,CH))) if axis else a; d=cv2.distanceTransform((e>.4).astype(np.uint8),cv2.DIST_L2,5); over(cv,i,a); over(cv,INK,a*(1-ss(line-1,line+1.2,d))*.86); np.maximum(al,a,out=al)
def limb(S,E,W,tgt,l1,l2,out):
    d=np.array(tgt,float)-S; n=min(max(np.hypot(*d),abs(l1-l2)+2),l1+l2-1); g=math.atan2(d[1],d[0]); k=math.acos(np.clip((l1*l1+n*n-l2*l2)/(2*l1*n),-1,1)); return g+out*k,n,g
SH=(552.,562.); EL=(612.,728.); HD=(398.,905.); HIP=(412.,940.); KN=(440.,1306.); HOLD=(352.,905.)
L1=math.hypot(EL[0]-SH[0],EL[1]-SH[1]); L2=math.hypot(HD[0]-EL[0],HD[1]-EL[1])
def arm(tgt,out):
    """tgt: where the fist goes, measured from the crease and the crown of the canvas"""
    s=np.array([SH[0]-345+CX,SH[1]+OY]); w=np.array([CX+tgt[0],tgt[1]+OY]); a1,n,g=limb(s,None,None,w,L1,L2,out); e=s+L1*np.array([math.cos(a1),math.sin(a1)]); k=s+n*np.array([math.cos(g),math.sin(g)]); a2=math.atan2(*(k-e)[::-1])
    r1=math.degrees(a1-math.atan2(EL[1]-SH[1],EL[0]-SH[0])); r2=math.degrees(a2-math.atan2(HD[1]-EL[1],HD[0]-EL[0])); return T(*SH,*s,r1),T(*EL,*e,r2),k
def leg(th,sh): s=np.array([HIP[0]-345+CX,HIP[1]+OY]); M=T(*HIP,*s,th); k=M@np.array([*KN,1]); return M,T(*KN,*k,sh)
P=dict(head=piece(HEAD),torso=piece(TORSO,None,345),up=piece(UPARM),fore=piece(FORE,A),thigh=piece(THIGH),shin=piece(SHIN))
# ---- his hook, the tool of all twelve: cut out of the scan, straightened
def hook(cv,al,at,rot):
    m=polym(1820,720,[(0,290),(30,272),(80,274),(125,335),(200,470),(262,590),(330,735),(318,765),(300,740),(235,610),(160,470),(108,372),(80,340),(60,350),(48,385),(82,415),(70,425),(40,412),(32,370),(20,385),(0,360)],.8); M=T(200,500,CX+at[0],at[1]+OY,rot,1.15); lay(cv,al,(A,m),M,1,line=1.5)
def body(armL,armR,legL,legR,hk=None,front=False,drop=0,lean=0):
    """arm: (x,y of the fist, elbow side); leg: (thigh, shin) degrees outward"""
    cv=np.ones((CH,CW,3),np.float32)*VEL; al=np.zeros((CH,CW),np.float32)
    for sd,l in((-1,legL),(1,legR)): a,b=leg(-l[0],-l[1]); lay(cv,al,P['shin'],b,sd); lay(cv,al,P['thigh'],a,sd)
    Mt=T(345,0,CX,OY)
    if not front:
        for sd,q in((-1,armL),(1,armR)): a,b,k=arm(q[:2],q[2]); lay(cv,al,P['up'],a,sd); lay(cv,al,P['fore'],b,sd)
    hid=al.copy(); lay(cv,al,P['torso'],Mt,-1,line=2.6,axis=True); lay(cv,al,P['torso'],Mt,1,line=2.6,axis=True)
    # belly and chest: the two halves meet softly, a navel line stays
    if hk and not front: pass
    if front:
        for sd,q in((-1,armL),(1,armR)): a,b,k=arm(q[:2],q[2]); lay(cv,al,P['up'],a,sd)
    if hk:
        c2,a2=cv.copy(),al.copy(); hook(cv,al,hk[:2],hk[2])
        q=armR; a,b,k=arm(q[:2],q[2]); lay(cv,al,P['fore'],b,1)
    Mh=T(275,0,CX,OY+drop); lay(cv,al,P['headB'],Mh,-1,line=2.4,axis=True); lay(cv,al,P['headB'],Mh,1,line=2.4,axis=True)
    if front:
        for sd,q in((-1,armL),(1,armR)): a,b,k=arm(q[:2],q[2]); lay(cv,al,P['fore'],b,sd)
    return cv,al
# ---- the face: a bare head first, then five faces in the pigments of the scan
H=B.copy()
def hclone(dst,s,f=8,fl=False):
    x0,y0,x1,y1=dst; h,w=y1-y0,x1-x0; p=A[s[1]:s[1]+h,s[0]:s[0]+w]; p=p[::-1] if fl else p; m=np.zeros((h+2*f,w+2*f),np.float32); m[f:-f,f:-f]=1; m=blur(m,f*.5)[f:-f,f:-f]; over(H[y0:y1,x0:x1],p,np.clip(m*1.2,0,1))
mk=np.zeros(H.shape[:2],np.uint8)
for poly in ([(205,330),(250,322),(300,335),(340,318),(362,296),(400,322),(404,345),(385,372),(340,402),(250,406),(195,400)],[(312,262),(345,262),(384,280),(386,300),(384,318),(362,332),(330,330),(326,300),(312,290)]): cv2.fillPoly(mk,[np.array(poly,np.int32)],255)
u8=(np.clip(H,0,1)*255).astype(np.uint8); I=cv2.inpaint(u8[0:430,150:520],mk[0:430,150:520],7,cv2.INPAINT_TELEA).astype(np.float32)/255
gr=A[500:660,390:480]; gr=gr/np.maximum(blur(gr,9),.05); gr=np.tile(gr,(3,5,1))[:430,:370]; m=blur((mk[0:430,150:520]>0).astype(np.float32),3)[...,None]; I=I*(1-m)+np.clip(I*(1+(gr-1)*1.1),0,1)*m*np.array([1.03,1.04,.96],np.float32); H[0:430,150:520]=I
P['headB']=piece(HEAD,H,275)
RED,ORA,DRK,WHT,YEL=[np.array(c,np.float32) for c in((.72,.17,.08),(.87,.33,.08),(.10,.075,.07),(.93,.91,.84),(.93,.86,.52))]; LIT=np.array([.80,.80,.50],np.float32); OLV=np.array([.27,.32,.08],np.float32)
F=3                                    # faces are painted three times finer
def face(kind):
    h,w=int(250*F),int(230*F); c=np.zeros((h,w,3),np.float32); a=np.zeros((h,w),np.float32); X0,Y0=250,190          # right half in head pixels
    q=lambda L:[((x-X0)*F,(y-Y0)*F) for x,y in L]
    def fl(L,col,al=1.,soft=.8,smooth=True): z=polym(h,w,curve(q(L)) if smooth else q(L),soft)*al; over(c,col,z); a[:]=np.maximum(a,z)
    def pen(L,wd,col=DRK,al=1.,s=1):
        z=np.zeros((h,w),np.float32); C=np.array(q(L),np.float32); 
        if len(C)>2: C=curve(q(L)+q(L)[::-1][1:-1],8)[:8*(len(L)-1)+1]
        stroke(z,C,wd*F,s,.5); z=blur(z,.9)*al; over(c,col,z); a[:]=np.maximum(a,z)
    def eye(x,y,rx,ry,px,py,pr,lid=0.,col=YEL):
        E=[(x+rx*math.cos(t),y+ry*math.sin(t)*(1. if math.sin(t)>0 or not lid else 1-lid)) for t in np.linspace(0,6.283,14)[:-1]]; fl(E,col); fl([(px+pr*math.cos(t),py+pr*math.sin(t)) for t in np.linspace(0,6.283,10)[:-1]],DRK); fl([(px-pr*.35+pr*.3*math.cos(t),py-pr*.4+pr*.3*math.sin(t)) for t in np.linspace(0,6.283,8)[:-1]],WHT); pen(E+[E[0]],3.4,DRK,1,3); pen([E[7],E[9],E[10],E[11],E[12],E[0]],5.4,DRK,1,4)
    def teeth(L):
        for i,(x,y) in enumerate(L): fl([(x+3.6*math.cos(t),y+4.2*math.sin(t)) for t in np.linspace(0,6.283,8)[:-1]],WHT)
    def tusk(x,y0,y1,b=6): fl([(x-4,y0),(x+5,y0+2),(x+b+3,(y0+y1)/2),(x+b*.3+2,y1),(x+b*.2-2,y1),(x+b-4,(y0+y1)/2)],WHT); pen([(x+5,y0+2),(x+b+4,(y0+y1)/2),(x+b*.3+2,y1)],1.8,DRK,.8,5)
    AX=275
    if kind in('glee','wrong'):
        f=(lambda y:y) if kind=='glee' else (lambda y:718-y)          # the same mouth, upside down
        V=lambda L:[(x,f(y)) for x,y in L]
        fl(V([(AX-20,350),(300,352),(340,344),(372,326),(398,308),(410,316),(404,340),(384,370),(350,392),(310,402),(AX-20,404)]),RED); fl(V([(AX-20,376),(310,376),(350,364),(384,340),(394,336),(384,362),(350,386),(310,397),(AX-20,398)]),ORA,.9); fl(V([(AX-20,358),(305,360),(345,352),(380,332),(398,318),(394,336),(376,356),(345,374),(310,383),(AX-20,385)]),DRK)
        teeth(V([(284,363),(303,364),(322,361),(341,355),(359,346),(375,335)])+V([(292,379),(313,378),(333,373),(352,365),(369,354)])); pen(V([(AX-20,348),(300,350),(340,341),(372,322),(400,302)]),2.6,DRK,.9,7); pen(V([(400,302),(414,306),(415,318)]),3,DRK,.9,8)
        if kind=='glee': eye(334,276,27,22,328,280,9.5,.1); pen([(298,254),(318,240),(345,236),(372,248),(388,262)],7,OLV,1,9); fl([(352,300),(376,292),(398,300),(392,318),(366,320)],ORA,.85,3); tusk(336,300,352)
        else: eye(334,278,26,21,334,282,9,.1); pen([(298,256),(320,244),(346,242),(372,252),(388,264)],7,OLV,1,9); fl([(352,298),(376,294),(396,300),(390,314),(366,316)],ORA,.85,3)
    elif kind=='busy':
        fl([(AX-20,358),(305,356),(340,352),(366,358),(368,368),(345,374),(310,378),(AX-20,378)],RED); fl([(AX-20,369),(305,369),(340,364),(360,364),(340,374),(310,378),(AX-20,378)],ORA,.9); pen([(AX-20,366),(305,366),(338,361),(364,363),(376,370)],4.4,DRK,1,7); tusk(334,332,362,4)
        eye(333,280,25,18,326,287,8.5,.62); pen([(300,268),(318,262),(342,261),(366,270),(384,282)],8,OLV,1,9); pen([(306,300),(330,306),(352,300)],2,OLV,.8,11)
    elif kind=='fear':
        fl([(AX-20,340),(296,338),(318,346),(334,362),(348,384),(343,399),(322,392),(300,400),(AX-20,396)],RED); fl([(AX-20,349),(294,347),(312,355),(326,369),(337,386),(324,384),(302,391),(AX-20,387)],DRK); teeth([(284,352),(301,356),(316,364)]); teeth([(290,387),(309,385)])
        pen([(AX-20,338),(296,335),(320,343),(338,361),(352,386),(346,402)],2.8,DRK,1,7); pen([(AX-20,398),(300,402),(322,395),(343,402)],2.6,DRK,.9,8)
        eye(336,276,34,35,331,272,6.,0.,WHT); pen([(292,226),(312,218),(340,222),(368,240),(390,262)],8,OLV,1,9); pen([(372,312),(384,322),(380,334)],2.4,DRK,.5,12)
    g=np.tile(cv2.resize(gr[:160,:90],None,fx=1.6,fy=1.6),(5,8,1))[:h,:w]; c=np.clip(c*(1+(g-1)*.8),0,1); return c,a
import math
if __name__=='__main__':
    U=-1.          # elbows below
    hand=(HW,520.)
    up=(*hand,1.); stand=(9,9)
    lift=(250,95.,1.)
    BD=dict(stand=body(up,up,(4,2),(4,2)),
        stepL=body(up,up,(48,-30),(0,-2)),stepR=body(up,up,(0,-2),(48,-30)),
        stop=body(up,up,(15,6),(15,6)),
        walkA=body((250,1010.,1.),(330,640.,1.),(46,-30),(0,-2),hk=(330,640.,28)),walkB=body((330,940.,1.),(330,600.,1.),(0,-2),(46,-30),hk=(330,600.,20)),
        still=body((290,1000.,1.),(330,640.,1.),(4,2),(4,2),hk=(330,640.,24)),
        liftA=body(lift,lift,(46,-30),(0,-2)),liftB=body(lift,lift,(0,-2),(46,-30)),
        cower=body((232,350.,1.),(232,350.,1.),(48,-40),(48,-40),front=True))
    w,h=round(CW*Q),round(CH*Q); meta=dict(size=[w,h],crease=CX/CW,half=HW/CW,foot=0,poses=list(BD),faces=['glee','busy','fear','wrong'])
    r=np.random.RandomState(4); wob=cv2.resize(r.randn(CH//60+2,CW//60+2,2).astype(np.float32),(CW,CH),interpolation=cv2.INTER_CUBIC)*3.; yy,xx=np.mgrid[0:CH,0:CW].astype(np.float32)
    vell=cv2.cvtColor(cv2.imread('assets/cut/page/vellum.png'),cv2.COLOR_BGR2RGB).astype(np.float32)/255; print('vellum',vell.shape,vell.mean((0,1)))
    vv=vell[600:600+CH,900:900+CW].mean(-1,keepdims=True); vv=vv/blur(vv[...,0],40)[...,None]; vv=(1+(vv-1)*1.3)*VEL
    for n,(c,a) in BD.items():
        # scissors: the paper is cut a finger's breadth outside the drawing, in calm curves, the same left and right
        k=np.clip(blur((blur(a,1)>.5).astype(np.float32),9)*3.2,0,1); pa=(blur(k,6)>.38).astype(np.float32); pa=cv2.remap(pa,xx+wob[...,0]*.6,yy+wob[...,1]*.6,cv2.INTER_LINEAR); pa=blur(pa,1.); near=cv2.distanceTransform((a<.4).astype(np.uint8),cv2.DIST_L2,5); pa*=(near<15)
        pa=blur(pa,.8); body_=vv*(1-a[...,None])+c*a[...,None]; foot=int(np.argwhere(pa.max(1)>.5).max()); meta['foot']=max(meta['foot'],foot) if n in('stand',) else meta['foot']
        wr(D+f'body_{n}.png',cv2.resize(body_,(w,h),interpolation=cv2.INTER_AREA),cv2.resize(pa,(w,h),interpolation=cv2.INTER_AREA)); print(n,'foot',foot)
    meta['foot']=meta['foot']*Q; X0,Y0=250,190; half=230; bx=((X0-275)+CX,Y0+OY)          # the faces as whole pictures: box in canvas pixels
    fw,fh=2*(half-25),250; meta['face_box']=[(CX-(half-25))/CW,bx[1]/CH,(CX+(half-25))/CW,(bx[1]+fh)/CH]
    for n in meta['faces']:
        c,a=face(n); c,a=c[:,25*F:],a[:,25*F:]; C=np.concatenate([c[:,::-1],c],1); AA=np.concatenate([a[:,::-1],a],1); s=1.4/F; sz=(round(fw*1.4),round(fh*1.4)); wr(D+f'face_{n}.png',cv2.resize(C,sz,interpolation=cv2.INTER_AREA),cv2.resize(AA,sz,interpolation=cv2.INTER_AREA))
    json.dump(meta,open(D+'meta.json','w'),indent=1); print(meta)
