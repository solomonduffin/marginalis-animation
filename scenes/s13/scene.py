"""s13 THE BLUE HEAVEN, version 2 (24 Dec, after Solomon's critique). 25.5 s. He falls, he is caught, he is offered a hand, and he cannot let go.
IN: lapis field with small gold stars. OUT: rings of angels round (0,0), opening radius 300 full of orange light. Version 1: scenes/s13/v1/scene_v1.py"""
import os,sys,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
from kit.acting import beats
import numpy as np
from sky import Sky
from angels import Angels,T,R,Z,ap
DUR=25.5
LAP=(.05,.10,.34)
DK=.4415; JO=(871*DK,52*DK); GRIP=(JO[0]-18.5,JO[1]+226.) # the Compass with real legs (build/divider.py): its joint, and the place where he holds it
# ------------------------------------------------------------------ the beats, in seconds
CAUGHT=4.5      # fear -> wonder
DOWN=9.5        # the camera leaves the rose and goes down to the little angel
HAND=11.375     # her hand is out and still
SEES=12.75      # he sees it: happy
LOOKS=13.75     # he looks at the Compass
REACH=14.75     # one hand lets go of the Compass and goes out to hers
SLIPS=17.375    # the Compass slides out of his other arm
SHOCK=17.875    # he sees it go
SNATCH=18.375   # both arms after it
SAD=19.25       # he looks at her
SINKS=19.75     # her head
SHUTS=20.125    # her hand
DRIFT=20.75     # he drifts away from her
END=3.5         # everything after DRIFT that belongs to the light runs END seconds later than in version 1, so the last frame is the same
def setup(S):
    S.sky=Sky(S); S.an=Angels(S); F=S.fool=Puppet(S,'assets/cut/s13/fool13v3'); q=F.parts; D='../divider/'; M='../../fool/motley/'
    q['foreL']['img'],q['foreR']['img']='foreL_b.png','foreR_b.png'; fist=dict(img=M+'handR_v4.png',scale=.264,pivot=(435.,516.)); q['handR'].update(fist); q['handR']['grp']='fistR' # both fists; the open right hand is the same drawing as the open left one
    q['q_F']=dict(fist,parent='foreL',at=(q['handL']['at'][0],q['handL']['at'][1]+7),z=12.4,grp='fistL'); q['q_O']=dict(img=q['handL']['img'],pivot=q['handL']['pivot'],parent='foreR',at=(q['handR']['at'][0]+5,q['handL']['at'][1]-9),z=6.9,grp='openR')
    q['k_A']=dict(img=D+'legA.png',pivot=GRIP,parent='torso',at=(0.,0.),z=5.5,scale=.86); q['k_B']=dict(img=D+'legB.png',pivot=(78*DK,-52*DK),parent='k_A',at=JO,z=5.6); q['k_J']=dict(img=D+'joint.png',pivot=(144*DK,129*DK),parent='k_A',at=JO,z=5.7) # the Compass lies against his body, under both arms
    q['eyes']['faces']['downside']='../fool13/eyes_downside.png'
    for n in('s13/fool13v3/foreL_b','s13/fool13v3/foreR_b','fool/motley/handR_v4','s13/fool13/eyes_downside','s13/divider/legA','s13/divider/legB','s13/divider/joint'): S.tex('assets/cut/'+n+'.png')
# ------------------------------------------------------------------ camera (smooth). It never moves while a face changes.
NEAR=(-198.,690.,3.0); HANDS=(-190.,748.,5.6); BACK=(-164.,692.,2.7); WIDE2=(-190.,585.,1.35); LIGHT=(-150.,335.) # the four places it stands in, and where the light opens
def heart(t): # the middle of heaven (rose, light, rays). It lies far behind the near ring and slides against it when the camera moves
    ez=smoother; return keys(t,[(20.8,0),(21.9,LIGHT[0],smooth),(22.7,LIGHT[0]),(24.7,0,ez)]),keys(t,[(DOWN,0),(11.25,-62,ez),(20.8,-62),(21.9,LIGHT[1],smooth),(22.7,LIGHT[1]),(24.7,0,ez)])
def shine(t): return smooth(prog(t,21.0,21.75)) # its light on everything
def camera(t):
    K=[(0,(0.,0.,0.)),(4.875,(0.,0.,0.)),(7.0,(0.,0.,math.log(.475))),(DOWN,(0.,0.,math.log(.482))),(11.25,NEAR),(15.0,NEAR),(15.625,HANDS),(16.875,HANDS),(17.375,BACK),(DRIFT,BACK),(22.2,WIDE2),(22.7,WIDE2),(24.75,(0.,0.,0.))]
    K=[(a,(b[0],b[1],b[2] if b[2]<=0 else math.log(b[2]))) for a,b in K]; x,y,l=keys(t,K,ease=smoother); return x,y,math.exp(l)
