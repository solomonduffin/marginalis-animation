"""Cuts and drawings of the running jokes -> assets/cut/gags/ .   python scenes/t_gags/bake.py [names]     names: knitter scarf official queue umbrella door nest cloth easel broom sun fish sow window goose
Everything comes from scans that are already in the project; drawn here: needles, knitting, rope, staff, half-open umbrella, its eye and arm, door, horns, chick, eggs, nest, toadstool, broom, nail, window."""
import cv2,json,os,sys,math
import numpy as np
cv2.setNumThreads(4); O='assets/cut/gags/'; H3='assets/cut/hell3/'; D3='assets/cut/demons3/'; CA='assets/cut/cast/'; os.makedirs(O,exist_ok=True)
INK=np.array([26,30,42],np.float32); VEL=np.array([160,198,216],np.float32)      # BGR
def rd(p): a=cv2.imread(p,-1); assert a is not None,p; return a.astype(np.float32)
def sv(n,a): os.makedirs(os.path.dirname(O+n),exist_ok=True); cv2.imwrite(O+n+'.png',a.clip(0,255).astype(np.uint8))
def rz(a,k):
    b=a.copy(); al=b[...,3:]/255; b[...,:3]*=al; h,w=a.shape[:2]; b=cv2.resize(b,(max(1,round(w*k)),max(1,round(h*k))),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); q=np.maximum(b[...,3:]/255,1e-4); b[...,:3]=np.where(q>.004,b[...,:3]/q,0); return b.clip(0,255)
def fit(a,h): return rz(a,h/a.shape[0]) if a.shape[0]>h else a
def poly(shape,P,soft=.8): m=np.zeros(shape[:2],np.float32); cv2.fillPoly(m,[np.round(np.array(P,float)*16).astype(np.int32)],1.,cv2.LINE_AA,4); return cv2.GaussianBlur(m,(0,0),soft) if soft else m
def ell(shape,c,r,rot=0,soft=.8): m=np.zeros(shape[:2],np.float32); cv2.ellipse(m,(int(c[0]),int(c[1])),(int(r[0]),int(r[1])),rot,0,360,1.,-1,cv2.LINE_AA); return cv2.GaussianBlur(m,(0,0),soft) if soft else m
def keep(a,m): b=a.copy(); b[...,3]*=m; return b
def trim(a,pad=4):
    ys,xs=np.where(a[...,3]>6); y0,y1,x0,x1=max(0,ys.min()-pad),ys.max()+pad+1,max(0,xs.min()-pad),xs.max()+pad+1; return a[y0:y1,x0:x1],(int(x0),int(y0))
def el(r): return cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
def rim(a,r=5,col=VEL):
    """a cream paper edge round a cut that has none, slightly uneven"""
    a=cv2.copyMakeBorder(a,r+3,r+3,r+3,r+3,cv2.BORDER_CONSTANT,value=0); al=a[...,3]/255; n=cv2.GaussianBlur(np.random.default_rng(1).normal(0,1,al.shape).astype(np.float32),(0,0),14); n/=n.std()+1e-6
    d=cv2.distanceTransform((al<.5).astype(np.uint8),cv2.DIST_L2,5); big=np.clip(r+n*r*.22-d+.5,0,1); o=a.copy(); k=al[...,None]; o[...,:3]=a[...,:3]*k+col*(1-k); o[...,3]=np.maximum(al,big)*255; return o
def grain(h,w,s=1.,seed=0,k=1.): n=np.random.default_rng(seed).normal(0,1,(h,w)).astype(np.float32); n=cv2.GaussianBlur(n,(0,0),s) if s else n; return n/(n.std()+1e-6)*k
class Ink:
    """a small drawing board: paint in flat colour with paper grain, then lines of changing width. All in px of the final picture"""
    def __init__(s,w,h): s.w,s.h=w,h; s.c=np.zeros((h,w,3),np.float32); s.a=np.zeros((h,w),np.float32); s.r=np.random.default_rng(5)
    def fill(s,P,col,soft=.7,tone=0.,streak=None,m=None):
        m=poly((s.h,s.w),P,soft) if m is None else m; n_=len(P) if P else 3; col=np.array(col[::-1],np.float32); g=grain(s.h,s.w,1.1,n_,7)+grain(s.h,s.w,14,n_+1,9)
        if streak: g+=cv2.GaussianBlur(s.r.normal(0,1,(s.h,s.w)).astype(np.float32),(0,0),sigmaX=streak[0],sigmaY=streak[1])*streak[2]
        p=col[None,None]+g[...,None]*(np.mean(col)/170+.25); s.c=s.c*(1-m[...,None])+p*m[...,None]; s.a=np.maximum(s.a,m); return m
    def line(s,P,w=4.,col=None,taper=(.35,.35),wob=.5,smooth=True,only=False):
        P=np.array(P,float)
        if smooth and len(P)>2:
            t=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; u=np.linspace(0,t[-1],max(8,int(t[-1]/max(.7,min(3,w*.22))))); from scipy.interpolate import PchipInterpolator as I; P=np.stack([I(t,P[:,0])(u),I(t,P[:,1])(u)],1)
        else:
            Q=[P[0]]
            for a,b in zip(P,P[1:]): n=max(2,int(np.hypot(*(b-a))/max(.7,min(3,w*.22)))); Q+=[a+(b-a)*i/n for i in range(1,n+1)]
            P=np.array(Q)
        n=len(P); u=np.linspace(0,1,n); W=w*(taper[0]+(1-taper[0])*np.clip(u/.2,0,1))*(taper[1]+(1-taper[1])*np.clip((1-u)/.2,0,1)); j=cv2.GaussianBlur(s.r.normal(0,1,(n,1)).astype(np.float32),(1,0),0,sigmaY=3) if n>6 else np.zeros((n,1)); j=j[:,0]*wob*2; W=W*(1+j*.18)
        m=np.zeros((s.h,s.w),np.float32)
        for (x,y),q in zip(P,W): cv2.circle(m,(int((x+0)*16),int((y)*16)),int(max(.5,q/2)*16),1.,-1,cv2.LINE_AA,4)
        c=INK if col is None else np.array(col[::-1],np.float32); s.c=s.c*(1-m[...,None])+c*m[...,None]
        if not only: s.a=np.maximum(s.a,m)
        else: pass
    def out(s): return np.dstack([s.c,s.a*255])
def rigsave(name,parts,foot,height):
    os.makedirs(O+name,exist_ok=True); json.dump(dict(parts=parts,foot=foot,height=height),open(O+name+'/rig.json','w'),indent=1)
def pieces(a,name,spec,foot,k=1.,rimpx=0):
    """spec {part:(mask, joint (px of the picture), parent, z, {extra})} -> pictures and rig. All joints in picture px"""
    P={}; off={}
    for n,(m,j,par,z,*ex) in spec.items():
        q,(x0,y0)=trim(keep(a,m)); 
        if rimpx: q=rim(q,rimpx); x0-=rimpx+3; y0-=rimpx+3
        off[n]=(x0,y0); sv(f'{name}/{n}',rz(q,k) if k!=1 else q); P[n]=dict(img=n+'.png',pivot=[(j[0]-x0)*k,(j[1]-y0)*k],z=z,**(ex[0] if ex else {}))
        if par: P[n].update(parent=par,at=[(j[0]-off[par][0])*k,(j[1]-off[par][1])*k])
    r=[n for n in spec if not spec[n][2]][0]; rigsave(name,P,[(foot[0]-off[r][0])*k,(foot[1]-off[r][1])*k],a.shape[0]*k)
# ------------------------------------------------------------------ the knitter: the sewer of the cast, sitting
def knitter():
    r=json.load(open(CA+'sewer/rig.json')); L=rd(CA+'sewer/legs.png'); sh=L.shape; hip,knee=(395,165),(372,520)
    pel=keep(L,poly(sh,[(0,0),(547,0),(547,120),(500,250),(420,262),(330,262),(215,250),(180,300),(0,300)])); th=keep(L,np.clip(poly(sh,[(195,120),(545,90),(540,200),(500,545),(225,545),(200,300)])*1.,0,1)); si=keep(L,poly(sh,[(225,470),(500,470),(547,1013),(0,1013),(0,850),(230,800)]))
    P={k:{**v,'img':'../../cast/sewer/'+v['img']} for k,v in r['parts'].items() if k!='legs'}
    for k in P:
        if 'faces' in P[k]: P[k]['faces']={a:'../../cast/sewer/'+b for a,b in P[k]['faces'].items()}
    def q(n,a): b,o=trim(a); sv('knitter/'+n,b); return o
    o=q('pelvis',pel); P['pelvis']=dict(img='pelvis.png',pivot=[hip[0]-o[0],hip[1]-o[1]],z=0); pt=P['torso']; pt.update(parent='pelvis',at=[411.9-o[0],98.4-o[1]])
    o2=q('thigh',th); P['thigh']=dict(img='thigh.png',pivot=[hip[0]-o2[0],hip[1]-o2[1]],z=2.,parent='pelvis',at=[hip[0]-o[0],hip[1]-o[1]],rest=-78)
    o3=q('shin',si); P['shin']=dict(img='shin.png',pivot=[knee[0]-o3[0],knee[1]-o3[1]],z=1.8,parent='thigh',at=[knee[0]-o2[0],knee[1]-o2[1]],rest=74)
    T=rd(CA+'sewer/torso.png').copy(); T[150:560,:57]=0; sv('knitter/torso',T); P['torso']['img']='torso.png'          # his old needle stuck out behind
    rigsave('knitter',P,[330-o[0],262-o[1]],r['height'])
