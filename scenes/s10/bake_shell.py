"""The giant shell, painted: growth lines in ink that swell into shade, colour laid on between them, a band of worn gold leaf over red bole, white pearls along the spiral, cracked paint.
Same outline, same spiral, same size and centre as assets/cut/cast/snail_shell.png, so it can take its place (dm.SHELL). Gold: gold_worn_luke (Met, CC0). Paint grain: our lapis plate from getty_bonnes_meurs_rebel_angels. Lines and colours are drawn here.
python bake_shell.py -> assets/cut/s10/shell_big.png (3123 px) and shell_small.png (the shell part of the snail puppet)"""
import numpy as np,cv2,sys
from PIL import Image
from scipy.interpolate import splprep,splev
cv2.setNumThreads(4); Image.MAX_IMAGE_PIXELS=None
OLD=np.asarray(Image.open('assets/cut/cast/snail_shell.png').convert('RGBA')).astype(np.float32); H,W=OLD.shape[:2]
SH=[(742,502),(770,400),(800,320),(835,250),(890,180),(960,115),(1040,75),(1120,57),(1200,57),(1280,75),(1350,110),(1420,165),(1470,230),(1502,310),(1513,390),(1497,480),(1468,560),(1424,620),(1378,662),(1330,690),(1250,712),(1150,714),(1050,698),(980,668),(920,622),(860,565),(800,524)]
SPI=[(1238,470),(1222,474),(1212,488),(1220,506),(1258,519),(1296,505),(1314,465),(1310,420),(1286,384),(1240,364),(1188,368),(1140,398),(1110,450),(1099,510),(1105,570),(1130,625),(1175,662),(1240,683),(1310,680),(1370,655),(1425,610),(1470,545),(1499,465),(1509,400)]
px=lambda P:np.array([((x-700)*4-154,(y-15)*4-137) for x,y in P],float)
def spline(P,n,s=0.): t,_=splprep(P.T,s=s,k=3); return np.array(splev(np.linspace(0,1,n),t)).T
sp=spline(px(SPI),6000,s=2500.); C=px([(1251,480)])[0]
# the inside of the shell: everything that is not the cream margin of the old picture
lum=OLD[...,:3].mean(-1); ink=(lum<95).astype(np.uint8); ink=cv2.morphologyEx(ink,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)); cn,_=cv2.findContours(ink,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(cn,key=cv2.contourArea); IN=np.zeros((H,W),np.uint8); cv2.drawContours(IN,[c],-1,255,-1); IN=cv2.GaussianBlur(IN.astype(np.float32)/255,(0,0),2.2); IN=np.clip((IN-.5)*2.2+.5,0,1)
Y,X=np.mgrid[0:H,0:W].astype(np.float32); dx,dy=X-C[0],Y-C[1]; r=np.hypot(dx,dy); psi=(-np.arctan2(dy,dx))%(2*np.pi)
def noise(s,seed,h=H,w=W):
    g=np.random.default_rng(seed).random((int(h/s)+4,int(w/s)+4)).astype(np.float32); return cv2.resize(g,(int((g.shape[1])*s),int(g.shape[0]*s)),interpolation=cv2.INTER_CUBIC)[:h,:w]-.5
# spiral as a radius over an angle that keeps counting
a=np.unwrap(-np.arctan2(sp[:,1]-C[1],sp[:,0]-C[0])); a=a-2*np.pi*np.floor(a[0]/(2*np.pi)); rr=np.hypot(*(sp-C).T); k=np.r_[True,np.diff(np.maximum.accumulate(a))>1e-7]; a,rr=a[k],rr[k]; A0,A1=a[0],a[-1]; print('turns',(A1-A0)/6.283,'r',rr[0],rr[-1])
cc=c[:,0,:].astype(float)[::3]; oa=(-np.arctan2(cc[:,1]-C[1],cc[:,0]-C[0]))%(2*np.pi); o=np.argsort(oa); oa,orr=oa[o],np.hypot(*(cc-C).T)[o]; bins=np.linspace(0,2*np.pi,2400); Ro=np.interp(psi,np.r_[oa-2*np.pi,oa,oa+2*np.pi],np.tile(orr,3)).astype(np.float32)
inner=np.zeros((H,W),np.float32); outer=Ro.copy(); PH=psi.copy(); PH[:]=-99
J=int(np.ceil(A1/(2*np.pi)))+1
for j in range(J+1):
    Pj=psi+2*np.pi*j; R=np.interp(Pj,a,rr).astype(np.float32); ok=(Pj>=A0)&(Pj<=A1); m=ok&(R<r); inner=np.where(m,R,inner); PH=np.where(m,Pj+2*np.pi,PH); m2=ok&(R>=r); outer=np.where(m2,np.minimum(outer,R),outer); PH=np.where(m2&(PH<0),Pj,PH)
PH=np.where(PH<0,psi+2*np.pi,PH); wd=np.maximum(outer-inner,1); tb=np.arange(2400)/2400*2*np.pi; rb=np.interp(tb,np.r_[oa-2*np.pi,oa,oa+2*np.pi],np.tile(orr,3)); kr=np.exp(-.5*(np.arange(-300,301)/75.)**2); rb=np.convolve(np.tile(rb,3),kr/kr.sum(),'same')[2400:4800]; Rs=np.interp(psi,np.r_[tb,2*np.pi],np.r_[rb,rb[0]]).astype(np.float32); far=np.clip((outer-inner)/260-.35,0,1); osm=np.where(outer>=Ro-1,outer+(np.maximum(Rs,inner+20)-outer)*far,outer); v=np.clip((r-inner)/np.maximum(osm-inner,1),0,1.15); 
Aend=PH.max(); T=np.linspace(0,Aend+.1,4000); RS=np.interp(T,np.r_[a,A1+1.6,A1+3.6,A1+6.],np.r_[rr,1190,1420,1300]); 
# growth lines: their number follows the size of the whorl, they bow back like sickles
gap=7.5+.021*RS; Pc=np.r_[0,np.cumsum(RS[1:]/gap[1:]*np.diff(T))]; bow=.30*(v-.12)**2-.05*np.sin(v*3.1); Q=PH-bow+.012*noise(70,3)+.006*noise(22,4); ph=np.interp(Q,T,Pc).astype(np.float32); ph+=1.1*np.interp(ph,np.arange(0,Pc[-1]+8,3.),np.random.default_rng(8).random(len(np.arange(0,Pc[-1]+8,3.)))).astype(np.float32); gp=np.interp(Q,T,gap).astype(np.float32)
rng=np.random.default_rng(5); cuts=np.cumsum(rng.uniform(5,15,900)); seg=np.searchsorted(cuts,ph); e0=np.r_[0,cuts][seg]; e1=cuts[np.minimum(seg,899)]; into=(ph-e0)/(e1-e0); rs=rng.random((901,4)).astype(np.float32)[np.minimum(seg,900)]
# colours: umber, ochre, light ochre, vermilion brown
U=np.array([88,48,26.]);O=np.array([188,122,50.]);Lc=np.array([226,180,98.]);V=np.array([150,52,28.]); mix=lambda a,b,t:a+(b-a)*np.clip(t,0,1)[...,None]
st=lambda x,w=.035:np.clip(x/w+.5,0,1)
edge=.10*(rs[...,0]-.5)+.03*noise(26,11)
tone=.55+.35*np.sin((v-.08)*np.pi)+.30*(rs[...,1]-.5)+.22*(into-.5)+.35*noise(120,6)
o_=mix(np.broadcast_to(O*.82,(H,W,3)),Lc,st(tone-.80,.30)); o_=mix(o_,O*.70,st(.52-tone,.25)); 
b1=st(v-(.13+edge))*st((.33+edge*1.4)-v); b2=st(v-(.60+edge))*st((.80+edge)-v); o_=mix(o_,U*1.05,b1*.90); o_=mix(o_,V*.92,b2*.92); o_=mix(o_,U,st(rs[...,2]-.80,.05)*.45*(1-b1))
# brush: streaks along the growth lines
def streak(fx,fy,seed): g=np.random.default_rng(seed).random((256,4096)).astype(np.float32); return cv2.remap(g,((ph*fx)%4095).astype(np.float32),(v*fy%255).astype(np.float32),cv2.INTER_LINEAR)-.5
o_*=(1+.20*streak(2.2,9,1)+.16*streak(5.5,16,2)+.10*noise(5,9)+.12*noise(40,10))[...,None]
# worn gold on red bole between the two bands
sky=np.asarray(Image.open('assets/plates/s10/sky.jpg').convert('RGB')).astype(np.float32)[700:1500,300:1500].mean(-1); gr=sky-cv2.GaussianBlur(sky,(0,0),12); gr=np.clip(gr/26,-1,1)
def tile(a): a=np.concatenate([a,a[:,::-1]],1); a=np.concatenate([a,a[::-1]],0); return np.tile(a,(H//a.shape[0]+1,W//a.shape[1]+1)+(1,)*(a.ndim-2))[:H,:W]
gd=np.asarray(Image.open('research/raw/book/gold_worn_luke.jpg').convert('RGB'))[300:860,1240:1960].astype(np.float32); gd=cv2.resize(gd,None,fx=1.5,fy=1.5,interpolation=cv2.INTER_CUBIC); gd=gd.mean(-1); gl=cv2.GaussianBlur(gd,(0,0),60); g_=np.clip((gd/np.maximum(gl,1)-1)*2.0,-.55,.5); g_=tile(g_)[...,None]; G=np.where(g_>0,np.array([206,152,58.])+(np.array([250,218,138.])-np.array([206,152,58.]))*g_*2,np.array([206,152,58.])+(np.array([120,72,22.])-np.array([206,152,58.]))*-g_*1.6)
gb=st(v-(.385+.3*edge),.02)*st((.545+.3*edge)-v,.02); wear=st(noise(34,21)+.7*noise(11,22)+.5*noise(4,23)+.36,.05); bole=np.array([142,50,30.])*(1+.25*noise(6,24))[...,None]; gsh=(.80+.35*np.sin((v-.385)/.16*np.pi)); o_=mix(o_,bole,gb); o_=mix(o_,G*gsh[...,None],gb*wear)
INK=np.array([34,20,14.]); le=np.minimum(np.abs(v-(.385+.3*edge)),np.abs(v-(.545+.3*edge)))*wd; o_=mix(o_,INK,st(2.6-le,1.6)*.9)
# engraving: every growth line in ink, thick in the shade (both edges of the whorl, and away from the light), thin on the back of it
ld=((dx/np.maximum(r,1))*.62+(dy/np.maximum(r,1))*.78); shade=np.clip(.16+1.15*np.abs(v-.47)**1.5*2.0+.22*ld*(v-.35),0,1); f=np.abs(ph%1-.5)*2; wl=np.clip(.10+.62*shade+.10*noise(16,31),.05,.92); aa=2.2/np.maximum(gp,4); ln=np.clip((wl-(1-f))/aa*1.+.5,0,1); ln*=np.clip(.55+1.1*streak(1.3,7,7)+.35,0,1)*(1-.45*gb); o_=mix(o_,INK*1.25,ln*.80)
f2=np.abs((ph*2)%1-.5)*2; l2=np.clip((shade*1.1-.52-(1-f2))/aa/2+.5,0,1); o_=mix(o_,INK*1.2,l2*.55)
rg=np.clip((2.6-np.minimum(ph-e0,99)*gp)/1.6,0,1); o_=mix(o_,INK,rg*.85); hl=np.clip(1-np.abs((ph-e0)*gp-6)/3.,0,1)*(1-shade)*.55; o_=mix(o_,np.array([250,224,160.]),hl)      # the rests in the growth: a dark step with a lit lip
# round: a little real shadow along the spiral, under the outer whorl
do=(outer-r); di=(r-inner); o_*=(1-.55*np.exp(-di/(18+.05*wd))*(inner>5))[...,None]; o_*=(1-.30*np.exp(-do/(16+.05*wd)))[...,None]
# pearls and the ink spiral
sc=np.clip(.34+wd/620,.35,1.25); al=np.r_[0,np.cumsum(np.hypot(np.diff(RS),RS[1:]*np.diff(T)))]; arc=np.interp(PH,T,al).astype(np.float32); scT=np.interp(PH,T,np.clip(RS/1050,.30,1.15)).astype(np.float32); Pn=np.r_[0,np.cumsum(np.hypot(np.diff(RS),RS[1:]*np.diff(T))/(58*np.clip(RS[1:]/1050,.30,1.15)))]; pn=np.interp(PH,T,Pn).astype(np.float32)
sw=20*scT; o_=mix(o_,np.array([118,34,24.])*(1+.3*noise(9,41))[...,None],st(sw+58*scT-do,2.)*(wd>70)); o_=mix(o_,INK,st(3-np.abs(do-sw-58*scT),2.)*(wd>70))
pd=np.hypot(((pn%1)-.5)*58*scT,do-sw-29*scT); pr=17*scT*(1+.12*noise(13,42)); o_=mix(o_,INK,st(pr+3-pd,2.)*(wd>70)); pl=np.array([240,226,196.])*(1-.30*np.clip((((pn%1)-.5)*58*scT*.6-(do-sw-29*scT)*.6)/np.maximum(pr,1)+.2,0,1))[...,None]*(1+.10*noise(5,43))[...,None]; o_=mix(o_,pl,st(pr-pd,2.)*(wd>70))
o_=mix(o_,INK*(1+.35*noise(3,44))[...,None],st(sw+3*noise(20,45)-do,2.4)*(outer<Ro-6)); 
# cracked paint
def cracks(n,seed,warp):
    r_=np.random.default_rng(seed); m=np.ones((H//2,W//2),np.uint8); m[r_.integers(0,H//2,n),r_.integers(0,W//2,n)]=0; _,lb=cv2.distanceTransformWithLabels(m,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); mx=(X/2+warp*noise(28,seed+1)+warp*.4*noise(9,seed+2)); my=(Y/2+warp*noise(28,seed+3)+warp*.4*noise(9,seed+4)); L=lb[np.clip(my,0,H//2-1).astype(int),np.clip(mx,0,W//2-1).astype(int)]; e=np.zeros((H,W),np.float32); e[:,1:]+=(L[:,1:]!=L[:,:-1]); e[1:]+=(L[1:]!=L[:-1]); return np.clip(e,0,1)
for n,seed,k_,w_ in((1500,61,.78,1.1),(9000,71,.42,.7)):
    e=cracks(n,seed,26); on=np.clip(noise(150,seed+9)*3+.62,0,1); e=cv2.GaussianBlur(cv2.dilate(e,np.ones((2,2)) if w_>1 else np.ones((1,1))),(0,0),.7)*on; o_=mix(o_,np.array([40,22,14.]),e*k_); lt=np.roll(np.roll(e,2,0),2,1)*(1-e); o_=mix(o_,np.array([250,222,170.]),lt*k_*.32)
fl=st(noise(60,81)+.8*noise(18,82)+.5*noise(6,83)-.76,.03); o_=mix(o_,np.array([198,172,124.])*(1+.2*noise(4,84))[...,None],fl*.85)                                                      # a few flakes gone to the vellum
o_*=(1+.16*tile(gr)*1.)[...,None]
# outline
dt=cv2.distanceTransform((IN>.5).astype(np.uint8),cv2.DIST_L2,5); o_=mix(o_,INK*(1+.4*noise(3,91))[...,None],st(20+5*noise(60,92)-dt,2.4)); o_*=(1-.22*np.exp(-np.maximum(dt-20,0)/30))[...,None]
out=OLD.copy(); q=IN[...,None]; out[...,:3]=OLD[...,:3]*np.array([.84,.75,.59])*(1+.22*noise(22,95)+.16*noise(5,96))[...,None]*(1-q)+np.clip(o_,0,255)*q; out=np.clip(out,0,255).astype(np.uint8); Image.fromarray(out).save('assets/cut/s10/shell_big.png',compress_level=3); s0=Image.open('assets/cut/cast/snail/shell.png'); im=Image.fromarray(out)
im.resize(s0.size,Image.LANCZOS).save('assets/cut/s10/shell_small.png',compress_level=3); print('done',s0.size)
