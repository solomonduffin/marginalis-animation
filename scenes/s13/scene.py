"""s13 THE BLUE HEAVEN. 21 s. IN: lapis field with small gold stars. OUT: rings of angels round (0,0), opening radius 300 full of orange light."""
import os,sys,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import numpy as np
from sky import Sky
from angels import Angels,T,R,Z,ap
DUR=21.
LAP=(.05,.10,.34)
def setup(S): S.sky=Sky(S); S.an=Angels(S); S.fool=Puppet(S,'assets/cut/s13/fool13')   # the Fool with arms that end in a hand (build/arms.py)
# ------------------------------------------------------------------ camera (smooth)
def camera(t):
    ez=smoother; x=keys(t,[(0,0),(9.0,0),(11.1,-212),(14.6,-232),(16.2,-232),(19.75,0,ez)],ease=smooth); y=keys(t,[(0,0),(9.0,0),(11.1,698),(14.6,674),(16.2,674),(19.75,0,ez)],ease=smooth)
    lz=keys(t,[(0,math.log(1.0)),(3.2,math.log(.98)),(7.6,math.log(.475)),(9.0,math.log(.482)),(11.1,math.log(1.32)),(14.6,math.log(1.48)),(16.2,math.log(1.48)),(19.8,0.,ez)],ease=smooth); return x,y,math.exp(lz)
def skyclock(t): # the currents wake slowly
    return t-1.1*(1-math.exp(-t/1.1)) if t<60 else t
# ------------------------------------------------------------------ rings: neck radius, angel height, angle, haze
def ring_state(i,t,p):
    g=smoother(prog(t,17.3,19.95)) # the closing
    if i==0:
        a=keys(p,[(0,-66),(8.9,-7.5,lambda u:u),(10.6,0,ease_out),(17.4,0)])+(0 if p<17.4 else 3.4*(p-17.4)**1.3/1.5); rn=lerp(808,782,g); return rn,480,a,0.
    if i==1:
        up=smoother(prog(p,3.6,8.2)); far=smoother(prog(p,9.2,11.0))*(1-smoother(prog(p,16.0,18.1))); r=lerp(lerp(150,500,up),240,far); r=lerp(r,474,g); return r,r*lerp(.46,.445,g),-6.6*p-3,lerp(.36,.10,up)+.42*far
    up=smoother(prog(p,4.6,8.8)); far=smoother(prog(p,9.2,11.0))*(1-smoother(prog(p,16.0,18.1))); r=lerp(lerp(70,374,up),140,far); r=lerp(r,349,g); return r,r*lerp(.36,.292,g),7.2*p,lerp(.5,.17,up)+.42*far
