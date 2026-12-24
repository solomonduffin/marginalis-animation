"""Builds the golden angels of s13 from Starnina (Getty 82.PB.108), Pietro di Domenico da Montepulciano (Met) and Michael's wing (Getty Ms. Ludwig IX 11).
Run from the project root. Writes assets/cut/s13/parts/*.png and parts.json (pivots). Units: one angel = about 1400 px, neck base = (0,0)."""
import sys,os,json,math
import numpy as np,cv2
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
sys.path.insert(0,'tools'); from cut import call
RAW='assets/cut/s13/raw/'; OUT='assets/cut/s13/parts/'; os.makedirs(OUT,exist_ok=True); META={}
STAR='research/raw/heavenhell/getty_starnina_musical_angels.jpg'; MONT='research/raw/heavenhell/montepulciano_angel_musicians.jpg'
S_=np.asarray(Image.open(STAR).convert('RGB')).astype(np.float32); M_=np.asarray(Image.open(MONT).convert('RGB')).astype(np.float32)
rng=np.random.RandomState(4)
def rgba(n): return np.asarray(Image.open(RAW+n+'.png').convert('RGBA')).astype(np.float32)
def lum(c): return c[...,0]*.299+c[...,1]*.587+c[...,2]*.114
def warm(c,k=1.,b=1.12): # face and hands: take the green underpaint back a little, keep it medieval
    m=np.array([1.10,.985,.90],np.float32); g=c*b*(1+(m-1)*k); l=lum(g)[...,None]; return np.clip(l+(g-l)*1.12,0,255)
RAMP=np.array([[0,34,10,6],[45,92,38,8],[95,168,94,16],[145,226,152,36],[190,252,200,82],[225,255,229,140],[255,255,247,204]],np.float32)
def gold(c,clip=2.2,keep=.18,lo=2,hi=98,gam=1.,mask=None,tint=(1,1,1)):
    l=lum(c); sel=l[mask>.6] if mask is not None else l; a,b=np.percentile(sel,[lo,hi]); l=np.clip((l-a)/(b-a+1e-3),0,1)**gam
    q=cv2.createCLAHE(clipLimit=clip,tileGridSize=(6,6)).apply((l*255).astype(np.uint8)).astype(np.float32); q=.5*q+.5*l*255
    n=cv2.GaussianBlur(rng.normal(0,1,l.shape).astype(np.float32),(0,0),1.3)*7+cv2.GaussianBlur(rng.normal(0,1,l.shape).astype(np.float32),(0,0),7)*40; q=np.clip(q+n*.55,0,255)
    g=np.stack([np.interp(q,RAMP[:,0],RAMP[:,i]) for i in(1,2,3)],-1).astype(np.float32)*np.array(tint,np.float32); return np.clip(g*(1-keep)+c*1.15*keep,0,255)
