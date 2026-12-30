"""s18 THE MENDING, version 4, second round (after the third critique). See NOTES.md
 The small ones are taken in, the great ones go home, the hole is sewn up, the land gets well, everybody finds a seat.
 Everything counts in PAGE units (kit/page.py): the middle of the picture frame = 0,0; the tear = (0,80), radius 370. scene_v1.py is the first version: the vine, the cast in the margin and the last seconds are still its work."""
import sys,os,math,importlib.util
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from kit import *
from kit.motion import clamp,smooth,smoother
from kit.acting import beats
from kit import tear as TR
import kit.page as KP
import numpy as np
def _load(name,path): sp=importlib.util.spec_from_file_location(name,path); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
V1=_load('s18_v1',os.path.join(HERE,'scene_v1.py')); S17=_load('s17_v2','scenes/s17/scene.py')
import timing as TI
from timing import *
import grow18 as GW, jokes18 as JK, great18 as GR, sew18 as SW, heal18 as HE, step18 as ST
VA,CH,PC,AC,LY,MG=V1.VA,V1.CH,V1.PC,V1.AC,V1.LY,V1.MG; drawcrowd=V1.drawcrowd; marotte=V1.marotte          # scene 19 asks for these
GW.V1=V1; GW.SW=SW; HE.SW=SW; SW.S17_=type("Hands",(),dict(gripfist=staticmethod(lambda S:gripfist(S)))); SW.PC=PC; SW.CH=CH; SW.GR=GR; HE.VA=VA; HE.ST=ST; ST.CH=CH; ST.VA=VA
# the rags of the border are torn off by the wind: one more number for the page of kit/tear.py (gone 0..1)
_a='float kk=mix(1.,mix(kp,kf,onf),rags);'; assert _a in TR.PG and 'uniform vec4 pool;' in TR.PG
TR.PG=TR.PG.replace('uniform vec4 pool;','uniform vec4 pool; uniform float gone;',1).replace(_a,_a+' kk*=mix(smoothstep(-.02,.02,.10+.80*vnoise(w*.0045+31.)-gone*1.02),1.,onf);',1)
GLOW=S17.GLOW; O17=(S17.OX,S17.OY)
# ================================================================ camera, page units
def _go(t,rows): return V1._go(t,rows)
MELT=.625; LIN=lambda u:u; NEAR=(-215.,138.,1.27)
def camera(S,t):
    if t<NEARV: return _go(t,[(0,-190,100,1.05),(.625,-190,100,1.05),(1.5,-100,60,.93,smoother),(CLOSE1-.125,-100,60,.93),(CLOSE1+.75,-352,128,1.2,smoother),(ANGEL,-352,128,1.2),(ANGEL+.875,-410,112,1.34,smoother),(PASS+.125,-410,112,1.34),(RED+.25,-452,128,2.02,smoother),(NEARV,-452,128,2.02)])          # one way: back, to make room for those who go home; nearer to the two hands; to the angel; to his face and the child, both large, while the red runs through it
    if t<SEES: return (-600,180,4.3)          # the open seam on his breast
    if t<SEW: return (-590,128,2.0)
    if t<CLOSE2: return (-400,52,.96)
    if t<HEAL: return NEAR          # it does not move while they say goodbye
    if t<GO: return _go(t,[(HEAL,*NEAR),(HEAL+.25,*NEAR),(HEAL+1.5,-250,104,1.22,smoother),(CAMA,-250,104,1.22),(CAMC,30,64,1.09,smoother),(CAMC+.75,-8,112,2.75,smoother),(GO,-8,112,2.75)])          # the seam; one slow movement over the whole land; the poet and the daisy
    if t<CUT0: return _go(t,[(GO,-225,440,1.14),(TAKEH-.25,-225,452,1.14,LIN),(TAKEH+.625,-215,596,1.62,smoother),(CUT0,-215,602,1.64,LIN)])          # cut: the lower edge
    return MG.slide(margin_(t))          # after the tip of the branch, to the snail and the last hole; scene 19 goes on in the same movement
