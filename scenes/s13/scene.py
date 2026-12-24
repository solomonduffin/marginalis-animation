"""s13 THE BLUE HEAVEN. 21 s. IN: lapis field with small gold stars. OUT: rings of angels round (0,0), opening radius 300 full of orange light."""
import os,sys,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import numpy as np
from sky import Sky
from angels import Angels,T,R,Z,ap
DUR=21.
LAP=(.05,.10,.34)
def setup(S): S.sky=Sky(S); S.an=Angels(S); S.fool=Puppet(S,'assets/cut/fool/motley')
# ------------------------------------------------------------------ camera (smooth)
def camera(t):
    x=keys(t,[(0,0),(9.0,0),(11.0,-75),(14.7,-132),(15.3,-132),(16.5,-104),(17.3,-92),(19.85,0)],ease=smooth); y=keys(t,[(0,0),(9.0,0),(11.0,752),(14.7,768),(15.3,768),(16.5,702),(17.3,708),(19.85,0)],ease=smooth)
    lz=keys(t,[(0,math.log(1.0)),(3.2,math.log(.98)),(7.6,math.log(.475)),(9.0,math.log(.482)),(11.0,math.log(1.48)),(14.7,math.log(1.98)),(15.3,math.log(1.98)),(16.5,math.log(1.52)),(17.3,math.log(1.44)),(19.9,0.)],ease=smooth); return x,y,math.exp(lz)
def skyclock(t): # the currents wake slowly
    return t-1.1*(1-math.exp(-t/1.1)) if t<60 else t
# ------------------------------------------------------------------ rings: neck radius, angel height, angle, haze
def ring_state(i,t,p):
    g=smoother(prog(t,17.3,19.95)) # the closing
    if i==0:
        a=keys(p,[(0,-66),(8.9,-7.5,lambda u:u),(10.6,0,ease_out),(17.4,0)])+(0 if p<17.4 else 3.4*(p-17.4)**1.3/1.5); rn=lerp(808,782,g); return rn,480,a,0.
    if i==1:
        up=smoother(prog(p,3.6,8.2)); far=smoother(prog(p,9.2,11.0))*(1-smoother(prog(p,17.2,19.5))); r=lerp(lerp(150,500,up),240,far); r=lerp(r,474,g); return r,r*lerp(.46,.445,g),-6.6*p-3,lerp(.75,.10,up)+.42*far
    up=smoother(prog(p,4.6,8.8)); far=smoother(prog(p,9.2,11.0))*(1-smoother(prog(p,17.2,19.5))); r=lerp(lerp(70,374,up),140,far); r=lerp(r,341,g); return r,r*lerp(.30,.236,g),7.2*p,lerp(.9,.17,up)+.42*far
N=(12,24,48)
def draw_far_ring(S,i,t,p,warm):
    rn,h,a0,hz=ring_state(i,t,p); t0=3.4+i*1.1 # they light up one after another, from the foot of the ring round both sides to the top
    if p<=t0: return
    hz=clamp(hz-.10*warm); dark=1-.62*hz # distance is depth of shadow, only a little blue: gold mixed with much blue turns mauve
    n=N[i]; hr=rn+h*.075; fxb=dict(flat=.22*hz,flatcol=(.02,.035,.17),tint=((.97 if i==1 else .90)+.18*warm,(.96 if i==1 else .85)+.02*warm,(.94 if i==1 else .78)-.18*warm),shadow=0); late=[]
    for j in range(n):
        tj=t0+1.7*min(j,n-j)/(n/2); al=smooth(prog(p,tj,tj+.375))
        if al<=0: continue
        th=math.radians(a0+360*j/n+90); x,y=rn*math.cos(th),rn*math.sin(th); phi=math.degrees(th)-90; k=2*math.pi*j/n
        def hand(m): q=th+math.pi/n*m; rr=hr+h*.022*math.sin(p*2.1+(j+(m-1)/2)*2*math.pi*(3 if i==1 else 6)/n); return rr*math.cos(q),rr*math.sin(q)
        gl=.5+.5*math.sin(2*math.pi*j/n*2-p*1.3+i); f=dict(fxb); f['opacity']=al; f['bright']=(.80+.34*gl)*dark*(1+1.1*math.sin(math.pi*prog(p,tj+.125,tj+1.0)))
        late+=S.an.draw(x,y,h,phi,look=[1,3,5,2,8,4,10,7][j%8] if i==1 else [1,8,3,10,5,6][j%6],hl=hand(1),hr=hand(-1),head=4*math.sin(p*1.6+k*4),sway=2.2*math.sin(p*1.9+k*3),skirt=5*math.sin(p*1.9-.5+k*3),wspread=-26 if i==2 else -16,fx=f,small=True,hs=(.8,.8),late=False)
    for a,M,k in late: S.an.part(a,M,**k)
