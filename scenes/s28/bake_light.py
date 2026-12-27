"""s28: one light for everything (fire, from the upper left): warm rim on that side, cool dark on the other, broken softer outlines, the same gold hatching as in the painted yard.
Reads the pictures of the other bake scripts (and the men of s23, read only) and writes assets/cut/s28/lit/: head_*, front/rider/sowhead/riderface_*, tool_*, plank_*, men and fed (each twice: _a light from the left of the picture, _b from its right, for the turned ones), gate.png + leaf.png (the barn gate: Hiroshige's night snow behind a frame of old boards), div28.png (the yellow div of the Persian book turned black).
 python scenes/s28/bake_light.py [head sow tool men gate div]   (90 s; -m kit.gpuq cpu)"""
import sys,os,json,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from paint import *; from PIL import Image
C='assets/cut/s28/'; O=C+'lit/'; os.makedirs(O,exist_ok=True); what=sys.argv[1:] or 'head sow tool men gate div'.split(); F=1.25
rd=lambda f:np.asarray(Image.open(f).convert('RGBA')).astype(np.float32)/255
def put(n,rgb,a): Image.fromarray((np.dstack([np.clip(rgb,0,1),np.clip(a,0,1)])*255+.5).astype(np.uint8)).save(O+n)
bl=lambda a,s:cv2.GaussianBlur(a.astype(np.float32),(0,0),s)
def noise(h,w,s,seed): r=np.random.RandomState(seed); q=bl(r.randn(h//4+2,w//4+2),max(.6,s/4)); q=cv2.resize(q,(w,h),interpolation=cv2.INTER_CUBIC); return q/q.std()
def softline(rgb,a,k,amt,seed=0,col=(1.5,1.0,.8)):
    """the even black contour of the pen becomes brown and breaks here and there"""
    h,w=a.shape; p=rgb*a[...,None]+.30*(1-a[...,None]); l=p.mean(-1); c=cv2.morphologyEx(l,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))); d=np.clip((c-l-.05)/.16,0,1); full=cv2.morphologyEx(p,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))); m=np.clip(amt+.28*noise(h,w,22,seed),.1,.95)*d; return rgb*(1-m[...,None])+full*m[...,None]*np.array([.95,.86,.78])
def relit(rgb,a,r,side=-1,warm=.75,cool=.60,rim=1.,keep=None):
    """r = how round (px). side -1: fire on the left"""
    pad=int(r*2.5); A=np.pad(a,pad); q=bl(A,r); gx,gy=cv2.Sobel(q,cv2.CV_32F,1,0),cv2.Sobel(q,cv2.CV_32F,0,1); s=r*1.1; nx,ny=-gx*s,-gy*s; k=(nx*side*.76+ny*-.65)[pad:-pad,pad:-pad]; thin=bl(A,max(2.,r*.16)); ex,ey=cv2.Sobel(thin,cv2.CV_32F,1,0),cv2.Sobel(thin,cv2.CV_32F,0,1); e=np.clip(((-ex*side*.76+ey*.65)*max(2.,r*.16)*1.2)[pad:-pad,pad:-pad],0,1); u=np.clip(k,-1,1)
    if keep is not None: u=u*(1-keep); e=e*(1-keep)
    up,dn=np.clip(u,0,1)[...,None],np.clip(-u,0,1)[...,None]; o=rgb*(1+up*warm*np.array([1.0,.62,.22])); o=o*(1-dn*(1-np.array([cool*.80,cool*.82,cool*1.12]))); l=rgb.mean(-1,keepdims=True); return o+e[...,None]*rim*np.array([1.0,.60,.20])*(.20+.8*l)