# ================================================================ the seated Fool of scene 17 goes on: same rig, new faces and one free hand
_fool0=S17.fool; _mar0=S17.marotte; T0=S17.DUR
CALM=dict(S17.CALM); WORRY=dict(eyes='left',brows='worry',mouth='worry'); HAPPY=dict(eyes='left',brows='delight',mouth='delight'); HAPPYF=dict(eyes='down',brows='delight',mouth='delight')
FACES=[(0,CALM),(.25,HAPPYF),(BOW1+.25,CALM),(TAKE+.125,HAPPY),(CHILD+.25,HAPPYF),(NEARV,dict(eyes='down',brows='up',mouth='o')),(KNOWS,HAPPYF)]
#      time, how the head is turned (degrees, dx, dy); -1 = to the right
HEADS=[(0,(3,14,2)),(HAND+.25,(8,14,6)),(BOW1+.25,(3,14,2)),(TIP-.25,(7,14,6)),(LIFTP+.125,(13,15,14)),(ANGEL+.25,(-4,14,0)),(CHILD+.375,(8,14,6)),(NEARV,(26,12,18)),(DRAW+.25,(13,13,9)),(TIE-.25,(2,12,8))]          # he nods to the hand when it goes; he looks down at his own breast; then along the thread
WAVE_=[(BOW1+.25,CLOSE1)]          # his open hand goes up: farewell. The second he touches, before the third he bows
def freehand(p):
    """where the open hand lies (page units), None = on his knee"""
    for a,b in WAVE_:
        if a<=p<b+.25: k=round((p-a)*8); return S17.go(p,[(0,(-520.,300.)),(a,(-470.,64.),3),(b,(-520.,300.),3)]) if k<3 or p>=b else (-470.+[0,18,18,0,-14,-14,0,0,0,0][k-3 if k-3<9 else 9],64.)
    if p<PALMS: h=S17.go(p,[(0,(-505.,285.)),(HAND+.125,SW.PALM,3)]); return (h[0],h[1]+SW.palmdip(p))          # the small ones climb out over it
    if p<GEOG: return S17.go(p,[(0,(-520.,300.)),(CLOSE1+.25,(-452.,130.),2),(TIP-.125,(GR.TOUCH[0]-4,GR.TOUCH[1]-6),2),(LIFTP,(-478.,60.),2),(ANGEL,(-520.,300.),3)])          # the learned hand: this time he lays his palm on it; when it goes he shows it his own
    if p<ANGEL+.625: return None
    if p<PASS+.125: return S17.go(p,[(0,(-520.,300.)),(ANGEL+.625,(-508.,196.),2),(TAKE-.25,GR.PALM,3)])          # half way he waits; then their hands meet
    if p<SEES: return S17.go(p,[(0,(-484.,176.)),(PASS+.125,SW.CPALM,3),(GRIP,(-402.,206.),1),(THREAD+.25,(-436.,338.),2)]) if p<THREAD+.25 else None          # his open hand goes straight on to the child; and back on his knee: nothing lies before the seam
    if p<SEW: return SW.DRAWP(p) if p>=PLUCK-.25 else None
    return None
def fist(p): return PLUCK<=p<SEW          # his hand is closed round the thread
def gripfist(S):
    """over what he holds: his closed hand once more; his thumb, when the hand of the child lies in his open one"""
    p=step(S.now)
    if GRIP<=p<THREAD: c=S.cc; S.camera(c[0]+O17[0],c[1]+O17[1],0,c[2]); S.sprite_m('assets/cut/s18/grip_thumb.png',S.F.M['foreRo'],edge=0,shadow=.35,shadow_off=(2,4),shadow_blur=4,tint=(1.04,.985,.945)); pagecam(S); return
    if not fist(p): return
    P=S.F.p['emb','col']; c=S.cc; S.camera(c[0]+O17[0],c[1]+O17[1],0,c[2]); S.sprite_m(os.path.join(P.dir,P.parts['handRh']['img']),S.F.M['handRh'],edge=.62,shadow=.35,shadow_off=(3,5),shadow_blur=5,tint=(1.04,.985,.945)); pagecam(S)
def sitfool(P,_t=None):
    p=P-T0; o=_fool0(max(P,T0),max(P,T0)); q=o['pose']; a,dx,dy=S17.go(p,HEADS); q['neck']=(a+.7*math.sin(p*1.5),dx,dy,-1,1); o['swap']=dict(pick(p,FACES)); w=windk(p)
    if w: q['earL']=q.get('earL',0)-16*w+6*w*math.sin(p*9); q['earR']=q.get('earR',0)-16*w+6*w*math.sin(p*9+1); o['lag']=.35*w
    h=freehand(p)
    if h is not None and fist(p): o['arms']=tuple(a for a in o['arms'] if a!='foreRo')+('foreRh','handRh'); S17._F.reach(q,P,'foreRh',(h[0]+O17[0],h[1]+O17[1]),side=1)
    elif h is not None: S17._F.reach(q,P,'foreRo',(h[0]+O17[0],h[1]+O17[1]),**(dict(side=1) if SEES<=p<SEW else {}))
    return o
