"""s18 THE MENDING. 30 s. Out, sewn, awkward; then the thread runs on and becomes the whole border, and everybody gets a place in it. See NOTES.md
 Two coordinate systems share one camera: PAGE units (kit/page.py, frame centre = 0,0) and s17's own units (hole centre = 0,0): page = H + F*w."""
import sys,os,math,json,copy,importlib.util
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from kit import *
from kit.motion import clamp,smooth
import numpy as np
import layout as LY, pagecast as PC, val18 as VA, acts18 as AC, helper18 as HP, child18 as CH
from kit.page import thread,leaves,names,frame,PAGE_DY,A as PA
from kit.outsider import outsider
from kit.puppet import mat
from skin import SKIN,Closing
_a='vec4 pl=textureGrad(plate,u,dFdx(v)/vec2(2500.,1520.)*.76,dFdy(v)/vec2(2500.,1520.)*.76);'; assert _a in SKIN
SKIN=SKIN.replace('c*=1.-.55*pk*exp(-dd*dd/60.); c*=1.-.16*pk*exp(-abs(dd)/30.);','{ float yt=smoothstep(ytop-6.,ytop+34.,w.y); c*=1.-.34*yt*pk*exp(-dd*dd/60.); c*=1.-.16*yt*pk*exp(-abs(dd)/30.); }').replace('uniform sampler2D plate','uniform float ytop; uniform sampler2D plate',1); assert 'ytop-6.' in SKIN          # above the first stitch the skin is whole
_b='float em=dot(texture(plate,u+e/vec2(2500.,1520.)).rgb-texture(plate,u-e/vec2(2500.,1520.)).rgb,vec3(.333));'; assert _b in SKIN; SKIN=SKIN.replace(_b,_b+' if(heal>0.) em=mix(em,dot(texture(plain,PU(w)+e/vec2(2500.,1520.)).rgb-texture(plain,PU(w)-e/vec2(2500.,1520.)).rgb,vec3(.333)),heal);')
SKIN=SKIN.replace(_a,_a+' if(heal>0.) pl=mix(pl,textureGrad(plain,PU(w),dFdx(w)/vec2(2500.,1520.)*.76,dFdy(w)/vec2(2500.,1520.)*.76),heal);').replace('uniform sampler2D plate','uniform sampler2D plain; uniform float heal; uniform sampler2D plate',1)          # his torn lines and the gold trace of his circle fade while the skin heals; the healed skin lies at its own place, so it is not stretched beside the seam
HX,HY,F=LY.HX,LY.HY,LY.F; DUR=30.; OLD=28.          # OLD: the length on the inner clock, see warp()
s17=PC._load('s17_scene','scenes/s17/scene_v1.py'); MG=PC._load('s19_margin','scenes/s19/margin.py')
class NS(VA.NS): pass
_hole=MG.hole
def _pin(S,x,y,r,*a,**k):
    q=getattr(S,'pin',1.)
    if q>.05: _hole(S,x,y,r*q,*a,**k)
MG.hole=_pin
# ================================================================ time table
POP=.62; LACE=3.5; GEND=4.0; SHUT=7.5; HEAVE=(5.875,6.25,6.625); SNAP=6.75; DOWN=7.0; AWK=7.75; WOB=9.25; RUN=10.75; END=20.6; PAINT=21.1; FLESH=22.625; SNIFF=23.375; OUT=24.7; REST=26.1; D=1.          # from the second cut on the vine's clock runs D ahead: the station with the blue cat is out, its time goes to the picture and to the finished page
LINE=(10.9,11.9); UP=12.0; IN=12.625; LEAP=15.625; SHELL=16.0; SEAT=16.5                 # the choice, in film time: he jumps up, stands in the empty picture, leaps out of it, lands on the snail, sits down in the margin
CUT1,CUT2=AC.CUT1,AC.CUT2                                                              # the way round the page is told in three close shots; both cuts are on the growing tip
def _clock(kn):
    t=np.arange(-1.,34.,1/240.); v=np.interp(t,[a for a,_ in kn],[b for _,b in kn]); h=np.hanning(97); h/=h.sum(); return t,np.convolve(np.pad(v,48,mode='reflect',reflect_type='odd'),h,'valid')
_cA=_clock([(-1.,-1.),(11.6,11.6),(12.2,12.05),(16.05,12.5),(17.15,13.15),(18.5,13.6),(34.,20.)]); _cB=_clock([(-1.,16.02-1.1*19.5),(19.4,17.01),(20.,17.2),(34.,20.)]); _cC=_clock([(-1.,18.72-.38*21.),(21.4,19.252),(21.9,19.76),(22.3,20.27),(22.6,20.6),(22.95,20.95),(34.,32.)])
def warp(t):
    """film time -> the inner clock of the vine. It nearly stops while he chooses; the three close shots (16.2-18.5 lower left, -20 top, -22.95 right and home to the seam) each see their own stretch of the way; exactly 2 s behind from 22.95 to the end"""
    if t>=CUT2: t=t+D
    return float(t) if t<11.25 else float(t)-2. if t>22.95 else float(np.interp(t,*(_cA if t<CUT1 else _cB if t<CUT2 else _cC)))
_wt=np.arange(-1.,32.,1/240.); _wv=np.maximum.accumulate(np.array([warp(float(q)) for q in _wt]))
def grow(t,inner=False):
    """how far round the page the vine has come. inner: t is an exact inner time (eight poses a second of film time, whatever the clock does)"""
    p=t if inner else step(t); return keys(p,[(WOB,.012),(9.75,.0155,lambda u:u),(10.1,.022),(10.5,.030),(RUN,.034),(12.0,.115,lambda u:u*u),(19.6,.93,lambda u:u),(END,1.0,ease_out)])
_K=np.arange(int(WOB*8),int(END*8)+9)/8.; _G=np.array([grow(float(q)) for q in _K])
def when(k): return float(np.interp(k,_G,_K))
# ================================================================ camera, in page units: x, y, zoom (page scale; .4655 = the whole page)
W0=(HX-292*F,HY+16*F,1/F); SWAP=16.75            # from here on the foot of the page is scene 19's (Fool, Marotte, snail, pinhole on their branch); nobody is looking there just then
def _ride(V):
    ts=np.arange(10.,END+1.2,1/24.); q=np.array([V.tip(min(1.,float(np.interp(a,_K,_G))+.004)) for a in ts]); z=.80; q[:,0]=np.clip(q[:,0]*.75,-520,520); q[:,1]=np.clip(q[:,1]*1.06,-590,630); n=25; k=np.hanning(2*n+1); k/=k.sum(); r=np.stack([np.convolve(np.pad(q[:,i],n,'edge'),k,'valid') for i in(0,1)],1); return ts,r
def _go(t,rows):
    """camera keys (time, x, y, zoom, easing); the zoom moves evenly for the eye"""
    c=keys(t,[(a,(x,y,math.log(z)),*e) for a,x,y,z,*e in rows]); return c[0],c[1],math.exp(c[2])
def camera(S,t):
    """film time"""
    if t<=RUN: return camera0(S,t)
    lin=lambda u:u
    if t<CUT1: return _go(t,[(RUN,HX-200,HY+62,1.58),(12.15,-70,316,.598,smoother),(12.7,-60,318,.60,lin),(14.3,-22,324,.672,smooth),(15.4,-36,332,.69,smooth),(15.95,-90,350,.68,smooth),(17.0,-968,812,1.90,smoother),(17.75,-1122,802,2.06,smooth),(CUT1,-1134,794,2.12,lin)])          # with the little ones to the lower left corner
    if t<CUT2: return _go(t,[(CUT1,-100,-798,2.02),(19.45,330,-796,2.06,smooth),(CUT2,372,-794,2.10,lin)])                 # along the top with the tip
    return _go(t,[(CUT2,968,872,1.86),(21.0,880,908,2.04,smooth),(21.85,852,914,2.10,lin),(22.75,-10,0,.955,smoother),(23.7,-26,10,.98,smooth),(24.5,-40,20,1.0,lin),(25.6,-150,96,1.36,smoother),(OUT+2.,-150,96,1.40,lin),(REST+2.,0,PAGE_DY,.4655,smoother),(DUR,0,PAGE_DY,.4655)])          # down the right side, home to the seam, and out to the picture
def camera0(S,t):
    e=smoother; lin=lambda u:u
    if t<RUN: c=keys(t,[(0,W0),(.5,W0),(1.5,(HX-214,HY-22,1.16),e),(2.375,(HX-206,HY-26,1.18),lin),(3.125,(HX-92,HY-34,.98),e),(3.5,(HX-96,HY-34,.99),lin),(4.0,(HX-130,HY-50,1.06),e),(5.7,(HX-122,HY-8,1.25),lin),(6.6,(HX-116,HY-6,1.32),lin),(7.2,(HX-112,HY-4,1.36),smooth),(SHUT+.3,(HX-112,HY-4,1.36),lin),(8.5,(HX-119,HY-85,.86),e),(9.2,(HX-90,HY-150,.75),smooth),(9.95,(HX-190,HY+62,1.54),e),(RUN,(HX-200,HY+62,1.58),lin)])
    else:
        ts,r=S.ride; a=np.array([np.interp(t,ts,r[:,0]),np.interp(t,ts,r[:,1])]); u=smoother(prog(t,RUN,12.3)); c0=np.array([HX-200,HY+62]); z=lerp(math.log(1.58),math.log(.92),u); a=c0*(1-u)+a*u; c=(a[0],a[1],math.exp(z))
        if t>END-.6:
            u=smoother(prog(t,END-.6,PAINT+.5)); q=keys(t,[(PAINT,(0,-6,.93)),(22.6,(-40,20,1.0),smooth),(23.7,(-150,96,1.36),e),(OUT,(-150,96,1.40),lin),(REST,(0,PAGE_DY,.4655),e),(DUR,(0,PAGE_DY,.4655))]); c=(lerp(c[0],q[0],u),lerp(c[1],q[1],u),math.exp(lerp(math.log(c[2]),math.log(q[2]),u)))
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
for i in range(len(PRK)): HIT.append(_t); _t+=.125
LACED=HIT[-1]
def closing(t):
    """0 open .. 1 shut. Film time. Heave; heave, narrower; a slip back, a breath; then all of them, pose by pose, until it is shut (7.5)"""
    p=step(t)
    if p<HEAVE[0]: return .05*ramp(p,LACED-.5,HEAVE[0])
    return pick(p,[(5.875,.05),(6.0,.22),(6.125,.15),(6.25,.17),(6.375,.42),(6.5,.55),(6.625,.44),(6.75,.38),(6.875,.52),(7.0,.63),(7.125,.70),(7.25,.81),(7.375,.92),(SHUT,1.03),(SHUT+.125,.985)])
_OLD={6.5:6.375,6.625:6.5,6.75:6.5,6.875:6.625,7.0:6.625,7.125:6.625,7.25:6.625,7.375:6.625,7.5:6.75,7.625:6.875,7.75:7.0,7.875:7.125,8.0:7.25,8.125:7.5,8.25:7.625,8.375:7.75,8.5:7.875,8.625:8.25,8.75:8.375,8.875:8.625,9.0:8.75,9.125:9.0}; FP=0.
def oldp(p):
    """the acting between 6.5 and 9.25 keeps the numbers of the older, shorter pull: which of its poses is seen at film pose p. The five poses more come out of the quiet after it"""
    return _OLD.get(round(p*8)/8,p)