def scarf():
    W,Hh=3072,120; n=11; cw=Hh/n; rowh=11.; y,x=np.mgrid[0:Hh,0:W].astype(np.float32); c=np.floor(y/cw); fy=y/cw-c; v=np.abs(fy-.5)*2; ph=(x-(1-v)*rowh*.62)/rowh; row=np.floor(ph); f=ph-row
    lum=.62+.52*np.sin(np.pi*f)**.7; lum*=1-.55*np.exp(-((fy-.0)/.09)**2)-.55*np.exp(-((1-fy)/.09)**2)-.30*np.exp(-((fy-.5)/.07)**2); rng=np.random.default_rng(3); rr=rng.normal(0,.05,W//11+3); cc=rng.normal(0,.05,(n+1,W//11+3)); lum*=1+rr[np.clip(row,0,W//11).astype(int)]+cc[c.astype(int).clip(0,n),np.clip(row,0,W//11).astype(int)]
    lum*=1+.10*np.sin(x/61.)*np.sin(x/173.)+.03*grain(Hh,W,.7,1); ed=np.minimum(y,Hh-y); lum*=np.clip(.62+ed/22,0,1); base=np.array([34,38,186],np.float32); hi=np.array([74,86,226],np.float32); L=lum[...,None]; a=base*np.minimum(L,1.05)+(hi-base)*np.clip(L-.85,0,1)*1.3
    e=ed+1.6*np.sin(ph*2*np.pi)*1.; al=np.clip(e-2,0,1); a=np.where(e[...,None]<6,a*.35+INK*.4,a); sv('scarf',np.dstack([a,al*255]))
    I=Ink(120,150)          # fringe, hangs down from y=0
    for i in range(9): X=8+i*13; s_=(-1)**i*2; I.line([(X,-4),(X+s_,60),(X+2*s_,128+((i*37)%17))],11,(74,20,20),(1,.6)); I.line([(X,-4),(X+s_,60),(X+2*s_,126+((i*37)%17))],7,(196,46,40),(1,.6))
    sv('fringe',I.out())
    I=Ink(560,60)          # needle, points right, knob left
    I.fill([(18,26),(60,24),(470,24),(545,30),(470,36),(60,36),(18,34)],(226,205,160),tone=0); I.line([(18,25),(60,23),(470,23),(548,30)],4.5); I.line([(18,35),(60,37),(470,37),(548,30)],5.5); I.fill(0,(170,60,42),m=ell((60,560),(18,30),(14,14))); I.line([(18+14*math.cos(k*.3),30+14*math.sin(k*.3)) for k in range(22)],4.5,taper=(1,1)); sv('needle',I.out())
    I=Ink(260,250); I.fill(0,(192,42,38),m=ell((250,260),(130,125),(112,108)))          # ball of wool
    for a0,b,rot in((112,108,0),(112,60,20),(110,30,20),(108,62,-50),(110,34,-52),(80,104,8),(44,106,8),(108,84,75)):
        t=np.linspace(-.1,3.3 if b<100 else 6.4,40); c_,s_=math.cos(math.radians(rot)),math.sin(math.radians(rot)); I.line([(130+a0*math.cos(u)*c_-b*math.sin(u)*s_,125+a0*math.cos(u)*s_+b*math.sin(u)*c_) for u in t],6 if b>100 else 4.5,(70,14,16),(.5,.5),only=True)
        if b<100: I.line([(130+a0*math.cos(u)*c_-b*math.sin(u)*s_+3,125+a0*math.cos(u)*s_+b*math.sin(u)*c_-7) for u in t[4:-6]],3.5,(232,96,80),(.2,.2),only=True)
    sv('wool',I.out())
# ------------------------------------------------------------------ the official of the queue
def official():
    a=rd(H3+'official_funnel.png'); s=a.shape; arm=poly(s,[(560,640),(600,628),(660,560),(760,480),(780,430),(916,440),(916,560),(780,570),(740,700),(610,740),(575,700)])
    arm=np.where((np.mgrid[0:s[0],0:s[1]][1]<592)&(np.mgrid[0:s[0],0:s[1]][0]<900),0,arm); head=poly(s,[(150,0),(480,0),(480,520),(400,545),(330,552),(240,520),(180,480),(140,420)]); body=1-np.clip(poly(s,[(150,0),(480,0),(480,505),(390,520),(330,530),(250,505),(185,470),(140,420)])+arm,0,1); shin=poly(s,[(0,1260),(170,1270),(250,1300),(110,1450),(80,1588),(0,1588)])*0
    pieces(a,'official',dict(body=(body,(420,900),None,1),arm=(arm,(604,680),'body',.5),head=(head,(318,528),'body',2)),(400,1545),.6)
    I=Ink(90,1500); I.fill([(33,30),(57,30),(60,1490),(32,1490)],(126,84,44),streak=(1.2,60,60)); I.line([(33,30),(30,700),(32,1490)],7,taper=(1,1)); I.line([(57,30),(60,700),(59,1490)],9,taper=(1,1)); I.fill(0,(206,160,58),m=ell((1500,90),(45,42),(32,34))); I.line([(45+32*math.cos(k*.3),42+34*math.sin(k*.3)) for k in range(22)],6,taper=(1,1))
    for y in(110,130): I.line([(32,y),(58,y+3)],8,(200,150,60),taper=(1,1))
    sv('staff',rz(I.out(),.6))
    I=Ink(70,560); I.fill([(24,40),(46,40),(48,540),(22,540)],(104,70,42),streak=(1.,40,60)); I.fill(0,(168,58,40),m=ell((560,70),(35,30),(20,20))); I.line([(24,46),(22,540)],6,taper=(1,1)); I.line([(46,46),(48,540)],7.5,taper=(1,1)); I.line([(35+20*math.cos(k*.3),30+20*math.sin(k*.3)) for k in range(22)],5,taper=(1,1)); I.fill([(8,540),(62,540),(66,558),(4,558)],(92,62,40)); I.line([(6,541),(64,541)],5); sv('post',I.out())
    w=1024; I=Ink(w,40); I.fill([(0,7),(w,7),(w,33),(0,33)],(178,44,40),soft=0)          # rope: runs along a line, twisted, red and gold
    for i in range(-2,w//22+2): I.line([(i*22,35),(i*22+12,20),(i*22+20,5)],8,(206,164,74),(1,1),only=True); I.line([(i*22+7,35),(i*22+18,20),(i*22+26,5)],3.,(60,20,20),(1,1),only=True)
    I.line([(0,6),(w,6)],4,taper=(1,1),smooth=False); I.line([(0,34),(w,34)],5,taper=(1,1),smooth=False); sv('rope',I.out())
    b=rd('assets/cut/s23/blue_low.png'); q=trim(keep(b,np.clip(poly(b.shape,[(80,330),(330,330),(330,454),(80,454)])-poly(b.shape,[(150,330),(330,330),(330,372),(240,392),(200,392),(150,352)]),0,1)))[0]; sv('shoes_raw',q)
    I=Ink(300,130)          # the empty shoes of the man in blue, side by side, black leather, open at the top
    for dx,dy in((60,0),(0,14)):
        I.fill([(52+dx,40+dy),(108+dx,38+dy),(122+dx,62+dy),(170+dx,74+dy),(196+dx,92+dy),(190+dx,106+dy),(60+dx,108+dy),(46+dx,96+dy)],(62,54,56),streak=(20,2,22)); I.fill(0,(24,18,18),m=ell((130,300),(80+dx,42+dy),(27,8))); I.line([(52+dx,40+dy),(46+dx,96+dy),(60+dx,108+dy),(190+dx,107+dy),(197+dx,92+dy),(170+dx,74+dy),(122+dx,62+dy),(108+dx,38+dy)],5,taper=(1,1)); I.line([(53+dx,41+dy),(80+dx,34+dy),(107+dx,39+dy)],4,(150,130,110),taper=(1,1)); I.line([(60+dx,102+dy),(188+dx,101+dy)],4,(150,118,84),taper=(1,1)); I.line([(122+dx,66+dy),(138+dx,80+dy),(168+dx,82+dy)],2.5,(140,130,126))
    sv('shoes',rim(I.out(),3))
QUEUE=[('hood_grin',0,1.),('tint/beak_official',0,.95),('tint/hood_drinker',1,1.05),('tint/duck_pusher',0,.72),('sq_waiter',1,.95),('deer_man',0,1.2),('tint/hat_pusher',0,.7),('tint/giantess_barrel',0,1.3),('mason_red',0,.8),('tint/fish_ladder',0,.85),('kk_hat_frog',0,.8),('tr_jinn_green',1,1.),('pegleg_dancer',0,.9),('div_orange_skirt',1,1.05),('kk_flag_goblin',0,1.15),('tint/fish_walker',1,.75),('snout_bell',0,.7),('rat_nurse',0,.6),('tr_jinn_mauve',1,1.),('cn_table_head',1,.95),('star_pilgrim',0,.85),('bagpipe_player',1,.9),('coin_pourer',0,.9),('kk_pink_oneeye',0,.8)]
def queue():
    """24 who wait: all turned to the right, 340 px high at most"""
    out=[]
    for i,(n,fl,k) in enumerate(QUEUE):
        a=rd((H3 if os.path.exists(H3+n+'.png') else D3)+n+'.png'); a=trim(a)[0]; a=a[:,::-1] if fl else a
        if n=='coin_pourer': g=a[...,:3].mean(2,keepdims=True)/255; a=np.dstack([g*np.array([150,196,214],np.float32),a[...,3]])
        elif n=='rat_nurse': g=a[...,:3].mean(2,keepdims=True)/255; a=np.dstack([g*np.array([110,150,200],np.float32),a[...,3]])
        elif n in('snout_bell',) : pass
        a=fit(a,340); m=a[...,3]>40; lo=a.shape[0]-1; xs=np.where(m[int(a.shape[0]*.93):].any(0))[0]; sv(f'queue/q{i:02d}',a); out.append([k,float(xs.mean()/a.shape[1])])
    json.dump(out,open(O+'queue/queue.json','w'))
# ------------------------------------------------------------------ the umbrella that fears rain
def hue(a,src,dst,k=1.):
    """turns cloth of one colour towards another, line and grain stay"""
    l=a[...,:3].mean(2,keepdims=True)/255; t=np.array(dst[::-1],np.float32)*np.clip(l/src,0,1.25); b=a.copy(); b[...,:3]=a[...,:3]*(1-k)+t*k; return b
def umbrella():
    a=rd(D3+'kasa_oneleg_shut.png'); s=a.shape; can=poly(s,[(0,0),(269,0),(269,790),(170,905),(95,905),(0,760)]); c=keep(a,can); y,x=np.mgrid[0:s[0],0:s[1]].astype(np.float32); C=hue(c,.80,(226,122,104),.72)
    band=((y>345)&(y<425))[...,None]*1.; C[...,:3]=C[...,:3]*(1-band*.6)+hue(c,.8,(94,132,128),1.)[...,:3]*band*.6
    m=ell(s,(172,630),(46,44),0,3)[...,None]; loc=cv2.GaussianBlur(C[...,:3],(0,0),26); C[...,:3]=C[...,:3]*(1-m)+loc*m          # the small old eye goes, a large one comes on top
    edge=(np.minimum(cv2.distanceTransform((c[...,3]>128).astype(np.uint8),cv2.DIST_L2,5)/9,1))[...,None]; C[...,:3]=C[...,:3]*edge+c[...,:3]*(1-edge); q,o=trim(C); sv('umbrella/shut',q); print('shut',q.shape,o)
    h,w=q.shape[:2]; cx=(118-o[0]); W=760          # half open: the same cloth, spread to a bell, its hem in scallops between the ribs
    yy,xx=np.mgrid[0:560,0:W].astype(np.float32); u=(xx-W/2); v=yy/540; half=22+ (W/2-40)*np.clip(v,0,1)**.72; sx=u/np.maximum(half,1); sc=.045*np.abs(np.sin(sx*math.pi*2.5)); vv=np.clip(v/(.93+sc+.05*(1-sx**2)),0,1.2); hw=np.interp(vv*h,np.arange(h),[(q[i,:,3]>128).sum()/2 for i in range(h)]); cc=np.interp(vv*h,np.arange(h),[np.where(q[i,:,3]>128)[0].mean() if (q[i,:,3]>128).any() else cx for i in range(h)])
    qq=q[:int(790)]; P=cv2.remap(q[...,:3],(cc+sx*(hw-9)).astype(np.float32),(vv*790).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); al=np.clip((1-np.abs(sx))*half/1.2,0,1)*np.clip((1-vv)*540/1.2,0,1)*(yy>3); P=np.dstack([P,al*255]); I=Ink(W,560); I.c=P[...,:3].copy(); I.a=al.copy()
    for r in(-1,-.6,-.2,.2,.6,1): I.line([(W/2+r*(22+(W/2-40)*k**.72),k*(500+22*(1-r*r))) for k in np.linspace(.01,1,20)],6 if abs(r)==1 else 4.5,taper=(1,1),only=True)
    hem=[(W/2+r*(W/2-18),540*(.93+.045*abs(math.sin(r*math.pi*2.5))+.05*(1-r*r))) for r in np.linspace(-1,1,60)]; I.line(hem,7,taper=(1,1),only=True); sv('umbrella/half',rim(I.out(),6))
    b=rd(D3+'kasa_oneleg_open.png'); s=b.shape; can=poly(s,[(0,0),(982,0),(982,262),(560,262),(560,250),(510,250),(505,262),(0,262)],0); can*=1.; c=keep(b,can); c[250:,500:560,3]=0
    for ex in(512,623): m=ell(s,(ex,158),(26,24),0,2)[...,None]; c[...,:3]=c[...,:3]*(1-m)+np.array([168,170,222],np.float32)*m
    pk=(cv2.cvtColor(c[...,:3].clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV)[...,1]>28)&(c[...,2]>c[...,0]+16); pk=pk&(cv2.distanceTransform((c[...,3]>128).astype(np.uint8),cv2.DIST_L2,5)>9); pk=cv2.GaussianBlur(pk.astype(np.float32),(0,0),1.2)[...,None]; C=hue(c,.80,(226,122,104),.72); c[...,:3]=c[...,:3]*(1-pk)+C[...,:3]*pk; q,o=trim(c); sv('umbrella/open',q); print('open',q.shape,o,'pole x',525-o[0])
    l,o=trim(keep(b,poly(s,[(380,505),(600,505),(600,922),(380,922)]))); sv('umbrella/leg',l); print('leg',l.shape,o,'ankle/pole x',525-o[0])
    I=Ink(44,420); I.fill([(10,0),(34,0),(34,420),(10,420)],(214,182,116),soft=0,streak=(1,40,50)); I.line([(10,0),(10,420)],5,taper=(1,1)); I.line([(34,0),(34,420)],5.5,taper=(1,1)); I.line([(22,0),(22,420)],2.5,taper=(1,1)); sv('umbrella/pole',I.out())
    for n in('open','shut','worry'):
        I=Ink(240,170); E=[(14,92),(60,42),(120,24),(180,42),(226,92),(180,130),(120,142),(60,130)]
        if n=='shut':
            I.fill(E,(214,128,108)); I.line([(12,88),(60,116),(120,128),(180,116),(228,88)],11,taper=(.5,.5))
            for i,(X,Y,d) in enumerate(((40,108,-10),(78,122,-5),(120,130,0),(162,122,5),(200,108,10))): I.line([(X,Y),(X+d,Y+22)],6,taper=(1,.3))
            I.line([(30,64),(120,40),(210,64)],5)
        else:
            I.fill(E,(244,234,206)); c0=(120,84) if n=='open' else (128,62); I.fill(0,(196,150,46),m=ell((170,240),c0,(37,38))); I.fill(0,(28,20,22),m=ell((170,240),c0,(19,20))); I.fill(0,(250,244,230),m=ell((170,240),(c0[0]-9,c0[1]-10),(6,6))); I.line([(c0[0]+37*math.cos(k*.3),c0[1]+38*math.sin(k*.3)) for k in range(22)],5,taper=(1,1),only=True)
            I.a*=0; I.a+=poly((170,240),E,.7); I.line([(12,93),(60,42),(120,23),(180,42),(228,93)],10,taper=(.5,.5)); I.line([(12,93),(60,130),(120,143),(180,130),(228,93)],6,taper=(.5,.5)); I.line([(38,36),(120,2 if n=='open' else 8),(202,30)],6 if n=='open' else 8)
        sv('umbrella/eye_'+n,I.out())
    I=Ink(330,130)          # its arm: thin, striped sleeve of print ink, an open palm turned up at the right end
    I.fill([(6,62),(120,72),(196,62),(228,70),(300,58),(322,60),(318,70),(262,84),(300,86),(296,96),(236,100),(196,92),(120,98),(8,94)],(232,190,160)); I.fill([(6,58),(92,66),(96,102),(6,100)],(96,132,128))
    I.line([(4,60),(92,67),(120,71),(196,62),(226,68),(300,56),(324,61),(318,70),(262,82),(300,84),(298,97),(236,102),(196,93),(120,99),(94,103),(4,99)],6,taper=(1,1)); I.line([(204,62),(212,38),(226,34),(230,46),(226,68)],6,taper=(1,1)); I.fill([(206,64),(213,40),(225,37),(227,47),(224,68)],(232,190,160)); I.line([(204,64),(212,38),(226,34),(230,46),(226,68)],5,taper=(1,1)); I.line([(94,66),(97,102)],6,taper=(1,1))
    for X in range(110,190,14): I.line([(X,74),(X+5,84)],3)
    sv('umbrella/arm',rim(I.out(),4))
    I=Ink(520,560)          # toadstool
    I.fill([(228,230),(296,230),(300,380),(322,520),(300,546),(220,546),(204,520),(224,380)],(226,208,170),streak=(2,40,40)); I.fill([(40,238),(150,268),(262,276),(376,268),(480,238),(430,292),(262,306),(96,292)],(196,166,126)); cap=[(24,236),(48,150),(120,70),(215,28),(300,26),(390,62),(464,140),(496,236),(400,262),(262,272),(130,264)]; I.fill(cap,(190,56,40))
    M=poly((560,520),cap,1)
    for X,Y,a_,b_ in((130,160,30,22),(236,84,34,20),(346,120,30,24),(430,190,24,20),(226,196,38,26),(336,214,28,18),(70,214,18,14)): I.fill(0,(236,220,184),m=ell((560,520),(X,Y),(a_,b_))*M); I.line([(X+a_*math.cos(k*.3+.4),Y+b_*math.sin(k*.3+.4)) for k in range(12)],4,only=True)
    for k in range(13): x0=60+k*34; I.line([(x0,250+8*math.sin(k*.26)),(262+(x0-262)*.45,300)],3,only=True)
    for k in range(16): x0=300+k*12; I.line([(x0,60+k*8),(x0+22,96+k*10)],3.,only=True)
    I.line(cap+[cap[0]],8,taper=(1,1)); I.line([(40,238),(96,292),(262,307),(430,292),(480,238)],6); I.line([(228,300),(224,380),(204,520),(220,547),(300,547),(322,520),(300,380),(296,300)],7,taper=(1,1))
    for k in range(6): I.line([(286-k*4,320+k*30),(300-k*2,350+k*30)],3)
    sv('umbrella/toadstool',rim(I.out(),6))
# ------------------------------------------------------------------ the door and the one who carries it
def door():
    W,Hh=420,760; I=Ink(W,Hh); T=(100,78,56)
    I.fill([(0,0),(W,0),(W,Hh),(W-44,Hh),(W-44,46),(44,46),(44,Hh),(0,Hh)],(128,88,52),soft=.6,streak=(2,60,90)); I.line([(3,Hh-2),(3,3),(W-3,3),(W-3,Hh-2)],8,taper=(1,1),smooth=False); I.line([(44,Hh),(44,46),(W-44,46),(W-44,Hh)],7,taper=(1,1),smooth=False); I.line([(3,3),(44,46)],4); I.line([(W-3,3),(W-44,46)],4)
    for k in range(9): y=90+k*76; I.line([(12,y),(18,y+30),(14,y+52)],3); I.line([(W-30,y+20),(W-24,y+50),(W-28,y+66)],3)
    sv('door/frame',I.out())
    w,h=332,712; I=Ink(w,h); C=[(92,104,96),(104,112,100),(88,98,92),(100,108,98),(94,102,94)]
    for i in range(5): x0,x1=i*w/5,(i+1)*w/5; I.fill([(x0,0),(x1,0),(x1,h),(x0,h)],C[i],soft=.4,streak=(1.4,70,110))
    for i in range(6): I.line([(min(w-3,max(3,i*w/5)),0),(min(w-3,max(3,i*w/5))+(-1)**i*2,h/2),(min(w-3,max(3,i*w/5)),h)],7 if i in(0,5) else 4.5,taper=(1,1))
    r=np.random.default_rng(4)
    for i in range(46): x=r.uniform(8,w-8); y=r.uniform(20,h-90); I.line([(x,y),(x+r.uniform(-2,2),y+r.uniform(20,36)),(x+r.uniform(-3,3),y+r.uniform(50,85))],2.2)
    for kx,ky in((46,300),(230,520),(166,120)): [I.line([(kx+q*math.cos(k*.4),ky+q*1.7*math.sin(k*.4)) for k in range(16)],2.2) for q in(5,10)]
    for y in(96,560):          # iron straps, hinges left
        I.fill([(0,y-17),(180,y-15),(228,y-26),(262,y),(228,y+26),(180,y+15),(0,y+17)],(58,54,58)); I.line([(0,y-17),(180,y-15),(228,y-26),(262,y),(228,y+26),(180,y+15),(0,y+17)],5,taper=(1,1),smooth=False); [I.fill(0,(170,150,120),m=ell((h,w),(X,y),(5,5))) for X in(26,84,142,222)]
    I.fill([(256,318),(318,318),(318,420),(256,420)],(66,60,60)); I.line([(256,318),(318,318),(318,420),(256,420),(256,318)],5,taper=(1,1),smooth=False); I.line([(286+17*math.cos(k*.3+1.3),350+17*math.sin(k*.3+1.3)) for k in range(22)],6,(204,172,104),taper=(1,1)); K=ell((h,w),(287,388),(11,11))+poly((h,w),[(281,392),(293,392),(299,412),(275,412)]); I.fill(0,(10,6,8),m=np.clip(K,0,1)); I.line([(3,3),(w-3,3),(w-3,h-3),(3,h-3),(3,3)],7,taper=(1,1),smooth=False); sv('door/leaf',I.out())
    a=rd(H3+'mason_blue.png'); s=a.shape; y,x=np.mgrid[0:s[0],0:s[1]].astype(np.float32); hd=np.clip(ell(s,(388,190),(98,82),0,1.2)+poly(s,[(286,185),(300,130),(318,104),(345,92),(372,100),(400,112),(360,150),(320,200)],1.2),0,1); lum=a[...,:3].mean(2); tray=(y<245)&(lum>92)&(x<560)&(a[...,2]<a[...,1]+34); tray=cv2.dilate(tray.astype(np.uint8),el(3)); tray=cv2.GaussianBlur(tray.astype(np.float32),(0,0),1)
    base=np.where(y<232,np.where(x>560,1,hd*(1-tray*(y<150))),1); base=np.where((y<262)&(x<300)&(y<232+0*x),np.minimum(base,hd),base); a=keep(a,cv2.GaussianBlur(base.astype(np.float32),(0,0),.8)); b=a[...,3]; n,L,st,_=cv2.connectedComponentsWithStats((b>40).astype(np.uint8)); a[...,3]*=(L==1+np.argmax(st[1:,4]))
    arm=poly(s,[(455,262),(520,240),(660,90),(660,40),(736,40),(736,150),(560,330),(500,372),(455,390),(420,330)]); head=np.clip(hd*(y<268),0,1); fl=poly(s,[(150,585),(250,590),(440,735),(436,820),(350,990),(380,1160),(215,1160),(262,980),(330,800),(230,745),(140,712)]); bl=poly(s,[(20,668),(140,690),(240,760),(262,900),(270,1310),(100,1310),(150,900)])
    body=np.clip(1-arm*(x>470)-fl*(x>206)-bl*(y>742)*(x<262),0,1)*(1-head*(y<225)); body=np.where((y>560)&(x>215),0,body); body=np.where(y>790,0,body); pieces(a,'porter',dict(body=(body.astype(np.float32),(150,640),None,2),legB=(bl,(110,715),'body',1),legF=(fl,(170,655),'body',3),arm=(arm,(462,315),'body',3.5),head=(head.astype(np.float32),(372,258),'body',4)),(180,1300),.62)
    H=rd('assets/plates/s02/house_done.png'); D=poly(H.shape,[(194,421),(255,424),(256,700),(196,690)],1.2); y,x=np.mgrid[0:H.shape[0],0:H.shape[1]].astype(np.float32); inside=np.dstack([14+18*(y-420)/280+grain(*H.shape[:2],3,1,3)+k for k in(6,2,0)]); hole=H.copy(); hole[...,:3]=H[...,:3]*(1-D[...,None])+inside*D[...,None]; I=Ink(H.shape[1],H.shape[0]); I.c=hole[...,:3]; I.a=hole[...,3]/255; I.line([(194,692),(194,421),(256,424),(256,702)],4,(66,46,34),taper=(1,1),smooth=False); [I.line([(195,yy),(203,yy+1)],5,(150,140,130),taper=(1,1)) for yy in(470,640)]; sv('door/house_nodoor',I.out())
# ------------------------------------------------------------------ the horned bird, its eggs, its chick
def nest():
    B='assets/cut/s23/birds/'; k=2.; eye=dict(sit=(284,170),look=(280,157),open=(310,169),up=(322,204),land=None,mid=None); out={}
    for n,e in dict(sit=(284,170),look=(280,157),open=(310,169),up=(322,204)).items():
        a=rz(rd(B+f'ash_{n}.png'),k); c=a[...,:3]; c+=(c-cv2.GaussianBlur(c,(0,0),2))*.9; c=c*.72+cv2.GaussianBlur(c,(0,0),12)*.28; al=a[...,3]/255; al=np.clip((al-.35)/.3,0,1); l=c.mean(2,keepdims=True); gr=np.random.default_rng(4).normal(0,1,l.shape[:2]).astype(np.float32); gr=cv2.GaussianBlur(gr,(0,0),4.,sigmaY=.9)*22; l=l+gr[...,None]; c=c+gr[...,None]; c=l*.55*np.array([1.02,.98,1.06],np.float32)+c*.45; I=Ink(a.shape[1],a.shape[0]); I.c=c*np.array([1.05,1.0,1.02],np.float32); I.a=al
        dt=cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5); g=np.clip((4.2-dt)/2.4,0,1)[...,None]*(al>.5)[...,None]; I.c=I.c*(1-g*.75)+INK*g*.75; dog=np.clip((cv2.GaussianBlur(l[...,0],(0,0),6)-l[...,0]-4)/16,0,1)[...,None]; I.c=I.c*(1-dog*.22)+INK*dog*.22
        x,y=e[0]*k,e[1]*k; f=1. if n in('sit','look') else 1.
        for dx,l_ in((-26,1.),(-4,1.08)):          # two horns, bent back, ringed
            p=[(x+dx,y-26),(x+dx-4,y-52*l_),(x+dx-20,y-76*l_),(x+dx-42,y-86*l_)]; I.line(p,17,(40,30,26),(1,.12),wob=0); I.line([(q[0]+1,q[1]) for q in p],10,(222,196,140),(1,.05),wob=0)
            for q in(.25,.45): I.line([(x+dx-6-14*q,y-30-60*q),(x+dx+8-14*q,y-34-60*q)],2.5)
        I.fill(0,(250,196,60),m=ell(a.shape,(x,y),(9,9))); I.fill(0,(20,10,10),m=ell(a.shape,(x+2,y),(4.5,5))); I.line([(x+10*math.cos(q*.35),y+10*math.sin(q*.35)) for q in range(19)],3.4,taper=(1,1)); q=I.out()[40:680,150:760]; sv('nest/bird_'+n,q)
    I=Ink(560,240); r=np.random.default_rng(8)          # nest of twigs
    for i in range(150): t=r.uniform(-1,1); d=r.uniform(0,1); x=280+t*250*(1-.25*d); y=78+d*120*(1-t*t*.55)+t*t*10; L=r.uniform(50,110); a_=r.uniform(-.35,.35)+t*.5*(1-d)-t*.25; I.line([(x-L/2*math.cos(a_),y-L/2*math.sin(a_)),(x+6,y+5),(x+L/2*math.cos(a_),y+L/2*math.sin(a_))],r.uniform(7,11),(48,34,26)); I.line([(x-L/2*math.cos(a_),y-L/2*math.sin(a_)-1),(x+6,y+4),(x+L/2*math.cos(a_),y+L/2*math.sin(a_)-1)],r.uniform(3,5.5),[(168,128,78),(134,98,60),(190,152,96),(112,84,58)][i%4])
    sv('nest/nest',I.out())
    for n in('egg','egg_crack','egg_top','egg_low'):
        I=Ink(170,210); E=[(85+66*math.cos(t)*(1-.10*math.sin(t)*-1),110+ (84 if math.sin(t)<0 else 76)*math.sin(t)) for t in np.linspace(0,2*math.pi,50)]; Z=[(10,104),(34,122),(52,98),(74,120),(96,96),(118,120),(138,98),(162,112)]; M=poly((210,170),E,.7); I.fill(E,(232,218,186)); 
        r=np.random.default_rng(2); [I.fill(0,(170,140,104),m=ell((210,170),(r.uniform(28,140),r.uniform(40,176)),(r.uniform(2,5),r.uniform(2,5)))*M) for _ in range(30)]; [I.line([(132-k*3,70+k*14),(144-k*2,84+k*14)],2.6,only=True) for k in range(7)]; I.line(E,6,taper=(1,1))
        if n!='egg': I.line(Z,5 if n=='egg_crack' else 6,taper=(.7,.7),smooth=False)
        a=I.out()
        if n=='egg_top': a=keep(a,poly(a.shape,[(0,0),(170,0)]+Z[::-1]))
        if n=='egg_low': a=keep(a,poly(a.shape,Z+[(170,210),(0,210)]))
        sv('nest/'+n,a)
    I=Ink(240,300); r=np.random.default_rng(6)          # the chick: down, two very small horns
    I.fill(0,(226,176,72),m=np.clip(ell((300,240),(116,206),(76,70))+ell((300,240),(126,112),(58,56)),0,1))
    for i in range(420):
        t=r.uniform(0,6.28); q=r.uniform(.2,1.)**.5; c_=(116,206,76,70) if r.random()<.62 else (126,112,58,56); x,y=c_[0]+c_[2]*q*math.cos(t),c_[1]+c_[3]*q*math.sin(t); d=r.uniform(7,14); I.line([(x,y),(x+d*math.cos(t)*.6,y+d*math.sin(t)*.6+4)],2.4 if q<.9 else 3.4,[(150,98,34),(250,214,120),(120,74,30),(238,196,96)][i%4])
    for X,d in((104,-4),(140,4)): I.line([(X,66),(X+d,46),(X+d*3,28)],13,(40,28,24),(1,.15),wob=0); I.line([(X,64),(X+d,46),(X+d*2.6,33)],7,(226,200,150),(1,.1),wob=0)
    I.fill(0,(250,214,110),m=ell((300,240),(146,104),(15,16))); I.fill(0,(18,12,14),m=ell((300,240),(150,105),(8,10))); I.line([(130,97),(146,87),(162,96)],4)          # seen from the side: it does not look at us
    I.fill([(172,110),(196,112),(220,126),(194,136),(170,134)],(214,104,44)); I.line([(172,110),(196,111),(221,126),(194,137),(170,134)],3.8,taper=(1,1)); I.line([(172,123),(196,125),(216,126)],2.6); [I.line([(X,272),(X-2,290),(X-14,296)],6,(196,92,40)) or I.line([(X-2,288),(X+12,296)],6,(196,92,40)) for X in(96,134)]; sv('nest/chick',I.out())
    d=rd('assets/plates/s23/dove.png'); m=poly(d.shape,[(0,0),(596,0),(596,690),(560,700),(520,692),(120,706),(100,690),(0,520)]); q,o=trim(keep(d,m)); q[...,:3]=q[...,:3]*1.05; sv('nest/dovecote',q); print('dovecote',q.shape,o)
# ------------------------------------------------------------------ the one under the cloth
def cloth():
    sys.path.insert(0,'.'); from kit.puppet import mat
    r=json.load(open(CA+'cloak_one/rig.json')); P=r['parts']; W,Hh=1000,1360; base=mat(480,1300,0,1,1,*r['foot']); M={}
    def go(n):
        if n not in M: p=P[n]; M[n]=base@mat(p['pivot'][0],p['pivot'][1],0,1,1,*p['pivot']) if not p.get('parent') else go(p['parent'])@mat(*p['at'],p.get('rest',0),p.get('scale',1),p.get('scale',1),*p['pivot'])
        return M[n]
    im=np.zeros((Hh,W,4),np.float32)
    for n in sorted(P,key=lambda n:P[n].get('z',0)):
        m=go(n)
        if 'claw' in n or n=='foot': continue
        a=rd(CA+'cloak_one/'+P[n]['img']); a[...,:3]*=a[...,3:]/255; b=cv2.warpAffine(a,m[:2],(W,Hh),flags=cv2.INTER_AREA); k=b[...,3:]/255; im=im*(1-k)+b
    k=np.maximum(im[...,3:]/255,1e-4); im[...,:3]/=k; im[...,:3]=im[...,:3]; q,o=trim(im); sv('cloth/empty',q); print('cloth',q.shape,o,'foot',480-o[0],1300-o[1])
    # hanging, freshly washed: brighter, held at two corners, square like a sheet
    w,h=620,640; y,x=np.mgrid[0:h,0:w].astype(np.float32); src=q[400:500,392:492,:3]; src=np.vstack([np.hstack([src,src[:,::-1]]),np.hstack([src[::-1],src[::-1,::-1]])]); src=np.tile(src,(3,3,1)); t=cv2.resize(src,(w,h),interpolation=cv2.INTER_CUBIC); t=t-cv2.GaussianBlur(t,(0,0),24)+np.array([132,172,160],np.float32); I=Ink(w,h); f=sum(np.exp(-((x-c-(y/h)*d)/s_)**2)*v for c,d,s_,v in((90,20,26,-.10),(150,30,34,.09),(250,-10,30,-.12),(330,-26,36,.10),(430,10,28,-.12),(510,-20,30,.09)))
    out=[(12,10),(120,30),(310,44),(500,30),(608,10),(600,300),(612,612),(520,626),(420,600),(310,630),(200,602),(100,628),(10,610),(20,300)]; I.c=(t*np.array([.98,1.10,1.06])*(1+f)[...,None]).astype(np.float32)+grain(h,w,1,3,4)[...,None]; I.a=poly((h,w),out,.8)
    for c,d in((90,20),(250,-10),(430,10),(520,-24),(170,34)): I.line([(c,60),(c+d*.6,300),(c+d,560)],9,(58,66,46),(.1,.3),only=True)
    I.line(out+[out[0]],11,(48,54,40),taper=(1,1)); sv('cloth/washed',rim(I.out(),5))
# ------------------------------------------------------------------ pictures on the painter's easel
def easel():
    a=rd('assets/cut/s02/easel_4.png'); s=a.shape; Q=np.array([[648,186],[1215,186],[690,1290],[196,1052]],np.float32); m=poly(s,Q,1.5)
    w,h=560,960; can=cv2.warpPerspective(a[...,:3],cv2.getPerspectiveTransform(Q,np.float32([[0,0],[w,0],[w,h],[0,h]])),(w,h)); back=lambda c:cv2.warpPerspective(c,cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),Q),(s[1],s[0]),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    def put(c,n): z=a.copy(); z[...,:3]=a[...,:3]*(1-m[...,None])+back(c)*m[...,None]; sv('easel/'+n,rz(z,.5))
    l=can.mean(2)/255; y,x=np.mgrid[0:h,0:w].astype(np.float32); I=Ink(w,h); I.a[:]=1; sky=np.clip((430-y)/60,0,1)[...,None]; I.c=((np.array([20,26,60])*(1-l[...,None])+np.array([44,110,226])*l[...,None])*(1-sky)+(np.array([24,22,40])+np.array([20,60,170])*np.clip(y/430,0,1)[...,None]**1.6*(.6+l[...,None]*.7))*sky).astype(np.float32)          # the same valley, burning
    r=np.random.default_rng(3)
    for i in range(24):
        X=20+i*23+r.uniform(-8,8); Y=470+90*math.sin(i*.7)+r.uniform(-20,20); H_=r.uniform(120,300)
        for k,(c,q) in enumerate((((176,34,20),1.),((236,110,30),.72),((255,214,96),.42))): ww=(40-k*11)*r.uniform(.8,1.2); I.fill([(X-ww/2,Y),(X-ww*.62,Y-H_*q*.4),(X-ww*.1,Y-H_*q*.7),(X+ww*.2,Y-H_*q),(X+ww*.35,Y-H_*q*.6),(X+ww*.6,Y-H_*q*.35),(X+ww/2,Y+6)],c,soft=1.2)
    put(I.c,'fire')
    def sitter(c,cx,cy,hh):
        P=json.load(open(CA+'sitter/rig.json')); from kit.puppet import mat; r_=P['parts']; k=hh/P['height']; b=mat(cx,cy,0,k,k,*P['foot']); M={}
        def go(n):
            if n not in M: p=r_[n]; M[n]=b@mat(p['pivot'][0],p['pivot'][1],0,1,1,*p['pivot']) if not p.get('parent') else go(p['parent'])@mat(*p['at'],p.get('rest',0),p.get('scale',1),p.get('scale',1),*p['pivot'])
            return M[n]
        for n in sorted(r_,key=lambda n:r_[n].get('z',0)):
            if r_[n].get('grp'): continue
            t=go(n); kk=max(k*1.0,.05); im=rz(rd(CA+'sitter/'+r_[n]['img']),kk); S_=np.diag([1/kk,1/kk,1]); q=im.copy(); q[...,:3]*=q[...,3:]/255; W_=cv2.warpAffine(q,(t@S_)[:2],(w,h)); A=W_[...,3:]/255; c[:]=c*(1-A)+W_[...,:3]
    sys.path.insert(0,'.'); I=Ink(w,h); I.a[:]=1; I.fill([(0,0),(w,0),(w,h),(0,h)],(150,52,36),streak=(30,6,40)); I.fill([(0,700),(w,680),(w,h),(0,h)],(96,70,48),streak=(40,3,60)); c=I.c.copy(); sitter(c,280,860,640); put(c,'sitter')
    c=can.copy(); sitter(c,430,930,190); put(c,'healed')
