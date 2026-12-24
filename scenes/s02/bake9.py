"""Third pass: one light, one palette, no stamps.  python bake9.py <scratch> [names]   (names: soil meadow bank near branch foliage boat rims haze painter)
Soil: Spinola September (the ploughman's own page). Grass: Spinola July. Both quilted from random patches along least-visible seams."""
from bakelib import *; from bake_rim import addrim,noise; import json,shutil
cv2.setNumThreads(4); P='assets/plates/s02/'; K='assets/cut/s02/'; O='assets/plates/s02/_before9/'; os.makedirs(O,exist_ok=True); want=sys.argv[2:]; on=lambda n: not want or n in want
SEP='research/raw/landscapes/spinola_sep_plowing.jpg'; JUL='research/raw/landscapes/spinola_jul_mowing.jpg'
def keep(p):
    """work from the plate as it was before this pass, so the bake can be repeated"""
    q=O+os.path.basename(p)
    if not os.path.exists(q): shutil.copy(p,q)
    return q
def patches(p,boxes,scale): return [src(p,b,scale)[...,:3] for b in boxes]
def clean(a):
    """where a scan patch holds something that is not earth: blue or red paint, long dark strokes"""
    c=cv2.GaussianBlur(a,(0,0),1.6); l=c.mean(-1); bad=(np.abs(l-cv2.GaussianBlur(l,(0,0),12))>17)|(c[...,2]-c[...,0]>5)|(c[...,0]-c[...,1]>24); return cv2.dilate(bad.astype(np.uint8),np.ones((5,5)))
