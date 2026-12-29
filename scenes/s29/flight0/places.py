"""What stands in the five places, who flies in the river, and he himself. All in way s, sideways u, heights of a man."""
import math,numpy as np
from kit import rnd,step,add,dangle
from kit.tear import tear
import flight as F, jokes, him as HE, take
from kit import chaosfool as CF, gags, tear as TR
R=lambda *k:rnd(*k)
def hole(t):
    """where his cold light comes from: x,y,z,strength"""
    if t<3: X,Z=F.at(-1.,0.); return (float(X),4.6,float(Z),1.4*(1-float(F.sm(1.4,2.6,t))))
    X,Z=F.at(126.,-16.); return (float(X),7.5,float(Z),1.6*float(F.sm(11.3,12.3,t)))
fl=lambda i:f'flame{(0,1,2,3,5)[int(R("fl",i)*5)]}'
def burn(L,s,u,w,y,n=3,h=1.2,k=0):
    """fire on something: n tongues side by side"""
    for i in range(n): q=(i+.5)/n-.5; hh=h*(.7+.7*R('b',s,u,i)); F.put(L,fl(s*7+i),s-.12-.02*i,u+q*w,hh,y=y+.15*h*(R('by',s,i)-.5)-hh*.12,flip=R('bf',s,i)<.5,mode=1,sx=1.1*w/n/hh*1.3 if w/n>hh*.8 else 1.)
