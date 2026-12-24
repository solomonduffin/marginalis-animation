"""Everything that is painted over a scan in the parade, painted the old way: hairs of a brush, uneven edges, thin and thick colour. Run after bake_faces, bake_portrait and bake_own; reads the older pictures from assets/cut/s06/old/.
smile_*_rig.png  the smile of Order: three brown-red strokes, and the red of the cheek hatched like the painter's own cheek
tear.png, trail.png  a touch of white lead with a thin grey shadow; the wet way it runs, which takes a little of the smile with it
port0/portl/portr.png  the slit in the robe (white paper, blue and gold scraps) and the white rim beside it are painted red
easel.png  the scraps of white paper between its legs are gone
brush.png, brush2.png  her brush, with hairs
pat1..3.png  the patch over the poppy, stroke by stroke, orange"""
import sys; sys.path[:0]=['scenes/s06','.']
import numpy as np,cv2; from PIL import Image; cv2.setNumThreads(4)
O='assets/cut/s06/'; K='assets/cut/cast/'; SP='C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/s06/'
rgba=lambda f:np.asarray(Image.open(f).convert('RGBA')).astype(np.float32).copy()
sv=lambda a,n:Image.fromarray(np.clip(a,0,255).round().astype(np.uint8)).save(O+n+'.png')
def noise(shape,s,seed): n=cv2.GaussianBlur(np.random.RandomState(seed).randn(*shape).astype(np.float32),(0,0),s); return n/max(1e-6,n.std())
def curve(P,n=260):
    """a smooth line through the points (Catmull-Rom), n points at even distance"""
    P=np.asarray(P,np.float32); Q=np.concatenate([[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]]); o=[]
    for i in range(1,len(Q)-2):
        for t in np.linspace(0,1,60,endpoint=False): a,b,c,d=Q[i-1:i+3]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o=np.array(o+[P[-1]]); s=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(o,axis=0).T))]); u=np.linspace(0,s[-1],n); return np.stack([np.interp(u,s,o[:,0]),np.interp(u,s,o[:,1])],1),s[-1]
def stroke(im,P,w,col,seed=0,dry=.35,alpha=.95,dark=.62,hairs=9,wet=.25,taper=(.10,.30)):
    """lays one brush stroke on a picture (float RGBA). w: half width; dry: how early the hairs run out of colour; dark: colour at the edge where it gathers"""
    C,L=curve(P); H,W=im.shape[:2]; m=w*1.6+4; x0,y0=np.floor(np.maximum(0,C.min(0)-m)).astype(int); x1,y1=np.ceil(np.minimum([W,H],C.max(0)+m)).astype(int); yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); sh=xx.shape
    best=np.full(sh,1e9,np.float32); idx=np.zeros(sh,np.int32)
    for i in range(len(C)): d=(xx-C[i,0])**2+(yy-C[i,1])**2; q=d<best; best[q]=d[q]; idx[q]=i
    T=np.gradient(C,axis=0); T/=np.hypot(T[:,0],T[:,1])[:,None]+1e-6; v=-(xx-C[idx,0])*T[idx,1]+(yy-C[idx,1])*T[idx,0]; along=(xx-C[idx,0])*T[idx,0]+(yy-C[idx,1])*T[idx,1]; u=(idx/(len(C)-1)*L+along)/L
    r=np.random.RandomState(seed); k=np.linspace(0,1,64); h=w*(1+.13*np.interp(k*9,np.arange(10),r.randn(10))+.05*r.randn(64)); prof=np.clip(k/taper[0],.35,1)**.6*np.clip((1-k)/taper[1],0,1)**.55; hw=np.interp(np.clip(u,0,1),k,h*np.maximum(prof,.06)); up=1+.10*noise(sh,max(1.2,w*.22),seed+3); dn=np.abs(v)/np.maximum(hw,.6)*up
    a=np.clip((1.02-dn)*np.maximum(hw,1)/1.5+.5,0,1)*np.clip((u+.01)*L/2,0,1)*np.clip((1.01-u)*L/2,0,1)
    n=max(3,int(hairs)); lane=np.clip((v/np.maximum(w,1)+1)/2*n,0,n-.001); hr=r.uniform(-1,1,n+2); hv=np.interp(lane,np.arange(n+2),hr); run=cv2.GaussianBlur(noise((256,n+2),(1),seed+9),(1,41),0); run/=run.std()+1e-6; rv=run[np.clip((u*255).astype(int),0,255),lane.astype(int)]
    grain=noise(sh,1.0,seed+5); load=1-np.clip((u-(1-dry*1.5))/(dry*1.5+1e-6),0,1.2); a*=np.clip(1.15-np.clip(.62-load,0,1)*1.7+.30*rv*(1.15-load)+.20*grain*(1.15-load)+.06*hv,0,1)
    edge=np.clip((dn-.62)/.38,0,1); c=np.array(col,np.float32)*(1+.10*hv+.07*rv+.035*grain)[...,None]*(1-(1-dark)*edge*wet*1.6)[...,None]; a=np.clip(a*alpha*(1-.12*(1-edge)*wet),0,1)[...,None]
    D=im[y0:y1,x0:x1]; ao=a+D[...,3:]/255*(1-a); D[...,:3]=np.where(ao>1e-4,(c*a+D[...,:3]*D[...,3:]/255*(1-a))/np.maximum(ao,1e-4),c); D[...,3:]=ao*255