def quilt2(rows,W,H,B=110,L=36,seed=1,cand=36,only=None):
    """rows: function(y)-> list of source images allowed at that height. Image quilting (Efros and Freeman) with random choice among the best candidates."""
    r=np.random.RandomState(seed); s=B-L; o=np.zeros((H+B,W+B,3),np.float32); used=[]
    def cut(e):                                    # e: h x L error, returns h x L mask: 0 keep old, 1 take new
        h=e.shape[0]; D=e.copy()
        for y in range(1,h): q=np.pad(D[y-1],1,constant_values=1e12); D[y]+=np.minimum(np.minimum(q[:-2],q[1:-1]),q[2:])
        m=np.zeros_like(e); x=int(D[-1].argmin())
        for y in range(h-1,-1,-1):
            m[y,x+1:]=1
            if y: a=max(0,x-1); x=a+int(D[y-1,a:x+2].argmin())
        return m
    for y in range(0,H,s):
        S=[a for a in rows(y+B//2) if a.shape[0]>B and a.shape[1]>B]
        for x in range(0,W,s):
            best=[]; old=o[y:y+B,x:x+B]
            for _ in range(cand):
                i=r.randint(len(S)); a=S[i]; f=r.rand()<.5; v=r.randint(a.shape[0]-B); u=r.randint(a.shape[1]-B); b=a[v:v+B,u:u+B]; e=0. if only is None else 4e3*float(only[id(a)][v:v+B,u:u+B].mean()>.004); b=b[:,::-1] if f else b
                if x: e+=((old[:,:L]-b[:,:L])**2).mean()
                if y: e+=((old[:L]-b[:L])**2).mean()
                e=(e+1)*(1+3*sum(1 for (j,vv,uu) in used[-90:] if j==i and abs(vv-v)<B*.5 and abs(uu-u)<B*.5)); best.append((e,id(a),i,v,u,b))
            best.sort(key=lambda q:q[0]); e,_,i,v,u,b=best[r.randint(4)]; used.append((i,v,u)); m=np.ones((B,B),np.float32)
            if x: m[:,:L]=np.minimum(m[:,:L],cut(((old[:,:L]-b[:,:L])**2).sum(-1)))
            if y: m[:L]=np.minimum(m[:L],cut(((old[:L]-b[:L])**2).sum(-1).T).T)
            m=cv2.GaussianBlur(m,(0,0),1.1); m=m if (x or y) else np.ones_like(m); m=m[...,None]; o[y:y+B,x:x+B]=old*(1-m)+b*m
    return o[:H,:W]
def flatten(a,s=70): return a-cv2.GaussianBlur(a,(0,0),s)      # keep the strokes, drop the patch-to-patch drift
def low(h,w,sx,sy,seed): r=np.random.RandomState(seed); return cv2.resize(r.normal(0,1,(h//sy+3,w//sx+3)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
def curve(w,pts,rough=0,per=60,seed=1):
    x=np.arange(w); xs,ys=zip(*pts); y=np.interp(x,xs,ys).astype(np.float32); y=cv2.GaussianBlur(y[None],(0,0),40)[0]; r=np.random.RandomState(seed); return y+rough*cv2.resize(r.normal(0,1,(1,w//per+3)).astype(np.float32),(w,1),interpolation=cv2.INTER_CUBIC)[0]+rough*.4*cv2.resize(r.normal(0,1,(1,w//17+3)).astype(np.float32),(w,1),interpolation=cv2.INTER_CUBIC)[0]
def blades(a,m,top,n,L,seed,cols,spread=.5,yr=(0,1),wd=(1,2),band=None):
    """painted grass blades, each its own length, bend, colour. Drawn into colour a and mask m."""
    r=np.random.RandomState(seed); h,w=m.shape; x=np.where(r.rand(n)<.6,r.rand(n),(np.repeat(r.rand(n//7+1),7)[:n]+r.normal(0,.0035,n))%1)*w
    order=np.argsort(yb:=r.uniform(*yr,n)); M8=np.zeros((h,w),np.uint8)
    for i in order:
        x0=x[i]; y0=top[int(min(w-1,x0))]+(yb[i]*(band or 40))+3; l=r.uniform(*L)*(1 if r.rand()<.8 else 1.5); b=r.normal(0,spread); t=np.linspace(0,1,7); px=x0+b*l*t**2; py=y0-l*t*(1-.12*b*b*t); c=np.array(cols[r.randint(len(cols))],float)*r.uniform(.82,1.16); pts=np.int32(np.stack([px,py],1)*8); lw=int(r.randint(wd[0],wd[1]+1)); cv2.polylines(a,[pts],False,tuple(map(float,c)),lw,cv2.LINE_AA,3); cv2.polylines(M8,[pts],False,255,lw,cv2.LINE_AA,3)
    np.maximum(m,M8.astype(np.float32)/255,out=m)
GR=dict(lit=(178,176,98),mid=(132,146,74),low=(92,112,58))
def tomeadow(a,yy,top,h):
    """grass strokes on an olive and gold-green ground lit from the upper left"""
    d=flatten(a); l=d.mean(-1,keepdims=True); d=l*1.02+(d-l)*.55; u=np.clip((yy-top[None])/float(h),0,1)[...,None]; g=lambda k:np.array(GR[k],np.float32); base=g('lit')*(1-np.clip(u/.22,0,1))+g('mid')*np.clip(u/.22,0,1); base=np.where(u>.35,g('mid')*(1-np.clip((u-.35)/.6,0,1))+g('low')*np.clip((u-.35)/.6,0,1),base); return base+d*np.array([1.,1.,.8])
if on('soil'):
    S=patches(SEP,[(3130,4670,3680,4765),(2140,4660,2370,4865),(2460,4715,2800,4850),(1760,4925,2280,5015),(1700,4640,1890,4850)],.80); S=[flatten(np.pad(a,((40,40),(40,40),(0,0)),'reflect'),60)[34:-34,34:-34] for a in S]; W,H=2100,560
    OK={id(a):clean(a) for a in S}; print('clean soil',[round(1-float(v.mean()),2) for v in OK.values()]); q=quilt2(lambda y:S,W,H,64,22,3,60,OK); far=cv2.resize(quilt2(lambda y:S,int(W*1.5),260,64,22,5,60,OK),(W,173),interpolation=cv2.INTER_AREA); yy=np.arange(H)[:,None]; k=np.clip((yy-70)/90.,0,1)[...,None]; ff=np.zeros_like(q); ff[:173]=far; q=ff*(1-k)+q*k
    X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32)); per=13+Y*.075; ph=np.cumsum(1/per,0)+low(H,W,420,300,8)*.16+np.linspace(-1,1,W)[None]**2*1.1; ridge=np.sin(ph*2*np.pi); brk=np.clip(.62+.35*low(H,W,120,14,9),.1,1.2)      # ploughed ridges, wider toward us
    base=np.array([128,96,66],np.float32)*(1.08-.20*np.clip((yy-60)/470.,0,1))[...,None]; a=base+q*np.array([1.02,.95,.86])*1.15; a*=(1+.13*ridge*brk)[...,None]; a+=(np.maximum(ridge,0)**3*brk)[...,None]*np.array([15,10,4]); a+=low(H,W,360,160,4)[...,None]*np.array([7,5,3]); r=np.random.RandomState(6)
    for _ in range(520):                           # clods, lit on the left
        x,y=r.randint(8,W-8),int(60+r.rand()**.7*480); s=1.2+y/210.*r.uniform(.6,1.5); c=(int(x*8),int(y*8)); ax=(int(s*8*1.5),int(s*8)); cv2.ellipse(a,(c[0]+5,c[1]+7),ax,0,0,360,(70.,48.,32.),-1,cv2.LINE_AA,3); cv2.ellipse(a,c,ax,0,0,360,tuple(float(v) for v in np.array([150,113,78])*r.uniform(.85,1.1)),-1,cv2.LINE_AA,3)
    m0=src(keep(P+'field2.png'))[...,3]/255; save(P+'field2.png',np.clip(a,0,255),m0)
if on('meadow') or on('bank') or on('near'):
    J=lambda b,s:[flatten(a,50) for a in patches(JUL,b,s)]; M1=J([(2110,4615,2570,4790),(2890,4615,3390,4790)],.86); M2=J([(2890,4790,3410,5010),(2160,4850,2470,5010),(3830,4830,4150,5010)],.80); M3=J([(2830,5030,3390,5200),(3830,5030,4150,5190),(2110,5030,2470,5200)],.72); M4=J([(2720,5215,3370,5385),(2090,5270,2330,5400)],.80)
if on('meadow'):
    W,H=5400,823; top=curve(W,[(0,560),(150,450),(420,270),(760,170),(1150,130),(1700,165),(2300,120),(2900,150),(3400,110),(4200,140),(W,120)],6,120,5); yy=np.arange(H)[:,None]
    q=quilt2(lambda y:M1 if y<250 else M1+M2 if y<330 else M2 if y<450 else M2+M4 if y<560 else M4+M3,W,H,92,32,11); a=tomeadow(q,yy,top,480); a+=low(H,W,520,210,12)[...,None]*np.array([12,8,2])+low(H,W,150,70,13)[...,None]*np.array([5,4,1])
    # the path: sandy, worn, wandering along the action from the field to the wood
    S=patches(SEP,[(3130,4670,3680,4765),(2460,4715,2800,4850),(2140,4660,2370,4865)],.9); S=[flatten(np.pad(b,((40,40),(40,40),(0,0)),'reflect'),60)[36:-36,36:-36] for b in S]; X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32)); xs=np.arange(W)
    cy=curve(W,[(0,700),(420,520),(700,436),(1050,400),(1500,372),(1900,366),(2400,356),(2850,372),(3300,350),(3800,362),(4300,384),(4800,372),(W,350)],7,260,21); hw=curve(W,[(0,74),(500,46),(1000,30),(1800,27),(2600,30),(3500,33),(4500,34),(W,34)],3,90,22); d=np.abs(Y-cy[None])/hw[None]+.16*low(H,W,34,10,23)+.10*low(H,W,9,5,24)
    pm=np.clip((1.02-d)/.22,0,1)*np.clip(1-.22*np.clip(low(H,W,70,16,25)-.6,0,1)*2,0,1); pq=quilt2(lambda y:S,W,260,72,24,31); py=np.zeros((H,W,3),np.float32); y0=int(cy.min()-90); y0=max(0,y0); n=min(260,H-y0); py[y0:y0+n]=pq[:n]
    pc=np.array([190,164,118],np.float32)+py*np.array([1.,.95,.85])*1.1; rut=np.exp(-((d-.42)/.12)**2); pc*=(1-.13*rut)[...,None]; pc*=(1.06-.16*np.clip((Y-cy[None])/hw[None],-1,1))[...,None]; ed=np.clip(1-np.abs(d-1.02)/.16,0,1)[...,None]; a=a*(1-ed*.20); a=a*(1-pm[...,None])+pc*pm[...,None]
    lit=np.exp(-np.clip(yy-top[None],0,999)/26)[...,None]; a+=lit*np.array([20,16,2]); m=np.clip((yy-top[None])/1.8+.5,0,1).astype(np.float32); a=np.ascontiguousarray(a.astype(np.float32)); cols=[(150,158,80),(186,182,104),(116,136,66),(98,122,60),(204,194,120)]
    blades(a,m,top,2600,(4,13),41,cols,.45,(0,1),(1,1),16)
    lower=cy+hw; blades(a,m,lower,2300,(6,15),43,cols,.55,(-.15,1.),(1,1),22); blades(a,m,np.full(W,430.),2600,(8,20),44,cols[:4],.6,(0,1),(1,1),300); save(P+'meadow2.png',np.clip(a,0,255),m)
if on('bank'):
    W,H=4000,250; top=curve(W,[(0,190),(160,120),(420,70),(900,48),(1500,60),(2300,82),(2900,60),(3500,70),(3860,140),(W,195)],5,110,9); bot=curve(W,[(0,196),(250,176),(900,150),(1500,160),(2300,176),(3000,166),(3700,182),(W,200)],4,90,11); bot=np.maximum(bot,top+4); yy=np.arange(H)[:,None]; a=tomeadow(quilt2(lambda y:M1,W,H,80,28,51),yy,top,120)
    e=np.clip((yy-(bot-13)[None])/9,0,1)[...,None]; a=a*(1-e)+(np.array([96,78,52])+low(H,W,26,6,52)[...,None]*14)*e; a+=(np.exp(-np.clip(yy-top[None],0,999)/14)*(1-e[...,0]))[...,None]*np.array([22,18,2]); m=(np.clip((yy-top[None])/1.8+.5,0,1)*np.clip((bot[None]-yy)/2.5+.5,0,1)).astype(np.float32); a=np.ascontiguousarray(a.astype(np.float32)); cols=[(150,158,80),(178,176,100),(112,132,64)]; blades(a,m,top,1500,(3,8),53,cols,.4,(0,1),(1,1),10); blades(a,m,bot,1500,(5,14),54,[(126,140,70),(96,114,56),(150,152,84)],.5,(-.6,.05),(1,1),16)
    X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32)); ry=2*bot[None].astype(np.float32)-Y; wob=(np.sin(Y*.9)*2.5+np.sin(Y*.33+X*.02)*3).astype(np.float32); rm=cv2.remap(m,X+wob,ry,cv2.INTER_LINEAR)*(Y>=bot[None])*np.clip(1-(Y-bot[None])/44,0,1)*.55; rc=cv2.remap(np.clip(a,0,255).astype(np.float32),X+wob,ry,cv2.INTER_LINEAR)*np.array([.60,.70,.78]); al=np.maximum(m,rm)*np.minimum(ramp(W,8,170),ramp(W,8,170)[::-1])[None]**.6; a=np.where(((Y>=bot[None])&(m<.5))[...,None],rc,a); keep(P+'bank.png'); save(P+'bank.png',np.clip(a,0,255),al)
if on('near'):
    for name,seed,pts,fade in (('verge',61,[(0,70),(500,46),(1000,76),(1500,56),(1900,124),(2200,230),(2400,330)],0),('near_grass',71,[(0,330),(260,170),(620,70),(1100,48),(1600,84),(2100,60),(2400,96)],1)):
        W,H=2400,300; top=curve(W,pts,7,150,seed); yy=np.arange(H)[:,None]; u=np.clip((yy-top[None])/200.,0,1)[...,None]; a=np.array([104,122,56])*(1-u)+np.array([54,72,34])*u+quilt2(lambda y:M4,W,H,92,32,seed)*.8; a+=low(H,W,260,120,seed+1)[...,None]*np.array([10,8,2]); m=np.clip((yy-top[None])/2.+.5,0,1).astype(np.float32); a=np.ascontiguousarray(a.astype(np.float32)); cols=[(140,150,70),(112,130,58),(86,108,48),(176,168,88),(72,94,42),(98,120,54)]
        blades(a,m,top,2000,(16,46),seed+2,cols,.55,(0,1),(1,3),60); blades(a,m,top+60,1700,(18,44),seed+3,cols[1:],.6,(0,1),(1,3),160); keep(P+name+'.png'); r=np.random.RandomState(seed+4)
        for _ in range(60):
            x=r.randint(20,W-20); y=top[x]+r.uniform(-16,90); c=[(238.,230.,208.),(206.,74.,52.),(230.,190.,96.),(92.,116.,176.)][r.randint(4)]; Q=[(int((x+4.2*np.cos(q))*8),int((y+4.2*np.sin(q))*8)) for q in np.arange(5)*1.257]
            for q in Q: cv2.circle(a,q,22,c,-1,cv2.LINE_AA,3); cv2.circle(m,q,22,1.,-1,cv2.LINE_AA,3)
            cv2.circle(a,(int(x*8),int(y*8)),14,(214.,168.,60.),-1,cv2.LINE_AA,3)
        a=cv2.GaussianBlur(a,(0,0),.8); m=cv2.GaussianBlur(m,(0,0),.8); save(P+name+'.png',np.clip(a,0,255),m)
def deteal(a,k=1.,tgt=(.86,1.,.52)):
    c=a[...,:3]; l=c.mean(-1,keepdims=True); w=np.clip((np.minimum(c[...,1],c[...,2]*1.12)-c[...,0]-4)/34,0,1)*np.clip((c[...,1]-c[...,2]*.86)/16,0,1)*k; w=cv2.GaussianBlur(w,(0,0),1.)[...,None]; t=np.array(tgt,np.float32); t=t/t.mean(); a=a.copy(); a[...,:3]=np.clip(c*(1-w)+l*t*w,0,255); return a
if on('foliage'):
    for n,k,t in ((K+'tree_flora.png',1.,(.88,1.,.50)),(P+'castle.png',.62,(.84,1.,.60)),(P+'clump_c.png',.75,(.80,1.,.62)),(P+'clump_b.png',.8,(.86,1.,.54)),(P+'cliff2.png',.7,(.85,1.,.56)),(P+'hill_c.png',.8,(.90,1.,.58)),(P+'patmos.png',.45,(.85,1.,.62)),(P+'far3.png',0,(1,1,1)),(P+'reed.png',.8,(.86,1.,.5))):
        if os.path.exists(n) and k: a=deteal(src(keep(n)),k,t); save(n,grade(a,(1.02,1.,.96),1.0 if 'flora' not in n else 1.05,1.0,4 if 'flora' in n else 0))
if on('branch'):
    a=src(keep(P+'near_branch.png')); b=a[...,:3]; l=b-cv2.GaussianBlur(b,(0,0),2.); a[...,:3]=np.clip(b+l*1.5,0,255); a=deteal(a,.8,(.84,1.,.5)); a=grade(a,(1.35,1.25,1.05),1.0,1.12,4); m=a[...,3]/255; save(P+'near_branch.png',a,np.clip((m-.28)/.44,0,1))
if on('boat'):
    B=src(keep(P+'boat.png')); f=1.198; Q=[(15,195),(50,235),(130,245),(245,270),(250,190),(235,130),(255,90),(310,82),(365,90),(372,130),(395,130),(440,150),(440,190),(420,200),(395,215),(390,250),(420,290),(432,268),(452,275),(470,320),(468,180),(465,150),(476,130),(478,102),(492,102),(504,112),(530,95),(545,80),(605,78),(615,95),(612,150),(600,175),(622,165),(665,180),(660,195),(615,200),(612,250),(635,250),(676,250),(690,335),(702,330),(700,260),(705,230),(715,180),(740,160),(750,100),(725,85),(728,68),(760,52),(810,48),(850,65),(848,85),(835,95),(840,160),(870,185),(885,225),(895,275),(890,310),(930,300),(985,262),(1050,250),(1090,215),(1130,212),(1180,188),(1222,160),(1240,158),(1240,176),(1222,205),(1180,250),(1080,335),(930,405),(700,425),(400,420),(270,460),(245,455),(250,405),(120,330),(45,262)]; m=B[...,3]/255*poly(B.shape,[(x*f,y*f) for x,y in Q],1.); B[...,3]=m*255; B=grade(B,(1.02,1.,.95),.9,1.05,2); o,_=addrim(B,7,9); save(P+'boat.png',o)
if on('rims'):
    for n,px,s in (('sheep1',7,1),('sheep2',9,1),('sheep3',9,1),('lamb1',8,1),('lamb2',8,1),('swan1',4,0),('swan2',4,0)):
        a=src(keep(K+n+'.png')).copy(); m=a[...,3]/255; d=cv2.distanceTransform((np.pad(m,1)>.5).astype(np.uint8),cv2.DIST_L2,5)[1:-1,1:-1]; cr=np.clip(1.5-np.abs(a[...,:3]-np.array([236,224,198])).max(-1)/26,0,1)*(d<5)*s; m=specks(np.clip((m*(1-cr))*1.3-.15,0,1),60); a[...,3]=m*255; a=grade(a,(1.12,1.07,.96),.95,1.16,18); o,_=addrim(a,px,12); save(K+n+'.png',o)
if on('haze'):
    h=640; y=np.linspace(-1,1,h)[:,None]*np.ones((1,8)); m=np.exp(-(y/.42)**2); save(P+'haze.png',np.ones((h,8,3),np.float32)*np.array([244,228,192]),m)
