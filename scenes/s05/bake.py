"""s05: all painted plates and cleaned cut-outs. python bake.py [stage ...]"""
import sys,os; sys.path.insert(0,'scenes/s02'); from bakelib import *; from bake_rim import addrim,noise
cv2.setNumThreads(4)
C='assets/cut/s05/'; P='assets/plates/s05/'; W='research/raw/people/weltchronik_'
def unblue(a,keep=None,k=1.,hue=(30,75,135)):
    """drop leftover flat blue ground of the page along the cut edge only"""
    c=cv2.GaussianBlur(a[...,:3],(0,0),1.); d=np.abs(c-np.array(hue,np.float32)).max(-1); b=np.clip(1.7-d/34,0,1)*((c[...,2]-c[...,0])>38); m=a[...,3]/255
    k0=(b>.5).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(k0); edge=cv2.dilate((m<.3).astype(np.uint8),np.ones((9,9),np.uint8)); hit=np.unique(l[(edge>0)&(k0>0)]); g=np.isin(l,[i for i in hit if i and st[i,4]>12]).astype(np.float32); g=cv2.GaussianBlur(cv2.dilate(g,np.ones((3,3),np.uint8)),(0,0),.8)
    if keep is not None: g=g*(1-keep)
    a=a.copy(); a[...,3]=np.clip(m-g*1.2,0,1)*255; a[...,3]=specks(a[...,3]/255,150)*255; return a
def figs():
    g=lambda a:grade(a,(1.03,1.02,1.0),1.10,1.08,8)
    for n,hue in(('blueman',(36,70,125)),('bender',None),('pair',(36,75,130)),('loaflady',None),('sad',None),('backred',(36,70,125))):
        o=C+'_'+n+'0.png'; q=C+n+'.png'
        if not os.path.exists(o) or os.path.getmtime(q)>os.path.getmtime(o)+2 and '--fresh' in sys.argv: Image.open(q).save(o)
        a=src(o)
        if n=='blueman': k=np.zeros(a.shape[:2],np.float32); k[262:,150:]=1; k[420:]=1; k[:,330:]=1; red=(a[...,0]>150)&(a[...,1]<95)&(np.mgrid[0:a.shape[0],0:a.shape[1]][0]<170); a[...,3][cv2.dilate(red.astype(np.uint8),np.ones((5,5)))>0]=0; a[...,3]=specks(a[...,3]/255,900)*255
        else: k=None
        if hue: a=unblue(a,k,hue=hue)
        a,_=addrim(g(a),4,3); save(C+n+'.png',a)
