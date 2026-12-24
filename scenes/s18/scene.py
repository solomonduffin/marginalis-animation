"""s18 THE MENDING. 28 s. Out, sewn, awkward; then the thread runs on and becomes the whole border, and everybody gets a place in it. See NOTES.md
 Two coordinate systems share one camera: PAGE units (kit/page.py, frame centre = 0,0) and s17's own units (hole centre = 0,0): page = H + F*w."""
import sys,os,math,importlib.util
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from kit import *
from kit.motion import clamp,smooth
import numpy as np
import layout as LY, pagecast as PC, val18 as VA
from kit.page import thread,leaves,names,frame,PAGE_DY,A as PA
from kit.outsider import outsider
from skin import SKIN,Closing
HX,HY,F=LY.HX,LY.HY,LY.F; DUR=28.
s17=PC._load('s17_scene','scenes/s17/scene.py'); MG=PC._load('s19_margin','scenes/s19/margin.py')
class NS(VA.NS): pass
# ================================================================ time table
POP=.62; LACE=3.0; HEAVE=(5.875,6.25,6.625); SNAP=6.75; DOWN=7.0; AWK=7.75; WOB=9.25; RUN=10.75; END=20.6; PAINT=21.1; FLESH=23.75; SNIFF=24.375; OUT=25.05; REST=26.9
def grow(t):
    """how far round the page the vine has come"""
    p=step(t); return keys(p,[(WOB,.012),(9.75,.0155,lambda u:u),(10.1,.022),(10.5,.030),(RUN,.034),(12.0,.115,lambda u:u*u),(19.6,.93,lambda u:u),(END,1.0,ease_out)])
_K=np.arange(int(WOB*8),int(END*8)+9)/8.; _G=np.array([grow(float(q)) for q in _K])
def when(k): return float(np.interp(k,_G,_K))
# ================================================================ camera, in page units: x, y, zoom (page scale; .4655 = the whole page)
W0=(HX-292*F,HY+16*F,1/F); SWAP=16.75            # from here on the foot of the page is scene 19's (Fool, Marotte, snail, pinhole on their branch); nobody is looking there just then
def _ride(V):
    ts=np.arange(10.,END+1.2,1/24.); q=np.array([V.tip(min(1.,float(np.interp(a,_K,_G))+.004)) for a in ts]); z=.80; q[:,0]=np.clip(q[:,0]*.75,-520,520); q[:,1]=np.clip(q[:,1]*1.06,-590,630); n=25; k=np.hanning(2*n+1); k/=k.sum(); r=np.stack([np.convolve(np.pad(q[:,i],n,'edge'),k,'valid') for i in(0,1)],1); return ts,r
def camera(S,t):
    e=smoother; lin=lambda u:u
    if t<RUN: c=keys(t,[(0,W0),(.55,W0),(2.5,(HX-90,HY-70,.84),e),(3.6,(HX-120,HY-14,1.16),e),(5.7,(HX-122,HY-8,1.25),lin),(6.6,(HX-116,HY-6,1.32),lin),(7.0,(HX-100,HY-24,1.10),ease_out),(8.0,(HX-90,HY-150,.76),e),(9.2,(HX-90,HY-150,.75),lin),(9.95,(HX-190,HY+62,1.54),e),(RUN,(HX-200,HY+62,1.58),lin)])
    else:
        ts,r=S.ride; a=np.array([np.interp(t,ts,r[:,0]),np.interp(t,ts,r[:,1])]); u=smoother(prog(t,RUN,12.3)); c0=np.array([HX-200,HY+62]); z=lerp(math.log(1.58),math.log(.92),u); a=c0*(1-u)+a*u; c=(a[0],a[1],math.exp(z))
        if t>END-.6:
            u=smoother(prog(t,END-.6,PAINT+.5)); q=keys(t,[(PAINT,(0,-6,.93)),(23.1,(-40,20,1.0),smooth),(24.2,(-150,96,1.36),e),(OUT,(-150,96,1.40),lin),(REST,(0,PAGE_DY,.4655),e),(DUR,(0,PAGE_DY,.4655))]); c=(lerp(c[0],q[0],u),lerp(c[1],q[1],u),math.exp(lerp(math.log(c[2]),math.log(q[2]),u)))
    return c
def pagecam(S,c): S.camera(c[0],c[1],0,c[2])
def wcam(S,c): S.camera((c[0]-HX)/F,(c[1]-HY)/F,0,c[2]*F)          # the same view, for things in s17's units
def w2p(x,y): return HX+F*x,HY+F*y
def lightof(t):
    m=s17.mood(29.+min(t,.4)); n=1-.5*smoother(prog(t,2.5,8.))-.5*smoother(prog(t,9.4,13.2)); g=smoother(prog(t,.5,3.)); m['night']=n; m['dark']=tuple(lerp(a,b,g*.55) for a,b in zip(m['dark'],(.74,.66,.56))); m['pool']=(lerp(m['pool'][0],0,g),m['pool'][1],lerp(m['pool'][2],1250,g),lerp(m['pool'][3],1000,g)); return m
# ================================================================ sewing
PL=[(-111,-231),(-139,-179),(-180,-126),(-177,-87),(-173,-35),(-123,108),(-100,155),(-82,195),(-38,247)]; PR=[(73,-243),(146,-155),(158,-115),(169,-67),(162,-11),(150,77),(139,124),(139,162),(100,221)]
PL.insert(5,(-168,40)); PR.insert(5,(160,34))
PRK=[q for a,b in zip(PL,PR) for q in(a,b)]; NL=len(PRK)-1; TAIL=(-9,221+0)
_t=LACE; HIT=[]
for i in range(len(PRK)): HIT.append(_t); _t+=.25 if i<4 else .125
LACED=HIT[-1]
def closing(t):
    """0 open .. 1 shut: three heaves, the third one does it"""
    p=step(t); a=lambda t0,A:keys(p,[(t0,0.),(t0+.125,A*1.25),(t0+.25,A)])
    if p<HEAVE[0]: return .05*ramp(p,LACED-.5,HEAVE[0])
    if p<HEAVE[1]: return .05+keys(p,[(HEAVE[0],0.),(HEAVE[0]+.125,.17),(HEAVE[0]+.25,.10)])
    if p<SNAP: return .15+keys(p,[(HEAVE[1],0.),(HEAVE[1]+.125,.38),(HEAVE[1]+.25,.30),(HEAVE[2],.27)])
    return pick(p,[(SNAP,.86),(SNAP+.125,1.035),(SNAP+.25,.97),(SNAP+.375,1.0)])*.985
