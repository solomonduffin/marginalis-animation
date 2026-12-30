"""s17 THE BLANK PAGE, version 5 (after the third critique: 23 s instead of 33.25; overlaps and fewer beats, the same gestures). Out of the hole; the page is empty; he is alone; the bell. See NOTES.md
 Inside this file everything counts in the old s17 units (the Fool sits at x=-470 on the line y=212). page units (kit/page.py, docs/TEAR.md) = these + (-170,+160).
 Beyond the end draw(S,t) goes on holding the last picture: s18 may start from it."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fig17 import *
from fig17 import A,K,KM,FX,GY
from kit.motion import clamp,smooth,smoother
from kit import tear as TR
import kit.puppet as _kp, kit.engine as _ke
DUR=23.0; OX,OY=170.,-160.          # page (0,0) in s17 units
TX,TY,RT=OX+0.,OY+80.,370.           # the tear
# ================================================================ timing
WIDE=2.25; STAY=2.5; ARR=3.75; HEADT=4.125; SEE=4.5; PUSH=4.625; CR=5.125; ONIT=5.375; LIFT=5.625; OUT=6.75; LET=7.5; BACKHAND=8.375; SIGH=8.625; STILL=9.375          # his hand goes up to the crown while the camera still comes; the camera goes back during the sigh
BELL1=10.375; HEAR=10.875; BELL2=11.125; ROUND=11.5; HOP1=11.875; FALL=12.75; FLAT=13.125; REACH=13.375; RISE=13.75; HAPPY=14.25; LEAP=14.875; MEET=15.125; CATCH=15.5; PULL=15.875; TOUCH=16.125; CRY=16.625          # STILL to BELL1: one second of nothing. She hops once
BACKC=19.125; PAWS=19.5; HEADS=19.75; GIFT=20.25; REST=20.875; LOOK=21.0; SMILE=21.5; ALL=22.125          # the camera goes back and the hare comes during the last squeeze; the others come up, he turns and sees them, smiles; nobody ducks
CAMIN=BACKC+.875; CAMOUT=21.5; CAMEND=22.375          # it has arrived at the picture with the whole tear; it goes back to the last picture
TEARS=TOUCH+1.75          # one tear runs, for 2.1 s; he is quite in colour by then
D_=TOUCH-23.875          # the hug keeps its poses of version 2: time there + D_
def P_(x,y,z): return (x+OX,y+OY,math.log(z))
CA=P_(-190,100,1.05); CB=P_(-500,112,1.60); CF=P_(-452,62,2.12); CC=P_(-745,130,1.40); CE=P_(-330,176,1.40); W0=(TX,TY,math.log(.4655)); IN=(TX,TY,math.log(9.5)); EDGE=(TX,TY,math.log(2.7))
def camera(t):
    """x, y, zoom (s17 units). It moves only while he keeps his face. CF: the crown, close: his face, his hand and the edge, nothing else"""
    lin=lambda u:u
    k=keys(t,[(.1,IN),(1.,EDGE,lin),(WIDE,W0,lambda u:1-(1-u)**1.75),(STAY,W0),(ARR,CB,smoother),(PUSH,CB),(PUSH+.75,CF,smoother),(SIGH,CF),(STILL,CC,smoother),(CRY,CC),(CRY+1.5,(-526.,-15.,math.log(1.66)),smoother),(BACKC,(-532.,-16.,math.log(1.74)),lin),(CAMIN,CE,smoother),(CAMOUT,CE),(CAMEND,CA,smoother),(90,CA)]); return k[0],k[1],math.exp(k[2])
def near(t): return smooth((camera(t)[2]-1.02)/.62)
def ember(t): return keys(t,[(0,.25),(1.1,.17),(WIDE,.10),(LET+.5,.085),(STILL,.03),(HOP1,.03),(TOUCH+1.5,.12),(PAWS-.5,.15),(HEADS+1.,.25),(90,.25)])          # the tear burns low; nearly out when the crown is gone; it lights up the small ones from below. Never above .25 (s18 sums it up)
def heat(t): return keys(t,[(0,0.),(.3,0.),(.75,.80),(1.05,.80),(1.55,0.),(90,0.)])          # the white heart that everybody knows from scenes 9 and 10 still burns when we come out through the hole, and then it goes out before our eyes: it has burnt out
def gloom(t): return ramp(t,LET+.75,STILL)-ramp(t,HOP1-.25,HAPPY)          # the light that goes when the crown is gone and comes with the Marotte
def mood(t):
    """evening light. It gets darker for the white flower and much darker when the crown is gone; the warmth comes back with the Marotte"""
    w=ramp(t,HOP1,TOUCH+.4); g=ramp(t,TOUCH-.25,TOUCH+2.2); d=.25*(ramp(t,STAY,ARR)-ramp(t,HOP1-.25,HAPPY))+1.05*gloom(t); far=1-ramp(t,STAY,ARR)
    return dict(dark=(.46-.13*d+.03*w+.10*far,.340-.097*d+.02*w+.12*far,.215-.055*d+.13*far),warm=(1.21-.33*d+.05*w,1.03-.285*d,.86-.28*d),pool=(-360+30*d-20*w+420*far,-60-30*far,930-130*d+60*w+700*far,600-80*d+20*w+420*far),glow=(-480,20,430,.55*g*(1-.62*near(t))))
def wind(t): return .6*math.sin(t*1.25)+.4*noise1(t*1.9,4)
# ================================================================ poses: move, arrive, hold
def go(p,B,n0=3):
    """B: [(t,value) or (t,value,poses)]. The value (number or tuple) is reached in so many poses after t, with a small wind-up, and then stands"""
    i=max([k for k,b in enumerate(B) if p>=b[0]-1e-6] or [0]); b=B[i][1]; a=B[i-1][1] if i else b; n=B[i][2] if len(B[i])>2 else n0; k=round((p-B[i][0])*8)+1; u=1. if i==0 or k>=n else k/n; e=1. if u>=1 else -.10 if k==1 and n>=3 else u*u*(3-2*u)
    return tuple(x+(y-x)*e for x,y in zip(a,b)) if isinstance(b,tuple) else a+(b-a)*e
SAD=dict(eyes='left',brows='sad',mouth='frown'); SADC=dict(eyes='dl',brows='sad',mouth='frown'); SADL=dict(eyes='half',brows='sad',mouth='frown'); SHOCK=dict(eyes='wide',brows='up',mouth='o'); JOY=dict(eyes='fwd',brows='up',mouth='smile'); CRYS=dict(eyes='tight',brows='sad',mouth='smile'); CALM=dict(eyes='left',brows='up',mouth='smirk')
_F=None
def tau(t): return ramp(t,TOUCH,TOUCH+2.9,-.05,1.16,lambda u:u**.92)
HUGS=[(0,(954,1654,-10)),(TOUCH+.125,(960,1650,-10)),(TOUCH+.375,(962,1650,-10))]; CAT=(268,1560,-6)          # where her stick stands against his chest (card pixels, lean)
def lapstick(p): return pick(p,HUGS) if p>=TOUCH else go(p,[(0,CAT),(PULL,(700,1640,-8),2)])          # she is in his hand, at the end of his arm, for half a second; then he draws her in
def curl(p): return 0. if p<TOUCH+.25 else go(p,[(0,0.),(TOUCH+.25,-13.,4),(TOUCH+1.375,-16.,4),(TOUCH+2.125,-12.5,4),(TOUCH+2.75,-16.,5),(TOUCH+3.75,-9.,5),(LOOK-.375,0.,3)])          # his back rounds over the little one: the squeeze, a breath, once more
def hold(p):
    cx,cy,ro=lapstick(p); o=fool(p,p); M=_F.solve('emb',o['pose'],p); P=_F.pt(M,'emb','torso',cx,cy); return P[0],P[1],ro+math.degrees(math.atan2(M['torso'][1,0],M['torso'][0,0]))
def grip(q,p,arm,d):
    cx,cy,ro=lapstick(p); a=math.radians(ro); M=_F.solve('emb',q,p); _F.reach(q,p,arm,_F.pt(M,'emb','torso',cx+d*math.sin(a),cy-d*math.cos(a)),ro+math.degrees(math.atan2(M['torso'][1,0],M['torso'][0,0])))
def at(q,p,fr,xy): return _F.pt(_F.solve('emb',q,p),'emb',fr,*xy)
def rim_at(W): return tuple((crownworn(W)@np.array([_F.crown.size[0]-RIM_[0],RIM_[1],1.]))[:2])          # the back of the rim of the crown on his head: there he takes hold of it, and his face stays free
def turned(o,q,p):
    """the arms of the turned view: both hands on his knees; the near one takes the crown at the back of its rim, brings it down before him, holds it out over the tear, opens. Targets in card pixels of the drawing that looks to the left"""
    R=lambda arm,T,st=None,side=None:_F.reach(q,p,arm,T,st,'turn',True,side=side); at_=lambda fr,xy:_F.pt(_F.solve('turn',q,p,flip=True),'turn',fr,*xy); R('foreRo',at_('seat',(716,1772))); far=('armR','foreRo'); KNEE=(846,1716)
    o['held']=LIFT<=p<LET; o['worn']=o['crown']=p<LIFT; _F.fist='handLh'; _F.out=True
    if not CR<=p<BACKHAND+.375: R('foreLo',at_('seat',KNEE)); o['arms']=far+('armL','foreLo'); return
    o['zo']=dict(armL=15.,foreLh=16.6,foreLo=16.6,crown=16.65,handLh=16.7)
    if p<ONIT: R('foreLo',at_('torso',[(1010,1290),(1450,700)][round((p-CR)*8)]),None,-1 if p>=CR+.125 else None); o['arms']=far+('armL','foreLo')
    elif p<LET:
        W=_F.solve('turn',q,p,flip=True); i=round((p-LIFT)*8)
        if p<LIFT: _F.tilt=0; T=rim_at(W); side=-1          # the hand is on the crown: held
        elif i<3: x,y=rim_at(W); d=[(2,-26,2),(26,-52,8),(120,-20,14)][i]; T=(x+d[0],y+d[1]); _F.tilt=d[2]; side=-1 if i<2 else 1
        else: x,y,_F.tilt=go(p,[(0,(900,900,10)),(LIFT+.375,HOLD_,2),(OUT,OVER_,4)]); T=at_('torso',(x,y)); side=None
        R('foreLh',T,8,side); o['arms']=far+('armL','foreLh','handLh')
    else: R('foreLo',at_('torso',go(p,[(0,OVER_[:2]),(BACKHAND,(640,1420),2)]))); o['arms']=far+('armL','foreLo')
HOLD_=(700,1290,12); OVER_=(330,1010,8)
def fool(p,t):
    """everything about the Fool at pose time p"""
    br=math.sin(p*1.5); dr=wind(p)
    if p<SEE+.125:                                         # his back; the head hangs. Then he looks over his shoulder at the flower
        q=dict(BACK0); q['torso']=1.5+.35*br; q['neck']=(4+.6*math.sin(p*1.5-.6),0,26+1.4*br); q['tasBL']=24+5*dr; q['tasS2']=(-16-4*dr,-6,2,TS,TS); q['earBL']=-30+2*dr; q['armL']=(2,2,8); q['armR']=(-2,-2,8); o=dict(view='back',head='hood',c=-.08,lag=0.,cflip=False,crown=True,worn=False,held=False,zo={},up=False,arms=None,flip=False,swap={},pose=q)
        q['armL']=q['armR']=0; o['back']=True
        if p>=HEADT: o['head']='front'; o['swap']=dict(SAD); a,dx,dy=pick(p,[(0,(0,2,14)),(HEADT+.125,(8,6,18)),(HEADT+.25,(11,7,20))]); q['neck']=(a,dx,dy,-1,1); q['torso']=pick(p,[(0,2.),(HEADT+.125,3.5)])
        if p>=SEE: q['seat']=(0,0,-5,.80,1.015); q['neck']=(4,3,10,-1,1)
        _F.reach(q,p,'foreLo',(-598.,196.),None,'back',side=-1); _F.reach(q,p,'foreRo',(-192.,84.) if p<SEE else (-330.,170.),None,'back')          # one hand on the ground, the other on the torn edge: from behind he is a man, not a vase
        return o
    if p<ROUND+.125:
        hear=go(p,[(0,0.),(HEAR,1.,3)])
        q=dict(torso=go(p,[(0,2.),(SEE+.25,8.,3),(CR,2.,2),(LIFT+.25,6.,3),(OUT,13.,4),(BACKHAND,8.,3),(SIGH,12.,4),(HEAR,-1.,3)])+.4*br,neck=go(p,[(0,(-6.,-2.,14.)),(SEE+.25,(-14.,-8.,24.),3),(CR,(-3.,-2.,11.),2),(LIFT+.25,(-27.,-10.,30.),3),(OUT,(-7.,-8.,12.),4),(LET+.625,(-15.,-10.,22.),4),(BACKHAND,(-20.,-11.,30.),4),(SIGH,(-27.,-13.,41.),4),(HEAR,(6.,2.,-2.),3)]),earL=-10+2*dr,earR=14)
        if p<SEE+.375: q['seat']=pick(p,[(0,(0,0,-6,.80,1.015)),(SEE+.25,(0,0,-1,.93,1.))])
        o=dict(view='turn',head='front',c=-.08,lag=0.,cflip=False,crown=False,worn=False,held=False,zo={},up=False,arms=None,flip=True,swap=dict(SHOCK if p>=HEAR else SADL if p>=SIGH else SADC if LIFT+.375<=p<OUT else SAD),pose=q)
        if p>=ROUND-.25: q['neck']=(4.,2.,4.,-1,1); o['cflip']=True          # the head goes first
        if p>=ROUND: q['seat']=(0,0,-8,.80,1.02); q['torso']=0.
        turned(o,q,p); b=BELL1+.125
        if p>=b: o['c'],o['lag']=pick(p,[(b,(.30,.35)),(b+.125,(.78,.40)),(b+.25,(1.16,.05)),(b+.375,(1.05,-.16)),(b+.5,(1.,0)),(BELL2,(1.16,-.1)),(BELL2+.125,(1.,0.))])          # the cock hears it first
        return o
    q=dict({k:v for k,v in SIT0.items() if k[:3] not in('arm','for')}); hug=p>=TOUCH; got=CATCH<=p<TOUCH; done=p>=LOOK; swap=SHOCK if p<HAPPY else JOY if p<CRY else CRYS if p<LOOK else CALM1 if p<ALL else CALM
    o=dict(view='emb',head='front',c=1.,lag=0.,cflip=False,crown=False,worn=False,held=False,zo={},up=False,flip=False,swap=dict(swap),pose=q)
    q['torso']=pick(p,[(0,7),(ROUND+.25,3),(ROUND+.375,-3)]) if p<HOP1 else go(p,[(0,-3.),(REACH,-9.,3),(HAPPY,4.,3),(CATCH,-5.,1),(CATCH+.125,-3.,2),(PULL,3.,2),(TOUCH,8.,1),(TOUCH+.125,12.,1),(TOUCH+.25,-7.,1),(TOUCH+.375,-5.,1),(LOOK,-1.,3)]); q['torso']+=.5*br
    if p<ROUND+.5: q['seat']=pick(p,[(0,(0,0,-7,.72,1.02)),(ROUND+.25,(0,0,-2,.86,1.)),(ROUND+.375,(0,0,2,1.02,.985))])          # he comes round: narrow first, then broad
    q['neck']=pick(p,[(0,(4,3,6)),(ROUND+.25,(0,0,5)),(ROUND+.375,(-6,-5,5))]) if p<HOP1 else go(p,[(0,(-6.,-5.,5.)),(REACH,(-16.,-16.,14.),3),(HAPPY,(1.,0.,-1.),3),(LEAP+.125,(-7.,-6.,1.),2),(CATCH,(-3.,-4.,3.),2),(TOUCH,(7.,6.,-4.),1),(TOUCH+.125,(4.,2.,2.),1),(TOUCH+.25,(-14.,-28.,28.),2),(TOUCH+1.375,(-17.,-37.,35.),4),(TOUCH+2.125,(-13.,-30.,30.),4),(TOUCH+2.75,(-17.,-36.,34.),5),(TOUCH+3.75,(-13.,-30.,29.),5),(LOOK-.375,(-4.,-8.,12.),3)])
    if done: q['neck']=pick(p,[(0,(0,6,9,-.72,1)),(LOOK+.125,(9,14,6,-1,1)),(LOOK+.25,(13,15,8,-1,1)),(ALL,(8,14,5,-1,1)),(ALL+.125,(3,14,2,-1,1))]); o['cflip']=True          # he turns his head to the tear
    b=ROUND+.125; o['c'],o['lag']=pick(p,[(0,(.72,.4)),(b,(1.2,-.25)),(b+.125,(1.1,.1)),(b+.25,(1.,0)),(HAPPY+.125,(1.12,-.1)),(HAPPY+.375,(1.,0)),(CATCH,(1.15,.2)),(CATCH+.125,(1.,0)),(TOUCH,(1.25,.3)),(TOUCH+.125,(.8,-.3)),(TOUCH+.375,(.95,0)),(LOOK,(.8,.2)),(LOOK+.125,(1.15,-.2)),(LOOK+.25,(1.,0))])
    # the arms last, when chest and seat are known
    if got:          # he has her in the hand that was open for her: a fist round the stick, a straight arm, the other arm still wide open; then that arm comes round behind her
        cx,cy,ro=lapstick(p); a=math.radians(ro); M=_F.solve('emb',q,p); w=ro+math.degrees(math.atan2(M['torso'][1,0],M['torso'][0,0])); d=GRIP if p<PULL else [360,250][min(1,round((p-PULL)*8))]; o['arms']=('armL','foreLh','handLh','armR','foreRo','flank'); _F.reach(q,p,'foreLh',_F.pt(M,'emb','torso',cx+d*math.sin(a),cy-d*math.cos(a)),w)
        _F.reach(q,p,'foreRo',_F.pt(M,'emb','torso',*(WIDE_R if p<PULL else [(1900,1330),(1290,1500)][min(1,round((p-PULL)*8))])),side=1 if p>=PULL+.125 else None); return o
    if not hug:
        o['arms']=('armL','foreLo','armR','foreRo','flank')
        if p<HAPPY:
            _F.reach(q,p,'foreRo',at(q,p,'seat',(1676,1838)))
            if p<REACH: _F.reach(q,p,'foreLo',at(q,p,'seat',(612,1846)))
            else: _F.reach(q,p,'foreLo',at(q,p,'torso',go(p,[(0,(520,1640)),(REACH,(300,1500),2)])))          # she lies there: he leans over and puts out his hand to her
        else:
            L=[(236,1300),(262,1010),(256,850)] if p<MEET else [(236,1000),(CAT[0]-GRIP*.1045,CAT[1]-GRIP*.9945)]; Rr=[(2030,1290),(2016,1010),(2010,850)] if p<MEET else [WIDE_R]; i=round((p-(HAPPY if p<MEET else MEET))*8)          # he sits with open arms; the hand comes down to meet her
            _F.reach(q,p,'foreLo',at(q,p,'torso',L[min(i,len(L)-1)])); _F.reach(q,p,'foreRo',at(q,p,'torso',Rr[min(i,len(Rr)-1)]))
        return o
    o['tear']=True; near_=p<SMILE-.125; o['arms']=('hugL','hugF','flank')+(('hugR','hugT') if near_ else ('armR','foreRo')); q['hugT']=pick(p,[(0,0),(25.625+D_,-5),(25.75+D_,-10),(25.875+D_,-13),(26.125+D_,-6),(26.25+D_,0),(TOUCH+2.75,-5),(TOUCH+2.875,-11),(TOUCH+3.,-13),(TOUCH+3.25,-6),(TOUCH+3.375,0)])          # her head is stroked, twice
    grip(q,p,'foreL',128)
    if not near_: _F.reach(q,p,'foreRo',at(q,p,'torso',ARMDOWN[0]) if p<SMILE else at(q,p,'torso',ARMDOWN[1]) if p<SMILE+.125 else at(q,p,'seat',(1676,1838)))
    return o
ARMDOWN=[(1560,1500),(1700,1690)]; GRIP=430.; WIDE_R=(2010,850)
CALM0=dict(eyes='dl',brows='up',mouth='flat'); CALM1=dict(eyes='dl',brows='up',mouth='smirk')          # dl: down and to the side, at the hare and her flower
def marotte(p):
    """x,y,rot,squash,pose,face,where. One feeling: she has come for him"""
    if p<BELL1: return None
    x=y=r=0.; sq=1.; q={}; f='worry'; wh='ground'; X0,X1,X2,XF,XS=-1250.,-1115.,-965.,-862.,-1010.          # where the foot of her stick is: in the door, where the jump lands, where she slips to, where she stands again
    def hop(t0,x0,x1,h,r0=-9,n=4,ra=-7):
        i=round((p-t0)*8)
        if i<=0: return x0,0,r0,.86
        if i<=n: v=(i-.35)/n; return lerp(x0,x1,v),-h*hopy(v),lerp(ra,9,v),1.07
        return x1,0,(6 if i==n+1 else 2),(.84 if i==n+1 else 1.)
    if p<BELL2: return None                                # the first bell is only heard: the cock on his cap lifts its head
    if p<HOP1:                                             # her head comes in at the edge of the picture; she rings
        i=round((p-BELL2)*8); x=X0-[30][i] if i<1 else X0; r=27.; r+=ring(p,(-7,7,-6,4,-2)); q=dict(head=ring(p,(20,-20,16,-12,4)),earL=ring(p,(-26,26,-20,14,-6)),earR=ring(p,(26,-26,20,-14,6)))
    elif p<FALL: x,y,r,sq=hop(HOP1,X0,X2,118,18,n=5,ra=20)          # one jump, right over the gold bar
    elif p<HAPPY:                                          # her foot slips away under her: she goes over backwards, lies on her back, scrambles up
        i=round((p-FALL)*8); j=round((p-RISE)*8); r=[-16,-42,-72,-94,-84,-90][min(i,5)]; x=[-930,-895,-870,XF,XF,XF][min(i,5)]; y=[0,-6,-8,0,-14,0][min(i,5)]; q=dict(head=[14,20,14,-10,10,0][min(i,5)],earL=[20,30,30,-20,10,0][min(i,5)],earR=[20,30,30,-20,10,0][min(i,5)]); f='shock'
        if j>=0: r=[-74,-46,-18,9][min(j,3)]; x=[-890,-935,-985,XS][min(j,3)]; y=[-6,-14,-10,0][min(j,3)]; q=dict(head=[-12,-14,-8,6][min(j,3)])
    elif p<LEAP: x=XS; f='delight'; c_=p>=LEAP-.25; r=-12 if c_ else 0; sq=.80 if c_ else 1.; q=dict(head=-8)
    elif p<CATCH: i=min(4,round((p-LEAP)*8)); u=[.14,.35,.56,.76,.92][i]; X,Y,_=hold(CATCH); x=lerp(XS,X,u); y=lerp(0,Y-GY,u)-120*hopy(u); r=[20,16,8,0,-5][i]; sq=[1.12,1.06,1.,1.,1.02][i]; q=dict(head=[-12,-10,-2,6,12][i]); f='delight'
    else:
        wh='lap'; x,Y,r=hold(p); y=Y-GY; f=('delight' if p<TOUCH else 'happy') if p<LOOK else 'calm'; q=dict(head=pick(p,[(0,14),(CATCH+.125,2),(TOUCH,-14),(TOUCH+.125,10),(TOUCH+.25,4),(LOOK,8)]))
    return x,y+GY,r,sq,q,f,wh
RINGS=(BELL2,)
def ring(p,a):
    """she shakes her bells: five poses"""
    for t0 in RINGS:
        j=round((p-t0)*8)
        if 0<=j<5: return a[j]
    return 0.
def bellmarks(S,p,m):
    """the ring of the bells, drawn as a scribe would: a few pen strokes round her head, on the first three poses of each shake"""
    for t0 in RINGS:
        j=round((p-t0)*8)
        if 0<=j<5:
            x,y,r,*_=m; a=math.radians(r); hx,hy=x+math.sin(a)*292,y-math.cos(a)*292; k=[1.,1.18,1.36,1.50,1.60][j]; w=[10.,9.,8.,6.5,4.5][j]
            def fn(c):
                import skia
                pa=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,Color=skia.Color(66,22,12,int(255*[1,1,1,.9,.7][j])))
                for n,g in enumerate((-64,-38,-12,14,40,66)):
                    g_=math.radians(g+rnds(-3,3,n,p,'bell')); d0=84*k; d1=d0+(46 if n%2 else 32); u=(math.cos(g_),math.sin(g_)); c.drawLine(u[0]*d0,u[1]*d0,u[0]*d1,u[1]*d1,pa)
            S.draw2d(fn,w=480,h=480,x=hx,y=hy)
XF_=-862.
def crumbs(S,p):
    """where she falls a few crumbs of old paint jump up"""
    j=round((p-FLAT)*8)
    if not 0<=j<6: return
    g=np.random.default_rng(171).random((26,5)); u=(j+.7)/8; x=XF_-340+320*g[:,0]+(g[:,1]-.5)*240*u; y=GY-6-(150+230*g[:,2])*u+620*u*u*(.6+.5*g[:,2]); y=np.minimum(y,GY+10*g[:,3]); C=np.array([(.52,.20,.12),(.18,.20,.34),(.55,.36,.12),(.30,.17,.10)])[(g[:,4]*4).astype(int)]
    S.points(np.stack([x,y],1),5+8*g[:,3],np.concatenate([C,np.full((26,1),.95)],1))
# ================================================================ the crown falls; the daisy
def crownfall(p):
    """dx,dy,turn,size,shade from where his hand let it go: it drops away under the open hand, tips over the torn edge and gets small, slowly, in the middle of the dark"""
    i=round((p-LET)*8); T=[(10,34,6,1,1),(22,70,16,1,1),(44,98,34,.97,1),(76,114,58,.90,.97),(112,112,86,.81,.92),(148,102,114,.71,.85),(182,86,141,.61,.76),(214,66,168,.50,.66),(242,44,194,.40,.54),(264,24,217,.30,.41),(281,8,238,.21,.28),(292,-4,256,.14,.15)]
    return T[i] if 0<=i<len(T) else None
DPATH=[(-115,108,-30),(-128,122,-40),(-162,150,-56),(-192,176,-68),(-206,194,-76)]          # where the flower's head is and how it leans, pose by pose: before the hare's mouth, then over the torn edge, to his knee
def daisy(S,p,held=False):
    """the poet's daisy (scene 8). The hare comes up with it and lays it down at his knee. It stays there: s18 sews it into the seam. held: it is still behind the edge, called in page units"""
    if p<HEADS or held!=(p<GIFT+.125): return
    x,y,r=DPATH[min(4,max(0,round((p-GIFT)*8)))]; on=p>=GIFT+.5; k=back_out(clamp((p-HEADS+.125)/.625),.6)
    if held: x,y=x-OX,y-OY+150*(1-k)
    S.sprite(A+'others/daisy.png',x,y,h=164,rot=r,anchor=(.366,.157),tint=(1.22,1.19,1.14),shadow=.55*(not held),shadow_off=(4,6) if on else (9,13),shadow_blur=6 if on else 9,edge=.6 if on else .25)
