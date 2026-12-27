"""The Reader, seconds 0 to 12.2 of the scene. leaves(t) for Blender (bl_reader.py), quad(t,thing) for the film engine (scene.py). Things: things.py.
It comes, nods, takes a tree as one picks a card, reads it; the sheep; then everything, always in order; then all of it turns to him. From CUT on: the near view, it looks at his hand and goes to pieces."""
from rrig import *; from things import *
H=6.3; N=66; CUT=11.0; FOOLPIC=12
mid=lambda o:(o['x'],o['y']-o['h']/2)
TT=(3.10,3.72,3.98,4.62,4.86,5.40); TS=(5.02,5.58,5.80,6.36,6.56,7.05)          # go, behind, lift, up, turned, home
def fast(t0,k=1.): return tuple(t0+k*q for q in(0,.42,.56,1.04,1.22,1.60))
START=(6.10,6.32,6.54,6.92,7.08,7.26,7.62,7.82,8.10); TF=[fast(a,1.25 if o['n']=='castle' else 1.) for a,o in zip(START,FAST)]; SLOT=[5,9,14,8,4,17,12,20,10]
TIME={o['n']:T for o,T in zip(ALL,[TT,TS]+TF)}
STRIPS=[8.62+.052*k for k in range(13)]          # the land itself, strip by strip, from the right toward him (scene.py draws it)
EV=[(4.66,3),(6.42,4)]+[(T[4]-.10,o['pic']) for o,T in zip(FAST,TF)]+[(10.02,FOOLPIC)]          # when a picture of holes begins to run up the row
LOOK=9.42
HEAD=[(1.15,(2130,130,78)),(2.35,(985,322,35)),(2.55,(972,316,33.5)),(2.82,(880,402,32.5)),(3.02,(882,398,32.5)),(3.35,(872,318,33.5)),(3.95,(872,318,33.5)),(4.70,(1000,285,34)),(5.02,(1160,352,33)),(5.35,(1160,318,33)),(6.2,(1150,312,33)),(7.1,(1010,288,34)),(8.6,(1000,280,34)),(9.25,(930,290,34)),(9.98,(735,322,29.5)),(12.,(735,322,29.5))]
still=lambda t:1-ease((t-9.7)/.45)          # after that nothing moves any more
def head(t): s=still(t); return world(*keys(t,HEAD))+s*np.array([.10*math.sin(1.7*t),0,.12*math.sin(2.3*t+1)])
def path(t):
    h0,h1,h2,h3=head(t),head(t-.14),head(t-.30),head(t-.55); far=[world(2060,-40,300),world(1900,65,190),world(1720,140,128)]; s=still(t)
    a=world(1500+60*s*math.sin(t*.9),175+10*s*math.sin(t*1.3),92); a=a*.55+.45*(far[2]*.45+h3*.55); return spline(far+[a,a*.45+h2*.55+np.array([.6,0,.5]),h1*.86+a*.14+np.array([.3,0,.25]),h0],0)
def picture(t,n):
    """what leaf n shows: old picture, new picture, how far"""
    a,b,m=n%3,n%3,0.
    for T,p in EV:
        u=t-T-n*.024
        if u<=0: break
        a,b,m=b if m else a,p,ease(u/.32); m=max(m,1e-3)
    return a,b,m
def slot(t):
    P=path(t); y=P[:,1]; w=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1)/((y[1:]+y[:-1])/2)**.55)]; q=1-ease((t-LOOK+.1)/.5)
    def f(n):
        s=1-(n+.6)/(N+.6); c=np.array([np.interp(s*w[-1],w,P[:,i]) for i in range(3)]); pulse=max(0.,math.sin(n*.215-t*3.0))**2.2*q; flash=0.
        for T,_ in EV[:-1]: u=(t-T-n*.024)/.62; flash=max(flash,math.sin(math.pi*min(1,max(0,u))))
        look=ease((t-LOOK-n*.0075)/.52); yaw=72-46*max(pulse*.8,flash)*(.35+.65*min(1,n/4.)); yaw=yaw*(1-look)+(-26-16*min(1,n/30.))*look
        return c+np.array([0,0,.20*math.sin(n*.30-t*2.6)*q*min(1,n/5.)]),yaw,3.5*math.sin(n*.42-t*2.2)*q+3.*look,-9.*look
    return f
