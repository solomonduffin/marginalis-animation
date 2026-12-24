"""director 23:41: it is HIS city (portraits, golden statue with a snail, a red hat blown off, a laugh), her pleasure held longer, eyes in groups over .85 s, the painted shell of s10. Applied once; do not run again"""
f='scenes/s11/scene.py'; s=open(f,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
# ---- the painted shell
rep("    S.painter=Puppet(S,K+'painter_rig');","    S.snail.parts['shell']['img']='../../s10/shell_small.png'; [S.snail.parts[n].update(img=f'../../s10/snail_{n}.png') for n in('foot','neck','head')]; dm.SHELL='assets/cut/s10/shell_big.png'      # the same animal as in s10\n    S.vgreen=Puppet(S,K+'vil_green'); S.painter=Puppet(S,K+'painter_rig');")
rep("S.sprite(C+'shell_aged.png',-VSH*R,0,w=3600,anchor=dm.SHELL_ANCHOR,screen=True,","dm.shell_fill(S,3600,x=-VSH*R,screen=True,edge=.85,")
rep("S.tex(C+'shell_aged.png')\n","S.tex(dm.SHELL); S.tex(PORT); S.tex(STAT); S.tex(K+'hat_of_order.png')\n")
# ---- his city
rep("    back(S,t); birds(S,t); middle(S,t); castle(S,t); town(S,t); eyes(S,t); ground(S,t); missiles(S,t)","    back(S,t); birds(S,t); middle(S,t); portraits(S,t); castle(S,t); town(S,t); eyes(S,t); ground(S,t); statue(S,t); redhat(S,t); missiles(S,t)")
rep("# ------------------------------------------------ gag 1: the hunt goes home\n",'''# ------------------------------------------------ his city: the painter's portraits of him, his golden statue, a man in the red hat of Order
PORT='assets/cut/s06/port0.png'; STAT='assets/cut/s08/bk/col_0.png'
def portraits(S,t):
    for i,(x,y,w,ro) in enumerate(((-268,152,50,-3),(-203,150,50,2),(-138,152,50,-2),(-73,158,50,11),(-14,150,50,-4))): S.sprite(PORT,x,y,w=w,rot=ro,anchor=(.5,.5),z=890,edge=.85,**FX(t,.84,shadow=.45,shadow_blur=5,shadow_off=(3,5)))
SX,SY=-178,318
def statue(S,t):
    """the golden colossus of s08, small; a snail climbs on it. In the wide shot it lies on its back"""
    p=step(t); z=gz(SY); down=t>=8.25; f=FX(t,.95,shadow=.42,shadow_blur=10,shadow_off=(6,8)); ro=-86 if down else -5+1.5*sin(p*2.1); X=SX+(40 if down else 0)
    contact(S,X-(100 if down else 0),SY,190 if down else 120,16,.45,z=z); S.sprite(STAT,X,SY+(6 if down else 0),h=250,rot=ro,anchor=(.5,1),z=z,glint=0 if down else .35+.25*sin(p*1.7),**f)
    if not down:
        c=p*.8; n=math.floor(c); u=n+smooth(c-n); S.snail.draw(SX+26,SY-60-15*u,58,t=t,pose=dm.snail_crawl(p,.8),face='happy',flip=False,rot=90,z=z-2,seed=14,**f)
GX,GY,GH=-352,384,268
HATB=1.875      # the blast that takes his hat off
def redhat(S,t):
    """he stands before the statue as they all did in s06, stiff, the same neat smile. The horn blows his red hat away; he feels the wind in his hair; he laughs"""
    p=step(t)
    if p>=5.2: return
    P_=S.vgreen; j=int(round((p-HATB)*8)); side=P_.rig.get('side',{}); up=P_.rig.get('up',{}); x,y=GX,GY; fc='order'; po=dict(side); show=('order',); hop=0
    if j>=0:
        show=(); q=clamp((p-2.5)/.5); x=lerp(GX+(6,16,22,22,20)[min(4,j)],-300,q); y=lerp(GY,330,q); hop=26*sin(pi*((q*2)%1)) if 0<q<1 else 0
        if j<2: po={**side,'torso':(15,12)[j],'head':(12,16)[j],'armL':side.get('armL',0)-22,'armR':side.get('armR',0)+20}; fc='shock'
        elif j<4: po={**side,'torso':-3,'head':-4}; fc='shock'
        elif j<8: w=(0,-3,-5,-4)[j-4]; po={**side,'torso':-6,'head':-14+w,'armL':lerp(side.get('armL',0),up.get('armL',0),.35),'armR':lerp(side.get('armR',0),up.get('armR',0),.35)}; fc='blink'      # eyes shut, the wind in his hair
        else: a=j%4; po={**{k:v+(7 if a<2 else -7) for k,v in up.items()},'torso':(-7,-4,3,-1)[a],'head':(-15,-9,-2,-8)[a]}; fc='happy'; hop=(0,16,9,0)[a]
    z=gz(y); k=lerp(1.,.95,clamp((GY-y)/54)); f=FX(t,1.,shadow=.42,shadow_blur=10,shadow_off=(5,8)); contact(S,x,y+2,80,14,.45,z=z)
    P_.draw(x,y-hop,GH*k,t=t,pose=po,face=fc,show=show,z=z,seed=15,**f)
    if 0<=j<12: u=(j+.6)/8; S.sprite(K+'hat_of_order.png',GX+30+330*u,GY-GH-6-430*u+190*u*u,w=74,rot=25+430*u,z=z-20,edge=.85,**f)
    if 0<=j<8 and j%2==0: wind(S,GX-22+(0 if j<2 else 6*j),GY-GH*.90,z-5)
def wind(S,x,y,z):
    def f(c):
        for wd,col in((6.4,0xFF2A1612),(3.2,0xFFF0E2BE)):
            g=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap,StrokeWidth=wd,Color=col)
            for yy,a,b in((-18,-34,30),(0,-46,18),(18,-30,34)): q=skia.Path(); q.moveTo(a,yy); q.cubicTo(a+22,yy-9,b-26,yy+9,b,yy-3); c.drawPath(q,g)
    S.draw2d(f,key='wind',w=140,h=80,x=x,y=y,z=z)
# ------------------------------------------------ gag 1: the hunt goes home
''')
# ---- the horn: first the hat, then the first carrier
rep("BLAST=(1.875,3.0)","BLAST=(2.625,3.5)"); rep("hit=2.<=p<3.;","hit=2.75<=p<3.5;"); rep("[int((p-2.)*8+1e-6)] if hit else 0)","[int((p-2.75)*8+1e-6)] if hit else 0)")
rep("if 3.<=p<3.375: pa=","if 3.5<=p<3.875: pa=")
rep("(3.,'front'),(3.375,'front_blink'),(3.5,'front'),(3.625,'front_happy'),(4.,'calm')","(2.125,'front'),(2.5,'front_blink'),(2.625,'front'),(2.75,'front_happy'),(3.125,'calm')")
rep("[(0,'smug'),(2.,'shock'),(2.25,'blink'),(2.5,'shock'),(2.625,'blink'),(2.875,'shock'),(3.,'angry'),(3.75,'smug'),(14.4,'shock')]","[(0,'smug'),(2.75,'shock'),(3.,'blink'),(3.125,'shock'),(3.375,'blink'),(3.5,'angry'),(4.25,'smug'),(14.4,'shock')]")
rep("(1 if 1.75<p<3.1 or 3.6<p<4.4 else .15)","(1 if 2.6<p<3.6 or 3.8<p<4.4 else .15)"); rep("[(0,'scared'),(2.,'shock'),(3.,'scared'),","[(0,'scared'),(2.75,'shock'),(3.5,'scared'),")
rep("    if bl: po=add(po,dict(earL","    if HATB-.375<=p<HATB: po=add(po,dict(horn=-9,head=-7)); po['root']=(-8,0,0,.96,1.05)\n    if HATB<=p<HATB+.375: po=add(po,dict(earL=26,earR=20,horn=5)); po['root']=(6,0,0,1.12,1.02); po['horn']=(5,0,0,1.08,1.20)\n    if bl: po=add(po,dict(earL")
rep("if bl and b and 2.<=p:","if bl and b and 2.75<=p:")
# ---- her pleasure
rep("(11.55,(580,163,1.88)),(12.6,(0,0,1.))","(12.0,(580,163,1.90)),(12.8,(0,0,1.))")
rep("    contact(S,x+4,g,200,20,z=z); S.M_p=M=S.painter.draw(x,g-2,H,","""    joy=11.375<=p<12.9; hop=0
    if joy: n=int(round((p-11.375)*8)); hop=(0,12,18,8,0,0,12,18,8,0,0,0,0)[min(n,12)]; pose=dict(torso=(2,-3,-5,-3,2,3,-3,-5,-3,2,3,3,3)[min(n,12)],head=(-10,-12,-10,-6,8,12,-8,-10,-6,8,13,13,13)[min(n,12)],foreR=(-30,-52,-60,-52,-40,-36,-52,-60,-52,-44,-40,-40,-40)[min(n,12)],pot=6*sin(p*14))
    contact(S,x+4,g,200,20,z=z); S.M_p=M=S.painter.draw(x,g-2-hop,H,""")
rep("    if p<10: a=S.painter.point(M,'foreR',318,42);","    if 11.375<=p<14.4: S.sprite_m('assets/cut/s06/smile_painter_rig.png',M['head']@np.diag([1/3,1/3,1.]),z=z,**FX(t,1.))      # the smile she had to wear in s06; now it is her own\n    if p<10: a=S.painter.point(M,'foreR',318,42);")
# ---- the windows
rep("(-861,-452,54,0,ZC,13.125)","(-861,-452,54,0,ZC,13.25)"); rep("(751,-146,58,0,ZT,13.125)","(751,-146,58,0,ZT,13.25)")
open(f,'w',encoding='utf-8').write(s)