DAISY=4.125
def daisy(S,p,u,top):
    """the daisy the poet smelled in scene 8 comes out last of all and is sewn into the seam: the stalk under the thread, the flower over it. s17's units"""
    g=pick(p,[(0,0.),(DAISY,.4),(DAISY+.125,1.2),(DAISY+.25,.92),(DAISY+.375,1.)])
    if g<=0: return
    x,y=S.C.fwd((106,138),u); r=lerp(-24,-4,u)+(pick(p,[(0,0),(DAISY,-16),(DAISY+.125,7),(DAISY+.25,-3),(DAISY+.375,0),(SNAP,14),(SNAP+.125,-9),(SNAP+.25,4),(SNAP+.375,0)])); fx=dict(shadow=.30,shadow_off=(3,5),shadow_blur=6) if not top else {}
    S.sprite('assets/cut/s18/daisy_top.png' if top else 'assets/cut/s18/daisy.png',x,y,w=112*g,anchor=(.617,.985),rot=r,**fx)
def stitches(S,t,cl):
    """thread through the needle holes, in s17's units. Returns where the thread is now"""
    p=step(t); u=cl; P=[S.C.fwd(q,u) for q in PRK]; n=sum(1 for h in HIT if p>=h); end=None; w=lerp(9.5,10.5,u)
    if n==0: return None
    daisy(S,p,u,False)
    for i in range(n-1):
        a,b=np.array(P[i]),np.array(P[i+1]); d=b-a; s=(1-u)*(16+10*rnd('sg',i))*(1. if p<HEAVE[0] else .25) if i%2==0 else (1-u)*8; m=(a+b)/2+np.array([rnds(-3,3,'mx',i),s+rnds(-2,2,'my',i)]); q=(a-d*.05,m,b+d*.05); thread(S,[tuple(v) for v in q],width=w,shadow=.42,lift=lerp(2.4,.8,u) if i%2==0 else 1,fray=False,v0=i*.13)
    daisy(S,p,u,True); return P[n-1]
