"""paints the hand: light from Blender (h), place on the hand (q) -> flesh in tempera tones, engraved lines that are the slices of the hand, white heightening, nails, creases, ink; the arm turns into night. And the light on the sheet (p).
python -m kit.gpuq cpu "s34 hand" -- .venv/Scripts/python.exe scenes/s34/bake_hand.py IN OUT [first last]"""
import sys,os; sys.path[:0]=['scenes/s34']
import numpy as np,cv2,glob; from concurrent.futures import ThreadPoolExecutor
import hand as HD, clock as K, handmesh; from geo import sm
cv2.setNumThreads(2); IN,OUT=sys.argv[1:3]; F0,F1=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (0,9999); FORCE='force' in sys.argv
LO=np.array([-1.7,-1.1,-3.]); HI=np.array([1.4,.8,2.7]); B=HD.bones('suns'); W,H=1920,1080
rng=np.random.default_rng(1); NS=[cv2.GaussianBlur(np.pad(rng.normal(size=(1024,1024)),100,mode='wrap').astype(np.float32),(0,0),s)[100:-100,100:-100] for s in(24,6,1.4)]; NS=[n/n.std() for n in NS]
def samp(n,u,v): return cv2.remap(n,(u*300%1024).astype(np.float32),(v*300%1024).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def rd(p): a=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32)/65535.; a[...,:3]=a[...,2::-1]; return a
def up(a,f=cv2.INTER_CUBIC): return cv2.resize(a,(W,H),interpolation=f)
RV=np.array([0,.16,.34,.54,.74,.90,1.]); RC=np.array([(40,24,22),(94,52,36),(152,92,62),(198,138,100),(224,172,132),(238,200,162),(250,228,196)],np.float32)       # browner, as on vellum: less bare pink
def line(ph,wd,px):
    """dark where the phase is near a whole number; wd = share of the spacing that is ink; px = spacing in pixels"""
    d=abs(ph-np.round(ph))*px; return np.clip(wd*px/2-d+.5,0,1)*np.clip(wd*px*1.6,0,1)