def loaves():
    a=src(W+'manna.jpg'); g=cv2.GaussianBlur(a[...,:3],(0,0),2.); y=np.clip((g[...,0]-g[...,2]-4)/22,0,1)*np.clip((g.mean(-1)-88)/26,0,1); y[2150:]=0; y[:120]=0; y[:,:310]=0; y[:,2900:]=0
    k=cv2.morphologyEx((y>.45).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((13,13),np.uint8)); n,l,st,ce=cv2.connectedComponentsWithStats(k); T=[]; E=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(45,45)); j=0
    for i in range(1,n):
        x,yy,w,h,s=st[i]
        if not(4500<s<16000 and .7<w/h<1.5 and s/(w*h)>.66): continue
        p=30; b=a[yy-p:yy+h+p,x-p:x+w+p].copy(); m=(l[yy-p:yy+h+p,x-p:x+w+p]==i).astype(np.uint8); H,Wd=m.shape; m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(37,37))); f=max(cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea); (ex,ey),(ew,eh),ea=cv2.fitEllipse(f); z0=np.zeros((H,Wd),np.float32); cv2.ellipse(z0,((ex,ey),(ew*1.0,eh*1.0),ea),1.,-1); z1=np.zeros((H,Wd),np.float32); cv2.fillPoly(z1,[cv2.convexHull(f)],1.); z=(cv2.GaussianBlur(z0*.62+z1*.38,(0,0),7)>.5).astype(np.float32); m=np.clip(cv2.GaussianBlur(z,(0,0),2.2)*2-.62,0,1)
        f3=b[...,:3]; c=cv2.medianBlur(f3.astype(np.uint8),7).astype(np.float32); det=(cv2.GaussianBlur(f3,(0,0),.8)-cv2.GaussianBlur(f3,(0,0),6)).mean(-1)[...,None]; lum=(c@np.array([.3,.59,.11],np.float32))[...,None]; warm=lum/255*np.array([290,236,150],np.float32); c=c*.25+warm*.75+det*1.15; b=grade(np.dstack([np.clip(c,0,255),b[...,3]]),(1.04,1.,.90),1.15,1.12,24); b=np.dstack([defringe(b,m,2)[...,:3],m*255])
        d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); R=d.max(); Y,X=np.mgrid[0:H,0:Wd].astype(np.float32); cy,cx=np.unravel_index(cv2.GaussianBlur(d,(0,0),6).argmax(),d.shape); u,v=(X-cx)/R,(Y-cy)/R; r=np.random.RandomState(i); n1=cv2.resize(r.normal(0,1,(9,9)).astype(np.float32),(Wd,H),interpolation=cv2.INTER_CUBIC); n2=cv2.resize(r.normal(0,1,(26,26)).astype(np.float32),(Wd,H),interpolation=cv2.INTER_CUBIC); th=np.arctan2(v,u); sst=lambda x,a,w:np.clip((x-a)/w+.5,0,1)
        low=u*.45+v*.9; ed=1-d/R; w1=sst(low*.6+ed*.55+n1*.07+n2*.03,.60,.05)*.62; w2=sst(low*.6+ed*.7+n1*.06+n2*.04,.98,.06)*.62; hi=sst(-(u*.5+v*.85)*.8-ed*.25+n1*.09+n2*.05,.30,.06)*.62
        hat=np.clip(1-np.abs(np.mod(th*R/8.5+n1*.25,1)-.5)*8.5/1.5,0,1)*sst(ed+n2*.10,.62,.10)*sst(low,.25,.3)*.55; ink=sst(3.3+n1*.9+np.clip(low,-.3,1)*1.4-d,0,1.4)*.86
        q=r.uniform(-.5,.5); U=u*np.cos(q)+v*np.sin(q); V=-u*np.sin(q)+v*np.cos(q); sc=np.zeros_like(m); sk=np.zeros_like(m)
        for off in((-.30,.12) if j%3 else (-.42,-.06,.30)):
            uu=(U-r.uniform(-.07,.07))/r.uniform(.5,.62); tw=np.sqrt(np.clip(1-uu*uu,0,1))*R/12*(1+.10*n2); dv=(V-off+.16*U*U+.004*n1)*R; sc=np.maximum(sc,np.clip(tw-np.abs(dv)+.5,0,1)*(tw>.3)); sk=np.maximum(sk,np.clip(1.5-np.abs(dv-tw-.6),0,1)*(tw>.8)*np.clip(1.1-np.abs(uu),0,1)**.4)
        c=b[...,:3]
        for a_,col in((hi*.55,(255,240,196)),(w1,(214,138,58)),(w2,(158,82,34)),(hat,(96,48,22)),(sc*.9,(255,238,190)),(sk*.85,(104,52,22)),(ink,(62,34,20))): c=c*(1-a_[...,None])+np.array(col,np.float32)*a_[...,None]
        c=c+det*.35; b[...,:3]=np.clip(c,0,255); ys,xs=np.where(m>.02); b=b[ys.min():ys.max()+1,xs.min():xs.max()+1]; save(C+f'loaf{j}.png',b); T.append(C+f'loaf{j}.png'); j+=1
    look(sys.argv[-1]+'/loaves.jpg',*T,H=150); print(j,'loaves')