def broom():
    I=Ink(180,1150); I.fill([(80,0),(102,0),(104,800),(78,800)],(150,108,62),streak=(1.2,60,70)); I.line([(80,0),(78,800)],6,taper=(1,1)); I.line([(102,0),(104,800)],7.5,taper=(1,1)); r=np.random.default_rng(3)
    for i in range(90): t=r.uniform(-1,1); X=91+t*20; I.line([(X,760+r.uniform(0,20)),(91+t*44,900),(91+t*r.uniform(52,78)+8,r.uniform(1060,1140))],r.uniform(5,8),(54,38,24),(1,.4)); I.line([(X,770),(91+t*44,900),(91+t*r.uniform(50,76)+8,r.uniform(1050,1130))],r.uniform(2.5,4),[(196,152,84),(168,120,62),(214,176,108)][i%3],(1,.3))
    for y in(790,830): I.line([(60,y),(91,y+7),(122,y)],11,(150,38,34),taper=(1,1))
    sv('broom',rz(I.out(),.8))
    I=Ink(520,240)          # the corner of the page, lifted: a curl of vellum, seen from below
    I.fill([(10,226),(150,170),(300,120),(420,40),(505,14),(470,120),(400,200),(330,228)],(226,210,170)); I.fill([(420,40),(505,14),(470,120),(400,200),(330,228),(380,150)],(196,172,126)); [I.line([(430-k*10,60+k*18),(470-k*12,64+k*18)],3) for k in range(8)]; I.line([(10,226),(150,170),(300,120),(420,40),(505,14),(470,120),(400,200),(330,228)],5,taper=(.6,1)); I.line([(420,40),(380,150),(330,228)],4); sv('flap',I.out())
