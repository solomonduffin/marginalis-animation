"""s15: the valley of scene 02 as one painted sheet seen from above, 8192 px square. All paint comes from the scene 02 plates.
    python scenes/s15/ground.py  -> assets/plates/s15/land.jpg, land_back.jpg (vellum), plain.jpg"""
import numpy as np, cv2, os
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
S=8192; P='assets/plates/s02/'; C='assets/cut/s02/'; rng=np.random.default_rng(15)
def load(f,box=None):
    im=Image.open(f).convert('RGBA'); im=im.crop(box) if box else im; return np.asarray(im)
def noise(n,scale,seed,oct=4):
    r=np.random.default_rng(seed); out=np.zeros((n,n),'f4'); a=1.
    for o in range(oct):
        k=int(scale*2**o)+3; out+=a*cv2.resize(r.random((k,k)).astype('f4')-.5,(n,n),interpolation=cv2.INTER_CUBIC); a*=.5
    return out
def quilt(tile,ang,scale,seed,size=S,patch=620):
    f=f'C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/s15/q{seed}.jpg'
    if os.path.exists(f): return cv2.imread(f)[...,::-1].astype('f4')
    o=quilt_(tile,ang,scale,seed,size,patch); cv2.imwrite(f,np.clip(o,0,255).astype('u1')[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,95]); return o
def quilt_(tile,ang,scale,seed,size=S,patch=620):
    """cover a square with random pieces of a scan, ragged soft joins, so nothing repeats in a row"""
    r=np.random.default_rng(seed); t=tile[...,:3]; h,w=t.shape[:2]; k=scale; ph=min(int(h*k),patch); pw=min(int(w*k),int(patch*1.7)); th=cv2.resize(t,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); H,W=th.shape[:2]
    D=int(size*1.45) if ang else size; out=np.zeros((D,D,3),'f4'); f=60; nz=cv2.resize(r.random((40,40)).astype('f4'),(pw,ph),interpolation=cv2.INTER_CUBIC)
    m=np.minimum(np.minimum(np.arange(pw)[None]+0.,np.arange(pw)[::-1][None]),np.minimum(np.arange(ph)[:,None]+0.,np.arange(ph)[::-1][:,None])); m=np.clip((m-nz*50)/f,0,1)[...,None].astype('f4')
    for row,y in enumerate(range(-f*2,D,ph-f*2-10)):
        for x in range(-int(r.integers(0,pw)),D,pw-f*2-10):
            a,b=r.integers(0,max(1,W-pw)),r.integers(0,max(1,H-ph)); p=th[b:b+ph,a:a+pw]; p=p[:,::-1] if r.random()<.5 else p
            y0,x0=max(y,0),max(x,0); y1,x1=min(y+ph,D),min(x+pw,D)
            if y1<=y0 or x1<=x0: continue
            q=p[y0-y:y1-y,x0-x:x1-x]; mm=m[y0-y:y1-y,x0-x:x1-x]; first=(out[y0:y1,x0:x1].sum(-1,keepdims=True)==0); mm=np.maximum(mm,first); out[y0:y1,x0:x1]=out[y0:y1,x0:x1]*(1-mm)+q*mm
    if ang: M=cv2.getRotationMatrix2D((D/2,D/2),ang,1); out=cv2.warpAffine(out,M,(D,D),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); o=(D-size)//2; out=out[o:o+size,o:o+size]
    return out
def grade(a,sat=1.,gain=(1,1,1),con=1.):
    l=a@np.array([.299,.587,.114],'f4'); a=l[...,None]+(a-l[...,None])*sat; return np.clip(((a/255-.5)*con+.5)*np.array(gain,'f4'),0,1)*255
