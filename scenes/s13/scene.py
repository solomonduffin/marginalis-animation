"""s13 THE BLUE HEAVEN. 22 s. IN: lapis field with small gold stars. OUT: rings of angels round (0,0), opening radius 300 full of orange light."""
import os,sys,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import numpy as np
from sky import Sky
from angels import Angels,T,R,Z,ap
DUR=22.
LAP=(.05,.10,.34)
DK=.4415; JO=(871*DK,52*DK); GRIP=(JO[0]-18.5,JO[1]+226.); TA=(16*DK,2575*DK); TB=(JO[0]+(950-78)*DK,JO[1]+(2456+52)*DK) # the Compass with real legs (build/divider.py): joint, grip in the fist, the two points
def divider(F): # give this Fool the Compass whose legs open and close
    D='../divider/'; F.parts.update(q_A=dict(img=D+'legA.png',pivot=GRIP,parent='handR',at=F.parts['h_compass']['at'],z=11,grp='divider',scale=.86),q_B=dict(img=D+'legB.png',pivot=(78*DK,-52*DK),parent='q_A',at=JO,z=11.1,grp='divider'),q_J=dict(img=D+'joint.png',pivot=(144*DK,129*DK),parent='q_A',at=JO,z=11.2,grp='divider')); [F.S.tex('assets/cut/s13/divider/'+n+'.png') for n in('legA','legB','joint')]; return F
def setup(S):
    S.sky=Sky(S); S.an=Angels(S); S.fool=divider(Puppet(S,'assets/cut/s13/fool13v3')); S.foolC=divider(Puppet(S,'assets/cut/s13/fool13v3')); S.foolP=divider(Puppet(S,'assets/cut/s13/fool13v3')); q=S.foolP.parts; q['armL']['z'],q['foreL']['z'],q['tasA']['z']=3.4,3.5,3.45; q=S.foolC.parts; q['foreL']['z'],q['handL']['z']=19.9,19.8 # C: his left hand lies on the crown, in front of it; P: pulled up, his left arm reaches from behind his neck
    for F in(S.fool,S.foolC,S.foolP): S.tex('assets/cut/fool/motley/handR_v4.png'); F.parts['foreL']['img']='foreL_b.png'; S.tex('assets/cut/s13/fool13v3/foreL_b.png'); F.parts['handR'].update(img='../../fool/motley/handR_v4.png',pivot=[435.,516.],scale=.264); F.parts['q_A'].update(at=(734.,516.),scale=.86/.264); F.parts['q_F']=dict(img='../../fool/motley/handR_v4.png',scale=.264,pivot=(435.,516.),parent='foreL',at=(F.parts['handL']['at'][0],F.parts['handL']['at'][1]+7),z=12.4,grp='fistL'); F.parts['eyes']['faces'].update(goldup='../fool13/eyes_goldup.png',downside='../fool13/eyes_downside.png',goldside='../fool13/eyes_goldside.png'); [S.tex('assets/cut/s13/fool13/'+n+'.png') for n in('eyes_goldup','eyes_downside','eyes_goldside')]
    # fool13v3: the shared Fool with his real forearms (build/arms3.py); only the open hand in profile is this scene's own
# ------------------------------------------------------------------ camera (smooth)
CAM2=(-292.,566.,1.3); LIGHT=(92.,268.) # the picture of the choice: he, her open hand and the light together (18.05-19.25)
def e2(u): return smooth(u**.85)
def heart(t): # the middle of heaven (rose, light, rays). It lies far behind her, so it slides against the near ring when the camera moves, and it leans down to him when the Compass pulls
    ez=smoother; return keys(t,[(17.0,0),(18.0,LIGHT[0],e2),(19.25,LIGHT[0]),(21.2,0,ez)]),keys(t,[(8.9,0),(10.9,-62,ez),(17.0,-62),(18.0,LIGHT[1],e2),(19.25,LIGHT[1]),(21.2,0,ez)])
def shine(t): return smooth(prog(t,17.15,18.05)) # its light on everything
CLOSE=(-176.,700.,2.42) # the refusal from near: his face, her face and the two hands, nothing else (13.9-14.75)
def near_by(t): return smoother(prog(t,12.95,13.95))*(1-smoother(prog(t,14.75,15.5)))
def camera(t):
    ez=smoother; x=keys(t,[(0,0),(.5,0),(2.125,10),(3.0,10),(4.5,0),(8.9,0),(10.9,-212),(17.0,-236),(18.0,CAM2[0],e2),(19.25,CAM2[0]),(21.2,0,ez)],ease=smooth); y=keys(t,[(0,0),(.5,0),(2.125,215),(3.0,205),(4.4,0),(8.9,0),(10.9,698),(17.0,674),(18.0,CAM2[1],e2),(19.25,CAM2[1]),(21.2,0,ez)],ease=smooth)
    c=near_by(t); lz=keys(t,[(0,math.log(1.0)),(.5,0),(2.125,math.log(1.62)),(3.0,math.log(1.62)),(4.5,math.log(.96)),(7.6,math.log(.475)),(8.9,math.log(.482)),(10.9,math.log(1.31)),(17.0,math.log(1.49)),(18.0,math.log(CAM2[2]),e2),(19.25,math.log(CAM2[2])),(21.25,0.,ez)],ease=smooth); return lerp(x,CLOSE[0],c),lerp(y,CLOSE[1],c),math.exp(lerp(lz,math.log(CLOSE[2]),c))
def skyclock(t): # the currents wake slowly
    return t-1.1*(1-math.exp(-t/1.1)) if t<60 else t
# ------------------------------------------------------------------ rings: neck radius, angel height, angle, haze
def ring_state(i,t,p):
    g=smoother(prog(t,19.0,21.2)) # the closing
    dim=smoother(prog(p,8.8,9.7))*(1-smoother(prog(p,19.0,20.5)))*(1-.22*shine(p)) # they step back into shadow before he crosses them
    if i==0:
        a=keys(p,[(0,-66),(8.9,-7.5,lambda u:u),(10.6,0,ease_out),(19.2,0)])+(0 if p<19.2 else 3.4*(p-19.2)**1.3/1.5); rn=lerp(808,782,g); return rn,480,a,0.
    if i==1:
        up=smoother(prog(p,3.6,8.2)); far=smoother(prog(p,9.2,11.0))*(1-smoother(prog(p,19.0,20.5))); r=lerp(lerp(150,500,up),212,far); r=lerp(r,474,g); return r,r*lerp(.46,.445,g),-6.6*p-3,lerp(.36,.10,up)+.52*dim
    up=smoother(prog(p,4.6,8.8)); far=smoother(prog(p,9.2,11.0))*(1-smoother(prog(p,19.0,20.5))); r=lerp(lerp(70,374,up),126,far); r=lerp(r,349,g); return r,r*lerp(.36,.292,g),7.2*p,lerp(.5,.17,up)+.52*dim
