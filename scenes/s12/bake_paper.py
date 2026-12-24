"""the papers: silk sky, five strips to walk on, the red sun, the tower."""
import os,cv2,math; import numpy as np; cv2.setNumThreads(4)
O='assets/plates/s12/'; A='assets/cut/s12/'; R=np.random.default_rng(11); RD='research/raw/'
rd=lambda f:cv2.imread(RD+f).astype(np.float32)
def hp(p,s): return p-cv2.GaussianBlur(p,(0,0),s)
def quilt(ps,W,H,base,n,g=1.,lowamp=.03):
    acc=np.zeros((H,W,3),np.float32)
    for i in range(n):
        p=ps[R.integers(len(ps))]; h,w=p.shape[:2]; x,y=int(R.integers(-w//2,W-w//2)),int(R.integers(-h//2,H-h//2)); yy,xx=np.mgrid[0:h,0:w]; m=np.clip(np.minimum(np.minimum(xx,w-xx)/(w*.3),np.minimum(yy,h-yy)/(h*.3)),0,1).astype(np.float32); m=(m*m*(3-2*m))[...,None]
        X0,Y0,X1,Y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
        if X1<=X0 or Y1<=Y0: continue
        a=m[Y0-y:Y1-y,X0-x:X1-x]; acc[Y0:Y1,X0:X1]=acc[Y0:Y1,X0:X1]*np.sqrt(1-a*a*.999)+p[Y0-y:Y1-y,X0-x:X1-x]*a
    lo=cv2.GaussianBlur(R.normal(0,1,(H//4,W//4)).astype(np.float32),(0,0),28); lo/=lo.std(); lo=cv2.resize(lo,(W,H)); return np.array(base,np.float32)*(1+lowamp*lo[...,None])+acc*g
def edge(img,name,top=2.2,cut=None,rim=(150,186,205),sides=False,seed=1):
    """uneven torn upper edge with a lit thickness of paper"""
    h,w=img.shape[:2]; r=np.random.default_rng(seed); n=lambda k:(lambda v:v/v.std())(cv2.GaussianBlur(r.normal(0,1,(1,w)).astype(np.float32),(0,0),k)[0]); y0=6+top*(n(38)+.45*n(5)); yy=np.arange(h)[:,None]; a=np.clip(yy-y0[None],0,1)
    if sides:
        xl=8+5*(lambda v:v/v.std())(cv2.GaussianBlur(r.normal(0,1,(h,1)).astype(np.float32),(0,0),9)); xr=w-8+5*(lambda v:v/v.std())(cv2.GaussianBlur(r.normal(0,1,(h,1)).astype(np.float32),(0,0),9)); xx=np.arange(w)[None]
        if 'l' in sides: a=a*np.clip(xx-xl,0,1)
        if 'r' in sides: a=a*np.clip(xr-xx,0,1)
    d=cv2.GaussianBlur((a>0).astype(np.float32),(0,0),1.6); k=np.clip((yy-y0[None])/3.2,0,1)[...,None]; o=img*k+np.array(rim,np.float32)*(1-k); cv2.imwrite(O+name+'.png',np.dstack([o,a*255]).clip(0,255).astype(np.uint8))
np_=rd('asia/night_parade_mia.jpg')
# silk sky
pt=[(300,400,900,560),(2900,380,1300,900),(4700,350,1300,900),(6200,380,900,700)]; ps=[]
for x,y,w,h in pt: p=hp(np_[y:y+h,x:x+w],70); p=cv2.resize(p,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA); ps+=[p,p[:,::-1]]
silk=quilt(ps,2400,1300,(178,192,199),150,1.25,.035); cv2.imwrite(O+'silk.jpg',silk.clip(0,255),[1,93])
# strip A: the scroll's ochre mount and a hand of silk
s=np_[178:1000,60:9440]; s=cv2.resize(s,None,fx=.30,fy=.30,interpolation=cv2.INTER_AREA); s[60:]=np.minimum(s[60:]*1.0,255); q=quilt(ps,s.shape[1],s.shape[0],(172,186,192),60,1.2,.03); m=np.clip((np.arange(s.shape[0])-52)/14,0,1)[:,None,None]; s=s*(1-m)+q*m; edge(s,'stripA',top=1.6,seed=2)
# strip B: the water of the Codex Zouche-Nuttall, from below the boats
n=rd('africa_americas/nuttall_75.png')[1748:2700,505:3490]; n=cv2.resize(n,None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA); L=n[:,:420][:,::-1]; Rr=n[:,-420:][:,::-1]; edge(np.concatenate([L,n,Rr],1),'stripB',top=2.,rim=(170,200,214),seed=3)
# strip C left: Ottoman page: ruled gold frame and a row of grass tufts; right: the green bar and bare parchment of a Gospel book
e=rd('asia/w659_archangel_michael.jpg'); a=e[536:760,860:2240]; pl=e[380:530,620:2240]; W=1380; low=quilt([cv2.resize(hp(e[1200:3300,300:760],40),None,fx=.7,fy=.7),cv2.resize(hp(pl,40),None,fx=.7,fy=.7)],int(W*2*.62),int(480*.62),(142,186,196),160,1.1,.03)
b=np.concatenate([a,a[:,::-1]],1); b=cv2.resize(b,None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA); c=np.concatenate([b,low[:, :b.shape[1]]],0); edge(c,'stripP',top=1.8,sides='r',rim=(150,186,205),seed=4)
g=rd('africa_americas/w838_canon_table_birds.jpg')[3628:4330,330:2740]; g=cv2.resize(g,None,fx=.48,fy=.48,interpolation=cv2.INTER_AREA); edge(g,'stripE',top=2.2,sides='l',rim=(120,170,196),seed=5)
# the red sun: the wash of the red beast itself, washed over a disc of silk
w=np_[2220:3000,2230:2990]; w=cv2.resize(w,(560,560)); red=hp(w,60); D=1000; tx=quilt([cv2.resize(red,(420,420)),cv2.resize(red[::-1],(420,420))],D,D,(44,58,208),70,.55,.05); y,x=np.mgrid[0:D,0:D].astype(np.float32); th=np.arctan2(y-D/2,x-D/2); r=np.hypot(x-D/2,y-D/2); ro=478+2.2*np.sin(th*5+1)+1.6*np.sin(th*11+2)+1.1*np.sin(th*23); u=r/ro; tx=tx*(1-.16*np.clip((u-.93)/.07,0,1)[...,None])+18*np.clip(.6-u,0,1)[...,None]; tx+=hp(quilt(ps,D,D,(128,128,128),40,1.4,0),30)*.6; al=np.clip(ro-r,0,1)*(.96+.04*np.sin(x*.9)); cv2.imwrite(O+'sun.png',np.dstack([tx,al*255]).clip(0,255).astype(np.uint8))
# tower
t=cv2.imread(RD+'architecture/babel_weltchronik_tall.jpg')[120:1850,60:640]; h,w=t.shape[:2]; F=1.6
m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.array([(138,316),(152,322),(184,346),(186,374),(230,398),(283,420),(330,382),(360,356),(414,314),(416,400),(409,420),(410,606),(411,640),(412,840),(415,868),(416,1090),(420,1110),(422,1300),(424,1330),(424,1368),(290,1385),(143,1350),(141,1330),(138,1110),(140,860),(138,840),(139,640),(138,620),(143,430),(139,404)],np.int32)],1); 
fix=np.zeros((h,w),np.uint8); cv2.fillPoly(fix,[np.array([(355,300),(400,300),(400,345),(355,372)],np.int32)],1); cv2.fillPoly(fix,[np.array([(186,360),(292,400),(292,440),(255,420),(200,396),(180,386),(180,340),(196,340)],np.int32)],1); t2=cv2.inpaint(t,fix,7,cv2.INPAINT_TELEA)
fl=np.zeros((h,w),np.uint8); cv2.fillPoly(fl,[np.array([(138,318),(272,232),(414,314),(284,430)],np.int32)],1); floor=t2.copy().astype(np.float32); tex=t[1350:1500,150:300].astype(np.float32); T=np.tile(tex,(6,5,1))[200:200+h-200,:w] if False else None
st=t[960:1080,215:275].astype(np.float32); st=hp(st,12)+np.array([96,124,140],np.float32); st=cv2.resize(st,(300,260)); fy,fx=200,130; Z=np.zeros((h,w,3),np.float32); Z[fy:fy+260,fx:fx+300]=st; 
bk=np.zeros((h,w),np.uint8); cv2.fillPoly(bk,[np.array([(138,318),(272,232),(414,314),(414,345),(272,265),(138,345)],np.int32)],1); Z=Z*(1-.0*bk[...,None]); Z[bk>0]=Z[bk>0]*1.18
def out(img,mask,nm):
    a=cv2.GaussianBlur(cv2.resize(mask.astype(np.float32),None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC),(0,0),1.); a=np.clip((a-.5)*2.6+.35,0,1); i=cv2.resize(img.astype(np.float32),None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); ys,xs=slice(400,2790),slice(260,880); cv2.imwrite(A+nm+'.png',np.dstack([i,a*255])[ys,xs].clip(0,255).astype(np.uint8))
t3=t2.astype(np.float32); left=np.zeros((h,w),np.float32); xx=np.arange(w)[None].repeat(h,0); left=np.clip((286-xx)/4,0,1); t3=t3*(1-.20*left[...,None]) # one light, from the right
out(t3,m,'tower_front'); out(Z,fl,'tower_floor')
print('ok')
