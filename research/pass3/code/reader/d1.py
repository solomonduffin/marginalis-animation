"""Design 1, the Volvelle: the row ends in a nest of open knotted discs. When it looks, their middles fall into line and you can see through all of them."""
from rrig import *
DISCS=1; N=80
P=spline([world(1960,20,300),world(1830,95,190),world(1620,165,125),world(1360,205,84),world(1160,250,60),world(1000,300,46)],0)
def leaves(t):
    out=[]; y=P[:,1]; w=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1)/((y[1:]+y[:-1])/2)**.55)]
    for i in range(N):
        s=(i+.5)/N; c=np.array([np.interp(s*w[-1],w,P[:,q]) for q in range(3)]); ph=(N-i)*.30-t*3.2; pulse=max(0.,math.sin(ph))**3
        out.append(dict(c=c+np.array([0,0,.18*math.sin(i*.23-t*2)]),B=basis(72-52*pulse,4*math.sin(i*.5+t)),k=i%3,a=(5,3,7,4,10,6,9,8)[(N-i)%8],b=0,m=0.,th=max(.02,c[1]*1.5/F)))
    tgt=world(690,560,29.); st=P[-1]+np.array([-1.2,-1.,-.1]); ax=tgt-st; ax/=np.linalg.norm(ax)
    f=np.array([ax[0]*.8,-.62,ax[2]*.9]); f/=np.linalg.norm(f); u=np.array([0,0,1.])-f*f[2]; u/=np.linalg.norm(u); r=np.cross(u,f); B=np.stack([r,u,f],1)
    for j,(q,R) in enumerate([(0,3.0),(.13,2.55),(.27,2.1),(.42,1.7),(.58,1.35),(.75,1.0)]):
        a=.3*j+t*(.5 if j%2 else -.4); C=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]]); out.append(dict(c=st*(1-q)+tgt*q+np.array([0,-1.2*q,0]),B=B@C,disc=j%3,k=0,h=R,th=.05))
    return out
