"""The Fool of s04: the shared rig with redrawn joints. Same card, same paint, same proportions; only the seams are drawn properly.
 armL: a whole sleeve with a round shoulder cap, stitched seam and a gold button as rivet. foreL: soft elbow. armR/foreR/handR: red scraps and stamped marks gone, a real cuff.
 crest+head: feathers run into each other instead of a straight cut. shinL/R 'flat': the shoe turned at the ankle so that he can stand."""
from bakelib import *
import shutil,json,glob
SRC='assets/cut/fool/motley/'; D='assets/cut/s04/motley/'
for f in glob.glob(SRC+'*'): shutil.copy(f,D)
def rda(n): a=cv2.imread(SRC+n+'.png',cv2.IMREAD_UNCHANGED).astype(np.float32)/255; return a[...,2::-1].copy(),a[...,3].copy()
def wp(n,rgb,a): wr(D+n+'.png',rgb,a)
def pad(im,t,b,l,r): return cv2.copyMakeBorder(im,t,b,l,r,cv2.BORDER_CONSTANT,value=0)
rig=json.load(open(SRC+'rig.json',encoding='utf-8')); PT=rig['parts']
INK=np.array([.27,.20,.15],np.float32); VEL=np.array([.70,.63,.49],np.float32)
def grid(h,w): return np.mgrid[0:h,0:w].astype(np.float32)
def seg(h,w,a,b,ra,rb,rm=None):
    """signed distance to a tapered capsule, and u along, v across (-1..1)"""
    yy,xx=grid(h,w); dx,dy=b[0]-a[0],b[1]-a[1]; l=math.hypot(dx,dy); u=((xx-a[0])*dx+(yy-a[1])*dy)/l/l; uc=np.clip(u,0,1); r=ra+(rb-ra)*uc
    if rm is not None: r=r-(ra+(rb-ra)*.5-rm)*np.sin(uc*math.pi)
    ex,ey=xx-a[0]-dx*uc,yy-a[1]-dy*uc; return np.hypot(ex,ey)-r,u,((xx-a[0])*-dy+(yy-a[1])*dx)/l/r
def mix(img,c,m): m=m[...,None] if m.ndim==2 else m; return img*(1-m)+np.asarray(c,np.float32)*m
def stroke(m,pts,w,seed=0,taper=True):
    """a pen line with pressure"""
    r=np.random.RandomState(seed); p=np.array(pts,float); t=np.linspace(0,len(p)-1,70); q=np.stack([np.interp(t,range(len(p)),p[:,i]) for i in(0,1)],1)
    for _ in range(3): q[1:-1]=(q[:-2]+2*q[1:-1]+q[2:])/4
    for i,(a,b) in enumerate(zip(q,q[1:])):
        u=i/len(q); ww=w*(math.sin(math.pi*min(1,.12+u*.88))**.5 if taper else 1)*r.uniform(.85,1.15); cv2.line(m,tuple(int(v*16) for v in a),tuple(int(v*16) for v in b),1.,max(1,int(round(ww))),cv2.LINE_AA,4)
def button(rgb,a,x,y,s=1.25):
    t,ta=rda('torso'); c=t[383-27:383+27,200-27:200+27]; n=int(54*s); c=cv2.resize(c,(n,n),interpolation=cv2.INTER_CUBIC); yy,xx=grid(n,n); d=np.hypot(xx-n/2,yy-n/2); m=ss(21*s+1,21*s-1.5,d); y0,x0=int(y-n/2),int(x-n/2)
    sh=np.zeros(a.shape,np.float32); cv2.circle(sh,(int(x+3),int(y+5)),int(22*s),1.,-1,cv2.LINE_AA); sh=blur(sh,5); rgb[:]=mix(rgb,INK*.45,sh*.6)
    g=np.clip((lum(c)-.12)*1.55,0,1)[...,None]*np.array([1.12,.86,.42],np.float32)+.02; rgb[y0:y0+n,x0:x0+n]=mix(rgb[y0:y0+n,x0:x0+n],g,m)
