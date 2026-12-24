"""the cut edge of every figure: thin, warm, slightly uneven vellum (#C9B48A), never bright white. Then writes the horse rig spec.  python bake_rim.py <scratch>"""
from bakelib import *; import json,subprocess
K='assets/cut/s02/'; V=np.array([202,180,138],np.float32)
def noise(h,w,s,seed): r=np.random.RandomState(seed); return cv2.resize(r.normal(0,1,(max(2,h//s),max(2,w//s))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
def addrim(a,px,seed=1):
    p=px*2+4; a=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_CONSTANT); m=a[...,3]/255; a=defringe(a,m,1.2); h,w=m.shape; d=cv2.distanceTransform((m<.5).astype(np.uint8),cv2.DIST_L2,5); d=cv2.GaussianBlur(d,(0,0),max(1,px*.6)); e=px*(1+.3*noise(h,w,int(px*8+6),seed)); al=np.maximum(np.clip(e-d+.5,0,1),m); pap=V+noise(h,w,2,3)[...,None]*4+noise(h,w,24,4)[...,None]*7; return np.dstack([a[...,:3]*m[...,None]+pap*(1-m[...,None]),al*255]),p
def tint(p,px,thin=.8,seed=5):
    """recolour a cream rim baked by tools/cut.py; keeps the untouched original beside it as *_cream.png"""
    o=p[:-4]+'_cream.png'; q=o if os.path.exists(o) else p; a=src(q).copy()
    if q==p: Image.open(p).save(o)
    m=a[...,3]/255; pm=np.pad(m,1); d=cv2.distanceTransform((pm>.5).astype(np.uint8),cv2.DIST_L2,5)[1:-1,1:-1]; c=a[...,:3]; cr=np.array([236,224,198],np.float32); near=np.clip(1.6-np.abs(cv2.GaussianBlur(c,(0,0),1.)-cr).max(-1)/26,0,1)*np.clip((px*1.7-d)/2+.5,0,1); near=cv2.GaussianBlur(near,(0,0),.8)
    h,w=m.shape; pap=V+(c-cr)*.7+noise(h,w,24,4)[...,None]*6; a[...,:3]=np.clip(c*(1-near[...,None])+pap*near[...,None],0,255); cut=px*(1-thin)*(1+.5*noise(h,w,int(px*8+6),seed)); a[...,3]=255*np.minimum(m,np.where(near>.3,np.clip(d-cut+.5,0,1),1)); save(p,a)
if __name__=='__main__':
    for n,h in(('ploughman',5),('painter_full',13),('easel_0',12),('easel_1',12),('easel_2',12),('easel_3',12),('easel_4',12),('poet_f',12),('sower',6),('book',12),('pot',12)):
        if os.path.exists(K+n+'.png'): tint(K+n+'.png',h)
    a=src(K+'_wh_grab.png')[:,::-1].copy(); a=grade(a,(1.02,1.,.96),1.04,1.10,2); a,p=addrim(a,7); save(K+'whitehorse.png',a); WX=1230-1+p; X0,Y0=110,890; g=lambda q:[[round(WX-(x-X0)),round(y-Y0+p)] for x,y in q]; pt=lambda x,y:g([[x,y]])[0]
    parts={'torso':dict(rest=True,pivot=pt(740,1500),z=2,fill=['head']),
     'head':dict(poly=g([[140,900],[600,900],[600,1200],[570,1235],[450,1278],[335,1300],[300,1290],[140,1290]]),pivot=pt(440,1262),parent='torso',z=1,cap=46),
     'foreN':dict(poly=g([[424,1668],[470,1630],[560,1650],[545,1705],[500,1810],[455,1900],[440,2080],[405,2215],[255,2215],[285,2110],[372,2045],[378,1990],[408,1830]]),pivot=pt(486,1668),parent='torso',z=3,cap=40),
     'foreF':dict(poly=g([[376,1664],[424,1668],[430,1722],[340,1770],[320,1800],[322,1925],[385,1950],[385,2055],[245,2055],[240,1700],[300,1664],[312,1760],[340,1762],[372,1722]]),pivot=pt(400,1690),parent='torso',z=1,cap=26),
     'hindN':dict(poly=g([[1110,1590],[1200,1575],[1310,1650],[1310,1760],[1300,1890],[1290,2065],[1175,2065],[1185,1900],[1213,1856],[1218,1765],[1196,1718],[1120,1716]]),pivot=pt(1160,1640),parent='torso',z=3,cap=44),
     'hindF':dict(poly=g([[838,1704],[1034,1704],[1032,1750],[930,1798],[860,1864],[842,1960],[810,2025],[728,2025],[728,1880],[756,1825],[832,1775],[890,1742]]),pivot=pt(990,1706),parent='torso',z=1,cap=26),
     'tail':dict(poly=g([[1088,1714],[1192,1714],[1192,1830],[1174,1985],[1140,2030],[1080,2005],[1042,1922],[1048,1825]]),pivot=pt(1142,1716),parent='torso',z=0,cap=18)}
    json.dump([dict(src=K+'whitehorse.png',out='assets/cut/cast/ploughhorse_rig',foot=pt(330,2196),parts=parts)],open('scenes/s02/rig3.json','w'),indent=0)
    b=src(K+'plough.png'); b=grade(b,(1.14,1.,.84),1.1,1.25,6); b,_=addrim(b,6); save(K+'plough_v.png',b)
