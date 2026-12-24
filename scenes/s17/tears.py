"""HIS tear: baked into the skin of s17 (and so of s18, which reads the same plate): thin cracks running out of the hole, the longest one to where he sits,
and what is left of the great gold circle of scene 9, worn off by all that has come through. Reads assets/plates/s17/vellum_plain.png, writes vellum.png.   python scenes/s17/tears.py"""
import sys,os; sys.path.insert(0,os.getcwd()); sys.path[:0]=['tools/fool']
import numpy as np,cv2,shutil
from PIL import Image
cv2.setNumThreads(4); O='assets/plates/s17/'; K=1.56; X0,Y0=-1500,-760
if not os.path.exists(O+'vellum_plain.png'): shutil.copy(O+'vellum.png',O+'vellum_plain.png')
A=np.asarray(Image.open(O+'vellum_plain.png')).astype(np.float32); im=A[...,:3].copy(); al=A[...,3]/255; H,W=al.shape; G=lambda a,s:cv2.GaussianBlur(a,(0,0),s); con=np.load(O+'hole_contour.npy')
def nz(s,seed): r=np.random.default_rng(seed); k=max(1,int(s/3)); n=G(r.normal(size=(H//k+3,W//k+3)).astype(np.float32),max(.6,s/k)); return cv2.resize((n-n.mean())/n.std(),(W,H),interpolation=cv2.INTER_CUBIC)
Y,X=np.mgrid[0:H,0:W].astype(np.float32); X=X/K+X0; Y=Y/K+Y0; r=np.random.default_rng(23)
# ---------------- the gold circle: leaf on a thin line of ground, rubbed away in places, cracked, gone near the hole's rips
import importlib; from common import card
R=500.; rad=np.hypot(X+1.5*np.sin(Y/90.),Y); d=rad-R; wd=3.6+.7*nz(40,3); line=np.clip((wd-np.abs(d+.8*nz(60,5)))/.9,0,1); worn=np.clip(.42+.42*nz(120,7)+.30*nz(26,8)+.22*nz(5,9),0,1); worn*=np.clip(1.25-.5*np.clip(nz(300,10),-1,1.5),.25,1.)
I=card('deck_knave_nooses'); g=I[1835:1865,1000:1080].astype(np.float32); g=np.concatenate([g,g[:,::-1]],1); g=np.concatenate([g,g[::-1]],0); g=np.tile(g,(H//g.shape[0]+1,W//g.shape[1]+1,1))[:H,:W]; g=g/G(g,30)*np.array([206,158,70],np.float32)
k=(line*worn*.80)[...,None]; ed=np.clip(1-np.abs(np.abs(d)-wd)/1.1,0,1)*np.clip(worn*1.3,0,1)*.34; halo=np.exp(-(d/9.)**2)*.10*np.clip(.6+.4*nz(80,12),0,1)
im=im*(1-halo[...,None]*np.array([.35,.6,1.],np.float32)); im=im*(1-k)+g.clip(20,255)*k; im*=1-ed[...,None]*np.array([.5,.62,.72],np.float32)
# ---------------- cracks
SS=2; dark=np.zeros((H,W),np.float32); lip=np.zeros((H,W),np.float32); shade=np.zeros((H,W),np.float32)
def crack(p,a,L,w0,seed,fork=True,lvl=0):
    q=np.random.default_rng(seed); n=max(6,int(L/7)); pts=[np.array(p,float)]; ang=a
    for i in range(n): ang+=q.normal()*.17+(a-ang)*.22; pts.append(pts[-1]+7*np.array([np.cos(ang),np.sin(ang)]))
    pts=np.array(pts); 
    for i in range(n):
        u=i/n; w=w0*(1-u)**.8*(1+.35*q.normal()*(i>2)); w=max(.55,w); P=lambda v:tuple(int(round(c*16)) for c in ((v[0]-X0)*K,(v[1]-Y0)*K)); t=max(1,int(round(w*K)))
        for arr,off,ex,val in((dark,(0,0),0,1.-.45*u),(lip,(1.1+w*.5,1.4+w*.5),0,.9*(1-u)),(shade,(-.4,-.5),6,.55*(1-u))):
            z=np.zeros((H,W),np.uint8) if False else None; b0,b1=pts[i]+off,pts[i+1]+off; x0=int(max(0,(min(b0[0],b1[0])-X0)*K-20)); x1=int(min(W,(max(b0[0],b1[0])-X0)*K+20)); y0=int(max(0,(min(b0[1],b1[1])-Y0)*K-20)); y1=int(min(H,(max(b0[1],b1[1])-Y0)*K+20))
            if x1<=x0 or y1<=y0: continue
            z=np.zeros((y1-y0,x1-x0),np.uint8); f=lambda v:(int(((v[0]-X0)*K-x0)*16),int(((v[1]-Y0)*K-y0)*16)); cv2.line(z,f(b0),f(b1),255,t+ex,cv2.LINE_AA,4); arr[y0:y1,x0:x1]=np.maximum(arr[y0:y1,x0:x1],z/255.*val)
    if fork and L>140:
        u=q.uniform(.22,.5); i=int(u*n); crack(pts[i],a+q.choice([-1,1])*q.uniform(.30,.55),L*(1-u)*q.uniform(.25,.5),w0*(1-u)*.75,seed*3+i,False,lvl+1)          # skin tears in long single lines, not like twigs
def rim(deg):
    a=np.radians(deg); t=np.array([np.cos(a),np.sin(a)]); s=con@t/np.maximum(np.hypot(*con.T),1e-3); return con[np.argmax(s)],a
for deg,L,w,sd in((166,176,3.2,1),(-160,70,2.0,3),(-128,250,3.4,4),(-93,86,2.0,5),(-60,205,3.0,6),(-22,300,3.6,7),(10,90,2.2,8),(37,240,3.0,9),(70,74,2.0,10),(108,165,2.8,11)):
    p,a=rim(deg); crack(p-3*np.array([np.cos(a),np.sin(a)]),a+r.normal()*.12,L,w,sd*17)
dark=G(dark,.55); lip=G(lip,.7); shade=G(shade,3.2); im*=1-shade[...,None]*np.array([.34,.42,.50],np.float32); im=im+(np.array([250,238,212],np.float32)-im)*(lip*.55)[...,None]*(1-dark[...,None]); im=im*(1-dark[...,None]*.88)+np.array([26,17,12],np.float32)*dark[...,None]*.88
im=np.where(al[...,None]>.98,im,A[...,:3]*(1-np.clip(al[...,None]*1.02,0,1))+im*np.clip(al[...,None]*1.02,0,1))
Image.fromarray(np.dstack([im,A[...,3]]).clip(0,255).astype(np.uint8)).save(O+'vellum.png',compress_level=2)
v=Image.fromarray(np.where(A[...,3:]>127,im,10).clip(0,255).astype(np.uint8)); v.crop((int((-1252-X0)*K),int((-524-Y0)*K),int((668-X0)*K),int((556-Y0)*K))).resize((1920,1080),Image.LANCZOS).save('out/tmp_s17/plate.jpg',quality=92)
