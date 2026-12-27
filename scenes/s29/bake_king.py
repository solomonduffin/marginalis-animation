"""s29: his sleeves, his hands and the Compass, drawn again for the near picture. python scenes/s29/bake_king.py
 sleeves  assets/cut/s29/king/: slU (upper arm), slF0 (forearm, arm nearly straight), slF1 (forearm, arm bent: a pointed elbow, folds that gather in the crook). Grain of the red gown of s09, its own fur cuff. The end that lies on the other piece fades out, so there is no ball at the joint
 hands    back.png palm.png: the hands of kit/chaosfool without the pale rim, line of uneven weight, grain, warm shadow side in strokes
 Compass  legA_XX.png: the leg with its golden arc cut off just behind the other leg, for the opening XX degrees (else the arc runs across his chest). Half size"""
import cv2,json,math,os,numpy as np,skia
cv2.setNumThreads(4); O='assets/cut/s29/king/'; os.makedirs(O,exist_ok=True); K9='assets/cut/s09/king/'; MO='assets/cut/fool/motley/'; Q=3
rd=lambda f:cv2.cvtColor(cv2.imread(f,-1),cv2.COLOR_BGRA2RGBA).astype(np.float32)
def wr(f,a): cv2.imwrite(f,cv2.cvtColor(np.clip(a,0,255).astype(np.uint8),cv2.COLOR_RGBA2BGRA)); print(f,a.shape)
G=lambda q,z:cv2.GaussianBlur(q,(0,0),z); ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1)); rs=np.random.RandomState(3)
def grain(f,box,h,w,z=9):
    a=rd(f)[box[1]:box[3],box[0]:box[2],:3].mean(2); g=a/np.maximum(G(a,z),1); g=np.concatenate([g,g[::-1]],0); g=np.concatenate([g,g[:,::-1]],1); g=np.tile(g,(h//g.shape[0]+1,w//g.shape[1]+1)); return g[:h,:w,None]
def paint(w,h,fn):
    sf=skia.Surface(w*Q,h*Q); c=sf.getCanvas(); c.clear(0); c.scale(Q,Q); fn(c); im=np.array(sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).astype(np.float32); return cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA)
P=lambda c,al=255:skia.Paint(AntiAlias=True,Color=skia.Color(*c,al))
def path(pts):
    q=skia.Path(); q.moveTo(*pts[0])
    for i in range(1,len(pts)): q.lineTo(*pts[i])
    q.close(); return q
def spline(pts,n=14):
    """closed smooth line through points; a point (x,y,1) is a corner"""
    N=len(pts); out=[]
    for i in range(N):
        p0,p1,p2,p3=[np.array(pts[(i+k)%N][:2],float) for k in(-1,0,1,2)]; m1=(p2-p0)*.5*(0 if len(pts[i])>2 else 1); m2=(p3-p1)*.5*(0 if len(pts[(i+1)%N])>2 else 1)
        for u in np.linspace(0,1,n,endpoint=False): out.append((2*u**3-3*u*u+1)*p1+(u**3-2*u*u+u)*m1+(-2*u**3+3*u*u)*p2+(u**3-u*u)*m2)
    return out
def stroke(c,a,b,d,w,col,al=255,p=.5,off=(0,0)):
    """a brush stroke a -> d by way of b, thickest at p"""
    a,b,d=[np.array(v,float)+off for v in(a,b,d)]; L,R=[],[]
    for u in np.linspace(0,1,22): x=(1-u)**2*a+2*u*(1-u)*b+u*u*d; t=2*(1-u)*(b-a)+2*u*(d-b); n=np.array([-t[1],t[0]])/max(np.hypot(*t),1e-6); e=w*.5*(math.sin(math.pi*min(1,u/(2*p) if u<p else .5+(u-p)/(2*(1-p))))**.8)*(1+.25*math.sin(u*17+a[0])); L.append(x+n*e); R.append(x-n*e)
    c.drawPath(path(L+R[::-1]),P(col,al))
DK,MD,LT,HI=(72,8,20),(118,12,24),(206,40,34),(238,104,70)
def fold(c,a,b,d,w=10,side=1):
    """one fold: a dark valley, beside it the lit ridge, a pen line in the depth"""
    n=np.array([-(d[1]-a[1]),d[0]-a[0]],float); n=n/np.hypot(*n)*side; stroke(c,a,b,d,w*2.0,MD,150,.45,n*w*.45); stroke(c,a,b,d,w*1.0,DK,235,.4); stroke(c,a,b,d,w*.9,LT,220,.5,-n*w*1.0); stroke(c,a,b,d,w*.26,HI,150,.55,-n*w*1.15); stroke(c,a,b,d,w*.26,(38,6,14),255,.35,n*w*.1)
def cloth(w,h,shape,folds,hatch):
    M=paint(w,h,lambda c:c.drawPath(path(spline(shape)),P((255,255,255))))[...,3]/255
    D=cv2.distanceTransform((M>.5).astype(np.uint8),cv2.DIST_L2,5); x=np.arange(w,dtype=np.float32)[None]/w
    base=np.zeros((h,w,3),np.float32)+np.array((166,20,28),np.float32); st=.5+.5*np.sin(np.arange(w,dtype=np.float32)[None]*.085+3*np.sin(np.arange(h,dtype=np.float32)[:,None]*.008)); base*=(.86+.24*ss(.35,.75,st))[...,None]      # the stripes of the gown
    base*=(.60+.40*ss(0,34,D))[...,None]; base*=(1.10-.38*ss(.45,1.,np.broadcast_to(x,(h,w))))[...,None]
    def fn(c):
        [fold(c,*f) for f in folds]
        for (a,b,k,l) in hatch:
            for i in range(k): u=(i+.5)/k; p=np.array(a,float)*(1-u)+np.array(b,float)*u+rs.uniform(-2,2,2); v=np.array(l,float)*(.7+.6*rs.rand()); stroke(c,p,p+v*.5+[2,-2],p+v,3.2,DK,190)
    im=paint(w,h,fn); A=im[...,3:]/255; rgb=im[...,:3]/np.maximum(A,1e-3); base=base*(1-A)+np.minimum(rgb,255)*A; base*=np.clip(grain(K9+'gown.png',(330,950,900,1500),h,w),.72,1.35)
    return base,M
# ---- upper arm: 270 x 550, shoulder (135,130), elbow (135,430)
c,M=cloth(270,550,[(28,120),(20,250),(10,380),(30,486),(135,520),(240,486),(262,380),(250,250),(240,120),(200,30),(135,8),(70,30)],
 [((70,70),(38,200),(60,392),13,1),((150,40),(120,190),(150,330),11,1),((214,84),(238,230),(206,410),14,-1),((40,452),(120,380),(236,340),12,1),((28,392),(110,356),(200,270),9,1),((60,492),(150,440),(244,420),10,1)],
 [((232,170),(244,330),14,(-26,12)),((226,350),(214,470),9,(-30,14))])
y=np.arange(550,dtype=np.float32)[:,None]; M=M*ss(6,96,y)*(1-ss(470,520,y)); wr(O+'slU.png',np.dstack([c,M*255]))
# ---- forearm: 480 x 500, elbow (240,140). a>0: the hand end turns to the left, the elbow points to the upper right
old=rd(K9+'slF.png'); cuff=np.zeros((500,480,4),np.float32); cuff[28:488,40:440]=old; yy,xx=np.mgrid[0:500,0:480].astype(np.float32); red=(cuff[...,0]-cuff[...,1]); cm=G(((red<62)&(yy>288)&(cuff[...,3]>30)).astype(np.float32),1.2); n,lab,stt,_=cv2.connectedComponentsWithStats((cm>.45).astype(np.uint8)); big=1+np.argmax(stt[1:,4]); cm=cm*(cv2.dilate((lab==big).astype(np.uint8),np.ones((3,3)))>0); fill=cv2.morphologyEx((cm>.5).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((41,41))); cm=np.maximum(cm,G(fill.astype(np.float32),1.)*ss(300,350,yy))*(cuff[...,3]/255)
def fore(shape,folds,hatch,fade):
    c,M=cloth(480,500,shape,folds,hatch); M=np.maximum(M*fade,cm); sh=np.clip(1.10-.42*ss(.5,.92,xx/480)-.30*ss(.32,.12,xx/480),.4,1.2); f=cuff[...,:3]*np.array((1.02,.97,.88))*sh[...,None]; f*=(1-.45*ss(26,0,cv2.distanceTransform((cm>.5).astype(np.uint8),cv2.DIST_L2,5))*(yy<400))[...,None]
    im=paint(480,500,lambda q:[stroke(q,(100+i*15+rs.uniform(-4,4),350+rs.uniform(0,60)),(100+i*15,380),(96+i*15+rs.uniform(-6,6),400+rs.uniform(0,40)),3.,(92,66,48),150) for i in range(20)]); A=im[...,3:]/255; f=f*(1-A)+np.minimum(im[...,:3]/np.maximum(A,1e-3),255)*A
    return np.dstack([c*(1-cm[...,None])+f*cm[...,None],np.clip(M,0,1)*255])
low=[(410,330),(398,372),(300,356),(240,350),(180,356),(86,372),(76,330)]
wr(O+'slF1.png',fore([(128,150),(136,60),(240,14),(384,16,1),(376,110),(388,210)]+low+[(106,230)],
 [((134,158),(240,150),(372,30),15,1),((136,166),(250,190),(376,120),13,1),((140,176),(230,240),(372,214),12,1),((142,190),(190,280),(300,330),12,1),((128,208),(130,270),(170,338),10,1),((330,232),(368,280),(372,344),11,-1),((150,140),(210,84),(330,22),8,1)],
 [((372,60),(382,190),12,(-34,8)),((384,220),(394,330),10,(-32,10))],ss(-150,-62,(xx-240)*.707+(yy-140)*.707)))
wr(O+'slF0.png',fore([(120,150),(140,60),(240,24),(340,60),(362,150),(384,240)]+low+[(96,240)],
 [((140,70),(120,180),(128,320),12,1),((240,60),(212,190),(230,338),12,1),((336,90),(352,200),(334,330),13,-1),((128,170),(220,150),(330,96),10,1),((126,196),(230,200),(346,150),9,1)],
 [((354,150),(380,320),15,(-32,10))],ss(28,108,yy)))
d=json.load(open(K9+'rig.json'))
for k,p in d['parts'].items():
    if not p['img'].startswith('..'): p['img']='../../s09/king/'+p['img']
for k in'LR': d['parts']['slU'+k].update(img='slU.png'); d['parts']['slF'+k].update(img='slF1.png',pivot=[240.,140.],faces=dict(bent='slF1.png',straight='slF0.png'))
json.dump(d,open(O+'rig.json','w'))
# ---- hands
for f in('back','palm'):
    a=rd(f'assets/cut/chaosfool/{f}.png'); h,w=a.shape[:2]; L=a[...,:3].mean(2); al=a[...,3]>128; dk=((L<118)&al).astype(np.uint8); dk=cv2.morphologyEx(dk,cv2.MORPH_CLOSE,np.ones((9,9))); cs,_=cv2.findContours(dk,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); m=np.zeros((h,w),np.uint8); cv2.drawContours(m,[max(cs,key=cv2.contourArea)],-1,1,-1)
    D=cv2.distanceTransform(m,cv2.DIST_L2,5); nz=G(rs.normal(0,1,(h,w)).astype(np.float32),16)*30; keep=ss(0,2.5,D-(4.5+np.clip(nz,-3.5,3.5)))          # the outer line loses half its weight, unevenly
    q=np.minimum(D,46)/46; hgt=np.sqrt(np.clip(1-(1-q)**2,0,1)); hgt=G(hgt.astype(np.float32),5); gx,gy=cv2.Sobel(hgt,cv2.CV_32F,1,0,ksize=5)*.6,cv2.Sobel(hgt,cv2.CV_32F,0,1,ksize=5)*.6; lam=(gx*.8+gy*.45); y_=np.arange(h,dtype=np.float32)[:,None]; sha=np.clip(-lam*1.0,0,1)+.55*ss(.70*h,.93*h,y_)      # shadow to the right, below, and at the wrist
    line=ss(130,92,L)[...,None]; skin=a[...,:3]*np.array((1.0,.95,.90)); skin*=np.clip(1+(G(rs.normal(0,1,(h,w)).astype(np.float32),1.6)*.32+G(rs.normal(0,1,(h,w)).astype(np.float32),5)*.7)[...,None]*np.array((.5,.8,1.)),.72,1.25); x_=np.arange(w,dtype=np.float32)[None]
    s1=ss(.16,.30,sha+nz*.012)[...,None]; skin=skin*(1-.42*s1)+skin*np.array((.78,.52,.42))*.42*s1; s2=ss(.42,.56,sha+nz*.012)[...,None]; skin=skin*(1-.5*s2)+skin*np.array((.66,.40,.36))*.5*s2; hat=np.abs(((x_+y_*.7)/11.+nz*.05)%1-.5)*2; k=ss(.0,.35,np.clip(sha*1.2-.1,0,.85)-hat)[...,None]*(sha>.12)[...,None]; skin=skin*(1-.55*k)+np.array((98,44,34))*.55*k; li=ss(.22,.5,np.clip(lam,0,1))[...,None]; skin=skin*(1-.35*li)+np.array((255,226,186))*.35*li
    rgb=skin*(1-line)+np.array((62,30,24))*line*1.; brk=ss(.4,1.6,np.abs(nz))[...,None]*.35; rgb=rgb*(1-line*brk)+skin*line*brk; wr(f'assets/cut/s29/{f}.png',np.dstack([rgb,keep*m*255]))
# ---- the Compass: arc cut behind the other leg
a=rd('assets/cut/fool/compass/legA.png'); h,w=a.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); dx,dy=xx-871,yy-52; tip=(16-871.,2575-52.); a0=math.degrees(math.atan2(tip[1],tip[0])); an=(a0-np.degrees(np.arctan2(dy,dx))+180)%360-180; r=np.hypot(dx,dy); far_=dx*(-tip[1])/2663+dy*tip[0]/2663; free=(r>340)&(np.abs(far_)>95)&(an>0)
for op in range(6,70,4): b=a.copy(); b[...,3]*=np.where(free,1-ss(op+5.4,op+5.8,an),1); b[...,:3]*=b[...,3:]/255; b=cv2.resize(b,(w//2,h//2),interpolation=cv2.INTER_AREA); b[...,:3]/=np.maximum(b[...,3:]/255,.01); wr(f'assets/cut/s29/legA_{op:02d}.png',b)
# ---- the turret the Compass sticks in: the tower without its top, and the two halves of the top
a=rd('assets/cut/s10/tower_front.png'); h,w=a.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); r=np.random.RandomState(8)
jag=lambda n,am:np.interp(np.arange(4096),np.linspace(0,4096,n),r.uniform(-am,am,n)).astype(np.float32)
jy=(478+jag(190,17)+jag(60,20))[xx.astype(int)]; jx=(200+jag(170,13)+jag(50,16))[yy.astype(int)]+(yy-400)*-.10; top=(yy<jy)&(xx<372)&(yy>250); 
def piece(m,f,box=None):
    b=a.copy(); m=m&(a[...,3]>60); e=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5); ed=(ss(7,2,e)*(np.abs(yy-jy)<16)+ss(7,2,e)*(np.abs(xx-jx)<16)*top); b[...,:3]=b[...,:3]*(1-np.clip(ed,0,1)[...,None])+np.array((48.,26.,20.))*np.clip(ed,0,1)[...,None]; b[...,3]*=G(m.astype(np.float32),.8); wr('assets/cut/s29/'+f,b if box is None else b[box[1]:box[3],box[0]:box[2]])
piece(~top,'tower_broken.png'); piece(top&(xx<jx),'chunkL.png',(100,300,380,520)); piece(top&(xx>=jx),'chunkR.png',(100,300,380,520))
