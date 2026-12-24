"""For the close shot of the touch, the gold close-up and the small Fool of the wide shots.
assets/cut/s04/motley2: motley with a whole shoulder (no blue scrap, no notch), an arm that ends in a real hand (group 'reach'), and gold eyes of which one looks aside.
assets/cut/s04/motley_w: the same Fool with the pale cut edge turned to dark ink, for the wide shots.
The hand and sleeve are by the same card painter (cloisters_king_nooses, cloisters_knave_tethers, CC0; cut for s13)."""
from bakelib import *
import json,shutil,copy
M=C+'motley/'; D=C+'motley2/'; W=C+'motley_w/'; os.makedirs(D,exist_ok=True); os.makedirs(W,exist_ok=True)
def rda(p): a=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32)/255; return a[...,2::-1].copy(),a[...,3].copy()
rig=json.load(open(M+'rig.json'))
# --- sleeve without the scrap of blue coat
r,a=rda(M+'armR.png'); h,w=a.shape; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); bl=ss(-.02,.06,r[...,2]-r[...,0]); bl=blur(np.maximum(bl,blur(bl,3)),1.2); l=lum(r)[...,None]; tan=np.array([1.42,1.06,.66])*np.clip(l*1.05,.12,.62); r=r*(1-bl[...,None])+tan*bl[...,None]
e=cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5); ink=np.exp(-((e-8)/3.2)**2)*ss(.2,.6,bl); r=r*(1-.72*ink[...,None])+np.array([.24,.17,.12])*.72*ink[...,None]; wr(D+'armR.png',r,a)
# --- coat without the bite
r,a=rda(M+'torso.png'); h,w=a.shape; s=w/480; po=[(372,20),(440,62),(474,112),(452,200),(436,300),(424,322),(390,330),(360,180)]; m=polymask(h,w,[(x*s,y*s) for x,y in po],1.); sh=int(150*s*1.); fr=np.roll(r,sh,1); need=m*(1-a); r=r*(a[...,None])+fr*(1-a[...,None]); a=np.maximum(a,m); e=cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5); k=np.exp(-((e-7)/3)**2)*ss(355*s,385*s,np.mgrid[0:h,0:w][1]); r=r*(1-.65*k[...,None])+np.array([.16,.14,.14])*.65*k[...,None]; wr(D+'torso.png',r,a)
# --- the hand: as painted, and with the first finger lifted
r,a=rda('assets/cut/s13/fool13/hand_open.png'); h,w=a.shape; pad=40; r=cv2.copyMakeBorder(r,pad,0,0,pad,cv2.BORDER_REPLICATE); a=cv2.copyMakeBorder(a,pad,0,0,pad,cv2.BORDER_CONSTANT); skin=lambda r:r
cuff=ss(212,222,np.mgrid[0:h+pad,0:w+pad][0]-pad+.0)*0
wr(D+'hand_open.png',r,a); f=polymask(h+pad,w+pad,[(146,62+pad),(166,38+pad),(306,20+pad),(318,40+pad),(300,56+pad),(286,56+pad),(156,99+pad)],.8); R_=cv2.getRotationMatrix2D((158,82+pad),13,1.); fa=cv2.warpAffine(a*f,R_,(w+pad,h+pad),flags=cv2.INTER_CUBIC); fr=cv2.warpAffine(r,R_,(w+pad,h+pad),flags=cv2.INTER_CUBIC); ba=a*(1-f)
R2=cv2.getRotationMatrix2D((150,100+pad),0,1.); keepw=ss(150,190,np.mgrid[0:h+pad,0:w+pad][1].astype(np.float32)); ba2=np.maximum(cv2.warpAffine(ba,R2,(w+pad,h+pad))*keepw,ba*(1-keepw)); br=cv2.warpAffine(r,R2,(w+pad,h+pad))*keepw[...,None]+r*(1-keepw[...,None])
o=fa+ba2*(1-fa); c=(fr*fa[...,None]+br*(ba2*(1-fa))[...,None])/np.maximum(o,1e-3)[...,None]; wr(D+'hand_point.png',c,o)
shutil.copy('assets/cut/s13/fool13/foreL.png',D+'foreLh.png')
# --- one eye looks aside
r,a=rda(M+'eyes_goldwide.png'); h,w=a.shape; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); cx,cy=458.,163.; inn=blur(cv2.erode((a>.5).astype(np.float32)*(xx>330),np.ones((25,25))),1.); fill=np.array([.97,.84,.33]); T=np.float32([[1,0,27],[0,1,13]]); ir=ss(72,69,np.hypot(xx-cx,yy-cy)); r2=cv2.warpAffine(r,T,(w,h)); i2=cv2.warpAffine(ir,T,(w,h)); q=fill*(1-i2[...,None])+r2*i2[...,None]; r=r*(1-inn[...,None])+q*inn[...,None]; wr(D+'eyes_goldside.png',r,a)
# --- rig 2
R2_=copy.deepcopy(rig); PT=R2_['parts']
def rel(p,mine): return p if p in mine else '../motley/'+p
mine={'armR.png','torso.png'}
for k,v in PT.items():
    v['img']=rel(v['img'],mine)
    if 'faces' in v: v['faces']={a:rel(b,mine) for a,b in v['faces'].items()}
