"""The floor of his tower breaks while the hand waits (version 7). Cut from tower_b2.png and fine2.png, nothing is redrawn but the ink of the new broken edges. python scenes/s14/break3.py [check.jpg], after broken.py and fine.py
-> assets/cut/s14/tower_b3.png, fine3.png: the left side of floor and wall is gone; slab.png: that side, in the size of the fine picture; crack0..2.png: the crack runs through the floor; parapet.png: a broken piece of its own battlement that stands before his knees.
POS holds where the middle of slab, cracks lies, in pixels of the tower."""
import cv2,numpy as np,sys,json; cv2.setNumThreads(4)
D='assets/cut/s14/'; K=2.5; INK=np.array((22,30,46.)); r=np.random.default_rng(5)
b=cv2.imread(D+'tower_b2.png',-1).astype('f4'); f=cv2.imread(D+'fine2.png',-1).astype('f4'); H,W=b.shape[:2]; h,w=f.shape[:2]
LINE=[(322,20),(338,92),(352,132),(316,186),(372,236),(326,292),(388,338),(344,398),(368,470),(332,556),(376,640),(346,700),(362,800)]          # from the wall behind through the floor and down the wall in front
def rough(P,n=4,j=5.):
    o=[np.array(P[0],float)]
    for a,c in zip(P,P[1:]):
        a,c=np.array(a,float),np.array(c,float); d=c-a; m=np.array([-d[1],d[0]])/np.hypot(*d); o+=[a+d*i/n+m*r.normal()*j for i in range(1,n)]+[c]
    return np.array(o)
L=rough(LINE); LEFT=np.concatenate([L,[(362,806),(140,806),(140,752),(-40,690),(-40,-40),(322,-40)]])
def mask(P,k,hh,ww): m=np.zeros((hh,ww),'u1'); cv2.fillPoly(m,[np.round(P*k*16).astype(int)],255,cv2.LINE_AA,4); return m.astype('f4')/255
el=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
def rest(im,k):
    m=mask(LEFT,k,*im.shape[:2]); q=int(11*k)|1; near=cv2.GaussianBlur(cv2.dilate(m,el(int(18*k)|1)),(0,0),4*k)[...,None]; line=cv2.dilate(m,el(q))[...,None]; o=im.copy(); o[...,:3]*=1-.5*near; o[...,:3]=o[...,:3]*(1-line)+INK*line; o[...,3]*=1-m; return o
cv2.imwrite(D+'tower_b3.png',rest(b,1).clip(0,255).astype('u1')); cv2.imwrite(D+'fine3.png',rest(f,K).clip(0,255).astype('u1'))
big=cv2.resize(b[:900],(w,h),interpolation=cv2.INTER_CUBIC).clip(0,255); a=f[...,3:]/255; al=np.maximum(big[...,3:],f[...,3:]); full=np.concatenate([big[...,:3]*(1-a)+f[...,:3]*a,al],2)
m=mask(LEFT,K,h,w); in_=cv2.erode(m,el(23))[...,None]; s=full.copy(); s[...,:3]=s[...,:3]*in_+INK*(1-in_); s[...,3]*=m; pos={}
def crop(o,name): y,x=np.where(o[...,3]>12); y0,y1,x0,x1=y.min(),y.max()+1,x.min(),x.max()+1; cv2.imwrite(D+name+'.png',o[y0:y1,x0:x1].clip(0,255).astype('u1')); pos[name]=((x0+x1)/2/K,(y0+y1)/2/K,(x1-x0)/K)
crop(s,'slab')
TWIGS=[[(8,(-70,18)),(13,(60,22))],[(8,(-90,24)),(13,(66,26)),(21,(-84,30))],[(8,(-100,26)),(13,(70,28)),(21,(-96,34)),(25,(58,20))]]          # small cracks to the sides: at which point, how far
for i,(n,wd) in enumerate([(17,7.),(len(L),10.),(len(L),20.)]):          # the crack, pose by pose: longer, whole, open
    P=L[:n]; N=np.gradient(P,axis=0); N=np.stack([-N[:,1],N[:,0]],1)/np.maximum(np.hypot(*N.T),1e-6)[:,None]; t_=np.linspace(0,1,n); g=wd*(1-.75*t_ if i==0 else .8+.4*np.sin(t_*9))*.5; Q=np.concatenate([P+N*g[:,None],(P-N*g[:,None])[::-1]]); M=mask(Q,K,h,w)
    for e,ln in TWIGS[i]: z=L[min(e,n-1)]; B=rough([z,z+np.array(ln)*.5+(0,8),z+np.array(ln)],3,3); cv2.polylines(M8:=(M*255).astype('u1'),[np.round(B*K*16).astype(int)],False,255,int(3.2*K),cv2.LINE_AA,4); M=M8.astype('f4')/255
    o=np.zeros((h,w,4),'f4'); lit=cv2.dilate(M,el(9)); o[...,:3]=np.array((120,190,232.))*(1-M[...,None])+INK*.7*M[...,None]; o[...,3]=np.maximum(M,lit*.8)*255*(full[...,3]>120); crop(o,f'crack{i}')
# the piece of battlement before his knees: the turret of the wall behind him, broken off below
x0,x1,y0,y1=438,750,0,112; p=full[int(y0*K):int(y1*K),int(x0*K):int(x1*K)].copy(); hh,ww=p.shape[:2]; bot=np.interp(np.arange(ww),np.linspace(0,ww,17),hh-14-np.abs(r.normal(size=17))*16); yy=np.arange(hh)[:,None]; cut=(yy<bot[None]).astype('f4'); A=p[...,3]/255*cut; A=cv2.GaussianBlur(A,(0,0),1.2); e_=cv2.erode(A,el(13))[...,None]; p[...,:3]=np.minimum(p[...,:3]*1.32+10,255)*e_+INK*(1-e_); p[...,3]=A*255; cv2.imwrite(D+'parapet.png',p.clip(0,255).astype('u1'))
json.dump(pos,open(D+'break3.json','w')); print(pos,p.shape)
if len(sys.argv)>1:
    def show(o): a=o[...,3:]/255; return (o[...,:3]*a+np.array((170,150,120.))*(1-a)).astype('u1')
    I=[rest(f,K),s]+[]; V=np.hstack([show(x) for x in I]); c=np.full((h,w,3),200,'u1'); q=show(p); c[:hh,:ww]=q
    F=show(full); im=cv2.imread(D+'crack2.png',-1).astype('f4'); X,Y,_=pos['crack2']; y,x=int(Y*K-im.shape[0]/2),int(X*K-im.shape[1]/2); a=im[...,3:]/255; F[y:y+im.shape[0],x:x+im.shape[1]]=F[y:y+im.shape[0],x:x+im.shape[1]]*(1-a)+im[...,:3]*a
    cv2.imwrite(sys.argv[1],cv2.resize(np.vstack([V,np.hstack([F,c])]),None,fx=.3,fy=.3,interpolation=cv2.INTER_AREA))