def clouds():
    a=src(W+'manna.jpg',(262,84,2946,770)); h,w=a.shape[:2]; g=cv2.GaussianBlur(a[...,:3],(0,0),3); low=cv2.GaussianBlur(a[...,:3],(0,0),60)
    X0,Y0=262,84; S=[(590,430,88),(1040,560,110),(690,452,60),(1345,428,92),(1500,640,95),(1770,545,64),(1945,462,92),(2130,660,92),(2585,500,92),(2360,560,70),(475,570,72),(1880,300,40),(2470,640,60)]
    M=np.zeros((h,w),np.float32)
    for x,y,r in S: cv2.circle(M,(x-X0,y-Y0),r,1.,-1)
    sh=[230,-260,340]; 
    for it,(dx) in enumerate(sh):       # clone cloud from the side, colour-matched
        B=np.roll(a,dx,1); Bm=np.roll(M,dx,1); use=(M>.5)&(Bm<.5); soft=cv2.GaussianBlur(cv2.dilate(use.astype(np.float32),np.ones((9,9))),(0,0),9)[...,None]; bl=cv2.GaussianBlur(B[...,:3],(0,0),60); q=B[...,:3]-bl+cv2.GaussianBlur(a[...,:3]*(1-M[...,None]),(0,0),60)/np.maximum(cv2.GaussianBlur(1-M,(0,0),60),.05)[...,None]; a[...,:3]=a[...,:3]*(1-soft)+q*soft; M=np.where(use,0,M)
    a[...,:3]=np.clip(a[...,:3],0,255); save(P+'_cloud0.png',a); yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    # a bank: scalloped bottom edge that follows the painted waves, soft ink under it; ends feathered in scallops too
    n1=noise(h,w,150,3)*16+noise(h,w,46,4)*7; bot=h-66+n1+26*np.abs(np.sin(xx/92+.4*noise(h,w,300,8))); m=np.clip((bot-yy)/3+.5,0,1); 
    ed=lambda x:np.clip((x-34+22*np.abs(np.sin(yy/70+1))+noise(h,w,60,9)*6)/3,0,1); m=m*ed(xx)*ed(w-xx); d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); ink=np.clip(1-np.abs(d-3)/4,0,1)*.7
    c=grade(a,(1.04,1.04,1.06),.80,1.16,30); c[...,:3]=c[...,:3]*(1-ink[...,None])+np.array([36,42,66])*ink[...,None]; c[...,3]=m*255; save(P+'cloud.png',c)
    # three loose clouds cut from the same bank, so that no two edges are alike
    for i,(x0,y0,cw,ch) in enumerate(((60,60,900,430),(930,40,1050,470),(1840,120,780,420))):
        q=c[y0:y0+ch,x0:x0+cw].copy(); q[...,:3]=grade(a,(1.04,1.04,1.06),.80,1.16,30)[y0:y0+ch,x0:x0+cw,:3]; yy,xx=np.mgrid[0:ch,0:cw].astype(np.float32); u=(xx-cw/2)/(cw/2-14); v=(yy-ch/2)/(ch/2-14); an=np.arctan2(v,u); r=(np.abs(u)**2.6+np.abs(v)**2.6)**(1/2.6); lob=.80+.13*np.abs(np.sin(an*(5.5+i)+i))**.8+.02*noise(ch,cw,40,i+20); m=np.clip((lob-r)*(ch/2)/3+.5,0,1); d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); ink=np.clip(1-np.abs(d-3)/4,0,1)*.75; hi=np.clip(1-np.abs(d-15)/7,0,1)*.45; q[...,:3]=q[...,:3]*(1-hi[...,None])+np.array([196,204,214])*hi[...,None]; q[...,:3]=q[...,:3]*(1-ink[...,None])+np.array([36,42,66])*ink[...,None]; q[...,3]=m*255; save(P+f'cloud{i}.png',q)
    # the lace of white dots under heaven
    f=src(W+'manna.jpg',(300,752,2900,1010)); G=f[...,:3]; L=cv2.GaussianBlur(G,(0,0),1.); base=np.array([38,76,128]); e=np.clip((L.mean(-1)-96)/60,0,1)*np.clip((L[...,2]-L[...,0]-14)/26,0,1); yy,xx=np.mgrid[0:e.shape[0],0:e.shape[1]].astype(np.float32); e*=np.clip((250-yy)/40,0,1)
    M=np.zeros(e.shape,np.float32)
    for x,y,r in((590,985,92),(908,860,88),(1487,948,80),(1835,882,72),(2170,960,90),(2490,920,86),(868,1052,72),(1758,1040,60)): cv2.circle(M,(x-300,y-752),r,1.,-1)
    e*=1-cv2.GaussianBlur(M,(0,0),5); save(P+'lace.png',np.dstack([np.full(e.shape+(3,),0)+np.array([214,228,244]),specks(e,14)*255]).astype(np.float32))