def hand(f):
    o=f'{OUT}/hand/{f:05d}.png'
    if os.path.exists(o) and not FORCE: return
    a=rd(f'{IN}/h{f:05d}.png'); q=rd(f'{IN}/q{f:05d}.png'); al=a[...,3]; pm=np.dstack([a[...,:3]*al[...,None],al]); pm=up(pm).clip(0,1); al=pm[...,3]; L=pm[...,:3]/np.maximum(al,.02)[...,None]
    qa=q[...,3:4]; qa=np.where(qa>.35,qa,0); Q=np.dstack([q[...,:3]*qa,qa]); Q=up(Q,cv2.INTER_LINEAR); ys,xs=np.where(al>.004)
    if len(ys)<50: cv2.imwrite(o,np.zeros((H,W,4),np.uint8)); return
    y0,y1,x0,x1=max(0,ys.min()-6),min(H,ys.max()+7),max(0,xs.min()-6),min(W,xs.max()+7); s=np.s_[y0:y1,x0:x1]; al,L,Q=al[s],L[s],Q[s]; R=Q[...,:3]/np.maximum(Q[...,3:4],.02)*(HI-LO)+LO; x,y,z=R[...,0],R[...,1],R[...,2]
    v=(L@np.array([.42,.44,.14],np.float32)); blue=np.clip((L[...,2]-L[...,0])*1.5,0,1); n0,n1,n2=[samp(n,x*.9+y*.55,z*.9+y*.35) for n in NS]
    v=np.clip((v-.10)*1.10,0,1.02)**1.55*.97+.022*n1+.012*n2; C=np.stack([np.interp(v,RV,RC[:,i]) for i in range(3)],-1).astype(np.float32); C*=(1+.035*n0+.03*n2)[...,None]; C+=(n0*np.clip(v,0,1))[...,None]*np.array([2,-4,-4.])
    C=C*(1-.62*blue[...,None])+np.array([74,104,190.])*(.25+v)[...,None]*.62*blue[...,None]
    PD=np.min([np.hypot(np.hypot(x-(a0+(b0-a0)*np.clip((z-.2)/.85,0,1)),y-.03)*1.,0)-.17 for a0,b0 in((-.24,-.35),(-.08,-.115),(.09,.12),(.22,.33))],0)*(z>.15)+0*z; PD=np.where(z<.2,0,PD); PD=PD+np.clip(z-1.0,0,9)*2
    dk=np.zeros_like(v); warm=np.zeros_like(v); nail=np.zeros_like(v); lun=np.zeros_like(v); ne=np.zeros_like(v)
    for n,J,r,Rs in B:
        for k in(1,2,3): warm+=(.5,.6,1.)[k-1]*np.exp(-((x-J[k][0])**2+(y-J[k][1])**2+(z-J[k][2])**2)/(r[k]*1.2)**2)
        for k in(1,2):
            u=J[k]-J[k-1]; u=u/np.linalg.norm(u); D=[x-J[k][0],y-J[k][1],z-J[k][2]]; ss=D[0]*u[0]+D[1]*u[1]+D[2]*u[2]; side=Rs[k][:,0]; w=(D[0]*side[0]+D[1]*side[1]+D[2]*side[2])/r[k]; bk=(Rs[k-1]+Rs[k])@np.array([0,.5,0]); bb=D[0]*bk[0]+D[1]*bk[1]+D[2]*bk[2]; near=(np.sqrt(D[0]**2+D[1]**2+D[2]**2)<r[k]*1.6)&(bb>0)
            for off,am,wd in((0,1.,.80),(.036,.8,.62),(-.038,.8,.66),(.066,.5,.40),(-.072,.5,.45)): e=ss-off*r[k]/.13-(.016*np.sign(off)*(1-w*w))-.006*n1; dk=np.maximum(dk,near*am*np.exp(-(e/.0052)**2)*sm(wd,wd*.55,abs(w)))
        Rn=Rs[2]; tip=J[3]; rn=r[3]; q3=[(x-tip[0])*Rn[0,j]+(y-tip[1])*Rn[1,j]+(z-tip[2])*Rn[2,j] for j in range(3)]; e=np.sqrt((q3[0]/(rn*.70))**2+((q3[2]+rn*.10)/(rn*.98))**2); on=(q3[1]>0)&(abs(q3[2])<rn*1.5); nail=np.maximum(nail,on*sm(1.02,.96,e)); ne=np.maximum(ne,on*np.exp(-((e-1.02)/.045)**2)*sm(.95,.2,q3[2]/rn)); lun=np.maximum(lun,on*sm(.46,.38,np.sqrt((q3[0]/(rn*.70))**2+((q3[2]+rn*1.02)/(rn*.62))**2)*.8)*nail)
    C+=np.clip(warm,0,1.2)[...,None]*np.array([5,-6,-7.])*np.clip(v*1.4,0,1)[...,None]
    NC=np.array([242,208,176.])*(.34+.72*np.clip(v,0,1))[...,None]; C=C*(1-.75*nail[...,None])+NC*.75*nail[...,None]; C+=lun[...,None]*np.array([12,24,26.])
    gz=lambda p: np.maximum(np.hypot(*np.gradient(p)),1e-4)
    # the strokes follow each finger: along its bones, slanting across it, only where it is dark; they swell into the shadow and run out into the light
    SW=np.exp(-np.clip(PD-.01,0,9)/.035)*1.; SS=SW*z; LAT=SW*0.; 
    for n,J,r,Rs in B:
        l0=J[0][2]
        for k in range(3):
            u=J[k+1]-J[k]; ln_=np.linalg.norm(u); u=u/ln_; w=[x-J[k][0],y-J[k][1],z-J[k][2]]; a_=w[0]*u[0]+w[1]*u[1]+w[2]*u[2]; tt=np.clip(a_/ln_,0,1); d=np.sqrt(sum((w[i]-u[i]*ln_*tt)**2 for i in range(3)))-(r[k]+(r[k+1]-r[k])*tt); sd=Rs[k][:,0]; q=np.exp(-np.clip(d+.02,0,9)/.018)*3; SW+=q; SS+=q*(l0+a_); LAT+=q*((w[0]*sd[0]+w[1]*sd[1]+w[2]*sd[2])/r[k]); l0+=ln_
    s_=SS/SW; lat=np.clip(LAT/SW,-1.2,1.2); swell=v+.030*n1+.045*n0
    sp=.0205; ph=(s_-.050*lat-.030*(1-lat**2)+.0035*n0+.0012*n1)/sp; px=np.clip(1/gz(cv2.GaussianBlur(ph.astype(np.float32),(0,0),1.2)),3.0,30.); dark=sm(.74,.10,swell)*(1-.55*nail); I=line(ph,.62*dark**.85,px)*sm(.02,.10,dark)
    ph2=(s_+.085*lat+.0035*n1)/.0225; px2=np.clip(1/gz(cv2.GaussianBlur(ph2.astype(np.float32),(0,0),1.2)),3.0,30.); d2=sm(.42,.06,swell)*(1-nail); I=np.maximum(I,line(ph2,.40*d2,px2)*(d2>.03)*.85)
    hi=sm(.80,1.0,v)*(1-nail); Wt=line(ph+.5,.20*hi,px)*(hi>.05)
    disc=np.zeros_like(v); m=(Q[...,3]>.9)
    for c_ in(x,z,y): k=c_.astype(np.float32); disc=np.maximum(disc,cv2.dilate(k,np.ones((3,3)))-cv2.erode(k,np.ones((3,3))))
    disc=np.where(cv2.erode(m.astype(np.uint8),np.ones((5,5)))>0,sm(.10,.20,disc),0); disc=cv2.GaussianBlur(disc.astype(np.float32),(0,0),.8)
    ed=cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5); ink=np.clip(4.6+1.0*n1-ed,0,1)*(al>.02)
    ik=np.array([58,32,18.]); 
    def lay(C,a,c): a=np.clip(a,0,1)[...,None]; return C*(1-a)+np.asarray(c)*a
    C=lay(C,dk*.78,(86,50,28)); C=lay(C,ne*.8,(92,56,34)); C=lay(C,I*.88,ik); C=lay(C,Wt*.38,(255,246,226)); C=lay(C,np.maximum(ink*.9,disc*.85),(46,26,16))
    # below the wrist the arm is no longer flesh: night, and the lines of the engraver in gold
    zz=z+.022*n0+.014*n1; fl=sm(-1.05,-.20,zz); go=sm(-2.3,-.9,zz); gold=np.array([236,182,84.]); night=np.array([16,30,86.])*(1+.2*n1)[...,None]; ln=np.clip(np.maximum(line(ph,.16+.30*np.clip(v,0,1),px),ink),0,1); N=lay(night,ln*(.25+.95*np.clip(v*1.2,0,1)),gold); aa=al*np.clip(np.maximum(fl,go*np.maximum(.80*sm(-1.9,-.6,zz),ln)),0,1); C=C*fl[...,None]+N*(1-fl[...,None])
    O=np.zeros((H,W,4),np.uint8); O[s]=np.dstack([C[...,::-1],aa*255]).clip(0,255).astype(np.uint8); cv2.imwrite(o+'.tmp.png',O,[cv2.IMWRITE_PNG_COMPRESSION,1]); os.replace(o+'.tmp.png',o)
REF=np.array([1.0,.985,.965])
def shade(f):
    o=f'{OUT}/shade/{f:05d}.png'
    if os.path.exists(o) and not FORCE: return
    a=rd(f'{IN}/p{f:05d}.png'); al=a[...,3:4]; pm=up(np.dstack([a[...,:3]*al,al])).clip(0,1); al=pm[...,3:4]; c=pm[...,:3]/np.maximum(al,.02); c=(c/REF)*1.10
    if f in(F0,): print('light on the sheet',np.percentile(c[al[...,0]>.9],[5,50,95],axis=0).round(2) if (al>.9).any() else '')
    c=np.clip(c,0,1)**1.12; O=np.dstack([c[...,::-1],al]); cv2.imwrite(o+'.tmp.png',(O*255).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,1]); os.replace(o+'.tmp.png',o)
if __name__=='__main__':
    for k in('hand','shade'): os.makedirs(f'{OUT}/{k}',exist_ok=True)
    fs=sorted(int(os.path.basename(p)[1:6]) for p in glob.glob(IN+'/p?????.png')); fs=[f for f in fs if F0<=f<F1]
    with ThreadPoolExecutor(4) as X: list(X.map(lambda f:(hand(f),shade(f)),fs))
    print('done',len(fs))
