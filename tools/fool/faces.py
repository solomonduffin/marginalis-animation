"""Expression parts for the Fool and the Marotte, drawn in the card's own brown ink at 3x."""
from common import *
import skia,math,pickle
I=card('deck_knave_nooses'); U=3
INK=(86,58,42); WHITE=(236,226,206); RED=(196,78,52); DARK=(58,30,26); GOLD=(255,200,70)
def canvas(w,h): a=np.zeros((h*U,w*U,4),np.uint8); s=skia.Surface(a); c=s.getCanvas(); c.scale(U,U); return a,s,c
def rough(a,seed=1,amt=.35):
    """watercolour-ink edge and grain"""
    r=np.random.RandomState(seed); h,w=a.shape[:2]; n1=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),1.1); n1/=n1.std(); n2=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),5); n2/=n2.std(); gx=(cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),4)); gy=(cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),4)); gx=gx/gx.std()*1.1; gy=gy/gy.std()*1.1; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); b=cv2.remap(a,X+gx,Y+gy,cv2.INTER_LINEAR).astype(np.float32); al=b[...,3:4]/255; rgb=np.where(al>1e-3,b[...,:3]/np.maximum(al,1e-3),0); al=np.clip(al*(1-amt*.35*np.clip(n1+n2*.8,0,2.5))[...,None],0,1); rgb=np.clip(rgb+(n1*7+n2*5)[...,None],0,255); return rgb,al[...,0]
def spl(p,n=14):
    p=[np.array(q,float) for q in p]; q=[2*p[0]-p[1]]+p+[2*p[-1]-p[-2]]; o=[]
    for i in range(1,len(q)-2):
        for k in range(n): t=k/n; a,b,c,d=q[i-1:i+3]; o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(o+[p[-1]])
def stroke(c,p,w=4.5,col=INK,al=225,taper=.45):
    s=spl(p) if len(p)>2 else np.linspace(p[0],p[1],14); n=len(s); d=np.gradient(s,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-6; nn=np.stack([-d[:,1],d[:,0]],1); t=np.linspace(0,1,n); ww=w*.5*(taper+(1-taper)*np.sin(np.pi*np.clip(t,.02,.98))**.6)[:,None]; q=np.concatenate([s+nn*ww,(s-nn*ww)[::-1]]); path=skia.Path(); path.moveTo(*q[0]); [path.lineTo(*z) for z in q[1:]]; path.close(); c.drawPath(path,skia.Paint(AntiAlias=True,Color=skia.Color(*col,al)))
def fill(c,p,col,al=255):
    s=spl(list(p)+[p[0]]); path=skia.Path(); path.moveTo(*s[0]); [path.lineTo(*z) for z in s[1:]]; path.close(); c.drawPath(path,skia.Paint(AntiAlias=True,Color=skia.Color(*col,al))); return path
def disc(c,x,y,r,col,al=255): c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Color=skia.Color(*col,al)))
def eye(c,x,y,w,h,k,flip=1):
    """k: expression. One eye centred x,y, half width w, half height h."""
    look=dict(fwd=(0,0),left=(-.42,0),right=(.42,0),up=(0,-.42),down=(0,.42)).get(k,(0,0)); H=h
    if k in('closed','happy','asleep','tight'):
        s=-1 if k=='happy' else 1; stroke(c,[(x-w,y-s*h*.05),(x-w*.4,y+s*h*.62),(x+w*.4,y+s*h*.62),(x+w,y-s*h*.05)],5.2)
        if k!='happy': [stroke(c,[(x+w*q,y+h*(.62-.2*abs(q))),(x+w*q*1.25,y+h*(1.05-.2*abs(q)))],3) for q in(-.55,0,.55)]
        if k=='tight': stroke(c,[(x-w,y-h*.4),(x,y+h*.1),(x+w,y-h*.4)],3.6)
        return
    if k in('wide','goldwide','tiny'): H=h*1.42; w=w*1.06
    if k=='half': H=h*.95
    g=k in('gold','goldwide'); a=[(x-w,y+H*.12),(x-w*.5,y-H*.82),(x+w*.35,y-H*.92),(x+w,y+H*.05),(x+w*.45,y+H*.82),(x-w*.45,y+H*.86)]
    P=fill(c,a,(255,214,96) if g else WHITE); c.save(); c.clipPath(P,skia.ClipOp.kIntersect,True); r=H*(.80 if k in('wide','goldwide') else .92); px,py=x+look[0]*w,y+look[1]*H*1.1
    if g: disc(c,x,y,r*1.0,(120,62,14)); disc(c,x,y,r*.80,(255,226,130)); disc(c,x,y,r*.46,(120,62,14)); disc(c,x,y,r*.24,(255,240,180))
    elif k=='tiny': disc(c,x,y,r*.34,INK); disc(c,x,y,r*.1,WHITE)
    else: disc(c,px,py,r*.86,INK); disc(c,px,py,r*.60,(224,216,196)); disc(c,px,py,r*.30,DARK); disc(c,px-r*.18,py-r*.2,r*.1,WHITE)
    if k=='half': c.drawRect(skia.Rect.MakeLTRB(x-w*1.2,y-H*1.3,x+w*1.2,y-H*.05),skia.Paint(Color=skia.Color(214,158,128),AntiAlias=True)); 
    c.restore(); stroke(c,[(x-w*1.08,y+H*.18),(x-w*.5,y-H*.86),(x+w*.35,y-H*.95),(x+w*1.08,y+H*.05)],5.4); stroke(c,[(x-w*.9,y+H*.35),(x-w*.4,y+H*.9),(x+w*.45,y+H*.86),(x+w*.98,y+H*.12)],3.4,al=200)
    if k=='half': stroke(c,[(x-w*1.0,y-H*.02),(x,y-H*.08),(x+w*1.0,y-H*.02)],5)
