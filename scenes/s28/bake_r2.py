"""s28, round 2: red_over / red_smash (the man in red with his mallet high over his head, and on the nose), the paper lantern, dark rims and one light for umbrella, oni and the cloth, the devil's tail at his back, the snow that comes out of the gate -> assets/cut/s28/lit
 python scenes/s28/bake_r2.py [red lantern rims tail fists snow]   after bake_light.py (20 s; -m kit.gpuq cpu)"""
import sys,os,json,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); W_=sys.argv[1:]; sys.argv=[sys.argv[0],'none']
from bake_light import *
what=W_ or 'red lantern rims tail fists snow'.split()
def polymask(h,w,P,soft=1.): m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.array(P,np.int32)],255); return bl(m.astype(np.float32)/255,soft)
def paste(b,im,M):          # im premultiplied, M 2x3 into the board b (premultiplied)
    q=cv2.warpAffine(im,M,(b.shape[1],b.shape[0]),flags=cv2.INTER_CUBIC); q=np.clip(q,0,1); return b*(1-q[...,3:])+q
def aff(px,py,X,Y,rot,s=1.): r=math.radians(rot); c,q=math.cos(r)*s,math.sin(r)*s; return np.array([[c,-q,X-c*px+q*py],[q,c,Y-q*px-c*py]],np.float32)
if 'red' in what:
    P=300; J={}; MJ=json.load(open('assets/cut/s23/men.json'))
    h2=rd(O+'red_high2_a.png'); h,w=h2.shape[:2]; tm=polymask(h,w,[(352,372),(372,358),(420,400),(505,532),(594,590),(594,660),(520,655),(440,610),(440,540),(480,548),(400,420)]); tool=h2.copy(); tool[...,3]*=tm; tool[...,:3]*=tool[...,3:]          # the mallet with its handle; held at (366,372), its head at (520,595)
    for n,src,dy,hand,ang in(('over','red_look3',0,(478,52),-196),('smash','red_look2',-8,(474,176),6)):
        a=rd(O+src+'_a.png'); h,w=a.shape[:2]; dx=-5 if dy else 0; sh=lambda L:[(x+dx,y+dy) for x,y in L]
        line=polymask(h,w,sh([(240,436),(262,440),(312,484),(338,520),(338,560),(300,508),(238,462)]),1.5); body=(line>.4)&(a[...,3]>.5); a[...,:3]=cv2.inpaint((a[...,:3]*255).astype(np.uint8),(cv2.dilate(body.astype(np.uint8),np.ones((5,5)))),7,cv2.INPAINT_TELEA).astype(np.float32)/255
        er=polymask(h,w,sh([(286,440),(300,452),(352,500),(372,560),(425,700),(520,745),(520,880),(366,880),(366,745),(392,735),(372,650),(336,560),(323,524),(300,472)]),.8); a[...,3]*=1-er
        fing=polymask(h,w,[(hand[0]+4,hand[1]-6),(hand[0]+16,hand[1]+4),(520,hand[1]-20),(520,0) if n=='over' else (520,120),(490,0) if n=='over' else (490,120)],1.); a[...,3]*=1-fing          # he does not point, he holds
        b=np.zeros((h+2*P,w+2*P,4),np.float32); q=a.copy(); q[...,:3]*=q[...,3:]; b[P:P+h,P:P+w]=q; b=paste(b,tool,aff(366,372,hand[0]+P,hand[1]+P,ang,1.12)); fist=q.copy(); fist*=polymask(h,w,[(hand[0]-34,hand[1]-24),(hand[0]+18,hand[1]-30),(hand[0]+24,hand[1]+26),(hand[0]-28,hand[1]+34)],2.)[...,None]; z=np.zeros_like(b); z[P:P+h,P:P+w]=fist; b=b*(1-z[...,3:])+z
        rgb=b[...,:3]/np.maximum(b[...,3:],.02); put(f'red_{n}_a.png',rgb,b[...,3]); x,y=MJ[src][:2]; J[f'red_{n}']=[x-P,y-P,w+2*P,h+2*P]
    json.dump(J,open(O+'men28.json','w')); print('red',J)
