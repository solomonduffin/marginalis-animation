"""Second bake for the close shot of the touch (run after bake_touch.py): the sleeve that is pulled, the painted hand that clutches it, the eye in the leg of the compass."""
from bakelib import *
import json,skia
D=C+'motley2/'; M=C+'motley/'; PAD=130
def rda(p): a=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32)/255; return a[...,2::-1].copy(),a[...,3].copy()
# ---- the sleeve: padded, and once more with the cloth dragged out by the grip at G towards U
J=json.load(open(D+'rig.json')); A0=json.load(open(M+'rig.json'))['parts']['armR']; at0={k:v['at'] for k,v in json.load(open(M+'rig.json'))['parts'].items() if v.get('parent')=='armR'}
im=cv2.imread(D+'armR.png',cv2.IMREAD_UNCHANGED)
src=D+'armR_src.png'
if not os.path.exists(src): cv2.imwrite(src,im)
r,a=rda(src); r=cv2.copyMakeBorder(r,PAD,PAD,PAD,PAD,cv2.BORDER_REPLICATE); a=cv2.copyMakeBorder(a,PAD,PAD,PAD,PAD,cv2.BORDER_CONSTANT); wr(D+'armR.png',r,a); h,w=a.shape
GR=np.array([float(v) for v in sys.argv[1].split(',')])+PAD; U=np.array([float(v) for v in sys.argv[2].split(',')]); U/=np.hypot(*U); V=np.array([-U[1],U[0]]); AMP=78.
yy,xx=np.mgrid[0:h,0:w].astype(np.float32); X,Y=xx.copy(),yy.copy()
for _ in range(14):      # inverse of: q = p + U*AMP*bump(p)
    u=(X-GR[0])*U[0]+(Y-GR[1])*U[1]; v=(X-GR[0])*V[0]+(Y-GR[1])*V[1]; b=AMP*np.exp(-(v/44)**2)*ss(-150,60,u); X=xx-U[0]*b; Y=yy-U[1]*b
r2=cv2.remap(r,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_CUBIC); a2=cv2.remap(a,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_LINEAR)
u=(xx-GR[0])*U[0]+(yy-GR[1])*U[1]; v=(xx-GR[0])*V[0]+(yy-GR[1])*V[1]; ink=np.zeros((h,w),np.float32)      # folds that run together in the fist
for k,(g,l) in enumerate(((-1.15,150),(-.62,205),(-.2,170),(.25,215),(.7,160),(1.2,140))):
    s=np.clip((60-u)/l,0,1); c=v-g*(10+88*s**.8)+5*np.sin(s*7+k*2); wd=(5.2*(1-s)**.7+.6); ink=np.maximum(ink,ss(wd,wd*.35,np.abs(c))*ss(1.,.86,s)*(u<62))
sh=ss(0,1,np.exp(-((v)/52)**2)*ss(-170,40,u))*.22; r2=r2*(1-sh[...,None]); r2=r2*(1-.82*ink[...,None])+np.array([.20,.13,.08])*.82*ink[...,None]; wr(D+'armR_pull.png',r2,a2)
P_=J['parts']; P_['armR'].update(img='armR.png',pivot=[A0['pivot'][0]+PAD,A0['pivot'][1]+PAD],faces=dict(rest='armR.png',pull='armR_pull.png'))
for k,v in at0.items(): P_[k]['at']=[v[0]+PAD,v[1]+PAD]
json.dump(J,open(D+'rig.json','w'),indent=1)
# ---- the painted hand: a fist full of cloth
s_=open('scenes/s04/bake_figs.py',encoding='utf-8').read().split('def fig(')[0].replace('from bakelib import *',''); exec(s_)
OCH=(1.72,.62,.26)
def grab(name,close):
    k=Ink(77,1000,420); y0=250; el=[(4,y0-10),(200,y0-4),(420,y0-14),(600,y0-22),(700,y0-24)]; px,py=712,y0-24; F=[]
    for i,(o,ang,l) in enumerate(((-46,-30,150),(-24,-14,186),(-2,0,200),(21,14,188),(45,29,152))):
        if not close: ang*=1.7; l*=1.08
        a=math.radians(ang); x,y=px+14,py+o; kx,ky=x+math.cos(a)*l*.52,y+math.sin(a)*l*.52; b=a+(.75 if close else .28); F.append([(x,y),(kx,ky),(kx+math.cos(b)*l*.27,ky+math.sin(b)*l*.27),(kx+math.cos(b+.5*close)*l*.27+math.cos(b+.8*close)*l*.22,ky+math.sin(b+.5*close)*l*.27+math.sin(b+.8*close)*l*.22)])
    a=math.radians(-100 if not close else -78); F.append([(px-10,py-34),(px+math.cos(a)*70+6,py-34+math.sin(a)*52),(px+math.cos(a+.9)*70+40,py-34+math.sin(a+.3)*78)])
    k.line(el,WH,64,60); k.ell(px+4,py,64,72,WH)
    for f in F: k.line(f,WH,50,44)
    k.line(el,OCH,48,42); k.ell(px+4,py,54,62,OCH)
    for f in F[:5]:
        if close: k.line(f,DK,44,38)
        k.line(f,OCH,34,28)
    k.line(F[5],OCH,36,29)
    for i,f in enumerate(F[:5]): k.line([(f[0][0]+24,f[0][1]+16),((f[0][0]+f[1][0])/2+12,(f[0][1]+f[1][1])/2+17)],DK,5,3)
    for f in F: k.dot(*f[-1],8,WH)
    for i in range(9): x=60+i*70; k.line([(x,y0-32),(x+10,y0-12),(x-2,y0+4)],DK,6,4)      # the same ink stripes as his body
    k.out(name,flake=.14,seed=77)
