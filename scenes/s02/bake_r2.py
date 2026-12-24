"""Round 2 plates: the dark wood that closes the scene, broken soil, turned clods, grass at the feet of things, thinner plough edge, modelled sheep, swans and pig."""
import os,sys,numpy as np,cv2; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from bakelib import *; cv2.setNumThreads(4)
P='assets/plates/s02/'; C='assets/cut/s02/'; V=C+'v2/'; W3='assets/cut/s03/'; r=np.random.RandomState(12); INK=(30,42,62)[::-1]
def pre(a): b=a.copy(); b[...,:3]*=b[...,3:]/255; return b
def put(F,a,x,y,k=1.,flip=False,mul=(1,1,1)):
    """paste a (straight alpha) on the premultiplied canvas F with its top left corner at x,y"""
    b=pre(a[:,::-1] if flip else a); b=cv2.resize(b,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); b=np.clip(b,0,255); b[...,:3]*=np.array(mul); h,w=b.shape[:2]; x,y=int(x),int(y); x0,y0,x1,y1=max(0,x),max(0,y),min(F.shape[1],x+w),min(F.shape[0],y+h)
    if x1<=x0 or y1<=y0: return
    b=b[y0-y:y1-y,x0-x:x1-x]; F[y0:y1,x0:x1]=b+F[y0:y1,x0:x1]*(1-b[...,3:]/255)
def out(p,F): a=F[...,3:]; save(p,np.dstack([np.where(a>.5,F[...,:3]*255/np.maximum(a,.5),0),a]))
LEAD=760
def closing():
    """the trunk that scene 03 opens on (closing.png, unchanged and in its old place), with painted trunks and leaves of the wood in front of its edge"""
    H=1290; a=src(P+'closing.png'); a=cv2.resize(pre(a),None,fx=.86,fy=.86,interpolation=cv2.INTER_AREA); F=np.zeros((H,LEAD+a.shape[1],4),np.float32)
    G=np.zeros((H,LEAD+260,4),np.float32); T=[('t_two',690,1.60,1,.62),('t_main',590,.66,0,.7),('t_left',470,1.28,0,.80),('t_ivy',395,.80,1,.9),('t_r',240,1.62,0,1.),('t_two',820,1.6,0,.42)]
    for n,x,k,f,m in T: b=src(W3+n+'.png'); y=H-b.shape[0]*k+30; put(G,b,x,min(0,y),k,f,(m*1.02,m*.98,m*.72)); (put(G,b,x,-b.shape[0]*k+min(0,y)+60,k,f,(m*1.02,m*.98,m*.72)) if y>0 else None)
    L=src(W3+'f_big.png'); put(G,L,-10,-520,.62,True,(1.1,1.1,.62)); L=L[330:]; put(G,L,250,-700,.70,False,(.8,.85,.55))
    e=ramp(LEAD+260,LEAD-90,LEAD+88)[None,:,None]; e=e*e*(3-2*e); F[:,:LEAD+260]=G; b=a[:H].copy(); b[:,:260]*=e[:,LEAD:]; F[:,LEAD:]=b+F[:,LEAD:]*(1-b[...,3:]/255); out(P+'closing2.png',F)
def clod(F,x,y,q,sq=.62,dark=1.):
    """one lump of earth: ink edge, brown body, a lit cap from the upper left"""
    n=r.randint(5,8); an=np.linspace(0,2*np.pi,n,endpoint=False)+r.uniform(0,1); R=q*r.uniform(.66,1.25,n); pt=np.stack([x+R*np.cos(an),y+R*np.sin(an)*sq],1); sh=lambda p:np.int32(np.round(p*16)); b=np.array([104,69,43])*r.uniform(.72,1.12)*dark
    for p,c in((pt+[1.2,1.8],(38,24,16)),(pt,tuple(b)),((pt-[x,y])*[.66,.52]+[x-q*.17,y-q*.20*sq],tuple(np.minimum(b*1.22+[8,6,3],255))),((pt-[x,y])*[.30,.22]+[x-q*.28,y-q*.34*sq],tuple(np.minimum(b*1.44+[14,10,5],255)))): cv2.fillPoly(F,[sh(p)],(*[float(v) for v in c],255.),cv2.LINE_AA,4)
