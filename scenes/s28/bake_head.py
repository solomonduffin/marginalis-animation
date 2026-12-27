"""The giant head of Bles (Met 435678), painted over in its own size: 9 states. Coordinates 'v' = twice the scan from (1890,1480). -> assets/cut/s28/head_<state>.png + head.json"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from paint import *; from PIL import Image
OUT='assets/cut/s28/'; F=1.25; W,H=int(1460*F),int(1400*F); v=lambda P:[(x*F,y*F) for x,y in P]
HEAD=[(612,125),(640,92),(690,78),(745,73),(800,70),(870,72),(925,85),(975,98),(1030,122),(1064,150),(1050,190),(1058,235),(1085,285),(1125,340),(1155,392),(1185,383),(1240,375),(1310,395),(1352,435),(1368,500),(1362,590),(1350,650),(1330,710),(1325,790),(1332,870),(1318,930),(1296,1000),(1284,1070),(1260,1140),(1210,1220),(1120,1300),(900,1340),(600,1340),(400,1300),(310,1210),(286,1110),(268,1000),(246,900),(218,830),(185,760),(150,690),(118,620),(100,540),(105,470),(140,435),(150,370),(190,330),(250,312),(300,325),(338,362),(400,330),(480,308),(540,258),(590,205),(622,170)]
UP=[(424,905),(432,850),(470,770),(540,690),(620,632),(700,606),(790,610),(870,640),(950,700),(1005,770),(1036,850),(1040,905)]; LO=[(424,905),(436,965),(470,1022),(540,1024),(640,1012),(740,1006),(840,1014),(930,1032),(990,1028),(1026,985),(1040,905)]
def base():
    im=Image.open('research/raw/landscapes/bles_temptation_anthony_met.jpg').convert('RGB').crop((1890,1480,2620,2180)); a=np.asarray(im); bad=np.zeros(a.shape[:2],np.uint8)
    for P in([(0,290),(70,300),(110,390),(150,520),(200,680),(0,700)],[(415,525),(480,525),(500,580),(560,640),(600,700),(395,700)],[(230,560),(400,560),(420,700),(230,700)],[(640,455),(730,440),(730,700),(560,700),(620,560)],[(560,560),(730,520),(730,700),(560,700)]): cv2.fillPoly(bad,[np.array(P,np.int32)],255)
    a=cv2.inpaint(a,bad,5,cv2.INPAINT_TELEA); a=cv2.bilateralFilter(a,7,28,3); b=cv2.resize(a,None,fx=2*F,fy=2*F,interpolation=cv2.INTER_CUBIC)[:H,:W].astype(np.float32)/255
    g=cv2.GaussianBlur(b,(0,0),3.5); b=b+(b-g)*1.1; b=np.clip(b*1.50,0,1)**.86; l=b.mean(-1,keepdims=True); b=np.clip(l+(b-l)*1.16,0,1)*np.array([1.08,.95,.90]); return np.clip(b,0,1).astype(np.float32)
def solid(b):
    """volume: light from the upper left, the cheeks round, the cap crimson"""
    Y,X=np.mgrid[0:H,0:W].astype(np.float32); X/=F; Y/=F; sh=np.clip(((X-560)*.9+(Y-420)*.55)/900,0,1); A=mask(W,H,v(HEAD),0); d=cv2.distanceTransform((A>.5).astype(np.uint8),cv2.DIST_L2,5)/F; e=1-np.clip(d/150,0,1); e=e*e*np.where(Y<240,.35,1); b=b*(1-.34*sh[...,None]*np.array([.70,1.,1.05]))*(1-.62*e[...,None]*np.array([.80,1.,1.])); cap=mask(W,H,v([(612,150),(1050,165),(1062,240),(1110,330),(1060,390),(930,385),(850,360),(770,360),(700,372),(560,392),(440,430),(480,320),(560,250)]),16*F)[...,None]; l=b.mean(-1,keepdims=True); b=b*(1-cap*.62)+cap*.62*np.clip(l*np.array([1.62,.52,.60]),0,1)
    fl=mask(W,H,v([(380,470),(560,400),(700,400),(900,420),(1040,470),(1060,640),(1000,700),(870,600),(700,570),(560,640),(440,760),(390,900),(340,760)]),30*F)[...,None]; b=np.clip(b*(1+fl*np.array([.22,.13,.04])),0,1); return b.astype(np.float32)
def teeth(c):
    for i,(x,y,w,h,ro) in enumerate([(486,1024,34,40,-9),(538,1022,58,82,-6),(604,1014,50,46,3),(668,1010,44,30,-4),(822,1012,56,44,-3),(886,1022,64,88,8),(954,1030,44,48,12)]):
        P=[(x-w/2,y+16),(x-w*.44,y-h*.55),(x-w*.30+ro*.5,y-h),(x+ro*.4,y-h*(.90 if i%2 else 1.0)),(x+w*.34+ro*.5,y-h*(.97 if i%3 else .8)),(x+w*.46,y-h*.5),(x+w/2,y+16)]; P=v(P); poly(c,P,(.70,.56,.34),1.,True); poly(c,v([(x-w*.32,y+8),(x-w*.30,y-h*.5),(x-w*.06+ro*.5,y-h*.86),(x+w*.06,y-h*.5),(x+w*.04,y+8)]),(.93,.83,.60),.9,True,4.); ink(c,P,4.,al=.95,seed=i)
        for k in range(5): xx=x+w*(-.1+.13*k); ink(c,v([(xx,y+10),(xx+ro*.1,y-h*.3-6*(k%2))]),1.8,(.45,.31,.16),.7,k)
    for i,(x,y,w,h) in enumerate([(606,652,46,36),(662,628,54,50),(724,618,48,28),(850,642,52,54),(908,680,40,34)]):
        P=v([(x-w/2,y-16),(x-w*.42,y+h*.5),(x-w*.22,y+h),(x+w*.2,y+h*.93),(x+w*.42,y+h*.6),(x+w/2,y-12)]); poly(c,P,(.66,.53,.33),1.,True); poly(c,v([(x-w*.3,y-4),(x-w*.22,y+h*.5),(x,y+h*.75),(x+w*.02,y)]),(.92,.84,.64),.8,True,2.); ink(c,P,4.5,al=.95,seed=i+9)
def mouth(b):
    a,c,s=canvas(W,H); poly(c,v(UP+LO[::-1][1:-1]),(.10,.035,.045),.72,True,5*F); b=on(b,a,s)
    a,c,s=canvas(W,H); T=[(560,1006),(566,930),(600,850),(660,790),(735,772),(815,785),(880,835),(915,910),(925,1006)]; poly(c,v(T),(.62,.13,.13),.80,True,6*F); poly(c,v([(610,990),(618,910),(655,850),(700,830),(720,900),(715,995)]),(.86,.30,.25),.65,True,12*F); poly(c,v([(770,995),(765,900),(790,830),(835,850),(865,920),(860,990)]),(.80,.25,.22),.55,True,12*F); poly(c,v([(660,836),(700,806),(740,802),(735,816),(690,836)]),(.98,.62,.52),.7,True,5*F); return on(b,a,s)
def lines(c):
    I=lambda P,w,**k: ink(c,v(P),w*F,**k); D=dict(col=(.20,.10,.06)); 
    for P,w in((UP,8),(LO,6)): I(P,w,seed=1,al=.88)
    U_=np.array(UP[1:-1],float); I([(x,y-13) for x,y in U_],12,col=(.93,.66,.46),al=.42); I([(470,1040),(600,1034),(740,1022),(860,1032),(980,1044)],12,col=(.96,.74,.52),al=.5)
    I([(y[0]+(0 if 500<y[0]<960 else (-16 if y[0]<500 else 16)),y[1]-26) for y in UP[1:-1]],4,al=.7,**D); I([(400,905),(410,985),(455,1052),(540,1062),(700,1040),(860,1052),(960,1068),(1030,1040),(1062,940)],4.5,al=.75,**D)
    I([(700,440),(686,476),(686,508),(702,530),(728,524)],4.6,al=.8); I([(738,536),(768,554),(806,554),(838,534),(852,494),(842,452)],5,al=.8); 
    for q in([(684,506),(700,486),(730,484),(742,504),(730,528),(702,532)],[(776,520),(790,502),(822,500),(838,518),(826,542),(794,546)]): poly(c,v(q),(.10,.04,.03),.92,True,2)
    I([(712,404),(690,436),(672,470)],3.2,al=.6,**D); I([(828,404),(850,440),(858,470)],3.2,al=.6,**D)          # root of the nose, frown
    for k in range(4): I([(700+k*36,392-6*(k%2)),(706+k*34,372),(716+k*30,352)],3.6,al=.7,seed=k,**D)
    I([(560,575),(530,625),(480,680),(436,750),(410,830)],5,al=.6,**D); I([(1010,560),(1010,620),(1040,690),(1062,780),(1070,860)],4,al=.7,**D); I([(560,590),(590,596),(620,585)],3,al=.6,**D)
    # ears
    I([(338,362),(300,325),(250,312),(190,330),(150,370),(140,435),(105,470),(100,540),(118,620),(150,690),(185,760),(220,835)],7,seed=3); I([(318,392),(270,352),(212,362),(184,410),(196,455),(160,480),(142,540),(160,620),(200,680),(262,700),(300,660)],4,al=.8,**D); I([(300,470),(250,470),(222,520),(232,590),(270,620),(310,590)],4,al=.8,**D); I([(1155,392),(1185,383),(1240,375),(1310,395),(1352,435),(1368,500),(1362,590),(1350,650),(1330,710),(1325,790),(1332,870),(1318,930)],7,seed=4); I([(1172,470),(1160,560),(1185,650),(1225,690)],4,al=.8,**D)
    I([(612,150),(622,170),(590,205),(540,258),(480,308),(400,330),(338,362)],6,seed=5); I([(1050,160),(1050,190),(1058,235),(1085,285),(1125,340),(1155,392)],6,seed=6); I([(440,428),(520,398),(610,378),(700,366),(780,356),(860,358),(960,376),(1050,392),(1130,412)],5,al=.8,**D)
    for i,(x,y,r) in enumerate([(645,125,33),(718,106,30),(800,103,30),(872,107,31),(950,126,29),(1022,152,28)]):          # the pearls
        poly(c,v([(x-r,y),(x,y-r),(x+r,y),(x,y+r)]),(.62,.60,.62),1.,True); poly(c,v([(x-r*.8,y-r*.1),(x-r*.1,y-r*.85),(x+r*.45,y-r*.2),(x-r*.1,y+r*.35)]),(.90,.89,.86),.95,True,4*F); poly(c,v([(x-r*.5,y-r*.4),(x-r*.25,y-r*.62),(x-r*.05,y-r*.4),(x-r*.3,y-r*.2)]),(1,1,1),1.,True,1.5); poly(c,v([(x-r*.2,y+r*.8),(x+r*.55,y+r*.5),(x+r*.7,y+r*.1),(x+r*.2,y+r*.55)]),(.80,.52,.40),.7,True,3*F); I([(x-r,y),(x-r*.7,y-r*.7),(x,y-r),(x+r*.7,y-r*.7),(x+r,y),(x+r*.7,y+r*.7),(x,y+r),(x-r*.7,y+r*.7),(x-r,y)],4.4,ends=(.01,.01),seed=i)
    r=np.random.RandomState(4)          # stubble on jaw and chin, in rows that follow the jaw; a few bristles on the wart
    for i in range(420):
        x,y=r.uniform(330,1240),r.uniform(700,1290); lo=np.interp(x,[424,470,740,990,1040],[930,1050,1050,1060,930]); 
        if 424<x<1045 and y<lo+18: continue
        if x<400 and y<790 or x>1090 and y<900: continue
        d=(x-740)/500; l=r.uniform(9,20); I([(x,y),(x+d*l*.5,y+l*.6),(x+d*l,y+l)],2.3,al=.62,seed=i,col=(.16,.08,.06))
    poly(c,v([(964,592),(980,578),(1000,584),(1006,604),(990,618),(970,612)]),(.48,.20,.13),1.,True); poly(c,v([(970,590),(982,583),(992,590),(980,599)]),(.80,.45,.32),.8,True,2); I([(964,592),(980,578),(1000,584),(1006,604),(990,618),(970,612),(964,592)],3.4)
    for k in range(4): I([(980+4*k,582),(984+9*k,560),(998+11*k,540+4*k)],2.2,seed=k)
def eyes(c,gx=0.,gy=-.35,lid=0.,cross=0.,sq=0.,happy=0.):
    """gx, gy where they look (-1..1); lid 0 wide open .. 1 shut; cross: both to the nose; happy: the lower lids come up"""
    I=lambda P,w,**k: ink(c,v(P),w*F,**k)
    for sd,x,y in((-1,622,462),(1,896,468)):
        a,b=55,37; T=lambda q:v([(x+px*a,y+py*b) for px,py in q]); full=[(-1,.05),(-.75,-.62),(-.1,-1),(.62,-.75),(1,.0),(.7,.72),(0,1),(-.7,.75)]; poly(c,T([(px*1.32,py*1.36) for px,py in full]),(.36,.16,.10),.55,True,7*F); poly(c,T([(px*1.18,py*1.20) for px,py in full]),(.80,.50,.33),.95,True,2); E=poly(c,T(full),(.88,.80,.66),1.,True)
        c.save(); c.clipPath(E,doAntiAlias=True); poly(c,T([(-1.2,-1.2),(1.2,-1.2),(1.2,-.45),(0,-.72),(-1.2,-.45)]),(.45,.30,.22),.6,True,6*F); ex=np.clip(gx-sd*cross,-1,1)*a*.46+x; ey=gy*b*.42+y
        for r_,cc in((22,(.12,.07,.05)),(19,(.33,.27,.20)),(14,(.45,.40,.28)),(10.5,(.04,.02,.02))): c.drawCircle(ex*F,ey*F,r_*F,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*cc,1)))
        for k in range(18): q=k*math.pi/9; c.drawLine((ex+10*math.cos(q))*F,(ey+10*math.sin(q))*F,(ex+19*math.cos(q))*F,(ey+19*math.sin(q))*F,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.45,.2,.04,.8),StrokeWidth=1.6*F,Style=skia.Paint.kStroke_Style))
        c.drawCircle((ex-8)*F,(ey-9)*F,5.2*F,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(1,1,.96,.95)))
        for k in range(5): I([(x+sd*a*.98,y-10+k*8),(x+sd*(a*.70),y-6+k*6),(x+sd*(a*.52),y-2+k*4+3*(k%2))],1.7,col=(.72,.16,.10),al=.8,seed=k)
        if lid>0: yl=y-b*1.15+lid*b*2.1; poly(c,v([(x-a*1.3,y-b*1.4),(x+a*1.3,y-b*1.4),(x+a*1.25,yl-6),(x+a*.4,yl+9),(x-a*.4,yl+9),(x-a*1.25,yl-6)]),(.66,.37,.24),1.,True); poly(c,v([(x-a*.8,yl-b*.95),(x-a*.1,yl-b*1.2),(x+a*.5,yl-b*.9),(x,yl-b*.35)]),(.88,.58,.38),.8,True,7*F); [I([(x-a*.8+q*9,yl-b*.2-q%3*8),(x-a*.75+q*9.2,yl-4)],2.,al=.45,seed=q) for q in range(10)]; I([(x-a*1.05,yl-3),(x-a*.4,yl+9),(x+a*.4,yl+9),(x+a*1.05,yl-3)],6)
        if happy>0: yl=y+b*1.15-happy*b*1.2; poly(c,v([(x-a*1.3,y+b*1.4),(x+a*1.3,y+b*1.4),(x+a*1.2,yl+16),(x+a*.4,yl-6),(x-a*.4,yl-6),(x-a*1.2,yl+16)]),(.84,.52,.34),1.,True); I([(x-a*1.05,yl+14),(x-a*.4,yl-6),(x+a*.4,yl-6),(x+a*1.05,yl+14)],5)
        c.restore(); Q=T(full); I([(x+px*a,y+py*b) for px,py in full+[full[0]]],6.5,ends=(.02,.02),seed=int(x)); I([(x-a*1.25,y-b*.2),(x-a*.8,y-b*1.05),(x,y-b*1.42),(x+a*.85,y-b*1.1),(x+a*1.28,y-b*.15)],4,al=.75,col=(.20,.10,.06)); I([(x-a*1.0,y+b*.95),(x-a*.2,y+b*1.45),(x+a*.8,y+b*1.15)],3.4,al=.7,col=(.20,.10,.06)); I([(x-a*.7,y+b*1.45),(x,y+b*1.78),(x+a*.7,y+b*1.55)],2.6,al=.55,col=(.20,.10,.06))
        br=-14 if not sq else 10; I([(x-sd*a*1.05,y-b*1.75),(x-sd*a*.1,y-b*2.15),(x+sd*a*1.25,y-b*1.65)],20,col=(.42,.20,.12),al=.45,seed=3)
        
        for k in range(34): xx=x+sd*a*(-1.0+k*.066); yy=y-b*(1.72+.36*math.sin(k/33*math.pi))+((k*7)%5)*2-4; I([(xx-sd*4,yy+5),(xx+sd*6,yy-3),(xx+sd*17,yy-5+k*.2)],2.6,al=.75,seed=k,col=(.20,.09,.06))
def closing(im,al,c,shift=0.,puff=0.):
    """the mouth shuts by c (0..1): both lips go to one bent line, skull sinks a little, chin comes up; shift moves the jaw sideways, puff swells a cheek (-1 left, 1 right)"""
    U=spl(UP,20); L=spl(LO,20); X=np.arange(W)/F; u=np.interp(X,U[:,0],U[:,1],905,905); l=np.interp(X,L[:,0],L[:,1],905,905); m=910-66*np.sin(np.clip((X-424)/616,0,1)*math.pi)**.8; ou=u*(1-c)+(m-3)*c; ol=l*(1-c)+(m+3)*c; Y=np.arange(H,dtype=np.float32)/F; my=np.zeros((H,W),np.float32); top=92*c; bot=1360-20*c
    for i in range(W): my[:,i]=np.interp(Y,[0+top-60,90+top,560+top*(1+.35*math.exp(-((X[i]-735)/330)**2)),max(ou[i],562+top*1.36),max(ol[i],max(ou[i],562+top*1.36)+1),bot,1400],[-60,90,560,max(u[i],561),max(l[i],max(u[i],561)+1),1360,1400])
    X_,Y_=np.meshgrid(X.astype(np.float32),Y); gx,gy=X_.copy(),Y_.copy()
    if puff: px,py=(430 if puff<0 else 1050),860; k=np.exp(-(np.hypot(X_-px,(Y_-py)*1.05)/170)**2)*.36*abs(puff); gx-=(X_-px)*k; gy-=(Y_-py)*k
    if shift: gx-=shift*np.clip((Y_-760)/140,0,1)*np.exp(-((X_-735)/420)**2)
    my=cv2.remap(my,(gx*F).astype(np.float32),(gy*F).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); mx=gx.astype(np.float32)
    a=cv2.remap(np.dstack([im*al[...,None],al]).astype(np.float32),mx*F,my*F,cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT); A=np.clip(a[...,3],0,1); return np.clip(a[...,:3]/np.maximum(A,1e-3)[...,None],0,1),A,[(X[int(k*F)],float(m[int(k*F)])) for k in np.linspace(428,1036,13)]
def dent(im,al,k):
    """the blow: the nose is pushed in and to the right"""
    Y,X=np.mgrid[0:H,0:W].astype(np.float32); d=np.hypot((X/F-775),(Y/F-470)*1.1); g=np.exp(-(d/95)**2); mx=X-30*F*k*g; my=Y-26*F*k*g; a=cv2.remap(np.dstack([im*al[...,None],al]).astype(np.float32),mx,my,cv2.INTER_CUBIC); return np.clip(a[...,:3]/np.maximum(a[...,3:],1e-3),0,1),np.clip(a[...,3],0,1)
PASS=[(9,9,40,.38,3,.05,0),(7,3.6,24,.45,1.2,.05,0),(8,1.7,20,.34,2,.02,.26)]
def main(only=None):
    A=mask(W,H,v(HEAD),1.4); b=mouth(solid(base())); b=strokes(b,cv2.dilate(A,np.ones((9,9))),field(b,5.,30.),PASS,3); a,c,s=canvas(W,H); teeth(c); lines(c); b=on(b,a,s); J={}
    st=dict(open=dict(),look=dict(e=dict(gx=-.95,gy=.55)),hit=dict(e=dict(cross=.95,gy=.5),d=1.),cross=dict(e=dict(cross=.9,gy=.45)),right=dict(e=dict(gx=.95,gy=.75)),half=dict(e=dict(gx=.9,gy=.8,lid=.12),c=.5),shut=dict(e=dict(gx=.2,gy=0,lid=.25),c=1.,puff=-.8),chewL=dict(e=dict(gx=-.2,gy=.1,lid=.45,happy=.3),c=1.,shift=-34,puff=-1.),chewR=dict(e=dict(gx=.2,gy=.1,lid=.45,happy=.3),c=1.,shift=34,puff=1.),gulp=dict(e=dict(gx=0,gy=0,lid=1.),c=1.),glad=dict(e=dict(gx=.9,gy=.7,happy=.55),c=.12))
    for n,q in st.items():
        if only and n not in only: continue
        im,al,ml=b,A,None
        a,c,s=canvas(W,H); eyes(c,**{**dict(gx=0,gy=-.35),**q.get('e',{})}); im=on(im,a,s)          # eyes lie on the skull and move with it
        if q.get('c'): im,al,ml=closing(im,al,q['c'],q.get('shift',0),q.get('puff',0))
        if ml and q['c']>.9: a,c,s=canvas(W,H); ink(c,v([(x+q.get('shift',0)*.6,y) for x,y in ml]),13*F,al=.95); ink(c,v([(x+q.get('shift',0)*.6,y+24) for x,y in ml[1:-1]]),4*F,al=.6); im=on(im,a,s)
        if q.get('d'): im,al=dent(im,al,q['d'])
        J[n]=save(OUT+f'head_{n}.png',im,al)
    if not only: json.dump(dict(F=F,box=J),open(OUT+'head.json','w'))
main(sys.argv[1:] or None)
