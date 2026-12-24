"""Makes the vellum sheet, the torn-edge strips, the curls and the silk thread for kit/page.py, all out of real scans.
 vellum: W.75 flyleaf (Walters, public domain) toned with LJS 225 (Penn, public domain). edges: Fribourg L 34 f. 1r (torn), Lucerne P 33 f. 27r + 44r (holes), CC BY-NC. silk: Engelberg Cod. 16 f. 81r, CC BY-NC.
 python tools/page/parchment.py"""
import numpy as np, cv2, os
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
B='research/raw/book/'; O='assets/cut/page/'; rg=np.random.default_rng(5)
rd=lambda n:np.asarray(Image.open(B+n+'.jpg').convert('RGB'))
G=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
def noise(h,w,s,seed=0):
    r=np.random.default_rng(seed); k=max(1,int(s/3)); n=r.normal(size=(h//k+3,w//k+3)).astype(np.float32); n=G(n,max(.6,s/k)); n=(n-n.mean())/n.std(); return cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC)
PW,PH=4125,2900     # 1.25 px per page unit: page is 3300 x 2320 units
def page():
    a=rd('vellum_w75_flyleaf_r')[120:5880,90:4150]; a=cv2.rotate(a,cv2.ROTATE_90_COUNTERCLOCKWISE); s=PH/a.shape[0]*1.04; a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA).astype(np.float32); y=(a.shape[0]-PH)//2; x=(a.shape[1]-PW)//2; a=a[y:y+PH,x:x+PW]
    low=G(cv2.resize(a,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA),60); low=cv2.resize(low,(PW,PH)); r=a/low                       # the skin itself: pores, folds, shine
    m=cv2.resize(G(cv2.resize(a,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),2.),(PW,PH)); pores=(a/m); r=r*pores**-.25; r=1+(r-1)*np.where(r<1,.50,.62)
    mid=cv2.resize(G(cv2.resize(r,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA),9),(PW,PH)); r=r/mid**.72; r=r.mean(-1,keepdims=True)*.75+r*.25
    b=rd('vellum_ljs225_endleaf')[430:5420,560:3780]; b=cv2.rotate(b,cv2.ROTATE_90_CLOCKWISE).astype(np.float32); b=cv2.resize(b,(PW//4,PH//4),interpolation=cv2.INTER_AREA); b=G(b,5); b=b/np.median(b,axis=(0,1)); b=cv2.resize(b,(PW,PH),interpolation=cv2.INTER_CUBIC)
    col=np.array([252,220,184.],np.float32); im=col*r*(1+(b-1)*.34)
    # hair follicles in patches, as on the hair side of a real skin
    f=rd('vellum_ljs101_flyleaf2r')[330:3500,240:3000]; f=cv2.resize(cv2.rotate(f,cv2.ROTATE_90_CLOCKWISE),(PW,PH),interpolation=cv2.INTER_AREA).astype(np.float32); ff=f/G(cv2.resize(cv2.resize(f,None,fx=.25,fy=.25),(PW,PH)),24); w=np.clip(.5+.5*noise(PH,PW,420,3),0,1)[...,None]*.55; im*=ff.mean(-1,keepdims=True)**(w*0)
    # toning towards the edges, where thumbs have been
    yy,xx=np.mgrid[0:PH,0:PW].astype(np.float32); d=np.minimum(np.minimum(xx,PW-1-xx),np.minimum(yy,PH-1-yy)); n1=noise(PH,PW,90,7); n2=noise(PH,PW,18,8); e=np.exp(-np.maximum(d+n1*34,0)/150.)*.16+np.exp(-np.maximum(d+n2*7+n1*8,0)/26.)*.22; im*=1-e[...,None]*np.array([.60,.78,1.08],np.float32)
    # faint ruling: a frame for the picture and its lines, brown lead, almost gone; pricked at the edge
    U=1.25; cx,cy=PW/2,(540+540)*U; L=np.zeros((PH,PW),np.float32)
    def line(x0,y0,x1,y1,k):
        q=np.zeros((PH,PW),np.uint8); cv2.line(q,(int(x0*16),int(y0*16)),(int(x1*16),int(y1*16)),255,2,cv2.LINE_AA,4); np.maximum(L,q/255.*k,out=L)
    for x in(-960,960,-1008,1008): line(cx+x*U,0,cx+x*U+4,PH,.55)
    for y in(-540,540,-588,588): line(0,cy+y*U,PW,cy+y*U+3,.55)
    for i in range(1,18): y=-540+i*60; line(cx-960*U,cy+y*U,cx+960*U,cy+y*U+2,.17)
    L*=np.clip(.55+.38*noise(PH,PW,9,11)+.25*noise(PH,PW,120,12),0,1); im*=1-L[...,None]*np.array([.13,.22,.27],np.float32)
    al=np.clip((d-7-2.2*n1-1.1*n2)/2.,0,1); lip=np.exp(-np.maximum(d-10-2.2*n1,0)/3.)*.10; im*=1+lip[...,None]
    im=im.clip(0,255); print('page mean',im.mean((0,1))); Image.fromarray(np.dstack([im,al*255]).astype(np.uint8)).save(O+'vellum.png'); s=im[600:1624,900:1924].astype(np.uint8); Image.fromarray(s).save(O+'patch.png')
def contour(img,box,inside_dark=True,th=52,open_=5):
    a=img[box[1]:box[3],box[0]:box[2]]; g=G(a.max(-1).astype(np.float32),1.2); m=(g<th).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(c,key=cv2.contourArea)[:,0].astype(np.float32); return a.astype(np.float32),c
def unwrap(a,c,closed,sig,inn=44,out=112,flip=1):
    seg=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; n=int(seg[-1]); s=np.arange(n); p=np.stack([np.interp(s,seg,c[:,i]) for i in(0,1)],1); k=int(sig*3); q=np.pad(p,((k*2,k*2),(0,0)),'wrap' if closed else 'reflect',**({} if closed else dict(reflect_type='odd'))); g=np.exp(-.5*(np.arange(-k,k+1)/sig)**2); g/=g.sum(); q=np.stack([np.convolve(q[:,i],g,'same') for i in(0,1)],1)[k*2:-k*2]
    T=np.gradient(q,axis=0); T/=np.maximum(np.hypot(*T.T),1e-6)[:,None]; N=np.stack([-T[:,1],T[:,0]],1)*flip; t=cv2.remap(a,(q+N*20)[:,0:1].astype(np.float32),(q+N*20)[:,1:2].astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).max(-1).mean()
    if t<80: N=-N
    v=np.arange(-inn,out); M=(q[:,None]+N[:,None]*v[None,:,None]).astype(np.float32); o=cv2.remap(a,M[...,0],M[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); return o       # rows run along the edge, columns from inside the hole to the skin
def strip(name,o,inn=44,out=112):
    g=G(o.max(-1),.8); al=np.clip((g-46)/40,0,1); v=np.arange(-inn,out); ref=np.median(o[:,inn+45:inn+100][al[:,inn+45:inn+100]>.9],axis=0) if len(o) else 200; loc=G(o*(al>.9)[...,None],30)/np.maximum(G((al>.9).astype(np.float32),30)[...,None],.05); loc=np.where(loc<60,ref,loc)
    r=o/np.maximum(loc,40); r=r*.8+.2*r.mean(-1,keepdims=True); away=np.clip((v-10)/26.,0,1)[None,:,None]; r=np.where(r>1,1+(r-1)*(1-.80*away),1+(r-1)*(1-.45*away)); solid=cv2.erode((al>.9).astype(np.uint8),np.ones((5,5),np.uint8))[...,None]; r=np.where(solid>0,r,np.maximum(r,.90)); dist=cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5)[...,None]; r=r*(1+.09*np.exp(-dist/3.5)-.10*np.exp(-((dist-13)/9.)**2)); al=np.clip((al-.30)/.55,0,1); col=np.array([250,219,184.])*r.clip(.25,1.16); fade=np.clip((min(out,84)-6-v)/52.,0,1); fade=fade*fade*(3-2*fade); al=al*fade[None]
    return np.dstack([col,al*255]).clip(0,255).astype(np.uint8)
def edges():
    a=rd('torn_L34_1r'); H,W=a.shape[:2]; sub=a[3000:6400,900:4000]; g=G(sub.max(-1).astype(np.float32),1.5); m=(g<50).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(m); big=1+st[1:,4].argmax(); m=(l==big).astype(np.uint8)
    c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(c,key=cv2.contourArea)[:,0].astype(np.float32); ok=(c[:,0]>12)&(c[:,1]>12)&(c[:,0]<sub.shape[1]-13)&(c[:,1]<sub.shape[0]-13); idx=np.where(ok)[0]; br=np.where(np.diff(idx)>5)[0]; runs=np.split(idx,br+1); run=max(runs,key=len); c=c[run]; print('torn edge',len(c),c[0]+[900,3000],c[-1]+[900,3000]); T=strip('torn',unwrap(sub.astype(np.float32),c,False,30))
    A,c=contour(rd('hole_zhl_27r'),(3400,5450,4300,6300)); E=strip('egg',unwrap(A,c,True,22)); A,c=contour(rd('hole_zhl_44r_ragged'),(1200,400,1660,960)); R=strip('rag',unwrap(A,c,True,22,out=60),out=60); print(T.shape,E.shape,R.shape)
    T=T[1720:4215]; al=E[...,3].copy(); al[:,58:]=np.maximum(al[:,58:],np.median(al[:,58:],axis=0)[None]); hole=(E[...,3]<al-12).astype(np.uint8); hole=cv2.dilate(hole,np.ones((15,15),np.uint8)); E3=cv2.inpaint(E[...,:3].copy(),hole,5,cv2.INPAINT_TELEA); E=np.dstack([E3,al]); Image.fromarray(T).save(O+'edge_torn.png'); Image.fromarray(E).save(O+'edge_smooth.png')
    show=Image.new('RGB',(2000,800),(120,30,60))
    for i in range(3): q=Image.fromarray(np.rot90(T[i*2000:(i+1)*2000],1).copy()); show.paste(q,(0,i*165),q)
    q=Image.fromarray(np.rot90(E[:2000],1).copy()); show.paste(q,(0,500),q); q=Image.fromarray(np.rot90(R[:2000],1).copy()); show.paste(q,(0,670),q); show.save('out/frames/_page/edges.png')
def silk():
    a=rd('hole_e16_81r_red_stitch')[5340:6060,2050:2750].astype(np.float32); segs=[((318,447),(452,334)),((350,484),(490,362)),((396,511),(524,393)),((278,424),(400,276)),((82,290),(170,212)),((410,553),(480,492))]; out=[]
    for p,q in segs:
        p,q=np.array(p,float),np.array(q,float); n=int(np.hypot(*(q-p))); s=np.linspace(0,1,n)[:,None]; c=p+(q-p)*s; t=(q-p)/n; N=np.array([-t[1],t[0]]); v=np.linspace(-10,10,40)
        for _ in range(3):
            M=(c[:,None]+N*v[None,:,None]).astype(np.float32); o=cv2.remap(a,M[...,0],M[...,1],cv2.INTER_CUBIC); w=np.clip((o[...,0]-o[...,2]-60)/60,0,1); sh=G(((w*v).sum(1)/np.maximum(w.sum(1),.1)).astype(np.float32).reshape(-1,1),8)[:,0]; c=c+N*sh[:,None]*.8
        out.append(o)
    o=np.concatenate(out); o=cv2.resize(o,(48,int(len(o)*2.4)),interpolation=cv2.INTER_CUBIC); l=o.max(-1); l=l/G(l,40); x=(np.arange(48)-23.5)/23.5; body=np.clip((.70-np.abs(x))/.08,0,1)[None]
    tw=np.arange(len(o))[:,None]*.20+x[None]*2.6; twist=.5+.5*np.sin(tw); round_=np.sqrt(np.clip(1-(x/.72)**2,0,1))[None]; hl=np.exp(-((x+.22)/.16)**2)[None]
    L=(.42+.62*round_)*(l**.9)*(.86+.20*twist); col=np.stack([214*L,52*L**1.25,38*L**1.3],-1); col+=(hl*(.35+.65*twist))[...,None]*np.array([40,72,58.]); dark=np.clip((np.abs(x)-.54)/.14,0,1)[None,:,None]; col=col*(1-dark*.62)+np.array([74,16,18.])*dark*.62
    al=body*np.clip(1.05+.0*l,0,1); jag=noise(len(o),48,3.5,3)*.035; al=np.clip((.70+jag-np.abs(x)[None])/.09,0,1); col=np.clip(col*np.array([1.11,1.18,1.09]),0,255); Image.fromarray(np.dstack([col,al*255]).clip(0,255).astype(np.uint8)).save(O+'silk.png'); Image.fromarray(np.dstack([col,al*255]).clip(0,255).astype(np.uint8)[:900].transpose(1,0,2).copy()).save('out/frames/_page/silk.png')
def flaps():
    """little tongues of torn skin for the curls round a hole, and one real needle prick"""
    p=np.asarray(Image.open(O+'patch.png')).astype(np.float32); y,x=np.mgrid[0:256,0:256].astype(np.float32)/255.
    for i in range(4):
        r=np.random.default_rng(20+i); w=.47*(1-y**r.uniform(1.4,2.4)*r.uniform(.80,.98)); c=.5+(r.uniform(-.22,.22))*y**1.5; e=w-np.abs(x-c)+noise(256,256,16,40+i)*.030*np.minimum(1,y*3)+noise(256,256,5,50+i)*.012*np.minimum(1,y*3); e=np.minimum(e,(1.0-y)*1.2-.03+noise(256,256,9,60+i)*.03); al=np.clip(e/.012,0,1); al[:4]=al[4]; q=p[i*250:i*250+256,i*200:i*200+256]; q=q*(1+.10*np.exp(-np.maximum(e,0)/.018))[...,None]*(1-.05*y[...,None]); Image.fromarray(np.dstack([q,al*255]).clip(0,255).astype(np.uint8)).save(O+f'flap{i}.png'); sa=np.zeros((256,256),np.float32); sa[:]=al; sa=cv2.copyMakeBorder(sa,40,40,40,40,cv2.BORDER_CONSTANT,value=0); sa[:40]=sa[40]; sa=G(sa,13)[40:-40,40:-40]; Image.fromarray(np.dstack([np.zeros((256,256,3)),sa*255]).astype(np.uint8)).save(O+f'flapsh{i}.png')
    a=rd('hole_zhl_27r')[5450:6450,3400:4300].astype(np.float32); g=G(a.max(-1),1.); m=(g[150:560,560:680]<70).astype(np.uint8); n,l,st,ce=cv2.connectedComponentsWithStats(m); b=[i for i in range(1,n) if 30<st[i,4]<900]; b=max(b,key=lambda i:st[i,4]); cx,cy=ce[b]+[560,150]; print('prick',cx+3400,cy+5450,st[b]); R=30; q=a[int(cy)-R:int(cy)+R,int(cx)-R:int(cx)+R]; q=q/np.median(q.reshape(-1,3),0)*np.array([248,218,186.]); q=cv2.resize(q,(120,120),interpolation=cv2.INTER_CUBIC); yy,xx=np.mgrid[0:120,0:120]; d=np.hypot(yy-60,xx-60)/60.; Image.fromarray(np.dstack([q,np.clip((.92-d)/.45,0,1)*255]).clip(0,255).astype(np.uint8)).save(O+'prick.png')
if __name__=='__main__':
    import sys
    for f in (sys.argv[1:] or ['page','edges','silk','flaps']): globals()[f]()