def brow(c,x,y,w,k,side):
    """side -1 = screen left. inner end is towards the nose"""
    i,o=(x-side*w,x+side*w); q=dict(calm=(0,-6,2),up=(-10,-20,-8),sad=(-16,-8,8),angry=(9,-3,-13),one=((-16,-26,-10) if side>0 else (3,-4,2)),flat=(0,-1,0),wild=(-20,-30,4) if side>0 else (8,-10,-20))[k]
    stroke(c,[(i,y+q[0]),(x,y+q[1]),(o,y+q[2])],8.5,al=230,taper=.3)
    if k in('angry','sad','wild'): stroke(c,[(i-side*4,y+q[0]+4),(i-side*7,y+q[0]-14)],3.5,al=170)
def mouth(c,x,y,w,k):
    if k=='flat': stroke(c,[(x-w*.7,y),(x,y+2),(x+w*.7,y-1)],6); stroke(c,[(x-w*.3,y+14),(x+w*.3,y+13)],3,al=140)
    elif k=='frown': stroke(c,[(x-w*.85,y+13),(x-w*.4,y-4),(x+w*.3,y-6),(x+w*.85,y+10)],6.5); stroke(c,[(x-w*.3,y+16),(x+w*.3,y+14)],3.2,al=150); fill(c,[(x-w*.5,y+2),(x,y-3),(x+w*.5,y+1),(x,y+10)],RED,110)
    elif k=='wobble': stroke(c,[(x-w*.85,y+6),(x-w*.5,y-5),(x-w*.15,y+5),(x+w*.2,y-5),(x+w*.55,y+5),(x+w*.85,y-2)],6)
    elif k=='smirk': stroke(c,[(x-w*.8,y+7),(x-w*.2,y+7),(x+w*.5,y-3),(x+w*.95,y-17)],6.5); fill(c,[(x-w*.5,y+9),(x,y+8),(x+w*.45,y+1),(x,y+18)],RED,120); stroke(c,[(x+w*.98,y-24),(x+w*1.08,y-12)],3.5)
    elif k=='o': P=fill(c,[(x-w*.36,y),(x,y-25),(x+w*.36,y),(x,y+31)],DARK); fill(c,[(x-w*.2,y+17),(x,y+10),(x+w*.2,y+17),(x,y+27)],RED,210); stroke(c,[(x-w*.36,y),(x-2,y-26),(x+w*.38,y),(x,y+32),(x-w*.37,y+2)],5.5)
    elif k=='tongue': stroke(c,[(x-w*.7,y+2),(x,y+5),(x+w*.7,y-2)],6); fill(c,[(x+w*.12,y+3),(x+w*.55,y+1),(x+w*.6,y+22),(x+w*.35,y+29),(x+w*.14,y+20)],RED); stroke(c,[(x+w*.12,y+4),(x+w*.16,y+21),(x+w*.36,y+30),(x+w*.6,y+22),(x+w*.56,y+1)],4)
    else:
        big={'smile':1.,'laugh':1.45,'grin':1.2,'mad':1.5}[k]; W=w*(1.12 if k=='mad' else 1.02 if k=='laugh' else .95); top=[(x-W,y-10*big),(x-W*.4,y+1),(x+W*.35,y-1),(x+W,y-13*big)]; bot=[(x+W*.62,y+15*big),(x,y+27*big),(x-W*.62,y+17*big)]; P=fill(c,top+bot,DARK); c.save(); c.clipPath(P,skia.ClipOp.kIntersect,True)
        if k in('grin','mad'):
            fill(c,[(x-W*1.1,y-20),(x+W*1.1,y-24),(x+W*1.1,y+13*big),(x-W*1.1,y+14*big)],WHITE); fill(c,[(x-W,y+17*big),(x,y+14*big),(x+W,y+16*big),(x,y+34*big)],WHITE); n=9 if k=='mad' else 7
            for i in range(1,n): X=x-W+2*W*i/n; stroke(c,[(X,y-16),(X+1,y+34*big)],2.6,al=210)
            stroke(c,[(x-W,y+9*big-3),(x,y+14*big),(x+W,y+8*big-3)],3.4)
        else: fill(c,[(x-W*.9,y-14),(x+W*.9,y-16),(x+W*.8,y+7),(x-W*.8,y+8)],WHITE); fill(c,[(x-W*.5,y+22*big),(x,y+12*big),(x+W*.5,y+20*big),(x,y+36*big)],RED)
        c.restore(); stroke(c,[(top[0][0]-3,top[0][1]-3)]+top[1:3]+[(top[3][0]+3,top[3][1]-3)],6.2); stroke(c,[top[3]]+bot+[top[0]],5); stroke(c,[(top[0][0]-7,top[0][1]-12),(top[0][0]-10,top[0][1]+4)],3.6,al=190); stroke(c,[(top[3][0]+7,top[3][1]-12),(top[3][0]+10,top[3][1]+5)],3.6,al=190)
