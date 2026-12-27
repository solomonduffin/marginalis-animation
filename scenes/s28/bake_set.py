"""The yard after the blow. -> assets/plates/s28: sky.jpg (the fire of Bles behind the barns), glow.png (windows and roofs lit), heap_back.png, heap_front.png (the broken floor round the head), slab_00.. (pieces that fly), pit.png; assets/cut/s28/flame*.png (copies of the flames cut for s30)
 python scenes/s28/bake_set.py [sky glow heap flame]"""
import sys,os,json,shutil; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from paint import *; from PIL import Image
O='assets/plates/s28/'; C='assets/cut/s28/'; what=sys.argv[1:] or 'sky glow heap flame'.split(); K=1920/2940.
rd=lambda f:np.asarray(Image.open(f).convert('RGBA')).astype(np.float32)/255
if 'sky' in what:
    im=np.asarray(Image.open('research/raw/landscapes/bles_temptation_anthony_met.jpg').convert('RGB').crop((110,120,2330,980))).astype(np.float32)/255; im=cv2.bilateralFilter(im,5,.06,3); b=cv2.resize(im,(3160,1224),interpolation=cv2.INTER_CUBIC); g=cv2.GaussianBlur(b,(0,0),2.5); b=np.clip((b+(b-g)*.8)*1.62,0,1)**.92; l=b.mean(-1,keepdims=True); b=np.clip(l+(b-l)*1.25,0,1); h=1224; m=np.ones((h,3160),np.float32); q=strokes(b.astype(np.float32),m,field(b,3.,20.),[(9,5,46,.30,2,.05,0),(9,1.8,30,.28,2,.02,.22)],2); Image.fromarray((np.clip(q,0,1)*255).astype(np.uint8)).save(O+'sky.jpg',quality=94)
if 'glow' in what:
    m=rd('assets/plates/s23/mid.png'); H,W=m.shape[:2]; al=m[...,3]; lum=m[...,:3].mean(-1); s2c=lambda x,y:((x-960)/K+1579,(y-540)/K+945); a=np.zeros((H,W),np.float32)
    for x0,y0,x1,y1 in((385,262,492,342),(452,408,532,548),(360,400,420,745),(415,75,458,125),(460,185,500,228),(858,368,918,478),(1135,385,1170,435)):
        (u,v_),(p,q)=s2c(x0,y0),s2c(x1,y1); a[max(0,int(v_)):int(q),max(0,int(u)):int(p)]=1
    dark=cv2.GaussianBlur(np.clip((.34-lum)/.10,0,1)*a*al,(0,0),2.5); Y=np.arange(H)[:,None]/H
    rgb=np.zeros((H,W,3),np.float32); rgb+=dark[...,None]*np.array([1.0,.40,.08]); halo=cv2.GaussianBlur(dark,(0,0),34)*al; rgb+=halo[...,None]*np.array([.75,.26,.05])
    out=1-al; up=np.zeros_like(out); 
    for s,k in((10,.9),(38,.75),(110,.45)): up+=k*cv2.GaussianBlur(out,(0,0),s)
    rgb+=(up*al)[...,None]*np.array([.85,.36,.10])*np.clip(1.25-Y*1.5,0,1)[...,None]*(.45+1.1*lum[...,None]); f=np.clip(rgb,0,1); A=f.max(-1); Image.fromarray((np.dstack([f/np.maximum(A,1e-3)[...,None],A])*255).astype(np.uint8)).save(O+'glow.png')
def plank(r,L,w):
    h=int(w+34); a,c,s=canvas(int(L+40),h); x0,x1=20,L+20; j=lambda x,d:[(x+d*r.uniform(0,26),17+w*k/5) for k in range(6)]; P=[(x0,17),(x1,17)]+j(x1,1)+[(x1,17+w),(x0,17+w)]+j(x0,-1)[::-1]; b=np.array([.50,.40,.30])*r.uniform(.8,1.15); poly(c,P,b,1.,False)
    for k in range(int(w*1.1)): y=17+r.uniform(2,w-2); x=r.uniform(x0,x1-60); l=r.uniform(40,L*.6); d=r.uniform(-1,1)>0; ink(c,[(x,y),(x+l*.5,y+r.uniform(-3,3)),(min(x1-4,x+l),y+r.uniform(-2,2))],r.uniform(1.2,2.8),b*(.52 if d else 1.42),.6,k)
    ink(c,[(x0,17),((x0+x1)/2,16),(x1,17)],3.4,seed=1); ink(c,[(x0,17+w),((x0+x1)/2,18+w),(x1,17+w)],4.4,seed=2)
    for x in(x0+24,x1-26): poly(c,[(x-4,17+w/2),(x,13+w/2),(x+4,17+w/2),(x,21+w/2)],(.14,.10,.09),1.)
    return get(a,s)
