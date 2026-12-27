"""the ox giant's legs, in memory only: the bare cream paper between ring and foot is painted shut, and the flat brown gets a round shadow and pen strokes. Called once by flight.setup"""
import numpy as np,cv2
def ink(a):
    """a: (H,W,4) premultiplied uint8, changed in place"""
    H,W=a.shape[:2]; al=(a[...,3]>120).astype(np.uint8); c=a[...,:3].astype(np.float32)/255; y0=int(H*.62); y,x=np.mgrid[0:H,0:W].astype(np.float32)
    lo=c.min(-1); sat=c.max(-1)-lo; pale=((lo>.50)&(sat<.30)&(y>H*.86)).astype(np.uint8); pale=cv2.dilate(pale,np.ones((9,9),np.uint8)).astype(np.float32)[...,None]; pale=cv2.GaussianBlur(pale,(0,0),1.5)[...,None]
    c=c*(1-pale)+np.array([.20,.145,.13],np.float32)*pale
    L=c.mean(-1); e=cv2.dilate(cv2.GaussianBlur((np.abs(cv2.GaussianBlur(L,(0,0),2)-cv2.GaussianBlur(L,(0,0),9))>.045).astype(np.float32),(0,0),1.2),np.ones((3,3)))
    d=cv2.GaussianBlur(cv2.distanceTransform(al,cv2.DIST_L2,5),(0,0),7); r=np.clip(d/(W*.052),0,1); vol=.42+.75*r; k=np.clip((y-y0)/(H*.06),0,1)
    f=.5+.5*np.sin((y*.9+30*np.sqrt(d+1)+9*np.sin(x*.031+y*.017))*.30); hat=1-np.clip((f-(.30+.62*r))*5,0,1)*.34; f2=.5+.5*np.sin((y*.55-x*.8)*.45); hat*=1-np.clip((f2-(.62+.5*r))*5,0,1)*.25
    rib=(1-k)+k*(vol*hat*1.35); c=c*rib[...,None]*(1-.55*(np.clip(e,0,1)*k)[...,None]); lit=np.clip((r-.55)*2.2,0,1)*k; c=c+lit[...,None]*np.array([.12,.055,.03],np.float32)
    a[...,:3]=(np.clip(c,0,1)*a[...,3:]).astype(np.uint8)