# ================================================================ the seated Fool
def pal(p,rows): return pick(p,rows)
def foolact(p):
    """pose, swap(eyes brows mouth), crest c, lag"""
    b=s17.fool(28.875,28.875); q=dict(b['pose']); K=lambda k,rows:q.__setitem__(k,pick(p,rows)); e,br,m='right','up','smile'; c=1.; lag=0.
    if p<.5: return q,b['swap'],b['c'],b['lag'],(0,0,0)
    root=(0,0,0); bt=int(p*8)
    REACH=dict(armL=30,foreL=6,armR=-46,foreR=-26,torso=4,neck=(6,4,4)); TAUT=dict(armL=20,foreL=-34,armR=-6,foreR=34,torso=1,neck=(4,2,8)); PULL=dict(armL=44,foreL=-4,armR=26,foreR=40,torso=-11,neck=(-4,-4,6)); SIT=dict(armL=-10,foreL=-40,armR=14,foreR=60,torso=-2,neck=(-3,0,8))
    def mix(A,B,u):
        for k in A: q[k]=tuple(lerp(a,b_,u) for a,b_ in zip(A[k],B[k])) if isinstance(A[k],tuple) else lerp(A[k],B[k],u)
    if p<2.875:
        mix(SIT,REACH,pick(p,[(.5,-.12),(.625,.6),(.75,1.08),(.875,1.)])); wv=[0,-9,-14,-6][bt%4]; q['armR']+=wv*.5; q['foreR']+=wv*1.6; q['torso']+=[0,1,2,1][bt%4]; m='laugh'; br='up'; c=pick(p,[(.5,.8),(.625,1.2),(.75,1.)])+.05*(bt%2); q['neck']=(q['neck'][0]+[0,2,3,1][bt%4],q['neck'][1],q['neck'][2])
        if 1.6<p<1.9: e='wide'
    elif p<HEAVE[0]-.2:
        mix(REACH,TAUT,pick(p,[(2.875,.4),(3.0,1.05),(3.125,1.)])); m='tongue'; br='angry' if p<3.9 else 'flat'; j=bt%2; q['armR']+=3*j; q['armL']+=-3*j; n=sum(1 for h in HIT if p>=h); y=PRK[max(0,n-1)][1]; e='up' if y<-140 and n>0 else 'right' if y<120 else 'down'; q['neck']=(4+y*.03,2,8+j*2); c=1.+.06*j
        e='right' if e=='up' else e
    elif p<DOWN:
        A=pick(p,[(0,.15),(HEAVE[0]-.125,-.25),(HEAVE[0],.6),(HEAVE[0]+.125,.75),(HEAVE[0]+.25,.55),(HEAVE[1]-.125,.2),(HEAVE[1],.85),(HEAVE[1]+.125,1.),(HEAVE[1]+.25,.8),(HEAVE[2]-.125,.25),(HEAVE[2],1.1),(SNAP,1.35),(SNAP+.125,1.5)]); mix(TAUT,PULL,A); m='tongue' if p<SNAP else 'o'; e='tight' if A>.5 and p<SNAP else 'right' if p<SNAP else 'wide'; br='wild' if p<SNAP else 'up'; c=1.-.12*A; q['neck']=(q['neck'][0]+(2 if bt%2 else -2)*(A>.6),q['neck'][1],q['neck'][2])
        if p>=SNAP: root=[(-9,-10,0),(-19,-22,-6)][min(1,round((p-SNAP)*8))]
    elif p<WOB:
        i=round((p-DOWN)*8); root=[(-22,-26,-4),(-20,-26,0),(-10,-14,-2),(3,-4,0)][i] if i<4 else (0,0,0); mix(PULL,SIT,pick(p,[(DOWN,.1),(DOWN+.25,.4),(DOWN+.5,1.)])); c=pick(p,[(DOWN,.5),(DOWN+.25,1.3),(DOWN+.375,.9),(DOWN+.5,1.)])
        e=pick(p,[(DOWN,'closed'),(DOWN+.375,'wide'),(DOWN+.75,'right'),(8.25,'left'),(8.625,'closed'),(8.75,'fwd'),(9.0,'closed'),(9.125,'fwd')]); m=pick(p,[(DOWN,'wobble'),(DOWN+.5,'laugh'),(7.95,'smile'),(8.4,'flat')]); br=pick(p,[(DOWN,'sad'),(DOWN+.375,'up'),(8.25,'calm'),(8.5,'sad')]); q['neck']=pick(p,[(DOWN,(8,0,2)),(DOWN+.375,(5,2,6)),(8.25,(-9,-4,6)),(8.75,(-2,0,8))])
    else:
        q.update(SIT); v=p-WOB; e=pick(p,[(WOB,'down'),(9.5,'closed'),(9.625,'down'),(10.0,'wide'),(10.6,'right'),(11.,'happy')]); br='up'; m=pick(p,[(WOB,'flat'),(9.75,'o'),(10.375,'smile'),(10.75,'laugh')]); q['neck']=pick(p,[(WOB,(-3,0,12)),(9.75,(5,0,14)),(10.0,(-4,0,2)),(10.375,(6,2,12))]); q['torso']=pick(p,[(WOB,0),(9.75,4),(10.0,-7),(10.375,2)]); q['armR']=pick(p,[(WOB,14),(10.0,-10),(10.375,10)]); c=pick(p,[(WOB,1.),(9.75,.86),(10.0,1.25),(10.25,1.)])
    if p>=11.2:                                                        # settled: a loop of 4 seconds, looking about at all of it
        L=PC.L; q=dict(b['pose']); q.update(SIT); q.update(armR=-30+10*L(p,2),foreR=-30+14*L(p,2,.05),torso=1.5*L(p,1),neck=(pick(p%4,[(0,-7),(1.5,5),(2.75,-3)]),0,6)); u=p%4; e=pick(u,[(0,'left'),(.75,'happy'),(1.5,'right'),(2.625,'closed'),(2.75,'happy')]); br='up'; m=pick(u,[(0,'smile'),(.75,'laugh'),(2.0,'smile'),(2.75,'laugh')]); c=1.+.05*L(p,1)
    d=PC.L(p,1,.1) if p>11.2 else math.sin(p*5); q['earL']=-10+6*d; q['earR']=14-6*d; q['root']=root; return q,dict(eyes=e,brows=br,mouth=m),c,lag,root
def drawfool(S,t,p,fx):
    q,sw,c,lag,_=foolact(p); return S.N.F.draw('sit','col',q,t,head='front',c=c,lag=lag,swap=sw,fx=fx,zo=dict(armL=6.5) if p<2.875 else {},x=s17.FX,y=s17.GY)
# ================================================================ the Marotte: needle, then surfer, then friend. Page units
KMP=1156*s17.KM*F
def marotte(S,t,p,cl):
    """x,y,rot,squash,face"""
    hopy=lambda u:4*u*(1-u)
    if p<.5: return None
    if p<LACE:                                                         # hurries over behind the Fool, along the ground line, up to the first hole
        A=[(-1010,212),(-880,206),(-742,170),(-620,40),(-440,-170),(-300,-262),(-190,-262),(-111,-231)]; T=[.75,1.05,1.35,1.65,1.95,2.25,2.6,LACE]; i=max(0,min(6,int(np.searchsorted(T,p,'right'))-1)); u=clamp((p-T[i])/(T[i+1]-T[i])); a,b=A[i],A[i+1]; x,y=w2p(lerp(a[0],b[0],u),lerp(a[1],b[1],u)); return x,y-60*hopy(u),-6+14*u,.86 if u<.1 else 1.06,'concentrate' if p>.75 else 'happy'
    if p<LACED+.13:
        n=sum(1 for h in HIT if p>=h)-1; dn=abs(p-HIT[n])<.06; P=[S.C.fwd(v,cl) for v in PRK]
        if dn or n+1>=len(P): x,y=P[n]; x,y=w2p(x,y); return x,y+16,(-10 if n%2 else 10),.80,'concentrate' if n%4 else 'shock'
        a,b=P[n],P[n+1]; x,y=w2p((a[0]+b[0])/2,(a[1]+b[1])/2-60); return x,y,(14 if n%2==0 else -14),1.10,'concentrate'
    if p<WOB+.0:
        i=round((p-LACED-.125)*8); A=[(100,221),(40,262),(-60,276),(-160,252),(-232,234)]; j=min(4,i); x,y=w2p(*A[j]); f=pick(p,[(0,'worry'),(HEAVE[0],'cruel'),(SNAP,'shock'),(DOWN+.25,'laugh'),(8.2,'smug'),(8.5,'calm'),(8.75,'blink'),(8.875,'calm')]); b=int(p*8)%2 if HEAVE[0]-.2<p<SNAP else 0
        return x,y-(12*b if j==4 else 22*(j%2)),(-4 if p<SNAP else pick(p,[(SNAP,-24),(SNAP+.25,-10),(DOWN+.25,4),(8.25,-6),(8.75,3)])),1.05 if b else 1.,f
    k=grow(t); V=S.V
    if p<RUN-.2: x,y=w2p(-232,234); i=round((p-WOB)*8); return x,y-(20*hopy(((p-10.)*2)%1) if p>10. else 0),pick(p,[(WOB,8),(9.75,14),(10.,-6)]),1.,pick(p,[(WOB,'curious'),(10.,'shock'),(10.25,'delight')])
    if p<END+.25:                                                      # rides the growing tip all the way round
        u=clamp((p-RUN+.2)/.5); i=min(len(V.stem)-9,int(k*V.G/6)); a=V.stem[i]; d=V.stem[min(len(V.stem)-1,i+7)]-V.stem[max(0,i-9)]; an=math.degrees(math.atan2(d[1],d[0])); lean=((an+180)%360-180); r=clamp(d[0]/120.,-1,1)*13+4*(int(p*8)%2); x,y=a[0],a[1]-8; x0,y0=w2p(-232,234); h=130*hopy(u) if u<1 else (14 if int(p*8)%3==0 else 0)
        return lerp(x0,x,u),lerp(y0,y,u)-h,r,1.08 if h else .96,pick(p%2,[(0,'delight'),(1.25,'laugh')])
    u=(p-END-.25)/MH
    if u<1: a=V.stem[-1]; b=(-690.,LY.by(-690)+16); v=u*4; return lerp(a[0],b[0],u),lerp(a[1],b[1],u)-190*hopy(v%1),-12+8*(int(v)%2),1.06 if .1<v%1<.9 else .85,'delight'
    return None
