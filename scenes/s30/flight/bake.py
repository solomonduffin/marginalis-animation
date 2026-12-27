"""Bakes for the flight (s30, shot 5a): python scenes/s30/flight/bake.py [ground|flames|snow|cards]. Writes assets/plates/s30/. Nothing here is drawn by hand: flames = Cloisters Apocalypse (second trumpet), grounds = the paintings of s02, s21, s22, s24 and Bosch."""
import sys,os,json,numpy as np,cv2
from PIL import Image
Image.MAX_IMAGE_PIXELS=None; cv2.setNumThreads(4)
O='assets/plates/s30/'; what=sys.argv[1:] or ['flames','snow','ground','cards']
L=lambda p:np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)
def save(n,a): Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(O+n)
def over(a,b):      # b over a, both straight rgba 0..255
    al=b[...,3:]/255; ao=al+a[...,3:]/255*(1-al); rgb=(b[...,:3]*al+a[...,:3]*(a[...,3:]/255)*(1-al))/np.maximum(ao,1e-4); return np.dstack([rgb,ao*255])
def trim(a,m=4):
    ys=np.flatnonzero((a[...,3]>8).any(1)); xs=np.flatnonzero((a[...,3]>8).any(0)); return np.pad(a[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1],((m,m),(m,m),(0,0)))
if 'flames' in what:
    a=L('research/raw/heavenhell/cloisters_second_trumpet.jpg'); a=a[350:890,1180:2080]; hsv=cv2.cvtColor(a[...,:3].astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.float32); s=hsv[...,1]; h=hsv[...,0]
    k=np.clip((s-88)/50,0,1)*((h<24)|(h>170)); k=cv2.morphologyEx(k.astype(np.float32),cv2.MORPH_CLOSE,np.ones((5,5))); n,lab,st,_=cv2.connectedComponentsWithStats((k>.4).astype(np.uint8)); big=np.isin(lab,[i for i in range(1,n) if st[i,4]>500]); k=k*cv2.dilate(big.astype(np.uint8),np.ones((3,3))); k=cv2.GaussianBlur(k,(0,0),.8)
    k[:, :26]=0      # the angel's scroll at the left
    for x in range(k.shape[1]):      # the wavy edge of the cloud runs over the whole width above the fire: it is the first thing in each column
        r=np.flatnonzero(k[:,x]>.25)
        if len(r): j=r[0]; e=j; 
        else: continue
        while e<k.shape[0] and k[e,x]>.25 and e-j<34: e+=1
        k[:e+3,x]=0
    k=cv2.GaussianBlur(k,(0,0),.7); f=np.dstack([a[...,:3],k*255]); save('flame_all.png',trim(f)); f=trim(f); H,W=f.shape[:2]; print(W,H)
    # little hills of fire: each column is pushed down towards the sides, so that the painter's tongues end in points everywhere and nothing is cut straight
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    for i,(x0,x1,pw,sk) in enumerate([(0,.46,1.7,-.12),(.18,.58,2.2,.10),(.40,.84,1.8,-.06),(.55,1.,1.8,.14),(0,1.,2.6,0.),(.30,.52,1.5,.0)]):
        g=f[:,int(x0*W):int(x1*W)].copy(); h,w=g.shape[:2]; X=np.linspace(-1,1,w); c=np.abs(X-sk)/(1+np.abs(sk)*np.sign(X*-sk+1e-6)); wob=.10*np.sin(X*9+i*2)+.07*np.sin(X*23+i); d=h*(.98*np.abs(c)**pw+np.abs(wob)*.8); my=(np.arange(h)[:,None]-d[None]).astype(np.float32); mx=np.repeat(np.arange(w)[None],h,0).astype(np.float32)
        g=cv2.remap(g,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); g[...,3]*=np.clip((h*.985-np.arange(h)[:,None])/(h*.20),0,1); save(f'flame{i}.png',trim(g))