N=(12,24,36)
def draw_far_ring(S,i,t,p,warm):
    rn,h,a0,hz=ring_state(i,t,p); OX,OY=heart(t); t0=3.9+i*1.1 # each ring arrives folded, like a paper chain, from below, and opens round both sides until the last two hands meet at the top
    if p<=t0: return
    fly=ease_out(prog(p,t0,t0+.75)); op=ease_io(prog(p,t0+.3,t0+2.2),2); rn=rn+(1-fly)*(900-rn+h)
    hz=clamp(hz-.10*warm); dark=1-.62*hz # distance is depth of shadow, only a little blue: gold mixed with much blue turns mauve
    n=N[i]; hr=rn+h*.075; fxb=dict(flat=.22*hz,flatcol=(.02,.035,.17),tint=((.97 if i==1 else .90)+.18*warm,(.96 if i==1 else .85)+.02*warm,(.94 if i==1 else .78)-.18*warm),shadow=0); late=[]
    see=smooth(prog(p,17.6,18.4)); od=[j for m in range(n//2,-1,-1) for j in {m,(-m)%n}]
    for j in od:
        o=j if j<=n//2 else j-n; sp=op*(1-1/n)+1/n if op<1 else 1.; th=math.radians(a0+360*o/n*op+90); x,y=OX+rn*math.cos(th),OY+rn*math.sin(th); phi=math.degrees(th)-90; k=2*math.pi*j/n
        def hand(m): q=th+math.pi/n*m*max(op,.35); rr=hr+h*.022*math.sin(p*2.1+(j+(m-1)/2)*2*math.pi*(3 if i==1 else 6)/n); return OX+rr*math.cos(q),OY+rr*math.sin(q)
        gl=.5+.5*math.sin(2*math.pi*j/n*2-p*1.3+i); f=dict(fxb); f['bright']=(.80+.34*gl)*dark*(1+.32*math.sin(math.pi*prog(p,t0+2.1,t0+2.9)))
        late+=S.an.draw(x,y,h,phi,look=[1,3,5,2,8,4,10,7][j%8] if i==1 else [1,8,3,10,5,6,2,4,9][j%9],hl=hand(1),hr=hand(-1),head=(7*math.sin(p*1.1+k*2)+3*math.sin(p*1.6+k*4)),sway=2.2*math.sin(p*1.9+k*3)+(1-op)*7*math.sin(p*5+j),skirt=5*math.sin(p*1.9-.5+k*3)-(1-op)*op*60*(1 if o>0 else -1),wspread=-26 if i==2 else -16,fx=f,small=True,hs=(.8,.8),late=False)
    for a,M,k in late: S.an.part(a,M,**k)
PALM=((62,58),(232,40)) # on the picture hand_offer: the hollow of her fingers, her wrist
# arrival of the twelve: they come from the edges and take hands
ARR=[4.9,3.4,5.3,3.9,5.8,4.3,6.2,4.1,5.6,3.6,6.0,4.6]
def offer(p): # the little angel's free hand, in units of its own reach: (dx,dy) from its neck, stage units
    rest=(-150,150); wind=(-120,95); out=(-268,-52)
    up=(-276,-60); st=(-268,-54) # 12.5: a finger's width from his. After that her hand stays open, whatever he does, until the camera leaves her
    return keys(p,[(10.125,rest),(10.375,wind),(10.5,wind,'hold'),(11.0,out,back_out),(11.375,out),(11.75,up),(13.5,up),(13.625,up),(13.75,(-286,-62)),(13.875,(-286,-62)),(14.125,(-274,-52)),(14.375,(-272,-50)),(14.5,(-268,-40)),(14.625,(-252,2)),(14.75,(-240,30)),(14.875,(-234,42)),(15.375,(-232,44)),(15.625,(-256,-14)),(15.875,st),(16.875,st),(17.625,(-272,-66)),(19.25,(-272,-66)),(19.875,(-222,84)),(20.25,(-190,122))])
def near_ring(S,t,p,warm,front=False):
    rn,h,a0,_=ring_state(0,t,p); n=12; gap=smooth(prog(p,8.8,10.4))*(1-smooth(prog(p,19.9,20.8))) # they make room: a place opens beside the little one
    lit=shine(p)*(1-smooth(prog(p,19.4,20.2))); A=[]
    for j in range(n):
        off=j if j<=6 else j-12 # signed place, 0 = the little angel at six o'clock; the gap is between 0 and 1 (to its left on screen)
        sh=(33*(1-abs(off-1)/6.) if j>=1 and j<=6 else (-3.5*(1-abs(off)/6.)))*gap
        th=a0+360*j/n+90+sh; e=smooth(prog(p,ARR[j]-1.9,ARR[j])); A.append((th-46*(1-e),rn+(1-e)*860,e))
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
            ph=math.radians(phi); dr=smooth(prog(p,15.125,15.5)); lo=(h*lerp(.31,.25,dr),h*(lerp(.13,.0,dr)+.012*math.sin(p*2))); rx=x+lo[0]*math.cos(ph)-lo[1]*math.sin(ph); ry=y+lo[0]*math.sin(ph)+lo[1]*math.cos(ph); g=smooth(prog(gap,0,.6)); hr=(lerp(hr[0],rx,g),lerp(hr[1],ry,g))
        if j==0:
            o=offer(p); g=smooth(prog(p,8.9,10.2))*(1-smooth(prog(p,19.9,20.8))); hl=(lerp(hl[0],x+o[0],g),lerp(hl[1],y+o[1],g))
            if g>.4: hands[0]=pick(p,[(0,'hand_offer'),(14.5,'hand_offer_1'),(14.625,'hand_offer_2'),(14.75,'hand_offer_3'),(15.5,'hand_offer_2'),(15.625,'hand_offer_1'),(15.75,'hand_offer')]); hrot[0]=keys(p,[(10.125,-25),(10.5,-30),(11.0,10),(19.25,12),(19.875,-30)])*(-1)
            head=lerp(head,keys(p,[(9.6,-4),(10.125,-4),(10.375,7),(11.2,7),(11.75,9),(13.625,9),(13.875,7),(14.125,1),(14.375,-10),(14.625,-17),(14.875,-19),(15.375,-19),(15.625,-8),(15.875,1),(16.125,-13),(16.875,-13),(17.125,0),(17.25,6),(17.625,12),(18.0,20),(18.25,25),(18.5,27),(19.25,29),(19.875,-9),(20.3,-9),(20.8,0)]),g); sway=lerp(sway,keys(p,[(10.125,0),(10.375,3),(11.0,-7),(11.75,-9),(13.875,-5),(16.875,-5),(17.375,-5),(17.875,-11),(18.25,-12),(19.25,-11),(19.875,2)]),g)
        if j and gap>0: near_=max(0,1-(abs(off)-1)/3.); head+=near_*gap*(1 if off>0 else -1)*keys(p,[(10.9,0),(11.3,8),(12.75,11),(13.75,-3),(15.0,-3),(15.5,4),(15.875,4),(16.125,12),(16.875,12),(17.75,-10),(19.3,-12),(20.4,-10),(20.9,0)]) # the ones beside the gap watch it all
        gl=.5+.5*math.sin(k*2-p*1.1); f=dict(bright=.90+.16*gl,opacity=min(1,e*6),tint=(1+.08*warm,1-.03*warm,1-.16*warm),rim=.35)
        if lit>0: k_=lit*(1. if j==0 else .55 if j in(1,11) else 0.); f['tint']=(f['tint'][0]*(1+.20*k_),f['tint'][1]*(1+.07*k_),f['tint'][2]*(1-.10*k_)); f['rim']=.35+.5*k_
        if j==0: k_=smooth(prog(p,13.75,14.25))*(1-smooth(prog(p,14.875,15.5))); f['tint']=(f['tint'][0]*(1+.10*k_),f['tint'][1]*(1+.03*k_),f['tint'][2]*(1-.10*k_))
        late+=S.an.draw(x,y,hh,phi,look=j,hl=hl,hr=hr,head=head,sway=sway,skirt=4.5*math.sin(p*1.7-.6+k*3)+(1-e)*24*(1 if j%2 else -1),wing=5*math.sin(p*(2.2 if e>=1 else 6)+k*4),wspread=-4,fx=f,hands=hands,hrot=hrot,late=False,headk=1.16 if j==0 else 1.,wk=1.25 if j==0 else 1.,one=True,shut=j==0 and pick(p,[(0,False),(6.5,True),(6.625,False),(10.375,True),(10.5,False),(11.25,True),(11.375,False),(14.5,True),(15.375,False),(17.0,True),(17.125,False),(19.75,True),(20.5,False)]))
        info[j]=dict(x=x,y=y,hl=hl)
    S.tip=None
    for a,M,k in late:
        S.an.part(a,M,**k)
        if a=='hand_offer' or a.startswith('hand_offer_'): a='hand_offer'; pv=S.an.P[a]["piv"]; S.tip=ap(M,5-pv[0],16-pv[1]); S.palm=[ap(M,u-pv[0],v-pv[1]) for u,v in PALM] # where her fingers end; where the two points of the Compass are set
    G=[] # a small gold light where two hands meet
    for j in info:
        o=(j+1)%n; tl=max(ARR[j],ARR[o])-.12; a=math.exp(-(t-tl)*3.2)*smooth(prog(t,tl,tl+.08)) if t>tl else 0
        if j==0 and t>20.0: a=math.exp(-(t-20.75)*3.2) if t>20.75 else 0
        if a>.01: G.append((*info[j]['hl'],a))
    if G: g=np.array(G); a=g[:,2]; S.points(g[:,:2],150+90*(1-a),np.stack([1.0*a,.62*a,.22*a,.7*a],1),blend='add'); S.points(g[:,:2],46,np.stack([2.2*a,1.7*a,.9*a,a],1),blend='add')
    return info
# ------------------------------------------------------------------ the Fool
FH=560.
CX,CY,ROT0,SH=-446.,736.,4.,520. # the middle of his circle, his tilt and height in it
T0=15. # here he begins to draw; one second later the circle is closed
sink=lambda u:ease_in(u,2.4)
def deg(v): return math.degrees(math.atan2(v[1],v[0]))
def rig(F,q,mirror=True):
    """Pose the Fool by where things point in his own body (0 right, 90 down, 180 left, 270 up): AL FL HL = left arm, forearm, open hand; AR FR = right arm, forearm with the fist; G = Compass, HT = tassels, both as seen on screen (0 hangs down)."""
    a=F.rig['aim']; o={k:q[k] for k in('legL','shinL','legR','shinR','torso','crest') if k in q}; tr=q['torso']; al=q['AL']-tr-deg(a['armL']); fl=q['FL']-tr-al-90; ar=q['AR']-tr-deg(a['armR']); fr=q['FR']-tr-ar-90
    o.update(armL=(al,q['SX'],0),foreL=fl,handL=q['HL']-tr-al-fl-deg(a['handL']),armR=ar,foreR=fr,handR=90+q.get('HR',0)); w=q['rot']+tr; o['q_A']=q['G']-q['cl']*.5-w-ar-fr-o['handR']; o['q_B']=q['cl']; o['q_J']=q['cl']*.5; o['q_F']=90; o['crown']=(-q['cr'],q['kx'],q['ky']); o['tasA']=q['HT']-w-al-fl; o['tasB']=q['HT']-w-ar-fr; o['tasC']=o['tasD']=(q['HT']-q['rot'])*.85
    hd=q['head']; o['head']=(hd,0,0,-1,1) if mirror else hd; hang=(q['HT']-w-hd)*.8; o['tasL']=o['tasR']=-hang if mirror else hang; o['tasL']+=q['TE']; o['earL']=q['TE']*.5; return o
def limb(sx,sy,tx,ty,l1,l2,sg): # two bones from a shoulder to a point: angles of upper arm and forearm; sg = side of the elbow
    dx,dy=tx-sx,ty-sy; d=min(max(math.hypot(dx,dy),abs(l1-l2)+20),l1+l2-1); th=math.atan2(dy,dx); e=math.acos(max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d)))); a1=th+sg*e; ex,ey=l1*math.cos(a1),l1*math.sin(a1); return math.degrees(a1),math.degrees(math.atan2(d*math.sin(th)-ey,d*math.cos(th)-ex))
