"""find the arm angles that bring the pointing finger to a place on the screen. CPU only. Prints the table REACH for scene.py"""
import sys,types,math,numpy as np; sys.path.insert(0,'.'); sys.path.insert(0,'scenes/s04'); import scene as m
from kit.puppet import Puppet
F=Puppet(types.SimpleNamespace(tex=lambda *a:None),m.C+'motley2'); TIP=(292,46); WR=(75.8,245.6)
def fk(torso,dx,dy,a,f,h):
    M=F.solve(m.TXY[0]+dx,m.TXY[1]+dy,m.TH,dict(torso=torso,armL=a,foreLh=f,handLh=(h,0,0,-1,1)),True,jitter=0); g=F.point(M,'handLh',*TIP); w=F.point(M,'handLh',*WR); return g,math.degrees(math.atan2(g[1]-w[1],g[0]-w[0]))
def solve(torso,dx,dy,gx,gy,ang):
    _,a0=fk(torso,dx,dy,20,120,-160); best=None; cen=(25.,115.); R=70.
    for it in range(5):
        for a in np.linspace(cen[0]-R,cen[0]+R,13):
            for f in np.linspace(cen[1]-R,cen[1]+R,13):
                if not(-20<=a<=85 and 60<=f<=158): continue
                h=-160.; _,c=fk(torso,dx,dy,a,f,h); h-=(ang-c+180)%360-180; h=(h+360)%360-360; g,c=fk(torso,dx,dy,a,f,h); e=math.hypot(g[0]-gx,g[1]-gy)+.02*abs(a-25)
                if best is None or e<best[0]: best=(e,a,f,h,c)
        cen=best[1:3]; R*=.35
    return best
if __name__=='__main__':
    print('TP finger',fk(m.TP['torso'],14,-4,m.TP['armL'],m.TP['foreLh'],m.TP['handLh'][0]))
    for n,(to,dx,dy,gx,gy,an) in dict(a1=(1,-26,40,590,330,-10),a2=(3,-14,20,520,110,-24),b=(6,8,0,462,-96,-42),c1=(-13,-78,18,440,270,8),c2=(-10,-66,14,440,215,-6),d1=(-7,-52,10,430,170,-14),d2=(-8,-58,12,425,190,-10),e1=(0,-26,4,436,30,-30),e2=(4,-8,0,440,-78,-38),f=(6,8,-2,484,-130,-44),h=(-9,-46,6,400,-96,-62)).items():
        b=solve(to,dx,dy,gx,gy,an); print(f"{n}=({to},{dx},{dy},{b[1]:.0f},{b[2]:.0f},{b[3]:.0f}), # off {b[0]:.1f}, hand {b[4]:.0f}")