def stamp(img,cut,x,y,h,flip=False,shade=.35):
    """paint a cut-out flat onto the sheet, standing on (x,y) in pixels, with a soft painted shadow"""
    t=cut[:,::-1] if flip else cut; k=h/t.shape[0]; t=cv2.resize(t,(max(2,int(t.shape[1]*k)),int(h)),interpolation=cv2.INTER_AREA).astype('f4'); hh,w=t.shape[:2]; x0,y0=int(x-w/2),int(y-hh)
    a0,b0=max(0,-x0),max(0,-y0); a1,b1=min(w,S-x0),min(hh,S-y0)
    if a1<=a0 or b1<=b0: return
    if shade:
        sw,sh=int(w*1.0),max(4,int(w*.22)); e=np.zeros((sh*3,sw*2),'f4'); cv2.ellipse(e,(sw,int(sh*1.5)),(int(sw*.5),int(sh*.55)),0,0,360,1.,-1); e=cv2.GaussianBlur(e,(0,0),max(1,sh*.25))[...,None]*shade; sx,sy=int(x-sw*.9),int(y-sh*1.4)
        c0,d0=max(0,-sx),max(0,-sy); c1,d1=min(e.shape[1],S-sx),min(e.shape[0],S-sy)
        if c1>c0 and d1>d0: img[sy+d0:sy+d1,sx+c0:sx+c1]*=1-e[d0:d1,c0:c1]*np.array([.75,.7,.55],'f4')
    q=t[b0:b1,a0:a1]; al=q[...,3:]/255; r=img[y0+b0:y0+b1,x0+a0:x0+a1]; r[:]=r*(1-al)+q[...,:3]*al
def trim(a):
    m=a[...,3]>40; ys,xs=np.where(m); return a[ys.min():ys.max()+1,xs.min():xs.max()+1]
