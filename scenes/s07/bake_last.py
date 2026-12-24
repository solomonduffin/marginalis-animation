"""THE LAST ROUND: the emperor sits. Two knees (King Avenir's own drawn knee, twice, the second one turned and redrawn), hips and valley in his wash and pen, the folds run
unbroken from the knees into the train; his green tasselled cushion under him; the pale paper of cap, ribbons and Marotte aged. Source: throne_getty_josaphat_avenir (Getty Ms. Ludwig XV 9, CC0).
bake_last.py [train] [cushion] [aged]"""
import sys; sys.path.insert(0,'scenes/s07'); from bake_r1 import *
V0X,V0Y=max(0,OX-300),OY-300                                                   # origin of my look-up picture (.4 of the scan): view (x,y) -> scan V0+2.5*(x,y)
def scan(x0,y0,x1,y1): return crop(AV,int(V0X+2.5*x0),int(V0Y+2.5*y0),int(V0X+2.5*x1),int(V0Y+2.5*y1))
def train():
    k=2; W,H,Y0=860,1820,0; w,h=W*k,H*k; X=(np.arange(w)/k-W/2)[None].astype(np.float32); Y=(np.arange(h)/k+Y0)[:,None].astype(np.float32); kk=2*.44; r=np.random.RandomState(5); YB=690.
    P=lambda x,y:((x+W/2)*k,(y-Y0)*k); Q=lambda L:[P(a,b) for a,b in L]; XX,YY=np.broadcast_to(X,(h,w)),np.broadcast_to(Y,(h,w))
    ws=np.zeros((h,w),np.float32); p=np.zeros((h,w),np.float32); T=lambda L,a,b,m=None:tongue(ws,Q(L),a*k,b*k,None if m is None else m*k); I=lambda L,s,b=5.8:pen(p,Q(L),b,s)
    _y=np.arange(-100,1921,2.); _h=blur(np.interp(_y,[0,150,205,250,300,360,430,540,YB,1000,1400,1600,1820],[112,122,150,210,258,290,300,300,298,306,330,346,366])[None].astype(np.float32),11)[0]; hw=lambda y:np.interp(y,_y,_h); cx=lambda y:0*np.asarray(y,np.float32); wob=lambda y:(.075*np.sin((y-YB)/250.)+.03*np.sin((y-YB)/83.))*np.clip((y-YB)/160,0,1); fx=lambda u,y:cx(y)+hw(y)*(u+wob(y)*(1-u*u))
    # --- the thighs come towards us: the cloth is drawn from the belt over them to the knees, dark where it dives between and beside them
    for s in(-1,1):
        T([(s*96,-10),(s*100,90),(s*112,200)],150,80,64)                              # the lining behind his back, dark
        T([(s*92,196),(s*150,232),(s*226,292),(s*268,372)],10,30,34); T([(s*70,206),(s*112,240),(s*158,282)],4,10,20)
        I([(s*104,200),(s*166,238),(s*236,300),(s*272,380)],1+s); I([(s*78,208),(s*122,246),(s*170,284)],3+s)
        T([(s*282,360),(s*288,460),(s*286,580),(s*284,YB+30)],14,30,34); I([(s*272,400),(s*270,500),(s*276,600),(s*274,YB+10)],8+s)
    T([(4,470),(6,560),(2,630),(0,YB+20)],20,70,96)                                # the valley between the knees: the cloth hangs from one knee to the other in deep bows, below them it is dark
    for y,d,b in((232,44,13),(272,66,20),(318,86,26),(366,104,34),(420,116,46)):
        g=np.linspace(-1,1,9); T([(4+v*(74+.10*(y-232)),y+d*(1-abs(v)**2.2)+b*.45) for v in g],1,1,b)
    lt=ss(.25,.7,fbm(h,w,150,3,2,4.))*.4
    # --- the two knees, each as he drew it
    A=scan(352,570,716,1080); ah,aw=A.shape[:2]; raw=[]; mk=[]
    KN=[(-168,322,.318,-6.,False),(176,298,.330,5.,True)]; VX0,VY0=352,570
    OUT=[(368,1072),(364,940),(369,840),(380,752),(398,684),(424,636),(462,604),(505,590),(548,588),(590,600),(624,628),(645,684),(662,760),(680,850),(692,940),(698,1072)]; CXK=527
    for ox,oy,sc,rt,fl in KN:
        # canvas pixel -> scan-patch pixel
        a=math.radians(rt); s=1/(sc*k)*1.0; M=np.array([[math.cos(a)*s*(-1 if fl else 1),math.sin(a)*s*(-1 if fl else 1)],[-math.sin(a)*s,math.cos(a)*s]]); cpx,cpy=P(ox,oy); sx,sy=(CXK-VX0)*2.5,(588-VY0)*2.5; tr=np.array([sx,sy])-M@np.array([cpx,cpy]); Mi=np.dstack([M,tr[:,None]])[0] if False else np.column_stack([M,tr]).astype(np.float32)
        raw.append(np.clip(cv2.warpAffine(cv2.GaussianBlur(A,(0,0),.7),Mi,(w,h),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),0,1)); F=np.linalg.inv(np.vstack([Mi,[0,0,1]])); O=[tuple((F@np.array([(x-VX0)*2.5,(y-VY0)*2.5,1.]))[:2]) for x,y in OUT]; mk.append((fill(h,w,O),O))
    base=cloth(h,w,ws,kk,21,light=lt); over(base,PEN,blur(p,.7)); comp=base.copy(); wk=[]
    for i,(m,O) in enumerate(mk):
        dk=np.zeros((h,w),np.float32); arc=[O[j] for j in range(3,13)]; tongue(dk,[(a+0,b-7*k) for a,b in arc],10*k,14*k,20*k); dk=ss(.35,.65,blur(dk,3)+(fbm(h,w,9,60+i,3,2.4)-.5)*.6); over(comp,(MID*.5+DEEP*.5)*grain(h,w,kk,40+i),dk*.92)       # the dark behind the round of the knee, with an edge
        R_=raw[i]; 
        if i==1: z=np.zeros((h,w),np.float32); tongue(z,[P(206,392),P(212,500),P(200,640),P(192,YB+30)],3*k,24*k,20*k); zz=ss(.36,.6,blur(z,3)+(fbm(h,w,8,71,3,2.6)-.5)*.6); over(R_,MID*grain(h,w,kk,33),zz*.95); z=np.zeros((h,w),np.float32); pen(z,[P(200,400),P(205,500),P(193,640),P(185,YB+20)],5.6,77); over(R_,PEN,blur(z,.7))
        m2=blur(m,.8)[...,None]; comp=comp*(1-m2)+R_*m2; z=np.zeros((h,w),np.float32); pen(z,O[1:-1],6.2,90+i); over(comp,PEN,blur(z,.7)*.95)
        # two short lines of tension at the round of the knee, as he sets them
        z=np.zeros((h,w),np.float32); ox,oy=KN[i][:2]; [pen(z,[P(ox+dx,oy+16),P(ox+dx*1.35,oy+44)],4.2,i*7+j) for j,dx in enumerate((-46,-34,40))]; over(comp,PEN,blur(z,.7)*.8)
    # cloth hangs from knee to knee
    z=np.zeros((h,w),np.float32)
    for j,(y,d) in enumerate(((232,44),(272,66),(318,86),(366,104),(420,116))): g_=np.linspace(-1,1,9); pen(z,Q([(4+v*(74+.10*(y-232)),y+d*(1-abs(v)**2.2)) for v in g_]),5.6,120+j)
    kn=np.maximum(blur(mk[0][0],1.),blur(mk[1][0],1.)); over(comp,PEN,blur(z,.7)*.95*(1-kn))
    z=np.zeros((h,w),np.float32); tongue(z,[P(4,500),P(5,560),P(2,620),P(0,YB+40)],20*k,60*k,56*k); z=ss(.36,.6,blur(z,3)+(fbm(h,w,8,75,3,2.6)-.5)*.6); over(comp,(MID*.45+DEEP*.55)*grain(h,w,kk,34),z*.95); z=np.zeros((h,w),np.float32); pen(z,Q([(3,512),(8,570),(4,640),(6,YB+30)]),5.8,81); pen(z,Q([(-24,540),(-28,610),(-26,YB+20)]),5.,82); over(comp,PEN,blur(z,.7))
    # --- where the knees' folds run on into the train: read his dark bands on the handover row, continue each with the same width
    iy=int((YB-Y0)*k); row=comp[iy-24:iy-4].mean(0); g=blur(row[None,:,1].astype(np.float32),2.5)[0]; dk=g<.34; xs=np.arange(w)/k-W/2; HB=float(hw(YB)); bands=[]; i=0
    while i<w:
        if dk[i] and abs(xs[i])<HB:
            j=i
            while j<w-1 and dk[j]: j+=1
            if (j-i)/k>5: bands.append(((xs[i]+xs[j-1])/2,(j-i)/k))
            i=j
        i+=1
    gl=blur(row[None,:,0].astype(np.float32),1.6)[0]; ref=blur(gl[None],9)[0]; pk=[i for i in range(12,w-12) if gl[i]==gl[i-10:i+11].min() and gl[i]<.46 and gl[i]<ref[i]*.86 and abs(xs[i])<HB-6]; print('pens',[round(float(xs[i])) for i in pk])
    print('bands',[(round(a),round(b)) for a,b in bands]); ws=np.zeros((h,w),np.float32); p=np.zeros((h,w),np.float32)
    def fold(u,y0,y1,b0,b1,bm,s,side=1,line=True):
        ys=np.linspace(y0,y1,max(4,int((y1-y0)/110))); du=np.cumsum(r.randn(len(ys))*.008); du-=du[0]; du[ys<YB+20]=0; pts=[P(float(fx(u+d,y)),float(y)) for d,y in zip(du,ys)]; tongue(ws,pts,b0*k/.35 if b0>5 else b0*k,b1*k,bm*k)
        if line: t=np.linspace(0,1,len(ys)); wd=np.interp(t,[0,.45,1],[b0,bm,b1]); pen(p,[(a+side*v*k*.42,b) for (a,b),v in zip(pts,wd)],5.6,s)
    n=0
    for x,b in bands: b_=min(b,60); fold(x/HB,YB-60,r.uniform(1000,1550),b_,3,b_*r.uniform(.8,1.15),n,1 if n%2 else -1,False); n+=1
    for i in pk: u=float(xs[i])/HB; ys=np.linspace(YB-60,r.uniform(980,1560),7); du=np.cumsum(r.randn(7)*.008); du-=du[0]; du[:2]=0; pen(p,[P(float(fx(u+d,y)),float(y)) for d,y in zip(du,ys)],5.6,300+i)
    for j in range(26):
        u=-.92+1.84*((j*.618)%1); y0=r.uniform(790,1450); y1=min(1800,y0+r.uniform(380,800)); fold(u,y0,y1,2,r.uniform(12,34) if y1>1750 else 3,r.uniform(20,46),100+j,1 if j%2 else -1,j%5!=4)
    for j in range(12): u=-.9+1.8*(j+.5)/12+r.uniform(-.04,.04); fold(u,1430+r.uniform(-60,60),1810,2,40,22,200+j,1 if j%2 else -1)
    c=cloth(h,w,ws,kk,21,light=lt); over(c,PEN,blur(p,.7))
    t=ss(.44,.56,(Y-YB)/110+.5+(fbm(h,w,46,31,3,3.)-.5)*1.3+.0*X); c=comp*(1-t[...,None])+c*t[...,None]; c=grade(c)
    # --- outline, ermine and hem as before; the sides now run without a step
    lx,rx=-hw(Y)+hw(Y)*0,hw(Y); hem=1770+22*np.sin(X/41.)+10*np.sin(X/17.); er=ermine(h,w,6,kk); inn=ss(-.6,.6,X-lx)*ss(-.6,.6,rx-X); hb=hem-84+6*np.sin(X/29.); inn=(inn*ss(-.6,.6,hb-Y)).astype(np.float32)
    ol=np.interp(Y,[0,100,180,300,430,620,900,1820],[-150,-196,-250,-306,-336,-338,-338,-410]); or_=np.interp(Y,[0,100,180,300,430,620,900,1820],[150,196,254,312,340,340,338,410]); ol=blur(ol.astype(np.float32),28*k)+4*np.sin(Y/31.); or_=blur(or_.astype(np.float32),28*k)+4*np.sin(Y/37.+1); out=(ss(-.6,.6,X-ol)*ss(-.6,.6,or_-X)*ss(-.6,.6,hem-Y)).astype(np.float32); inn=inn*out
    tl=np.zeros((h,w),np.float32); hs=np.zeros((h,w),np.float32)
    for s in (-1,1):
        y=40.
        while y<1690: b=np.interp(y,Y[:,0],(ol if s<0 else or_)[:,0]); a_=s*float(hw(y)); e=(b+a_)/2+r.randn()*2; (tail(tl,*P(e,y),7.6*k*.62,r.randn()*12+s*4) if abs(b-a_)>16 else None); pen(hs,[P(e+s*r.uniform(4,9),y+22),P(e+s*r.uniform(4,9),y+34)],2.4,int(y)); y+=r.uniform(34,46)
    for x in np.arange(-370,371,27): tail(tl,*P(x+r.randn()*4,1770+22*math.sin(x/41.)-(26 if int(x/27+20)%2 else 56)),7.6*k*.62,r.randn()*12)
    over(er,PEN,hs*.5); over(er,PEN,blur(tl,.7)); m=inn[...,None]; c=er*(1-m)+c*m
    def edge(a): b=(a>.5).astype(np.uint8); return cv2.distanceTransform(b,cv2.DIST_L2,5)+cv2.distanceTransform(1-b,cv2.DIST_L2,5)
    nz=fbm(h,w,30,51)*2.2; over(c,PEN,(1-ss(1.8+nz,3.2+nz,edge(inn)))*(out>.3))
    al=np.maximum(out,inn)*ss(0,12,Y+0*X); d=cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5); over(c,PEN,ss(3,4.5,d)*(1-ss(8,10,d))*ss(0,2,al*2)); over(c,np.array([.84,.75,.58],np.float32),1-ss(2,4,d)); wr(C+'train_last.png',c,al)