def near(a,b): return a+360*round((b-a)/360)
def both(F,q,w): # both fists on the Compass, which is held at (GX,GY) from his right shoulder, in his own pixels
    if w<=0: return q
    a=F.rig['aim']; R_,L_=F.parts['armR']['at'],F.parts['armL']['at']; tr=q['torso']; g=math.radians(q['G']-q['rot']-tr); X,Y=R_[0]+q['GX'],R_[1]+q['GY']; q=dict(q); ln=lambda k:math.hypot(*a[k])
    a1,a2=limb(R_[0],R_[1],X,Y,ln('armR'),ln('foreR')+62,1); b1,b2=limb(L_[0]+q['SX'],L_[1],X+125*math.sin(g),Y-125*math.cos(g),ln('armL'),ln('foreL')+62,1 if q['GY']>-100 else -1)
    for k,v in(('AR',a1),('FR',a2),('AL',b1),('FL',b2)): q[k]=lerp(q[k],near(v+tr,q[k]),w)
    return q
def measure(F,q,kw,A,B,w): # the right arm sets the two points of the Compass on A and B; how far its legs open is the measure
    if w<=0: return q
    k=.86*kw['height']/F.h; dx,dy=B[0]-A[0],B[1]-A[1]; L=math.hypot(dx,dy)/k; ax,ay,bx,by=TA[0]-JO[0],TA[1]-JO[1],TB[0]-JO[0],TB[1]-JO[1]; la,lb=math.hypot(ax,ay),math.hypot(bx,by); f0=math.atan2(ay,ax)-math.atan2(by,bx); f=math.acos(max(-1,min(1,(la*la+lb*lb-L*L)/(2*la*lb)))); cl=f0-f # legs closed by this angle
    b2=(bx*math.cos(cl)-by*math.sin(cl),bx*math.sin(cl)+by*math.cos(cl)); r=math.atan2(dy,dx)-math.atan2(b2[1]-ay,b2[0]-ax); lx,ly=(TA[0]-GRIP[0])*k,(TA[1]-GRIP[1])*k; px,py=A[0]-(lx*math.cos(r)-ly*math.sin(r)),A[1]-(lx*math.sin(r)+ly*math.cos(r)); cl=math.degrees(cl); g=math.degrees(r)+cl*.5
    M=F.solve(pose=rig(F,q),**kw)['torso']; a=F.rig['aim']; v=np.linalg.inv(M)@np.array([px,py,1.]); sh=F.parts['armR']['at']; dx,dy=v[0]-sh[0],v[1]-sh[1]; l1,l2=math.hypot(*a['armR']),math.hypot(*a['foreR'])+62.; d=min(max(math.hypot(dx,dy),abs(l1-l2)+20),l1+l2-1); th=math.atan2(dy,dx); e=math.acos(max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d)))); a1=th+e; ex,ey=l1*math.cos(a1),l1*math.sin(a1); a2=math.atan2(d*math.sin(th)-ey,d*math.cos(th)-ex); tr=q['torso']; q=dict(q); g+=360*round((q['G']-g)/360)
    q['AR']=lerp(q['AR'],math.degrees(a1)+tr,w); q['FR']=lerp(q['FR'],math.degrees(a2)+tr,w); q['G']=lerp(q['G'],g,w); q['cl']=lerp(q['cl'],cl,w); q['far']=math.hypot(dx,dy)/(l1+l2); return q