# arrival of the twelve: they come from the edges and take hands
ARR=[4.9,3.4,5.3,3.9,5.8,4.3,6.2,4.1,5.6,3.6,6.0,4.6]
def offer(p): # the little angel's free hand, in units of its own reach: (dx,dy) from its neck, stage units
    rest=(-150,150); wind=(-120,95); out=(-268,-52)
    return keys(p,[(10.6,rest),(11.0,rest),(11.25,wind),(11.375,wind,'hold'),(11.875,out,back_out),(14.25,out),(14.625,(-280,-60)),(16.5,(-276,-58)),(16.75,(-272,-40)),(17.375,(-222,84)),(17.75,(-190,122))])
def near_ring(S,t,p,warm,front=False):
    rn,h,a0,_=ring_state(0,t,p); n=12; gap=smooth(prog(p,8.8,10.4))*(1-smooth(prog(p,18.0,19.0))) # they make room: a place opens beside the little one
    A=[]
    for j in range(n):
        off=j if j<=6 else j-12 # signed place, 0 = the little angel at six o'clock; the gap is between 0 and 1 (to its left on screen)
        sh=(23*(1-abs(off-1)/6.) if j>=1 and j<=6 else (-3.5*(1-abs(off)/6.)))*gap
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
            ph=math.radians(phi); lo=(h*.33,h*(.10+.01*math.sin(p*2))); rx=x+lo[0]*math.cos(ph)-lo[1]*math.sin(ph); ry=y+lo[0]*math.sin(ph)+lo[1]*math.cos(ph); g=smooth(prog(gap,0,.6)); hr=(lerp(hr[0],rx,g),lerp(hr[1],ry,g))
        if j==0:
            o=offer(p); g=smooth(prog(p,8.9,10.2))*(1-smooth(prog(p,18.1,19.0))); hl=(lerp(hl[0],x+o[0],g),lerp(hl[1],y+o[1],g))
            if g>.4: hands[0]='hand_offer'; hrot[0]=keys(p,[(10.6,-25),(11.4,-30),(11.875,10),(16.5,10),(17.375,-30)])*(-1)
            head=lerp(head,keys(p,[(9.6,-4),(10.125,-4),(10.375,7),(12.3,7),(13.2,3),(14.25,5),(14.5,8),(15.4,8),(16.25,15),(16.625,19),(16.875,19),(17.375,-9),(18.4,-9),(18.9,0)]),g); sway=lerp(sway,keys(p,[(10.6,0),(11.25,3),(11.875,-7),(14.25,-7),(14.625,-9),(16.5,-9),(17.375,2)]),g)
        gl=.5+.5*math.sin(k*2-p*1.1); f=dict(bright=.90+.16*gl,opacity=min(1,e*6),tint=(1+.08*warm,1-.03*warm,1-.16*warm),rim=.35)
        late+=S.an.draw(x,y,hh,phi,look=j,hl=hl,hr=hr,head=head,sway=sway,skirt=4.5*math.sin(p*1.7-.6+k*3)+(1-e)*24*(1 if j%2 else -1),wing=5*math.sin(p*(2.2 if e>=1 else 6)+k*4),wspread=-4,fx=f,hands=hands,hrot=hrot,late=False,headk=1.16 if j==0 else 1.,wk=1.25 if j==0 else 1.,shut=j==0 and pick(p,[(0,False),(6.5,True),(6.625,False),(10.375,True),(10.5,False),(12.25,True),(12.375,False),(14.0,True),(14.125,False),(17.375,True),(18.5,False)]))
        info[j]=dict(x=x,y=y,hl=hl)
    for a,M,k in late: S.an.part(a,M,**k)
    G=[] # a small gold light where two hands meet
    for j in info:
        o=(j+1)%n; tl=max(ARR[j],ARR[o])-.12; a=math.exp(-(t-tl)*3.2)*smooth(prog(t,tl,tl+.08)) if t>tl else 0
        if j==0 and t>18.8: a=math.exp(-(t-18.95)*3.2) if t>18.95 else 0
        if a>.01: G.append((*info[j]['hl'],a))
    if G: g=np.array(G); a=g[:,2]; S.points(g[:,:2],150+90*(1-a),np.stack([1.0*a,.62*a,.22*a,.7*a],1),blend='add'); S.points(g[:,:2],46,np.stack([2.2*a,1.7*a,.9*a,a],1),blend='add')
    return info
