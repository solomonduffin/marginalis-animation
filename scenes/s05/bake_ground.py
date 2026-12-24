"""s05: a sharp ground and a house that is drawn as firmly as the people (director, 23:38).
Ground: the earth of the Regensburg pages (ochre wash, dark brushed waves, yellow lights; weltchronik_cart, weltchronik_manna) painted anew at the size of the screen, stones and grass in the villagers' ink.
House: the same Spinola house, ink over its own lines, one side in the shade.   python scenes/s05/bake_ground.py ground house"""
import sys; sys.path.insert(0,'scenes/s02'); from bakelib import *; from bake_rim import noise; import skia
cv2.setNumThreads(4); C='assets/cut/s05/'; P='assets/plates/s05/'; W='research/raw/people/weltchronik_'
def ground():
    Wd,H=6300,780; R=np.random.RandomState(23); yy,xx=np.mgrid[0:H,0:Wd].astype(np.float32); v=yy/H
    top=39+noise(1,Wd,285,4)[0][None]*19+noise(1,Wd,90,5)[0][None]*6          # the same skyline as before
    d=np.clip((yy-top)/(H-top),0,1)
    st=[(0,(66,50,28)),(.05,(98,72,34)),(.14,(150,112,50)),(.32,(186,146,76)),(.62,(206,170,102)),(1,(196,158,92))]; col=np.stack([np.interp(d,[s[0] for s in st],[s[1][i] for s in st]) for i in range(3)],-1).astype(np.float32)
    old=cv2.resize(src('assets/plates/s05/_ground_old.png')[...,:3],(Wd,H),interpolation=cv2.INTER_CUBIC); lo=cv2.GaussianBlur(old,(0,0),14)-cv2.GaussianBlur(old,(0,0),160); col+=lo*.62          # a memory of the page's own patches
    col*=1+noise(H,Wd,520,8)[...,None]*.06
    # the wash itself, grain at the size it was painted
    g=quilt(W+'manna.jpg',[(1268,1452),(1530,1890),(2420,2636)],2836,3142,Wd,ov=60,seed=11)[...,:3]; g=np.concatenate([g,g[::-1],g],0)[:H,:Wd]; g2=quilt(W+'cart.jpg',[(1150,1480)],1450,1560,Wd,ov=60,seed=5)[...,:3]; g2=np.concatenate([g2,g2[::-1]]*5,0)[:H,:Wd]
    hp=lambda a,s:(a-cv2.GaussianBlur(a,(0,0),s)).mean(-1,keepdims=True); k=np.clip(d*2.2,.3,1)[...,None]; col+=hp(g,7)*.85*k+hp(g2,7)*.8*k
    cv=skia.Surface(Wd,H); c=cv.getCanvas(); c.clear(0)
    flow=lambda x,y0,s:y0+s*(34*np.sin(x/310+y0*.006)+15*np.sin(x/131+y0*.021+1.7)+5*np.sin(x/47+y0*.05))
    P_=lambda col,a,w:skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join,StrokeWidth=float(w),Color=skia.Color(*[int(q) for q in col],int(255*a)))
    def line(X,Y,p): q=skia.Path(); q.moveTo(float(X[0]),float(Y[0])); [q.lineTo(float(a),float(b)) for a,b in zip(X[1:],Y[1:])]; c.drawPath(q,p)
    def brush(x0,y0,L,wd,col,a,s):          # a loaded brush dragged along the wave: many bristles, dry at the end
        for j in range(int(5+wd*.8)):
            u=(R.rand()-.5); e0,e1=R.uniform(0,.16),R.uniform(.55,1.); X=np.linspace(x0+L*e0,x0+L*e1,26); t=(X-x0)/L; line(X,flow(X,y0,s)+u*wd*np.sin(np.pi*np.clip(t,.03,.97))**.6+R.normal(0,.5,26).cumsum()*.6,P_(col,a*R.uniform(.35,1),R.uniform(1.,4.2)*(.5+.6*s)))
    ys=39+(H-39)*np.linspace(0,1,64)**1.35; n=0
    for i,y0 in enumerate(ys[1:]):
        s=.30+1.05*(y0/H); m=int(26-15*(y0/H))
        for j in range(m):
            x0=R.uniform(-600,Wd); L=R.uniform(150,560)*(.45+s*.7); z=R.rand(); y=y0+R.uniform(-8,8)
            if z<.36: brush(x0,y,L,R.uniform(7,26)*s,(74,52,26),.20,s)
            elif z<.58: brush(x0,y,L*.8,R.uniform(4,13)*s,(128,86,32),.30,s)
            elif z<.76: brush(x0,y,L*.6,R.uniform(3,9)*s,(236,204,130),.34,s)
            elif z<.88: brush(x0,y,L*.45,R.uniform(3,7)*s,(248,232,190),.30,s)
            n+=1
    for i in range(520):          # short ticks of the pen, as under the cart
        y0=39+(H-60)*R.rand()**1.1; s=.35+1.*(y0/H); x=R.uniform(0,Wd); y=flow(x,y0,s); L=R.uniform(9,26)*s; a=R.uniform(-.5,.5)+(.5 if R.rand()<.5 else 2.4)
        for j in range(R.randint(2,5)): X=np.linspace(0,1,8); dx=j*7*s; line(x+dx+np.cos(a)*L*X,y+np.sin(a)*L*X*.55+3*s*X*X,P_((52,34,20),.62,R.uniform(1.,2.1)*(.6+s*.5)))
    def stone(x,y,r):
        k=10; an=np.linspace(0,2*np.pi,k,endpoint=False); rr=r*(1+R.uniform(-.17,.17,k)); X=x+np.cos(an)*rr*1.35; Y=y+np.sin(an)*rr*.78; q=skia.Path(); q.moveTo(float((X[-1]+X[0])/2),float((Y[-1]+Y[0])/2)); [q.quadTo(float(X[i]),float(Y[i]),float((X[i]+X[(i+1)%k])/2),float((Y[i]+Y[(i+1)%k])/2)) for i in range(k)]; q.close()
        sh=skia.Paint(AntiAlias=True,Color=skia.Color(44,28,18,150)); c.save(); c.translate(r*.45,r*.34); c.drawPath(q,sh); c.restore(); b=[(198,170,120),(178,146,98),(210,184,136)][R.randint(3)]; c.drawPath(q,skia.Paint(AntiAlias=True,Color=skia.Color(*b,255))); c.save(); c.clipPath(q,True)
        for j in range(int(5+r*.6)): u=j/(5+r*.6); line(np.array([x+r*(-.1+1.5*u),x+r*(-.9+1.5*u)]),np.array([y-r*.1+r*.55*u,y+r*.9]),P_((74,52,36),.72,max(1.,r*.055)))
        line(x-r*.8+np.linspace(0,1,8)*r*1.1,y-r*.36-np.sin(np.linspace(0,np.pi,8))*r*.2,P_((250,240,214),.85,max(1.2,r*.13))); c.restore(); c.drawPath(q,P_((46,30,20),.95,max(1.5,r*.085)))
    def tuft(x,y,h):
        for j in range(R.randint(6,12)):
            a=R.uniform(-.75,.75); l=h*R.uniform(.55,1.); X=np.linspace(0,1,9); bx=x+R.uniform(-.35,.35)*h; for_=((40,44,20),(104,112,40),(150,150,58))[j%3]; line(bx+np.sin(a)*l*X**1.7,y-l*X*np.cos(a*.7),P_(for_,.95,max(1.3,h*(.07 if j%3 else .055))))
        line(np.linspace(x-h*.5,x+h*.7,8),y+R.normal(0,.6,8),P_((44,30,18),.6,max(1.4,h*.06)))
    items=[]
    for i in range(170):
        y0=60+(H-90)*R.rand()**.9; s=.35+1.05*(y0/H); items.append((flow(R.uniform(0,1),y0,s),R.uniform(0,Wd),s,'s' if R.rand()<.55 else 't'))
    for y,x,s,k_ in sorted(items):
        if k_=='s':
            for j in range(R.randint(1,4)): stone(x+R.uniform(-46,46)*s,y+R.uniform(-9,9)*s,R.uniform(4.5,13)*s)
        else: tuft(x,y,R.uniform(17,34)*s)
    body=cv.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,3].copy()
    for i in range(150): x=R.uniform(0,Wd); tuft(x,float(np.interp(x,np.arange(Wd),top[0]))+3,R.uniform(7,17))          # grass on the skyline
    a=cv.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32); al=a[...,3:]/255; col=np.clip(col,0,255)*(1-al)+a[...,:3]*al          # toarray gives straight colour
    m=np.clip((yy-top)/2.+.5,0,1); e=np.clip(1-np.abs(yy-top-5)/6,0,1)[...,None]*.8; col=col*(1-e)+np.array([40,30,18])*e; m=np.maximum(m,np.where(body>0,0,al[...,0])); f=np.clip((d-.72)/.28,0,1)[...,None]; col*=1-.24*f
    save(P+'ground.png',np.dstack([np.clip(col,0,255),m*255]).astype(np.float32)); Image.fromarray(np.clip(col,0,255).astype(np.uint8)[:,1800:3720]).save('out/frames/s05d/newground.png'); print('ground',n)
