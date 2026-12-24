"""s11 plates. python scenes/s11/bake.py sky roofs ground sun ...   (saves to assets/plates/s11)"""
import sys,os,cv2,numpy as np; from PIL import Image; Image.MAX_IMAGE_PIXELS=None; cv2.setNumThreads(4)
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); L='research/raw/landscapes/'; A='research/raw/architecture/'; O='assets/plates/s11/'; os.makedirs(O,exist_ok=True)
rd=lambda f,b=None:np.asarray((Image.open(f).convert('RGB').crop(b) if b else Image.open(f).convert('RGB')),np.float32)
def sv(a,n,al=None):
    a=np.clip(a,0,255).astype(np.uint8); a=a if al is None else np.dstack([a,np.clip(al*255 if al.max()<=1.01 else al,0,255).astype(np.uint8)]); Image.fromarray(a).save(O+n,compress_level=3); print(n,a.shape)
G=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
def sky():
    src=[(L+'lathem_christopher_river.jpg',(1310,530,2060,1300)),(L+'lathem_patmos.jpg',(960,610,2060,960)),(L+'lathem_martin_castle.jpg',(2990,570,3700,1130)),(L+'lathem_christopher_river.jpg',(1330,530,2050,820)),(L+'lathem_patmos.jpg',(1000,610,2040,900)),(L+'lathem_george_castle.jpg',(2450,610,2900,1000))]
    D=[]
    for f,b in src:
        a=rd(f,b); base=np.repeat(G(a.mean(1,keepdims=True).repeat(3,1),40)[:,:1],a.shape[1],1); lowx=G(a-base,170); q=a-base-lowx*.85; l=q.mean(-1,keepdims=True); q=q*np.clip(1-(np.abs(np.minimum(l,0))-16)/14,0,1); D.append(q)
    W,H=2800,1400; acc=np.zeros((H,W,3),np.float32); wt=np.zeros((H,W,1),np.float32); r=np.random.RandomState(8)
    # clouds pieces first (patmos big cloud, christopher clouds) at chosen places, then fill
    plan=[(1,150,120,1.35,0),(0,1000,60,1.45,0),(2,1950,150,1.4,0),(3,2000,560,1.3,1),(4,120,600,1.35,1),(0,560,420,1.3,1),(2,1350,760,1.4,1),(5,0,0,1.3,0),(5,2250,0,1.3,1),(3,900,-40,1.3,1),(1,1500,420,1.2,1),(2,-100,850,1.3,0),(3,700,900,1.3,0),(4,2000,980,1.3,0),(1,1200,1080,1.2,1),(3,-60,300,1.2,1),(2,-100,1100,1.5,1),(0,2250,900,1.2,1)]
    for i,x,y,s,f in plan:
        d=cv2.resize(D[i],None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC); d=d[:,::-1] if f else d; h,w=d.shape[:2]; u=np.minimum(np.arange(w),np.arange(w)[::-1])/150.; v=np.minimum(np.arange(h),np.arange(h)[::-1])/110.; m=np.clip(np.minimum(u[None],v[:,None]),0,1); m=(m*m*(3-2*m))[...,None]
        x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h); dd=d[y0-y:y1-y,x0-x:x1-x]; mm=m[y0-y:y1-y,x0-x:x1-x]; acc[y0:y1,x0:x1]+=dd*mm; wt[y0:y1,x0:x1]+=mm**2
    det=acc/np.sqrt(np.maximum(wt,.3)); n=G(r.normal(0,1,(H,W)).astype(np.float32),1.1)[...,None]; det+=n*4*(1-np.clip(wt,0,1)); np.save(O+'_det.npy',det.astype(np.float16))
    def grad(st):
        y=np.arange(H)/H; return np.stack([np.interp(y,[s[0] for s in st],[s[1][c] for s in st]) for c in range(3)],-1)[:,None].astype(np.float32)
    day=grad([(0,(22,56,132)),(.28,(34,88,164)),(.46,(66,124,186)),(.60,(122,164,200)),(.74,(196,210,212)),(1,(222,224,214))]); sv(day+det*1.05,'sky_day.png')
    dusk=grad([(0,(34,16,46)),(.24,(74,22,50)),(.44,(136,36,42)),(.60,(200,78,42)),(.74,(236,146,68)),(1,(246,190,110))]); sv(dusk+det*np.array([.75,.62,.6],np.float32),'sky_dusk.png')