N=(12,24,36)
def draw_far_ring(S,i,t,p,warm):
    rn,h,a0,hz=ring_state(i,t,p); t0=3.9+i*1.1 # each ring arrives folded, like a paper chain, from below, and opens round both sides until the last two hands meet at the top
    if p<=t0: return
    fly=ease_out(prog(p,t0,t0+.75)); op=ease_io(prog(p,t0+.3,t0+2.2),2); rn=rn+(1-fly)*(900-rn+h)
    hz=clamp(hz-.10*warm); dark=1-.62*hz # distance is depth of shadow, only a little blue: gold mixed with much blue turns mauve
    n=N[i]; hr=rn+h*.075; fxb=dict(flat=.22*hz,flatcol=(.02,.035,.17),tint=((.97 if i==1 else .90)+.18*warm,(.96 if i==1 else .85)+.02*warm,(.94 if i==1 else .78)-.18*warm),shadow=0); late=[]
    see=smooth(prog(p,17.6,18.4)); od=[j for m in range(n//2,-1,-1) for j in {m,(-m)%n}]
    for j in od:
        o=j if j<=n//2 else j-n; sp=op*(1-1/n)+1/n if op<1 else 1.; th=math.radians(a0+360*o/n*op+90); x,y=rn*math.cos(th),rn*math.sin(th); phi=math.degrees(th)-90; k=2*math.pi*j/n
        def hand(m): q=th+math.pi/n*m*max(op,.35); rr=hr+h*.022*math.sin(p*2.1+(j+(m-1)/2)*2*math.pi*(3 if i==1 else 6)/n); return rr*math.cos(q),rr*math.sin(q)
        gl=.5+.5*math.sin(2*math.pi*j/n*2-p*1.3+i); f=dict(fxb); f['bright']=(.80+.34*gl)*dark*(1+.32*math.sin(math.pi*prog(p,t0+2.1,t0+2.9)))
        late+=S.an.draw(x,y,h,phi,look=[1,3,5,2,8,4,10,7][j%8] if i==1 else [1,8,3,10,5,6,2,4,9][j%9],hl=hand(1),hr=hand(-1),head=(7*math.sin(p*1.1+k*2)+3*math.sin(p*1.6+k*4)),sway=2.2*math.sin(p*1.9+k*3)+(1-op)*7*math.sin(p*5+j),skirt=5*math.sin(p*1.9-.5+k*3)-(1-op)*op*60*(1 if o>0 else -1),wspread=-26 if i==2 else -16,fx=f,small=True,hs=(.8,.8),late=False)
    for a,M,k in late: S.an.part(a,M,**k)
# arrival of the twelve: they come from the edges and take hands
ARR=[4.9,3.4,5.3,3.9,5.8,4.3,6.2,4.1,5.6,3.6,6.0,4.6]
def offer(p): # the little angel's free hand, in units of its own reach: (dx,dy) from its neck, stage units
    rest=(-150,150); wind=(-120,95); out=(-268,-52)
    near=(-258,-46); up=(-276,-60) # 13.25: a spike, not a hand; she draws back a little. 14.0: she reaches again. 15: she reaches after him
    return keys(p,[(10.6,rest),(11.0,rest),(11.25,wind),(11.375,wind,'hold'),(11.875,out,back_out),(13.125,out),(13.375,near),(13.875,near),(14.25,up),(14.875,up),(15.25,(-282,-74)),(16.25,(-278,-90)),(16.625,(-272,-58)),(17.25,(-222,84)),(17.625,(-190,122))])
def near_ring(S,t,p,warm,front=False):
    rn,h,a0,_=ring_state(0,t,p); n=12; gap=smooth(prog(p,8.8,10.4))*(1-smooth(prog(p,18.0,19.0))) # they make room: a place opens beside the little one
    A=[]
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
            o=(j+m)%n; t2,r2,e2=A[o]; lk=smooth(prog(min(e,e2),.93,1.)); d=((t2-th+180)%360)-180; am=math.radians(th+d/2); rr=(r+r2)/2+h*(.085+.02*math.sin(p*2.+(j+min(m,0))*2.1)); wx,wy=rr*math.cos(am),rr*math.sin(am)
            fx,fy=x+math.cos(q)*h*.10-m*-1*math.sin(q)*h*.0,y; s_=m; loc=(-s_*h*.31,h*(.16+.03*math.sin(p*3+k))); ph=math.radians(phi); lx=x+loc[0]*math.cos(ph)-loc[1]*math.sin(ph); ly=y+loc[0]*math.sin(ph)+loc[1]*math.cos(ph)
            return lerp(lx,wx,lk),lerp(ly,wy,lk)
        hl,hr=clasp(1),clasp(-1); hands=['hand_a','hand_a']; hrot=[0,0]; sway=1.6*math.sin(p*1.7+k*3); head=4*math.sin(p*1.3+k*5); lift=(0,0); bend=(1,1)
        if gap>0 and j==1: # the neighbour across the gap lets go and waits, hand low
            ph=math.radians(phi); lo=(h*.31,h*(.13+.012*math.sin(p*2))); rx=x+lo[0]*math.cos(ph)-lo[1]*math.sin(ph); ry=y+lo[0]*math.sin(ph)+lo[1]*math.cos(ph); g=smooth(prog(gap,0,.6)); hr=(lerp(hr[0],rx,g),lerp(hr[1],ry,g))
        if j==0:
            o=offer(p); g=smooth(prog(p,8.9,10.2))*(1-smooth(prog(p,18.1,19.0))); hl=(lerp(hl[0],x+o[0],g),lerp(hl[1],y+o[1],g))
            if g>.4: hands[0]='hand_offer'; hrot[0]=keys(p,[(10.6,-25),(11.4,-30),(11.875,10),(13.125,10),(13.375,-8),(13.875,-8),(14.25,12),(16.25,20),(17.25,-30)])*(-1)
            head=lerp(head,keys(p,[(9.6,-4),(10.125,-4),(10.375,7),(12.3,7),(13.125,5),(13.375,-6),(13.875,-6),(14.25,8),(14.875,8),(15.25,13),(16.0,17),(16.625,20),(17.25,-9),(18.4,-9),(18.9,0)]),g); sway=lerp(sway,keys(p,[(10.6,0),(11.25,3),(11.875,-7),(13.125,-7),(13.375,-3),(13.875,-3),(14.25,-9),(15.25,-11),(16.25,-10),(17.25,2)]),g)
        if j and gap>0: near_=max(0,1-(abs(off)-1)/3.); head+=near_*gap*(1 if off>0 else -1)*keys(p,[(11.6,0),(12.0,8),(13.125,8),(13.375,-3),(13.875,-3),(14.25,11),(14.875,11),(15.125,2),(16.5,4),(17.25,-12),(18.4,-10),(19,0)]) # the ones beside the gap watch it all
        gl=.5+.5*math.sin(k*2-p*1.1); f=dict(bright=.90+.16*gl,opacity=min(1,e*6),tint=(1+.08*warm,1-.03*warm,1-.16*warm),rim=.35)
        late+=S.an.draw(x,y,hh,phi,look=j,hl=hl,hr=hr,head=head,sway=sway,skirt=4.5*math.sin(p*1.7-.6+k*3)+(1-e)*24*(1 if j%2 else -1),wing=5*math.sin(p*(2.2 if e>=1 else 6)+k*4),wspread=-4,fx=f,hands=hands,hrot=hrot,late=False,headk=1.16 if j==0 else 1.,wk=1.25 if j==0 else 1.,shut=j==0 and pick(p,[(0,False),(6.5,True),(6.625,False),(10.375,True),(10.5,False),(12.25,True),(12.375,False),(13.5,True),(13.625,False),(17.25,True),(18.5,False)]))
        info[j]=dict(x=x,y=y,hl=hl)
    S.tip=None
    for a,M,k in late:
        S.an.part(a,M,**k)
        if a=='hand_offer': S.tip=ap(M,5-S.an.P[a]['piv'][0],16-S.an.P[a]['piv'][1]) # where her fingers end
    G=[] # a small gold light where two hands meet
    for j in info:
        o=(j+1)%n; tl=max(ARR[j],ARR[o])-.12; a=math.exp(-(t-tl)*3.2)*smooth(prog(t,tl,tl+.08)) if t>tl else 0
        if j==0 and t>18.8: a=math.exp(-(t-18.95)*3.2) if t>18.95 else 0
        if a>.01: G.append((*info[j]['hl'],a))
    if G: g=np.array(G); a=g[:,2]; S.points(g[:,:2],150+90*(1-a),np.stack([1.0*a,.62*a,.22*a,.7*a],1),blend='add'); S.points(g[:,:2],46,np.stack([2.2*a,1.7*a,.9*a,a],1),blend='add')
    return info
# ------------------------------------------------------------------ the Fool
FH=560.
def deg(v): return math.degrees(math.atan2(v[1],v[0]))
def rig(F,q,mirror=True):
    """Pose the Fool by where things point in his own body (0 right, 90 down, 180 left, 270 up): AL FL HL = left arm, forearm, open hand; AR FR = right arm, forearm with the fist; G = Compass, HT = tassels, both as seen on screen (0 hangs down)."""
    a=F.rig['aim']; o={k:q[k] for k in('legL','shinL','legR','shinR','torso','crest') if k in q}; tr=q['torso']; al=q['AL']-tr-deg(a['armL']); fl=q['FL']-tr-al-90; ar=q['AR']-tr-deg(a['armR']); fr=q['FR']-tr-ar-90
    o.update(armL=al,foreL=fl,handL=q['HL']-tr-al-fl-deg(a['handL']),armR=ar,foreR=fr,handR=90+q.get('HR',0)); w=q['rot']+tr; o['h_compass']=q['G']-w-ar-fr-o['handR']; o['tasA']=q['HT']-w-al-fl; o['tasB']=q['HT']-w-ar-fr; o['tasC']=o['tasD']=(q['HT']-q['rot'])*.85
    hd=q['head']; o['head']=(hd,0,0,-1,1) if mirror else hd; hang=(q['HT']-w-hd)*.8; o['tasL']=o['tasR']=-hang if mirror else hang; return o
def reach(F,q,kw,tip,w): # bend the left arm so that the fingertips are at `tip` (stage units)
    if w<=0: return q
    M=F.solve(pose=rig(F,q),**kw)['torso']; s=kw['height']/F.h; a=F.rig['aim']; g=math.radians(q['HL']+kw['rot']); lh=math.hypot(*a['handL'])*s; v=np.linalg.inv(M)@np.array([tip[0]-lh*math.cos(g),tip[1]-lh*math.sin(g),1.]); sh=F.parts['armL']['at']; dx,dy=v[0]-sh[0],v[1]-sh[1]; l1,l2=math.hypot(*a['armL']),math.hypot(*a['foreL']); d=min(max(math.hypot(dx,dy),abs(l1-l2)+20),l1+l2-1); A=math.atan2(dy,dx); e=math.acos(max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d)))); a1=A+e; ex,ey=l1*math.cos(a1),l1*math.sin(a1); a2=math.atan2(d*math.sin(A)-ey,d*math.cos(A)-ex); tr=q['torso']; q=dict(q); q['AL']=lerp(q['AL'],math.degrees(a1)+tr,w); q['FL']=lerp(q['FL'],math.degrees(a2)+tr,w); return q
