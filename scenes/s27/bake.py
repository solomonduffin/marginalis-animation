"""s27: pictures of its own. python -m kit.gpuq cpu "s27 bake" -- .venv/Scripts/python.exe scenes/s27/bake.py [hell man]
 assets/plates/s27/hellbig.jpg   the burning land (assets/plates/hell3, half size, all seven layers), hotter: glowing sky, black water, more light on the rocks
 assets/cut/s27/man_cap.png, man_bare.png, man_fright.png   the ploughman of s02: his blue cap alone; his head without it (hair painted from his own hair), eyes up; the same with an open mouth"""
import cv2,numpy as np,json,sys; cv2.setNumThreads(4); R='assets/plates/hell3/'; W=sys.argv[1:] or ['hell','man']
if 'hell' in W:
    L=json.load(open(R+'layers.json')); C=None; k=.5
    for l in L:
        a=cv2.resize(cv2.imread(R+l['file'],-1),None,fx=k,fy=k,interpolation=cv2.INTER_AREA).astype('f4'); x,y=int(l['at'][0]*k),int(l['at'][1]*k)
        if C is None: C=a[...,:3]; continue
        h,w=a.shape[:2]; h=min(h,C.shape[0]-y); w=min(w,C.shape[1]-x); a=a[:h,:w]; m=a[...,3:]/255.; C[y:y+h,x:x+w]=C[y:y+h,x:x+w]*(1-m)+a[...,:3]*m
    c=C/255.; H,Wd=c.shape[:2]; yy=np.linspace(0,1,H)[:,None,None]; l=(c@np.array([.114,.587,.299],'f4'))[...,None]
    c=l+(c-l)*1.35; c=np.clip(c,0,1)**.74*1.10
    sky=np.clip((.42-yy)/.16,0,1); hot=np.array([.42,.72,1.30],'f4'); c=c*(1-sky)+sky*(np.clip(c,0,2)*hot*1.12+np.array([.01,.02,.07],'f4')); blue=np.clip((C[...,0:1]-C[...,2:3])/255*6,0,1); c=c*(1-blue*.8)+blue*.8*l**.8*np.array([.55,.62,1.05],'f4')        # the cold corner of the old picture turns to ember too
    c=np.clip((c-.5)*1.10+.5,0,1); b=c[60:1500,700:2860]; cv2.imwrite('assets/plates/s27/hell_back27.png',(np.dstack([b,np.ones(b.shape[:2])])*255).astype(np.uint8)); q=cv2.imread('assets/plates/s27/wayB_hell_prow.png',-1).astype('f4')/255; q[...,:3]=np.clip(q[...,:3]*np.array([.95,1.02,1.18]),0,1); cv2.imwrite('assets/plates/s27/hell_prow27.png',(q*255).astype(np.uint8))
    cv2.imwrite('assets/plates/s27/hellbig.jpg',(c*255).astype(np.uint8),[1,93]); print('hell',c.shape)
