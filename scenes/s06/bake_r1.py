"""Round 1 of repairs (24 Dec, 13:00), all from art already in this scene. Run after every older bake.
portgl/portgr.png   the portrait looking aside with GOLD eyes, a little larger (white eyes are kept for the moment when he is himself)
poppy_head3.png, petal3.png   the poppy without its lowest petal, and that very petal
pt_*.png   the painter: a neck that goes down into her dress, the dress in front of it, a glad face, the finger that lies over the brush"""
import sys; sys.path[:0]=['scenes/s06','.']
import numpy as np,cv2; from PIL import Image,ImageDraw
from bake_paint import stroke,noise,rgba,O
sv=lambda a,n:Image.fromarray(np.clip(a,0,255).round().astype(np.uint8)).save(O+n+'.png')
def poly(shape,P,blur=1.):
    g=Image.new('L',(shape[1]*2,shape[0]*2),0); ImageDraw.Draw(g).polygon([(x*2,y*2) for x,y in P],fill=255); g=np.asarray(g.resize((shape[1],shape[0]),Image.LANCZOS)).astype(np.float32)/255; return cv2.GaussianBlur(g,(0,0),blur) if blur else g
def eyes():
    p0=rgba(O+'port0.png')
    for n in 'lr':
        a=rgba(O+f'port{n}.png'); f=a[...,:3]; d=np.abs(f-p0[...,:3]).max(-1); L=f.mean(-1); sat=f.max(-1)-f.min(-1); H,W=L.shape; yy,xx=np.mgrid[:H,:W].astype(np.float32)
        out=f.copy()
        for cx,cy,rx,ry in((192,243,14.5,10.5),(249,244,18.5,12)):
            m=np.clip(1.25-((xx-cx)/rx)**2-((yy-cy)/ry)**2,0,.25)*4; g=np.clip((L-120)/70,0,1)*m; gold=np.stack([np.full_like(L,250),np.full_like(L,206),np.full_like(L,70)],-1)*(L/225)[...,None].clip(.5,1.05); q=f*(1-g[...,None])+gold*g[...,None]
            k=1.32; mx=((xx-cx)/k+cx).astype(np.float32); my=((yy-cy)/k+cy).astype(np.float32); big=cv2.remap(q,mx,my,cv2.INTER_CUBIC); mb=np.clip(1.12-((xx-cx)/(rx*k*.94))**2-((yy-cy)/(ry*k*.92))**2,0,.12)/.12; out=out*(1-mb[...,None])+big*mb[...,None]
        a[...,:3]=out; sv(a,f'portg{n}')
def poppy():
    a=rgba(O+'poppy_head2.png'); H,W=a.shape[:2]; P=np.array([(20,566),(110,600),(180,602),(245,566),(300,552),(365,556),(436,526),(456,600),(500,672),(560,716),(610,742),(600,860),(0,860),(0,566)])/2.5
    m=poly((H,W),P,.7); edge=np.clip(1-np.abs(cv2.GaussianBlur(m,(0,0),1.6)-.5)*2.6,0,1)[...,None]*.65
    b=a.copy(); b[...,:3]=b[...,:3]*(1-edge)+np.array([96,22,14.])*edge
    h=b.copy(); h[...,3]*=1-m; sv(h,'poppy_head3'); q=b.copy(); q[...,3]*=m; ys,xs=np.where(q[...,3]>8); bb=(xs.min(),ys.min(),xs.max()+1,ys.max()+1); print('petal3 box in the head',bb,'of',(W,H)); sv(q[bb[1]:bb[3],bb[0]:bb[2]],'petal3')