def reach(F,q,kw,tip,w,sg=1): # bend the left arm so that the fingertips are at `tip` (stage units)
    if w<=0: return q
    M=F.solve(pose=rig(F,q),**kw)['torso']; s=kw['height']/F.h; a=F.rig['aim']; g=math.radians(q['HL']+kw['rot']); lh=math.hypot(*a['handL'])*s; v=np.linalg.inv(M)@np.array([tip[0]-lh*math.cos(g),tip[1]-lh*math.sin(g),1.]); sh=F.parts['armL']['at']; dx,dy=v[0]-sh[0],v[1]-sh[1]; l1,l2=math.hypot(*a['armL']),math.hypot(*a['foreL']); d=min(max(math.hypot(dx,dy),abs(l1-l2)+20),l1+l2-1); A=math.atan2(dy,dx); e=sg*math.acos(max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d)))); a1=A+e; ex,ey=l1*math.cos(a1),l1*math.sin(a1); a2=math.atan2(d*math.sin(A)-ey,d*math.cos(A)-ex); tr=q['torso']; q=dict(q); q['AL']=lerp(q['AL'],near(math.degrees(a1)+tr,q['AL']),w); q['FL']=lerp(q['FL'],near(math.degrees(a2)+tr,q['FL']),w); return q
# what he does: (time, pose). Between two poses he moves in steps of 1/8 s. A pose lists only what changes.
P0=dict(torso=0,head=-6,AL=215,FL=236,HL=230,AR=-28,FR=-52,G=10,HT=0,legL=24,shinL=20,legR=-18,shinR=16,crest=10,cl=0.,two=0.,GX=240.,GY=230.,cr=10.,SX=0.,kx=0.,ky=0.,TE=0.) # TE: the ear in front of his face flies up, so that nothing hangs before his eyes
SPIN=dict(cl=0.,two=0.,AL=158,FL=12,HL=-2,AR=-2,FR=2,torso=2,head=2,legL=42,shinL=-54,legR=-34,shinR=62,G=341,HT=0,crest=0) # he turns about his own middle like the leg of a compass, and the point draws the line
ACT=[(0.5,dict(AL=232,FL=262,HL=258,AR=-48,FR=-84,legL=10,shinL=8,legR=-14,shinR=10,HT=14)),(1.75,dict(AL=214,FL=236,HL=226,AR=-24,FR=-44,legL=26,shinL=16,legR=-12,shinR=34,HT=-6)),(2.5,dict(AL=226,FL=256,HL=250,AR=-40,FR=-70,legL=14,shinL=30,legR=-30,shinR=12,HT=4)),
 (3.0,dict(AL=170,FL=128,HL=120,AR=30,FR=74,legL=52,shinL=-74,legR=-44,shinR=70,torso=8,head=8,HT=-8,G=30)),(3.5,dict(AL=236,FL=262,HL=262,AR=-62,FR=-88,legL=8,shinL=4,legR=-58,shinR=18,torso=-10,head=-12,HT=38,G=-20)),(4.0,dict(AL=250,FL=286,HL=290,AR=24,FR=52,legL=50,shinL=-46,legR=-40,shinR=30,torso=2,head=-4,HT=34,G=-10)),(4.375,dict(AL=246,FL=276,HL=280,AR=30,FR=44,legL=52,shinL=-60,legR=-28,shinR=44,torso=5,head=4,HT=24,G=4)),
 (5.0,dict(AL=222,FL=252,HL=256,AR=-30,FR=-58,legL=34,shinL=-18,legR=-26,shinR=20,torso=-7,head=10,HT=-22,G=34)),(6.0,dict(AL=226,FL=256,HL=262,AR=-26,FR=-52,legL=32,shinL=-16,legR=-24,shinR=22,torso=-7,head=8,HT=0,G=30)),
 (6.75,dict(AL=146,FL=104,HL=96,AR=-58,FR=-86,legL=6,shinL=-4,legR=-50,shinR=84,torso=8,head=-10,HT=14,G=14)),(7.375,dict(AL=150,FL=110,HL=100,AR=-60,FR=-84,legL=6,shinL=-2,legR=-48,shinR=82,torso=7,head=-8,HT=0,G=8)),
 (7.5,dict(AL=142,FL=100,HL=90,AR=-20,FR=-34)),(7.625,dict(AL=138,FL=98,HL=88,AR=26,FR=30)),(7.75,dict(AL=140,FL=104,HL=96,AR=42,FR=64)),(8.0,dict(AL=238,FL=292,HL=300,AR=38,FR=60,legL=54,shinL=-78,legR=-8,shinR=6,torso=-9,head=8,HT=-14,G=-10)),(8.625,dict(AL=236,FL=288,HL=296,AR=36,FR=62,legL=52,shinL=-76,legR=-8,shinR=6,torso=-8,head=6,HT=0,G=-6)),
 (9.0,dict(AL=160,FL=100,HL=90,AR=40,FR=98,legL=58,shinL=-84,legR=-46,shinR=80,torso=10,head=12,HT=-10,G=10)),(9.375,dict(AL=248,FL=268,HL=268,AR=-66,FR=-84,legL=10,shinL=6,legR=-10,shinR=14,torso=-4,head=8,HT=120,G=20)),(10.25,dict(AL=238,FL=262,HL=262,AR=-52,FR=-74,legL=18,shinL=8,legR=-16,shinR=26,torso=-3,head=10,HT=150,G=14)),
 (10.5,dict(TE=44,AL=234,FL=256,HL=258,AR=28,FR=62,HT=120,G=0)),(10.75,dict(AL=140,FL=118,HL=110,AR=34,FR=56,legL=17,shinL=26,legR=-10,shinR=20,torso=0,head=-4,HT=0,G=-4)),(10.875,dict(head=9,TE=0)),(11.125,dict()),
 (11.25,dict(AL=150,FL=120,HL=110,AR=44,FR=72,torso=-8,head=6,legL=10,shinL=34,legR=-16,shinR=36,G=20)),(11.375,dict(AL=116,FL=78,HL=62,AR=8,FR=-2,G=335,torso=-2,HT=10)),(11.5,dict(AL=74,FL=42,HL=24,AR=-40,FR=-68,torso=2,head=3,G=248,HT=16)),(11.75,dict(AL=40,FL=26,HL=12,AR=-52,FR=-72,torso=10,head=7,legL=24,shinL=16,legR=-8,shinR=24,G=207,HT=-6)),(12.125,dict(HT=0)),(12.375,dict()), # 1. his empty hand goes out to hers
 (12.5,dict(TE=48,head=-26,AR=-40,FR=-62,G=180,torso=5)),(12.625,dict(TE=34,head=-34,AR=-36,FR=-56,G=190,torso=4,HT=12)),(12.875,dict(HT=0)),(13.125,dict()), # 2. the Compass shines: he turns his face up to it
 (13.25,dict(TE=0,head=12,torso=9,AR=-52,FR=-72,G=203,HT=0)),(13.5,dict()), # and back at her hand
 (13.625,dict(AL=62,FL=24,HL=8,AR=-40,FR=-84,torso=5,head=12,G=212,HT=4,cl=6)),(13.75,dict(AL=92,FL=12,HL=-4,AR=-14,FR=-100,torso=2,head=12,G=262,HT=14,cl=22)),(13.875,dict(AL=112,FL=-8,HL=-22,AR=10,FR=-70,torso=-1,head=10,G=310,HT=8,cl=30)),(14.0,dict(AL=122,FL=-24,HL=-40,AR=22,FR=-50,torso=-3,head=11,G=370,HT=0,legL=26,shinL=2,legR=-16,shinR=34)),(14.375,dict(torso=-5,head=9)),(14.75,dict(torso=-6,head=7)), # 3. his hand goes to his own breast; he stands the Compass at his own belt, before his eyes: its legs open in three clicks and he sees nothing else
 (14.875,dict(AL=136,FL=-8,HL=-14,AR=8,FR=-22,G=355,cl=6,torso=-2,head=2)),(15.0,SPIN),(16.25,SPIN),(16.375,dict(head=15)),(16.625,dict()),(16.75,dict(head=10,torso=-3,G=278,legL=36,shinL=-38,legR=-30,shinR=56,HT=8)), # 4. he draws the circle; it closes; he sees her hand outside it
 (16.875,dict(two=1.,torso=-5,head=17,G=218,GX=262.,GY=205.,legL=30,shinL=-20,legR=-26,shinR=48,HT=-10)),(17.0,dict(HT=0)), # 5. both fists on the Compass
 (17.125,dict(GX=290.,GY=-260.,SX=120.,G=192,torso=2,head=-6,legL=26,shinL=-10,legR=-10,shinR=40,HT=-20)),(17.25,dict(GX=300.,GY=-560.,SX=270.,G=190,torso=4,head=2,legL=36,shinL=-62,legR=-14,shinR=58,HT=34)),(17.375,dict(legL=44,shinL=-80,legR=-22,shinR=70,HT=20)),(17.5,dict(G=196,torso=0,head=18,legL=58,shinL=-96,legR=-10,shinR=52,HT=26)),(17.625,dict(legL=36,shinL=-66,legR=-34,shinR=96)), # it pulls, he hangs from it and looks back
 (17.75,dict(G=212,head=22,legL=58,shinL=-98,legR=-12,shinR=56)),(17.875,dict(legL=40,shinL=-72,legR=-30,shinR=90,head=22)),(18.0,dict(G=222,legL=54,shinL=-90,legR=-16,shinR=64,HT=30)),(18.125,dict(head=2)),(18.25,dict(head=-20,G=226,legL=40,shinL=-66,legR=-28,shinR=80,HT=20)),(18.625,dict(legL=48,shinL=-76,legR=-18,shinR=62,HT=30)),(19.0,dict(legL=36,shinL=-56,legR=-26,shinR=70,HT=22)),(19.4,dict(G=226,head=-12,legL=30,shinL=-30,legR=-18,shinR=44,torso=-3)),(20.2,dict(head=2,legL=22,shinL=14,legR=-14,shinR=24)),(21.3,dict(legL=30,legR=-22))]
