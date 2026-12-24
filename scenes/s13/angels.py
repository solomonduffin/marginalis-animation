"""Golden angels in rings. Parts come from build/parts.py. An angel is about 1400 units tall in its own space, neck base at (0,0), feet at +y."""
import json,math,numpy as np
from kit import *
D='assets/cut/s13/parts/'
def T(x,y): return np.array([[1,0,x],[0,1,y],[0,0,1.]])
def R(a): a=math.radians(a); c,s=math.cos(a),math.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1.]])
def Z(sx,sy=None): return np.array([[sx,0,0],[0,sx if sy is None else sy,0],[0,0,1.]])
def ap(M,x,y): v=M@np.array([x,y,1.]); return float(v[0]),float(v[1])
# head, mirrored, halo, bodice, skirt, sleeve, wing, body tint
LOOK=[('h_wreath',0,'halo_s','d','skirt_d','d','wing_m',(1.1,1.06,1.)),   # 0: the little one
 ('h_red',0,'halo_s','g','skirt_d','d','wing_s',(1.04,1,.95)),('h_green_l',0,'halo_s','g','skirt_r','g','wing_m',(1.05,.97,.92)),('h_m3',1,'halo_m','d','skirt_r','d','wing_s',(1,.98,.95)),
 ('h_sing',0,'halo_s','g','skirt_h','g','wing_m',(1,1,1)),('h_m1',0,'halo_m','g','skirt_h','g','wing_s',(1,1,1)),('h_m2',0,'halo_m','g','skirt_g','g','wing_s',(1.03,.97,.9)),
 ('h_green_r',0,'halo_s','d','skirt_h','d','wing_m',(1,1,1)),('h_m1',1,'halo_m','g','skirt_r','g','wing_s',(1.05,1,.95)),('h_gold_l',0,'halo_s','d','skirt_d','d','wing_m',(1.08,1.04,1)),
 ('h_sing',1,'halo_s','g','skirt_r','d','wing_m',(1,.97,.94)),('h_m3',0,'halo_m','g','skirt_r','d','wing_s',(1,1,1))]