if 'man' in W:
    k=4; s=cv2.imread('assets/cut/s02/cast4/ploughman/head.png',-1).astype('f4'); a=cv2.resize(s,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); a=np.clip(a,0,255); h,w=a.shape[:2]; b,g,r=a[...,0],a[...,1],a[...,2]; al=a[...,3]
    bl=((b>r+14)&(al>60)).astype(np.uint8); bl=cv2.morphologyEx(bl,cv2.MORPH_CLOSE,np.ones((17,17))); n,lab,st,_=cv2.connectedComponentsWithStats(bl); bl=(lab==1+np.argmax(st[1:,4])).astype(np.uint8)
    # the pale paper edge round the cap belongs to the cap
    rim=((al>30)&(bl==0)).astype(np.uint8); y,x=np.mgrid[0:h,0:w]; line=np.interp(x[0],[0,60*k,100*k,140*k,180*k,215*k,258*k],[118*k,95*k,66*k,58*k,62*k,90*k,120*k]); rim&=(y<line[None]).astype(np.uint8); cap=cv2.GaussianBlur(np.maximum(bl,rim).astype('f4'),(0,0),1.2)
    c=a.copy(); c[...,3]=al*cap; ys,xs=np.where(c[...,3]>10); cv2.imwrite('assets/cut/s27/man_cap.png',c[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.uint8))
    dist=cv2.distanceTransform((al>30).astype(np.uint8),cv2.DIST_L2,3); pale=((r>150)&(g>130)&(dist<11*k)&((x>185*k)|(x<48*k))|((x<46*k)&(y<128*k))).astype(np.uint8); pale=cv2.GaussianBlur(cv2.dilate(pale,np.ones((7,7))).astype('f4'),(0,0),1.5)
    d=a.copy(); d[...,3]*=(1-cv2.dilate(cap,np.ones((5,5))))*(1-pale); T=np.zeros((h,w,4),'f4'); T[...,:]=d; r_=np.random.RandomState(4); hair=np.zeros((h,w,3),'f4'); mask=np.zeros((h,w),np.uint8)
    P=np.array([(76,122),(66,104),(70,80),(86,56),(110,38),(140,30),(170,34),(196,50),(212,76),(214,104),(206,122),(198,110),(180,100),(150,92),(120,100),(100,120)],float)*k; cv2.fillPoly(mask,[np.round(P).astype(int)],255); mask=cv2.GaussianBlur(mask,(0,0),3)
    cols=[(52,74,104),(40,58,84),(70,96,130),(30,44,64),(60,86,118)]; hair[:]=cols[0]
    for i in range(700):          # strokes out of the parting over the skull, like the strands that are there
        u=r_.uniform(-1,1); R=r_.uniform(.45,1.04); L=r_.uniform(.4,1.); c0=cols[r_.randint(0,5)]; pt=[]
        for j in range(8): th=u*2.1*(1-L+L*j/7); pt.append(((143+70*R*np.sin(th))*k,(98-68*R*np.cos(th)*(1 if abs(th)<1.57 else .8))*k))
        cv2.polylines(hair,[np.round(np.array(pt)).astype(int)],False,(lambda m:tuple(float(v)*m for v in c0))(r_.uniform(.75,1.3)),int(r_.choice([2,3,5])),cv2.LINE_AA)
    under=mask.astype('f4')/255*255; A=T[...,3:]/255; o=np.zeros_like(T); o[...,:3]=hair*(1-A)+T[...,:3]*A; o[...,3]=np.maximum(under,T[...,3]); 
    # ink round the hair
    e=cv2.morphologyEx(mask,cv2.MORPH_GRADIENT,np.ones((5,5))).astype('f4')/255; o[...,:3]*=1-.55*e[...,None]*(1-A)
    def eye(o,cx,cy,rx,ry,ang,px,py):
        S_=lambda p:(int(p[0]*k),int(p[1]*k)); I=(26,28,36)
        cv2.ellipse(o,S_((cx,cy)),(int(rx*k),int(ry*k)),ang,0,360,(205,226,236,255),-1,cv2.LINE_AA); cv2.circle(o,S_((cx+px,cy+py)),int(3.1*k),(*I,255),-1,cv2.LINE_AA); cv2.ellipse(o,S_((cx,cy)),(int(rx*k),int(ry*k)),ang,0,360,(*I,255),int(1.3*k),cv2.LINE_AA); cv2.ellipse(o,S_((cx-1,cy-ry-5)),(int(rx*1.1*k),int(4*k)),ang,195,345,(*I,255),int(1.6*k),cv2.LINE_AA)
    q=o.copy(); eye(q,153,87,10.5,9.5,20,2.5,-4.); eye(q,190,102,7.5,8.5,30,2.,-4.); cv2.imwrite('assets/cut/s27/man_bare.png',np.clip(q,0,255).astype(np.uint8))
    f=o.copy(); eye(f,153,87,12,12,20,1.5,-1.); eye(f,190,102,8.5,10.5,30,1.,-1.); cv2.ellipse(f,(int(150*k),int(151*k)),(int(9*k),int(13*k)),20,0,360,(28,20,52,255),-1,cv2.LINE_AA); cv2.ellipse(f,(int(150*k),int(151*k)),(int(9*k),int(13*k)),20,0,360,(30,34,60,255),int(1.6*k),cv2.LINE_AA); cv2.imwrite('assets/cut/s27/man_fright.png',np.clip(f,0,255).astype(np.uint8))
    z=[cv2.imread('assets/cut/s27/'+n+'.png',-1).astype('f4') for n in('man_cap','man_bare','man_fright')]; z=[np.pad(v,((0,h-v.shape[0]),(0,w-v.shape[1]),(0,0))) for v in z]; v=np.hstack(z); m=v[...,3:]/255; cv2.imwrite('out/check/s27_man.png',(v[...,:3]*m+(150,130,150)*(1-m)).astype(np.uint8))