PICK=3.375; DAISY=HIT[15]                                    # the Marotte takes the daisy up as she runs past; it is sewn in at the 16th prick
def daisy(S,p,u,top):
    """the daisy the poet smelled in scene 8 is sewn into the seam: the stalk under the thread, the flower over it. s17's units"""
    g=pick(p,[(0,0.),(DAISY,1.16),(DAISY+.125,.93),(DAISY+.25,1.)])
    if g<=0: return
    x,y=S.C.fwd((106,138),u); r=lerp(-24,-4,u)+(pick(p,[(0,0),(DAISY,-16),(DAISY+.125,7),(DAISY+.25,-3),(DAISY+.375,0),(SNAP,14),(SNAP+.125,-9),(SNAP+.25,4),(SNAP+.375,0)])); fx=dict(shadow=.30,shadow_off=(3,5),shadow_blur=6) if not top else {}
    S.sprite('assets/cut/s18/daisy_top.png' if top else 'assets/cut/s18/daisy.png',x,y,w=112*g,anchor=(.617,.985),rot=r,**fx)
def pucker(t):
    """when the thread is pulled tight the seam also gets shorter, from the top: its first stitch ends well below the golden line"""
    p=step(t); return pick(p,[(0,0.),(SHUT-.125,.30),(SHUT,.80),(SHUT+.125,.70),(SHUT+.25,.76),(SHUT+.375,.90),(SHUT+.5,1.)])
def scar(t): return pick(step(t),[(0,0.),(SHUT,.72),(SHUT+.125,1.08),(SHUT+.25,1.)])
def crack(S,y): C=S.C.C; return float(np.interp(y,C.y,C.xc))+5*math.sin(y*.11)+3*math.sin(y*.31+1.)
def ends(S):
    """both ends of every stitch, in s17's units. After the pull: a scar, short uneven bars across the closed line, a little wider than it"""
    k=getattr(S,'scar',0.); Q=[S.C.fwd(q,S.cl) for q in PRK]; o=[]; n=len(Q)//2
    for j in range(n):
        a,b=Q[2*j],Q[2*j+1]
        if k>0: y=lerp(-150.,188.,j/(n-1))+rnds(-5,5,'sy',j); x=crack(S,y); d=rnds(-6,6,'st',j); a,b=[(lerp(q[0],v[0],k),lerp(q[1],v[1],k)) for q,v in((a,(x-19-11*rnd('sl',j),y+d)),(b,(x+19+11*rnd('sr',j),y-d)))]
        o.append((a,b))
    return o
def fold(S):
    """the closed skin under the scar: one thin line, and small folds that run out from every stitch"""
    from kit.page import _ribbons,_P
    ys=np.arange(-160.,209.,3.); u=np.linspace(0,1,len(ys)); C=np.array([(crack(S,float(y)),y) for y in ys]); so=_P(S)['soft']; k=min(1.,S.scar); dk,li=[],[]
    for j,(a,b) in enumerate(ends(S)):
        for i,(e,d) in enumerate(((a,-1),(b,1))):
            m=-1 if rnd('fs',j,i)<.5 else 1; an=m*(.10+.22*rnd('fa',j,i)); L=16+20*rnd('fl',j,i); v=np.linspace(0,1,9); x=e[0]+d*(3+L*v); y=e[1]+L*v*math.sin(an)+m*3*v*v; q=np.stack([x,y],1); w=6.5*np.sin(np.pi*(.12+.88*v))**.8; dk.append((q,w,0.)); li.append((q+[-1.,-3.],w*.8,0.))
    _ribbons(S,so,li,1.,0,.20*k,(1.,.97,.86)); _ribbons(S,so,dk,1.,0,.17*k,(.36,.20,.10)); _ribbons(S,so,[(C,(np.sin(np.pi*u)**.4)*5.+1.,0.)],1.,0,.42*k,(.32,.17,.10))
def loop(S):
    """from the last stitch round to the foot of the vine. s17's units"""
    s=tail(S); st=(S.V.stem[0]-[HX,HY])/F; x1=max(s[0]+50,st[0]+18); return [tuple(s),(lerp(s[0],x1,.52),s[1]+2),(lerp(s[0],x1,.90),s[1]+13),(x1,(s[1]+st[1])/2+2),(st[0]+4,st[1]-2)]
def tail(S): return ends(S)[-1][1] if getattr(S,'scar',0.)>0 else S.C.fwd(PRK[-1],S.cl)
class Pull:
    """where a point of the skin or of the thread goes: skin.py's Closing, then the pull along the seam"""
    def __init__(s,S,C): s.S=S; s.C=C
    def __getattr__(s,k): return getattr(s.C,k)
    def fwd(s,q,u): x,y=s.C.fwd(q,u); k=getattr(s.S,'puck',0.); return x*(1-.10*k)+3.*k,221-(221-y)*(1-.185*k)
def stitches(S,t,cl,p=None):
    """thread through the needle holes, in s17's units. Returns where the thread is now"""
    p=step(t) if p is None else p; u=cl; P=[S.C.fwd(q,u) for q in PRK]; n=sum(1 for h in HIT if p>=h); end=None; w=lerp(9.5,10.5,u)
    if n==0: return None
    if S.scar>0:          # pulled tight: the return threads lie under the skin, what is left is a scar
        E=ends(S); fold(S)
        for j,(a,b) in enumerate(E): [S.sprite(PA+'prick.png',x,y,w=25,rot=float(37*j+90*i)) for i,(x,y) in enumerate((a,b))]
        daisy(S,p,u,False)
        for j,(a,b) in enumerate(E): thread(S,[a,((a[0]+b[0])/2,(a[1]+b[1])/2+rnds(-2.5,2.5,'sm',j)),b],width=10.5,shadow=.42,lift=.8,fray=False,v0=j*.13)
        daisy(S,p,u,True); return E[-1][1]
    daisy(S,p,u,False)
    for i in range(n-1):
        a,b=np.array(P[i]),np.array(P[i+1]); d=b-a; s=(1-u)*(16+10*rnd('sg',i))*(1. if p<HEAVE[0] else .25) if i%2==0 else (1-u)*8; m=(a+b)/2+np.array([rnds(-3,3,'mx',i),s+rnds(-2,2,'my',i)]); q=(a-d*.05,m,b+d*.05); thread(S,[tuple(v) for v in q],width=w,shadow=.42,lift=lerp(2.4,.8,u) if i%2==0 else 1,fray=False,v0=i*.13)
    daisy(S,p,u,True); return P[n-1]
# ================================================================ the seated Fool
def pal(p,rows): return pick(p,rows)
GO=.125                                                                 # the first thing that moves
HOLD=(7.625,8.25)                                                        # the whole company looks at the closed seam: they are safe
def handto(p,r=None):
    """where the palm of his open right hand is, in s17's units. None: the hand does something else (holds the thread)"""
    if p<.25: return None
    if p<GEND:                                                             # two of them are really pulled out: the first rabbit, and last of all the green one who asks 'who, me?'
        return pick(p,[(.25,(-186,26)),(.375,(-122,84)),(.5,(-92,96)),(.625,(-84,92)),(.75,(-92,18)),(.875,(-126,-62)),(1.0,(-196,-46)),(1.125,(-258,44)),(1.25,(-112,60)),(1.375,(-84,82)),(1.5,(-96,6)),(1.625,(-128,-84)),(1.75,(-122,-78)),(1.875,(-104,52)),(2.0,(-84,78)),(2.125,(-98,-10)),(2.25,(-138,-98)),(2.375,(-132,-92)),(2.5,(-152,-112)),(2.625,(-150,-50)),(2.75,(-122,40)),(2.875,(-98,92)),(3.0,(-88,106)),(3.125,(-102,14)),(3.25,(-126,-104)),(3.375,(-136,-150)),(3.5,(-142,-146)),(3.625,(-236,-66)),(3.75,(-333,74)),(3.875,(-334,78))])          # and last of all the child from the wall of scene 4
    if p<7.375: return None
    if p<HOLD[1]: return pick(p,[(0,(-250,60)),(7.5,(-160,-60)),(HOLD[0],(-100,-92))])          # his hand lies on the closed seam
    q=(-318,168); r=p if r is None else r
    return pick(r,[(0,(-200,40)),(8.75,q),(9.75,(-322,160)),(10.0,(-296,70)),(10.125,(-292,62)),(10.25,(-300,96)),(10.375,(-286,104)),(10.625,(-286,98)),(10.875,q),(11.875,(-312,182))])
def handik(S,q,T):
    """turns shoulder and elbow so that the open palm lies on T"""
    P=S.N.F.p['sit','line']; M=S.N.F.solve('sit',q,S.pt_,s17.FX,s17.GY); a0=math.degrees(math.atan2(M['armR'][1,0],M['armR'][0,0])); sh=M['armR']@np.array([81.,70,1]); k=math.hypot(M['armR'][0,0],M['armR'][1,0]); u=np.array([107.,302.])*k; v=np.array([-15.,470.])*k; A,B=np.hypot(*u),np.hypot(*v)
    d=np.array(T,float)-sh[:2]; D=min(float(np.hypot(*d)),(A+B)*.998); D=max(D,abs(A-B)*1.02); th=math.atan2(d[1],d[0]); c=math.acos(clamp((A*A+D*D-B*B)/(2*A*D),-1,1)); w1=th+c; w1b=th-c; w1=w1 if math.sin(w1)*A+0*A>=math.sin(w1b)*A else w1b          # the elbow hangs
    e=np.array([math.cos(w1),math.sin(w1)])*A; g=np.array([math.cos(th),math.sin(th)])*D-e; w2=math.atan2(g[1],g[0])
    wa=math.degrees(w1-math.atan2(u[1],u[0])); wb=math.degrees(w2-math.atan2(v[1],v[0])); wrap=lambda x:(x+180)%360-180; q['armR']+=wrap(wa-a0); q['foreR']=wrap(wb-wa)+9
