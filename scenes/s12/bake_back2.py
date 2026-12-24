"""run after bake_back.py. The Fool without the robe, truly from behind: the back of the coat (his own blue and tan cloth with a seam, a gold belt), its pleated skirt, and shoes seen from the heel. Same joints."""
import cv2,json,numpy as np; cv2.setNumThreads(4)
src=open('scenes/s12/bake_back.py',encoding='utf-8').read().split('# ---------------------------------------------------------------- the hood')[0].split('# ---------------------------------------------------------------- the robe')[0]; exec(src)
T=rd('torso'); HP=rd('hips'); g=np.random.default_rng(7)
def cloth(s,x0,y0,x1,y1,k,H,W): p=cv2.resize(s[y0:y1,x0:x1,:3],None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); return np.tile(np.vstack([np.hstack([p,p[:,::-1]]),np.hstack([p[::-1],p[::-1,::-1]])]),(9,9,1))[:H,:W]
def two(H,W,seam):
    b=cloth(T,262,140,372,560,1.35,H,W); t=cv2.GaussianBlur(cloth(T,60,150,150,520,1.5,H,W),(0,0),2)*.5+cloth(T,60,150,150,520,1.5,H,W)*.5; y,x=np.mgrid[0:H,0:W].astype(np.float32); return y,x,np.where((x<seam(y))[...,None],b,t)
def strokes(c,L):
    H,W=c.shape[:2]; k=np.zeros((H,W),np.float32)
    for P,wd,a in L: cv2.polylines(k,[np.round(np.array(P)*4).astype(np.int32)],False,float(a),int(wd),cv2.LINE_AA,2)
    k=cv2.GaussianBlur(k,(0,0),1.)[...,None]; return c*(1-k)+np.array((44,38,46),np.float32)*k
# ---- the back of the coat; joints: arms at (56,189) and (566,196), neck (318,76), waist pivot (280,623)
H,W=658,625; C=lambda y:311-34*(y/620.)**2; y,x,c=two(H,W,C)
hl=np.interp(y,[18,60,130,220,360,500,600,650],[90,190,262,268,232,190,176,182]).astype(np.float32); u=(x-C(y))/hl; m=((np.abs(u)<1)&(y>14+26*u**2)&(y<646)).astype(np.float32)
sh=1.05-.40*np.abs(u)**2.4-.24*np.exp(-((np.abs(u)-.42)/.16)**2)*sm(140,330,y)*(1-sm(470,600,y))-.5*np.exp(-((x-C(y))/4)**2); c=c*sh[...,None]
L=[]
for s in(-1,1):
    L.append(([(311+s*(150-60*v+20*np.sin(v*3)),150+v*250) for v in np.linspace(0,1,12)],5,.72))       # shoulder blade
    for i in range(6): L.append(([(C(600)+s*(30+22*i)+s*v*(16+9*i),600-v*(60+14*i)) for v in np.linspace(0,1,6)],4,.55)) # gathers at the belt
    for i in range(26): px,py=311+s*g.uniform(60,225),g.uniform(110,470); L.append(([(px,py),(px+s*8,py+g.uniform(16,34))],3,.40))
c=strokes(c,L); b=(y>598+10*u**2)&(y<640+10*u**2); c[b]=(np.array((60,160,214),np.float32)*(.55+.55*np.abs(np.sin(x*.12)))[...,None])[b]; e=np.abs(np.abs(y-619-10*u**2)-21)<3; c[e]*=.35
cv2.imwrite(O+'torso.png',finish(c,m,rim=9,line=8))
# ---- the skirt of the coat; torso stands at (340,30), legs hang from (363,367) and (433,373)
H,W=647,697; C=lambda y:352+.10*y; y,x,c=two(H,W,C); hl=np.interp(y,[0,60,220,430,600],[168,182,232,268,286]).astype(np.float32); u=(x-C(y))/hl; low=520+16*np.abs(np.sin(u*3.14159*3.5))+30*(1-u**2)
m=((np.abs(u)<1)&(y>6)&(y<low)).astype(np.float32); f=np.abs(np.sin(u*3.14159*3.5+.0)); sh=(1.08-.34*(1-f)**2*sm(60,260,y)-.30*np.abs(u)**3-.55*np.exp(-((x-C(y))/4)**2)); c=c*sh[...,None]
L=[([(C(v)+k/3.5*np.interp(v,[0,60,220,430,600],[168,182,232,268,286]),v) for v in np.linspace(70+20*(k%2),515,14)],5,.8) for k in(-3,-2,-1,1,2,3)]; c=strokes(c,L); e=np.abs(y-low+20)<9; c[e]=(np.array((60,160,214),np.float32)*(.62+.5*np.abs(np.sin(x*.13)))[...,None])[e]
cv2.imwrite(O+'hips.png',finish(c,m,rim=9,line=8))
# ---- shoes from the heel: the point is hidden in front of the foot
for n in('shinL','shinR'):
    q=rd(n); red=np.median(q[900:1100][(q[900:1100,:,2]>170)&(q[900:1100,:,1]<90)&(q[900:1100,:,3]>250)],0)[:3]; H,W=q.shape[:2]; y,x=np.mgrid[0:H,0:W].astype(np.float32); a=q[...,3]; c0=lambda r:np.array([np.average(np.arange(W),weights=a[int(i)]+1e-3) if a[int(i)].sum()>200 else 160. for i in r],np.float32)
    q[850:,:,3]=0; leg=cv2.remap(q,x,np.interp(y,[0,1010,1212],[0,848,856]).astype(np.float32),cv2.INTER_LINEAR); cx=float(c0([845])[0]); w=np.interp(y,[985,1020,1090,1150,1185,1206],[46,58,72,76,66,34]).astype(np.float32); v=(x-cx)/w; s_=((np.abs(v)<1)&(y>990)&(y<1200)).astype(np.float32)
    nz=cv2.GaussianBlur(g.normal(0,1,(H,W)).astype(np.float32),(0,0),2.4); nz/=nz.std(); k=red*((1.05-.42*np.abs(v)**2.2)*(1+.07*nz)-.45*np.exp(-(v/.06)**2)*(y<1165))[...,None]; cu=np.abs(y-1010)<16; k[cu]=(np.array((176,205,226),np.float32)*(1.-.35*np.abs(v)[...,None]))[cu]; so=y>1182; k[so]=np.array((30,34,60))
    cv2.imwrite(O+n+'.png',over(leg,finish(k,s_,rim=9,line=7).astype(np.float32)) if 'over' in globals() else (lambda A,B:np.dstack([A[...,:3]*(1-B[...,3:]/255.)+B[...,:3]*(B[...,3:]/255.),np.maximum(A[...,3:],B[...,3:])]).astype(np.uint8))(leg,finish(k,s_,rim=9,line=7).astype(np.float32)))
print('ok')