# ------------------------------------------------------------------ the Fool
FH=560.
def fool(S,t,p):
    cx=keys(p,[(0.5,150),(2.2,60),(4.6,-14),(8.4,0),(10.9,-372),(12.0,-384),(12.5,-388),(13.0,-372),(14.875,-372),(15.625,-396),(16.25,-350),(16.75,-286),(17.125,-190),(17.75,-60),(18.7,-14),(20.4,0)]); cy=keys(p,[(0.5,960),(2.2,320),(4.4,30),(8.4,-6),(10.9,806),(12.0,818),(15.0,806),(15.625,804),(16.25,716),(16.75,622),(17.125,470),(17.75,235),(18.7,50),(20.4,0)])
    cy+=10*math.sin(p*1.25)*(1 if p<16 else 0); rot=keys(p,[(0.5,186),(2.5,168),(4.6,72),(6.6,8),(8.4,-8),(10.8,9),(12.,7),(15.2,5),(16.6,16),(18.2,30),(20.4,64)]); h=keys(p,[(0,FH),(15.8,FH),(17.0,470),(17.9,330),(18.8,200),(20.3,26)]); 
    if p<.45 or p>20.2: return
    fall=1-smooth(prog(p,3.2,7.2)); go=smooth(prog(p,15.6,17.)); w=p*2*math.pi
    flail=dict(armL=lerp(56,95,fall)+10*math.sin(w*.33),foreL=lerp(16,34,fall)+8*math.sin(w*.33-.8),armR=lerp(-62,-96,fall)-9*math.sin(w*.29+1),foreR=lerp(-8,-30,fall)+8*math.sin(w*.29),legL=lerp(9,24,fall)+9*math.sin(w*.4),shinL=lerp(14,30,fall)+10*math.sin(w*.4-.9),legR=lerp(-7,-18,fall)-9*math.sin(w*.4+.6),shinR=lerp(12,22,fall)+10*math.sin(w*.4+2),torso=lerp(0,-6,fall),head=lerp(-3,-12,fall)+3*math.sin(w*.21),h_compass=58,crest=lerp(4,26,fall)+8*math.sin(w*.8))
    st=lerp(1.,2.3,fall); pose=add(flail,dangle(p,amp=st,rate=.7+.5*fall))
    mir=False; face=pick(p,[(0,'shock'),(2.9,'worry'),(3.9,'wonder'),(6.4,'delight'),(9.4,'wonder'),(10.5,'curious')]); swap={}
    a=smooth(prog(p,9.8,10.9))*(1-smooth(prog(p,17.75,18.4))) # composed acting pose
    if p>=9.9:
        mir=True
        arm=keys(p,[(9.9,-30),(10.6,-10),(12.125,-10),(12.375,4),(12.5,4,'hold'),(13.0,-83,back_out),(14.875,-83),(15.125,-88),(15.75,-6),(17.2,-20)]); fore=keys(p,[(9.9,-12),(10.6,14),(12.125,14),(12.375,34),(12.5,34,'hold'),(13.0,-7,back_out),(14.875,-7),(15.125,-12),(15.75,118),(17.2,112)])
        hd=keys(p,[(9.9,-4),(11.9,-4),(12.1,3),(13.3,3),(13.5,15),(14.125,15),(14.25,-6),(14.875,-6),(15.0,14),(15.75,10),(16.25,-8),(16.9,-8),(17.4,8)])
        act=dict(armR=arm,foreR=fore,h_compass=keys(p,[(9.9,40),(13.0,64),(15.125,64),(15.75,-30)]),head=hd,torso=keys(p,[(10,0),(12.375,-4),(13.0,7),(14.875,7),(15.75,-5)]),armL=keys(p,[(10,22),(13,34),(15.1,34),(15.75,-4)])+3*math.sin(w*.3),foreL=keys(p,[(10,8),(15.1,14),(15.75,-52)])+3*math.sin(w*.3-1),legL=17+4*math.sin(w*.25),shinL=26+5*math.sin(w*.25-.9),legR=-10-4*math.sin(w*.25+.6),shinR=20+5*math.sin(w*.25+2),crest=keys(p,[(10,0),(11.75,0),(11.875,-14),(13.3,-10),(13.5,14),(14.25,-8),(15.0,20),(17,24)])+4*math.sin(w*.4))
        act=add(act,dangle(p,amp=.8,rate=.55)); pose={k:lerp(pose.get(k,0),act.get(k,0),a) for k in {**pose,**act}}
        face=pick(p,[(9.9,'curious'),(11.75,'wonder'),(12.4,'delight'),(13.375,'curious'),(14.25,'sad'),(15.0,'worry'),(15.75,'sad'),(16.25,'sad'),(17.1,'blank')])
        swap=pick(p,[(9.9,{}),(13.375,{'eyes':'down','brows':'worry' if False else 'calm','mouth':'flat'}),(14.25,{'eyes':'left','brows':'sad','mouth':'flat'}),(15.0,{'eyes':'down','brows':'sad','mouth':'frown'}),(16.25,{'eyes':'left','brows':'sad','mouth':'flat'}),(17.1,{})])
        if a>.02 and mir and p<18.4: v=pose.get('head',0); pose['head']=(-v if False else v,0,0,-1,1)
    gl=max(math.sin(math.pi*prog(p,13.4,14.2)),math.sin(math.pi*prog(p,14.9,16.4)))
    r=math.radians(rot); foot=(cx-math.sin(r)*h*.5,cy+math.cos(r)*h*.5)
    sil=smooth(prog(p,17.6,19.2)); fx=dict(shadow=.34,shadow_off=(6,10),shadow_blur=12,shadow_col=(.01,.015,.07),rim=.4,flat=.80*sil,flatcol=(.10,.025,.03))
    return S.fool.draw(foot[0],foot[1],h,t=t,pose=pose,face=face,swap=swap,show=('compass',),rot=rot,seed=13,jitter=.7,parts_fx={'h_compass':dict(glint=.9*gl,emit=.55*gl)},**fx)