def skyclock(t): # the currents wake slowly
    return t-1.1*(1-math.exp(-t/1.1)) if t<60 else t
def fallen(t): # how far the heaven has gone up past him, 0..1: fast at first, then he floats
    return smooth(prog(t,.2,5.6))
# ------------------------------------------------------------------ rings: neck radius, angel height, angle, haze
def ring_state(i,t,p):
    g=smoother(prog(t,22.5,24.7)) # the closing
    dim=smoother(prog(p,DOWN-.1,DOWN+.7))*(1-smoother(prog(p,22.5,24.0)))*(1-.22*shine(p)) # they step back into shadow before he crosses them
    if i==0:
        a=keys(p,[(0,-46),(DOWN,-7.5,smooth),(11.25,0,ease_out),(22.7,0)])+(0 if p<22.7 else 3.4*(p-22.7)**1.3/1.5); rn=lerp(808,782,g); return rn,480,a,0.
    far=smoother(prog(p,DOWN+.3,11.3))*(1-smoother(prog(p,22.5,24.0)))
    if i==1:
        up=smoother(prog(p,4.8,7.6)); r=lerp(lerp(150,500,up),212,far); r=lerp(r,474,g); return r,r*lerp(.46,.445,g),-6.6*(p-END)-3,lerp(.36,.10,up)+.52*dim
    up=smoother(prog(p,5.6,8.2)); r=lerp(lerp(70,374,up),126,far); r=lerp(r,349,g); return r,r*lerp(.36,.292,g),7.2*(p-END),lerp(.5,.17,up)+.52*dim