def part_png(path,box,fn,seed=1):
    x0,y0,x1,y1=box; a,s,c=canvas(x1-x0,y1-y0); c.translate(-x0,-y0); fn(c); del c,s
    if skia.kN32_ColorType==skia.kBGRA_8888_ColorType: a=a[...,[2,1,0,3]].copy()
    rgb,al=rough(a,seed); Image.fromarray(np.dstack([rgb,al*255]).astype(np.uint8)).save(path)
def grain(img,seed=5):
    r=np.random.RandomState(seed); n=cv2.GaussianBlur(r.normal(0,1,img.shape[:2]).astype(np.float32),(0,0),1.3); n/=n.std(); m=cv2.GaussianBlur(r.normal(0,1,img.shape[:2]).astype(np.float32),(0,0),3.2); m/=m.std(); f=img.astype(np.float32); f=f+(f-cv2.GaussianBlur(f,(0,0),3.))*.75; return np.clip(f+(n*2.6+m*2.2)[...,None],0,255).astype(np.uint8)
PRE=dict(calm=('orig','orig','orig'),delight=('wide','up','laugh'),happy=('happy','up','smile'),curious=('up','one','smirk'),wonder=('wide','up','o'),sad=('down','sad','frown'),cry=('tight','sad','wobble'),worry=('right','sad','wobble'),shock=('tiny','up','o'),smug=('half','one','smirk'),blink=('closed','calm','orig'),asleep=('asleep','calm','flat'),blank=('gold','flat','flat'),power=('goldwide','up','smile'),mad=('goldwide','wild','mad'),cruel=('gold','angry','smirk'),concentrate=('down','angry','tongue'),angry=('fwd','angry','frown'),laugh=('happy','up','laugh'),stare=('wide','flat','flat'))
def presets(names,idx): return {k:names[v[idx]] for k,v in PRE.items()}
if __name__=='__main__':
    O='assets/cut/fool/motley'; r=json.load(open(O+'/rig.json')); pk=pickle.load(open(T+'/motley.pkl','rb')); ox,oy=pk['o']['head']; hd=Image.open(O+'/head.png'); w,h=hd.size; ox,oy=int(ox),int(oy)
    hole=np.maximum.reduce([polym(I.shape,[(978,728),(1020,722),(1050,716),(1052,790),(1036,822),(985,820),(974,790)]),polym(I.shape,[(1066,716),(1100,728),(1155,742),(1168,790),(1140,822),(1090,818),(1066,790)]),polym(I.shape,[(1006,878),(1060,888),(1122,868),(1126,900),(1080,944),(1030,946),(1000,915)])]); plate=lama(I,hole,'plate')
    al=np.asarray(hd)[...,3]; big=lambda a:cv2.resize(a,None,fx=U,fy=U,interpolation=cv2.INTER_LANCZOS4)
    Image.fromarray(np.dstack([grain(big(plate[oy:oy+h,ox:ox+w])),np.clip(big(al).astype(np.int32),0,255).astype(np.uint8)])).save(O+'/head.png')
    kids=[k for k,d in r['parts'].items() if d.get('parent')=='head']; H=r['parts']['head']; H['pivot']=[v*U for v in H['pivot']]; H['scale']=H.get('scale',1)/U
    for k in kids: d=r['parts'][k]; d['at']=[v*U for v in d['at']]; d['scale']=d.get('scale',1)*U
    # original features, lifted from the card
    def orig(path,polys,box): x0,y0,x1,y1=box; m=np.maximum.reduce([cv2.GaussianBlur(polym(I.shape,p),(0,0),2.5) for p in polys]); Image.fromarray(np.dstack([grain(big(I[y0:y1,x0:x1])),np.clip(big((m*255).astype(np.uint8)[y0:y1,x0:x1]).astype(np.int32),0,255).astype(np.uint8)])).save(path)
    LE,RE=(1009,789),(1113,791); eb=(960,735,1185,850); bb=(960,680,1185,800); mb=(980,840,1150,985); N={'eyes':{},'brows':{},'mouth':{}}
    orig(O+'/eyes_orig.png',[[(980,764),(1042,762),(1044,812),(984,814)],[(1076,764),(1150,762),(1152,812),(1080,812)]],eb); orig(O+'/brows_orig.png',[[(978,728),(1048,716),(1050,768),(980,768)],[(1066,716),(1154,738),(1154,766),(1068,768)]],bb); orig(O+'/mouth_orig.png',[[(1006,878),(1060,888),(1122,868),(1126,900),(1080,944),(1030,946),(1000,915)]],mb)
    for n in N: N[n]['orig']=n+'_orig.png'
    for i,k in enumerate('fwd left right up down wide tiny half closed happy asleep tight gold goldwide'.split()): f=f'eyes_{k}.png'; part_png(f'{O}/{f}',eb,lambda c:(eye(c,*LE,25,18,k),eye(c,*RE,33,20,k)),i); N['eyes'][k]=f
    for i,k in enumerate('calm up sad angry one flat wild'.split()): f=f'brows_{k}.png'; part_png(f'{O}/{f}',bb,lambda c:(brow(c,1010,754,27,k,-1),brow(c,1114,752,34,k,1)),i); N['brows'][k]=f
    for i,k in enumerate('smile laugh grin mad o flat frown wobble smirk tongue'.split()): f=f'mouth_{k}.png'; part_png(f'{O}/{f}',mb,lambda c:mouth(c,1060,905,46,k),i); N['mouth'][k]=f
    for n,b,z,i in(('eyes',eb,14.2,0),('brows',bb,14.3,1),('mouth',mb,14.1,2)):
        cx,cy=(b[0]+b[2])/2,(b[1]+b[3])/2; r['parts'][n]=dict(img=N[n]['orig'],pivot=[(cx-b[0])*U,(cy-b[1])*U],parent='head',at=[(cx-ox)*U,(cy-oy)*U],scale=1,z=z,fx=dict(shadow=0,rim=0),faces={**N[n],**presets(N[n],i)})
    json.dump(r,open(O+'/rig.json','w'),indent=1); print('faces',list(PRE))
