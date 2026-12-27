p='out/check/alien/bl.py'; c=open(p).read()
c=c.replace("n=6800;","n=2300;").replace("r[:900]=R*.99; a[:900]=np.arange(900)/900*2*np.pi; k_=np.floor(r[900:]/R*5.99)/6+.14; r[900:]=R*np.clip(k_,.1,.98)","r[:460]=R*.99; a[:460]=np.arange(460)/460*2*np.pi; k_=np.floor(r[460:]/R*3.99)/4+.2; r[460:]=R*np.clip(k_,.1,.98)")
c=c.replace("th=.011*(1+1.1*rng.random(n)**2)","th=.013*(1+1.3*rng.random(n)**2)")
c=c.replace("for k in range(11): blade(k+.15,11,zc[iw],r0+.35,r0+4.2,.16,1.0)","for k in range(8): blade(k+.15,8,zc[iw],r0+.45,r0+4.4,.12,1.5)").replace("for k in range(7): blade(k+.4,7,zc[iw]+1.0,r0+.7,r0+2.4,.10,-.7)","pass").replace("for k in range(5): blade(k+.1,5,zc[iw]-.9,r0+.7,r0+1.6,.10,-.7)","pass")
open(p,'w').write(c)
p='out/check/alien/comp.py'; c=open(p).read()
c=c.replace("S.fool.draw(-845,486,250","S.fool.draw(-600,480,250").replace("S.sprite(P2+'spire.png' if os.path.exists(P2+'spire.png') else K+'spire.png',700,40,h=150,rot=-9,anchor=(.5,1),shadow=.25)","S.sprite(K+'tree_round.png',760,92,h=96,rot=-14,anchor=(.5,1),shadow=.25,edge=.85); S.sprite(K+'sheep2.png',905,190,h=58,rot=12,anchor=(.5,1),shadow=.25,edge=.85)")
c=c.replace("S.sprite(P2+'castle.png',X0-6,ys[2]+4,h=372,anchor=(0,1),shadow=.35)","S.sprite(P2+'castle.png',X0-6,ys[2]+4,h=372,anchor=(0,1),shadow=.35); S.draw2d(frame(X0-14,ys[2]-372,336,384),key='fr')")
c=c.replace("def draw(S,t):","""def frame(x,y,w,h):
    def f(c):
        for sw,col in((11,(.28,.15,.06,1)),(8,(.80,.58,.22,1)),(2,(.98,.86,.5,1))): c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=sw,Color4f=skia.Color4f(*col)))
    return f
def draw(S,t):""",1)
c=c.replace("'hand.png',250,150,w=1700","'hand.png',470,140,w=1580").replace("him.draw(S,-560,820","him.draw(S,-690,820")
open(p,'w').write(c)