def sun():
    I=Ink(420,420); r=np.random.default_rng(2); E=[(210+(178+r.uniform(-7,7))*math.cos(t),210+(178+r.uniform(-7,7))*math.sin(t)) for t in np.linspace(0,2*math.pi,46)[:-1]]; I.fill(E,(58,108,186),soft=2,streak=(30,3,60))
    for i in range(120): t=r.uniform(0,6.28); q=170*r.uniform(0,1)**.5; X,Y=210+q*math.cos(t),210+q*math.sin(t); I.line([(X-24,Y+3),(X,Y),(X+24,Y+2)],r.uniform(4,9),[(74,128,204),(44,92,170),(98,148,216)][i%3],only=True)
    a=I.out(); a[...,3]*=poly((420,420),E,1.6); I2=Ink(420,420); I2.c=a[...,:3]; I2.a=a[...,3]/255; I2.line(E+[E[0]],3.5,(36,62,110),taper=(1,1),only=True); sv('sun/patch',I2.out())
    I=Ink(110,110); I.fill([(30,46),(78,70),(84,82),(70,84),(26,58)],(60,52,54)); I.line([(26,56),(72,84),(86,84)],6); I.fill(0,(120,108,104),m=ell((110,110),(36,44),(26,22),-30)); I.line([(36+27*math.cos(k*.3),44+24*math.sin(k*.3)) for k in range(22)],5,taper=(1,1)); I.line([(22,36),(34,28),(46,30)],5,(230,220,200)); sv('sun/nail',I.out())
    I=Ink(720,330); L=[(100,220,84),(190,150,92),(310,110,100),(430,130,96),(540,170,90),(624,226,76),(500,240,80),(360,236,90),(220,240,80)]; M=np.clip(sum(ell((330,720),(x,y),(r_,r_*.92),0,0) for x,y,r_ in L),0,1); M=cv2.GaussianBlur(M,(0,0),1)
    I.fill(0,(236,228,212),m=M); yy=np.mgrid[0:330,0:720][0]; I.c*=(1-.34*np.clip((yy-150)/170,0,1)[...,None]*np.array([.55,.8,1.])); 
    for x,y,r_ in L[:6]:          # curls of ink, as painters of the time shut their clouds
        I.line([(x+r_*.93*math.cos(t),y+r_*.86*math.sin(t)) for t in np.linspace(3.3,6.1,16)],7,(74,92,132),(.3,.3),only=True); I.line([(x+r_*.62*math.cos(t),y+8+r_*.56*math.sin(t)) for t in np.linspace(3.4,6.9,16)],4.5,(110,128,164),(.2,.2),only=True); I.line([(x+r_*.34*math.cos(t),y+10+r_*.32*math.sin(t)) for t in np.linspace(3.2,8.,16)],3.5,(130,146,176),(.2,.2),only=True)
    for (y0) in(272,292,308): I.line([(80,y0),(300,y0+8),(520,y0+2),(660,y0-10)],4,(96,112,150),(.1,.1),only=True)
    I.a=M; sv('sun/cloud',rim(I.out(),4))
