"""THE STAVE, 15 s. Exact forms in a shader, no Blender. Always through the queue:
  python -m kit.gpuq run "s36 still"  -- python scenes/s36/stave.py OUT.png still 8.6,9.2 [scale .5] [columns]
  python -m kit.gpuq run "s36 frames" -- python scenes/s36/stave.py out/frames3d/s36_r1 frames 0-360 [step]      (existing pictures are kept)
Draft: 1280 x 720 with 2 x 2 samples (2560 x 1440 points), taken down straight to 1920 x 1080."""
import sys,os,cv2,numpy as np,time
sys.path[:0]=['scenes/s36','kit','.']
from etch import *; from notes_ import NOTES; from quality import cap; import moderngl
O='assets/plates/s36/'; DUR=15.
SEED=[4.4,8.1,2.9,6.6,3.1,5.3,7.7,1.2,9.4,2.6,4.9,8.8,6.1,3.7]; BALL=np.array((-20.,-46.,50.)); LG=norm((-.62,.55,-.34))
def sm(t,a,b): x=min(max((t-a)/(b-a),0),1); return x*x*x*(x*(6*x-15)+10)
def se(t,a,b): x=min(max((t-a)/(b-a),0),1); return .5*x*x*(3-2*x)+.5*x*x*x*(x*(6*x-15)+10)
def ss(t,a,b): x=min(max((t-a)/(b-a),0),1); return x*x*(3-2*x)
def mix(a,b,x): return a+(b-a)*x
def dirv(y,q): y,q=np.radians(y),np.radians(q); return np.array((np.sin(y)*np.cos(q),np.sin(q),np.cos(y)*np.cos(q)))
LOCK=7.3; S0,S1=9.0,12.6           # the slab locks; the swing to the side
D0,D1=10.75,12.5                   # the page spreads out of the pale disc
SHUT={2:(9.1,.7),3:(9.4,.8),4:(9.05,1.25),5:(9.85,1.0),6:(10.2,1.0),7:(10.55,.9)}   # the pictures go shut one after the other, as they are sung: (start, how long)
DRY0=11.95                         # the ink dries, from right to left; the clef last
F0,F1=13.9,14.7                    # everything written slides into the bar line
BAND=.10; VP=dirv(33.,16.)
def ride(t):
    """the slabs come from behind us, steady and slow, and stop"""
    x=min(max((t-2.7)/(LOCK-2.7),0),1); return -66*(1-(1.18*x-.18*x**5.6)) if x<1 else 0.
def state(t):
    hit=max(t-LOCK,0); shake=np.exp(-hit*7)*np.sin(hit*24)*(hit>0)*.75
    p=se(t,S0,S1+.1); yaw=mix(22.,49.,sm(t,2.2,LOCK+1.1)); yaw=mix(yaw,90.,se(t,S0,S1-.2)); pitch=mix(mix(15.,12.,sm(t,2,9)),0.,se(t,S0,S1-.3)); roll=mix(-10.,0.,se(t,S0,S1-.2)); tan=np.exp(mix(np.log(.80),np.log(.12),se(t,S0+.35,S1+.15)))
    f,r,u=basis((0,0,0),dirv(yaw,pitch),roll=roll); back=se(t,1.5,5.3); sx=mix(0.,.40,sm(t,1.8,5.8)); sy=mix(0.,-.30,sm(t,1.8,5.8)); sx=mix(sx,0.,se(t,S0,S1-.1)); sy=mix(sy,-.12,p)
    S=np.exp(mix(mix(np.log(2.4*540/192.),np.log(47.),back),np.log(215.),p)); D=S/tan; pos=BALL-(f+(sx*r+sy*u)*tan)*D+np.array((0,shake*.5,0))
    nt=np.zeros((14,4)); nt[:,0]=[n[0] for n in NOTES]; nt[:,1]=[n[1] for n in NOTES]; nt[:,3]=SEED; nt[4:6,0]+=ride(t)+shake; nt[:4,0]-=200*(1-sm(t,S0-.4,S0+.1)) if t<S0 else 0
    for i in range(14): a,b=SHUT.get(i,SHUT[7] if i>7 else SHUT[2]); nt[i,2]=ss(t,a,a+b)
    ex=sm(t,2.0,4.6); ball=BALL+np.array((0,.55*np.exp(-hit*2.6)*np.sin(hit*13)*(hit>0),0))
    q=float(VP@f); w=np.array((VP@r,VP@u))/max(q,.05)/tan; n=np.hypot(*w); w=w*min(1,2.6/n)
    rf=mix(-.45,4.95+BAND,se(t,D0,D1)*.5+.5*min(max((t-D0)/(D1-D0),0),1)); h=hit; sld=720*min(max((t-F0)/(F1-F0),0),1)**1.9
    # the lock wakes the slabs: a light starts beside the small world, runs over the great slab and away along the beams, and the holes open where it passes
    op=[min(max((75*h-4)/47,0),1) if i==4 else 1. if i<4 and h>1 else min(max((h-np.log(1+max(nt[i,0]-61,0)/30)/4.2)/.42,0),1) for i in range(14)]
    ball=ball+np.array((0,0,sld)); p10=mix(2.4,9.2,p); dots=[(-20,(nt[i,1]*.5-1.5)*60-16,nt[i,0]+42) for i in (2,6)]
    rot=mix(62.,10.,1-(1-min(max((t-.4)/4.6,0),1))**2.2)-1.8*max(t-3.,0)
    return dict(pos=pos,f=f,r=r,u=u,tan=tan),D,dict(NT=nt,NN=14,BALL=ball,BR=mix(2.4*mix(.955,1.,ss(t,.5,2.0)),10.,p),BARZ=300.,ROT=float(np.radians(rot)),PL=1-ss(t,1.7,2.7),TURN=.22*ss(t,0.,3.2),L=LG,DUV=w,RF=float(rf),BAND=BAND,VP=VP,SR=mix(.20,.26,ex),TMX=float(D+9000.),EX=ex,ED=sm(t,2.7,5.0),ZF=float(np.exp(mix(np.log(6000.),np.log(5.),se(t,.6,1.9)))-60.),
        FRO=float(mix(2.,-2.,min(max((t-.35)/1.65,0),1))),EBR=float(np.exp(mix(np.log(1.),np.log(9000.),min(max((t-1.9)/2.3,0),1)))),EBL=ss(t,2.2,2.9),SLD=float(sld),DRY=float(t-DRY0) if t>DRY0 else -2.,VG=float(mix(-.1,1.35,ss(t,12.25,13.1))*(1-ss(t,F0-.05,F0+.55))-.1*ss(t,F0,F0+.55)),DOT=dots,DR=float(p10),
        OP=op,OPF=ss(h,.5,1.2),PUZ=38.,PUL=float(75*h),PUR=float(30*(np.exp(4.2*min(h,2.))-1)),PUA=float((hit>0)*min(1,h/.08)*(1-ss(h,.95,1.45))))
