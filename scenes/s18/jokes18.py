"""s18 version 3: the running jokes of the chaos find their end (kit/gags.py, kit/paperdevil.py: the same persons as in s26 to s32). Page units. Nobody here acts while a story beat runs.
 queue(): behind hell's mouth, in good order; the official last. wrong(): the paper devil whose smile hangs down comes out behind the child and stays. valley(): goose and family, bucket, the door, the sun on its nail, the sitter on the painter's panel. page(): who lives in the border now."""
import math
from kit import *
from kit.motion import clamp,smooth
from kit import gags as G, paperdevil as PD
from kit.page import thread
import numpy as np
from timing import *
import layout as LY
HATS_=CUE[3]
TAU=2*math.pi; Q_='assets/cut/gags/queue/q%02d.png'
def deepfx(k): return dict(tint=tuple(lerp(1.,v,k) for v in(.62,.44,1.05)),bright=1.-.25*k)
# ================================================================ the queue
WHOQ=((5,1.),(1,1.),(16,1.),(7,1.),(3,1.),(9,1.),(2,1.)); HQ=158.; FLOOR=530.; X0=500.; GAPQ=80.
COME=HELL+.125; SET=BOW1; OFFQ=QGO; SPEED=1050.; HALT=QHALT; LOOKQ=QLOOK; INQ=QIN          # they come in beside it; stand; set off when it goes in; the official stops at the edge and rolls up his rope; looks round once; goes in, the last
WAY=np.array([(X0+7*GAPQ+900,FLOOR),(X0,FLOOR),(428,452),(352,360),(330,338),(286,304),(226,268),(150,222),(84,170)],float); WS=np.r_[0,np.cumsum(np.hypot(*np.diff(WAY,axis=0).T))]; LIP=WS[4]; S0=WS[1]
def onway(s): return float(np.interp(s,WS,WAY[:,0])),float(np.interp(s,WS,WAY[:,1]))
def queue(S,t,p,ins):
    """ins: behind the torn edge, already in the light"""
    if not COME<=p<HELLG+.125: return
    back=460.*(1-smooth(clamp((p-COME)/(SET-COME)))); walk=p<SET or p>=OFFQ; adv=max(0.,p-OFFQ)*SPEED; import json
    Q=S.__dict__.setdefault('_q18',json.load(open('assets/cut/gags/queue/queue.json')))
    if not ins and p<HALT:          # the rope
        o=clamp((p-COME)/.375); G.rope(S,(X0-34+back,FLOOR+12),(X0+3.1*GAPQ+back,FLOOR+12),72,p,opacity=o); G.rope(S,(X0+3.1*GAPQ+back,FLOOR+12),(X0+6.6*GAPQ+back,FLOOR+12),72,p,posts=(False,True),opacity=o)
    for i in range(len(WHOQ)-1,-1,-1):
        k,z=WHOQ[i]; s=S0-i*GAPQ-back+adv; d=(s-LIP)/(WS[-1]-LIP)
        if d>=1. or (d>=0)!=ins: continue
        x,y=onway(s); u=clamp(d); sz=1-.80*u; a=math.sin(p*1.5*TAU+i*1.9) if walk else 0.; hop=abs(a)*6. if walk else (4. if rnd('q18',i,int(p*1.5))<.12 else 0.); fx=dict(shadow=.38,shadow_off=(3,5),shadow_blur=6,edge=.85,**({} if ins else dict(bright=1.42)))
        if not ins and y>500: S.points([(x,y)],[(46,9)],(.20,.11,.06,.40))
        S.sprite(Q_%k,x,y-hop,h=HQ*Q[k][0]*z*sz,rot=4*a if walk else 1.6*math.sin(p*1.1+i*2.3),anchor=(Q[k][1],.985),flip=True,**{**fx,**(deepfx(u) if ins else {})})
    # the official
    s=S0-len(WHOQ)*GAPQ-back+adv; so=min(s,S0+4.); 
    if p<INQ:
        if ins: return
        x,y=onway(so); st='walk' if (walk and p<HALT) else 'stop' if p<OFFQ else 'roll' if p<LOOKQ else 'look'; S.points([(x,y)],[(52,10)],(.20,.11,.06,.40)); G.official(S,x,y,HQ*1.22,p,st,u=clamp((p-HALT)/(LOOKQ-HALT)) if st=='roll' else None,flip=st!='look',bright=1.4)
        if st=='look': coil(S,x,y,HQ*1.22)
    else:          # he runs after them
        s=lerp(S0+4.,WS[-1],clamp((p-INQ+.0625)/.5)); d=(s-LIP)/(WS[-1]-LIP)
        if d>=1. or (d>=0)!=ins: return
        x,y=onway(s); G.official(S,x,y,HQ*1.22*(1-.75*clamp(d)),p,'walk',flip=True,**(deepfx(clamp(d)) if ins else dict(bright=1.4)))
