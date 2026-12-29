"""s32: the red gown once it has slid off his shoulders (deep.py gown). python scenes/s32/bake_slip.py -> assets/cut/s32/slip.png
The cloth of the king's own gown (assets/cut/s09/king/gown.png): its painted stripes are laid along hanging folds, from one arm to the other; the skirt hangs below. Pixels = pixels of his chest; the two ends that lie round his arms are at (130,120) and (870,120)."""
import os,numpy as np,cv2
from PIL import Image
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')); K='assets/cut/s09/king/'
g=np.asarray(Image.open(K+'gown.png').convert('RGBA')).astype('f4'); e=np.asarray(Image.open(K+'slF.png').convert('RGBA')).astype('f4')
W,H=1000,1500; yy,xx=np.mgrid[0:H,0:W].astype('f4'); xn=(xx-500)/370.; r=np.random.RandomState(3)
def take(im,x,y): return cv2.remap(im[...,:3],x.astype('f4'),y.astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
out=np.zeros((H,W,3),'f4'); al=np.zeros((H,W),'f4')
def lay(col,m):
    global out,al
    out=out*(1-m[...,None])+col*m[...,None]; al=np.maximum(al,m)
aa=lambda d:np.clip(d+.5,0,1)
wob=lambda x,k,s,a:np.interp(x,np.linspace(0,W,k),np.random.RandomState(s).normal(0,a,k)).astype('f4')
INK=np.array([34.,8.,10.])
# the skirt: its folds fall from both arms
hw=np.interp(yy,[100,260,520,900,1500],[380,385,352,375,430]).astype('f4'); u=(xx-500)/hw
c=take(g,540+u*270,np.clip(yy*.62+560,560,1480)); fold=.80+.26*np.cos(u*17+1.1*np.sin(yy/170.+u*2)); edge=np.clip((1-np.abs(u))*7,0,1)**.5; c=c*(fold*(.45+.55*edge))[...,None]
lay(c,aa((1-np.abs(u))*hw)*(yy>125+196*np.clip(1-xn**2,0,1)**.86))
for k,x0 in enumerate((215,318,432,560,672,790)):          # ink lines, as in the old cards
    X=x0+18*np.sin(yy/120.+k)+(x0-500)*(yy-500)*.00035; m=np.exp(-((xx-X)/3.4)**2)*np.clip((yy-420)/60,0,1)*np.clip((1300-70*(k%3)-yy)/200,0,1)*.8; out=out*(1-m[...,None])+INK*m[...,None]
# the hanging folds, from below to above: every one a roll of cloth from arm to arm, light above, dark below, with its line
F=[(330,330,150),(262,300,140),(196,262,132),(136,214,122)]          # height at the arms, how deep it hangs, thickness
sh=np.clip(1-xn**2,0,1)**.86
for i,(y0,sag,th) in enumerate(F):
    top=y0+sag*sh+wob(xx,9,i,5)-8*i; t=th*(.42+.58*np.clip(1-np.abs(xn/1.1)**3,0,1)); v=(yy-top)/t; end=1.13-.03*i; ins=np.minimum(np.minimum(v,1-v)*t,(end-np.abs(xn))*370); 
    s=xn+.0*yy; col=take(g,300+90*i+v*230,920+(xn+1)*280); q=np.clip(v,0,1); lum=(.62+.62*np.sin(np.pi*np.clip(q*.86+.12,0,1))-.42*q**3)*(1-.35*np.clip(np.abs(xn)-.55,0,1)); lum=lum*(1+.13*np.sin(xn*21+i*2+3*q))
    sd=np.exp(-(np.clip((yy-top-t),0,99)/22.)**2)*(yy>top+t-2)*(np.abs(xn)<end)*.62; out=out*(1-(sd*al)[...,None])          # its shadow on what lies below
    m=aa(ins); lay(col*lum[...,None],m); ln=np.exp(-((yy-top-t+3)/3.6)**2)*(np.abs(xn)<end-.02); out=out*(1-.9*ln[...,None])+INK*.9*ln[...,None]
    for j,(a,b,vv) in enumerate(((-.62,-.12,.38),(.10,.66,.55),(-.30,.22,.70))):          # short lines in the fold
        ln=np.exp(-((yy-top-t*(vv+.10*np.sin(xn*4+i)))/2.6)**2)*np.clip((xn-a+.03*i)*9,0,1)*np.clip((b-xn)*9,0,1)*.65; out=out*(1-ln[...,None])+INK*ln[...,None]
# the edge of the neck, turned over: the pale lining
y0,sag=112,196; top=y0+sag*sh+wob(xx,11,9,4); t=30*(.55+.45*np.clip(1-np.abs(xn/1.08)**4,0,1)); v=(yy-top)/t; ins=np.minimum(np.minimum(v,1-v)*t,(1.03-np.abs(xn))*370); col=take(e,200+130*np.sin(xn*3.2),330+v*55)*(1.12-.45*np.clip(v,0,1)**2)[...,None]; lay(col,aa(ins)); ln=np.maximum(np.exp(-((yy-top-t)/3.)**2),np.exp(-((yy-top)/2.2)**2)*.8)*(np.abs(xn)<1.02); out=out*(1-ln[...,None])+INK*ln[...,None]; al=np.maximum(al,aa(2.4-np.abs(yy-top))*(np.abs(xn)<1.02))
# round the arms: the sleeve head has slid down and is pushed together there, one shape with small folds across it
for sg in(-1,1):
    cx,cy=500+sg*376,238; X=(xx-cx)*sg; Y=yy-cy; ph=(Y+.55*X+.0022*X*X)/11.5+.5*sg; d=(np.abs(X/(78+10*Y/170.))**2.5+np.abs((Y-.10*X)/168)**2.5)**(1/2.5)-.030*np.cos(ph)*np.clip(np.abs(X)/70,0,1); m=aa((1-d)*74)
    sd=np.exp(-(np.clip((d-1)*74,0,99)/13.)**2)*(d>1)*.55; out=out*(1-(sd*al)[...,None]); col=take(g,430+Y*.75,1080+X*1.5); lum=(.86+.24*np.cos(ph)+.10*np.cos(ph*.5+1))*(1.10-.50*np.clip(d,0,1)**4); lay(col*lum[...,None],m)
    ln=np.exp(-((d-.968)*74/2.8)**2)*.9; out=out*(1-ln[...,None])+INK*ln[...,None]
    for k in(-4,-3,-2,-1,0,1,2,3):          # the lines run in from one side, then from the other
        q=X/78*(1 if k%2 else -1); ln=np.exp(-((ph-np.pi*(2*k+1))*11.5/2.3)**2)*np.clip((q+.25+.2*(k%3))*3,0,1)*(d<.95)*.75; out=out*(1-ln[...,None])+INK*ln[...,None]
# the horn on its chain
y,x=np.mgrid[0:H,0:W]; G=g[20:410,270:640]; R_,G_,B_=G[...,0],G[...,1],G[...,2]; gold=((G_>.50*R_)&(R_>90)&(B_<.72*R_)).astype(np.uint8); gold=cv2.morphologyEx(gold,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(gold); big=np.zeros_like(gold); [big.__ior__((l==i).astype(np.uint8)) for i in range(1,n) if st[i,4]>900]; big[:150]=0; m=cv2.GaussianBlur(big.astype('f4'),(0,0),1.2); hx,hy=330,262
def cord(P,w=15):
    global out
    P=np.array(P,float); tt=np.linspace(0,1,140)[:,None]; q=(1-tt)**2*P[0]+2*tt*(1-tt)*P[1]+tt*tt*P[2]; im=np.zeros((H,W),np.uint8); cv2.polylines(im,[q.astype(np.int32)],False,255,w+6,cv2.LINE_AA); s0=cv2.GaussianBlur(np.roll(im,(7,4),(0,1)).astype('f4')/255,(0,0),4)*.5; out=out*(1-s0[...,None]); lay(np.ones((H,W,3),'f4')*np.array([44,24,10.]),im.astype('f4')/255)
    im[:]=0; cv2.polylines(im,[q.astype(np.int32)],False,255,w,cv2.LINE_AA); lay(take(g,470+((xx*.7)%60),322+((yy*.7)%40))*1.05,im.astype('f4')/255)
    for a_,b_ in zip(q[4:-6:7],q[9::7]): n_=np.array([-(b_-a_)[1],(b_-a_)[0]]); n_=n_/np.hypot(*n_)*w*.45; i2=np.zeros((H,W),np.uint8); cv2.line(i2,tuple((a_+n_).astype(int).tolist()),tuple((b_-n_).astype(int).tolist()),255,3,cv2.LINE_AA); m2=i2.astype('f4')/255*.8; out=out*(1-m2[...,None])+np.array([60,32,12.])*m2[...,None]
for P in(((196,226),(400,430),(512,462)),((800,226),(640,420),(512,462)),((176,262),(360,470),(512,470))): cord(P)
M=np.zeros((H,W),'f4'); C=np.zeros((H,W,3),'f4'); M[hy:hy+390,hx:hx+370]=m; C[hy:hy+390,hx:hx+370]=G[...,:3]; s_=cv2.GaussianBlur(np.roll(M,(9,6),(0,1)),(0,0),5)*.55; out=out*(1-s_[...,None]); lay(C,M)
Image.fromarray(np.clip(np.dstack([out,al*255]),0,255).astype(np.uint8)).save('assets/cut/s32/slip.png')
# the same horn for the gown while it is still on: it lies over the sleeves (pixels of gown.png)
Z=np.zeros(g.shape[:2],np.uint8); q=((g[...,1]>.50*g[...,0])&(g[...,0]>90)&(g[...,2]<.72*g[...,0])).astype(np.uint8); q[:190]=0; q[405:]=0; q[:,:250]=0; q[:,650:]=0; q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(q)
for i in range(1,n):
    if st[i,4]>900: Z[l==i]=1
m=np.clip(cv2.GaussianBlur(cv2.dilate(Z,np.ones((5,5),np.uint8)).astype('f4'),(0,0),1.2),0,1); Image.fromarray(np.dstack([g[...,:3],m*255]).astype(np.uint8)).save('assets/cut/s32/horn.png')
