"""s24, version 3 round 1: the older man gets a real arm (red3_rig), the snow gathers in broad patches (s3_bg).   python scenes/s24/bake4.py arm|snow   after bake3.py; writes new files only, the older rig and plates stay as they are"""
import sys,os,json,shutil; import numpy as np,cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from bake2 import *
def hand(hs,ang):
    """the open palm of the baptist (Bening, Getty Ms. Ludwig IX 19), in the skin of the older man; -> rgba, wrist point"""
    B=rd('research/raw/landscapes/bening_baptism.jpg')[3280:3880,2150:2800,:3]; hp=[(330,258),(346,232),(362,206),(372,178),(388,156),(405,143),(440,130),(470,122),(505,112),(518,112),(526,122),(520,136),(500,152),(520,161),(540,156),(550,130),(546,104),(556,90),(568,90),(580,108),(598,130),(599,160),(590,196),(578,215),(545,238),(515,250),(470,250),(430,256),(405,268),(388,282),(366,290)]
    m=feather(pg(B.shape,hp),1.6); im=np.dstack([bleed(B,m),m*255]).astype(np.float32); M=cv2.getRotationMatrix2D((362,240),ang,hs); M[:,2]+=np.array([30,110])-np.array([362,240]); im[...,:3]*=im[...,3:]/255; hd=cv2.warpAffine(im,M,(230,220),flags=cv2.INTER_AREA); hd[...,:3]/=np.maximum(hd[...,3:]/255,1e-3)
    ref=rd(C+'red2_rig/head_clean.png')[140:200,115:175,:3].reshape(-1,3).astype(np.float32); ref=ref[ref.mean(1)>105]; sk=hd[...,3]>200; q=hd[...,:3][sk]; hi=q[q.mean(1)>np.median(q.mean(1))]; hd[...,:3]*=(np.percentile(ref,70,0)/np.percentile(hi,60,0))*np.array([1.05,1.02,.98]); g=np.maximum(hd[...,1]-.84*hd[...,0],0); hd[...,1]-=g; return hd.clip(0,255)
def arm():
    D=C+'red3_rig/'; shutil.rmtree(D,ignore_errors=True); shutil.copytree(C+'red2_rig',D); j=json.load(open(D+'rig.json'))
    a=rd(C+'red2_rig/armD.png').astype(np.float32); H,W=300,460; out=np.zeros((H,W,4),np.float32)
    s=a[28:262].copy(); m=feather(pg(s.shape,[(27,60),(30,16),(44,10),(62,20),(84,44),(104,74),(111,100),(109,140),(106,186),(98,222),(94,234),(33,234),(31,180),(29,120)]),1.2); s[...,:3]=bleed(s[...,:3],s[...,3]/255*m); s[...,3]=m*255
    s=cv2.rotate(s,cv2.ROTATE_90_CLOCKWISE)      # his own painted sleeve, laid level: shoulder right, wrist left, the dark side below
    h,w=s.shape[:2]; X,Y=170,70; s[...,3]*=np.clip((w-6-np.arange(w))/84.,0,1)[None]      # the shoulder melts into the coat: same cloth, same brush
    hd=hand(.56,0)[:,::-1]; wx,wy=230-30,110; ox,oy=X+10-wx,Y+66-wy
    def over(q,x,y):
        x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+q.shape[1]),min(H,y+q.shape[0]); q=q[y0-y:y1-y,x0-x:x1-x]; o=out[y0:y1,x0:x1]; A1=q[...,3:]/255; A0=o[...,3:]/255; at=A1+A0*(1-A1); out[y0:y1,x0:x1]=np.dstack([(q[...,:3]*A1+o[...,:3]*A0*(1-A1))/np.maximum(at,1e-3),at*255])
    over(hd.astype(np.float32),ox,oy); over(s,X,Y)
    l=np.zeros((H,W),np.float32); cv2.line(l,(X+3,Y+32),(X+4,Y+92),1.,4,cv2.LINE_AA); l=cv2.GaussianBlur(l,(0,0),1.1)[...,None]*(out[...,3:]>120); out[...,:3]=out[...,:3]*(1-.7*l)+np.array([66,28,22])*.7*l      # the hem
    out[...,:3]=bleed(out[...,:3],out[...,3]/255); wr(D+'armN.png',out); j['parts']['armN']=dict(img='armN.png',pivot=[X+w-60,Y+62],z=5.2,parent='torso',at=[78,196])
    t=rd(D+'torso.png').astype(np.float32); al=t[...,3:]; r=t[...,:3]; yy=np.arange(r.shape[0])[:,None]; blue=np.clip((r[...,2]-r[...,0]+22)/40,0,1)*np.clip((yy-478)/16,0,1); L=r.mean(2,keepdims=True); b=cv2.GaussianBlur(blue.astype(np.float32),(0,0),3)[...,None]; r=r*(1-b)+L*np.array([1.16,1.03,.76])*b; wr(D+'torso.png',np.dstack([r,al]))      # the blue-grey cloud where the pole lay before the apron
    w=rd(D+'hook.png').astype(np.float32); c=w[...,:3]; sk=np.clip((c[...,0]-c[...,2]-8)/14,0,1); y_,x_=np.mgrid[0:c.shape[0],0:c.shape[1]]; sk=np.maximum(sk,((x_-95)*.72+(y_-150)*.70>14)*1.)[...,None]; L=c.mean(2,keepdims=True); L=30+(L-30)*.62; c=c*(1-sk)+L*np.array([1.22,.92,.66])*sk; wr(D+'hook_w.png',np.dstack([c,w[...,3]]))      # the bare wooden handle: his fingers are painted on it in the other one
    j['parts']['beltk'].update(img='hook_w.png',z=1.5,at=[330,330],rest=205,scale=.9)      # and later it sticks in his belt, behind
    json.dump(j,open(D+'rig.json','w'),indent=1); cv2.imwrite('out/tmp_s24r1/armN.png',cv2.cvtColor(((out[...,:3]*(out[...,3:]/255)+np.array([150,165,140])*(1-out[...,3:]/255))).clip(0,255).astype(np.uint8),cv2.COLOR_RGB2BGR))
def snow4():
    a=rd(P+'s2_bg.png').copy(); r=a[...,0].astype(np.float32); H,W=r.shape; rs=np.random.RandomState(24); g=cv2.resize(rs.normal(0,1,(H//8+1,W//8+1)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); n=cv2.GaussianBlur(cv2.resize(rs.normal(0,1,(H//16,W//16)).astype(np.float32),None,fx=1,fy=1),(0,0),sigmaX=7,sigmaY=1.5); n=cv2.resize(n,(W,H),interpolation=cv2.INTER_CUBIC); n/=n.std()
    soft=cv2.GaussianBlur(r,(0,0),30); y=np.arange(H)[:,None]+268.; k=np.clip((y-1300)/500,0,1); on=r>24; v=150+.6*(r-soft)+31*n; q=np.where(on,r*(1-k)+v*k,r)
    m=on&(k[...]>.0).repeat(W,1) if k.shape[1]==1 else on; so=np.sort(r[m]); rk=np.argsort(np.argsort(q[m],kind='stable'),kind='stable'); z=r.copy(); z[m]=so[rk]      # same share of white at every moment as before, only gathered
    a[...,0]=z.clip(0,255).astype(np.uint8); wr(P+'s3_bg.png',a)
if __name__=='__main__': dict(arm=arm,snow=snow4)[sys.argv[1]]()
