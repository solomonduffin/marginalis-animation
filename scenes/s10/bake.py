"""Plates for s10. python bake.py sky bar roads
sky: lapis paint and gold stars cut one by one from Getty Ms. Ludwig XIV 9 f. 3v. bar: the flowered frame of the same picture. roads: torn tongues of vellum (page skin)."""
import sys,os,math,json
import numpy as np,cv2
from PIL import Image
cv2.setNumThreads(4); Image.MAX_IMAGE_PIXELS=None
O='assets/plates/s10/'; C='assets/cut/s10/'
R=np.random.default_rng(10)
def src(): return np.asarray(Image.open('research/raw/heavenhell/getty_bonnes_meurs_rebel_angels.jpg').convert('RGB'))
def save(a,p): a=np.clip(a,0,255).astype(np.uint8); Image.fromarray(a).save(p,**(dict(quality=95) if p.endswith('jpg') else dict(compress_level=3))); print(p,a.shape,flush=True)
def noise(h,w,s,seed=0):
    r=np.random.default_rng(seed); g=r.random((int(h/s)+3,int(w/s)+3)).astype(np.float32); return cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC)
def fbm(h,w,s,o=4,seed=0):
    a=0;k=1.;t=0
    for i in range(o): a=a+k*noise(h,w,max(2,s/2**i),seed+i*7); t+=k; k*=.5
    return a/t
