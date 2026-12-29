"""The Reader, seconds 1.6 to 13 of the scene. leaves(t), cam(t) for Blender (bl_reader.py), quad(t,thing) for the film engine (scene.py). Things: things.py.
It comes, nods, takes a tree as one picks a card, reads it; the sheep; then everything in four strokes: trees, animals, houses, castle; then all of it turns to him. From CUT on, the near view: it bends to his hand, its holes show a hand, and its leaves turn edge-on and go into the row that is the arm."""
from rrig import *; from things import *
H=6.3; N=66; CUT=11.3; FOOLPIC,HANDPIC=12,13
mid=lambda o:(o['x'],o['y']-o['h']/2)
TT=(3.50,4.10,4.36,5.00,5.24,5.78); TS=(5.40,5.94,6.16,6.72,6.92,7.35)          # go, behind, lift, up, turned, home
def stroke(t0,k=1.): return tuple(t0+k*q for q in(0,.36,.46,.84,.96,1.24))
G=dict(tree=6.46,beast=7.17,house=7.88,castle=8.56); KIND=dict(flora='tree',round='tree',stone='tree',cow='beast',pig='beast',horse='beast',house='house',chapel='house',castle='castle')
TF=[stroke(G[KIND[o['n']]]+.03*i,1.08 if o['n']=='castle' else 1.) for i,o in zip((2,0,1,1,0,2,0,1,0),FAST)]; SLOT=[7,3,5,6,4,8,4,7,5]
TIME={o['n']:T for o,T in zip(ALL,[TT,TS]+TF)}
STRIPS=[9.40+.050*k for k in range(13)]; STRIP=.42          # the land itself, strip by strip, from the right toward him (scene.py draws it)
EV=[(5.04,3),(6.78,4),(7.40,7),(8.11,10),(8.82,5),(9.56,6),(10.58,FOOLPIC)]          # when a picture of holes begins to run up the row: one for each stroke
LOOK=10.26
HEAD=[(1.60,(2130,130,78)),(2.80,(985,322,35)),(3.00,(972,316,33.5)),(3.27,(880,402,32.5)),(3.42,(882,398,32.5)),(3.75,(872,318,33.5)),(4.35,(872,318,33.5)),(5.05,(1000,275,34)),(5.36,(1130,348,33)),(5.72,(1130,300,33)),(6.45,(1140,270,36)),(7.15,(1130,205,50)),(10.18,(1130,205,50)),(10.86,(1080,560,34)),(12.,(1080,560,34))]
still=lambda t:1-ease((t-10.5)/.40)          # after that nothing moves any more
# ---- the camera of the wide shot: middle of the view (px from the middle of the picture) and how near. Blender and the film engine use the same
def cam(t):
    if t>=CUT: u=ease((t-BACK)/.75); z=1.45-.45*u; k=(1/z-1/1.45)/(1-1/1.45); return -298.*(1-k),165.*(1-k),z          # near his hand while it is read, then back
    u=ease((t-10.05)/.85); z=1+.45*u; k=(1-1/z)/(1-1/1.45); return -297.*k,167.*k,z
def head(t): s=still(t); return world(*keys(t,HEAD))+s*np.array([.10*math.sin(1.7*t),0,.12*math.sin(2.3*t+1)])
def path(t):
    h0,h1,h2,h3=head(t),head(t-.14),head(t-.30),head(t-.55); far=[world(2060,-40,300),world(1900,65,190),world(1720,140,128)]; s=still(t)
    a=world(1500+60*s*math.sin(t*.9),175+10*s*math.sin(t*1.3),92); a=a*.55+.45*(far[2]*.45+h3*.55); return spline(far+[a,a*.45+h2*.55+np.array([.6,0,.5]),h1*.86+a*.14+np.array([.3,0,.25]),h0],0)
def picture(t,n):
    """what leaf n shows: old picture, new picture, how far"""
    a,b,m=n%3,n%3,0.
    for T,p in EV:
        u=t-T-n*.018
        if u<=0: break
        a,b,m=b if m else a,p,ease(u/.30); m=max(m,1e-3)
    return a,b,m
