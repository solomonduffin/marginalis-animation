"""Design 2, the Quire: tall leaves of a book without a book; the front ones hang open like a hand of cards.
Six seconds: it comes, opens over the tree, slides one leaf behind it, lifts it out, turns the leaf; the tree runs up the row as a picture of holes; then the sheep; then it stops and all of it looks at us."""
from rrig import *
H=6.3; N=66; STILL=0; PIC=dict(tree=3,sheep=4)
TREE=dict(x=660.,y=812.,h=285.,ar=332/283.); SHEEP=dict(x=1150.,y=880.,h=122.,ar=466/302.)          # feet on the picture, 1920 x 1080
mid=lambda o:(o['x'],o['y']-o['h']/2)
HEAD=[(0,(1560,235,64)),(.95,(840,330,35)),(1.35,(735,398,33.5)),(1.8,(745,318,33.5)),(2.35,(740,318,33.5)),(3.1,(880,285,34)),(3.7,(1130,322,33)),(4.35,(1130,318,33)),(5.1,(890,352,34.5)),(6,(872,360,34.5))]
def head(t): return world(*keys(t,HEAD))+np.array([.10*math.sin(1.7*t),0,.12*math.sin(2.3*t+1)])
def path(t):
    h0,h1,h2,h3=head(t),head(t-.14),head(t-.30),head(t-.55); far=[world(2060,-40,300),world(1900,65,190),world(1720,140,128)]
    k=(h3[0]+2.)/10.; a=world(1500+60*math.sin(t*.9),185+10*math.sin(t*1.3),92); a=a*.55+.45*(far[2]*.45+h3*.55); return spline(far+[a,a*.45+h2*.55+np.array([.6,0,.5]),h1*.86+a*.14+np.array([.3,0,.25]),h0],0)
def row(t):
    """the row behind the front: equal steps on the picture; a wave of turning runs from the front to the far end"""
    P=path(t); y=P[:,1]; w=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1)/((y[1:]+y[:-1])/2)**.55)]; out=[]; W1=w[-1]; fl=0.
    for i in range(N):
        n=N-1-i                                   # n = 0 next to the front
        s=1-(n+.6)/(N+.6); c=np.array([np.interp(s*W1,w,P[:,q]) for q in range(3)])
        ph=n*.215-t*3.0; pulse=max(0.,math.sin(ph))**2.2; quiet=1-ease((t-5.0)/.5); pulse*=quiet
        a=n%3; b=PIC['tree'] if t<4.6 else PIC['sheep']; m=0.; t0,t1=3.0+n*.030,3.0+n*.030+.34; m=ease((t-t0)/(t1-t0))
        if t>=4.72+n*.030-.0: a,b,m=PIC['tree'],PIC['sheep'],ease((t-4.72-n*.030)/.34)
        elif t>4.6: a,b,m=n%3,PIC['tree'],m
        if t<3.: a,b,m=n%3,PIC['tree'],0.
        flash=0.
        for T0 in(3.0,4.72): u=(t-T0-n*.030)/.75; flash=max(flash,math.sin(math.pi*min(1,max(0,u)))**1.)     # the leaf shows its face while the picture passes
        look=ease((t-5.15-n*.004)/.45)
        yaw=72-46*max(pulse*.8,flash)*(.35+.65*min(1,n/4.)); yaw=yaw*(1-look)+ (24+22*min(1,n/40.))*look
        c=c+np.array([0,0,(.20*math.sin(n*.30-t*2.6)*quiet)*min(1,n/5.)]); out.append(dict(c=c,B=basis(yaw,3.5*math.sin(n*.42-t*2.2)*quiet),k=n%3,a=a,b=b,m=m,h=H,th=max(.022,c[1]*1.5/F),bend=0.))
    if STILL:
        for n,q in enumerate(out[::-1]): q.update(a=(5,3,7,4,10,6,9,8)[(n+1)%8],b=0,m=0.); q['B']=basis(30+10*min(1,n/12.)+20*math.sin(n*.5)*min(1,n/10.),0) if n>3 else q['B']
    return out
def lower(o,y,roll,dyaw=0.):
    """centre of a leaf at depth y whose field of holes lies behind the thing o"""
    B=basis(dyaw,roll); p=world(*mid(o),y); return p+B[:,1]*H*.225,B