def over(a,b): x=b[...,3:]/255; ao=x+a[...,3:]/255*(1-x); o=a.copy(); o[...,:3]=np.where(ao>1e-4,(b[...,:3]*x+a[...,:3]*a[...,3:]/255*(1-x))/np.maximum(ao,1e-4),0); o[...,3:]=ao*255; return o
R=3
H=dict(ploughman_rig=(153,134,64,10),builder1_rig=(77,150,54,8),builder2_rig=(145,125,48,6),poet_rig=(148,262,104,17),painter_rig=(436,452,98,-7))
def smile(n):
    x,y,w,rot=H[n]; big=rgba(O+f'mouth0_{n}.png'); h=Image.open(K+n+'/head.png').convert('RGBA'); hh=np.asarray(h.resize((big.shape[1],big.shape[0]),Image.LANCZOS))[...,3].astype(np.float32); Q=4 if w<70 else 2; W_=int(w*2.4*R)*Q//2; im=np.zeros((W_,W_,4),np.float32); k=w*R*Q/2; a=np.radians(rot); c,s=np.cos(a),np.sin(a); pt=lambda q:[(W_/2+(px*c-py*s)*k,W_/2+(px*s+py*c)*k) for px,py in q]; pr=n=='painter_rig'; e=.50 if not pr else .455; sd=sum(map(ord,n))
    # the red of the cheek: short slanted strokes side by side
    r=np.random.RandomState(sd)
    for sg in((-1,1) if not pr else ()):
        for j in range(6): X=sg*.60+(j-2.5)*.050+r.uniform(-.012,.012); Y=-.33+r.uniform(-.03,.03); l=r.uniform(.085,.125); stroke(im,pt([(X+.045,Y-l),(X+.01,Y),(X-.035,Y+l)]),k*.0105,(190,84,60),seed=sd+j+(7 if sg>0 else 0),alpha=.62,dry=.5,hairs=3)
    # three strokes: the long one goes down and up again, a second, lighter one lies under its middle, a last short one mends the corner
    M=1. if n in('painter_rig','poet_rig') else 1.25 if n=='ploughman_rig' else 1.55
    stroke(im,pt([(-.255,.055),(-.10,.128),(.06,.138),(.235,.062)]),k*.040*M,(168,58,38),seed=sd+31,alpha=.82,dry=.62,hairs=7,taper=(.2,.45))
    stroke(im,pt([(-.505,-.185),(-.44,-.075),(-.27,.050),(-.02,.105),(.24,.055),(.41,-.055),(e,-.150)]),k*.033*M,(108,38,26),seed=sd+32,alpha=.95,dry=.50,hairs=7,taper=(.16,.55))
    stroke(im,pt([(-.565,-.150),(-.515,-.195),(-.455,-.222)]),k*.026*M,(112,40,28),seed=sd+33,alpha=.92,dry=.4,hairs=5,taper=(.2,.5))
    if not pr: stroke(im,pt([(.425,-.205),(.49,-.165),(.535,-.118)]),k*.022*M,(112,40,28),seed=sd+34,alpha=.9,dry=.5,hairs=5,taper=(.2,.5))
    im=cv2.resize(im*np.concatenate([np.repeat(im[...,3:]/255,3,-1),np.ones_like(im[...,3:])],-1),(W_*2//Q,W_*2//Q),interpolation=cv2.INTER_AREA); al=np.maximum(im[...,3:],1e-3)/255; im[...,:3]=np.where(im[...,3:]>.5,im[...,:3]/al,0)
    lay=np.zeros_like(big); s0=im.shape[0]; X0,Y0=int(round(x*R-s0/2)),int(round(y*R-s0/2)); xa,ya=max(0,X0),max(0,Y0); xb,yb=min(big.shape[1],X0+s0),min(big.shape[0],Y0+s0); lay[ya:yb,xa:xb]=im[ya-Y0:yb-Y0,xa-X0:xb-X0]; lay[...,3]=np.minimum(lay[...,3],hh); sv(over(big,lay),f'smile_{n}'); return np.asarray(h).astype(np.float32),hh
def tear():
    # a touch of white lead: thick, not quite even, one thin grey shadow on the left and below. 180 x 270, shown at a third
    H_,W_=270,180; im=np.zeros((H_,W_,4),np.float32); yy,xx=np.mgrid[:H_,:W_].astype(np.float32); t=np.clip((yy-22)/205,0,1); hw=(3+44*t**1.7)*np.sqrt(np.clip(1-((yy-178)/50).clip(0,1)**2,0,1))*(yy<229); cx=92+4*np.sin(yy/45); n1=noise((H_,W_),9,3); n2=noise((H_,W_),1.3,4); d=hw-np.abs(xx-cx)+n1*1.5; a=np.clip(d/3+.4,0,1)*np.clip((yy-20)/6,0,1)
    f=(xx-cx)/np.maximum(hw,3); br=cv2.GaussianBlur(np.random.RandomState(6).randn(H_,W_).astype(np.float32),(0,0),1.6); br=cv2.GaussianBlur(br,(1,31),0); br/=br.std(); L=231+13*np.clip(f*.8+.1,-1,1)+7*br+3*n2; c=np.stack([L,L*.985,L*.945],-1); g=np.clip((-f-.30+.12*n1)/.5,0,1)*np.clip(t*1.6,0,1); g=np.maximum(g,np.clip((yy-196+n1*3-14*f)/26,0,1)); c=c*(1-.50*g[...,None])+np.array([112,116,124],np.float32)*.50*g[...,None]
    line=np.clip(1-np.abs(d-3.2)/3.4,0,1)*np.clip(-f*1.3+.35+.7*np.clip((yy-150)/60,0,1)+.25*n1,0,1); c=c*(1-.72*line[...,None])+np.array([92,88,90],np.float32)*.72*line[...,None]; lit=np.exp(-((xx-cx-15)/11)**2-((yy-172)/24)**2)*np.clip(.8+.3*br,0,1); c+=lit[...,None]*np.array([16,17,18]); a*=(hw>.5); sv(np.dstack([c,a*250]),'tear')
def trail():
    # in the pixels of her head, three times as large: from the lid down over the painted smile, whose red it carries on
    W_,H_=541*R,600*R; im=np.zeros((H_,W_,4),np.float32); q=[(437,388),(433,404),(428,424),(425,446),(421,470),(420,492)]; stroke(im,[(a*R-2.2*R/3,b*R) for a,b in q],3.6,(120,116,120),seed=4,alpha=.50,dry=.05,hairs=3,taper=(.2,.05)); stroke(im,[(a*R+1.6,b*R) for a,b in q],2.3,(236,230,214),seed=5,alpha=.62,dry=.05,hairs=3,taper=(.2,.05)); stroke(im,[(424*R,452*R),(422*R,466*R),(420.5*R,480*R),(420*R,496*R)],4.6,(150,58,42),seed=6,alpha=.62,dry=.5,hairs=3,taper=(.05,.3)); sv(im,'trail')
def ports():
    for n in('port0','portl','portr'):
        a=rgba(O+'old/'+n+'.png'); H_,W_=a.shape[:2]; f=a[...,:3]; y,x=np.mgrid[:H_,:W_]; robe=f.copy()
        # the slit: the cloth beside it carried over, fold for fold
        P=np.array([(429,528),(440,540),(452,600),(456,646),(396,646),(402,606),(414,560)],np.int32); m=np.zeros((H_,W_),np.uint8); cv2.fillPoly(m,[P],255); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3))),(0,0),1.8).astype(np.float32)[...,None]/255; src=np.roll(f,74,1); src=cv2.GaussianBlur(src,(0,0),.6); f=f*(1-m)+src*m
        # the pale rim on the right: red, going dark to an inked edge
        z=(x>428)&(x<491)&(y>388)&(y<641); L=f@np.array([.3,.59,.11],np.float32); red=f[...,0]-f[...,1]; pale=np.clip((96-red)/40,0,1)*z*np.clip((y-388)/20,0,1); gold=(f[...,0]-f[...,2]>95)&(f[...,1]>110); pale[gold&(red<96)]=0; pale=cv2.GaussianBlur(cv2.morphologyEx(pale.astype(np.float32),cv2.MORPH_CLOSE,np.ones((5,5))),(0,0),.8)[...,None]
        l=np.clip(L/255,0,1)[...,None]; col=np.array([58,10,16],np.float32)*(1-l)+np.array([176,34,28],np.float32)*l; f=f*(1-pale)+col*pale
        frame=(x<38)|(x>=W_-42+0)|(y>=H_-44)|(y<42); f=np.where(frame[...,None],a[...,:3],f); a[...,:3]=f; sv(a,n)
