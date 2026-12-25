"""s10, 0.5 to 8.5 s: six beings push out through the hole, one after the other, each alone and large. Each is the one we meet later: the tusked devil, the giant's stone hand, the angel | his face | the Form with the many arms, the pyramid of laid stones, the winged eye of the Geometer.
One being = 10 poses (1.25 s): 0 already big in the light, 1 against the edge from behind (the page swells, the edge gives), 2 squeezes, 3 is out; 3 to 7 it stands there whole, before the page and behind him and his tower, and does ONE thing; 8, 9 it goes off over us. The next one begins with the last pose of the one before."""
from world import *
from kit import tear as TR
GAP=1.125; LIFE=1.25; FC0,FC1=4.0,5.0
ON=((.5,'devil'),(1.625,'hand'),(2.75,'angel'),(5.0,'form'),(6.125,'pyramid'),(7.25,'wing')); UP=8.5
HIT=tuple(a+.125 for a,_ in ON); OUT=tuple(a+.375 for a,_ in ON)          # it strikes the edge | it is through
AMB=dict(devil=(1.16,1.0,1.08),hand=(1.08,.96,1.06),angel=(1.42,1.22,1.0),form=(1.05,.94,1.10),pyramid=(1.12,1.04,1.06),wing=(1.06,1.04,1.14))
# pose by pose, from the middle of the hole:  x  y  size  turn  squeeze(width)
W=dict(
 devil=((-130,40,470,-4,1.),(-190,0,620,4,1.),(-215,-10,680,6,.95),(-255,0,790,-3,1.04),(-262,-4,830,-6,1.),(-262,-4,836,-6,1.),(-262,-4,840,-5,1.),(-268,-2,850,-4,1.),(-430,60,1280,-10,1.),(-900,200,2100,-18,1.)),
 hand=((-110,250,520,-3,1.),(-112,235,620,3,1.),(-115,225,670,-2,.96),(-128,216,745,2,1.),(-130,214,756,0,1.),(-130,214,758,-1,1.),(-130,216,750,1,1.),(-130,218,750,2,1.),(-240,620,1400,-6,1.),(-420,1300,2300,-14,1.)),
 angel=((-110,60,500,0,1.),(-125,50,640,-4,1.),(-135,40,690,-6,.92),(-210,10,810,-5,1.03),(-225,0,850,-4,1.),(-228,-6,856,-4,1.),(-232,-12,862,-5,1.),(-240,-20,870,-6,1.),(-430,-120,1250,-18,1.),(-860,-380,1850,-30,1.)),
 form=((-70,110,560,0,1.),(-80,90,720,-2,1.),(-85,80,780,2,.93),(-95,60,890,0,1.03),(-95,56,920,0,1.),(-95,56,924,0,1.),(-95,56,928,0,1.),(-95,56,934,0,1.),(-95,60,1500,0,1.),(-95,60,2500,0,1.)),
 pyramid=((-90,30,430,-6,1.),(-130,10,560,5,1.),(-150,0,620,-4,.94),(-215,-20,760,3,1.03),(-225,-26,790,0,1.),(-225,-26,792,0,1.),(-225,-26,794,0,1.),(-228,-22,800,-4,1.),(-430,60,1150,-46,1.),(-980,330,1700,-128,1.)),
 wing=((-20,-60,820,-6,.40),(-10,-90,980,5,.46),(0,-100,1060,-3,.44),(10,-110,1500,2,.70),(10,-112,1640,0,1.),(10,-108,1640,0,.95),(10,-112,1650,0,1.),(20,-120,1660,2,.95),(330,-300,2300,14,1.),(900,-620,3300,28,.9)))
SHD=dict(devil=(60,90),hand=(70,60),angel=(60,90),form=(40,90),pyramid=(60,100),wing=(60,90)); A6='assets/cut/s10/'
def at(p):
    """the beings on screen now, the older one last (it is nearer to us): (name, pose number)"""
    return [(n,int((p-a)*8+.01)) for a,n in reversed(ON) if a-1e-6<=p<a+LIFE-1e-6]