if 'lantern' in what:
    for fr in(0,1):
        w,h=520,860; a,c,s=canvas(w,h); r=np.random.RandomState(3); cx=260; T,B=110,600+14*fr; half=lambda y:62+128*max(0.,1-(abs((y-(T+B)/2)/((B-T)/2)))**2.6)
        for sd,k in((-1,34),(1,-26)):          # two thin legs, one lifted
            up=(sd>0)==bool(fr); k0=60 if up else 0; ink(c,[(cx+sd*46,B+10),(cx+sd*64,B+90-k0*.4),(cx+sd*50,B+176-k0)],26,(.13,.06,.04),1,ends=(.02,.02)); ink(c,[(cx+sd*46,B+10),(cx+sd*64,B+90-k0*.4),(cx+sd*50,B+176-k0)],16,(.80,.50,.30),1,ends=(.02,.02)); ink(c,[(cx+sd*50+10,B+180-k0),(cx+sd*50-20,B+184-k0),(cx+sd*50-66,B+190-k0)],26,(.13,.06,.04),1,ends=(.02,.3))
        E=[(cx-half(y),y) for y in np.linspace(T,B,24)]+[(cx+half(y),y) for y in np.linspace(B,T,24)]; path=poly(c,E,(.80,.27,.09),1.,False); c.save(); c.clipPath(path,doAntiAlias=True)
        for rr,col in((230,(.92,.40,.12)),(180,(.98,.56,.18)),(130,(1.,.74,.30)),(84,(1.,.90,.55))): c.drawOval(skia.Rect.MakeXYWH(cx-rr*.95,350-rr*1.3,rr*1.9,rr*2.6),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*col,.62),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,34)))
        for i,y in enumerate(np.linspace(T+22,B-22,12)):
            q=half(y); sg=(y-(T+B)/2)/((B-T)/2)*22; ink(c,[(cx-q,y),(cx-q*.5,y+sg*.8),(cx,y+sg),(cx+q*.5,y+sg*.8),(cx+q,y)],6,(.36,.09,.03),.85,i,(.01,.01)); ink(c,[(cx-q,y+7),(cx,y+sg+7),(cx+q,y+7)],4,(1.,.86,.52),.55,i,(.05,.05))
        c.restore()
        for y,q in((T-4,74),(B+4,74)): poly(c,[(cx-q,y-26),(cx+q,y-26),(cx+q+8,y+22),(cx-q-8,y+22)],(.09,.06,.07),1.,False); ink(c,[(cx-q,y+8),(cx,y+12),(cx+q,y+8)],6,(.86,.60,.22),1)
        ink(c,[(cx-40,T-30),(cx-34,T-84),(cx,T-100),(cx+34,T-84),(cx+40,T-30)],10,(.09,.06,.07),1,ends=(.02,.02))
        ex,ey=cx-26,285; F=[(-1.15,.1),(-.6,-.8),(.05,-1),(.7,-.75),(1.15,.05),(.6,.8),(0,1),(-.65,.8)]; Q=lambda k:[(ex+u*66*k,ey+v*50*k) for u,v in F]; poly(c,Q(1.22),(.30,.08,.03),.8); poly(c,Q(1.),(.98,.95,.82)); [c.drawCircle(ex-16,ey+4,R,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*k,1))) for R,k in((33,(.12,.05,.03)),(28,(.80,.55,.10)),(15,(.03,.02,.03)))]; c.drawCircle(ex-24,ey-8,7,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(1,1,1,1))); ink(c,Q(1.)+[Q(1.)[0]],10,(.12,.05,.03),1,ends=(.02,.02)); ink(c,[(ex-80,ey-62),(ex,ey-88),(ex+78,ey-56)],14,(.12,.05,.03),1)
        m=430; op=40+34*fr; M=[(cx-150,m-16),(cx-96,m+10),(cx-60,m-8),(cx-10,m+14),(cx+34,m-8),(cx+80,m+12),(cx+136,m-14),(cx+110,m+op*.9),(cx+30,m+op+16),(cx-70,m+op+10),(cx-128,m+op*.6)]; poly(c,M,(.12,.02,.02),1.,False)          # the paper is torn: that is his mouth
        tx=-30+24*fr; poly(c,[(cx-52,m+op*.55),(cx+22,m+op*.5),(cx+26+tx*.5,m+op+70),(cx-6+tx,m+op+128),(cx-44+tx*.8,m+op+76)],(.84,.14,.12)); ink(c,[(cx-14,m+op*.6),(cx-10+tx*.5,m+op+50),(cx-8+tx,m+op+104)],5,(.45,.04,.05),.9); ink(c,[(cx-52,m+op*.55),(cx-46+tx*.7,m+op+70),(cx-6+tx,m+op+128),(cx+28+tx*.5,m+op+64),(cx+22,m+op*.5)],7,(.16,.03,.03),1,ends=(.02,.02))
        ink(c,M+[M[0]],9,(.14,.05,.03),1,ends=(.02,.02)); ink(c,E+[E[0]],11,(.16,.06,.03),1,ends=(.02,.02),n=4)
        f,al=get(a,s); al=al[...,0]; q=softline(np.clip(f,0,1).astype(np.float32),al,19,.50,fr,(1.6,.8,.5)); q=strokes(q.astype(np.float32),al,field(q,2.,12.),[(8,2.2,30,.42,1,.06,.30)],fr); Y,X=np.mgrid[0:h,0:w].astype(np.float32); d=np.hypot((X-cx+20)/190,(Y-350)/250); q=q*(1.10-.50*np.clip(d-.35,0,1)**1.3)[...,None]*np.array([1.,.96,.92]); put(f'lantern_{fr}.png',relit(q,al,46,-1,.25,.50,.9),al)
    print('lantern')