if 'snow' in what:
    P='assets/plates/s24/'
    for n in('oak','ltree'): b=L(P+n+'.png'); s=L(P+f's2_{n}.png'); s[...,3]*=.9; s[...,:3]=np.array([225,232,240]); c=over(b,s); hh=c.shape[0]; r=np.random.RandomState(3); nz=cv2.resize(r.rand(40,60).astype(np.float32),(c.shape[1],hh)); nz=nz*.6+.4*cv2.resize(r.rand(260,300).astype(np.float32),(c.shape[1],hh)); yy=np.arange(hh)[:,None]/(hh*.20); c[...,3]*=np.clip((yy-nz)*6,0,1); save(f'w_{n}.png',c)      # no flat cut at the top: the crown thins out in twigs
    b=L(P+'house_open.png'); s=L(P+'s2_house.png'); r=L(P+'room.png'); J={n:json.load(open(P+n+'.json')) for n in('house','room','lit')}
    al=s[...,3:]/255; s[...,:3]=np.array([205,214,228])*(.75+.25*s[...,:3].mean(-1,keepdims=True)/255); s[...,3]*=.92; c=over(b,s)
    warm=np.zeros_like(c); l=L(P+'lit2.png'); j=J['lit']; y,x=int(j['y']-J['house']['y']),int(j['x']-J['house']['x']); hh,ww=l.shape[:2]; yy0=max(0,y); print('lit',x,y,l.shape,J)
    if 0<=y<c.shape[0]-hh and 0<=x<c.shape[1]-ww: warm[y:y+hh,x:x+ww]=l
    back=np.zeros_like(c); back[...,:3]=(255,170,60); door=np.zeros(c.shape[:2],np.uint8); inside=(b[...,3]<30); lab=cv2.connectedComponents(inside.astype(np.uint8))[1]; edge=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]])); 
    for i in np.unique(lab):
        if i and i not in edge and (lab==i).sum()>2000: door|=(lab==i).astype(np.uint8)
    back[...,3]=cv2.dilate(door,np.ones((7,7)))*255; c=over(back,c); c=over(c,warm); save('w_house.png',c)
    bg=L(P+'bg2.png'); s=L(P+'s2_bg.png'); print('s2_bg',s[1800:2000,2000:2200].mean((0,1)),bg[1800:2000,2000:2200].mean((0,1)))
if 'ground' in what:
    def tile(a,n=2048,rot=False,flat=1.):
        a=a[...,:3]; 
        if rot: a=np.rot90(a)
        a=cv2.resize(a,(n,n),interpolation=cv2.INTER_AREA if a.shape[0]>n else cv2.INTER_CUBIC); lo=cv2.GaussianBlur(a,(0,0),n/9.); return np.clip(a-flat*(lo-lo.mean((0,1))),0,255)
    G=[]
    w=L('assets/plates/s21/water8.png')[840:1460,900:2700]; G.append(('water',tile(w)))
    m=L('assets/plates/s22/land2.png'); G.append(('hay',tile(m[860:1560,1000:2950])))
    P='assets/plates/s24/'; b=L(P+'bg2.png')[1560:2340,500:2500]; s=L(P+'s2_bg.png')[1560:2340,500:2500]; lum=b[...,:3].mean(-1,keepdims=True)/255; al=s[...,3:]/255; snow=np.array([214,222,236])*(.62+.38*np.clip(lum*1.5,0,1)); k=np.clip(al*1.25,0,1)*np.clip(1.25-np.clip(.42-lum,0,1)*2.4,0,1); G.append(('snow',tile(b[...,:3]*(1-k)+snow*k)))
    G.append(('field',tile(L('assets/plates/s02/field3.png')[90:540,60:1900],rot=True)))
    G.append(('meadow',tile(L('assets/plates/s02/meadow2.png')[430:800,900:4200])))
    G.append(('hell',tile(L('assets/plates/hell3/near_left.png')[640:1240,40:1250])))
    np.save(O+'ground.npy',np.stack([np.dstack([g,np.full(g.shape[:2],255.)]).astype(np.uint8) for _,g in G])); json.dump([n for n,_ in G],open(O+'ground.json','w'))
    save('_ground_check.jpg',np.hstack([cv2.resize(g,(512,512)) for _,g in G]))

