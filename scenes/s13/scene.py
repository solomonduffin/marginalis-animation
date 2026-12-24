"""s13 THE BLUE HEAVEN, version 2, first round of repairs (24 Dec 13:10). 30.5 s. He falls, the angels catch him, he is offered a hand, and he cannot let go.
IN: lapis field with small gold stars. OUT: rings of angels round (0,0), opening radius 300 full of orange light. Before: out/versions/s13_c1r1. Version 1: scenes/s13/v1/scene_v1.py"""
import os,sys,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
from kit.acting import beats
import numpy as np
from sky import Sky
from angels import Angels,T,R,Z,ap
LAP=(.05,.10,.34)
DK=.4415; JO=(871*DK,52*DK); LEAN=18.9 # the Compass with real legs (build/divider.py): its joint, and how far each leg leans from upright (degrees)
# ------------------------------------------------------------------ the beats, in seconds
CATCH=3.75      # the linked arms of the lowest angels stop his fall
WONDER=4.375    # fear -> wonder
OUTC=5.125      # the camera goes out to the whole rose
R24,R36=5.25,6.625 # the two inner rings
DOWN=9.75       # the camera leaves the rose and goes down to the little angel
HAND=12.375     # her hand is out and still (it begins to rise at 11.75)
SEES=13.375     # he sees it: happy
CLOSE=14.125    # the camera goes to him and the Compass, there at 14.875
LOOKS=15.125    # he looks at the Compass
LETGO=16.25     # his right hand opens and comes off it
REACH=17.0      # and goes out to hers
ALMOST=18.25    # two hands, a finger's breadth apart
SLIPS=20.25     # his other hand opens a little: the Compass starts to go
SHOCK=20.75     # he sees it go
SNATCH=21.625   # both arms after it
GOT=21.875      # two fists on it, held
HUGS=22.25      # back to his breast, there at 22.75
SAD=23.125      # he looks at her
SINKS=23.875    # her head
SHUTS=24.25     # her hand
LIGHT0=24.875   # the light opens behind him
DRIFT=26.25     # it draws him away from her
Q=5.; END=Q+3.5 # Q: the closing runs Q seconds later than in version 2, END: later than in version 1, so the last frame is the same
DUR=25.5+Q
def setup(S):
    S.sky=Sky(S); S.an=Angels(S); F=S.fool=Puppet(S,'assets/cut/s13/fool13v3'); q=F.parts; D='../divider/'; M='../../fool/motley/'
    q['foreL']['img'],q['foreR']['img']='foreL_b.png','foreR_b.png'; q['head']['img']='head_b.png' # head_b: without the white sliver beside the goatee (build/repair.py)
    op=dict(img=q['handL']['img'],pivot=q['handL']['pivot']); aL,aR=q['handL']['at'],q['handR']['at']
    q['handR'].update(img=M+'handL_v4.png',scale=.264,pivot=(743.,516.),grp='fistR'); q['q_F']=dict(img=M+'handR_v4.png',scale=.264,pivot=(435.,516.),parent='foreL',at=(aL[0],aL[1]+7),z=12.4,grp='fistL') # both fists; what they hold runs through them FIST pixels beyond the wrist
    q['handL'].update(grp='openL',z=8.9); q['q_O']=dict(op,parent='foreR',at=(aR[0]+5,aL[1]-9),z=6.9,grp='openR')
    q['k_A']=dict(img=D+'legA.png',pivot=JO,parent='torso',at=(0.,0.),z=8.5,scale=.86); q['k_B']=dict(img=D+'legB.png',pivot=(78*DK,-52*DK),parent='k_A',at=JO,z=8.6); q['k_J']=dict(img=D+'joint.png',pivot=(144*DK,129*DK),parent='k_A',at=JO,z=8.7) # the Compass stands before his breast, whole; his left arm and both fists are in front of it
    q['eyes']['faces']['downside']='../fool13/eyes_downside.png'
    for n in('s13/fool13v3/foreL_b','s13/fool13v3/foreR_b','s13/fool13v3/head_b','fool/motley/handR_v4','fool/motley/handL_v4','s13/fool13/eyes_downside','s13/divider/legA','s13/divider/legB','s13/divider/joint'): S.tex('assets/cut/'+n+'.png')
# ------------------------------------------------------------------ camera (smooth). It never moves while a face changes.
NEAR=(-182.,694.,2.6); FACE=(-378.,630.,3.9); HANDS=(-160.,750.,5.4); BACK=(-172.,712.,2.5); WIDE2=(-190.,585.,1.35); LIGHT=(-575.,395.) # the places it stands in, and where the light opens: at his back, away from her
def heart(t): # the middle of heaven (rose, light, rays). It lies far behind the near ring and slides against it when the camera moves
    ez=smoother; b=22.7+Q; c=24.7+Q; a=LIGHT0-.25; return keys(t,[(a,0),(a+1.,LIGHT[0],smooth),(b,LIGHT[0]),(c,0,ez)]),keys(t,[(DOWN,0),(11.5,-62,ez),(a,-62),(a+1.,LIGHT[1],smooth),(b,LIGHT[1]),(c,0,ez)])
