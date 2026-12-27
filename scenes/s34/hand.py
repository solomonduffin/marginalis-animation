"""one hand with real proportions, any pose. Local: wrist at the origin, fingers up (+z), palm towards us (-y), thumb at -x (his LEFT hand seen from the palm... mirror x for the other). Unit: palm width about 1, length wrist to middle tip about 2.35."""
import numpy as np; from geo import *
# root x,y,z ; lengths ; radius ; natural fan (deg)
FN=dict(index=((-.36,.0,1.02),(.48,.32,.26),.126,-5.6),middle=((-.115,-.02,1.09),(.56,.37,.28),.132,-1.5),ring=((.125,-.005,1.05),(.52,.35,.27),.124,4),small=((.345,.03,.95),(.46,.31,.25),.110,11))
TAPER=(1.10,1.0,.86,.74)        # thickness of a finger at its root, middle joint, last joint, tip
def rotx(a): c,s=np.cos(a),np.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def roty(a): c,s=np.cos(a),np.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rotz(a): c,s=np.cos(a),np.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
POSE=dict(open=dict(curl=[(6,8,5),(2,6,4),(5,9,6),(9,12,8)],fan=1.15,thumb=(38,14,10)),
 relaxed=dict(curl=[(18,28,16),(26,34,20),(32,38,22),(36,40,24)],fan=.7,thumb=(26,22,18)),
 fist=dict(curl=[(78,88,50),(82,92,52),(84,92,52),(84,88,50)],fan=.2,thumb=(20,62,46)),
 point=dict(curl=[(4,6,4),(74,88,50),(80,90,52),(82,88,50)],fan=.3,thumb=(24,48,36)),
 feel=dict(curl=[(4,14,10),(0,8,6),(6,14,10),(12,22,14)],fan=1.55,thumb=(48,12,8)))
def bones(pose,only=None):
    """[(name, joint positions 4x3, radii 4, frame)]"""
    q=POSE[pose] if isinstance(pose,str) else pose; out=[]
    for (n,(o,L,r,fan)),cu in zip(FN.items(),q['curl']):
        R=roty(np.radians(fan*q['fan'])); p=np.array(o,float); J=[p]; Rs=[]
        for l,a in zip(L,cu): R=R@rotx(np.radians(a)); Rs.append(R); p=p+R@np.array([0,0,l]); J.append(p)
        out.append((n,np.array(J),tuple(r*q for q in TAPER),Rs))
    sp_,b1,b2=q['thumb']; R=roty(np.radians(-sp_))@rotz(np.radians(-58))@rotx(np.radians(16)); p=np.array([-.24,-.08,.24+q.get('tup',0)]); J=[p]; Rs=[]; tl=q.get('tlen',1.)
    for l,a in zip((.50*tl,.42*tl,.33*tl),(0,b1,b2)): R=R@rotx(np.radians(a)); Rs.append(R); p=p+R@np.array([0,0,l]); J.append(p)
    out.append(('thumb',np.array(J),(.20,.160,.146,.118),Rs)); return out
