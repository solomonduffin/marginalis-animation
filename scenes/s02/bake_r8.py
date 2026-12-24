"""Round 8: the Fool from behind (parts of scene 12's back view, copied, plus his Marotte and a head that looks back over his shoulder), and the first trunk of the wood as a layer of its own, so that he can go between the trees.
Reads assets/cut/s12/fool_back, assets/cut/s02/fool2, assets/plates/s02/closing4.png. Writes assets/cut/s02/fool_back, assets/plates/s02/wood_trunk.png."""
import json,os,shutil,copy,numpy as np,cv2
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R)
def back():
    A='assets/cut/s12/fool_back/'; O='assets/cut/s02/fool_back/'; os.makedirs(O,exist_ok=True); r=json.load(open(A+'rig.json')); P=r['parts']; f=json.load(open('assets/cut/s02/fool2/rig.json'))['parts']
    for n in('robe','crown','h_compass'): P.pop(n,None)
    for p in P.values(): shutil.copy(A+p['img'],O+p['img'])
    for n,p in f.items():
        if n[:2]=='m_': P[n]=copy.deepcopy(p)
    ren=dict(head='headF',crest='crestF',earL='earLF',tasL='tasLF',earR='earRF',tasR='tasRF')      # his face, turned back over the shoulder
    for n in('head','crest','earL','tasL','earR','tasR','eyes','brows','mouth'):
        p=copy.deepcopy(f[n]); p['grp']='lookback'; p['parent']=ren.get(p['parent'],p['parent']); P[ren.get(n,n)]=p
    for p in P.values():
        for q in [p['img']]+list((p.get('faces') or {}).values()):
            if q[:2]!='..' and not os.path.exists(O+q): shutil.copy('assets/cut/s02/fool2/'+q,O+q)
    r['hides'].pop('robe',None); r['hides']['lookback']=['head','crest','earL','tasL','earR','tasR']; json.dump(r,open(O+'rig.json','w'),indent=1); print(len(P),'parts')
def trunk():
    a=np.asarray(Image.open('assets/plates/s02/closing4.png').convert('RGBA')).copy(); k=a.shape[1]/1800.; q=np.array([(0,120),(60,86),(214,86),(222,130),(231,180),(229,260),(216,305),(222,370),(230,420),(231,480),(238,560),(248,612),(246,640),(150,640),(96,667),(0,667)],float)*k
    m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(q)],255); m=cv2.GaussianBlur(m,(0,0),1.2); Y=np.mgrid[0:a.shape[0],0:a.shape[1]][0]; m=m*np.clip((Y-86*k)/(34*k),0,1); a[...,3]=(a[...,3]*(m/255.)).astype(np.uint8); Image.fromarray(a[:,:int(256*k)]).save('assets/plates/s02/wood_trunk.png'); print(a.shape,int(256*k))
