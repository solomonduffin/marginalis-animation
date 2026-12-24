"""s17 THE BLANK PAGE, version 2 (after the first critique). 33.25 s. Out of the hole; the page is empty; he is alone; the bell. See NOTES.md
 Inside this file everything counts in the old s17 units (the Fool sits at x=-470 on the line y=212). page units (kit/page.py, docs/TEAR.md) = these + (-170,+160).
 Beyond the end draw(S,t) goes on holding the last picture: s18 may start from it."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fig17 import *
from fig17 import A,K,KM,FX,GY
from kit.motion import clamp,smooth,smoother
from kit import tear as TR
import kit.puppet as _kp, kit.engine as _ke
DUR=33.25; OX,OY=170.,-160.          # page (0,0) in s17 units
TX,TY,RT=OX+0.,OY+80.,370.           # the tear
# ================================================================ timing
WIDE=3.6; DAISY=7.0; LAND=8.75; SEE=9.25; CR=10.75; OUT=13.0; LET=13.875; BACKHAND=14.75; SIGH=15.75
BELL1=17.75; BELL2=18.75; HEAR=18.875; ROUND=19.25; HOP1=19.75; HOP2=20.5; FALL=21.125; RISE=22.0; HAPPY=22.5; LEAP=23.375; TOUCH=23.875; CRY=24.375; PAWS=29.5; HEADS=30.25; LOOK=31.25
B_=TOUCH-21.125          # the hug keeps its old poses: old time = new time - B_
def P_(x,y,z): return (x+OX,y+OY,math.log(z))
CA=P_(-190,100,1.05); CB=P_(-590,110,1.75); CC=P_(-728,140,1.45); W0=(TX,TY,math.log(.4655)); IN=(TX,TY,math.log(9.5))
def camera(t):
    """x, y, zoom (s17 units). It moves only while he keeps his face"""
    lin=lambda u:u
    k=keys(t,[(.1,IN),(WIDE,W0,lambda u:1-(1-u)**1.75),(4.6,W0),(6.2,CA,smoother),(7.25,CA),(9.0,CB,smoother),(15.0,CB),(16.75,CC,smoother),(24.375,CC),(25.9,(-526.,-15.,math.log(1.66)),smoother),(28.125,(-532.,-16.,math.log(1.74)),lin),(29.25,CA,smoother),(60,CA)]); return k[0],k[1],math.exp(k[2])
def near(t): return smooth((camera(t)[2]-1.02)/.62)
def ember(t): return keys(t,[(0,.25),(14.25,.25),(17.0,.13),(19.5,.13),(24.5,.25),(60,.25)])          # the tear burns low; lower still when the crown is gone
def mood(t):
    """evening light. It gets darker for the white flower and once more when the crown is gone; the warmth comes back with the Marotte"""
    w=ramp(t,19.5,24.25); g=ramp(t,23.6,26.1); d=.45*ramp(t,6.,8.3)+.45*ramp(t,14.4,17.)-.9*ramp(t,18.9,22.5); far=1-ramp(t,4.6,6.4)
    return dict(dark=(.46-.13*d+.03*w+.10*far,.340-.097*d+.02*w+.12*far,.215-.055*d+.13*far),warm=(1.21-.33*d+.05*w,1.03-.285*d,.86-.28*d),pool=(-360+30*d-20*w+420*far,-60-30*far,930-130*d+60*w+700*far,600-80*d+20*w+420*far),glow=(-480,20,430,.55*g*(1-.62*near(t))))
def wind(t): return .6*math.sin(t*1.25)+.4*noise1(t*1.9,4)
# ================================================================ poses: move, arrive, hold
def go(p,B,n0=3):
    """B: [(t,value) or (t,value,poses)]. The value (number or tuple) is reached in so many poses after t, with a small wind-up, and then stands"""
    i=max([k for k,b in enumerate(B) if p>=b[0]-1e-6] or [0]); b=B[i][1]; a=B[i-1][1] if i else b; n=B[i][2] if len(B[i])>2 else n0; k=round((p-B[i][0])*8)+1; u=1. if i==0 or k>=n else k/n; e=1. if u>=1 else -.10 if k==1 and n>=3 else u*u*(3-2*u)
    return tuple(x+(y-x)*e for x,y in zip(a,b)) if isinstance(b,tuple) else a+(b-a)*e
SAD=dict(eyes='left',brows='sad',mouth='frown'); SHOCK=dict(eyes='wide',brows='up',mouth='o'); JOY=dict(eyes='fwd',brows='up',mouth='smile'); CRYS=dict(eyes='tight',brows='sad',mouth='smile'); CALM=dict(eyes='left',brows='up',mouth='smirk')
_F=None
def tau(t): return ramp(t,TOUCH,TOUCH+2.9,-.05,1.16,lambda u:u**.92)
HUGS=[(0,(954,1654,-10)),(TOUCH+.125,(960,1650,-10)),(TOUCH+.375,(962,1650,-10))]          # where her stick stands against his chest (card pixels, lean)
def lapstick(p): return pick(p,HUGS)
def curl(p): return 0. if p<TOUCH+.25 else go(p,[(0,0.),(TOUCH+.25,-13.,4),(25.25,-16.,4),(26.375,-12.5,4),(27.25,-16.,5),(28.25,-11.,5),(29.375,-6.,4),(LOOK,0.,3)])          # his back rounds over the little one: the squeeze, a breath, once more
def hold(p):
    cx,cy,ro=lapstick(p); o=fool(p,p); M=_F.solve('emb',o['pose'],p); P=_F.pt(M,'emb','torso',cx,cy); return P[0],P[1],ro+math.degrees(math.atan2(M['torso'][1,0],M['torso'][0,0]))
def grip(q,p,arm,d):
    cx,cy,ro=lapstick(p); a=math.radians(ro); M=_F.solve('emb',q,p); _F.reach(q,p,arm,_F.pt(M,'emb','torso',cx+d*math.sin(a),cy-d*math.cos(a)),ro+math.degrees(math.atan2(M['torso'][1,0],M['torso'][0,0])))
def at(q,p,fr,xy): return _F.pt(_F.solve('emb',q,p),'emb',fr,*xy)
def turned(o,q,p):
    """the arms of the turned view: both hands on his knees; the near one takes the crown by its rim, holds it before him, holds it out over the tear, opens. Targets in card pixels of the drawing that looks to the left"""
    R=lambda arm,T,st=None:_F.reach(q,p,arm,T,st,'turn',True); at_=lambda fr,xy:_F.pt(_F.solve('turn',q,p,flip=True),'turn',fr,*xy); R('foreRo',at_('seat',(716,1772))); far=('armR','foreRo'); KNEE=(846,1716)
    o['held']=CR+.625<=p<LET; o['worn']=o['crown']=p<CR+.625
    if not CR<=p<BACKHAND+.375: R('foreLo',at_('seat',KNEE)); o['arms']=far+('armL','foreLo'); return
    o['zo']=dict(armL=15.,foreL=16.6,foreLo=16.6,crown=16.65,handL=16.7)
    if p<CR+.25: R('foreLo',at_('torso',[(700,1230),(800,850)][round((p-CR)*8)])); o['arms']=far+('armL','foreLo')
    elif p<LET:
        W=_F.solve('turn',q,p,flip=True)
        if p<CR+.625: _F.tilt=0; _F.out=False; T=tuple((crownworn(W)@np.array([*RIM_,1.]))[:2])          # the hand is on the crown: one held pose
        else: x,y,_F.tilt=go(p,[(0,(926,590,-7)),(CR+.75,(632,1006,12),3),(OUT,(330,980,16),4)]); _F.out=p>=OUT+.25; T=at_('torso',(x,y))
        R('foreL',T,8); o['arms']=far+('armL','foreL','handL')
    else: R('foreLo',at_('torso',go(p,[(0,(330,1010)),(LET,(322,1030),1),(BACKHAND,(640,1420),2)]))); o['arms']=far+('armL','foreLo')
def fool(p,t):
    """everything about the Fool at pose time p"""
    br=math.sin(p*1.5); dr=wind(p)
    if p<SEE:                                              # his back; the head hangs
        q=dict(BACK0); q['torso']=1.5+.35*br; q['neck']=(4+.6*math.sin(p*1.5-.6),0,26+1.4*br); q['tasBL']=24+5*dr; q['tasS2']=(-16-4*dr,-6,2,TS,TS); q['earBL']=-30+2*dr; q['armL']=(2,2,8); q['armR']=(-2,-2,8)
        return dict(view='back',head='hood',c=-.08,lag=0.,cflip=False,crown=True,worn=False,held=False,zo={},up=False,arms=None,flip=False,swap={},pose=q)
    if p<ROUND:
        hear=go(p,[(0,0.),(HEAR,1.,3)])
        q=dict(torso=go(p,[(0,-3.),(SEE,7.,4),(CR,0.,2),(CR+.625,3.,3),(OUT,13.,4),(BACKHAND,8.,3),(SIGH,11.,5),(HEAR,-1.,3)])+.4*br,neck=go(p,[(0,(6.,2.,0.)),(SEE,(-22.,-11.,33.),4),(CR,(-3.,-2.,11.),2),(CR+.625,(-9.,-6.,12.),3),(OUT,(-9.,-9.,12.),4),(BACKHAND,(-22.,-11.,33.),4),(SIGH,(-25.,-12.,38.),5),(HEAR,(6.,2.,-2.),3)]),earL=-10+2*dr,earR=14)
        o=dict(view='turn',head='front',c=-.08,lag=0.,cflip=False,crown=False,worn=False,held=False,zo={},up=False,arms=None,flip=True,swap=dict(SHOCK if p>=HEAR else SAD),pose=q); turned(o,q,p)
        if p>=BELL1+.125: o['c'],o['lag']=pick(p,[(BELL1,(.30,.35)),(BELL1+.25,(.78,.40)),(BELL1+.375,(1.14,.05)),(BELL1+.5,(1.04,-.16)),(BELL1+.625,(1.,0)),(BELL2+.125,(1.16,-.1)),(BELL2+.25,(1.,0.))])          # the cock hears it first
        return o
    q=dict({k:v for k,v in SIT0.items() if k[:3] not in('arm','for')}); hug=p>=TOUCH; done=p>=LOOK; swap=SHOCK if p<HAPPY else JOY if p<CRY else CRYS if p<LOOK else CALM
    o=dict(view='emb',head='front',c=1.,lag=0.,cflip=False,crown=False,worn=False,held=False,zo={},up=False,flip=False,swap=dict(swap),pose=q)
    q['torso']=pick(p,[(0,7),(ROUND+.125,4),(ROUND+.25,-3)]) if p<HOP1 else go(p,[(0,-3.),(HAPPY,4.,3),(LEAP,-4.,3),(TOUCH,8.,1),(TOUCH+.125,12.,1),(TOUCH+.25,-7.,1),(TOUCH+.375,-5.,1),(LOOK,-1.,3)]); q['torso']+=.5*br
    if p<ROUND+.375: q['seat']=pick(p,[(0,(0,0,3,.74,.985)),(ROUND+.125,(0,0,0,.90,1.)),(ROUND+.25,(0,0,0,1.,1.))])          # he comes round: narrow first, then broad
    q['neck']=pick(p,[(0,(9,5,14)),(ROUND+.125,(4,2,6)),(ROUND+.25,(-5,-4,5))]) if p<HOP1 else go(p,[(0,(-5.,-4.,5.)),(HAPPY,(1.,0.,-1.),3),(LEAP,(-6.,-6.,2.),2),(TOUCH,(7.,6.,-4.),1),(TOUCH+.125,(4.,2.,2.),1),(TOUCH+.25,(-14.,-28.,28.),2),(25.25,(-17.,-37.,35.),4),(26.375,(-13.,-30.,30.),4),(27.25,(-17.,-36.,34.),5),(28.25,(-13.,-30.,29.),5)])
    if done: q['neck']=pick(p,[(0,(-4,-8,14)),(LOOK+.125,(0,6,10,-1,1)),(LOOK+.25,(3,14,2,-1,1))]); o['cflip']=p>=LOOK+.125          # he turns his head to the tear
    o['c'],o['lag']=pick(p,[(0,(.72,.4)),(ROUND+.125,(1.2,-.25)),(ROUND+.25,(1.1,.1)),(ROUND+.375,(1.,0)),(HAPPY+.125,(1.12,-.1)),(HAPPY+.375,(1.,0)),(TOUCH,(1.25,.3)),(TOUCH+.125,(.8,-.3)),(TOUCH+.375,(.95,0)),(LOOK,(.8,.2)),(LOOK+.125,(1.15,-.2)),(LOOK+.25,(1.,0))])
    # the arms last, when chest and seat are known
    if not hug:
        o['arms']=('armL','foreLo','armR','foreRo','flank')
        if p<HAPPY: _F.reach(q,p,'foreLo',at(q,p,'seat',(612,1846))); _F.reach(q,p,'foreRo',at(q,p,'seat',(1676,1838)))
        else:
            L=[(236,1300),(262,1010),(256,850)] if p<LEAP else [(262,960),(330,1150),(470,1330),(470,1330)]; Rr=[(2030,1290),(2016,1010),(2010,850)] if p<LEAP else [(1990,960),(1880,1060),(1690,1090),(1500,1150)]; i=round((p-(HAPPY if p<LEAP else LEAP))*8)
            _F.reach(q,p,'foreLo',at(q,p,'torso',L[min(i,len(L)-1)])); _F.reach(q,p,'foreRo',at(q,p,'torso',Rr[min(i,len(Rr)-1)]))
        return o
    o['tear']=True; near_=TOUCH+.125<=p<LOOK; o['arms']=('hugL','hugF','flank')+(('hugR','hugT') if near_ else ('armR','foreRo')); q['hugT']=pick(p,[(0,0),(25.625,-5),(25.75,-10),(25.875,-13),(26.125,-6),(26.25,0),(27.,-5),(27.125,-11),(27.25,-13),(27.5,-6),(27.625,0)])          # her head is stroked, twice
    grip(q,p,'foreL',128)
    if not near_: _F.reach(q,p,'foreRo',at(q,p,'torso',(1190,1250)) if p<LOOK else at(q,p,'seat',(1676,1838)) if p>=LOOK+.25 else at(q,p,'torso',(1700,1300) if p>=LOOK+.125 else (1420,1220)))
    return o
def marotte(p):
    """x,y,rot,squash,pose,face,where. One feeling: she has come for him"""
    if p<HOP1: return None
    x=y=r=0.; sq=1.; q={}; f='worry'; wh='ground'; X1,X2=-1110.,-960.
    def hop(t0,x0,x1,h,n=4):
        i=round((p-t0)*8)
        if i<=0: return x0,0,-9,.86
        if i<=n: v=(i-.35)/n; return lerp(x0,x1,v),-h*hopy(v),lerp(-7,9,v),1.07
        return x1,0,(6 if i==n+1 else 2),(.84 if i==n+1 else 1.)
    if p<HOP2: x,y,r,sq=hop(HOP1,-1290,X1,86)
    elif p<FALL: x,y,r,sq=hop(HOP2,X1,X2,92)
    elif p<RISE+.5:                                        # over it goes, slowly; lies; gets up
        i=round((p-FALL)*8); j=round((p-RISE)*8); r=[10,24,48,92][min(i,3)] if j<0 else [88,60,26,-10][min(j,3)]; r=88 if j<0 and i==4 else r; x=X2+(18 if r>80 else 10); y=-7 if i==4 else -14 if j in(1,2) else 0; q=dict(head=[0,-8,-14,8][min(i,3)] if j<0 else [-14,-16,-6,4][min(j,3)]); f='shock' if j<0 and i>=2 else 'worry'
    elif p<LEAP: x=X2; f='delight'; r=-10 if p>=LEAP-.125 else 0; sq=.80 if p>=LEAP-.125 else 1.; q=dict(head=-8)
    elif p<TOUCH: i=min(3,round((p-LEAP)*8)); u=[.18,.43,.66,.86][i]; X,Y,_=hold(TOUCH); x=lerp(X2,X,u); y=lerp(0,Y-GY,u)-168*hopy(u); r=[20,22,2,-22][i]; sq=[1.12,1.05,1.0,1.03][i]; q=dict(head=[-10,-14,2,16][i]); f='delight'
    else:
        wh='lap'; x,Y,r=hold(p); y=Y-GY; f='happy' if p<LOOK else 'calm'; q=dict(head=pick(p,[(0,-14),(TOUCH+.125,10),(TOUCH+.25,4),(LOOK,8)]))
    return x,y+GY,r,sq,q,f,wh
# ================================================================ the crown falls; the daisy
def crownfall(p):
    """dx,dy,turn,size,shade,opacity from where his hand let it go: it tips over the torn edge and gets small in the dark"""
    i=round((p-LET)*8); T=[(10,6,8,1,1),(36,24,26,1,1),(68,48,50,.97,.97),(102,78,78,.90,.90),(136,108,108,.80,.80),(168,134,140,.69,.66),(198,154,172,.57,.51),(224,168,204,.44,.37),(246,176,236,.32,.24),(262,178,266,.21,.13)]
    return T[i] if 0<=i<len(T) else None
DPATH=[(120,-52,.34),(96,-92,.46),(62,-128,.60),(22,-156,.74),(-20,-172,.88),(-62,-172,1.),(-100,-154,1.),(-128,-120,1.),(-138,-78,1.),(-132,-34,1.),(-146,10,1.),(-176,50,1.),(-206,90,1.),(-216,142,1.),(-206,194,1.)]          # where the flower's head is, pose by pose; light as a feather
def daisy(S,p):
    """the poet's daisy (scene 8) comes up out of the tear and lies down at his knee. It stays there: s18 sews it into the seam"""
    if p<DAISY: return
    n=len(DPATH)-1; i=min(n,round((p-DAISY)*8)); x,y,k=DPATH[i]; r=[-30,-22,-10,4,18,26,20,2,-18,-30,-14,10,8,-30,-76][i]; w=1.+.10*(ramp(p,14.,17.)-ramp(p,19.5,22.)); on=p>=LAND; k2=k>=1.
    S.sprite(A+'others/daisy.png',x,y,h=164*(.45+.55*k),rot=r,anchor=(.366,.157),tint=(1.22*w,1.19*w,1.14*w),shadow=.55*k2,shadow_off=(4,6) if on else (12,18),shadow_blur=6 if on else 11,edge=.6 if on else .25*k2)