def coil(S,x,y,h):
    a=np.linspace(0,TAU*4,70); r=h*(.05+.006*a/TAU); thread(S,[(float(x+q*.62*math.cos(v)-h*.10),float(y-h*.46+q*math.sin(v))) for v,q in zip(a,r)],width=3.,shadow=.2,fray=False,tint=(.75,.60,.45))
# ================================================================ the one that was cut wrong
OUTW=WRONG          # when the child has smiled: horns, then a flat face behind its back; it steps out and stays with the child
def dev(S,x,y,h,t,face='wrong',act='stand',flip=False,rot=0.,sh=.38,fold=8.,**k): PD.devil(S,x,y,h,t,act=act,face=face,fold=fold,flip=flip,rot=rot,shadow=sh,shadow_off=(4,7),**k)
def wrong(S,t,p,h=0.):
    """in the opening. Called just before the child is painted"""
    if OUTW<=p<THREAD:
        return          # he is simply there after the near view
        x,r=pick(p,[(OUTW,(-304.,4.)),(OUTW+.125,(-282.,9.)),(OUTW+.25,(-272.,11.)),(OUTW+.375,(-248.,3.)),(OUTW+.5,(-222.,-3.)),(OUTW+.625,(-224.,0.))]); dev(S,x,514.,206.,p,act='stepL' if OUTW+.375<=p<OUTW+.5 else 'stand',rot=r)
    elif SEES<=p<SEW: dev(S,-216.,514.,206.,p)
def wrongsew(S,p,heave,o=0.,sw=0):
    """beside the child while they sew; when all lean back he does too, half a step late"""
    h=heave(p-.25); x=(-352 if p<CLOSE2 else -418)-7*h; o<=0 and S.points([(x,532)],[(74,12)],(.20,.11,.06,.40)); dev(S,x,532.+o,172.,p,act='stepL' if sw>0 else 'stand',rot=-6*h+4*sw)
def wrongfoot(S,p): x=-640.; y=float(LY.by(x))+6; S.points([(x,y)],[(66,11)],(.12,.07,.04,.40)); dev(S,x,y,126.,p,rot=1.2*math.sin(p*1.3))
TURNED=CUT0+.875-DUR          # somebody has turned its smile round
def wronghome(S,u):
    """on the last page: hand in hand with the red child. u = seconds from the end of this scene (0 = the cut to scene 19)"""
    x=-676.; y=float(LY.by(x))+8; dev(S,x,y,118.,u+60.,face='wrong' if u<TURNED else 'glee',rot=1.2*math.sin(u*TAU/4))
# ================================================================ in the healed land. X = x + CX there
CX=2560.
def brookat(v): v=np.asarray(v,float); return -520-30*v+52*np.sin(v*6.6+.3)*(.35+.9*v)+26*v,206+352*v
def far(S,p,vt):
    if p<CUE[0]: return
    offended(S,CX+212.,-392.,150.,vt)
def stage(S,p,vt):
    """after the brook, the people and the sheep"""
    if p>=CUE[2]-.375:          # goose, three goslings, a very small devil who keeps his place
        v0=.18+.05*step(min(p,99.)-CUE[2]+.375); v0=min(v0,.375)          # out of the river, down as far as where the sheep drink on the last page
        for dv,h,k in((.35,34,3),(.285,25,2),(.20,28,1),(.115,31,0),(0.,66,-1)):
            v=v0-dv
            if v<.015: continue
            x,y=brookat(v); f=.55+.55*v; w=vt+dv*7
            if k==3: S.sprite(Q_%13,CX+x,y+4+1.*math.sin(step(vt)*2.6),h=h*1.5*f,rot=2*math.sin(step(vt)*2.2),anchor=(.45,.42),crop=(0,0,1,.44),flip=True,edge=.6); G._ripple(S,CX+x,y+5,h*1.1*f,vt,0,WATER,{},9)
            elif k>=0: G.gosling(S,CX+x,y+4,h*1.25*f,w,'swim',flip=True,seed=k+1,water=WATER)
            else: G.goose(S,CX+x,y+4,h*f,vt,'swim',flip=True,water=WATER)
    if p>=CUE[1]+.25: G.fish(S,CX-640.,498.,54.,vt,'bucket')          # and somebody has gone in: his bucket stands on the bank
    d=p-DOOR_
    if d>=0:          # the porter brings the door back, puts it down, and is gone
        if d<.375: G.door(S,CX+lerp(1030.,886.,clamp(step(d)/.375)),304.,128.,vt,'carry',flip=True)
        elif d<.75: G.door(S,CX+886.,304.,128.,vt,'down',u=clamp((d-.375)/.25),flip=True)
        else: G.doorpiece(S,CX+886.,304.,144.,vt,rot=-9 if d>=.875 else -4)
WATER=(.40,.60,.76); DOOR_=HATS_+.125
def sitter(S,t):
    """drawn with the camera of the painter (scenes/s02/scene.py, painter())"""
    y=334; H=386; q=H/430.; s=H/2135; S.sprite('assets/cut/s18/panel_sitter.png',1262+(1188-180-966)*s,y-2060*s+(140-176)*s,scale=2*s,anchor=(0,0),edge=0)