def firm(a,off=0,shade=True):
    """ink over its own lines, one side in the shade"""
    h,w=a.shape[:2]; c=a[...,:3]; m=a[...,3]/255; pre=c*m[...,None]+np.array([120,88,56])*(1-m[...,None]); raw=pre; pre=cv2.bilateralFilter(cv2.bilateralFilter(pre.astype(np.float32),7,26,3),7,22,3); u=lambda s:cv2.GaussianBlur(pre,(0,0),s); o=pre+(pre-u(1.8))*1.0+(pre-u(9))*.40+(raw-pre)*.30; L=cv2.GaussianBlur(pre.mean(-1),(0,0),1.); dg=cv2.GaussianBlur(L,(0,0),1.)-cv2.GaussianBlur(L,(0,0),4.2); ink=np.clip((-dg-4.2)/7.5,0,1); k0=(ink>.12).astype(np.uint8); n_,l_,st_,_=cv2.connectedComponentsWithStats(k0); ink*=np.where(st_[l_,4]>46,1.,0.)*.72
    if shade:
        q=lambda pts,f:poly((h,w),[(x+off,y+off) for x,y in pts],f)
        side=q([(432,240),(400,78),(990,95),(990,840),(548,840),(540,640),(528,545),(470,400)],2.); o*=1-side[...,None]*np.array([.17,.20,.13]); wall=q([(548,548),(758,548),(764,840),(548,840)],2.5)+q([(700,436),(852,432),(846,800),(764,800),(757,540)],2.5); o*=1-np.clip(wall,0,1)[...,None]*np.array([.20,.22,.16])
        for p,k_,f in(([(536,545),(760,545),(760,606),(540,590)],.46,7),([(698,434),(850,430),(850,470),(712,480)],.46,6),([(236,250),(434,243),(446,268),(240,276)],.40,5),([(860,440),(885,440),(885,800),(862,800)],.28,6)): o*=1-q(p,f)[...,None]*k_*np.array([.9,1.,.95])
    ds=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); rim=np.clip(1-np.abs(ds-2.0)/2.2,0,1)*.88; k=np.maximum(ink,rim)[...,None]; o=o*(1-k)+np.array([50,31,20])*k; o=(o-128)*1.10+126; return np.dstack([np.clip(o,0,255),a[...,3]]).astype(np.float32)
def house():
    for s,d,off in(('assets/plates/s02/house_done.png','h2_done',0),('assets/plates/s02/house_half.png','h2_half',0),(C+'house_bald.png','h2_bald',0),(C+'roof.png','h2_roof',10)): save(C+d+'.png',firm(src(s),off)); print(d)
if __name__=='__main__':
    for s in sys.argv[1:]: globals()[s]()