# ================================================================ the small ones along the torn edge (page units)
def rim_(f,out=0.): a=math.radians(f); m=(float(TR.rho(a))+out)*RT; return -m*math.sin(a),80+m*math.cos(a)          # a point of the torn edge; f as in T.edge(f)
#    name     f    height  x of the feet, y of the feet, looks left, face, pose, parts that are not drawn. Only eyes, ears and horns are over the edge: the feet are set (place_folk.py) so that the eyes are 34 to 40 units inside the torn edge
FOLK=[('cat', 42, 480, -240, 759, True, 'shock', {'head': 10}, ('armR', 'drum')), ('dog', -37, 430, 250, 737, True, 'shock', {'head': 46}, ('armR',)), ('worrier', 17, 440, -129, 780, True, 'worry', {'head': -6}, ('armL', 'foreL', 'armR')), ('oni', -11, 450, 66, 775, False, 'shock', {'head': -4}, ('hand', 'sleeve', 'jaw')), ('rabbit', 65, 440, -309, 624, True, 'front_shock', {'earL': -24, 'earR': 22}, ('armR',)), ('cock', -62, 400, 319, 589, True, 'shock', {'head': -4}, ('lamp',))]
CC_='assets/cut/cast/'
#    picture, the way the fingers point in it (degrees), the wrist in it (fraction), height, f, tilt, mirrored. What lies inside the opening is not drawn: only paws over the edge
LIMBS=[(CC_+'rabbit/armR.png',-50,(.74,.36),150,76,0,False),(CC_+'rabbit/armR.png',-50,(.74,.36),150,56,8,False),(CC_+'cat/armR.png',-34,(.74,.34),150,31,8,False),(CC_+'worrier/armR.png',101,(.20,.84),190,20,0,False),(CC_+'worrier/armR.png',101,(.20,.84),190,7,0,False),(CC_+'oni/hand.png',-116,(.44,.30),130,-4,0,False),(CC_+'oni/hand.png',-116,(.44,.30),130,-23,0,False),(A+'others/claw.png',62,(.36,.62),130,-56,0,False),(A+'others/claw.png',62,(.36,.62),130,-72,0,False)]
VIO="""
uniform sampler2D g,mk; uniform vec2 cam; uniform float zoom,front,vio; vec4 image(vec2 p){ vec2 uv=p/vec2(R.x/R.y,1.)*.5+.5; vec4 c=texture(g,uv); if(c.a<.003) return vec4(0.); vec3 x=c.rgb/c.a; vec2 w=cam+vec2(p.x,-p.y)*540./zoom; vec2 e=w-vec2(0.,80.); float d=length(e)/370.; vec2 n=normalize(e)*vec2(1.,-1.)/vec2(1920.,1080.)*zoom;
 float fa=atan(-e.x,e.y); float lm=fa>.62?1.05:fa<-.50?1.075:1.15; if(front<.5) c*=1.-smoothstep(lm,lm+.03,d); float in_=smoothstep(1.02,.80,d), u=smoothstep(190.,430.,w.y); vec3 V=vec3(.60,.26,1.); float r=1.-texture(g,uv-vec2(0.,5.*zoom/1080.)).a; float l=dot(x,vec3(.33)); float a=c.a;
 if(front>.5){ float o0=texture(mk,uv).a,o1=texture(mk,uv+n*7.).a,o2=texture(mk,uv-n*9.).a; a*=1.-smoothstep(.35,.65,o0); x*=mix(1.,.45,clamp(max(o1,o2)*1.2-o0,0.,1.)); return vec4(x*vec3(1.16,1.06,1.08),a); }          // a paw begins where it comes over the torn edge, with a dark fold there
 vec3 y=x*mix(vec3(.98,.93,.92),vec3(.86,.76,.98),in_); y+=V*(x*.9+.05)*in_*(.10+.36*u); y=mix(y,x*vec3(.62,.44,1.08)+V*(x*1.1+.06)*(.25+.75*u),vio*.62*smoothstep(1.10,.92,d)); y=mix(y,V*vec3(1.5,1.7,1.25),r*in_*.36); return vec4(y,a); }"""