def smoke(L,s,u,h,y,rot=0,a=.95,tint=(.8,.7,.75)): F.put(L,f'smoke{int(R("sm",s,u)*5)}',s,u,h,y=y,rot=rot,flip=R('sf',s,u)<.5,mode=4,a=a,tint=tint)
def build(L,J):
    P=lambda *a,**k:F.put(L,*a,**k)
    # ------------------------------------------------ ground scatter: tufts and tongues of fire that stream under us
    for i in range(1500):
        s=17+98*R('ts',i); u=(R('tu',i)-.5)*2; u=math.copysign(abs(u)**1.5*16,u)
        if 77<s<95.5: continue
        if s<49 and abs(u-1.2*math.sin(s*.21))<3.6: continue
        P(('tuft0','tuft1','tuft2')[i%3],s,u,.16+.16*R('th',i),tint=(1.1,.9,.55) if s>49 and s<77 else (.8,.85,.6),lean=1.)
    for i in range(560):
        s=8+140*R('fs',i); u=(R('fu',i)-.5)*2; u=math.copysign(1.6+abs(u)**1.4*24,u)
        if 14<s<148: continue      # no cones of flame on the bare grass: in the four pictures only things burn
        if s<49 and abs(u-1.2*math.sin(s*.21))<3.8: continue
        P(fl(i),s,u,(.35+.9*R('fh',i)**2)*(1.3 if 49<s<77 else 1.),mode=1,flip=i%2==0,lean=1.,y=-.08)
    for i in range(130):      # columns of smoke in the distance and beside the way
        s=6+158*R('ss',i); u=math.copysign(6+26*R('su',i),R('sv',i)-.5); w=77<s<95.5
        if w or s>112: continue
        smoke(L,s,u,3+6*R('sh',i),.5+7*R('sy',i),rot=(R('sr',i)-.5)*50)
    # ------------------------------------------------ MAY: the bridge, the boat, the castle on the right, the barn, the round trees
    [P(n,31.,u,4.2,y=-.62-float(F.height(np.array(31.),np.array(u))),yaw=0) for n,u in(('bridge_l',-4.23),('bridge_r',4.23))]
    P('riders',31.12,-4.9,2.1,y=2.75,flip=True)      # the place in the middle of the bridge is his (him.py)
    P('castle_may',45,10.5,8.5,y=-.3,flip=False); burn(L,44.8,11.5,4,5.5,3,2.2); P('barn',43,-9.,4.6,y=-.3); burn(L,42.8,-9.5,6.,3.2,4,2.2)
    for i,(n,s,u,h) in enumerate([('t_mayr',22,-7.5,5.5),('t_round',24,8.5,4.6),('t_mayr',27,8.8,6.),('t_bapl',28,-9.5,7),('t_clump',35,-9,6),('t_mayr',37,7.6,6.4),('t_mayr',39,-8.0,5.),('t_bapr',47,-6.4,6.5),('t_mayr',48,6.4,5.4),('t_clump',40,13,7),('t_bapl',20,12,7),('t_clump',19,-13,7),('t_bapl',33,17,8),('t_bapr',30,-17,8)]):
        P(n,s,u,h,y=-.2,flip=i%2==0,tint=(.95,.9,.75)); burn(L,s,u,h*.55,h*.62,3,h*.33)
    for i in range(26): P(('flagA','flagB')[i%2],18+30*R('ra',i),1.2*math.sin((18+30*R('ra',i))*.21)+math.copysign(3.5+.6*R('rb',i),i%2-.5),.8+.5*R('rc',i),y=-.1,flip=i%4<2,tint=(1.1,1.1,.9))
    for i,(s,u) in enumerate([(39.5,-2.3),(41,2.9),(43.5,-1.6)]): P('swan' if i%2 else 'swan2',s,u,.55,y=-.02,flip=u>0)
    # ------------------------------------------------ JULY: the hay cart on the left, the mowers, the wattle fence, everything on fire
    P('cart',60.,-5.6,4.4,y=-.1); burn(L,59.9,-6.6,2.4,2.5,4,1.9); [P('fence',72.5,-13+8.0*i,1.2,y=-.08,flip=i%2==1) for i in range(5)]; [P('fence',49.9,-13.5+8.0*i,1.15,y=-.08,flip=i%2==0) for i in (0,3,4)]; P('cart',69,7.2,4.4,y=-.1,flip=True); burn(L,68.8,8,2.4,2.4,4,2.2)
    P('red',61.5,-5.4,1.75,y=-.05,flip=False); P('second',63.5,3.0,1.8,y=-.05); P('raker',66,-4.4,1.45,flip=True); P('woman22',68.5,2.4,1.45); P('red',71,-6.6,1.7,flip=True)
    for i,(s,u) in enumerate([(54,6.8),(56,8.4),(59.5,7.6),(64,-7.5),(67,8.0),(72,8.4),(53,-7.),(73,-7.6),(60,9.5),(65,10.8),(70,-11),(62,-12)]):
        P('bundle',s,u,1.5+R('bh',i)*.9,y=-.15,flip=i%2==0,tint=(1.25,1.05,.7)); burn(L,s,u,1.6,.9,3,1.5+R('bk',i))
    for i,(n,s,u,h) in enumerate([('t_round',52,-11,4.6),('t_bapr',55,12,6.5),('t_mayr',63,-15,7),('t_clump',68,14,7.5),('t_mayr',74,-8,6),('t_bapl',75,9.5,7),('barn',73,16,6)]): P(n,s,u,h,y=-.2,flip=i%2==0,tint=(.95,.85,.65)); burn(L,s,u,h*.6,h*.6,3,h*.36)
    # ------------------------------------------------ WINTER: trunks, snow, the lit house
    for i,(n,s,u,h) in enumerate([('trunk0',76.6,1.75,8),('trunk1',78.5,-6.4,7.5),('trunk1',80,4.2,8),('w_ltree',83,6.6,8),('w_ltree',84.5,-8.8,7.6),('trunk1',86.8,2.8,8.5),('trunk0',90.5,-7.4,7.5),('w_oak',91,-7.5,9.5),('trunk0',92,3.9,7.5),('trunk1',95.,-6.6,8.5),('w_ltree',85,11,9),('w_ltree',89,-11,9),('w_oak',93,10,10),('w_ltree',80,-10,9),('w_ltree',94,15,9),('w_ltree',87,17,9),('w_ltree',83,-16,9)]): P(n,s,u,h,y=-.15,flip=i%3==1,tint=(.62,.66,.82) if n=='w_oak' else (.80,.86,1.02) if n[:2]=='tr' else (.75,.8,1.),cold=1.)
    for i in range(22): u=(6.2+1.7*(i//2)+R('we',i))*(1 if i%2 else -1); P('w_oak' if i%4==0 else 'w_ltree',95.4+1.6*R('wf',i),u,7.5+2.5*R('wg',i),y=-.2,flip=i%3==0,tint=(.55,.60,.78),cold=1.)      # the edge of the wood hides what burns behind it
    P('sq_antler_big',75.2,4.7,9.6,y=-.25,tint=(1.25,1.08,.98)); [P(('tuft0','tuft1','tuft2')[i%3],75.1-.12*(i%2),2.4+.30*i+.1*R('lt',i),.34+.22*R('lh',i),tint=(1.0,.88,.5),lean=1.) for i in range(18)]; P('in_dog_dragon',97.5,-3.4,4.4,y=-.1,tint=(.85,.82,.85)); P('w_house',90,7.2,5.4,y=-.3,tint=(.95,.95,1.1),cold=1.); pass
    P('wblue',87.6,1.5,1.2,cold=1.)
    # ------------------------------------------------ THE GOOD VALLEY, folded: walls of ploughland and meadow stand up, everything on them leans
    P('castle',114,-9.5,10,lean=.55,y=-1.4); burn(L,113.8,-11,5,6.6,3,2.6); P('knoll',119,9.5,9,lean=.5,y=-.8); P('town0',124,-15,9,lean=.4); burn(L,123.8,-15,6,5,3,3); P('town1',121,17,8,lean=.4); burn(L,120.8,17,5,5,3,3)
    for i,(n,s,u,h) in enumerate([('t_flora',99,-4.4,4.8),('t_mayr',101,6.4,4.4),('t_clump',103,-8.,5.),('t_mayr',103,8.6,5),('t_flora',106.5,7.8,5.2),('t_bapr',112,11.5,5),('t_clump',101,11.5,5),('t_mayr',119,11.,5),('t_round',121,-11,4)]): P(n,s,u,h,lean=.95,flip=i%2==0,y=-.15,tint=(1.05,1.,.85)); burn(L,s,u,h*.5,h*.6,2 if i%3 else 3,h*.34)
    P('plough',104.,-2.9,1.4,lean=.7); fearhouse(L)
    for i,(s,u) in enumerate([(100.5,3.4),(102.4,4.2),(107.,3.2),(112.4,4.0),(106.8,-4.8)]): P(('sheep1','sheep2','lamb1','pig','sheepg')[i],s,u,(.8,.9,.7,.7,1.1)[i],flip=i%2==0,lean=.6,rot=(R('sh',i)-.5)*20)
    events(P)
    # ------------------------------------------------ HELL: the hollow giant, rocks, gallows, the queue
    P('giant',F.GIANT,-13.4,11.5,y=-.7,yaw=0,tint=(1.5,1.4,1.3)); P('tower_toes',150,15,13,y=-.4,tint=(1.3,1.2,1.1)); P('mid_rock',148,20,6.5,y=-.3); P('house_woman',160,17,8.5,y=-.3,tint=(1.2,1.1,1.)); P('near_right',139,14.5,8.5,y=-1.2,tint=(1.2,1.1,1.)); P('gallows',146,-29,6.5); P('tree_man',165,-40,9,y=1.); P('rock_arch',150,-36,6.5); P('mid_rock',156,-46,8,flip=True,y=-.5); P('grasshopper_church',146,8.5,2.2)
    for i in range(18): s,u=(161+22*R('hf',i),-46+80*R('hg',i)); burn(L,s,u,6,.5+.9*R('hh',i),3,4.6+4.4*R('hi',i))
    for i in range(8): smoke(L,166+20*R('s2',i),-62+34*R('s3',i),8+7*R('s4',i),7+10*R('s5',i),rot=(R('s6',i)-.5)*60)
    Q=[n for n in J if J[n]['trad'] and J[n]['px']>300 and J[n]['arr']==0 and any(k in J[n]['pose'] for k in('walk','carr','stand','strid'))]
    for i in range(300):      # the queue winds through the whole land up to the mouth, everybody in good order
        q=i/299.; s=128+(F.MOUTH-129)*q; u=-4+(1-q)*12*math.sin(q*17.)+q*3.; h=.75+.3*R('qh',i); P(Q[int(R('qn',i)*len(Q))],s,u,h,flip=math.cos(q*17.)<0,seed=.5,tint=(.50,.44,.50))
FH=(117.5,-4.7,5.4)      # the house in the foreground that burns: s, u, height
def fearhouse(L):
    s,u,h=FH; F.put(L,'house_done',s,u,h,y=-.25,tint=(1.25,1.0,.80)); w=h*1.31
    for i in range(9): q=(i+.5)/9-.5; hh=h*(.30+.22*R('fhh',i)); F.put(L,fl(300+i),s-.10-.01*i,u+q*w*.80,hh,y=h*(.72-.25*abs(q))+.1*R('fhy',i),flip=i%2==0,mode=1,sx=1.25)      # the whole roof
    for i,(q,yy,hh) in enumerate([(-.36,.06,2.3),(-.20,.24,1.3),(-.03,.27,1.1),(.12,.25,1.0),(.36,.04,2.2)]): F.put(L,fl(340+i),s-.2,u+q*w,hh,y=yy*h,mode=1,flip=i%2==0,sx=1.1)      # out of door and windows
    [smoke(L,s+.5+.2*i,u-1.+i*1.2,4.+i,h*.8+i,rot=20) for i in range(3)]
FLEE=(('v_orange',8.55,-.6,-1.9),('v_green',8.7,.9,1.1),('v_bluelady',8.8,-1.5,-3.0),('v_yellow',8.95,.2,-.6),('v_redlady',9.1,1.2,.4))      # who, when out of the house, from where, to where beside it
def fear(S,W,t,p,k,g,rows):
    """8.55 to 10.4: they run out of the burning house towards us; the woman in rose is the last; what happens to her is in take.py"""
    if not 8.5<t<10.6: return
    s,u,h=FH
    for i,(n,t0,a,b) in enumerate(FLEE):
        v=t-t0
        if v>0: g(n+str((k//2+i)%2),s-.6-4.2*v,u+a+(b-a)*min(1.,v/.9),1.45,y=.12*((k+i)%2),rot=(9 if (k+i)%2 else -5),flip=b<0,tint=(1.12,1.0,.92))
    n='v_rosegown'+str(k%2); q=(t-8.7)/(take.HER-8.7)      # the woman in rose: out of the house, and then take.py has her
    if 8.7<t<take.HER: x,z=F.at(s-.6,u+.4); x1,_,z1=take.place(W,t); rows.append((n,x+(x1-x)*q,float(F.ground(np.array(x+(x1-x)*q),np.array(z+(z1-z)*q))[0])+.10*(k%2),z+(z1-z)*q,1.5,None,7 if k%2 else -6,False,(1.2,1.08,1.05),1.,0))
def events(P):
    """small things for sharp eyes (chaos_plan.md, H5). Nothing here may be larger or brighter than the statue"""
    P('pink_snout',31.1,-5.85,.40,y=4.35,flip=True)      # R3 on the falconer's glove sits something small and very well behaved
    pass                   # R5 the fish floats off in its bucket
    P('sq_saw_left',65.6,4.6,1.25,flip=False); P('sq_saw_right',65.6,6.0,1.3); burn_(P,65.5,5.3,.9)      # R8 two of the steppe saw the fire
    P('sq_drinker',68.4,3.5,1.25); [P('smoke2',68.38,3.25+.5*i,.55,y=1.25,rot=-40+80*i,mode=4,tint=(1.5,1.5,1.5)) for i in(0,1)]      # R9 he drinks what the woman brought; smoke comes out of his ears
    for i,(n,a,fl_) in enumerate([]): P(n,89.+2.5*math.cos(a),-.9+2.5*math.sin(a),1.05,flip=bool(fl_),rot=-10+4*i,tint=(.45,.5,.62),cold=1.)      # R11 the black skaters are gone: he himself slips there now (him.py)
    pass      # R13 the knitter measures his scarf on the one that is nearly all neck
    pass                                          # R14 the umbrella that fears rain: it snows ash
    pass                                                            # R17 the sitter's tub
def burn_(P,s,u,h): P('flame2',s,u,h,mode=1)
def sway(C,p):
    """static cards: flames flicker by themselves; paper people sway a little on 8 poses a second"""
    k=int(p*8); return np.where((C.ex[:,1]==0)&(C.h<2.),np.sin(C.ex[:,2]*50.+k*1.9)*.05,0.)
class River:
    """the current: every devil keeps its lane (u, y) and its own speed against the camera; he goes round again when he is out of sight"""
    def __init__(r,J):
        N=[n for n in J if J[n].get('crew')]; D=[n for n in J if n[:3]=='dv_']      # whole creatures with a head one finds at once (scenes/s26, WHO): no lumps
        eu=[n for n in N if J[n]['trad']=='Europe']; wo=[n for n in N if J[n]['trad']!='Europe']; r.J=J; L=[]; r.n=520; nx=[0,0,0]
        def pick(i):      # in turn, so that a figure comes back as late as possible
            v=R('k',i); j=0 if v<.30 else 1 if v<.36 else 2; P=(eu,D,wo)[j]; nx[j]+=1; return P[(nx[j]*7+3)%len(P) if len(P)%7 else (nx[j]*5+3)%len(P)]
        a=[]; 
        for i in range(r.n):
            n=pick(i); far=i>=230; a.append((n,R('ds',i)*(95 if not far else 130),(math.copysign(8.+7.*R('v',i),R('vs',i)-.42) if not far else math.copysign(3.+3.*R('v',i),R('vs',i)-.45)),(R('u',i)-.5)*2,R('y',i),.8+.75*R('h',i)**2 if J[n]['px']>420 else .55+.3*R('h',i),R('p',i)))
        r.name=[q[0] for q in a]; g=np.array([q[1:] for q in a],float); r.ds,r.v,r.u,r.y,r.h,r.ph=g.T; r.far=np.arange(r.n)>=230; r.h=np.where(r.far,r.h*1.25,r.h)
        q=[J[n] for n in r.name]; r.uv=np.array([k['uv'] for k in q]); r.arr=np.array([k['arr'] for k in q]); r.lay=np.array([k['layer'] for k in q],float); r.asp=np.array([k['w']/k['h'] for k in q]); r.face=np.array([dict(right=1,left=-1).get(k['face'],1) for k in q])
    def frame(r,W,t,p,c):
        ref=F.CS(t) if t<10.3 else F.CS(10.3)+8.5*(t-10.3); span=np.where(r.far,130.,95.); ds=(r.ds+r.v*t)%span-4.; s=ref+ds; A0=F.CS(10.3)-8.; s=np.where((s>F.MOUTH)&(t>10.3),A0+(s-A0)%(F.MOUTH-A0),s); ds=np.where(t>10.3,s-ref+0.,ds); ex=np.maximum(0,ds)
        # near: a wide sleeve round the camera; far: the sleeve narrows to one stream, a ribbon in the sky
        wu=np.where(r.far,7+.05*ex,2.6+.13*ex); u=np.sign(r.u)*np.abs(r.u)**.7*wu+F.CU(t)*np.exp(-ex/14); yy=np.where(r.far,3.5+9*r.y+3*np.sin(s*.07+1.),-.3+(4.6+.05*ex)*r.y); cam=c['y']-1.1
        y=F.height(s,u)+np.where(r.far,yy,np.maximum(.05,cam*np.exp(-ex/12)*.7+yy-1.0)); 
        # keep the line between the lens and the statue free
        mis=math.exp(-((t-4.72)/.35)**4)+math.exp(-((t-8.5)/.45)**4); gap=F.GAP(t)+2.5*mis; k=np.exp(-np.maximum(0,ds-gap)*.9)*(ds>-4); off=u-F.CU(t); lim=(1.45+.06*ex)*k*(1+.75*mis)+k*mis*np.minimum(r.h*r.asp*.5,1.2); u=np.where(np.abs(off)<lim,F.CU(t)+np.where(off<0,-1,1)*(lim+.3*np.abs(off)),u)
        end=np.clip((F.MOUTH-s)/26,0,1); u=u*(.12+.88*end)-0*(1-end); y=y*(.25+.75*end)+(1-end)*.6
        hl=float(F.sm(9.75,10.5,t))      # hell: the current lies down on the ground, a river on the line to the mouth that leaves the giant and the statue free
        if hl>0: fly=r.ph>.90; fly_=fly; en=.3+.7*np.clip((F.MOUTH-s)/20,0,1); uh=np.sign(r.u)*np.abs(r.u)**.8*(2.6+.05*np.maximum(0,F.MOUTH-s))*en; fr_=r.far&(r.ph<.75); q_=np.clip((F.MOUTH-s)/38,0,1); uh=np.where(fr_,uh*.6-15.*np.sin(q_*math.pi*1.05)*q_**.35,uh); uh=np.where(fly,np.sign(uh)*(2.4+np.abs(uh)),uh); uh=uh-3.3*(1-np.clip((F.MOUTH-s)/16,0,1)); w2=r.far&(r.ph<.34); v2=np.modf(r.ds/130+t*.045)[0]; s=np.where(w2&(hl>.5),140.+15.5*v2,s); uh=np.where(w2,-44+40*v2+(r.u*2.2),uh); fly=fly&~w2; yh=F.height(s,uh)+np.where(fly,2.2+3.2*r.y,.9*r.y**2*en-.05); u=u*(1-hl)+uh*hl; y=y*(1-hl)+yh*hl
        wi=float(F.sm(5.5,6.2,t)*(1-F.sm(7.7,8.6,t))); go=(r.ph<.80)|(r.u<.0);      # winter: the left third stays empty snow, he alone in it
        u=u+np.where(go,np.where(u<F.CU(t),-1,1)*(26.*wi**1.6),0.); y=y+np.where(go,3.*wi*r.ph,0.)
        if 8.5<t<10.3:      # nobody between the lens and the running house: they are swept out to the right
            hs,hu=house(t); zd=np.maximum(ds,.6); zh=hs-F.CS(t); qh=(hu-F.CU(t))/zh; qd=(u-F.CU(t))/zd; k_=F.sm(-.40,-.27,qd-qh)*np.clip((hs+1.8-s)/1.2,0,1)*(qd<qh+.7)*float(F.sm(8.5,8.8,t)*(1-F.sm(10.,10.3,t))); u=u+k_*np.maximum(0.,(qh+.62)*zd-(u-F.CU(t)))
        if 8.2<t<10.8: fw=float(F.sm(8.35,8.85,t)*(1-F.sm(10.3,10.8,t))); u=u-np.where((u<F.CU(t)-.4)&(s<FH[0]+3),14.*fw,0.)      # the left belongs to the burning house and to those who run from it
        X,Z=F.at(s,u); u=u+HE.clear(W,X,Z,u,t,r.h*r.asp*.5); X,Z=F.at(s,u); st=int(p*8)
        if 2.2<t<3.9:      # nobody between the lens and the boat with the mouth behind it: they fly over it
            bs,bu=boat(p); y=y+3.4*np.exp(-((u-bu-.7)/2.1)**4)*np.clip((bs+1.2-s)/1.5,0,1)*float(F.sm(2.2,2.6,t)*(1-F.sm(3.6,3.9,t)))
        if 10.3<t<11.75:      # nobody in front of the statue while it goes to the mouth: whoever flies there ducks under the beam
            ss,su,sy=F.statue(min(t,11.45)); G_=np.array([*F.at(ss,su)]); D=np.stack([X,Z],1)-W.C[[0,2]]; f2,r2=np.array(W.f0)[[0,2]],np.array(W.r0)[[0,2]]; zz=np.maximum(D@f2,.5); q0=G_-W.C[[0,2]]; zs=q0@f2; dx=(D@r2)/zz-(q0@r2)/zs; ov=np.maximum(0.,y+r.h-W.C[1]-zz*(sy-1.7-W.C[1])/zs); y=y-ov*np.clip((.31-np.abs(dx))/.09,0,1)*np.clip((zs+1.5-zz)/1.5,0,1)*float(F.sm(10.3,10.7,t))
        wob=np.sin(r.ph*60+st*(1.3+r.ph)); y=y+.10*wob; ro=np.radians(10*wob*(.4+r.ph)+np.where(r.far,30,16)*(r.y-.4)); a=np.where(go&(wi>.97),0.,1.)*((ds>-3.2).astype(float) if t<10.3 else 1.)*(1. if t>1.8 else np.where(r.far|(ds>12),1.,float(F.sm(1.,1.35,t))))*np.clip((F.MOUTH-s)/1.5,0,1)*np.where((hl>.5)&(np.hypot(X-c['X'],Z-c['Z'])<2.7),0.,1.)*(np.clip((span-4-ds)/8,0,1) if t<10.3 else 1.)
        dr=np.where(u<c['u'],1,-1)*r.face; w=r.h*r.asp*dr; co,si=np.cos(ro)[:,None],np.sin(ro)[:,None]; ri=np.array(W.r0)[None]; up=np.array([0,1.,0])[None]; ti=.72+.34*r.ph
        q_=np.clip((157.-s)/30.,0,1); cu=-3.3+3.6*np.sin(q_*5.)*q_; on_=np.exp(-((u-cu)/(2.2+2.*q_))**2)*(1-.0*q_); a=np.where((hl>.4)&(on_<.30)&(r.ph>.34)&(r.ph<.80)&~fly_,0.,a) if hl>0 else a; L_=1-hl+hl*(.52+1.05*on_); tr,tg,tb=ti*1.05*L_*(1+.25*hl*on_),ti*L_,ti*.95*L_*(1+.35*hl*(1-on_))
        return dict(pos=np.stack([X,y,Z],1),right=(ri*co-up*si)*w[:,None],up=(up*co+ri*si)*r.h[:,None],uv=r.uv,col=np.stack([tr,tg,tb,a],1),ex=np.stack([r.lay,0*a,r.ph,0*a],1),arr=r.arr)
    def launch(r,W,t,p):
        """the ones that shoot out of the hole past him in the first two seconds"""
        n=90; i=np.arange(n)*5%230; h=lambda k:np.modf(np.abs(np.sin(np.arange(n)*12.9898+k*78.233)*43758.5453))[0]; age=t+1.0-h(1)*2.5; v=11+9*h(2); s=-4+v*age; an=h(3)*2*math.pi; g=.9+.17*(s+4); u=np.cos(an)*(1.3+1.4*h(4))*g; y=4.6+np.sin(an)*(1.2+1.2*h(5))*g-.05*(s+4); a=((age>0)&(s<60)).astype(float)*(np.clip(age*25,0,1) if t>=0 else 1.)*(1-float(F.sm(1.9,2.6,t))); X,Z=F.at(s,u); y=np.maximum(y,F.height(s,u)+.2)
        gr=np.clip(age*7,.12,1) if t<0 else 1.; ro=an*0+np.sin(h(6)*50+int(p*8)*(1+h(7)))*.35+(h(7)-.5)*1.2; w=gr*r.h[i]*r.asp[i]*np.where(h(6)<.5,-1,1); co,si=np.cos(ro)[:,None],np.sin(ro)[:,None]; ri=np.array(W.r0)[None]; up=np.array([0,1.,0])[None]
        return dict(pos=np.stack([X,y,Z],1),right=(ri*co-up*si)*w[:,None],up=(up*co+ri*si)*(gr*r.h[i])[:,None],uv=r.uv[i],col=np.stack([.8+0*a,.75+0*a,.9+0*a,a],1),ex=np.stack([r.lay[i],0*a,h(6),0*a],1),arr=r.arr[i])
def movers(S,W,t,p,c):
    """what moves by itself in the five places"""
    k=int(p*8); rows=[]; H=lambda s,u:float(F.height(np.array(float(s)),np.array(float(u))))
    def g(n,s,u,h,y=0,rot=0,flip=False,tint=(1,1,1),a=1.,mode=0,w=None,uv=None): X,Z=F.at(s,u); rows.append((n,X,H(s,u)+y,Z,h,w,rot,flip,tint,a,mode,uv))
    if t<5:      # the boat of May: it rows for its life, just ahead of a mouth in the water
        s,u=boat(p); st=k%4; b=(.02,.16,.22,.05)[st]; r=(7,1,-8,-2)[st]; J_=k%4 in(1,2); ex=2.6; h=1.62
        g('giant_mouth',s+.5,u+1.35,3.9 if J_ else 3.3,y=.62 if J_ else .10,tint=(.86,.74,.72),rot=-13 if J_ else -3)      # it snaps after them
        g('boat',s,u,h,y=-.10+b,rot=r,tint=(1.15,1.1,1.04))
        for j,(du,who) in enumerate(((-1.35,'v_redhood'),(-.15,'kk_grin_cat'),(1.0,'v_yellow'))):      # three at the oars, all their weight in it: catch, pull, pull, throw forward
            a=(-34,-8,24,8)[st]; yy=.46+b-math.sin(math.radians(r))*du; g(who+(str(int(st in(1,2))) if who[:2]=='v_' else ''),s-.05,u+du,.98,y=yy,rot=(-26,6,30,2)[st],flip=True,tint=(1.1,1.05,1.)); ox=u+du-.25; g('beam',s-.10,ox+.52*math.sin(math.radians(a)),.075,y=.42+b-.30,w=1.75,rot=90+a,tint=(1.0,.72,.45)); bx=ox-.42*math.sin(math.radians(a))-.05
            if st in(1,2): [g('statue',s-.12,bx+.55*(R('sx',k,j,m)-.5)*2,.05+.08*R('sz',k,j,m),y=.02+.85*R('sy',k,j,m),mode=5,w=.05+.08*R('sz',k,j,m),tint=(.78,.80,.66),a=.9) for m in range(12)]
    for i in range(14):      # people of the four pictures run with the current, then are overtaken
        s0=(52,55,58,62,66,70,98,101,105,108,111,114,117,120)[i]; tm=(4.2,4.4,4.7,4.9,5.2,5.5,8.4,8.7,8.9,9.2,9.4,9.7,9.9,10.1)[i]; u=(2.2,-5.0,4.2,-4.4,2.6,-4.6,4.2,-3.6,4.4,4.8,-2.2,4.3,-3.3,4.6)[i]; s=s0+4.5*(t-tm)
        if abs(t-tm)<4: n='v_'+'orange green bluelady yellow redlady pilgrim rosegown redhood pointer overseer bluelady orange green yellow'.split()[i]; g(n+str((k//2+i)%2),s,u,1.25,y=.10*((k+i)%2),rot=6*((k+i)%2)-3+(-8 if u>0 else 8),flip=u>0)
    if 1.2<t<3.2:      # R1 the dizzy red sun bounces along, two with ladles play it on to each other
        s=F.CS(t)+9.5+1.5*(t-1.2); v=(t*1.6)%2; q=1-abs(v-1); g('sun',s,2.2+2.4*q,.8,y=2.3+1.6*math.sin(math.pi*(v%1)),rot=t*300,tint=(1.5,.55,.35)); g('dish_face',s,1.9,.95,y=1.2+.1*(k%2)); g('crab_pestle',s,5.0,1.05,y=1.2+.1*((k+1)%2))
    if 0: s=F.CS(t)+1.8+3.2*(t-4.6); u=F.CU(t)+1.9; b=.08*(k%2); g('pig',s,u,.95,y=.02+b,rot=5*(k%2),tint=(1.1,.9,.85),flip=True); g('red_ape',s-.02,u-.10,.55,y=.80+b,flip=False); g('hat_devil',s-.03,u+.30,.55,y=.78+b)      # R4 the sow has two riders now, both backwards
    for i,(n,t0,u0,u1,h,y0) in enumerate((('wing_ship',12.15,-9.,-1.,2.2,4.6),)):      # late ones shoot past the lens and after the others into the mouth
        q=(t-t0)/1.5
        if 0<=q<1 and n in S.J: g(n,F.CS(t0)+1.+(F.MOUTH-1-F.CS(t0))*q**1.15,u0+(u1-u0)*q,h,y=y0*(1-q)+.9*q+.12*(k%2),rot=9*(k%2)-4,flip=S.J[n]['face']=='left',tint=(.95,.9,.85))
    draught(S,W,t,k,rows); fear(S,W,t,p,k,g,rows)
    if 0: g('cloth_ghost',F.CS(min(t,10.6))+13.+1.1*max(0,t-10.6),-6.2-1.2*max(0,t-10.6),1.7,y=.06*(k%2),tint=(.55,.95,.62))      # R23 the green cloth walks and does not fall behind
    if 7.6<t<12:      # the crooked house has lifted its foundation like a skirt and runs
        s,u=house(t); hop=.26*(k%2)
        for j,(du,ph) in enumerate(((-.75,0),(.55,2))): sw=(34,8,-34,-8)[(k+ph)%4]; a_=math.radians(sw); lg=1.95 if (k+ph)%4==1 else 2.15; g('d_stocking',s+.05,u+du-math.sin(a_)*lg,lg,y=1.38+hop+.42-math.cos(a_)*lg,rot=sw,flip=j==1,uv=(0,.52,1,1.),w=1.15,tint=(1.1,1.05,1.))
        g('house_run',s,u,3.1,y=1.38+hop,rot=(7 if k%2 else -6)+5,tint=(.80,.74,.70))
    if 8.<t<11.5: s=103+9.*(t-8.5); g('whitehorse',s,-3.3+1.9*math.exp(-((t-8.2)/.28)**2)-9.*max(0.,t-8.6)**1.3,2.5,y=.35*(k%4<2),rot=-14 if k%4<2 else 8,tint=(1.,.95,.92),flip=False)
    if 9.7<t<11.: s=F.CS(t)+7*(t-10.)*1.25-1.; g('lens_us',s,2.5+.2*(t-10),2.3,y=1.2+.15*(k%2),rot=10*(k%2)-5,tint=(.85,.8,.8))
    return one(S,W,rows) if rows else one(S,W,[('statue',0,-99,0,.1,None,0,False,(1,1,1),0,0)])
DR=(('kk_drum_fish',9.95,-2.6,-1.3,3.4,1.5,'m'),('red_shaggy',10.1,2.7,-1.5,3.4,1.9,'m'),('jug_man',10.35,-2.9,-.9,3.6,1.7,'o'),('in_dog_dragon',10.65,-3.0,1.2,3.5,2.0,'o'),('hood_drinker',10.95,-2.6,-.2,3.4,1.6,'o'),('white_runner',11.1,-3.1,1.5,3.4,1.6,'o'),('horn_hunter',11.55,3.0,-1.1,3.6,1.7,'m'),('beak_hood',11.8,3.4,.6,3.4,1.6,'m'),('feather_bird',12.1,3.0,1.0,3.4,1.5,'m'),('kk_frog_lamp',12.5,3.7,1.3,3.6,1.9,'m'),('red_shaggy',13.0,3.5,-1.0,3.5,1.9,'m'))
def draught(S,W,t,k,rows):
    """hell: large ones are torn past the lens. Until the statue is in ('o') they fly on the left and over the roof of the giant, so that nothing covers the mouth; then into the mouth ('m'), from the right, for he stands on the left.
    11.9 to 12.5 the Compass falls, gold, before the dark sky, and stands in the ground; 12.6 the Marotte comes, alone in the middle: she turns her face to us, hangs, and is gone"""
    if not 9.9<t: return
    C=W.C; r,f=W.r0,W.f0
    def at(s,u,y): X,Z=F.at(s,u); return np.array([X,y,Z])
    M=dict(m=at(F.MOUTH,-3.6,1.6),o=at(F.GIANT+6,-27.,15.))
    def go(n,t0,x,y,z,h,T,e,spin,tint,i,flip=False,to='m'):
        q=(t-t0)/T; m=M[to]
        if not 0<=q<1 or n not in S.J: return
        a=C+np.array(r)*x*(1+.35*(1-min(1.,q*6)))+np.array([0,1.,0])*y+np.array(f)*z; P=a+(m-a)*q**e; P[1]+=1.3*math.sin(math.pi*q)*(.4+.6*(i%3)/2)+.08*(k%2); rows.append((n,P[0],P[1],P[2],h*(1. if to=='m' else 1+2.2*q),None,spin(q),flip,tint,min(1.,(1-q)*9),0))
    for i,(n,t0,x,y,z,h,to) in enumerate(DR): go(n,t0,x,y,z,h,.95 if to=='m' else 1.1,1.7,lambda q:(-1 if x>0 else 1)*(20+260*q*q)+(9 if k%2 else -7),(.92,.84,.82),i,S.J[n]['face']=='left' if n in S.J else False,to)
    # the Compass: out of his hand when he takes his head (12.5), on the edge of the tower (12.75), over it and down past the lens
    if t>=12.5:
        p=k/8.; B0=S.fp
        x,y,z,h,ro=[keys_(p,[(12.5,(.62,1.30,-.05,.80,-25)),(12.625,(.86,.80,-.15,.82,-95)),(12.75,(1.0,.10,-.3,.84,-168)),(12.875,(1.16,.52,-.45,.88,-250)),(13.,(1.30,-.35,-.6,.92,-350)),(13.125,(1.40,-1.75,-.7,.95,-450)),(13.25,(1.45,-4.,-.7,.95,-540))],j) for j in range(5)]
        mid=np.array(B0)+np.array(r)*x+np.array([0,1.,0])*(y+h*.5)+np.array(f)*z; a=math.radians(ro); P=mid-(np.array([0,math.cos(a),0])+np.array(r)*math.sin(a))*h*.5; rows.append(('statue',*(mid-np.array([0,1.1,0])),2.2,2.2,0,False,(.70,.42,.12),.5,2)); rows.append(('compass',*P,h,None,ro,False,(1,1,1),1.,7))
        w=t-12.75
        if 0<=w<.5: E=np.array(B0)+np.array(r)*1.02+np.array(f)*-.35; [rows.append(('statue',*(E+np.array(r)*(R('dx',m)-.4)*2.6*w+np.array([0,.10+3.2*R('dy',m)*w-6*w*w,0])),.05+.06*R('dz',m),.05+.06*R('dz',m),0,False,(1.9,1.2,.45),1-w*2,5)) for m in range(34)]
def marotte(S,W,t):
    """she is torn out past him by the current, tumbles over the crowd, turns her face to us (12.875 to 13.125), and is gone into the mouth. Gives (depth, function) or nothing"""
    p=step(t)
    if not 12.625<=p<14.: return None
    x,y,z,h,ro=[keys_(p,[(12.625,(-.62,.30,5.2,3.6,-120)),(12.75,(-.10,.50,3.6,3.8,-62)),(12.875,(.16,.24,2.3,4.,-24)),(13.,(.22,.12,1.95,4.,-10)),(13.125,(.24,.10,1.9,4.,-7)),(13.25,(.25,.13,1.88,4.,-10)),(13.375,(.27,.11,1.86,4.,-6)),(13.5,(.29,.14,1.86,4.,-9)),(13.625,(.34,.12,1.9,4.,-4)),(13.75,(.80,.24,2.5,4.,19)),(13.875,(1.55,.9,5.,4.,105))],j) for j in range(5)]
    P=W.C+np.array(W.r0)*x+np.array(W.f0)*z; P[1]=W.C[1]+y; q=W.project(P); a=math.radians(-W.roll); X,Y=q[0]*math.cos(a)-q[1]*math.sin(a),q[0]*math.sin(a)+q[1]*math.cos(a); s=h*W.foc/q[2]; b=math.radians(ro)      # x,y: her FACE
    return z,lambda:S.mar30.draw(X-math.sin(b)*s*.86,Y+math.cos(b)*s*.86,s,t=t,rot=ro,face='shock',swap={'eyes':'left'},seed=5,tint=(1.12,1.02,1.0),shadow=.4,rim=.3)
def keys_(p,K,j): return [v[j] for a,v in K if p>=a-1e-6][-1]
def one(S,W,rows):
    """cards placed directly: name,X,Y,Z,h,w(None),rot,flip,tint,a,mode"""
    n=len(rows); J=S.J; ri,up=np.array(W.r0),np.array([0,1.,0]); o={k:[] for k in F.KEY}
    for row in rows:
        nme,x,y,z,h,w,rot,flip,tint,a,mode=row[:11]; q=J[nme]; cu=row[11] if len(row)>11 else None; U=q['uv']; uv=U if cu is None else [U[0]+(U[2]-U[0])*cu[0],U[1]+(U[3]-U[1])*cu[1],U[0]+(U[2]-U[0])*cu[2],U[1]+(U[3]-U[1])*cu[3]]; w=(w if w else h*q['w']/q['h'])*(-1 if flip else 1); c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot)); o['pos'].append((x,y,z)); o['right'].append((ri*c-up*s)*w); o['up'].append((up*c+ri*s)*h); o['uv'].append(uv); o['col'].append((*tint,a)); o['ex'].append((q['layer'],mode,.3,0)); o['arr'].append(q['arr'])
    return {k:np.array(v,float) if k!='arr' else np.array(v) for k,v in o.items()}
BEAR=['bear0','bear3','bear1','bear5','bear4','bear2']      # devils of the old vignettes, arms up under the beam (bake_bear.py)
BEAR0=['div_akvan_bearer','div_white_lifter','cn_rock_lifter','d_laundry','div_yellow_lifter','kk_pink_oneeye']
def house(t):
    """the crooked house runs beside us on its two legs, as fast as we fly, in the right third; then it turns off"""
    d=float(np.interp(t,[7.6,8.4,8.9,9.3,9.8,10.2,12.],[24,15,10.5,8.4,7.8,9.5,24])); return F.CS(t)+d,F.CU(t)+float(np.interp(t,[7.6,8.6,9.1,9.7,10.0,10.3,12.],[4.6,4.2,4.2,4.0,5.2,8.9,30.]))
def boat(p): s=40.4+6.9*(p-2.6); s=min(s,48.9); return s,1.2*math.sin(s*.21)*.8+2.35+.9*max(0.,min(1.,(s-41.)/7.))
def boatxz(t): X,Z=F.at(*boat(t)); return (float(X),float(Z),1.)
# what happens to them: (time, how far the statue tips, how high it is thrown, how far the bearers go down)
MIS=((0,0,0,0),(4.375,-9,0,.05),(4.5,-24,0,.22),(4.625,-39,-.05,.34),(4.75,-46,-.08,.38),(4.875,-31,-.02,.25),(5.0,14,0,.05),(5.125,-7,0,0),(5.25,0,0,0),
     (8.125,0,-.10,.20),(8.25,22,.40,.1),(8.375,85,.95,.3),(8.5,150,1.30,.3),(8.625,215,1.34,.3),(8.75,280,1.0,.2),(8.875,340,.30,.0),(9.,-10,-.14,.26),(9.125,6,-.05,.12),(9.25,0,0,0))
def litter(S,W,t,p,at,inn):
    """six devils, the beam, his golden statue. 4.4 to 5.1 they stumble over the mice and it nearly goes over; 8.2 to 9 the horse kicks it into the air, they stand with their arms up, and catch it"""
    s,u,y=at; k=int(p*8); rows=[]; f=1-inn; hg=.34*(.35+.65*float(F.sm(1.0,1.6,t))); Z_=1+1.0*float(F.sm(10.2,10.9,t)); X,Z=F.at(s,u); c=lambda du,dz:(X+W.r0[0]*du+W.f0[0]*dz,Z+W.r0[2]*du+W.f0[2]*dz); _,ti,up_,dn=[m for m in MIS if max(p,0.)>=m[0]-1e-6][-1]; ro=5*math.sin(t*2.1)+(0,6,0,-6)[k%4]*(1-.7*float(F.sm(10.6,11.2,t))); b=(.0,.11,.02,.11)[k%4]
    if t<1.25: ro=4*math.sin(t*2.1)+3*(1 if k%2 else -1); b=.05*(k%2)      # the join with s29 stays as it was
    lo=float(F.sm(10.3,10.9,t)); wade=.50*float(F.sm(17.5,19.,s)*(1-F.sm(47.5,48.5,s)))
    y=y-wade; x,z=c(0,.5); rows.append(('statue',x,y-1.+up_,z,6.6*Z_,6.6*Z_,0,False,(1.0,.42,.08),hg*f*(1+.35*lo),2)); rows.append(('statue',x,y+.2+up_,z,3.2*Z_,3.2*Z_,0,False,(1.2,.62,.18),hg*f,2))
    for i,du in enumerate((-.95,-.55,.05,.55,1.0,.25)):
        x,z=c(du*Z_*(1.35 if up_>.2 else 1.)+(0 if abs(ti)<20 or up_>.2 else -.30*(du<0)),.18 if i%2 else -.22); n=BEAR[i]; hop=(.07+.42*(up_>.2))*((k+i)%2); rows.append((n,x,y-1.02*Z_+hop-(dn if du<.3 else dn*.3),z,1.12*Z_,None,(8+10*(dn>.2 or up_>.2))*((k+i)%2)-4+(22*du if up_>.2 else 0)-(16 if dn>.2 and du<0 else 0),i%2==1,(.95,.85,.8),f,0))
        if wade>.1:      # they wade: water flies from every step
            for m in range(7): q=((t*3.2+R('wq',i,m))%1.); j=int(t*3.2+R('wq',i,m)); a_=(R('wa',i,m,j)-.5)*1.1; xx,zz=c(du+a_*q-.05,-.30); sz=.05+.09*R('wz',i,m,j); rows.append(('statue',xx,y-1.02+wade+(1.5*R('wh',i,m,j)+.5)*q-1.7*q*q,zz,sz,sz,0,False,(1.10,1.0,.72),.9*(1-q),5))
    x,z=c(0,0); rows.append(('beam',x,y-.06+b-dn*.5,z,.16*Z_,2.7*Z_,ro+(ti*.35 if up_<.2 else (-17,12)[k%2]),False,(.75,.5,.3),f,0)); hh=2.15*Z_; a=math.radians(ti); lift=.45*abs(math.sin(a)) if up_<.2 else 0.
    air=up_>.2; a2=math.radians(ro*1.2+ti); x,z=c(-math.sin(a2)*hh*.5 if air else 0.,-.01); rows.append(('statue',x,(y+.04+b-dn*.5+up_) if not air else y+.04+up_+hh*.5*(1-math.cos(a2)),z,hh,None,ro*1.2+ti,False,(1,1,1),f,3))      # in the air it turns over once, round its middle
    if t>11.35:      # the gulp: gold light in the mouth, out of the eye, the door and the nose of the giant
        q=t-11.62; g=math.exp(-(q/.30)**2) if q>-.08 else 0.; 
        for (uu,yy,sz,e) in ((-3.6,-1.6,9.,.85),(-8.8,5.1,5.5,.95),(-12.9,2.6,2.8,.6),(-5.0,6.4,3.4,.6)): x,z=F.at(F.MOUTH-1.2 if uu>-4 else F.GIANT-3.2,uu); rows.append(('statue',x,yy,z,sz,sz,0,False,(1.7,.95,.32),e*g,2))
        if q>.05:      # sparks out of the nose
            for m in range(46):
                v=q-.05-.25*R('nq',m)
                if 0<v<.9: x,z=F.at(F.GIANT-3.2,-4.8+(R('nx',m)-.30)*8*v); w=.14+.18*R('nz',m); rows.append(('statue',x,8.4+(3+6*R('ny',m))*v-6*v*v,z,w,w,0,False,(1.9,1.0,.3),1-v/.9,5))
    return one(S,W,rows)
def sparks(S,W,t,c):
    """embers that stream past; over the winter wood they are flakes of ash that fall"""
    n=420; i=np.arange(n); h=lambda k:np.modf(np.sin(i*12.9898+k*78.233)*43758.5453)[0]%1.; z=(h(1)*26-F.CS(t)*(1 if t<10.4 else 1)-t*2.)%26; x=(h(2)-.5)*(3+z*1.9); y=(h(3)*9+t*(.9+h(5))*1.0)%9-3.2; w=np.clip(1-abs(F.CS(t)+z-86)/8.5,0,1)
    P=W.C[None]+np.array(W.f0)[None]*z[:,None]+np.array(W.r0)[None]*x[:,None]; P[:,1]=W.C[1]+y; P=P; sz=(.02+.05*h(4)**3)*(1+.4*w)*(1-.6*float(F.sm(11.5,12.3,t))); J=S.J['statue']; col=np.stack([1.9*(1-w)+.55*w,.72*(1-w)+.62*w,.18*(1-w)+.85*w,.9*np.clip(z/1.5,0,1)],1)
    return dict(pos=P,right=np.array(W.r0)[None]*sz[:,None]*2,up=np.array([0,1.,0])[None]*sz[:,None]*2,uv=np.tile(J['uv'],(n,1)),col=col,ex=np.stack([np.full(n,J['layer']),np.full(n,5.),h(6),0*h(6)],1),arr=np.full(n,J['arr']))
def actors(S,W,t,p,c):
    """he, his tower and the hole: drawn by the paper engine at their place in depth"""
    M=[]; roll=W.roll
    def scr(s,u,y): X,Z=F.at(s,u); x,yy,z=W.project((X,y,Z)); a=math.radians(-roll) ; return x*math.cos(a)-yy*math.sin(a),x*math.sin(a)+yy*math.cos(a),z
    def go(fn):
        def f(): S.camera(0,0,0,1,roll); fn(); S.camera(0,0,0)
        return f
    M+=jokes.actors(S,W,t,scr,go); M+=HE.actors(S,W,t,scr,go); M+=take.actors(S,W,t,scr,go)
    if t>12.: import horn; M.append((43.,go(lambda:horn.rise(S,W,t,p,scr))))      # the bull stands up behind hell
    if t<1.75:
        x,y,z=scr(-4.,0,5.0); box={}
        if z>1:
            r=3.0*W.foc/z
            def hole_(): box['T']=tear(S,x,y,r,t,glow=1.)
            M.append((z,go(hole_)))
        x2,y2,z2=scr(0,0,3.35)
        if z2>.6:
            k=W.foc/z2; h=1.36*k; w=1.9*k; x2=x2+F.sweep(F.pose_n(t))*k if t<0 else x2
            def him():
                S.sprite('assets/cut/s10/tower_back.png',x2,y2-.28*k,w=w,anchor=(.5,.08),tint=(.75,.62,.72))
                f=lambda:before0(S,x2,y2,k,h,t) if t<0 and F.pose_n(t)<0 else CF.fool(S,x2,y2+.10*k,h,t,REACH,'shock',flip=True,look='right',wind=1.,seed=3)
                if box.get('T') is not None:
                    with CF.lit_by(S,box['T'],amb=(1.08,1.02,1.06),rim=7.,dark=.12): f()
                else: f()
                S.sprite('assets/cut/s10/tower_front.png',x2,y2-.28*k,w=w,anchor=(.5,.08),tint=(.82,.66,.70),shadow=.4,crop=(0,0,1,.8))
            M.append((z2,go(him)))
    m=marotte(S,W,t)
    if m: M.append((m[0],go(m[1])))
    if t>11.2:
        def turn(P): q=W.project(P); a=math.radians(-roll); return q[0]*math.cos(a)-q[1]*math.sin(a),q[0]*math.sin(a)+q[1]*math.cos(a),q[2]
        x3,y3,z3=turn(S.fp)
        if z3>.7:      # back at his tower: the hole, he before it. First his arm is still out after the statue, 12.5 he drops the Compass and takes his head. The same places as in the wide picture that follows (horn.left)
            k=W.foc/z3; h=1.95*k*.98; w=2.3*k; box={}
            def back():
                hx,hy,hr=x3-.22*k,y3-1.68*k,1.30*k
                if hx+hr*1.7>-1000:
                    T=box['T']=tear(S,hx,hy,hr,t,glow=1.,amb=(.62,.50,.56),ringw=1.6,band=1.25)
                S.sprite('assets/cut/s10/tower_back.png',x3,y3-.28*k,w=w,anchor=(.5,.08),tint=(.62,.52,.66))
                f=lambda:CF.fool(S,x3,y3+.10*k,h,t,[(0,PANT[int(round(p*8))%4]),(12.5,'HEAD')],'shock',flip=True,look='right',wind=1.,seed=3,comp='R' if p<12.5 else None)
                if 'T' in box:
                    with CF.lit_by(S,box['T'],amb=(1.06,.96,1.04),rim=7.): f()
                else: f()
                S.sprite('assets/cut/s10/tower_front.png',x3,y3-.28*k,w=w,anchor=(.5,.08),tint=(.64,.50,.62),shadow=.4,crop=(0,0,1,.8))
            cold=float(F.sm(11.4,12.1,t)); fk=.86+.14*math.sin(p*23); M.append((z3,go(back))); M.append((z3+.02,lambda:(S.camera(0,0,0),S.shader(COLD,dict(k=cold*fk*.45,t=float(p))))))      # the light of the hole falls in from the left before he comes
    return M

RIM="""uniform sampler2D g; uniform float k; vec4 image(vec2 p){ vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5; vec4 c=texture(g,v); if(c.a<.004) return vec4(0.); vec3 r=c.rgb/c.a; float a=0.,b=0.; for(int i=1;i<=6;i++){ a+=1.-texture(g,v+vec2(-.0010,.0006)*float(i)).a; b+=1.-texture(g,v+vec2(.0008,.0010)*float(i)).a; } a/=6.; b/=6.; r*=mix(vec3(1.),vec3(1.12,1.02,1.22),k); r+=k*(vec3(.45,1.15,2.1)*pow(a,1.1)+vec3(1.25,.40,1.75)*pow(b,1.3)); return vec4(r*c.a,c.a); }"""
HALO="""uniform sampler2D g; uniform float k; vec4 image(vec2 p){ vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5; float a=0.,n=0.; for(int j=1;j<=4;j++) for(int i=0;i<12;i++){ float w=1.2-.25*float(j),q=float(i)*.5236+float(j)*.3; a+=w*texture(g,v+vec2(cos(q)/R.x*R.y,sin(q))*.018*float(j)).a; n+=w; } a/=n; float l=k*pow(a,1.2)*1.3; return vec4(mix(vec3(.25,.45,1.2),vec3(.8,.3,1.2),smoothstep(-.1,.5,p.y))*l,l*.35); }"""
COLD="""uniform float k,t; vec4 image(vec2 p){ float x=p.x/(R.x/R.y); vec2 d=p-vec2(-2.1,-.35); float an=atan(d.y,d.x),r=length(d); float ray=.55+.45*smoothstep(.35,.75,vnoise(vec2(an*9.,t*1.3))); float f=exp(-r*1.15)*(1.-smoothstep(-.9,.35,x))*ray; vec3 c=mix(vec3(.30,.55,1.35),vec3(.85,.30,1.25),smoothstep(-.5,.5,an)); return vec4(c*f*k*1.5,f*k*.25); }"""
REACH=dict(pose='STOP',lean=-14,head=4,hx=-10,hL=(-200,-236),LH='palm',zL=4.6,aL=-52,hR=(26,-352),RH='back',zR=1.7,aR=-30,eR=1.,sk=-4,c1=44)      # the pose of the very first picture: one hand past the lens after the statue, the other holds the crown
PANT=[dict(pose='AFTER',lean=l,hy=y,head=d,hL=(-164,e),sk=-8) for l,y,d,e in((-30,40,20,-226),(-22,24,8,-262),(-20,18,4,-270),(-27,32,15,-240))]      # out of breath: his whole back goes up and down, the hand stays out
def before0(S,x,y,k,h,t):
    """s29: hands on the head at the right, as before the sun flew past; the blast takes him off his feet; spun once round he comes to stand and throws his hand after the statue"""
    n=F.pose_n(t); y=y+.10*k
    if n<=-6: return CF.fool(S,x,y,h,t,'HEAD','shock',look='left',wind=1.,seed=3)
    if n==-5: return CF.fool(S,x,y-.09*k,h,t,{**CF.P['HEAD'],'pose':'HEAD','lean':14,'hL':(-24,-330),'hR':(62,-318)},'shock',rot=-17,look='right',wind=1.,seed=3)      # off his feet
    if n==-4: return CF.fool(S,x,y-.07*k,h,t,'BACKHEAD','shock',rot=9,wind=1.,seed=3)      # spun round: his back
    u={-3:0.,-2:.6,-1:.92}[n]; g=lambda a,b:a+(b-a)*u
    return CF.fool(S,x,y,h,t,{**REACH,'hL':(g(-96,-200),g(-262,-236)),'zL':g(2.6,4.6),'aL':g(-20,-52),'lean':g(4,-14)},'shock',flip=True,look='right',wind=1.,seed=3)
def fool_place(S):
    """his tower at the end stands where the camera of 13.2 s wants it: left third, his whole back"""
    c=F.cam(13.2); a=math.radians(c['yaw']); z,x,y=3.65,-1.42,-1.50; S.fp=(c['X']+math.sin(a)*z+math.cos(a)*x,c['y']+y,c['Z']+math.cos(a)*z-math.sin(a)*x)
