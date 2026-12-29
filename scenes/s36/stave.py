"""THE STAVE, 12.1 s. Exact forms in a shader, no Blender. Always through the queue:
  python -m kit.gpuq run "s36 still"  -- python scenes/s36/stave.py OUT.png still 7.6,9.2 [scale .5] [columns]
  python -m kit.gpuq run "s36 frames" -- python scenes/s36/stave.py out/frames3d/s36_r4 frames 0-291 [step]      (existing pictures are kept)
Draft: 1280 x 720 with 2 x 2 samples (2560 x 1440 points), taken down straight to 1920 x 1080."""
import sys,os,cv2,numpy as np,time
sys.path[:0]=['scenes/s36','kit','.']
from etch import *; from notes_ import NOTES; from quality import cap; import moderngl
O='assets/plates/s36/'; DUR=12.125
SEED=[4.4,8.1,2.9,6.6,3.1,5.3,7.7,1.2,9.4,2.6,4.9,8.8,6.1,3.7]; BALL=np.array((-20.,-46.,50.)); LG=norm((-.62,.55,-.34))
def sm(t,a,b): x=min(max((t-a)/(b-a),0),1); return x*x*x*(x*(6*x-15)+10)
def se(t,a,b): x=min(max((t-a)/(b-a),0),1); return .5*x*x*(3-2*x)+.5*x*x*x*(x*(6*x-15)+10)
def ss(t,a,b): x=min(max((t-a)/(b-a),0),1); return x*x*(3-2*x)
def mix(a,b,x): return a+(b-a)*x
def dirv(y,q): y,q=np.radians(y),np.radians(q); return np.array((np.sin(y)*np.cos(q),np.sin(q),np.cos(y)*np.cos(q)))
LOCK=4.0; S0,S1=5.15,9.2           # the slab locks; the swing to the side
SHUT={2:7.78,3:7.87,4:8.0,5:8.16,6:8.31,7:8.42}; SHL=.38   # the pictures go shut one after the other, as they are sung
R0,R1=8.55,9.9                  # the night is rolled up like a scroll, from right to left
F0,F1=10.35,11.35                  # the ink runs into the bar line
W0,W1,W2=11.18,11.4,11.75          # the small world, alone: draws back a little, rolls, goes in
VP=dirv(33.,16.)
# the machine answers: the slabs turn their faces to us, far to near, a light goes on in each; it looks at the small world, then at us (GZ); the slabs keep facing us while the view swings, until they lie along the beams again
TURNS={11:5.02,10:5.08,9:5.16,8:5.25,7:5.36,6:5.50,5:5.66,4:5.88}; TL=.42; TE0,TE1=7.0,8.0; GLOW=1.35; BL=7.0; GZ0,GZ1=6.50,6.68
def answer(t,nt,pos):
    o=np.zeros((14,4)); o[:,0]=1
    for i in range(14):
        t0=TURNS.get(i,5.0 if i>11 else 5.6); x=(t-t0)/TL
        if x<=0: continue
        k=x*x*(3-2*x) if x<1 else 1+.05*np.exp(-(t-t0-TL)*9)*np.sin((t-t0-TL)*26)
        d=pos-np.array((-12,(nt[i,1]*.5-1.5)*60,nt[i,0])); a=np.clip(np.degrees(np.arctan2(-d[2],-d[0])),-78,78); a=np.radians(a*k*(1-ss(t,TE0,TE1))); s=abs(np.sin(a))
        o[i]=(np.cos(a),np.sin(a),0 if i in ODD else 30*s+12*(1-np.cos(a)),ss(t,t0+TL-.12,t0+TL+.10))
    return o
ODD=[i for i,n in enumerate(NOTES) if n[1]%2]
def ride(t):
    """the great slab comes from behind us and stops at the lock"""
    x=min(max((t-RI)/(LOCK-RI),0),1); return -66*(1-(1.18*x-.18*x**5.6)) if x<1 else 0.