def shine(t): return smooth(prog(t,LIGHT0+.375,LIGHT0+1.)) # its light on everything
def camera(t):
    K=[(0,(0.,0.,0.)),(1.75,(0.,0.,0.)),(CATCH-.125,(0.,318.,math.log(.86))),(CATCH+.375,(0.,318.,math.log(.86))),(OUTC-.125,(0.,150.,math.log(.92))),(7.25,(0.,0.,math.log(.485))),(DOWN,(0.,0.,math.log(.492))),(11.625,NEAR),(CLOSE,NEAR),(CLOSE+.75,FACE),(REACH+.25,FACE),(REACH+1.,HANDS),(19.5,HANDS),(20.125,BACK),(LIGHT0-.125,BACK),(LIGHT0+.875,WIDE2),(22.5+Q,WIDE2),(24.75+Q,(0.,0.,0.))]
    K=[(a,(b[0],b[1],b[2] if b[2]<=0 else math.log(b[2]))) for a,b in K]; x,y,l=keys(t,K,ease=smoother); return x,y,math.exp(l)
def skyclock(t): # the currents wake slowly
    return t-1.1*(1-math.exp(-t/1.1)) if t<60 else t
def fallen(t): # how far the heaven has gone up past him, 0..1: steady while he falls, and it stops when he is caught
    u=prog(t,.2,CATCH+.35); return 1-(1-u)**1.25
def sag(p): return keys(p,[(CATCH-.125,0),(CATCH,30),(CATCH+.125,78),(CATCH+.25,96),(CATCH+.375,74),(CATCH+.5,26),(CATCH+.625,-14),(CATCH+.75,-8),(CATCH+.875,0)],ease=lambda u:u) # their arms give, and lift him
# ------------------------------------------------------------------ rings: neck radius, angel height, angle, haze
def ring_state(i,t,p):
    g=smoother(prog(t,22.5+Q,24.7+Q)); back=smoother(prog(p,22.5+Q,24.0+Q)) # the closing
    dim=smoother(prog(p,DOWN-.1,DOWN+.7))*(1-back)*(1-.22*shine(p)) # they step back into shadow while the two are alone
    if i==0:
        a=keys(p,[(0,-47),(CATCH+.5,-45),(DOWN,-7.5,smooth),(11.5,0,ease_out),(22.7+Q,0)])+(0 if p<22.7+Q else 3.4*(p-22.7-Q)**1.3/1.5); rn=lerp(lerp(735,808,smooth(prog(p,OUTC,7.0))),782,g); return rn,480,a,0.
    far=smoother(prog(p,DOWN+.3,11.5))*(1-back)
    if i==1: r=lerp(lerp(512,212,far),474,g); return r,lerp(lerp(200,97,far),210.9,g),-6.6*(p-END)-3,.02+.60*dim
    r=lerp(lerp(338,126,far),349,g); return r,lerp(lerp(116,45,far),101.9,g),7.2*(p-END),.06+.63*dim