MH=1.
class Nobody:
    def draw(s,*a,**k): return None
def drawmar(S,t,p,m,z=0):
    x,y,r,sq,f=m; H=KMP*lerp(1.,.76,ramp(p,RUN-.2,RUN+1.)); q=dangle(t,.8 if t<20 else .5,1.6) if t<END else dict(tasA=6*PC.L(p,1)); return S.N.M.draw(x,y,H,t=t,pose=q,face=f,flip=True,hide=('thread',),rot=r,squash=sq,seed=11,jitter=.6*F,shadow=.34,shadow_off=(4,6),shadow_blur=8,rim=.3)
# ================================================================ out of the hole. name, time, where they stand about (page units), hops from the landing
CROWD=[('rabbitA',.75,(-405,1040)),('cat',1.0,(700,1050)),('oni',1.25,(612,996)),('cock',1.375,(1010,1052)),('rabbitB',1.5,(-520,1008)),('green',1.625,(812,560)),('sewer',1.875,(HX-160,1000)),('stocking',2.0,(HX+180,1002)),('worrier',2.125,(862,1052)),('whome',2.25,(-735,1040)),('laundry',2.375,(1122,1004)),('giant',2.5,(772,986)),('halo',2.625,(-452,590)),('sulker',2.75,(950,990)),('dog',2.875,(-850,1004))]
CP={k:(t0,xy) for k,t0,xy in CROWD}
def outpath(k,p):
    """x,y,rot,squash,inside for somebody coming out; None before"""
    t0,(X,Y)=CP[k]; i=round((p-t0)*8)
    if i<0: return None
    d=1 if X>HX else -1; hx,hy=HX+14*d,HY; fly=k in('green','halo')
    if i==0: return hx-14*d,hy+190,8*d,.94,1
    if i==1: return hx,hy+80,-6*d,1.08,1
    if fly: u=ease_out(clamp((i-1)/9),2.); return lerp(hx,X,u),lerp(hy+40,Y,u)-60*math.sin(3.14*u),10*d*(1-u),1.,0
    D=abs(X-hx); n=max(1,round(D/270)); m=n*4+1; v=i-2
    if v<4: u=(v+1)/4.; L0=D/n; return hx+d*L0*u,lerp(hy+40,Y,u)-165*4*u*(1-u)*(u<1),d*(-12+22*u),1.08 if u<1 else .82,0
    v-=4; j=v//4; f=(v%4+1)/4.
    if j<n-1: return hx+d*D/n*(1+j+f),Y-95*4*f*(1-f),d*(-7+14*f),1.05 if f<1 else .84,0
    w=v-4*(n-1); return X,Y,0,[.90,1.04,1.][w] if w<3 else 1.,0
def crowdface(k,p):
    """the awkward second. Blinks and glances, one at a time"""
    A=dict(oni=[(0,'happy'),(7.0,'shock'),(7.5,'happy'),(8.0,'left'),(8.5,'right'),(9.0,'calm')],cat=[(0,'happy'),(7.,'shock'),(7.5,'calm'),(8.375,'us'),(9.3,'shock')],rabbitA=[(0,'shock'),(3.0,'calm'),(7.,'front_shock'),(7.5,'front_happy'),(8.25,'front'),(8.625,'front_blink'),(8.75,'front'),(9.375,'calm')],rabbitB=[(0,'shock'),(3,'calm'),(8.125,'us'),(8.875,'blink'),(9.0,'us')],worrier=[(0,'shock'),(3.2,'worry'),(6.75,'shut'),(7.5,'peek'),(8.0,'relief'),(8.5,'worry')],giant=[(0,'shock'),(3,'shy'),(7,'shock'),(7.5,'happy'),(8.25,'shy')],sewer=[(0,'happy'),(3.0,'concentrate'),(SNAP,'shock'),(7.5,'happy'),(8.5,'worry')],stocking=[(0,'happy'),(3.0,'effort'),(SNAP,'shock'),(7.5,'happy'),(8.625,'worry')],laundry=[(0,'worry'),(3.,'tired'),(7,'shock'),(7.5,'happy'),(8.375,'tired')],whome=[(0,'shock'),(3,'innocent'),(7,'shock'),(7.5,'happy'),(8.25,'who'),(9.,'innocent')],sulker=[(0,'shock'),(3,'sulk'),(7.,'peek'),(7.5,'sulk')],cock=[(0,'shock'),(3,'calm'),(8.5,'us'),(9.2,'calm')],dog=[(0,'calm'),(8.2,'us'),(8.8,'blink'),(8.95,'us')],green=[(0,'fwd'),(3,'down'),(7.5,'left'),(8.5,'right'),(9.3,'down')],halo=[(0,'fwd'),(3,'down'),(7.6,'right'),(8.4,'blink'),(8.5,'right')]); r=A.get(k); return pick(p,r) if r else 'calm'
