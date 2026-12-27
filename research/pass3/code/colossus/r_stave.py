"""still:  go.sh stave OUT W H SS t0,t1,..       movie: go.sh stave OUT.mp4 960 540 2 movie"""
import sys,os,cv2,numpy as np,time,subprocess
sys.path[:0]=['out/check/colossus','.']
from etch import *
def two(g,s): b=cv2.GaussianBlur(g,(0,0),s); return np.dstack([g*0,b,g])
def ballpic():
    a=cv2.imread('out/handover/s15_last.png')[540-198:540+198,960-196:960+196]; return cv2.resize(a,(1024,1024),interpolation=cv2.INTER_CUBIC)
def carina():
    g=cv2.imread('research/raw/colossus3/carina.jpg'); g=cv2.medianBlur(g,7).max(2); return two(cv2.resize(g,(2048,1184)),14)
def nebula():
    g=cv2.imread('research/raw/colossus3/milkyway_core.jpg',0); return two(cv2.medianBlur(cv2.resize(g,(4096,2954),interpolation=cv2.INTER_AREA),9),10)
NOTES=[(-420,4),(-330,3),(-215,4),(-122,3),(8,2),(132,3),(222,4),(430,5),(520,4),(600,3),(690,1),(800,2),(980,4),(1240,5)]
SEED=[4.4,8.1,2.9,6.6,3.1,5.3,7.7,1.2,9.4,2.6,4.9,8.8,6.1,3.7]
MV=4; BALL=np.array((-20.,-46.,50.)); LG=norm((-.62,.55,-.34))
def sm(t,a,b): x=min(max((t-a)/(b-a),0),1); return x*x*x*(x*(6*x-15)+10)
def se(t,a,b): x=min(max((t-a)/(b-a),0),1); return .5*x*x*(3-2*x)+.5*x*x*x*(x*(6*x-15)+10)
def mix(a,b,x): return a+(b-a)*x
P0=np.array((-37.,-50.,-6.))
def start(): y,q=np.radians(9.),np.radians(16.); return basis((0,0,0),(np.sin(y)*np.cos(q),np.sin(q),np.cos(y)*np.cos(q)),roll=-10.)
def state(t):
    """t: seconds of the test. 0 to 1.9 the slab passes, 1.9 it locks, 2.3 to 5 the depth goes out of the picture"""
    x=min(t/1.85,1); z=mix(-52,8,x*(1+.35*x*(1-x))); hit=max(t-1.85,0); shake=np.exp(-hit*7)*np.sin(hit*70)*(hit>0)*.9
    p=se(t,2.25,5.3); yaw=mix(9.,90.,se(t,2.25,5.0)); pitch=mix(16.,0.,se(t,2.25,4.8)); roll=mix(-10.,0.,se(t,2.25,5.0)); tan=np.exp(mix(np.log(.80),np.log(.12),se(t,2.6,5.4)))
    y,q=np.radians(yaw),np.radians(pitch); f=np.array((np.sin(y)*np.cos(q),np.sin(q),np.cos(y)*np.cos(q)));
    f,r,u=basis((0,0,0),f,roll=roll); v=BALL-P0; 
    fr,rr,ur=start(); v=BALL-P0; d0=v@fr; sx=mix(v@rr/d0/.8,0.,se(t,2.25,5.1)); sy=mix(v@ur/d0/.8,-.12,p); S=np.exp(mix(np.log(d0*.8),np.log(215.),p)); D=S/tan; aim=f+(sx*r+sy*u)*tan; pos=BALL-aim*D+np.array((0,shake*.5,0)); pos=pos+np.array((0,0,1.2*min(t,2.2)))*(1-p)
    nt=np.zeros((14,4)); nt[:,0]=[n[0] for n in NOTES]; nt[:,1]=[n[1] for n in NOTES]; nt[:,3]=SEED; nt[MV,0]=z+shake
    return dict(pos=pos,f=f,r=r,u=u,tan=tan),D,dict(NT=nt,NN=14,BALL=BALL,BR=mix(2.4,7.,p),BARZ=300.,BROT=.4+.25*t,L=LG,PG=se(t,4.0,5.35),VP=norm((-.10,.16,1)),SR=.2,TMX=float(D+9000.))
if __name__=='__main__':
    out,W,H,SS=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); E=Etch('stave',W,H,SS); E.tex('ball',ballpic(),1); E.tex('neb',nebula(),2); E.tex('car',carina(),4); E.tex('vel','assets/cut/page/vellum.png',3)
    ts=[i/24 for i in range(144)] if sys.argv[5]=='movie' else [float(x) for x in sys.argv[5].split(',')]; ff=None
    if sys.argv[5]=='movie': ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    t0=time.time(); ims=[]
    for t in ts:
        cam,D,u=state(t); a=finish(E.frame(cam,ink=dict(INKW=1.5*W/1920+.35,SOFT=u['PG'],FARD=max(90.,D*1.2),TMAXI=float(D+9000),INK=(.03,.015,.05)),**u))
        if ff: ff.stdin.write((a*255+.5).astype('u1').tobytes())
        else: ims.append(a)
    print('per frame',round((time.time()-t0)/len(ts),2))
    if ff: ff.stdin.close(); ff.wait()
    elif len(ims)==1: save(out,ims[0])
    else:
        n=int(np.ceil(len(ims)**.5)); n=min(n,3); ims+=[ims[0]*0]*((-len(ims))%n); save(out,np.vstack([np.hstack(ims[i:i+n]) for i in range(0,len(ims),n)]))