CIRC='''uniform vec2 ce; uniform float rad,am,sw,wd; vec4 image(vec2 p){ vec2 q=p-ce; float r=length(q); float a=fract(atan(q.x,q.y)/6.28318+.5); float on=smoothstep(sw,sw-.012,a); float d=abs(r-rad); float l=smoothstep(wd*1.6,wd*.5,d); float hd=exp(-pow(max(0.,sw-a)*9.,2.))*step(a,sw)*step(sw,.999); vec3 c=vec3(1.9,1.38,.58)*l*(1.+1.2*hd)+vec3(.9,.55,.16)*exp(-d*55.)*.35; return vec4(c*on*am,l*on*am); }'''
def circle(S,t,M,cam): # the Fool's own perfect circle: one alone, against the ring of hands
    a=smooth(prog(t,15.15,15.35))*(1-smooth(prog(t,16.7,17.5)))
    if a<=0 or M is None: return
    hx,hy=S.fool.point(M,'torso',300,300); x,y,z=cam; S.shader(CIRC,dict(ce=((hx-x)*z/540,-(hy-y)*z/540),rad=142*z/540,am=a,sw=smoother(prog(t,15.2,15.95))*1.02,wd=1.5/540),blend='add')
# ------------------------------------------------------------------ the light in the opening
SUN='''uniform float rad,am,zoom,bd; uniform vec2 ce; vec4 image(vec2 p){ vec2 q=(p-ce)/zoom; float r=length(q); float R0=rad/540.; if(rad<=.5) return vec4(0); float e=fwidth(r); float d=1.-smoothstep(R0-e,R0+e,r); float u=r/R0; float an=atan(q.y,q.x); float br=fbm(vec2(an*9.,r*7.-T*.10))*.6+fbm(vec2(an*31.,r*16.-T*.16))*.4; vec3 c=mix(vec3(1.30,.98,.46),vec3(1.12,.58,.14),smoothstep(.10,.80,u+(br-.5)*.55)); c=mix(c,vec3(.92,.30,.05),smoothstep(.70,1.02,u+(br-.5)*.30)); c*=.86+.32*br; float k=an/6.28318*150.; float id=floor(k); float fr=abs(fract(k)-.5+.25*(hash11(id+3.)-.5)); float a0=.10+.30*hash11(id+.5),a1=.55+.45*hash11(id+7.); float ln=smoothstep(.13/u*.5,.03/u*.5,fr)*smoothstep(a0,a0+.05,u)*(1.-smoothstep(a1,a1+.12,u)); c*=1.-.30*ln;
 // in the last second the light settles into flat printed bands, inwards from the rim: the sun of the next scene (s14), same place, same size
 vec3 B=vec3(1.36,1.10,.68); float ew=fwidth(u); float bl=0.; B=mix(B,vec3(1.25,.99,.41),smoothstep(-ew,ew,u-.485)); B=mix(B,vec3(1.20,.84,.22),smoothstep(-ew,ew,u-.622)); B=mix(B,vec3(1.13,.61,.13),smoothstep(-ew,ew,u-.752)); B=mix(B,vec3(1.06,.39,.08),smoothstep(-ew,ew,u-.885));
 bl=max(max(smoothstep(.006,.002,abs(u-.485)),smoothstep(.006,.002,abs(u-.622))),max(smoothstep(.006,.002,abs(u-.752)),smoothstep(.006,.002,abs(u-.885)))); B*=(.92+.16*br)*(1.-.22*bl)*(1.-.17*ln); B+=vec3(.22,.13,.03)*exp(-u*u*7.); c=mix(c,B,.90*smoothstep(0.,.22,bd*1.22-(1.-u)));
 c*=1.-.35*smoothstep(.985,1.,u); float g=exp(-max(r-R0,0.)*5.5)*.55*am; vec3 G=vec3(1.0,.42,.10)*g; return vec4(mix(G,c,d),max(d,0.)); }'''