def painter():
    K='assets/cut/cast/painter_rig/'; h=rgba(K+'head.png'); H,W=h.shape[:2]; E=np.zeros((H+90,W,4),np.float32); E[:H]=h
    # the neck goes on downwards: its own last skin, mirrored
    src=h[528:574,306:404,:3]; col=cv2.GaussianBlur(src,(0,0),6); tone=col.mean(0,keepdims=True); hgt=E.shape[0]-556; body=np.repeat(cv2.resize(tone,(200,1)),hgt,0); r=np.concatenate([src[::-1],src]*3,0)[:hgt]; r=cv2.resize(r,(200,hgt)); fine=r-cv2.GaussianBlur(r,(0,0),7); body=body+fine; body*=np.linspace(1,.93,hgt)[:,None,None]
    lay=np.zeros_like(E); lay[556:,268:468,:3]=body; m=poly(E.shape[:2],[(287,556),(432,556),(440,585),(470,690),(262,690),(276,600)],1.); lay[...,3]=m*255
    E[566:,:,3]=np.where(np.arange(W)[None]>300,E[566:,:,3]*np.clip(1-(np.arange(566,H+90)[:,None]-566)/8.,0,1),E[566:,:,3]*0)      # the old cut edge and the scrap of blue go
    E[528:,440:,3]=np.where(E[528:,440:,2]-E[528:,440:,0]>18,0,E[528:,440:,3]); al=np.clip((np.arange(556,H+90)-556)/14.,0,1)[:,None,None]
    A=E[556:]; B=lay[556:]; w=(B[...,3:]/255)*al; oa=w+A[...,3:]/255*(1-w); A[...,:3]=np.where(oa>1e-3,(B[...,:3]*w+A[...,:3]*A[...,3:]/255*(1-w))/np.maximum(oa,1e-3),0); A[...,3:]=oa*255
    stroke(E,[(286,498),(290,540),(284,590),(268,640)],2.2,(70,56,56),seed=3,alpha=.8,dry=.2,hairs=3); stroke(E,[(420,520),(428,556),(440,600),(462,650)],2.4,(62,50,52),seed=4,alpha=.85,dry=.2,hairs=3)
    sv(E,'pt_head')
    # glad: the eye shut in a bow, a high brow, a warm cheek
    G=E.copy(); u=np.zeros(G.shape[:2],np.uint8); cv2.ellipse(u,(443,365),(33,25),0,0,360,255,-1); u[:, 484:]=0; sk=cv2.inpaint(np.clip(G[...,:3],0,255).astype(np.uint8),u,7,cv2.INPAINT_TELEA).astype(np.float32); s=cv2.GaussianBlur((u>0).astype(np.float32),(0,0),2)[...,None]; G[...,:3]=G[...,:3]*(1-s)+(sk+3*noise(u.shape,.9,5)[...,None])*s
    stroke(G,[(412,374),(424,360),(442,353),(460,357),(472,369)],3.4,(44,34,36),seed=6,alpha=.97,dry=.1,hairs=4,taper=(.1,.15))
    for i,(x0,y0,x1,y1) in enumerate(((414,372,406,378),(420,364,411,367),(428,357,421,356))): stroke(G,[(x0,y0),(x1,y1)],1.5,(44,34,36),seed=20+i,alpha=.9,dry=.2,hairs=2)
    for i in range(11): x=356+i*8.4; y=418+5*np.sin(i*1.7); stroke(G,[(x+9,y-22),(x,y),(x-8,y+22)],2.5,(206,84,62),seed=40+i,alpha=.42,dry=.5,hairs=3)
    sv(G,'pt_glad')
    # the dress: the stub of neck goes, and what lies in front of the neck becomes a piece of its own
    t=rgba(K+'torso.png'); TH,TW=t.shape[:2]; neck=[(495,-9),(720,-9),(716,84),(702,96),(690,116),(664,139),(626,147),(592,144),(556,130),(528,108),(512,84),(506,60)]; m=poly((TH,TW),neck,.8); f=t.copy(); f[...,3]*=1-m; f[...,3]*=np.clip((235-np.arange(TH)[:,None])/60.,0,1); sv(f,'pt_collar'); b=t.copy(); y=np.arange(TH)[:,None]; b[...,3]*=1-m*np.clip((96-y)/10.,0,1); b[...,:3]*=1-(m*.22)[...,None]; sv(b,'pt_torso')
    q=rgba(K+'foreR.png'); m=poly(q.shape[:2],[(262,66),(322,0),(403,0),(403,34),(352,48),(318,72),(296,96)],1.); q[...,3]*=m; sv(q,'pt_finger')