def slot(t):
    P=path(t); y=P[:,1]; w=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1)/((y[1:]+y[:-1])/2)**.55)]; q=1-ease((t-LOOK+.1)/.5)
    def f(n):
        s=1-(n+.6)/(N+.6); c=np.array([np.interp(s*w[-1],w,P[:,i]) for i in range(3)]); pulse=max(0.,math.sin(n*.215-t*3.0))**2.2*q; flash=0.
        for T,_ in EV[:-1]: u=(t-T-n*.018)/.62; flash=max(flash,math.sin(math.pi*min(1,max(0,u))))
        look=ease((t-LOOK-n*.0075)/.52); yaw=72-46*max(pulse*.8,flash)*(.35+.65*min(1,n/4.)); yaw=yaw*(1-look)+(-26-16*min(1,n/30.))*look
        return c+np.array([0,0,.20*math.sin(n*.30-t*2.6)*q*min(1,n/5.)]),yaw,3.5*math.sin(n*.42-t*2.2)*q+3.*look,-9.*look
    return f
def openness(t): return float(keys(t,[(2.35,(.14,)),(3.05,(1.,)),(4.6,(1.,)),(5.1,(.5,)),(5.6,(1.,)),(6.3,(1.,)),(7.1,(.35,)),(9.9,(.35,)),(10.7,(.30,))])[0])
def rest_yr(j,t):
    o=openness(t); k=ease((t-LOOK-.06*(4-j)*.5)/.5); nod=math.exp(-((t-3.33)/.17)**2)*11+math.exp(-((t-5.42)/.15)**2)*8; return (36-7*j)*(1-k)+(-30+3*j)*k,1.5+[3,11,21,32,44][j]*o*(1-k)+[5,7,9,12,16][j]*k+nod*(1-.10*j)
def fan(t,j):
    yaw,roll=rest_yr(j,t); k=ease((t-LOOK)/.5); piv=head(t-.05*(4-j)*still(t))+np.array([-.35-.42*j*(1+1.9*k)+1.6*k,-1.5*j-1.8,H*.40]); B=basis(yaw,roll,-8.*k); return piv-B[:,1]*H*.40,B
HOME={'maytree':4,'sheep':3}
def home(o,t):
    """where the leaf that takes o belongs: centre, yaw, roll"""
    if o['n'] in HOME: j=HOME[o['n']]; return (fan(t,j)[0],*rest_yr(j,t))
    c,yaw,roll,_=slot(t)(SLOT[FAST.index(o)]); return c-np.array([0,.06,0]),yaw,roll
def under(o):
    """the leaf lies behind the thing: the middle of its field of holes on the middle of the thing"""
    B=basis(0,o['roll']); return world(*mid(o),o['d'])+B[:,1]*H*.225
def track(t,o):
    T=TIME[o['n']]
    if t<T[0] or t>T[5]: return None
    r=o['roll']; k=o['d']/24.; c1=under(o); above=c1+basis(0,r)[:,1]*H*.66; up=c1+np.array([.8,0,3.1 if o in(TREE,SHEEP) else (mid(o)[1]-(230 if o['n']=='castle' else 285))/F*24])*k; ca,ya,ra=home(o,t)
    if t<T[1]: u=ease((t-T[0])/(T[1]-T[0])); q=ease((t-T[0]-.28*(T[1]-T[0]))/(.72*(T[1]-T[0]))); c=ca*(1-u)+(above*(1-q)+c1*q)*u; yaw=ya*(1-u); roll=ra*(1-u)+r*u
    elif t<T[2]: c,yaw,roll=c1,0.,r+1.6*math.sin((t-T[1])*9)*math.exp(-(t-T[1])*6)
    elif t<T[3]: u=ease((t-T[2])/(T[3]-T[2])); c=c1*(1-u)+up*u; yaw=0.; roll=r-math.copysign(8.,r)*math.sin(math.pi*u)
    elif t<T[4]: u=ease((t-T[3])/(T[4]-T[3])); c=up+np.array([0,0,.25*math.sin(math.pi*u)]); yaw=90*u; roll=r
    else: u=ease((t-T[4])/(T[5]-T[4])); c=up*(1-u)+ca*u; yaw=90*(1-u)+ya*u; roll=r*(1-u)+ra*u
    return c,basis(yaw,roll)