RI=2.6; G0,G1=2.6,3.4; GA=94.   # the great slab sets out (still behind us); the gate (slab 5) swings shut, from GA degrees
CL=7.05/6.1; T0_,T1_=2.4,4.3      # the older clock: from T0_ to T1_ it runs faster and makes up the 2.1 s that were cut
def clk(t):
    if t<=T0_: return .25+t*CL
    if t>=T1_: return .25+(t+2.1)*CL
    w=T1_-T0_; x=(t-T0_)/w; return .25+CL*(t+2.1*x*x*(3-2*x))
def state(t):
    a=.25+t*CL; A=clk(t)      # a: everything of the first 4 s; A: what must have arrived at the lock (see clk)
    hit=max(t-LOCK,0); h=hit; shake=np.exp(-hit*7)*np.sin(hit*24)*(hit>0)*.75
    p=se(t,S0,S1+.1); yaw=mix(22.,49.,sm(A,2.2,7.9)); yaw=mix(yaw,90.,se(t,S0,S1-.2)); pitch=mix(mix(15.,12.,sm(A,2,9)),0.,se(t,S0,S1-.3)); roll=mix(-10.,0.,se(t,S0,S1-.2)); tan=np.exp(mix(np.log(.80),np.log(.12),se(t,S0+.35,S1+.15)))
    f,r,u=basis((0,0,0),dirv(yaw,pitch),roll=roll); back=se(a,1.5,5.1); sx=mix(0.,.40,sm(A,1.8,5.8)); sy=mix(0.,-.30,sm(A,1.8,5.8)); sx=mix(sx,0.,se(t,S0,S1-.1)); sy=mix(sy,-.12,p)
    S=np.exp(mix(mix(np.log(2.4*540/192.),np.log(47.),back),np.log(215.),p)); D=S/tan; pos=BALL-(f+(sx*r+sy*u)*tan)*D+np.array((0,shake*.5,0))
    nt=np.zeros((14,4)); nt[:,0]=[n[0] for n in NOTES]; nt[:,1]=[n[1] for n in NOTES]; nt[:,3]=SEED; nt[4:6,0]+=ride(t)+shake; nt[:4,0]-=200*(1-sm(t,S0-.4,S0+.1)) if t<S0 else 0
    for i in range(14): b=SHUT.get(i,SHUT[7] if i>7 else SHUT[2]); nt[i,2]=ss(t,b,b+SHL)
    ex=sm(a,2.0,4.6); ball=BALL+np.array((0,.55*np.exp(-hit*2.6)*np.sin(hit*13)*(hit>0),0))
    # the lock makes the small world ring like a bell: it flares, and a ring of light leaves it. Where the ring passes, the holes open
    x=max(h-.12,0); wav=min(1.5+90*x**1.3*np.exp(max(x-.9,0)*2.5),2e4) if x>0 else -50.
    q=min(max((t-R0)/(R1-R0),0),1); rr=.085+.035*q; rf=(mix(2.02,-2.55,.45*q+.55*ss(q,0,1)) if q<1 else -9.) if q>0 else 9.
    x=min(max((t-F0)/(F1-F0),0),1); sld=700*x**1.9
    dz=-7*ss(t,W0,W1)*(t<W1)+(t>=W1)*(-7+270*min(max(t-W1,0)/(W2-W1),1)**1.8); ball=ball+np.array((0,0,dz)); x=max(t-W2+.02,0); plk=5.5*np.exp(-x*9)*np.sin(x*48)*(1-ss(t,W2+.18,W2+.32))
    x=min(max((t-G0)/(G1-G0),0),1); g=np.radians(GA*(1-(x*x*(3-2*x)*.6+.4*x**3))+(2.2*np.exp(-(t-G1)*9)*np.sin((t-G1)*26) if t>G1 else 0)); gate=(np.cos(g),np.sin(g)) if t<G1+.5 else (1.,0.)
    p10=mix(2.4,9.2,p); dots=[(-20,(nt[i,1]*.5-1.5)*60-16,nt[i,0]+42) for i in (2,6)]
    rot=mix(62.,10.,1-(1-min(max((a-.4)/4.6,0),1))**2.2)-1.8*max(A-3.,0)
    return dict(pos=pos,f=f,r=r,u=u,tan=tan),D,dict(TR=answer(t,nt,pos),GZ=float(ss(t,GZ0,GZ1)),LID=float(ss(t,BL,BL+.09)*(1-ss(t,BL+.13,BL+.25))),NT=nt,NN=14,BALL=ball,BR=mix(2.4*mix(.955,1.,ss(a,.5,2.0)),11.3,p),BARZ=300.,ROT=float(np.radians(rot)),PL=1-ss(a,1.7,2.7),TURN=.22*ss(a,.25,3.2),L=LG,RF=float(rf),RR=float(rr),VP=VP,SR=mix(.20,.26,ex),TMX=float(D+9000.),EX=ex,ED=sm(a,2.7,5.0),ZF=float(np.exp(mix(np.log(6000.),np.log(5.),se(a,.6,1.9)))-60.),
        FRO=float(mix(2.,-2.,min(max((a-.35)/1.65,0),1))),EBR=float(np.exp(mix(np.log(1.),np.log(9000.),min(max((a-1.9)/2.3,0),1)))),EBL=ss(a,2.2,2.9),SLD=float(sld),SPIN=float(-dz/11.3*.3),PLK=float(plk),SGL=float(ss(A,4.3,5.6)*(1-.5*ss(h,.1,.9))*(1-ss(t,S0,S0+1.2))),DOT=dots,GATE=gate,DR=float(p10),
        WAV=float(wav),PUA=float(ss(h,.10,.2)*(1-ss(h,1.25,1.7))),FL=float(ss(h,0,.12)*(1-ss(h,.25,1.0))+.45*ss(t,5.95,6.4)*(1-ss(t,6.8,7.4))),OPF=ss(h,1.2,1.7))