def strokes():
    """her poppy as it comes from the brush (own1..3, then ownflower.png), and the painting out from top to bottom, one broad zigzag (out1..6). scene.py knows where the brush ends each time (PAINT, WIPE)"""
    a=rgba(O+'ownflower.png'); H,W=a.shape[:2]; yy,xx=np.mgrid[:H,:W].astype(np.float32); hd=a.copy(); c=(115,132); disc=np.clip(127-np.hypot(xx-c[0],yy-c[1]),0,1); st=a.copy(); st[...,3]*=1-disc; st[...,3]*=np.clip((np.hypot(xx-c[0],yy-c[1])-150)/2,0,1)*(yy<232)+(yy>=232)*((st[...,0]-st[...,1]<40)|(yy>300))
    o=st.copy(); o[...,3]*=np.clip((yy-330)/3,0,1)*np.clip((208-xx)/2,0,1); sv(o,'own1'); sv(st,'own2')
    hd[...,3]*=disc; k=.5; big=cv2.warpAffine(np.dstack([hd[...,:3]*hd[...,3:]/255,hd[...,3]]),np.float32([[k,0,158-k*c[0]],[0,k,186-k*c[1]]]),(W,H),flags=cv2.INTER_AREA); w=big[...,3:]/255; o=st.copy(); oa=w+o[...,3:]/255*(1-w); o[...,:3]=np.where(oa>1e-3,(big[...,:3]+o[...,:3]*o[...,3:]/255*(1-w))/np.maximum(oa,1e-3),0); o[...,3:]=oa*255; sv(o,'own3')
    W_,H_=676,924; im=np.zeros((H_,W_,4),np.float32); X=lambda u:(u-.06)/.32*W_; Y=lambda v:(v-.30)/.34*H_; r=np.random.RandomState(4); G=[(204,122,42),(212,136,46),(206,130,48),(216,142,50),(200,126,42)]
    V=[.350,.371,.392,.412,.434,.456,.478,.500,.522,.544,.566,.588,.610]; S_=[0,0,1,1,2,2,3,3,4,4,5,5,5]
    for j,(v,k) in enumerate(zip(V,S_)):
        if j and S_[j-1]!=k: sv(im,f'out{k}')
        bk=k%2==1; u0,u1=(.088,.335) if not bk else (.333,.092); u0+=r.uniform(-.010,.010); u1+=r.uniform(-.012,.010); col=np.array(G[r.randint(5)],float); col=col*.80+np.array([196,72,34])*.20 if .37<v<.47 else col
        q=[(X(u0),Y(v)+7),(X(u0*.66+u1*.34),Y(v)-7+r.uniform(-5,5)),(X(u0*.33+u1*.67),Y(v)-3+r.uniform(-5,5)),(X(u1),Y(v)+6)]; stroke(im,q,r.uniform(37,44),col,seed=70+j,alpha=.98,dry=.20,hairs=13,dark=.80,wet=.16,taper=(.12,.16))
        for i in range(4): z=r.uniform(-.7,.7)*36; a0=r.uniform(.03,.4); a1=a0+r.uniform(.3,.55); P=np.array(q); L=lambda t:P[0]*(1-t)+P[-1]*t+np.array([0,z-8*np.sin(t*3.1)]); stroke(im,[L(a0),L((a0+a1)/2),L(min(.95,a1))],r.uniform(2,4.5),[(176,60,32),(232,176,82),(160,92,32),(224,162,70)][r.randint(4) if k<3 else 1+r.randint(3)],seed=200+j*9+i,alpha=.55,dry=.6,hairs=3,taper=(.2,.5))
    sv(im,'out6')
if __name__=='__main__': eyes(); poppy(); painter(); strokes()
