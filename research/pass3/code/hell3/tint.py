"""Colour a cut from an engraving like a hand-coloured page of an old book, softened towards paint.
The hatching is partly melted into tone, then areas bounded by the drawn lines get one pigment each."""
import sys,os,numpy as np,cv2; from PIL import Image
PIG=dict(flesh=(206,158,124),pale=(222,206,172),olive=(126,128,78),green=(74,112,92),red=(176,58,38),rust=(158,88,44),ochre=(196,146,70),blue=(84,112,132),grey=(142,136,128),plum=(112,66,72),coal=(74,64,62),bone=(208,196,170),umber=(112,82,56))
PAL=dict(bosch=['flesh','pale','red','green','ochre'],fish=['green','grey','pale','red','blue'],ember=['rust','ochre','red','umber','ochre'],night=['coal','plum','coal','umber','blue'],stone=['bone','grey','ochre','umber','red'])
INK=np.array((38,25,22),np.float32)
def tint(a,pal='bosch',seed=1,n=9,melt=.5,seeds=None,dark=1.):
    """seeds: [(x,y,pigment)] in fractions of width and height; without them they are strewn by chance"""
    a=a.astype(np.float32); al=a[...,3:]/255; g=a[...,:3]@np.array((.3,.59,.11),np.float32); h,w=g.shape; ins=al[...,0]>.5; k=max(1.,(w*h)**.5/420)
    top=np.percentile(g[ins],90); L=np.clip((g-28)/(top-28),0,1.08); num=cv2.GaussianBlur(L*al[...,0],(0,0),2.2*k); den=cv2.GaussianBlur(al[...,0],(0,0),2.2*k)+1e-3; soft=num/den; big=cv2.GaussianBlur(L*al[...,0],(0,0),9*k)/(cv2.GaussianBlur(al[...,0],(0,0),9*k)+1e-3)
    T=L*(1-melt)+soft*melt; T=T*(.72+.32*big)                      # hatching becomes tone, tone gets volume
    r=np.random.RandomState(seed); P=[PIG[q] for q in PAL.get(pal,[pal])]; mk=np.zeros((h,w),np.int32); mk[~ins]=999
    if seeds: S=[(int(x*w),int(y*h),PIG[c]) for x,y,c in seeds]
    else:
        ys,xs=np.where(ins&(soft>np.percentile(soft[ins],55))); S=[]; 
        while len(S)<n and len(ys):
            c=[r.randint(len(ys)) for _ in range(24)]; q=max(c,key=lambda i:min([1e9]+[(xs[i]-s[0])**2+(ys[i]-s[1])**2 for s in S])); S.append((xs[q],ys[q],P[min(int(abs(r.normal(0,1.6))),len(P)-1)]))
    for i,s in enumerate(S): cv2.circle(mk,(int(s[0]),int(s[1])),max(3,int(4*k)),i+1,-1)
    e=np.clip(soft*255,0,255).astype(np.uint8); m=cv2.watershed(cv2.merge([e]*3),mk.copy()); W=np.zeros((h,w,3),np.float32); Z=np.zeros((h,w),np.float32)
    for i,s in enumerate(S):
        q=cv2.GaussianBlur((m==i+1).astype(np.float32),(0,0),2.2*k); W+=q[...,None]*np.array(s[2],np.float32); Z+=q
    W=np.where(Z[...,None]>.02,W/np.maximum(Z,.02)[...,None],np.array(P[0],np.float32)); nz=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),14*k); nz/=nz.std()+1e-6; W*=(1+.05*nz)[...,None]
    t=np.clip(T,0,1.1)[...,None]**1.12; C=INK*(1-t)+W*1.08*t; hi=np.clip((T-.9)*4,0,1)[...,None]*.18; C=(C*(1-hi)+np.array((250,236,204))*hi)*dark
    return np.dstack([np.clip(C,0,255),a[...,3]]).astype(np.uint8)
if __name__=='__main__':
    H=os.path.dirname(os.path.abspath(__file__)); N=['fish_walker','beak_official','crank_crawler','knife_hat_crawler','moth_miser','bone_strider','snail']; c=330; o=Image.new('RGB',(c*len(N),c*4),(30,20,18))
    for i,n in enumerate(N):
        a=np.asarray(Image.open(f'assets/cut/hell3/{n}.png'))
        for j,pl in enumerate([None,'bosch','ember','night']): im=Image.fromarray(a if pl is None else tint(a,pl,seed=i+3)); im.thumbnail((c-8,c-8),Image.LANCZOS); o.paste(im,(i*c+4,j*c+4),im)
    o.save(H+'/tint.jpg',quality=92)