if 'cards' in what:
    sys.path[:0]=['.','scenes/t_villagers']
    from kit.puppet import Puppet
    from kit.motion import add
    import glob
    class Paint:
        """a stage without a graphics card: puts pieces on one canvas"""
        def __init__(s,w,h): s.a=np.zeros((h,w,4),np.float32); s.c={}; s.edge=0
        def tex(s,p): return p
        def sprite_m(s,p,M,z=0,**k):
            if p not in s.c: b=L(p); b[...,:3]*=b[...,3:]/255; s.c[p]=b
            q=cv2.warpAffine(s.c[p],np.asarray(M)[:2].astype(np.float64),(s.a.shape[1],s.a.shape[0]),flags=cv2.INTER_AREA if False else cv2.INTER_LINEAR); s.a=q+s.a*(1-q[...,3:]/255)
        def out(s): a=s.a.copy(); a[...,:3]=a[...,:3]/np.maximum(a[...,3:]/255,1e-3); return trim(a)
    # the boat of May with all its people, as painted
    C='assets/cut/s21/'; J=lambda n:json.load(open(C+n+'.json'))
    S=Paint(2840,1490); T=lambda x,y,s=1.:np.array([[s,0,x],[0,s,y],[0,0,1.]])
    for n in 'stern hoops8 hedge orange_sh boat oar boatman8 #head flut sleeve blue_head jug lady_hand lady_head bow'.split():
        if n=='#head': S.sprite_m(C+'new_head.png',T(2168-88*.8,892-.8*(J('new_head')['h']-52),.8)); continue
        j=J(n); S.sprite_m(C+n+'.png',T(j['x'],j['y']))
    save('c_boat.png',S.out())
    S=Paint(1400,900)
    for n in 'horse1c rider2b horse2_head horse1_head rider1b r1_head'.split():
        if os.path.exists(C+n+'.json'): j=J(n); S.sprite_m(C+n+'.png',T(j['x'],j['y']-200))
    save('c_riders.png',S.out())
    # the mower in red with his scythe, the second mower, the hay cart
    D='assets/cut/s22/'; o=json.load(open(D+'parts.json')); R=lambda n:json.load(open(D+'raw/'+n+'.json'))['origin']
    for out,ns in (('c_red',['raw/red','raw/red_scythe','raw/red_blade']),('c_second',['raw/blu_scythe','raw/right','raw/blu_blade']),('c_cart',['raw/hay','raw/brown','raw/white','raw/man']),('c_raker',['raw/raker'])):
        S=Paint(3300,1700)
        for n in ns: S.sprite_m(D+n+'.png',T(*(R(n[4:]) if os.path.exists(D+n+'.json') else o[n])))
        save(out+'.png',S.out())
    import moves as vm
    CA='assets/cut/cast/'
    for n in 'vil_green vil_redlady vil_yellow vil_orange vil_redhood vil_pilgrim vil_bluelady vil_rosegown vil_pointer vil_overseer'.split():
        for k,t in enumerate((.0,.25)):
            S=Paint(1000,1000); Pp=Puppet(S,CA+n); q=vm.VWALK(Pp,t,860,rate=2.,ph=.3,amp=1.5); q.update(Pp.rig.get('up',{}) if k else {}); Pp.draw(500,950,860,t=t,pose=q,face='scared' if k==0 else 'shock',seed=4); save(f'v_{n[4:]}{k}.png',S.out())
    for n,f,q in(('worrier','happy',dict(wingL=16,wingR=-10)),('laundry','happy',{}),('sewer','happy',{}),('stocking','angry',{}),('neck',None,{}),('sulker','angry',{}),('whome',None,{}),('giant','angry',{}),('sitter','happy',{}),('cloak_one',None,{}),('div','angry',{}),('oni','angry',{}),('wolf',None,{}),('mask_lady',None,{})):
        S=Paint(1300,1300); Pp=Puppet(S,CA+n); Pp.draw(650,1200,1000,t=0,pose=q,face=f,seed=4); save(f'd_{n}.png',S.out())

