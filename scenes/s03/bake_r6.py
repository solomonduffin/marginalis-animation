"""round 6: a body that holds together. New parts for the Fool of this scene, all made of his own painted cloth (assets/cut/fool/motley, read only):
p_torso (the armhole closed, a round back), p_armN (near upper sleeve), p_foreN (near forearm, cuff and wrist), p_fist, p_hoseL/R (leg without shoe), p_shoe (his own shoe set flat on its sole).
python scenes/s03/bake_r6.py  -> assets/cut/s03/p_*.png   (check picture: argument 1)"""
import sys,numpy as np,cv2; cv2.setNumThreads(4)
from scipy.interpolate import splprep,splev,RBFInterpolator
D='assets/cut/fool/motley/'; O='assets/cut/s03/'
rd=lambda n:cv2.imread(D+n+'.png',-1).astype(np.float32)/255
INK=np.array([.085,.105,.150],np.float32); RIM=np.array([.60,.73,.80],np.float32); q=np.random.default_rng(6)      # BGR
def wr(n,c,a): cv2.imwrite(O+n+'.png',(np.dstack([c.clip(0,1),a.clip(0,1)])*255+.5).astype(np.uint8)); print(n,c.shape)
def spl(P,n=700):
    P=np.array(P+[P[0]],float); t,_=splprep(P.T,s=0,per=True); return np.array(splev(np.linspace(0,1,n),t)).T
def fill(sh,C,grow=0):
    K=4; m=np.zeros((sh[0]*K,sh[1]*K),np.uint8); cv2.fillPoly(m,[np.round(C*K).astype(np.int32)],255); m=cv2.resize(m,(sh[1],sh[0]),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    if grow: m=cv2.GaussianBlur(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*grow+1,)*2)),(0,0),1.0)
    return m