def load(E):
    c=cv2.imread('out/handover/s15_last.png')[540-198:540+198,960-198:960+198]; m=(cv2.GaussianBlur(c,(0,0),1).max(2)>17).astype('u1'); n,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+st[1:,4].argmax()).astype('u1'); K,_h=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(m,K,-1,1,-1); E.tex('ball',cv2.resize(np.dstack([c,(cv2.GaussianBlur(m.astype('f4'),(0,0),.7)*255).astype('u1')]),(1024,1024),interpolation=cv2.INTER_CUBIC),1); E.tex('world',O+'world.png',2)
    E.tex('holes',cv2.imread(O+'holes.png',0),3); E.tex('page',O+'page_plate.png',4); E.tex('bare',O+'bar_plate.png',5); a=np.load(O+'sky.npy')[::-1]
    t=E.g.texture(a.shape[1::-1],2,np.ascontiguousarray(a).tobytes(),dtype='f2'); t.build_mipmaps(); t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR); t.anisotropy=8; t.use(6); E.p['skt']=6; E.tx['skt']=t
    for n in ('page','bare','skt','ball','world'): E.tx[n].repeat_x=E.tx[n].repeat_y=False
def shot(E,t,W):
    cam,D,u=state(t); a_=.25+t*CL; a=E.frame(cam,glow=GLOW*(5.3<t<8.8),ink=dict(INKW=1.5*W/1920+.35,RF=u['RF'],RR=u['RR'],FARD=max(90.,D*1.2),TMAXI=float(D+9000),INK=tuple(np.array((.008,.006,.018))*(1-u['EBL'])+np.array((.03,.015,.05))*u['EBL']),FDI=0.,EI=1-sm(a_,2.1,3.9),BX=1-ss(a_,1.7,2.2)),**u); g=.05*min(1,.35+u['EX']); return finish(a,grain=g)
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
