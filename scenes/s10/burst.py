"""s10, 0.5 to 8.0 s: six beings push out through the hole, one after the other. Each is the one we meet later: the tusked devil, the giant's stone hand, the angel | his face | the Form with the many arms, the hanging pyramid, the winged eye of the Geometer.
One being = 10 poses (1.25 s): it comes up out of the light, it presses against the edge from behind (the page swells over it, the edge gives), it squeezes through, it goes off over us. The next one begins when the last one is leaving."""
from world import *
from kit import tear as TR
ON=((.5,'devil'),(1.5,'hand'),(2.5,'angel'),(4.75,'form'),(5.75,'pyramid'),(6.75,'wing')); LIFE=1.25; FC0,FC1=3.75,4.75
HIT=tuple(a+.25 for a,_ in ON); OUT=tuple(a+.625 for a,_ in ON)          # it strikes the edge | it is through
AMB=dict(devil=(.98,.84,.98),hand=(.70,.62,.82),angel=(.86,.74,.82),form=(.80,.72,.92),pyramid=(.86,.82,1.05),wing=(.92,.90,1.08))
# pose by pose, from the middle of the hole:  x  y  size  turn  squeeze(width)
W=dict(
 devil=((-20,60,300,-4,1.),(-70,30,470,2,1.),(-190,-30,640,8,1.),(-235,-50,690,10,1.03),(-250,-60,700,7,.97),(-330,-110,760,-6,.84),(-430,-170,960,-12,1.05),(-560,-250,1260,-16,1.),(-760,-360,1640,-20,1.),(-1060,-540,2100,-24,1.)),
 hand=((0,10,300,20,1.),(0,0,500,8,1.),(-10,-10,700,-2,1.),(-10,-4,740,-6,1.),(-10,-10,730,-4,1.),(-30,-20,900,-8,1.),(-60,-40,1240,-14,1.),(-60,-60,1620,-24,1.),(-40,-120,2050,-38,1.),(60,-330,2600,-56,1.)),
 angel=((10,150,240,0,1.),(20,190,420,3,1.),(30,190,620,6,1.),(40,170,690,8,1.),(44,150,700,5,1.),(60,100,760,2,.86),(110,60,960,6,1.05),(190,10,1240,10,1.),(310,-90,1600,14,1.),(470,-330,2050,18,1.)),
 form=((0,170,360,0,1.),(0,170,560,0,1.),(0,150,760,-2,1.),(0,120,860,2,1.),(0,100,880,-1,1.),(0,80,960,0,.90),(0,60,1180,0,1.04),(0,30,1460,0,1.),(0,-40,1850,0,1.),(0,-260,2400,0,1.)),
 pyramid=((0,0,220,30,1.),(-40,20,400,40,1.),(-110,70,600,48,1.),(-130,86,640,51,1.),(-134,90,650,50,1.),(-210,120,800,54,.88),(-330,180,1080,58,1.),(-500,260,1440,64,1.),(-740,380,1900,70,1.),(-1080,560,2450,76,1.)),
 wing=((0,-10,340,-30,1.),(40,-30,560,-20,1.),(110,-60,800,-12,1.),(130,-76,880,-9,1.),(134,-80,890,-11,1.),(210,-120,1060,-6,.88),(330,-190,1460,2,1.),(500,-300,1960,12,1.),(740,-460,2500,22,1.),(1080,-700,3100,32,1.)))
SHD=dict(devil=(60,90),hand=(70,60),angel=(60,90),form=(40,90),pyramid=(40,100),wing=(80,90))
def at(p):
    """the beings on screen now, the older one last (it is nearer to us): (name, pose number)"""
    return [(n,int((p-a)*8+.01)) for a,n in reversed(ON) if a-1e-6<=p<a+LIFE-1e-6]
def draw(S,n,j,p,C):
    x,y,h,ro,sq=W[n][j]; x+=C[0]; y+=C[1]; w=math.sin(j*1.9)
    if n=='devil':
        S.sprite('assets/cut/cast/sitter/torso.png',x,y+h*.17,w=h*.98*sq,rot=ro*.4,anchor=(.5,.06),edge=0,bright=.8); S.sprite('assets/cut/s10/lens_us.png' if j<5 else 'assets/cut/s10/lens_us_grin.png',x,y,h=h,sx=sq,rot=ro,anchor=(.5,.62),edge=0)
    elif n=='hand': S.sprite('assets/cut/s10/six_hand1.png' if j in(3,4,5) else 'assets/cut/s10/six_hand0.png',x,y,w=h*1.12,rot=ro,flip=True,anchor=(.93,.30),edge=0)          # it takes hold of the edge, then opens again
    elif n=='angel': S.golden.draw(x,y+h*.42,h,t=S.T,rot=ro,edge=0,seed=62,squash=2-sq,pose=dict(wingL=(-16,12,-20,10)[j%4],wingR=(16,-12,20,-10)[j%4],armL=26,armR=-26,head=4*w))
    elif n=='form':
        k=h/1512*1.25; op=pick(j,[(0,24),(1,16),(2,8),(3,3),(5,0),(6,-3)]); 
        for a,s in(('L',-1),('R',1)): S.sprite(f'assets/cut/s10/six_arms{a}.png',x+s*230*k*sq,y+280*k,scale=k,sx=sq,rot=-s*op+1.6*math.sin(j*1.7+s),anchor=(.5+s*.117,.685),edge=0)
        S.sprite('assets/cut/s10/six_form.png',x,y+280*k,scale=k,sx=sq,anchor=(.5,.685),edge=0)
    elif n=='pyramid': S.sprite('assets/cut/s10/six_pyr.png',x,y,h=h,sx=sq,rot=ro,edge=0)
    else: S.sprite('assets/cut/s10/six_wing.png',x,y,w=h,sx=sq,rot=ro,edge=0)