N=(12,24,36)
def draw_far_ring(S,i,t,p,warm):
    rn,h,a0,hz=ring_state(i,t,p); OX,OY=heart(t); t0=(0,5.3,6.2)[i] # each ring arrives folded, like a paper chain, from below, and opens round both sides until the last two hands meet at the top
    if p<=t0: return
    fly=ease_out(prog(p,t0,t0+.75)); op=ease_io(prog(p,t0+.3,t0+1.75),2); rn=rn+(1-fly)*(900-rn+h)
    hz=clamp(hz-.10*warm); dark=1-.62*hz # distance is depth of shadow, only a little blue: gold mixed with much blue turns mauve
    n=N[i]; hr=rn+h*.075; fxb=dict(flat=.22*hz,flatcol=(.02,.035,.17),tint=((.97 if i==1 else .90)+.18*warm,(.96 if i==1 else .85)+.02*warm,(.94 if i==1 else .78)-.18*warm),shadow=0); late=[]
    od=[j for m in range(n//2,-1,-1) for j in {m,(-m)%n}]
    for j in od:
        o=j if j<=n//2 else j-n; sp=op*(1-1/n)+1/n if op<1 else 1.; th=math.radians(a0+360*o/n*op+90); x,y=OX+rn*math.cos(th),OY+rn*math.sin(th); phi=math.degrees(th)-90; k=2*math.pi*j/n
        def hand(m): q=th+math.pi/n*m*max(op,.35); rr=hr+h*.022*math.sin(p*2.1+(j+(m-1)/2)*2*math.pi*(3 if i==1 else 6)/n); return OX+rr*math.cos(q),OY+rr*math.sin(q)
        gl=.5+.5*math.sin(2*math.pi*j/n*2-p*1.3+i); f=dict(fxb); f['bright']=(.80+.34*gl)*dark*(1+.32*math.sin(math.pi*prog(p,t0+1.7,t0+2.5)))
        late+=S.an.draw(x,y,h,phi,look=[1,3,5,2,8,4,10,7][j%8] if i==1 else [1,8,3,10,5,6,2,4,9][j%9],hl=hand(1),hr=hand(-1),head=(7*math.sin(p*1.1+k*2)+3*math.sin(p*1.6+k*4)),sway=2.2*math.sin(p*1.9+k*3)+(1-op)*7*math.sin(p*5+j),skirt=5*math.sin(p*1.9-.5+k*3)-(1-op)*op*60*(1 if o>0 else -1),wspread=-26 if i==2 else -16,fx=f,small=True,hs=(.8,.8),late=False)
    for a,M,k in late: S.an.part(a,M,**k)
# the twelve come together, in one wave: first the two at his left and right, then their neighbours, until the last hands meet above and below him
ARR=[{0:5.85,1:5.3,2:4.75,3:4.2,4:4.75,5:5.3,6:5.85}[min(j,12-j)] for j in range(12)]
def offer(p): # the little angel's free hand, in units of its own reach: (dx,dy) from her neck
    rest=(-150,150); out=(-268,-52)
    return keys(p,[(10.75,rest),(11.0,(-120,95)),(HAND,out,back_out),(SHUTS,out),(SHUTS+.25,(-264,-38)),(SHUTS+.5,(-248,8)),(SHUTS+.75,(-236,38)),(23.2,(-234,42)),(23.8,(-190,122))])
def near_ring(S,t,p,warm,front=False):
    rn,h,a0,_=ring_state(0,t,p); n=12; gap=smooth(prog(p,DOWN,11.0))*(1-smooth(prog(p,23.4,24.3))) # they make room: a place opens beside the little one
    lit=shine(p)*(1-smooth(prog(p,22.9,23.7))); A=[]
    for j in range(n):
        off=j if j<=6 else j-12 # signed place, 0 = the little angel at six o'clock; the gap is between 0 and 1 (to its left on screen)
        sh=(33*(1-abs(off-1)/6.) if j>=1 and j<=6 else (-3.5*(1-abs(off)/6.)))*gap
        th=a0+360*j/n+90+sh; e=smooth(prog(p,ARR[j]-1.9,ARR[j])); A.append((th-26*(1-e),rn+(1-e)*860,e))
    late=[]; info={}
    for j in range(n):
        th,r,e=A[j]
        if e<=0: continue
        q=math.radians(th); x,y=r*math.cos(q),r*math.sin(q); phi=th-90; k=2*math.pi*j/n; hh=h*(.84 if j==0 else 1.)
        def clasp(m): # shared point with neighbour j+m
            o=(j+m)%n; t2,r2,e2=A[o]; lk=smooth(prog(min(e,e2),.93,1.)); d=((t2-th+180)%360)-180; rr=(r+r2)/2; am=math.radians(th+d/2-math.copysign(math.degrees((5. if 0 in(j,o) else 17.)/rr)*lk,d)); rr=(r+r2)/2+h*(.085+.02*math.sin(p*2.+(j+min(m,0))*2.1)); wx,wy=rr*math.cos(am),rr*math.sin(am)
            fx,fy=x+math.cos(q)*h*.10-m*-1*math.sin(q)*h*.0,y; s_=m; loc=(-s_*h*.31,h*(.16+.03*math.sin(p*3+k))); ph=math.radians(phi); lx=x+loc[0]*math.cos(ph)-loc[1]*math.sin(ph); ly=y+loc[0]*math.sin(ph)+loc[1]*math.cos(ph)
            return lerp(lx,wx,lk),lerp(ly,wy,lk)
        hl,hr=clasp(1),clasp(-1); hands=['hand_a','hand_a']; hrot=[0,0]; sway=1.6*math.sin(p*1.7+k*3); head=4*math.sin(p*1.3+k*5); lift=(0,0); bend=(1,1)
        if gap>0 and j==1: # the neighbour across the gap lets go and waits, hand low
            ph=math.radians(phi); lo=(h*.31,h*(.13+.012*math.sin(p*2))); rx=x+lo[0]*math.cos(ph)-lo[1]*math.sin(ph); ry=y+lo[0]*math.sin(ph)+lo[1]*math.cos(ph); g=smooth(prog(gap,0,.6)); hr=(lerp(hr[0],rx,g),lerp(hr[1],ry,g))
        if j==0:
            o=offer(p); g=smooth(prog(p,DOWN+.1,10.9))*(1-smooth(prog(p,23.4,24.3))); hl=(lerp(hl[0],x+o[0],g),lerp(hl[1],y+o[1],g))
            if g>.4: hands[0]=pick(p,[(0,'hand_offer'),(SHUTS,'hand_offer_1'),(SHUTS+.25,'hand_offer_2'),(SHUTS+.5,'hand_offer_3')]); hrot[0]=keys(p,[(10.75,-25),(11.0,-30),(HAND,10),(23.2,12),(23.8,-30)])*(-1)
            head=lerp(head,keys(p,[(10.75,-4),(11.125,8),(SINKS,8),(SINKS+.125,5),(SINKS+.375,-9),(SINKS+.5,-12),(23.2,-14),(24.2,0)]),g); sway=lerp(sway,keys(p,[(10.75,0),(11.0,3),(HAND,-7),(SHUTS,-7),(SHUTS+.75,-3),(23.2,-2),(24.2,0)]),g) # she looks at him all the time; one movement: her head sinks
        if j and gap>0: near_=max(0,1-(abs(off)-1)/3.); head=lerp(head,head*.4,gap)+near_*gap*(1 if off>0 else -1)*keys(p,[(11.0,0),(11.4,9),(SINKS+.25,9),(SINKS+.75,-6),(23.4,-6),(24.2,0)]) # the ones beside the gap look at the two hands
        gl=.5+.5*math.sin(k*2-p*1.1); f=dict(bright=.90+.16*gl,opacity=min(1,e*6),tint=(1+.08*warm,1-.03*warm,1-.16*warm),rim=.35)
        if lit>0: k_=lit*(1. if j==0 else .55 if j in(1,11) else 0.); f['tint']=(f['tint'][0]*(1+.20*k_),f['tint'][1]*(1+.07*k_),f['tint'][2]*(1-.10*k_)); f['rim']=.35+.5*k_
        late+=S.an.draw(x,y,hh,phi,look=j,hl=hl,hr=hr,head=head,sway=sway,skirt=4.5*math.sin(p*1.7-.6+k*3)+(1-e)*24*(1 if j%2 else -1),wing=5*math.sin(p*(2.2 if e>=1 else 6)+k*4),wspread=-4,fx=f,hands=hands,hrot=hrot,late=False,headk=1.16 if j==0 else 1.,wk=1.25 if j==0 else 1.,one=True,hs=(1.08,.86) if j==0 else (.86,.86),shut=j==0 and pick(p,[(0,False),(6.5,True),(6.625,False),(12.0,True),(12.125,False),(SHUTS+.25,True),(24.0,False)]))
        info[j]=dict(x=x,y=y,hl=hl)
    S.tip=None
    for a,M,k in late:
        S.an.part(a,M,**k)
        if a=='hand_offer' or a.startswith('hand_offer_'): a='hand_offer'; pv=S.an.P[a]["piv"]; S.tip=ap(M,5-pv[0],16-pv[1]) # where her fingers end
    G=[] # a small gold light where two hands meet
    for j in info:
        o=(j+1)%n; tl=max(ARR[j],ARR[o])-.12; a=math.exp(-(t-tl)*3.2)*smooth(prog(t,tl,tl+.08)) if t>tl else 0
        if j==0 and t>23.5: a=math.exp(-(t-24.25)*3.2) if t>24.25 else 0
        if a>.01: G.append((*info[j]['hl'],a))
    if G: g=np.array(G); a=g[:,2]; S.points(g[:,:2],150+90*(1-a),np.stack([1.0*a,.62*a,.22*a,.7*a],1),blend='add'); S.points(g[:,:2],46,np.stack([2.2*a,1.7*a,.9*a,a],1),blend='add')
    return info
# ------------------------------------------------------------------ the Fool
FH=560.
deg=lambda v:math.degrees(math.atan2(v[1],v[0]))
def limb(sx,sy,tx,ty,l1,l2,sg): # two bones from a shoulder to a point: angles of upper arm and forearm; sg = side of the elbow
    dx,dy=tx-sx,ty-sy; d=min(max(math.hypot(dx,dy),abs(l1-l2)+20),l1+l2-1); th=math.atan2(dy,dx); e=math.acos(max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d)))); a1=th+sg*e; ex,ey=l1*math.cos(a1),l1*math.sin(a1); return math.degrees(a1),math.degrees(math.atan2(d*math.sin(th)-ey,d*math.cos(th)-ex))