ACT=[(_t,{**_d,'G':_d['G']-360} if _t>11.3 and 'G' in _d else _d) for _t,_d in ACT] # from here on it is counted the other way round: up over the right side
KEY=[]; _q=dict(P0,HR=0)
for _t,_d in ACT: _q={**_q,**_d}; KEY.append((_t,_q))
def crown(p): # upside down his crown falls off his head (that is: up is down); he snatches it and claps it on again, crooked. (tilt, sideways, away from the cap)
    return [keys(p,k) for k in([(0,8),(1.625,8),(1.75,-4),(1.875,-16),(2.0,-26),(2.5,-40),(2.625,-34),(2.75,30),(4.375,30),(4.625,12),(6.5,12),(7.0,0)],[(1.625,0),(1.875,-40),(2.0,-80),(2.5,-150),(2.625,-120),(2.75,60),(4.375,60),(4.625,0)],[(1.625,0),(1.75,-160),(1.875,-560),(2.0,-960),(2.125,-1150),(2.5,-1290),(2.625,-1050),(2.75,-30),(4.375,-30),(4.625,0)])]
def spin(p): return keys(p,[(T0,0.),(T0+1/12,.015),(T0+2/12,.06),(T0+3/12,.14),(T0+4/12,.25),(T0+5/12,.37),(T0+6/12,.49),(T0+7/12,.61),(T0+8/12,.725),(T0+9/12,.825),(T0+10/12,.905),(T0+11/12,.965),(T0+1,1.)],ease=lambda u:u)
def place(p,t=None):
    """middle of his body, tilt, height, how far he has turned while drawing, middle of his circle"""
    cx=keys(p,[(0.5,190),(1.75,70),(2.5,16),(3.0,4),(4.6,-14),(6.4,10),(7.4,-10),(8.6,0),(9.0,10),(10.5,-500),(10.75,-486),(11.125,-490),(11.25,-508),(11.75,-314),(12.375,-306),(13.125,-304),(13.25,-296),(13.375,-292),(13.5,-292),(13.625,-306),(13.75,-322),(13.875,-334),(14.0,-345),(14.375,-356),(14.75,-366),(14.875,-398),(15.0,CX),(17.0,CX),(17.125,CX+6),(17.25,CX+12),(17.5,-430),(17.75,-380),(18.0,-312),(18.25,-236),(18.5,-176),(19.25,-62,ease_out)],ease=lambda u:u)
    cy=keys(p,[(0.5,960),(1.625,190,ease_out),(2.25,96),(3.0,128),(3.5,76),(4.4,24),(5.5,0),(8.6,-6),(9.0,-34),(10.5,800),(10.75,772),(11.125,782),(11.25,790),(11.75,798),(12.375,802),(12.625,786),(13.125,786),(13.25,804),(13.375,810),(13.5,810),(13.625,804),(13.875,790),(14.375,778),(14.75,772),(14.875,752),(15.0,CY)]); cy=keys(p,[(17.0,CY),(17.125,CY-22),(17.25,CY-54),(17.5,612),(17.75,552),(18.0,512),(18.25,488),(18.5,472),(19.25,446,ease_out)],ease=lambda u:u) if p>17 else cy; cy+=7*math.sin(p*1.5)*(1 if p<12 else 0)
    if p>19.25: OX,OY=heart(p if t is None else t); k=smooth(prog(p,19.25,20.6)); cx,cy=OX+lerp(-62-LIGHT[0],0,k),OY+lerp(446-LIGHT[1],0,k) # into the light
    rot=keys(p,[(0.5,204),(1.75,170),(2.5,184),(3.0,192),(3.5,104,ease_out),(4.25,14),(4.75,-17),(5.5,6),(6.0,8),(6.75,-9),(7.375,-7),(8.0,9),(8.625,7),(9.0,-6),(9.5,30),(10.4,26),(10.75,7),(11.125,7),(11.25,-3),(11.75,17),(12.375,18),(12.5,9),(13.125,8),(13.25,17),(13.5,17),(13.625,15),(13.75,11),(13.875,7),(14.0,4),(14.375,0),(14.75,-2),(14.875,1),(15.0,ROT0),(17.0,ROT0),(17.125,8),(17.25,20),(17.5,2),(17.75,22),(18.0,34),(18.25,26),(18.5,33),(18.875,28),(19.25,34),(21.4,64)])
    h=keys(p,[(0,FH),(8.8,FH),(9.75,FH*1.13),(10.75,FH),(14.75,FH),(15.0,SH),(17.0,SH),(17.25,508),(17.5,455),(17.75,425),(18.0,392),(18.5,324),(19.25,270),(20.6,186),(20.9,140),(21.4,26)])
    turn=360*spin(p) if p<T0+1 else 0.; rot-=turn; r=math.radians(rot); of=keys(p,[(16.875,0),(17.0,6),(17.125,34),(17.25,62),(18.6,62),(19.4,24),(20.2,0)])*h/SH; return cx-math.sin(r)*of,cy+math.cos(r)*of,rot,h,turn,(cx,cy)