def foolact(p):
    """pose, swap(eyes brows mouth), crest c, lag"""
    b=s17.fool(28.875,28.875); q=dict(b['pose']); K=lambda k,rows:q.__setitem__(k,pick(p,rows)); e,br,m='right','up','smile'; c=1.; lag=0.
    if p<GO: return q,b['swap'],b['c'],b['lag'],(0,0,0)
    root=(0,0,0); bt=int(FP*8); B0=dict(q)
    REACH=dict(armL=30,foreL=6,armR=-46,foreR=-26,torso=4,neck=(6,4,4)); TAUT=dict(armL=20,foreL=-34,armR=-6,foreR=34,torso=1,neck=(4,2,8)); PULL=dict(armL=44,foreL=-4,armR=26,foreR=40,torso=-11,neck=(-4,-4,6)); SIT=dict(armL=-10,foreL=-40,armR=14,foreR=60,torso=-2,neck=(-3,0,8))
    def mix(A,B,u):
        for k in A: q[k]=tuple(lerp(a,b_,u) for a,b_ in zip(A[k],B[k])) if isinstance(A[k],tuple) else lerp(A[k],B[k],u)
    if p<GEND:
        mix(SIT,REACH,pick(p,[(GO,-.12),(.25,.6),(.375,1.08),(.5,1.)])); c=pick(p,[(GO,.8),(.25,1.2),(.375,1.)])+.05*(bt%2)*0; q['torso']=pick(p,[(GO,-1),(.25,5),(.375,9),(.75,3),(.875,-1),(1.0,-5),(1.125,-1),(1.25,6),(1.375,9),(1.5,3),(1.625,-4),(1.875,6),(2.0,9),(2.125,3),(2.25,-4),(2.5,-6),(2.625,0),(2.75,7),(2.875,9),(3.0,10),(3.125,3),(3.25,-4),(3.375,-7),(3.625,-3),(3.75,2)])
        q['neck']=pick(p,[(GO,(2,2,6)),(.375,(9,6,8)),(.75,(4,4,4)),(1.0,(-3,0,2)),(1.125,(5,2,8)),(1.25,(9,6,8)),(1.5,(4,4,4)),(1.625,(-4,0,2)),(1.875,(9,6,8)),(2.125,(4,4,4)),(2.25,(-5,0,2)),(2.625,(7,4,6)),(2.875,(9,6,8)),(3.125,(4,4,4)),(3.25,(-3,0,2)),(3.375,(-6,0,2)),(3.625,(2,2,6)),(3.75,(7,4,8))]); br='up'
        m=pick(p,[(GO,'smile'),(.75,'grin'),(1.0,'laugh'),(1.25,'smile'),(1.625,'laugh'),(1.875,'smile'),(2.25,'grin'),(2.5,'laugh'),(2.625,'o'),(3.125,'grin'),(3.375,'laugh'),(3.75,'smile')]); e=pick(p,[(GO,'right'),(1.125,'down'),(1.25,'right'),(3.625,'down')])
        if 2.6<p<2.9: e='wide'
        if p<.375: u=.42 if p<.25 else .82; q.update({k:tuple(lerp(a,b_,u) for a,b_ in zip(B0.get(k,(0,0,0)),q[k])) if isinstance(q[k],tuple) else lerp(B0.get(k,0.) if not isinstance(B0.get(k,0.),tuple) else B0[k][0],q[k],u) for k in REACH})          # the stretched arm comes home in poses, not at once
    elif p<HEAVE[0]-.2:
        mix(REACH,TAUT,pick(p,[(GEND,.5),(GEND+.125,1.05),(GEND+.25,1.)])); m='tongue'; br='angry' if p<4.2 else 'flat'; j=bt%2; q['armR']+=3*j; q['armL']+=-3*j; n=sum(1 for h in HIT if p>=h); y=PRK[max(0,n-1)][1]; e='up' if y<-140 and n>0 else 'right' if y<120 else 'down'; q['neck']=(4+y*.03,2,8+j*2); c=1.+.06*j
        e='right' if e=='up' else e
    elif p<DOWN:
        A=pick(p,[(0,.15),(HEAVE[0]-.125,-.25),(HEAVE[0],.6),(HEAVE[0]+.125,.75),(HEAVE[0]+.25,.55),(HEAVE[1]-.125,.2),(HEAVE[1],.85),(HEAVE[1]+.125,1.),(HEAVE[1]+.25,.8),(HEAVE[2]-.125,.25),(HEAVE[2],1.1),(SNAP,1.35),(SNAP+.125,1.5)]); A=pick(FP,[(6.875,.75),(7.0,1.1),(7.125,1.16),(7.25,1.28),(7.375,1.42)]) if 6.875<=FP<SHUT else A; mix(TAUT,PULL,A); m='tongue' if p<SNAP else 'o'; e='tight' if A>.5 and p<SNAP else 'right' if p<SNAP else 'wide'; br='wild' if p<SNAP else 'up'; c=1.-.12*A; q['neck']=(q['neck'][0]+(2 if bt%2 else -2)*(A>.6),q['neck'][1],q['neck'][2])
        if p>=SNAP: root=[(-9,-10,0),(-19,-22,-6)][min(1,round((p-SNAP)*8))]
    elif p<WOB:
        i=round((p-DOWN)*8); root=[(-22,-26,-4),(-20,-26,0),(-10,-14,-2),(3,-4,0)][i] if i<4 else (0,0,0); mix(PULL,SIT,pick(p,[(DOWN,.1),(DOWN+.25,.4),(DOWN+.5,1.)])); c=pick(p,[(DOWN,.5),(DOWN+.25,1.3),(DOWN+.375,.9),(DOWN+.5,1.)])
        e=pick(p,[(DOWN,'closed'),(DOWN+.375,'wide'),(DOWN+.75,'right'),(8.25,'left'),(8.625,'closed'),(8.75,'fwd'),(9.0,'closed'),(9.125,'fwd')]); m=pick(p,[(DOWN,'wobble'),(DOWN+.5,'laugh'),(7.95,'smile'),(8.4,'flat')]); br=pick(p,[(DOWN,'sad'),(DOWN+.375,'up'),(8.25,'calm'),(8.5,'sad')]); q['neck']=pick(p,[(DOWN,(8,0,2)),(DOWN+.375,(5,2,6)),(8.25,(-9,-4,6)),(8.75,(-2,0,8))])
        if 7.5<=p<HOLD[1]: e,m,br='right','smile','up'; q['torso']=4; q['neck']=(10,5,8); c=1.05          # one long quiet look at the closed seam
    else:
        q.update(SIT); v=p-WOB; e=pick(p,[(WOB,'down'),(9.5,'closed'),(9.625,'down'),(10.0,'wide'),(10.6,'right'),(11.,'happy')]); br='up'; m=pick(p,[(WOB,'flat'),(9.75,'o'),(10.375,'smile'),(10.75,'laugh')]); q['neck']=pick(p,[(WOB,(-3,0,12)),(9.75,(5,0,14)),(10.0,(-4,0,2)),(10.375,(6,2,12))]); q['torso']=pick(p,[(WOB,0),(9.75,4),(10.0,-7),(10.375,2)]); q['armR']=pick(p,[(WOB,14),(10.0,-10),(10.375,10)]); c=pick(p,[(WOB,1.),(9.75,.86),(10.0,1.25),(10.25,1.)])
    if p>=11.2:                                                        # settled: a loop of 4 seconds, looking about at all of it
        L=PC.L; q=dict(b['pose']); q.update(SIT); q.update(armR=-30+10*L(p,2),foreR=-30+14*L(p,2,.05),torso=1.5*L(p,1),neck=(pick(p%4,[(0,-7),(1.5,5),(2.75,-3)]),0,6)); u=p%4; e=pick(u,[(0,'left'),(.75,'happy'),(1.5,'right'),(2.625,'closed'),(2.75,'happy')]); br='up'; m=pick(u,[(0,'smile'),(.75,'laugh'),(2.0,'smile'),(2.75,'laugh')]); c=1.+.05*L(p,1)
    d=PC.L(p,1,.1) if p>11.2 else math.sin(p*5); q['earL']=-10+6*d; q['earR']=14-6*d; q['root']=root; return q,dict(eyes=e,brows=br,mouth=m),c,lag,root
def drawfool(S,t,p,fx):
    S.N.F.p=S.hands[int(p>=GO)]; q,sw,c,lag,_=foolact(p); r=step(S.r)
    if r>=11.0:          # he follows the golden line round the empty middle, then gathers himself
        q['neck']=pick(r,[(0,(3,0,6)),(11.125,(9,2,2)),(11.75,(4,0,4)),(11.875,(-6,0,14))]); q['torso']=pick(r,[(0,0),(11.125,3),(11.875,-12)]); q['root']=pick(r,[(0,(0,0,0)),(11.875,(0,0,14))]); sw=dict(eyes=pick(r,[(0,'left'),(11.25,'up'),(11.5,'right'),(11.75,'up'),(11.875,'down')]),brows='up',mouth=pick(r,[(0,'smile'),(11.25,'o'),(11.75,'smile')])); c=pick(r,[(0,1.),(11.25,1.2),(11.875,.8)])
    S.pt_=t; T=handto(p,r); give=T is not None
    if give: handik(S,q,T)
    M=S.N.F.draw('sit','col',q,t,head='front',c=c,lag=lag,swap=sw,fx=fx,zo=dict(armL=6.5) if p<GEND else {},x=s17.FX,y=s17.GY,hide=('foreR','handR','tasB') if give else ())
    if give: Q=M['armR']@mat(189,373,q['foreR']-9,1,1,220,70); S.sprite_m('assets/cut/fool/motley/foreR_open.png',Q,edge=.85,**fx); S.handM=Q; S.palm=Q@np.array([205.,540.,1.])          # the open hand: the gesture the angel made to him
    return M
# ================================================================ the Marotte: needle, then surfer, then friend. Page units
KMP=1156*s17.KM*F
def marotte(S,t,p,cl):
    """x,y,rot,squash,face"""
    hopy=lambda u:4*u*(1-u)
    if p<GO: return None
    if p<LACE:                                                         # hurries over behind the Fool, along the ground line, up to the first hole
        A=[(-1010,212),(-880,206),(-800,204),(-800,204),(-640,322),(-440,338),(-232,226),(-111,-231)]; T=[.375,.75,1.0,3.0,3.125,3.25,3.375,LACE]; i=max(0,min(6,int(np.searchsorted(T,p,'right'))-1)); u=clamp((p-T[i])/(T[i+1]-T[i])); a,b=A[i],A[i+1]
        if i==2: v=int(p*8)%4; up=1.0<p<1.6 or 2.6<p; x,y=w2p(*a); return x,y-(30 if v==1 and up else 0),(6 if p<2.4 else 9)+(4 if v>1 else 0),.9 if v==2 and up else 1.,pick(p,[(0,'delight'),(1.75,'happy'),(2.375,'curious'),(3.0,'delight')])          # she waits beside him and looks on
        x,y=w2p(lerp(a[0],b[0],u),lerp(a[1],b[1],u)); return x,y-60*hopy(u),-6+14*u,.86 if u<.1 else 1.06,'concentrate' if p>3. else 'happy'
    if p<LACED+.13:
        n=sum(1 for h in HIT if p>=h)-1; dn=abs(p-HIT[n])<.06; P=[S.C.fwd(v,cl) for v in PRK]
        if dn or n+1>=len(P): x,y=P[n]; x,y=w2p(x,y); return x,y+16,(-10 if n%2 else 10),.80,'concentrate' if n%4 else 'shock'
        a,b=P[n],P[n+1]; x,y=w2p((a[0]+b[0])/2,(a[1]+b[1])/2-60); return x,y,(14 if n%2==0 else -14),1.10,'concentrate'
    if p<WOB+.0:
        i=round((p-LACED-.125)*8); A=[(100,221),(40,262),(-60,276),(-160,252),(-222,234)]; j=min(4,i); x,y=w2p(*A[j]); lo=pick(p,[(0,0.),(7.25,1.),(8.5,0.)]); x+=26*lo; y+=108*lo; f=pick(p,[(0,'worry'),(HEAVE[0],'cruel'),(SNAP,'shock'),(DOWN+.25,'laugh'),(7.5,'happy'),(8.25,'smug'),(8.5,'calm'),(8.75,'blink'),(8.875,'calm')]); b=int(p*8)%2 if HEAVE[0]-.2<p<SNAP else 0
        return x,y-(12*b if j==4 else 22*(j%2)),(-4 if p<SNAP else pick(p,[(SNAP,-24),(SNAP+.25,-10),(DOWN+.25,4),(7.5,9),(8.25,-6),(8.75,3)])),1.05 if b else 1.,f
    k=S.k; V=S.V
    if p<RUN-.2: x,y=w2p(-222,234); i=round((p-WOB)*8); return x,y-(20*hopy(((p-10.)*2)%1) if p>10. else 0),pick(p,[(WOB,8),(9.75,14),(10.,-6)]),1.,pick(p,[(WOB,'curious'),(10.,'shock'),(10.25,'delight')])
    if p<END+.25:                                                      # rides the growing tip all the way round
        u=clamp((p-RUN+.2)/.5); i=min(len(V.stem)-9,int(k*V.G/6)); a=V.stem[i]; d=V.stem[min(len(V.stem)-1,i+7)]-V.stem[max(0,i-9)]; an=math.degrees(math.atan2(d[1],d[0])); lean=((an+180)%360-180); r=clamp(d[0]/120.,-1,1)*13+4*(int(p*8)%2); x,y=a[0],a[1]-8; x0,y0=w2p(-222,234); h=130*hopy(u) if u<1 else (14 if int(p*8)%3==0 else 0)
        return lerp(x0,x,u),lerp(y0,y,u)-h,r,1.08 if h else .96,pick(p%2,[(0,'delight'),(1.25,'laugh')])
    u=(p-END-.25)/MH
    if u<1: a=V.stem[-1]; b=(-690.,LY.by(-690)+16); v=u*4; return lerp(a[0],b[0],u),lerp(a[1],b[1],u)-190*hopy(v%1),-12+8*(int(v)%2),1.06 if .1<v%1<.9 else .85,'delight'
    return None