def openness(t): return float(keys(t,[(1.9,(.14,)),(2.6,(1.,)),(4.2,(1.,)),(4.7,(.5,)),(5.2,(1.,)),(6.3,(1.,)),(6.9,(.55,)),(9.3,(.45,)),(10.,(.92,))])[0])
def rest_yr(j,t):
    o=openness(t); k=ease((t-LOOK-.06*(4-j)*.5)/.5); nod=math.exp(-((t-2.88)/.17)**2)*9+math.exp(-((t-5.02)/.15)**2)*7; return (36-7*j)*(1-k)+(-34+4*j)*k,1.5+[3,11,21,32,44][j]*o+nod*(1-.10*j)
def fan(t,j): yaw,roll=rest_yr(j,t); k=ease((t-LOOK)/.5); piv=head(t-.05*(4-j)*still(t))+np.array([-.35-.42*j,-1.5*j-1.8,H*.40]); B=basis(yaw,roll,-8.*k); return piv-B[:,1]*H*.40,B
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
    r=o['roll']; k=o['d']/24.; c1=under(o); above=c1+basis(0,r)[:,1]*H*.66; up=c1+np.array([.8,0,3.1])*k; ca,ya,ra=home(o,t)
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
        if j==3 and 5.0<t<6.5: a,b,m=1,1,0.
        out.append(dict(c=c,B=B,k=j%3,a=a,b=b,m=m,h=H,th=.034,bend=float(np.clip(-v*.016,-.16,.16)) or .005))
    for i,o in enumerate(FAST):
        q=track(t,o)
        if q: c,B=q; c0,_=track(t-.05,o) or q; v=(c-c0)@B[:,2]/.05; out.append(dict(c=c,B=B,k=i%3,a=i%3,b=o['pic'],m=ease((t-TIME[o['n']][3])/.2),h=H,th=.034,bend=float(np.clip(-v*.010,-.14,.14)) or .005))
    return out
# ---- the near view: it bends to his hand, tips, and comes apart
def near(t):
    s=t-CUT; out=[]; ko=ease((s-.62)/.34)
    for j in range(17):
        g=ease((s+.35-.012*j)/.62); nod=math.exp(-((s-.62)/.16)**2); far=min(1,j/7.); x=870+j*(92-1.5*j)+(1-g)*900-46*nod*(1-far); y=640-16*j+30*math.sin(j*.35)+26*nod*(1-far); d=15.5+1.45*j
        c=world(x,y,d); yaw=-38+3.4*j; roll=20-1.5*j+7*nod*(1-far); e=ease((s-.80-.012*(17-j))/.46); c=c+np.array([(9+.7*j),0,(1.6 if j%2 else -1.2)])*e; a,b,m=FOOLPIC,FOOLPIC,0.
        if e<1: out.append(dict(c=c,B=basis(yaw+80*e*(1 if j%2 else -1),roll+25*e*(1 if j%3 else -1),-6),k=j%3,a=a,b=b,m=m,h=H*.92,th=.034))
    return out[::-1]
def leaves(t): return near(t) if t>=CUT else wide(t)
def quad(t,o,n=9):
    """the thing on its leaf: grid of picture places and how much it faces us; 'still' = still in the land; None = gone"""
    T=TIME[o['n']]
    if t<T[2]: return 'still'
    if t>=T[4]-.03: return None
    w=o['h']*o['ar']; x0,y0=o['x']-w/2,o['y']-o['h']; gx,gy=np.meshgrid(np.linspace(x0,x0+w,n),np.linspace(y0,y0+o['h'],n)); c,B=track(T[2],o); d=np.stack([(gx-960)/F,np.ones_like(gx),-(gy-540)/F],-1); nn=B[:,2]; s=(c@nn+.05)/(d@nn); L=(d*s[...,None]-c)@B
    c,B=track(t,o); return screen(L@B.T+c),float(B[:,2]@np.array([0,-1.,0]))