def easel():
    a=rgba(O+'old/easel.png'); c=a[...,:3]; H_,W_=a.shape[:2]; y,x=np.mgrid[:H_,:W_]; pale=(c.min(-1)>150)&(c.max(-1)-c.min(-1)<75)&(a[...,3]>40)&(cv2.distanceTransform((a[...,3]>40).astype(np.uint8),cv2.DIST_L2,5)<34)&(y>900); k=cv2.dilate(pale.astype(np.uint8),np.ones((5,5))); m=cv2.GaussianBlur(k.astype(np.float32),(0,0),1.)[...,None]; q=np.array([84,58,38],np.float32)+noise((H_,W_),2.,2)[...,None]*6; a[...,:3]=c*(1-m)+q*m
    w=(x>880)&(x<929)&(y>895)&(y<985); red=w&(c[...,0]-c[...,1]>42)&(c[...,2]<90)&(c[...,1]<62); wh=w&(c.min(-1)>120); k=cv2.GaussianBlur(cv2.dilate((red|wh).astype(np.uint8),np.ones((3,3))).astype(np.float32),(0,0),.8)[...,None]; a[...,:3]=a[...,:3]*(1-k)+(np.array([50,34,30],np.float32)+noise((H_,W_),2.,2)[...,None]*4)*k      # the corner where the legs meet: shadow, not paper
    z=(x>652+(1362-y)*.497+48)&(x<929)&(y>984)&(y<1340)&(c.min(-1)>112)&(c.max(-1)-c.min(-1)<92); z=cv2.dilate(z.astype(np.uint8),np.ones((7,7))); a[...,3]*=1-cv2.GaussianBlur(z.astype(np.float32),(0,0),1.2); sv(a,'easel')