def clod(r,R):
    n=9; h=int(R*2.6); a,c,s=canvas(h,h); q=[(h/2+R*r.uniform(.72,1.1)*math.cos(i*6.283/n),h/2+R*r.uniform(.6,.95)*math.sin(i*6.283/n)) for i in range(n)]; b=np.array([.36,.24,.16])*r.uniform(.8,1.25); poly(c,q,b,1.); poly(c,[(h/2+(x-h/2)*.6-R*.16,h/2+(y-h/2)*.55-R*.2) for x,y in q],b*1.55,.8,True,R*.16)
    for k in range(int(R*.8)): t=r.uniform(0,6.28); d=R*r.uniform(0,.8); x,y=h/2+d*math.cos(t),h/2+d*math.sin(t)*.85; ink(c,[(x,y),(x+7,y+4),(x+13,y+10)],2.,b*(.4 if k%3 else 2.),.6,k)
    ink(c,q+[q[0]],3.6,ends=(.01,.01)); return get(a,s)
def paste(B,rgb,al,cx,cy,ro,sx=1.,sy=1.,shade=1.,sh=.5):
    """lay a piece on the board B (rgb premul, alpha), with a soft shadow under it"""
    h,w=al.shape[:2]; al=al.reshape(h,w); t=math.radians(ro); M=np.array([[math.cos(t)*sx,-math.sin(t)*sy,0],[math.sin(t)*sx,math.cos(t)*sy,0]],np.float32); M[:,2]=[cx-M[0,0]*w/2-M[0,1]*h/2,cy-M[1,0]*w/2-M[1,1]*h/2]; H_,W_=B.shape[:2]; q=cv2.warpAffine(np.dstack([rgb*al[...,None]*shade,al]).astype(np.float32),M,(W_,H_),flags=cv2.INTER_AREA if sx<1 else cv2.INTER_LINEAR)
    if sh: k=cv2.GaussianBlur(cv2.warpAffine(q[...,3],np.float32([[1,0,4],[0,1,16]]),(W_,H_)),(0,0),9)[...,None]*sh; B[...,:3]*=1-k; B[...,3:]=np.maximum(B[...,3:],0)
    a=q[...,3:]; B[...,:3]=B[...,:3]*(1-a)+q[...,:3]; B[...,3:]=B[...,3:]*(1-a)+a