if 'fence' in what:      # the wattle fence of July, with its gate
    a=L('assets/plates/s22/land2.png'); o=json.load(open('assets/cut/s22/parts.json')); y0=0
    P_=a[640:792,1000:2560]; r,g,b=P_[...,0],P_[...,1],P_[...,2]; k=np.clip((112-g)/26,0,1)*np.clip((r-g+38)/14,0,1); k=np.maximum(k,cv2.GaussianBlur(k,(0,0),2.2)*1.25); xx=np.arange(P_.shape[1])[None]/P_.shape[1]; yy=np.arange(P_.shape[0])[:,None]; k=np.clip(k,0,1)*np.clip((146-yy)/12,0,1); q=P_.copy(); q[...,3]=k*255; save('fence.png',trim(q))
if 'bridge' in what:      # the bridge of May built whole: his painted stones laid in courses, own arches, own ink. Two halves of 2048
    import skia,math
    g=np.random.default_rng(7); src=L('assets/cut/s21/bridge.png')[...,:3].astype(np.float32); W_,H_=4096,1010; acc=np.zeros((H_,W_,3),np.float32); ws=np.zeros((H_,W_,1),np.float32)
    boxes=[(660,30,140,120),(810,60,130,120),(500,60,130,140),(270,70,190,110),(960,40,150,70),(680,290,240,100),(290,330,130,130),(480,280,120,150)]
    for y in range(-60,H_,92):
        for x in range(-100,W_,150):
            bx,by,bw,bh=boxes[int(g.integers(len(boxes)))]; pw,ph=int(bw*1.5),int(bh*1.5); q=cv2.resize(src[by:by+bh,bx:bx+bw],(pw,ph),interpolation=cv2.INTER_LANCZOS4); q=q[:,::-1] if g.random()<.5 else q; q=q-(q.mean((0,1))-np.array([112,104,98]))*.8
            wy=np.minimum(np.arange(ph)+1,np.arange(ph)[::-1]+1)[:,None]/30.; wx=np.minimum(np.arange(pw)+1,np.arange(pw)[::-1]+1)[None]/30.; w=(np.clip(wx,0,1)*np.clip(wy,0,1))[...,None]*(.3+g.random()); x0,y0=x+int(g.integers(-20,20)),y+int(g.integers(-14,14)); a0,b0=max(0,x0),max(0,y0); a1,b1=min(W_,x0+pw),min(H_,y0+ph)
            if a1<=a0 or b1<=b0: continue
            s_=(slice(b0,b1),slice(a0,a1)); k_=(slice(b0-y0,b1-y0),slice(a0-x0,a1-x0)); acc[s_]+=q[k_]*w[k_]; ws[s_]+=w[k_]
    st=np.clip(acc/np.maximum(ws,1e-3),0,255); st=np.clip((st-105)*1.25+112,0,255)*np.array([1.04,1.,.95])
    top=lambda x:150-120*math.exp(-((x-2048)/1300)**2)+3*math.sin(x*.013); arches=[(2048,900,760),(640,330,470),(3456,330,470)]      # middle, half width, height
    P=skia.Path(); P.moveTo(0,H_); [P.lineTo(x,top(x)) for x in range(0,W_+1,32)]; P.lineTo(W_,H_); P.close(); Ar=[]
    for cx,hw,hh in arches: A=skia.Path(); A.moveTo(cx-hw,H_+5); A.lineTo(cx-hw,H_-hh*.35); A.cubicTo(cx-hw,H_-hh*1.02,cx-hw*.45,H_-hh*1.06,cx,H_-hh*1.06); A.cubicTo(cx+hw*.45,H_-hh*1.06,cx+hw,H_-hh*1.02,cx+hw,H_-hh*.35); A.lineTo(cx+hw,H_+5); A.close(); Ar.append(A)
    sf=skia.Surface(W_,H_); c=sf.getCanvas(); ink=lambda w,a=1.:skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,Color4f=skia.Color4f(.12,.08,.08,a),StrokeCap=skia.Paint.kRound_Cap)
    m=skia.Surface(W_,H_); mc=m.getCanvas(); mc.drawPath(P,skia.Paint(AntiAlias=True,Color=skia.ColorWHITE)); [mc.drawPath(A,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kClear)) for A in Ar]; al=m.makeImageSnapshot().toarray()[...,3].astype(np.float32)/255
    for j in range(24):
        y=60+j*42; pts=[(x,y+top(x)*.62-60+4*math.sin(x*.02+j)) for x in range(0,W_+1,40)]
        for a,b in zip(pts[:-1],pts[1:]):
            if g.random()<.86: c.drawLine(*a,*b,ink(1.6+1.8*g.random(),.62))
        x=g.random()*120
        while x<W_: q=y+top(x)*.62-60; c.drawLine(x,q+3,x+3,q+39,ink(2.,.55)); x+=70+90*g.random()
    for i in range(1500):      # shading by hatching below the parapet and on the piers
        x=g.random()*W_; y=top(x)+88+abs(g.normal())*50; c.drawLine(x,y,x+16,y+26,ink(1.6,.45))
    pr=skia.Path(); pr.moveTo(0,top(0)+74); [pr.lineTo(x,top(x)+74) for x in range(0,W_+1,32)]; c.drawPath(pr,ink(9)); c.drawPath(P,ink(13))
    for A,(cx,hw,hh) in zip(Ar,arches):
        c.drawPath(A,ink(15)); pm=skia.PathMeasure(A,False); ln=pm.getLength(); d=0
        while d<ln:
            po,tn=pm.getPosTan(d); nx,ny=tn.y(),-tn.x(); c.drawLine(po.x(),po.y(),po.x()+nx*62,po.y()+ny*62,ink(4,.9)); d+=40+10*g.random()
        for off in(62,): e=skia.Path(); n_=int(ln/20); pts=[pm.getPosTan(i*20.) for i in range(n_)]; e.moveTo(pts[0][0].x()+pts[0][1].y()*off,pts[0][0].y()-pts[0][1].x()*off); [e.lineTo(q.x()+r.y()*off,q.y()-r.x()*off) for q,r in pts]; c.drawPath(e,ink(5,.9))
    L4=sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32); la=L4[...,3:]/255; rgb=st*(1-la)+np.array([30,20,20])*la; out=np.dstack([rgb,al*255]).clip(0,255).astype(np.uint8); save('bridge_l.png',out[:,:2060]); save('bridge_r.png',out[:,2036:])