def roofs():
    im=rd(A+'city_getty_jerusalem_walls.jpg')
    for n,(x0,y0,x1,y1),spire in(('roofL',(1392,1566,1940,2640),[(1672,1566),(1700,1566),(1712,1660),(1662,1660)]),('roofR',(2246,1590,2652,2640),None)):
        c=im[y0:y1,x0:x1]; g=c.max(-1)-c.min(-1); lum=c.mean(-1); hsv=c; sat=g/np.maximum(c.max(-1),1)
        skyish=((lum>165)&(sat<.24))|((lum>150)&(c[...,2]>c[...,0])&(sat<.30)&(np.arange(y0,y1)[:,None]<1700))
        skyish[(1880-y0):]=False; m=skyish.astype(np.uint8); m[:4]=1; nlab,lab=cv2.connectedComponents(m,connectivity=4); sk=lab==lab[1,5]
        if n=='roofL': sk[1690-y0:1880-y0]|=(skyish[1690-y0:1880-y0]); 
        al=1-sk.astype(np.float32)
        if spire is not None:   # above y=1660 only the spire itself, the sky riders go
            q=np.zeros(al.shape,np.uint8); cv2.fillPoly(q,[np.array(spire)-[x0,y0]],1); blue=(c[...,2]>c[...,0]*1.35)&(q>0); al[:1660-y0]=blue[:1660-y0]
        else: al[:1650-y0]=(((c[...,2]>c[...,0]*1.25)&(lum<175))[:1650-y0])*((np.abs(np.arange(x0,x1)-2274)<14)|(np.abs(np.arange(x0,x1)-2489)<12))[None]
        b=(al>.5).astype(np.uint8); nl,lb,st,_=cv2.connectedComponentsWithStats(b); big=1+np.argmax(st[1:,4]); al=(lb==big).astype(np.float32); b=(al<.5).astype(np.uint8); nl,lb,st,_=cv2.connectedComponentsWithStats(b)
        for i in range(1,nl):
            if st[i,4]<2500: al[lb==i]=1
        al=np.clip((G(cv2.erode(al,np.ones((2,2))),1.1)-.5)*2.4+.5,0,1); sv(c,n+'.png',al)
