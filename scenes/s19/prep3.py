"""python scenes/s19/prep3.py   the painted snail becomes flesh: textures and shape of the living snail from the same drawing (assets/cut/cast/snail), and four leaves of the book made neutral. -> assets/plates/s19/snail3d.npz, snail_shell.png, snail_body.png, horse2/axe2/bishop2/school2.jpg"""
import json,cv2,numpy as np,math
cv2.setNumThreads(4); C='assets/cut/cast/snail/'; O='assets/plates/s19/'; R=json.load(open(C+'rig.json'))['parts']; L=lambda n:cv2.imread(C+n,-1)
def bleed(rgb,a,er):
    """colour of the drawing without its paper rim, spread outward"""
    m=(cv2.erode((a>200).astype(np.uint8),cv2.getStructuringElement(2,(er*2+1,)*2))>0); w=m.astype(np.float32); c=rgb.astype(np.float32)*w[...,None]; out=c.copy(); W=w.copy(); k=9
    while W.min()<.5 and k<800: c2=cv2.blur(c,(k,k)); w2=cv2.blur(w,(k,k)); q=(W<.5)&(w2>.002); out[q]=c2[q]/w2[q][:,None]; W[q]=1.; k=k*2+1
    return np.clip(out,0,255).astype(np.uint8),m
# ---- shell, with the Fool's red dots in it
s=L('shell.png'); SP=[(330,560),(470,300),(735,190),(790,400),(1010,250),(1250,420)]; rgb=s[...,:3].astype(np.float32)
for i,(x,y) in enumerate(SP):
    d=cv2.imread(f'assets/cut/s19/dab{i%4}.png',-1); M=cv2.getRotationMatrix2D((130,130),-i*47,.62); M[:,2]+=(x-130,y-130); d=cv2.warpAffine(d,M,(s.shape[1],s.shape[0]),flags=cv2.INTER_AREA); al=d[...,3:]/255.*.96; rgb=rgb*(1-al)+d[...,:3]*al
tex,m=bleed(rgb,s[...,3],15); cv2.imwrite(O+'snail_shell.png',tex); cx,cy=(615-20)/.6,(537-20)/.6
nf=240; F=np.linspace(-math.pi,math.pi,nf,endpoint=False); ro=np.array([next(r for r in np.arange(1100,20,-1.) if 0<=int(cy-r*math.sin(f))<m.shape[0] and 0<=int(cx+r*math.cos(f))<m.shape[1] and m[int(cy-r*math.sin(f)),int(cx+r*math.cos(f))]) for f in F])
for _ in range(3): ro=np.convolve(np.r_[ro[-3:],ro,ro[:3]],np.ones(7)/7,'valid')
A=np.array([(-450,3),(-360,8),(-270,20),(-180,32),(-90,55),(0,108),(90,142),(180,160),(270,250),(345,335),(450,507),(540,590)],float); ln=lambda th:np.exp(np.interp(th,A[:,0],np.log(A[:,1]/.6)))
nr=110; rho=np.sin(np.linspace(0,1,nr)*np.pi/2); r=rho[:,None]*ro[None]; H=np.zeros_like(r); deg=np.degrees(F)
for j,f in enumerate(deg):
    q=sorted(v for v in [0.]+[ln(f+360*k) for k in(-1,0,1)] if v<.94*ro[j]); q=q+[ro[j]]; x=r[:,j]; k=np.clip(np.searchsorted(q,x,side='right')-1,0,len(q)-2); a=np.array(q)[k]; b=np.array(q)[k+1]; u=np.clip((x-a)/(b-a),0,1); H[:,j]=290*np.sqrt(np.clip(1-(x/ro[j])**2,0,1))+.27*(b-a)*np.sqrt(np.clip(1-(2*u-1)**2,0,1))*np.clip((1-x/ro[j])/.05,0,1)**.5
sh=dict(px=cx+r*np.cos(F),py=cy-r*np.sin(F),H=H,back=250*np.sqrt(np.clip(1-(r/ro)**2,0,1)),w=s.shape[1],h=s.shape[0])
# ---- foot, neck and head in one skin
OX,OY=1000,560; W,Hh=2773+OX+20,691+OY+20; B=np.zeros((Hh,W,3),np.float32); Al=np.zeros((Hh,W),np.float32)
P0=dict(foot=(0,0)); P0['neck']=(314-804,312-505); P0['head']=(P0['neck'][0]+206-425,P0['neck'][1]+206-395)
for n in('foot','neck','head'):
    p=L(n+'.png'); t_,mk=bleed(p[...,:3],p[...,3],12); x,y=P0[n][0]+OX,P0[n][1]+OY; h,w=mk.shape; al=cv2.GaussianBlur(mk.astype(np.float32),(0,0),1.5 if n=='foot' else 14)*mk; al=(np.clip(al*1.6-.5,0,1) if n!='foot' else al)[...,None]; B[y:y+h,x:x+w]=B[y:y+h,x:x+w]*(1-al)+t_*al; Al[y:y+h,x:x+w]=np.maximum(Al[y:y+h,x:x+w],mk)