grab('grab0',0); grab('grab1',1)
# ---- the eye: 400 px, lids along x. Four states: shut, slit, half, open
def eye(name,o,px=0,py=0):
    n=400; yy,xx=np.mgrid[0:n,0:n].astype(np.float32); x,y=(xx-200)/150,(yy-200)/150; wob=(noise(n,n,30,5,2)-.5)*.05; x=x+wob; y=y+(noise(n,n,30,9,2)-.5)*.05
    top=-.78*o*np.sqrt(np.clip(1-x*x,0,1))**.9; bot=.70*max(o,.03)*np.sqrt(np.clip(1-x*x,0,1)); ins=ss(-.03,.03,y-top)*ss(-.03,.03,bot-y)*(np.abs(x)<1)
    R=np.hypot(x,y*1.0); lid=ss(1.14,1.08,np.hypot(x/1.06,y/.98)); hat=lines((np.arctan2(y,x)*11+R*1.3),np.clip(.35+.55*ss(.4,1.1,R),0,.9)*1.); base=np.dstack([.80-.15*R,.55-.12*R,.20-.05*R]); lidc=base*(1-.62*hat[...,None])
    ew=np.dstack([np.full((n,n),1.),np.full((n,n),.93),np.full((n,n),.72)]).astype(np.float32); q=np.hypot(x-px,y-py); iris=ss(.60,.57,q); ic=np.array([1.,.74,.16])*(1-.45*lines(np.arctan2(y-py,x-px)*9,np.full((n,n),.38,np.float32))[...,None]); ew=ew*(1-iris[...,None])+ic*iris[...,None]
    for r0,wd in((.60,.035),(.36,.05)): k=ss(wd,wd*.4,np.abs(q-r0))[...,None]; ew=ew*(1-k)+np.array([.13,.06,.02])*k
    k=ss(.17,.14,q)[...,None]; ew=ew*(1-k)+np.array([.05,.02,.01])*k; ew*=(.62+.38*ss(0,.34,y-top))[...,None]
    if o==0:      # asleep: one curved line and five lashes
        cv=.30*(1-x*x)-.02; shut=ss(.055,.02,np.abs(y-cv))*(np.abs(x)<.92); 
        for q0 in(-.66,-.34,0.,.34,.66): xl=q0*(1+.42*(y-(.30*(1-q0*q0)))/.3*.55); shut=np.maximum(shut,ss(.036,.012,np.abs(x-xl))*((y>.28*(1-q0*q0))&(y<.30*(1-q0*q0)+.24)))
        lidc=lidc*(1-shut[...,None])+np.array([.07,.035,.015])*shut[...,None]; ins=ins*0; lidc=lidc*(1-.28*ss(.02,.5,cv-y)[...,None]*0); top=bot=np.full((n,n),9.,np.float32)
    c=lidc*(1-ins[...,None])+ew*ins[...,None]; ln=np.maximum(ss(.055,.02,np.abs(y-top)),ss(.045,.015,np.abs(y-bot)))*(np.abs(x)<1.0); ln=np.maximum(ln,ss(.05,.02,np.abs(np.hypot(x/1.06,y/.98)-1.09))); c=c*(1-ln[...,None])+np.array([.10,.05,.02])*ln[...,None]; wr(C+name+'.png',c,lid)
eye('eye0',0.); eye('eye1',.28,-.1,0); eye('eye2',.66,-.1,-.1); eye('eye3',1.,-.26,-.22)
Z=np.zeros((900,1500,3),np.float32)+.25; X_=0
for f,sc,(x,y) in (('motley2/armR',.7,(0,0)),('motley2/armR_pull',.7,(420,0)),('eye0',.5,(840,0)),('eye1',.5,(1040,0)),('eye2',.5,(1240,0)),('eye3',.5,(840,200)),('grab0',.7,(40,600)),('grab1',.7,(780,600))):
    b=cv2.imread(C+f+'.png',cv2.IMREAD_UNCHANGED).astype(np.float32)/255; b=cv2.resize(b,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA)[:900-y,:1500-x]; q=Z[y:y+b.shape[0],x:x+b.shape[1]]; q[:]=q*(1-b[...,3:])+b[...,:3]*b[...,3:]
cv2.imwrite(sys.argv[3],(Z*255).astype(np.uint8))
# ---- the lower fingers of the reaching hand: cut off the splinter that the first bake left at their tip
q=cv2.imread(D+'hand_point.png',cv2.IMREAD_UNCHANGED); al=q[...,3].copy(); op=cv2.morphologyEx(al,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13))); z=np.zeros_like(al); z[72:,262:]=255; al=np.where(z>0,np.minimum(al,cv2.GaussianBlur(op,(0,0),.8)),al); q[...,3]=al; cv2.imwrite(D+'hand_point.png',q)