# ================================================================ the small ones along the torn edge (page units)
def rim_(f,out=0.): a=math.radians(f); m=(float(TR.rho(a))+out)*RT; return -m*math.sin(a),80+m*math.cos(a)          # a point of the torn edge; f as in T.edge(f)
#    name     f    height  x of the feet, y of the feet, looks left, face, pose
FOLK=[('cat',40,400,-172,606,True,'shock',dict(head=4),('armR','drum')),('dog',-38,390,208,640,True,'shock',dict(head=5),('armR',)),('worrier',14,300,-60,584,True,'worry',dict(head=-6),()),('oni',-12,390,84,634,False,'shock',dict(head=-6),('hand',)),('rabbit',66,360,-268,500,True,'front_shock',dict(earL=-28,earR=26),('armR',)),('cock',-64,330,316,424,True,'shock',dict(head=-4),('lamp',))]
CC_='assets/cut/cast/'
#    picture, the way the fingers point in it (degrees), the wrist in it (fraction), height, f, tilt, mirrored
LIMBS=[(CC_+'rabbit/armR.png',-50,(.70,.40),104,73,0,False),(CC_+'rabbit/armR.png',-50,(.70,.40),100,55,10,False),(CC_+'cat/armR.png',-34,(.70,.38),112,42,-8,False),(CC_+'cat/armR.png',-34,(.70,.38),108,29,8,False),(CC_+'worrier/armR.png',101,(.20,.84),150,17,0,False),(CC_+'oni/hand.png',-116,(.48,.40),96,-2,0,False),(CC_+'oni/hand.png',-116,(.48,.40),96,-19,0,False),(A+'others/claw.png',62,(.36,.62),118,-58,0,False),(A+'others/claw.png',62,(.36,.62),112,-72,0,False)]
VIO='''
uniform sampler2D g; uniform vec2 cam; uniform float zoom,front; vec4 image(vec2 p){ vec2 uv=p/vec2(R.x/R.y,1.)*.5+.5; vec4 c=texture(g,uv); if(c.a<.003) return vec4(0.); vec3 x=c.rgb/c.a; vec2 w=cam+vec2(p.x,-p.y)*540./zoom; vec2 e=w-vec2(0.,80.); float d=length(e)/370.; vec2 n=normalize(e)*vec2(1.,-1.)/vec2(1920.,1080.)*zoom;
 float in_=smoothstep(1.02,.80,d), u=smoothstep(190.,430.,w.y); vec3 V=vec3(.60,.26,1.); float r=1.-texture(g,uv-vec2(0.,5.*zoom/1080.)).a; float l=dot(x,vec3(.33));
 vec3 y=x*mix(vec3(.98,.93,.92),vec3(.70,.60,.92),in_); y+=V*(x*.9+.05)*in_*(.12+.46*u); y=mix(y,V*vec3(1.5,1.7,1.25),r*in_*.42); float a=c.a; if(front>.5) a*=smoothstep(.74,.92,d); return vec4(y,a); }'''