def sky():
    im=src(); y0,y1,x0,x1=800,1720,1348,3590; a=im[y0:y1,x0:x1].astype(np.float32); r,g,b=a[...,0],a[...,1],a[...,2]
    blue=((b>r+38)&(b>g+12)&(b>95)&(r<95)).astype(np.uint8); gold=((r>b+45)&(g>b+22)&(r>140)&(r<g*1.62)).astype(np.uint8)
    # stars: gold islands lying wholly in blue
    gm=cv2.morphologyEx(gold,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); n,lab,st,_=cv2.connectedComponentsWithStats(gm); stars,dots=[],[]
    for i in range(1,n):
        x,y,w,h,ar=st[i]
        if ar<60 or w>150 or h>150 or x<8 or y<6 or x+w>a.shape[1]-6 or y+h>a.shape[0]-6: continue
        p=7; m=(lab[y-p:y+h+p,x-p:x+w+p]==i).astype(np.uint8); ring=cv2.dilate(m,np.ones((13,13),np.uint8))-cv2.dilate(m,np.ones((5,5),np.uint8)); 
        if (blue[y-p:y+h+p,x-p:x+w+p]*ring).sum()<(.52 if ar>800 else .8)*ring.sum(): continue
        al=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),1.0); al=np.clip(al*1.5-.2,0,1); c=a[y-p:y+h+p,x-p:x+w+p].copy(); ed=cv2.inpaint(c.astype(np.uint8),(1-m),3,cv2.INPAINT_TELEA).astype(np.float32); q=np.dstack([ed,al*255])
        ok_=ar>800 and min(w,h)>56 and .12<ar/(w*h)<.62; (stars if ok_ else dots if ar<900 and max(w,h)<52 else []).append(q)
    print(len(stars),'stars',len(dots),'dots')
    W=max(q.shape[1] for q in stars)+4; H=max(q.shape[0] for q in stars)+4; sh=np.zeros((H*((len(stars)+7)//8),W*8,4),np.float32)
    for i,q in enumerate(stars): y,x=(i//8)*H,(i%8)*W; sh[y:y+q.shape[0],x:x+q.shape[1]]=q; save(q,C+f'star{i:02d}.png') if i<14 else None
    save(sh,O+'stars_check.png')
    # paint
    bad=(1-cv2.erode(blue,np.ones((3,3),np.uint8))); bad=cv2.dilate(bad,np.ones((3,3),np.uint8)); far=cv2.blur(blue.astype(np.float32),(181,181)); sm=cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); fil=cv2.inpaint(np.clip(sm,0,255).astype(np.uint8),cv2.resize(bad,(sm.shape[1],sm.shape[0]),interpolation=cv2.INTER_NEAREST),4,cv2.INPAINT_TELEA); fil=cv2.resize(fil,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC).astype(np.float32); good=cv2.GaussianBlur((1-bad).astype(np.float32),(0,0),1.5)[...,None]; fil=a*good+fil*(1-good)
    ok=np.argwhere(far[90:-90,90:-90]>.72)+90; h,w=2240,3600; mean=a[blue>0].mean(0); out=np.zeros((h,w,3),np.float32)+mean; det=fil-cv2.GaussianBlur(fil,(0,0),60)
    P=180; yy,xx=np.mgrid[-1:1:P*1j,-1:1:P*1j]; 
    for i in range(2600):
        cy,cx=ok[R.integers(len(ok))]; pa=det[cy-90:cy+90,cx-90:cx+90]; 
        if R.random()<.5: pa=pa[:,::-1]
        wm=np.clip(1.25-np.hypot(xx,yy)*1.25+.35*(noise(P,P,30,i)-.5),0,1)[...,None]**.8; y=int(R.integers(-90,h-90)); x=int(R.integers(-90,w-90)); a0,a1=max(0,-y),min(P,h-y); b0,b1=max(0,-x),min(P,w-x); s=out[y+a0:y+a1,x+b0:x+b1]; m=wm[a0:a1,b0:b1]; s+=(mean+pa[a0:a1,b0:b1]-s)*m
    bad2=((out[...,0]>.60*out[...,2])|(out[...,0]>out[...,1]*1.02)).astype(np.uint8); bad2=cv2.dilate(bad2,np.ones((5,5),np.uint8)); fill=cv2.GaussianBlur(out,(0,0),14); bm=cv2.GaussianBlur(bad2.astype(np.float32),(0,0),2)[...,None]; out=out*(1-bm)+(fill*np.array([.55,.92,1.0]))*bm; print('specks',bad2.mean())
    br=im[760:3300,1192:1310].astype(np.float32)                     # the brushed blue of the frame: loose strokes
    big=fbm(h,w,900,3,3)[...,None]; med=fbm(h,w,170,4,5)[...,None]; g_=out.mean(-1,keepdims=True); out=g_+(out-g_)*1.38; out*=.70+.44*big; out*=.90+.20*med; 
    yv=np.linspace(0,1,h)[:,None,None]; out=out*(.80+.34*yv)+np.array([8,20,30])*np.clip(yv-.45,0,1)*1.2
    np.save(O+'_blue.npy',np.clip(out,0,255).astype(np.uint8)); 
    pts=[]
    def place(q,x,y,s,ro):
        M=cv2.getRotationMatrix2D((q.shape[1]/2,q.shape[0]/2),ro,s); D=int(max(q.shape[:2])*s*1.3)+4; M[0,2]+=D/2-q.shape[1]/2; M[1,2]+=D/2-q.shape[0]/2; pm=q.copy(); pm[...,:3]*=pm[...,3:]/255; k=cv2.warpAffine(pm,M,(D,D),flags=cv2.INTER_AREA if s<.6 else cv2.INTER_LINEAR); y0,x0=int(y-D/2),int(x-D/2); a0,a1=max(0,-y0),min(D,h-y0); b0,b1=max(0,-x0),min(D,w-x0)
        if a1<=a0 or b1<=b0: return
        t=out[y0+a0:y0+a1,x0+b0:x0+b1]; al=k[a0:a1,b0:b1,3:]/255; sha=cv2.GaussianBlur(k[...,3]/255,(0,0),2.5)[a0:a1,b0:b1,None]; t*=1-.30*sha*(1-al); t[:]=t*(1-al)+k[a0:a1,b0:b1,:3]*1.05
    tries=0; J=[]
    while tries<9000:
        tries+=1; x,y=R.uniform(0,w),R.uniform(0,h)
        if all((x-u)**2+(y-v)**2>(170+30*math.sin(u*.01))**2 for u,v in pts): pts.append((x,y)); i=int(R.integers(len(stars))); s=float(R.uniform(.66,1.10)); ro=float(R.uniform(-30,30)); place(stars[i],x,y,s,ro)
    dp=[]
    for _ in range(9000):
        x,y=R.uniform(0,w),R.uniform(0,h)
        if all((x-u)**2+(y-v)**2>84**2 for u,v in pts) and all((x-u)**2+(y-v)**2>104**2 for u,v in dp): dp.append((x,y)); place(dots[int(R.integers(len(dots)))],x,y,float(R.uniform(.7,1.15)),float(R.uniform(0,360)))
    print(len(pts),len(dp)); save(out,O+'sky.jpg')
def bar():
    im=src().astype(np.float32); y0,y1=742,3500; X0,X1=1130,1400; a=im[y0:y1,X0:X1]; g=cv2.GaussianBlur(a,(0,0),2).mean(2); H=y1-y0; ks=np.arange(0,H,40); el=[];er=[]
    for k in ks:
        row=g[max(0,k-12):k+12].mean(0); l=int(np.argmin(row[20:90]))+20; rr=int(np.argmin(row[185:245]))+185; el.append(l); er.append(rr)
    fl=np.polyval(np.polyfit(ks,el,3),np.arange(H)); fr=np.polyval(np.polyfit(ks,er,3),np.arange(H)); print('left',el[::8],'right',er[::8]); T=190; pad=9
    v=np.linspace(0,1,T); xs=(fr+pad)[:,None]*(1-v)+(fl-pad)[:,None]*v; o=cv2.remap(a,xs.astype(np.float32),np.repeat(np.arange(H,dtype=np.float32)[:,None],T,1),cv2.INTER_CUBIC); o=np.transpose(o,(1,0,2))   # rows: inner (pink) edge on top
    o=o[:,64:H-250]; b=np.concatenate([o,o[:,::-1][:,30:]],1); 
    h,w=b.shape[:2]; n=noise(1,w,14,3)[0]*4+noise(1,w,5,4)[0]*2; n2=noise(1,w,16,6)[0]*4+noise(1,w,5,7)[0]*2; yy=np.arange(h)[:,None]; al=np.clip(yy-n[None]-1,0,1)*np.clip(h-1-yy-n2[None],0,1); save(np.dstack([b,al*255]),C+'bar.png'); save(b[:,:2000],O+'bar_check.jpg')
# ------------------------------------------------ torn tongues of vellum
def spline(P,n=400):
    P=np.array(P,float); t=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T)**.5)]; t/=t[-1]; u=np.linspace(0,1,n); k=len(P); out=np.zeros((n,2)); D=np.zeros_like(P); D[1:-1]=(P[2:]-P[:-2])/(t[2:]-t[:-2])[:,None]; D[0]=(P[1]-P[0])/(t[1]-t[0]); D[-1]=(P[-1]-P[-2])/(t[-1]-t[-2]); i=np.clip(np.searchsorted(t,u,'right')-1,0,k-2); h=(t[i+1]-t[i])[:,None]; s=((u-t[i])[:,None])/h
    return P[i]*(1+2*s)*(1-s)**2+D[i]*h*s*(1-s)**2+P[i+1]*s*s*(3-2*s)+D[i+1]*h*s*s*(s-1)