def fish():
    a=rd(H3+'tint/fish_walker.png'); s=a.shape; fl=poly(s,[(150,500),(300,440),(330,380),(400,390),(440,420),(420,470),(330,520),(320,763),(140,763),(140,690),(225,690),(222,560)]); bl=poly(s,[(455,488),(560,500),(620,560),(690,640),(660,740),(550,740),(560,680),(600,640),(540,570),(480,540)]); body=np.clip(1-fl-bl,0,1); Y,X=np.mgrid[0:s[0],0:s[1]]; body=np.maximum(body,((Y<492)&(X>270)&(X<470)).astype(np.float32)); body=np.where((Y>560)&(X<520),0,body).astype(np.float32); a[...,:3]=a[...,:3]*np.array([1.,1.02,.98])
    pieces(a,'fish',dict(body=(body,(360,400),None,2),legF=(fl,(385,425),'body',3),legB=(bl,(500,515),'body',1)),(330,760),1.,3)
    b=rd(H3+'mortar_tub.png'); s=b.shape; b=b[:,:s[1]]; c=b.copy(); c[:200,:s[1]//2]=c[:200,::-1][:,:s[1]//2]; g_=np.linspace(0,1,60)[:,None,None]; c[190:250,:s[1]//2]=c[190:250,:s[1]//2]*(0)+b[190:250,::-1][:,:s[1]//2]*(1-g_)+b[190:250,:s[1]//2]*g_; b=c.copy(); ins=ell(s,(243,138),(214,88),0,2); lime=((c[...,:3].min(2)>86)&(ins>.5)).astype(np.uint8); lime=cv2.dilate(lime,el(4)); wat=ell(s,(243,170),(178,56),0,1.5)*ins; c[...,:3]=cv2.inpaint(c[...,:3].clip(0,255).astype(np.uint8),lime,5,cv2.INPAINT_TELEA).astype(np.float32); wv=(np.array([150,122,70],np.float32)+5*np.sin(np.mgrid[0:s[0],0:s[1]][0]/4.)[...,None]); c[...,:3]=c[...,:3]*(1-wat[...,None])+wv*wat[...,None]
    I=Ink(s[1],s[0]); I.c=c[...,:3]; I.a=c[...,3]/255; I.line([(20,100),(10,120),(20,150)],3,only=True); q=I.out(); c=rz(q,1.); c=np.dstack([cv2.resize(c,(int(s[1]*.72),s[0]))]); sv('fish/bucket',c); hh,ww=c.shape[:2]; yy,xx=np.mgrid[0:hh,0:ww].astype(np.float32); fr=yy>150+66*np.sqrt(np.clip(1-((xx-ww/2)/(ww*.46))**2,0,1)); sv('fish/bucket_front',keep(c,fr.astype(np.float32))); print('bucket',c.shape)
def sow():
    a=rz(rd('assets/cut/s23/pigC.png'),2.6); c=a[...,:3]; c+=(c-cv2.GaussianBlur(c,(0,0),4))*1.1; al=np.clip((a[...,3]/255-.4)/.25,0,1); al=cv2.GaussianBlur(al,(0,0),.9); I=Ink(a.shape[1],a.shape[0]); I.c=c*np.array([.96,.98,1.08],np.float32)+grain(*al.shape,1,4,4)[...,None]; I.a=al; dt=cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5); g=np.clip((5-dt)/2.5,0,1)[...,None]*(al>.5)[...,None]; I.c=I.c*(1-g*.8)+INK*g*.8
    r=np.random.default_rng(3); ed=[(x,y) for x,y in zip(*np.where((dt>2)&(dt<90))[::-1])]; l=cv2.GaussianBlur(c.mean(2),(0,0),2.5)
    for i in range(420): x,y=ed[r.integers(len(ed))]; d=r.uniform(12,26); q=.35+.25*math.sin(x/90.)+(y/575.)*.5; I.line([(x,y),(x-d*math.cos(q),y+d*math.sin(q))],r.uniform(1.6,2.6),(92,62,40) if i%3 else (232,206,168),(1,.2),only=True)
    k=2.6; I.fill(0,(18,12,12),m=ell(al.shape,(278*k,120*k),(7,8))); I.fill(0,(240,230,210),m=ell(al.shape,(278*k-2,120*k-3),(2.4,2.4))); I.line([(268*k,114*k),(279*k,112*k),(289*k,118*k)],4,only=True); q=I.out(); I.a=np.minimum(I.a,1); q[...,3]=np.minimum(q[...,3],np.maximum(al,0)*255); s=q.shape; P=lambda L:poly(s,[(x*k,y*k) for x,y in L])
    b1=P([(0,120),(30,112),(38,130),(28,150),(36,176),(0,176)]); b2=P([(44,112),(72,112),(74,140),(86,170),(84,182),(46,182),(50,150)]); f1=P([(176,120),(200,128),(196,160),(186,184),(196,221),(150,221),(158,186),(170,160)]); f2=P([(200,130),(222,130),(222,176),(228,206),(204,208),(196,168)]); Y=np.mgrid[0:s[0],0:s[1]][0]/k; X=np.mgrid[0:s[0],0:s[1]][1]/k
    body=np.where((Y>124)&(X<96),0,np.where((Y>134)&(X>146)&(X<228),0,1)).astype(np.float32); body=cv2.GaussianBlur(body,(0,0),1); pieces(q,'sow',dict(body=(body,(150*k,80*k),None,2),b1=(b1,(20*k,118*k),'body',2.5),b2=(b2,(58*k,116*k),'body',1),f1=(f1,(186*k,130*k),'body',2.6),f2=(f2,(210*k,134*k),'body',1)),(130*k,206*k),1.,4)
    a=rd(D3+'jp_small_oni.png'); s=a.shape; hd=poly(s,[(0,400),(380,400),(420,180),(520,60),(700,-10),(860,-10),(1000,60),(1120,170),(1180,280),(1140,330),(1060,350),(930,400),(925,560),(800,720),(640,760),(560,700),(440,600),(250,680),(0,650)],1.5); Y,X=np.mgrid[0:s[0],0:s[1]].astype(np.float32); body=1-np.clip(poly(s,[(0,400),(380,400),(420,180),(520,60),(700,-10),(860,-10),(1000,60),(1080,130),(1110,250),(1040,320),(930,390),(915,540),(790,700),(640,760),(560,700),(440,600),(250,680),(0,650)],1.5),0,1)
    pieces(a,'rider',dict(body=(body,(1300,1000),None,1),head=(hd,(960,360),'body',2)),(1300,1480),.42)
