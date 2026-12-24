"""Step 4: better extensions (thatch and sky set in as shifted pieces of themselves, then healed), even tones in the yard. empty3 -> empty4"""
import cv2,numpy as np,sys,time
sys.argv=[sys.argv[0],'none']; sys.path.insert(0,'scenes/s23'); exec(open('scenes/s23/bake3.py',encoding='utf-8').read().split("part=sys.argv")[0])
E3=cv2.imread(W+'empty3.png'); LM=cv2.imread(W+'empty1.png'); cur=E3.copy(); new=np.zeros((H,Wd),bool); rng=np.random.RandomState(5)
def shift(img,dx,dy): return cv2.warpAffine(img,np.float32([[1,0,dx],[0,1,dy]]),(Wd,H),borderMode=cv2.BORDER_REFLECT)
def put(m,img): cur[m]=img[m]; new[m]=1
# thatch: pieces moved along the slope of the gable
m=outm&roofL&~hip&(Y<352); put(m,shift(E3,150,-192)); m2=m&(Y<172); put(m2,shift(E3,260,-333))
m=outm&roofL&(X<214); put(m,shift(E3,-190,40)); m=outm&hip&(Y<352); put(m,shift(E3,-62,-160)); m=outm&(X<214)&(Y>=700)&(Y<900)&(shed|roofL); put(m,shift(E3,-150,8)); m=outm&shed&(Y>=890); put(m,shift(E3,-150,150)); m=outm&shed&(Y>=1040); put(m,shift(E3,-172,196))
m=outm&(X<214)&under; new[m]=0
# right gable: thatch band and plaster
m=outm&rroof; put(m,shift(E3,92,-165)); 
for k in range(4): m=outm&rwall&(Y<234-44*k)&(Y>=234-44*(k+1)); put(m,shift(E3,(0,18,-12,30)[k]+0,-162-44*k)); put(m&(X>2942),shift(E3,(60,-90,95,-60)[k],-162-44*k))
rg=I([(2790,1192),(3160,1192),(3160,1700),(2760,1700)])&((X>2942)|(cv2.dilate(alpha('womR'),np.ones((25,25)))>0)); lab[rg]=1; m=rg; put(m,shift(E3,1760,330)); put(m&(Y>1600),shift(E3,1740,520))
m=(X>2942)&(Y>1600)&(Y<1766); lab[m]=1; put(m,shift(E3,1000,0)); put(m&(X>3040),shift(E3,1100,0))
# sky: gradient + the painter's own streaks
sk=(lab==30)&outm; ks=(sky&inn&(bm==0)).astype(np.float32); gradI=np.repeat(grad[:,None],Wd,1).astype(np.float32); d=(g.astype(np.float32)-gradI)
def spread(d,known,sig=(20,50,120,260),q=6):
    sz=(Wd//q,H//q); kn=cv2.resize(known.astype(np.float32),sz,interpolation=cv2.INTER_AREA); dk=cv2.resize(d.astype(np.float32)*known[...,None].astype(np.float32),sz,interpolation=cv2.INTER_AREA); o=np.zeros_like(dk); w=np.zeros_like(kn)
    for s in sig: k=cv2.GaussianBlur(kn,(0,0),s/q); z=cv2.GaussianBlur(dk,(0,0),s/q)/np.maximum(k,1e-6)[...,None]; a=np.clip(k*(40 if s<=sig[0] else 400),0,1)*(1-w) if len(sig)>4 else np.clip(k*3,0,1)*(1-w); o+=z*a[...,None]; w+=a
    return cv2.resize(o/np.maximum(w,1e-3)[...,None],(Wd,H),interpolation=cv2.INTER_CUBIC)
lf=spread(d,ks); hf=d-cv2.resize(cv2.GaussianBlur(cv2.resize(d,(Wd//4,H//4),interpolation=cv2.INTER_AREA),(0,0),17),(Wd,H),interpolation=cv2.INTER_CUBIC); A=hf[238:392,1606:2108]; Bb=hf[356:470,1046:1560]; ac=np.zeros((H,Wd,3),np.float32); aw=np.zeros((H,Wd),np.float32)
for y in range(30,370,62):
    x=20+rng.randint(-60,0)
    while x<2900:
        p=A if rng.rand()<.6 else Bb; p=p[:,::-1] if rng.rand()<.5 else p; h_,w_=p.shape[:2]; w2=min(w_,Wd-x); y2=min(h_,H-y); xx=max(0,x); q=p[:y2,xx-x:w2]; a=np.outer(np.sin(np.pi*(np.arange(h_)+.5)/h_)[:y2],np.sin(np.pi*(np.arange(w_)+.5)/w_)[xx-x:w2])**1.5
        ac[y:y+y2,xx:x+w2]+=q*a[...,None]; aw[y:y+y2,xx:x+w2]+=a**2; x+=rng.randint(190,300)
hs=ac/np.sqrt(np.maximum(aw,1e-3))[...,None]; cv2.imwrite(W+'skysyn.png',np.clip(gradI+lf*np.exp(-np.maximum(0,232-np.arange(H))/260.)[:,None,None]+hs,0,255).astype(np.uint8)); put(sk,np.clip(gradI+lf*np.exp(-np.maximum(0,232-np.arange(H))/260.)[:,None,None]+hs,0,255).astype(np.uint8))
hol=(new|(outm&under&(X<214))|(rg&False)); src=inn.astype(np.uint8); src[bm>0]=0
# shed wall behind and beside the woman at the left: the rough tone with the wall's own hatching
wl=(((cv2.dilate(np.maximum(alpha('womL'),alpha('paddle')),np.ones((25,25)))>0)&(X<470))|(outm&(X<214)))&(Y>880)&~shed&~roofL
tone=cv2.GaussianBlur(LM,(0,0),24).astype(np.float32); tl=2*214-np.arange(Wd); tone[:,:214]=tone[:,np.clip(tl[:214],0,Wd-1)]; tone=cv2.GaussianBlur(tone,(0,0),6)
raw=cv2.imread(W+'canvas.png').astype(np.float32); hh=raw-cv2.GaussianBlur(raw,(0,0),14); P1=hh[900:1090,470:520]; P2=hh[1005:1100,300:350]; P3=hh[1440:1660,410:470]; ac[:]=0; aw[:]=0
wm=(cv2.dilate(allw:=np.maximum(alpha('womL'),alpha('paddle')),np.ones((9,9)))>0); Ps=[p for p in(hh[925:1000,262:345],hh[915:965,290:392],hh[930:985,255:320]) ]
for y in range(860,1700,34):
    for x in range(20,480,26):
        p=Ps[rng.randint(len(Ps))]; p=p[:,::-1] if rng.rand()<.5 else p; h_,w_=p.shape[:2]; a=np.outer(np.sin(np.pi*(np.arange(h_)+.5)/h_),np.sin(np.pi*(np.arange(w_)+.5)/w_)); ac[y:y+h_,x:x+w_]+=p*a[...,None]; aw[y:y+h_,x:x+w_]+=a**2
hs=ac/np.sqrt(np.maximum(aw,1e-3))[...,None]; fl=(Y>1655); w0=cur.copy(); w0[wl&~fl]=np.clip(tone+hs*.75,0,255).astype(np.uint8)[wl&~fl]; a=cv2.GaussianBlur((wl&~fl).astype(np.float32),(0,0),2)[...,None]; cur=(cur*(1-a)+w0*a).astype(np.uint8); hol&=~(wl&~fl)
m=(X<214)&(Y>=1655)&(Y<1800); put(m,shift(E3,-330,0)); hol|=m
cv2.imwrite('out/tmp_s23/rough4.jpg',cv2.resize(cur,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
hol[:40]=0; hol[1766:]=0; sr=src.copy(); o=pm.fill(cur,hol.astype(np.uint8),init=cur,src=sr,lab=lab,levels=1,iters=(3,),pad=10,r=4,seed=7)

def seam(o,ext,known,wid=12):
    """lift the tones of an added piece until they meet the painting at the joint"""
    e,k=ext.astype(np.float32),known.astype(np.float32); O=o.astype(np.float32); f=lambda m,s:(cv2.GaussianBlur(O*m[...,None],(0,0),s),cv2.GaussianBlur(m,(0,0),s))
    a,wa=f(k,wid); b,wb=f(e,wid); s=((wa>.18)&(wb>.18)&(ext|known)).astype(np.float32); d=a/np.maximum(wa,1e-3)[...,None]-b/np.maximum(wb,1e-3)[...,None]; q=spread(d,s,(10,30,70,150,300)); O[ext]+=q[ext]; return np.clip(O,0,255)
def melt(o,ext,known,n=14):
    """a narrow soft joint: the painting's last few pixels beside the old frame are shaded, so they go too"""
    return o
o=o.astype(np.float32)
for L in(30,10,11,12,20,21,1):
    ex=outm&(lab==L)&(Y<1766)&(Y>=40); kn=inn&(lab==L)&(Y<1766)
    if L==30: ex&=(Y<480); kn&=(sky|(I([(1040,356),(1590,356),(1590,470),(1400,520),(1250,440),(1100,440)]))|I([(1604,236),(2650,236),(2650,275),(1604,330)]))
    if ex.any(): o=seam(o,ex,kn)
o=o.astype(np.uint8); jl=(cv2.dilate(outm.astype(np.uint8),np.ones((9,9),np.uint8))>0)&(cv2.dilate(inn.astype(np.uint8),np.ones((9,9),np.uint8))>0)&(Y<1760)&(lab!=0); o=pm.fill(o,jl.astype(np.uint8),init=cv2.GaussianBlur(o,(0,0),2.5),src=((~jl)&(Y>44)&(Y<1764)).astype(np.uint8),lab=lab,levels=1,iters=(3,),pad=10,seed=9)
# yard: even tones under the healed parts
o=o.astype(np.float32); yard=poly([(1024,905),(1570,880),(1592,985),(1950,1075),(2180,1070),(2190,1420),(2290,1560),(2440,1680),(2700,1700),(2700,1700),(700,1700),(620,1500),(700,1300),(1000,1130)])>0
raw=cv2.imread(W+'canvas.png').astype(np.float32); ring=np.zeros((H,Wd),np.uint8); cv2.ellipse(ring,(1331,1543),(590,248),0,0,360,2,-1); pile=poly([(1640,1200),(1790,1015),(2040,1130),(1890,1330),(1650,1280)])>0
fg=np.zeros((H,Wd),np.float32)
for n in('red','rflail','blue','bflail','pigA','pigB','pigC','pigD'): fg=np.maximum(fg,alpha(n))
hole=cv2.dilate((fg>.3).astype(np.uint8),np.ones((21,21),np.uint8))>0; dom=yard&(ring==0)&~pile; kn=(dom&~hole).astype(np.float32)
print('seams',time.time()-t0,flush=True); fl=spread(raw,kn,(18,40,90,200)); low=lambda im,m,s:cv2.GaussianBlur(im*m[...,None],(0,0),s)/np.maximum(cv2.GaussianBlur(m,(0,0),s),1e-3)[...,None]
dm=(dom).astype(np.float32); L=low(o,dm,22); t=dom&hole; a=cv2.GaussianBlur(t.astype(np.float32),(0,0),4)[...,None]*dm[...,None]; o=o*(1-a)+(o-L+fl)*a
o=np.clip(o,0,255).astype(np.uint8)
# single black specks of dirt in the sky
gy=cv2.cvtColor(o,cv2.COLOR_BGR2GRAY).astype(np.float32); sp=((cv2.medianBlur(gy.astype(np.uint8),15).astype(np.float32)-gy)>42)&(lab==30)&(Y<470)&(Y>45)&(X>1035)&(X<2660)&(sky|I([(1610,236),(2650,236),(2650,290),(1610,380)])); sp=cv2.dilate(sp.astype(np.uint8),np.ones((5,5),np.uint8)); o=cv2.inpaint(o,sp,4,cv2.INPAINT_TELEA)
# two places on the roofs where a pigeon sat: thatch from beside it
rf=I([(1440,490),(1690,484),(1735,404),(2090,398),(1945,590),(1310,590)]); hm=np.zeros((H,Wd),np.uint8); q=o.copy()
for x,y,r_,dx,dy in((1602,524,40,74,6),(1912,502,46,92,4),(1550,520,24,60,4),(1455,520,24,-60,4)): k=np.zeros((H,Wd),np.uint8); cv2.circle(k,(x,y),r_,1,-1); q[k>0]=shift(o,dx,dy)[k>0]; hm|=k
o=pm.fill(q,hm,init=q,src=((hm==0)&rf).astype(np.uint8),levels=1,iters=(3,),pad=20,seed=4)
a=((X<216)&(Y>1660)&(Y<1766)); f=o.astype(np.float32); b=cv2.GaussianBlur(f,(0,0),22); tn=np.median(raw[1690:1758,220:330].reshape(-1,3),0); w=cv2.GaussianBlur(a.astype(np.float32),(0,0),5)[...,None]; o=np.clip(f*(1-w)+(f-b+tn)*w,0,255).astype(np.uint8)
cv2.imwrite(W+'empty4.png',o); cv2.imwrite('out/tmp_s23/empty4.jpg',cv2.resize(o,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA)); print('ok',time.time()-t0)