def sitmar(P):
    m=_mar0(max(P,T0)); x,y,r,sq,q,f,wh=m; p=P-T0; q=dict(q)
    q['head']=q.get('head',0)+S17.go(p,[(0,0.),(HELL+.375,-6.),(CLOSE1,0.),(LIFTP+.125,-4.),(ANGEL+.25,0.),(SEES,9.),(KNOWS+.25,2.)]); return x,y,r,sq,q,pick(p,[(0,'calm'),(TAKE+.25,'happy')]),wh
def seated(S,t):
    c=S.cc; S17.camera=lambda _t:(c[0]+O17[0],c[1]+O17[1],c[2]); S17.fool=sitfool; S17.marotte=sitmar; S17.tau=lambda _t:2.; S17.curl=lambda _p:0.
    p=step(t); P=S.F.p['emb','col'].parts['foreRo']; P.setdefault('img0',P['img']); P['img']='../../s18/fore5_grip.png' if TAKE<=p<THREAD+.25 else '../../s18/fore5_lie.png' if CLOSE1+.375<=p<LIFTP else '../../s18/fore5_wave.png' if WAVE_[0][0]<=p<WAVE_[0][1]+.125 or LIFTP<=p<HANDG-.125 else P['img0']          # a hand of five fingers when he waves, lies on the palm of the Reader, and shows beside the leaf
    S.camera(c[0]+O17[0],c[1]+O17[1],0,c[2]); U=S17.people(S,T0+t,step(T0+t)); pagecam(S); return U
def pagecam(S): c=S.cc; S.camera(c[0],c[1],0,c[2])
# ================================================================ the page with the tear in it
def glow(t):
    return keys(t,[(0,.25),(1.,.36),(HELLG-.6,.36),(HELLG,.31),(GEOG-.5,.31),(GEOG,.22),(HANDG,.17),(HANDG+1.25,.24),(SEW,.36),(LASTPULL,.62),(SHUTT-.15,.72),(SHUTT+.12,0.),(99,0.)])          # no flash: with each of the great ones who is home the light is calmer and darker
def fire(u): return S17.ember(u) if u<T0 else glow(u-T0)          # the flames sum the glow up from their first second: with the fire of s17 before T0 they go on where s17 stopped
_grab0=TR.grab
def grab(S):
    """when the tear is pulled shut, skin from outside the picture comes in. The kit repeats the last pixel there (long smears at the right edge); mirrored skin looks like skin"""
    import ctypes; g=ctypes.windll.opengl32; x=_grab0(S); x.use(0)
    for k in(0x2802,0x2803): g.glTexParameteri(0x0DE1,k,0x8370)
    return x
def page(S,t,U,between):
    m=S17.mood(T0); gl=m.pop('glow'); px,py,pw,ph=m.pop('pool'); g=smoother(prog(t,SEW-.01,SEW)); p=step(t); prg,_=TR._prog(S,'pageafter',TR.PG)
    prg['gone'].value=float(pick(p,[(0,0.),(.25,.08),(.375,.20),(.5,.34),(.625,.48),(.75,.62),(.875,.76),(1.,.88),(1.125,1.)]))
    TR.grab=grab
    T_=S.T; S.T=T0+t          # from SEW on nobody throws his shadow into the skin: it was pulled along with it and broke on the ruled line
    T=TR.page_after(S,T0+t,U if t<SEW else None,glow=fire,pool=(px-O17[0]+260*g,py-O17[1],pw+420*g,ph+200*g),soft=17.,soff=(13.,9.),relief=.9,between=between,shut=SW.shut(p),zip=1.5,**m); S.T=T_          # the shader of the flames reads the clock of the stage: it must be the clock of s17 too
    k=gl[3]*(1-.45*g); S.shader(GLOW,dict(cam=(S.cc[0]+O17[0],S.cc[1]+O17[1]),zoom=S.cc[2],glow=(gl[0]+170*g,gl[1],gl[2]*(1+.8*g),float(k))),blend='mul'); return T