MH=1.
def carry(S,p):
    """the daisy under her red coil, from his knee to the seam. Page units"""
    if not PICK<=p<DAISY: return
    a=S.N.M.point(S.mm,'coil',122,60); S.sprite('assets/cut/s18/daisy.png',a[0]+4,a[1]+26,w=lerp(76,108,ramp(p,PICK,PICK+.375)),anchor=(.56,.62),rot=(18 if int(p*8)%2 else 34),shadow=.34,shadow_off=(4,6),shadow_blur=6)
class Nobody:
    def draw(s,*a,**k): return None
def drawmar(S,t,p,m,z=0):
    x,y,r,sq,f=m; H=KMP*lerp(1.,.76,ramp(p,RUN-.2,RUN+1.)); q=dangle(t,.8 if t<20 else .5,1.6) if t<END else dict(tasA=6*PC.L(p,1)); return S.N.M.draw(x,y,H,t=t,pose=q,face=f,flip=True,hide=('thread',),rot=r,squash=sq,seed=11,jitter=.6*F,shadow=.34,shadow_off=(4,6),shadow_blur=8,rim=.3)
# ================================================================ out of the hole. name, time, where they stand about (page units), hops from the landing
CROWD=[('rabbitA',.5,(-405,1040)),('oni',1.25,(640,996)),('halo',1.875,(-452,590)),('cat',2.5,(742,1050)),('cock',2.625,(1104,1052)),('dog',2.75,(1300,1046)),('rabbitB',2.625,(-520,1008)),('giant',2.75,(836,986)),('stocking',2.875,(HX+180,1002)),('laundry',2.875,(1204,1004)),('sulker',3.0,(1016,990)),('worrier',3.0,(926,1046)),('green',2.875,(812,560)),('whome',2.75,(-735,1040)),('sewer',2.625,(HX-160,1000))]
HELP=dict(rabbitA=(.5,1.25,.85),oni=(1.25,1.875,1.45),halo=(1.875,2.5,2.1))                       # who is pulled out by his hand: takes it, lets go, until when half in the hole
def inhole(k,p): return p<(HELP[k][2] if k in HELP else CP[k][0]+.24)
def helped(S,k,p,W):
    """hanging on his hand: the paw is where the palm is. x,y of the feet, rot, squash, pose, flip"""
    T0,T1,_=HELP[k]; h=W[3]; i=int(p*8)%2
    if k=='rabbitA': q=dict(armR=pick(p,[(0,4),(.75,-8),(1.0,10)]),legL=pick(p,[(0,-6),(.75,16),(.875,26),(1.0,-20),(1.125,0)]),legR=pick(p,[(0,6),(.75,-10),(.875,-22),(1.0,14),(1.125,0)]),earL=pick(p,[(0,10),(.75,22),(1.0,-14),(1.125,-4)]),earR=pick(p,[(0,8),(.75,18),(1.0,-10),(1.125,0)]),head=pick(p,[(0,-8),(1.0,4)])); part,px,py='armR',235,45; ro=pick(p,[(0,0),(.75,7),(.875,12),(1.0,-9),(1.125,0)])
    elif k=='oni': q=dict(head=pick(p,[(0,-9),(1.5,6),(1.625,-4),(1.75,3)]),legL=pick(p,[(0,-8),(1.5,22),(1.625,-14),(1.75,8)]),legR=pick(p,[(0,8),(1.5,-18),(1.625,16),(1.75,-10)]),sleeve=pick(p,[(0,10),(1.5,-26),(1.625,-12)]),jaw=pick(p,[(0,4),(1.625,0)])); part,px,py='robe',87,238; ro=pick(p,[(0,-4),(1.5,10),(1.625,-7),(1.75,-3)])
    else: w=pick(p,[(0,-16),(2.25,34),(2.375,44)]); q=dict(wingL=w,wingR=-w,tipL=w*.6,tipR=-w*.6,head=pick(p,[(0,6),(2.25,-4)])); part,px,py='head',170,392; ro=pick(p,[(0,5),(2.125,-6),(2.25,0)])
    P=S.cast.P[k]; fl=k=='rabbitA'; M=P.solve(0,0,h,q,flip=fl,rot=ro,jitter=0); a=P.point(M,part,px,py); o=dict(rabbitA=(16,16),oni=(4,4),halo=(8,-44))[k]          # he carries the winged head ON his hand, he does not touch the face
    return HX+S.palm[0]-a[0]+o[0],HY+S.palm[1]-a[1]+o[1],ro,1.,q,fl
CP={k:(t0,xy) for k,t0,xy in CROWD}
SIDE=dict(cat=70,oni=84,cock=-40,dog=62,rabbitB=-92,stocking=-14,worrier=88,laundry=-60,giant=84,sulker=4,green=66,halo=-76)
def outpath(k,p):
    """x,y,rot,squash,inside for somebody coming out; None before"""
    t0,(X,Y)=CP[k]; i=round((p-t0)*8)
    if i<0: return None
    if k in HELP:                                                          # let go: hops off to the left, behind him
        T1=HELP[k][1]
        if k=='halo': i=round((p-T1)*8)+1; u=ease_out(clamp(i/9),2.); return lerp(HX-130,X,u),lerp(HY-120,Y,u)-120*math.sin(3.14*u),-12*(1-u),1.,0
        xs,ys=dict(rabbitA=(150,1000),oni=(HX-40,HY+40))[k]; n=2; f=round((p-T1)*8)/4.+.25; j=int(f); u=f-j; g=-1 if k=='rabbitA' else 1
        if f>=n: return X,Y,0,[.88,1.04,1.][min(2,round((f-n)*4))],0
        return lerp(xs,X,f/n),lerp(ys,Y,f/n)-(110 if g<0 or j else 190)*4*u*(1-u),g*(-8+16*u),1.06 if u>.1 else .86,0
    d=1 if X>HX else -1; hx,hy=HX+SIDE.get(k,14*d),HY; fly=k in('green','halo')          # side by side out of the hole, never one on top of the other
    if i==0: return hx-14*d,hy+190,8*d,.94,1
    if i==1: return hx,hy+80,-6*d,1.08,1
    if fly: u=ease_out(clamp((i-1)/9),2.); return lerp(hx,X,u),lerp(hy+40,Y,u)-60*math.sin(3.14*u),10*d*(1-u),1.,0
    D=abs(X-hx); n=max(1,min(2,round(D/270))); m=n*4+1; v=i-2
    if v<4: u=(v+1)/4.; L0=D/n; return hx+d*L0*u,lerp(hy+40,Y,u)-165*4*u*(1-u)*(u<1),d*(-12+22*u),1.08 if u<1 else .82,0
    v-=4; j=v//4; f=(v%4+1)/4.
    if j<n-1: return hx+d*D/n*(1+j+f),Y-95*4*f*(1-f),d*(-7+14*f),1.05 if f<1 else .84,0
    w=v-4*(n-1); return X,Y,0,[.90,1.04,1.][w] if w<3 else 1.,0
def crowdface(k,p):
    """the awkward second. Blinks and glances, one at a time. Before it, for five poses, everybody looks at the closed seam"""
    if 7.5<=p<HOLD[1]: return dict(rabbitA='happy',rabbitB='happy',cat='happy',oni='happy',worrier='relief',giant='happy',sewer='happy',stocking='happy',laundry='happy',whome='happy',sulker='peek',cock='calm',dog='calm',green='left',halo='right').get(k,'calm')
    if k=='rabbitA' and p<2.: return pick(p,[(0,'shock'),(.875,'happy')])
    if k=='oni' and p<3.: return pick(p,[(0,'shock'),(1.625,'happy')])
    if k=='halo' and p<3.: return pick(p,[(0,'wide'),(2.25,'right'),(2.5,'fwd')])
    A=dict(oni=[(0,'happy'),(7.0,'shock'),(7.5,'happy'),(8.0,'left'),(8.5,'right'),(9.0,'calm')],cat=[(0,'happy'),(7.,'shock'),(7.5,'calm'),(8.375,'us'),(9.3,'shock')],rabbitA=[(0,'shock'),(3.0,'calm'),(7.,'front_shock'),(7.5,'front_happy'),(8.25,'front'),(8.625,'front_blink'),(8.75,'front'),(9.375,'calm')],rabbitB=[(0,'shock'),(3,'calm'),(8.125,'us'),(8.875,'blink'),(9.0,'us')],worrier=[(0,'shock'),(3.2,'worry'),(6.75,'shut'),(7.5,'peek'),(8.0,'relief'),(8.5,'worry')],giant=[(0,'shock'),(3,'shy'),(7,'shock'),(7.5,'happy'),(8.25,'shy')],sewer=[(0,'happy'),(3.0,'concentrate'),(SNAP,'shock'),(7.5,'happy'),(8.5,'worry')],stocking=[(0,'happy'),(3.0,'effort'),(SNAP,'shock'),(7.5,'happy'),(8.625,'worry')],laundry=[(0,'worry'),(3.,'tired'),(7,'shock'),(7.5,'happy'),(8.375,'tired')],whome=[(0,'shock'),(3,'innocent'),(7,'shock'),(7.5,'happy'),(8.25,'who'),(9.,'innocent')],sulker=[(0,'shock'),(3,'sulk'),(7.,'peek'),(7.5,'sulk')],cock=[(0,'shock'),(3,'calm'),(8.5,'us'),(9.2,'calm')],dog=[(0,'calm'),(8.2,'us'),(8.8,'blink'),(8.95,'us')],green=[(0,'fwd'),(3,'down'),(7.5,'left'),(8.5,'right'),(9.3,'down')],halo=[(0,'fwd'),(3,'down'),(7.6,'right'),(8.4,'blink'),(8.5,'right')]); r=A.get(k); return pick(p,r+REACT.get(k,[])) if r else 'calm'
