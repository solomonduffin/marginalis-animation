"""Round 1 of repairs (24 Dec, 13:10). wheel_rim.png: the rim of the treadwheel alone, so that the man walks INSIDE it; marotte_c1/: the Marotte cut tight (the pads of brown paper round hood, horn and ears are gone).
    .venv/Scripts/python.exe scenes/s07/bake_c1.py"""
import os,json,shutil,numpy as np,cv2
C='assets/cut/s07/'
def rim():
    w=cv2.imread(C+'wheel.png',-1); h,W=w.shape[:2]; yy,xx=np.mgrid[:h,:W]; r=np.hypot(xx-W/2+.5,yy-h/2+.5)/(W/2); a=np.clip((r-.765)*W/2/1.5,0,1); w[...,3]=(w[...,3]*a).astype(np.uint8); cv2.imwrite(C+'wheel_rim.png',w)
def tight():
    src=C+'marotte_aged/'; dst=C+'marotte_c1/'; os.makedirs(dst,exist_ok=True); rj=json.load(open(src+'rig.json',encoding='utf-8'))
    for n,keep in(('crest',1.6),('earL',1.6),('earR',1.6),('head',4.)):
        a=cv2.imread(src+n+'.png',-1); o=cv2.imread('assets/cut/fool/marotte/'+n+'.png',-1); f=3 if n!='head' else 1
        big=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC) if f>1 else a; ob=cv2.resize(o,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC) if f>1 else o
        al=ob[...,3]; lab=cv2.cvtColor(ob[...,:3],cv2.COLOR_BGR2LAB).astype(float); hsv=cv2.cvtColor(ob[...,:3],cv2.COLOR_BGR2HSV); 
        rimz=(al>200)&(cv2.erode((al>200).astype(np.uint8),np.ones((3,3)),iterations=4*f if f>1 else 6)==0); ref=np.median(lab[rimz&(lab[...,0]>np.median(lab[rimz][:,0]))],0)
        paper=np.linalg.norm((lab-ref)*(.8,1,1),axis=2)<(22 if n!='head' else 20); free=((al<200)|paper).astype(np.uint8); free=cv2.morphologyEx(free,cv2.MORPH_OPEN,np.ones((3,3)))
        pad=cv2.copyMakeBorder(free,1,1,1,1,cv2.BORDER_CONSTANT,value=1); N,L=cv2.connectedComponents(pad,connectivity=4); out=(L==L[0,0])[1:-1,1:-1]
        ink=(~out).astype(np.uint8); N,L,st,_=cv2.connectedComponentsWithStats(ink); ink=(L==1+np.argmax(st[1:,4])).astype(np.uint8); d=cv2.distanceTransform(1-ink,cv2.DIST_L2,5); m=cv2.GaussianBlur(np.clip(keep*max(f,1)+.5-d,0,1).astype(np.float32),(0,0),.8)
        big[...,3]=np.minimum(big[...,3],(m*255).astype(np.uint8)); cv2.imwrite(dst+n+'.png',big); print(n,ref.round(),'kept',round(float((m>.5).sum()/max(1,(al>128).sum())),2))
        q=rj['parts'][n]; q['pivot']=[v*f for v in q['pivot']]; q['scale']=q['scale']/f; q['img']=n+'.png'
        if n=='head': assert f==1
    a=cv2.imread('assets/cut/fool/marotte/stick.png',-1); a[...,3]=cv2.GaussianBlur(cv2.erode(a[...,3],np.ones((1,13),np.uint8)),(0,0),.9); cv2.imwrite(dst+'stick.png',a); rj['parts']['stick']['img']='stick.png'
    json.dump(rj,open(dst+'rig.json','w',encoding='utf-8'))

def sleeve_long():
    """one long straight sleeve with its ermine cuff for the hand of the first seconds (the brush of bake_r2.py): king3/arm_long.png; long.json: where the end of the cuff is"""
    import sys,math; sys.path[:0]=['scenes/s07',os.getcwd()]; import bake_r2 as b; b.K2=C+'king3/'; f,fs=-7.,1.36; d=b.arm(f,fs,1,'arm_long.png',5); r=math.radians(f); json.dump(dict(cx=130-math.sin(r)*465*fs-d['x'],cy=530+math.cos(r)*465*fs-d['y'],f=f),open(C+'king3/long.json','w'))
def hedge():
    """the rest of a ploughman's red coat at the end of the hedge is covered with the soil beside it"""
    a=cv2.imread(C+'hedge_soft.png',-1); m=np.zeros(a.shape[:2],np.float32); m[475:680,1052:1205]=1; m=cv2.GaussianBlur(m,(0,0),9)[...,None]; b=np.roll(a,190,1).astype(np.float32); a=(a*(1-m)+b*m).astype(np.uint8); cv2.imwrite(C+'hedge_c1.png',a)
if __name__=='__main__': rim(); tight(); sleeve_long(); hedge()