if 'rims' in what:
    def rim(f,out,r,side,warm=.40,cool=.70,size=40):
        """the pale paper edge becomes a thin dark one, and the thing gets a side that lies in the light"""
        b=rd(f); a=b[...,3]; p=np.pad((a>.4).astype(np.uint8),2); d=cv2.distanceTransform(p,cv2.DIST_L2,5)[2:-2,2:-2]; l=b[...,:3].mean(-1); w=np.clip((r*1.25-d)/(r*.35),0,1)*np.clip((l-.30)/.18,0,1); q=b[...,:3]*(1-w[...,None])+np.array([.17,.085,.06])*w[...,None]; put(out,relit(q,a,size,side,warm,cool,.7) if size else q,a)
    for n in('open','half','shut','leg','arm'): rim(f'assets/cut/gags/umbrella/{n}.png',f'umb_{n}.png',{'open':9,'half':8,'shut':8,'leg':9,'arm':7}[n],1,size=36 if n!='arm' else 0)
    os.makedirs(O+'oni',exist_ok=True)
    for f in glob.glob(C+'oni/*'):
        g=os.path.basename(f)
        if g.endswith('.png'): rim(f,'oni/'+g,11,1,.30,.75,40 if g.startswith(('head','robe')) else 0)
        else: open(O+'oni/'+g,'wb').write(open(f,'rb').read())
    print('rims')