def rig(F,q):
    """His pose from places on his own chest (pixels of the torso picture): LX LY = left wrist (blue), RX RY = right wrist (ochre), KX KY = where the Compass is held, KG = its tilt, cl = how far its legs are closed; HT = where the tassels hang on screen (0 = down)."""
    a=F.rig['aim']; P=F.parts; ln=lambda k:math.hypot(*a[k]); tr=q['torso']; w=q['rot']+tr; o={k:q[k] for k in('torso','legL','shinL','legR','shinR','crest')}
    a1,a2=limb(*P['armL']['at'],q['LX'],q['LY'],ln('armL'),ln('foreL'),q['LS']); b1,b2=limb(*P['armR']['at'],q['RX'],q['RY'],ln('armR'),ln('foreR'),q['RS'])
    al=a1-deg(a['armL']); fl=a2-al-90; ar=b1-deg(a['armR']); fr=b2-ar-90; wr=lambda v:(v+180)%360-180
    o.update(armL=wr(al),foreL=wr(fl),q_F=90+q['LF'],armR=wr(ar),foreR=wr(fr),handR=90+q['RF'],q_O=wr(q['OH']-b2+90-deg(a['handL']))+0.)
    o['k_A']=(q['KG']-q['cl']*.5,q['KX'],q['KY']); o['k_B']=q['cl']; o['k_J']=q['cl']*.5
    hd=q['head']; o['head']=(hd,0,0,-1,1); hang=(q['HT']-w-hd)*.8; o['tasR']=-hang; o['tasL']=-clamp(hang,-150,-14); o['tasA']=q['HT']-w-al-fl; o['tasB']=q['HT']-w-ar-fr; o['tasC']=o['tasD']=(q['HT']-q['rot'])*.85; return o