def cushion():
    """his own green bolster with its tassel, laid on its side: the tassel to the left, the outline on top"""
    a=scan(132,600,300,1064); a=cv2.rotate(np.ascontiguousarray(a),cv2.ROTATE_90_CLOCKWISE); h,w=a.shape[:2]; q=lambda L:[(x/.8,y/.8) for x,y in L]
    body=fill(h,w,q([(246,200),(262,152),(300,126),(380,99),(450,77),(530,58),(640,46),(760,46),(800,60),(800,230),(690,244),(550,262),(420,276),(300,277),(256,262)]))
    tas=fill(h,w,q([(258,190),(226,160),(216,118),(196,94),(150,92),(110,98),(72,110),(42,124),(24,180),(36,205),(34,240),(38,272),(110,308),(200,300),(252,284),(262,240)])); mx,mn=a.max(-1),a.min(-1); vel=cv2.medianBlur((((mn/np.maximum(mx,.05)>.62)&(mx>.66))*255).astype(np.uint8),9)>127
    n,l,st,_=cv2.connectedComponentsWithStats((vel&(tas>.5)).astype(np.uint8)); big=np.isin(l,[i for i in range(1,n) if st[i,4]>900 and st[i,1]<150]); tas=tas*(1-blur(big.astype(np.float32),1.2)); m=np.maximum(body,tas); m=ss(.35,.65,blur(m,2.)); g=np.clip(a*np.array([.92,.80,.60],np.float32),0,1)
    d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); yy,xx=np.mgrid[:h,:w].astype(np.float32); lo=ss(.42,.66,yy/h+(fbm(h,w,26,4,3)-.5)*.35)[...,None]*(xx>240/.8)[...,None]; g=g*(1-lo*.50); over(g,PEN,(1-ss(5,8,d))); z=np.zeros((h,w),np.float32); pen(z,q([(250,200),(256,236),(252,268)]),8,3); pen(z,q([(300,240),(420,246),(560,232),(700,214)]),7,4); over(g,PEN,blur(z,.7)*m*.9); wr(C+'cushion.png',g[:, :int(800/.8)],m[:, :int(800/.8)])