def drawcrowd(S,t,p,which):
    C=S.cast; C.M.clear()
    for k,t0,(X,Y) in sorted(CROWD,key=lambda c:c[2][1]):
        if k not in which or p<t0 or p>=C.T[k]-C.dur[k]: continue
        x,y,r,sq,ins=outpath(k,p); mv=p<t0+.9 or ins; W=PC.WHO[k]; q,_,kw=getattr(C,'p_'+k)(p,False); kw=dict(kw); kw.pop('rot',0); kw.pop('sq',0); fx={**PC.SH,**kw}; fl=(x>HX) if k not in('stocking','sewer') else {'stocking':0,'sewer':0}[k]
        if k in('laundry','worrier','cock','cat','dog','rabbitA','rabbitB'): fl=X>HX
        if k=='whome': fl=1
        if k in('elA',): fl=0
        if mv and k not in('green','halo'): q=dm_hop(k,p)
        else:
            q={a:(b*.35 if not isinstance(b,tuple) else (b[0]*.35,b[1]*.35,b[2]*.35,*b[3:])) for a,b in q.items()} if 7.7<p<WOB and k not in('green','halo') else q
        if k=='sewer' and 2.9<p<SNAP+.4: h=heave(p); x=HX-160+66*S.cl+8*h; q=dict(torso=5*h,head=-4*h,foreR=-52,armR=-22-3*h,foreL=-34,armL=-6,tail=10*h); r=7*h; sq=1-.03*h
        if k=='stocking' and 2.9<p<SNAP+.4: h=heave(p); x=HX+180-66*S.cl-8*h; q=dict(head=5*h,arms=6*h,tail=-10*h); r=-8*h; sq=1-.03*h
        if k in('sewer','stocking') and SNAP<=p<7.75: i=round((p-SNAP)*8); s=1 if k=='sewer' else -1; r=s*[20,26,-6,-14,-10,-4,0,0][min(7,i)]; x=(HX-86 if s>0 else HX+106)-s*[-14,-6,18,36,46,52,54,56][min(7,i)]; y=Y-[0,8,14,4,0,0,0,0][min(7,i)]
        if k in('sewer','stocking') and p>=7.75: s=1 if k=='sewer' else -1; x=(HX-142 if s>0 else HX+162)
        C.M[k]=C.P[k].draw(x,y,W[3],t=t,pose=q,face=crowdface(k,p),flip=bool(fl),rot=r,squash=sq,seed=sum(map(ord,k))%97,jitter=.5,**fx)
def heave(p): return pick(p,[(0,.25),(HEAVE[0],1.),(HEAVE[0]+.25,.4),(HEAVE[1],1.2),(HEAVE[1]+.25,.6),(HEAVE[2]-.125,.2),(HEAVE[2],1.5)])
def dm_hop(k,p): return PC.dm.hop(p,2.) if k in('rabbitA','rabbitB','cock') else dict(legL=14*math.sin(p*25),legR=-14*math.sin(p*25),armL=-20,tail=14*math.sin(p*20),wingL=10,head=-5)
# ================================================================
def setup(S):
    N=S.N=NS(S); N.F=s17.Fool.__new__(s17.Fool); f=N.F; f.S=S; A=s17.A; P=Puppet(S,A+'sit_col'); f.p={('sit','col'):P,('sit','line'):P}; f.tear=None; f.crest={'col':S.tex(A+'crest_col.png')}; import json; f.org=np.array(json.load(open(A+'crest.json'))['org']); f.last=None
    N.W=s17.World(S); N.M=Puppet(S,A+'marotte'); c='assets/cut/cast/'; N.oni=Puppet(S,c+'oni'); N.eth=Puppet(S,c+'ethiopian_green'); N.rab=Puppet(S,c+'rabbit'); N.catarm=S.tex(c+'cat/armR.png'); N.wing=S.tex(c+'ethiopian_green/tipR.png'); N.claw=S.tex(c+'cock/legR.png')
    S.C=Closing(N.W.con); S.V=LY.border(S); S.mg=MG.Margin(S); S.mgmar=S.mg.mar; S.V.S=S; S.V.P=PC_pagekit(S); S.ride=_ride(S.V); S.cast=PC.Cast(S); timing(S); S.v2=VA.setup(S); [S.tex('assets/cut/s18/'+n) for n in('daisy.png','daisy_top.png')]; S.vel=S.tex(PA+'vellum.png'); S.wood=S.tex('assets/plates/s18/wood.jpg')
def PC_pagekit(S):
    from kit import page as KP; return KP._P(S)
