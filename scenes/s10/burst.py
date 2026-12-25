"""s10, 0.5 to 8.0 s: five beings push out through the hole, one after the other, each alone and large. Each is one we meet later: the tusked devil, the giant's open hand, the angel | his face | the Form with the many arms, the winged eye of the Geometer.
One being = 11 poses: 0 already half its size in the light, 1 against the edge from behind (the page swells, the edge gives), 2 to 9 (one second) it stands there large and whole, before the page, behind him and his tower; 10 it goes off over us, while the next one is seen in the light."""
from world import *
from kit import tear as TR
LIFE=1.375; FC0,FC1=4.375,5.375
ON=((.5,'devil'),(1.75,'hand'),(3.0,'angel'),(5.375,'form'),(6.625,'wing'))          # every 1.25 s
HIT=tuple(a+.125 for a,_ in ON); OUT=tuple(a+.25 for a,_ in ON)          # it strikes the edge | it is through
AMB=dict(devil=(1.16,1.0,1.08),hand=(1.08,.96,1.06),angel=(1.42,1.22,1.0),form=(1.05,.94,1.10),wing=(1.06,1.04,1.14))
# pose by pose, from the middle of the hole:  x  y  size  turn  squeeze(width)
W=dict(
 devil=((-130,20,500,-4,1.),(-195,0,670,5,.96),(-256,0,812,-3,1.03),(-262,-4,836,-6,1.),(-262,-4,838,-6,1.),(-262,-4,840,-5,1.),(-262,-4,842,-5,1.),(-262,-4,846,-5,1.),(-264,-2,850,-4,1.),(-268,0,870,-4,1.),(-640,30,1800,-14,1.)),
 hand=((-110,248,500,-4,1.),(-150,244,640,4,.96),(-190,236,756,-2,1.03),(-196,234,766,1,1.),(-196,234,768,0,1.),(-196,234,768,-1,1.),(-196,234,770,0,1.),(-196,236,772,1,1.),(-198,238,774,1,1.),(-200,246,790,2,1.),(-420,760,1700,-10,1.)),
 angel=((-70,50,520,0,1.),(-125,40,660,-5,.95),(-214,8,820,-4,1.03),(-225,0,850,-4,1.),(-227,-4,854,-4,1.),(-229,-8,858,-5,1.),(-231,-11,862,-5,1.),(-234,-14,866,-5,1.),(-238,-18,870,-6,1.),(-250,-26,890,-7,1.),(-640,-240,1600,-22,1.)),
 form=((-50,110,580,0,1.),(-80,85,750,2,.95),(-95,60,900,0,1.03),(-95,56,922,0,1.),(-95,56,924,0,1.),(-95,56,926,0,1.),(-95,56,928,0,1.),(-95,56,930,0,1.),(-95,56,934,0,1.),(-95,58,960,0,1.),(-95,60,2000,0,1.)),
 wing=((-10,-70,1180,-5,.70),(0,-95,1320,4,.70),(8,-110,1580,1,1.03),(10,-112,1640,0,1.),(10,-108,1640,0,.95),(10,-112,1644,0,1.),(10,-108,1646,0,.95),(10,-112,1650,0,1.),(12,-114,1654,0,.96),(20,-120,1690,2,1.),(520,-420,2700,18,1.)))
SHD=dict(devil=(60,90),hand=(70,60),angel=(60,90),form=(40,90),wing=(60,90)); A6='assets/cut/s10/'
def at(p):
    """the beings on screen now, the older one last (it is nearer to us): (name, pose number)"""
    return [(n,int((p-a)*8+.01)) for a,n in reversed(ON) if a-1e-6<=p<a+LIFE-1e-6]
def draw(S,n,j,p,C):
    x,y,h,ro,sq=W[n][j]; x+=C[0]; y+=C[1]; w=math.sin(j*1.9)
    if n=='devil':
        S.sprite('assets/cut/cast/sitter/torso.png',x,y+h*.17,w=h*1.02*sq,rot=ro*.4,anchor=(.5,.06),edge=0,bright=.8); S.sprite(A6+('lens_us.png' if j<6 else 'lens_us_grin.png'),x,y,h=h,sx=sq,rot=ro,anchor=(.5,.62),edge=0)
    elif n=='hand': S.sprite(A6+'six_palm0.png',x,y,scale=h/1750,sx=sq,rot=ro,anchor=(.55,1.),edge=0)          # open, five fingers, solid; its wrist is behind the tower
    elif n=='angel': S.golden.draw(x,y+h*.42,h,t=S.T,rot=ro,edge=0,gild=.75,glint=.4,seed=62,squash=2-sq,pose=dict(wingL=(10,-8,14,2,-14,-6,12,2,-14,-6,10)[j],wingR=(-10,8,-14,-2,14,6,-12,-2,14,6,-10)[j],armL=26,armR=-26,head=4*w))
    elif n=='form':
        k=h/1512*1.25; op=(22,14,4,0,-3,0,-3,0,-3,-5,-5)[j]
        for a,s in(('L',-1),('R',1)): S.sprite(A6+f'six_arms{a}.png',x+s*230*k*sq,y+280*k,scale=k,sx=sq,rot=-s*op+1.6*math.sin(j*1.7+s),anchor=(.5+s*.117,.685),edge=0)
        S.sprite(A6+'six_form.png',x,y+280*k,scale=k,sx=sq,anchor=(.5,.685),edge=0)
    else:          # its eye opens as it comes; it looks at him, then at us
        S.sprite(A6+'six_wing.png',x,y,scale=h/2328,sx=sq,rot=ro,anchor=(.5004,.4173),edge=0); e=('shut','half','him','him','him','him','us','us','us','us','us')[j]; S.sprite(A6+f'six_eye_{e}.png',x,y,w=h*.178,rot=ro,anchor=(.5,.5),edge=0)