if 'rig' in W or 'man' in W:
    # a rig of his own: the near arm of the ploughman as two parts (upper arm, forearm with hand), so that he can take off his cap; the robe under it filled from its own folds
    import os; D='assets/cut/s27/ploughman/'; os.makedirs(D,exist_ok=True); src='assets/cut/s02/cast4/ploughman/'; T=cv2.imread(src+'torso.png',-1); h,w=T.shape[:2]
    def poly(P,b=1.2): m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.array(P)],255); return cv2.GaussianBlur(m,(0,0),b).astype('f4')/255
    up=[(72,196),(100,150),(128,148),(152,190),(156,286),(138,330),(96,350),(56,344),(58,250)]; fo=[(64,300),(100,284),(152,290),(205,336),(262,338),(276,352),(270,384),(250,400),(200,382),(140,376),(90,368),(58,350)]
    for n,P in(('up',up),('fore',fo)):
        a=T.astype('f4').copy(); a[...,3]*=poly(P); e=cv2.morphologyEx((poly(P,.1)*255).astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((3,3))).astype('f4')/255; a[...,:3]*=1-.5*cv2.GaussianBlur(e,(0,0),.8)[...,None]; cv2.imwrite(D+n+'.png',a.astype(np.uint8))
    b=T.astype('f4').copy(); A=np.zeros_like(b); A[290:400,150:300]=T[180:290,150:300]; A[180:400,40:150]=cv2.flip(cv2.resize(T[190:290,160:270].astype('f4'),(110,220)),1)[...,:4]; m=np.maximum(poly(fo,3)*(np.arange(w)[None]<285),poly(up,3)*(np.arange(w)[None]>70))[...,None]; A[...,3]=T[...,3]; b=b*(1-m)+A*m; b[...,3]=T[...,3]; cv2.imwrite(D+'torso.png',np.clip(b,0,255).astype(np.uint8))
    for n in('bare','fright'): q=cv2.imread(f'assets/cut/s27/man_{n}.png',-1).astype('f4'); al=q[...,3:]/255; q=np.concatenate([q[...,:3]*al,q[...,3:]],-1); q=cv2.resize(q,(259,202),interpolation=cv2.INTER_AREA); q[...,:3]/=np.maximum(q[...,3:]/255,1e-3); cv2.imwrite(D+n+'.png',np.clip(q,0,255).astype(np.uint8))
    q=cv2.imread('assets/cut/s27/man_cap.png',-1); q=cv2.resize(q,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA); cv2.imwrite(D+'cap.png',q)
    for n in('head','legL','legR'): cv2.imwrite(D+n+'.png',cv2.imread(src+n+'.png',-1))
    r=json.load(open(src+'rig.json')); p=r['parts']; p['head']['faces']=dict(calm='head.png',bare='bare.png',fright='fright.png'); p['up']=dict(img='up.png',pivot=[108,190],z=6,parent='torso',at=[108,190]); p['fore']=dict(img='fore.png',pivot=[96,326],z=7,parent='up',at=[96,326]); p['cap']=dict(img='cap.png',pivot=[q.shape[1]*.62,q.shape[0]*.72],z=8,parent='fore',at=[262,360],grp='cap'); json.dump(r,open(D+'rig.json','w'),indent=1); print('rig',q.shape)