def timing(S):
    """everybody arrives when the vine has just reached their place"""
    V=S.V; C=S.cast; g=np.arange(len(V.stem))*6.
    pp=[(q['x'],q['y'],q['g']) for q in V.perches if q['kind']=='scroll']
    for k,W in PC.WHO.items():
        x,y=W[1],W[2]-W[3]*.4; d=[math.hypot(x-a,y-b) for a,b,_ in pp]; i=int(np.argmin(d)); G=pp[i][2]+40 if d[i]<150 else g[int(np.argmin(np.hypot(V.stem[:,0]-x,V.stem[:,1]-y)))]+260
        T=when(min(1.,G/V.G))+.35; src=CP[k][1] if k in CP else (rnds(1180,1520,k,'x'),rnds(1000,1120,k,'y')); kind=W[5][0]
        ax,ay=src[0]-W[1],src[1]-W[2]; L=math.hypot(ax,ay); n=max(2,min(8,round(L/230))); C.T[k]=round(T*8)/8.; C.dur[k]=round((min(1.75,.45+L/1500.))*8)/8.; PC.WHO[k]=(*W[:5],(kind,ax,ay,n))
    C.T['angel']=13.75; C.T['rabbitB']=C.T['rabbitA']+.25; C.T['cards']=C.T['rabbitB']+.375; C.T['line']=C.T['laundry']+.25; C.T['houses']=when(.47); C.T['fruit']=when(.735); C.T['sprig']=C.T['hell']+.5; 
    for i,(x,y,*_) in enumerate(PC.BIRDS): C.T[f'bird{i}']=round(8*(when(min(1.,(g[int(np.argmin(np.hypot(V.stem[:,0]-x,V.stem[:,1]-y)))]+420)/V.G))+.9))/8.
    near=lambda x,y: int(np.argmin(np.hypot(V.stem[:260,0]-x,V.stem[:260,1]-y)))
    S.hang=[(q,when(g[near(q[1],q[2])]/V.G)+.25) for q in S.mg.rows if -640<q[1]<330 and q[3]>0]      # what scene 19 hangs on the branch opens as the thread passes
def skin(S,t,c,fig=None):
    l=lightof(t); n=l['night']; C=S.C; u=dict(cam=(c[0],c[1]),zoom=c[2],WH=(float(S.w),float(S.h)),H=(HX,HY),F=F,plate=S.N.W.plate,sdf=S.N.W.sdf,sheet=S.vel,hasf=0,U=S.cl,night=n,tn=smooth(prog(t,1.0,3.2)),eg=1. if t>=4.5 else 0.,XL=C.xl,XR=C.xr,XC=C.xc,YA=C.ya,YB=C.yb,pool=tuple(map(float,l['pool'])),dark=tuple(l['dark']),warm=tuple(l['warm']),glow=tuple(map(float,l['glow'])) if t<9 else (0.,0.,1.,0.),relief=.9,far=.099*(1-smooth(prog(t,.4,2.))),gy=s17.GY,shk=1-smooth(prog(t,6.,8.5)))
    if fig is not None: u['fig']=fig['tex']; u['hasf']=1
    S.shader(SKIN,u)
def draw(S,t):
    p=step(t); c=camera(S,t); S.cl=closing(t); N=S.N; V=S.V; C=S.cast
    a=smooth(prog(t,9.,13.)); S.post.update(paper=lerp(.55,.18,a),vig=.35,bloom=lerp(.35,.55,a),expo=1.,sat=1.,contrast=1.)
    if t>=4.5: pagecam(S,c); S.sprite(S.wood,0,80,w=5200,shadow=0); S.sprite(S.vel,0,PAGE_DY,w=3300,shadow=.55,shadow_off=(10,18),shadow_blur=30)
    if t<WOB+2: opening(S,t,p,c)
    if t>=WOB: later(S,t,p,c)
def opening(S,t,p,c):
    S.cc=c
    N=S.N; C=S.cast; t17=29.+min(t,.45); p17=min(step(t17),29.375); fx=dict(shadow=.26,shadow_off=(4,6),shadow_blur=9,rim=.25)
    wcam(S,c); m0=s17.marotte(28.875); mar=marotte(S,t,p,S.cl)
    with S.group(keep=True) as U:
        M=drawfool(S,t,p,fx)
        if mar is None: x,y,r,sq,q,f,wh=m0; N.mM=N.M.draw(x,y,1156*s17.KM,t=t,pose=add(q,dangle(29.,.8,1.6)),face=f,flip=True,hide=('thread',),rot=r,squash=sq,seed=11,jitter=.6,shadow=.28,shadow_off=(4,6),shadow_blur=9,rim=.3)
    skin(S,t,c,U if t<8.5 else None)
    if S.cl<.6 and p<3.2:
        if p<.75: s17.others(N,t17,29.)
        ins=[k for k,t0,_ in CROWD if t0<=p<t0+.24]
        if ins:
            wcam(S,c)
            with S.group(keep=True) as mk: s17.hole_layer(S,N.W,0)
            pagecam(S,c)
            with S.group(keep=True) as g: drawcrowd(S,t,p,ins)
            S.layer(g,mask=mk['tex'])
    if t<4.0: wcam(S,c); N.W.fibres(29.+t,wind=.75+.25*s17.wind(29.+t),op=1-prog(t,3.4,4.))
    if S.cl<.5: wcam(S,c); N.W.dust(29.+t,1-prog(t,4.,6.5))
    pagecam(S,c); hand=('sewer','stocking'); drawcrowd(S,t,p,[k for k,t0,_ in CROWD if p>=t0+.24 and k not in hand])
    wcam(S,c); mt=1.; S.layer(U,tint=(1.,.985,.945)); e=stitches(S,t,S.cl); pagecam(S,c); drawcrowd(S,t,p,[k for k,t0,_ in CROWD if p>=t0+.24 and k in hand])
    # the thread between the seam, the Fool's hands and the Marotte
    wcam(S,c); F_=N.F; h1=F_.pt(M,'sit','foreL',900,1885); h2=F_.pt(M,'sit','handR',1612,1560); w=10.5
    if p<.5: s17.silk(_Silk(N,M),t17,29.,None,m0)
    elif p<RUN-.2 or p<WOB: 
        if mar is not None and p<WOB: pagecam(S,c); S.mm=drawmar(S,t,p,mar); a=S.N.M.point(S.mm,'coil',122,150); a=((a[0]-HX)/F,(a[1]-HY)/F); wcam(S,c); loose(S,t,p,a,h1,h2,e,w)
    if .75<=t<WOB+2 and t>1.5: pagecam(S,c); u=smoother(prog(t,1.55,3.2)); x,y=lerp(HX+22,HX+222,u),lerp(HY-80,HY-262,u)+9*math.sin(t*1.7); outsider(S,t,x,y-60*math.sin(3.14*u),lerp(7,36,u),open=1.,opacity=lerp(.85,1,u)*(1-prog(t,WOB+1.4,WOB+2)))
