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
    """the digger's head turned away from us, a lost profile: his own bald skin, one ear, a wreath of grey hair, the edge of the beard beyond the cheek. No eye, no nose. Painted in the strokes of his beard; the collar of his coat closes over the neck."""
    import sys; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H]
    import skia; from bake_r3 import sk,st,fl,lay; from bakelib import src,save
    d='assets/cut/s02/cast4/builder1/'; a=src(d+'head.png'); h,w=a.shape[:2]; r=np.random.RandomState(8); Y,X=np.mgrid[0:h,0:w].astype(np.float32); W_=lambda c:sk(w,h,c)
    def shape(pts,close=True):
        q=skia.Path(); q.moveTo(*pts[0]); [q.cubicTo(*pts[k],*pts[k+1],*pts[k+2]) for k in range(1,len(pts)-1,3)]; (q.close() if close else None); return q
    skull=shape([(70,400),(34,230),(130,112),(300,110),(430,110),(500,190),(508,300),(512,360),(530,400),(520,470),(512,560),(440,640),(400,740),(140,740),(160,650),(150,590),(120,540),(90,500),(76,450),(70,400)])
    P=np.clip(a[262:342,86:176,:3],0,255); q_=np.concatenate([P,P[:,::-1]],1); q_=np.concatenate([q_,q_[::-1]],0); T_=np.tile(q_,(6,6,1))[:h,:w]; m=P.reshape(-1,3).mean(0); u=(X-290.)/230.; v=(Y-330.)/230.
    L=1.05-.24*np.clip(-u-.25,0,1)-.20*np.clip(v-.15,0,1.2)-.10*np.clip(u-.72,0,1)*3+.18*np.exp(-(((X-300)/90)**2+((Y-185)/44)**2)); C=np.clip((m+(T_-m)*1.2)*L[...,None],0,255); bl=np.exp(-(((X-470)/46)**2+((Y-450)/40)**2))[...,None]*.35; C=C*(1-bl)+np.array([206,104,84])*bl
    def strokes(c,n,f,lo,hi,wd=(1.8,3.8)):
        for _ in range(n): x0,y0,x1,y1,g=f(); b=r.uniform(-9,9); g=int(np.clip(g,lo,hi)); p=skia.Path(); p.moveTo(x0,y0); p.cubicTo(x0+(x1-x0)*.3+b,y0+(y1-y0)*.3,x0+(x1-x0)*.7-b,y0+(y1-y0)*.7,x1,y1); c.drawPath(p,st(r.uniform(*wd),(g,int(g*.97),int(g*.93))))
    def beard(c):      # beyond the cheek
        c.drawPath(shape([(506,440),(560,470),(604,560),(590,640),(576,700),(500,736),(430,724),(420,640),(470,540),(506,440)]),fl((92,88,84)))
        def f(): x0=r.uniform(455,545); y0=r.uniform(455,650); return x0,y0,x0+r.uniform(8,52),y0+r.uniform(46,92),r.normal(122,46)
        strokes(c,230,f,34,206)
    F=W_(beard); T=W_(lambda c:c.drawPath(skull,fl((255,255,255)))); T[...,:3]=C; F=lay(F,T); F=lay(F,W_(lambda c:c.drawPath(skull,st(4.2,(120,58,46)))))
    top=lambda x:372+66*np.clip((x-70)/300.,0,1)**.7; low=lambda x:500+96*np.clip((x-80)/170.,0,1)-70*np.clip((x-260)/130.,0,1)
    def hair(c):       # from the ear round the back of the head
        xs=np.arange(72,392,9); q=skia.Path(); q.moveTo(72,float(top(72)))
        for x in xs: q.lineTo(float(x),float(top(x))+r.uniform(-9,8))
        for x in xs[::-1]: q.lineTo(float(x)+8,float(low(x))+r.uniform(-12,12))
        q.close(); c.drawPath(q,fl((112,106,100)))
        def f():
            x0=r.uniform(72,386); a_,b_=float(top(x0)),float(low(x0)); y0=a_+r.uniform(-14,.8*(b_-a_)); y1=min(b_+r.uniform(-4,20),y0+r.uniform(36,86)); return x0,y0,x0+r.uniform(2,22),y1,r.normal(136-34*(x0<130)-26*((y0-a_)/(b_-a_)>.6),40)
        strokes(c,430,f,40,216)
    F=lay(F,W_(hair))
    ear=shape([(372,398),(384,360),(440,362),(442,414),(444,462),(414,476),(404,508),(392,528),(366,516),(368,486),(372,398),(372,398),(372,398)]); T=W_(lambda c:c.drawPath(ear,fl((255,255,255)))); T[...,:3]=C*1.02; F=lay(F,T)
    def marks(c):
        c.drawPath(ear,st(4.2,(96,44,36))); c.drawPath(shape([(388,404),(398,382),(426,388),(424,420),(422,444),(400,450),(396,476)],False),st(2.8,(140,70,56))); c.drawPath(shape([(398,430),(408,424),(410,436),(402,446)],False),st(2.4,(120,54,44)))
        for p in([(462,520),(478,540),(480,566),(468,590)],[(196,628),(250,646),(300,646),(352,628)],[(186,660),(250,682),(310,682),(372,658)]): c.drawPath(shape(p,False),st(3.,(158,88,72)))
        for x,y,e in((286,140,-26),(316,132,0),(338,136,20)): p=skia.Path(); p.moveTo(x,y); p.quadTo(x-8+e*.4,y-34,x+e,y-48); c.drawPath(p,st(3.6,(92,84,78)))
    F=lay(F,W_(marks)); g=cv2.GaussianBlur(cv2.dilate(F[...,3],cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))),(0,0),1.2)*(Y<650); F=lay(np.dstack([np.full((h,w),168.),np.full((h,w),140.),np.full((h,w),100.),g]).astype(np.float32),F)
    # the collar of his own coat
    co=src(d+'torso.png'); hh,ww=co.shape[:2]; ys,xs_=np.where(co[...,3]>250); cy,cx_=int(np.percentile(ys,38)),int(np.median(xs_)); K=np.clip(co[cy-45:cy+45,cx_-45:cx_+45,:3],0,255); K=cv2.resize(K,(360,360),interpolation=cv2.INTER_CUBIC); K=np.concatenate([K,K[:,::-1]],1); K=np.concatenate([K,K[::-1]],0); K=np.tile(K,(2,2,1))[:h,:w]
    col=shape([(108,668),(200,706),(350,706),(470,664),(500,690),(514,730),(512,790),(400,828),(200,828),(96,792),(92,740),(96,700),(108,668)]); T=W_(lambda c:c.drawPath(col,fl((255,255,255)))); T[...,:3]=np.clip(K*(1.02-.22*np.clip(-u-.2,0,1))[...,None],0,255); fade=np.clip((812-Y)/46.,0,1); T[...,3]*=fade; F=lay(F,T); F=lay(F,W_(lambda c:c.drawPath(shape([(108,668),(200,706),(350,706),(470,664)],False),st(5,(88,26,28)))))
    save(d+'head8_away.png',F); j=json.load(open(d+'rig.json')); j['parts']['head']['faces']['away']='head8_away.png'; json.dump(j,open(d+'rig.json','w')); print('coat',cy,cx_,K.mean((0,1)))
if __name__=='__main__': back(); trunk(); away()