def goose():
    """one goose from a bird book of about 1780: made a grey and white farm goose, longer neck; body, neck (a strip that can bend), head, two feet"""
    k=.45; OX,OY=762,278; a=rz(rd(O+"_goose.png"),k); e=lambda x,y:((x*1.827-OX)*k,(y*1.827-OY)*k); OX,OY=762,278; s=a.shape; c=a[...,:3]; l=c.mean(2,keepdims=True); hsv=cv2.cvtColor(c.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV)
    P=lambda L,so=1.:poly(s,[e(x,y) for x,y in L],so)
    loc=cv2.GaussianBlur(l[...,0],(0,0),16)[...,None]; g=np.clip(l+(l-cv2.GaussianBlur(l[...,0],(0,0),2.2)[...,None])*.9,0,255); lift=np.interp(g,[0,40,90,130,170,215,255],[18,46,120,176,212,236,248]); cc=lift*np.array([.88,.965,1.0],np.float32); wing=P([(640,690),(700,650),(800,570),(1000,560),(1110,545),(1500,590),(1540,655),(1300,740),(980,782),(760,762),(660,720)],3)[...,None]; gg=np.interp(g,[0,60,120,170,255],[16,62,118,166,236])*np.array([1.0,.98,.96],np.float32); cc=cc*(1-wing)+gg*wing
    beak=P([(405,225),(520,196),(546,214),(548,262),(405,275)],2)[...,None]; feet=np.maximum(P([(870,850),(945,850),(945,900),(900,980),(690,1014),(670,930)],1),P([(968,846),(1012,836),(1045,870),(1040,930),(985,1030),(850,1090),(760,1056),(790,980),(960,960),(1000,880)],1))[...,None]; t=np.clip(l/190,.0,1.2); cc=cc*(1-beak)+np.array([44,118,226],np.float32)*np.where(l<95,l/190,np.clip(t,.6,1.1))*beak; cc=cc*(1-feet)+np.array([52,116,222],np.float32)*np.where(l<70,l/150,np.clip(l/165,.5,1.15))*feet
    ey=e(582,200); I=Ink(s[1],s[0]); I.c=cc.astype(np.float32); I.a=a[...,3]/255; I.fill(0,(196,120,52),m=ell(s,ey,(13,12))); I.fill(0,(20,14,14),m=ell(s,ey,(8.5,8.5))); I.fill(0,(250,246,236),m=ell(s,(ey[0]-3,ey[1]-3),(2.4,2.4)))
    al=I.a; dt=cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5); q=np.clip((3.2-dt)/1.6,0,1)[...,None]*(al>.5)[...,None]; I.c=I.c*(1-q*.78)+INK*q*.78; b=I.out(); H,W=s[:2]; Y,X=np.mgrid[0:H,0:W].astype(np.float32)
    y0,y1=int(e(0,322)[1]),int(e(0,560)[1])          # the strip of the neck: rows from under the head to the breast
    top=np.clip((Y-(e(0,455)[1]))/36+(X-e(740,0)[0])*0,0,1); leg1=P([(870,846),(945,846),(945,900),(900,980),(690,1014),(670,930)]); leg2=P([(968,838),(1012,832),(1045,870),(1040,930),(985,1030),(850,1090),(760,1056),(790,980),(960,960),(1000,880)]); neckarea=P([(400,100),(760,100),(757,495),(745,500),(500,500),(500,440)],.5)
    body=np.where(Y<e(0,500)[1],top*1.,1)*np.clip(1-(Y>e(0,848)[1])*(X>e(660,0)[0])*(X<e(1060,0)[0])*1.,0,1); hd=np.clip(1-(Y-e(0,312)[1])/26,0,1)*(X<e(770,0)[0])
    pieces(b,'goose',dict(body=(body,e(760,640),None,2),head=(hd,e(690,318),'body',4),legN=(np.clip(leg2+0,0,1)*(Y>e(0,834)[1]),e(990,842),'body',2.5),legF=(leg1*(Y>e(0,844)[1]),e(915,850),'body',1)),e(900,1062),1.,0)
    bx=lambda x,y:(x,y); hh=rd(O+'goose/head.png'); hs=hh.shape; ox,oy=e(690,318)[0]-json.load(open(O+'goose/rig.json'))['parts']['head']['pivot'][0],e(690,318)[1]-json.load(open(O+'goose/rig.json'))['parts']['head']['pivot'][1]          # the beak opens: hisses
    Pp=lambda L:poly(hs,[(e(x,y)[0]-ox,e(x,y)[1]-oy) for x,y in L],.7); up=Pp([(405,190),(560,170),(560,243),(540,244),(430,252),(405,256)]); lo=Pp([(405,258),(430,250),(540,242),(556,242),(556,275),(405,275)]); piv=(e(548,240)[0]-ox,e(548,240)[1]-oy); beaky=Pp([(405,190),(536,190),(548,215),(548,275),(405,275)])
    out=Ink(hs[1],hs[0]+60); C=lambda a:cv2.copyMakeBorder(a,0,60,0,0,cv2.BORDER_CONSTANT,value=0); big=C(hh); out.c=big[...,:3].copy(); out.a=C((hh[...,3]*(1-beaky))[...,None]).reshape(hs[0]+60,hs[1])/255
    def rot(m,d): z=keep(hh,m); z=C(z); z[...,:3]*=z[...,3:]/255; w_=cv2.warpAffine(z,cv2.getRotationMatrix2D(piv,-d,1.),(hs[1],hs[0]+60)); return w_
    g_=[(piv[0]+4,piv[1]-4)]+[(piv[0]-L_*math.cos(math.radians(d_)),piv[1]+L_*math.sin(math.radians(d_))) for L_,d_ in((92,-8),(88,22))]+[(piv[0]+4,piv[1]+8)]; out.fill(g_,(150,34,34)); out.line([(piv[0]-6,piv[1]+4),(piv[0]-50,piv[1]+3),(piv[0]-78,piv[1]-6)],11,(226,120,110))
    for m_,d_ in((lo*beaky,-19),(up*beaky,9)): w_=rot(m_,d_); k_=w_[...,3:]/255; out.c=out.c*(1-k_)+w_[...,:3]; out.a=np.maximum(out.a,k_[...,0])
    sv('goose/head_hiss',out.out())
    n=[]          # neck laid straight: 120 wide, from the head (top) to the body
    M=b[...,3]>120; rows=np.linspace(e(0,296)[1],e(0,540)[1],180); wd=[]
    for yy in rows:
        r=int(yy); xs=np.where(M[r,:int(e(746 if r<e(0,496)[1] else 740,0)[0])])[0]; x0,x1=xs.min(),xs.max(); u=np.linspace(x0,x1,150); n.append(cv2.remap(b,u[None].astype(np.float32),np.full((1,150),yy,np.float32),cv2.INTER_LINEAR)[0]); wd.append(float(x1-x0))
    N=np.array(n); N[...,3]=255; N[:,0,3]=N[:,-1,3]=0; N=cv2.resize(N,(150,360),interpolation=cv2.INTER_CUBIC); sv('goose/neck',N); base=e(622,500); off=json.load(open(O+'goose/rig.json'))['parts']; json.dump(dict(w=wd[::6]),open(O+'goose/neck.json','w')); print('goose',b.shape,'neck base in body px',[off['body']['pivot'][0]+(base[0]-e(760,640)[0]),off['body']['pivot'][1]+(base[1]-e(760,640)[1])],'widths',wd[0],wd[90],wd[-1])