N=(12,24,36)
def draw_far_ring(S,i,t,p,warm):
    rn,h,a0,hz=ring_state(i,t,p); OX,OY=heart(t); t0=(0,R24,R36)[i]
    if p<=t0: return
    fly=ease_out(prog(p,t0,t0+.5)); n=N[i]; grow=1+(n/2)*ease_io(prog(p,t0+.375,t0+1.625),1.5) # one angel comes in below; out of her, hand in hand, comes the next to both sides, until the last two meet at the top
    hz=clamp(hz-.10*warm); dark=1-.62*hz # distance is depth of shadow, only a little blue: gold mixed with much blue turns mauve
    hr=rn+h*.075; fxb=dict(flat=.22*hz,flatcol=(.02,.035,.17),tint=((1.02 if i==1 else .98)+.18*warm,(1.0 if i==1 else .92)+.02*warm,(.95 if i==1 else .82)-.18*warm),shadow=0); late=[]
    od=[j for m in range(n//2,-1,-1) for j in {m,(-m)%n}]
    for j in od:
        o=j if j<=n//2 else j-n
        if abs(o)>math.ceil(grow-1e-6)-1+1e-6 and grow<n/2+1: continue
        front=clamp(grow-abs(o)); o_=math.copysign(abs(o)-1+front if abs(o)>0 else 0,o); th=math.radians(a0+360*o_/n+90); r=rn+(1-fly)*760; x,y=OX+r*math.cos(th),OY+r*math.sin(th); phi=math.degrees(th)-90; k=2*math.pi*j/n
        def hand(m): q=th+math.pi/n*m; rr=hr+(1-fly)*760+h*.022*math.sin(p*2.1+(j+(m-1)/2)*2*math.pi*(3 if i==1 else 6)/n); return OX+rr*math.cos(q),OY+rr*math.sin(q)
        gl=.5+.5*math.sin(2*math.pi*j/n*2-p*1.3+i); f=dict(fxb); f['bright']=(.90+.26*gl)*dark*(1+.32*math.sin(math.pi*prog(p,t0+1.5,t0+2.25)))
        late+=S.an.draw(x,y,h,phi,look=[1,3,5,2,8,4,10,7][j%8] if i==1 else [1,8,3,10,5,6,2,4,9][j%9],hl=hand(1),hr=hand(-1),head=(7*math.sin(p*1.1+k*2)+3*math.sin(p*1.6+k*4)),sway=2.2*math.sin(p*1.9+k*3),skirt=5*math.sin(p*1.9-.5+k*3),wspread=-26 if i==2 else -16,fx=f,small=True,hs=(.8,.8),late=False)
    for a,M,k in late: S.an.part(a,M,**k)
# the twelve: the four below him link arms first and catch him; then the ring closes upward round him, hand by hand
ARR=[3.25,3.0,3.0,3.25,3.625,4.375,4.75,5.125,5.5,5.125,4.375,3.625]; ARR[6]=4.75; ARR[7]=5.125; ARR[8]=5.125; ARR[9]=4.75
def offer(p): # where the little angel's free hand points, from her neck. It swings up from below into the picture in seven poses, slower and slower, and is still
    a=HAND-.875; g=math.radians(keys(p,[(a,78),(a+.125,54),(a+.25,38),(a+.375,26),(a+.5,15),(a+.625,5),(a+.75,-5),(HAND,-13),(SHUTS,-13),(SHUTS+.125,-9),(SHUTS+.375,2),(SHUTS+.625,11),(23.2+Q,12),(23.8+Q,40)],ease=lambda u:u)); return -21-250*math.cos(g),17+250*math.sin(g)
def near_ring(S,t,p,warm,front=False):
    rn,h,a0,_=ring_state(0,t,p); n=12; gap=smooth(prog(p,DOWN,11.0))*(1-smooth(prog(p,23.4+Q,24.3+Q))) # they make room: a place opens beside the little one
    lit=shine(p)*(1-smooth(prog(p,22.9+Q,23.7+Q))); A=[]; sg=sag(p)
    for j in range(n):
        off=j if j<=6 else j-12 # signed place, 0 = the little angel at six o'clock; the gap is between 0 and 1 (to its left on screen)
        sh=(50*(1-abs(off-1)/6.) if j>=1 and j<=6 else (-3.5*(1-abs(off)/6.)))*gap
        th=a0+360*j/n+90+sh; e=smooth(prog(p,ARR[j]-1.5,ARR[j])); A.append((th-(20 if off<=1 else -20)*(1-e),rn+(1-e)*760,e))
    drop=lambda x,y:sg*max(0,y/math.hypot(x,y))**4
    late=[]; info={}
    for j in range(n):
        th,r,e=A[j]
        if e<=0: continue
        q=math.radians(th); x,y=r*math.cos(q),r*math.sin(q); phi=th-90; k=2*math.pi*j/n; hh=h*(lerp(1.,.80,smooth(prog(p,OUTC,DOWN))) if j==0 else 1.); y+=drop(x,y)
        def clasp(m): # shared point with neighbour j+m
            o=(j+m)%n; t2,r2,e2=A[o]; lk=smooth(prog(min(e,e2),.93,1.)); d=((t2-th+180)%360)-180; rr=(r+r2)/2; am=math.radians(th+d/2-math.copysign(math.degrees((5. if 0 in(j,o) else 17.)/rr)*lk,d)); rr=(r+r2)/2+h*(.085+.02*math.sin(p*2.+(j+min(m,0))*2.1)); wx,wy=rr*math.cos(am),rr*math.sin(am); wy+=drop(wx,wy)*1.12
            s_=m; loc=(-s_*h*.31,h*(.10+.02*math.sin(p*3+k))); ph=math.radians(phi); lx=x+loc[0]*math.cos(ph)-loc[1]*math.sin(ph); ly=y+loc[0]*math.sin(ph)+loc[1]*math.cos(ph)
            return lerp(lx,wx,lk),lerp(ly,wy,lk)
        hl,hr=clasp(1),clasp(-1); hands=['hand_a','hand_a']; hrot=[0,0]; sway=1.6*math.sin(p*1.7+k*3); head=4*math.sin(p*1.3+k*5)
        if gap>0 and j==1: # the neighbour across the gap lets go and waits, hand low
            ph=math.radians(phi); lo=(h*.31,h*(.13+.012*math.sin(p*2))); rx=x+lo[0]*math.cos(ph)-lo[1]*math.sin(ph); ry=y+lo[0]*math.sin(ph)+lo[1]*math.cos(ph); g=smooth(prog(gap,0,.6)); hr=(lerp(hr[0],rx,g),lerp(hr[1],ry,g))
        if j==0:
            o=offer(p); g=smooth(prog(p,DOWN+.1,11.0))*(1-smooth(prog(p,23.4+Q,24.3+Q))); hl=(lerp(hl[0],x+o[0],g),lerp(hl[1],y+o[1],g))
            if g>.4: hands[0]=pick(p,[(0,'hand_offer'),(SHUTS+.125,'hand_offer_2'),(SHUTS+.375,'hand_offer_3')]); hrot[0]=keys(p,[(HAND-.75,26),(HAND-.25,14),(HAND,10),(SHUTS,10),(SHUTS+.625,2),(23.2+Q,2),(23.8+Q,-30)])*(-1)
            head=lerp(head,keys(p,[(HAND-.625,-2),(HAND-.125,6),(SINKS,6),(SINKS+.125,3),(SINKS+.375,-10),(SINKS+.5,-13),(23.2+Q,-14),(24.2+Q,0)]),g); sway=lerp(sway,keys(p,[(HAND-.625,0),(HAND,-6),(SHUTS,-6),(SHUTS+.75,-2),(23.2+Q,-2),(24.2+Q,0)]),g) # she looks at him all the time; one movement: her head sinks
        if j and gap>0: near_=max(0,1-(abs(off)-1)/3.); head=lerp(head,head*.4,gap)+near_*gap*(1 if off>0 else -1)*keys(p,[(HAND-.5,0),(HAND,9),(SINKS+.25,9),(SINKS+.75,-6),(23.4+Q,-6),(24.2+Q,0)]) # the ones beside the gap look at the two hands
        gl=.5+.5*math.sin(k*2-p*1.1); f=dict(bright=.90+.16*gl,opacity=min(1,e*6),tint=(1+.08*warm,1-.03*warm,1-.16*warm),rim=.35)
        if lit>0: k_=lit*(1. if j==0 else .55 if j in(1,11) else 0.); f['tint']=(f['tint'][0]*(1+.20*k_),f['tint'][1]*(1+.07*k_),f['tint'][2]*(1-.10*k_)); f['rim']=.35+.3*k_
        late+=S.an.draw(x,y,hh,phi,look=j,hl=hl,hr=hr,head=head,sway=sway,skirt=4.5*math.sin(p*1.7-.6+k*3)+(1-e)*24*(1 if j%2 else -1),wing=5*math.sin(p*(2.2 if e>=1 else 6)+k*4),wspread=-4,fx=f,hands=hands,hrot=hrot,late=False,headk=1.12 if j==0 else 1.,wk=1.25 if j==0 else 1.,one=True,hs=(1.2,.92) if j==0 else (.86,.86),shut=j==0 and pick(p,[(0,False),(SHUTS+.125,True),(24.0+Q,False)]))
        info[j]=dict(x=x,y=y,hl=hl)
    S.tip=None
    for a,M,k in late:
        S.an.part(a,M,**k)
        if a.startswith('hand_offer'): pv=S.an.P['hand_offer']["piv"]; S.tip=ap(M,5-pv[0],16-pv[1]) # where her fingers end
    G=[] # a small gold light where two hands meet
    for j in info:
        o=(j+1)%n; tl=max(ARR[j],ARR[o])-.12; a=math.exp(-(t-tl)*3.2)*smooth(prog(t,tl,tl+.08)) if t>tl else 0
        if j in(0,1,2) and t>CATCH: a=max(a,1.2*math.exp(-(t-CATCH)*3.2)) # and under him, when they catch him
        if j==0 and t>23.5+Q: a=math.exp(-(t-24.25-Q)*3.2) if t>24.25+Q else 0
        if a>.01: G.append((*info[j]['hl'],a))
    if G: g=np.array(G); a=g[:,2]; S.points(g[:,:2],150+90*(1-a),np.stack([1.0*a,.62*a,.22*a,.7*a],1),blend='add'); S.points(g[:,:2],46,np.stack([2.2*a,1.7*a,.9*a,a],1),blend='add')
    return info
# ------------------------------------------------------------------ the Fool
FH=560.
deg=lambda v:math.degrees(math.atan2(v[1],v[0]))
def limb(sx,sy,tx,ty,l1,l2,sg): # two bones from a shoulder to a point: angles of upper arm and forearm; sg = side of the elbow
    dx,dy=tx-sx,ty-sy; d=min(max(math.hypot(dx,dy),abs(l1-l2)+20),l1+l2-1); th=math.atan2(dy,dx); e=math.acos(max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d)))); a1=th+sg*e; ex,ey=l1*math.cos(a1),l1*math.sin(a1); return math.degrees(a1),math.degrees(math.atan2(d*math.sin(th)-ey,d*math.cos(th)-ex))
