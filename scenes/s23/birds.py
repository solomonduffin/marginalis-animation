"""The pigeons, drawn after the painter's own (round head, full breast, dark bars on the wing): 9 drawings in 4 plumages, facing right, each with a broken line in its own darker colour (heavier below) and a light upper edge, like his painted ones; an even dark contour looked like a sticker. -> assets/cut/s23/birds3/<col>_<pose>.png, 480 x 480, origin = centre."""
import skia,numpy as np,math,os
OUT='assets/cut/s23/birds3/'; N=480          # birds/ is the older set without contour; it stays for version 2
COL=dict(ash=dict(body=(122,122,128),wing=(150,151,156),tip=(84,82,90),hi=(196,198,202),neck=(98,94,106),line=(92,88,94)),
 white=dict(body=(222,214,202),wing=(238,233,224),tip=(204,194,182),hi=(250,247,240),neck=(214,205,193),line=(118,98,82)),
 umber=dict(body=(88,80,78),wing=(112,102,98),tip=(64,57,58),hi=(158,148,140),neck=(74,66,68),line=(62,55,56)),
 roux=dict(body=(120,92,78),wing=(134,104,90),tip=(88,66,58),hi=(190,168,150),neck=(108,76,64),line=(84,62,54)))
LINE=dict(ash=(50,46,54),white=(74,60,50),umber=(34,28,30),roux=(52,32,26))
C=lambda c,a=1.:skia.Color4f(c[0]/255,c[1]/255,c[2]/255,a)
def smooth(P,close=True):
    P=[np.array(p,float) for p in P]; n=len(P); p=skia.Path(); p.moveTo(*map(float,P[0]))
    for i in range(n if close else n-1):
        a,b,c,d=P[(i-1)%n] if close or i else P[0],P[i],P[(i+1)%n],P[(i+2)%n] if close or i+2<n else P[-1]; q=b+(c-a)/6; r=c-(d-b)/6; p.cubicTo(*map(float,(*q,*r,*c)))
    if close: p.close()
    return p
