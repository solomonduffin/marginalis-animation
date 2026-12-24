"""The Fool's closed hands, drawn new: four fingers and a thumb round a shaft, in his own skin and ink (the brush and pen of scenes/s07/bake_r1.py, grain from the same scan).
Writes handR_v4.png, handL_v4.png and rig_v4.json for motley and outline; --use switches rig.json over (the old one stays as rig_v3.json)."""
import ast,sys,json,os,shutil
sys.path.insert(0,'scenes/s07'); from lib import *
src=open('scenes/s07/bake_r1.py',encoding='utf-8').read(); keep=[n for n in ast.parse(src).body if (isinstance(n,ast.FunctionDef) and n.name in('av','grade','curve','fill','grain','tongue','cloth','pen')) or (isinstance(n,ast.Assign) and n.lineno<12)]
exec(compile(ast.Module(keep,[]),'r1','exec'))
D='assets/cut/fool/'; F=2; w,h=589*F,521*F
def fist(line):
    SK=np.array([.915,.745,.590],np.float32) if not line else np.array([.925,.885,.80],np.float32); INK=np.array([.27,.17,.12],np.float32) if not line else np.array([.30,.21,.17],np.float32); EDGE=np.array([.91,.84,.72],np.float32)
    c=SK*np.ones((h,w,3),np.float32); al=np.zeros((h,w),np.float32); q=lambda L:[(x*F,y*F) for x,y in L]; gr=grain(h,w,2.2,2); th=17.; g=.62 if not line else .16
    def lay(L,seed,pink=None,shade=None):
        nonlocal c,al
        m=fill(h,w,q(L)); f=SK*np.ones((h,w,3),np.float32)
        if shade is not None: over(f,SK*np.array([.79,.66,.60],np.float32),blur(fill(h,w,q(shade)),7*F)*g)
        if pink is not None and not line: over(f,np.array([.92,.53,.42],np.float32),blur(fill(h,w,q(pink)),8*F)*.5)
        sh=np.roll(np.roll(m,5*F,0),-3*F,1)*(1-m)*al; over(c,INK*1.6,blur(sh,1.5)*(.5 if not line else .2)); c=c*(1-m[...,None])+f*m[...,None]; al=np.maximum(al,m); z=np.zeros((h,w),np.float32); pen(z,q(L),th,seed,True); z*=ss(0,2,blur(al,1)); over(c,INK,blur(z,.8))
    # the back of the hand; the wrist comes from the upper left and is short: the cuff begins there
    lay([(92,150),(128,96),(196,66),(262,84),(350,100),(440,122),(494,176),(504,250),(494,330),(452,392),(380,416),(300,418),(236,404),(186,356),(146,290),(108,222)],1,shade=[(150,250),(210,300),(300,400),(230,410),(170,340)])
    for i,(x0,y0,x1,y1,r) in enumerate(((236,384,452,392,30),(214,326,494,330,34),(206,262,514,258,36),(214,196,508,184,36))):
        L=[(x0,y0-r*.72),(x0+60,y0-r*.98),((x0+x1)/2+20,(y0+y1)/2-r*1.02),(x1-34,y1-r*1.04),(x1-4,y1-r*.62),(x1+6,y1+r*.1),(x1-10,y1+r*.75),(x1-50,y1+r),((x0+x1)/2,(y0+y1)/2+r*.94),(x0+44,y0+r*.92),(x0+4,y0+r*.66),(x0-12,y0)]
        lay(L,i+3,pink=[(x1-60,y1-r*.6),(x1-10,y1-r*.6),(x1-6,y1+r*.6),(x1-60,y1+r*.6)],shade=[(x0,y0+r*.3),(x1-60,y1+r*.4),(x1-60,y1+r),(x0,y0+r)]); z=np.zeros((h,w),np.float32); jx=(x0+x1)/2+16
        pen(z,q([(x0+14,y0-r*.44),(x0+44,y0-r*.40),(x0+50,y0+r*.06),(x0+18,y0+r*.16)]),7,i+20); pen(z,q([(jx,y0-r*.62),(jx+8,y0-r*.2),(jx+3,y0+r*.2)]),7,i+30); pen(z,q([(x1-46,y1-r*.55),(x1-36,y1-r*.1),(x1-44,y1+r*.35)]),8,i+40); over(c,INK,blur(z,.8)*al)
    lay([(150,170),(190,122),(252,100),(330,98),(394,104),(426,124),(428,154),(396,172),(322,176),(268,196),(236,240),(204,276),(168,262),(146,214)],12,pink=[(262,118),(312,112),(312,160),(262,172)],shade=[(160,210),(220,200),(220,262),(180,262)])
    z=np.zeros((h,w),np.float32); pen(z,q([(412,124),(384,122),(376,140),(384,154),(408,154)]),8,61); pen(z,q([(290,112),(299,132),(292,156)]),9,62); over(c,INK,blur(z,.8)*al)
    d=cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5); over(c,EDGE,(1-ss(3,6,d))); return np.clip(c*(1+(gr-1)*.7),0,1),blur(al,.9)
for k in('motley','outline'):
    d=D+k+'/'; c,a=fist(k=='outline'); wr(d+'handR_v4.png',c,a); wr(d+'handL_v4.png',c[:,::-1].copy(),a[:,::-1].copy())
    old=d+('rig_v3.json'); r=json.load(open(old)); P=r['parts']; SC=.272
    P['handR'].update(img='handR_v4.png',pivot=[350.*F,258.*F],scale=SC); P['handL'].update(img='handL_v4.png',pivot=[w-350.*F,258.*F],scale=SC*.97,rest=-63); json.dump(r,open(d+'rig_v4.json','w'),indent=1); print(k,'ok')
    if '--use' in sys.argv: shutil.copy(d+'rig_v4.json',d+'rig.json.tmp'); os.replace(d+'rig.json.tmp',d+'rig.json'); print(k,'in use')