def edge_folk(S,p,T,front):
    """frightened, not frightening: they hold on to the torn edge and look at him. front=False: heads and shoulders, called from inside tear() so that the edge hides the rest; front=True: the paws over the edge"""
    cx,cy,_,zm,_=S.cam; duck=go(p,[(0,0.),(LOOK+.375,20.,2)]); tr=lambda sd,a=1.2:rnds(-a,a,sd,p,'folk')
    with S.group(keep=True) as g:
        if front:
            for i,(img,deg,an,h,f,tilt,fl) in enumerate(LIMBS):
                k=back_out(clamp((p-PAWS-.125*(i%2)+.125)/.375),1.2) if p>=PAWS+.125*(i%2) else 0.
                if k<=0: continue
                x,y=rim_(f,-.30*(1-k)+.012); o=math.degrees(math.atan2(y-80,x)); S.sprite(img,x+tr(i,.6),y+tr(i+20,.6),h=h,rot=o-deg+tilt,anchor=an,edge=.8,shadow=.45,shadow_off=(5,9),shadow_blur=7)
        else:
            for i,(n,f,h,x,y,fl,face,q,no) in enumerate(FOLK):
                k=back_out(clamp((p-HEADS-.125*(i%3)+.125)/.5),1.) if p>=HEADS+.125*(i%3) else 0.
                if k<=0: continue
                S.folk[n].draw(x+tr(i+40),y+190*(1-k)+duck+tr(i+60,.8),h,t=p,pose=q,face=face,flip=fl,seed=30+i,jitter=.8,rim=.1,hide=no)
    S.shader(VIO,dict(g=g['tex'],cam=(cx,cy),zoom=zm,front=float(front)))