if 'fence' in what:      # drawn by us, sharp however near we come: a woven fence of July, broken in places
    import skia,math
    g=np.random.default_rng(3); W_,H_=2048,330; sf=skia.Surface(W_,H_); c=sf.getCanvas(); hue=[(.45,.33,.17),(.36,.27,.14),(.52,.41,.22),(.40,.35,.18)]
    def tw(p,w,col):
        path=skia.Path(); path.moveTo(*p[0]); [path.lineTo(*q) for q in p[1:]]
        for ww,cc in((w+4,(.10,.06,.03)),(w,col),(w*.3,tuple(min(1,q*1.5) for q in col))): c.drawPath(path,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=ww,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join,Color4f=skia.Color4f(*cc,1)))
    ps=[30+i*83+g.integers(-8,8) for i in range(25)]
    for back in(1,0):
        for j in range(13):
            y=92+j*17; x=0; 
            while x<W_:
                ln=int(200+300*g.random()); col=hue[int(g.integers(4))]
                if g.random()<.9 and ((j&1)==back): tw([(x+i*14,y+5*math.sin((x+i*14)/83*math.pi+j*math.pi)+2*math.sin(i*.9+j)) for i in range(ln//14)],9,col)
                x+=ln-12
        if back: [tw([(x,H_),(x+g.integers(-6,6),40+30*g.random())],15,hue[1]) for x in ps]
    save('fence.png',trim(sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)))
if 'trunk' in what:      # winter trunks that pass close by the lens: drawn by us at full size, snow on the weather side
    import skia,math
    for kk in(0,1):
        g=np.random.default_rng(20+kk); W_,H_=1100,2030; sf=skia.Surface(W_,H_); c=sf.getCanvas(); ed=lambda y,sd:(W_/2+sd*(118+34*math.exp(-y/160.)+150*math.exp(-(H_-y)/110.)+12*math.sin(y*.011+sd+kk)+7*math.sin(y*.037+2*sd))+46*math.sin(y*.0019+kk*2))
        def line(p,w,col,a=1.):
            q=skia.Path(); q.moveTo(*p[0]); [q.lineTo(*r) for r in p[1:]]; c.drawPath(q,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join,Color4f=skia.Color4f(*col,a)))
        def branch(x,y,an,ln,w,d):
            p=[(x,y)]; 
            for i in range(9): an+=g.normal()*.13-.03*math.copysign(1,math.cos(an)); x+=math.cos(an)*ln/9; y+=math.sin(an)*ln/9; p.append((x,y))
            line(p,w+7,(.07,.06,.08)); line(p,w,(.27,.23,.21)); line([(a,b-w*.36) for a,b in p],max(2,w*.34),(.86,.91,.98))
            if d: [branch(*p[int(g.integers(3,9))],an+s_*(.5+.4*g.random()),ln*.6,w*.5,d-1) for s_ in(-1,1,-1)]
        for i in range(5): y=120+i*210+60*g.random(); sd=-1 if (i+kk)%2 else 1; branch(ed(y,sd)-sd*30,y,(-.45 if sd>0 else math.pi+.45)-.2*sd*g.random(),330+120*g.random(),30-3*i,2)
        P=skia.Path(); P.moveTo(ed(0,-1),0); [P.lineTo(ed(y,-1),y) for y in range(0,H_+1,16)]; [P.lineTo(ed(y,1),y) for y in range(H_,-1,-16)]; P.close(); c.drawPath(P,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.30,.25,.22,1))); c.save(); c.clipPath(P,True)
        for i in range(520):
            v=g.random(); y=g.random()*H_; ln=60+170*g.random(); f=lambda yy:ed(yy,-1)+(ed(yy,1)-ed(yy,-1))*v+5*math.sin(yy*.05+i); sh=abs(v-.42); col=(.50,.43,.36) if g.random()<.30 and sh<.3 else (.10,.08,.08); line([(f(yy),yy) for yy in np.linspace(y,y+ln,8)],1.6+4.5*g.random()*(.5+sh),col,.85)
        for i in range(900): v=.62+.38*g.random(); y=g.random()*H_; x=ed(y,-1)+(ed(y,1)-ed(y,-1))*v; line([(x,y),(x+20,y+15)],1.8,(.06,.05,.07),.6)
        for i in range(150): y=g.random()*H_; x=ed(y,-1)+4; r=6+26*g.random()**2; c.drawOval(skia.Rect.MakeXYWH(x-r*.5,y,r*1.5,r*2.6),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.86,.91,.98,.95)))
        c.restore(); c.drawPath(P,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=9,Color4f=skia.Color4f(.06,.05,.07,1))); im=sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32); xx=np.arange(W_); hem=H_-46-22*np.sin(xx*.021+kk)-12*np.sin(xx*.057); im[...,3]*=np.clip((hem[None]-np.arange(H_)[:,None])/10,0,1); save(f'trunk{kk}.png',np.pad(trim(im),((0,0),(0,0),(0,0))))      # the foot is lost in the snow, no cut edge