def sdf(P,pose,wrist=.9,detail=1.):
    x,y,z=P; d=None; B=bones(pose)
    for a,b,r1,r2 in(((-.24,.02,.30),(-.35,.03,.98),.17,.150),((-.08,.03,.25),(-.115,.02,1.05),.185,.158),((.09,.03,.25),(.12,.03,1.0),.18,.150),((.22,.03,.28),(.33,.05,.90),.165,.128)): c=cap(P,a,b,r1,r2); d=c if d is None else smin(d,c,.12)
    d=smin(d,cap(P,(.02,.04,.30),(.02,.06,-wrist),.215,.215),.16); d=smin(d,cap(P,(-.10,.05,.10),(-.10,.07,-wrist),.17,.18),.12); d=smin(d,cap(P,(.12,.05,.10),(.12,.07,-wrist),.17,.18),.12)
    d=smin(d,sph(P,(.17,.16,-.16),.115),.10)                                                                      # the knob of the wrist
    d=smin(d,cap(P,(0,.06,-1.1),(0,.08,-3.4),.27,.36),.25)                                                      # the forearm swells
    d=smin(d,ell(P,(-.25,-.12,.48),(.19,.15,.33)),.12); d=smin(d,ell(P,(.25,-.09,.45),(.14,.12,.36)),.12)       # the two pads of the palm
    for i,X in enumerate((-.24,0,.23)): d=smin(d,ell(P,(X,-.10,.93),(.14,.085,.11)),.07)                        # pads under the fingers
    d=d+.05*np.exp(-(((x+.01)/.17)**2+((z-.66)/.26)**2))*(y<0)                                                   # the hollow
    if detail:                                                                                                     # tendons and veins on the back
        for (n,(o,L,r,f)) in FN.items(): t=np.clip((z-.25)/(o[2]-.25),0,1); xx=.02+(o[0]-.02)*t; d=d-.030*detail*np.exp(-((x-xx)/.036)**2)*sm(.02,.12,y)*sm(.25,.6,z)*sm(1.15,1.0,z)
    for n,J,r,Rs in B:
        g=None
        for k in range(3):                                                                                         # bones: each limb is a little slimmer in its middle than at its joints
            a,b=J[k],J[k+1]; u=b-a; L_=float(np.linalg.norm(u)); u=u/L_; w=[P[i]-a[i] for i in range(3)]; tt=np.clip(sum(w[i]*u[i] for i in range(3))/L_,0,1); dd=np.sqrt(sum((w[i]-u[i]*L_*tt)**2 for i in range(3)))
            c=dd-((r[k]+(r[k+1]-r[k])*tt)*(1-(.055 if k<2 else .0)*np.sin(np.pi*tt)**1.4)); g=c if g is None else smin(g,c,.022)
            pal=Rs[k]@np.array([0,-1,0]); m=(a+b)/2+pal*r[k]*.46; g=smin(g,sph(P,m,r[k]*.60),.05)                 # soft pad, on the palm side only
            if k:                                                                                                   # joint: broad, flat, higher on the back
                R=(Rs[k-1]+Rs[k])/2; q=[sum((P[i]-(a-pal*r[k]*.10)[i])*R[i,j] for i in range(3)) for j in range(3)]; e=(r[k]*1.02,r[k]*1.01,r[k]*.98); h=np.sqrt(sum((q[j]/e[j])**2 for j in range(3))); g=smin(g,(h-1)*r[k],.035)
        if n!='thumb': g=smin(g,sph(P,J[0]+np.array([0,.060,0]),r[0]*1.10),.05)
        if detail:
            # folds: a groove across the palm side of every joint, small rings on the back
            for k in(1,2):
                nrm=(J[k]-J[k-1])/np.linalg.norm(J[k]-J[k-1]); s=sum((P[i]-J[k][i])*nrm[i] for i in range(3)); near=sph(P,J[k],r[k]*1.45)<0; pal=(Rs[k-1]+Rs[k])@np.array([0,-1,0])/2; side=sum((P[i]-J[k][i])*pal[i] for i in range(3))
                g=g+near*detail*(.020*np.exp(-(s/.016)**2)*(side>0)+.011*np.exp(-((np.abs(s)-.035)/.012)**2)*(side<0)+.012*np.exp(-(s/.012)**2)*(side<0))
            # nail: a flat place with an edge
            R=Rs[2]; tip=J[3]; q=[sum((P[i]-tip[i])*R[i,j] for i in range(3)) for j in range(3)]; rn=r[3]
            e=np.sqrt((q[0]/(rn*.74))**2+((q[2]+rn*.10)/(rn*1.02))**2); on=(q[1]>0)
            low=sm(.75,.05,q[2]/rn); g=g+detail*sm(0,.35*rn,q[1])*(.016*np.exp(-((e-1.03)/.09)**2)*low-.010*sm(1.0,.90,e))
        d=smin(d,g,.065 if n!='thumb' else .12)
    return d