def rim(rgb,a,r=4,col=(196,170,122),seed=1):
    """thin uneven warm paper edge"""
    p=int(r*2+6); a=np.pad(a,p); rgb=np.pad(rgb,((p,p),(p,p),(0,0)),mode='edge'); h,w=a.shape; a=np.clip(a,0,1)
    g=(cv2.GaussianBlur(a,(0,0),2.)>.5).astype(np.uint8); d=cv2.GaussianBlur(cv2.distanceTransform(1-g,cv2.DIST_L2,5),(0,0),1.6); q=np.random.RandomState(seed); nz=cv2.resize(q.normal(0,1,(h//50+3,w//50+3)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
    R=r*(1+.35*np.clip(nz,-1.4,1.4)); A=np.maximum(np.clip(R-d+.5,0,1),a); pn=cv2.GaussianBlur(q.normal(0,1,(h,w)).astype(np.float32),(0,0),1.2)*14; pap=np.clip(np.array(col,np.float32)+pn[...,None],0,255); k=np.clip(cv2.GaussianBlur(a,(0,0),.7),0,1)[...,None]*np.clip(a*1.5,0,1)[...,None]; return rgb*k+pap*(1-k),A,p
def save(n,rgb,a,piv,r=4,seed=1,**k):
    if r: rgb,a,p=rim(rgb,a,r,seed=seed); piv=(piv[0]+p,piv[1]+p)
    ys,xs=np.where(a>.01); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; y0,x0=max(0,y0-2),max(0,x0-2); o=np.dstack([np.clip(rgb,0,255),np.clip(a,0,1)*255])[y0:y1+2,x0:x1+2]; Image.fromarray(o.astype(np.uint8),'RGBA').save(OUT+n+'.png'); META[n]=dict(piv=[float(piv[0]-x0),float(piv[1]-y0)],size=[o.shape[1],o.shape[0]],**k)
def patch(rgb,m,tag):
    f=RAW+'_'+tag; Image.fromarray(rgb.astype(np.uint8)).save(f+'.png'); Image.fromarray((m>.3).astype(np.uint8)*255).save(f+'_m.png'); q=call('patch',dict(src=f+'.png',mask=f+'_m.png',out=f+'_o.png'))
    if 'error' in q: print(q)
    return np.asarray(Image.open(f+'_o.png').convert('RGB')).astype(np.float32)
def pmask(sh,ps):
    z=np.zeros(sh[:2],np.uint8)
    for p in ps: cv2.fillPoly(z,[np.array(p,np.int32)],255,lineType=cv2.LINE_AA)
    return z.astype(np.float32)/255
def smooth_(P,n=10):
    P=[np.array(a,float) for a in P]; q=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]; o+=[.5*(2*b+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3) for t in np.arange(n)/n]
    return np.array(o+[P[-1]])
def sp(xs,ys,x):
    from numpy import interp
    # smooth interpolation (pchip-like through cubic on dense points)
    d=np.linspace(xs[0],xs[-1],200); y=interp(d,xs,ys); k=np.ones(21)/21; y=np.convolve(np.pad(y,10,mode='edge'),k,'valid'); return interp(x,d,y)
def strip(rgb,L,R,w,h,hw,bend,sv=None,hem=None,edge=.35,flip=False):
    """Warp cloth lying between the polylines L and R (source pixels) into a hanging shape: hw=[(y,half width)..], bend=[(y,centre x)..]; sv=[(dst y,src y)..]; hem=function(u)->bottom y"""
    L,R=np.array(L,float),np.array(R,float); hw,bend=np.array(hw,float),np.array(bend,float); X,Y=np.meshgrid(np.arange(w,dtype=np.float64)-w/2,np.arange(h,dtype=np.float64)); c=sp(bend[:,0],bend[:,1],Y); W=sp(hw[:,0],hw[:,1],Y); u=(X-c)/np.maximum(W,1); uu=-u if flip else u
    if sv is None: sv=[(0,max(L[0,1],R[0,1])),(h,min(L[-1,1],R[-1,1]))]
    sv=np.array(sv,float); sy=np.interp(Y,sv[:,0],sv[:,1]); lx=np.interp(sy,L[:,1],L[:,0]); rx=np.interp(sy,R[:,1],R[:,0]); sx=lx+(rx-lx)*(np.clip(uu,-1.02,1.02)+1)/2
    o=cv2.remap(rgb,sx.astype(np.float32),sy.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); a=np.clip((1-np.abs(u))*W+.5,0,1)
    if hem is not None: a*=np.clip(hem(np.clip(u,-1,1))-Y+.5,0,1)
    o=np.clip(o,0,255)*(1-edge*np.clip(np.abs(u),0,1)[...,None]**3); return o,a.astype(np.float32)
if __name__=='__main__':
    # ---------- halos: one clean sector, mirrored round
    def halo(src,cx,cy,r0,r1,a0,a1,n,size,out,gain=1.):
        c=size/2; X,Y=np.meshgrid(np.arange(size)-c+.5,np.arange(size)-c+.5); r=np.hypot(X,Y); th=np.degrees(np.arctan2(Y,X))%360; sec=360/n/2; k=np.abs(((th/sec)%2)-1); ang=np.radians(a0+(a1-a0)*k); s=r1/(size/2-4); rr=r*s; ri=np.where(rr<r0,r0+(r0-rr)%(2*(r1-r0)*.35),rr); ri=np.where(rr<r0,r0+np.abs(((r0-rr)/(.22*(r1-r0)))%2-1)*(.22*(r1-r0)),rr)
        o=cv2.remap(src,(cx+ri*np.cos(ang)).astype(np.float32),(cy+ri*np.sin(ang)).astype(np.float32),cv2.INTER_CUBIC)*gain; a=np.clip((size/2-4-r)+.5,0,1); save(out,np.clip(o,0,255),a.astype(np.float32),(c,c),r=0,R=size/2-4)
    halo(M_,1750+246,450+198,100,163,-75,-15,3,560,'halo_m',1.1); halo(S_,2750+813,3000+378,140,214,-24,36,3,560,'halo_s',1.12)
    hs,hm=[np.asarray(Image.open(OUT+n+'.png')).astype(np.float32) for n in('halo_s','halo_m')]; c=(hs.shape[1]-1)/2; X,Y=np.meshgrid(np.arange(hs.shape[1])-c,np.arange(hs.shape[0])-c); k=np.clip((np.hypot(X,Y)-c*.68)/3+.5,0,1)[...,None]; hm=cv2.resize(hm,(hs.shape[1],hs.shape[0])); hs[...,:3]=hs[...,:3]*np.array([1.08,1.,.88]); hs=hs*k+hm*(1-k); Image.fromarray(np.clip(hs,0,255).astype(np.uint8)).save(OUT+'halo_s.png')
    # ---------- heads (pivot = base of the neck; hc = where the halo centre sits, in head pixels)
    H=dict(h_wreath=((185,470),(150,205),-1),h_green_r=((165,392),(175,175),-1),h_sing=((95,470),(150,185),-1),h_gold_l=((215,452),(140,190),1),h_green_l=((165,440),(130,180),1),h_red=((95,415),(165,175),1),h_m1=((108,238),(100,95),0),h_m3=((145,275),(115,105),-1),h_m2=((160,212),(95,95),1))
    for n,(p,hc,f) in H.items():
        q=rgba(n); m=n.startswith('h_m')
        if n=='h_wreath': # the little one is seen close: give her back the bridge of her nose, close the long cracks in her face, make a face with the eye shut
            ox,oy=3082,3123; src=S_[oy:oy+q.shape[0],ox:ox+q.shape[1]]; add_=pmask(q.shape,[[(50,140),(47,152),(39,162),(29,173),(19,182),(22,190),(52,190),(56,150)]]); q[...,3]=np.maximum(q[...,3],add_*255); u=src.copy(); g=cv2.cvtColor(u.astype(np.uint8),cv2.COLOR_RGB2GRAY); bh=cv2.morphologyEx(g,cv2.MORPH_BLACKHAT,np.ones((9,9),np.uint8)); fm=pmask(q.shape,[[(50,118),(92,84),(118,120),(135,190),(140,300),(60,310),(18,262),(30,226),(14,206),(22,180),(46,186)]])>.5; em=pmask(q.shape,[[(50,146),(64,150),(86,176),(82,184),(50,182)]])>.5; cr=((bh>17)&fm&~em).astype(np.uint8); cr[(np.indices(cr.shape)[1]<44)&(np.indices(cr.shape)[0]>194)]=0; cr=cv2.dilate(cr,np.ones((3,3),np.uint8)); u=cv2.inpaint(u.astype(np.uint8),cr,4,cv2.INPAINT_TELEA).astype(np.float32); q[...,:3]=u
            lid=pmask(q.shape,[[(53,152),(63,153),(85,175),(83,183),(66,184),(52,180)]]); sk=cv2.inpaint(u.astype(np.uint8),(cv2.dilate(lid,np.ones((5,5)))>.3).astype(np.uint8),9,cv2.INPAINT_TELEA).astype(np.float32); sk=cv2.GaussianBlur(sk,(0,0),2.2)+(u-cv2.GaussianBlur(u,(0,0),2.2))[60:60+q.shape[0]] if False else cv2.GaussianBlur(sk,(0,0),1.6)*1.06; la=cv2.GaussianBlur(lid,(0,0),1.5)[...,None]; shut=u*(1-la)+sk*la; z=np.zeros(q.shape[:2],np.uint8); cv2.polylines(z,[np.round(smooth_([(53,171),(60,176),(68,179),(77,179),(85,175)])*16).astype(np.int32)],False,255,2,cv2.LINE_AA,shift=4); z=cv2.GaussianBlur(z.astype(np.float32)/255,(0,0),.6)[...,None]; shut=shut*(1-.88*z)+np.array([52,34,22],np.float32)*.88*z; hc2=warm(shut,1.,1.16); r=4; save('h_wreath_shut',hc2,q[...,3]/255,p,r=r)
        c=warm(q[...,:3],.55 if m else 1.,1.12 if m else 1.16); a=q[...,3]/255
        if m: # small scans are enlarged once, cleanly
            s=1.55; c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_LANCZOS4); a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC); p=(p[0]*s,p[1]*s); hc=(hc[0]*s,hc[1]*s); a=np.clip(a,0,1); a0=a; a=cv2.morphologyEx(np.pad(a,40),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(35,35)))[40:-40,40:-40]; hole=((a0<.9)&(a>.3)).astype(np.uint8); c=cv2.inpaint(np.clip(c,0,255).astype(np.uint8),cv2.dilate(hole,np.ones((5,5),np.uint8)),7,cv2.INPAINT_TELEA).astype(np.float32)
        r=4; c2,a2,pad=rim(c,a,r); ys,xs=np.where(a2>.01); y0,x0=max(0,ys.min()-2),max(0,xs.min()-2); save(n,c,a,p,r=r,face=f,hc=[hc[0]+pad-x0,hc[1]+pad-y0])
    # ---------- hands (pivot = wrist, points to the left)
    for n,p in (('hand_offer',(212,78)),('hand_open',(130,85)),('hand_a',(205,150)),('hand_b',(12,90))):
        q=rgba(n); c=warm(q[...,:3],.7,1.2); save(n,c,q[...,3]/255,p,r=3)
    # ---------- cloth of gold dots: body of the left golden angel without the hand and the vase
    x0,y0=560,3520; d=S_[y0:4460,x0:1300].copy(); m=pmask(d.shape,[[(355,470),(420,440),(480,380),(520,370),(640,360),(640,480),(560,545),(470,520),(395,545)]]); d=patch(d,m,'dots'); Image.fromarray(d.astype(np.uint8)).save(RAW+'dots.png')
    dl=[(95,60),(85,150),(95,220),(170,330),(240,430),(300,500),(290,590),(270,680),(262,780),(258,930)]; dr=[(430,60),(480,160),(505,280),(520,420),(530,520),(575,700),(620,840),(640,930)]; dc=np.clip(d*np.array([1.08,1.02,.95]),0,255)
    def tongues(base,amp,ph,n=3): return lambda u: base+amp*(.62*np.sin(u*np.pi*1.15+ph)+.34*np.sin(u*np.pi*n+ph*2.3)+.13*np.sin(u*np.pi*n*2.3+ph*5))-amp*.25*u*u
    B=[(0,60),(18,112),(60,120),(150,104),(270,84),(330,92)]
    o,a=strip(dc,[(100,130),(95,220),(170,330),(240,430),(290,540)],[(335,130),(330,320),(420,400),(500,440),(520,540)],300,330,B,[(0,0),(330,0)],sv=[(0,135),(330,520)]); save('bodice_d',o,a,(150,14))
    G=rgba('robe_green'); gg=gold(G[...,:3],mask=G[...,3]/255,keep=.05,gam=.8)
    o,a=strip(gg,[(60,20),(12,90),(5,250),(10,420),(70,590)],[(330,20),(385,90),(410,200),(330,420),(500,590)],300,330,B,[(0,0),(330,0)],sv=[(0,25),(330,585)]); save('bodice_g',o,a,(150,14),seed=3)
    # ---------- skirts: four cloths
    HP=rgba('robe_harp'); RR=rgba('robe_red'); hp=gold(HP[...,:3],mask=HP[...,3]/255,keep=.16,gam=1.05); rr=gold(RR[...,:3],mask=RR[...,3]/255,keep=.14,gam=.75,clip=3.)
    def skirt(n,src,L,R,W,sv,bend,ph,h=900,flip=False,base=640,amp=130,nt=3,seed=1): o,a=strip(src,L,R,760,h,W,bend,sv=sv,hem=tongues(base,amp,ph,nt),flip=flip); save(n,o,a,(380,30),seed=seed)
    W1=[(0,84),(60,98),(200,140),(420,205),(620,262),(800,300)]
    skirt('skirt_d',dc,dl,dr,W1,[(0,400),(300,640),(800,925)],[(0,0),(300,8),(800,70)],.4)
    skirt('skirt_h',hp,[(25,5),(10,80),(45,250),(75,400),(100,560),(200,640)],[(295,20),(300,150),(330,260),(360,320),(470,360),(470,640)],W1,[(0,20),(800,640)],[(0,0),(300,-6),(800,-60)],1.2,seed=5)
    k=4.22; skirt('skirt_r',rr,[(140*k,170*k),(40*k,235*k),(3*k,325*k),(30*k,370*k),(110*k,415*k)],[(190*k,170*k),(262*k,262*k),(262*k,330*k),(262*k,415*k)],W1,[(0,175*k),(800,405*k)],[(0,0),(300,10),(800,95)],2.1,seed=7)
    skirt('skirt_g',gg,[(70,590),(60,800),(40,1000),(25,1200)],[(560,590),(565,800),(560,1000),(555,1060)],[(0,84),(60,104),(200,150),(420,200),(620,235),(800,260)],[(0,600),(800,832)],[(0,0),(800,-30)],.0,base=600,seed=9)
    # ---------- sleeves: upper arm and forearm (lie along +x, pivot at the left end)
    def sleeve(n,src,box,L,w0,w1,droop,seed,flip=False):
        c=src[box[1]:box[3],box[0]:box[2]]; c=np.rot90(c).copy() if flip else c; h,w=300,L+120; X,Y=np.meshgrid(np.arange(w,dtype=np.float64)-60,np.arange(h,dtype=np.float64)-150); t=np.clip(X/L,-.4,1.3); up=-(w0+(w1*.62-w0)*np.clip(t,0,1)); dn=w0+(w1-w0)*np.clip(t,0,1)+droop*np.sin(np.clip(t,0,1)*np.pi*.62)**2
        v=(Y-up)/(dn-up); sx=np.clip((t+.34)/1.38,0,1)*(c.shape[1]-2); sy=np.clip(v,0,1)*(c.shape[0]-2); o=cv2.remap(c,sx.astype(np.float32),sy.astype(np.float32),cv2.INTER_CUBIC); a=np.minimum(np.clip(Y-up+.5,0,1),np.clip(dn-Y+.5,0,1)); e0=np.sqrt(np.clip(1-(np.minimum(X,0)/w0)**2,0,1)); a*=np.where(X<0,np.clip((w0*e0-np.abs(Y))+.5,0,1),1); a*=np.clip(L+8*np.cos(v*3)-X+.5,0,1); o=o*(1-.38*np.clip(np.abs(v*2-1),0,1)[...,None]**3); save(n,np.clip(o,0,255),a.astype(np.float32),(60,150),seed=seed,L=L)
    dd=dc[60:420,110:470]; sleeve('up_d',dc,(270,600,570,860),190,50,60,10,2); sleeve('fo_d',dc,(300,590,600,915),200,46,66,46,3)
    sleeve('up_g',gg,(20,120,330,420),190,50,60,10,4); sleeve('fo_g',gg,(90,330,400,560),200,46,66,46,5)
    # ---------- wings (pivot = root at the shoulder). wing_m hangs to the right, wing_s to the left
    q=rgba('wing_m'); c=q[...,:3]; b=np.clip((c[...,2]-c[...,0])/60,0,1)[...,None]; c=c*(np.array([1.06,1.0,.86])*(1-b)+np.array([.75,.85,1.0])*b); a=np.pad(q[...,3]/255,30); a=np.clip((cv2.GaussianBlur(a,(0,0),9)-.5)*7+.5,0,1)[30:-30,30:-30]; c=cv2.inpaint(np.clip(c,0,255).astype(np.uint8),((q[...,3]<200)&(a>.02)).astype(np.uint8),5,cv2.INPAINT_TELEA).astype(np.float32); save('wing_m',c,a,(150,560),r=5)
    q=rgba('wing_s'); a=q[...,3]/255; g=gold(q[...,:3],mask=a,keep=.30,gam=.78,clip=2.6); s=1.5; g=cv2.resize(g,None,fx=s,fy=s,interpolation=cv2.INTER_LANCZOS4); a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC); save('wing_s',g,a,(395*s,150*s),r=6)
    # ---------- the star on the Virgin's mantle
    c=S_[2680:2850,1330:1500]; l=lum(c); bg=cv2.medianBlur(c.astype(np.uint8),61).astype(np.float32); a=np.clip((l-lum(bg)-20)/45,0,1); X,Y=np.meshgrid(np.arange(170)-79.,np.arange(170)-90.); r=np.hypot(X,Y); a*=np.clip((70-r)/6,0,1); save('star',np.clip(c*np.array([1.5,1.35,1.0]),0,255),a.astype(np.float32),(79,90),r=0)
    json.dump(META,open(OUT+'parts.json','w'),indent=0,default=float); print(len(META),'parts')
    fs=sorted(META); C=330; n=8; sh=Image.new('RGB',(n*C,((len(fs)+n-1)//n)*C),(24,42,110))
    for i,f in enumerate(fs): im=Image.open(OUT+f+'.png'); im.thumbnail((C-10,C-10)); sh.paste(im,((i%n)*C+5,(i//n)*C+5),im)
    sh.save(sys.argv[1],quality=90)