def body(S,n,j,p,C,L,amb=1.):
    """the being itself, dusky, with the light behind it on its edges"""
    with S.group(keep=True) as g: draw(S,n,j,p,C)
    if not getattr(S,'cpu',0): g['tex'].build_mipmaps()
    return g
def light(S,g,n,L,j):
    k=min(1.,.72+.05*j); a=tuple(v*k for v in AMB[n]); lit(S,g,L,amb=a,rw=11,rim=1.15,dark=.20,hem=0.,inhole=True,rr=5.)
def inside(S,p,C,L):
    """between the light and the page"""
    for n,j in at(p):
        if j<5: light(S,body(S,n,j,p,C,L),n,L,j)
def swell(S,p,C,T):
    """what is still under the page lifts it"""
    if getattr(S,'cpu',0): return
    for n,j in at(p):
        if 1<=j<5:
            def fig():
                with S.group(mask=T.mask,invert=True): draw(S,n,j,p,C)
            TR.bulge(S,fig,amount=(0,.45,.85,1.,.9)[j],height=1.25,crack=(0,0,.25,.6,.75)[j],thin=.7,wrinkle=1.,hatch=.5,detail=.45,seed=3.)
def over(S,p,C,L,hm,man):
    """it is through: its shadow runs over the page, it goes off over us"""
    for n,j in at(p):
        if j>=5:
            g=body(S,n,j,p,C,L); o=SHD[n]; e=(j-4)*.42; dropsh(S,g,(o[0]*e,o[1]*e),.50,hm,3.+.3*(j-5)); S.layer_sprite(g,o[0]*.8,o[1]*1.6,opacity=.42,flat=1.,flatcol=(.03,.015,.07),sharp=4.,screen=True,mask=man['tex']); light(S,g,n,L,j)
def give(p):
    """how much wider the hole is because one of them leans against its edge"""
    v=.0
    for a,_ in ON:
        j=int((p-a)*8+.01)
        if a<=p<a+LIFE: v=max(v,(0.,.01,.06,.09,.085,.14,.09,.05,.03,.02)[j])
    return v
def scraps(S,p,C,R):
    """bits of torn page fly from the place where it came through"""
    for i,(a,n) in enumerate(ON):
        u=p-a-.5
        if not 0<=u<.8: continue
        x,y=W[n][4][:2]; q=math.hypot(x,y)+1e-3
        if n in('hand','form'): x,y=((1,-.2) if n=='hand' else (0,-1)); q=1.02
        dx,dy=x/q,y/q
        for k in range(9):
            r=rnd('sc%d'%i,k); r2=rnd('sd%d'%i,k); r3=rnd('se%d'%i,k); an=math.atan2(dy,dx)+(r-.5)*1.5; d=R*.95+u*(420+700*r2); X=C[0]+math.cos(an)*d; Y=C[1]+math.sin(an)*d+560*u*u; s=(9+22*r3)*(1+1.2*u); ro=r*6+u*9*(1 if k%2 else -1); c,q_=math.cos(ro),math.sin(ro); f=.35+.65*abs(math.cos(u*11+k))
            P_=np.array([[(-1,-.6*f),(1.1,-.8*f)],[(-.8,.7*f),(.9,.5*f)]])*s; P_=np.stack([P_[...,0]*c-P_[...,1]*q_+X,P_[...,0]*q_+P_[...,1]*c+Y],-1); S.mesh('assets/cut/page/vellum.png',P_,shade=np.full((2,2),.95 if k%3 else .55))
def cross(S,p):
    """the shadow of a great wing runs over his face"""
    u=(p-FC0-.125)/.875
    if 0<=u<=1.: S.sprite('assets/cut/s10/six_wing.png',lerp(1500,-1500,u),lerp(-60,40,u),w=2300,rot=-18+10*u,flat=1.,flatcol=(.05,.02,.13),opacity=.50,edge=0,sharp=4.,screen=True)