def reach(F,q,kw,tip,w): # bend the right arm so that the fingertips of the open hand are at `tip` (stage units)
    if w<=0: return q
    M=F.solve(pose=rig(F,q),**kw)['torso']; s=kw['height']/F.h; g=math.radians(q['OH']+q['rot']+q['torso']); lh=math.hypot(*F.rig['aim']['handL'])*s; v=np.linalg.inv(M)@np.array([tip[0]-lh*math.cos(g),tip[1]-lh*math.sin(g),1.]); q=dict(q); q['RX']=lerp(q['RX'],v[0],w); q['RY']=lerp(q['RY'],v[1],w); return q
KH=(540.,128.,21.) # where the Compass lies when he hugs it: its head beside his chin, its legs across his body, and a hand on it above and below
HUG=dict(LX=398,LY=388,LS=1,LF=0,RX=392,RY=600,RS=-1,RF=0,KX=KH[0],KY=KH[1],KG=KH[2],cl=9)
P0=dict(HUG,torso=0,head=0,crest=0,legL=24,shinL=20,legR=-18,shinR=16,OH=8)
AFRAID=dict(eyes='tiny',brows='sad',mouth='o'); AWE=dict(eyes='wide',brows='up',mouth='curious'); GLAD=dict(eyes='left',brows='up',mouth='smile'); GLADK=dict(eyes='down',brows='up',mouth='smile'); LOST=dict(eyes='tiny',brows='shock',mouth='shock'); SORRY=dict(eyes='left',brows='sad',mouth='frown'); SORRY2=dict(eyes='downside',brows='sad',mouth='frown')
ACT=[dict(t=0,face='shock',swap=AFRAID,torso=6,head=10,legL=52,shinL=-74,legR=-44,shinR=70),              # falling: a ball round the Compass
 dict(t=1.875,mv=5,legL=30,shinL=-40,legR=-58,shinR=84),dict(t=3.25,mv=5,legL=56,shinL=-70,legR=-30,shinR=50),
 dict(t=CAUGHT,mv=5,face='wonder',swap=AWE,torso=-5,head=-14,legL=30,shinL=-10,legR=-20,shinR=26),       # caught: he looks up, his knees come down
 dict(t=6.5,mv=8,torso=-7,head=-8,legL=10,shinL=12,legR=-30,shinR=44),dict(t=8.25,mv=8,torso=-4,head=-15,legL=34,shinL=-30,legR=-12,shinR=12),
 dict(t=DOWN,mv=10,torso=-3,head=-10,legL=20,shinL=12,legR=-16,shinR=26),dict(t=11.0,mv=4,torso=-4,head=-15),
 dict(t=SEES,mv=3,face='happy',swap=GLAD,torso=4,head=11),                                                   # her hand
 dict(t=LOOKS,mv=3,swap=GLADK,torso=3,head=19),                                                             # the Compass
 dict(t=REACH,mv=4,swap=GLAD,torso=8,head=5,reach=1.,out=1),                                                # one hand lets go of it
 dict(t=SLIPS,mv=1,ant=False),
 dict(t=SHOCK,mv=2,ant=False,face='shock',swap=LOST,torso=5,head=20),         # it is gone from his arm
 dict(t=SNATCH,mv=2,ant=False,torso=10,head=24,reach=0.,out=0,RX=588,RY=640,LX=500,LY=510),                   # both arms after it
 dict(t=SNATCH+.25,mv=3,ant=False,torso=-4,head=14,**{k:HUG[k] for k in('LX','LY','RX','RY')}),                # and back to his breast
 dict(t=SAD,mv=3,face='sad',swap=SORRY,torso=1,head=6),
 dict(t=DRIFT,mv=8,torso=-3,head=9,legL=34,shinL=-20,legR=-10,shinR=30),
 dict(t=22.0,mv=1,ant=False,swap=SORRY2),dict(t=22.625,mv=12,torso=-4,head=8,legL=26,shinL=8,legR=-20,shinR=30)]