class Draw:
    def __init__(s,cv,k,seed): s.c=cv; s.k=k; s.r=np.random.RandomState(seed)
    def fill(s,path,col,line=5.5,la=.42):
        s.c.drawPath(path,skia.Paint(skia.Color4f(*C(col)),AntiAlias=True)) if False else s.c.drawPath(path,skia.Paint(AntiAlias=True,Color4f=C(col)))
        if line: s.c.drawPath(path,skia.Paint(AntiAlias=True,Color4f=C(s.k['line'],la),Style=skia.Paint.kStroke_Style,StrokeWidth=line,StrokeJoin=skia.Paint.kRound_Join))
    def strokes(s,path,lines,cols,w=(3,7),a=(.35,.8)):
        """painted hairs along given lines, kept inside the shape"""
        s.c.save(); s.c.clipPath(path,doAntiAlias=True)
        for P in lines:
            j=s.r.normal(0,2.2,(len(P),2)); s.c.drawPath(smooth(np.array(P,float)+j,False),skia.Paint(AntiAlias=True,Color4f=C(cols[s.r.randint(len(cols))],s.r.uniform(*a)),Style=skia.Paint.kStroke_Style,StrokeWidth=float(s.r.uniform(*w)),StrokeCap=skia.Paint.kRound_Cap))
        s.c.restore()
    def wing(s,root0,wrist,tip,root1,far=False,nf=7,depth=16):
        """root0 front of the root, wrist, tip, root1 back of the root. The trailing edge is a row of feathers."""
        k=s.k; r0,w,t,r1=[np.array(p,float) for p in(root0,wrist,tip,root1)]; tr=[]; mid=(t+r1)/2+(w-(t+r1)/2)*.10; out=(t+r1)/2-w; out/=np.linalg.norm(out)+1e-6
        for i in range(nf+1):
            u=i/nf; b=(1-u)**2*t+2*u*(1-u)*(mid+out*np.linalg.norm(t-r1)*.16)+u*u*r1; tr.append(b)
        edge=[]; 
        for i in range(nf):
            a,b=tr[i],tr[i+1]; m=(a+b)/2+out*depth*(1-.45*i/nf); edge+=[tuple(a+(b-a)*.18+out*depth*.55*(1-.4*i/nf)),tuple(m),tuple(b)]
        P=[r0,r0+(w-r0)*.55+np.array([4,0]),w,w+(t-w)*.5-out*7,t]+[np.array(e) for e in edge]+[r1]; path=smooth(P); dk=(lambda c:tuple(int(v*.80) for v in c)) if far else (lambda c:c)
        s.fill(path,dk(k['wing']),4.5); L=[]
        for i in range(nf):       # flight feathers, dark at the ends
            b=np.array(edge[3*i+1]); o=w+(r0-w)*(i/nf)*.9; L.append((i,o,b))
        s.c.save(); s.c.clipPath(path,doAntiAlias=True)
        for i,o,b in L:
            n=np.array([-(b-o)[1],(b-o)[0]]); n=n/(np.linalg.norm(n)+1e-6)
            for q in range(5): e=o+(b-o)*s.r.uniform(.55,.7); s.c.drawPath(smooth([e+n*s.r.uniform(-7,7),o+(b-o)*.82+n*s.r.uniform(-6,6),b+(b-o)*.04+n*s.r.uniform(-5,5)],False),skia.Paint(AntiAlias=True,Color4f=C(dk(k['tip']),.55),Style=skia.Paint.kStroke_Style,StrokeWidth=5.5,StrokeCap=skia.Paint.kRound_Cap))
            s.c.drawPath(smooth([o+(b-o)*.18-n*5,o+(b-o)*.55-n*6,o+(b-o)*.93-n*6],False),skia.Paint(AntiAlias=True,Color4f=C(dk(k['hi']),.8),Style=skia.Paint.kStroke_Style,StrokeWidth=3.4,StrokeCap=skia.Paint.kRound_Cap))
            s.c.drawPath(smooth([o+(b-o)*.35+n*7,o+(b-o)*.7+n*8,b+n*7],False),skia.Paint(AntiAlias=True,Color4f=C(dk(k['line']),.6),Style=skia.Paint.kStroke_Style,StrokeWidth=2.4,StrokeCap=skia.Paint.kRound_Cap))
        for q in range(16):       # small coverts near the front edge
            u=s.r.uniform(.05,1); a=r0+(w-r0)*u if s.r.rand()<.6 else w+(t-w)*u*.6; d=out*s.r.uniform(6,34); s.c.drawPath(smooth([a+d*.3,a+d],False),skia.Paint(AntiAlias=True,Color4f=C(dk(k['hi'] if s.r.rand()<.6 else k['body']),.7),Style=skia.Paint.kStroke_Style,StrokeWidth=4.2,StrokeCap=skia.Paint.kRound_Cap))
        s.c.restore()
    def tail(s,a,b,spread,far=0):
        k=s.k; a,b=np.array(a,float),np.array(b,float); d=b-a; n=np.array([-d[1],d[0]])/np.linalg.norm(d); P=[a+n*11,b+n*spread-d*.06,b+n*spread*.35+d*.05,b-n*spread*.35+d*.05,b-n*spread-d*.06,a-n*11]; p=smooth(P); s.fill(p,k['wing'],4.5)
        s.strokes(p,[[a+n*j*.35,a+d*.6+n*j*.8,b+d*.1+n*j] for j in np.linspace(-spread,spread,9)],[k['hi'],k['tip'],k['line'],k['body']],(2.5,5),(.45,.8)); s.strokes(p,[[b-d*.12-n*spread*1.2,b-d*.1,b-d*.12+n*spread*1.2]],[k['tip']],(9,10),(.75,.8))
    def body(s,P,head,beak,hr=18,hairs=None):
        k=s.k; p=smooth(P); s.fill(p,k['body'],5); s.strokes(p,hairs or [],[k['hi'],k['wing'],k['tip'],k['body']],(4,9),(.25,.55))
        h=skia.Path(); h.addOval(skia.Rect.MakeLTRB(head[0]-hr*1.1,head[1]-hr,head[0]+hr*1.1,head[1]+hr)); b=np.array(beak,float); hd=np.array(head,float); d=(b-hd)/np.linalg.norm(b-hd); n=np.array([-d[1],d[0]]); q=skia.Path(); q.moveTo(*map(float,hd+d*hr*.8+n*7)); q.lineTo(*map(float,b)); q.lineTo(*map(float,hd+d*hr*.8-n*6)); q.close(); s.c.drawPath(q,skia.Paint(AntiAlias=True,Color4f=C((176,120,92)))); s.c.drawPath(q,skia.Paint(AntiAlias=True,Color4f=C(k['line'],.8),Style=skia.Paint.kStroke_Style,StrokeWidth=2.5))
        s.fill(h,k['neck'],4.5); s.strokes(h,[[hd+np.array([-hr,y]),hd+np.array([hr*.6,y-3])] for y in(-9,-3,5,10)],[k['hi'],k['body']],(4,6),(.35,.6)); e=hd+d*hr*.35-np.array([0,4]); s.c.drawCircle(float(e[0]),float(e[1]),4.6,skia.Paint(AntiAlias=True,Color4f=C((206,96,52)))); s.c.drawCircle(float(e[0]),float(e[1]),2.6,skia.Paint(AntiAlias=True,Color4f=C((26,20,22))))
    def feet(s,x,y):
        for dx in(-9,9): s.c.drawLine(x+dx,y-18,x+dx,y,skia.Paint(AntiAlias=True,Color4f=C((158,84,66)),StrokeWidth=5,Style=skia.Paint.kStroke_Style)); s.c.drawLine(x+dx-6,y,x+dx+9,y,skia.Paint(AntiAlias=True,Color4f=C((158,84,66)),StrokeWidth=5,Style=skia.Paint.kStroke_Style))