FIST=(743-478)*.264 # from the wrist to the thing a fist holds, in torso pixels
def held(c,leg,d): # the wrist that puts a fist on a leg of the Compass, d torso pixels below its joint, and the turn of that fist: what he holds always runs through his fist
    x,y,g,cl=c; a=g+LEAN if leg=='A' else g+cl-LEAN; r=math.radians(a); px,py=x-math.sin(r)*d,y+math.cos(r)*d; s=-1 if leg=='A' else 1; return px+s*FIST*math.cos(r),py+s*FIST*math.sin(r),a
def rig(F,q):
    """His pose from places on his own chest (pixels of the torso picture). C = the Compass (joint x, y, tilt, how far closed). hL hR = 1: that fist is on the Compass, dL dR below its joint; 0: the hand is free at LX LY / RX RY and points along OL / OH. HT = where the tassels hang on screen (0 = down)."""
    a=F.rig['aim']; P=F.parts; ln=lambda k:math.hypot(*a[k]); tr=q['torso']; w=q['rot']+tr; o={k:q[k] for k in('torso','legL','shinL','legR','shinR','crest')}; c=q['C']; hL,hR=clamp(q['hL']),clamp(q['hR'])
    u,v,FL=held(c,'A',q['dL']); LX,LY=lerp(q['LX'],u,hL),lerp(q['LY'],v,hL); u,v,FR=held(c,'B',q['dR']); RX,RY=lerp(q['RX'],u,hR),lerp(q['RY'],v,hR)
    a1,a2=limb(*P['armL']['at'],LX,LY,ln('armL'),ln('foreL'),q['LS']); b1,b2=limb(*P['armR']['at'],RX,RY,ln('armR'),ln('foreR'),q['RS'])
    al=a1-deg(a['armL']); fl=a2-al-90; ar=b1-deg(a['armR']); fr=b2-ar-90; wr=lambda v:(v+180)%360-180; oh=deg(a['handL'])
    o.update(armL=wr(al),foreL=wr(fl),q_F=wr(FL-a2+90),handL=wr(q['OL']-a2+90-oh),armR=wr(ar),foreR=wr(fr),handR=wr(FR-b2+90),q_O=wr(q['OH']-b2+90-oh))
    o['k_A']=(c[2],c[0],c[1]); o['k_B']=c[3]; o['k_J']=c[3]*.5; o['mouth']=(0,0,0,q['mo'],q['mo'])
    hd=q['head']; o['head']=(hd,0,0,-1,1); hang=(q['HT']-w-hd)*.8; o['tasR']=-hang; o['tasL']=-clamp(hang,-150,-14); o['tasA']=q['HT']-w-al-fl; o['tasB']=q['HT']-w-ar-fr; o['tasC']=o['tasD']=(q['HT']-q['rot'])*.85; return o
def reach(F,q,kw,tip,w): # bend the right arm so that the fingertips of the open hand are at `tip` (stage units)
    if w<=0: return q
    M=F.solve(pose=rig(F,q),**kw)['torso']; s=kw['height']/F.h; g=math.radians(q['OH']+q['rot']+q['torso']); lh=math.hypot(*F.rig['aim']['handL'])*s; v=np.linalg.inv(M)@np.array([tip[0]-lh*math.cos(g),tip[1]-lh*math.sin(g),1.]); q=dict(q); q['RX']=lerp(q['RX'],v[0],w); q['RY']=lerp(q['RY'],v[1],w); return q
