"""Round 1 of the repairs (24 December, 13:10). .venv/Scripts/python.exe -m kit.gpuq cpu "s08 c1" -- .venv/Scripts/python.exe scenes/s08/bake_c1.py away|frame|hands|handle
away: eight steps of every near citizen creeping away, bent and afraid, lit from behind -> bk/*_c0..7.png, bk_c1.json
frame: the mirror frame in one piece (mirror3.png, 30 px more on every side than mirror2.png: its outer line had been cut off at the edge of the picture)
hands: palm and fist with the grain, the wavering line and the colour of his painted face (hold/palm_c1.png, fist_c1.png, open_c1.png)
boots: the pale outline round one pair of boots
handle: the gold handle of the Compass without the fist (hold/handle.png)"""
import sys,os,json,math; sys.path[:0]=['.','scenes/s08','scenes/t_villagers']
import cv2,numpy as np; from PIL import Image; cv2.setNumThreads(4); C='assets/cut/s08/'; HO=C+'hold/'
def away():
    import bake_v2 as V; F=V.F; from concurrent.futures import ThreadPoolExecutor
    F.CAPS.clear(); F.caps(); F.J.clear(); J=[]
    for n in ('vil_yellow','vil_overseer','vil_redhood','vil_orange','vil_pilgrim','sol_red','vil_rosegown'): J+=[(n,f'c{i}',V.AWAY.get(n,V.AWAY['']),'scared',i/8) for i in range(8)]
    V_one=V.one
    def one(j):
        k=j[1]; F_person=F.person; V_one(j)
    # the light on their backs (rim) is only switched on for the names v and w: do the same for c
    p0=F.person; F.person=lambda n,name,q,st,face=None,rim=False: p0(n,name,q,st,face=face,rim='_c' in name)
    with ThreadPoolExecutor(4) as ex: list(ex.map(one,J))
    json.dump(F.J,open(F.OUT+'bk_c1.json','w')); print(len(F.J),list(F.J)[:3])
def frame():
    src=open('scenes/s08/bake_r2.py',encoding='utf-8').read().split('\nfor j in (sys.argv')[0]; g={}; exec(compile(src,'r2','exec'),g)
    s=src[src.index('def mirror():'):src.index('def lids():')]; s=s[:s.index('    gl=np.zeros')]
    s=s.replace("al=f[...,3]/255; din=","f=cv2.copyMakeBorder(f,30,30,30,30,cv2.BORDER_CONSTANT); H+=60; W+=60; al=f[...,3]/255; din=").replace("'mirror2.png'","'mirror3.png'").replace('cv2.DIST_L2,5)','cv2.DIST_L2,5)'); assert 'mirror3' in s and 'H+=60' in s
    exec(compile(s,'m3','exec'),g); g['mirror']()
def grain():
    """the paper and paint of his own cheek, as a multiplier around 1"""
    hd=np.asarray(Image.open('assets/cut/fool/motley/head.png').convert('RGBA')).astype(np.float32); print(hd.shape); a=hd[...,3]>250; h,w=a.shape; l=hd[...,:3].mean(-1)
    hp=l/np.maximum(cv2.GaussianBlur(l,(0,0),14),1); best=None
    for y in range(0,h-150,12):
        for x in range(0,w-150,12):
            if a[y:y+150,x:x+150].all():
                v=np.percentile(np.abs(hp[y:y+150,x:x+150]-1),99); m=l[y:y+150,x:x+150].mean()
                if m>135 and (best is None or v<best[0]): best=(v,y,x)
    v,y,x=best; print('grain patch',best); t=hp[y:y+150,x:x+150]; col=np.median(hd[y:y+150,x:x+150,:3].reshape(-1,3),0); t=np.vstack([np.hstack([t,t[:,::-1]]),np.hstack([t[::-1],t[::-1,::-1]])]); return t,col
def hands():
    from bake_city import noise
    t,col=grain(); print('cheek',col)
    for src,dst,sc,k in (('assets/cut/s03/p_palm8.png','palm_c1.png',1.0,1.),(HO+'fist.png','fist_c1.png',1.15,.55),(HO+'open.png','open_c1.png',1.15,.55)):
        a=np.asarray(Image.open(src).convert('RGBA')).astype(np.float32); h,w=a.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
        n1,n2=noise(h,w,34,3)-.5,noise(h,w,34,5)-.5; n3,n4=noise(h,w,7,6)-.5,noise(h,w,7,7)-.5      # the line wavers
        a=cv2.remap(a,xx+7*n1*k+2.4*n3*k,yy+7*n2*k+2.4*n4*k,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); l=a[...,:3].mean(-1)
        T=np.tile(cv2.resize(t,None,fx=sc,fy=sc,interpolation=cv2.INTER_LINEAR),(8,8))[:h,:w]; T=1+(T-1)*1.5
        skin=(a[...,0]>150)&(a[...,0]-a[...,2]<125)&(l>118); ref=np.median(a[skin][:,:3],0); g=np.where(np.ones((h,w,1))>0,(col/ref)*1.02,1); m=cv2.GaussianBlur(skin.astype(np.float32),(0,0),2.)[...,None]
        ink=np.clip((150-l)/70,0,1)*(.35+.65*noise(h,w,16,8))      # the ink dries out here and there
        q=a[...,:3]*(1+(g-1)*m*(.9 if k==1. else .5)); q=q*T[...,None]
        if k==1.: q=q*(1-.0*ink[...,None])+(np.array(col)*.80)*(ink*0)[...,None]; lift=np.clip((150-l)/90,0,1)*(.55*np.clip(noise(h,w,20,9)*1.5-.35,0,1)); q=q*(1-lift[...,None])+np.array(col)*.72*lift[...,None]; bl=cv2.GaussianBlur(noise(h,w,90,4),(0,0),20); q*=(.90+.20*bl)[...,None]
        Image.fromarray(np.dstack([q.clip(0,255),a[...,3]]).astype(np.uint8)).save(HO+dst)
def handle():
    a=np.asarray(Image.open(HO+'fist.png').convert('RGBA')).copy(); al=a[60:100,:,3]; xs=np.where((al>200).all(0))[0]; print('shaft',xs.min(),xs.max()); x0,x1=int(xs.min())-3,int(xs.max())+4
    seg=a[46:106,x0:x1]; seg=np.vstack([seg,seg[::-1]]); n=560; bar=np.vstack([seg]*8)[:n]; kn=a[600:788].copy(); ys=np.where(kn[...,3].max(1)>30)[0]; print('knob rows',ys.min(),ys.max())
    o=np.zeros((788,a.shape[1],4),np.uint8); y,x=np.mgrid[0:n,0:x1-x0]; off=np.round(y*.060/2).astype(int)
    for i in range(n): o[50-28+i,x0+int(i*.03):x1+int(i*.03)]=bar[i]
    k=a[566:788]; m=k[...,3:]/255.; o[566:788]=np.where(m>0,(k*m+o[566:788]*(1-m)),o[566:788]).astype(np.uint8); Image.fromarray(o).save(HO+'handle.png')
def boots():
    "the loose pale outline round the boots of the hooded man in the poses made after bake_r5 (once only, after bake_v2 and away)"
    src=open('scenes/s08/bake_r5.py',encoding='utf-8').read().split('\nfor i in range(5)')[0]; g={}; exec(compile(src,'r5','exec'),g); [g['feet'](C+f'bk/vil_redhood_{k}.png') for k in ['j','k','v','w']+[f'c{i}' for i in range(8)]]
for j in sys.argv[1].split(','): globals()[j]()