class _Silk:
    """what s17.silk() wants to find on its stage"""
    def __init__(s,N,M): s.N=N; s.F=N.F; s.F.M=M; s.M=N.M; s.mM=N.mM
    def __getattr__(s,k): return getattr(s.N,k)
def loose(S,t,p,a,h1,h2,e,w):
    mid=lambda q,r,s:((q[0]+r[0])/2,(q[1]+r[1])/2+s)
    if p<LACE: b=pick(p,[(0,0.),(1.75,60.),(1.875,120.),(2.0,170.),(2.75,190.),(2.875,150.)]); n_=mid(a,h1,60-b*1.15); n_=(n_[0]-b*.95,n_[1])          # swings round behind his cap, not across his face
    if p<LACE: thread(S,[a,n_,h1,mid(h1,h2,16),h2,(h2[0]+40,h2[1]-6+6*math.sin(p*9)),(h2[0]+84,h2[1]+10)],width=w); return
    if p<=LACED+.13: thread(S,[e,mid(e,a,18),a],width=w,shadow=.4,fray=False); q=PRK[0]; thread(S,[h1,mid(h1,h2,20),h2,mid(h2,S.C.fwd(q,S.cl),34*(p<3.6)),S.C.fwd(q,S.cl)],width=w,fray=False); return
    s=S.C.fwd(PRK[-1],S.cl)
    if p<SNAP+.13: q=(s[0]-70,s[1]+18); j=3*(int(p*8)%2)*(heave(p)>.9); thread(S,[s,q,mid(q,h2,10+j),h2,mid(h2,h1,-j),h1,(h1[0]-60,h1[1]+30),(h1[0]-96,h1[1]+66)],width=w); return
    pagecam(S,S.cc); sprout(S,t,p); wcam(S,S.cc)          # let go: the end drops on the skin, just where the vine will start
def sprout(S,t,p):
    """the loose end lifts its head, looks round, trembles, and puts out a leaf. Then a second one. Page units"""
    V=S.V; s=w2p(*S.C.fwd(PRK[-1],S.cl)); A=pick(p,[(WOB,0.),(9.375,.10),(9.5,.03),(9.625,.42),(9.75,.70),(9.875,.86),(10.0,1.0),(RUN,.45),(RUN+.125,.12),(RUN+.25,0.)]); q=math.sin(p*9.)*(.16 if p<9.95 else .05); n=36; st=V.stem[:n]
    a=math.atan2(*(st[-1]-st[-4])[::-1]); a=a if a>0 else a+TAU; P=[st[-1]]; L=215.; m=30; an=a
    for i in range(m): u=(i+1)/m; an=a+A*(1.72*smooth(clamp((u-.08)/.45))-1.05*smooth(clamp((u-.58)/.42)))+q*u*math.sin(u*4+p*6); P.append(P[-1]+L/m*np.array([math.cos(an),math.sin(an)]))
    dr=1-clamp((p-SNAP-.13)/.5); P=[v+np.array([0,-120*dr*(i/m)+7*dr*math.sin(p*9+i*.7)]) for i,v in enumerate(P)]
    ex,ey=P[-1]
    if p<RUN+.375: ex,ey,ea=thread(S,[s,tuple(st[4])]+[tuple(v) for v in st[7:]]+[tuple(v) for v in P[1:]],width=10.5,shadow=.42,lift=1+2*A,fray=p<9.95,smoothing=True)
    N=names('leaf'); d=math.degrees(an); mid=P[17]
    g=lambda t0:pick(p,[(0,0.),(t0,.45),(t0+.125,1.18),(t0+.25,.94),(t0+.375,1.)]); rows=[]; sw=3*math.sin(p*5)
    if g(9.95): rows.append((N[LEAF[0]],ex,ey,d+6+sw+(16 if p<10.07 else 0),150*g(9.95)))
    if g(10.3): rows.append((N[LEAF[1]],mid[0],mid[1],-28-sw,120*g(10.3),True))
    if g(10.5): rows.append((names('bud')[0],P[9][0],P[9][1],-128+sw,64*g(10.5)))
    if rows: leaves(S,rows,shadow=.4,glint=.4)
LEAF=(2,3); TAU=2*math.pi
def later(S,t,p,c):
    N=S.N; V=S.V; C=S.cast; pagecam(S,c); k=grow(t); pv=prog(t,20.7,23.7)
    if t>=WOB+2: skin(S,t,c)
    if pv>0: valley(S,t,p,c,pv); pagecam(S,c)
    frame(S,0,0,1,k=ramp(p,12.4,16.5)); wig=0
    if p>=RUN: V.draw(k,red=900.,glint=.55,shadow=.12)
    s=S.C.fwd(PRK[-1],S.cl); wcam(S,c)
    if t>=WOB+2: stitches(S,t,S.cl)
    st=(V.stem[0]-[HX,HY])/F
    if p>=RUN: seam(S)
    pagecam(S,c)
    if t>=WOB+2:
        if t<SWAP: wcam(S,c); drawfool(S,t,p,dict(shadow=.40,shadow_off=(4,6),shadow_blur=9,rim=.25)); pagecam(S,c)
        drawcrowd(S,t,p,list(CP))
    C.draw(S,t,p=p) if t>=WOB+1 else None
    if RUN<=p<SWAP:
        rows=[(q[0],q[1],q[2],q[3]+14*(1-u)*math.sin(p*20),q[4]*back_out(u),*q[5:]) for q,T0 in S.hang for u in[clamp((p-T0)/.5)] if u>0]
        if rows: leaves(S,rows,shadow=.25,off=(3,6),glint=.3)
    if t>=SWAP: S.mg.mar=S.mgmar if p>=END+.25+MH else Nobody(); S.mg.draw(t-DUR,veil=0.); S.mg.lk*=smooth(prog(t,25.7,27.3)); S.mg.glow(t-DUR)          # the pinhole of scene 19 only starts to shine when we step back
    m=marotte(S,t,p,S.cl)
    if m and p<RUN: drawmar(S,t,p,m)
    if p<SWAP: sprout(S,t,p)
    if m and p>=RUN: drawmar(S,t,p,m)