# ================================================================ in the border: name -> place that the vine must have reached
PLACES=dict(cloth=(-1347,0),nest=(1206,-242),scarf=(1290,820),rider=(724,-752),head=(-1310,-588),lantern=(1341,-560))
UX_=[(-99,-338.),(1.125,-306.),(1.25,-250.),(1.375,-190.),(1.5,-178.)]; UR_=[(-99,0.),(1.125,-7.),(1.25,-5.),(1.375,-7.),(1.5,8.),(1.625,0.)]
def front(S,u):
    """called by child18.home(): before the child, in front of the Marotte's stick"""
    wronghome(S,u); m=step(u+M1+1e-4); x=float(pick(m,UX_)); r=float(pick(m,UR_)); q=8.+m%2; G.umbrella(S,x,1004,112,q,'hold',rot=r); a=math.radians(r); S.points([(x+5-math.sin(a)*66,937),(x+13-math.sin(a)*62,942)],[(17,7),(5,11)],(.13,.27,.60,.92))          # it stands on the tail of the snail and rides off with it (scenes/s19/jokes19.py goes on); it has caught some of his paint
def page(S,p,skip=()):
    on=lambda k:k not in skip
    if on('cloth'): a,b=(-1470,-84),(-1226,-96); thread(S,[a,(-1347,-74+1.5*math.sin(p*TAU/4)),b],width=5.,shadow=.3); G.cloth(S,-1347,-78+1.5*math.sin(p*TAU/4),168,p,'line')
    if on('nest'): thread(S,[(1209,-352),(1207,-335),(1206,-312)],width=4.5,shadow=.25); G.nest(S,1206,-318,152,p,'house')
    if on('scarf'): G.longneck(S,1322,912,196,p,'warm',scarf=1.,flip=True); G.knitter(S,1226,872,92,p,'lap')
    if on('rider'): G.sow(S,722,-650,190,p,'stand',flip=True,bright=1.12)          # she stands in her curl, he sits on her the wrong way round
    if on('head'): bighead(S,-1310,-600,p)
    if on('lantern'): lantern(S,1349,-486,p)
TAU4=TAU/4
def offended(S,x,y,h,t):
    """the sun on its nail, crooked: it was used as a cork. It keeps its eyes shut; once in 4 seconds it opens them for a moment"""
    p=step(t); r=11+1.8*math.sin(p*TAU4); q=math.radians(r); nx,ny=x,y-h*.66; x,y=nx-math.sin(q)*h*.60,ny+math.cos(q)*h*.60; F=dict(shadow=.35,shadow_off=(4,6),shadow_blur=8); B='assets/cut/s05/'
    S.sprite(B+'sun2_rays.png',x,y,w=h*1.60,rot=r,**F); S.sprite(B+('sun2_awake.png' if 1.<=p%4<2. else 'sun2_asleep.png'),x,y,h=h*.98,rot=r,**F); S.sprite('assets/cut/gags/sun/nail.png',nx,ny,h=h*.18,anchor=(.4,.4),**F)
def bighead(S,x,y,p):
    """the giant head of the farmyard looks out of a curl of the vine and chews, quite calm"""
    u=p%4; n='chewL' if u<.5 or 1.<=u<1.5 else 'chewR' if u<2. else 'shut'; S.sprite(f'assets/cut/s28/lit/head_{n}.png',x,y,w=232.,anchor=(.5,.8),rot=1.2*math.sin(p*TAU4),shadow=.42,shadow_off=(5,8),shadow_blur=9,bright=1.25,contrast=.8)
def lantern(S,x,y,p):
    """the paper lantern hangs in its curl and swings a little; its light breathes"""
    g=.95+.07*math.sin(p*TAU4*2); r=3.5*math.sin(p*TAU4); h=236.; X,Y=x,y-h; S.points([(x,y-h*.52)],[(h*1.0,h*1.0)],(1.,.55,.16,.20*g)); thread(S,[(x+2,Y-26),(x,Y+4)],width=4.,shadow=.2,fray=False); S.sprite('assets/cut/s28/lit/lantern_1.png',X,Y,h=h,anchor=(.5,.015),rot=r,tint=(1.2*g,1.12*g,g),shadow=.4,shadow_off=(5,8),shadow_blur=8)
def drops(S,p):
    """blue paint drips from his brush"""
    for i in range(2):
        u=((step(p)+i*2.)%4)/4.
        if u<.16: v=u/.16; S.points([(-334-6*i,868+v*v*26)],[(7,10+5*v)],(.13,.27,.60,.95))
def star(S):
    """beside the page, on the real wood, where the one with the broom swept it"""
    S.sprite('assets/cut/s10/star05.png',1842.,352.,w=52.,rot=17,bright=.62,shadow=.5,shadow_off=(3,5),shadow_blur=5)
def setup(S):
    G.setup(S,'knitter longneck official goose umbrella door nest cloth fish sow queue sun'); PD._load(S); S.tex('assets/cut/s18/panel_sitter.png')