B=[]; _q=dict(P0,reach=0.,out=0)
for _d in ACT: _q={**_q,**{k:v for k,v in _d.items() if k not in('mv','ant')}}; B.append({**_q,**{k:_d[k] for k in('mv','ant') if k in _d}})
def compass(p): # it slides out from under his arm: it tips, it goes, it hangs in the blue below him; then he has it again
    return keys(p,[(SLIPS-.125,KH),(SLIPS,(548,170,18)),(SLIPS+.125,(560,250,12)),(SLIPS+.25,(576,370,4)),(SLIPS+.375,(590,540,-6)),(SHOCK,(596,650,-13)),(SNATCH,(596,725,-17)),(SNATCH+.125,(590,725,-17)),(SNATCH+.25,(586,725,-15)),(SNATCH+.375,(570,440,2)),(SNATCH+.5,KH)],ease=lambda u:u)
def place(p,t): # his breast (he turns about it), his height, his tilt
    l=lambda u:u; x=keys(p,[(.375,150),(1.625,110,ease_out),(3.0,130),(4.5,0),(DOWN,0),(11.125,-404),(REACH,-404),(REACH+.5,-352),(SNATCH,-352),(SNATCH+.5,-372),(DRIFT,-372),(22.0,-432),(24.9,-432)])
    y=keys(p,[(.375,-1420),(1.625,40,ease_out),(3.0,-10),(4.5,40),(7.0,-129),(DOWN,-129),(11.125,664),(REACH,664),(REACH+.5,672),(SNATCH,672),(SNATCH+.5,664),(DRIFT,664),(22.0,560),(24.9,560)])
    h=keys(p,[(0,1480.),(4.875,1480.),(7.0,FH),(DRIFT,FH),(22.0,760.),(22.5,600.),(23.125,250.),(23.625,175.),(24.3,96.),(24.9,26.)]); y+=5*math.sin(p*1.5)*(h/FH)*smooth(prog(p,4,5))*(1-smooth(prog(p,10.5,11.2)))
    rot=keys(p,[(.375,196),(4.5,8,lambda u:1-(1-u)**1.25),(6.5,-6),(8.5,5),(DOWN+.4,12),(11.125,2),(REACH,2),(REACH+.5,9),(SHOCK,9),(SNATCH+.125,13),(SNATCH+.5,-3),(SAD+.375,2),(DRIFT,2),(22.0,-14),(24.9,-52)])
    if p>22.0: ox,oy=heart(t); k=smooth(prog(p,22.0,23.25)); x,y=lerp(x,ox+4*(1-k),k),lerp(y,oy-.23*h,k)
    return x,y,h,rot
def fool(S,t,p):
    if p<.375 or p>24.9: return
    x,y,h,rot=place(p,t); F=S.fool; q=beats(t,B,soft=0); face,swap=q['face'],q['swap']; q=dict(q); q['rot']=rot; q['KX'],q['KY'],q['KG']=compass(p); held=q['held']; w=p*2*math.pi
    q['HT']=keys(p,[(0,172),(3.0,150),(5.0,0),(DOWN,0),(10.4,30),(11.4,0),(SNATCH,0),(SNATCH+.25,26),(SNATCH+.625,-14),(SAD+.25,0),(DRIFT,0),(21.5,26),(22.5,10)])+(7 if p<5 else 4)*math.sin(w*.55); q['crest']=4*math.sin(w*.7)
    if p<4.5: q['HT']+=10*math.sin(w*1.7)
    if any(a<=p<a+.1 for a in(6.0,8.0,12.0,20.5)): swap={**swap,'eyes':'closed'} # he blinks
    r=math.radians(rot); foot=(x-math.sin(r)*h*.73,y+math.cos(r)*h*.73); kw=dict(x=foot[0],y=foot[1],height=h,rot=rot,seed=13,jitter=.5,t=t); q['reach']=clamp(q['reach']); q['OH']-=0
    if S.tip: q=reach(F,q,kw,(S.tip[0]-7.5,S.tip[1]-1.),q['reach']) # a finger's breadth from hers
    wm=shine(p); sil=smooth(prog(p,22.6,23.2)); deep=smooth(prog(p,DOWN,DOWN+.5))*(1-smooth(prog(p,10.6,11.2)))
    fx=dict(shadow=.34+.22*deep,shadow_off=(6+16*deep,10+26*deep),shadow_blur=12+16*deep,shadow_col=(.01,.015,.07),rim=.4+.5*wm*(1-sil),flat=.80*sil,flatcol=(.10,.025,.03),tint=(1+.30*wm,1-.07*wm,1-.38*wm)); op=q['out']>.6
    kw.pop('x'); kw.pop('y'); kw.pop('height'); return F.draw(foot[0],foot[1],h,pose=rig(F,q),face=face,swap=swap,show=('crown','fistL','openR' if op else 'fistR'),hide=('handL','tasB') if op else ('handL',),parts_fx={k:dict(glint=.35,emit=.10) for k in('k_A','k_B','k_J')},**kw,**fx)