# what he does: (time, pose). Between two poses he moves in steps of 1/8 s. A pose lists only what changes.
P0=dict(torso=0,head=-6,AL=215,FL=236,HL=230,AR=-28,FR=-52,G=10,HT=0,legL=24,shinL=20,legR=-18,shinR=16,crest=10)
ACT=[(0.5,dict(AL=232,FL=262,HL=258,AR=-48,FR=-84,legL=10,shinL=8,legR=-14,shinR=10,HT=14)),(1.75,dict(AL=214,FL=236,HL=226,AR=-24,FR=-44,legL=26,shinL=16,legR=-12,shinR=34,HT=-6)),(2.5,dict(AL=226,FL=256,HL=250,AR=-40,FR=-70,legL=14,shinL=30,legR=-30,shinR=12,HT=4)),
 (3.0,dict(AL=170,FL=128,HL=120,AR=30,FR=74,legL=52,shinL=-74,legR=-44,shinR=70,torso=8,head=8,HT=-8,G=30)),(3.5,dict(AL=236,FL=262,HL=262,AR=-62,FR=-88,legL=8,shinL=4,legR=-58,shinR=18,torso=-10,head=-12,HT=38,G=-20)),(4.0,dict(AL=250,FL=286,HL=290,AR=24,FR=52,legL=50,shinL=-46,legR=-40,shinR=30,torso=2,head=-4,HT=34,G=-10)),(4.375,dict(AL=246,FL=276,HL=280,AR=30,FR=44,legL=52,shinL=-60,legR=-28,shinR=44,torso=5,head=4,HT=24,G=4)),
 (5.0,dict(AL=222,FL=252,HL=256,AR=-30,FR=-58,legL=34,shinL=-18,legR=-26,shinR=20,torso=-7,head=10,HT=-22,G=34)),(6.0,dict(AL=226,FL=256,HL=262,AR=-26,FR=-52,legL=32,shinL=-16,legR=-24,shinR=22,torso=-7,head=8,HT=0,G=30)),
 (6.75,dict(AL=146,FL=104,HL=96,AR=-58,FR=-86,legL=6,shinL=-4,legR=-50,shinR=84,torso=8,head=-10,HT=14,G=14)),(7.375,dict(AL=150,FL=110,HL=100,AR=-60,FR=-84,legL=6,shinL=-2,legR=-48,shinR=82,torso=7,head=-8,HT=0,G=8)),
 (8.0,dict(AL=238,FL=292,HL=300,AR=38,FR=60,legL=54,shinL=-78,legR=-8,shinR=6,torso=-9,head=8,HT=-14,G=-10)),(8.625,dict(AL=236,FL=288,HL=296,AR=36,FR=62,legL=52,shinL=-76,legR=-8,shinR=6,torso=-8,head=6,HT=0,G=-6)),
 (9.0,dict(AL=160,FL=100,HL=90,AR=40,FR=98,legL=58,shinL=-84,legR=-46,shinR=80,torso=10,head=12,HT=-10,G=10)),(9.375,dict(AL=248,FL=268,HL=268,AR=-66,FR=-84,legL=10,shinL=6,legR=-10,shinR=14,torso=-4,head=8,HT=120,G=20)),(10.25,dict(AL=238,FL=262,HL=262,AR=-52,FR=-74,legL=18,shinL=8,legR=-16,shinR=26,torso=-3,head=10,HT=150,G=14)),
 (10.5,dict(AL=234,FL=256,HL=258,AR=28,FR=62,HT=120,G=0)),(10.875,dict(AL=150,FL=128,HL=120,AR=42,FR=74,legL=22,shinL=24,legR=-20,shinR=34,torso=4,head=-4,HT=-20,G=-8)),(11.25,dict(AL=140,FL=118,HL=110,AR=52,FR=84,legL=17,shinL=26,legR=-10,shinR=20,torso=0,head=-4,HT=0,G=-4)),(12.125,dict()),
 (12.375,dict(AL=126,FL=100,AR=82,FR=128,torso=-9,head=8,legL=8,shinL=34,legR=-16,shinR=36,G=26)),(12.5,dict()),(12.75,dict(AL=164,FL=146,HL=140,AR=-14,FR=-10,torso=11,head=0,legL=26,shinL=18,legR=-8,shinR=10,G=-34,HT=26)),(13.0,dict(AL=158,FL=138,HL=130,AR=-2,FR=2,torso=7,head=3,legL=21,shinL=26,legR=-10,shinR=20,G=-22,HT=0)),(13.125,dict()),
 (13.25,dict(head=17,torso=5)),(13.5,dict(head=17,G=-24)),(13.875,dict(AL=112,FL=52,HL=30,AR=-40,FR=-68,torso=-3,head=3,G=110,HT=16)),(14.25,dict(AL=40,FL=26,HL=12,AR=-52,FR=-72,torso=10,head=7,legL=24,shinL=16,legR=-8,shinR=24,G=152,HT=-6)),(14.75,dict(HT=0)),
 (14.875,dict(AR=-74,FR=-66,G=182,torso=2,head=-10,HL=14,HT=16,legL=14,shinL=30,legR=-2,shinR=30)),(15.125,dict(AR=-66,FR=-62,G=216,torso=-4,head=-24,HL=16,HT=-14,legL=8,shinL=22,legR=2,shinR=20)),(15.5,dict(AR=-68,FR=-64,G=209,head=-22,HT=4)),(15.625,dict(head=14,torso=0,HT=0)),(16.375,dict(AR=-70,FR=-68,G=212,head=17,HL=26)),
 (16.625,dict(head=-6,AL=58,FL=66,HL=54,torso=-4,HT=6)),(17.0,dict(AL=108,FL=98,HL=88,AR=-74,FR=-72,G=208,torso=-3,head=-22,legL=10,shinL=14,legR=2,shinR=18,HT=0)),(18.2,dict(AL=140,FL=124,HL=114,AR=-56,FR=-60,legL=26,shinL=14,legR=-14,shinR=24,head=-14,G=190)),(20.4,dict(AL=150,FL=136,legL=30,legR=-22))]