def brushes():
    for n,col,dk in(('brush',(190,40,26),(120,22,18)),('brush2',(244,170,72),(150,74,24))):
        im=np.zeros((92,1400,4),np.float32); r=np.random.RandomState(3); yc=46
        stroke(im,[(10,yc-2),(360,yc+1),(700,yc),(1010,yc)],13,(120,70,38),seed=11,alpha=1,dry=.02,hairs=11,dark=.35,wet=.6,taper=(.25,.005)); stroke(im,[(60,yc-4),(420,yc-4),(960,yc-5)],2.6,(188,130,76),seed=12,alpha=.8,dry=.3,hairs=3)      # wood, and light along it
        for j in range(24): X=1000+j*5.6+r.uniform(-1,1); stroke(im,[(X+3,yc-15+r.uniform(-1.5,1.5)),(X+1,yc),(X-2,yc+15+r.uniform(-1.5,1.5))],2.9,(196,152,82) if j%3 else (112,74,40),seed=20+j,alpha=.95,dry=.1,hairs=2,taper=(.1,.1))      # wound with thread
        for j in range(46):      # the hairs; a few stand off
            q=(j-22.5)/22.5; off=q*15; tip=1392-abs(q)**1.6*62+r.uniform(-22,8); out=q*2.+r.uniform(-3,3)+(r.choice([-9,9]) if j%11==5 else 0); C=np.array(col)*r.uniform(.72,1.18) if r.rand()<.86 else np.array(dk); stroke(im,[(1126,yc+off*.85),(1210,yc+off*1.35),(1310,yc+off*.85),(tip,yc+out)],2.9,C,seed=60+j,alpha=.95,dry=.18,hairs=2,taper=(.02,.25))
        stroke(im,[(1128,yc+13),(1210,yc+20),(1300,yc+13),(1372,yc+4)],3.,dk,seed=150,alpha=.8,dry=.2,hairs=3); stroke(im,[(1160,yc-9),(1235,yc-11),(1310,yc-6)],3.6,np.minimum(255,np.array(col)*1.25+25),seed=151,alpha=.75,dry=.5,hairs=4)
        sv(cv2.resize(im,(700,46),interpolation=cv2.INTER_AREA),n)