def sky():
    r=np.random.RandomState(4); Hh,Ww=1240,3800; tex=[src('research/raw/people/weltchronik_fire_worship.jpg',(1695,300,2130,890)),src('research/raw/people/weltchronik_fire_worship.jpg',(2175,290,2560,470))]; D=np.zeros((Hh,Ww,3),np.float32); w=np.zeros((Hh,Ww,1),np.float32)
    T=[]
    for t in tex: c=t[...,:3]; f=np.dstack([cv2.medianBlur(np.clip(c,0,255).astype(np.uint8)[...,i].copy(),15) for i in range(3)]).astype(np.float32); c=f*.86+c*.14; T.append(c-cv2.GaussianBlur(c,(0,0),130))       # brush, not speckle (director, 21:51)
    for k in range(120):
        t=T[0]; t=t[:,::-1] if r.rand()<.5 else t; h,wd=t.shape[:2]; x=r.randint(-wd//2,Ww-wd//2); y=r.randint(-h//2,Hh-h//2); yy,xx=np.mgrid[0:h,0:wd].astype(np.float32); e=np.minimum(np.minimum(xx,wd-xx)/90,np.minimum(yy,h-yy)/90)*(1+noise(h,wd,50,k)*.5); m=(np.clip(e,0,1)**1.5)[...,None]; x0,y0,x1,y1=max(x,0),max(y,0),min(x+wd,Ww),min(y+h,Hh); s=(slice(y0-y,y1-y),slice(x0-x,x1-x)); d=(slice(y0,y1),slice(x0,x1)); D[d]=D[d]*(1-m[s])+t[s]*m[s]
    yy=np.linspace(0,1,Hh)[:,None,None]; stops=[(0,(40,88,164)),(.35,(52,106,184)),(.62,(98,150,206)),(.82,(168,200,222)),(1,(214,222,214))]; col=np.stack([np.interp(yy[...,0],[s[0] for s in stops],[s[1][i] for s in stops]) for i in range(3)],-1); wob=noise(Hh,Ww,420,2)[...,None]*7+noise(Hh,Ww,90,3)[...,None]*3; o=col+D*1.15+wob
    save(P+'sky.png',np.dstack([np.clip(o,0,255),np.full((Hh,Ww),255.)]).astype(np.float32))
def sun():
    a=src(C+'sun0.png'); h,w=a.shape[:2]; o=[688,302]; c=a[...,:3]; g=cv2.GaussianBlur(c,(0,0),1.2); yel=np.clip((g[...,0]-g[...,2]-26)/40,0,1); print('sun',a.shape); yy,xx=np.mgrid[0:h,0:w].astype(np.float32); m0=yel>.5; ys,xs=np.where(m0); cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2; r=np.hypot(xx-cx,yy-cy); R=max(xs.max()-xs.min(),ys.max()-ys.min())/2; m=np.maximum(yel,(r<R*.78)); m=m*(a[...,3]/255)*np.clip((R*1.02-r)/4,0,1); b=grade(np.dstack([defringe(a,m,2)[...,:3],m*255]),(1.08,1.02,.8),1.2,1.16,6); save(C+'sun.png',b); print('centre',cx,cy,'R',R)
    q=src('research/raw/cosmos/miracles_gold_ring.jpg',(1430,0,2230,780)); g=cv2.GaussianBlur(q[...,:3],(0,0),1.); m=np.clip((g[...,0]-g[...,2]-14)/40,0,1); k=(m>.5).astype(np.uint8); ys,xs=np.where(k); cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2; Rr=(xs.max()-xs.min())/2; yy,xx=np.mgrid[0:780,0:800].astype(np.float32); r=np.hypot(xx-cx,yy-cy); print('ring',cx,cy,Rr,ys.min(),ys.max()); np.save(sys.argv[-1]+'/r.npy',np.array([cx,cy,Rr])); inner=r<Rr*.72; mr=m*(~inner); save(C+'_ring0.png',np.dstack([q[...,:3],mr*255])); mm=m*(r<Rr*.6); save(C+'_rays0.png',np.dstack([q[...,:3],mm*255]))
def suns():
    a=src(C+'sun.png'); a[...,:3]=cv2.GaussianBlur(a[...,:3],(0,0),1.); a=grade(a,(1.02,.97,.9),1.02,1.1,2)
    ds=cv2.distanceTransform((a[...,3]>128).astype(np.uint8),cv2.DIST_L2,5); ink=np.clip(1-np.abs(ds-1.8)/2.,0,1)[...,None]*.5; a[...,:3]=a[...,:3]*(1-ink)+np.array([150,74,14])*ink
    def heal(b,cx,cy,rx,ry,dx=0,dy=0):
        M=np.zeros(b.shape[:2],np.uint8); cv2.ellipse(M,(cx,cy),(rx,ry),0,0,360,255,-1); c=np.clip(b[...,:3],0,255).astype(np.uint8); q=cv2.inpaint(c,M,7,cv2.INPAINT_TELEA).astype(np.float32); q=cv2.GaussianBlur(q,(0,0),5); q=q+(noise(b.shape[0],b.shape[1],3,cx)[...,None]*5+noise(b.shape[0],b.shape[1],14,cy)[...,None]*4); m=cv2.GaussianBlur(cv2.erode(M,np.ones((5,5)))/255.,(0,0),3)[...,None]; b[...,:3]=b[...,:3]*(1-m)+q*m; return b
    a=heal(a,264,264,13,13,-60,0); a=heal(a,146,291,8,9,30,0); a=heal(a,247,156,6,8,-20,0)
    def stroke(b,pts,wd,col=(136,44,10),al=.9):
        z=np.zeros((b.shape[0]*4,b.shape[1]*4),np.uint8); P2=np.array(pts,float); t=np.linspace(0,1,60)[:,None]; q=(1-t)**2*P2[0]+2*t*(1-t)*P2[1]+t*t*P2[2]
        for i,(x,y) in enumerate(q): cv2.circle(z,(int(x*4),int(y*4)),max(1,int(4*wd*(.35+.65*np.sin(np.pi*i/59)))),255,-1)
        m=cv2.resize(z,(b.shape[1],b.shape[0]),interpolation=cv2.INTER_AREA)[...,None]/255.*al; b[...,:3]=b[...,:3]*(1-m)+np.array(col)*m; return b
    save(C+'sun_awake.png',a)
    b=a.copy(); b=heal(b,204,216,46,30,0,60); b=heal(b,350,212,40,28,-10,72)        # asleep: lids down
    for x0,x1,y,s in((162,240,212,1),(312,390,210,1)):
        b=stroke(b,[(x0,y),((x0+x1)/2,y+34),(x1,y-2)],3.4)
        for k in(.2,.4,.6,.8): X=x0+(x1-x0)*k; Y=y+34*2*k*(1-k)-2*k; b=stroke(b,[(X,Y),(X+(k-.5)*6,Y+6),(X+(k-.5)*16,Y+12)],1.6)
    save(C+'sun_asleep.png',b)
    b=a.copy(); b=heal(b,288,388,86,30,0,-150)       # happy: a smile instead of the sour mouth
    b=stroke(b,[(212,366),(284,424),(356,362)],5.,(150,44,10)); b=stroke(b,[(200,372),(208,360),(220,358)],2.6); b=stroke(b,[(348,354),(360,356),(368,368)],2.6); b=stroke(b,[(246,404),(284,428),(326,402)],3.,(196,96,20),.7); save(C+'sun_happy.png',b)
    look(sys.argv[-1]+'/suns.jpg',C+'sun_asleep.png',C+'sun_awake.png',C+'sun_happy.png',H=560,bg=(60,110,180))
    r=src(C+'_ring0.png'); m=r[...,3]/255; r=grade(np.dstack([defringe(r,m,2)[...,:3],r[...,3]]),(1.12,1.0,.62),1.12,1.3,10); save(C+'ring.png',r)
def ground():
    """the washed ochre ground of the manna page itself, from the clean places between the feet"""
    Wd=4200; H=520; q=lambda seed,wins=((1268,1452),(1530,1890),(2420,2636)):quilt(W+'manna.jpg',list(wins),2836,3142,Wd/1.7,ov=70,seed=seed); A=cv2.resize(q(11),(Wd,H),interpolation=cv2.INTER_CUBIC); B=cv2.resize(q(29),(Wd,H),interpolation=cv2.INTER_CUBIC); B=B[:,::-1]
    m=cv2.GaussianBlur(np.clip(noise(H,Wd,240,6)*1.3+.5,0,1),(0,0),10)[...,None]; c=A[...,:3]*(1-m)+B[...,:3]*m; lo=cv2.GaussianBlur(c,(0,0),130); v=np.linspace(0,1,H)[:,None,None]; o=(c-lo)*1.0+(lo*.45+np.array([224,196,134])*.55); d=np.clip(1-v*2.1,0,1)**1.3; o=o*(1-d*.34)+np.array([140,102,38])*d*.34; o=o*(1+noise(H,Wd,420,8)[...,None]*.05)
    yy,xx=np.mgrid[0:H,0:Wd].astype(np.float32); top=26+noise(1,Wd,190,4)[0][None]*13+noise(1,Wd,60,5)[0][None]*4; m=np.clip((yy-top)/2.5+.5,0,1); d=np.clip(1-np.abs(yy-top-5)/7,0,1)[...,None]*.6; o=o*(1-d)+np.array([62,48,26])*d; o=o+(o-cv2.GaussianBlur(o,(0,0),2.4))*.55+(o-cv2.GaussianBlur(o,(0,0),9))*.45; gr=np.random.RandomState(8).normal(0,1,(H,Wd)).astype(np.float32); gr=cv2.GaussianBlur(gr,(0,0),1.4)*2.; o=o*(1+.010*gr[...,None]); save(P+'ground.png',np.dstack([np.clip(o,0,255),m*255]).astype(np.float32))
def tub():
    a=src(C+'tub.png'); h,w=a.shape[:2]; X0=np.mgrid[0:h,0:w][1]; Y,X=np.mgrid[0:h,0:w].astype(np.float32); a[...,3]*=np.clip((478-(Y-200)*.03-X)/2+.5,0,1)
    B=src('assets/cut/s02/beam.png')[14:52,40:840,:3]; tx=np.concatenate([cv2.resize(np.roll(B,k*137,1)*(1+.07*(-1)**k),(520,76)) for k in range(5)],0); tx=tx/np.array([150,120,92])*np.array([176,132,78]); cx,cy,rx,ry,an=238.,176.,236.,158.,.10; U=((X-cx)*np.cos(an)+(Y-cy)*np.sin(an))/rx; V=(-(X-cx)*np.sin(an)+(Y-cy)*np.cos(an))/ry; o=a.copy()
    def disc(dy,mul,o):
        v=V-dy/ry; r=np.sqrt(U*U+v*v); m=np.clip((1-r)*rx/2+.5,0,1); t=cv2.remap(np.clip(tx,0,255).astype(np.float32),((U*.5+.5)*(tx.shape[1]-2)).astype(np.float32),((v*.5+.5)*(tx.shape[0]-2)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)*mul; e=(np.clip(1-np.abs((1-r)*rx-3)/3.4,0,1)*.8)[...,None]; t=t*(1-e)+np.array([72,52,22])*e; al=o[...,3:]/255; n=m[...,None]; o[...,:3]=t*n+o[...,:3]*(1-n); o[...,3:]=255*(n+al*(1-n)); return o
    o=disc(17,.66,o); o=disc(0,1.,o); o=grade(o,(1.04,1.,.92),1.12,1.1,0); o,_=addrim(o,3,3); save(C+'tub_lid.png',o)
def roof():
    F=src('assets/plates/s02/house_done.png'); H=src('assets/plates/s02/house_half.png'); R=[(112,410),(140,358),(200,283),(300,178),(384,78),(405,72),(480,92),(640,116),(800,124),(894,124),(934,190),(905,300),(852,395),(845,430),(692,436),(764,549),(536,549),(490,472),(445,332),(434,246),(240,257),(190,312),(136,406)]
    m=poly(F.shape,R,.8); g=F.copy(); g[...,3]*=m; g,_=addrim(g,3,4); save(C+'roof.png',g)       # same frame + pad 10
    b=F.copy(); mw=cv2.dilate(m,np.ones((9,9),np.uint8)); mw[405:,:]=m[405:,:]; mw[:,430:]=np.where(np.mgrid[0:m.shape[0],0:m.shape[1]][0][:,430:]<135,mw[:,430:],m[:,430:]); k=specks(F[...,3]/255*(1-mw),4000); inn=poly(F.shape,[(426,262),(506,470),(526,556),(770,556),(700,440),(862,436),(870,398),(600,366),(480,345)],1.); wall=grade(src('assets/plates/s02/house_done.png'),(.42,.36,.34),.8,1.,0); w2=np.roll(wall[...,:3],-260,0); al=np.maximum(k,inn); b[...,:3]=np.where(k[...,None]>.5,F[...,:3],w2); b[...,3]=al*255; save(C+'house_bald.png',b)
    look(sys.argv[-1]+'/roof.jpg',C+'roof.png',C+'house_bald.png',C+'tub_lid.png',H=560)
def loggia():
    s='research/raw/architecture/palace_getty_samson.jpg'; u=src(C+'loggia.png'); ox,oy=392,4097; tp=[(x-ox,y-oy) for x,y in [(1352,4085),(1337,4190),(1292,4330),(1217,4430),(1132,4500),(1052,4550),(952,4600),(880,4628),(700,4645),(528,4655),(350,4800),(350,5300),(2200,5300),(2200,4640),(1900,4640),(1788,4612),(1690,4590),(1590,4520),(1500,4425),(1432,4312),(1388,4180),(1370,4085)]]; u[...,3]*=poly(u.shape,tp,.8); H=2360; W2=u.shape[1]; o=np.zeros((H,W2,4),np.float32); dk=src(s,(710,5330,890,6150)); dk=cv2.resize(np.concatenate([dk,dk[:,::-1]]*5,1),(1520,1100)); o[1040:2140,150:1670]=dk; fl=src(s,(720,6190,900,6330)); fl=cv2.resize(np.concatenate([fl,fl[:,::-1]]*5,1),(1520,190)); o[2050:2240,150:1670]=fl
    c=src(s,(490,5080,740,6460)); g=cv2.GaussianBlur(c[...,:3],(0,0),1.2); red=np.clip((g[...,0]-np.maximum(g[...,1],g[...,2]*1.0)-18)/22,0,1); mm=np.clip(np.maximum(red,(g.min(-1)>120)*1.),0,1); mm=cv2.morphologyEx((mm>.5).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((23,23),np.uint8)); mm[1150:1230,:110]=0; mm[1150:1230,200:]=0; n,l,st,_=cv2.connectedComponentsWithStats(mm); mm=(l==1+st[1:,4].argmax()).astype(np.float32); mm=cv2.GaussianBlur(cv2.dilate(mm,np.ones((5,5))),(0,0),1.2)
    for cx,yy in((612,5080),(1000,5130),(1755,5125),(2040,5085)):
        x=int(cx-ox-120); y=yy-oy; h=min(1380,H-y); x1=min(x+250,W2); q=mm[:h,:x1-x,None]; a=o[y:y+h,x:x1]; al=a[...,3:]/255; a[...,:3]=c[:h,:x1-x,:3]*q+a[...,:3]*(1-q); a[...,3:]=255*(q+al*(1-q))
    al=u[...,3:]/255; h=u.shape[0]; o[:h,:,:3]=u[...,:3]*al+o[:h,:,:3]*(1-al); o[:h,:,3:]=255*(al+o[:h,:,3:]/255*(1-al)); o=grade(o,(1.03,1.0,.98),1.08,1.06,8); save(C+'palace.png',o,scale=.5); look(sys.argv[-1]+'/palace.jpg',C+'palace.png',P+'ground.png',P+'sky.png',P+'cloud0.png',P+'cloud.png',H=700)
def town():
    for n,h,g in(('hut',900,((1.05,1.03,1.0),1.12,1.08,10)),('gate',1250,((1.03,1.,.98),1.08,1.06,8)),('chapel',1150,((1.05,1.03,1.02),1.15,1.12,16)),('tree',800,((1.05,1.08,.95),1.35,1.1,22)),('wood',1100,((.8,.85,.85),1.,1.05,-6))):
        a=src(C+n+'.png'); m=a[...,3]/255; m=cv2.erode(m,np.ones((3,3),np.uint8)); a=np.dstack([defringe(a,m,2)[...,:3],m*255]); a=grade(a,*g); save(P+n+'.png',a,scale=h/a.shape[0])
def disc():
    """the sun without its face, for a halo: gold of its own forehead and rim, tooled with rings"""
    a=src(C+'sun_happy.png'); h,w=a.shape[:2]; cx,cy=265.,278.; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); r=np.hypot(xx-cx,yy-cy); th=np.arctan2(yy-cy,xx-cx); q=src(C+'ring.png'); rng=np.random.RandomState(3)
    pol=rng.normal(0,1,(260,1440)).astype(np.float32); pol=np.concatenate([pol[:,-200:],pol,pol[:,:200]],1); st=cv2.GaussianBlur(pol,(0,0),sigmaX=2.2,sigmaY=13); st=st/st.std()+.8*(lambda q:q/q.std())(cv2.GaussianBlur(pol,(0,0),sigmaX=9,sigmaY=5)); st=cv2.remap(st.astype(np.float32),(np.mod(th/(2*np.pi),1)*1440+200).astype(np.float32),np.clip(r,0,259).astype(np.float32),cv2.INTER_LINEAR); big=np.clip(st,-2.5,2.5)[...,None]*np.array([5,11,9])*np.clip((r-14)/60,0,1)[...,None]
    u=np.clip(r/200,0,1)[...,None]; base=np.array([246,196,74])*(1-u**2)+np.array([222,146,34])*u**2; ray=(.5+.5*np.sin(th*48))**2; t=base+big*1.1+ray[...,None]*np.clip((r-60)/120,0,1)[...,None]*np.array([16,12,6])+noise(h,w,40,8)[...,None]*8
    for R0,k in((196,.55),(186,.35),(120,.28),(60,.22)): d=(np.clip(1-np.abs(r-R0)/2.2,0,1)*k)[...,None]; t=t*(1-d)+np.array([128,64,14])*d
    dots=((np.mod(th*32/np.pi,1)-.5)*np.pi/32*191)**2+(r-191)**2; d=(np.clip(1.6-np.sqrt(dots)/2.,0,1)*.6*(np.abs(r-191)<4.5))[...,None]; t=t*(1-d)+np.array([110,54,12])*d
    m=np.clip((203-r)/3+.5,0,1)[...,None]; o=a.copy(); o[...,:3]=t*m+a[...,:3]*(1-m); save(C+'sun_disc.png',o); look(sys.argv[-1]+'/disc.jpg',C+'sun_disc.png',C+'sun_happy.png',P+'ground.png',H=560)
if __name__=='__main__':
    for s in sys.argv[1:]:
        if s in globals() and callable(globals()[s]): globals()[s]()