def quilt(S,Wd,Hd,p,ov,seed,n=60,top=5):
    """image quilting: random pieces of the scan joined along the seam that shows least; pieces already used cost more"""
    r=np.random.RandomState(seed); st=p-ov; S=S+[s[:,::-1] for s in S]; S=[np.ascontiguousarray(s) for s in S if s.shape[0]>p and s.shape[1]>p]; use=[np.zeros(s.shape[:2],np.float32) for s in S]; ar=np.array([(s.shape[0]-p)*(s.shape[1]-p) for s in S],float); ar/=ar.sum(); out=np.zeros((Hd+p,Wd+p,3),np.float32); done=np.zeros((Hd+p,Wd+p),bool)
    def cut(e):
        c=e.copy()
        for i in range(1,len(c)): a=np.pad(c[i-1],1,constant_values=1e9); c[i]+=np.minimum(np.minimum(a[:-2],a[1:-1]),a[2:])
        m=np.zeros(e.shape,np.float32); j=int(c[-1].argmin())
        for i in range(len(c)-1,-1,-1):
            m[i,j:]=1
            if i: lo=max(0,j-1); j=lo+int(c[i-1][lo:j+2].argmin())
        return m
    for y in range(0,Hd,st):
        for x in range(0,Wd,st):
            o=out[y:y+p,x:x+p]; d=done[y:y+p,x:x+p]; C=[]
            for q in range(n):
                i=r.choice(len(S),p=ar); s=S[i]; sy,sx=r.randint(s.shape[0]-p),r.randint(s.shape[1]-p); c=s[sy:sy+p,sx:sx+p]; e=(((c[::4,::4]-o[::4,::4])**2).sum(-1)*d[::4,::4]).sum()/max(1,d[::4,::4].sum()); C.append((e+700*use[i][sy+p//2,sx+p//2],i,sy,sx))
            C.sort(key=lambda q:q[0]); _,i,sy,sx=C[r.randint(top)]; c=S[i][sy:sy+p,sx:sx+p]; use[i][max(0,sy-20):sy+p+20,max(0,sx-20):sx+p+20]+=.5; E=((c-o)**2).sum(-1); m=np.ones((p,p),np.float32)
            if x>0: m[:,:ov]=np.minimum(m[:,:ov],cut(E[:,:ov]))
            if y>0: m[:ov]=np.minimum(m[:ov],cut(E[:ov].T).T)
            m=G(m,2.5)[...,None]; m=np.where(d[...,None],m,1); out[y:y+p,x:x+p]=o*(1-m)+c*m; done[y:y+p,x:x+p]=True
    return out[:Hd,:Wd]
def ground():
    ge,ma=L+'lathem_george_castle.jpg',L+'lathem_martin_castle.jpg'; Wd,Hd=4400,900; r=np.random.RandomState(5)
    norm=lambda s,m,k=.8:s-(G(s,60)-np.array(m,np.float32))*k
    sand=quilt([norm(rd(ge,(1664,4320,1895,4590)),(216,186,138)),norm(rd(ge,(1664,4180,1880,4600)),(216,186,138)),norm(rd(ma,(2812,3745,3045,3990)),(208,180,134)),norm(rd(ge,(1664,4520,1950,4720)),(216,190,150))],Wd,Hd,150,56,3)
    grass=quilt([norm(rd(ma,(2830,3440,3045,3690)),(138,164,80)),norm(rd(ma,(2230,4056,3000,4174)),(124,160,86)),norm(rd(ma,(2420,3440,2560,3600)),(138,164,80))],Wd,Hd,104,40,4)
    np.savez_compressed(O+'_gr.npz',sand=sand.astype(np.uint8),grass=grass.clip(0,255).astype(np.uint8)); ground2()
def ground2():
    z=np.load(O+'_gr.npz'); sand,grass=z['sand'].astype(np.float32),z['grass'].astype(np.float32); Hd,Wd=sand.shape[:2]; r=np.random.RandomState(12)
    f=lambda a,b,s:cv2.resize(np.random.RandomState(s).normal(0,1,(a,b)).astype(np.float32),(Wd,Hd),interpolation=cv2.INTER_CUBIC)
    yy=np.linspace(0,1,Hd,dtype=np.float32)[:,None]; xx=np.linspace(0,1,Wd,dtype=np.float32)[None]
    top=.13+.05*np.sin(xx*17)+.03*np.sin(xx*41+1); bot=.74+.07*np.sin(xx*13+2)+.03*np.sin(xx*37); g=np.maximum((top-yy)*7,(yy-bot)*6)+.34*f(7,16,1)+.16*f(26,70,2)+.10*f(90,220,3); isl=f(6,13,9)+.35*f(20,60,10)-2.3-1.2*np.abs(yy-.45); g=np.maximum(g,isl*1.3)
    m=np.clip(g*3.2+.5,0,1); dab=G((r.rand(Hd//3,Wd//9)>.5).astype(np.float32),.7); dab=cv2.resize(dab,(Wd,Hd),interpolation=cv2.INTER_LINEAR); m=np.clip((m-.5)*2.2+(dab-.5)*.9+.5,0,1); m=G(m,1.1)[...,None]
    o=sand*(1-m)+grass*(np.array([.98,1.0,.95])*(1.08-.42*yy[...,None]))*m; edge=np.clip(1-np.abs(m-.5)*2,0,1); o*=1-.10*edge   # a darker line where grass meets sand
    o*=(1.06-.20*yy**1.5)[...,None]; o+=(f(5,11,20)*5)[...,None]
    e=np.interp(np.arange(Wd),np.linspace(0,Wd,50),r.uniform(8,34,50)); fr=np.abs(cv2.resize(r.normal(0,1,(1,Wd//6)).astype(np.float32),(Wd,1),interpolation=cv2.INTER_LINEAR)[0])*8; al=np.clip((np.arange(Hd)[:,None]-(e-fr)[None])/1.6,0,1); sv(o,'ground.png',al.astype(np.float32))
def sun():
    im=rd('research/raw/asia/night_parade_mia.jpg',(2300,2050,3260,3230)); r=400; cx,cy=2300+430,2050+500; c=rd('research/raw/asia/night_parade_mia.jpg',(cx-r,cy-r,cx+r,cy+r)); lo=G(c,70); red=np.array([206,48,30],np.float32); d=(c-G(c,45)); yy,xx=np.mgrid[-r:r,-r:r]; R=np.hypot(xx,yy); rr=np.random.RandomState(2); th=np.arctan2(yy,xx); wob=sum(rr.uniform(.4,1.6)*np.sin(k*th+rr.uniform(0,6)) for k in range(5,34,3)); al=np.clip((r-14+wob-R)/1.8+.5,0,1); o=red+(lo-lo.mean((0,1)))*.16+d*1.1; o*=(1-.16*np.clip((R-r*.80)/(r*.2),0,1))[...,None]; sv(o,'sun.png',al.astype(np.float32))
C='assets/cut/s11/'
def _im(p): return Image.open(p).convert('RGBA')
def _tint(im,mul=(1,1,1),sat=1.,con=1.,haze=0.,hc=(150,180,205)):
    a=np.asarray(im,np.float32); c=a[...,:3]; l=c.mean(-1,keepdims=True); c=l+(c-l)*sat; c=(c-128)*con+128; c=c*np.array(mul,np.float32); c=c*(1-haze)+np.array(hc,np.float32)*haze; return Image.fromarray(np.dstack([np.clip(c,0,255),a[...,3]]).astype(np.uint8))
def plate(name,x0,y0,x1,y1,k,items):
    """items: (image, x, y, units per pixel, anchor, flip) painted back to front with a soft paper shadow between them"""
    from PIL import ImageFilter
    W=Image.new('RGBA',(int((x1-x0)*k),int((y1-y0)*k)),(0,0,0,0))
    for im,x,y,s,an,fl in items:
        im=_im(im) if isinstance(im,str) else im; im=im.transpose(Image.FLIP_LEFT_RIGHT) if fl else im; w,h=max(1,int(im.width*s*k)),max(1,int(im.height*s*k)); im=im.resize((w,h),Image.LANCZOS); px,py=int((x-x0)*k-an[0]*w),int((y-y0)*k-an[1]*h); L_=Image.new('RGBA',W.size,(0,0,0,0)); L_.paste(im,(px,py))
        al=np.asarray(W.getchannel('A'),np.float32)/255; sh=np.asarray(L_.getchannel('A').filter(ImageFilter.GaussianBlur(5*k)),np.float32)/255; sh=np.roll(sh,(int(4*k),int(3*k)),(0,1))*.42*al; a=np.asarray(W,np.float32); a[...,:3]=a[...,:3]*(1-sh[...,None])+np.array([28,16,30],np.float32)*sh[...,None]; W=Image.fromarray(a.astype(np.uint8)); W.alpha_composite(L_)
    W.save(O+name,compress_level=3); print(name,W.size); return W
def mirror_top(im,cx,y1,w=None):
    """the arch of the frame cut the right half of a gable away: the left half is used twice, above y1"""
    a=np.asarray(im).copy(); n=min(cx,(w or a.shape[1])); W=max(a.shape[1],cx+n); b=np.zeros((a.shape[0],W,4),np.uint8); b[:,:a.shape[1]]=a; h=y1; b[:h,cx:cx+n]=a[:h,cx-n:cx][:,::-1]; b[:h,cx+n:]=0; return Image.fromarray(b)
def town():
    grey=dict(mul=(1.25,1.12,1.0),con=.95); d=_im(C+'dome.png'); dm=mirror_top(d.crop((180,0,465,520)),86*665//470+0,520) if 0 else None
    ch=mirror_top(_im(C+'chapel.png'),300,485,185); pc=_tint(_im(C+'pcity.png'),(1.0,.97,.92),1.25,1.12); rc=_tint(_im(C+'rcastle.png'),(1.03,1.,.97),1.12,1.05); gh=_tint(_im(C+'gatehouse.png'),(1.12,1.05,1.),1.1,1.05); ch=_tint(ch,(1.12,1.06,1.),1.15,1.05); hs=_im('assets/plates/s02/house_done.png'); ta=_im(C+'towerA.png')
    wall=_tint(_im(O+'roofL.png').crop((36,476,548,1040)),(1.36,1.20,1.05),1.05); bA,bB,tr=[_tint(_im(C+n+'.png'),(1.,1.,.95),1.1) for n in('bushA','bushB','treeS')]
    plate('town.png',200,-560,1360,300,1.6,[(rc,330,150,.66,(0,1),0),(_tint(_im(C+'rtower.png'),(1.1,1.05,1.),1.1),330,170,.62,(.5,1),0),(wall,405,-14,.7,(0,0),0),(wall,560,30,.62,(0,0),0),(gh,990,-470,.46,(.5,0),0),(pc,590,262,.56,(0,1),0),(ta,1170,330,.36,(.5,1),0),(tr,585,268,.30,(.5,1),0),(ch,945,262,.42,(.5,1),0),(hs,235,262,.33,(0,1),0),(bB,628,280,.24,(.5,1),0),(bA,800,282,.26,(.5,1),1),(bB,240,278,.16,(.5,1),1),(bA,1080,290,.30,(.5,1),0)])
def castle():
    tb=_im(C+'towerB.png'); jr=_tint(_im(C+'jround.png'),(1.42,1.26,1.10),1.1,.98); r=_tint(_im(O+'roofR.png'),(1.12,1.05,1.),1.05)
    plate('castle.png',-1250,-560,-240,420,1.6,[(r,-790,30,.69,(0,.42),0),(tb,-870,282,.43,(.5,1),0),(_tint(_im(C+'bushA.png'),(1,1,.95),1.1),-985,300,.30,(.5,1),0),(_tint(_im(C+'bushB.png'),(1,1,.95),1.1),-745,296,.25,(.5,1),1),(_tint(_im(C+'bushA.png'),(1,1,.95),1.05),-1004,306,.42,(.5,1),1)]); jr.save(O+'jround.png'); print(jr.size)
def middle():
    L=np.asarray(_im(O+'roofL.png')).copy(); m=np.zeros(L.shape[:2],np.uint8); [cv2.fillPoly(m,[np.int32(q)],255) for q in([(0,0),(49,0),(49,300),(42,338),(35,357),(0,357)],[(58,240),(58,318),(112,319),(112,240)],[(139,240),(142,344),(163,344),(172,310),(172,240)])]; L[...,3]=(L[...,3]*(1-G(m.astype(np.float32)/255,.7))).astype(np.uint8)
    l=_tint(Image.fromarray(L).crop((0,0,548,800)),(1.18,1.08,1.),1.05); r=_tint(_im(O+'roofR.png').crop((0,0,406,800)),(1.18,1.08,1.),1.05)
    plate('middle.png',-420,-260,520,360,1.6,[(r,85,70,.74,(0,.565),0),(l,-335,70,.80,(0,.565),0),(_tint(_im(C+'bushB.png'),(1,1,.95),1.1),112,236,.20,(.5,1),0),(_tint(_im(C+'bushA.png'),(1,1,.95),1.1),-262,240,.17,(.5,1),0)])
def easel():
    """the river painter's easel (Irene, Cleres femmes) rebuilt square-on, with a back and two portraits"""
    ir=rd('research/raw/people/cleres_irene_painter.jpg').astype(np.uint8); W,H=1000,1720
    def quad(q,w,h): return cv2.warpPerspective(ir,cv2.getPerspectiveTransform(np.float32(q),np.float32([[0,0],[w,0],[w,h],[0,h]])),(w,h),flags=cv2.INTER_CUBIC)
    leg=quad([(1950,1040),(2084,1040),(2104,2186),(1950,2186)],150,1230); gold=quad([(1662,284),(2205,284),(2205,313),(1650,313)],700,42); wood=quad([(1952,1300),(2060,1300),(2060,1900),(1956,1900)],110,620)
    def base():
        A=Image.new('RGBA',(W,H),(0,0,0,0))
        for x,ro,h in((500,0,1420),(300,9,1500),(690,-9,1500)):
            l=Image.fromarray(leg).convert('RGBA').resize((96 if ro else 74,h),Image.LANCZOS).rotate(-ro,expand=True,resample=Image.BICUBIC); A.alpha_composite(l if ro else _tint(l,(.6,.6,.6)),(int(x-l.width/2-(ro*7)),200))
        t=Image.fromarray(np.rot90(leg).copy()).convert('RGBA').resize((560,70),Image.LANCZOS); A.alpha_composite(t,(220,1010)); return A
    X0,Y0,PW,PH=150,90,700,900; f=42
    def framed(inner):
        P=Image.new('RGB',(PW,PH)); P.paste(inner.convert('RGB').resize((PW-2*f,PH-2*f),Image.LANCZOS),(f,f)); g=Image.fromarray(gold); v=g.rotate(90,expand=True).resize((f,PH)); P.paste(v,(0,0)); P.paste(v.transpose(Image.FLIP_LEFT_RIGHT),(PW-f,0)); P.paste(g.resize((PW,f)),(0,0)); P.paste(g.resize((PW,f)).transpose(Image.FLIP_TOP_BOTTOM),(0,PH-f)); a=np.asarray(P,np.float32).copy(); yy,xx=np.mgrid[:PH,:PW]; d=np.minimum(np.minimum(xx,PW-1-xx),np.minimum(yy,PH-1-yy)); a*=np.where((d<4)|(np.abs(d-f)<3),.22,1)[...,None]; a*=(1-.35*np.clip(1-(d-f)/16,0,1)*(d>f))[...,None]; return Image.fromarray(a.astype(np.uint8)).convert('RGBA')
    def out(P,n):
        A=base(); A.alpha_composite(P,(X0,Y0)); s=Image.fromarray(np.rot90(leg).copy()).convert('RGBA').resize((PW+70,58),Image.LANCZOS); A.alpha_composite(s,(X0-35,Y0+PH-14)); st=Image.fromarray(leg).convert('RGBA').crop((0,0,150,230)).resize((120,104)); A.alpha_composite(st,(440,0)); A=A.resize((W*3//4,H*3//4),Image.LANCZOS); A.save('assets/cut/s11/'+n,compress_level=3); print(n,A.size)
    iw,ih=PW-2*f,PH-2*f; dark=quad([(1850,330),(2160,330),(2010,620),(1880,620)],iw,ih).astype(np.float32)
    # back of the panel: planks, two battens
    b=np.zeros((PH,PW,3),np.float32); w=cv2.resize(wood,(180,PH)).astype(np.float32); 
    for i in range(4): q=np.roll(w,i*170,0)[:, ::(-1 if i%2 else 1)]; b[:,i*175:(i+1)*175]=q[:,:175][:, :PW-i*175]; b[:,max(0,i*175-3):i*175+3]*=.35
    b=b.mean(-1,keepdims=True)*np.array([1.02,.76,.55])+16; B=Image.fromarray(np.clip(b,0,255).astype(np.uint8)).convert('RGBA'); bt=Image.fromarray(np.rot90(leg).copy()).convert('RGBA').resize((PW,64),Image.LANCZOS)
    for y in(150,680): B.alpha_composite(bt,(0,y))
    a=np.asarray(B).copy(); a[:6]=a[-6:]=a[:,:6]=a[:,-6:]=(40,22,14,255); out(Image.fromarray(a),'easel_back.png')
    # A: the truth
    hd=_im('assets/cut/cast/sitter/head.png'); bg=Image.fromarray(np.clip(dark*np.array([1.0,1.0,1.05])*1.0+np.array([6,10,14]),0,255).astype(np.uint8)).convert('RGBA').resize((iw,ih)); to=_im('assets/cut/cast/sitter/torso.png').resize((int(645*1.05),int(790*1.05*1.0)),Image.LANCZOS); bg.alpha_composite(to,((iw-to.width)//2,ih-330)); h2=hd.resize((int(489*1.18),int(685*1.10)),Image.LANCZOS); bg.alpha_composite(h2,((iw-h2.width)//2-4,8)); A=bg.convert('RGB')
    out(framed(A),'easel_A.png')
    # B: himself as he sees himself
    ce=_im('assets/cut/s11/ceres.png'); s=iw/ce.width*.98; c2=ce.resize((int(ce.width*s),int(ce.height*s)),Image.LANCZOS); gd=np.asarray(Image.fromarray(gold).resize((iw,60))).astype(np.float32); r=np.random.RandomState(1); g=np.tile(gd.mean(0,keepdims=True),(ih,1,1)); g=G(g,26)+cv2.resize(r.normal(0,10,(ih//5,iw//5)).astype(np.float32),(iw,ih))[...,None]; yy,xx=np.mgrid[:ih,:iw]; R=np.hypot(xx-iw*.47,yy-ih*.40); g=g*np.array([1.05,.98,.75]); th=np.arctan2(yy-ih*.40,xx-iw*.47); g*=np.where(np.abs(R-iw*.47)<4,.35,1)[...,None]; g*=np.where((R>iw*.49)&(np.abs(np.sin(th*22))<.10),.55,1)[...,None]
    bg=Image.fromarray(np.clip(g,0,255).astype(np.uint8)).convert('RGBA'); horns=np.asarray(hd).copy(); horns[232:]=0; horns[190:,120:330]=0; hn=Image.fromarray(horns).resize((int(489*1.20),int(685*1.16)),Image.LANCZOS); hx_=int(iw*.485-hn.width/2); hw_=hn.width//2; [bg.alpha_composite(q_,(max(0,int(x_)),int(iw*.078))) for q_,x_ in((hn.crop((0,10,hw_,hn.height)),hx_+iw*.064),(hn.crop((hw_,10,hn.width,hn.height)),hx_+hw_-iw*.137))];      # each horn grows out of her head-dress
    y0=ih-c2.height+70; bg.alpha_composite(c2,(int(iw*.5-c2.width/2),y0))
    gr=np.asarray(_im('assets/cut/cast/sitter/head_pleased.png')).copy()[556:640,100:330]; c=gr[...,:3].astype(int); m=((c[...,0]-c[...,1]>28)|(c.sum(-1)<130)|(c.sum(-1)>560)).astype(np.float32); m=np.clip(G(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5))),.8)*1.6-.3,0,1); gr[...,3]=gr[...,3]*m; gk=Image.fromarray(gr).resize((150,58),Image.LANCZOS).rotate(4,expand=True,resample=Image.BICUBIC); mx,my=int(iw*.5-c2.width/2)+int((1690-1501)*s),y0+int((733-375)*s); bg.alpha_composite(gk,(mx-gk.width//2,my-gk.height//2+4)); out(framed(bg),'easel_B.png')
def islands():
    """take the lone green ovals off the road (run once after ground)"""
    im=Image.open('assets/plates/s11/ground.png').convert('RGBA'); a=np.asarray(im).copy(); f=a[...,:3].astype(np.float32); g=(G(f[...,1]-f[...,0],2)>4).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(g); m=np.zeros(g.shape,np.uint8)
    for k in range(1,n):
        x,y,w,h,s=st[k]
        if 60<s<26000 and y>150 and y+h<860: m[l==k]=1
    m=cv2.dilate(m,np.ones((19,19),np.uint8)); al=G(m.astype(np.float32),4)[...,None]; bad=G(((g>0)|(a[...,3]<250)).astype(np.float32),3)>.02; out=f.copy()
    n,l,st,_=cv2.connectedComponentsWithStats(m)
    for k in range(1,n):
        x,y,w,h,s=st[k]; x0,y0,x1,y1=max(0,x-12),max(0,y-12),min(a.shape[1],x+w+12),min(a.shape[0],y+h+12); best=None
        for dy in(0,-60,60,-120,120):
            for dx in range(-900,901,60):
                X,Y=x0+dx,y0+dy
                if X<0 or Y<0 or X+x1-x0>a.shape[1] or Y+y1-y0>a.shape[0]: continue
                c=bad[Y:Y+y1-y0,X:X+x1-x0].mean()+abs(dx)*1e-5+abs(dy)*2e-5
                if best is None or c<best[0]: best=(c,X,Y)
        _,X,Y=best; q=f[Y:Y+y1-y0,X:X+x1-x0]; w_=al[y0:y1,x0:x1]; out[y0:y1,x0:x1]=out[y0:y1,x0:x1]*(1-w_)+q*w_
    a[...,:3]=np.clip(out,0,255); Image.fromarray(a).save('assets/plates/s11/ground.png',compress_level=3); print('islands',n-1)
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n]()