# they are with him: the first leaf (9.95), the golden line (11), he stands in the picture (12.625), nobody there (14.125), his hand comes down to them (15), the leap (15.625), the landing (16)
REACT=dict(oni=[(9.75,'left'),(10.0,'shock'),(10.5,'happy'),(11.0,'up'),(14.25,'left'),(15.0,'happy'),(15.625,'up'),(16.0,'happy')],cat=[(10.125,'happy'),(10.875,'calm'),(11.25,'shock'),(12.0,'calm'),(12.75,'us'),(13.5,'calm'),(15.0,'happy'),(15.625,'shock'),(16.125,'happy')],rabbitA=[(9.875,'shock'),(10.375,'happy'),(11.125,'front_shock'),(11.75,'front'),(12.625,'shock'),(13.25,'calm'),(14.5,'front'),(15.0,'happy'),(15.5,'shock')],rabbitB=[(9.875,'shock'),(10.5,'happy'),(12.5,'shock'),(13.25,'calm'),(15.0,'happy'),(15.5,'shock')],worrier=[(9.75,'peek'),(10.0,'shut'),(10.25,'peek'),(10.5,'relief'),(12.5,'shock'),(13.25,'worry'),(15.125,'relief'),(15.625,'shut'),(16.125,'relief')],
 giant=[(10.0,'shock'),(10.5,'happy'),(11.25,'shy'),(12.625,'shock'),(13.25,'shy'),(14.25,'sad'),(15.0,'happy'),(15.625,'shock'),(16.0,'happy')],sewer=[(9.625,'worry'),(9.875,'shock'),(10.375,'happy'),(12.5,'shock'),(13.25,'worry'),(15.0,'happy'),(15.625,'shock'),(16.0,'happy')],stocking=[(9.75,'worry'),(10.0,'shock'),(10.5,'happy'),(12.625,'shock'),(13.25,'worry'),(15.0,'happy'),(15.625,'shock'),(16.125,'happy')],laundry=[(10.0,'shock'),(10.5,'happy'),(12.75,'shock'),(13.375,'tired'),(15.125,'happy'),(15.625,'shock'),(16.0,'happy')],whome=[(9.75,'who'),(10.0,'shock'),(10.5,'happy'),(11.25,'who'),(13.5,'innocent'),(15.0,'happy'),(15.5,'shock')],sulker=[(10.125,'peek'),(10.75,'sulk'),(12.75,'peek'),(14.25,'sulk'),(15.75,'shock'),(16.125,'happy')],cock=[(9.875,'shock'),(10.5,'happy'),(11.125,'calm'),(12.625,'shock'),(13.25,'calm'),(15.625,'shock'),(16.0,'happy')],dog=[(10.0,'shock'),(10.5,'happy'),(11.125,'calm'),(12.75,'us'),(13.5,'calm'),(15.625,'shock'),(16.0,'happy')],
 green=[(10.0,'wide'),(10.75,'left'),(11.0,'up'),(12.0,'left'),(12.5,'wide'),(13.0,'left'),(14.25,'down'),(15.0,'left'),(15.625,'wide')],halo=[(9.875,'wide'),(10.75,'right'),(11.0,'up'),(12.0,'right'),(12.5,'wide'),(13.0,'right'),(14.25,'down'),(15.0,'right')])
def drawcrowd(S,t,p,which,leave=None):
    C=S.cast; C.M.clear()
    for k,t0,(X,Y) in sorted(CROWD,key=lambda c:c[2][1]):
        if k not in which or p<t0-1e-6 or (leave is not None and p>=(AC.ROWS[k][0][0] if k in AC.ROWS else 17.75)-1e-6): continue
        hp=k in HELP and p<HELP[k][1]; x,y,r,sq,ins=outpath(k,p) if not hp else (0,0,0,1.,1); mv=p<t0+.9 or ins; W=PC.WHO[k]; q,_,kw=getattr(C,'p_'+k)(p,False); kw=dict(kw); kw.pop('rot',0); kw.pop('sq',0); fx={**PC.SH,**kw}; fl=(x>HX) if k not in('stocking','sewer') else {'stocking':0,'sewer':0}[k]
        if k in('laundry','worrier','cock','cat','dog','rabbitA','rabbitB'): fl=X>HX
        if k=='whome': fl=1
        if k in('elA',): fl=0
        if k in HELP and not hp and p<HELP[k][1]+(1. if k=='rabbitA' else 1.5): q=dm_hop(k,p) if k!='halo' else q; fl=k!='halo'          # they run the way they look
        elif hp: x,y,r,sq,q,fl=helped(S,k,p,W)
        elif mv and k not in('green','halo'): q=dm_hop(k,p); fl=(not fl) if k in('rabbitB','dog') else fl
        elif 7.5<=p<HOLD[1]: q={}
        else:
            q={a:(b*.35 if not isinstance(b,tuple) else (b[0]*.35,b[1]*.35,b[2]*.35,*b[3:])) for a,b in q.items()} if 7.7<p<WOB and k not in('green','halo') else q
        if k=='sewer' and 4.<p<SNAP+.4: h=heave(p); x=HX-160+66*S.cl+8*h; q=dict(torso=5*h,head=-4*h,foreR=-52,armR=-22-3*h,foreL=-34,armL=-6,tail=10*h); r=7*h; sq=1-.03*h
        if k=='stocking' and 2.9<p<SNAP+.4: h=heave(p); x=HX+180-66*S.cl-8*h; q=dict(head=5*h,arms=6*h,tail=-10*h); r=-8*h; sq=1-.03*h
        if k in('sewer','stocking') and SNAP<=p<7.75: i=round((p-SNAP)*8); s=1 if k=='sewer' else -1; r=s*[20,26,-6,-14,-10,-4,0,0][min(7,i)]; x=(HX-86 if s>0 else HX+106)-s*[-14,-6,18,36,46,52,54,56][min(7,i)]; y=Y-[0,8,14,4,0,0,0,0][min(7,i)]
        if k in('sewer','stocking') and p>=7.75: s=1 if k=='sewer' else -1; x=(HX-142 if s>0 else HX+162)
        if 14.5<=p<LEAP and k in('rabbitA','rabbitB','whome','sewer','stocking'):          # the ones by the snail turn round and look up at him
            q=dict(q,head=-19+2*math.sin(p*5),earL=-12,earR=-8) if k in('rabbitA','rabbitB') else dict(q,head=-14); fl=0 if k=='whome' else fl; y-=22*(p<14.625)
        if k not in('green','halo') and 9.8<p<17.: x,y,r,sq=start(k,p,x,y,r,sq)
        C.M[k]=C.P[k].draw(x,y,W[3],t=t,pose=q,face=crowdface(k,p),flip=bool(fl),rot=r,squash=sq,seed=sum(map(ord,k))%97,jitter=.5,**fx)
def start(k,p,x,y,r,sq):
    """a small start at the first leaf; and when he lands on the snail the branch throws them all up, the near ones first and highest"""
    u=p-(10.125 if abs(x-HX)>420 else 10.0); a=.6
    if p>15.: d=abs(x+215)/1500.; u=p-(SHELL+round(d*2.6)*.125); a=1.25-.5*d
    i=round(u*8); return (x,y,r,sq) if not 0<=i<4 else (x,y-a*(0,34,20,0)[i],r+a*(0,-5,4,0)[i]*(1 if x>HX else -1),1+a*(-.09,.07,.02,-.05)[i])
def heave(p): return pick(p,[(0,.25),(HEAVE[0],1.),(HEAVE[0]+.25,.4),(HEAVE[1],1.2),(HEAVE[1]+.25,.6),(HEAVE[2]-.125,.2),(HEAVE[2],1.5)])
def dm_hop(k,p): return PC.dm.hop(p,2.) if k in('rabbitA','rabbitB','cock') else dict(legL=14*math.sin(p*25),legR=-14*math.sin(p*25),armL=-20,tail=14*math.sin(p*20),wingL=10,head=-5)
# ================================================================
def setup(S):
    N=S.N=NS(S); N.F=s17.Fool.__new__(s17.Fool); f=N.F; f.S=S; A=s17.A; P=Puppet(S,A+'sit_col'); realarms(S,P); f.p={('sit','col'):P,('sit','line'):P}; from kit.hands import fists; P2=Puppet(S,A+'sit_col'); realarms(S,P2); fists(S,P2); S.hands={0:f.p,1:{('sit','col'):P2,('sit','line'):P2}}          # the new closed hands (director, 05:25) from the first move on; before it s17's last picture stands
    f.tear=None; f.crest={'col':S.tex(A+'crest_col.png')}; import json; f.org=np.array(json.load(open(A+'crest.json'))['org']); f.last=None
    N.W=s17.World(S); N.W.plate=S.tex('assets/plates/s17/vellum_gap.png'); S.brush18=S.tex('assets/cut/s18/brush_blue.png'); N.M=Puppet(S,A+'marotte'); c='assets/cut/cast/'; N.oni=Puppet(S,c+'oni'); N.eth=Puppet(S,c+'ethiopian_green'); N.rab=Puppet(S,c+'rabbit'); N.catarm=S.tex(c+'cat/armR.png'); N.wing=S.tex(c+'ethiopian_green/tipR.png'); N.claw=S.tex(c+'cock/legR.png')
    CH.setup(S); S.C=Pull(S,Closing(N.W.con)); S.V=LY.border(S); S.mg=MG.Margin(S); S.mgmar=S.mg.mar; S.mgfool=S.mg.fool; S.V.S=S; S.V.P=PC_pagekit(S); S.ride=_ride(S.V); S.cast=PC.Cast(S); timing(S); S.v2=VA.setup(S); [S.tex('assets/cut/s18/'+n) for n in('daisy.png','daisy_top.png')]; S.vel=S.tex(PA+'vellum.png'); S.wood=S.tex('assets/plates/s18/wood.jpg'); S.pen=S.tex('assets/cut/s18/pen.png'); q='assets/plates/s18/vellum_healed.png'; S.plain=S.tex(q) if os.path.exists(q) else S.N.W.plate
def realarms(S,P):
    """the seated one of s17 gets the arms he has in the whole film (docs/cast/FOOL.md, 01:24): fitted sleeve, gold cuff, the hand at the end of the arm"""
    m='../../fool/motley/'; r=json.load(open('assets/cut/fool/motley/rig.json'))['parts']; q=P.parts=copy.deepcopy(P.parts); g=lambda n,z,**k: q.__setitem__(n,dict({a:b for a,b in r[n].items() if a in('pivot','parent','at','scale','rest')},img=m+r[n]['img'],z=z,**k))
    q['armL'].update(img=m+r['armL']['img'],pivot=[265.,82.]); q['armR'].update(img=m+r['armR']['img'],pivot=[82.,71.]); g('foreL',9.6); g('handL',9.7); g('foreR',9.2); g('handR',9.4); g('tasA',9.5); g('tasB',9.1)
    for n in('armL','armR','foreL','handL','foreR','handR','tasA','tasB'): S.tex(os.path.join(P.dir,q[n]['img']))
def PC_pagekit(S):
    from kit import page as KP; return KP._P(S)
