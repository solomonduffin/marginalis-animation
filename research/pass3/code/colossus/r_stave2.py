"""THE STAVE, 14 s.  still: go.sh stave2 OUT W H SS t0,t1,..   part of the film: go.sh stave2 DIR W H SS frames:a-b  (jpg/png frames, existing ones are kept)"""
import sys,os,cv2,numpy as np,time
sys.path[:0]=['out/check/colossus','.']
from etch import *; from r_notes import NOTES; import moderngl
SEED=[4.4,8.1,2.9,6.6,3.1,5.3,7.7,1.2,9.4,2.6,4.9,8.8,6.1,3.7]; BALL=np.array((-20.,-46.,50.)); LG=norm((-.62,.55,-.34)); W0='out/check/colossus/w/'
def sm(t,a,b): x=min(max((t-a)/(b-a),0),1); return x*x*x*(x*(6*x-15)+10)
def se(t,a,b): x=min(max((t-a)/(b-a),0),1); return .5*x*x*(3-2*x)+.5*x*x*x*(x*(6*x-15)+10)
def ss(t,a,b): x=min(max((t-a)/(b-a),0),1); return x*x*(3-2*x)
def mix(a,b,x): return a+(b-a)*x
def dirv(y,q): y,q=np.radians(y),np.radians(q); return np.array((np.sin(y)*np.cos(q),np.sin(q),np.cos(y)*np.cos(q)))
LOCK=8.7; S0,S1=9.5,12.45
def ride(t):
    """the two slabs come from behind us, steady and slow, and stop"""
    x=min(max((t-3.0)/(LOCK-3.0),0),1); return -66*(1-(1.18*x-.18*x**5.6)) if x<1 else 0.
def state(t):
    hit=max(t-LOCK,0); shake=np.exp(-hit*7)*np.sin(hit*24)*(hit>0)*.75
    p=se(t,S0,S1+.1); yaw=mix(22.,49.,sm(t,2.2,9.8)); yaw=mix(yaw,90.,se(t,S0,S1-.2)); pitch=mix(mix(15.,12.,sm(t,2,9)),0.,se(t,S0,S1-.3)); roll=mix(-10.,0.,se(t,S0,S1-.2)); tan=np.exp(mix(np.log(.80),np.log(.12),se(t,S0+.3,S1+.15)))
    f,r,u=basis((0,0,0),dirv(yaw,pitch),roll=roll); back=se(t,.9,5.4); sx=mix(0.,.40,sm(t,1.6,6.)); sy=mix(0.,-.30,sm(t,1.6,6.)); sx=mix(sx,0.,se(t,S0,S1-.1)); sy=mix(sy,-.12,p)
    S=np.exp(mix(mix(np.log(2.4*540/192.),np.log(47.),back),np.log(215.),p)); D=S/tan; pos=BALL-(f+(sx*r+sy*u)*tan)*D+np.array((0,shake*.5,0))
    nt=np.zeros((14,4)); nt[:,0]=[n[0] for n in NOTES]; nt[:,1]=[n[1] for n in NOTES]; nt[:,3]=SEED; nt[4:6,0]+=ride(t)+shake; nt[:4,0]-=200*(1-sm(t,S0-.4,S0+.1)) if t<S0 else 0
    ex=sm(t,2.0,4.6); PG=ss(t,S0+1.0,S1+.45)
    return dict(pos=pos,f=f,r=r,u=u,tan=tan),D,dict(NT=nt,NN=14,BALL=BALL,BR=mix(2.4*mix(.90,1.,sm(t,1.3,3.1)),10.,p),BARZ=300.,BROT=.10*np.sin(t*.8),L=LG,PG=PG,VP=dirv(33.,16.),SR=mix(.20,.26,ex),TMX=float(D+9000.),EX=ex,EB=sm(t,1.7,3.9),ED=sm(t,2.7,5.2),ZF=float(np.exp(mix(np.log(6000.),np.log(5.),se(t,.5,1.9)))-60.),BMIX=sm(t,1.3,3.1),FD=sm(t,13.2,13.95))
def load(E):
    c=cv2.imread('out/handover/s15_last.png')[540-198:540+198,960-198:960+198]; m=(cv2.GaussianBlur(c,(0,0),1).max(2)>17).astype('u1'); n,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+st[1:,4].argmax()).astype('u1'); K,_h=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(m,K,-1,1,-1); E.tex('ball',cv2.resize(np.dstack([c,(cv2.GaussianBlur(m.astype('f4'),(0,0),.7)*255).astype('u1')]),(1024,1024),interpolation=cv2.INTER_CUBIC),1); E.tex('world',W0+'world.png',2)
    h=cv2.imread(W0+'holes.png',0); E.tex('holes',h,3); E.tex('page',W0+'page_plate.png',4); E.tex('bare',W0+'bar_plate.png',5); a=np.load(W0+'sky.npy')[::-1]
    t=E.g.texture(a.shape[1::-1],2,np.ascontiguousarray(a).tobytes(),dtype='f2'); t.build_mipmaps(); t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR); t.anisotropy=8; t.use(6); E.p['skt']=6; E.tx['skt']=t
    for n in ('page','bare','skt','ball','world'): E.tx[n].repeat_x=E.tx[n].repeat_y=False
def shot(E,t,W):
    cam,D,u=state(t); a=E.frame(cam,ink=dict(INKW=1.5*W/1920+.35,SOFT=u['PG'],FARD=max(90.,D*1.2),TMAXI=float(D+9000),INK=tuple(np.array((.008,.006,.018))*(1-u['EB'])+np.array((.03,.015,.05))*u['EB']),FDI=u['FD'],EI=1-u['EB'],BX=1-u['BMIX']),**u); g=.05*min(1,.35+u['EX']); return finish(a,grain=g)
if __name__=='__main__':
    out,W,H,SS=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); m=sys.argv[5]; t0=time.time()
    if m.startswith('frames:'):
        a,b=map(int,m[7:].split('-')); os.makedirs(out,exist_ok=True); L=[i for i in range(a,b) if not os.path.exists(f'{out}/{i:04d}.png')]
        if L:
            E=Etch('stave2',W,H,SS); load(E)
            for i in L: save(f'{out}/_t.png',shot(E,i/24,W)); os.replace(f'{out}/_t.png',f'{out}/{i:04d}.png')
        print('frames',len(L),'per frame',round((time.time()-t0)/max(len(L),1),2)); sys.exit()
    E=Etch('stave2',W,H,SS); load(E); ims=[shot(E,float(x),W) for x in m.split(',')]; print('per frame',round((time.time()-t0)/len(ims),2))
    if len(ims)==1: save(out,ims[0])
    else: n=min(int(sys.argv[6]) if len(sys.argv)>6 else 3,len(ims)); ims+=[ims[0]*0]*((-len(ims))%n); save(out,np.vstack([np.hstack(ims[i:i+n]) for i in range(0,len(ims),n)]))