# ================================================================ the page
BORD='assets/plates/tear/border.png'; BORD17='assets/plates/s17/border17.png'; _BORDER0=TR._border
GLOW='uniform vec2 cam; uniform float zoom; uniform vec4 glow; vec4 image(vec2 p){ vec2 w=cam+vec2(p.x,-p.y)*540./zoom; return vec4(1.+glow.w*exp(-pow(length((w-glow.xy)/vec2(glow.z,glow.z*.72)),2.))*vec3(.30,.20,.09),1.); }'
def pagecam(S,t): cx,cy,zm=camera(t); S.camera(cx-OX,cy-OY,0,zm)          # the same picture, counted in page units
def owncam(S,t): cx,cy,zm=camera(t); S.camera(cx,cy,0,zm)
def border(S,u):
    """the rags of the border. u 0: the leaves are gone where the Marotte hops in (bake_border.py); 1: the common border of kit/tear.py, for the cut to s18; between: a mixture, in one texture that is written again"""
    n=round(u*12)
    if n in(0,12): return S.tex(BORD if n else BORD17)
    if not hasattr(S,'_b17'):
        A,B=[np.array(_ke._premul_file(os.path.join(_ke.ROOT,f))) for f in(BORD17,BORD)]; t=S._gl.texture((A.shape[1],A.shape[0]),4,A.tobytes()); t.anisotropy=8.; t.repeat_x=t.repeat_y=False; S._b17=[t,A.astype(np.int32),B.astype(np.int32),0]
    t,A,B,k=S._b17
    if k!=n: t.write(((A*(12-n)+B*n+6)//12).astype(np.uint8).tobytes()); S._b17[3]=n
    t.build_mipmaps(); return t
def skin(S,t,fig=None):
    """the page after it burst (kit/tear.py), the tear, the light, the shadows of fig (a kept group with whatever stands on the page), the small ones behind the edge. Returns the Tear, in page units"""
    p=step(t); kn=near(t); m=mood(t); gl=m.pop('glow'); px,py,pw,ph=m.pop('pool'); pagecam(S,t); full=ramp(t,28.25,29.1)
    TR._border=lambda S_: border(S_,full)          # one pass of page_after() in a picture, never two: the second one left flames in a layer of the pool, and they flickered at the left edge
    try: T=TR.page_after(S,t,fig,glow=ember,pool=(px-OX,py-OY,pw,ph),soft=17.-7.*kn,soff=(13.+3.*kn,9.+5.*kn),relief=.9-.35*(1-ramp(t,4.6,6.4)),between=(lambda: edge_folk(S,p,None,False)) if p>=PAWS else None,**m)
    finally: TR._border=_BORDER0
    owncam(S,t)
    if gl[3]>0: cx,cy,_,zm,_=S.cam; S.shader(GLOW,dict(cam=(cx,cy),zoom=zm,glow=tuple(map(float,gl))),blend='mul')
    return T
# ================================================================ drawing
def setup(S):
    S.F=globals()['_F']=Fool(S); S.M=Puppet(S,A+'marotte'); S.folk={r[0]:Puppet(S,CC_+r[0]) for r in FOLK}
def people(S,t,p):
    """the Fool, the Marotte, the falling crown: a kept group"""
    cx,cy,zm=camera(t); o=fool(p,t); m=marotte(p); view=o['view']; kw=dict(head=o['head'],c=o['c'],lag=o['lag'],cflip=o['cflip'],crown=o['crown'],up=o['up'],swap=o['swap'],zo=o['zo'],held=o['held'],arms=o['arms'],flip=o['flip'],worn=o['worn']); kn=near(t); fx=dict(shadow=.26,shadow_off=(4+3*kn,6+2*kn),shadow_blur=9-5*kn,rim=.25-.15*kn); tt=tau(t) if view=='emb' else -1.
    if _kp.Puppet.draw.__module__!='kit.puppet': _F.p[view,'line'].draw(FX,GY,450,t=t,pose=o['pose'],swap=o['swap'],opacity=0.,flip=o['flip'])          # only for tools/acting.py: he is not drawn by Puppet.draw, so the tool would not see him
    a=(p-27.0)/1.5; S.F.tear=a if 0<=a<1 else None
    lap=m is not None and m[6]=='lap'; ranges=['body','arms'] if lap else ['all']; L=[]
    for zr in ranges:
        if tt<=-.02 or tt>=1.14:
            with S.group(keep=True) as g: S.F.draw(view,'line' if tt<=-.02 else 'col',o['pose'],t,zr=zr,fx=fx,**kw)
        else:
            with S.group(keep=True) as a_: S.F.draw(view,'line',o['pose'],t,zr=zr,fx=fx,**kw)
            with S.group(keep=True) as b: S.F.draw(view,'col',o['pose'],t,zr=zr,fx=fx,**kw)
            with S.group(keep=True) as c: S.F.draw(view,'arr',o['pose'],t,zr=zr,**kw)
            with S.group(keep=True) as g: S.shader(SOAK,dict(ln=a_['tex'],cl=b['tex'],ar=c['tex'],tau=tt))
        L.append(g)
    def mar():
        if m is None: return
        x,y,r,sq,q,f,wh=m; S.mM=S.M.draw(x,y,1156*KM,t=t,pose=add(q,dangle(t,.8,1.6)),face=f,swap=dict(eyes='left') if p>=LOOK+.125 else None,flip=True,rot=r,squash=sq,seed=11,jitter=.6,shadow=.28,shadow_off=(4+3*kn,6+2*kn),shadow_blur=9-5*kn,rim=.3-.18*kn)
    with S.group(keep=True) as U:
        if not lap: [S.layer(g) for g in L]; mar()
        else: S.layer(L[0]); mar(); S.layer(L[1])
    cu=curl(p)
    if cu:
        hw,hh=960/zm,540/zm; g0=np.stack(np.meshgrid(np.linspace(cx-hw,cx+hw,97),np.linspace(cy-hh,cy+hh,73)),-1); uv=np.stack(np.meshgrid(np.linspace(0,1,97),np.linspace(1,0,73)),-1)
        with S.group(keep=True) as V: S.mesh(U['tex'],bend(g0,cu),uv=uv)
        U=V
    return U
def falling(S,p):
    f=crownfall(p)
    if not f: return
    o=fool(LET-.125,LET-.125); M=_F.solve('turn',o['pose'],LET-.125,flip=True); C=crownin(_F.palm(M,'turn','handL'),16.,False); w,h=S.F.crown.size; c=C@np.array([w/2,h/2,1.]); dx,dy,r,k,sh=f; a=math.radians(r)
    Q=np.array([[k*math.cos(a),-k*math.sin(a),c[0]+dx],[k*math.sin(a),k*math.cos(a),c[1]+dy],[0,0,1.]])@np.array([[1,0,-c[0]],[0,1,-c[1]],[0,0,1.]])@C
    S.sprite_m(S.F.crown,Q,tint=(1.05*sh,.945*sh*(.8+.2*sh),.895*sh*(1.12-.12*sh)),shadow=.3*(k>=.97),shadow_off=(8,12),shadow_blur=8,edge=.62)
def draw(S,t):
    p=step(t); owncam(S,t); S.post.update(paper=.18,vig=.35,bloom=.35)
    if t<1.6: U=None
    else: U=people(S,t,p)
    T=skin(S,t,U); daisy(S,p)
    if U is not None:
        mt=ramp(t,TOUCH,TOUCH+2.9); tint=tuple(lerp(a,b,mt)*(1-.10*(ramp(t,14.4,17.)-ramp(t,18.9,22.))) for a,b in zip((1.05,.945,.895),(1.04,.985,.945))); S.layer(U,tint=tint)
    falling(S,p)
    if p>=PAWS: pagecam(S,t); edge_folk(S,p,T,True); owncam(S,t)