if __name__=='__main__':
    U,V=np.meshgrid((np.arange(S)+.5)/S,1-(np.arange(S)+.5)/S); U=U.astype('f4'); V=V.astype('f4')
    n1,n2=noise(S,5,1),noise(S,5,2); u=U+n1*.045; v=V+n2*.045
    mead2=load(P+'meadow2.png'); mead2=mead2[230:640,300:5100]; mead=load(P+'t_mead.png')[60:560]; fld=load(P+'field2.png')[90:540,40:1800]; wat=load(P+'water2.png')[40:290]; kn=load(P+'castle.png',(40,960,620,1500))[...,:4]; kn2=load(P+'knoll.png',(330,820,760,1330))
    A=quilt(mead2,0,1.0,1,patch=400); print('meadow'); B=grade(quilt(mead,0,1.,2,patch=480),.8,(1.12,1.08,.9))
    F1=quilt(fld,18,1.15,3,patch=500); F2=grade(quilt(fld,-38,1.0,4,patch=450),.95,(1.28,1.2,1.)); F3=grade(quilt(fld,74,1.,5,patch=450),.85,(.86,.86,.9)); print('fields')
    G=np.asarray(grade(quilt(kn2,0,1.3,6,patch=520),1.,(1.06,1.06,.96))); Wt=quilt(wat,-32,1.,7,patch=250); print('water')
    img=A.copy()
    # strip fields: warped bands, each with its own paint, darker balks between them
    px=(u*1.0+v*.55); py=(v*1.0-u*.35); cx=np.floor(px*5.2); cy=np.floor(py*6.4+.37*cx); pick=((cx*7+cy*13+cx*cy*3)%9).astype(int)
    for tex,ks in ((B,(1,5)),(F1,(0,)),(F2,(2,7)),(F3,(4,)),(G,(3,8))):
        m=np.isin(pick,ks).astype('f4'); m=cv2.GaussianBlur(m,(0,0),5)[...,None]; img=img*(1-m)+tex*m
    fx,fy=px*5.2-cx,py*6.4+.37*cx-cy; edge=np.minimum(np.minimum(fx,1-fx)/5.2,np.minimum(fy,1-fy)/6.4); bk=np.clip(1-np.abs(edge+n1*.004)/.0035,0,1)[...,None]; img*=1-bk*np.array([.42,.36,.5],'f4')
    # river: from the blue distance, winding down to the near edge
    def rx(v): return .565+.12*np.sin(v*7.4+.5)-.30*(1-v)**2.0+.02*np.sin(v*23)
    w=.020+.050*(1-V)**1.3; d=np.abs(U-rx(V)+n1*.012)/np.sqrt(1+(.9*np.cos(V*7.4+.5)+.6*(1-V))**2); m=np.clip((w-d)/.0022,0,1)[...,None]; bank=np.clip(1-np.abs(d-w-.004)/.006,0,1)[...,None]
    img=img*(1-bank*.75)+np.array([226,204,150],'f4')*bank*.75*(.8+.4*(n2[...,None]+.5)); dk=np.clip(1-np.abs(d-w+.004)/.005,0,1)[...,None]; img=img*(1-m)+Wt*(1.06-.35*dk)*m; print('river')
    # the road to the castle
    def rd(v): return .80-.42*v+.055*np.sin(v*11+1)
    q=np.clip((.0105*(1.25-V*.6)-np.abs(U-rd(V)+n2*.01))/.0025,0,1)*(V<.60); q=(q*(1-m[...,0]))[...,None]; img=img*(1-q*.85)+np.array([222,196,146],'f4')*(.85+.5*n1[...,None])*q*.85
    # hedges and trees painted along the balks
    trees=[trim(load(C+f)) for f in('tree_round.png','tree_flora.png','tree_flora.png','tree_patmos.png')]; bush=[trim(load(C+f)) for f in('tree_round.png','tree_round.png')]
    pts=[]
    while len(pts)<950:
        x,y=rng.random(2); X,Y=int(x*S),int((1-y)*S)
        if y<.72 and edge[Y,X]<.006 and d[Y,X]>w[Y,X]+.012 and abs(x-rd(y))>.018: pts.append((y,x))
    for y,x in sorted(pts,reverse=True): t=bush[rng.integers(2)] if rng.random()<.86 else trees[rng.integers(len(trees))]; stamp(img,t,x*S,(1-y)*S,(95 if t is bush[0] or t is bush[1] else 210)*rng.uniform(.75,1.2),rng.random()<.5)
    print('hedges')
    # the blue distance and the painted sky at the far edge
    far=Image.open(P+'far2.png').convert('RGBA').resize((S,2256),Image.LANCZOS); far=np.asarray(far).astype('f4'); sky=np.asarray(Image.open(P+'sky2.png').convert('RGB').resize((S,1306),Image.LANCZOS)).astype('f4')
    img[:1306]=sky; y0=640; al=far[...,3:]/255; ramp=np.clip((2256-60-np.arange(2256)+n2[y0:y0+2256,:].T[:1].T[:, :1].ravel()*0)/520.,0,1)[:,None,None]; wob=np.clip((2256-np.arange(2256)[:,None]-260-n1[y0:y0+2256]*700)/120.,0,1)[...,None]; al=al*wob; img[y0:y0+2256]=img[y0:y0+2256]*(1-al)+far[...,:3]*al
    # one hand painted it all: gentle light and dark, bone in the lights
    img*=(1+.20*noise(S,3,9)[...,None]); img=grade(img,.86,(1.04,1.,.93),1.02); cv2.imwrite('assets/plates/s15/land.jpg',np.clip(img,0,255).astype('u1')[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,93])
    b=Image.open('research/raw/book/vellum_w75_flyleaf_r.jpg').convert('RGB'); W0,H0=b.size; b=b.crop((int(W0*.08),int(H0*.08),int(W0*.92),int(H0*.92))).resize((4096,4096),Image.LANCZOS); b.save('assets/plates/s15/land_back.jpg',quality=92)
    Image.fromarray(np.clip(img,0,255).astype('u1')).resize((1400,1400),Image.LANCZOS).save('C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/s15/land.jpg'); 
    # worn creases: where the sheet has been folded the paint has gone
    D=np.load('scenes/s15/fold.npz'); uv=D['uv']; Q=D['quads']; K=4096; m=np.zeros((K,K),'f4')
    for q in Q:
        for a in range(4):
            p0,p1=uv[q[a]],uv[q[(a+1)%4]]; cv2.line(m,(int(p0[0]*K*16),int((1-p0[1])*K*16)),(int(p1[0]*K*16),int((1-p1[1])*K*16)),1.,3,cv2.LINE_AA,4)
    m=cv2.GaussianBlur(m,(0,0),1.1); g=noise(K,60,77,5); m=np.clip(m*1.5*(.55+1.9*g),0,1); cv2.imwrite('assets/plates/s15/crease.png',(m*255).astype('u1')); print('done')