def patch():
    # the frame of the pictures: u .06 to .38, v .30 to .64 of the portrait (169 x 231 of its pixels), four times as large
    W_,H_=676,924; im=np.zeros((H_,W_,4),np.float32); X=lambda u:(u-.06)/.32*W_; Y=lambda v:(v-.30)/.34*H_; r=np.random.RandomState(4); k=0
    # three goes of the brush (PLAY in scene.py knows where each one ends): across the heart, back over the top, down over stem and leaf. The gold ochre of the portrait's own ground, darker where the red of the poppy is dragged along
    rows=[(1,v) for v in(.412,.434,.456)]+[(2,v) for v in(.392,.371,.350)]+[(3,v) for v in(.478,.500,.522,.544,.566,.588,.610)]; G=[(204,122,42),(212,136,46),(206,130,48),(216,142,50),(200,126,42)]; last=0
    for j,(k,v) in enumerate(rows):
        if k!=last and last: sv(im,f'pat{last}')
        last=k; bk=(k==2)^(j%3==2); u0,u1=(.088,.312) if not bk else (.310,.092); u0+=r.uniform(-.010,.012); u1+=r.uniform(-.014,.010); col=np.array(G[r.randint(5)],float); col=col*.72+np.array([196,72,34])*.28 if k==1 else col*.88+np.array([196,80,36])*.12 if k==2 else col
        q=[(X(u0),Y(v)+7),(X(u0*.66+u1*.34),Y(v)-7+r.uniform(-5,5)),(X(u0*.33+u1*.67),Y(v)-3+r.uniform(-5,5)),(X(u1),Y(v)+6)]
        stroke(im,q,r.uniform(36,43),col,seed=70+j,alpha=.98,dry=.20,hairs=13,dark=.80,wet=.16,taper=(.12,.16))
        for i in range(4): z=r.uniform(-.7,.7)*36; a0=r.uniform(.03,.4); a1=a0+r.uniform(.3,.55); P=np.array(q); L=lambda t:P[0]*(1-t)+P[-1]*t+np.array([0,z-8*np.sin(t*3.1)]); stroke(im,[L(a0),L((a0+a1)/2),L(min(.95,a1))],r.uniform(2,4.5),[(176,60,32),(232,176,82),(160,92,32),(224,162,70)][r.randint(4) if k<3 else 1+r.randint(3)],seed=200+j*9+i,alpha=.55,dry=.6,hairs=3,taper=(.2,.5))
    sv(im,f'pat{last}')
if __name__!='__main__': sys.argv=['','none']
todo=sys.argv[1:] or ['smile','tear','trail','ports','easel','brushes','patch']
if 'smile' in todo: [smile(n) for n in H]
for f in(tear,trail,ports,easel,brushes,patch):
    if f.__name__ in todo: f(); print(f.__name__)