KEY=[]; _q=dict(P0,HR=0)
for _t,_d in ACT: _q={**_q,**_d}; KEY.append((_t,_q))
def fool(S,t,p):
    if p<.45 or p>20.2: return
    cx=keys(p,[(0.5,190),(1.75,70),(2.5,16),(3.0,4),(4.6,-14),(6.4,10),(7.4,-10),(8.6,0),(9.0,10),(10.5,-500),(10.875,-486),(12.125,-490),(12.375,-508),(12.75,-444),(13.0,-456),(13.5,-458),(13.875,-440),(14.25,-338),(14.75,-332),(14.875,-350),(15.125,-364),(15.5,-362),(16.375,-376),(17.0,-340),(17.75,-232),(18.5,-86),(19.3,-8),(20.4,0)])
    cy=keys(p,[(0.5,960),(1.625,190,ease_out),(2.25,96),(3.0,128),(3.5,76),(4.4,24),(5.5,0),(8.6,-6),(9.0,-34),(10.5,800),(10.875,772),(12.125,782),(12.375,790),(12.75,768),(13.0,776),(13.5,778),(13.875,782),(14.25,790),(14.75,792),(14.875,762),(15.125,750),(15.5,756),(15.75,750),(16.375,722),(17.0,592),(17.75,330),(18.5,100),(19.3,14),(20.4,0)]); cy+=7*math.sin(p*1.5)*(1 if p<12 or 13<=p<14.1 else 0)
    rot=keys(p,[(0.5,204),(1.75,170),(2.5,184),(3.0,192),(3.5,104,ease_out),(4.25,14),(4.75,-17),(5.5,6),(6.0,8),(6.75,-9),(7.375,-7),(8.0,9),(8.625,7),(9.0,-6),(9.5,30),(10.4,26),(10.875,-3),(11.25,7),(12.125,7),(12.375,-3),(12.75,13),(13.0,8),(13.5,8),(13.875,8),(14.25,17),(14.75,18),(14.875,7),(15.125,1),(16.375,3),(17.0,20),(18.2,30),(20.4,64)])
    h=keys(p,[(0,FH),(8.8,FH),(9.75,FH*1.13),(10.875,FH),(16.4,FH),(17.4,470),(18.0,330),(18.8,200),(20.3,26)])
    q=keys(p,KEY); w=p*2*math.pi; free=1-smooth(prog(p,12.0,12.4))+smooth(prog(p,17,18)); lv=.45+.55*free; quiet=.25 if 14.2<p<14.8 else 1.
    for k,am,sp,ph in(('AL',5,.33,0),('FL',6,.33,-.8),('AR',4,.29,1),('FR',4,.29,.2),('legL',5,.36,0),('shinL',6,.36,-.9),('legR',5,.36,.6),('shinR',6,.36,2),('HT',9,.62,0),('head',2,.21,0),('crest',7,.7,0)): q[k]=q[k]+am*lv*quiet*math.sin(w*sp+ph)
    face=pick(p,[(0,'shock'),(1.9,'worry'),(3.0,'concentrate'),(3.5,'shock'),(4.5,'wonder'),(6.0,'delight'),(7.5,'happy'),(8.0,'delight'),(9.4,'wonder'),(10.5,'curious'),(11.75,'wonder'),(12.375,'delight'),(13.25,'worry'),(13.75,'happy'),(14.25,'delight'),(14.875,'shock'),(15.125,'wonder'),(15.625,'sad'),(16.75,'blank')])
    swap=pick(p,[(0,{}),(13.25,{'eyes':'down','brows':'up','mouth':'o'}),(13.75,{}),(14.25,{'eyes':'left','mouth':'smile'}),(14.875,{'eyes':'wide'}),(15.125,{'eyes':'goldwide','brows':'up','mouth':'o'}),(15.625,{'eyes':'left','brows':'sad','mouth':'flat'}),(16.125,{'eyes':'left','brows':'sad','mouth':'frown'}),(16.75,{})])
    if face in('delight','happy','curious') and (p*8)%31<1: swap={**swap,'eyes':'closed'}
    r=math.radians(rot); foot=(cx-math.sin(r)*h*.5,cy+math.cos(r)*h*.5); q['rot']=rot; kw=dict(x=foot[0],y=foot[1],height=h,rot=rot,seed=13,jitter=.6,t=t); w_=(1 if S.tip else 0)*keys(p,[(13.75,0),(14.25,1),(16.4,1),(16.75,0)]); hx,hy=S.tip or (0,0); gap=keys(p,[(13.75,60),(14.25,10),(14.5,6),(14.75,4),(14.875,16),(15.125,22)]); q=reach(S.fool,q,kw,(hx-gap,hy+1),w_)
    gl=max(math.sin(math.pi*prog(p,13.25,13.75))*.6,smooth(prog(p,14.75,15.0))*(1-smooth(prog(p,17.6,18.6)))*(.85+.15*math.sin(p*9))); wm=smooth(prog(t,14.75,15.4))*(1-.4*smooth(prog(t,17.6,18.6)))
    sil=smooth(prog(p,17.8,18.75)); deep=max(smooth(prog(p,9.0,9.5))*(1-smooth(prog(p,10.5,11.0))),smooth(prog(p,17.0,17.4))*(1-smooth(prog(p,18.0,18.5)))); fx=dict(shadow=.34+.22*deep,shadow_off=(6+16*deep,10+26*deep),shadow_blur=12+16*deep,shadow_col=(.01,.015,.07),rim=.4,flat=.80*sil,flatcol=(.10,.025,.03),tint=(1+.20*wm,1+.03*wm,1-.20*wm))
    pose=rig(S.fool,q); kw.pop('x'); kw.pop('y'); kw.pop('height'); return S.fool.draw(foot[0],foot[1],h,pose=pose,face=face,swap=swap,show=('compass',),parts_fx={'h_compass':dict(glint=.9*gl,emit=.6*gl)},**kw,**fx)