def stroke(c,P,w,k=.92,col=INK,wob=.35):
    """a pen line: swells and thins, never quite even"""
    P=np.asarray(P,float); n=len(P); r=cv2.GaussianBlur(q.normal(size=(1,n)).astype(np.float32),(0,0),12)[0]; r/=r.std()+1e-6; K=4; h,wd=c.shape[:2]; m=np.zeros((h*K,wd*K),np.uint8); w=np.broadcast_to(w,(n,))*(1+wob*r.clip(-1.6,1.6))
    for i in range(n-1): cv2.line(m,tuple(np.round(P[i]*K).astype(int)),tuple(np.round(P[i+1]*K).astype(int)),255,max(1,int(w[i]*K)),cv2.LINE_AA)
    m=cv2.resize(m,(wd,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255; m*=k*(.86+.14*cv2.GaussianBlur(q.normal(size=(h,wd)).astype(np.float32),(0,0),1.2).clip(-1,1)); m=m[...,None].clip(0,1); return c*(1-m)+c*col*1.3*m*.35+col*m*.65
def line(a,b,bend=0,n=40):
    a,b=np.array(a,float),np.array(b,float); t=np.linspace(0,1,n)[:,None]; d=b-a; return a+d*t+np.array([-d[1],d[0]])*bend*4*t*(1-t)
def taper(n,w): t=np.linspace(0,1,n); return w*(.25+.95*np.sin(np.pi*t.clip(.02,.98))**.7)
def finish(n,c,C,rim=8,w=6.5):
    c=stroke(c,C,w,.95); m0=fill(c.shape,C,2); m1=fill(c.shape,C,rim); c=c*m0[...,None]+RIM*(1-m0[...,None])*(1+.05*cv2.GaussianBlur(q.normal(size=c.shape[:2]).astype(np.float32),(0,0),1.5))[...,None]; wr(n,c,m1); return c
def torso():
    a=rd('torso'); H,W=a.shape[:2]; PX=30; c=np.zeros((H,W+PX,3),np.float32); al=np.zeros((H,W+PX),np.float32); c[:,:W]=a[...,:3]; al[:,:W]=a[...,3]
    Y,X=np.mgrid[0:H,0:W+PX].astype(np.float32)
    # the hole for the sleeve is filled with cloth from the middle of the back, turned over
    src=cv2.remap(c,(2*468-X).clip(180,468),(Y*.86+46+10*np.sin(X/31)).clip(60,560),cv2.INTER_LINEAR); good=cv2.erode((al>.98).astype(np.uint8),np.ones((3,3)),iterations=9).astype(np.float32); lim=np.interp(Y[:,0],[0,40,110,150,210,300,380,440,520,658],[470,500,505,470,455,450,455,470,440,380])[:,None]; k=np.clip((X-lim)/26,0,1); 
    k=k*np.clip((470-Y)/50,0,1); c=c*(1-k[...,None])+src*k[...,None]; k=(1-good)*np.clip((X-330)/20,0,1); k=cv2.GaussianBlur(k,(0,0),3); c=c*(1-k[...,None])+src*k[...,None]
    C=spl([(212,72),(238,28),(330,14),(430,12),(505,22),(560,62),(588,130),(594,215),(584,300),(566,385),(530,462),(470,540),(400,606),(320,640),(230,644),(150,622),(92,588),(48,520),(22,430),(16,330),(34,220),(66,128),(120,84)])
    sh=np.clip((X-430)/170,0,1)**1.4*np.clip((Y-60)/160,0,1); c=c*(1-.30*sh[...,None])
    for i in range(30):      # round shading by hatching, as the rest of him is shaded
        y=150+i*14.5+q.normal()*2; e=np.interp(y,[130,215,300,385,462,540,606],[588,594,584,566,530,470,400])-9; L=60+34*np.sin(i*.33)**2+q.normal()*9; c=stroke(c,line((e,y),(e-L,y+L*.20+8),.05),taper(40,2.7),.62)
    for a0,b0,bd,w in(((486,120),(404,330),-.10,4),((520,300),(430,470),-.08,4),((468,250),(414,390),-.07,3),((330,560),(420,440),.10,3.4)): c=stroke(c,line(a0,b0,bd),taper(40,w),.7)
    finish('p_torso',c,C)
def cloth(h,w):
    """a sheet of his ochre cloth: the fore-sleeve and the skirt, laid edge to edge"""
    a=rd('hips')[75:300,235:470]; a=a[...,:3]; b=rd('foreR_open')[60:350,186:268][...,:3]; m=np.array([.40,.62,.84],np.float32); t=rd('armR')[90:290,70:165][...,:3]; t=np.hstack([t,t[:,::-1]]); t=np.vstack([t,t[::-1]]); t=np.tile(t,(h//t.shape[0]+1,w//t.shape[1]+1,1))[:h,:w]; lo=cv2.GaussianBlur(t,(0,0),24); return t/lo*lo.mean((0,1))
def arm():
    H,W=560,300; px,py=150,95; L=350; c=cloth(H,W); Y,X=np.mgrid[0:H,0:W].astype(np.float32); a=rd('armR'); an=np.degrees(np.arctan2(107,302)); s=1.06; M=cv2.getRotationMatrix2D((82,71),-0,1); r=np.radians(an); co,si=np.cos(r)*s,np.sin(r)*s
    A=np.array([[co,-si,px-(co*82-si*71)],[si,co,py-(si*82+co*71)]],np.float32); b=cv2.warpAffine(a,A,(W,H),flags=cv2.INTER_CUBIC); g=(b[...,3]>.98)&(b[...,2]-b[...,0]>.16)&(b[...,1]-b[...,0]>.05)&(b[...,2]-b[...,1]<.38); g=cv2.morphologyEx(g.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((23,23))); g=cv2.erode(g,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))); 
    pin=np.hypot(X-px,Y-py)<38; g[pin]=0; g=cv2.GaussianBlur(g.astype(np.float32),(0,0),5); c=c*(1-g[...,None])+b[...,:3]*g[...,None]
    C=spl([(150,14),(205,28),(236,80),(243,160),(240,240),(230,330),(222,420),(204,478),(150,502),(98,480),(74,425),(64,335),(56,240),(56,160),(66,80),(96,28)]); u=np.clip((X-150)/95,-1,1); c=c*(1.05-.34*np.clip(u*.9+.1,0,1)**1.6-.10*np.clip(-u-.4,0,1))[...,None]
    for i in range(24): y=70+i*16.5+q.normal()*2; e=np.interp(y,[28,80,160,240,330,420,478],[205,236,243,240,230,222,204])-6; l=30+16*np.sin(i*.5)**2+q.normal()*4; c=stroke(c,line((e,y),(e-l,y+9),.06),taper(40,2.4),.6)
    for a0,b0,bd,w in(((92,330),(214,410),.10,4.2),((70,372),(190,446),.12,3.6),((112,300),(218,352),.08,3)): c=stroke(c,line(a0,b0,bd),taper(40,w),.72)
    finish('p_armN',c,C,7,6)
def fore():
    a=rd('foreR_open'); H,W=520,a.shape[1]; c=a[:H,:,:3].copy(); al=a[:H,:,3].copy(); Y,X=np.mgrid[0:H,0:W].astype(np.float32); cl=cloth(H,W); m=((Y<358)&(al>.5)).astype(np.float32); m=cv2.erode(m,np.ones((3,3)),iterations=13); m=cv2.GaussianBlur(m,(0,0),3)[...,None]*.85; c=c*(1-m)+cl*m      # the marks that were a mirror image go
    u=np.clip((X-224)/70,-1,1); k=(Y<362); c=np.where(k[...,None],c*(1.04-.28*np.clip(u,0,1)**1.5)[...,None],c)
    for a0,b0,bd,w in(((166,96),(262,150),.12,4),((172,150),(250,186),.10,3),((262,300),(214,340),-.1,2.6),((240,196),(262,310),-.05,2.6)): c=stroke(c,line(a0,b0,bd),taper(40,w),.7)
    for i in range(15): y=80+i*18; e=np.interp(y,[60,360],[290,262]); c=stroke(c,line((e,y),(e-26-q.normal()*3,y+7),.05),taper(40,2.2),.55)
    cut=np.clip((470-Y)/3,0,1)*np.where(Y>392,np.clip((38-np.abs(X-236))/2,0,1),1); al*=cut; wr('p_foreN',c,al)
def fist():
    a=rd('handR'); H,W=a.shape[:2]; K=1.0; c=a[...,:3].copy(); Y,X=np.mgrid[0:H,0:W].astype(np.float32); g=(a[...,3]>.9)&~((c[...,2]-c[...,1]>.30)); sk=np.array([.60,.72,.90],np.float32); d=((np.abs(X-82)/70)**3+(np.abs(Y-104)/90)**3)**(1/3); k=np.clip((d-.86)/.10,0,1)[...,None]; c=c*(1-k)+(c*.35+sk*.65)*k; r=(c[...,2]-c[...,1]>.33); r=cv2.GaussianBlur(cv2.dilate(r.astype(np.uint8),np.ones((5,5))).astype(np.float32),(0,0),2)[...,None]; c=c*(1-r)+sk*.96*r
    t=np.linspace(0,2*np.pi,500); cs,sn=np.cos(t),np.sin(t); C=np.stack([82+66*np.sign(cs)*np.abs(cs)**.72,104+84*np.sign(sn)*np.abs(sn)**.72],1); finish('p_fist',c,C,6,5)
SRC=[(95,790),(212,790),(96,850),(206,850),(86,905),(228,905),(66,1000),(240,1000),(18,1092),(60,1205),(100,1190),(140,1162),(200,1135),(232,1070),(130,930),(128,1000),(104,1085),(170,1080)]
DST=[(95,790),(212,790),(96,850),(206,850),(78,905),(226,905),(22,972),(232,985),(-88,1032),(-176,1092),(-90,1112),(20,1114),(196,1112),(240,1050),(116,928),(82,980),(10,1044),(112,1052)]
def legs():
    a=rd('shinL'); H,W=a.shape[:2]; c=a[...,:3]; blue=((c[...,0]-c[...,2]>.10)&(a[...,3]>.9)).astype(np.uint8); blue[880:]=0; Y,X=np.mgrid[0:H,0:W].astype(np.float32)
    blue=cv2.morphologyEx(blue,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41))); n,l,st,_=cv2.connectedComponentsWithStats(blue); blue=(l==1+np.argmax(st[1:,4])).astype(np.uint8); hose=cv2.dilate(blue,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13))); hs=cv2.GaussianBlur(hose.astype(np.float32),(0,0),1.2)
    up=np.clip((770-Y)/40,0,1)      # above the shoe the leg keeps its own pale edge
    for s in 'LR':
        b=rd('shin'+s); wr('p_hose'+s,b[...,:3],b[...,3]*np.maximum(hs,up*(Y<790)))
    # the shoe: the drawing bent until the sole lies flat, the leg taken out of its collar
    c=c.copy(); w=np.array([.66,.80,.90],np.float32); k=cv2.GaussianBlur(cv2.dilate(hose,np.ones((5,5))).astype(np.float32),(0,0),2)[...,None]; c=c*(1-k)+w*.80*k; al=a[...,3]*np.clip((Y-742)/8,0,1)
    f=RBFInterpolator(np.array(DST,float),np.array(SRC,float),kernel='thin_plate_spline',smoothing=2); OX=230; hh,ww=440,W+OX+20; YY,XX=np.mgrid[0:hh,0:ww].astype(np.float32); g=f(np.stack([XX.ravel()-OX,YY.ravel()+740],1)).astype(np.float32).reshape(hh,ww,2)
    out=cv2.remap(c,g[...,0],g[...,1],cv2.INTER_CUBIC); oa=cv2.remap(al,g[...,0],g[...,1],cv2.INTER_LINEAR,borderValue=0); lum=out@np.array([.11,.59,.3],np.float32); 
    sole=[(-150,1100),(-90,1110),(20,1113),(120,1112),(210,1106)]; P=np.array(sole,float)+[OX,-740]; t=np.linspace(0,4,90); P=np.stack([np.interp(t,range(5),P[:,0]),np.interp(t,range(5),P[:,1])-7],1); out=stroke(out,P,taper(90,10),.9); wr('p_shoe',out,oa)
