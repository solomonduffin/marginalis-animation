"""s18 / s19: the people of the margin, on the finished page. Page units. C=Cast(S); C.draw(S,t) ; everything loops in 4 seconds, so 32 states at 8 a second are a perfect loop.
 C.T[name] = when somebody is settled; before that they arrive (hop, fly, climb). t large = all settled."""
import json,math,sys,importlib.util,os
import numpy as np
from kit import *
from kit.motion import clamp,smooth
from kit.puppet import Puppet,mat
from kit.page import thread,leaves,names,_ribbons,A as PA,resample
from kit.outsider import outsider
import layout as LY
def _load(name,path): sp=importlib.util.spec_from_file_location(name,path); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
dm=_load('dm18','scenes/t_drolleries/moves.py'); wm=_load('wm18','scenes/t_world/moves.py'); hm=_load('hm18','scenes/t_heavenhell/moves.py')
K='assets/cut/s18/'; TAU=2*math.pi
class Mini(Puppet):
    """a shared puppet at small size: poses and points may still be given in the big puppet's pixels"""
    def __init__(s,S,n): super().__init__(S,K+'mini/'+n); s.k=s.rig['mini']; s.name=n
    def solve(s,x,y,height,pose=None,*a,**k):
        pose={n:((v[0],v[1]*s.k,v[2]*s.k,*v[3:]) if n!='root' and isinstance(v,(tuple,list)) and len(v)>2 else v) for n,v in (pose or {}).items()}; return super().solve(x,y,height,pose,*a,**k)
    def pt(s,M,part,px,py): return s.point(M,part,px*s.k,py*s.k)
def L(p,n=1,ph=0.): return math.sin(TAU*(n*p/4+ph))
def cyc(p,rows):
    """face by time in the 4 second loop"""
    return pick(p%4,rows)
def bl(p,at,base='calm',alt='blink'): u=(p-at)%4; return alt if u<.13 else base
SH=dict(shadow=.40,shadow_off=(4,6),shadow_blur=7,rim=.25)
# who: puppet, x, y (feet), height, flip, arrival (kind, dx, dy, hops)
WHO=dict(
 rabbitA=('rabbit',-1098,1012,262,0,('hop',420,-120,4)), rabbitB=('rabbit_horn',-858,1016,258,1,('hop',520,-150,4)),
 worrier=('worrier',-1430,912,225,0,('hop',500,-160,5)), nurikabe=('nurikabe',-1352,1118,176,0,('slide',420,60,3)), whome=('whome',-1246,896,200,0,('hop',430,-60,4)),
 laundry=('laundry',-1104,742,218,1,('hop',430,120,5)), oni=('oni',-1262,474,262,0,('hop',560,150,5)), angel=('little_gold',-1192,150,318,1,('fly',420,260,0)), cock=('cock',-1062,252,146,1,('hop',300,40,3)),
 lord=('lord_feather',-1228,-206,262,0,('hop',520,140,4)), simurgh=('simurgh',-1322,-752,240,0,('fly',900,420,0)), cloak=('cloak_one',-1006,-618,216,0,('hop',150,330,3)),
 green=('ethiopian_green',-326,-640,156,0,('fly',60,520,0)), sun=('nasca_sun',60,-634,280,0,('rise',0,300,0)), halo=('ethiopian_halo',372,-632,160,0,('fly',-60,520,0)),
 tengu=('tengu_toy',706,-706,232,1,('hop',-160,330,3)), elA=('elephant_blue',1046,-612,238,0,('hop',-260,340,3)), elB=('elephant_pink',1398,-742,232,0,('fly',-420,520,0)),
 lantern=('lantern',1346,-500,214,0,('fly',-460,260,0)), neck=('neck',1452,-92,238,0,('hop',-560,120,4)),
 dog=('dog',1322,196,232,0,('hop',-420,60,4)), pig=('pig',1476,330,206,1,('hop',-560,80,5)), cat=('cat',1098,318,212,0,('hop',-300,90,3)),
 sknight=('snail_knight',1388,588,198,0,('slide',300,30,0)), spear=('rabbit_spear',1106,598,214,0,('hop',-300,-60,3)),
 sulker=('sulker',1112,828,206,0,('hop',-380,60,4)), hell=('hellmouth',1372,1112,320,0,('hop',-560,-90,5)), giant=('giant',936,1012,262,1,('hop',-300,-150,4)),
 sewer=('sewer',776,1062,208,1,('hop',-220,-60,3)), stocking=('stocking',640,1046,208,0,('hop',-160,-40,3)))