# ================================================================ first part: until the seam is closed
def opening(S,t,p):
    S.now=t
    S.post.update(paper=.18,vig=.35,bloom=.35); U=None; tint=(1.04,.985,.945); sew=t>=SEW
    if not sew: U=seated(S,t)
    else:
        pagecam(S)
        with S.group(keep=True) as U: SW.crew(S,t,p)
    pagecam(S); SW.left(S17,p)
    def inside():
        pagecam(S); GR.draw(S,t,p,True); SW.climbing(S,p)
        if not sew: S17.edge_folk(S,T0+p,None,False); pagecam(S); SW.child(S,p,True)
    T=page(S,t,U,inside); pagecam(S)
    if t<SEW: S.camera(S.cc[0]+O17[0],S.cc[1]+O17[1],0,S.cc[2]); S17.daisy(S,T0+p); pagecam(S)
    if ANGEL<=t<BEHIND: GR.angel(S,t,p,False)
    elif BEHIND<=t<SEW: SW.behind(S,t,p)
    if sew: SW.seam(S,T,t,p); pagecam(S)
    if not sew: GR.reader(S,t)          # under his hand
    k=smooth(prog(t,.25,1.25))*(1-smooth(prog(t,HEAL-.5,HEAL))); GR.model(S,U,k=.75*k,hatch=.4 if not sew else .7,rad=34. if not sew else 24.,tint=tint) if k>0 else S.layer(U,tint=tint)          # the light of the page: warm from the left, dark and hatched towards the hole
    if sew: SW.front(S,T,t,p); return
    if t>=THREAD: SW.thread(S,S17,t,p)          # his own seam: nothing to see before the child points at it
    S17.edge_folk(S,T0+p,T,True); pagecam(S); SW.taking(S,t,p); SW.child(S,p,False); GR.wind(S,t,p); GR.draw(S,t,p,False,T)
    if ANGEL<=t<PASS: GR.angel(S,t,p,True)
# ================================================================ second part: the land gets well, the vine, the seats. scene_v1.later(), with a page that is whole again
def tearshape(S): pagecam(S); return TR._geo(S,0.,80.,370.,0,1.,0.,1.,1.5,2.7,1.,1.)
from kit.puppet import mat
BRUSHTIP=(2.,45.)
class Strokes:
    """the Fool of the margin (scenes/s19/margin.py) in this scene: he lays the brush on the thread beside him, holds it there while the branch begins to grow out from under it, and lifts it; from UPB on he takes his own pose of scene 19 and looks after what he has made"""
    def __init__(s,P,m): s.P=P; s.m=m; s.p=step(m+1e-4)
    def __getattr__(s,k): return getattr(s.P,k)
    def draw(s,x,y,h,pose=None,face='calm',swap=None,**k):
        if s.p<GW.UPB:
            on=s.p>=GW.DOWNB; d=pick(s.p,[(-9,0.),(GW.DOWNB,1.),(GW.DOWNB+.125,.8)]); pose={**(pose or {}),'torso':(9.+9.*d,0,0),'head':(4.+3*d,0,0)}; g=GW.SPOT if on else (GW.SPOT[0]-14,GW.SPOT[1]-74); best=None
            for a in range(6,96,6):          # shoulder and elbow are turned until the point of the brush lies on the thread
                for f in range(-30,80,8):
                    M=s.P.solve(x,y,h,{**pose,'armL':a,'foreL':f},k.get('flip',False),0,1.,0.,k.get('seed',1),k.get('t',0)); q=M['foreL']@mat(*s.P.parts['handL']['at'],-76,1.02,1.02,400,45)@np.array([BRUSHTIP[0],BRUSHTIP[1],1.]); e=math.hypot(q[0]-g[0],q[1]-g[1])+.10*abs(a-40)+.06*abs(f-24)
                    if best is None or e<best[0]: best=(e,a,f)
            pose['armL'],pose['foreL']=best[1:]; face='concentrate'; swap={}
        return s.P.draw(x,y,h,pose=pose,face=face,swap=swap or {},**k)
class Still:
    """scene_v1 asks where the last stitch of the old seam was"""
    def fwd(s,q,u): return (0.,0.)
def oldtime(t):
    """film time of this version -> film time of version 1 (for the acted arrivals on the vine and the bouncing crowd)"""
    if t<CUT0: return 15.0+.4375*(.5-.5*math.cos((t-HEAL)*.8))
    return 30.-(DUR-t)
def vineclock(t):
    """how far the vine has come (0..1). It grows with the hares; behind the back of the camera it runs round the page, and its other end comes in from the right just when the new branch arrives at the last hole"""
    a=V1.grow(V1.warp(18.49),True); m=margin_(t)
    if t<CUT0: return V1.grow(V1.warp(step(oldtime(t))),True)
    return keys(step(m+1e-4),[(1.75,a),(2.5,.935),(3.5,1.,lambda u:u*(2-u)*.6+u*.4)])