def paint(size=1800,pose='open',lo=(-1.45,-1.0),hi=(1.05,2.55),seed=3,skin=(226,172,132),backline=1.):
    """two pictures (palm, back) in x,z: the painted flesh with its drawn lines"""
    import cv2; W=size; H=round(size*(hi[1]-lo[1])/(hi[0]-lo[0])); k=W/(hi[0]-lo[0]); S=lambda p:(int((p[0]-lo[0])*k*16),int((hi[1]-p[1])*k*16)); rng=np.random.default_rng(seed); B=bones(pose); out=[]
    n=nd.zoom(rng.normal(size=(H//40+3,W//40+3)),40,order=3)[:H,:W]*.6+nd.zoom(rng.normal(size=(H//9+3,W//9+3)),9,order=1)[:H,:W]*.35
    for side in('palm','back'):
        A=np.full((H,W,3),skin,np.float32); Y,X=np.mgrid[:H,:W]; X=X/k+lo[0]; Z=hi[1]-Y/k
        warm=np.zeros((H,W),np.float32)
        for nme,J,r,Rs in B:
            for j,amp in((3,.9),(2,.35),(1,.45)): warm+=amp*np.exp(-((X-J[j][0])**2+(Z-J[j][2])**2)/(r[j]*1.15)**2)
        warm+=.6*np.exp(-((X+.3)**2+(Z-.42)**2)/.09)+.45*np.exp(-((X-.32)**2+(Z-.4)**2)/.08)
        A+=warm[...,None]*np.array([4,-34,-34.]); A+=n[...,None]*np.array([9,8,7.])
        L=np.zeros((H,W),np.float32)
        def line(P,w,a=1.,taper=True):
            nonlocal L
            P=np.asarray(P,float); t=np.linspace(0,1,60); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; d/=d[-1]
            from scipy.interpolate import PchipInterpolator as I; q=np.stack([I(d,P[:,0])(t),I(d,P[:,1])(t)],1); q+=nd.gaussian_filter1d(rng.normal(size=q.shape),4,axis=0)*.010; m=np.zeros((H,W),np.uint8)
            for i in range(59): ww=w*(np.sin(np.pi*(i+.5)/59)**.5 if taper else 1); cv2.line(m,S(q[i]),S(q[i+1]),255,max(1,int(round(ww*k))),cv2.LINE_AA,4)
            L=np.maximum(L,m/255.*a)
        for nme,J,r,Rs in B:
            for j in(1,2):
                ax=(J[j]-J[j-1])[[0,2]]; ax/=np.linalg.norm(ax)+1e-9; px=np.array([ax[1],-ax[0]]); c=J[j][[0,2]]; R_=r[j]*.86
                if side=='palm':
                    for off,a in((-.018,1.),(.020,.75)): line([c+px*R_*s+ax*(off-.030*(1-s*s)) for s in(-1,-.5,0,.5,1)],.013,a)
                else:
                    for off,a,wd in((0,.9,.7),(.045,.6,.6),(-.045,.6,.6)): line([c+px*R_*wd*s+ax*(off+np.sign(off)*.02*(1-s*s)) for s in(-1,-.5,0,.5,1)],.010,a*backline)
            if side=='palm' and nme!='thumb':
                c=J[0][[0,2]]+np.array([0,.03]); line([c+np.array([s*r[0]*1.0,.03-.035*(1-s*s)]) for s in(-1,0,1)],.012,.8)
            if side=='back':                                                                                   # the nail, drawn where the carved nail really is
                Rn=Rs[2]; rn=r[3]
                on=lambda u,v:(J[3]+Rn@np.array([u*rn,np.sqrt(max(0.,1-min(1.,u*u+max(v,0)**2)))*rn,v*rn]))[[0,2]]
                th=np.linspace(-np.pi,np.pi,60); E=np.array([on(np.sin(t)*.74,-.10-np.cos(t)*1.02) for t in th]); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array([S(e) for e in E])],255,cv2.LINE_AA,4); m=nd.gaussian_filter(m/255.,2)[...,None]
                if (Rn@np.array([0,1.,0]))[1]>.25: 
                    A=A*(1-m*.8)+np.array([240,206,182.])*m*.8; lu=on(0,-.85); A+=np.exp(-((X-lu[0])**2+(Z-lu[1])**2)/(rn*.42)**2)[...,None]*m*np.array([10,24,28.]); line(E[7:-7],.0095,.9,True); fe=[on(q,.62-.30*q*q) for q in np.linspace(-.6,.6,9)]; line(fe,.008,.40)
        if side=='palm':
            line([(-.40,.86),(-.22,.80),(-.10,.62),(-.06,.36),(-.10,.18)],.018,.95); line([(-.42,.82),(-.12,.70),(.14,.56),(.30,.50)],.015,.85); line([(.44,.74),(.20,.72),(-.02,.82),(-.12,.96)],.016,.9); line([(.02,.26),(.05,.46),(.06,.62)],.010,.5)
            for z0 in(.02,-.06): line([(-.24,z0+.03),(0,z0),(.26,z0+.03)],.012,.8)
        else:
            line([(-.2,.35),(-.08,.55),(-.12,.8)],.012,.35); line([(.1,.3),(.06,.55),(.16,.78)],.012,.35)
        L=nd.gaussian_filter(L,k*.0016); soft=nd.gaussian_filter(L,k*.022)
        A=A*(1-soft[...,None]*.55)+np.array([176,92,62.])*soft[...,None]*.55; A=A*(1-L[...,None]*.80)+np.array([92,42,26.])*L[...,None]*.80
        out.append(A.clip(0,255).astype(np.uint8))
    return out