OFFSTAGE=21.95; LEAVE=dict(whome=15.875)          # inner time; film time
def timing(S):
    """everybody arrives when the vine has just reached their place"""
    V=S.V; C=S.cast; g=np.arange(len(V.stem))*6.
    pp=[(q['x'],q['y'],q['g']) for q in V.perches if q['kind']=='scroll']
    for k,W in PC.WHO.items():
        x,y=W[1],W[2]-W[3]*.4; d=[math.hypot(x-a,y-b) for a,b,_ in pp]; i=int(np.argmin(d)); G=pp[i][2]+40 if d[i]<150 else g[int(np.argmin(np.hypot(V.stem[:,0]-x,V.stem[:,1]-y)))]+260
        T=when(min(1.,G/V.G))+.35; src=CP[k][1] if k in CP else (rnds(1180,1520,k,'x'),rnds(1000,1120,k,'y')); kind=W[5][0]
        ax,ay=src[0]-W[1],src[1]-W[2]; L=math.hypot(ax,ay); n=max(2,min(8,round(L/230))); C.T[k]=round(T*8)/8.; C.dur[k]=round((min(1.75,.45+L/1500.))*8)/8.; PC.WHO[k]=(*W[:5],(kind,ax,ay,n))
    for k,W in PC.WHO.items(): PC.WHO[k]=(*W[:5],('slide',0,0,1)); C.dur[k]=.01; C.T[k]=OFFSTAGE          # whoever is not acted (acts18.py) sits down while we look at the picture: a surprise when we step back
    for k in list(C.T):
        if k not in PC.WHO: C.T[k]=OFFSTAGE
    C.T.update(rabbitA=14.5,rabbitB=14.5,whome=14.5,green=18.,halo=18.,cat=OFFSTAGE); PC.WHO['sun']=(*PC.WHO['sun'][:5],('bloom',0,0,1)); C.dur['sun']=.625; C.T['sun']=16.125+.625
    C.T['cards']=OFFSTAGE; C.T['line']=OFFSTAGE
    near=lambda x,y: int(np.argmin(np.hypot(V.stem[:260,0]-x,V.stem[:260,1]-y)))
    S.hang=[(q,when(g[near(q[1],q[2])]/V.G)+.25) for q in S.mg.rows if -640<q[1]<330 and q[3]>0]      # what scene 19 hangs on the branch opens as the thread passes
def skin(S,t,c,fig=None):
    l=lightof(t); n=l['night']; C=S.C; u=dict(cam=(c[0],c[1]),zoom=c[2],WH=(float(S.w),float(S.h)),H=(HX,HY),F=F,plate=S.N.W.plate,plain=S.plain,ytop=lerp(-900.,221-(221+243)*(1-.185),smooth(prog(t,SHUT+.25,9.))),heal=smooth(prog(t,SHUT,10.5)),sdf=S.N.W.sdf,sheet=S.vel,hasf=0,U=S.cl,night=n,tn=smooth(prog(t,1.0,3.2)),eg=1. if t>=4.5 else 0.,XL=C.xl,XR=C.xr,XC=C.xc,YA=C.ya,YB=C.yb,pool=tuple(map(float,l['pool'])),dark=tuple(l['dark']),warm=tuple(l['warm']),glow=tuple(map(float,l['glow'])) if t<9 else (0.,0.,1.,0.),relief=.9,far=.099*(1-smooth(prog(t,.4,2.))),gy=s17.GY,shk=1-smooth(prog(t,6.,8.5)))
    if fig is not None: u['fig']=fig['tex']; u['hasf']=1
    S.shader(SKIN,u)
def draw(S,t):
    """t: film time; the vine, the arrivals and everything after them run on warp(t)"""
    c=camera(S,t); S.r=t; S.k=grow(warp(step(t)),True); S.tv=warp(t); t=t-2. if t>=CUT2 else S.tv; p=step(t); S.cl=closing(t); S.puck=pucker(t); S.scar=scar(t); S.pin=smooth(prog(t,27.47,27.7)) if t>=WOB+2 else 1.; N=S.N; V=S.V; C=S.cast
    a=smooth(prog(t,9.,13.)); S.post.update(paper=lerp(.55,.18,a),vig=.35,bloom=lerp(.35,.55,a),expo=1.,sat=1.,contrast=1.)
    if t>=4.5: pagecam(S,c); S.sprite(S.wood,0,80,w=5200,shadow=0) if t<23.5 else S.mg.desk(1.); S.sprite(S.vel,0,PAGE_DY,w=3300,shadow=.55,shadow_off=(10,18),shadow_blur=30)
    global FP; FP=p
    if t<WOB+2: opening(S,t,oldp(p),c)
    if t>=WOB: later(S,t,p,c)
def opening(S,t,p,c):
    S.cc=c
    N=S.N; C=S.cast; pf=step(t); t17=29.+min(t,.45); p17=min(step(t17),29.375); fx=dict(shadow=.26,shadow_off=(4,6),shadow_blur=9,rim=.25)
    wcam(S,c); m0=s17.marotte(28.875); mar=marotte(S,t,p,S.cl)
    if mar and p<GO+.12: x,y=w2p(m0[0],m0[1]); mar=(lerp(x,mar[0],.5),lerp(y,mar[1],.5),lerp(m0[2],mar[2],.5),mar[3],mar[4])
    with S.group(keep=True) as U:
        M=drawfool(S,t,p,fx)
        if mar is None: x,y,r,sq,q,f,wh=m0; N.mM=N.M.draw(x,y,1156*s17.KM,t=t,pose=add(q,dangle(29.,.8,1.6)),face=f,flip=True,hide=('thread',),rot=r,squash=sq,seed=11,jitter=.6,shadow=.28,shadow_off=(4,6),shadow_blur=9,rim=.3)
        elif p<LACE: pagecam(S,c); drawmar(S,t,p,mar); wcam(S,c)          # she keeps the shadow on the skin that she has in scene 17
    skin(S,t,c,U if t<8.5 else None)
    if S.cl<.6 and p<3.8:
        if p<2.75: s17.others(Few(N,p),29.+t,29.+p)          # each face stays in the hole until it is pulled out
        if p<PICK: s17.daisy(N,29.+p)                     # it has lain at his knee since scene 17
        ins=[k for k,t0,_ in CROWD if t0<=p and inhole(k,p)]
        if ins or CH.IN0<=p<CH.OUTP:
            wcam(S,c)
            with S.group(keep=True) as mk: s17.hole_layer(S,N.W,0)
            pagecam(S,c)
            with S.group(keep=True) as g: drawcrowd(S,t,p,ins); CH.opening(S,p,HX,HY,True)
            S.layer(g,mask=mk['tex'])
    if t<4.0: wcam(S,c); N.W.fibres(29.+t,wind=.75+.25*s17.wind(29.+t),op=1-prog(t,3.4,4.))
    if S.cl<.5: wcam(S,c); N.W.dust(29.+t,1-prog(t,4.,6.5))
    pagecam(S,c); hand=('sewer','stocking'); drawcrowd(S,t,p,[k for k,t0,_ in CROWD if p>=t0 and not inhole(k,p) and k not in hand])
    if p<CH.SET: CH.opening(S,p,HX,HY,False)          # it hangs on his hand: behind the fingers
    wcam(S,c); mt=1.; S.layer(U,tint=(1.,.985,.945)); e=stitches(S,t,S.cl,p)
    if p>=CH.SET: pagecam(S,c); CH.opening(S,p,HX,HY,False); CH.line(S,pf,p,heave(p)) if pf<WOB else None; wcam(S,c)
    if 7.5<=p<HOLD[1]: S.sprite_m('assets/cut/fool/motley/foreR_open.png',S.handM,edge=.85,**fx)          # his hand lies ON the seam
    pagecam(S,c); drawcrowd(S,t,p,[k for k,t0,_ in CROWD if p>=t0 and not inhole(k,p) and k in hand])
    # the thread between the seam, the Fool's hands and the Marotte
    wcam(S,c); F_=N.F; P_=F_.p['sit','col']; h1,h2=(P_.point(M,n,*(o if p<GO else P_.parts[n]['pivot'])) for n,o in(('handL',(84,112)),('handR',(80,112)))); w=10.5
    if p<GO: taut(S,t17,N.M.point(N.mM,'coil',122,150),h1,h2)
    elif p<RUN-.2 or p<WOB: 
        if mar is not None and p<WOB: pagecam(S,c); S.mm=drawmar(S,t,p,mar); carry(S,p); a=S.N.M.point(S.mm,'coil',122,150); a=((a[0]-HX)/F,(a[1]-HY)/F); wcam(S,c); loose(S,t,p,a,h1,h2,e,w)
    if p<SNAP+.13:          # his fingers close over the thread
        wcam(S,c); P_=F_.p['sit','col']
        for n in('handL',)+(('handR',) if handto(p) is None else ()): S.sprite_m(os.path.join(P_.dir,P_.parts[n]['img']),M[n],edge=.62,tint=(1.,.985,.945),shadow=0)
    if 2.5<=t<WOB+2: pagecam(S,c); u=smoother(prog(t,2.5,3.75)); x,y=lerp(HX+22,HX+222,u),lerp(HY-80,HY-262,u)+9*math.sin(t*1.7); outsider(S,t-25.,x,y-60*math.sin(3.14*u),lerp(7,36,u),open=1.,opacity=lerp(.85,1,u))
class Few(NS):
    """s17's stage without those who are out already"""
    GONE=dict(rabbit=.5,cat=2.5,paw=2.5,cock=2.625,claw=2.625,wing2=2.625,dog=2.75,daisy=-1.,flake=-1.)
    def __init__(s,N,p): object.__setattr__(s,'_S',N); object.__setattr__(s,'_gone',[k for k,v in Few.GONE.items() if p>=v])
    def sprite(s,img,*a,**k):
        n=os.path.basename(str(img)).replace('bust_','')
        if not any(n.startswith(g) for g in s._gone): object.__getattribute__(s,'_S').sprite(img,*a,**k)
def taut(S,t,a,h1,h2):
    """the thread as s17 leaves it: from the stick to his left hand, across to the right one, and its loose end in the wind"""
    vib=15*math.exp(-(t-28.375)*7)*math.cos((t-28.375)*62); wv=s17.wind(t); P=[a]+[(lerp(a[0],h1[0],v),lerp(a[1],h1[1],v)+vib*math.sin(math.pi*v)) for v in(.17,.33,.5,.67,.83)]+[h1]+[(lerp(h1[0],h2[0],v),lerp(h1[1],h2[1],v)) for v in(.33,.66)]+[h2]
    thread(S,P+[(h2[0]+L*.98,h2[1]-10*L/90+(9+4*wv)*math.sin(L*.045-t*5.5)*L/110) for L in(24,48,72,96,120,146)],width=9.,shadow=.42)
def loose(S,t,p,a,h1,h2,e,w):
    mid=lambda q,r,s:((q[0]+r[0])/2,(q[1]+r[1])/2+s)
    if p<LACE: b=0.; n_=mid(a,h1,60-b*1.15); n_=(n_[0]-b*.95,n_[1])          # swings round behind his cap, not across his face
    if LACE<=p<GEND: thread(S,[e,mid(e,a,18),a],width=w,shadow=.4,fray=False); q=S.C.fwd(PRK[0],S.cl); thread(S,[h1,mid(h1,(-330,186),16),(-330,186),(-230,120),q],width=w,fray=False); return          # one hand is still with the child, the thread runs past it
    if .25<=p<GEND: thread(S,[a,n_,h1,(h1[0]+26,h1[1]+44),(h1[0]+14+8*math.sin(p*9),h1[1]+92)],width=w); return          # his other hand is open, for them
    if p<LACE: thread(S,[a,n_,h1,mid(h1,h2,16),h2,(h2[0]+40,h2[1]-6+6*math.sin(p*9)),(h2[0]+84,h2[1]+10)],width=w); return
    if p<=LACED+.13: thread(S,[e,mid(e,a,18),a],width=w,shadow=.4,fray=False); q=PRK[0]; thread(S,[h1,mid(h1,h2,20),h2,mid(h2,S.C.fwd(q,S.cl),34*(p<3.6)),S.C.fwd(q,S.cl)],width=w,fray=False); return
    s=tail(S)
    if p<SNAP+.13: q=(s[0]-70,s[1]+18); j=3*(int(p*8)%2)*(heave(p)>.9); thread(S,[s,q,mid(q,h2,10+j),h2,mid(h2,h1,-j),h1,(h1[0]-60,h1[1]+30),(h1[0]-96,h1[1]+66)],width=w); return
    pagecam(S,S.cc); sprout(S,t,p); wcam(S,S.cc)          # let go: the end drops on the skin, just where the vine will start