def tug(t): return ease_out(prog(t,12.4,12.7))*(1-smooth(prog(t,13.2,13.8))) # the light above pulls at the Compass, for the first time
def fool(S,t,p):
    if T0<=p<T0+1.01: p=min(step(t,12),T0+1)
    if p<.45 or p>21.4: return
    cx,cy,rot,h,turn,_=place(p,t)
    q=keys(p,KEY); q=dict(q); q['G']-=turn; q['cr'],q['kx'],q['ky']=crown(p); w=p*2*math.pi; free=1-smooth(prog(p,11.0,11.4))+smooth(prog(p,17.2,18.0)); lv=.45+.55*free; quiet=0. if 14.76<p<16.8 else .25 if 11.7<p<17.1 else 1.
    for k,am,sp,ph in(('AL',5,.33,0),('FL',6,.33,-.8),('AR',4,.29,1),('FR',4,.29,.2),('legL',5,.36,0),('shinL',6,.36,-.9),('legR',5,.36,.6),('shinR',6,.36,2),('HT',9,.62,0),('head',2,.21,0),('crest',7,.7,0)): q[k]=q[k]+am*lv*quiet*math.sin(w*sp+ph)
    face=pick(p,[(0,'wonder'),(1.875,'shock'),(2.5,'concentrate'),(2.75,'happy'),(3.375,'shock'),(4.5,'wonder'),(6.0,'delight'),(7.5,'happy'),(8.0,'delight'),(9.4,'wonder'),(10.5,'curious'),(10.875,'wonder'),(11.25,'delight'),(12.5,'wonder'),(13.25,'worry'),(13.875,'wonder'),(14.875,'power'),(16.0,'smug'),(16.375,'worry'),(17.125,'shock'),(17.25,'sad'),(18.125,'wonder'),(19.75,'blank')])
    swap=pick(p,[(0,{}),(1.875,{'eyes':'up'}),(2.75,{}),(11.75,{'eyes':'left','mouth':'smile'}),(12.5,{'eyes':'goldup','brows':'up','mouth':'o'}),(13.25,{'eyes':'left','brows':'sad','mouth':'flat'}),(13.625,{'eyes':'downside','brows':'sad','mouth':'flat'}),(13.875,{'eyes':'goldside','brows':'up','mouth':'o'}),(14.375,{'eyes':'goldside','brows':'up','mouth':'smile'}),(14.875,{}),(16.375,{'eyes':'downside','brows':'up','mouth':'o'}),(16.875,{'eyes':'downside','brows':'sad','mouth':'flat'}),(17.125,{}),(17.25,{'eyes':'downside','brows':'sad','mouth':'frown'}),(18.125,{'eyes':'goldup','brows':'up','mouth':'o'}),(19.75,{})])
    if face in('delight','happy','curious') and (p*8)%31<1: swap={**swap,'eyes':'closed'}
    r=math.radians(rot); foot=(cx-math.sin(r)*h*.5,cy+math.cos(r)*h*.5); q['rot']=rot; kw=dict(x=foot[0],y=foot[1],height=h,rot=rot,seed=13,jitter=.6,t=t); w_=(1 if S.tip else 0)*keys(p,[(11.25,0),(11.75,1),(13.5,1),(13.625,.72),(13.75,.25),(13.875,0)]); hx,hy=S.tip or (0,0); gap=keys(p,[(11.25,60),(11.75,18),(12.0,12),(12.25,7),(12.375,4),(12.5,10),(12.75,19),(13.125,19),(13.25,7),(13.375,-3),(13.5,-3),(13.625,14),(13.75,40)]); q=reach(S.fool,q,kw,(hx-gap,hy+1),w_)
    F=S.fool; two=q['two']
    if 13.7<p<14.95: # he stands the Compass at his own belt, upright before his eyes; it does not touch her
        a_=math.radians(rot+keys(p,[(13.875,24),(14.0,25),(14.25,22),(14.75,15),(14.875,28)])); L=pick(p,[(0,20),(14.0,30),(14.25,56),(14.375,86)]); m_=keys(p,[(13.75,0),(13.875,.7),(14.0,1),(14.75,1),(14.875,.45)]); up=keys(p,[(14.75,44),(14.875,20)]); ax,ay=cx+up*.1,cy-up; q=measure(F,q,kw,(ax,ay),(ax+L*math.cos(a_),ay+L*math.sin(a_)),m_)
    pl=keys(p,[(14.875,0),(15.0,1),(16.625,1),(16.75,.5),(16.875,0)]) # one point stands at his own belt, the other draws the line: he is the middle
    if pl>0: c=ring_of_one(S); a_=c['a0']-math.radians(turn); q=measure(F,q,kw,(cx,cy),(cx+c['r']*math.cos(a_),cy+c['r']*math.sin(a_)),pl)
    q=both(F,q,two); hc=keys(p,[(2.25,0),(2.375,.5),(2.5,1),(4.25,1),(4.5,0)]) # falling, he holds the crown on his cap
    if two>.9 and q['GY']<-250: F=S.foolP
    if hc>0: F=S.foolC if hc>.4 else F; on=smooth(prog(p,2.5,2.75)); q['HL']=lerp(q['HL'],lerp(302,356,on)+q['torso'],hc); M=F.solve(pose=rig(F,q),**kw); q=reach(F,q,kw,F.point(M,'crown',lerp(285,165,on),lerp(250,0,on)),hc,-1) # first he grips its side, then he presses it down from above
    gl=max(math.sin(math.pi*prog(p,12.375,13.625)),(.45+.12*math.sin(p*9))*smooth(prog(p,13.625,14.125)),smooth(prog(p,14.75,15.0))*(1-smooth(prog(p,18.9,19.6)))*(.85+.15*math.sin(p*9))); wm=max(smooth(prog(t,17.0,17.9)),.8*tug(t))
    sil=smooth(prog(p,19.25,20.0)); deep=max(smooth(prog(p,9.0,9.5))*(1-smooth(prog(p,10.5,11.0))),0); fx=dict(shadow=.34+.22*deep,shadow_off=(6+16*deep,10+26*deep),shadow_blur=12+16*deep,shadow_col=(.01,.015,.07),rim=.4+.45*shine(p)*(1-sil),flat=.80*sil,flatcol=(.10,.025,.03),tint=(1+.20*wm,1+.03*wm,1-.20*wm))
    near_=smooth(prog(p,13.625,14.125))*(1-smooth(prog(p,14.875,15.375)))
    if near_>0: X,Y=F.point(F.solve(pose=rig(F,q),**kw),'q_B',78*DK,-52*DK); S.points([(X,Y)]*2,[230,84],np.array([[.30,.20,.07,.4],[.62,.46,.20,.6]])*near_*(1+.08*math.sin(p*9)),blend='add'); fx['tint']=(fx['tint'][0]*(1+.10*near_),fx['tint'][1]*(1+.02*near_),fx['tint'][2]*(1-.12*near_))
    pose=rig(F,q); kw.pop('x'); kw.pop('y'); kw.pop('height'); return F.draw(foot[0],foot[1],h,pose=pose,face=face,swap=swap,show=('divider','crown')+(('fistL',) if two>.7 else ()),hide=('handL',) if two>.7 else (),parts_fx={k:dict(glint=.8*gl,emit=.42*gl) for k in('q_A','q_B','q_J')},**kw,**fx)