# ------------------------------------------------------------------ the light in the opening
SUN='''uniform float rad,am,zoom,r0,fl,o0,o1,o2,o3,o4; uniform vec2 ce; vec4 image(vec2 p){ vec2 q=(p-ce)/zoom; float r=length(q); float R0=rad/540.; if(rad<=.5) return vec4(0); float e=fwidth(r); float d=1.-smoothstep(R0-e,R0+e,r); float u=r/R0; float an=atan(q.y,q.x); float br=fbm(vec2(an*9.,r*7.-T*.10))*.6+fbm(vec2(an*31.,r*16.-T*.16))*.4; vec3 c=mix(vec3(1.30,.98,.46),vec3(1.12,.58,.14),smoothstep(.10,.80,u+(br-.5)*.55)); c=mix(c,vec3(.92,.30,.05),smoothstep(.70,1.02,u+(br-.5)*.30)); c*=.86+.32*br; float k=an/6.28318*150.; float id=floor(k); float fr=abs(fract(k)-.5+.25*(hash11(id+3.)-.5)); float a0=.10+.30*hash11(id+.5),a1=.55+.45*hash11(id+7.); float ln=smoothstep(.13/u*.5,.03/u*.5,fr)*smoothstep(a0,a0+.05,u)*(1.-smoothstep(a1,a1+.12,u)); c*=1.-.30*ln;
 // in the last second the light settles into flat printed bands, paper discs that open from the middle one on top of the other: the sun of the next scene (s14), same place, same size
 float ew=fwidth(u),bl=0.,cov=0.,dk=0.; vec3 B=vec3(0); vec3 BC[5]=vec3[5](vec3(1.06,.39,.08),vec3(1.13,.61,.13),vec3(1.20,.84,.22),vec3(1.23,.96,.33),vec3(1.25,1.05,.52)); float BR[5]=float[5](1.02,.885,.752,.622,.485);
 float OO[5]=float[5](o0,o1,o2,o3,o4); for(int i=0;i<5;i++){ float o=OO[i]; if(o<=0.) break; float q1=1.-o; float rr=i==0?r0:BR[i]*(1.-q1*q1*q1); float m=1.-smoothstep(-ew,ew,u-rr); dk=mix(dk,0.,m)+(1.-m)*.45*smoothstep(.07,0.,u-rr)*(1.-o); B=mix(B,BC[i],m); if(i==0) cov=m; else bl=max(bl*(1.-m),smoothstep(.006,.002,abs(u-rr))); }
 B*=(.92+.16*br)*(1.-.22*bl)*(1.-.17*ln); B+=vec3(.07,.05,.01)*exp(-u*u*7.); c=mix(c,B,.90*cov*fl); c*=1.-dk*.6*(o1>0.?1.:fl);
 c*=1.-.35*smoothstep(.985,1.,u); float g=exp(-max(r-R0,0.)*5.5)*.55*am; vec3 G=vec3(1.0,.42,.10)*g; return vec4(mix(G,c,d),max(d,0.)); }'''
def sunrad(t): return 92*smooth(prog(t,20.8,21.8))+208*smoother(prog(t,18.9+END,21.5+END))**1.1
def sun(S,t,cam):
    rad=sunrad(t)
    if rad<1: return 0
    x,y,z=cam; ox,oy=heart(t); p=step(t); o=[clamp((step(t,12)-a-END)/.26,0,1) for a in(20.88,21.11,21.34,21.57)]; q=p-END # five paper discs open on it from the middle, one on top of the other; the glow turns flat over four poses
    S.shader(SUN,dict(rad=rad,r0=lerp(.12,1.02,ease_io(prog(q,20.625,21.125),1.6)),fl=pick(q,[(0,0.),(20.625,.25),(20.75,.5),(20.875,.75),(21.0,1.)]),o0=1. if q>=20.625 else 0.,o1=o[0],o2=o[1],o3=o[2],o4=o[3],am=max(.75*shine(t),smooth(prog(q+t-p,18.4,21))),zoom=z,ce=((ox-x)*z/540,(y-oy)*z/540))); return rad
