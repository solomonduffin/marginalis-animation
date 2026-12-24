"""zone C: the crooked house (half built, and finished for later scenes), timber, ladder, scaffold.  python bake7.py <scratch>
All wood is one painted texture: the ploughed field's own brush strokes, regraded. House: June, Spinola Hours (Getty)."""
from bakelib import *; from bake_rim import addrim,noise
P='assets/plates/s02/'; K='assets/cut/s02/'
F=src(P+'field2.png'); F=F[200:460,500:1700,:3]
def wood(w,h,seed=0,mul=(1.02,1.04,1.0)):
    """a beam seen from the side: grain along x, lit upper edge, dark lower edge, ink line round it"""
    r=np.random.RandomState(seed); y=r.randint(0,F.shape[0]-60); x=r.randint(0,F.shape[1]-900); y=r.randint(0,F.shape[0]-90); a=cv2.resize(F[y:y+max(30,min(90,int(h*2.2))),x:x+int(min(880,max(60,w*.7)))],(w,h),interpolation=cv2.INTER_AREA); a=grade(a,mul,.62,1.5,24+r.randint(-10,10))
    v=np.linspace(0,1,h)[:,None,None]; a=a+30*np.clip(1-v*4,0,1)-46*np.clip((v-.62)/.38,0,1); e=np.ones((h,w),np.float32); e[:2]=e[-2:]=.45; e[:,:2]=e[:,-2:]=.5; e=cv2.GaussianBlur(e,(0,0),.7); a=a*e[...,None]+np.array([38,24,16])*(1-e[...,None]); return np.clip(a,0,255)
def endgrain(s,seed=0):
    Y,X=np.mgrid[0:s,0:s]; d=np.hypot(X-s*.45,Y-s*.55); a=np.array([206,170,118],np.float32)+18*np.sin(d*1.5)[...,None]+6*noise(s,s,3,seed)[...,None]; b=np.minimum.reduce([X,Y,s-1-X,s-1-Y]); return np.where(b[...,None]<2,np.array([48,32,20]),a).astype(np.float32)
def beam(can,p,q,th,seed=0,dark=1.):
    """lay a beam from p to q onto an RGBA canvas"""
    p,q=np.array(p,float),np.array(q,float); L=int(np.hypot(*(q-p))); t=wood(max(L,8),th,seed)*dark; u=(q-p)/max(L,1); n=np.array([-u[1],u[0]])*th/2; 
    if n[1]<0: n=-n
    M=cv2.getAffineTransform(np.float32([[0,0],[L,0],[0,th]]),np.float32([p-n,q-n,p+n])); h,w=can.shape[:2]; c=cv2.warpAffine(t,M,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); m=cv2.warpAffine(np.ones(t.shape[:2],np.float32),M,(w,h),flags=cv2.INTER_LINEAR)[...,None]; a=can[...,3:]/255; o=a+m*(1-a); can[...,:3]=c*m+can[...,:3]*(1-m); can[...,3:]=255*(m+a*(1-m)); return can
def crook(a,pad=120):
    """nothing in it stands straight: leans right, belly out, ridge sagging"""
    a=cv2.copyMakeBorder(a,60,0,pad,pad,cv2.BORDER_CONSTANT); h,w=a.shape[:2]; Y,X=np.mgrid[0:h,0:w].astype(np.float32); v=1-Y/h; u=(X-w/2)/(w/2); dx=70*v**1.5-26*np.sin(v*np.pi*1.05)*1.2+10*np.sin(v*9); dy=16*np.sin((u+.2)*np.pi)*v+20*(1-u*u)*v**2; al=a[...,3:]/255; pm=np.dstack([a[...,:3]*al,a[...,3]]); o=cv2.remap(pm,X-dx,Y-dy,cv2.INTER_CUBIC); o[...,:3]=np.where(o[...,3:]>1,o[...,:3]*255/np.maximum(o[...,3:],1),0); return np.clip(o,0,255)
if __name__=='__main__':
    H=src(K+'house.png'); m=H[...,3]/255; m*=1-poly(m.shape,[(812,100),(870,100),(870,262),(826,262),(812,215)],1); H=grade(H,(1.13,1.10,1.02),1.35,1.28,20); H[...,3]=m*255; full=H.copy()
    can=np.zeros_like(H); can[...,:3]=(60,40,26)     # what stands behind the missing roof: bare rafters
    ridge=lambda x:30+(x-450)*.082
    for i,x in enumerate((505,565,625,685)): can=beam(can,(x+6,ridge(x)+6),(x-70,318),11,30+i,.62)
    can=beam(can,(452,190),(792,204),12,20,.8)
    for i,x in enumerate((478,530,582,634,686)): can=beam(can,(x,ridge(x)),(x+118,346),15,i+1)
    can=beam(can,(430,ridge(430)),(742,ridge(742)),18,9); can=beam(can,(500,336),(775,342),20,11)
    r=np.random.RandomState(4); e=[(447,20)]; y=26; x=452                       # ragged tile edge, course by course
    while y<338: d=r.randint(9,17); e+=[(x,y),(x+r.uniform(-3,3),y+d)]; y+=d; x=452+(y-26)*.39+26*noise(1,60,9,8)[0,int((y-26)/6)]+r.uniform(-7,7)
    cutp=e+[(x,338),(742,338),(757,230),(776,190),(776,20)]; k=poly(m.shape,cutp,.8); under=can.copy(); a=H[...,3:]/255*(1-k[...,None]); u=under[...,3:]/255; o=a+u*(1-a); rgb=(H[...,:3]*a+under[...,:3]*u*(1-a))/np.maximum(o,1e-3); half=np.dstack([rgb,o*255])
    ed=cv2.GaussianBlur(k,(0,0),4)*(1-k)*(H[...,3]/255); half[...,:3]*=(1-.55*np.clip(ed*2,0,1))[...,None]
    for (p,q,t,s) in (((560,765),(575,250),15,41),((752,770),(742,262),15,42),((530,400),(800,392),17,43),((548,600),(770,588),13,44),((560,600),(748,404),10,45)): half=beam(half,p,q,t,s)
    save(P+'house_half.png',crook(half)); save(P+'house_done.png',crook(full))
    L=np.zeros((560,130,4),np.float32); L[...,:3]=(60,40,26)
    for i in range(10): L=beam(L,(20,30+i*55),(110,34+i*55),9,60+i,.9)
    L=beam(L,(30,0),(12,558),13,71); L=beam(L,(100,0),(118,558),13,72); save(P+'ladder.png',L)
    B=np.dstack([wood(1120,46,81,(1.14,1.08,.96)),np.full((46,1120),255,np.float32)]); B[:, -34:,:3]=cv2.resize(endgrain(46,3),(34,46)); B,_=addrim(B,5,7); save(K+'beam.png',B)
    T=np.zeros((130,460,4),np.float32); T[...,:3]=(40,26,16)
    for i,(x,y,w) in enumerate(((10,92,400),(26,92,395),(30,58,360),(60,58,350),(70,24,300))):
        T=beam(T,(x,y+16),(x+w,y+16+2*(i%2)),32,90+i); g=endgrain(32,i); X=x+w-6; T[y:y+32,X:X+32,:3]=g; T[y:y+32,X:X+32,3]=255
    save(P+'timber.png',T)
    look(sys.argv[1]+'/k7.jpg',P+'house_half.png',P+'house_done.png',P+'ladder.png',K+'beam.png',P+'timber.png',H=760)