HUG=(520.,-6.,-6.,12.) # the Compass on his breast: its joint beside his chin, its legs down before him
P0=dict(torso=0,head=0,crest=0,legL=24,shinL=20,legR=-18,shinR=16,hL=1,hR=1,dL=330,dR=560,LX=400,LY=400,OL=14,LS=1,RX=815,RY=330,OH=-52,RS=-1,reach=0.,mo=1.)
AFRAID=dict(eyes='tiny',brows='sad',mouth='o'); AWE=dict(eyes='up',brows='up',mouth='o'); GLAD=dict(eyes='left',brows='up',mouth='smile'); GLADK=dict(eyes='down',brows='up',mouth='smile'); LOST=dict(eyes='down',brows='sad',mouth='o'); SORRY=dict(eyes='left',brows='sad',mouth='frown'); SORRY2=dict(eyes='downside',brows='sad',mouth='frown')
ACT=[dict(t=0,face='shock',swap=AFRAID,torso=6,head=8,legL=40,shinL=-60,legR=-44,shinR=70),                 # falling: a ball round the Compass
 dict(t=1.75,mv=5,legL=12,shinL=-20,legR=-66,shinR=84),
 dict(t=CATCH-.25,mv=3,ant=False,torso=0,head=2,legL=-58,shinL=66,legR=-84,shinR=92),                       # he sits down in their linked arms
 dict(t=CATCH+.125,mv=2,ant=False,torso=10,head=16,legL=-74,shinL=50,legR=-98,shinR=80),
 dict(t=WONDER,mv=4,ant=False,face='wonder',swap=AWE,mo=.66,torso=-5,head=-14,legL=-6,shinL=20,legR=-40,shinR=46), # caught: he looks up at them
 dict(t=6.75,mv=8,torso=-7,head=-9,legL=10,shinL=12,legR=-30,shinR=44),dict(t=8.25,mv=8,torso=-4,head=-15,legL=28,shinL=-14,legR=-12,shinR=12),
 dict(t=DOWN,mv=10,torso=-3,head=-12,legL=20,shinL=12,legR=-16,shinR=26),dict(t=11.0,mv=4,torso=-5,head=-17),
 dict(t=SEES,mv=3,face='happy',swap=GLAD,mo=1.,torso=4,head=9),                                              # her hand
 dict(t=LOOKS,mv=3,swap=GLADK,torso=1,head=24),                                                              # the Compass
 dict(t=LETGO,mv=1,ant=False,OH=112),dict(t=LETGO+.25,mv=1,ant=False,hR=0.,RS=1,OH=-48),                                                                         # one hand comes off it, open, beside it
 dict(t=REACH,mv=4,swap=GLAD,torso=8,head=6,OH=8,reach=.5,RX=880,RY=520),                                                  # and goes out to her
 dict(t=ALMOST-.375,mv=3,ant=False,reach=1.),
 dict(t=SLIPS,mv=2,ant=False,hL=0.,torso=11,LX=404,LY=338),                                                  # he leans to her; the other hand opens
 dict(t=SHOCK,mv=2,ant=False,face='shock',swap=LOST,torso=9,head=24),                                        # it is gone from his arm
 dict(t=SNATCH,mv=2,ant=False,hL=1.,hR=1.,dL=118,dR=330,torso=26,head=20,reach=0.,RS=-1),                           # both arms after it: two fists on it
 dict(t=HUGS,mv=4,ant=False,torso=-6,head=20,dL=330,dR=560),                                                  # and back to his breast
 dict(t=SAD,mv=3,face='sad',swap=SORRY,torso=1,head=4),
 dict(t=DRIFT,mv=6,ant=False,torso=20,head=10,legL=-34,shinL=-16,legR=-62,shinR=-8),                          # drawn away by the middle of his body: head and feet stay behind, towards her
 dict(t=DRIFT+.75,mv=1,ant=False,swap=SORRY2),dict(t=DRIFT+1.75,mv=8,ant=False,torso=12,head=8,legL=-20,shinL=-10,legR=-48,shinR=10)]
B=[]; _q=dict(P0)
for _d in ACT: _q={**_q,**{k:v for k,v in _d.items() if k not in('mv','ant')}}; B.append({**_q,**{k:_d[k] for k in('mv','ant') if k in _d}})
FALL=(66.,158.,-30.) # how far it falls (stage units) and how far it tips, until his fists have it
def torso(F,p,t,q=None): # where his breast is in the picture
    q=q or dict(beats(p,B,soft=0)); x,y,h,rot=place(p,t); r=math.radians(rot); q=dict(q); q['rot']=rot; q.setdefault('C',HUG); q.setdefault('HT',0); return F.solve(x-math.sin(r)*h*.73,y+math.cos(r)*h*.73,h,pose={'torso':q['torso']},rot=rot,jitter=0.),rot+q['torso']
def compass(F,p,t,q): # it tips out of his open hand and goes down past him, one steady movement, until his fists have it
    a=SLIPS+.125
    if p<a or p>=HUGS+.5: return HUG
    if 'M0' not in F.rig: m,g=torso(F,a-.125,a-.125); F.rig['M0']=(m['torso']@np.array([HUG[0],HUG[1],1.]),g)
    (x0,y0,_),g0=F.rig['M0']; u=clamp((p-a+.125)/(SNATCH+.25-a)); X,Y,G=x0+FALL[0]*u**.8,y0+FALL[1]*u**1.5,HUG[2]+g0+FALL[2]*u**1.3; Y+=4*(p>=GOT); m,g=torso(F,p,t,q); v=np.linalg.inv(m['torso'])@np.array([X,Y,1.]); c=(v[0],v[1],G-g,lerp(HUG[3],0.,u))
    k=clamp((p-HUGS+.125)/.625) if p>=HUGS else 0.; return tuple(lerp(i,j,k*k*(3-2*k)) for i,j in zip(c,HUG))