FB=[(72,-24),(66,8),(30,30),(-20,28),(-66,10),(-72,-4),(-30,-20),(20,-26),(50,-34)]           # body in the air
FH=[[(60,-10),(10,-14),(-55,-2)],[(60,8),(10,14),(-50,8)],[(50,18),(0,24),(-40,16)],[(58,0),(20,2),(-20,4)]]
def pose(d,n):
    if n=='up': d.wing((52,-20),(78,-104),(38,-214),(6,-22),True); d.tail((-58,2),(-138,-4),20); d.body(FB,(80,-34),(112,-28),hairs=FH); d.wing((34,-16),(34,-112),(-46,-214),(-28,-8))
    elif n=='mid': d.wing((52,-20),(88,-74),(10,-160),(0,-22),True); d.tail((-58,2),(-138,0),26); d.body(FB,(80,-30),(112,-24),hairs=FH); d.wing((40,-8),(62,48),(-52,128),(-30,8))
    elif n=='down': d.wing((56,-2),(92,66),(62,150),(14,10),True); d.tail((-58,2),(-136,14),18); d.body(FB,(80,-36),(112,-32),hairs=FH); d.wing((38,-10),(48,82),(-22,190),(-30,6))
    elif n=='bank': d.wing((40,-16),(66,-96),(-34,-216),(-16,-14),True,8); d.tail((-54,0),(-134,0),36); d.body(FB,(80,-10),(112,-6),hairs=FH); d.wing((40,6),(62,90),(-40,208),(-18,14),False,8)
    elif n=='land':
        c=d.c; c.save(); c.rotate(-34); d.wing((44,-20),(40,-108),(-34,-196),(0,-20),True); d.tail((-54,4),(-126,16),42); d.body(FB,(80,-34),(110,-20),hairs=FH); d.wing((26,-14),(0,-108),(-94,-168),(-32,-6)); c.restore(); d.feet(6,60)
    elif n in('sit','look'):       # like the painter's: round head, full breast, the tail over the ridge. Feet at y=+70
        up=0 if n=='sit' else -18; d.tail((-52,40),(-126,74),13); d.feet(16,72); B=[(44,-40+up),(64,-6),(56,34),(18,58),(-30,54),(-66,42),(-52,10),(-18,-16),(12,-44+up)]
        d.body(B,(36,-62+up),(68,-54+up*1.1),21,[[(40,-20),(52,10),(30,44)],[(30,-20),(40,10),(14,46)],[(20,-26),(26,0),(0,40)]])
        p=smooth([(22,-22),(16,20),(-30,46),(-96,62),(-78,34),(-40,2),(-4,-24)]); d.fill(p,d.k['wing'],4.5); d.strokes(p,[[(16,-10+q*9),(-24,6+q*10),(-80,40+q*7)] for q in range(5)],[d.k['hi'],d.k['body'],d.k['tip']],(4,7),(.45,.8)); d.strokes(p,[[(-6,-16),(-2,14),(-22,42)],[(-28,0),(-24,20),(-44,46)]],[d.k['tip']],(8,10),(.8,.95))
    elif n=='peck':       # on the floor, head down in the straw. Feet at y=+72 as in 'sit'
        d.tail((-52,18),(-124,8),15); d.feet(6,72); B=[(40,4),(62,34),(44,58),(6,60),(-34,48),(-66,26),(-50,-2),(-14,-18),(18,-14)]
        d.body(B,(70,46),(92,72),18,[[(36,10),(46,30),(26,48)],[(20,0),(26,24),(0,46)],[(6,-8),(10,18),(-16,40)]])
        p=smooth([(18,-6),(16,24),(-26,40),(-96,34),(-80,10),(-42,-10),(-6,-14)]); d.fill(p,d.k['wing'],4.5); d.strokes(p,[[(14,-2+q*8),(-24,2+q*8),(-82,14+q*6)] for q in range(5)],[d.k['hi'],d.k['body'],d.k['tip']],(4,7),(.45,.8)); d.strokes(p,[[(-6,-8),(-4,16),(-22,32)],[(-30,-4),(-28,14),(-46,30)]],[d.k['tip']],(8,10),(.8,.95))
    elif n=='open':       # the start: neck long, wings half out
        d.wing((46,-34),(62,-104),(14,-150),(4,-26),True,6); d.tail((-52,34),(-128,52),20); d.feet(14,72); d.body([(56,-44),(66,-6),(50,30),(14,50),(-32,46),(-66,34),(-48,6),(-14,-18),(26,-46)],(60,-72),(92,-70),20,[[(44,-20),(48,10),(26,40)],[(30,-20),(34,10),(8,42)]]); d.wing((22,-26),(-8,-104),(-92,-134),(-34,10),False,6)