def window():
    I=Ink(600,760); arch=[(60,740),(60,300),(90,190),(170,96),(300,50),(430,96),(510,190),(540,300),(540,740)]; inn=[(122,690),(122,310),(148,220),(210,150),(300,116),(390,150),(452,220),(478,310),(478,690)]; I.fill(arch,(150,132,112),streak=(24,6,40)); I.fill(inn,(38,24,20)); y,x=np.mgrid[0:760,0:600].astype(np.float32); g=np.exp(-(((x-300)/190)**2+((y-560)/230)**2))[...,None]*poly((760,600),inn,1)[...,None]; I.c=I.c+g*np.array([30,110,196],np.float32); wall=I
    for k in range(9): t=k/8; ang=math.pi*(1-t); q=(300+209*math.cos(ang),310-222*math.sin(ang)); q2=(300+178*math.cos(ang),312-194*math.sin(ang)); I.line([q,q2],4,only=True)
    for yy in(390,480,570,660): I.line([(60,yy),(122,yy+2)],4,only=True); I.line([(478,yy+20),(540,yy+18)],4,only=True)
    I.line(arch,8,taper=(1,1),smooth=False); I.line(inn,8,taper=(1,1),smooth=False); I.fill([(30,690),(570,690),(584,742),(16,742)],(168,148,122),streak=(30,3,40)); I.line([(30,690),(570,690),(584,742),(16,742),(30,690)],7,taper=(1,1),smooth=False); M=poly((760,600),inn,1); sv('window/back',np.dstack([I.c,I.a*255])); fr=I.out(); f=np.clip(1-M,0,1); f[690:]=1; fr[...,3]*=f; sv('window/front',fr); mm=np.zeros((760,600,4),np.float32); mm[...,:3]=255; mm[...,3]=M*(y<692)*255; sv('window/hole',mm)
    I=Ink(360,600); I.fill([(6,0),(354,0),(350,300),(358,590),(300,578),(240,592),(180,578),(120,592),(60,578),(4,590),(10,300)],(150,44,42),streak=(9,90,70)); [I.line([(x0,0),(x0+4,300),(x0+d,580)],6,(76,16,22),(.6,.3),only=True) for x0,d in((40,6),(96,-4),(150,8),(214,-6),(270,4),(318,6))]; I.line([(6,0),(10,300),(4,590),(60,578),(120,592),(180,578),(240,592),(300,578),(358,590),(350,300),(354,0)],7,taper=(1,1)); cu=I.out(); hole=rd(O+'window/hole.png'); hm=hole[...,3:]/255 if hole.shape[2]==4 else hole[...,:1]/255          # the curtain in eight steps, already cut to the opening
    for k in range(1,9):
        w=int(440*(.16+.84*k/8)); c=cv2.resize(np.dstack([cu[...,:3]*cu[...,3:]/255,cu[...,3]]),(w,770),interpolation=cv2.INTER_AREA); full=np.zeros((760,600,4),np.float32); x1=520; x0=max(0,x1-w); q=c[:760,w-(x1-x0):]; full[:,x0:x1]=q[:760]; a=np.maximum(full[...,3:]/255,1e-4); full[...,:3]=full[...,:3]/a; full[...,3:]*=hm; sv(f'window/curtain{k}',np.clip(full,0,255))
    I=Ink(120,260); I.fill([(42,90),(78,90),(80,226),(40,226)],(236,222,186)); I.line([(42,90),(40,226),(80,226),(78,90),(60,96),(42,90)],5,taper=(1,1)); I.line([(48,96),(46,130)],5,(250,240,210)); I.line([(60,92),(61,74)],4); I.fill([(20,226),(100,226),(88,250),(32,250)],(126,96,50)); I.line([(20,226),(100,226),(88,250),(32,250),(20,226)],5,taper=(1,1)); sv('window/candle',I.out()); I=Ink(80,130); I.fill([(40,4),(56,44),(62,84),(40,122),(18,84),(24,50)],(250,170,60),soft=2); I.fill([(40,40),(50,76),(40,112),(30,78)],(255,240,180),soft=2); sv('window/flame',I.out())
if __name__=='__main__':
    for n in sys.argv[1:] or 'knitter scarf official queue umbrella door nest cloth easel broom sun fish sow window'.split(): print('--',n); globals()[n]()