def reached(S,k):
    """has the vine come to the place of this one?"""
    if k in('rabbitA','rabbitB'): return True          # they are at their cards from the cut on
    if not hasattr(S,'_reach'):
        V=S.V; g=np.arange(len(V.stem))*6.; pp=[(q['x'],q['y'],q['g']) for q in V.perches if q['kind']=='scroll']; S._reach={}
        for n,(x,y) in [(n,(W[1],W[2]-W[3]*.4)) for n,W in PC.WHO.items()]+list(JK.PLACES.items()):
             d=[math.hypot(x-a,y-b) for a,b,_ in pp]; i=int(np.argmin(d)); S._reach[n]=min(.985,(pp[i][2]+40 if d[i]<150 else g[int(np.argmin(np.hypot(V.stem[:,0]-x,V.stem[:,1]-y)))]+60)/V.G)
    return S.k>=S._reach.get(k,0.)
DAY='uniform float d; vec4 image(vec2 p){ float r=length(p*vec2(.62,1.)); vec3 n=mix(vec3(1.,.90,.74),vec3(.64,.51,.38),smoothstep(.2,1.25,r)); return vec4(mix(n,vec3(1.),d),1.); }'
def later(S,t,man=True):
    r=oldtime(t); c=S.cc; S.r=r; S.k=vineclock(t); seatd=t>=CUT0; m_=margin_(t); S.tip=GW.tip(m_) if seatd else GW.NONE; S.tv=V1.warp(r); u=28.-(DUR-t) if seatd else S.tv; p=step(u); S.cl=1.; S.puck=S.scar=1.; S.pin=1. if seatd else 0.; V=S.V; C=S.cast; vt=HE.clock(t)
    S.post.update(paper=.18,vig=.35,bloom=.55); pagecam(S)
    S.sprite(S.wood,0,80,w=5200,shadow=0) if t<BACK else S.mg.desk(1.)
    if t>=BACK: JK.star(S)
    S.sprite(S.vel,0,KP.PAGE_DY,w=3300,shadow=.55,shadow_off=(10,18),shadow_blur=30); T=tearshape(S); HE.land(S,t,vt); pagecam(S)
    KP.frame(S,0,0,1,k=1.); AC.bent(V,r if not seatd else 29.,lambda: GW.vines(S,V,S.k,S.tip)); pagecam(S); scar(S,T,seatd)
    if not seatd: V1.snail(S,r); JK.wrongfoot(S,step(t)); V1.drawcrowd(S,r,step(r),[k for k in V1.CP if k not in('halo','green')])
    else:
        rows=AC.ROWS; AC.ROWS={k:v for k,v in rows.items() if False}          # everybody sits in his place when the vine has reached it
        act=[q for q in AC.ROWS if AC.acting(q,r)]; C.draw(S,u,p=p,skip=[q for q in list(PC.WHO)+list(JK.PLACES) if q in act or not reached(S,q)]); AC.draw(S,r); AC.ROWS=rows
    if not seatd:
        HE.initial(S,t)
        S.an.draw(470.,786.+2*math.sin(step(t)*1.6),330.,0,look=0,hl=(474,900),hr=(494,896),head=-6,wing=2*math.sin(step(t)*2),shadow=.3)          # the little angel is with them
        ST.kid(S,step(t))
        if OFFER+.5<=step(t)<SMELL: VA.bloom(S,VA.FX,VA.FY,VA.FH,'hold')          # the flower the poet holds out
        if man: (HE if step(t)<GO else ST).fool(S,t)
        ST.kidhand(S,step(t))
    else:
        S.mg.fool=Strokes(S.mgfool,m_); S.mg.mar=S.mgmar; S.mg.tip=S.tip; S.mg.draw(m_,veil=0.); S.mg.tip=None; S.mg.glow(m_); CH.home(S,t-DUR)
    if not seatd: m=V1.marotte(S,S.tv,step(S.tv),1.); m=m and (m[0],m[1],m[2]+10,1.,'delight') if r<V1.LEAP else m; V1.drawmar(S,S.tv,step(S.tv),m) if m else None
    pagecam(S); d=smoother(prog(t,HEAL+.1,HEAL+2.2))
    if d<1: S.shader(DAY,dict(d=float(d)),blend='mul')