CALL='''uniform vec2 ce; uniform float am,fa,few,zoom; vec4 image(vec2 p){ vec2 q=p-ce; float lq=length(q); float r=lq/zoom*1.48; float an=atan(q.x,-q.y); float n=176.; float k=an/6.28318*n; float id=floor(k); float h=hash11(id+211.),h2=hash11(id+57.3); float fr=abs(fract(k)-.5)*6.28318/n*lq*540.;
 float foc=exp(-(an+.5)*(an+.5)*11.); float len=(1.02+.55*h*h+.62*foc*(.45+.55*h2))*am; float wpx=(1.0+2.0*h2)*(1.-.75*smoothstep(.3*len,len+.001,r)); float ln=(1.-smoothstep(wpx-.7,wpx+.8,fr))*(1.-smoothstep(len-.10,len+.001,r))*smoothstep(.16,.26,r); ln*=.68+.32*smoothstep(.35,.60,fbm(vec2(id*3.7,r*14.))); ln*=step(few,hash11(id+91.7));
 vec3 c=mix(vec3(.88,.52,.13),vec3(1.24,.94,.46),h); return vec4(c,ln*.94*fa); }'''
def call(S,t,cam): # thin rays of gold round the light, as painters draw the light of heaven
    x,y,z=cam; ox,oy=heart(t); ce=((ox-x)*z/540,(y-oy)*z/540); a=ease_out(prog(t,20.8,21.8)); f=(1-smooth(prog(t,22.9,23.9)))*lerp(1,.62,smooth(prog(t,21.9,22.5)))
    if a>.004 and f>.004: S.shader(CALL,dict(ce=ce,am=a*lerp(1,.86,smooth(prog(t,21.9,22.5))),fa=f,few=.52,zoom=z))
def spheres(t,p,z,hinge):
    a=smooth(prog(t,6.0,8.0))*(1-hinge)
    if a<=0: return ()
    r=[ring_state(i,t,p) for i in range(3)]; top=lambda q:q[0]-q[1]*.285; hem=lambda q:q[0]+q[1]*.70
    return (((hem(r[2])+top(r[1]))/2*z,13*z**.6,a),((hem(r[1])+top(r[0]))/2*z,17*z**.6,a),((hem(r[0])+26)*z,20*z**.6,a*.9))
_r=np.random.RandomState(4); FS=dict(x=_r.uniform(-1000,1000,34),y=_r.uniform(0,1,34),k=_r.uniform(.8,1.7,34),s=_r.uniform(16,40,34),r=_r.uniform(-25,25,34))
def falling_stars(S,t): # he falls: near stars go up past him, slower and slower, until he floats
    a=smooth(prog(t,.35,1.1))*(1-smooth(prog(t,3.9,5.2)))
    if a<=0: return
    d=2500*(1-(1-prog(t,.2,5.2))**1.7); y=760-((FS['y']*1520+d*FS['k'])%1520); s=FS['s']*FS['k']*.8; c=np.stack([1.7*a+0*y,1.32*a+0*y,.7*a+0*y,.85*a+0*y],1)
    for j in(1,2): S.points(np.stack([FS['x'],y+j*s*.8],1),s*1.5,c*np.array([.5,.5,.5,.30/j]),rot=FS['r'],img=S.sky.star,screen=True)
    S.points(np.stack([FS['x'],y],1),s*1.9,c,rot=FS['r'],img=S.sky.star,screen=True)
def draw(S,t):
    p=step(t); cam=camera(t); x,y,z=cam; S.tip=None; S.camera(x,y,0,z); warm=1-(1-smooth(prog(t,18.8+END,21.4+END)))*(1-.45*shine(t)); ox,oy=heart(t); wake=smooth(prog(t,.25,3.0)); hinge=smooth(prog(t,DOWN+.3,11.4))*(1-smooth(prog(t,22.5,23.9)))
    calm=(lerp(0,-120,hinge),lerp(0,-30,hinge),lerp(420,760,hinge),lerp(.55*smooth(prog(t,4,8)),.92,hinge)); down=290*fallen(t)-14*max(0,t-5.)*fallen(t)
    S.sky.draw(skyclock(t),wake,cam=(x*.35,y*.35+down),zoom=z**.35,calm=calm,warm=warm*.9,wc=((ox-x)*z,(oy-y)*z),t=t,rings=spheres(t,p,z,hinge))
    sun(S,t,cam); call(S,t,cam)
    draw_far_ring(S,2,t,p,warm); draw_far_ring(S,1,t,p,warm*.7)
    S.sky.near(skyclock(t)*1.25,wake*(1-.6*warm),cam=(x*.5,y*.5+down*1.5),zoom=z**.42,calm=calm,t=t); falling_stars(S,t)
    behind=p>=22.5
    if behind: fool(S,t,p)
    near_ring(S,t,p,warm*.5)
    if not behind: fool(S,t,p)
    S.post.update(bloom=.45,paper=.42,vig=.30)