ORDER=['sun','simurgh','green','halo','cloak','tengu','lantern','elA','elB','lord','angel','cock','oni','laundry','neck','cat','dog','pig','spear','sknight','whome','sulker','rabbitA','rabbitB','worrier','nurikabe','sewer','stocking','giant','hell']
FR=[('a',1138,-330,112,44),('c',1444,-392,104,30),('b',1222,-196,92,70),('d',1110,-176,74,40),('e',1318,-206,84,60)]          # polyhedra as fruit: x, y, size, stalk
HOUSES=[(0,-806,-716,138,62),(1,-640,-690,130,46),(2,-478,-722,138,70)]                                                     # birdhouses: top x, y, height, string
BIRDS=((-1200,1100,66,0,0,0),(-960,-430,64,1,0,1),(1000,-470,66,0,0,0),(-560,1120,60,1,0,1),(560,-600,58,1,0,1),(1530,-560,58,0,0,0),(-1500,-560,60,0,0,1),(820,640,62,0,0,0))
def sag(a,b,s,n=9): return [(a[0]+(b[0]-a[0])*i/(n-1),a[1]+(b[1]-a[1])*i/(n-1)+4*s*(i/(n-1))*(1-i/(n-1))) for i in range(n)]
class Cast:
    def __init__(s,S,only=None):
        s.S=S; s.P={k:Mini(S,v[0]) for k,v in WHO.items() if only is None or k in only}; s.T={k:-99. for k in list(WHO)+['line','houses','fruit','cards','sprig','drip']+[f'bird{i}' for i in range(len(BIRDS))]}; s.dur={}
        s.fr={k:S.tex(K+f'fruit_{k}.png') for k in 'abcde'}; s.ho=[S.tex(K+f'house{i}.png') for i in range(3)]; s.card=[S.tex(K+f'card{i}.png') for i in range(5)]; s.back=S.tex(K+'cardback.png'); s.tub=S.tex('assets/cut/cast/tub.png'); s.finch=S.tex(K+'finch.png'); s.bee=S.tex(K+'bee_eater.png')
        s.sheet=S.tex(K+'sheet.png'); s.robe=S.tex(K+'robe_s.png'); s.hat=S.tex('assets/cut/cast/hat_of_order.png'); s.straw=S.tex('assets/cut/cast/hat_straw.png'); s.pot=S.tex('assets/cut/s02/pot.png'); s.sprig=S.tex('assets/cut/page/sprig_acanthus_a.png'); s.sprig2=S.tex('assets/cut/page/sprig_acanthus_b.png'); s.crown=S.tex('assets/cut/fool/motley/crown.png'); s.M={}
    # ---------------------------------------------------------------- arriving
    def arrive(s,k,p):
        """None = not here yet; else dx,dy,rot,squash,moving"""
        T=s.T[k]; kind,ax,ay,n=WHO[k][5]; D=s.dur.get(k,.42*max(n,3)); u=(p-(T-D))/D
        if kind=='none': return (0,0,0,1.,0)
        if u<0: return None
        if u>=1:
            i=round((p-T)*8); return (0,0,0,(.84,.93,1.05,1.)[i] if i<3 and kind=='hop' else 1.,0)
        d=1 if ax<0 else -1
        if kind=='hop': v=u*n; i=int(v); f=v-i; e=(i+f)/n; h=(95 if i<n-1 else 130)*4*f*(1-f); return (ax*(1-e),ay*(1-e)-h,d*(-9+18*f),1.07 if .15<f<.85 else .88,1)
        if kind=='slide': return (ax*(1-u),ay*(1-u),2*math.sin(p*9),1.,1)
        if kind=='rise': e=back_out(u); return (0,ay*(1-e),0,1.,1)
        e=ease_out(u,2.2); return (ax*(1-e)+90*math.sin(u*3.1)*(-d),ay*(1-e)-60*math.sin(u*3.14),d*14*(1-u),1.,1)
    def grown(s,k,p,n=4): u=clamp((p-s.T[k])/(n/8)); return 0. if u<=0 else back_out(u)
    # ---------------------------------------------------------------- one person
    def one(s,S,k,t,p,x=None,y=None,**over):
        n,X,Y,h,fl,_=WHO[k]; a=s.arrive(k,p)
        if a is None: return
        dx,dy,ro,sq,mv=a; x=X+dx; y=Y+dy; f=getattr(s,'p_'+k); q,face,kw=f(p,mv); fx={**SH,**kw}; fl=fx.pop('flip',fl)
        s.M[k]=s.P[k].draw(x,y,h,t=t,pose=q,face=face,flip=bool(fl),rot=ro+fx.pop('rot',0),squash=sq*fx.pop('sq',1.),seed=sum(map(ord,k))%97,jitter=.5,**{**fx,**over}); return x,y,s.M[k]
    # poses: (pose, face, extra)
    def p_rabbitA(s,p,mv): return (dict(armR=-6+4*(L(p,1)>.6),head=3*L(p,1,.1),earL=5*L(p,2),earR=-4*L(p,2,.2)) if not mv else dm.hop(p),'happy' if mv else bl(p,1.2),{})
    def p_rabbitB(s,p,mv): return (dict(armR=-4+3*L(p,1,.3),head=2*L(p,1,.4),earL=4*L(p,2,.1),earR=-4*L(p,2,.3)) if not mv else dm.hop(p),'happy' if mv else cyc(p,[(0,'calm'),(1.5,'us'),(2.25,'blink'),(2.375,'us'),(3.0,'smug')]),dict(hide=('horn',)))
    def p_worrier(s,p,mv): return (dict(foreL=3*L(p,8),wingL=5*L(p,1),wingR=-3*L(p,1),head=2*L(p,1,.3),tail=7*L(p,1,.6)),'shock' if mv else cyc(p,[(0,'worry'),(2.0,'peek'),(3.0,'relief')]),{})
    def p_nurikabe(s,p,mv): return (wm.stride('nurikabe',p) if mv else dict(head=1.6*L(p,1),body=.6*L(p,1,.2)),'happy' if mv else 'blink',dict(sq=1+.014*L(p,1)))
    def p_whome(s,p,mv): return (dict(foreL=5*max(0,L(p,4))*(p%4<1.5)),bl(p,2.6,'who' if (p%4)<1.5 else 'innocent','innocent'),{})
    def p_laundry(s,p,mv): return (dict(tail=10*L(p,2),head=3*L(p,1),armL=2*L(p,1),armR=2*L(p,1)) if not mv else dict(legL=11*math.sin(p*13),legR=-11*math.sin(p*13),tail=12*math.sin(p*9)),'tired' if mv else cyc(p,[(0,'happy'),(2.5,'tired'),(3.1,'happy')]),dict(show=('basket',)))
    def p_oni(s,p,mv): return (dict(hand=18*L(p,2),sleeve=4*L(p,2,.05),head=4*L(p,1),jaw=4*max(0,L(p,2))) if not mv else wm.stride('oni',p),cyc(p,[(0,'happy'),(1.8,'left'),(2.4,'right'),(3.0,'blink'),(3.125,'happy')]) if not mv else 'shock',{})
    def p_angel(s,p,mv):
        if mv: w=math.sin(p*12); return dict(wingL=16*w,wingR=-16*w,armL=-24+6*w,armR=24-6*w,foreL=-10,foreR=10,skirt=5*math.sin(p*6),head=4),'calm',dict(flip=0)
        b=L(p,1); return dict(head=8+1.5*b,armL=-66,foreL=-96+2*b,handL=-14,armR=66,foreR=98-2*b,handR=14,wingL=-22+1.5*b,wingR=16-1.5*b,skirt=-3+b),'sleep',dict(rot=-80,sq=1+.012*b)          # the little gold one of scene 13, asleep on the scroll
    def p_cock(s,p,mv): return (dm.hop(p) if mv else dict(head=5*L(p,2),lamp=14*L(p,2,.8),tail=5*L(p,2,.3)),bl(p,.5),dict(parts_fx=dict(lamp=dict(glint=.5))))
    def p_lord(s,p,mv): u=ramp(p%4,.3,.8)-ramp(p%4,2.8,3.3); return (wm.stride('lord_feather',p) if mv else dict(torso=-3*u,head=-3*u+2*L(p,1),apron=3*L(p,1),shield=-6*u),bl(p,3.6,'down' if u>.3 else 'calm','down'),{})
    def p_simurgh(s,p,mv): return (add(wm.flap('simurgh',p,1.4 if mv else .5,1. if mv else .55),wm.tailwave(p)) if mv else dict(wingL=10*L(p,1),wingR=-10*L(p,1),head=6*L(p,1,.3),tailA=6*L(p,1,.5),tailA2=10*L(p,1,.4),tailB=7*L(p,1,.45),tailC=6*L(p,1,.6),tailC2=10*L(p,1,.5)),'left',{})
    def p_cloak(s,p,mv): return (wm.stride('cloak_one',p) if mv else dict(hood=4*L(p,1),clawR=8*L(p,2),train=5*L(p,1,.4)),cyc(p,[(0,'peek'),(1.4,'calm'),(2.0,'left'),(2.7,'peek')]),{})
    def p_green(s,p,mv): return (dict(wingL=5*L(p,1),wingR=-5*L(p,1),tipL=6*L(p,1,-.12),tipR=-6*L(p,1,-.12)) if not mv else wm.flap('ethiopian_green',p,1.6),cyc(p,[(0,'fwd'),(1.6,'right'),(2.8,'blink'),(2.95,'fwd')]),{})
    def p_halo(s,p,mv): return (dict(wingL=5*L(p,1,.4),wingR=-5*L(p,1,.4),tipL=6*L(p,1,.28),tipR=-6*L(p,1,.28)) if not mv else wm.flap('ethiopian_halo',p,1.6),cyc(p,[(0,'fwd'),(1.1,'left'),(2.4,'blink'),(2.55,'fwd')]),{})
    def p_sun(s,p,mv):
        q={f'ray{i:02d}':9*L(p,1,i/9.) for i in range(18)}; return (q,cyc(p,[(0,'calm'),(2.2,'down'),(3.0,'calm')]),dict(glint=.8,shadow=.45))
    def p_tengu(s,p,mv): return (wm.stride('tengu_toy',p) if mv else dict(toy=11*L(p,2),head=10+4*L(p,2,.1),fan=10*L(p,4),wing=6*L(p,1)),'happy' if mv else cyc(p,[(0,'up'),(2.5,'shock'),(2.9,'up')]),{})
    def p_elA(s,p,mv): u=max(0,L(p,2,.0)); return (dict(trunk=-26*u+6,head=-7*u,armA=8*u,armB=-6*u,wingA=5*L(p,1),wingB=5*L(p,1)) if not mv else wm.stride('elephant_blue',p),'happy' if u>.3 else 'up',{})
    def p_elB(s,p,mv): u=max(0,L(p,2,.5)); return (dict(trunk=26*u-6,head=7*u,armA=8*u,armB=-6*u,wingA=5*L(p,1,.3),wingB=5*L(p,1,.3)) if not mv else wm.flap('elephant_pink',p,1.8),'happy' if u>.3 else 'up',{})
    def p_lantern(s,p,mv): return (dict(body=3.5*L(p,1),hair=8*L(p,1,-.15)),cyc(p,[(0,'calm'),(1.3,'left'),(2.4,'blink') if 0 else (2.4,'down'),(3.2,'right')]),dict(bright=1.05))
    def p_neck(s,p,mv): u=ramp(p%4,.4,.9)-ramp(p%4,2.9,3.4); return (dm.hop(p) if mv else dict(neckB=-3-6*u,neckA=2-7*u+2*L(p,4)*u,head=-4+14*u,tail=8*L(p,2)),'us' if .0<(p%4)<.3 else bl(p,2.0,'happy' if u>.5 else 'calm'),{})
    def p_dog(s,p,mv): return (dm.play(p,'dog',2.) if not mv else dm.beast_walk(p,2.),'calm',{})
    def p_pig(s,p,mv): return (dm.play(p+.25,'pig',2.) if not mv else dm.beast_walk(p,2.),bl(p,1.5),{})
    def p_cat(s,p,mv): return (dm.play(p,'cat',2.) if not mv else dm.beast_walk(p,2.),cyc(p,[(0,'happy'),(2.5,'calm'),(3.3,'us')]),{})
    def p_sknight(s,p,mv): return (dm.charge(p,.5),'angry',{})
    def p_spear(s,p,mv): return (dm.hop(p) if mv else dict(head=3*L(p,1),spear=16+3*L(p,2),armR=2*L(p,2),earL=5*L(p,2,.2)),cyc(p,[(0,'calm'),(2.2,'us'),(2.7,'blink'),(2.85,'calm')]),{})
    def p_sulker(s,p,mv): return (dict(earL=-8+5*L(p,2),earR=8-5*L(p,2),head=3*L(p,1),arms=1.5*L(p,1)),'shock' if mv else cyc(p,[(0,'sulk'),(1.6,'peek'),(2.4,'happy'),(3.4,'sulk')]),{})
    def p_hell(s,p,mv): return (add(dm.trot(p),dict(head=-12)) if mv else dict(head=-10+3*L(p,1),demon=(3*L(p,1),0,6*L(p,1,.2)),woman=(2*L(p,1,.4),0,5*L(p,1,.5)),manR=(0,0,6*L(p,1,.7))),'happy' if mv else cyc(p,[(0,'calm'),(1.4,'us'),(2.2,'blink'),(2.325,'happy')]),dict(hide=('flames',)))
    def p_giant(s,p,mv): return (dict(head=3*L(p,1),crown=-3*L(p,1,-.12),foreL=12+4*L(p,1),armL=8),'happy' if mv else cyc(p,[(0,'shy'),(1.8,'happy'),(3.4,'shy')]),{})
    def p_sewer(s,p,mv): return (dict(head=3*L(p,1),foreR=6*L(p,2),tail=6*L(p,2),torso=1.5*L(p,1)),bl(p,.9,'happy','concentrate'),{})
    def p_stocking(s,p,mv): return (dict(head=4*L(p,1,.5),tail=12*L(p,1),arms=3*L(p,2)),bl(p,2.9,'happy','worry'),{})
    def p_snail(s,p,mv): return (dict(eyeL=9*L(p,1),eyeR=-8*L(p,1,.2),feelL=12*L(p,2),feelR=-10*L(p,2,.3),neck=(-3+2*L(p,1),0,0),head=(-3,0,0)),bl(p,1.9),{})
    # ---------------------------------------------------------------- things
    def cards(s,S,t,p):
        g=s.grown('cards',p)
        if g<=0: return
        x,y=-978,1024; S.sprite(s.tub,x,y,w=108*g,anchor=(.5,1),shadow=.4,shadow_off=(4,5),shadow_blur=6,rim=.25)
        for i,(dx,r,c) in enumerate(((-24,-16,3),(6,12,2),(26,-30,4))): S.sprite(s.card[c],x+dx*g,y-(97+3*i)*g,h=54*g,rot=r+90,sx=.42,anchor=(.5,.5),shadow=.3,shadow_off=(1,2),shadow_blur=2)
    def fan(s,S,k,p,back=False):
        """a hand of cards at the paw"""
        M=s.M.get(k); g=s.grown('cards',p)
        if M is None or g<=0: return
        P=s.P[k]; x,y=P.point(M,'armR',P.S.tex(os.path.join(P.dir,P.parts['armR']['img'])).size[0]*.86,P.S.tex(os.path.join(P.dir,P.parts['armR']['img'])).size[1]*.16); f=-1 if WHO[k][4] else 1; j=1.5*L(p,2,.2 if back else .7)
        for i,a in enumerate((-30,-8,14,36)): S.sprite(s.back if back else s.card[(i*2+1)%5],x+2*f,y+4,h=60*g,rot=(a+j*(i==2)*3)*1.+f*8,anchor=(.5,.95),shadow=.3,shadow_off=(1.5,2),shadow_blur=2.5,rim=.2)
    def line(s,S,t,p):
        k=clamp((p-s.T['line'])/.75)
        if k<=0: return
        a,b=(-1528,506),(-1066,482); Q=sag(a,b,20+3*L(p,1)); thread(S,Q,k=k,width=5.5,shadow=.3)
        for i,(u,tex,h,an) in enumerate(((.13,s.hat,48,.5),(.31,s.robe,180,.5),(.55,s.sheet,104,.5),(.75,s.hat,46,.5),(.88,s.straw,34,.5))):
            g=clamp((p-s.T['line']-.5-i*.25)/.375); g=back_out(g) if g>0 else 0
            if g<=0: continue
            j=u*8; i0=min(7,int(j)); x=Q[i0][0]+(Q[i0+1][0]-Q[i0][0])*(j-i0); y=Q[i0][1]+(Q[i0+1][1]-Q[i0][1])*(j-i0); w_=4*L(p,1,-u*.6)+2*L(p,2,u)
            S.sprite(tex,x,y-3,h=h*g,anchor=(an,.02),rot=w_,sx=.9 if tex is s.robe else 1,wave=(3.2 if tex in(s.sheet,s.robe) else 0.01,170,p*TAU/4*2+i,1),wave_pin='top',shadow=.36,shadow_off=(6,8),shadow_blur=8,rim=.2)
            if tex in(s.sheet,s.robe): 
                for d in(-1,1): S.sprite(s.card[0],x+d*(38 if tex is s.sheet else 14),y+2,w=5,h=None,sy=1.2,tint=(.62,.42,.25),sat=0,shadow=.3,shadow_off=(1,1),shadow_blur=2)
    def houses(s,S,t,p):
        for i,(j,x,y,h,st) in enumerate(HOUSES):
            g=s.grown('houses',p-i*.35)
            if g<=0: continue
            r=2.2*L(p,1,i*.31); a=math.radians(r); X=x-math.sin(a)*0; thread(S,[(x+3,y-st),(x+1,y-st*.5),(x,y+4)],width=4.5,shadow=.25); w=h*1.02
            S.sprite(s.ho[j],x,y,h=h*g,rot=r,anchor=(.52,.06),shadow=.42,shadow_off=(6,8),shadow_blur=8)
            q=(p+i*1.3)%4
            if g>=.99 and i!=1:                                   # somebody at the door
                u=0 if q<.5 else 1 if q<2.2 else 0
                if u: S.sprite(s.finch if i==0 else s.bee,x-13+(3 if i else 0),y+h*.66,h=h*.40,rot=r+(6 if i==0 else -10)+4*(int(p*8)%6==0),anchor=(.42,.62),flip=i==2,shadow=.35,shadow_off=(2,3),shadow_blur=3)
            if g>=.99 and i==1: S.sprite(s.finch,x-2,y+4,h=46,rot=-10+3*L(p,4)*(q<1),anchor=(.45,.80),flip=q>2.4,shadow=.35,shadow_off=(2,3),shadow_blur=3)
    def fruit(s,S,t,p):
        for i,(k,x,y,h,st) in enumerate(FR):
            g=s.grown('fruit',p-i*.22)
            if g<=0: continue
            r=2.6*L(p,1,i*.23); _ribbons(S,PA+'stem_green.png',[(resample([(x+9,y-h*.5-st),(x+3,y-h*.5-st*.5),(x,y-h*.40)],5.),5.2,.1*i)]); S.sprite(s.fr[k],x,y-h*.5,h=h*g*1.08,rot=r,anchor=(.5,.02),shadow=.42,shadow_off=(5,7),shadow_blur=7,rim=.3)
        g=clamp((t-s.T['fruit']-1.)/.9)
        if g>0: x,y=1268,-372; _ribbons(S,PA+'stem_green.png',[(resample([(x+14,y-78),(x+5,y-58),(x,y-34)],5.),5.2,.4)]); outsider(S,t,x,y+2,38*smooth(g),open=smooth(g))
    def leaf(s,S,rows): leaves(S,rows,shadow=.3)
    def birds(s,S,t,p):
        for i,(x,y,h,f,r,b) in enumerate(BIRDS):
            g=s.grown(f'bird{i}',p)
            if g<=0: continue
            q=(p+i*.77)%4; hopx=(6 if 1<q<2.5 else 0)*(1 if f else -1); S.sprite(s.bee if b else s.finch,x+hopx,y,h=h*g,rot=r+(12 if 2.9<q<3.15 or 3.3<q<3.5 else 0)*(1 if f else -1),anchor=(.45,.80 if not b else .72),flip=bool(f),shadow=.35,shadow_off=(3,4),shadow_blur=4)
    def draw(s,S,t,skip=(),p=None):
        p=step(t) if p is None else p; s.M={}
        s.houses(S,t,p); s.fruit(S,t,p); s.line(S,t,p)
        g=s.grown('sprig',p,6)
        if g>0: r=2*L(p,1); S.sprite(s.sprig2,1366,874,h=262*g,rot=-62+r,anchor=(.18,.98),shadow=.4,rim=.2); S.sprite(s.sprig,1384,874,h=236*g,rot=-32-r,anchor=(.12,.98),shadow=.4,rim=.2)
        for k in ORDER:
            if k in skip or k not in s.P: continue
            if k=='rabbitA': s.cards(S,t,p)
            o=s.one(S,k,t,p)
            if o is None: continue
            x,y,M=o
            if k=='rabbitA' and s.arrive(k,p)[4]==0: s.fan(S,k,p)
            if k=='rabbitB' and s.arrive(k,p)[4]==0: s.fan(S,k,p,True); S.sprite(s.card[1],x+40,y-108,h=54,rot=24+4*L(p,1),anchor=(.5,.5),shadow=.3,shadow_off=(1.5,2),shadow_blur=2.5)
            if k=='lord' and s.arrive(k,p)[4]==0: s.pour(S,t,p,x,y)
            if k=='giant' and s.arrive(k,p)[4]==0: q=s.P[k].pt(M,'foreL',60,150); s.leaf(S,[(names('flower')[2],q[0],q[1],-78+5*L(p,1),62)])
            if k=='elB' and s.arrive(k,p)[4]==0: u=(p%2)/2; v=(p%4)<2; a,b=(1132,-772),(1300,-836); w=u if v else 1-u; S.sprite(s.fr['d'],a[0]+(b[0]-a[0])*w,a[1]+(b[1]-a[1])*w-150*u*(1-u)*1.6,h=46,rot=p%4*180,shadow=.3)
        s.birds(S,t,p)
    def pour(s,S,t,p,x,y):
        q=p%4; u=ramp(q,.3,.8)-ramp(q,2.8,3.3); px,py=x-104,y-136; S.sprite(s.pot,px,py,h=56,rot=8-52*u,anchor=(.55,.5),shadow=.35,shadow_off=(3,4),shadow_blur=4,rim=.25)
        if u>.7 or 2.8<q<3.4:
            r=np.random.RandomState(3); n=26; f=((p*1.5+r.rand(n))%1); f=f[(f*.7<q-.7)&(f*.7>q-3.1)]; m=len(f); xy=np.stack([px-24-16*f+r.normal(0,3,m)*f,py+12+150*f*f+20*f],1); S.points(xy,np.stack([4+r.rand(m)*3,9+r.rand(m)*5],1),(.16,.34,.66,.95))