def tongue(name,box,q,L,Rt,seed=1,rules=16,crest=None,persp=2.2,shadow=(.18,.30),edge=1.,lines=True,shades=()):
    """box (x0,y0,x1,y1) stage units, q pixels a unit; L, Rt: far-left and near-right edges as point lists running from the hole towards us"""
    x0,y0,x1,y1=box; w,h=int((x1-x0)*q),int((y1-y0)*q); A=spline(L); B=spline(Rt); poly=np.vstack([A,B[::-1]]); pp=((poly-[x0,y0])*q); m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.round(pp*16).astype(np.int32)],255,cv2.LINE_AA,4)
    d=cv2.distanceTransform((m>127).astype(np.uint8),cv2.DIST_L2,5)-cv2.distanceTransform((m<=127).astype(np.uint8),cv2.DIST_L2,5); d/=q
    # tear roughness, finer near the hole, coarser close to us
    f=fbm(h,w,150*q,4,seed)-.5; f2=fbm(h,w,26*q,3,seed+3)-.5; f3=noise(h,w,3.2*q,seed+5)-.5; d=d+edge*(f*58+f2*20+f3*5)
    al=np.clip(d*q*.9+.5,0,1)
    # uv along and across
    gy,gx=np.mgrid[0:h:8,0:w:8]; G=np.stack([gx/q+x0,gy/q+y0],-1).reshape(-1,2); mid=(A+B)/2; 
    di=((G[:,None]-mid[None,::4])**2).sum(-1); j=np.argmin(di,1)*4; a_,b_=A[j],B[j]; ab=b_-a_; u=((G-a_)*ab).sum(1)/np.maximum((ab**2).sum(1),1); sh_=(gy.shape[0],gy.shape[1]); U=cv2.GaussianBlur(cv2.resize(u.reshape(sh_).astype(np.float32),(w,h)),(0,0),6*q); V=cv2.GaussianBlur(cv2.resize((j/400.).reshape(sh_).astype(np.float32),(w,h)),(0,0),6*q)
    ve=np.asarray(Image.open('assets/cut/page/vellum.png').convert('RGB')).astype(np.float32); hh,ww=ve.shape[:2]; vv=V**(1/persp); mx=(500+U*2200)%(ww-2); my=(300+vv*2300)%(hh-2); col=cv2.remap(ve,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    ys,xs=np.mgrid[0:h,0:w].astype(np.float32); flatv=cv2.remap(ve,(xs/q*1.15+700)%(ww-2),(ys/q*1.15+500)%(hh-2),cv2.INTER_LINEAR); col=col*.35+flatv*.65; lo=cv2.GaussianBlur(col,(0,0),18*q); col=(lo+(col-lo)*1.9)*np.array([1.0,.985,.93])
    fib=noise(h,w,2.2*q,seed+9); blot=fbm(h,w,240*q,4,seed+12)[...,None]; col*=.95+.10*blot
    # ruled lines across, drawn into the skin by some scribe: they give the slope its perspective
    if lines:
        ink=np.zeros((h,w),np.uint8)
        for k in range(rules+1):
            s=(k/rules)**persp; i=min(399,int(s*399)); a1,b1=A[i],B[i]; th=.7+2.0*s; e=np.linspace(-.02,1.02,40)[:,None]; ln=a1+(b1-a1)*e; ln=ln+np.stack([np.zeros(40),np.sin(e[:,0]*np.pi)*10*s*6],1); cv2.polylines(ink,[np.round((ln-[x0,y0])*q*16).astype(np.int32)],False,int(255*(.5+.3*R.random())),max(1,int(round(th*q))),cv2.LINE_AA,4)
        for e in(.07,.115,.885,.93): ln=A+(B-A)*e; cv2.polylines(ink,[np.round((ln-[x0,y0])*q*16).astype(np.int32)],False,170,max(1,int(1.2*q)),cv2.LINE_AA,4)
        ink=cv2.GaussianBlur(ink.astype(np.float32)/255,(0,0),.5*q)*(.45+.75*noise(h,w,40*q,seed+20)); col=col*(1-ink[...,None]*np.array([.34,.46,.56]))
    # form: raised fibrous edge, crease behind it, rolled shading across
    ba=np.clip(1-d/(9+7*f2*2+4*fib),0,1); col=col*(1-ba[...,None])+np.array([252,246,232.])*(.86+.16*fib[...,None])*ba[...,None]; cr=np.exp(-((d-17)/6.5)**2); col*=1-.20*cr[...,None]; gx_=cv2.Sobel(cv2.GaussianBlur(d,(0,0),5*q),cv2.CV_32F,1,0,ksize=3)*q/8; gy_=cv2.Sobel(cv2.GaussianBlur(d,(0,0),5*q),cv2.CV_32F,0,1,ksize=3)*q/8; roll=np.exp(-np.clip(d,0,None)/34.); lam=(gx_*.62+gy_*.78); col*=(1+roll*np.clip(lam,-1,1)*-.34)[...,None] if False else (1-roll*np.clip(-lam,-.45,1)*.42)[...,None]
    und=fbm(h,w,420*q,3,seed+31)-.5; gyu,gxu=np.gradient(cv2.GaussianBlur(und,(0,0),20*q)); lm=(gxu*.6+gyu*.8); lm/=max(1e-6,np.abs(lm).max()); col*=1+.09*lm[...,None]
    for (px,py,rad,k) in shades: col*=1-k*np.exp(-(((xs/q+x0)-px)**2+((ys/q+y0)-py)**2)/rad**2)[...,None]
    if crest: V_=np.clip(V/crest,0,1); col*=(.80+.20*V_)[...,None]
    s1=cv2.GaussianBlur(al,(0,0),7*q); s2=cv2.GaussianBlur(al,(0,0),26*q); M1=np.float32([[1,0,6*q],[0,1,9*q]]); M2=np.float32([[1,0,18*q],[0,1,30*q]]); s1=cv2.warpAffine(s1,M1,(w,h)); s2=cv2.warpAffine(s2,M2,(w,h)); sa=1-(1-shadow[0]*1.6*s1)*(1-shadow[1]*1.5*s2)
    A2=al+(1-al)*sa; rgb=(col*al[...,None]+np.array([8,4,14.])*((1-al)*sa)[...,None])/np.maximum(A2,1e-3)[...,None]; save(np.dstack([rgb,A2*255]),O+name+'.png'); np.save(O+name+'_mask.npy',(al*255).astype(np.uint8)); Image.fromarray(np.dstack([np.full((h,w,3),255,np.uint8),(al*255).astype(np.uint8)])).resize((w//2,h//2),Image.LANCZOS).save(O+name+'_mask.png')
ROADS=json.load(open('scenes/s10/roads.json')) if os.path.exists('scenes/s10/roads.json') else {}
def roads(only=()):
    for n,r in ROADS.items():
        if only and n not in only: continue
        tongue(n,**r)
if __name__=='__main__':
    a=sys.argv[1:]
    if 'sky' in a: sky()
    if 'bar' in a: bar()
    if 'roads' in a: roads([x for x in a if x in ROADS])