def place(p,t): # his breast (he turns about it), his height, his tilt
    l=lambda u:u; C=CATCH; hip=735-.19*1050 # where his breast is when he sits on their arms
    x=keys(p,[(.25,170),(1.5,120,ease_out),(C-.125,10),(C,0),(DOWN,0),(11.375,-392),(REACH,-392),(REACH+.5,-360),(SNATCH-.125,-360),(GOT,-322),(HUGS,-322),(HUGS+.5,-366),(DRIFT,-366),(DRIFT+1.5,LIGHT[0]+10,ease_io)])
    y=keys(p,[(.125,-1250),(1.375,-40,ease_out),(2.75,70,l),(C-.125,hip-120,ease_in),(C,hip+20,l)]) if p<C else hip+sag(p)*1.05 if p<C+.5 else keys(p,[(C+.5,hip+26),(5.25,130,ease_out),(7.25,-129),(DOWN,-129),(11.375,666),(REACH,666),(REACH+.5,674),(SNATCH-.125,674),(GOT,738),(HUGS,738),(HUGS+.5,666),(DRIFT,666),(DRIFT+1.5,LIGHT[1]-10,ease_io)])
    d=DRIFT; h=keys(p,[(0,1480.),(1.75,1480.),(C,1050.),(C+.5,1050.),(5.0,1360.),(7.25,FH),(d,FH),(d+.75,430.),(d+1.5,250.),(d+2.0,185.),(d+2.625,104.),(d+3.25,26.)],ease=l); y+=5*math.sin(p*1.5)*(h/FH)*smooth(prog(p,4.75,5.5))*(1-smooth(prog(p,10.6,11.3)))
    rot=keys(p,[(.25,200),(C-.125,14,lambda u:u**1.15),(C+.25,-4),(C+.75,4),(7.0,-6),(8.75,5),(DOWN+.4,10),(11.375,0),(REACH,0),(REACH+.5,7),(SNATCH-.125,7),(GOT,27),(HUGS,27),(HUGS+.5,-4),(SAD+.375,1),(d,1),(d+.75,12),(d+1.5,18),(d+3.25,64)])
    if p>d+1.5: ox,oy=heart(t); k=smooth(prog(p,d+1.5,d+2.)); x,y=ox+10*(1-k),oy-10*(1-k)-.23*h*k
    return x,y,h,rot
def fool(S,t,p):
    if p<.25 or p>DRIFT+3.25: return
    x,y,h,rot=place(p,t); F=S.fool; q=beats(t,B,soft=0); face,swap=q['face'],q['swap']; q=dict(q); q['rot']=rot; q['C']=compass(F,p,t,q); w=p*2*math.pi
    q['HT']=keys(p,[(0,172),(3.0,168),(CATCH,150),(CATCH+.25,0),(CATCH+.5,-26),(CATCH+.875,8),(DOWN,0),(10.4,30),(11.5,0),(SNATCH,0),(GOT,24),(HUGS+.25,40),(HUGS+.625,-14),(SAD+.25,0),(DRIFT,0),(DRIFT+.375,-62),(DRIFT+1.5,-74)])+(7 if p<5 else 3)*math.sin(w*.55); q['crest']=4*math.sin(w*.7)
    if p<CATCH: q['HT']+=12*math.sin(w*1.7)
    if any(a<=p<a+.1 for a in(6.0,8.5,12.75,25.5)): swap={**swap,'eyes':'closed'} # he blinks
    r=math.radians(rot); foot=(x-math.sin(r)*h*.73,y+math.cos(r)*h*.73); kw=dict(x=foot[0],y=foot[1],height=h,rot=rot,seed=13,jitter=.5,t=t); q['reach']=clamp(q['reach'])
    if S.tip: q=reach(F,q,kw,(S.tip[0]-7.5,S.tip[1]-1.),q['reach']) # a finger's breadth from hers
    wm=shine(p); d=DRIFT; sil=1.*(p>=d+1.1); glow=.55*math.sin(math.pi*prog(p,LOOKS+.25,LETGO-.125)) # while he looks at it the gold catches the light
    fx=dict(shadow=.34,shadow_off=(6,10),shadow_blur=12,shadow_col=(.01,.015,.07),rim=.35*(1-wm),flat=.86*sil,flatcol=(.08,.02,.025)); oL,oR=q['hL']<.5,q['hR']<.5 or LETGO<=p<REACH or SNATCH<=p<SNATCH+.1
    if SNATCH<=p<SNATCH+.1: oL=True # the hands are still open on the way down
    kw.pop('x'); kw.pop('y'); kw.pop('height')
    def go(): F.draw(foot[0],foot[1],h,pose=rig(F,q),face=face,swap=swap,show=('crown','openL' if oL else 'fistL','openR' if oR else 'fistR'),hide=('tasB',) if oR else (),parts_fx={**{k:dict(glint=.35+.65*glow,emit=.10+.30*glow) for k in('k_A','k_B','k_J')},**{k:dict(rim=0.,edge=.3) for k in('shinL','shinR') if wm>0}},**kw,**fx)
    if wm<=0: return go()
    # the light falls on him from the side of the sun: the same figure once more in orange, through a mask that fades away from it
    with S.group(keep=True) as g: go()
    S.layer(g,tint=(1-.22*wm,1-.26*wm,1-.16*wm)); ox,oy=heart(t); a,b=S.project(ox,oy)[:2],S.project(x,y+.1*h)[:2]; dx,dy=a[0]-b[0],a[1]-b[1]; n=max(1.,math.hypot(dx,dy)); z=S.cam[3]
    with S.group(keep=True) as m: S.shader('uniform vec2 c,d; uniform float w,am; vec4 image(vec2 p){ float u=dot(p-c,d)/w; float a=am*smoothstep(-.55,.75,u); return vec4(a,a,a,a);}',dict(c=((x-S.cam[0])*z/540,(S.cam[1]-y-.1*h)*z/540),d=(dx/n,-dy/n),w=.20*h*z/540,am=wm))
    S.layer(g,mask=m['tex'],tint=lerp3((1.44,.98,.54),(1.,1.,1.),sil))
