"""Round 7: s02's own Fool takes over the real forearms of the shared rig (docs/cast/FOOL.md, 01:24). Only rig.json changes; the pictures are read from assets/cut/fool/motley. The rig before is kept as rig_v2.json."""
import json,os,shutil,copy
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R)
D='assets/cut/fool/motley/'; O='assets/cut/s02/fool2/'; UP='../../fool/motley/'
if not os.path.exists(O+'rig_v2.json'): shutil.copy(O+'rig.json',O+'rig_v2.json')
a=json.load(open(D+'rig.json'))['parts']; r=json.load(open(O+'rig_v2.json')); P=r['parts']
for n in('armR','foreR','handR','foreL','handL','tasA','tasB','foreRo','m_stick','h_compass'):
    q=copy.deepcopy(a[n]); q['img']=UP+q['img']; q.pop('zr',None)
    if q.get('faces'): q['faces']={k:UP+v for k,v in q['faces'].items()}
    P[n]=q
for n in('sleeveR','drapeL','tasAs','foreLs'): P.pop(n,None)        # the hanging sleeve read as a second forearm; the greeting is no longer in the scene
H=r['hides']; H.pop('salute',None); H['openL']=['foreL','tasA','handL']; H['openR']=['foreR','handR','tasB']
json.dump(r,open(O+'rig.json','w'),indent=1); print(sorted(P))
def digger():
    """three looks for the bald digger, painted small like the poet's eyes, not as white ovals: look (up at him, one brow), down (at his shoes, or at the work), scorn (nose up, lids low, away)"""
    import sys; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H]
    import numpy as np,skia,cv2; from bake_r3 import sk,path,st,fl,lay; from bakelib import src,save
    d='assets/cut/s02/cast4/builder1/'; a=src(d+'head.png').copy(); h,w=a.shape[:2]
    m=np.zeros((h,w),np.uint8); cv2.ellipse(m,(408,420),(92,74),0,0,360,255,-1); base=a.copy(); base[...,:3]=cv2.inpaint(np.clip(a[...,:3],0,255).astype(np.uint8),m,9,cv2.INPAINT_TELEA); n=np.random.RandomState(2).randn(h,w,1).astype(np.float32); n=cv2.GaussianBlur(n,(0,0),1.6)[...,None]; n/=n.std(); k=cv2.GaussianBlur(m,(0,0),9)[...,None]/255.
    base[...,:3]=np.clip(base[...,:3]+n*5*k,0,255); base[...,3]=a[...,3]
    INKC=(52,32,26)
    def eye(c,x,y,ew,eh,px,py,lid,brow,kr=.40):
        q=skia.Path(); q.moveTo(x-ew/2,y+2); q.cubicTo(x-ew*.25,y-eh*.75,x+ew*.25,y-eh*.75,x+ew/2,y+4); q.cubicTo(x+ew*.2,y+eh*.55,x-ew*.25,y+eh*.55,x-ew/2,y+2); q.close()
        c.drawPath(q,fl((226,212,192))); c.save(); c.clipPath(q,True); r=eh*kr; c.drawCircle(x+px,y+py,r,fl((92,62,40))); c.drawCircle(x+px,y+py,r*.58,fl((34,22,20))); c.drawCircle(x+px-r*.35,y+py-r*.35,r*.18,fl((236,226,210))); c.drawRect(skia.Rect.MakeLTRB(x-ew,y-eh,x+ew,y-eh*.5+eh*lid),fl((206,142,118))); c.restore()
        yy=y-eh*.5+eh*lid; e=skia.Path(); e.moveTo(x-ew*.53,y+3); e.quadTo(x-ew*.1,min(yy-2,y-eh*.1)-eh*.10,x+ew*.53,y+3); c.drawPath(e,st(6.5)); e=skia.Path(); e.moveTo(x-ew*.45,y+5); e.cubicTo(x-ew*.2,y+eh*.52,x+ew*.2,y+eh*.52,x+ew*.45,y+6); c.drawPath(e,st(2.6)); e=skia.Path(); e.moveTo(x-ew*.5,y-eh*.45); e.quadTo(x,y-eh*1.05,x+ew*.5,y-eh*.40); c.drawPath(e,st(2.4))
        b=skia.Path(); b.moveTo(x-ew*.62,y-eh*.85+brow[0]); b.quadTo(x-ew*.05,y-eh*1.5+brow[1],x+ew*.60,y-eh*.95+brow[2]); c.drawPath(b,st(9)); 
    P=dict(look=((19,2),.18,(0,-12,2)),down=((13,14),.46,(8,8,12)),scorn=((21,4),.50,(-12,-18,16)))
    r=json.load(open(d+'rig.json'))
    for k_,((px,py),lid,br) in P.items():
        def draw(c): eye(c,404,424,92,60,px,py,lid,br); eye(c,497,424,46,50,px*.5,py,lid,[v*.6 for v in br])
        save(d+f'head7_{k_}.png',lay(base,sk(w,h,draw))); r['parts']['head']['faces'][{'look':'look7'}.get(k_,k_)]=f'head7_{k_}.png'
    for k_,(px,py),lid,br in(('feel',(6,-16),-.3,(-14,-22,-10)),('see',(20,12),-.3,(-16,-24,-10))):      # the two older faces keep their mouths and get the same painted eyes, wide open
        o=src(d+f'head_{k_}.png'); Y=np.mgrid[0:h,0:w][0]; g=np.clip((512-Y)/24.,0,1)[...,None]; o[...,:3]=o[...,:3]*(1-g)+base[...,:3]*g; o[...,3]=np.maximum(o[...,3],base[...,3])
        def draw(c): eye(c,404,424,100,104,px,py,-.3,br,.21); eye(c,497,424,52,84,px*.5,py,-.3,[v*.6 for v in br],.21)
        save(d+f'head7_{k_}.png',lay(o,sk(w,h,draw))); r['parts']['head']['faces'][k_]=f'head7_{k_}.png'
    json.dump(r,open(d+'rig.json','w'))