def field():
    """the ploughed field again with crisp ridges: clods lie along every furrow, small far off, larger near us"""
    a=src(P+'field2.png'); al=a[...,3].copy(); b=cv2.GaussianBlur(a[...,:3],(0,0),2.2); a[...,:3]=np.clip(a[...,:3]+1.1*(a[...,:3]-b),0,255); h,w=al.shape; F=np.dstack([a[...,:3],np.full((h,w),255,np.float32)]).copy(order='C'); g=cv2.GaussianBlur(src(P+'field2.png')[...,:3].mean(-1),(0,0),sigmaX=26,sigmaY=2.); top=np.argmax(al>128,0)
    y=16.; row=0
    while y<h+20:
        u=min(1,y/h); q=1.9+7.*u**1.1; gap=9+25*u
        for x in np.arange(r.uniform(0,9),w,q*1.55):
            xx=x+r.normal(0,q*.5); X=int(np.clip(xx,0,w-1)); sag=.16*max(0,(xx-1300))*(1-u)+3*np.sin(xx*.006+row); yy=y+sag+r.normal(0,q*.32)
            if yy<top[X]+3 or r.rand()<.22: continue
            clod(F,xx,yy,q*r.uniform(.55,1.25),dark=.80+.22*r.rand())
        lx=np.arange(0,w,12.); ly=y+gap*.48+.16*np.maximum(0,lx-1300)*(1-u)+3*np.sin(lx*.006+row)+r.normal(0,.8,len(lx)); m=np.zeros((h,w),np.float32); cv2.polylines(m,[np.int32(np.stack([lx,ly],1).round())],False,1.,max(1,int(gap*.30)),cv2.LINE_AA); m=cv2.GaussianBlur(m,(0,0),max(.8,gap*.07))[...,None]*.50; F[...,:3]=F[...,:3]*(1-m)+np.array([48,30,20])*m; y+=gap; row+=1
    F[...,3]=al; k=.80; F[...,:3]=F[...,:3]*k+a[...,:3]*(1-k); save(P+'field3.png',F)
def earth():
    """turned earth: a long bank for the plough to sink into, a curl that rolls off the share (three states), and a heap for the wheel and hoofs"""
    F=np.zeros((130,1500,4),np.float32)
    for d in range(4):
        for x in np.arange(10,1490,9.): e=min(1,(x)/60,(1490-x)/50); clod(F,x+r.normal(0,5),36+d*21+r.normal(0,5)+(1-e)*30,(7+3.2*d)*r.uniform(.6,1.25)*max(.35,e),.72)
    save(P+'earthbank.png',F)
    for j in range(3):
        F=np.zeros((190,300,4),np.float32)
        for i in range(120): u=r.rand()**.8; x=30+240*u; hgt=112*np.exp(-((x-178-6*j)/62.)**2)+20; y=165-hgt*r.rand()**.7; clod(F,x,y,r.uniform(5,14)*(1.1-.4*(165-y)/130),.75)
        for i in range(16): clod(F,60+r.uniform(0,170),30+r.uniform(0,80)+j*5,r.uniform(2.5,5.5),.8)
        save(P+f'curl{j}.png',F)
def blades(n,w,h,seed,name,cols=((62,84,30),(92,116,40),(128,146,58),(168,176,84))):
    q=np.random.RandomState(seed); F=np.zeros((h+16,w,4),np.float32)
    for i in range(n):
        u=i/n; x=q.uniform(.1,.9)*w; L=h*q.uniform(.35,1.)*(1-1.1*abs(x/w-.5)**1.5); b=q.normal(0,.30)+(x/w-.5)*.55; t=np.linspace(0,1,9); X=x+b*L*t**1.7; Y=h+8-L*t*(1-.10*abs(b)*t); wd=q.uniform(.9,2.1)*(1-t)**.8+.35; c=np.array(cols[min(3,int(u*3.4*q.uniform(.5,1.3)))],float)*q.uniform(.75,1.12)
        pl=np.concatenate([np.stack([X-wd,Y],1),np.stack([X+wd,Y],1)[::-1]]); cv2.fillPoly(F,[np.int32(pl*16)],(*c,255.),cv2.LINE_AA,4)
    al=F[...,3]/255; X=np.arange(w)[None]; edge=h+2-9*np.abs(np.sin(X*.21+seed))-7*np.abs(np.sin(X*.083))-16*np.abs(X/w-.5)*2; F[...,3]=al*np.clip((edge-np.arange(h+16)[:,None])/(h*.34),0,1)*255
    save(P+name,F)