def sun(S,t,cam,glow=False):
    rad=300*smoother(prog(t,16.4,20.6))**1.15; 
    if rad<1: return 0
    x,y,z=cam; S.shader(SUN,dict(rad=rad,bd=smooth(prog(t,19.75,20.7)),am=smooth(prog(t,16.6,20)),zoom=z,ce=((-x*z)/540,(y*z)/540))); return rad
def spheres(t,p,z,hinge):
    a=smooth(prog(t,6.2,8.4))*(1-hinge)
    if a<=0: return ()
    r=[ring_state(i,t,p) for i in range(3)]; top=lambda q:q[0]-q[1]*.285; hem=lambda q:q[0]+q[1]*.70
    return (((hem(r[2])+top(r[1]))/2*z,13*z**.6,a),((hem(r[1])+top(r[0]))/2*z,17*z**.6,a),((hem(r[0])+26)*z,20*z**.6,a*.9))
def draw(S,t):
    p=step(t); cam=camera(t); x,y,z=cam; S.camera(x,y,0,z); warm=smooth(prog(t,16.8,20.4)); wake=smooth(prog(t,.25,3.0)); hinge=smooth(prog(t,9.4,11.2))*(1-smooth(prog(t,17.0,18.9)))
    calm=(lerp(0,-120,hinge),lerp(0,-30,hinge),lerp(420,760,hinge),lerp(.55*smooth(prog(t,4,8)),.92,hinge))
    S.sky.draw(skyclock(t),wake,cam=(x*.35,y*.35-14*t),zoom=z**.35,calm=calm,warm=warm*.9,wc=(-x*z,-y*z),t=t,rings=spheres(t,p,z,hinge))
    sun(S,t,cam)
    draw_far_ring(S,2,t,p,warm); draw_far_ring(S,1,t,p,warm*.7)
    S.sky.near(skyclock(t)*1.25,wake*(1-.6*warm),cam=(x*.5,y*.5-14*t),zoom=z**.42,calm=calm,t=t)
    behind=p>=17.0
    if behind: circle(S,t,fool(S,t,p),cam)
    near_ring(S,t,p,warm*.5)
    if not behind: circle(S,t,fool(S,t,p),cam)
    S.post.update(bloom=.45,paper=.42,vig=.30)