def poet(d='assets/cut/s02/cast4/poet/',rimc=(46,28,30),crease=(66,34,34)):
    """the poet hides behind his book: a raised sleeve of his own cloth with his own hand, and the outside of the open book (two boards, a spine, gold lines, no writing)"""
    import sys; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H]
    import numpy as np,skia,cv2; from bake_r3 import sk,st,fl,lay; from bakelib import src,save
    T=src(d+'torso.png'); f=src(d+'foreR.png'); W,Hh=460,740; X0,Y0=430,0      # canvas pixel (0,0) = torso pixel (X0,Y0-160)
    Y,X=np.mgrid[0:Hh,0:W].astype(np.float32); C=lambda x,y:np.array([x-150-X0,y-350+160.],np.float32)      # from the sheet I drew it on
    S,E,Wr=C(742,628),C(862,770),C(800,560); fold=np.clip(T[320:640,150:262,:3],0,255); fold=np.concatenate([fold,fold[:,::-1]],1)
    def cap(a,b,ra,rb):
        e=b-a; L=float(np.hypot(*e)); e=e/L; u=np.clip(((X-a[0])*e[0]+(Y-a[1])*e[1])/L,0,1); v=(X-a[0])*-e[1]+(Y-a[1])*e[0]; dd=np.hypot(X-a[0]-e[0]*L*u,Y-a[1]-e[1]*L*u); r=ra+(rb-ra)*u; t=((X-a[0])*e[0]+(Y-a[1])*e[1]); return r-dd,v/r,t
    F=np.zeros((Hh,W,4),np.float32)
    for a,b,ra,rb in((S,E,78,74),(E,Wr,72,50)):
        g,v,t=cap(a,b,ra,rb); m=np.clip(g+.5,0,1); mx=(np.clip((v+1)*110+5*np.sin(t*.03),0,222)).astype(np.float32); my=np.abs(np.mod(t*1.0+200,636)-318).astype(np.float32); c=cv2.remap(fold.astype(np.float32),mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); c=c*(1.04-.30*np.clip(v,-1,1)[...,None]**1)*(1-.25*np.abs(v[...,None])**4)
        e=np.clip((7-g)/3.,0,1)[...,None]*.8; c=c*(1-e)+np.array(rimc)*e; F=lay(F,np.dstack([c,m*255]))
    def cuff(c):
        e=(Wr-E)/np.hypot(*(Wr-E)); n=np.array([-e[1],e[0]]); 
        for k,(w,col) in enumerate(((22,(40,44,60)),(15,(222,218,214)))): q=skia.Path(); a=Wr-n*46; b=Wr+n*46; m=Wr+e*16; q.moveTo(*map(float,a)); q.quadTo(*map(float,m),*map(float,b)); c.drawPath(q,st(w,col))
        for u in(0,1,2): a=E+np.array([-52+9*u,-34-20*u]); b=a+np.array([46.-6*u,30.-4*u]); q=skia.Path(); q.moveTo(*map(float,a)); q.quadTo(float(a[0]+26),float(a[1]+4),*map(float,b)); c.drawPath(q,st(3.4,crease))      # the creases in the crook of the elbow
    F=lay(F,sk(W,Hh,cuff))
    m=np.zeros(f.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32([[40,66],[56,44],[92,38],[128,40],[148,58],[142,92],[120,118],[84,124],[56,112],[42,92]])],255); m=cv2.GaussianBlur(m,(0,0),1.); h=f.copy(); h[...,3]*=m/255.; pm=h.copy(); pm[...,:3]*=pm[...,3:]/255; k=1.12; an=np.radians(38); wr=np.array([134.,98.]); to=Wr+(Wr-E)/np.hypot(*(Wr-E))*10; c_,s_=np.cos(an)*k,np.sin(an)*k; M=np.array([[c_,-s_,to[0]-(c_*wr[0]-s_*wr[1])],[s_,c_,to[1]-(s_*wr[0]+c_*wr[1])]]); Q=cv2.warpAffine(pm,M,(W,Hh),flags=cv2.INTER_CUBIC); Q=np.clip(Q,0,255); Q[...,:3]=np.where(Q[...,3:]>1,Q[...,:3]*255/np.maximum(Q[...,3:],1),0)
    F=lay(F,Q); g=cv2.GaussianBlur(cv2.dilate(F[...,3],np.ones((5,5),np.uint8)),(0,0),1.); F=lay(np.dstack([np.full(F.shape[:2],150.),np.full(F.shape[:2],126.),np.full(F.shape[:2],92.),g]).astype(np.float32),F); save(d+'armUp.png',F)
    # the book from outside
    bw,bh=430,300; tx=np.clip(src('assets/cut/s02/cast4/poet/head.png')[30:90,190:270,:3],0,255); tx=cv2.resize(tx.mean(-1),(bw,bh),interpolation=cv2.INTER_CUBIC); r=np.random.RandomState(6); nz=cv2.GaussianBlur(r.randn(bh,bw).astype(np.float32),(0,0),1.2); nz/=nz.std(); wv=cv2.GaussianBlur(r.randn(bh,bw).astype(np.float32),(0,0),16); wv/=wv.std(); L=np.clip(.86+.05*nz+.09*wv,.5,1.3)[...,None]
    def shape(dx=0,dy=0,k=0):
        q=skia.Path(); q.moveTo(14+dx-k,34+dy-k); q.quadTo(120,12+dy-k,bw/2,30+dy-k); q.quadTo(bw-120,12+dy-k,bw-14+dx+k,34+dy-k); q.lineTo(bw-20+dx+k,bh-22+dy+k); q.quadTo(bw-120,bh-40+dy+k,bw/2,bh-20+dy+k); q.quadTo(120,bh-40+dy+k,20+dx-k,bh-22+dy+k); q.close(); return q
    def pages(c):
        c.drawPath(shape(0,-9,0),fl((222,206,172))); c.drawPath(shape(0,-9,0),st(3,(70,46,30)))
        for i in range(3): c.drawPath(shape(0,-7+2.4*i,-1),st(.9,(150,122,84)))
    def cover(c): c.drawPath(shape(),fl((96,54,34)))
    def lines(c):
        c.save(); c.clipPath(shape(),True)
        for x0,x1 in((30,bw/2-24),(bw/2+24,bw-30)):
            for o,w_ in((0,4.5),(11,1.8)): c.drawRect(skia.Rect.MakeLTRB(x0+o,52+o,x1-o,bh-52-o),st(w_,(186,140,62)))
            for x,y in((x0,52),(x1,52),(x0,bh-52),(x1,bh-52)): c.drawCircle(x,y,8,fl((206,160,76))); c.drawCircle(x,y,8,st(2,(60,34,20)))
            mx,my=(x0+x1)/2,bh/2; q=skia.Path(); q.moveTo(mx,my-34); q.lineTo(mx+24,my); q.lineTo(mx,my+34); q.lineTo(mx-24,my); q.close(); c.drawPath(q,fl((186,140,62),150)); c.drawPath(q,st(2.4,(70,40,24)))
        for x in(bw/2-13,bw/2+13): c.drawLine(x,0,x,bh,st(3,(48,28,20)))
        for y in(74,124,176,226): c.drawLine(bw/2-12,y,bw/2+12,y,st(5,(70,38,24)))
        c.restore(); c.drawPath(shape(),st(5,(44,26,20)))
    K=sk(bw,bh,cover); K[...,:3]=np.clip(K[...,:3]*L*1.08*(1.08-.3*np.abs((np.mgrid[0:bh,0:bw][1]-bw*.4)/bw)[...,None]),0,255); save(d+'bookUp.png',lay(lay(sk(bw,bh,pages),K),sk(bw,bh,lines)))
    r=json.load(open(d+'rig.json')); P=r['parts']; P['bookUp']=dict(img='bookUp.png',pivot=[bw/2,bh/2],parent='torso',at=[470.,-8.],scale=.92,z=8.5,grp='hideface',rest=8); P['armUp']=dict(img='armUp.png',pivot=[float(S[0]),float(S[1])],parent='torso',at=[float(S[0]+X0),float(S[1]-160)],scale=1.,z=8.6,grp='hideface'); r.setdefault('hides',{})['hideface']=['foreR','book']; json.dump(r,open(d+'rig.json','w'))