def body(S,n,j,p,C):
    with S.group(keep=True) as g: draw(S,n,j,p,C)
    if not getattr(S,'cpu',0): g['tex'].build_mipmaps()
    return g
def light(S,g,n,L,j):
    """dusky, with the light behind it on its edges"""
    k=min(1.,.84+.05*j); a=tuple(v*k for v in AMB[n]); lit(S,g,L,amb=a,rw=10,rim=1.1,dark=.20,hem=0.,inhole=True,rr=5.)
def inside(S,p,C,L):
    """between the light and the page"""
    for n,j in at(p):
        if j<2: light(S,body(S,n,j,p,C),n,L,j)
def swell(S,p,C,T):
    """what is still under the page lifts it"""
    if getattr(S,'cpu',0): return
    for n,j in at(p):
        if j==1:
            def fig():
                with S.group(mask=T.mask,invert=True): draw(S,n,j,p,C)
            TR.bulge(S,fig,amount=.66,height=.62,crack=.18,thin=.5,wrinkle=.7,hatch=.25,detail=.25,seed=3.,amb=(1.25,1.2,1.15))
def mid(S,p,C,L,hm):
    """it is through: it stands before the page, behind him and his tower"""
    for n,j in at(p):
        if 2<=j<10: g=body(S,n,j,p,C); o=SHD[n]; dropsh(S,g,(o[0]*.6,o[1]*.6),.55,hm,3.2); light(S,g,n,L,j)
def over(S,p,C,L,hm,man):
    """it goes off over us, its shadow runs over him"""
    for n,j in at(p):
        if j>=10:
            g=body(S,n,j,p,C); o=SHD[n]; e=1.5; dropsh(S,g,(o[0]*e,o[1]*e),.50,hm,3.6); S.layer_sprite(g,o[0]*.8,o[1]*1.6,opacity=.42,flat=1.,flatcol=(.03,.015,.07),sharp=4.,screen=True,mask=man['tex']); light(S,g,n,L,j)
def give(p):
    """how much wider the hole is because one of them leans against its edge"""
    v=.0
    for a,_ in ON:
        j=int((p-a)*8+.01)
        if a<=p<a+LIFE: v=max(v,(.02,.11,.15,.10,.06,.04,.03,.02,.01,.0,.0)[j])
    return v
def scraps(S,p,C,R):
    """bits of torn page fly from the place where it came through"""
    for i,(a,n) in enumerate(ON):
        u=p-a-.125
        if not 0<=u<.75: continue
        x,y=W[n][2][:2]; q=math.hypot(x,y)+1e-3
        if n in('hand','form','wing'): x,y=(0,-1) if n!='wing' else (1,-.5); q=math.hypot(x,y)
        dx,dy=x/q,y/q
        for k in range(8):
            r=rnd('sc%d'%i,k); r2=rnd('sd%d'%i,k); r3=rnd('se%d'%i,k); an=math.atan2(dy,dx)+(r-.5)*1.9; d=R*1.0+u*(420+700*r2); X=C[0]+math.cos(an)*d; Y=C[1]+math.sin(an)*d+560*u*u; s=(9+20*r3)*(1+1.0*u); ro=r*6+u*9*(1 if k%2 else -1); c,q_=math.cos(ro),math.sin(ro); f=.35+.65*abs(math.cos(u*11+k))
            P_=np.array([[(-1,-.6*f),(1.1,-.8*f)],[(-.8,.7*f),(.9,.5*f)]])*s; P_=np.stack([P_[...,0]*c-P_[...,1]*q_+X,P_[...,0]*q_+P_[...,1]*c+Y],-1); S.mesh('assets/cut/page/vellum.png',P_,shade=np.full((2,2),.95 if k%3 else .55))
def cross(S,p):
    """the shadow of a great wing runs over his face"""
    u=(p-FC0-.125)/.875
    if 0<=u<=1.: S.sprite(A6+'six_wing.png',lerp(1500,-1500,u),lerp(-60,40,u),w=2300,rot=-18+10*u,flat=1.,flatcol=(.05,.02,.13),opacity=.52,edge=0,sharp=3.4,screen=True)