def load(E):
    c=cv2.imread('out/handover/s15_last.png')[540-198:540+198,960-198:960+198]; m=(cv2.GaussianBlur(c,(0,0),1).max(2)>17).astype('u1'); n,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+st[1:,4].argmax()).astype('u1'); K,_h=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(m,K,-1,1,-1); E.tex('ball',cv2.resize(np.dstack([c,(cv2.GaussianBlur(m.astype('f4'),(0,0),.7)*255).astype('u1')]),(1024,1024),interpolation=cv2.INTER_CUBIC),1); E.tex('world',O+'world.png',2)
    E.tex('holes',cv2.imread(O+'holes.png',0),3); E.tex('page',O+'page_plate.png',4); E.tex('bare',O+'bar_plate.png',5); E.tex('vine',O+'vine_plate.png',7); a=np.load(O+'sky.npy')[::-1]
    t=E.g.texture(a.shape[1::-1],2,np.ascontiguousarray(a).tobytes(),dtype='f2'); t.build_mipmaps(); t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR); t.anisotropy=8; t.use(6); E.p['skt']=6; E.tx['skt']=t
    for n in ('page','bare','vine','skt','ball','world'): E.tx[n].repeat_x=E.tx[n].repeat_y=False
def shot(E,t,W):
    cam,D,u=state(t); a=E.frame(cam,ink=dict(INKW=1.5*W/1920+.35,RF=u['RF'],BAND=BAND,DUV=u['DUV'],FARD=max(90.,D*1.2),TMAXI=float(D+9000),INK=tuple(np.array((.008,.006,.018))*(1-u['EBL'])+np.array((.03,.015,.05))*u['EBL']),FDI=ss(t,F1-.12,F1),EI=1-sm(t,2.1,3.9),BX=1-ss(t,1.7,2.2)),**u); g=.05*min(1,.35+u['EX']); return finish(a,grain=g)
def engine(k=1.):
    w,h,_=cap(1920,1080,64); W=round(1920*k/2)*2; H=round(1080*k/2)*2; E=Etch('stave',W,H,2*w/1920); load(E); return E,W      # the same number of points as w x h with 2 x 2 samples
if __name__=='__main__':
    out,mode_,ts=sys.argv[1:4]; t0=time.time()
    if mode_=='frames':
        a,b=map(int,ts.split('-')); st=int(sys.argv[4]) if len(sys.argv)>4 else 1; os.makedirs(out,exist_ok=True); L=[i for i in range(a,b,st) if not os.path.exists(f'{out}/{i:04d}.png')]
        if L:
            E,W=engine()
            for i in L: save(f'{out}/_t.png',shot(E,i/24,W)); os.replace(f'{out}/_t.png',f'{out}/{i:04d}.png')
        print('frames',len(L),'per frame',round((time.time()-t0)/max(len(L),1),2)); sys.exit()
    E,W=engine(float(sys.argv[4]) if len(sys.argv)>4 else 1.); ims=[shot(E,float(x),W) for x in ts.split(',')]; print('per frame',round((time.time()-t0)/len(ims),2))
    if len(ims)==1: save(out,ims[0])
    else: n=min(int(sys.argv[5]) if len(sys.argv)>5 else 3,len(ims)); ims+=[ims[0]*0]*((-len(ims))%n); save(out,np.vstack([np.hstack(ims[i:i+n]) for i in range(0,len(ims),n)]))