def belt():
    """the torso without its left arm had a pale hole and a hard corner at the belt: cloth over it, and the belt goes on round the body"""
    import sys; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H]
    import numpy as np,skia,cv2; from bake_r3 import sk,st,lay; from bakelib import src,save
    d='assets/cut/s02/cast4/builder1/'; a=src(d+'torso_b.png').copy(); h,w=a.shape[:2]; Y,X=np.mgrid[0:h,0:w].astype(np.float32); al=a[...,3].copy()
    k=np.zeros((h,w),np.float32); cv2.ellipse(k,(268,212),(34,17),0,0,360,1.,-1); k=cv2.GaussianBlur(k,(0,0),3.)[...,None]
    c=cv2.remap(a[...,:3],X,np.clip(210-np.abs(Y-210)-34,0,h-1),cv2.INTER_LINEAR); a[...,:3]=a[...,:3]*(1-k)+c*k; a[...,3]=np.maximum(al,255*(k[...,0]>.4)*(X<297))
    def line(c_):
        q=skia.Path(); q.moveTo(205,231); q.cubicTo(232,235,262,230,293,222); c_.drawPath(q,st(6.5,(74,30,26))); q=skia.Path(); q.moveTo(212,234); q.cubicTo(236,238,264,233,292,225); c_.drawPath(q,st(2.,(40,18,18)))
        for x0,y0,x1,y1 in((252,240,246,300),(272,238,274,290),(236,240,226,276)): q=skia.Path(); q.moveTo(x0,y0); q.quadTo((x0+x1)/2+3,(y0+y1)/2,x1,y1); c_.drawPath(q,st(2.2,(112,34,36),190))
    save(d+'torso7_b.png',lay(a,sk(w,h,line),(al>40).astype(np.float32))); r=json.load(open(d+'rig.json')); r['parts']['torso']['faces']['one']='torso7_b.png'; json.dump(r,open(d+'rig.json','w'))
if __name__=='__main__': digger(); poet(); belt()