bt,_=bleed(B,(Al>.5).astype(np.uint8)*255,6); cv2.imwrite(O+'snail_body.png',bt)
xs=np.where(Al.any(0))[0]; x0,x1=xs[0]+2,xs[-1]-2; u=np.linspace(0,1,150); X=x0+(x1-x0)*(.5-.5*np.cos(np.pi*u))*.6+(x1-x0)*u*.4; top=np.array([np.where(Al[:,int(v)]>.5)[0][0] for v in X],float); bot=np.array([np.where(Al[:,int(v)]>.5)[0][-1] for v in X],float); k=np.ones(5)/5; sm=lambda a:np.r_[a[:2],np.convolve(a,k,'valid'),a[-2:]]
E={}
for n in('eyeL','eyeR','feelL','feelR'): E[n]=np.array([P0['head'][0]+R[n]['at'][0],P0['head'][1]+R[n]['at'][1]],float)
E['mouth']=np.array([P0['head'][0]+128,P0['head'][1]+187.]); E['neck']=np.array([314.,312.])
np.savez(O+'snail3d.npz',X=X-OX,top=sm(sm(top))-OY,bot=sm(sm(bot))-OY,ox=OX,oy=OY,bw=W,bh=Hh,sx=1147-712,sy=461-1328,**{'s_'+a:b for a,b in sh.items()},**{'e_'+a:b for a,b in E.items()})
print({a:b.tolist() for a,b in E.items()},x0-OX,x1-OX); cv2.imwrite('out/tmp/s19/body.jpg',cv2.resize(np.where((Al>.5)[...,None],bt,200).astype(np.uint8),None,fx=.45,fy=.45)); cv2.imwrite('out/tmp/s19/H.png',(H/H.max()*255).astype(np.uint8))
# ---- leaves: no letters, no clergy, nothing crude (boxes on a page of 640 x 450)
Q=2400/640.; box=lambda *b:[int(v*Q) for v in b]; rd=lambda n:cv2.imread(O+n+'.jpg').astype(np.float32); wr=lambda n,a:cv2.imwrite(O+n+'.jpg',a.clip(0,255).astype(np.uint8),[1,95])
def patch(a,b,src,f=14):
    """vellum from src (x,y) laid over box b, soft edge, tone of the surroundings kept"""
    x0,y0,x1,y1=box(*b); sx,sy,sx1,sy1=box(*src); t=a[sy:sy1,sx:sx1].copy(); lo=cv2.GaussianBlur(t,(0,0),40); t=t-lo+lo.mean((0,1)); t=np.vstack([t,t[::-1]]*6)[:y1-y0]; t=np.hstack([t,t[:,::-1]]*6)[:,:x1-x0]; m=np.zeros(a.shape[:2],np.float32); m[y0:y1,x0:x1]=1; m=cv2.GaussianBlur(m,(0,0),f)[...,None]; m=np.clip(m*2-1,0,1) if y0>4 and x0>4 else np.clip(m*2-.6,0,1); F_=a.copy(); F_[y0:y1,x0:x1]=t; return a*(1-m)+F_*m
b=rd('bishop'); b=patch(b,(425,-0,600,236),(180,20,400,120)); wr('bishop2',b)
a=rd('axe'); a=patch(a,(44,0,300,160),(310,10,430,140)); wr('axe2',a)
def dered(a,b,to):
    x0,y0,x1,y1=box(*b); r=a[y0:y1,x0:x1]; k=np.clip((r[...,2]-r[...,1]-38)/40,0,1)[...,None]; g=r.mean(2,keepdims=True); a[y0:y1,x0:x1]=r*(1-k)+g*np.array(to)*k; return a
h=rd('horse'); h=dered(h,(405,235,470,395),(.86,.97,1.04)); wr('horse2',h)
c=rd('school'); c=dered(c,(30,150,135,322),(1.02,.92,.62)); wr('school2',c)
cv2.imwrite('out/tmp/s19/pages2.jpg',np.vstack([np.hstack([cv2.resize(v.clip(0,255).astype(np.uint8),(800,562)) for v in q]) for q in((b,a),(h,c))]))