def sprout(S,t,p):
    """the loose end lifts its head, looks round, trembles, and puts out a leaf. Then a second one. Page units"""
    V=S.V; s=w2p(*tail(S)); A=pick(p,[(WOB,0.),(9.375,.10),(9.5,.03),(9.625,.42),(9.75,.70),(9.875,.86),(10.0,1.0),(RUN,.45),(RUN+.125,.12),(RUN+.25,0.)]); q=math.sin(p*9.)*(.16 if p<9.95 else .05); n=36; st=V.stem[:n]
    a=math.atan2(*(st[-1]-st[-4])[::-1]); a=a if a>0 else a+TAU; P=[st[-1]]; L=215.; m=30; an=a
    for i in range(m): u=(i+1)/m; an=a+A*(1.72*smooth(clamp((u-.08)/.45))-1.05*smooth(clamp((u-.58)/.42)))+q*u*math.sin(u*4+p*6); P.append(P[-1]+L/m*np.array([math.cos(an),math.sin(an)]))
    dr=1-clamp((p-SNAP-.13)/.5); P=[v+np.array([0,-120*dr*(i/m)+7*dr*math.sin(p*9+i*.7)]) for i,v in enumerate(P)]
    ex,ey=P[-1]
    if p<RUN+.375: ex,ey,ea=thread(S,([w2p(*v) for v in loop(S)] if p>=SNAP+.13 else [s])+[tuple(v) for v in st[9:]]+[tuple(v) for v in P[1:]],width=10.5,shadow=.42,lift=1+2*A,fray=p<9.95,smoothing=True)
    N=names('leaf'); d=math.degrees(an); mid=P[17]
    away=1-ramp(step(S.r),UP,UP+.25); g=lambda t0:away*pick(p,[(0,0.),(t0,.45),(t0+.125,1.18),(t0+.25,.94),(t0+.375,1.)]); rows=[]; sw=3*math.sin(p*5)
    if g(9.95): rows.append((N[LEAF[0]],ex,ey,d+6+sw+(16 if p<10.07 else 0),150*g(9.95)))
    if g(10.3): rows.append((N[LEAF[1]],mid[0],mid[1],-28-sw,120*g(10.3),True))
    if g(10.5): rows.append((names('bud')[0],P[9][0],P[9][1],-128+sw,64*g(10.5)))
    if rows: leaves(S,rows,shadow=.4,glint=.4)
LEAF=(2,3); TAU=2*math.pi
def later(S,t,p,c):
    N=S.N; V=S.V; C=S.cast; pagecam(S,c); k=S.k; pv=prog(S.tv,20.6,23.1)
    if t>=WOB+2: skin(S,t,c)
    if pv>0: valley(S,t,p,c,pv); pagecam(S,c)
    frame(S,0,0,1,k=ramp(step(S.r),*LINE)); seated=S.r>=SEAT
    if p>=RUN: AC.bent(V,S.r,lambda: vines(S,V,k))
    wcam(S,c)
    if t>=WOB+2: stitches(S,t,S.cl)
    st=(V.stem[0]-[HX,HY])/F
    if p>=RUN: seam(S)
    pagecam(S,c)
    if t>=WOB+2:
        if not seated: snail(S,S.r)
        if step(S.r)<UP: wcam(S,c); drawfool(S,t,p,dict(shadow=.40,shadow_off=(4,6),shadow_blur=9,rim=.25)); pagecam(S,c)
        drawcrowd(S,S.r,step(S.r),list(CP),leave=p)
    C.draw(S,t,p=p,skip=[q for q in AC.ROWS if AC.acting(q,S.r)]) if t>=WOB+1 else None
    AC.draw(S,S.r)
    if p>=RUN and not seated:
        rows=[(q[0],q[1],q[2],q[3]+14*(1-u)*math.sin(p*20),q[4]*back_out(u),*q[5:]) for q,T0 in S.hang for u in[clamp((p-T0)/.5)] if u>0]
        if rows: leaves(S,rows,shadow=.25,off=(3,6),glint=.3)
    if not seated and t>=WOB+2: choice(S,t,S.r)
    if seated: S.mg.fool=LookUp(S.mgfool,t); S.mg.mar=S.mgmar if step(S.tv)>=END+.25+MH else Nobody(); S.mg.draw(t-OLD,veil=0.,light=smooth(prog(t,27.4,27.95))); S.mg.glow(t-OLD)          # the pinhole of scene 19 only starts to shine when we step back
    if S.r>=18.25: CH.home(S,S.r-DUR)
    m=marotte(S,S.tv,step(S.tv),S.cl); r_=step(S.r)
    if m and 14.5<=r_<LEAP: m=(m[0],m[1]-(26 if r_<14.625 else 0),m[2]+15,1.06 if r_<14.625 else 1.,'curious' if r_<15. else 'delight')          # she looks up at him
    if m and p<RUN: drawmar(S,t,p,m)
    if p<13.: sprout(S,t,p)
    if m and p>=RUN: drawmar(S,S.tv,step(S.tv),m)
    if S.r<17.: CH.line(S,step(S.r),step(S.r))
    pagecam(S,c); HP.draw(S,S.mgfool,S.brush18,step(S.r))          # the Fool's own brush frees the golden poet
BIG=960.; SMALL=510.
class LookUp:
    """scene 19's Fool, but in the last wide shot he puts his head back and looks up at the picture, from 27.75 to 29.75"""
    OLD='292,432' in open('scenes/s19/margin.py',encoding='utf-8').read()          # where the brush was held before he had his real forearms
    def __init__(s,P,t): s.P=P; s.p=step(t); s.on=25.75<=s.p<27.75
    def __getattr__(s,k): return getattr(s.P,k)
    def draw(s,x,y,h,pose=None,face='calm',swap=None,**k):
        if s.on: pose={**pose,'head':(pick(s.p,[(0,12),(25.875,25),(26.0,22),(27.5,24),(27.625,14)])+1.5*math.sin(s.p*1.9),0,0),'crest':-14.,'torso':(-6,0,0)}; face=pick(s.p,[(0,'wonder'),(26.75,'blink'),(26.875,'delight')]); swap=dict(eyes='up',brows='up') if face!='blink' else {}
        M=s.P.draw(x,y,h,pose=pose,face=face,swap=swap or {},**k)
        if s.OLD and 'handL' in M: M=dict(M); a=s.P.parts['handL']['at']; M['foreL']=M['foreL']@mat(a[0]-292,a[1]-432)          # the brush goes into the hand
        return M
CRAWL=(10.875,13.625,-930.,-205.,9)
def snail(S,r):
    """the snail of scene 19 comes crawling along the branch, behind the others, and stops on its spot; it looks up at him; he lands on it"""
    g=S.mg; by=lambda v:float(LY.by(v)); p=step(r); a,b,x0,x1,n=CRAWL; q=clamp((p-a)/(b-a))*n; i=math.floor(q); f=q-i; x=x0+(x1-x0)*(i+(0. if f<.35 else smooth((f-.35)/.65)))/n if q<n else x1; mv=p<b
    k=pick(p,[(0,0.),(SHELL,1.),(SHELL+.125,-.2),(SHELL+.25,.1),(SHELL+.375,.5),(SHELL+.5,0.)])
    po=MG.dm.snail_crawl(p-a,n/(b-a)) if mv else dict(shell=(0,0,46*k),foot=(0,0,0,1.02+.03*k,1-.10*k),neck=(pick(p,[(0,0),(14.5,-7),(14.625,-13),(SHELL,4)])+2*math.sin(p*1.7),0,20*k),eyeL=6*math.sin(p*2.1),eyeR=-5*math.sin(p*1.6+1),feelL=10*math.sin(p*3),feelR=-9*math.sin(p*2.6))
    M=g.snail.draw(x,by(x)+7,208,t=r,pose=po,face=pick(p,[(0,'calm'),(13.75,'blink'),(13.875,'calm'),(14.5,'us'),(15.0,'happy'),(SHELL,'shock'),(SHELL+.25,'happy')]),flip=True,seed=1,rot=math.degrees(math.atan2(by(x+60)-by(x-60),120))*.8,shadow=.40,shadow_off=(4,7),shadow_blur=9,rim=.35)
    for i,q in enumerate([(330,560),(470,300),(735,190),(790,400),(1010,250),(1250,420),(1370,590)]): S.sprite_m(g.dab[i%4],M['shell']@mat(q[0],q[1],i*47,.62,.62,130,130),opacity=.96)
# the choice, pose by pose. He faces left when flip is 0. t | x y height rot squash flip | torso head(deg,mirror) crest | armL foreL armR foreR | legL shinL legR shinR | face, swap
ACT=[(12.0,(-88,1074,1060,0,.80,0),(-12,12,-14),(4,-26,-12,-30),(44,-88,54,-94),'curious',dict(eyes='up')),          # he gets up
 (12.125,(-84,1030,1055,0,.95,0),(-7,10,-6),(26,10,-30,-24),(18,-42,28,-52),'curious',dict(eyes='up')),
 (12.25,(-62,1012,1050,3,1.02,0),(5,2,4),(64,40,-60,-34),(98,-96,-2,-4),'concentrate',{}),                        # one leg high over the line
 (12.375,(-14,838,1015,-4,1.05,0),(-9,8,12),(112,26,-28,-62),(100,-92,-26,-34),'concentrate',{}),                   # that foot stands on the line, the other pushes off
 (12.5,(34,650,990,-3,1.05,0),(-3,8,-14),(108,20,-46,-46),(44,-58,-24,-62),'happy',{}),                            # up
 (IN,(56,562,BIG,0,.87,0),(-9,-4,14),(46,30,-54,-40),(30,-56,14,-50),'shock',{}),
 (12.75,(56,552,BIG,0,1.03,0),(2,6,-8),(22,14,-26,-16),(-9,-3,10,-5),'shock',{}),
 (12.875,(56,552,BIG,0,1.,0),(-3,2,4),(98,146,-14,-8),(-10,-4,14,-12),'wonder',dict(eyes='left')),                 # nobody on this side
 (13.0,(56,552,BIG,0,1.,0),(-6,-1,8),(103,146,-20,-10),(-8,-6,18,-18),'wonder',dict(eyes='left')),
 (13.25,(56,552,BIG,0,1.,0),(4,13,-2),(100,146,-16,-8),(-10,-4,14,-12),'wonder',dict(eyes='up')),
 (13.5,(56,552,BIG,0,1.,0),(3,7,6),(14,8,-98,-146),(-12,8,10,4),'wonder',dict(eyes='right')),                   # nobody on that side
 (13.625,(56,552,BIG,0,1.,0),(6,10,-4),(20,10,-103,-146),(-16,14,8,6),'wonder',dict(eyes='right')),
 (13.875,(56,552,BIG,0,1.,0),(-3,-4,2),(16,8,-100,-146),(-12,8,10,4),'wonder',dict(eyes='up')),
 (14.125,(56,552,BIG,0,1.,0),(-1,6,4),(30,74,-24,-70),(-12,8,10,4),'calm',dict(eyes='fwd',mouth='flat',brows='sad')),
 (14.5,(58,552,BIG,0,1.,0),(-6,-12,-10),(12,8,-20,-10),(-8,-6,16,-18),'curious',dict(eyes='down')),                # and down there?
 (14.625,(62,559,BIG,-5,1.,0),(-13,-15,-14),(12,6,-30,-14),(8,-20,34,-50),'curious',dict(eyes='down',mouth='o')),
 (15.0,(62,559,BIG,-5,1.,0),(-14,-12,-8),(42,8,-34,-20),(8,-20,36,-54),'happy',dict(eyes='down')),
 (15.375,(66,582,BIG,0,.93,0),(-16,4,-4),(-8,-14,-58,-30),(24,-48,34,-58),'laugh',dict(eyes='fwd',brows='up')),
 (15.5,(70,612,BIG,4,.84,0),(-20,8,10),(-26,-24,-76,-34),(40,-78,46,-82),'laugh',dict(eyes='fwd',brows='up')),
 (LEAP,(0,440,830,-14,1.08,0),(-5,10,-16),(104,8,-66,-52),(92,-86,-40,-30),'laugh',dict(eyes='fwd',brows='up')),
 (15.75,(-90,420,720,-8,1.05,0),(-4,4,-6),(86,14,-88,-40),(84,-66,-46,-50),'laugh',dict(eyes='fwd',brows='up')),
 (15.875,(-170,610,610,-2,1.04,0),(-3,-8,14),(118,16,-104,-24),(58,-44,-22,-52),'laugh',dict(eyes='down',brows='up')),
 (SHELL,(-215,866,SMALL,3,.78,0),(-10,-6,16),(66,46,-70,-46),(30,-56,16,-50),'shock',{}),
 (16.125,(-215,830,SMALL,-3,1.06,0),(3,8,-8),(100,24,-40,-52),(-6,-4,9,-6),'delight',{}),
 (16.25,(-215,830,SMALL,0,1.,1),(2,6,4),(104,30,-34,-58),(-6,-4,9,-6),'delight',{}),
 (16.375,(-362,820,SMALL,-8,1.08,1),(3,6,-10),(90,30,-60,-20),(48,-56,18,-44),'delight',{})]