if 'tail' in what:
    for n in('rider','riderface'):
        for fr in(0,1):
            f=O+f'{n}_{fr}.png'; keep=C+f'{n}_{fr}_notail.npy'; b=np.load(keep) if os.path.exists(keep) else rd(f); np.save(keep,b); h,w=b.shape[:2]; a,c,s=canvas(w,h); X=lambda L:[(w/2+x-500+ (30*fr if x>700 else 0),h-1114+y) for x,y in L]
            ink(c,X([(500,560),(494,660),(500,770)]),9,(.40,.10,.05),.8)          # his spine and shoulder blades: this is a back
            for sd in(-1,1): ink(c,X([(500+sd*40,520),(500+sd*84,560),(500+sd*70,640)]),10,(.40,.10,.05),.8)
            L=X([(500,850),(580,872),(690,840),(792,742),(772,650),(842,590)]); ink(c,L,50,(.10,.03,.03),1,ends=(.02,.02)); ink(c,L,32,(.74,.13,.10),1,ends=(.02,.02)); ink(c,[(x-4,y-6) for x,y in L],8,(1.,.55,.34),.8)
            t=L[-1]; poly(c,[(t[0]-44,t[1]+14),(t[0]+34,t[1]+30),(t[0]+40,t[1]-74)],(.10,.03,.03),1.,False); poly(c,[(t[0]-26,t[1]+6),(t[0]+24,t[1]+16),(t[0]+30,t[1]-50)],(.80,.16,.11),1.,False)
            c_,al=get(a,s); put(f'{n}_{fr}.png',b[...,:3]*(1-al)+c_*al,np.maximum(b[...,3],al[...,0]))
    print('tail')
if 'fists' in what:          # only the two fists of the div: they lie OVER the belt of the man in blue
    b=rd(O+'div28.png'); h,w=b.shape[:2]; Y,X=np.mgrid[0:h,0:w].astype(np.float32); d=((X-w*.61)/(w*.21))**2+((Y-h*.055)/(h*.066))**2; b[...,3]*=np.clip((1.12-d)/.24,0,1); a,c,s=canvas(w,h)
    for k in range(8):          # eight fingers with pale claws, bent over the belt
        x=w*(.445+.043*k+(.022 if k>3 else 0)); y0=h*(.040+.005*abs(k-3.5)); y1=h*(.092-.005*abs(k%4-1.5)); poly(c,[(x-w*.013,y1+h*.004),(x+w*.013,y1+h*.004),(x-w*.002,y1+h*.026)],(.80,.68,.46),1.,False)
        P_=lambda wd,col,dx=0,al=1.:skia.Paint(AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap,StrokeWidth=wd,Color4f=skia.Color4f(*col,al)); q=skia.Path(); q.moveTo(x+3,y0); q.quadTo(x+w*.012,(y0+y1)/2,x-2,y1)
        for wd,col,dx,al in((w*.050,(.02,.015,.03),0,1.),(w*.036,(.13,.115,.17),0,1.),(w*.008,(.95,.50,.22),-w*.012,.75)): pt=P_(wd,col,al=al); pt.setStyle(skia.Paint.kStroke_Style); c.save(); c.translate(dx,0); c.drawPath(q,pt); c.restore()
    q,al=get(a,s); b[...,:3]=b[...,:3]*(1-al)+q*al; b[...,3]=np.maximum(b[...,3],al[...,0]); o=strokes(np.clip(b[...,:3],0,1).astype(np.float32),b[...,3],field(b[...,:3],2.,8.),[(5,1.8,18,.45,1,.05,.4)],3); put('div28_fists.png',o,b[...,3]); print('fists')
if 'snow' in what:
    w,h=700,1000; Y,X=np.mgrid[0:h,0:w].astype(np.float32); u=X/w*2-1; v=Y/h; n=noise(h,w,46,2); n2=noise(h,w,12,5); e=np.clip((1-np.abs(u)-.16-.10*n-.03*n2)/.16,0,1); a=e*np.clip(1.06-v*1.0+.10*n,0,1)*.96; col=np.array([.60,.70,.90])*(1-v[...,None])+np.array([.44,.42,.52])*v[...,None]; col=col*(1+.10*n[...,None]+.05*n2[...,None]); col=strokes(np.clip(col,0,1).astype(np.float32),(a>.1).astype(np.float32),np.zeros((h,w),np.float32)+.12*n,[(13,2.6,46,.55,1,.05,.22)],2)
    for sd in(-1,1):          # two lines of tracks
        for k in range(12): y=int(60+k*78); x=int(w/2+sd*46+(18 if k%2 else -18)); cv2.ellipse(col,(x,y),(17,9),0,0,360,(.30,.35,.52),-1,cv2.LINE_AA)
    put('snowroad.png',col,a); print('snow')