def unghost(c,a,boxes):
    """writing from the back of the card shines through the ochre cloth like grey letters: its slow shadow is taken out, the grain of the paint stays"""
    H,W=a.shape
    for x0,y0,x1,y1 in boxes:
        m=np.zeros((H,W),np.float32); cv2.ellipse(m,((x0+x1)//2,(y0+y1)//2),((x1-x0)//2,(y1-y0)//2),0,0,360,1.,-1); m=cv2.GaussianBlur(m,(0,0),5)
        med=np.median(c[(m>.5)&(a>.9)],0); lo=np.dstack([cv2.GaussianBlur(c[...,i],(0,0),2.6) for i in range(3)]); w=np.dstack([cv2.GaussianBlur(c[...,i],(0,0),60) for i in range(3)]); w=w+med*1.02-np.median(w[(m>.5)],0); k=m[...,None]*np.clip((w-lo).max(2,keepdims=True)/.035+.6,0,1); c=c+(w-lo)*k*.96
    return c
def ghosts():
    a=cv2.imread(O+'p_torso.png',-1).astype(np.float32)/255; wr('p_torso',unghost(a[...,:3],a[...,3],[(66,180,166,325)]),a[...,3])
    a=rd('hips'); wr('p_hips',unghost(a[...,:3],a[...,3],[(272,70,378,258),(205,185,272,280)]),a[...,3])
def hand():
    """the shared open hand (foreL_open), the same drawing: its own pen lines darker, the pale paper between the fingertips cut away, so that it is a hand from afar too"""
    a=rd('foreL_open'); H,W=a.shape[:2]; c=a[...,:3].copy(); al=a[...,3].copy(); Y,X=np.mgrid[0:H,0:W].astype(np.float32); m=np.clip((Y-398)/6,0,1); L=c@np.array([.11,.59,.30],np.float32); am=cv2.GaussianBlur(al,(0,0),9)+1e-3; lo=np.maximum(cv2.GaussianBlur(np.nan_to_num(L)*al,(0,0),9)/am,.02); q1=cv2.GaussianBlur(np.nan_to_num(L),(0,0),1.7)/lo; q1=1-(1-q1)*1.35; k=np.clip((q1-.80)/.17,0,1)**1.3; k=.13+.87*k; k=1-(1-k)*m*np.clip((lo-.45)/.1,0,1); c=c*k[...,None]+np.array([.05,.03,.02],np.float32)*(1-k)[...,None]
    p=lambda x,y:(x/2.4+100,y/2.4+370); K=4; cut=np.zeros((H*K,W*K),np.uint8)      # notches between the fingers: outer point, inner point, half width outside
    for (ox,oy),(ix,iy),w in(((112,612),(142,500),17),((186,690),(192,520),15),((262,708),(256,530),15),((392,560),(334,420),26)):
        o,i=np.array(p(ox,oy)),np.array(p(ix,iy)); d=(i-o)/np.hypot(*(i-o)); n=np.array([-d[1],d[0]])*w/2.4; cv2.fillPoly(cut,[np.round(np.array([o-d*14-n*1.5,o+n*0-n,o*.35+i*.65-n*.42,i,o*.35+i*.65+n*.42,o+n,o-d*14+n*1.5])*K).astype(np.int32)],255,cv2.LINE_AA)
    cut=cv2.GaussianBlur(cv2.resize(cut,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255,(0,0),.7)
    er=cv2.erode(al,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); er=cv2.GaussianBlur(er,(0,0),.9); al=al*(1-m)+er*m; al=al*(1-cut*m)
    d=cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5); ink=np.clip((4.6-d)/1.6,0,1)*(al>.02)*np.clip((Y-408)/6,0,1)*.80; c=c*(1-ink[...,None])+np.array([.07,.05,.05],np.float32)*ink[...,None]; wr('p_foreF',c,al)
if __name__=='__main__':
    if sys.argv[1:2]==['ghosts']: ghosts(); sys.exit()
    if sys.argv[1:2]==['hand']: hand(); sys.exit()
    torso(); arm(); fore(); fist(); legs(); ghosts(); hand()
    if len(sys.argv)>1:
        R=[]
        for n in('p_torso','p_armN','p_foreN','p_fist','p_shoe','p_hoseL','p_hoseR'):
            a=cv2.imread(O+n+'.png',-1).astype(np.float32); al=a[...,3:]/255; b=a[...,:3]*al+np.array([90,130,90],np.float32)*(1-al); k=640/b.shape[0]; R.append(cv2.resize(b,None,fx=k,fy=k,interpolation=cv2.INTER_AREA).clip(0,255).astype(np.uint8))
        cv2.imwrite(sys.argv[1],np.hstack(R))