if 'heap' in what:
    m=rd('assets/plates/s23/mid.png')[...,:3]; cx,cy=1345,1535; r=np.random.RandomState(5); fl=m[1200:1870,720:1990]; g=cv2.GaussianBlur(fl,(0,0),30); fl=np.clip((fl-g)*1.7+g,0,1); l=fl.mean(-1,keepdims=True); fl=np.clip((l+(fl-l)*1.5)*np.array([1.30,1.12,.84]),0,1); S=[]
    for i in range(22):          # pieces of the painted floor: straw ring and trodden earth, broken off, with a dark thick side
        t=i*6.283/22; R0=r.uniform(.62,.95); px,py=635+500*R0*math.cos(t),335+225*R0*math.sin(t); w,h=r.uniform(120,310),r.uniform(70,150); n=r.randint(7,11); q=[(w*.62*r.uniform(.60,1.22)*math.cos(k*6.283/n+.3+r.uniform(-.2,.2)),h*.62*r.uniform(.60,1.22)*math.sin(k*6.283/n+.3+r.uniform(-.2,.2))) for k in range(n)]; W,H=int(w*1.7),int(h*1.7+70); T=lambda q,dy=0:[(x+W/2,y+H/2-20+dy) for x,y in q]; X,Y=np.meshgrid(np.arange(W)-W/2+px,np.arange(H)-H/2+20+py); tex=cv2.remap(fl.astype(np.float32),X.astype(np.float32),Y.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
        a,c,s=canvas(W,H); th=r.uniform(24,40)
        for d in np.arange(th,0,-3): poly(c,T(q,d),np.array([.27,.17,.11])*(.55+.55*(1-d/th)),1.,False)
        for k in range(26): u=r.uniform(-.5,.5)*w; ink(c,[(W/2+u,H/2-20+h*.42),(W/2+u+3,H/2-12+h*.5),(W/2+u+2,H/2-20+h*.55+th*.7)],2.2,(.10,.06,.05) if k%3 else (.55,.36,.22),.7,k)
        side,sa=get(a,s); mk=mask(W,H,T(q),.8,False)[...,None]; rgb=side*sa*(1-mk)+tex*mk; al=np.maximum(sa,mk); rgb=rgb/np.maximum(al,1e-3); a,c,s=canvas(W,H); Q=T(q); 
        for k in range(n): ink(c,[Q[k],((Q[k][0]+Q[(k+1)%n][0])/2+r.uniform(-3,3),(Q[k][1]+Q[(k+1)%n][1])/2+r.uniform(-3,3)),Q[(k+1)%n]],4.2,ends=(.05,.05),seed=k)
        for k in range(16): z=Q[r.randint(n)]; e=r.uniform(-.6,3.7); L=r.uniform(24,62); ink(c,[z,(z[0]+math.cos(e)*L*.5,z[1]+math.sin(e)*L*.5-5),(z[0]+math.cos(e)*L,z[1]+math.sin(e)*L)],2.8,((.86,.70,.38),(.62,.47,.22),(.94,.82,.52))[k%3],.95,k)
        rgb=on(rgb,a,s); al=np.maximum(al,get(a,s)[1]); S.append((rgb,al)); save(O+f'slab_{i:02d}.png',rgb,al[...,0])
    P=[plank(np.random.RandomState(40+i),q,z) for i,(q,z) in enumerate([(460,54),(390,46),(520,58),(330,50),(430,44),(300,52)])]; D=[clod(np.random.RandomState(60+i),z) for i,z in enumerate((46,34,58,28,40,22,52,30))]
    for i,(a_,b_) in enumerate(D[:5]): save(O+f'clod_{i}.png',a_,b_[...,0])
    for i,(a_,b_) in enumerate(P[:4]): save(O+f'plank_{i}.png',a_,b_[...,0])
    def heap(front):
        """board 2000 x 700; middle (1000,430) = middle of the crater, half axes 640 x 130"""
        B=np.zeros((700,2000,4),np.float32); r=np.random.RandomState(11 if front else 12); L=[]
        for row,(k,n) in enumerate(((1.24,22),(1.12,22),(1.0,20),(.89,17)) if front else ((.96,18),(1.05,18))):
            for i in range(n):
                t=(math.pi*(i+.5+r.uniform(-.25,.25))/n)*(1 if front else -1); x=1000+640*k*math.cos(t); y=430+150*k*math.sin(t)*(1. if front else .8)+(0 if front else -10); L.append((row,x,y,t))
        for row,x,y,t in L:
            o=(x-1000)/640; j=r.randint(100)
            if j%5==4 and row<2: a_,b_=P[j%len(P)]; paste(B,a_,b_,x,y-34,(-58 if o>0 else 58)*abs(o)+r.uniform(-34,34),.62,.62,.95)
            elif j%5==3: a_,b_=D[j%len(D)]; paste(B,a_,b_,x,y,r.uniform(0,360),1.15,1.,1.)
            a_,b_=S[r.randint(len(S))]; tilt=o*(26 if front else -22)+r.uniform(-13,13); paste(B,a_,b_,x+r.uniform(-14,14),y+r.uniform(-12,8)-(16 if row else 0),tilt,r.uniform(.45,.85),r.uniform(.5,1.0),(1.04,.94,.88,.80)[row] if front else .70)
        a,c,s=canvas(2000,700)
        for i in range(900):          # loose straw over everything
            t=math.pi*r.uniform(-.02,1.02)*(1 if front else -1); k=r.uniform(.84,1.38); x,y=1000+640*k*math.cos(t),425+165*k*math.sin(t)-(18 if front else 30); e=r.normal(0,.7)+(3.14 if r.randint(2) else 0); L_=r.uniform(26,80); b=r.uniform(-14,14); w=r.uniform(2,3.6); g=((.90,.73,.38),(.66,.49,.22),(.97,.86,.56),(.48,.33,.15))[i%4]; q=[(x,y),(x+math.cos(e)*L_*.5,y+math.sin(e)*L_*.4+b),(x+math.cos(e)*L_,y+math.sin(e)*L_*.7)]; ink(c,q,w+2,(.13,.08,.05),.75,i); ink(c,q,w,g,1.,i)
        z_,A_=get(a,s); B[...,:3]=B[...,:3]*(1-A_)+z_*A_; B[...,3:]=B[...,3:]*(1-A_)+A_
        for i in range(90): t=math.pi*r.uniform(0,1)*(1 if front else -1); k=r.uniform(.9,1.4); a_,b_=D[r.randint(len(D))]; z=r.uniform(.16,.55); paste(B,a_,b_,1000+640*k*math.cos(t),440+165*k*math.sin(t),r.uniform(0,360),z,z,1.05 if front else .75,.4)
        rgb,al=B[...,:3]/np.maximum(B[...,3:],1e-3),B[...,3]; Image.fromarray((np.dstack([np.clip(rgb,0,1),np.clip(al,0,1)])*255).astype(np.uint8)).save(O+f"heap_{'front' if front else 'back'}.png")
    heap(True); heap(False)
    Y,X=np.mgrid[0:400,0:1500].astype(np.float32); d=np.hypot((X-750)/700,(Y-200)/175); a=1/(1+np.exp((d-.93)*26)); q=np.clip(1-d*1.1,0,1)[...,None]; Image.fromarray((np.dstack([np.clip(np.array([.10,.04,.04])+q*np.array([.55,.16,.03]),0,1),a])*255).astype(np.uint8)).save(O+'pit.png')
if 'flame' in what:
    for i in range(6):
        a=rd(f'assets/plates/s30/flame{i}.png'); a[...,:3]=np.clip(a[...,:3]*np.array([1.22,1.10,.95])*(1+.30*(np.arange(a.shape[0])[:,None,None]/a.shape[0])),0,1); Image.fromarray((a*255).astype(np.uint8)).save(C+f'flame{i}.png')