# ------------------------------------------------------------------ the light in the opening
SUN='''uniform float rad,am,zoom,bd; uniform vec2 ce; vec4 image(vec2 p){ vec2 q=(p-ce)/zoom; float r=length(q); float R0=rad/540.; if(rad<=.5) return vec4(0); float e=fwidth(r); float d=1.-smoothstep(R0-e,R0+e,r); float u=r/R0; float an=atan(q.y,q.x); float br=fbm(vec2(an*9.,r*7.-T*.10))*.6+fbm(vec2(an*31.,r*16.-T*.16))*.4; vec3 c=mix(vec3(1.30,.98,.46),vec3(1.12,.58,.14),smoothstep(.10,.80,u+(br-.5)*.55)); c=mix(c,vec3(.92,.30,.05),smoothstep(.70,1.02,u+(br-.5)*.30)); c*=.86+.32*br; float k=an/6.28318*150.; float id=floor(k); float fr=abs(fract(k)-.5+.25*(hash11(id+3.)-.5)); float a0=.10+.30*hash11(id+.5),a1=.55+.45*hash11(id+7.); float ln=smoothstep(.13/u*.5,.03/u*.5,fr)*smoothstep(a0,a0+.05,u)*(1.-smoothstep(a1,a1+.12,u)); c*=1.-.30*ln;
 // in the last second the light settles into flat printed bands, paper discs that open from the middle one on top of the other: the sun of the next scene (s14), same place, same size
 float ew=fwidth(u),bl=0.,cov=0.,dk=0.; vec3 B=vec3(0); vec3 BC[5]=vec3[5](vec3(1.06,.39,.08),vec3(1.13,.61,.13),vec3(1.20,.84,.22),vec3(1.25,.99,.41),vec3(1.36,1.10,.68)); float BR[5]=float[5](1.02,.885,.752,.622,.485);
 for(int i=0;i<5;i++){ float o=clamp(bd-float(i),0.,1.); if(o<=0.) break; float q1=1.-o; float rr=BR[i]*(1.-q1*q1*q1); float m=1.-smoothstep(-ew,ew,u-rr); dk=mix(dk,0.,m)+(1.-m)*.45*smoothstep(.07,0.,u-rr)*(1.-o); B=mix(B,BC[i],m); if(i==0) cov=m; else bl=max(bl*(1.-m),smoothstep(.006,.002,abs(u-rr))); }
 B*=(.92+.16*br)*(1.-.22*bl)*(1.-.17*ln); B+=vec3(.22,.13,.03)*exp(-u*u*7.); c=mix(c,B,.90*cov); c*=1.-dk;
 c*=1.-.35*smoothstep(.985,1.,u); float g=exp(-max(r-R0,0.)*5.5)*.55*am; vec3 G=vec3(1.0,.42,.10)*g; return vec4(mix(G,c,d),max(d,0.)); }'''