CIRC='''uniform vec2 ce; uniform float rad,am,a0,sw,wd,dk; vec4 image(vec2 p){ vec2 q=p-ce; float r=length(q); float an=atan(-q.y,q.x); float a=fract((a0-an)/6.28318); float on=1.-smoothstep(sw-.0015,sw+.0015,a); if(sw>=1.) on=1.; if(sw<=0.) on=0.;
 float tx=.55*fbm(vec2(an*13.+7.,r*260.))+.45*fbm(vec2(an*71.,r*700.)); float w=wd*(.52+1.0*fbm(vec2(an*21.,3.))); float d=abs(r-rad+wd*.35*(fbm(vec2(an*5.,8.))-.5)); float l=1.-smoothstep(w-.0009,w+.0009,d); float sh=(1.-smoothstep(w,w+.012,abs(r-rad-.004)))*.35; float gl=exp(-d*80.)*.13;
 vec3 c=mix(vec3(.60,.33,.08),vec3(1.30,.95,.42),smoothstep(.34,.60,tx)); c=mix(c,vec3(.16,.05,.03),dk); gl*=1.-dk; sh*=1.-dk; vec3 o=mix(mix(vec3(.01,.015,.07),vec3(1.,.62,.20),gl/(gl+sh+.001)),c,l); return vec4(o,max(l,max(sh,gl))*on*am); }'''
_C={}
def ring_of_one(S): # start angle and radius of the line = where the point of the Compass really is when he begins to turn
    if not _C: q=dict(KEY_AT(T0),rot=ROT0); r=math.radians(ROT0); M=S.fool.solve(CX-math.sin(r)*SH*.5,CY+math.cos(r)*SH*.5,SH,pose=rig(S.fool,q),rot=ROT0,jitter=0); x,y=S.fool.point(M,'q_B',950*DK,2456*DK); _C.update(a0=math.atan2(y-CY,x-CX),r=math.hypot(x-CX,y-CY))
    return _C
def KEY_AT(t): return keys(t,KEY)
def circle(S,t,p,cam): # his own perfect circle: it shuts him in and her hand out, and it goes with him
    if T0<=p<T0+1.01: p=min(step(t,12),T0+1)
    am=1-smooth(prog(p,20.9,21.25))
    if p<T0 or am<=0: return
    c=ring_of_one(S); x,y,z=cam; _,_,_,h,_,(cx,cy)=place(p,t); S.shader(CIRC,dict(ce=((cx-x)*z/540,-(cy-y)*z/540),rad=wide(S,p,sunrad(t))*z/540,am=am,a0=c['a0'],sw=spin(p) if p<T0+1 else 1.,wd=lerp(2.3,3.2,smooth(prog(p,20.6,21.0)))/540,dk=.85*smooth(prog(p,19.4,20.0))))
def wide(S,p,R): # radius of his circle; from 20.65 it lets him go and opens until it is the edge of the sun
    return lerp(ring_of_one(S)['r']*place(p)[3]/SH if p<20.65 else ring_of_one(S)['r']*184/SH,1.02*R,ease_io(prog(p,20.625,21.125),1.6))
