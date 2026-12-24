"""The hands of the people that lift the crown to him (round 1 of repairs): raised arms painted by the same pen as his own (bake_bust.arm), in cloth of other colours with a linen cuff. -> assets/cut/s05/people/p0..p3.png + people.json (wrist, fork of the hand)
python scenes/s05/bake_people.py"""
import os,sys,json,numpy as np,cv2; H0=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H0)
import bake_bust as b
O='assets/cut/s05/people/'; A=b.A
PK=((.62,.30,.36),(.98,.78,.74)); OG=((.80,.22,.08),(1.,.60,.26))      # the sleeves of the two men who kneel with the crown: pink on the left, orange on the right
ARMS=[(*PK,(70,760),(-34,420),(6,150),'grip',-98,False),(*OG,(-60,760),(30,430),(-8,160),'grip',-82,True),(*PK,(10,760),(-26,430),(0,170),'open',0,False),(*OG,(-30,760),(24,440),(0,170),'open',4,True)]
def one(i):
    lo,hi,S,E,W,h,ha,mir=ARMS[i]; l=(b.CL@A(.299,.587,.114)); l=(l-l.min())/(np.percentile(l,96)-l.min()); l=cv2.GaussianBlur(np.clip(l,0,1),(0,0),1.2)[...,None]; b.CL=(A(*lo)*(1-l)+A(*hi)*l*.55+A(*lo)*l*.45).astype(np.float32)
    g=(b.GO@A(.299,.587,.114))[...,None]; b.GO=np.clip(g/g.mean()*A(.86,.80,.68),0,1).astype(np.float32); b.HOLE[:,0]=430.
    c,a=b.arm(S,E,W,h,ha,mir=mir); y0=int(b.OY-260); im=(np.dstack([c[...,::-1],a])*255).round().astype(np.uint8)[y0:]; xs=np.where((im[...,3]>8).any(0))[0]; x0,x1=max(0,xs[0]-4),xs[-1]+5; im=im[:,x0:x1]
    os.makedirs(O,exist_ok=True); cv2.imwrite(O+f'p{i}.png',im); return dict(wrist=[int(W[0]+b.OX-x0),int(W[1]+b.OY-y0)],size=[im.shape[1],im.shape[0]])
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,range(4)))
    json.dump(r,open(O+'people.json','w')); print(r)
    # the pale cut edge of his face turns to brown paper (it was a white fringe before the red disc); the broken house without its scaffold
    sys.path.insert(0,os.path.dirname(os.path.dirname(H0))); import scene; from PIL import Image
    z=np.asarray(Image.open('assets/cut/fool/motley/head.png').convert('RGBA')); g=scene.age(z,30,1.); yy,xx=np.mgrid[0:z.shape[0],0:z.shape[1]]; k=np.clip((yy-275)/40,0,1)*np.maximum(np.clip((330-xx)/40,0,1),np.clip((xx-860)/40,0,1)*(yy>660))      # not where the cap sits on it: that would draw a seam
    Image.fromarray((z*(1-k[...,None])+g*k[...,None]).round().astype(np.uint8)).save('assets/cut/s05/fool_big/head_aged.png')
    C='assets/cut/s05/'; a,d=(cv2.imread(C+n,-1).astype(np.float32) for n in('h2_half.png','h2_done.png')); h,w=a.shape[:2]; y=np.arange(h)[:,None]; x=np.arange(w)[None]; m=(np.clip((y-430)/8,0,1)*np.clip((x-560)/6,0,1))[...,None]; p,q=a[...,3:]/255,d[...,3:]/255; al=p*(1-m)+q*m
    cv2.imwrite(C+'h2_leak.png',np.dstack([(a[...,:3]*p*(1-m)+d[...,:3]*q*m)/np.maximum(al,1e-3),al*255]).round().astype(np.uint8))
