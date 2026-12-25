"""CPU look at any moment, no GPU:  python scenes/s16/t_look.py out.jpg s1,s2,.. [width]     Fool, island, Compass, plaster, great hand, Marotte: places and poses are true, light is not."""
import sys,os,math; sys.path[:0]=['.','scenes/s16']; import numpy as np,cv2; from PIL import Image,ImageDraw; from kit.puppet import Puppet; import act,tl
from kit.hands import fists
class D:
    def tex(s,*a,**k): return None
S=D(); INK=fists(S,Puppet(S,'assets/cut/fool/outline'),'outline'); COL=fists(S,Puppet(S,'assets/cut/fool/motley')); MAR=Puppet(S,'assets/cut/s16/marotte'); C='assets/cut/fool/motley/h_compass.png'; D3='out/frames3d/s16/'
_c={}
def im(p):
    if p not in _c: _c[p]=np.asarray(Image.open(p).convert('RGBA')).astype('f4'); _c[p][...,:3]*=_c[p][...,3:]/255
    return _c[p]
class Cv:
    def __init__(s,W): s.W,s.H=W,W*9//16; s.k=W/1920; s.o=np.full((s.H,s.W,3),(10,9,9),'f4')
    def put(s,p,M,k=1.,op=1.,mul=(1,1,1)):
        a=im(p) if isinstance(p,str) else p; T=np.array([[s.k,0,s.W/2],[0,s.k,s.H/2],[0,0,1.]])@M; w=cv2.warpAffine(a,T[:2],(s.W,s.H),flags=cv2.INTER_AREA); al=w[...,3:]/255*op; s.o=s.o*(1-al)+w[...,:3]*k*op*np.array(mul)
    def pup(s,P,M,a,show=(),hide=(),only=None,k=.95):
        hid=set(hide)
        for g in show: hid|=set(P.rig.get('hides',{}).get(g,()))
        for n in sorted(P.parts,key=lambda n:P.parts[n].get('z',0)):
            q=P.parts[n]
            if n in hid or(only and n not in only) or(q.get('grp') and q['grp'] not in show): continue
            f=q.get('faces',{}); s.put(os.path.join(P.dir,f.get(a['swap'].get(n,a['face']),q['img']) if f else q['img']),M[n],k)
def full(p,dx=0,dy=0,z=1.): return np.array([[z,0,-960*z+dx],[0,z,-540*z+dy],[0,0,1.]])
def near(d,f,g=60):
    if not os.path.isdir(D3+d): return None
    for k in sorted(range(-g,g+1),key=abs):
        q=f'{D3}{d}/{f+k:05d}.png'
        if os.path.exists(q): return q
def shot(t,W=960):
    import importlib; c=Cv(W); k=act.shot(t); T=tl.W_(t); a=None
    def fool_():
        pass
    q,z=act.plate(t,near)
    if q: c.put(q,full(0,z[1],z[2],z[0]),.75)
    x,y,h,rot=k['place']; P=INK if k['bare'] else COL; a=act.state(t,P,(x,y,h),rot); M=P.solve(x,y,h,a['pose'],False,rot,1.,0,5,t); has=act.has(t); sh=('crown',)+a['show']+(() if has else('openR',))
    if k.get('island'): i=Image.open('assets/cut/s16/island_fold.png'); r=k['island']*h/i.size[0]; c.put('assets/cut/s16/island_fold.png',np.array([[r,0,x-act.ISL[0]*r*i.size[0]],[0,r,y-.455*r*i.size[1]],[0,0,1.]]))
    if k['name']=='G' and t>=act.LIT:
        e=act.eye(t); m=MAR.solve(e[0]+act.SHE[0],e[1]+act.SHE[1],act.SHE[2],dict(head=-6,earL=8,earR=-8,crest=6),False,0,1.,0,2,t); L=Cv(W); L.o[:]=0; L.o=np.zeros((L.H,L.W,3),'f4'); c0=c.o; c.o=c.o.copy(); c.pup(MAR,m,dict(face='worry',swap=act.she_face(t))); msk=np.zeros((c.H,c.W,1),'f4'); cv2.ellipse(msk,(int(e[0]*c.k+c.W/2),int(e[1]*c.k+c.H/2)),(int(e[2]*c.k),int(e[3]*c.k)),0,0,360,1.,-1); msk=msk.reshape(c.H,c.W,1); c.o=c0*(1-msk)+c.o*msk
    if k['name']=='G':
        dx=dy=0; d,i=act.arm_at(t); q=near(d,i,3); q and c.put(q,full(0,dx,dy),.9)
        if not has: [c.put(f'assets/cut/fool/compass/{n}.png',m_,1.1) for n,m_ in act.legs(*act.laid(t,INK))]; q=near('fing3',i,3); (q and i>=5) and c.put(q,full(0,dx,dy),.9)
    if has: c.pup(P,M,a,sh,hide=('handR',)); c.put(C,act.compass(P,M,a),1.1); c.pup(P,M,a,sh,only=('handR',))
    else: c.pup(P,M,a,sh)
    o=Image.fromarray(c.o.clip(0,255).astype('u1')); d=ImageDraw.Draw(o); d.text((6,4),f'{t:.3f} {k["name"]} {a["face"]} T{T:.2f}',fill=(255,200,90)); return o
if __name__=='__main__':
    T=[float(x) for x in sys.argv[2].split(',')]; W=int(sys.argv[3]) if len(sys.argv)>3 else 640; c=min(4 if W<700 else 2,len(T)); r=(len(T)+c-1)//c; o=Image.new('RGB',(c*W,r*(W*9//16)))
    for i,s in enumerate(T): o.paste(shot(s,W),((i%c)*W,(i//c)*(W*9//16)))
    o.save(sys.argv[1],quality=90)