def scar(S,T,prick=True):
    """what is left of the tear: five big red stitches in the middle of the land, his daisy, and the small stitches down the crack to the last pinhole, where the thread turns into the vine"""
    SW.stitched(S,T,prick); q=T.pt(0.,1.06); SW.small(S,[(q[0]+2,q[1]-4),(112,526),(232,590),(300,700),(334,840),(385,979)]); V=S.V; KP.thread(S,[(385,979),(392,1006),(424,1020),(452,1008)]+[tuple(v) for v in V.stem[3:10]],width=9.5,shadow=.42,fray=False)
# ================================================================
def setup(S):
    S17.setup(S); N=S.N=V1.NS(S); N.M=Puppet(S,S17.A+'marotte'); S.C=Still(); CH.setup(S); S.V=LY.border(S); S.mg=MG.Margin(S); S.mgmar=S.mg.mar; S.mgfool=S.mg.fool; S.mgfool.parts['torso']['img']='../../s18/torso_seam.png'; [S.mgfool.parts['fore'+a+'o'].update(img=f'../../s18/open5_{a}.png') for a in 'LR']; S.V.S=S; S.V.P=V1.PC_pagekit(S); S.cast=PC.Cast(S); V1.timing(S); S.v2=VA.setup(S)
    S.vel=S.tex(KP.A+'vellum.png'); S.wood=S.tex('assets/plates/s18/wood.jpg'); GR.setup(S); JK.setup(S); SW.setup(S); HE.setup(S)
def cleanpool(S):
    """kit/tear.py builds mipmaps in the shared layers of the stage; a layer that is used again keeps the old ones and shows them when it is drawn smaller (a violet veil over the land, only in some frames). So: plain filtering again at the start of every frame"""
    import moderngl
    for f in list(S._pool)+list(S._stack): q=f.color_attachments[0]; q.filter=(moderngl.LINEAR,moderngl.LINEAR); q.repeat_x=q.repeat_y=False
def near(S,t,p):
    """the closed page when the camera goes close: the picture of the wider shot, enlarged (the final is rendered at double size, so nothing is lost). Drawn at this zoom itself, the pulled skin would come from the burnt middle of the page and be black"""
    c=S.cc; S.cc=NEAR
    with S.group(keep=True) as g: opening(S,t,p)
    S.cc=c; pagecam(S); S.layer_sprite(g,NEAR[0],NEAR[1],w=1920/NEAR[2])
def draw(S,t):
    p=step(t); S.cc=camera(S,t); cleanpool(S)
    if t<HEAL-.75: opening(S,t,p)
    elif t<HEAL: near(S,t,p)
    elif t<HEAL+MELT:
        # one page, no cut: the clean page comes up under the same five stitches while the camera stands close to them; then he walks in from the left, where he stood
        u=smooth(prog(t,HEAL,HEAL+MELT)); near(S,t,p); cleanpool(S)
        with S.group(opacity=u): later(S,t,False)
        S.post.update(bloom=lerp(.35,.55,u)); pagecam(S); d=smoother(prog(t,HEAL+.1,HEAL+2.2)); k=np.array([1.04,.985,.945])*(1-u)+(np.array([.98,.88,.72])*(1-d)+d)*u
        with S.group(tint=tuple(map(float,k))): HE.fool(S,t)
    else: later(S,t)
def fullpage(S,t,margin=True,c=(0.,float(KP.PAGE_DY),1.)):
    """the finished page alone, for handover.py and for scene 19: all movements loop in 4 seconds. t goes on from the end of the scene: DUR+0, DUR+1/8 ..."""
    cleanpool(S); u=t-(DUR-V1.OLD); p=step(u); S.cc=c; S.r=30.+t-DUR; S.cl=S.puck=S.scar=S.pin=1.; S.cast.T.update({k:-99. for k in S.cast.T}); pagecam(S); S.sprite(S.vel,0,KP.PAGE_DY,w=3300,shadow=0); T=tearshape(S); valley(S,u,p,c,1.); pagecam(S); KP.frame(S,0,0,1); GW.vines(S,S.V,1.); pagecam(S); scar(S,T); S.cast.draw(S,u,p=p)
    if margin: S.mg.mar=S.mgmar; S.mg.fool=getattr(S,'mgfool',S.mg.fool); S.mg.draw(0.,veil=0.); CH.home(S,u-V1.OLD); S.mg.glow(0.)
def valley(S,t,p,c,pv,poet=None):
    """the land when everything is well; handover.py puts a finer picture in its place"""
    HE.well(S,t); pagecam(S)
OLD=V1.OLD