def draw(S,n,j,p,C):
    x,y,h,ro,sq=W[n][j]; x+=C[0]; y+=C[1]; w=math.sin(j*1.9)
    if n=='devil':
        S.sprite('assets/cut/cast/sitter/torso.png',x,y+h*.17,w=h*1.02*sq,rot=ro*.4,anchor=(.5,.06),edge=0,bright=.8); S.sprite(A6+('lens_us.png' if j<5 else 'lens_us_grin.png'),x,y,h=h,sx=sq,rot=ro,anchor=(.5,.62),edge=0)
    elif n=='hand': i=(0,0,0,0,0,0,1,1,2,2)[j]; S.sprite(A6+f'six_palm{i}.png',x,y,scale=h/1750,sx=sq,rot=ro,anchor=((.55,1.),(.62,1.),(.47,1.))[i],edge=0)          # it stands open over him, five fingers; then it begins to close
    elif n=='angel': S.golden.draw(x,y+h*.42,h,t=S.T,rot=ro,edge=0,gild=.75,glint=.4,seed=62,squash=2-sq,pose=dict(wingL=(10,-8,14,-22,-4,16,-4,-20,8,-10)[j],wingR=(-10,8,-14,22,4,-16,4,20,-8,10)[j],armL=26,armR=-26,head=4*w))
    elif n=='form':
        k=h/1512*1.25; op=(26,18,14,4,0,-3,0,-3,-5,-5)[j]
        for a,s in(('L',-1),('R',1)): S.sprite(A6+f'six_arms{a}.png',x+s*230*k*sq,y+280*k,scale=k,sx=sq,rot=-s*op+1.6*math.sin(j*1.7+s),anchor=(.5+s*.117,.685),edge=0)
        S.sprite(A6+'six_form.png',x,y+280*k,scale=k,sx=sq,anchor=(.5,.685),edge=0)
    elif n=='pyramid': S.sprite(A6+'six_pyr2.png',x,y,h=h,sx=sq,rot=ro,edge=0)
    else:          # it comes with folded wings and a shut eye, spreads them, looks at him, then at us
        S.sprite(A6+'six_wing.png',x,y,scale=h/2328,sx=sq,rot=ro,anchor=(.5004,.4173),edge=0); e=('shut','shut','shut','half','him','him','us','us','us','us')[j]; S.sprite(A6+f'six_eye_{e}.png',x,y,w=h*.178,rot=ro,anchor=(.5,.5),edge=0)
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
        if j<3: light(S,body(S,n,j,p,C),n,L,j)
def swell(S,p,C,T):
    """what is still under the page lifts it"""
    if getattr(S,'cpu',0): return
    for n,j in at(p):
        if j in(1,2):
            def fig():
                with S.group(mask=T.mask,invert=True): draw(S,n,j,p,C)
            TR.bulge(S,fig,amount=(0,.55,.70)[j],height=.62,crack=(0,.10,.25)[j],thin=.5,wrinkle=.7,hatch=.25,detail=.25,seed=3.,amb=(1.25,1.2,1.15))
def mid(S,p,C,L,hm):
    """it is through: it stands before the page, behind him and his tower"""
    for n,j in at(p):
        if 3<=j<8: g=body(S,n,j,p,C); o=SHD[n]; dropsh(S,g,(o[0]*.6,o[1]*.6),.55,hm,3.2); light(S,g,n,L,j)
def over(S,p,C,L,hm,man):
    """it goes off over us, its shadow runs over him"""
    for n,j in at(p):
        if j>=8:
            g=body(S,n,j,p,C); o=SHD[n]; e=(j-5)*.42; dropsh(S,g,(o[0]*e,o[1]*e),.50,hm,3.4+.3*(j-8)); S.layer_sprite(g,o[0]*.8,o[1]*1.6,opacity=.42,flat=1.,flatcol=(.03,.015,.07),sharp=4.,screen=True,mask=man['tex']); light(S,g,n,L,j)
def give(p):
    """how much wider the hole is because one of them leans against its edge"""
    v=.0
    for a,_ in ON:
        j=int((p-a)*8+.01)
        if a<=p<a+LIFE: v=max(v,(.02,.09,.13,.15,.10,.06,.04,.03,.02,.0)[j])
    return v
def scraps(S,p,C,R):
    """bits of torn page fly from the place where it came through"""
    for i,(a,n) in enumerate(ON):
        u=p-a-.25
        if not 0<=u<.75: continue
        x,y=W[n][3][:2]; q=math.hypot(x,y)+1e-3
        if n in('hand','form','wing'): x,y=(0,-1) if n!='wing' else (1,-.5); q=math.hypot(x,y)
        dx,dy=x/q,y/q
        for k in range(8):
            r=rnd('sc%d'%i,k); r2=rnd('sd%d'%i,k); r3=rnd('se%d'%i,k); an=math.atan2(dy,dx)+(r-.5)*1.9; d=R*1.0+u*(420+700*r2); X=C[0]+math.cos(an)*d; Y=C[1]+math.sin(an)*d+560*u*u; s=(9+20*r3)*(1+1.0*u); ro=r*6+u*9*(1 if k%2 else -1); c,q_=math.cos(ro),math.sin(ro); f=.35+.65*abs(math.cos(u*11+k))
            P_=np.array([[(-1,-.6*f),(1.1,-.8*f)],[(-.8,.7*f),(.9,.5*f)]])*s; P_=np.stack([P_[...,0]*c-P_[...,1]*q_+X,P_[...,0]*q_+P_[...,1]*c+Y],-1); S.mesh('assets/cut/page/vellum.png',P_,shade=np.full((2,2),.95 if k%3 else .55))
def cross(S,p):
    """the shadow of a great wing runs over his face"""
    u=(p-FC0-.125)/.875
    if 0<=u<=1.: S.sprite(A6+'six_wing.png',lerp(1500,-1500,u),lerp(-60,40,u),w=2300,rot=-18+10*u,flat=1.,flatcol=(.05,.02,.13),opacity=.52,edge=0,sharp=3.4,screen=True)