def planes(rgb,a,g,dy):
    """broad quiet planes of flesh instead of hair all over; the fine strokes stay round eyes, nose and lips, the ink lines stay everywhere"""
    p=(rgb*a[...,None]+.35*(1-a[...,None])).astype(np.float32); q=cv2.resize(p,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
    for sc in(.16,.12,.10): q=cv2.bilateralFilter(q,19,sc,8)
    q=cv2.resize(q,(p.shape[1],p.shape[0]),interpolation=cv2.INTER_LINEAR); d=p-q; l=-d.mean(-1); line=np.clip((bl(l,1.)-.075)/.09,0,1); f=np.clip(g(770,500+dy,330,95,4)+.8*g(740,640+dy,400,60,4),0,1)*.55; k=np.clip(.16+line+f,0,1)[...,None]; return np.clip(q+d*k,0,1)
def gold(rgb,a,sp,wd,ln,al,seed=0): return strokes(np.clip(rgb,0,1).astype(np.float32),a,field(rgb,3.,18.),[(sp,wd,ln,al,2,.03,.42)],seed)
if 'head' in what:
    J=json.load(open(C+'head.json')); T={n:rd(C+f'head_{n}.png') for n in J['box']}
    def full(n):          # on one common board, so that the eyes of one state can sit over the mouth of another
        x,y,w,h=J['box'][n]; b=np.zeros((1760,1840,4),np.float32); q=T[n]; b[y:y+h,x:x+w]=q[:h,:w]; return b
    Bd={n:full(n) for n in T}; Y,X=np.mgrid[0:1760,0:1840].astype(np.float32); vx,vy=X/F,Y/F; g=lambda x,y,a,b,p=2.:np.exp(-(np.abs((vx-x)/a)**p+np.abs((vy-y)/b)**p))
    # chewing: the eyes are wide open and think about the taste (before: heavy lids, one could not say chewing or sleeping)
    def mix(top,low): d=J['box'][low][1]-J['box'][top][1]; m=np.clip((vy-600-d/F)/40,0,1)[...,None]; a=np.roll(Bd[top],d,0); a[d:]=0 if d<0 else a[d:]; a[:max(d,0)]=0; return a*(1-m)+Bd[low]*m          # the top of the head sinks when the mouth shuts
    Bd['tasteR'],Bd['tasteL']=mix('right','chewR'),mix('look','chewL'); Bd['swallow']=mix('open','gulp'); Bd['inhale']=mix('gulp','open')          # eyes shut, mouth wide: he is going to sneeze
    J['box'].update(tasteR=J['box']['chewR'],tasteL=J['box']['chewL'],swallow=J['box']['gulp'],inhale=J['box']['open'])
    eyes=np.clip(g(630,478,84,62,4)+g(910,478,84,62,4),0,1); box={}
    vol=np.clip((vx-560)/760,0,1)**1.2          # broad light: the left half in the fire, the right half falls into cool dark
    for n,b in Bd.items():
        a=b[...,3]; rgb=planes(b[...,:3].copy(),a,g,(J['box'][n][1]-J['box']['open'][1])/F); rgb=softline(rgb,a,15,.55,3)
        vy=Y/F-(J['box'][n][1]-J['box']['open'][1])/F; eyes=np.clip(g(630,478,84,62,4)+g(910,478,84,62,4),0,1)
        occ=.50*g(740,372,330,34)*(vy>352)+.42*np.clip(g(630,478,120,86)+g(910,478,120,86),0,1)+.34*g(770,560,120,34)+.30*g(735,1120,520,90)+.55*g(1235,520,70,130)+.45*g(190,520,60,130)
        lit=1+.34*g(560,560,190,170)+.30*g(770,455,70,90)+.26*g(600,230,170,130)+.22*g(560,1050,190,40); k=1-eyes*.85; sh=1-(1-np.array([.50,.47,.62]))*(vol*k)[...,None]; sh=sh*(1-np.clip(occ*k,0,.72)[...,None]*np.array([.82,1.,.92])); rgb=rgb*sh*(1+((lit-1)*k)[...,None]*np.array([1.05,.80,.42])); rgb=relit(np.clip(rgb,0,1.4),a,70,-1,.45,.62,1.1,eyes); rgb=gold(rgb,a*(1-np.clip(eyes*1.6,0,1)),19,2.2,30,.22,4); ys,xs=np.where(a>.01); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; put(f'head_{n}.png',rgb[y0:y1,x0:x1],a[y0:y1,x0:x1]); box[n]=[int(x0),int(y0),int(x1-x0),int(y1-y0)]
    json.dump(dict(J,box=box),open(O+'head.json','w')); print('head',len(box))
if 'sow' in what:
    for n,r in(('front',90),('sowhead',100),('rider',46)):
        for fr in(0,1):
            b=rd(C+f'{n}_{fr}.png'); a=b[...,3]; h,w=a.shape; Y,X=np.mgrid[0:h,0:w].astype(np.float32); keep=np.zeros_like(a)
            if n=='sowhead': keep=np.clip(sum(np.exp(-(((X-(x-850+w/2))/120)**4+((Y-(555+h-1480-(26 if h>1440 else 0)*0))/115)**4)) for x in(590,1110)),0,1)
            rgb=softline(b[...,:3],a,17 if n!='rider' else 13,.60,fr+1); rgb=relit(rgb,a,r,-1,.55,.50,1.2,keep*.8); rgb=rgb*(1-.38*np.clip((Y/h-.55)/.45,0,1)*(n=='front'))[...,None]; rgb=gold(rgb,a*(1-keep),12,2.,32,.45,fr); put(f'{n}_{fr}.png',rgb,a)
            if n=='rider':          # the same with his face turned round over his shoulder: he sees where she is running
                g_=rgb.copy(); c0,cv,s0=canvas(w,h); cx=w/2; q=np.where(a[:, w//2-60:w//2+60].max(1)>.5)[0]; T0=h-1108-6; hy=T0+(36*.4 if fr else 0)
                P=lambda L:[(cx+x-500,y+hy) for x,y in L]
                poly(cv,P([(500,236),(590,262),(622,318),(596,392),(500,424),(404,392),(378,318),(410,262)]),(.86,.40,.20),.75,True,14)
                for sd in(-1,1):
                    e=P([(500+sd*52,300)])[0]; poly(cv,[(e[0]-40,e[1]),(e[0]-22,e[1]-34),(e[0]+16,e[1]-36),(e[0]+40,e[1]-4),(e[0]+22,e[1]+30),(e[0]-20,e[1]+30)],(.97,.88,.52)); poly(cv,[(e[0]-9,e[1]-12),(e[0]+9,e[1]-12),(e[0]+9,e[1]+10),(e[0]-9,e[1]+10)],(.05,.02,.03)); ink(cv,[(e[0]-40,e[1]),(e[0]-22,e[1]-34),(e[0]+16,e[1]-36),(e[0]+40,e[1]-4),(e[0]+22,e[1]+30),(e[0]-20,e[1]+30),(e[0]-40,e[1])],6,ends=(.02,.02)); ink(cv,[(e[0]-sd*30,e[1]-62),(e[0],e[1]-58),(e[0]+sd*44,e[1]-34)],11)
                poly(cv,P([(440,362),(500,348),(560,362),(548,424),(500,440),(452,424)]),(.10,.02,.03)); [poly(cv,P([(x-9,358),(x+9,358),(x,384)]),(.95,.88,.66),1.,False) for x in(462,486,514,538)]; ink(cv,P([(440,362),(500,348),(560,362),(548,424),(500,440),(452,424),(440,362)]),6,ends=(.02,.02)); ink(cv,P([(480,330),(500,344),(520,330)]),6)
                g_=on(g_,c0,s0); put(f'riderface_{fr}.png',g_,a)
    print('sow')
if 'tool' in what:
    for f in glob.glob(C+'tool_*.png'):
        b=rd(f); a=b[...,3]; rgb=softline(b[...,:3],a,9,.45,2); put(os.path.basename(f),relit(rgb,a,26,-1,.6,.55,1.),a)
    for i in range(4):
        b=rd(f'assets/plates/s28/plank_{i}.png'); a=b[...,3]; h,w=a.shape; rgb=softline(b[...,:3],a,7,.6,i)*(1+.16*noise(h,w,14,i)[...,None])*np.array([1.05,.92,.76]); rgb=gold(rgb,a,7,1.6,46,.5,i); put(f'plank_{i}.png',relit(rgb,a,12,-1,.5,.55,.8),a)
    print('tool')
if 'men' in what:
    for f in glob.glob('assets/cut/s23/men/*.png')+glob.glob('assets/cut/s23/live/fed_p*.png'):
        b=rd(f); a=b[...,3]
        for t,sd in(('a',-1),('b',1)): put(os.path.basename(f)[:-4]+f'_{t}.png',relit(b[...,:3],a,38,sd,.55,.62,1.15),a)
    print('men')
if 'gate' in what:
    im=np.asarray(Image.open('research/raw/s28/kanbara_snow.jpg').convert('RGB')).astype(np.float32)/255; c=im[372:900,846:1216]          # the big house in the snow; no letters in this part
    c=cv2.resize(c,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC); q=bl(c,1.6); c=np.clip(c+(c-q)*.8,0,1); h,w=c.shape[:2]; l=c.mean(-1,keepdims=True); n=np.clip((l-.12)/.72,0,1)**1.35; c=np.array([.030,.045,.10])*(1-n)+np.array([.50,.59,.70])*n; Y,X=np.mgrid[0:h,0:w].astype(np.float32)
    win=np.clip(np.exp(-(((X-(1000-846)*1.6)/((130)*1.6))**6+((Y-(692-372)*1.6)/(46*1.6))**6)),0,1)*np.clip((.62-l[...,0])/.25,0,1); c=c+win[...,None]*np.array([1.0,.55,.14])*.85; c=c+bl(win,34)[...,None]*np.array([.55,.28,.07])*.8
    W,H=w+150,h+96; b=np.zeros((H,W,3),np.float32); al=np.zeros((H,W),np.float32); b[80:80+h,75:75+w]=c; al[80:80+h,75:75+w]=1; r=np.random.RandomState(4)
    ed=np.minimum(np.minimum(X,w-X),Y)/60.; b[80:80+h,75:75+w]*=(.35+.65*np.clip(ed,0,1))[...,None]          # the depth of the frame lies in shadow
    a,cv,s=canvas(W,H)
    def beam(x0,y0,x1,y1,seed):
        base=np.array([.34,.23,.15]); poly(cv,[(x0,y0),(x1,y0+4),(x1-3,y1),(x0+3,y1-3)],base,1.,False); v=(y1-y0)>(x1-x0); r=np.random.RandomState(seed); n=70
        for k in range(n):
            col=base*(1.7 if k%3==0 else .45 if k%3==1 else 1.25); L=r.uniform(.2,.6)
            if v: x=r.uniform(x0+3,x1-3); y=r.uniform(y0,y1-(y1-y0)*L); ink(cv,[(x,y),(x+r.uniform(-4,4),y+(y1-y0)*L/2),(x,y+(y1-y0)*L)],r.uniform(1.6,3.6),col,.6,k)
            else: y=r.uniform(y0+3,y1-3); x=r.uniform(x0,x1-(x1-x0)*L); ink(cv,[(x,y),(x+(x1-x0)*L/2,y+r.uniform(-4,4)),(x+(x1-x0)*L,y)],r.uniform(1.6,3.6),col,.6,k)
        for q in([(x0,y0),(x1,y0+4)],[(x1,y0+4),(x1-3,y1)],[(x0,y0),(x0+3,y1-3)]): ink(cv,[q[0],((q[0][0]+q[1][0])/2+2,(q[0][1]+q[1][1])/2),q[1]],6,seed=seed)
    beam(16,40,78,H-6,1); beam(W-78,40,W-16,H-6,2); beam(2,22,W-2,84,3); b=on(b,a,s); al=np.maximum(al,get(a,s)[1][...,0]); put('gate.png',relit(b,al,30,-1,.4,.7,.6),al); print('gate',W,H)
    P=[rd(O+f'plank_{i}.png') if os.path.exists(O+f'plank_{i}.png') else rd(f'assets/plates/s28/plank_{i}.png') for i in range(4)]; Lh,Lw=int(h*1.0),int(w/2+10); L=np.zeros((Lh,Lw,4),np.float32); m=5
    for k in range(m):
        p=np.rot90(P[k%4],1 if k%2 else 3); ww=Lw/m; p=cv2.resize(p,(int(ww+6),Lh)); x=int(k*ww); x1=min(Lw,x+p.shape[1]); p=p[:,:x1-x]; a_=p[...,3:]; t=(1.05,.82,.95,.74,1.)[k]; L[:,x:x1,:3]=L[:,x:x1,:3]*(1-a_)+p[...,:3]*a_*t; L[:,x:x1,3:]=np.maximum(L[:,x:x1,3:],a_)
    for y in(.16,.80):
        p=cv2.resize(P[1],(Lw-8,58)); y0=int(y*Lh); a_=p[...,3:]; L[y0+10:y0+68,8:Lw,:3]*=1-.5*a_[:,:Lw-8]; L[y0:y0+58,4:Lw-4,:3]=L[y0:y0+58,4:Lw-4,:3]*(1-a_)+p[...,:3]*a_*1.12
    put('leaf.png',L[...,:3]*np.array([.92,.80,.66]),L[...,3])
if 'div' in what:
    b=rd('assets/cut/demons3/div_yellow_lifter.png'); rgb,a=b[...,:3],b[...,3]; h,w=a.shape; l=rgb.mean(-1,keepdims=True); mx,mn=rgb.max(-1),rgb.min(-1); red=np.clip((rgb[...,0]-1.55*rgb[...,1]-.03)/.10,0,1); Y,X=np.mgrid[0:h,0:w].astype(np.float32)/np.array([h])
    belt=((Y>.50)&(Y<.68)).astype(np.float32); belt=bl(belt,3); yel=np.clip((mx-mn)/np.maximum(mx,.01)*1.6-.4,0,1)*np.clip((l[...,0]-.30)/.2,0,1); q=bl(l[...,0],1.2)[...,None]; dark=np.array([.052,.050,.075])+np.clip((q-.20)/.62,0,1)**1.4*np.array([.24,.23,.32]); keep=np.clip(np.maximum(red,belt),0,1)[...,None]; o=dark*(1-keep)+rgb*np.array([1.15,.92,.70])*keep; e=cv2.erode(a,np.ones((9,9))); a2=np.clip(bl(cv2.erode((a>.5).astype(np.float32),np.ones((13,13))),1.),0,1)          # the pale paper rim goes
    s=cv2.resize(np.dstack([o*a2[...,None],a2]),None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC); A=np.clip(s[...,3],0,1); o=np.clip(s[...,:3]/np.maximum(s[...,3:],.02),0,1); o=strokes(o.astype(np.float32),A,field(o,2.,10.),[(6,2.,22,.45,1,.05,.5)],3); c0,cv,s0=canvas(o.shape[1],o.shape[0]); o=relit(o,A,44,-1,1.6,.55,1.6)
    for x,y in((345,385),(436,380)):          # his eyes: the only bright thing in the black face
        poly(cv,[(x-34,y+2),(x-12,y-22),(x+16,y-22),(x+34,y),(x+14,y+18),(x-14,y+18)],(1.,.80,.22)); poly(cv,[(x-9,y-14),(x+5,y-14),(x+6,y+10),(x-8,y+10)],(.05,.01,.02)); ink(cv,[(x-36,y+2),(x-12,y-24),(x+16,y-24),(x+36,y)],7,(.02,.01,.02),1)
    o=on(o,c0,s0); put('div28.png',o,A); print('div',o.shape)