def plough():
    """less paper, more wood: the cream border goes from ten pixels to three, the wheel becomes round"""
    a=src(C+'plough_v.png'); Y,X=np.mgrid[0:a.shape[0],0:a.shape[1]].astype(np.float32); m=(a[...,3]>128).astype(np.uint8); d=cv2.distanceTransform(m,cv2.DIST_L2,5); k=np.clip(cv2.GaussianBlur(np.clip((d-9.5)/3,0,1),(0,0),3.2)*2.4-.7,0,1); ro=np.hypot(X-862,Y-410); k=np.where((ro>203)&(ro<262)&((Y>590)|((X<700)&(Y>560))|((X>1020)&(Y>560))),0,k)
    rim=np.clip(cv2.GaussianBlur(cv2.dilate(k,np.ones((7,7),np.uint8)),(0,0),1.1),0,1); o=np.dstack([a[...,:3]*k[...,None]+np.array([176,146,104])*(1-k[...,None]),rim*255*(1 if True else 0)]); save(V+'plough.png',o)
    b=src(P+'wheel_turn.png'); n=b.shape[0]; Y,X=np.mgrid[0:n,0:n].astype(np.float32); ro=np.hypot(X-(n-1)/2,Y-(n-1)/2); R0=n/2-7; fill=cv2.inpaint(b[...,:3].astype(np.uint8),((b[...,3]<200)&(ro<n/2)).astype(np.uint8),7,cv2.INPAINT_TELEA).astype(np.float32); e=np.clip(1-np.abs(ro-R0+3)/3.4,0,1)[...,None]*.8; save(V+'wheel.png',np.dstack([fill*(1-e)+np.array([52,34,22])*e,np.clip(R0-ro+.5,0,1)*255]))
def model(n,warm,cool,dst=None,rimcol=(150,124,88)):
    """give a flat cream animal a lit back, a shaded belly and drawn form, and take the sticker edge down"""
    a=src(C+n+'.png'); m=(a[...,3]>128).astype(np.uint8); d=cv2.distanceTransform(m,cv2.DIST_L2,5); h,w=m.shape; ys=np.where(m.any(1))[0]; u=np.clip((np.arange(h)-ys[0])/(ys[-1]-ys[0]),0,1)[:,None]; top=np.argmax(m,0); bot=h-1-np.argmax(m[::-1],0); Y=np.arange(h)[:,None]; q=np.clip((Y-top)/np.maximum(bot-top,1),0,1); q=cv2.GaussianBlur(.55*q+.45*u.astype(np.float64),(0,0),5)[...,None]; L=a[...,:3].mean(-1); hp=(L-cv2.GaussianBlur(L,(0,0),w/22.))[...,None]
    c=a[...,:3]+1.05*hp; g=np.clip((q-.28)/.62,0,1)**1.25; c=c*(np.array(warm)*(1-g)+np.array(cool)*g); e=np.clip(1-(d-5.5)/2.2,0,1)[...,None]; o=c*(1-e)+np.array(rimcol)*e; al=np.clip((d-1.5)/2,0,1); save(V+(dst or n)+'.png',np.dstack([np.clip(o,0,255),al*255]))
if __name__=='__main__':
    closing(); field(); earth(); plough(); blades(300,230,74,3,'tuft0.png'); blades(210,170,54,8,'tuft1.png'); blades(380,330,60,21,'tuft2.png')
    for n in('sheep1','sheep2','sheep3','lamb1','lamb2'): model(n,(1.10,1.07,1.02),(.56,.53,.52))
    for n in('swan1','swan2'): model(n,(1.03,1.05,1.06),(.62,.70,.80),rimcol=(128,130,120))
    model('pig',(1.16,1.0,.90),(.52,.42,.40),rimcol=(92,62,46))
    if len(sys.argv)>1: look(sys.argv[1],P+'closing2.png',P+'field3.png',P+'earthbank.png',P+'curl0.png',P+'tuft0.png',V+'plough.png',V+'wheel.png',V+'sheep1.png',V+'swan1.png',V+'pig.png',V+'lamb1.png',H=520)