def lerp3(a,b,u): return tuple(lerp(x,y,u) for x,y in zip(a,b))
# ------------------------------------------------------------------ the light in the opening
SUN='''uniform float rad,am,zoom,r0,fl,o0,o1,o2,o3,o4; uniform vec2 ce; vec4 image(vec2 p){ vec2 q=(p-ce)/zoom; float r=length(q); float R0=rad/540.; if(rad<=.5) return vec4(0); float e=fwidth(r); float d=1.-smoothstep(R0-e,R0+e,r); float u=r/R0; float an=atan(q.y,q.x); float br=fbm(vec2(an*9.,r*7.-T*.10))*.6+fbm(vec2(an*31.,r*16.-T*.16))*.4; vec3 c=mix(vec3(1.30,.98,.46),vec3(1.12,.58,.14),smoothstep(.10,.80,u+(br-.5)*.55)); c=mix(c,vec3(.92,.30,.05),smoothstep(.70,1.02,u+(br-.5)*.30)); c*=.86+.32*br; float k=an/6.28318*150.; float id=floor(k); float fr=abs(fract(k)-.5+.25*(hash11(id+3.)-.5)); float a0=.10+.30*hash11(id+.5),a1=.55+.45*hash11(id+7.); float ln=smoothstep(.13/u*.5,.03/u*.5,fr)*smoothstep(a0,a0+.05,u)*(1.-smoothstep(a1,a1+.12,u)); c*=1.-.30*ln;
 // in the last second the light settles into flat printed bands, paper discs that open from the middle one on top of the other: the sun of the next scene (s14), same place, same size
 float ew=fwidth(u),bl=0.,cov=0.,dk=0.; vec3 B=vec3(0); vec3 BC[5]=vec3[5](vec3(1.06,.39,.08),vec3(1.13,.61,.13),vec3(1.20,.84,.22),vec3(1.23,.96,.33),vec3(1.25,1.05,.52)); float BR[5]=float[5](1.02,.885,.752,.622,.485);
 float OO[5]=float[5](o0,o1,o2,o3,o4); for(int i=0;i<5;i++){ float o=OO[i]; if(o<=0.) break; float q1=1.-o; float rr=i==0?r0:BR[i]*(1.-q1*q1*q1); float m=1.-smoothstep(-ew,ew,u-rr); dk=mix(dk,0.,m)+(1.-m)*.45*smoothstep(.07,0.,u-rr)*(1.-o); B=mix(B,BC[i],m); if(i==0) cov=m; else bl=max(bl*(1.-m),smoothstep(.006,.002,abs(u-rr))); }
 B*=(.92+.16*br)*(1.-.22*bl)*(1.-.17*ln); B+=vec3(.07,.05,.01)*exp(-u*u*7.); c=mix(c,B,.90*cov*fl); c*=1.-dk*.6*(o1>0.?1.:fl);
 c*=1.-.35*smoothstep(.985,1.,u); float g=exp(-max(r-R0,0.)*5.5)*.55*am; vec3 G=vec3(1.0,.42,.10)*g; return vec4(mix(G,c,d),max(d,0.)); }'''
def sunrad(t): return 92*smooth(prog(t,LIGHT0+.125,LIGHT0+.875))+208*smoother(prog(t,18.9+END,21.5+END))**1.1
def sun(S,t,cam):
    rad=sunrad(t)
    if rad<1: return 0
    x,y,z=cam; ox,oy=heart(t); s=step(t,12); o=[clamp((s-LIGHT0-.25-.12*i)/.26,0,1) for i in(1,2,3,4)] # the paper sun of s14, five flat discs, from the moment it opens
    S.shader(SUN,dict(rad=rad,r0=1.02,fl=1.,o0=1.,o1=o[0],o2=o[1],o3=o[2],o4=o[3],am=max(.75*shine(t),smooth(prog(t,18.4+END,21+END))),zoom=z,ce=((ox-x)*z/540,(y-oy)*z/540))); return rad
CALL='''uniform vec2 ce; uniform float am,fa,few,zoom; vec4 image(vec2 p){ vec2 q=p-ce; float lq=length(q); float r=lq/zoom*1.48; float an=atan(q.x,-q.y); float n=176.; float k=an/6.28318*n; float id=floor(k); float h=hash11(id+211.),h2=hash11(id+57.3); float fr=abs(fract(k)-.5)*6.28318/n*lq*540.;
 float foc=exp(-(an+.5)*(an+.5)*11.); float len=(1.02+.55*h*h+.62*foc*(.45+.55*h2))*am; float wpx=(1.0+2.0*h2)*(1.-.75*smoothstep(.3*len,len+.001,r)); float ln=(1.-smoothstep(wpx-.7,wpx+.8,fr))*(1.-smoothstep(len-.10,len+.001,r))*smoothstep(.16,.26,r); ln*=.68+.32*smoothstep(.35,.60,fbm(vec2(id*3.7,r*14.))); ln*=step(few,hash11(id+91.7));
 vec3 c=mix(vec3(.88,.52,.13),vec3(1.24,.94,.46),h); return vec4(c,ln*.94*fa); }'''