EASE=dict(rabbit='front',worrier='peek')          # he has smiled: nobody is afraid any more
def edge_folk(S,p,T,front):
    """frightened, not frightening: they hide behind the torn edge, hold on to it and look over it at him. front=False: the heads, called from inside tear() so that the edge hides the rest; front=True: the paws over the edge.
    The hare is the first, alone; then the others, all together. When he smiles their fear goes"""
    cx,cy,_,zm,_=S.cam; tr=lambda sd,a=1.2:rnds(-a,a,sd,p,'folk')
    with S.group(keep=True) as g:
        if front:
            for i,(img,deg,an,h,f,tilt,fl) in enumerate(LIMBS):
                t0=PAWS+.125*(i%2) if 'rabbit' in img else REST-.125+.125*(i%2); k=back_out(clamp((p-t0+.125)/.375),1.2) if p>=t0 else 0.
                if k<=0: continue
                give=pick(p,[(0,0.),(GIFT+.125,.06),(GIFT+.25,.13),(GIFT+.375,.19),(GIFT+.5,.21),(GIFT+.75,.10),(GIFT+.875,0.)]) if i==1 else 0.; x,y=rim_(f-2*give,-.20*(1-k)+.004+give); o=math.degrees(math.atan2(y-80,x)); S.sprite(img,x+tr(i,.6),y+tr(i+20,.6),h=h,rot=o-deg+tilt,anchor=an,edge=.8,shadow=.45,shadow_off=(5,9),shadow_blur=7)
        else:
            for i,(n,f,h,x,y,fl,face,q,no) in enumerate(FOLK):
                t0=HEADS if n=='rabbit' else REST+.125*(i%2); k=back_out(clamp((p-t0+.125)/.625),.6) if p>=t0 else 0.
                if k<=0: continue
                a=math.radians(f); d=150*(1-k); face=face if p<SMILE+.375 else EASE.get(n,'calm'); S.folk[n].draw(x+tr(i+40)-d*math.sin(a)*.8,y+d*max(.6,math.cos(a))+tr(i+60,.8),h,t=p,pose=q,face=face,flip=fl,seed=30+i,jitter=.8,rim=.1,hide=no)
            daisy(S,p,True)
    plain(g); S.shader(VIO,dict(vio=float(ramp(p,HEADS,HEADS+.01)-ramp(p,SMILE,CAMEND)),g=g['tex'],mk=T.mask if front else g['tex'],cam=(cx,cy),zoom=zm,front=float(front)))