def seam(S):
    """the bit of thread from the last stitch to the foot of the vine. s17's units"""
    V=S.V; s=S.C.fwd(PRK[-1],S.cl); st=(V.stem[0]-[HX,HY])/F; thread(S,[s,((s[0]+st[0])/2,s[1]+10),tuple(st),tuple((V.stem[4]-[HX,HY])/F)],width=10.5,shadow=.42,fray=False)
def fullpage(S,t,margin=True,c=(0.,float(PAGE_DY),1.)):
    """the finished page alone, for handover.py and for anybody who wants it alive: all movements loop in 4 seconds"""
    p=step(t); S.cl=closing(20.); S.cast.T.update({k:-99. for k in S.cast.T}); pagecam(S,c); S.sprite(S.vel,0,PAGE_DY,w=3300,shadow=0); skin(S,28.,c); pagecam(S,c); frame(S,0,0,1); valley(S,t,p,c,1.,(1.,.3)); pagecam(S,c); S.V.draw(1.,red=900.,glint=.55,shadow=.12); wcam(S,c); stitches(S,28.,S.cl); seam(S); pagecam(S,c); S.cast.draw(S,t,p=p)
    if margin: S.mg.mar=S.mgmar; S.mg.draw(0.,veil=0.); S.mg.glow(0.)
def valley(S,t,p,c,pv,poet=None):
    k,u=poet or (ramp(p,FLESH-.125,FLESH+.75),keys(p,[(SNIFF,0),(SNIFF+.125,-.25),(SNIFF+.375,1.),(SNIFF+1.,1.08),(SNIFF+1.375,.3)]))
    with S.group(keep=True) as g: VA.draw(S.v2,t,VA.acts(S.v2,k,u))
    if pv<1:
        with S.group(keep=True) as h: S.shader(PAINTIN,dict(pic=g['tex'],tau=pv))
        g=h
    pagecam(S,c); S.layer_sprite(g,0,0,w=1920)
PAINTIN='''
uniform sampler2D pic; uniform float tau;
// an unseen hand: ten broad strokes, back and forth from the top down. tm = when the brush gets to p
float tm(vec2 p){ float A=1.7778; vec2 q=p+vec2(0.,.055*p.x)+.030*vec2(0.,fbm(p*1.7+3.)-.5)*2.; float v=(1.06-q.y)*.5*9.4; float best=9.; for(int j=-1;j<=1;j++){ float id=floor(v)+float(j); if(id<0.) continue; float f=(v-id-.5); float h=hash12(vec2(id,4.7)); float d=mod(id,2.)<.5?1.:-1.; float br=vnoise(vec2(p.x*2.2+id*7.,p.y*70.)); float u=(q.x*d/A+1.)*.5; float hw=.60+.10*(vnoise(vec2(p.x*5.+id*3.,id))-.5)+.05*(br-.5); float t=id*.0655+u*.24+.02*h+.030*f*f*4.+.022*br; t+=smoothstep(hw,hw+.03,abs(f))*9.; best=min(best,t); } return best; }
vec3 tap(vec2 u){ return texture(pic,u).rgb; }
// flat colour with firm edges, the way a picture is laid in: the calmest of four quarters round each point
vec3 lay(vec2 u,float r){ vec2 e=r/vec2(1920.,1080.); vec3 m=vec3(0); float bv=9.; for(int k=0;k<4;k++){ vec2 s=vec2(k%2==0?-1.:1.,k<2?-1.:1.); vec3 a=vec3(0),b=vec3(0); for(int i=0;i<3;i++)for(int j=0;j<3;j++){ vec3 c=tap(u+s*vec2(float(i),float(j))*.5*e); a+=c; b+=c*c; } a/=9.; b=b/9.-a*a; float w=b.r+b.g+b.b; if(w<bv){ bv=w; m=a; } } return m; }
vec4 image(vec2 p){ vec2 u=p/vec2(R.x/R.y,1.)*.5+.5; vec3 c=tap(u); float t=tm(p); float a=tau*1.17-.02; vec2 e=2.6/R*(R.y/1080.); float l=dot(c,vec3(.33)); float s=0.; for(int i=0;i<8;i++){ float an=float(i)*.785; s+=dot(tap(u+vec2(cos(an),sin(an))*e),vec3(.33)); } float ink=clamp((s/8.-l)*9.,0.,1.);
 vec3 w=lay(u+.0035*(vec2(fbm(p*7.),fbm(p*7.+5.))-.5),19.); float br=vnoise(vec2(p.x*2.6,p.y*95.)); w*=.93+.14*br;
 float td=.62*(1.-p.y)*.5+.14*fbm(p*3.); float d0=a-(td-.12)*1.,d1=a-t-.02,d2=a-(t+.19+.05*fbm(p*5.)); float k0=smoothstep(0.,.05,d0),k1=smoothstep(0.,.010,d1),k2=smoothstep(0.,.09,d2); float pool=exp(-pow((d1-.008)/.008,2.)); w*=1.-.30*pool*(.5+.5*br);
 vec3 o=mix(vec3(.30,.17,.10),mix(w,c,k2),k1); float al=mix(ink*k0*.85,mix(.93-.10*br*(1.-k2),1.,k2),k1); return vec4(o,al); }
'''
