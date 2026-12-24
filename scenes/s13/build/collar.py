"""An embroidered yoke for the near angels: the neck goes INTO it instead of lying on the robe. Cut from their own bodices, two gold hems painted along the edges."""
import json,numpy as np,cv2
D='assets/cut/s13/parts/'; P=json.load(open(D+'parts.json')); K=3
def ell(yy,xx,a,b,cy): return np.sqrt((xx/a)**2+((yy-cy)/b)**2)
for k,dk in(('d',.80),('g',.86)):
    im=cv2.imread(D+f'bodice_{k}.png',-1).astype(np.float32); h,w=im.shape[:2]; px,py=P[f'bodice_{k}']['piv']; H=150; im=im[:H]; im=cv2.resize(im,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC).clip(0,255)
    y,x=np.mgrid[0:H*K,0:w*K].astype(np.float32); x=(x+.5)/K-px; y=(y+.5)/K-py
    ci,co=ell(y,x,60,62,-26),ell(y,x,98,101,-26); din,dout=(ci-1)*60,(1-co)*98 # px inside the band from its two edges
    a=np.clip(din+.5,0,1)*np.clip(dout+.5,0,1)*np.clip((y+26)/6,0,1); body=cv2.erode((im[...,3]>200).astype(np.uint8),np.ones((3*K,3*K)))
    a*=cv2.GaussianBlur(body.astype(np.float32),(0,0),K*.6)
    c=im[...,:3]*dk*np.array([.86,.94,1.02]); ang=np.arctan2(y+26,x)
    c*=(1-.35*np.exp(-np.clip(din-9,0,99)/5))[...,None] # soft shade below the inner hem
    for d,w0,n in((din,9.,46),(dout,7.,70)):
        m=np.clip((w0-d)*K*.6,0,1)[...,None]; t=(d/w0-.5)*2; lit=.62+.38*np.clip(-t*.9,-.6,1); bead=(np.cos(ang*n)*.5+.5)*np.exp(-(t/.55)**2); g=np.array([52,150,214])[None,None]*(lit+.42*bead*(bead>.35))[...,None]; edge=np.clip(1-np.abs(d-w0)/1.4,0,1)[...,None]+np.clip(1-np.abs(d-.8)/1.1,0,1)[...,None]
        c=c*(1-m)+g*m; c=c*(1-.62*np.clip(edge,0,1))
    r=np.random.RandomState(4); c*=1+.05*cv2.GaussianBlur(r.normal(0,1,c.shape[:2]).astype(np.float32),(0,0),K)[...,None]*4
    o=np.dstack([c.clip(0,255),a*255]); o=cv2.resize(o,(w,H),interpolation=cv2.INTER_AREA); cv2.imwrite(D+f'collar_{k}.png',o.clip(0,255).astype(np.uint8)); P[f'collar_{k}']=dict(piv=[px,py],size=[w,H])
json.dump(P,open(D+'parts.json','w'))
