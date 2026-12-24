"""round 2 of repairs: new parts, once. python scenes/s17/build_r2.py [arm] [back] [eyes] [border] [rags]
 arm: a left forearm of full length with a fist (foreLh, handLh) for the drawing that takes the crown and the one that catches her; before, the fist sat on a stump
 back: seen from behind he has his real arms and hands, no more two sacks (he looked like a vase)
 eyes: he looks down and to the side, at the hare and the flower (emb_col eyes 'dl'), and at the crown (turn_line)
 border: the painted leaves are gone in the whole left margin that the close view of 13 to 25 s shows; nothing soft stands beside the sharp figures
 rags: what is left of scene 9's picture when we come back: a few islands of paint, the rest is bare skin (lost.png -> rags.png). They do not move"""
import sys,os,json,shutil; sys.path.insert(0,os.getcwd())
import numpy as np, cv2; cv2.setNumThreads(4)
A='assets/cut/s17/'; P='assets/plates/s17/'; W=sys.argv[1:] or ['arm','back','eyes','border','rags']
rd=lambda f:cv2.imread(f,cv2.IMREAD_UNCHANGED); wr=lambda f,a:cv2.imwrite(f,a,[cv2.IMWRITE_PNG_COMPRESSION,3])
def rig(r,fn):
    f=f'{A}{r}/rig.json'; d=json.load(open(f)); fn(d['parts']); json.dump(d,open(f,'w'))
