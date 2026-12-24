"""CPU flick book of version 3 (no GPU queue): the real fool(), marotte(), crownfall(), edge folk of scene.py on flat ground, seen by the real camera.
   python scenes/s17/cpu2.py out.jpg cols t,t,t...  |  a:b for all poses from a to b  |  box=x0,y0,x1,y1 (own units) instead of the camera"""
import sys,os; sys.path.insert(0,os.getcwd()); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode=True
import scene as X, look_fool as LF, numpy as np, cv2, math
def comp(im,path,m):
    try: LF.comp(im,path,m)
    except cv2.error: pass          # smaller than a pixel
from PIL import Image,ImageDraw
from poses import *
from kit import tear as TR
cv2.setNumThreads(4)
class S0: tex=staticmethod(lambda *a:type('T',(),{'size':(1,1)})())
F=X.Fool(S0()); X._F=F; F.crown=type('T',(),{'size':Image.open(X.A+'crown_line.png').size})(); A=X.A
CON=TR.contour()[::16]*370+np.array([170.,-80.])
def warp(im,a,s,d):
    H,W=im.shape[:2]
    for i in range(s.shape[0]-1):
        dd=np.array([d[i,0],d[i,-1],d[i+1,-1],d[i+1,0]],np.float32); ss=np.array([s[i,0],s[i,-1],s[i+1,-1],s[i+1,0]],np.float32); m,_=cv2.findHomography(ss,dd)
        if m is None: continue
        b=cv2.warpPerspective(a,m,(W,H)); k=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(k,np.round(dd*16).astype(np.int32),1,cv2.LINE_8,4); b=b*k[...,None]; al=b[...,3:]/255; im[:]=im*(1-al)+b[...,:3]
def crest(im,kind,M,c,lag,head,cflip,view):
    import fig17; G,U=crest_grid(c,lag,0.,1. if head=='hood' else fig17.SLIDE if view=='turn' else .5); a=np.asarray(Image.open(f'{A}crest_{kind}.png').convert('RGBA')).astype(np.float32); a[...,:3]*=a[...,3:]/255
    if cflip: G=G.copy(); G[...,0]=2*1160-G[...,0]
    q=(G-np.array([1182,636.]))@M[:2,:2].T+M[:2,2]; warp(im,a,U-F.org,q)
PUP={}
def pup(n):
    if n not in PUP: PUP[n]=X.Puppet(S0(),n)
    return PUP[n]
def puppet(im,T,P,M,face,swap=None,hide=()):
    for k in sorted(P.parts,key=lambda k:P.parts[k].get('z',0)):
        if k in hide: continue
        g=P.parts[k]; f=g.get('faces',{}); comp(im,os.path.join(P.dir,f.get((swap or {}).get(k,face),g['img']) if f else g['img']),T@M[k])
