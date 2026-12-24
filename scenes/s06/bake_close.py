"""The chequerboard seen from a snail's height: big tiles, for the parade and for the flower. Hill silhouette and castle alpha are mended here too."""
import sys; sys.path.insert(0,'scenes/s06'); import ground as G; from ground import *
def close(name,ts,td,yh,h0,box,r,canal,near=1.):
    G.TS,G.TD,G.YH,G.H0,G.R,G.HAND=ts,td,yh,h0,r,1.0; G.X0,G.X1,G.Y0,G.Y1=box
    xs=np.linspace(box[0],box[1],int((box[1]-box[0])*r),dtype=np.float32); ys=np.linspace(box[2],box[3],int((box[3]-box[2])*r),dtype=np.float32); x,y=np.meshgrid(xs,ys); x=x+noise(x.shape,60,71)*1.4; y=np.maximum(y+noise(x.shape,60,72)*1.2,yh+1); Z=h0/(y-yh); X=x*Z; K=(Z-1)/td
    ph=rgb('research/raw/landscapes/phebus_field_forest.jpg'); wh=norm(ph[1600+775:1600+1150,560+110:560+900],(196,132,70),1.14,1.12); mu=norm(ph[1600+640:1600+900,560+1560:560+2130],(66,104,64),1.15,1.22)
    off=0 if canal else .5; col=np.floor(X/ts+.5+off); row=np.floor(K); fu=X/ts+.5+off-col; fv=K-row; ck=((col+row).astype(int)%2)
    def tile(t,su,sv,seed):
        hh,w=t.shape[:2]; o=np.random.RandomState(seed).rand(64,64,2); ci=(col.astype(int)%64); ri=(np.clip(row,-8,1e6).astype(int)%64); return cv2.remap(t,(o[ri,ci,0]*(w-su)+fu*su).astype(np.float32),(o[ri,ci,1]*(hh-sv)+(1-fv)*sv).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    k=near; a=tile(wh,480*k,300*k,1); b=tile(mu,400*k,240*k,5); im=np.where(ck[...,None]==0,a,b); av=np.where(ck[...,None]==0,wh.reshape(-1,3).mean(0),mu.reshape(-1,3).mean(0)); u=np.clip((Z-3)/6,0,1)[...,None]; im=im*(1-u)+av*u
    ph_=np.abs(h0*td/Z**2); e=np.minimum(np.minimum(fu,1-fu)*ts/Z,np.minimum(fv,1-fv)*ph_); lw=3.6/np.sqrt(np.maximum(Z,.8)); im*=1-(.34*np.exp(-np.minimum(fv*ph_,60)/14))[...,None]; im*=1+(.16*np.exp(-np.minimum((1-fv)*ph_,60)/14))[...,None]
    ln=np.clip(1.25-e/lw,0,1)[...,None]*np.clip(1.6-Z/9,0,1)[...,None]; im=im*(1-.86*ln)+np.array([30,34,18],np.float32)*.86*ln
    if canal:
        G.grid=lambda:(x,y,Z,X,K); T=G.tex(); f=1-np.abs(x)/(ts/2*(y-yh)/h0); im=G.paintriver(im,f,T); a_=np.abs(X); s=(a_>ts/2-2)&(a_<ts/2+ts*.11); n=noise(x.shape,5,3)*9+noise(x.shape,40,5)*8; j=np.abs(((K*4)%1)-.5)*2; q=np.clip((j-(1-.07*np.minimum(Z,4)))/.05,0,1)*(Z<5); c=np.array([222,208,178],np.float32)+n[...,None]; c=c*(1-.55*q[...,None]); lip=np.clip(1-np.abs(a_-(ts/2+ts*.11))/(3*Z),0,1)+np.clip(1-np.abs(a_-(ts/2-1))/(3*Z),0,1); c=c*(1-.75*np.clip(lip,0,1)[...,None]); m=cv2.GaussianBlur(s.astype(np.float32),(0,0),.8)[...,None]; im=im*(1-m)+c*m
    al=np.clip((y-yh-3)/8,0,1)*255; Image.fromarray(np.dstack([im,al]).clip(0,255).astype(np.uint8)).save(O+name+'.png'); print(name,im.shape)
w=sys.argv[1:] or ['parade','flower','mend']
if 'parade' in w: close('parade',330.,.34,-120.,700.,(-1100,1100,-118,600),1.15,True,.95)
if 'flower' in w: close('flower',900.,.62,-60.,560.,(-1100,1100,-58,600),1.0,False,1.25)
if 'mend' in w:
    h=np.asarray(Image.open(O+'hill.png').convert('RGBA')).astype(np.float32); print(h.shape); H,W=h.shape[:2]     # make the slope run down to the corner
    xx=np.arange(W,dtype=np.float32); d=np.clip((xx-(W-1150))/1150,0,1)**2*560; my,mx=np.mgrid[:H,:W].astype(np.float32); h[...,:3]*=h[...,3:]/255; q=cv2.remap(h,mx,my-d[None],cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0); q[...,:3]=np.where(q[...,3:]>1,q[...,:3]*255/np.maximum(q[...,3:],1),0); Image.fromarray(q.clip(0,255).astype(np.uint8)).save(O+'hill2.png')
    for f in (O+'v_castle.png','assets/cut/s06/castle_sym.png'):
        c=np.asarray(Image.open(f).convert('RGBA')).astype(np.float32); c[...,3]=np.clip((c[...,3]-30)*1.6,0,255); Image.fromarray(c.astype(np.uint8)).save(f)
