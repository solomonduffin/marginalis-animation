"""s18: the wool yarn that comes out of his jacket (last order of 29 December): two strands twisted, dull red, dry, with small fibres.
 -> assets/cut/s18/yarn.png (one yarn) and yarn3.png (three of them twisted together: what they sew with). The length runs down the picture; the core takes 44 of 100 px, the rest is for the fibres.
 python scenes/s18/bake_yarn.py   (3 s, no graphics card)"""
import os,numpy as np,cv2
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R)
DARK,MID,LIGHT=np.array([78,18,18.]),np.array([150,38,32.]),np.array([196,78,56.])
def make(out,W,L,strands,amp,rad,pitch,fib,seed):
    """strands: each a phase; it lies at amp*cos, its depth is sin. On every strand fine wool hairs run along the twist"""
    r=np.random.RandomState(seed); y,x=np.mgrid[0:L,0:W].astype(np.float32); x=x-W/2+.5; col=np.zeros((L,W,3),np.float32); al=np.zeros((L,W),np.float32); z=np.full((L,W),-9.,np.float32)
    n=cv2.GaussianBlur(r.normal(0,1,(L,W)).astype(np.float32),(0,0),1.); n/=n.std(); wob=cv2.GaussianBlur(r.normal(0,1,(L,1)).astype(np.float32),(1,157),sigmaX=1,sigmaY=26).reshape(L,1); wob=wob/wob.std()*W*.012
    for ph in strands:
        th=2*np.pi*y/pitch+ph; c=amp*np.cos(th)+wob; d=(x-c)/(rad*(1+.05*n)); h=np.sqrt(np.clip(1-d*d,0,1)); dep=np.sin(th)*amp+h*rad; a=np.clip((1-np.abs(d))*rad/1.2,0,1); m=(a>0)&(dep>z)
        hair=.5+.5*np.sin((x*1.9+y*(.9 if len(strands)<3 else 1.1))*2*np.pi/(rad*.62)+n*.8); lit=np.clip(.30+.55*h-.28*d+.16*np.sin(th)+.20*(hair-.5)+.05*n,0,1)
        q=np.where(lit[...,None]<.5,DARK+(MID-DARK)*(lit[...,None]*2),MID+(LIGHT-MID)*(lit[...,None]*2-1)); col[m]=q[m]; al=np.where(m,np.maximum(al,a),al); z[m]=dep[m]
    im=np.dstack([col,al*255]); f=np.zeros((L,W,4),np.uint8); f[...,:3]=(176,82,66)
    a=np.zeros((L,W),np.uint8)
    for i in range(int(L*fib)):          # short fibres that stand off
        y0=r.uniform(8,L-8); s=r.choice([-1,1]); x0=W/2+s*(amp+rad)*.7; k=r.uniform(.25,.95)*(W/2-(amp+rad)); p=np.array([[x0,y0],[x0+s*k*.7,y0-r.uniform(-4,16)],[x0+s*(k+(amp+rad)*.3),y0-r.uniform(4,34)]]); u=np.linspace(0,1,9)[:,None]; q=(1-u)**2*p[0]+2*u*(1-u)*p[1]+u*u*p[2]; cv2.polylines(a,[np.round(q*16).astype(np.int32)],False,int(r.uniform(110,215)),1,cv2.LINE_AA,4)
    A=im[...,3:]/255.; F=a[...,None]/255.*(1-A); o=A+F; rgb=(im[...,:3]*A+np.array([170,60,46.])*F)/np.maximum(o,1e-3); rgb=np.where(o>.001,rgb,[164,58,48]); Image.fromarray(np.dstack([np.clip(rgb,0,255),o*255]).astype(np.uint8)).save(out)
make('assets/cut/s18/yarn.png',100,3000,(0,np.pi),11,13,74,.16,3)
make('assets/cut/s18/yarn3.png',100,3000,(0,np.pi*2/3,np.pi*4/3),17,16,150,.13,5)