PT['eyes']['faces']['goldside']='eyes_goldside.png'
PT['foreLh']=dict(img='foreLh.png',pivot=[98.,56.],parent='armL',at=[129.,479.],z=9,scale=1.,grp='reach')
PT['handLh']=dict(img='hand_open.png',pivot=[75.8,205.6+pad],parent='foreLh',at=[98.,490.],z=8.9,scale=1.,grp='reach',faces=dict(open='hand_open.png',point='hand_point.png'))
R2_['hides']['reach']=['foreL','tasA']; json.dump(R2_,open(D+'rig.json','w'),indent=1)
# --- the small Fool: dark edges
R3=copy.deepcopy(rig)
for k,v in R3['parts'].items():
    if v.get('grp') in('robe','crown') or k in('eyes','brows','mouth','m_eyes','m_brows','m_mouth','h_compass'):
        v['img']='../motley/'+v['img']
        if 'faces' in v: v['faces']={a:'../motley/'+b for a,b in v['faces'].items()}
        continue
    r,a=rda(M+v['img']); s=v.get('scale',1.); n=11/(s if k in('head','m_head') else 1.); e=cv2.distanceTransform(np.pad((a>.5).astype(np.uint8),1),cv2.DIST_L2,5)[1:-1,1:-1]; b=ss(n*1.55,n*.7,e); r=r*(1-b[...,None])+(r*np.array([.30,.27,.24])+.02)*b[...,None]; wr(W+v['img'],r,a)
json.dump(R3,open(W+'rig.json','w'),indent=1)
# --- the painted child: one arm less on the wall, and the arm that comes off the wall
src=open('scenes/s04/bake_figs.py',encoding='utf-8').read().split('def fig(')[0].replace('from bakelib import *',''); exec(src)
k=Ink(40); k.line([(GX,262),(GX,190)],OC,34); body(k,'D'); arm(k,GX-82,286,128,60,OC,n=9); k.out('figD_grab',seed=40)
def grab(name,tight):
    k=Ink(77,1000,420); y0=250; el=[(10,y0+40),(200,y0+52),(420,y0+30),(600,y0-6),(690,y0-20)]
    fing=[]
    for i,(a,l) in enumerate(((-58,120),(-30,176),(-8,196),(14,186),(37,150),(150 if 0 else 62,96))):
        a=math.radians(a); x,y=705,y0-24; kx=x+math.cos(a)*l*.55; ky=y+math.sin(a)*l*.55; c=a+(.55 if i<3 else .35)*tight; fing.append([(x,y),(kx,ky),(kx+math.cos(c)*l*.5,ky+math.sin(c)*l*.5)])
    k.line(el,WH,58,50); k.dot(705,y0-24,62,WH)
    for f in fing: k.line(f,WH,42,34)
    k.line(el,OC,42,34); k.dot(705,y0-24,52,OC)
    for f in fing: k.line(f,OC,27,19)
    for f in fing: k.dot(*f[-1],7,WH)
    k.out(name,flake=.16,seed=77)
grab('grab0',.2); grab('grab1',1.3)
