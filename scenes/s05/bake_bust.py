"""One bust for the two big shots of the Fool (11.1 to 15.7), 24 December, 05:35: his free arm is ONE drawing now.
Every pose is a whole arm painted in one go in the pixels of his jacket: sleeve set into the armhole, upper arm, elbow, fore-arm, folds, gold cuff, hand. Cloth = the worn blue of the jacket itself, lines = its pen.
The closed hand is the shared one that holds the Compass (handR_v4), the open hands are drawn over its skin. The bare tan half of the jacket gets folds, a hem and the shade of the arm; its smudge goes.
Writes assets/cut/s05/fool_big/a_*.png, torso.png and the parts a_* of its rig.   python scenes/s05/bake_bust.py"""
import os,sys,json,math,numpy as np,cv2; cv2.setNumThreads(4)
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0,R); os.chdir(R)
O='assets/cut/s05/fool_big/'; F='assets/cut/fool/motley/'
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1)); bl=lambda a,s:cv2.GaussianBlur(a,(0,0),s); A=lambda *c:np.array(c,np.float32)
def rd(f): a=cv2.imread(f,-1).astype(np.float32)/255; return a[...,2::-1].copy(),a[...,3].copy()
OX,OY,W,H=880,640,1560,1420          # the canvas: torso point (0,0) lies at (OX,OY)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X,Y=xx-OX,yy-OY
T,TA=rd(F+'torso.png'); CL=T[70:600,250:470]; CL=np.vstack([CL,CL[::-1]]); CL=np.hstack([CL,CL[:,::-1]])       # the worn blue of the jacket, tiled by reflection
FI,FA=rd(F+'handR_v4.png'); GO,_=rd(F+'foreL_open.png'); GO=GO[364:388,157:244]
_g=(GO[2:-2,3:-3]*255).clip(0,255).astype(np.uint8); _g=cv2.inpaint(_g,cv2.dilate((_g.max(-1)<168).astype(np.uint8),np.ones((3,3),np.uint8)),4,cv2.INPAINT_TELEA); GO=cv2.resize(_g,(GO.shape[1],GO.shape[0]),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255          # plain leaf: the zigzag of the cuff looked like the letters W A V
INK=A(.115,.105,.115); BR=A(.27,.205,.165); rs=np.random.RandomState(7); N=[(lambda n:n/n.std())(bl(rs.randn(H,W).astype(np.float32),s)) for s in(2.,7.,26.)]
v=lambda a,l:np.array([math.cos(math.radians(a)),math.sin(math.radians(a))])*l
def seg(p,q):
    d=np.array(q,float)-p; L=math.hypot(*d); d/=L; u=(X-p[0])*d[0]+(Y-p[1])*d[1]; w=-(X-p[0])*d[1]+(Y-p[1])*d[0]; return u,w,L,d
def tube(p,q,r0,r1,bulge=0.,pit=False):
    u,w,L,_=seg(p,q); k=np.clip(u/L,0,1); r=r0+(r1-r0)*k+bulge*np.sin(np.pi*k); e=np.hypot(np.where(u<0,np.where(w*(q[0]-p[0])>0,0,u) if pit else u,np.where(u>L,u-L,0)),w); return r-e+N[2]*1.3        # > 0 inside
def cloth(p,q,off):
    u,w,L,_=seg(p,q); h,ww=CL.shape[:2]; return cv2.remap(CL,np.mod(w+off,ww).astype(np.float32),np.mod(u*1.0+off*1.7+40,h).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def curve(p,n=60):
    p=[np.array(q,float) for q in p]; t=np.linspace(0,1,n)[:,None]; return (1-t)**2*p[0]+2*t*(1-t)*p[1]+t*t*p[2]
def pen(m,p,w,a=1.,tail=.25):
    """a quill stroke that swells and thins, into the mask m"""
    q=curve(p); n=len(q); x0,y0=np.maximum(np.floor(q.min(0)).astype(int)+(OX-24,OY-24),0); x1,y1=np.ceil(q.max(0)).astype(int)+(OX+24,OY+24); s=np.zeros_like(m[y0:y1,x0:x1],np.uint8,order='C').copy(); o_=(OX-x0,OY-y0)
    for i in range(n-1):
        t=i/(n-1); r=w*(tail+(1-tail)*math.sin(math.pi*min(1,t*.85+.1))**.8)*(1+.10*math.sin(i*.9+p[0][0])); cv2.line(s,tuple(int(round((z+o)*16)) for z,o in zip(q[i],o_)),tuple(int(round((z+o)*16)) for z,o in zip(q[i+1],o_)),255,max(1,int(round(r))),cv2.LINE_AA,4)
    m[y0:y1,x0:x1]=np.maximum(m[y0:y1,x0:x1],s.astype(np.float32)/255*a)
def dist(m): return cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5)
LIGHT=A(.62,-.78)       # he is drawn mirrored: the light comes from the upper left of the screen
def paint(c,sd,folds,wash=.30,line=4.4,keep=None):
    """shade one piece of cloth: sd = signed distance; the side away from the light goes darker in a wash with a brushed edge, and is hatched with the pen; then its folds and its contour"""
    sd=sd.astype(np.float32); m=ss(-.8,.8,sd); b=bl(m,9); gx,gy=cv2.Sobel(b,cv2.CV_32F,1,0,ksize=5),cv2.Sobel(b,cv2.CV_32F,0,1,ksize=5); g=np.hypot(gx,gy)+1e-6; far=ss(.1,.8,(gx*LIGHT[0]+gy*LIGHT[1])/g); near=ss(.2,.9,-(gx*LIGHT[0]+gy*LIGHT[1])/g)
    s=far*ss(40,14,sd+N[1]*4); c=c*(1-wash*s[...,None]*A(1.,.86,.66)); l=near*ss(30,16,sd+N[1]*3)*ss(6,11,sd); c=c+(A(.66,.70,.64)-c)*(.13*l*(1+.5*N[1]).clip(0,2))[...,None]
    hat=(np.sin((X*LIGHT[1]*-1+Y*LIGHT[0])*0+np.arctan2(gy,gx)*0+(-X*.25+Y*.97+N[2]*3)*2*np.pi/9.5)>.52)*far*ss(34+8,34-6,sd+N[2]*7)*ss(3,6,sd); hat=bl(hat.astype(np.float32),.8); hat=hat*np.clip(.75+.35*N[1],.2,1); c=c*(1-.42*hat[...,None])+BR*A(.8,1.,1.3)*.42*hat[...,None]
    fm=np.zeros((H,W),np.float32); sh=np.zeros((H,W),np.float32); hi=np.zeros((H,W),np.float32)
    for p,w in folds:
        pen(fm,p,w); q=[(x-3.5,y+4.5) for x,y in p]; pen(sh,q,w*4.2,1.); q=[(x+3.5,y-4.5) for x,y in p]; pen(hi,q,w*.9,.8)
    ins=ss(3,8,sd); c=c*(1-.26*(bl(sh,5.)*ins)[...,None]*A(1.,.9,.8)); c=c+(A(.66,.68,.60)-c)*(.20*bl(hi,2.4)*ins*np.clip(.8+.4*N[1],0,1.4))[...,None]
    k=np.maximum(fm*ss(0,3,sd),ss(line+1.4,line-1.2,sd+N[0]*.5)*(1. if keep is None else keep))*m; k=np.clip(bl(k,.9)*(.80+.14*N[0]+.13*N[1]),0,.92)[...,None]; return c*(1-k)+(BR+.025*N[0][...,None])*k,m
# ---- hands ----
SKP=cv2.resize(FI[70:330,40:300],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); SKP=np.vstack([SKP,SKP[::-1]]); SKP=np.hstack([SKP,SKP[:,::-1]])
PALM=[(-37,30),(-38,-8),(-44,-38),(-52,-68),(-55,-96),(-40,-112),(-14,-120),(14,-118),(38,-108),(50,-84),(52,-58),(44,-28),(37,-6),(37,30)]
OPEN=dict(f=[(-41,-92,-119,84,10,13.5,10),(-15,-106,-101,98,4,14.5,10.5),(13,-106,-84,102,-6,14.5,10.5),(37,-96,-66,90,-14,14.,10.5),(34,-42,-24,86,-34,17,11.5)],
     c=[([(-42,-80),(-10,-94),(28,-76)],3.4),([(-44,-50),(6,-74),(20,-26)],3.6),([(10,-6),(4,-34),(18,-54)],3.)],back=False)
FLAT=dict(f=[(-39,-94,-93,84,3,14.5,11.5),(-13,-106,-91,100,2,15,12),(14,-106,-89,96,0,15,12),(39,-96,-86,80,-2,14.5,11.5),(38,-42,-34,78,-26,17,12)],
     c=[([(-24,-24),(-24,-50),(-30,-78)],2.8),([(1,-20),(2,-50),(0,-82)],2.6),([(24,-24),(26,-46),(28,-72)],2.6)],back=True)
PALMG=[(-37,30),(-38,-8),(-43,-38),(-49,-66),(-52,-92),(-38,-106),(-14,-112),(14,-112),(40,-104),(54,-86),(56,-64),(50,-36),(38,-8),(37,30)]
GRIP=dict(palm=PALMG,f=[(-37,-88,-101,54,22,14.5,13),(-13,-100,-95,68,20,15.5,13.5),(13,-101,-88,74,18,15.5,13.5),(38,-92,-79,68,16,15.5,13.5),(38,-38,-22,96,-16,19,13.)],
     c=[([(-26,-26),(-27,-50),(-33,-74)],2.4),([(-2,-22),(-2,-52),(-6,-82)],2.2),([(22,-30),(22,-50),(20,-76)],2.2),([(30,-60),(44,-62),(58,-50)],2.6)],back=True,nails=(4,),CR=(74.,-66.))
def poly(p,n=14):
    p=np.array(p,float); q=[]; N_=len(p)
    for i in range(N_):
        a,b,c,d=p[i-1],p[i],p[(i+1)%N_],p[(i+2)%N_]
        for k in range(n): t=k/n; q.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(q)
def hand(D,w,ang,s,mir):
    """D drawn at the wrist w, fingers along ang (degrees), s times the size; the pen of the shared fist, its skin, its pink knuckles and nails"""
    r=math.radians(ang+90); c,q=math.cos(r)*s,math.sin(r)*s; f=lambda x,y:((-x if mir else x)*c-y*q+w[0],(-x if mir else x)*q+y*c+w[1]); K=2; sh=lambda p:tuple(int(round((z+o)*K*16)) for z,o in zip(p,(OX,OY)))
    red=np.zeros((H*K,W*K),np.uint8); al=np.zeros_like(red); bsh=np.zeros((H,W),np.float32); ln=4.2/s
    P=np.array([sh(f(*z)) for z in poly(D.get('palm',PALM))],np.int32); cv2.polylines(al,[P],True,255,int(2*ln*s*K),cv2.LINE_AA,4); cv2.fillPoly(al,[P],255,cv2.LINE_AA,4); red[:]=al; cv2.fillPoly(red,[P],0,cv2.LINE_AA,4); marks=[]
    for fi,(x,y,a,L,bd,r0,r1) in enumerate(D['f']):
        z=[]
        for i in range(49):
            u=i/48; th=math.radians(a+bd*(u-.25))
            if i: x+=math.cos(th)*L/48; y+=math.sin(th)*L/48
            z.append((x,y,r0+(r1-r0)*u+1.6*math.exp(-((u-.50)/.10)**2)+1.0*math.exp(-((u-.86)/.10)**2),th))
        for x_,y_,r_,_ in z: cv2.circle(red,sh(f(x_,y_)),int((r_+ln*.95)*s*K*16),255,-1,cv2.LINE_AA,4); cv2.circle(al,sh(f(x_,y_)),int((r_+ln*.95)*s*K*16),255,-1,cv2.LINE_AA,4)
        for x_,y_,r_,_ in z: cv2.circle(red,sh(f(x_,y_)),int(r_*s*K*16),0,-1,cv2.LINE_AA,4)
        for i,am in((47,1.),(24,.6),(3,.75 if D['back'] else 0.)):
            px,py=f(*z[i][:2]); bsh=np.maximum(bsh,am*np.exp(-((X-px)**2+(Y-py)**2)/(2*(15*s)**2)))
        T_=lambda i,a_,b_:f(z[i][0]+math.cos(z[i][3])*a_-math.sin(z[i][3])*b_,z[i][1]+math.sin(z[i][3])*a_+math.cos(z[i][3])*b_); rr=z[-1][2]
        nail=fi in D.get('nails',range(5))
        if D['back']: marks+=([([T_(48,-rr*.7,-rr*.58),T_(48,rr*1.5,0),T_(48,-rr*.7,rr*.58)],2.6)] if nail else [])+[([T_(25,0,-rr*.6),T_(25,4,0),T_(25,0,rr*.6)],2.4),([T_(5,2,-rr*.8),T_(5,-8,0),T_(5,2,rr*.8)],2.8)]
        else: marks+=[([T_(23,0,-rr*.75),T_(23,3,0),T_(23,0,rr*.45)],2.5),([T_(37,0,-rr*.6),T_(37,3,0),T_(37,0,rr*.3)],2.3)]
    red=cv2.resize(red,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255; al=cv2.resize(al,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255; k=red.copy()
    for p,w_ in marks+[([f(*z) for z in p],w_*s) for p,w_ in D['c']]: pen(k,p,w_)
    h,ww=SKP.shape[:2]; c_=cv2.remap(SKP,np.mod(X,ww).astype(np.float32),np.mod(Y,h).astype(np.float32),cv2.INTER_LINEAR); c_=c_*A(.97,.90,.80); c_=c_*(1-.42*bsh[...,None]*A(.02,.42,.46)); sd=dist(al-red*.99); c_=c_*(1-.16*ss(13,3,sd)[...,None]*A(.4,1.,1.)); k=np.clip(k,0,1)[...,None]; return c_*(1-k)+A(.40,.29,.235)*k,al
def fist(mid,ang,s=.24):
    """the shared closed hand; its fore-arm comes in at 45 degrees"""
    r=math.radians(ang-45); c,q=math.cos(r)*s,math.sin(r)*s; f=cv2.resize(np.dstack([FI*FA[...,None],FA]),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); M=np.array([[2*c,-2*q,mid[0]+OX-(c*700-q*516)],[2*q,2*c,mid[1]+OY-(q*700+c*516)]],np.float32); z=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_AREA); return z[...,:3]/np.maximum(z[...,3:],.02),z[...,3]
def over(c,a,c2,a2,sh=0.):
    if sh: q=bl(np.roll(a2,(7,-5),(0,1)),5)*sh*(1-a2); c=c*(1-q[...,None])
    n=a2+a*(1-a2); return (c2*a2[...,None]+c*(a*(1-a2))[...,None])/np.maximum(n,1e-3)[...,None],n
_h=[(100,84),(100,150),(94,200),(78,245),(56,285),(42,312),(39,345),(39,460)]; HOLE=np.array([(np.interp(y,[q[1] for q in _h],[q[0] for q in _h]),y) for y in range(60,460,4)],float); HOLE[:,0]=cv2.GaussianBlur(HOLE[:,0].astype(np.float32).reshape(-1,1),(1,0) if 0 else (1,9),2.5).ravel()      # the armhole lies at the edge of the jacket now: shoulder corner to armpit; the sleeve comes out from UNDER it
def arm(S,E,Wr,hnd,ha=0.,up=False,s=1.18,mir=False):
    """S shoulder, E elbow, Wr wrist: torso points. hnd: 'open','flat','fist'"""
    S,E,Wr=(np.array(p,float) for p in(S,E,Wr)); d1,d2=(E-S)/math.hypot(*(E-S)),(Wr-E)/math.hypot(*(Wr-E)); a2=math.degrees(math.atan2(d2[1],d2[0])); n1,n2=np.array([-d1[1],d1[0]]),np.array([-d2[1],d2[0]]); tr=1 if d1[0]*d2[1]-d1[1]*d2[0]>0 else -1       # tr: to which side it bends
    bend=abs(math.degrees(math.acos(np.clip(d1@d2,-1,1)))); L2=math.hypot(*(Wr-E)); L1=math.hypot(*(E-S))
    up_=tube(S,E,88,64,3,hnd!='flat'); hx=np.interp(Y,HOLE[:,1],HOLE[:,0]) if hnd!='flat' else np.interp(Y,[84,150,230,290,320],[100,100,98,120,400]); up_=np.minimum(up_,hx-X+N[1])
    if bend>50: up_=np.maximum(up_,tube(E-d1*20,E+d1*14-n1*tr*10,60,44))       # the point of the elbow
    lo=tube(E,Wr,65,47,7); lo=np.minimum(lo,seg(E,Wr)[2]-4-seg(E,Wr)[0])
    # folds of the upper arm: gathers at the armhole, a long drag line, the crook
    f1=[]
    for y0,l,b in((128,96,20),(176,120,4),(226,80,-16)):
        x0=np.interp(y0,HOLE[:,1],HOLE[:,0])-6; p=np.array([x0,y0]); f1.append(([p,p+d1*l*.5+n1*b*1.2+np.array([-10,0]),p+d1*l+n1*b*.2+np.array([-14,0])],4.4))
    inn=n1*tr; f1+=[([E-d1*150-inn*40,E-d1*95-inn*62,E-d1*34-inn*30],4.2),([E-d1*128+inn*8,E-d1*80-inn*30,E-d1*44-inn*2],3.8)]
    cr=E+inn*60 if bend<=50 else E+(inn-d1)*42      # the crook, where all folds meet
    f2=[]; mi=n2*tr
    for k_,(u,o,l) in enumerate(((2,-52,.95),(46,-46,.74),(104,-40,.86))): q=E+d2*u-mi*o*-1; c0=E+d2*(34+u*.6)+mi*50; f2.append(([c0,(c0+q)/2+d2*(12,4,-8)[k_],c0+(q-c0)*l],(4.8,3.6,4.)[k_]))
    f2+=[([E+d2*(L2*.30)-mi*34,E+d2*(L2*.55)-mi*44,E+d2*(L2*.86)-mi*26],3.8),([E+d2*(L2*.52)+mi*18,E+d2*(L2*.7)+mi*4,E+d2*(L2-18)+mi*12],3.6),([E+d2*(L2*.66)-mi*6,E+d2*(L2*.8)-mi*16,E+d2*(L2-18)-mi*10],3.)]
    far=ss(46,84,np.hypot(X-E[0],Y-E[1])); keep=np.where(up_>0,np.maximum(far,ss(-6,18,(X-E[0])*inn[0]+(Y-E[1])*inn[1])*.95*(bend>50)),1.)
    cu,mu=paint(cloth(S,E,60),up_,f1,keep=np.where(lo>0,0,1)); cu=cu*(1-.46*(ss(30,2,hx-X+N[1]*2)*(np.hypot(X-S[0],Y-S[1])<130))[...,None]*A(1.,.92,.8)); cl_,ml=paint(cloth(E,Wr,150),lo,f2,keep=keep)
    # near the elbow the two pieces are one cloth: no edge between them on the outer side
    soft=np.maximum(far,ss(-20,16,(X-E[0])*d2[0]+(Y-E[1])*d2[1]+N[1]*4)); ml_=np.where(up_>0,ml*soft,ml)
    if hnd=='fist': ch,ah=fist(Wr+d2*88,a2+ha)
    elif hnd=='grip': ch,ah=hand(GRIP,Wr+v(ha,10),ha,s,mir)          # ha is the whole angle here
    else: ch,ah=hand(OPEN if hnd=='open' else FLAT,Wr+d2*18,a2+ha,s,mir)
    c,a=(cu,mu); fa=ss(30,110,np.hypot(X-E[0],Y-E[1])); q=bl(np.roll(np.maximum(ml,ah),(8,-6),(0,1)),6)*.42*fa*(1-ml); c=c*(1-q[...,None]); c,a=over(c,a,ch,ah); c,a=over(c,a,cl_,ml_)
    # the gold cuff, in his own leaf
    u,w,L,_=seg(E,Wr); g=np.clip((L-u+6)/34,0,1)*22+1; hh=GO.shape; G=cv2.remap(GO,np.clip((w+53)/106*(hh[1]-1),0,hh[1]-1).astype(np.float32),np.clip(24-(L-u+14)/36*23,0,hh[0]-1).astype(np.float32),cv2.INTER_LINEAR); sd=np.minimum(np.minimum(L+14-u+(w/53)**2*-6,u-(L-22)+(w/53)**2*6),53-np.abs(w))+N[0]*.4; mg=ss(-.8,.8,sd); G=G*(1.02+.05*N[1][...,None])*(1-.22*ss(26,50,np.abs(w))[...,None]*A(.7,1.,1.2)); bead=np.minimum(np.abs(L-u+7+(w/53)**2*-6),np.abs(u-(L-15)+(w/53)**2*6)); k=np.maximum(ss(3.6,1.6,sd),.75*ss(1.8,.7,bead+N[0]*.3)); st=np.hypot(np.mod(w+9,18)-9,(u-(L-4)+(w/53)**2*6)); k=np.maximum(k,.8*ss(1.3,.5,np.abs(st-4.2))*(np.abs(w)<46))[...,None]; G=G*(1-k)+BR*.8*k; c,a=over(c,a,G,mg,.35)
    do=cv2.distanceTransform((a<=.5).astype(np.uint8),cv2.DIST_L2,5); rim=ss(4.6,2.8,do+N[0]*.4); al=np.maximum(a,rim); 
    c=np.where((a>.5)[...,None],c,A(.60,.47,.33)); return np.clip(c,0,1),al
def ik(S,V,L1,L2,reach):
    """elbow and wrist so that the middle of the hand lies on V; the elbow points away from the head (to small x)"""
    S,V=np.array(S,float),np.array(V,float); d=V-S; D=min(max(math.hypot(*d),abs(L1-L2-reach)+4),L1+L2+reach-3); b=math.atan2(d[1],d[0]); c=math.acos((L1*L1+D*D-(L2+reach)**2)/(2*L1*D)); f=min((b+c,b-c),key=lambda q:math.cos(q)); E=S+L1*np.array([math.cos(f),math.sin(f)]); e=(V-E)/math.hypot(*(V-E)); return E,V-e*reach
def torso():
    """the tan half: smudge out, folds in, a hem at the front edge"""
    c,a=T.copy(),TA.copy(); h,w=a.shape; y,x=np.mgrid[0:h,0:w].astype(np.float32); g=ss(.10,.22,c[...,0]-c[...,2])*(x<235)*(a>.5); g=g*(1-(x>150)*(y>340)*(y<480)*(x>158-(y-340)*.10)); g=bl(g.astype(np.float32),1.5)
    Z=np.zeros((H,W),np.float32); sh=Z.copy(); L=lambda p,w_:(pen(Z,p,w_),pen(sh,[(i-4,j+5) for i,j in p],w_*3.2,.9))
    lo=bl(c*g[...,None],16)/np.maximum(bl(g,16),.03)[...,None]; mean=(c*g[...,None]).sum((0,1))/g.sum(); hi=c-bl(c*g[...,None],5)/np.maximum(bl(g,5),.03)[...,None]; dark=ss(.02,.10,(mean-c).mean(-1)); inn=ss(8,22,dist(TA))*ss(0,1,(g>.5).astype(np.float32)); flat=mean*(1+.06*(lo.mean(-1,keepdims=True)/mean.mean()-1))+np.clip(hi,-.05,.08); k=(inn*.92)[...,None]; c=c*(1-k)+flat*A(1.0,.98,.95)*k
    for p,w_ in((((196,96),(150,150),(112,166)),4.2),(((214,150),(168,212),(104,214)),4.6),(((200,236),(150,262),(96,300)),4.),(((186,300),(150,340),(120,420)),4.4),(((60,330),(74,420),(66,510)),4.2),(((166,420),(140,470),(136,560)),4.),(((110,470),(96,520),(104,590)),3.4)): L(p,w_)
    Z,sh=(q[OY:OY+h,OX:OX+w] for q in(Z,bl(sh,3.))); m=g; c=c*(1-.24*(sh*m)[...,None]*A(.6,1.,1.3)); c=c*(1-.88*(Z*m)[...,None])+A(.33,.21,.125)*.88*(Z*m)[...,None]
    # hatching at the side away from the light, and a seam along the front with small stitches
    n=N[2][:h,:w]; xe=np.interp(y,[q[0] for q in EDGE],[q[1] for q in EDGE]); xe=cv2.GaussianBlur(xe.astype(np.float32),(0,0),14); dl=x-xe; hat=(np.sin((y+x*.3+n*3)*2*np.pi/10)>.45)*ss(46,20,dl+n*8)*ss(4,8,dl)*(y>250); hat=bl(hat.astype(np.float32),.8)*m; c=c*(1-.5*hat[...,None])+A(.36,.23,.14)*.5*hat[...,None]
    cutm=(y>100)&(x<200); e_=dl+N[0][:h,:w]*.5; k=(ss(5.4,2.6,e_)*np.clip(.82+.16*N[1][:h,:w],0,1)*cutm)[...,None]; c=c*(1-k)+BR*A(1.25,1.15,1.05)*k; c=np.where(((e_<0)&cutm)[...,None],A(.60,.47,.33),c); a=np.where(cutm,np.minimum(a,ss(-4.4,-2.8,e_)),a)
    for bx,by,br in((202,382,21),(184,441,18)):          # the two buttons are whole rings again (they looked like letters)
        P_=c[by-br:by+br+1,bx-br:bx+br+1]; go=ss(.12,.28,P_[...,0]-P_[...,2]); Q_=P_[::-1,::-1]; gq=ss(.12,.28,Q_[...,0]-Q_[...,2])*(1-go); gq=(gq*(np.hypot(*np.mgrid[-br:br+1,-br:br+1])<br+1))[...,None]; c[by-br:by+br+1,bx-br:bx+br+1]=P_*(1-gq)+Q_*gq
    cv2.imwrite(O+'torso.png',(np.dstack([np.clip(c[...,::-1],0,1),a])*255).round().astype(np.uint8))
EDGE=[(60,96),(108,76),(180,54),(260,44),(340,37),(420,37),(500,50),(570,78),(625,112),(660,130)]          # y,x: his side, slimmer: no empty bag of jacket beside the arm
SH=(46.,180.)
NEARV=(424.,296.); VC=(84.,374.); HANG={}          # the corner of the crown's rim, in its own pixels: it sits in the fork of thumb and fingers
def poses():
    """name: (shoulder, elbow, wrist, hand, turn of the hand, mirrored, before the face?)"""
    from kit.puppet import Puppet
    class N0:
        def tex(s,*a,**k): pass
    import importlib.util; sp=importlib.util.spec_from_file_location('s05sc','scenes/s05/scene.py'); m=importlib.util.module_from_spec(sp); sys.path.insert(0,'scenes/s05'); sp.loader.exec_module(m); B=Puppet(N0(),O[:-1]); Q={}
    def grip(t,near=False):
        m.NOW.update(t=t,s=m.seg(t)); f=m.fool_state(t); M=B.solve(0,180,520,f['pose'],True,seed=4,t=t); I=np.linalg.inv(M['torso'])@M['crown']; V=(I@A(*(near or VC),1.))[:2]; th=math.degrees(math.atan2(I[1,0],I[0,0])); hg=th+((-150. if near==NEARV else -122.) if near else HANG.get(t,-58.)); r_=math.radians(hg+90); c,q=math.cos(r_)*1.18,math.sin(r_)*1.18; cx,cy=GRIP['CR']; cx=-cx if near else cx; Wr=V-(cx*c-cy*q,cx*q+cy*c)-v(hg,10); S=np.array(SH)+(2,-10); E,W2=ik(S,Wr,275,235,0); print(t,'rim',V.round(),'th',round(th),'E',E.round(),'W',Wr.round(),W2.round(),'fore',round(math.degrees(math.atan2(*(W2-E)[::-1]))),'hand',round(hg)); return S,E,W2,'grip',hg,near,1
    m.BIG[0]=B
    for n,t in(('hold',m.GRIPS['hold']),('lift',m.GRIPS['lift']),('over',m.GRIPS['over']),('set',m.GRIPS['set']),('hook',m.BL+.625),('push',m.UPP)): Q[n]=grip(t,(462.,300.) if n=='hold' else NEARV if n=='lift' else False)
    rch=lambda a,b,ha,l1=285,l2=250:(lambda E:(SH,E,E+v(b,l2),'open',ha,False,0))(np.array(SH)+v(a,l1))
    Q['reach']=rch(150,166,-8); Q['reach2']=rch(134,150,-14); Q['lean']=rch(158,170,-4); Q['low']=rch(140,176,10); Q['high']=rch(172,214,16)
    E=np.array(SH)+v(99,276); Q['breast']=((50.,194.),E,E+v(-29,250),'flat',14,True,0); 
    m.NOW.update(t=m.BL+.5,s='X'); f=m.fool_state(m.BL+.5); M=B.solve(0,180,520,f['pose'],True,seed=4,t=m.BL+.5); V=(np.linalg.inv(M['torso'])@M['crown']@A(50.,338.,1.))[:2]; S=np.array(SH)+(2,-10); E,Wr=ik(S,V+A(-40,22),275,240,170); Q['find']=(S,E,Wr,'open',0,False,1); return Q
def calmfist():
    """the shared fist round the Compass without its three finger-nails: fingers closed round a shaft hide their tips"""
    a=cv2.imread(F+'handR_v4.png',-1).astype(np.float32)
    for q,dx in(([(486,478),(530,478),(530,548),(450,548),(462,528)],110),([(440,608),(546,608),(546,676),(440,676)],130),([(488,728),(590,728),(590,790),(488,790)],108)):
        m=np.zeros(a.shape[:2],np.float32); cv2.fillPoly(m,[np.array(q,np.int32)],1.); m=bl(m,3.)[...,None]; a[...,:3]=a[...,:3]*(1-m)+np.roll(a[...,:3],-dx,1)*m
    cv2.imwrite(O+'handR_calm.png',a.round().astype(np.uint8))
def main(which=()):
    calmfist()
    if not which or 'torso' in which: torso()
    jobs=[]; r=json.load(open(O+'rig.json',encoding='utf-8')); P=r['parts']; P['torso']['img']='torso.png'
    for n,(S,E,Wr,h_,ha,mir,front) in poses().items():
        g='a_'+n; P[g]=dict(img=g+'.png',pivot=[OX,OY],z=18.2 if front else 8.2,parent='torso',at=[0,0],scale=1.,grp=g,palm=[float(z) for z in np.array([OX,OY])+Wr+(np.array(Wr)-E)/math.hypot(*(np.array(Wr)-E))*110]); r['hides'][g]=['armL','foreL','handL','tasA']; P['t_'+n]=dict(img='../../fool/motley/tasA.png',pivot=[153.,45.],z=P[g]['z']-.1,parent='torso',at=[float(z) for z in np.array(E)+(np.array(E)-(np.array(S)+np.array(Wr))/2)/max(1,math.hypot(*(np.array(E)-(np.array(S)+np.array(Wr))/2)))*30],scale=.72,grp=g)
        if which and n not in which: continue
        jobs.append((g,S,E,Wr,h_,ha,mir))
    json.dump(r,open(O+'rig.json','w',encoding='utf-8'))
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as ex: list(ex.map(one,jobs))
def one(j): g,S,E,Wr,h_,ha,mir=j; c,a=arm(S,E,Wr,h_,ha,mir=mir); cv2.imwrite(O+g+'.png',(np.dstack([c[...,::-1],a])*255).round().astype(np.uint8))
if __name__=='__main__': main(sys.argv[1:])