# ================================================================ the page
BORD='assets/plates/tear/border.png'; BORD17='assets/plates/s17/border17.png'; _BORDER0=TR._border
GLOW='uniform vec2 cam; uniform float zoom; uniform vec4 glow; vec4 image(vec2 p){ vec2 w=cam+vec2(p.x,-p.y)*540./zoom; return vec4(1.+glow.w*exp(-pow(length((w-glow.xy)/vec2(glow.z,glow.z*.72)),2.))*vec3(.30,.20,.09),1.); }'
def pagecam(S,t): cx,cy,zm=camera(t); S.camera(cx-OX,cy-OY,0,zm)          # the same picture, counted in page units
def owncam(S,t): cx,cy,zm=camera(t); S.camera(cx,cy,0,zm)
def border(S,u):
    """the rags of the border. u 0: the leaves are gone where the Marotte hops in; 1: the common border of kit/tear.py, for the cut to s18; between: a mixture, in one texture that is written again"""
    n=round(u*12)
    if n in(0,12): return S.tex(BORD if n else BORD17)
    if not hasattr(S,'_b17'):
        A,B=[np.array(_ke._premul_file(os.path.join(_ke.ROOT,f))) for f in(BORD17,BORD)]; t=S._gl.texture((A.shape[1],A.shape[0]),4,A.tobytes()); t.anisotropy=8.; t.repeat_x=t.repeat_y=False; S._b17=[t,A.astype(np.int32),B.astype(np.int32),0]
    t,A,B,k=S._b17
    if k!=n: t.write(((A*(12-n)+B*n+6)//12).astype(np.uint8).tobytes()); S._b17[3]=n
    t.build_mipmaps(); return t
LOST='assets/plates/s17/rags.png'          # what is left of the picture of scene 9 (lost_pic.py, build_r2.py rags): islands of old paint
def ghost(S,t):
    """rags of the picture that was painted here: it is gone already when we come back. They stand still and are taken away while the close view does not show them (page units)"""
    if t<PUSH+.75: S.sprite(LOST,0,0,w=1920,anchor=(.5,.5),opacity=1.-ramp(t,STAY+.4,ARR-.1)*0.)
def skin(S,t,fig=None):
    """the page after it burst (kit/tear.py), the tear, the light, the shadows of fig (a kept group with whatever stands on the page), the small ones behind the edge. Returns the Tear, in page units"""
    p=step(t); kn=near(t); m=mood(t); gl=m.pop('glow'); px,py,pw,ph=m.pop('pool'); pagecam(S,t); full=float(t>=CAMIN)
    tear0=TR.tear
    def with_ghost(S_,*a,**k): ghost(S_,t); return tear0(S_,*a,**k)
    TR.tear=with_ghost; TR._border=lambda S_: border(S_,full)          # one pass of page_after() in a picture, never two: the second one left flames in a layer of the pool, and they flickered at the left edge
    try: T=TR.page_after(S,t,fig,**(dict(glow=ember(t)+heat(t),sp=.07) if t<2. else dict(glow=ember)),pool=(px-OX,py-OY,pw,ph),soft=17.-7.*kn,soff=(13.+3.*kn,9.+5.*kn),relief=.9-.35*(1-ramp(t,STAY,ARR)),between=(lambda: edge_folk(S,p,None,False)) if p>=PAWS else None,**m)
    finally: TR._border=_BORDER0; TR.tear=tear0
    owncam(S,t)
    if gl[3]>0: cx,cy,_,zm,_=S.cam; S.shader(GLOW,dict(cam=(cx,cy),zoom=zm,glow=tuple(map(float,gl))),blend='mul')
    return T
# ================================================================ drawing
def setup(S):
    S.F=globals()['_F']=Fool(S); S.M=Puppet(S,A+'marotte'); S.folk={r[0]:Puppet(S,CC_+r[0]) for r in FOLK}
def plain(g):
    """a kept group whose picture is read without its smaller copies. A precaution only: it was meant against a dark wedge seen once at the left edge (still 26.60), but a test with and without it showed no difference, see NOTES.md, Known"""
    g['tex'].filter=(9729,9729); return g
def people(S,t,p):
    """the Fool, the Marotte, the falling crown: a kept group"""
    cx,cy,zm=camera(t); o=fool(p,t); m=marotte(p); view=o['view']; kw=dict(head=o['head'],c=o['c'],lag=o['lag'],cflip=o['cflip'],crown=o['crown'],up=o['up'],swap=o['swap'],zo=o['zo'],held=o['held'],arms=o['arms'],flip=o['flip'],worn=o['worn']); kn=near(t); fx=dict(shadow=.26,shadow_off=(4+3*kn,6+2*kn),shadow_blur=9-5*kn,rim=.25-.15*kn); tt=tau(t) if view=='emb' else -1.
    if _kp.Puppet.draw.__module__!='kit.puppet': _F.p[view,'line'].draw(FX,GY,450,t=t,pose=o['pose'],swap=o['swap'],opacity=0.,flip=o['flip'])          # only for tools/acting.py: he is not drawn by Puppet.draw, so the tool would not see him
    a=(p-TEARS)/2.1; S.F.tear=a if 0<=a<1 else None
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
        x,y,r,sq,q,f,wh=m; S.mM=S.M.draw(x,y,1156*KM,t=t,pose=add(q,dangle(t,.8,1.6)),face=f,swap=dict(eyes='left') if p>=LOOK+.125 or p<HOP1 else None,flip=True,rot=r,squash=sq,seed=11,jitter=.6,shadow=.28,shadow_off=(4+3*kn,6+2*kn),shadow_blur=9-5*kn,rim=.3-.18*kn)
    with S.group(keep=True) as U:
        if not lap: [S.layer(g) for g in L]; mar()
        else: S.layer(L[0]); mar(); S.layer(L[1])
    cu=curl(p); plain(U)
    if cu:
        hw,hh=960/zm,540/zm; g0=np.stack(np.meshgrid(np.linspace(cx-hw,cx+hw,97),np.linspace(cy-hh,cy+hh,73)),-1); uv=np.stack(np.meshgrid(np.linspace(0,1,97),np.linspace(1,0,73)),-1)
        with S.group(keep=True) as V: S.mesh(U['tex'],bend(g0,cu),uv=uv)
        U=plain(V)
    return U
def falling(S,p):
    f=crownfall(p)
    if not f: return
    o=fool(LET-.125,LET-.125); M=_F.solve('turn',o['pose'],LET-.125,flip=True); C=crownin(_F.palm(M,'turn','handLh'),_F.tilt,False); w,h=S.F.crown.size; c=C@np.array([w/2,h/2,1.]); dx,dy,r,k,sh=f; a=math.radians(r)
    Q=np.array([[k*math.cos(a),-k*math.sin(a),c[0]+dx],[k*math.sin(a),k*math.cos(a),c[1]+dy],[0,0,1.]])@np.array([[1,0,-c[0]],[0,1,-c[1]],[0,0,1.]])@C
    S.sprite_m(S.F.crown,Q,tint=(1.05*sh,.945*sh*(.8+.2*sh),.895*sh*(1.12-.12*sh)),shadow=.3*(k>=.97),shadow_off=(8,12),shadow_blur=8,edge=.62)
def draw(S,t):
    p=step(t); owncam(S,t); S.post.update(paper=.18,vig=.35,bloom=.35)
    if t<.9: U=None
    else: U=people(S,t,p)
    T=skin(S,t,U); daisy(S,p) if not GIFT<p<GIFT+.875 else None
    if U is not None:
        mt=ramp(t,TOUCH,TOUCH+2.9); tint=tuple(lerp(a,b,mt)*(1-.10*gloom(t)) for a,b in zip((1.05,.945,.895),(1.04,.985,.945))); S.layer(U,tint=tint)
    if t>=BELL2:
        m=marotte(p); bellmarks(S,p,m) if p<HOP1 else None; crumbs(S,p)
    falling(S,p)
    if p>=PAWS: pagecam(S,t); edge_folk(S,p,T,True); owncam(S,t)
    if GIFT<p<GIFT+.875: daisy(S,p)          # while his paw lays it down the flower is on top