def frame(p,W,box=None):
    cx,cy,zm=X.camera(p) if box is None else ((box[0]+box[2])/2,(box[1]+box[3])/2,1920/(box[2]-box[0])); z=zm*W/1920; H=W*9//16 if box is None else int((box[3]-box[1])*z); x0,y0=cx-W/2/z,cy-H/2/z
    im=np.tile(np.array((214,188,140),np.float32),(H,W,1)); T=np.array([[z,0,-x0*z],[0,z,-y0*z],[0,0,1.]]); cv2.line(im,(0,int((212-y0)*z)),(W,int((212-y0)*z)),(170,130,90),1); fx=int((-960+170-x0)*z); cv2.line(im,(fx,0),(fx,H),(120,80,40),4)
    hole=np.zeros((H,W),np.uint8); cv2.fillPoly(hole,[np.round(((CON-[x0,y0])*z)*16).astype(np.int32)],255,cv2.LINE_AA,4); hl=hole[...,None]/255.; dark=np.tile(np.array((26,22,50),np.float32),(H,W,1))
    if p>=X.HEADS:
        duck=X.go(p,[(0,0.),(X.DUCK,64.,2),(X.UP,0.,5)])
        for i,(n,f,h,x,y,fl,face,q,no) in enumerate(X.FOLK):
            t0=X.HEADS if n=='rabbit' else X.REST+.125*(i%2); k=min(1,max(0,(p-t0+.125)/.625)); 
            if k<=0: continue
            a=math.radians(f); d=150*(1-k)+duck; P=pup(X.CC_+n); puppet(dark,T,P,P.solve(x+170-d*math.sin(a)*.8,y-160+d*max(.6,math.cos(a)),h,q,flip=fl,jitter=0,seed=1,t=p),face,hide=no)
    im=im*(1-hl)+dark*hl; 
    o=X.fool(p,p); m=X.marotte(p); v=o['view']; kind='col' if X.tau(p)>.5 and v=='emb' else 'line'; P=F.p[v,kind]; M=F.M=F.solve(v,o['pose'],p,flip=o['flip']); hid=set(NOSL)|(ARMS-set(o['arms']) if o['arms'] else set())
    if v=='turn': hid.add('cape')
    if v=='back': hid|=set(FRONTHEAD+(() if o['up'] else ('cape',)) if o['head']=='hood' else BACKHEAD)|set(NOBR)|{'tasS3'}|{'armR' if o['up'] else 'armUp'}
    its=sorted([(o['zo'].get(n,q.get('z',0)) if n not in('crest','armL') else (17 if v=='back' and o['head']=='hood' else 11.9) if n=='crest' else q.get('z',0),n) for n,q in P.parts.items() if n not in hid]); lap=m and m[6]=='lap'
    if v=='turn': its=sorted(its+[(11.95,'dome')])
    if o['held'] or o['crown']: its=sorted(its+[(o['zo'].get('crown',16.5),'CROWN')])
    if lap: its=[i for i in its if not 9.15<=i[0]<=9.7]+[(0,'MAR')]+[i for i in its if 9.15<=i[0]<=9.7]
    elif m: its=its+[(0,'MAR')]
    for _,n in its:
        if n=='MAR': Q=pup(A+'marotte'); puppet(im,T,Q,Q.solve(m[0],m[1],1156*X.KM,m[4],rot=m[2],squash=m[3],jitter=0,flip=True,seed=1,t=p),m[5]); continue
        if n=='dome': comp(im,A+'others/dome.png',T@M['head']@np.array([[3.,0,-3.*F.dorg[0]],[0,3.,-3.*F.dorg[1]],[0,0,1.]])); continue
        if n=='CROWN': comp(im,A+'crown_line.png',T@(X.crownworn(M) if not o['held'] else X.crownin(F.palm(M,v,'handL'),F.tilt,not F.out))); continue
        if n=='crest' and v=='turn' and o['c']<.05: continue
        if n=='crest': crest(im,kind,T@M[n],o['c'],o['lag'],o['head'],o['cflip'],v); continue
        q=P.parts[n]; f=q.get('faces',{}); i=f.get(o['swap'].get(n),q['img']) if f else q['img']; comp(im,os.path.join(P.dir,i),T@M[n])
    if X.curl(p):
        Yg,Xg=np.mgrid[0:H,0:W].astype(np.float32); D=np.stack([Xg/z+x0,Yg/z+y0],-1).astype(np.float64); Q=D.copy()
        for _ in range(12): Q=Q-.8*(X.bend(Q,X.curl(p))-D)
        im=cv2.remap(im.astype(np.float32),((Q[...,0]-x0)*z).astype(np.float32),((Q[...,1]-y0)*z).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    class SS:
        class F: crown=globals()['F'].crown
        def sprite_m(s,img,Q,**k): comp(im,A+'crown_line.png',T@Q)
    if X.LET<=p<X.LET+2: X.falling(SS(),p)
    if p>=X.PAWS:
        lay=np.zeros((H,W,3),np.float32)-1; tmp=im.copy()
        for i,(img,deg,an,h,f,tilt,fl) in enumerate(X.LIMBS):
            t0=X.PAWS+.125*(i%2) if 'rabbit' in img else X.REST-.25+.125*(i%2)
            if p<t0: continue
            x,y=X.rim_(f,.004-.05*X.go(p,[(0,0.),(X.DUCK,1.,2),(X.UP,0.,5)])); oo=math.degrees(math.atan2(y-80,x)); w_,h_=Image.open(img).size; k=h/h_; a=math.radians(oo-deg+tilt); R=np.array([[k*math.cos(a),-k*math.sin(a),x+170],[k*math.sin(a),k*math.cos(a),y-160],[0,0,1.]])@np.array([[1,0,-an[0]*w_],[0,1,-an[1]*h_],[0,0,1.]]); comp(tmp,img,T@R)
        im=im*hl+tmp*(1-hl)
    if p>=X.DAISY:
        q=X.DPATH[min(len(X.DPATH)-1,round((p-X.DAISY)*8))]; cv2.circle(im,(int((q[0]-x0)*z),int((q[1]-y0)*z)),int(26*z*q[2]),(250,250,245),-1,cv2.LINE_AA)
    pi=Image.fromarray(im.clip(0,255).astype(np.uint8)); ImageDraw.Draw(pi).text((6,4),f'{p:.3f}',fill=(120,0,0)); return pi
if __name__=='__main__':
    out,c=sys.argv[1],int(sys.argv[2]); ts=[]; box=None
    for a in sys.argv[3].split(','):
        if ':' in a: u,w=map(float,a.split(':')); ts+=list(np.arange(u,w+1e-6,.125))
        else: ts.append(float(a))
    for a in sys.argv[4:]:
        if a[:4]=='box=': box=tuple(float(v) for v in a[4:].split(','))
    W=2400//c; fr=[frame(t,W,box) for t in ts]; H=fr[0].height; S=Image.new('RGB',(c*W,((len(ts)+c-1)//c)*H))
    for i,f in enumerate(fr): S.paste(f,((i%c)*W,(i//c)*H))
    S.save(out,quality=90)