def sun(S,t,cam,glow=False):
    rad=300*smoother(prog(t,16.4,20.6))**1.15; 
    if rad<1: return 0
    x,y,z=cam; S.shader(SUN,dict(rad=rad,bd=clamp((step(t,12)-19.45)/.24,0,5),am=smooth(prog(t,16.6,20)),zoom=z,ce=((-x*z)/540,(y*z)/540))); return rad
CALL='''uniform vec2 ce; uniform float am,fa,os,zoom; vec4 image(vec2 p){ vec2 q=p-ce; float lq=length(q); float r=lq/zoom*1.48; float an=atan(q.x,-q.y); float n=176.; float k=an/6.28318*n; float id=floor(k); float h=hash11(id+211.),h2=hash11(id+57.3); float fr=abs(fract(k)-.5)*6.28318/n*lq*540.;
 float foc=exp(-(an+.5)*(an+.5)*11.); float len=(1.02+.55*h*h+.62*foc*(.45+.55*h2))*am; float wpx=(1.0+2.0*h2)*(1.-.75*smoothstep(.3*len,len+.001,r)); float ln=(1.-smoothstep(wpx-.7,wpx+.8,fr))*(1.-smoothstep(len-.10,len+.001,r))*smoothstep(.16,.26,r); ln*=.68+.32*smoothstep(.35,.60,fbm(vec2(id*3.7,r*14.)));
 float st=fbm(vec2(an*22.,r*1.3-T*.22))*.6+fbm(vec2(an*64.,r*3.-T*.3))*.4; float g=exp(-max(r-.62,0.)*2.4)*am; float ok=smoothstep(.76,.84,st+g*.58)*smoothstep(.16,.36,g)*os; vec3 co=mix(vec3(.70,.30,.06),vec3(1.12,.64,.18),smoothstep(.35,.95,g+(st-.5))); vec3 c=mix(vec3(.88,.52,.13),vec3(1.24,.94,.46),h); return vec4(mix(co,c,ln),max(ok*.85*am,ln*.94)*fa); }'''
