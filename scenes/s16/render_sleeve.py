"""s16, finishing order: the arm of the being runs on, thinner, in grooves like its wings, and goes behind the ball of the eye.
python tools/blend.py "s16 arm" scenes/s16/render_sleeve.py [frame numbers]      -> out/frames3d/s16/slv/NNNNN.png
0..NIN: the hand comes in from the right (act.HIN + n/24, the shift dx(n) is the one of scene.py), its root always stays behind the ball; NIN is the arm at rest. scene.py lays the old hand (frames arm) over it. Light and lens: arm_setup of render3d.py."""
import sys,os; sys.path[:0]=['tools','scenes/s16']; sys.path.append('kit'); from quality import cap
A0=sys.argv[sys.argv.index('--')+1:]; sys.argv=sys.argv[:sys.argv.index('--')+1]+['c1']; src=open('scenes/s16/render3d.py',encoding='utf-8').read(); exec(compile(src[:src.index("OUT='out/frames3d/s16/'")],'render3d','exec'))
import numpy as np,time
s.render.resolution_x,s.render.resolution_y,s.cycles.samples=cap(1920,1080,64)
NIN=18; D3='out/frames3d/s16/slv/'; os.makedirs(D3,exist_ok=True)
def dx(n): u=min(1.,n/NIN); return 1130.*(1-u)**3
PTS=[(0.,(538,225,-4.4),1.),(.12,(633,211,-4.36),1.),(.30,(738,160,-3.75),.9),(.52,(816,72,-2.9),.62),(.75,(832,-50,-2.15),.25),(1.,(770,-190,-1.6),0.)]      # middle line on the screen, depth, how far it goes along with the hand
def arm(nu,nv,X):
    M=tl.hmat(); k=tl.HU*(tl.HY-tl.CB[1])/tl.FB; c=tl.unproj(tl.HAT[0]+X,tl.HAT[1],tl.HY); loc=lambda P:(P-[0,0,.18])@M.T*k+c
    m=int(nv*.34); A=tl.hpalm(nu,400); zs=-4.0+4.60*np.linspace(0,1,400)**.8; zz=np.linspace(-.62,.60,m); I=np.interp(zz,zs,np.arange(400)); i0=np.clip(I.astype(int),0,398); f=(I-i0)[None,:,None]; hand=loc(A[:,i0]*(1-f)+A[:,i0+1]*f)
    mid=lambda z:loc(np.array([[[.05*max(-z-.4,0)**1.5,.02*max(-z-.4,0)**1.5,z]]]))[0,0]
    w0=mid(-.62); ax=w0-mid(-.50); ax/=np.linalg.norm(ax); Q=[(a,tl.unproj(p[0]+X*g,p[1],p[2])) for a,p,g in PTS]; Q[0]=(0.,w0); Q[1]=(.12,w0+ax*.27*k)
    S_=np.linspace(0,1,300); C=np.array([tl.spline(x,Q) for x in S_]); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]); j=int(np.searchsorted(S_,.12))
    e=S_[:j]/S_[j]; h=np.linalg.norm(C[j]-w0); p1=w0+ax*h*.33; t1=C[j+1]-C[j]; t1/=np.linalg.norm(t1); p2=C[j]-t1*h*.33; e=e[:,None]; C[:j]=(1-e)**3*w0+3*(1-e)**2*e*p1+3*(1-e)*e*e*p2+e**3*C[j]      # leaves the wrist in its own direction
    T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); N_=np.zeros_like(C); n=np.array([1.,0,0])@M.T
    for i in range(len(C)): n=n-T[i]*(n@T[i]); n=n/np.linalg.norm(n); N_[i]=n
    B=np.cross(T,N_); Y=np.array([0,1.,0])@M.T; B=B*np.sign(B[0]@Y); g=np.linspace(0,1,nv-m+1)[::-1][:-1]; J=lambda V:np.stack([np.interp(g,S_,V[:,q]) for q in range(3)],-1)
    W=np.interp(g,[0,.12,.30,.52,.75,1.],[.186,.198,.180,.135,.100,.08])*k; D=np.interp(g,[0,.12,.30,.52,.75,1.],[.145,.158,.152,.120,.090,.07])*k; a=2*np.pi*tl.uv(nu,2)[0][:,:1]; gr=1-.13*np.clip((g-.06)/.22,0,1)[None]*(.5-.5*np.cos(9*a))**.6      # grooves run up the arm, as in its wings
    P=J(C)[None]+(W*gr*np.cos(a))[...,None]*J(N_)[None]+(D*gr*np.sin(a))[...,None]*J(B)[None]; P=P+(hand[:,:1]*2-hand[:,1:2]-P[:,-1:])*(np.clip(1-g/.14,0,1)**2)[None,:,None]; return np.concatenate([P,hand],1)
obj('Hs',288,420,Mh)
for f in [int(x) for x in A0] or range(NIN+1):
    q=time.time(); setup(tl.LIDT); s.render.use_border=False
    for n,(o,_,_) in O.items(): o.hide_render=True
    for x in SOL: x.hide_render=True
    put('Hs',arm(288,420,dx(f))); c0=tl.hplace(np.array([[[0,0,.2]]]))[0,0]; aim(FIL,c0+[-1.5,-6.,1.5],c0); FIL.data.energy=120; FIL.data.size=4; BNC.data.energy=50
    s.render.filepath=os.path.abspath(f'{D3}{f:05d}.tmp.png'); bpy.ops.render.render(write_still=True); os.replace(s.render.filepath,f'{D3}{f:05d}.png'); print('FRAME',f,round(time.time()-q,2),flush=True)
print('ALL DONE',flush=True); os._exit(0)