def away():
    """the digger's head from behind: his own bald skin, a wreath of his grey hair, two ears, no face. Painted in the strokes of his beard."""
    import sys; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H]
    import skia; from bake_r3 import sk,st,fl,lay; from bakelib import src,save
    d='assets/cut/s02/cast4/builder1/'; a=src(d+'head.png'); h,w=a.shape[:2]; r=np.random.RandomState(8); Y,X=np.mgrid[0:h,0:w].astype(np.float32); cx=330.
    def dome():      # the skull, the narrow place under it, the neck
        q=skia.Path(); q.moveTo(108,372); q.cubicTo(96,200,190,112,330,112); q.cubicTo(476,112,566,200,552,372); q.cubicTo(546,462,512,520,474,556); q.cubicTo(452,590,462,650,486,716); q.lineTo(176,716); q.cubicTo(200,650,210,590,188,556); q.cubicTo(148,520,114,462,108,372); q.close(); return q
    def ear(s):
        x=lambda u:cx+s*(u-cx); q=skia.Path(); q.moveTo(x(546),398); q.cubicTo(x(590),372,x(622),402,x(606),452); q.cubicTo(x(598),486,x(576),512,x(548),506); q.close(); return q
    P=np.clip(a[200:290,80:190,:3],0,255); sk_=np.concatenate([P,P[:,::-1]],1); sk_=np.concatenate([sk_,sk_[::-1]],0); sk_=np.tile(sk_,(6,6,1))[:h,:w]; m=P.reshape(-1,3).mean(0); u=(X-cx)/235.; v=(Y-330.)/230.
    L=1.06-.20*np.clip(-u*.75+.10+.4*np.clip(v,0,2),0,1.4)-.20*np.clip(np.abs(u)-.62,0,1)**1.2*1.6+.20*np.exp(-(((X-400)/80)**2+((Y-200)/46)**2)); C=np.clip((m+(sk_-m)*1.0)*L[...,None],0,255)
    F=np.zeros((h,w,4),np.float32)
    for e in(1,-1):
        T=sk(w,h,lambda c:c.drawPath(ear(e),fl((255,255,255)))); T[...,:3]=C*.93; F=lay(F,T); F=lay(F,sk(w,h,lambda c:(c.drawPath(ear(e),st(4.5,(96,44,36))),c.drawArc(skia.Rect.MakeLTRB(cx+e*246-20,412,cx+e*246+20,484),-100 if e>0 else 100,170 if e>0 else 170,False,st(2.6,(140,70,56))))))
    T=sk(w,h,lambda c:c.drawPath(dome(),fl((255,255,255)))); T[...,:3]=C; F=lay(F,T); F=lay(F,sk(w,h,lambda c:c.drawPath(dome(),st(4.5,(120,58,46)))))
    top=lambda x:432-70*np.abs((x-cx)/222.)**2.2+5*np.sin(x*.06); low=lambda x:574-104*np.abs((x-cx)/222.)**2.6      # a wreath of hair, not a beard: under it the bare neck
    def hair(c):
        xs=np.arange(106,557,9); q=skia.Path(); q.moveTo(float(xs[0]),float(top(xs[0])))
        for x in xs: q.lineTo(float(x),float(top(x))+r.uniform(-8,8))
        for x in xs[::-1]: q.lineTo(float(cx+(x-cx)*.93),float(low(x))+r.uniform(-12,12))
        q.close(); c.drawPath(q,fl((112,106,100)))
        for i in range(520):
            x0=r.uniform(106,556); a_,b_=float(top(x0)),float(low(x0)); y0=a_+r.uniform(-14,.75*(b_-a_)); y1=min(b_+r.uniform(-6,18),y0+r.uniform(34,86)); x1=cx+(x0-cx)*(1-.10*(y1-y0)/60.)+r.uniform(-4,4); g=int(np.clip(r.normal(134-30*max(0,-(x0-cx)/220.)-26*((y0-a_)/(b_-a_)>.6),40),40,216)); b=r.uniform(-8,8); p=skia.Path(); p.moveTo(x0,y0); p.cubicTo(x0+b,y0+(y1-y0)*.35,x1-b,y0+(y1-y0)*.65,x1,y1); c.drawPath(p,st(r.uniform(1.8,3.8),(g,int(g*.97),int(g*.93))))
    F=lay(F,sk(w,h,hair))
    def marks(c):
        for x0,x1,y,k in((222,436,628,12),(240,452,660,10)): p=skia.Path(); p.moveTo(x0,y); p.quadTo((x0+x1)/2,y+k,x1,y-4); c.drawPath(p,st(3.4,(150,84,68)))      # two folds of the neck
        p=skia.Path(); p.moveTo(330,592); p.quadTo(326,616,330,640); c.drawPath(p,st(2.4,(170,100,82)))
        for i,(x,y) in enumerate(((286,150),(316,142),(338,146))): p=skia.Path(); p.moveTo(x,y); p.quadTo(x-8+9*i,y-34,x-24+20*i,y-50); c.drawPath(p,st(3.6,(92,84,78)))
    F=lay(F,sk(w,h,marks)); g=cv2.GaussianBlur(cv2.dilate(F[...,3],cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))),(0,0),1.2); F=lay(np.dstack([np.full((h,w),176.),np.full((h,w),150.),np.full((h,w),108.),g]).astype(np.float32),F); save(d+'head8_away.png',F)
    j=json.load(open(d+'rig.json')); j['parts']['head']['faces']['away']='head8_away.png'; json.dump(j,open(d+'rig.json','w'))
if __name__=='__main__': back(); trunk(); away()