def call(S,t,cam): # what calls him: thin rays of gold, as painters draw the light of heaven, shoot down from the middle of the rings long before we see where they come from
    a=ease_out(prog(t,14.8,15.5)); f=1-smooth(prog(t,17.5,18.7))
    if a>.004 and f>.004: x,y,z=cam; S.shader(CALL,dict(ce=(-x*z/540,y*z/540),am=a,fa=f,os=1-smooth(prog(t,16.3,17.3)),zoom=z))
def spheres(t,p,z,hinge):
    a=smooth(prog(t,6.2,8.4))*(1-hinge)
    if a<=0: return ()
    r=[ring_state(i,t,p) for i in range(3)]; top=lambda q:q[0]-q[1]*.285; hem=lambda q:q[0]+q[1]*.70
    return (((hem(r[2])+top(r[1]))/2*z,13*z**.6,a),((hem(r[1])+top(r[0]))/2*z,17*z**.6,a),((hem(r[0])+26)*z,20*z**.6,a*.9))
def draw(S,t):
    p=step(t); cam=camera(t); x,y,z=cam; S.tip=None; S.camera(x,y,0,z); warm=smooth(prog(t,16.8,20.4)); wake=smooth(prog(t,.25,3.0)); hinge=smooth(prog(t,9.4,11.2))*(1-smooth(prog(t,17.0,18.9)))
    calm=(lerp(0,-120,hinge),lerp(0,-30,hinge),lerp(420,760,hinge),lerp(.55*smooth(prog(t,4,8)),.92,hinge))
    S.sky.draw(skyclock(t),wake,cam=(x*.35,y*.35-14*t),zoom=z**.35,calm=calm,warm=warm*.9,wc=(-x*z,-y*z),t=t,rings=spheres(t,p,z,hinge))
    sun(S,t,cam); call(S,t,cam)
    draw_far_ring(S,2,t,p,warm); draw_far_ring(S,1,t,p,warm*.7)
    S.sky.near(skyclock(t)*1.25,wake*(1-.6*warm),cam=(x*.5,y*.5-14*t),zoom=z**.42,calm=calm,t=t)
    behind=p>=17.0
    if behind: fool(S,t,p)
    near_ring(S,t,p,warm*.5)
    if not behind: fool(S,t,p)
    S.post.update(bloom=.45,paper=.42,vig=.30)