# ---- blue sleeve texture, native grain, from his own forearm ----
fr,fa=rda('foreL'); crop=fr[24:372,84:212]; blue=np.pad(crop,((160,200),(127,127),(0,0)),mode='reflect'); low=blur(blue,55); blue=np.clip(blue/np.maximum(low,1e-3)*(.35*low+.65*low.mean((0,1))),0,1)
# ---- armL ----
W,H=440,620; pv,el=(290,125),(129,479); d,u,v=seg(H,W,pv,el,94,97,86); wob=(noise(H,W,60,3,2)-.5)*7; d=d+wob; A=ss(1.2,-1.2,d-7)
tex=cv2.warpAffine(blue,cv2.getRotationMatrix2D((blue.shape[1]/2,blue.shape[0]/2),-math.degrees(math.atan2(161,354)),1.),(blue.shape[1],blue.shape[0]),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); cy,cx=tex.shape[0]//2,tex.shape[1]//2; mx,my=(pv[0]+el[0])//2,(pv[1]+el[1])//2
yy,xx=grid(H,W); rgb=cv2.remap(tex,xx-mx+cx,yy-my+cy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
rgb=rgb*(1-.34*ss(.45,1.05,-v)*ss(-.4,.1,u))[...,None]*(1-.10*ss(.6,1.,v))[...,None]          # the underside turns away from the light
ink=np.zeros((H,W),np.float32); ax=np.array([-161,354],np.float32)/389; nx=np.array([-ax[1],ax[0]])                 # nx points to the back edge
at=lambda s,q:np.array(pv)+ax*s+nx*q
for i in range(24): s=70+i*13.5; q=-74+4*math.sin(i*1.7); stroke(ink,[at(s,q),at(s-7,q+17+5*math.sin(i*2.3))],4,i)          # the card's own comb hatching on the shaded side
for i,(s0,q0,s1,q1,s2,q2) in enumerate([(96,40,190,52,300,40),(120,8,220,-6,330,10),(150,-34,240,-46,330,-38),(62,62,110,66,170,60),(230,26,300,22,372,34)]): stroke(ink,[at(s0,q0),at(s1,q1+5),at(s2,q2)],3,i+40)
seam=np.zeros((H,W),np.float32); arc=[at(52*math.cos(a)+4,78*math.sin(a)) for a in np.linspace(-1.35,1.35,15)]; stroke(seam,arc,5,9,False); st=np.zeros((H,W),np.float32)
for a in np.linspace(-1.2,1.2,13): c=at(52*math.cos(a)+4,78*math.sin(a)); e=np.array([c-np.array(pv)]).ravel(); e=e/np.hypot(*e)*10; stroke(st,[c-e,c+e],4,int(a*50)+99,False)
con=ss(4.2,1.4,np.abs(d+1.5)+(noise(H,W,26,21,2)-.5)*2.4); rgb=mix(rgb,INK*.8,np.clip(ink*.60,0,1)); rgb=mix(rgb,INK*.6,np.clip(blur(seam,.7)*.85,0,1)); rgb=mix(rgb,(.86,.77,.56),np.clip(st*.9,0,1)); rgb=mix(rgb,VEL*(.92+.2*noise(H,W,9,5,2))[...,None],ss(-.5,2.,d)); rgb=mix(rgb,INK*1.15,con*.86*(.62+.5*noise(H,W,30,8,2)))
pin,_=rda('armL'); px_,py_=map(int,PT['armL']['pivot']); q=pin[py_-34:py_+34,px_-34:px_+34]; gy,gx=grid(68,68); pm=ss(26.5,24.,np.hypot(gx-34,gy-34)); sh=np.zeros((H,W),np.float32); cv2.circle(sh,(pv[0]+3,pv[1]+5),25,1.,-1,cv2.LINE_AA); rgb=mix(rgb,INK*.4,blur(sh,5)*.6); y0,x0=pv[1]-34,pv[0]-34; rgb[y0:y0+68,x0:x0+68]=mix(rgb[y0:y0+68,x0:x0+68],q,pm)      # the same gold pin as on the shared puppet
wp('armL',rgb,A)
PT['armL'].update(pivot=list(map(float,pv)),at=[80.,178.]); PT['foreL']['at']=list(map(float,el))
# ---- foreL: the elbow end melts into the upper sleeve ----
T=100; fr2,fa2=pad(fr,T,0,0,0),pad(fa,T,0,0,0); h,w=fa2.shape; px,py=177,14+T; dd=np.hypot(*(grid(h,w)[::-1]-np.array([172,py]).reshape(2,1,1))); yy,xx=grid(h,w); tx=cv2.remap(blue,xx-172+blue.shape[1]//2,yy-py+300,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
k=ss(T+34,T+4,yy)*(dd<97)+(yy<T+3); k=np.clip(k,0,1); cap=ss(90,30,dd)*ss(py-78,py-6,yy+(noise(h,w,14,3,2)-.5)*30); rgb=mix(fr2,tx,k*(yy<T+34)); al=np.where(yy<T+6,cap*(dd<96),fa2*np.clip(ss(T-60,T+40,yy)+cap,0,1)); al=np.clip(blur(al,1.0)*(yy<T+50)+fa2*(yy>=T+50),0,1); wp('foreL',rgb,al); PT['foreL']['pivot'][1]+=T
for n,p in PT.items():
    if p.get('parent')=='foreL': p['at']=[p['at'][0],p['at'][1]+T]
# ---- cream sleeve ----
def cream_fill(rgb,a,m,seed):
    """replace m by clean cream paint grown from the sleeve's own colour"""
    src=rda('armR')[0][92:190,42:118]; t=np.pad(src,((rgb.shape[0],)*2,(rgb.shape[1],)*2,(0,0)),mode='reflect')[rgb.shape[0]-40:][:rgb.shape[0],:rgb.shape[1]]; t=t/np.maximum(blur(t,26),1e-3); ok=((a>.98)&(m<.5)).astype(np.float32); sm=min(30,20+0*seed); t=t*(blur(rgb*ok[...,None],sm)+1e-3*np.array([.84,.66,.42]))/(blur(ok,sm)+1e-3)[...,None]; return mix(rgb,np.clip(t,0,1),blur(m.astype(np.float32),2.2))
def redmask(rgb): return cv2.dilate(((rgb[...,0]-rgb[...,1]>.30)&(rgb[...,1]<.55)).astype(np.uint8),np.ones((9,9)))
for n,(jx,jy) in (('armR',(189,373)),('foreR',(65,81))):
    rgb,a=rda(n) if n=='armR' else rda('../../../../out/versions/fool_v1/motley/foreR');      # the sleeve without the shared slit: this one gets its own
    h,w=a.shape; yy,xx=grid(h,w); dj=np.hypot(xx-jx,yy-jy); m=(redmask(rgb)>0)|(dj<64); rgb=cream_fill(rgb,a,m,1)
    if n=='foreR':
        # the hand comes out of a slit in the hanging sleeve: dark opening, turned-back cuff
        c,s=.45,.89; X,Y=xx-170,yy-178; U,V=X*c+Y*s,-X*s+Y*c; e=np.hypot(U/112,V/90)+(noise(h,w,40,4,2)-.5)*.05; r2=np.hypot((U+4)/96,V/76)+(noise(h,w,30,6,2)-.5)*.05
        rgb=mix(rgb,INK*.5,blur((e<1.12).astype(np.float32),9)*.45); cuff=cream_fill(rgb,a,(e<1.1).astype(np.float32),2)*(1.10-.35*ss(-.2,1,U/112))[...,None]; ang=np.arctan2(V,U); pl=ss(.55,.9,np.abs(np.sin(ang*13+noise(h,w,50,9)*3))); cuff=mix(cuff,INK,pl*.30*ss(.7,1.,e)); rgb=mix(rgb,cuff,ss(1.01,.99,e)); rgb=mix(rgb,INK*.75,ss(.035,.012,np.abs(e-1))*.9); rgb=mix(rgb,INK*.28,ss(1.02,.97,r2)*.94)
        a=a*np.maximum(np.maximum(ss(60,22,dj),ss(84,122,xx+.10*(yy-81))),ss(128,150,yy))      # the elbow end melts into the upper sleeve
    wp(n,rgb,a)
rgb,a=rda('handR'); h,w=a.shape; yy,xx=grid(h,w); m=redmask(rgb)>0; m&=(yy<30)|(yy>175); hd=np.hypot((xx-83)/68,(yy-106)/93); hd=np.maximum(hd,0)+(noise(h,w,40,2,2)-.5)*.06; rgb=mix(rgb,(.80,.60,.49),blur(m.astype(np.float32),2)); rgb=mix(rgb,INK,ss(.07,.03,np.abs(hd-.96))*.85); wp('handR',rgb,ss(1.02,.99,hd))
# ---- cap: neck feathers of the cock and of the hood are one drawing ----
hr,ha=rda('head'); h,w=ha.shape; yy,xx=grid(h,w); n=noise(h,w,46,12,3); n2=noise(h,w,14,13,2)
hair=((lum(hr)<.42)&(hr[...,2]<.35)).astype(np.float32); feath=ss(480,560,xx)*ss(150,60,yy-(xx-520)*.0)            # only the feathered neck, never the hair
top=ss(20,150,yy-(xx-693)*.10+(n-.5)*90+(n2-.5)*50); fade=np.where(xx>470,np.maximum(top,1-ss(455,560,xx)),1.); keephair=cv2.dilate(hair,np.ones((5,5)))*ss(700,640,xx)*ss(20,60,yy); keephair=blur(keephair,4); a2=ha*np.clip(np.maximum(fade,np.clip(keephair*1.4,0,1)),0,1)
edge=912+ss(0,265,yy)*4-ss(120,300,yy)*8; a2*=np.where(yy<300,ss(edge+8,edge+4,xx),1.); wp('head',hr,a2)
cr,ca=rda('crest'); ch,cw=ca.shape; ex=90; cr2,ca2=pad(cr,0,ex,0,0),pad(ca,0,ex,0,0); h,w=ca2.shape; yy,xx=grid(h,w)     # an apron of feathers that goes down behind the hood
src=cr[150:285,138:225]; t=np.pad(src,((135,220),(140,230),(0,0)),mode='reflect')[:h,:w]
poly=[(70,214),(110,180),(238,170),(243,240),(236,285),(218,330),(180,356),(130,350),(96,300)]; ap=polymask(h,w,poly,1.5); new=np.clip(ap-ca2*(ca2>.98),0,1); rgbc=mix(cr2,t,np.clip(new*1.0,0,1)); k=blur((ca2>.98).astype(np.float32),5); rgbc=np.where((ca2>.98)[...,None],cr2,rgbc)
ed=np.zeros((h,w),np.float32); stroke(ed,[(232,205),(237,240),(231,284),(213,326)],5,3,False); rgbc=mix(rgbc,INK*1.3,blur(ed,.6)*.8); wp('crest',rgbc,np.maximum(ca2,ap))
# ---- shoes that stand ----
for n in('shinL','shinR'):
    r_,a_=rda(n); h,w=a_.shape; yy,xx=grid(h,w); cx_=144.; ay=812.; leg=ss(58,56,np.where(yy<ay,np.abs(xx-cx_)*0+np.where(yy<770,0,np.abs(xx-cx_)),np.hypot(xx-cx_,yy-ay))); leg=np.where(yy<770,1.,leg); shoe=a_*ss(772,778,yy); sr=mix(r_,(.84,.78,.68),blur((np.hypot(xx-cx_,np.maximum(0,yy-ay))<62).astype(np.float32)*(yy<900),2)); L=340
    sr,sa,lr,la=[pad(q,0,0,L,90) for q in(sr,shoe,r_,a_*leg)]; M=cv2.getRotationMatrix2D((cx_+L,ay+8),-84,1.); sr=cv2.warpAffine(sr,M,(sr.shape[1],h),flags=cv2.INTER_CUBIC); sa=cv2.warpAffine(sa,M,(sa.shape[1],h),flags=cv2.INTER_LINEAR); o=la+sa*(1-la); c=(lr*la[...,None]+sr*(sa*(1-la))[...,None])/np.maximum(o,1e-3)[...,None]; wp(n+'_flat',c,o)
    ys,xs=np.where(o>.6); toe=xs.min(); print(n,'toe',toe,ys[xs<toe+30].max(),'low',ys.max(),xs[ys>=ys.max()-2].mean()); q=dict(PT[n]); q.update(img=n+'_flat.png',pivot=[q['pivot'][0]+L,q['pivot'][1]]); PT[n+'F']={**q,'grp':'flat'}; 
rig['hides']['flat']=['shinL','shinR']; json.dump(rig,open(D+'rig.json','w'),indent=1)
# check sheet
S=np.zeros((1240,2300,3),np.float32)+np.array([.10,.12,.14],np.float32); x=0
for n,s in(('armL',1),('foreL',1),('armR',1),('foreR',1),('handR',1),('crest',1),('head',.5),('shinL_flat',.8)):
    b=cv2.imread(D+n+'.png',cv2.IMREAD_UNCHANGED).astype(np.float32)/255; b=cv2.resize(b,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); y=0
    if n=='crest': x=0
    y=640 if n in('crest','head','shinL_flat') else 0; b=b[int(700*s):] if 'flat' in n else b; b=b[:1240-y]
    if n=='shinL_flat': pass
    a=b[...,3:]; S[y:y+b.shape[0],x:x+b.shape[1]]=S[y:y+b.shape[0],x:x+b.shape[1]]*(1-a)+b[...,2::-1]*a; x+=b.shape[1]+12
cv2.imwrite(sys.argv[1],(S[...,::-1]*255).astype(np.uint8))