def make():
    os.makedirs(OUT,exist_ok=True); S=2; sheet=np.zeros((4*240,9*240,3),np.uint8)+np.array([168,186,200],np.uint8)
    for j,(c,k) in enumerate(COL.items()):
        for i,n in enumerate(('sit','look','peck','open','up','mid','down','bank','land')):
            a=np.zeros((N*S,N*S,4),np.uint8); su=skia.Surface(a); cv=su.getCanvas(); cv.scale(S,S); cv.translate(N/2,N/2); pose(Draw(cv,k,j*10+(i if i<3 else i-1)+1),n); su.flushAndSubmit() if hasattr(su,'flushAndSubmit') else None; b=a.astype(np.float32).reshape(N,S,N,S,4).mean((1,3)); al=b[...,3:]
            if skia.kN32_ColorType==skia.kBGRA_8888_ColorType: b=b[...,[2,1,0,3]]
            rgb=b[...,:3]*255/np.maximum(al,1); r=np.random.RandomState(j*31+i); import cv2
            g=cv2.GaussianBlur(r.normal(0,1,(N,N)).astype(np.float32),(0,0),1.4); g2=cv2.resize(r.normal(0,1,(40,40)).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC); rgb=rgb*(1+(.09*g/g.std()+.09*g2)*(.45 if c=='white' else 1.))[...,None]; wob=cv2.GaussianBlur(r.normal(0,1,(N,N,2)).astype(np.float32),(0,0),6); wob=wob/wob.std()*2.6; Yg,Xg=np.mgrid[0:N,0:N].astype(np.float32); pm=cv2.remap(np.dstack([rgb*al/255,al]).astype(np.float32),Xg+wob[...,0],Yg+wob[...,1],cv2.INTER_LINEAR); pm=cv2.GaussianBlur(pm,(0,0),1.6); al=pm[...,3:]; rgb=pm[...,:3]*255/np.maximum(al,1)
            A=np.clip((al[...,0]/255-.25)/.45,0,1); di=cv2.distanceTransform((A>.5).astype(np.uint8),cv2.DIST_L2,5); top=cv2.warpAffine(di,np.float32([[1,0,4],[0,1,13]]),(N,N)); lit=(np.clip((9-top)/6,0,1)*np.clip((di-5)/4,0,1))[...,None]*.55; rgb=rgb*(1-lit)+np.minimum(255,np.array(k['hi'],np.float32)*1.12)*lit
            br=cv2.GaussianBlur(r.normal(0,1,(N,N)).astype(np.float32),(0,0),11); br=np.clip(.42+.42*br/br.std(),0,1); under=np.clip(.55+(np.mgrid[0:N,0:N][0]-N/2)/(N*.45),.25,1); lw=.85 if c=='white' else .55; ys_=np.where(A.max(1)>.5)[0]; lo_=np.clip((np.mgrid[0:N,0:N][0]-ys_[0])/max(1.,ys_[-1]-ys_[0]),0,1); lo_=(np.clip(lo_-.45,0,1)*np.clip(1-(di-6)/40.,.35,1)*.62)[...,None]; rgb=rgb*(1-lo_)+rgb*np.array((.66,.56,.50),np.float32)*lo_; ln=(np.clip((6.2-di)/3.4,0,1)*br*under*.85)[...,None]; rgb=rgb*(1-ln)+(np.array(LINE[c],np.float32)*lw+np.array(k['tip'],np.float32)*(1-lw))*ln; al=(A*255)[...,None]          # the contour lies inside the shape
            o=np.dstack([np.clip(rgb,0,255),al[...,0]]).astype(np.uint8); from PIL import Image; Image.fromarray(o).save(OUT+f'{c}_{n}.png'); im=Image.fromarray(o).resize((240,240),Image.LANCZOS); s=Image.fromarray(sheet[j*240:j*240+240,i*240:i*240+240]); s.paste(im,(0,0),im); sheet[j*240:j*240+240,i*240:i*240+240]=np.asarray(s)
    from PIL import Image; os.makedirs('out/tmp_s23',exist_ok=True); Image.fromarray(sheet).save('out/tmp_s23/birdsheet.png')
if __name__=='__main__': make()