def aged():
    """the pale bare paper round cap, ribbons, ear and Marotte becomes old brown paper; the drawing itself is untouched"""
    import shutil
    def age(src_,dst,r_):
        a=rgba(src_); rgb,al=a[...,:3],a[...,3]; mx,mn=rgb.max(-1),rgb.min(-1); pale=((mn/np.maximum(mx,.05)>.66)&(mx>.60)&(al>.4)).astype(np.uint8); pale=cv2.morphologyEx(pale,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(pale); d=cv2.distanceTransform((np.pad(al,1)>.4).astype(np.uint8),cv2.DIST_L2,5)[1:-1,1:-1]; near=np.unique(l[(d<r_)&(pale>0)]); m=np.isin(l,near[near>0]).astype(np.float32); m=blur(cv2.dilate(m,np.ones((3,3),np.uint8)),1.); t=rgb*np.array([.66,.52,.36],np.float32); wr(dst,rgb*(1-m[...,None])+t*m[...,None],al); return float(m.mean())
    src_='assets/cut/fool/marotte/'; dst=C+'marotte_aged/'; os.makedirs(dst,exist_ok=True); rj=json.load(open(src_+'rig.json',encoding='utf-8'))
    for n,p in rj['parts'].items():
        if n in('head','crest','earL','earR'): print(n,age(src_+p['img'],dst+p['img'],8))
        else: p['img']='../../fool/marotte/'+p['img']
        if 'faces' in p: p['faces']={a:'../../fool/marotte/'+b for a,b in p['faces'].items()}
    json.dump(rj,open(dst+'rig.json','w',encoding='utf-8')); rj=json.load(open(K2+'rig.json',encoding='utf-8')); os.makedirs(K2+'aged',exist_ok=True)
    for n in('earL','earR','tasL','tasR','crest'): f=os.path.basename(rj['parts'][n]['img']); print(n,age('assets/cut/fool/motley/'+f,K2+'aged/'+f,8)); rj['parts'][n]['img']='aged/'+f
    json.dump(rj,open(K2+'rig.json','w',encoding='utf-8'))
def planks():
    """the small dark stamps on the planks looked like a line of script: painted over with plain long grain"""
    for i in range(5):
        a=rgba(f'{PL}plat{i}.png'); rgb,al=a[...,:3],a[...,3]; g=blur(rgb,.8); hue=g[...,1]/np.maximum(g[...,0],.03); lum=g.mean(-1); ink=(lum<.15)&(al>.5); inkd=cv2.dilate(ink.astype(np.uint8),np.ones((3,3),np.uint8))>0; w0=((al>.9)&~inkd).astype(np.float32); bs=cv2.GaussianBlur(lum*w0,(0,0),40,sigmaY=8)/np.maximum(cv2.GaussianBlur(w0,(0,0),40,sigmaY=8),.02); ol=((hue>.625)&(lum<bs*.93)&(w0>0)).astype(np.uint8); ol=cv2.morphologyEx(ol,cv2.MORPH_OPEN,np.ones((2,3),np.uint8)); ol=cv2.dilate(ol,np.ones((5,7),np.uint8)); ol[inkd]=0; br=(hue<.615)&(w0>0); ol[br]=0
        ok=((ol==0)&(~ink)&(al>.9)).astype(np.float32); K_=lambda z:cv2.GaussianBlur(z,(0,0),26,sigmaY=7); f=K_(rgb*ok[...,None])/np.maximum(K_(ok),.02)[...,None]; h,w=al.shape; f=f*(.93+.14*fbm(h,w,60,i+3,3,.06)[...,None]); m=blur(ol.astype(np.float32),1.)[...,None]; print(i,float(ol.mean())); wr(f'{PL}plat{i}_l.png',rgb*(1-m)+f*m,al)
if __name__=='__main__':
    for n in (sys.argv[1:] or ['train','cushion','aged','planks']): globals()[n]()
    SP='out/tmp/s07last/'; os.makedirs(SP,exist_ok=True)
    def show(f,k): a=cv2.imread(f,-1); A=a[...,3:]/255.; b=(a[...,:3]*A+np.array([170,150,140])*(1-A)).astype(np.uint8); return cv2.resize(b,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
    cv2.imwrite(SP+'train.png',show(C+'train_last.png',.5)[:1100]); 
    if os.path.exists(C+'cushion.png'): cv2.imwrite(SP+'cushion.png',show(C+'cushion.png',.8))
