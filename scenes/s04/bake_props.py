from bakelib import *
# ---- broken columns and blocks, from Piranesi: gray albedo + cold version
def prop(n,out,x0=0,y0=0,x1=None,y1=None,jag=0,seed=1,lit=(-.5,.8)):
    im=cv2.imread(C+n+'.png',cv2.IMREAD_UNCHANGED).astype(np.float32)/255; im=im[y0:y1,x0:x1]; A=im[...,3].copy(); g=lum(im[...,2::-1]); g=np.clip((g-.12)/.70,0,1); h,w=A.shape; yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    if jag:
        nz=(noise(h,w,34,seed,3)[0]-.5)*jag*2+(noise(h,w,9,seed+5,1)[0]-.5)*jag*.5+jag*.9*(xx[0]/w); A*=ss(-2,2,yy-nz[None]-6); g=np.clip(g+.35*np.exp(-np.clip(yy-nz[None]-6,0,None)/7)*(yy>nz[None]),0,1)
    e=blur((A>.5).astype(np.float32),2.2); g=g*(.25+.75*ss(.55,.97,e)); s=ss(0,1,xx/w); L=(.25+.75*(1-s if lit[0]<0 else s))*(1-.45*yy/h); c=ramp(np.clip(g*L*lit[1],0,1),COLD); wr(P+out+'_c.png',c,A); wr(P+out+'_a.png',g,A)
prop('_col','col1',y0=430,jag=26,seed=3); prop('_col','col2',y0=760,jag=34,seed=8); prop('_col','cap',y1=190,seed=5); prop('_drum','drum'); prop('_block','block')
# ---- roots: swept tubes, engraved round, my own drawing
def root(pts,out,w,h,seed,pitch=8.):
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32); best=np.full((h,w),1e9,np.float32); S=best*0; V=S.copy(); Rr=S.copy()+1; Zb=np.full((h,w),-1e9,np.float32); o=S.copy()
    rng=np.random.RandomState(seed)
    for k,p in enumerate(pts):
        p=np.array(p,float); n=len(p); t=np.linspace(0,n-1,int(n*14)); q=np.stack([np.interp(t,range(n),p[:,i]) for i in range(3)],1)
        from scipy.ndimage import gaussian_filter1d as gf
        q=np.stack([gf(q[:,i],5,mode='nearest') for i in range(3)],1); m=len(q); jig=gf(rng.normal(0,1,(m,3)),3.5,axis=0)*np.array([9,3,0])*np.clip(q[:,2:3]/14,.3,2.2); q+=jig; q[:,2]*=1+.22*gf(rng.normal(0,1,m),2)*2; sacc=0
        for a,b in zip(q,q[1:]):
            l=math.hypot(*(b-a)[:2])+1e-6; r=max(a[2],b[2]); X0,X1,Y0,Y1=[int(v) for v in (max(0,min(a[0],b[0])-r-3),min(w,max(a[0],b[0])+r+3),max(0,min(a[1],b[1])-r-3),min(h,max(a[1],b[1])+r+3))]
            if X1<=X0 or Y1<=Y0: sacc+=l; continue
            sx,sy=xx[Y0:Y1,X0:X1],yy[Y0:Y1,X0:X1]; dx,dy=(b-a)[:2]; u=np.clip(((sx-a[0])*dx+(sy-a[1])*dy)/l**2,0,1); r=a[2]+(b[2]-a[2])*u; ex,ey=sx-a[0]-dx*u,sy-a[1]-dy*u; d=np.hypot(ex,ey)/r; z=np.sqrt(np.clip(1-d*d,0,1))*r+k*3; mm=(d<1.02)&(z>Zb[Y0:Y1,X0:X1])
            for T,v in ((S,sacc+u*l),(V,(ex*-dy+ey*dx)/l/r),(Rr,r),(best,d),(Zb,z)): T[Y0:Y1,X0:X1][mm]=(v if np.ndim(v) else np.full(d.shape,v))[mm]
            sacc+=l
    A=1-ss(.93,1.0,best); q=np.sqrt(np.clip(1-V*V,0,1)); bark=noise(h,w,26,seed+3,3); lit=np.clip(.18+.62*np.clip(-V*.75+q*.45,0,1)+(bark-.5)*.7,0,1)*(1-ss(.80,1.,best)*.7); wob=(noise(h,w,40,seed+9,3)-.5)*22
    ph=(S*.9+.8*Rr*q+wob)/pitch; ph2=(V*Rr+wob*.7)/(pitch*.95); dk=1-lit; ink=1-(1-lines(ph,np.clip(dk*.95,0,.9)))*(1-lines(ph2,np.clip((dk-.35)*1.2,0,.85))); g=lit*(1-.78*ink); wr(P+out+'_c.png',ramp(np.clip(g*.95,0,1),COLD),A); wr(P+out+'_a.png',g,A)
root([[(120,-20,46),(150,180,42),(90,420,34),(170,640,27),(140,860,20),(210,1040,12),(200,1180,5)],[(160,300,26),(260,470,20),(300,660,15),(390,820,10),(400,960,4)],[(90,420,22),(20,600,16),(40,780,10),(-20,900,5)],[(300,-20,24),(330,200,20),(280,380,16),(330,560,10),(320,700,4)],[(150,700,14),(80,850,9),(100,1000,4)],[(200,-20,14),(230,260,11),(200,500,7),(240,640,3)]],'root1',460,1200,3)
root([[(60,-20,30),(110,160,28),(260,300,25),(470,360,22),(700,330,20),(900,400,16),(1100,380,11),(1260,440,6)],[(260,290,16),(300,460,13),(270,620,9),(310,760,4)],[(520,-20,20),(560,150,18),(520,300,15),(570,480,11),(550,640,5)],[(760,-20,26),(740,170,23),(800,330,19),(780,520,14),(850,680,9),(840,800,4)],[(900,390,11),(930,540,8),(910,660,4)],[(1010,-20,14),(1040,200,12),(1010,380,9),(1050,520,4)],[(400,-20,9),(420,200,8),(390,340,5),(410,470,3)]],'root2',1280,820,11)
# ---- pebbles: bits of the same stone
src=cv2.imread(P+'block_a.png',cv2.IMREAD_UNCHANGED).astype(np.float32)/255
for i in range(4):
    r=np.random.RandomState(40+i); n=9; a=np.sort(r.uniform(0,2*np.pi,n)); rr=r.uniform(24,40,n)*np.where(np.abs(np.sin(a))>.6,.75,1); q=np.stack([48+np.cos(a)*rr,48+np.sin(a)*rr],1); m=polymask(96,96,q,.9); x,y=40+i*50,20+i*8; g=np.clip(src[y:y+96,x:x+96,0]*.8+.18,0,1); yy=np.mgrid[0:96,0:96][0]/96.; g*=1.15-.6*yy; e=blur((m>.5).astype(np.float32),2); g*=.4+.6*ss(.5,.95,e); wr(C+f'pebble{i}.png',g,m)