def call(S,t,cam): # thin rays of gold round the light, as painters draw the light of heaven
    x,y,z=cam; ox,oy=heart(t); ce=((ox-x)*z/540,(y-oy)*z/540); a=ease_out(prog(t,LIGHT0+.25,LIGHT0+1.125)); f=(1-smooth(prog(t,22.9+Q,23.9+Q)))
    if a>.004 and f>.004: S.shader(CALL,dict(ce=ce,am=a*.9,fa=f*.8,few=.52,zoom=z))
def spheres(t,p,z,hinge):
    a=smooth(prog(t,7.0,8.5))*(1-hinge)
    if a<=0: return ()
    r=[ring_state(i,t,p) for i in range(3)]; top=lambda q:q[0]-q[1]*.285; hem=lambda q:q[0]+q[1]*.70
    return (((hem(r[2])+top(r[1]))/2*z,13*z**.6,a),((hem(r[1])+top(r[0]))/2*z,17*z**.6,a),((hem(r[0])+26)*z,20*z**.6,a*.9))
_r=np.random.RandomState(4); FS=dict(x=_r.uniform(-1000,1000,34),y=_r.uniform(0,1,34),k=_r.uniform(.8,1.7,34),s=_r.uniform(16,40,34),r=_r.uniform(-25,25,34))
def falling_stars(S,t): # he falls: near stars go up past him, fast and steady, and stop when he is caught
    a=smooth(prog(t,.2,.7))*(1-smooth(prog(t,CATCH+.5,CATCH+1.25)))
    if a<=0: return
    d=1150*min(t,CATCH)+(170*(1-math.exp(-(t-CATCH)*7)) if t>CATCH else 0); v=1. if t<CATCH else math.exp(-(t-CATCH)*7); y=760-((FS['y']*1520+d*FS['k'])%1520); s=FS['s']*FS['k']*.8; c=np.stack([1.7*a+0*y,1.32*a+0*y,.7*a+0*y,.85*a+0*y],1)
    for j in(1,2,3,4): S.points(np.stack([FS['x'],y+j*s*(.25+.9*v)],1),s*1.5,c*np.array([.5,.5,.5,.42/j]),rot=FS['r'],img=S.sky.star,screen=True)
    S.points(np.stack([FS['x'],y],1),s*1.9,c,rot=FS['r'],img=S.sky.star,screen=True)
_r2=np.random.RandomState(9); DS=dict(a=_r2.uniform(0,6.283,46),r=_r2.uniform(0,1,46),k=_r2.uniform(.75,1.3,46),s=_r2.uniform(13,30,46))
def drawn_stars(S,t,cam): # the light draws everything near it: the same near stars now run towards it, and he with them
    a=smooth(prog(t,DRIFT-.5,DRIFT+.25))*(1-smooth(prog(t,DRIFT+2.0,DRIFT+2.75)))
    if a<=0: return
    ox,oy=heart(t); X,Y=S.project(ox,oy)[:2]; X0,Y0=S.project(cam[0],cam[1])[:2]; X,Y=(X-X0),(Y-Y0); r=1-((DS['r']+.55*DS['k']*(t-DRIFT+.5))%1.); ca,sa=np.cos(DS['a']),np.sin(DS['a']); e=a*np.clip(r*4-.5,0,1)*np.clip((1-r)*5,0,1)
    for j,o in((3,.16),(2,.26),(1,.42),(0,1.)): rr=190+1500*(r+.014*j); c=np.stack([1.7*e,1.25*e,.55*e,.9*e*o],1); S.points(np.stack([X+rr*ca,Y+rr*sa],1),DS['s']*(.55+.75*r)*1.9,c,rot=0,img=S.sky.star,screen=True)
def draw(S,t):
    p=step(t); cam=camera(t); x,y,z=cam; S.tip=None; S.camera(x,y,0,z); warm=1-(1-smooth(prog(t,18.8+END,21.4+END)))*(1-.45*shine(t)); ox,oy=heart(t); wake=smooth(prog(t,.1,2.0)); hinge=smooth(prog(t,DOWN+.3,11.6))*(1-smooth(prog(t,22.5+Q,23.9+Q)))
    calm=(lerp(0,-120,hinge),lerp(0,-30,hinge),lerp(420,760,hinge),lerp(.55*smooth(prog(t,4,8)),.92,hinge)); down=290*fallen(t)-12*max(0,t-6.)
    S.sky.draw(skyclock(t),wake,cam=(x*.35,y*.35+down),zoom=z**.35,calm=calm,warm=warm*.9,wc=((ox-x)*z,(oy-y)*z),t=t,rings=spheres(t,p,z,hinge))
    sun(S,t,cam); call(S,t,cam)
    draw_far_ring(S,2,t,p,warm); draw_far_ring(S,1,t,p,warm*.7)
    S.sky.near(skyclock(t)*1.25,wake*(1-.6*warm),cam=(x*.5,y*.5+down*1.5),zoom=z**.42,calm=calm,t=t); falling_stars(S,t); drawn_stars(S,t,cam)
    behind=p>=DRIFT+.75
    if behind: fool(S,t,p)
    near_ring(S,t,p,warm*.5)
    if not behind: fool(S,t,p)
    S.post.update(bloom=.45,paper=.42,vig=.30)