def choice(S,t,r):
    """film time r. The golden line has closed round the empty middle. He gets up, steps over the line and stands on it: the best place on the page is his. He looks round, one way, the other way: nobody, nothing. The star has slipped out to a place in the margin; he looks after it and down over the line: there is the snail, looking up. He smiles, holds out his hand, crouches, leaps, gets as small as the others, and has a place"""
    p=step(r); x0,y0=HX+222,HY-262; u=smoother(prog(r,13.5,14.375)); g=pick(p,[(0,0.),(14.0,.5),(14.125,1.12),(14.25,.96),(14.375,1.)])
    if g>0: S.sprite(S.mg.ini,95.,692.,w=248*g,shadow=.35,shadow_off=(3,5),shadow_blur=8)
    if p>=UP:
        (x,y,H,ro,sq,fl),(to,hd,cr),(aL,fL,aR,fR),(lL,sL,lR,sR),fc,sw=[a[1:] for a in ACT if p>=a[0]-1e-6][-1]; b=int(p*8)%2; j=1.2*b*(12.8<p<15.3)
        if p<12.3: VA.zonec.ground(S,x,1012,330,18,.34)
        if IN<=p<LEAP: VA.zonec.ground(S,x-(4 if not fl else -4),549,int(250 if sq>.95 else 300),13,.34)
        q=dict(torso=(to,0,0),head=(hd+j*.6,0,0),armL=(aL+2*j,0,0),armR=(aR-2*j,0,0),foreLo=(fL,0,0),foreRo=(fR,0,0),legL=(lL,0,0),shinL=(sL,0,0),legR=(lR,0,0),shinR=(sR,0,0),crest=cr)
        S.mgfool.draw(x,y,H,t=r,pose=add(q,dangle(r,.9)),face=fc,swap=sw,show=('openL','openR'),flip=bool(fl),seed=11,rot=ro,squash=sq,shadow=.42,shadow_off=(5,8),shadow_blur=10,rim=.35)
    outsider(S,t-25.,lerp(x0,95.,u),lerp(y0,692.,u)+9*math.sin(t*1.7)*(1-u)-40*math.sin(3.14*u),lerp(36,56,u),open=1.)
def seam(S):
    """the bit of thread from the last stitch to the foot of the vine. s17's units"""
    V=S.V; thread(S,loop(S)+[tuple((V.stem[9]-[HX,HY])/F)],width=10.5,shadow=.42,fray=False)          # one round loop, and the thread is the vine
def vines(S,V,k):
    K_=PC_pagekit(S); old=K_['atlas']; K_['atlas']=S.tex('assets/cut/s18/atlas18.png')          # leafedge.py: no scissor edges
    with S.group(keep=True) as gr: V.draw(k,red=0.,glint=.40,shadow=.10,sat=.86)
    K_['atlas']=old
    S.layer(gr,opacity=.87)          # as one sheet, so that no stem shows through a leaf
    from kit.page import _ribbons,_P
    g=k*V.G; red=900.; O=np.zeros(2)
    if g/V.G>.955:                                                       # the ring closes: the green end tapers and slips under the loop of the red thread
        e=np.array(V.stem[-1]); u=clamp((k-.955)/.04); a=S.C.fwd(PRK[-1],S.cl); q=resample_([e+(26,1.5),e,e+(-14,-2),(484,1025),(468,1014)])[:max(3,int(40*u))]; _ribbons(S,PA+'stem_green.png',[(q,np.linspace(8.7,5.,len(q))*1.45,.3)],1.,opacity=.92)
    n=min(len(V.stem),int(min(g,red)/6)+1)
    if n>2: P=V.stem[:n]; u=np.arange(n)*6./red; w=9.3*np.clip((1.-u)/.45,0,1)**.7*1.12*np.clip((g-np.arange(n)*6.)/40.,.3,1)*np.clip(.42+np.arange(n)*6./150.,0,1); _ribbons(S,_P(S)['soft'],[(P,w*1.9,0.)],1.,0,.30,(.16,.05,.05),off=(2.2,4.5)); _ribbons(S,PA+'silk.png',[(P,w*1.45,0.)],1.)
def resample_(P):
    from kit.page import resample
    return resample(P,1.6)
def fullpage(S,t,margin=True,c=(0.,float(PAGE_DY),1.)):
    """the finished page alone, for handover.py and for anybody who wants it alive: all movements loop in 4 seconds. t goes on from the end of the scene: DUR+0, DUR+1/8 ..."""
    t=t-(DUR-OLD); p=step(t); tf=t; S.cl=closing(20.); S.puck=1.; S.scar=1.; S.pin=1.; S.cast.T.update({k:-99. for k in S.cast.T}); pagecam(S,c); S.sprite(S.vel,0,PAGE_DY,w=3300,shadow=0); skin(S,28.,c); pagecam(S,c); frame(S,0,0,1); valley(S,t,p,c,1.,(1.,.3)); pagecam(S,c); vines(S,S.V,1.); wcam(S,c); stitches(S,28.,S.cl); seam(S); pagecam(S,c); S.cast.draw(S,t,p=p)
    if margin: S.mg.mar=S.mgmar; S.mg.fool=getattr(S,'mgfool',S.mg.fool); S.mg.draw(0.,veil=0.); CH.home(S,tf-OLD); S.mg.glow(0.)
def valley(S,t,p,c,pv,poet=None):
    k,u=poet or (ramp(p,FLESH-.125,FLESH+.75),keys(p,[(SNIFF,0),(SNIFF+.125,-.25),(SNIFF+.375,1.),(SNIFF+1.,1.08),(SNIFF+1.375,.35)]))
    S.blots=[] if poet else HP.blots(step(S.r))
    with S.group(keep=True) as g: VA.draw(S.v2,t,VA.acts(S.v2,k,u))
    if pv<1:
        with S.group(keep=True) as h: S.shader(PAINTIN,dict(pic=g['tex'],pen=S.pen,tau=pv))
        g=h
    pagecam(S,c); S.layer_sprite(g,0,0,w=1920)
PAINTIN='''
uniform sampler2D pic,pen; uniform float tau;      // pen: the under-drawing, made by pen.py
// an unseen hand: ten broad strokes, back and forth from the top down. tm = when the brush gets to p
float tm(vec2 p){ float A=1.7778; vec2 q=p+vec2(0.,.055*p.x)+.030*vec2(0.,fbm(p*1.7+3.)-.5)*2.; float v=(1.06-q.y)*.5*9.4; float best=9.; for(int j=-1;j<=1;j++){ float id=floor(v)+float(j); if(id<0.) continue; float f=(v-id-.5); float h=hash12(vec2(id,4.7)); float d=mod(id,2.)<.5?1.:-1.; float br=vnoise(vec2(p.x*2.2+id*7.,p.y*70.)); float u=(q.x*d/A+1.)*.5; float hw=.60+.10*(vnoise(vec2(p.x*5.+id*3.,id))-.5)+.05*(br-.5); float t=id*.0655+u*.24+.02*h+.030*f*f*4.+.022*br; t+=smoothstep(hw,hw+.03,abs(f))*9.; best=min(best,t); } return best; }
vec3 tap(vec2 u){ return texture(pic,u).rgb; }
// flat colour with firm edges, the way a picture is laid in: the calmest of four quarters round each point
vec3 lay(vec2 u,float r){ vec2 e=r/vec2(1920.,1080.); vec3 m=vec3(0); float bv=9.; for(int k=0;k<4;k++){ vec2 s=vec2(k%2==0?-1.:1.,k<2?-1.:1.); vec3 a=vec3(0),b=vec3(0); for(int i=0;i<3;i++)for(int j=0;j<3;j++){ vec3 c=tap(u+s*vec2(float(i),float(j))*.5*e); a+=c; b+=c*c; } a/=9.; b=b/9.-a*a; float w=b.r+b.g+b.b; if(w<bv){ bv=w; m=a; } } return m; }
vec4 image(vec2 p){ vec2 u=p/vec2(R.x/R.y,1.)*.5+.5; vec3 c=tap(u); float t=tm(p); float a=tau*1.17-.02; float ink=texture(pen,vec2(u.x,1.-u.y)).r;
 vec3 w=lay(u+.0035*(vec2(fbm(p*7.),fbm(p*7.+5.))-.5),19.); float br=vnoise(vec2(p.x*2.6,p.y*95.)); w*=(.93+.14*br)*(1.-.38*ink);
 float td=.62*(1.-p.y)*.5+.14*fbm(p*3.); float d0=a-(td-.12)*1.,d1=a-t-.02,d2=a-(t+.19+.05*fbm(p*5.)); float k0=smoothstep(0.,.05,d0),k1=smoothstep(0.,.010,d1),k2=smoothstep(0.,.09,d2); float pool=exp(-pow((d1-.008)/.008,2.)); w*=1.-.30*pool*(.5+.5*br);
 vec3 o=mix(vec3(.30,.17,.10),mix(w,c,k2),k1); float al=mix(ink*k0*.85,mix(.93-.10*br*(1.-k2),1.,k2),k1); return vec4(o,al); }
'''
