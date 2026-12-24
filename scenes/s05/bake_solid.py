"""Three things that make 0-3 s and the finished house read (24 December, 00:30):
  fool    assets/cut/s05/fool_sun: the shared Fool re-inked for the bright disc: tan becomes russet, worn blue becomes whole blue, the pale paper edge becomes ink. Same drawing, same joints, same faces
  sun     sun2q_asleep, sun2q_awake: the engraved face with its ink half drowned in the gold, for as long as he hangs before it
  heads   b1_wow, b2_wow: the two builders of s02 with their eyes and mouths wide open, painted over their own heads at 4 and 3 times the size
python scenes/s05/bake_solid.py [fool sun heads]"""
import os,sys,json,shutil,numpy as np,cv2; cv2.setNumThreads(4)
C='assets/cut/s05/'; F='assets/cut/fool/motley/'
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1)); bl=lambda a,s:cv2.GaussianBlur(a,(0,0),s); A=lambda *c:np.array(c,np.float32)
def rd(f): a=cv2.imread(f,-1).astype(np.float32)/255; return a[...,2::-1].copy(),a[...,3].copy()
def wr(f,c,m): cv2.imwrite(f,(np.dstack([np.clip(c[...,::-1],0,1),np.clip(m,0,1)])*255).round().astype(np.uint8))
def fool():
    O=C+'fool_sun/'; os.makedirs(O,exist_ok=True); r=json.load(open(F+'rig.json',encoding='utf-8')); keep={}
    for n,p in r['parts'].items():
        if p.get('grp') in('marotte','robe','openL','openR','crown'): continue
        keep[n]=p; fs=set([p['img']]+list(p.get('faces',{}).values()))
        for f in fs:
            if p.get('faces'): shutil.copy(F+f,O+f); continue
            c,m=rd(F+f); h,w=m.shape; hi,lo=c.max(-1),c.min(-1); s=(hi-lo)/np.maximum(hi,.02); l=c@A(.299,.587,.114); R,G,B=c[...,0],c[...,1],c[...,2]; hu=(G-B)/np.maximum(R-B,.02)
            if n=='h_compass': wr(O+f,np.clip((c-.5)*1.25+.42,0,1)*A(.80,.60,.36),m); continue
            blue=ss(.0,.10,B-R); red=ss(.40,.54,R-G); warm=(1-blue)*(1-red); u=ss(.12,.86,l)[...,None]
            tan=A(.13,.055,.025)*(1-u)+A(.68,.36,.115)*u; skin=ss(.47,.36,hu)*ss(.05,.12,R-B)
            if n=='head':
                y,x=np.mgrid[0:h,0:w]; e=((x-368)/350.)**2+((y-640)/450.)**2; skin=ss(1.04,.94,e)
            elif n=='handR': skin=skin*0+1
            elif n!='foreL': skin=skin*0
            sk=np.clip((c-.5)*1.22+.44,0,1)*A(.97,.88,.80); w3=warm[...,None]; q=c*(1-w3)+(tan*(1-skin[...,None])+sk*skin[...,None])*w3
            bb=bl(blue*m,24*h/600)/np.maximum(bl(m,24*h/600),.05); worn=np.maximum(ss(.30,.48,bb)*ss(.46,.34,s),ss(.60,.80,bb))*warm*(1-skin); wv=A(.20,.45,.60)*(.55+.55*l[...,None]); q=q*(1-worn[...,None])+wv*worn[...,None]
            d=blue[...,None]; q=q*(1-d)+np.clip(q*A(.72,.86,.98)*(1.06),0,1)*d
            dt=cv2.distanceTransform((cv2.copyMakeBorder(m,1,1,1,1,cv2.BORDER_CONSTANT,value=0)>.35).astype(np.uint8),cv2.DIST_L2,5)[1:-1,1:-1]; W=(9. if n=='head' else 3.2)*(3 if n=='head' else 1); pale=ss(.40,.58,l)*ss(.62,.40,s); ed=ss(W*2.6,W*1.2,dt)*np.maximum(pale,ss(W*1.3,W*.7,dt)); q=q*(1-ed[...,None])+A(.13,.055,.03)*ed[...,None]
            wr(O+f,q,m)
    r['parts']=keep; r['hides']={k:v for k,v in r.get('hides',{}).items() if k=='compass'}; json.dump(r,open(O+'rig.json','w',encoding='utf-8')); print('fool_sun',len(keep),'parts')
def sun():
    for n in('asleep','awake'):
        c,m=rd(C+f'sun2_{n}.png'); h,w=m.shape; hi=cv2.dilate(bl(c,1.2),np.ones((19,19))); hi=bl(hi,8); y,x=np.mgrid[0:h,0:w]; X,Y=(x-w/2)/w,(y-h/2)/h
        k=.68-.10*np.exp(-(((np.abs(X)-.13)/.09)**2+((Y+.045)/.05)**2)); q=c+(hi*.97-c)*k[...,None]; wr(C+f'sun2q_{n}.png',q,m); print(n)