class Angels:
    def __init__(s,S):
        s.S=S; s.P=json.load(open(D+'parts.json')); [S.tex(D+n+'.png') for n in s.P]
    def part(s,n,M,**fx): p=s.P[n]['piv']; k=s.P[n].get('k'); s.S.sprite_m(D+n+'.png',(M@Z(k) if k else M)@T(-p[0],-p[1]),**fx)
    def base(s,x,y,h,phi): return T(x,y)@R(phi)@Z(h/1400.)
    def arm(s,B,side,tx,ty,kind,hand,bend=1.,lift=0.,fxs={},fxh={},hs=1.,hrot=0.,back=0.,cap=1.16,one=False):
        """side -1 = screen left. (tx,ty) stage point the hand must touch. Returns a list of delayed draws for the hand."""
        q=np.linalg.inv(B)@np.array([tx,ty,1.]); sx,sy=78*side,62-lift; dx,dy=q[0]-sx,q[1]-sy; d=math.hypot(dx,dy); l1,l2=190.,200.+78*hs; k=min(cap,max(1.,d/(l1+l2-3))); l1*=k; l2*=k; d=max(60.,min(d,l1+l2-2))
        A=math.atan2(dy,dx); c=max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d))); e=math.acos(c); a1=A+e*bend*(1 if side>0 else -1); ex,ey=sx+l1*math.cos(a1),sy+l1*math.sin(a1); a2=math.atan2(q[1]-ey,q[0]-ex)
        g1,g2=math.degrees(a1),math.degrees(a2); m=Z(1,-1) if side<0 else Z(1,1); f=math.hypot(q[0]-ex,q[1]-ey); wr=200.*k
        wx,wy=ex+(wr-8)*math.cos(a2),ey+(wr-8)*math.sin(a2)
        if one: s.part('sl_d',B@T(sx,sy)@R(math.degrees(math.atan2(wy-sy,wx-sx)))@Z(math.hypot(wx-sx,wy-sy)/388.,1)@m,**fxs) # one wide sleeve from shoulder to wrist (build/sleeve.py)
        else: s.part('up_'+kind,B@T(sx,sy)@R(g1)@Z(k,1)@m,**fxs); s.part('fo_'+kind,B@T(ex,ey)@R(g2)@Z(k,1)@m,**fxs)
        H=B@T(wx,wy)@R(g2+hrot)
        # every hand picture points left (wrist at its right end) except hand_b
        if hand=='hand_b': H=H@Z(hs,-hs if side<0 else hs)@R(28)
        elif hand=='hand_a': H=H@Z(-hs,-hs if side<0 else hs)@R(-26)
        else: H=H@Z(-hs,-hs if side<0 else hs)
        return (hand,H,fxh)
    def draw(s,x,y,h,phi,look=1,hl=None,hr=None,head=0.,sway=0.,wing=0.,skirt=0.,fx=None,hands=('hand_a','hand_a'),shadow=.32,small=False,wspread=0.,armfx={},halo=1.,headfirst=False,bend=(1,1),lift=(0,0),hs=(.86,.86),hrot=(0,0),late=True,headk=1.,wk=1.,shut=False,one=False):
        hd,mi,ha,bo,sk,sl,wi,tn=LOOK[look%len(LOOK)]; fx=dict(fx or {}); f=dict(fx); f['tint']=tuple(a*b for a,b in zip(f.get('tint',(1,1,1)),tn)); B=s.base(x,y,h,phi)@R(sway); sh=dict(shadow=shadow*(.0 if small else 1.),shadow_off=(4,7),shadow_blur=9,shadow_col=(.01,.015,.07)); fw=dict(f); nos={**fx,**({} if small else dict(shadow=shadow*.7,shadow_off=(3,5),shadow_blur=6,shadow_col=(.05,.02,.02)))}
        for sd in(-1,1):
            if wi=='wing_m': M=B@T(46*sd,40)@R(sd*(-6+wspread+wing))@Z(.56*sd*wk,.56*wk); s.part(wi,M,**{**fx,**sh})
            else: M=B@T(-20*sd,50)@R(sd*(8+wspread*.8+wing))@Z(-.82*sd,.82); s.part(wi,M,**{**fx,**sh})
        hm=s.P[hd]; HM=B@T(0,34)@R(head)@Z(-.98*headk if mi else .98*headk,.98*headk); hx,hy=ap(HM,hm['hc'][0]-hm['piv'][0],hm['hc'][1]-hm['piv'][1]); hk=h/1400.*.80*headk
        s.part(ha,T(hx,hy)@R(phi+head*.5)@Z(hk),**{**fx,**(sh if small else dict(shadow=shadow*.8,shadow_off=(3,5),shadow_blur=7,shadow_col=(.01,.015,.07)))})
        s.part(sk,B@T(0,296)@R(skirt),**{**f,**sh}); s.part('bodice_'+bo,B,**{**f,**({} if small else dict(shadow=.25,shadow_off=(2,4),shadow_blur=5,shadow_col=(.08,.03,.02)))})
        s.part('girdle',B@T(0,300),**{**f,**({} if small else dict(shadow=.35,shadow_off=(1,3),shadow_blur=4,shadow_col=(.08,.03,.02)))})
        H=[]
        for sd,tg,hn,bd,lf,z,hr_ in((-1,hl,hands[0],bend[0],lift[0],hs[0],hrot[0]),(1,hr,hands[1],bend[1],lift[1],hs[1],hrot[1])):
            if tg is not None: H.append(s.arm(B,sd,tg[0],tg[1],sl,hn,bend=bd,lift=lf,fxs={**f,**({} if small else dict(shadow=.3,shadow_off=(3,5),shadow_blur=6,shadow_col=(.06,.02,.02)))},fxh=nos,hs=z,hrot=hr_,one=one))
        s.part('h_wreath_shut' if shut and look==0 else hd,HM,**nos)
        if not small: s.part('collar_'+bo,B,**{**f,'shadow':.3,'shadow_off':(1,3),'shadow_blur':4,'shadow_col':(.08,.03,.02),'rim':0.,'edge':0.}) # the yoke lies over the foot of the neck (build/collar.py)
        if late: [s.part(n,M,**k) for n,M,k in H]; return []
        return H