def track(t,o,T,j,h):
    """the leaf that reaches: T = go, behind, lift, up, turned. returns c,B or None when it is with the others"""
    rest_c,rest_B=fan(t,j,h); 
    if t<T[0] or t>T[5]: return None
    y=24.6; r=7. if o is TREE else -5.; c1,_=lower(o,y,r); above=c1+basis(0,r)[:,1]*H*.62; up=c1+np.array([.8,.0,3.1])
    ca,ya,ra=rest_c,rest_yr(j,t)[0],rest_yr(j,t)[1]
    if t<T[1]: u=ease((t-T[0])/(T[1]-T[0])); c=ca*(1-u)+above*u if u<1 else above; yaw=ya*(1-u); roll=ra*(1-u)+r*u; q=ease((t-T[0]-.18)/(T[1]-T[0]-.18)); c=ca*(1-u)+(above*(1-q)+c1*q)*u
    elif t<T[2]: c,yaw,roll=c1,0.,r+1.6*math.sin((t-T[1])*9)*math.exp(-(t-T[1])*6)
    elif t<T[3]: u=ease((t-T[2])/(T[3]-T[2])); c=c1*(1-u)+up*u; yaw=0.; roll=r+(-13.)*math.sin(math.pi*u)*.6
    elif t<T[4]: u=ease((t-T[3])/(T[4]-T[3])); c=up+np.array([0,0,.25*math.sin(math.pi*u)]); yaw=90*u; roll=r
    else: u=ease((t-T[4])/(T[5]-T[4])); c=up*(1-u)+rest_c*u; yaw=90*(1-u)+rest_yr(j,t)[0]*u; roll=r*(1-u)+rest_yr(j,t)[1]*u
    return c,basis(yaw,roll)
def openness(t): return float(keys(t,[(0,(.12,)),(.75,(.18,)),(1.35,(1.,)),(2.5,(1.,)),(3.0,(.55,)),(3.5,(1.,)),(4.4,(1.,)),(5.1,(.35,)),(5.6,(.85,))])[0])
def rest_yr(j,t):
    o=openness(t); look=ease((t-5.15)/.45); return (36-7*j)*(1-.6*look),(1.5+[3,11,21,32,44][j]*o)*(1.)
def fan(t,j,h):
    o=openness(t); yaw,roll=rest_yr(j,t); piv=head(t-.05*(4-j))+np.array([-.35-.42*j,-1.5*j-1.8,H*.40]); B=basis(yaw,roll); return piv-B[:,1]*H*.40,B
T1=(1.38,2.0,2.30,2.88,3.10,3.62); T2=(3.28,3.86,4.10,4.64,4.84,5.34)
def reach(t,h):
    for o,T,j in((TREE,T1,4),(SHEEP,T2,3)):
        q=track(t,o,T,j,h)
        if q: yield j,q
def leaves(t):
    out=row(t); h=head(t); R=dict(reach(t,h))
    for j in range(5):
        c,B=R.get(j) or fan(t,j,h); c0,_=R.get(j) or fan(t,j,h); q=dict(reach(t-.06,h)).get(j) or fan(t-.06,j,h); vel=(c-q[0])@B[:,2]/.06; m=0.; a=j%3; b=3
        if j==4: m=ease((t-2.95)/.25)
        else: m=ease((t-3.0+.02*j)/.3) if t<4.6 else 1.
        if t>4.55: a,b,m=3,4,ease((t-4.66)/.28)
        if j==3 and t<4.6: m=m*(1-ease((t-3.35)/.3))
        if STILL: a,b,m=(5,10,9,4,0)[j],0,0.
        out.append(dict(c=c,B=B,k=j%3,a=a,b=b,m=m,h=H,th=.034,bend=float(np.clip(-vel*.018,-.16,.16)) or .005))
    return out
# ---- things that ride on a leaf
def quad(t,o,n=9):
    """grid of picture positions of the thing, on the leaf that carries it; None when it is still (or no longer) there"""
    T,j=(T1,4) if o is TREE else (T2,3)
    if t<T[2]: return 'still'
    if t>=T[4]-.03: return None
    w=o['h']*o['ar']; x0,y0=o['x']-w/2,o['y']-o['h']; gx,gy=np.meshgrid(np.linspace(x0,x0+w,n),np.linspace(y0,y0+o['h'],n)); c,B=track(T[2],o,T,j,0); d=np.stack([(gx-960)/F,np.ones_like(gx),-(gy-540)/F],-1); nn=B[:,2]; s=(c@nn+.05)/(d@nn); X=d*s[...,None]-c; L=X@B
    c,B=track(t,o,T,j,0); return screen(L@B.T+c),float(B[:,2]@np.array([0,-1.,0]))