def wide(t):
    out=[]; f=slot(t)
    for i in range(N): n=N-1-i; c,yaw,roll,pit=f(n); a,b,m=picture(t,n); out.append(dict(c=c,B=basis(yaw,roll,pit),k=n%3,a=a,b=b,m=m,h=H,th=max(.022,c[1]*1.5/F)))
    for j in range(5):
        o=TREE if j==4 else SHEEP if j==3 else None; q=o and track(t,o); q0=o and track(t-.06,o); c,B=q or fan(t,j); c0,_=q0 or fan(t-.06,j); v=(c-c0)@B[:,2]/.06; a,b,m=picture(t,0)
        if j==4: a,b,m=picture(t+.06,0)
        if j==3 and 5.38<t<6.85: a,b,m=1,1,0.
        out.append(dict(c=c,B=B,k=j%3,a=a,b=b,m=m,h=H,th=.034,bend=float(np.clip(-v*.016,-.16,.16)) or .005))
    for i,o in enumerate(FAST):
        q=track(t,o)
        if q: c,B=q; c0,_=track(t-.05,o) or q; v=(c-c0)@B[:,2]/.05; out.append(dict(c=c,B=B,k=i%3,a=i%3,b=o['pic'],m=ease((t-TIME[o['n']][3]+.06)/.2),h=H,th=.034,bend=float(np.clip(-v*.010,-.14,.14)) or .005))
    return out
# ---- the near view: it bends to his hand and stays, its holes show a hand; then leaf after leaf turns edge-on and goes into the line of the arm
LEAN,READ,FOLD=.12,.62,.93; BACK=CUT+.80; OPEN=(1.42,1.30,1.23,1.16,1.09)          # seconds after the cut
def near(t):
    s=t-CUT; out=[]; ln=ease((s-LEAN)/.36)
    for j in range(17):
        k=ln*(1-min(1,j/6.)); x=905+j*(92-1.5*j)-215*k; y=610-16*j+30*math.sin(j*.35)+20*k; d=16.0+1.45*j
        yaw=-24+2.6*j; roll=13-1.0*j+5*k; e=ease((s-FOLD-.012*(16-j))/.36); u=t-CUT-READ-.02*j; m=max(1e-3,ease(u/.34)) if u>0 else 0.
        c=world(x,y,d); h=H*.92; e=e if j>4 else ease((s-OPEN[j])/.26)          # the front five stay before the hand until it can be seen whole: they only turn edge-on where they stand, the first one last
        if j<5: yaw=yaw*(1-e)-90*e
        if e>0 and j>4:          # it ends no higher than the arm is thick
            q=ease(e); c=c*(1-q)+world(1005+58*j,585+5*j,17.)*q; h=h*(1-q)+.50*q
            yaw=yaw*(1-e)+90*e; roll=roll*(1-q)-9*q
        if e<1: out.append(dict(c=c,B=basis(yaw,roll,-5*(1-e)),k=j%3,a=FOOLPIC,b=HANDPIC,m=m,h=h,th=.034))
    return out[::-1]
def leaves(t): return near(t) if t>=CUT else wide(t)
def quad(t,o,n=9):
    """the thing on its leaf: grid of picture places and how much it faces us; 'still' = still in the land; None = gone"""
    T=TIME[o['n']]
    if t<T[2]: return 'still'
    if t>=T[4]-.03: return None
    w=o['h']*o['ar']; x0,y0=o['x']-w/2,o['y']-o['h']; gx,gy=np.meshgrid(np.linspace(x0,x0+w,n),np.linspace(y0,y0+o['h'],n)); c,B=track(T[2],o); d=np.stack([(gx-960)/F,np.ones_like(gx),-(gy-540)/F],-1); nn=B[:,2]; s=(c@nn+.05)/(d@nn); L=(d*s[...,None]-c)@B
    c,B=track(t,o); return screen(L@B.T+c),float(B[:,2]@np.array([0,-1.,0]))