def heads():
    import skia
    rs=np.random.RandomState(3)
    def paint(src,k,out,fn,fix=None):
        c,m=rd(src); h,w=m.shape; c=c*m[...,None]; c=cv2.resize(c,(w*k,h*k),interpolation=cv2.INTER_CUBIC); m=np.clip(cv2.resize(m,(w*k,h*k),interpolation=cv2.INTER_CUBIC),0,1); c=np.clip(c/np.maximum(m,.03)[...,None],0,1)
        if fix: c=fix(c,m)
        sh=bl(c,1.1); c=np.clip(c+(c-sh)*.6,0,1); a=np.dstack([c[...,::-1],np.ones(m.shape)]); b=(a*255).astype(np.uint8).copy(order='C'); s=skia.Surface(b,colorType=skia.kBGRA_8888_ColorType); fn(s.getCanvas()); q=b[...,2::-1].astype(np.float32)/255
        H,WW=m.shape; yy,xx=np.mgrid[0:H,0:WW].astype(np.float32); n1,n2=(bl(rs.randn(H,WW).astype(np.float32),5) for _ in(0,1)); q=cv2.remap(q,xx+n1/n1.std()*1.5,yy+n2/n2.std()*1.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)      # an old, uneven hand
        g=bl(rs.randn(*m.shape).astype(np.float32),1.3); q=q*(1+.10*g/np.abs(g).max()*2)[...,None]; wr(C+out,q,m); print(out,q.shape)
    P=lambda col,w=0,al=255,b=.9:skia.Paint(AntiAlias=True,Color=skia.Color(*[int(255*v) for v in col],al),Style=skia.Paint.kStroke_Style if w else skia.Paint.kFill_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,b))
    INK=(.23,.12,.07); W=(.88,.82,.69)
    def brush(cv,pts,w,col=INK,al=245):
        """a brush line, thin at both ends, a little uneven"""
        p=np.array(pts,float); n=60
        for i in range(n):
            t=i/(n-1); q=(1-t)**2*p[0]+2*t*(1-t)*p[1]+t*t*p[2]; r=w*.5*(.35+.65*np.sin(np.pi*t)**.7)*(1+.14*np.sin(i*1.7+w)); cv.drawCircle(float(q[0]),float(q[1]),float(r),P(col,0,al,.7))
    def eye(cv,x,y,rx,ry,lx,ly,skin):
        cv.drawOval(skia.Rect.MakeLTRB(x-rx*1.35,y-ry*1.45,x+rx*1.35,y+ry*1.4),P(skin,0,235,rx*.16)); o=skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry); cv.drawOval(o,P(W)); cv.save(); cv.clipPath(skia.Path().addOval(o),True); cv.drawOval(skia.Rect.MakeLTRB(x-rx,y-ry*1.35,x+rx,y-ry*.25),P((.62,.50,.38),0,120,rx*.15)); cv.drawCircle(x+lx,y+ly,rx*.40,P((.24,.13,.07))); cv.drawCircle(x+lx,y+ly,rx*.22,P((.06,.03,.02))); cv.drawCircle(x+lx-rx*.14,y+ly-rx*.15,rx*.09,P((1,1,.96),0,240,.5)); cv.restore()
        brush(cv,((x-rx*1.05,y+ry*.15),(x-rx*.1,y-ry*2.05),(x+rx*1.05,y+ry*.1)),rx*.24); brush(cv,((x-rx*.95,y+ry*.2),(x,y+ry*1.85),(x+rx*.98,y+ry*.15)),rx*.13); brush(cv,((x-rx*.7,y+ry*1.45),(x,y+ry*2.0),(x+rx*.75,y+ry*1.4)),rx*.08,INK,130)
    def b1(cv):
        sk=(.74,.58,.45); eye(cv,262,424,56,52,16,-12,sk); eye(cv,440,440,48,50,14,-12,sk)
        brush(cv,((196,336),(250,290),(322,330)),13,(.36,.24,.16)); brush(cv,((398,340),(450,304),(500,352)),12,(.36,.24,.16)); [brush(cv,((230+8*i,268-26*i),(310,250-26*i),(420-8*i,272-26*i)),4,(.45,.29,.19),150) for i in range(2)]
        cv.drawOval(skia.Rect.MakeLTRB(236,556,404,716),P((.70,.53,.41),0,240,9)); cv.drawOval(skia.Rect.MakeLTRB(270,578,372,704),P((.52,.20,.14))); cv.drawOval(skia.Rect.MakeLTRB(282,592,362,696),P((.13,.04,.03))); cv.drawOval(skia.Rect.MakeLTRB(292,656,352,696),P((.62,.22,.17),0,230,2)); cv.drawRect(skia.Rect.MakeLTRB(296,592,350,608),P(W,0,235,1.6)); brush(cv,((262,640),(320,536),(380,640)),8); brush(cv,((268,648),(318,752),(376,648)),6)
    def f1(c,m):        # the old patch lines on his bald head go
        h,w=m.shape; y,x=np.mgrid[0:h,0:w]; g=ss(150,170,y)*ss(442,412,y)*ss(60,110,x)*ss(560,540,x); lo=bl(c,20); n=c-bl(c,4); z=g*np.maximum(ss(46,22,np.abs(x-208)),ss(34,14,np.abs(y-392))*ss(190,215,x)); return c*(1-z[...,None])+(lo+n)*z[...,None]
    def b2(cv):
        sk=(.72,.56,.42); eye(cv,416,244,33,30,10,-7,sk); eye(cv,506,250,24,28,8,-7,sk)
        cv.drawOval(skia.Rect.MakeLTRB(396,336,498,430),P((.70,.53,.41),0,235,6)); cv.drawOval(skia.Rect.MakeLTRB(414,344,476,420),P((.52,.20,.14))); cv.drawOval(skia.Rect.MakeLTRB(422,352,469,414),P((.13,.04,.03))); cv.drawOval(skia.Rect.MakeLTRB(430,392,462,414),P((.62,.22,.17),0,230,1.5)); brush(cv,((410,384),(444,322),(480,384)),5)
    K='assets/cut/cast/'; paint(K+'builder1_rig/head.png',4,'b1_wow.png',b1,f1); paint(K+'builder2_rig/head.png',3,'b2_wow.png',b2)
if __name__=='__main__': [globals()[a]() for a in (sys.argv[1:] or('fool','sun','heads'))]