def noise(h,w,L,seed):
    r=np.random.default_rng(seed); return sum(cv2.resize(r.normal(size=(int(h/s)+3,int(w/s)+3)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*k for s,k in L)
if 'arm' in W:
    a=rd(A+'emb_line/foreRh.png')[:,::-1]; w=a.shape[1]
    for r in('turn_line','emb_line'):
        wr(f'{A}{r}/foreLh.png',a)
        def fn(q,r=r):
            q['foreLh']={**q['foreLo'],'img':'foreLh.png','pivot':[w-234.,84.]}; q['handLh']={**{k:v for k,v in q['handL'].items() if k!='rest'},'parent':'foreLh','at':[w-234.,462.],'z':q['handL']['z']}
        rig(r,fn)
if 'back' in W:
    T=json.load(open(A+'turn_line/rig.json'))['parts']; E=json.load(open(A+'emb_line/rig.json'))['parts']
    for n,r in(('armL','turn_line'),('foreLo','turn_line'),('armR','emb_line'),('foreRo','emb_line')): shutil.copy(f'{A}{r}/{n}.png',f'{A}back_line/{n}_r2.png')
    def fn(q):
        q['armL']={**T['armL'],'img':'armL_r2.png','at':[52.,150.],'z':7.6}; q['foreLo']={**T['foreLo'],'img':'foreLo_r2.png','z':7.7}
        q['armR']={**E['armR'],'img':'armR_r2.png','at':[430.,150.],'z':7.6}; q['foreRo']={**E['foreRo'],'img':'foreRo_r2.png','z':7.7}
    rig('back_line',fn)
if 'eyes' in W:
    L=rd(A+'emb_col/eyes_left.png').astype(np.float32); D=rd(A+'emb_col/eyes_down.png').astype(np.float32); o=D.copy(); al=cv2.morphologyEx((D[...,3]>60).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)); ins=cv2.distanceTransform(al,cv2.DIST_L2,5); H_,W_=al.shape; Y,X=np.mgrid[0:H_,0:W_].astype(np.float32)
    for (lx,ly,r),(dx,dy),(tx,ty) in(((117,163,42),(148,189),(122,186)),((418,168,48),(459,198),(424,195))):
        m=(np.hypot(X-dx,Y-dy)<r+7)&(ins>12); src=np.roll(D,(0,0),(0,1)); sc=np.array([205.,222.,232.]) if 0 else np.median(D[(ins>14)&(np.abs(X-dx)<90)&(Y<dy-r-6)&(D[...,:3].sum(-1)>480)][:,:3],0)
        n=noise(H_,W_,((9,.5),(3,.5)),5)[...,None]*5; o[m,:3]=(sc+n)[m]
        M=np.float32([[1,0,tx-lx],[0,1,ty-ly]]); q=cv2.warpAffine(L,M,(W_,H_)); d=np.hypot(X-tx,Y-ty); k=np.clip(r+1-d,0,1)*np.clip((ins-9)/3,0,1)*q[...,3]/255.; o[...,3]=np.maximum(o[...,3],255*k); o[...,:3]=o[...,:3]*(1-k[...,None])+q[...,:3]*k[...,None]
    wr(A+'emb_col/eyes_dl.png',o.clip(0,255).astype(np.uint8)); rig('emb_col',lambda q:q['eyes']['faces'].__setitem__('dl','eyes_dl.png'))
    # the same look in bare ink, for the crown (turn_line): only strokes, no white
    L=rd(A+'turn_line/eyes_left.png').astype(np.float32); D=rd(A+'turn_line/eyes_down.png').astype(np.float32); o=D.copy()
    for (lx,ly,r),(dx,dy),(tx,ty) in(((117,163,42),(148,189),(122,186)),((418,168,48),(459,198),(424,195))):
        o[(np.hypot(X-dx,Y-dy)<r+7)&(ins>12),3]=0; M=np.float32([[1,0,tx-lx],[0,1,ty-ly]]); q=cv2.warpAffine(L,M,(W_,H_)); d=np.hypot(X-tx,Y-ty); k=np.clip(r+1-d,0,1)*np.clip((ins-9)/3,0,1)*q[...,3]/255.; n=k>o[...,3]/255.; o[n,:3]=q[n,:3]; o[...,3]=np.maximum(o[...,3],255*k)
    wr(A+'turn_line/eyes_dl.png',o.clip(0,255).astype(np.uint8)); rig('turn_line',lambda q:q['eyes']['faces'].__setitem__('dl','eyes_dl.png'))
if 'border' in W:
    a=rd('assets/plates/tear/border.png'); H,W_=a.shape[:2]; k=1.25; Y,X=np.mgrid[0:H,0:W_].astype(np.float32); x=X/k-1650; y=Y/k-1080; n=noise(H,W_,((260,.55),(90,.3),(30,.15),(9,.06)),17)
    d=np.maximum(np.abs(x+1262)-330,np.abs(y-140)-470)+n*46; d=np.maximum(d,(x+1003)*50); m=np.clip(-d/5.,0,1); a[...,3]=(a[...,3]*(1-m)).astype(np.uint8); wr(P+'border17.png',a)
if 'rags' in W:
    a=rd(P+'lost.png'); a=a if a.shape[2]==4 else np.dstack([a,np.full(a.shape[:2],255,np.uint8)]); H,W_=a.shape[:2]; Y,X=np.mgrid[0:H,0:W_].astype(np.float32); x=X-960; y=Y-540
    n=noise(H,W_,((210,.62),(80,.34),(30,.18),(11,.10),(4,.06)),23); keep=n-.55; e=np.minimum(960-np.abs(x),540-np.abs(y)); keep+=.9*np.exp(-e/70.)          # it holds longest along the frame
    keep-=3.*np.exp(-(((x+600)/420)**2+((y-130)/420)**2)**2)                 # round him the skin is bare
    keep-=.8*np.exp(-((np.hypot(x,y-80)-380)/70)**2)                        # and at the torn edge
    keep+=1.1*np.exp(-(((x-600)/110)**2+((y+190)/110)**2))                  # one gold face is still there, half of it: this is the page we know
    keep+=.7*np.exp(-(((x-640)/300)**2+((y-330)/120)**2))                   # and roofs of the town
    m=np.clip(keep/.03+.5,0,1); ed=np.clip(1-np.abs(keep)/.05,0,1)[...,None]; c=a[...,:3].astype(np.float32); g=c.mean(-1,keepdims=True); c=(g+(c-g)*.8)*1.10; c=c*(1-.5*ed)+np.array([28,48,82])*.5*ed; o=np.dstack([c,m*255*.88]).clip(0,255).astype(np.uint8); wr(P+'rags.png',o); b=np.array([140,188,214.]); al=o[...,3:]/255.
    cv2.imwrite(sys.argv[0].replace('build_r2.py','')+'../../out/watch/s17_c1r2_rags.jpg',cv2.resize((o[...,:3]*al+b*(1-al)).astype(np.uint8),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)); print('paint left',round(float(m.mean()),3))