# ------------------------------------------------------------------ the light in the opening
SUN='''uniform float rad,am,zoom,r0,fl,o0,o1,o2,o3,o4; uniform vec2 ce; vec4 image(vec2 p){ vec2 q=(p-ce)/zoom; float r=length(q); float R0=rad/540.; if(rad<=.5) return vec4(0); float e=fwidth(r); float d=1.-smoothstep(R0-e,R0+e,r); float u=r/R0; float an=atan(q.y,q.x); float br=fbm(vec2(an*9.,r*7.-T*.10))*.6+fbm(vec2(an*31.,r*16.-T*.16))*.4; vec3 c=mix(vec3(1.30,.98,.46),vec3(1.12,.58,.14),smoothstep(.10,.80,u+(br-.5)*.55)); c=mix(c,vec3(.92,.30,.05),smoothstep(.70,1.02,u+(br-.5)*.30)); c*=.86+.32*br; float k=an/6.28318*150.; float id=floor(k); float fr=abs(fract(k)-.5+.25*(hash11(id+3.)-.5)); float a0=.10+.30*hash11(id+.5),a1=.55+.45*hash11(id+7.); float ln=smoothstep(.13/u*.5,.03/u*.5,fr)*smoothstep(a0,a0+.05,u)*(1.-smoothstep(a1,a1+.12,u)); c*=1.-.30*ln;
 // in the last second the light settles into flat printed bands, paper discs that open from the middle one on top of the other: the sun of the next scene (s14), same place, same size
 float ew=fwidth(u),bl=0.,cov=0.,dk=0.; vec3 B=vec3(0); vec3 BC[5]=vec3[5](vec3(1.06,.39,.08),vec3(1.13,.61,.13),vec3(1.20,.84,.22),vec3(1.23,.96,.33),vec3(1.25,1.05,.52)); float BR[5]=float[5](1.02,.885,.752,.622,.485);
 float OO[5]=float[5](o0,o1,o2,o3,o4); for(int i=0;i<5;i++){ float o=OO[i]; if(o<=0.) break; float q1=1.-o; float rr=i==0?r0:BR[i]*(1.-q1*q1*q1); float m=1.-smoothstep(-ew,ew,u-rr); dk=mix(dk,0.,m)+(1.-m)*.45*smoothstep(.07,0.,u-rr)*(1.-o); B=mix(B,BC[i],m); if(i==0) cov=m; else bl=max(bl*(1.-m),smoothstep(.006,.002,abs(u-rr))); }
 B*=(.92+.16*br)*(1.-.22*bl)*(1.-.17*ln); B+=vec3(.07,.05,.01)*exp(-u*u*7.); c=mix(c,B,.90*cov*fl); c*=1.-dk*.6*(o1>0.?1.:fl);
 c*=1.-.35*smoothstep(.985,1.,u); float g=exp(-max(r-R0,0.)*5.5)*.55*am; vec3 G=vec3(1.0,.42,.10)*g; return vec4(mix(G,c,d),max(d,0.)); }'''
def sunrad(t): return 92*smooth(prog(t,16.9,17.7))+208*smoother(prog(t,18.9,21.5))**1.1
def sun(S,t,cam,glow=False):
    rad=sunrad(t)
    if rad<1: return 0
    x,y,z=cam; ox,oy=heart(t); p=step(t); o=[clamp((step(t,12)-a)/.26,0,1) for a in(20.88,21.11,21.34,21.57)] # the first disc is his own circle; it opens and turns the glow flat over four poses, then the other four follow
    S.shader(SUN,dict(rad=rad,r0=wide(S,p,rad)/rad,fl=pick(p,[(0,0.),(20.625,.25),(20.75,.5),(20.875,.75),(21.0,1.)]),o0=1. if p>=20.625 else 0.,o1=o[0],o2=o[1],o3=o[2],o4=o[3],am=max(.75*shine(t),smooth(prog(t,18.4,21))),zoom=z,ce=((ox-x)*z/540,(y-oy)*z/540))); return rad
CALL='''uniform vec2 ce; uniform float am,fa,few,zoom; vec4 image(vec2 p){ vec2 q=p-ce; float lq=length(q); float r=lq/zoom*1.48; float an=atan(q.x,-q.y); float n=176.; float k=an/6.28318*n; float id=floor(k); float h=hash11(id+211.),h2=hash11(id+57.3); float fr=abs(fract(k)-.5)*6.28318/n*lq*540.;
 float foc=exp(-(an+.5)*(an+.5)*11.); float len=(1.02+.55*h*h+.62*foc*(.45+.55*h2))*am; float wpx=(1.0+2.0*h2)*(1.-.75*smoothstep(.3*len,len+.001,r)); float ln=(1.-smoothstep(wpx-.7,wpx+.8,fr))*(1.-smoothstep(len-.10,len+.001,r))*smoothstep(.16,.26,r); ln*=.68+.32*smoothstep(.35,.60,fbm(vec2(id*3.7,r*14.))); ln*=step(few,hash11(id+91.7));
 vec3 c=mix(vec3(.88,.52,.13),vec3(1.24,.94,.46),h); return vec4(c,ln*.94*fa); }'''
def call(S,t,cam): # what calls him: thin rays of gold, as painters draw the light of heaven, shoot down from the middle of the rings long before we see where they come from
    g=tug(t); x,y,z=cam; ce=(-x*z/540,y*z/540)
    if g>.004: S.shader(CALL,dict(ce=ce,am=.55+.52*g,fa=.85*smooth(g*1.6),few=0.,zoom=z)) # 12.5: they reach for the Compass for a moment and let go
    ox,oy=heart(t); ce=((ox-x)*z/540,(y-oy)*z/540); a=ease_out(prog(t,17.0,17.9)); f=(1-smooth(prog(t,19.4,20.4)))*lerp(1,.62,smooth(prog(t,18.4,19.0)))
    if a>.004 and f>.004: S.shader(CALL,dict(ce=ce,am=a*lerp(1,.86,smooth(prog(t,18.4,19.0))),fa=f,few=.52,zoom=z)) # and grow quieter when he is far: then only her hand counts
def spheres(t,p,z,hinge):
    a=smooth(prog(t,6.2,8.4))*(1-hinge)
    if a<=0: return ()
    r=[ring_state(i,t,p) for i in range(3)]; top=lambda q:q[0]-q[1]*.285; hem=lambda q:q[0]+q[1]*.70
    return (((hem(r[2])+top(r[1]))/2*z,13*z**.6,a),((hem(r[1])+top(r[0]))/2*z,17*z**.6,a),((hem(r[0])+26)*z,20*z**.6,a*.9))
def draw(S,t):
    p=step(t); cam=camera(t); x,y,z=cam; S.tip=None; S.camera(x,y,0,z); warm=1-(1-smooth(prog(t,18.8,21.4)))*(1-.45*shine(t)); ox,oy=heart(t); wake=smooth(prog(t,.25,3.0)); hinge=smooth(prog(t,9.4,11.2))*(1-smooth(prog(t,19.0,20.4)))
    calm=(lerp(0,-120,hinge),lerp(0,-30,hinge),lerp(420,760,hinge),lerp(.55*smooth(prog(t,4,8)),.92,hinge))
    S.sky.draw(skyclock(t),wake,cam=(x*.35,y*.35-14*t),zoom=z**.35,calm=calm,warm=warm*.9,wc=((ox-x)*z,(oy-y)*z),t=t,rings=spheres(t,p,z,hinge))
    sun(S,t,cam); call(S,t,cam)
    draw_far_ring(S,2,t,p,warm); draw_far_ring(S,1,t,p,warm*.7)
    S.sky.near(skyclock(t)*1.25,wake*(1-.6*warm),cam=(x*.5,y*.5-14*t),zoom=z**.42,calm=calm,t=t)
    behind=p>=19.0
    if behind: circle(S,t,p,cam); fool(S,t,p)
    near_ring(S,t,p,warm*.5)
    if not behind:
        circle(S,t,p,cam); fool(S,t,p)
    S.post.update(bloom=.45,paper=.42,vig=.30)