if 'marotte' in what:      # head and stick joined, the head bigger, so that his face can be read as he is swept past
    a=L('assets/cut/fool/_marotte.png'); al=a[...,3]>40; rows=np.flatnonzero(al.sum(1)>12); gap=np.flatnonzero(np.diff(rows)>60); cut=rows[gap[0]]+1; low=rows[gap[0]+1]; head=a[:cut]; st=a[low:low+900]; k=2.0; hd=cv2.resize(head,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4); xs=np.flatnonzero(hd[-30,:,3]>60); cx=int(xs.mean()); sx=int(np.flatnonzero(st[20,:,3]>60).mean()); st=cv2.resize(st,None,fx=1.5,fy=1.,interpolation=cv2.INTER_LANCZOS4); sx=int(sx*1.5)
    C=np.zeros((hd.shape[0]+st.shape[0]-60,max(hd.shape[1],st.shape[1]+abs(cx-sx))+20,4),np.float32); y=hd.shape[0]-60; x=cx-sx; x0=max(0,-x); s_=st[:, :C.shape[1]-max(0,x)]; C[y:y+st.shape[0],max(0,x):max(0,x)+s_.shape[1]-x0]=s_[:,x0:]; C[:hd.shape[0],:hd.shape[1]]=over(C[:hd.shape[0],:hd.shape[1]],hd); save('marotte2.png',trim(C))
